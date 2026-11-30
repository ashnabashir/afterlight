#!/usr/bin/env python3
"""Audit and archive the actual working tree, including Git metadata.

A failed eligibility check never produces a submission-ready archive. Use
--checkpoint only for an explicitly named incomplete development snapshot.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'submission'
EXCLUDED_DIRS = {'node_modules', 'dist', 'build', 'coverage', 'submission', '__pycache__', '.vite'}
EXCLUDED_FILES = {'.DS_Store'}
CODE_SUFFIXES = {'.ts', '.tsx', '.js', '.jsx', '.css', '.html'}
SECRET_RULES = {
    'GitHub credential': re.compile(r'(?:gh[pousr]_[A-Za-z0-9]{25,}|github_pat_[A-Za-z0-9_]{40,})'),
    'AWS access identifier': re.compile(r'AKIA[A-Z0-9]{16}'),
    'Private key material': re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----'),
    'OpenAI credential': re.compile(r'sk-(?:proj-)?[A-Za-z0-9_-]{35,}'),
    'Credential in URL': re.compile(r'https?://[^\s/:]+:[^\s/@]+@'),
    'Literal credential assignment': re.compile(r'''(?i)(?:password|api_key|access_token|auth_token)\s*[=:]\s*["'][^"'\s]{8,}["']'''),
}
EMAIL = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')


def git(*args: str) -> bytes:
    result = subprocess.run(['git', *args], cwd=ROOT, capture_output=True, check=True)
    return result.stdout


def files() -> list[Path]:
    result = []
    for path in ROOT.rglob('*'):
        relative = path.relative_to(ROOT)
        if any(part in EXCLUDED_DIRS for part in relative.parts) or path.name in EXCLUDED_FILES:
            continue
        if path.is_symlink():
            raise ValueError(f'Symbolic links must be reviewed before packaging: {relative}')
        if path.is_file():
            if path.name == '.env' or path.name.startswith('.env.'):
                raise ValueError(f'Environment file must not be packaged: {relative}')
            result.append(path)
    return sorted(result)


def findings_for(data: bytes, label: str) -> list[str]:
    text = data.decode('utf-8', errors='replace')
    findings = []
    for name, rule in SECRET_RULES.items():
        if rule.search(text):
            findings.append(f'{label}: {name}')
    for match in EMAIL.finditer(text):
        address = match.group(0)
        if not address.lower().endswith(('.invalid', '@example.com', '@example.org', '@example.net')):
            findings.append(f'{label}: email address requires review (value redacted)')
    return findings


def source_counts(paths: list[Path]) -> dict:
    application = {}
    fixtures = {}
    tests = {}
    for path in paths:
        relative = path.relative_to(ROOT)
        if relative.parts[0] == '.git' or path.suffix not in CODE_SUFFIXES:
            continue
        lines = path.read_text(encoding='utf-8').splitlines()
        # Physical nonblank source lines are disclosed; no dependency, lockfile,
        # fixture, test, documentation, or generated build lines enter app count.
        count = sum(bool(line.strip()) for line in lines)
        if 'fixtures' in path.stem:
            fixtures[str(relative)] = count
        elif '.test.' in path.name:
            tests[str(relative)] = count
        elif relative.parts[0] == 'src' or relative.name in {'index.html', 'vite.config.ts', 'eslint.config.js'}:
            application[str(relative)] = count
    total = sum(application.values())
    data_total = sum(fixtures.values())
    return {
        'method': 'physical nonblank lines; application, fixtures, and tests separate',
        'application_lines': total,
        'fixture_lines': data_total,
        'test_lines': sum(tests.values()),
        'fixture_fraction': round(data_total / max(1, total + data_total), 4),
        'application_files': application,
        'fixture_files': fixtures,
        'test_files': tests,
        'requested_target': 25000,
        'target_met': 25000 <= total <= 40000,
        'original_size_band_met': 22000 <= total <= 40000,
    }


def audit() -> tuple[dict, list[Path]]:
    paths = files()
    findings = []
    for path in paths:
        relative = path.relative_to(ROOT)
        if path.stat().st_size >= 100 * 1024 * 1024:
            findings.append(f'{relative}: exceeds the single-file size limit')
        # Compressed Git objects are decoded and scanned separately below.
        if relative.parts[:2] != ('.git', 'objects') and path.suffix not in {'.jpg', '.png', '.ico'}:
            findings.extend(findings_for(path.read_bytes(), str(relative)))
    git_exists = (ROOT / '.git').is_dir()
    head = None
    history_objects = 0
    if git_exists:
        try:
            head = git('rev-parse', 'HEAD').decode().strip()
            catalog = git('cat-file', '--batch-all-objects', '--batch-check=%(objectname) %(objecttype)').decode().splitlines()
            for line in catalog:
                object_id, kind = line.split()
                if kind in {'blob', 'commit', 'tag'}:
                    history_objects += 1
                    findings.extend(findings_for(git('cat-file', kind, object_id), f'git:{object_id[:12]}'))
        except subprocess.CalledProcessError:
            findings.append('Git repository has no readable HEAD commit')
    else:
        findings.append('A real .git directory is required')
    expanded = sum(path.stat().st_size for path in paths)
    counts = source_counts(paths)
    import verify_project
    check_path = ROOT / 'docs' / 'CHECK_RESULTS.json'
    count_path = ROOT / 'docs' / 'CODE_COUNT.json'
    checks = json.loads(check_path.read_text()) if check_path.exists() else {}
    code_count = json.loads(count_path.read_text()) if count_path.exists() else {}
    checks_current = checks.get('input_fingerprint') == verify_project.fingerprint(verify_project.inputs())
    count_current = code_count.get('application_fingerprint') == verify_project.fingerprint(verify_project.application_paths())
    independent_lines = code_count.get('application_code_lines', 0)
    counts['independent_cloc_code_lines'] = independent_lines
    counts['independent_count_current'] = count_current
    counts['target_met'] = count_current and 25000 <= independent_lines <= 40000
    counts['fixture_fraction'] = round(counts['fixture_lines'] / max(1, independent_lines + counts['fixture_lines']), 4)
    eligible = counts['target_met'] and counts['fixture_fraction'] <= .4 and not findings and expanded < 800 * 1024 * 1024 and bool(head) and checks_current and checks.get('all_passed', False)
    report = {
        'project': 'Afterlight',
        'head': head,
        'source_counts': counts,
        'git_included': git_exists,
        'history_objects_scanned': history_objects,
        'file_count': len(paths),
        'expanded_bytes': expanded,
        'sensitive_data_findings': findings,
        'sensitive_data_scan_limit': 'Pattern-based source and all local Git object scan; not proof of absence of every possible sensitive value.',
        'excluded_directories': sorted(EXCLUDED_DIRS),
        'submission_ready': eligible,
        'technical_checks_current': checks_current,
        'technical_checks': checks.get('checks', []),
        'study_approval': 'Not asserted; the study has not reviewed or accepted this project.',
        'ownership_and_study_eligibility': 'Must be declared by the submitter. No study acceptance or license is recorded by this app.',
    }
    return report, paths


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--checkpoint', action='store_true')
    args = parser.parse_args()
    try:
        report, paths = audit()
        OUTPUT.mkdir(exist_ok=True)
        if not args.check:
            if not report['submission_ready'] and not args.checkpoint:
                report['archive_error'] = 'Eligibility checks failed. No submission archive was produced.'
            elif report['sensitive_data_findings']:
                report['archive_error'] = 'Sensitive-data findings block every archive, including checkpoints.'
            else:
                filename = 'afterlight-submission.zip' if report['submission_ready'] else 'afterlight-INCOMPLETE-checkpoint.zip'
                archive_path = OUTPUT / filename
                with zipfile.ZipFile(archive_path, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
                    for path in paths:
                        archive.write(path, str(Path('afterlight') / path.relative_to(ROOT)))
                if archive_path.stat().st_size >= 200 * 1024 * 1024:
                    archive_path.unlink()
                    report['archive_error'] = 'Compressed archive exceeds 200 MB; archive removed.'
                else:
                    with zipfile.ZipFile(archive_path) as archive:
                        report['archive_crc_verified'] = archive.testzip() is None
                        report['archive_has_git_head'] = 'afterlight/.git/HEAD' in archive.namelist()
                        report['archive_has_git_config'] = 'afterlight/.git/config' in archive.namelist()
                    report['archive'] = str(archive_path)
                    report['compressed_bytes'] = archive_path.stat().st_size
                    report['sha256'] = hashlib.sha256(archive_path.read_bytes()).hexdigest()
        report_path = OUTPUT / 'verification.json'
        report_path.write_text(json.dumps(report, indent=2) + '\n')
        print(json.dumps(report, indent=2))
        return 0 if report['submission_ready'] and 'archive_error' not in report else 1
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        print(f'Audit failed: {error}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
