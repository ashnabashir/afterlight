# Interview walkthrough

The exact interviewer questions were not available in this chat. This guide
explains the implemented app without inventing past experience or ownership.
Disclose the AI assistance used to create this project.

## What the app does

Afterlight is a fictional museum conservation workspace. It connects collection
records with inspections, treatment plans, loans, environmental observations,
and assigned tasks. The examples, values, names, organizations, and readings
are made up.

## Five-minute demonstration

1. Open Dashboard. Explain how the care list sorts condition severity, how
   environmental alerts use each room's latest reading, and how open treatments
   differ from collection objects currently in treatment.
2. Open Collection, switch between gallery and list, filter by material, and
   search an accession number. Open an object and inspect its handling notes.
3. Add a fictional object. Reload to demonstrate browser persistence.
4. Record a condition check. A newer check updates the current condition; an
   older historical check is retained without overriding the latest condition.
5. Open Treatments. Begin the paper support plan. The object moves to the
   conservation studio. Advance to review, then complete with an outcome. The
   object returns to its prior location if capacity allows.
6. Open Loans. Approve the fictional map loan. An attempt to dispatch before
   its departure date is blocked. Explain that dispatch also requires a current
   inspection and checks for treatment and condition conflicts.
7. Open Environment. Explain that readings are manual and thresholds are
   editable demonstration values. No live sensor or professional standard is
   implied.
8. Edit a task, view the activity record, and inspect the summary reports.
9. Export a JSON backup. Explain that imports validate types, references,
   date ranges, enums, capacity, and workflow consistency before replacing data.

## Decisions to explain from the code

- A pure domain layer keeps workflow rules out of individual form handlers.
- Transactions clone before mutation and validate after mutation. A failed
  command cannot partly change object availability or physical location.
- Condition checks are appended instead of overwritten, preserving observations.
- Loan planning, approval, dispatch, and return are distinct state changes.
- An active treatment temporarily owns an object's location and availability.
- Backups are versioned and validated as untrusted input.
- CSV cells are quoted and potentially active spreadsheet formulas are prefixed.
- Browser storage keeps the demo simple but cannot enforce security or support
  multiple editors. A server would need identity, authorization, persistent
  transactions, migrations, and a durable event store.

## Honest answers about limitations

The project was authored with AI assistance for this request. It is a new demo,
not a production museum installation. The independently counted application source now exceeds 25,000 code lines;
fixtures, tests, dependencies, comments, blank lines, and build output are excluded.
The study's own acceptance process has not run. Passing local tests does not
prove that every possible bug is absent.


## Operations demonstration

Open Operations and choose Acquisition proposals. Create a fictional gift
proposal, begin assessment, then attempt submission without evidence. Explain
why the required evidence and review flags block that transition. Add the
evidence, record an edit reason, and inspect the field changes and revisions.

Show the same register as a list, board, calendar, and insights report. Save a
search view, export raw CSV, and demonstrate the import preview. Invalid rows
block the entire import. Then export and restore the complete JSON workspace.

Explain how the 28 hand-authored resource definitions are executed by shared
command, query, validation, and form modules. Describe why definitions are
validated for dangling field references and unreachable workflow states. Point
out that generic planning records do not silently move collection objects or
perform external purchases, bookings, legal agreements, or communications.

The code-count receipt separates application source from fixtures and tests.
Describe its inclusion of executable form and workflow definitions openly.
Do not claim the app was a prior professional project or a real installation.
