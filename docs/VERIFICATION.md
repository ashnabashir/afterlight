# Verification

## Source size

The source-bound independent receipt in `CODE_COUNT.json` records **25,440 code
lines** using cloc 2.13. Its application-file allowlist excludes sample data,
tests, documentation, dependency code, lockfiles, build output, Git metadata,
verification scripts, blank lines, and comments. Executable operations resource
definitions are application source: they drive forms, validations, state changes,
views, calendars, and metrics. They are not demonstration records.

The Python packaging audit also reports physical nonblank source lines, fixture
lines, and test lines separately. That supplemental count can differ from cloc
because cloc classifies comments and language syntax. The package gate uses the
independent cloc code count and checks its source fingerprint.

The 452-line fixture module is synthetic and comprises under 2% of the combined
application and fixture source. Operations registers begin empty. Tests and
browser-created test records are excluded from the application-code count.

## Automated checks

`CHECK_RESULTS.json` records successful lint, type check, test, and build commands
for a fingerprint of the source, tests, package inputs, and verification scripts.
An obsolete receipt fails the package gate. The current automated suite has
**184 passing tests**.

Tests cover care workflows, references, dates, capacity, inspections, loan lifecycle,
treatment lifecycle, invalid backups, definition consistency, all 28 operations
registers, workflow reachability with complete evidence, required-field rejection,
list queries, facets, calendars, metrics, revisions, stale edits, reversible
archiving, atomic bulk actions, locked states, saved views, CSV quoting and typed
imports, formula neutralization, safe links, inactive assignments, unique-field
duplication, malformed revision payloads, and audit change types.

Production assets are split into the React runtime, executable operations
definitions, and application code to keep individual chunks within the build's
normal size threshold.

## Browser verification

All 12 main pages were opened through navigation without captured console errors:
Dashboard, Collection, Condition checks, Treatments, Loans, Environment, Tasks,
Team, Activity, Reports, Operations, and Settings.

For every one of the 28 operations registers, the list, board, calendar, insights,
and complete sectioned creation form were opened. The checks were run in small
batches after one long browser-control batch timed out; all batches completed.

A fictional acquisition proposal was created, advanced to assessment, and edited.
An attempt to submit it without review evidence showed the expected rejection.
The prior versions appeared in revision history. A saved view persisted and the
record survived reload. Invalid CSV rows were rejected without writing records;
a valid fictional row imported successfully. A JSON backup was downloaded,
selected through the browser file chooser, restored, and checked for the saved
operations record.

At a 390-pixel viewport, mobile navigation worked and the tested page had no
horizontal document overflow. The viewport override was reset afterward. This is
a targeted responsive check, not an exhaustive device or accessibility audit.

## Archive checks

The packaging audit requires `.git`, checks every included file's size, excludes
dependencies and build output, scans the working files and all local Git objects,
and verifies archive CRC and Git metadata. It writes compressed and expanded
sizes, HEAD, and archive SHA-256 to `submission/verification.json`.

A clean extraction is used for Git integrity, dependency installation, lint,
type checking, tests, and production build verification. The ZIP is a local
project-folder archive with history; it is not GitHub's Download ZIP.

## Interpretation

Successful checks support the tested behavior and technical packaging criteria.
They do not establish absence of every possible bug, ownership, study novelty,
license acceptance, organizer approval, or payment eligibility. The project was
created with AI assistance; the submitter must describe that accurately.
