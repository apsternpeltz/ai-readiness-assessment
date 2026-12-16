# Worked example: P10 Payment approval and release

This page scores a process that looks like a quick win on the numbers but carries a blocker. It shows why the blocker rule exists. Read it next to the [P01 example](worked-example-p01.md) (ready) and the [P02 example](worked-example-p02.md) (needs groundwork). The process, the evidence and the numbers are synthetic and written for illustration, not taken from a real client.

## Process information

| Item | Entry |
|---|---|
| Process name | Payment approval and release |
| Owner | Finance controller (named owner) |
| Function and team | Finance operations, accounts payable and treasury |
| Frequency | Weekly payment runs plus urgent payments, about 300 payments per month |
| Systems and tools | ERP payment proposal, payment file, bank portal with approval tokens |
| Description | Select approved invoices for payment, approve the payment run, upload the file and release payments |
| Assessor and date | Illustrative assessment, December 2026 |

## Scores and evidence

### A. Data quality and availability

| # | Score | Evidence | Why not higher or lower |
|---|---|---|---|
| A1 | 4 | Payment proposals come from approved invoices. Amounts match invoices in a sample of three runs. | Not a 5 because bank details depend on vendor master data (P08), which is weak. |
| A2 | 4 | The ERP creates the payment file in one standard bank format. | Not a 5 because urgent payments are keyed in manually. |
| A3 | 4 | The payment proposal and the bank statement can be exported. | Not a 5 because the bank portal has no direct data feed. |

Dimension score: 4.0

### B. Process stability

| # | Score | Evidence | Why not higher or lower |
|---|---|---|---|
| B1 | 4 | Written payment run procedure. Two team members describe the same steps. | Not a 5 because urgent payments follow a looser path. |
| B2 | 4 | About one payment run in ten has a payment held for a query. | Exceptions are few, but they exist. |
| B3 | 4 | Approval limits and the payment calendar changed once in the last year. | Rules are stable, but not frozen. |

Dimension score: 4.0

### C. Systems and integration

| # | Score | Evidence | Why not higher or lower |
|---|---|---|---|
| C1 | 4 | The ERP creates the payment file. The bank portal accepts file upload. | Not a 5 because no API is available for approval. |
| C2 | 3 | The file is uploaded by hand and approved with tokens in the bank portal: two manual transfers. | Not a 4 because the hand-off sits at the most sensitive step. |
| C3 | 4 | The platform licence includes workflow and data tools, approved for internal use. | Not a 5 because any change near payments needs separate IT security sign-off. |

Dimension score: 3.7

### D. Risk and compliance

Scored so that a higher score means lower or better-controlled risk.

| # | Score | Evidence | Why not higher or lower |
|---|---|---|---|
| D1 | 1 | A fraudulent or wrong payment is paid out in cash and is hard to recover. Bank detail fraud is a known risk for this type of process. | A 1 because the cost of one error can be large and is not reversible. |
| D2 | 2 | Policy requires segregation of duties, approval limits and verification of bank detail changes. Current checks are partly manual and rely on individual attention. | Not a 3 because the required controls are strict and only partly met today. |
| D3 | 2 | Approvals are split across the ERP, the bank portal and email. No single trail shows who approved what. | Not a 3 because an auditor would need to join three sources. |

Dimension score: 1.7

### E. People and change readiness

| # | Score | Evidence | Why not higher or lower |
|---|---|---|---|
| E1 | 4 | Named owner who controls the payment policy. | Not a 5 because time is shared with month-end. |
| E2 | 3 | The sponsor supports extra checks, but not any change to who approves. | Not a 4 because the mandate is narrow. |
| E3 | 4 | Interviews: the team would welcome automatic checks, since errors are a worry. | Not a 5 because trust in automation near payments is understandably cautious. |

Dimension score: 3.7

### F. Value questions

| # | Score | Evidence | Why not higher or lower |
|---|---|---|---|
| F1 | 4 | About 300 payments per month in weekly runs and urgent releases. | Not a 5 because it is not daily. |
| F2 | 2 | Time log: about 6 hours per month. Most of the work is approval, not preparation. | A 2 because there is little manual effort to save. |
| F3 | 2 | About one held or corrected payment per month. | A 2 because errors are rare, which also reflects the current controls. |

## Calculation

Dimension scores are rounded to one decimal before weighting, as in `scorecard.py`.

| Item | Calculation | Result |
|---|---|---|
| Readiness | 4.0 x 25% + 4.0 x 25% + 3.7 x 15% + 1.7 x 15% + 3.7 x 20% | 3.55 |
| Value | 4 x 40% + 2 x 35% + 2 x 25% | 2.80 |
| Blocker | Risk and compliance is 1.7, at or below the 2.0 level | Yes |
| Weakest dimension | Risk and compliance | 1.7 |
| Quadrant | Readiness at or above 3.5, value below 3.5 | Quick win, with blocker |

These results match the P10 row in `outputs/results.csv`.

## What this means

The weighted readiness of 3.55 looks fine because the other four dimensions are strong. Without the risk dimension, the other four give about 3.88. That means the process is technically ready, but not safe to automate.

This is why the framework has a blocker rule. A high average cannot offset one very low dimension. Value is also low: there is little effort to save, and errors are already rare. So the case for taking on risk is weak.

The sensitivity check supports this. P10 changes quadrant in 4 of 9 scenarios (see [`outputs/sensitivity.md`](../outputs/sensitivity.md)), more than any other process, so its "Quick win" label should not be trusted on its own.

## What to automate, and what not to

The goal is to add checks around the payment, not to remove the human approval.

- Duplicate payment detection before a run is approved.
- Alerts when bank details differ from the vendor master or were changed recently.
- Matching of each payment to its approved invoice and purchase order.
- A single approval log that collects ERP, bank portal and email approvals in one place (raises D3).
- Human approval, segregation of duties and approval limits stay unchanged.

A possible first step is a read-only checker that flags issues and has no right to change or release payments. That would keep the risk low while building trust.

## What would change a score

- A single approval trail across systems would raise D3.
- Automatic bank detail verification would raise D2.
- A fixed vendor master (P08) would raise A1 and reduce the risk behind D1.

## What this example shows

- A blocker overrides a good average.
- Low risk scores point to the right kind of automation: checks and monitoring, not removing controls.
- Processes are linked: the payment risk depends on vendor master data quality (P08).
