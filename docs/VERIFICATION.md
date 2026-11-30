# Verification scope

## Automated checks

- ESLint: passed.
- TypeScript: passed after adding Vite's client type declaration for CSS imports.
- Production build: passed with Vite.
- Domain suite: 42 tests passed covering transactions, references, dates, object
  accession and movement, capacity, condition chronology, treatment transitions,
  loan overlap and lifecycle, insurance, early dispatch, current inspections,
  manual environmental observations, assignments, and malformed imports.

Run the package scripts again to verify your local copy.

## Browser checks

All eleven views were opened through visible navigation with no captured console
warnings or errors: Dashboard, Collection, Condition checks, Treatments, Loans,
Environment, Tasks, Team, Activity, Reports, Settings.

Verified a new object could be saved and survived reload; a query with no matching
object showed an empty state; demo reset restored eight objects; treatment
activation succeeded; loan approval succeeded; future dispatch showed the
expected validation error. The demo workspace was reset after testing.

A browser screenshot is in `docs/preview.jpg`. Small-screen rules exist in CSS;
a dedicated mobile device test and exhaustive accessibility audit have not been
performed. Backup file selection and download transfer were not exercised end to
end in the browser. Domain validation for imported workspaces is tested.

## Submission gate

The requested 25,000 lines of application code have **not** been reached.
`submission/verification.json` gives measured application, fixture, and test
counts separately. Nonblank physical source lines are counted without vendored
libraries, node_modules, generated output, fixtures, tests, or documentation.
A standard formatter improves readability and is not treated as new functionality.

Do not submit an incomplete checkpoint as a qualifying repository. No claim is
made that the study will accept or pay for the app. Ownership and eligibility
need the submitter's own truthful declaration.
