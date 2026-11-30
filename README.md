# Afterlight

A local-first web application for a fictional museum's collection care and
operations. Built with React, TypeScript, and Vite, with AI assistance for this
request. The objects, organizations, team members, values, and observations in
the demonstration data are invented.

The verified application contains **25,440 code lines** according to cloc 2.13.
This excludes fixtures, tests, documentation, dependencies, lockfiles, verification
scripts, Git metadata, blank lines, comments, and generated build output. The
count includes executable form, validation, workflow, metric, and view definitions
used by the 28 operations registers. See `docs/CODE_COUNT.json` for the file list,
language breakdown, source fingerprint, and exclusions.

[Public demonstration](https://afterlight-collection-care.ateeqchaudhry.chatgpt.site)
· Private source repository: `ashnabashir/afterlight`

Each visitor's records stay in their own browser storage. The public demo does
not expose the private source repository or another visitor's workspace.

## Run locally

Requires Node.js 24 and npm. No account, environment file, or API credential is
required to run the app.

```sh
npm ci
npm run dev
```

Open the local address printed by Vite. Keep the same host and port to access the
same browser workspace. Export a JSON backup before clearing browser storage or
switching devices.

```sh
npm run lint
npm run typecheck
npm test
npm run build
npm run preview
npm run verify
npm run audit:submission
npm run package:submission
```

`npm run verify` runs the four automated checks and validates the independent
count receipt. An unchanged application can reuse its source-bound count receipt.
After modifying application source, install cloc and rerun verification, or pass
the path to the official cloc executable:

```sh
python3 scripts/verify_project.py --cloc /absolute/path/to/cloc
```

For the official Perl script saved with a `.pl` extension, the verifier invokes
Perl automatically. The counter is a development tool, excluded from app source
and from the code count. No counter implementation is vendored in this repository.

## Collection care

- Collection gallery and list with searching, filtering, accession records,
  dimensions, handling notes, controlled movement, and object details.
- Append-only condition checks, chronological condition updates, follow-up
  dates, and an inspection queue.
- Conservation treatment planning, active work, review, outcomes, budgets,
  recorded hours, studio capacity checks, and return movements.
- Loan drafts, review, dispatch, return, and cancellation. Rules cover overlapping
  dates, valuation, condition, inspections, availability, and location capacity.
- Manual environmental readings with configurable per-space demonstration targets.
- Task board, team assignments, deactivation checks, reports, and activity history.

## Operations workspace

Twenty-eight registers cover research access, acquisitions, valuation assessments,
display cases, collection decisions, digitisation, documentation improvements,
response exercises, exhibitions, collection-space work, funding proposals,
incidents, coverage reviews, inventories, labels, mounts, packing, pest observations,
policy reviews, learning programs, provenance research, purchasing, object research,
image-use reviews, storage improvements, condition surveys, training, and transport.

Every register provides:

- Sections with typed fields, help text, numeric bounds, valid references, choice
  validation, date checks, and its own cross-field rules.
- A defined workflow with required evidence, review flags, reasons, concluded
  states, controlled reopening, and locked final records.
- Search, quoted phrases, exclusions, field filters, state filters, date filters,
  preset views, saved views, sorting, pagination, and reversible archiving.
- List, board, calendar, and insights views backed by the same records.
- Recorded field changes, up to 30 prior revisions, comparisons, and validated
  restoration of earlier fields without bypassing the current workflow state.
- CSV templates, previews, typed import validation, atomic commits, exports, and
  protection against spreadsheet formula activation.

The operations workspace retains the latest 2,000 audit events. The original care
workspace retains the latest 500 events. Both are included in JSON backups.

## Architecture

`src/model.ts` defines collection-care entities. `src/engine.ts` implements care
workflows and validates complete workspaces. Commands clone before mutation,
validate the result, and persist before replacing React state.

`src/operations/types.ts` defines the typed registry model. Hand-authored resource
definitions in `src/operations/resources/` drive the running forms, lists,
workflows, calendars, validation rules, and metrics. `definitions.ts` checks schema
consistency and workflow reachability. The command, query, CSV, value, and
validation modules implement reusable behavior across the registers.

`src/fixtures.ts` contains synthetic demonstration records and is counted
separately. Operations registers start empty. Domain tests construct their own
fictional inputs, which are excluded from application-code totals.

Browser persistence is versioned. Restore validates entity types, relationships,
workflow states, ranges, revision snapshots, and audit changes before replacement.
Failed commands, imports, and persistence operations leave the prior state intact.
The app has responsive layouts, keyboard-accessible navigation, native dialog
focus handling, empty states, a render error boundary, and print-friendly reports.

## Technical verification

- Lint, TypeScript, domain tests, and production build pass.
- The automated suite contains 184 tests, including valid record creation,
  forward workflows, invalid mandatory fields, and views for every register.
- Browser verification opened all 12 main pages and all 28 registers' list, board,
  calendar, insights, and form views. Saving, reload persistence, blocked review,
  revision history, saved views, mobile navigation, CSV import, and JSON backup
  download/restore were exercised.
- The submission audit scans working files and every local Git blob, commit, and
  tag object for supported credential and email patterns. This is a pattern scan,
  not proof that every possible sensitive value is detectable.

See `docs/CHECK_RESULTS.json`, `docs/VERIFICATION.md`, and
`submission/verification.json` for the actual recorded scope and archive evidence.

## ZIP packaging

The submission ZIP contains the project folder with its actual `.git` directory,
source, lockfile, tests, scripts, documents, and working files. It excludes
`node_modules`, build output, caches, and the packaging output directory. It is
created from the local project, not GitHub's Download ZIP.

The packager requires current successful check receipts and a source-matched cloc
count between 25,000 and 40,000 code lines. It enforces the fixture proportion,
compressed/expanded size bounds, and single-file limit; scans local Git history;
and verifies ZIP CRC, Git metadata, and SHA-256. Credentials remain outside the
repository in the operating system keychain. Git commits use a clearly synthetic
demo author address under `.invalid`.

## Limits and truthful study use

This is a single-user local demonstration. It has no server authentication,
cloud synchronization, live sensors, external bookings, purchasing, payments, or
permission-granting integrations. Local audit records are editable by the browser
owner and are not tamper-proof. Planning workflows record internal fictional
milestones and do not perform external actions. Currency labels change without
exchange-rate conversion.

No study license has been accepted and no approval or payment is asserted. The
submitter must truthfully declare sharing rights, AI assistance, whether the app
is new to the study, and whether it qualifies under the organizers' criteria.
See `docs/WALKTHROUGH.md` for a demonstration grounded in the implemented code.
