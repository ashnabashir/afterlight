#!/usr/bin/env python3
"""Run required checks and record independent, source-bound line-count evidence."""
from __future__ import annotations
import argparse
import hashlib
import json
import shutil
import subprocess
import tempfile
from pathlib import Path
import package_submission as packaging

ROOT = packaging.ROOT


def fingerprint(paths: list[Path]) -> str:
    digest = hashlib.sha256()
    for path in sorted(paths):
        digest.update(str(path.relative_to(ROOT)).encode())
        digest.update(b'\0')
        digest.update(path.read_bytes())
        digest.update(b'\0')
    return digest.hexdigest()


def inputs() -> list[Path]:
    names = {'package.json', 'package-lock.json', 'tsconfig.json', 'vite.config.ts', 'eslint.config.js', 'index.html'}
    return [path for path in packaging.files() if path.relative_to(ROOT).parts[0] in {'src', 'scripts'} or path.relative_to(ROOT).as_posix() in names]


def application_paths() -> list[Path]:
    counts = packaging.source_counts(packaging.files())
    return [ROOT / path for path in counts['application_files']]


def count_source(counter: str | None) -> dict:
    paths = application_paths()
    source_hash = fingerprint(paths)
    target = ROOT / 'docs' / 'CODE_COUNT.json'
    executable = counter or shutil.which('cloc')
    if not executable:
        if target.exists():
            prior = json.loads(target.read_text())
            if prior.get('application_fingerprint') == source_hash:
                return prior
        raise RuntimeError('Install cloc or pass --cloc /absolute/path/to/cloc. A stale count is never reused.')
    with tempfile.TemporaryDirectory(prefix='afterlight-count-') as directory:
        file_list = Path(directory) / 'application-files.txt'
        output = Path(directory) / 'cloc.json'
        file_list.write_text('\n'.join(str(path) for path in paths))
        command = ['perl', executable] if executable.endswith('.pl') else [executable]
        subprocess.run([*command, '--list-file=' + str(file_list), '--json', '--out=' + str(output)], cwd=ROOT, check=True, capture_output=True)
        raw = json.loads(output.read_text())
    report = {
        'counter': 'cloc',
        'counter_version': raw['header']['cloc_version'],
        'application_fingerprint': source_hash,
        'application_code_lines': raw['SUM']['code'],
        'comment_lines': raw['SUM']['comment'],
        'blank_lines': raw['SUM']['blank'],
        'application_file_count': raw['SUM']['nFiles'],
        'counts_by_language': {name: value for name, value in raw.items() if name not in {'header', 'SUM'}},
        'application_files': [str(path.relative_to(ROOT)) for path in paths],
        'exclusions': ['fixtures', 'tests', 'documentation', 'dependencies', 'vendored libraries', 'lockfiles', 'build output', 'Git metadata', 'verification scripts'],
        'configuration_note': 'Application source includes the executable field, validation, workflow, report, and view definitions in src/operations/resources. These definitions drive the running app; they are not sample records or generated build files.',
    }
    target.write_text(json.dumps(report, indent=2) + '\n')
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('--cloc', help='An installed cloc executable or the official cloc Perl script.')
    args = parser.parse_args()
    results = []
    logs = ROOT / 'submission' / 'check-logs'
    logs.mkdir(parents=True, exist_ok=True)
    for name in ['lint', 'typecheck', 'test', 'build']:
        result = subprocess.run(['npm', 'run', name], cwd=ROOT, capture_output=True, text=True)
        (logs / f'{name}.txt').write_text(result.stdout + result.stderr)
        passed = result.returncode == 0
        results.append({'name': name, 'passed': passed, 'exit_code': result.returncode})
        print(f'{name}: {"PASS" if passed else "FAIL"}', flush=True)
        if not passed:
            print((result.stdout + result.stderr)[-5000:])
            return 1
    count = count_source(args.cloc)
    report = {
        'input_fingerprint': fingerprint(inputs()),
        'checks': results,
        'all_passed': all(result['passed'] for result in results),
        'application_code_lines': count['application_code_lines'],
        'line_target_met': 25000 <= count['application_code_lines'] <= 40000,
        'test_results_log': 'submission/check-logs/test.txt',
        'scope': 'Automated technical checks only. Ownership, study eligibility, and acceptance are not asserted.',
    }
    (ROOT / 'docs' / 'CHECK_RESULTS.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))
    return 0 if report['all_passed'] and report['line_target_met'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
