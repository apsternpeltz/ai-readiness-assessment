# Worked example: P01 Monthly management fee calculation

This page shows how one process is scored from the questionnaire, with the evidence behind every answer. The process, the evidence and the numbers are synthetic and written for illustration. They show what good evidence looks like, not a real client.

## Process information

| Item | Entry |
|---|---|
| Process name | Monthly management fee calculation |
| Owner | Head of fund accounting (named owner) |
| Function and team | Finance operations, fund accounting |
| Frequency | Monthly, with a fixed close calendar |
| Systems and tools | Portfolio management system (AUM and positions), fee schedules in a controlled spreadsheet, general ledger |
| Description | Calculate management fees from month-end AUM and the fee schedule of each fund, then post to the ledger and invoice |
| Assessor and date | Illustrative assessment, December 2026 |

## Scores and evidence

Anchors come from `scoring.md`: 1 is not ready, 3 is partly ready, 5 is ready.

### A. Data quality and availability

| # | Score | Evidence | Why not higher or lower |
|---|---|---|---|
| A1 | 4 | Sample check of three months of AUM files: two small corrections across about 40 fee lines. | Not a 5 because errors still occur. Well above 3 because corrections are rare. |
| A2 | 4 | AUM export has the same columns and fund identifiers every month. Fee schedules follow one template. | Not a 5 because two legacy funds use older naming. |
| A3 | 4 | Read access to the portfolio system export is in place. The AUM file is exported, not retyped. | Not a 5 because the fee schedule is a manually updated spreadsheet. |

Dimension score: 4.0

### B. Process stability

| # | Score | Evidence | Why not higher or lower |
|---|---|---|---|
| B1 | 4 | Written procedure exists. Two team members describe the same steps in interviews. | Not a 5 because one review step is done differently when the owner is away. |
| B2 | 4 | Last six months: exceptions in about one run in four, mostly new funds or mid-month flows. | Not a 5 because exceptions occur every few months. |
| B3 | 4 | Fee rules changed twice in the last year, both documented in the schedule. | Rules are stable, but not frozen. |

Dimension score: 4.0

### C. Systems and integration

| # | Score | Evidence | Why not higher or lower |
|---|---|---|---|
| C1 | 4 | The portfolio system offers scheduled exports. IT confirms a read-only data feed is possible. | Not a 5 because no API is documented. |
| C2 | 4 | Process map shows two manual transfers: the AUM file into the calculation and the result into the ledger. | Few transfers, but not zero. |
| C3 | 4 | The existing platform licence includes workflow and data tools. IT security has approved it for internal use. | Not a 5 because production support for new flows is not yet agreed. |

Dimension score: 4.0

### D. Risk and compliance

Scored so that a higher score means lower or better-controlled risk.

| # | Score | Evidence | Why not higher or lower |
|---|---|---|---|
| D1 | 3 | Fee errors directly affect invoices to investors and revenue recognition. No past incident above the materiality threshold. | A 3 because errors are moderately costly and visible externally. |
| D2 | 4 | Control description exists: preparer and reviewer sign-off, variance check against prior month. Could be kept and made automatic. | Not a 5 because the variance check is manual. |
| D3 | 4 | Calculation files and approvals are saved each month. Decisions can be traced to the fee schedule version. | Not a 5 because approvals sit in email. |

Dimension score: 3.7

### E. People and change readiness

| # | Score | Evidence | Why not higher or lower |
|---|---|---|---|
| E1 | 4 | Named process owner with time allocated in the project plan. | Not a 5 because the owner's time is shared with month-end close. |
| E2 | 4 | Head of finance confirmed sponsorship and priority in a planning note. | Budget not yet formally allocated. |
| E3 | 4 | Interviews: team wants less manual work and has used spreadsheets with macros. Earlier tool change was adopted without issues. | Skills for new tools still need training. |

Dimension score: 4.0

### F. Value questions

| # | Score | Evidence | Why not higher or lower |
|---|---|---|---|
| F1 | 4 | Monthly run covering about 40 fee lines, fixed deadline each close. | Not a 5 because it is monthly, not daily. |
| F2 | 4 | Time log: about 8 to 10 hours per run, two people. | Just under the more-than-10-hours anchor for a 5. |
| F3 | 4 | Corrections needed in most months, usually small. | Not a 5 because errors are rarely large. |

## Calculation

| Item | Calculation | Result |
|---|---|---|
| Readiness | 4.0 x 25% + 4.0 x 25% + 4.0 x 15% + 3.7 x 15% + 4.0 x 20% | 3.96 |
| Value | 4 x 40% + 4 x 35% + 4 x 25% | 4.00 |
| Blocker | Lowest dimension is 3.7, above the 2.0 level | None |
| Weakest dimension | Risk and compliance | 3.7 |
| Quadrant | Readiness and value both at or above 3.5 | Start here |

These results match the P01 row in `outputs/results.csv`.

## What this means

P01 is ready for a pilot. The weakest dimension is risk, which is a reason to keep the reviewer sign-off and make the variance check automatic, not a reason to wait. The evidence also shows where the score could fall: if the fee schedule spreadsheet stayed uncontrolled or the owner lost time for the project, A3 and E1 would drop.

## What would change a score

- A material fee error in the sample period would lower D1 and A1.
- A documented API and agreed production support would raise C1 and C3.
- Moving the approval trail out of email into a workflow would raise D3.

## Good practice shown here

- Every score names evidence: a sample, a document, a system or a person.
- Each score states why it is not one point higher or lower.
- Weak points are named instead of rounded up.
- If evidence were missing, the score would be set conservatively and marked as an assumption.
