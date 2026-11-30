# Afterlight

A fictional museum conservation workspace built with React, TypeScript, and Vite.
The app was created with AI assistance in this workspace. It does not represent
previous museum work or a real museum's collection.

**Development checkpoint: this repository does not meet the requested 25,000-line
application-code target. Do not describe it as a qualifying study submission.**
The packaging audit computes the actual count and refuses a submission archive
when eligibility checks fail.

## Run locally

Requires Node.js 24 and npm. No account, API key, or environment file is required.

```sh
npm ci
npm run dev
```

Open the local address printed by Vite. Demo data is fictional. Data is stored in
this browser and on this device. Use Settings to export a JSON backup before
clearing browser storage. Use the same host and port to access the same data.

```sh
npm run lint
npm run typecheck
npm test
npm run build
npm run preview
npm run audit:submission
```

## Features

- Collection gallery and register with searching, filtering, object details,
  accessioning, dimensions, handling notes, and controlled movement.
- Append-only condition records, follow-up dates, and an inspection queue.
- Planned, active, review, and completed conservation treatments with budgets,
  recorded hours, studio capacity, outcomes, and automatic return movement.
- Draft, approved, dispatched, returned, and cancelled loans. Checks cover
  overlapping dates, valuation, condition, current inspections, availability,
  departure dates, and destination capacity.
- Manual environmental readings and per-location configurable demonstration
  targets. No sensors or conservation standards are claimed.
- Task board, team assignments, member deactivation checks, activity history,
  summary reports, CSV export, JSON backup and validated restore.
- Responsive navigation, native modal focus trapping, keyboard controls, empty
  states, and a render error boundary.

## Architecture

`src/model.ts` defines entities and shared value helpers. `src/engine.ts` contains
workflow rules and whole-workspace validation. `transact` clones the workspace,
applies an action, validates the result, and returns a new state. Browser storage
must succeed before the React state is replaced. This prevents partial mutations
when a workflow check or persistence fails.

`src/fixtures.ts` contains only fictional demonstration records and is excluded
from the application-code count. `src/forms.ts` supplies field definitions to the
shared form component. `src/App.tsx` connects views and actions. `src/ui.tsx`
contains reusable presentation components. `src/persistence.ts` handles backup
validation and file export.

## Limits

This is a local single-user demonstration. It has no server, authentication,
access control, live sensor feed, cloud backup, or concurrent editing. Activity
records live in editable browser storage and are not a tamper-proof audit trail.
The latest 500 activity records are retained. Loan dates are planning dates, not
a transport booking. Environmental targets and care notes are fictional examples.
Currency selection changes labels without performing exchange conversion.

No study license has been accepted. Ownership, sharing rights, whether the app
is new to the study, and whether AI-assisted new projects qualify must be declared
and determined by the submitter and study organizers. Do not invent work history
or claim that the interviewer has approved this repository.

## Packaging

The project has its own real `.git` directory. Its GitHub destination is the
private repository `ashnabashir/afterlight`. Its initial commit uses a clearly synthetic demo author address
under `.invalid`, without copying a person's Git identity.

```sh
npm run package:submission
```

The command refuses to make a submission ZIP while a required check fails. For
an explicitly incomplete local development snapshot:

```sh
python3 scripts/package_submission.py --checkpoint
```

The archive includes `.git`, working source, package lock, tests, scripts, and
these documents. It excludes dependencies, build output, caches, and its own
output directory. The report records HEAD, source counts, file sizes, ZIP CRC,
and archive SHA-256. All local Git objects, including unreachable ones, are
scanned for supported credential and email patterns. Pattern scanning is not a
proof that every possible sensitive value has been detected.

See `docs/WALKTHROUGH.md` for an honest interview demonstration and
`docs/VERIFICATION.md` for the recorded validation scope.

## Public demonstration

The hosted app is available at https://afterlight-collection-care.ateeqchaudhry.chatgpt.site.
The demonstration website is public; the GitHub source repository is private.
Each visitor has a separate workspace in their own browser storage.
