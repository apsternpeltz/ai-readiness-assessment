# Worked example: P02 Invoice intake and coding

This page scores a process that is high value but not ready yet, with the evidence behind every answer. Read it next to the [P01 example](worked-example-p01.md), which is ready for a pilot. The process, the evidence and the numbers are synthetic and written for illustration, not taken from a real client.

## Process information

| Item | Entry |
|---|---|
| Process name | Invoice intake and coding |
| Owner | Accounts payable lead (named owner) |
| Function and team | Finance operations, accounts payable, three people |
| Frequency | Daily, about 600 invoices per month |
| Systems and tools | Shared mailbox, supplier portals, ERP with purchase orders, chart of accounts |
| Description | Receive supplier invoices, extract the data, assign general ledger codes, route for approval |
| Assessor and date | Illustrative assessment, December 2026 |

## Scores and evidence

### A. Data quality and availability

| # | Score | Evidence | Why not higher or lower |
|---|---|---|---|
| A1 | 3 | Sample of 50 invoices: about 8 had an error in amount, VAT or date after extraction. | Not a 4 because one in six needs correction. Not a 2 because most fields are right. |
| A2 | 2 | Invoices arrive as text PDFs, scanned PDFs, email bodies and portal downloads. About 15 supplier layouts cover 60% of the volume, and the rest is a long tail. | Not a 3 because there is no consistent format. |
| A3 | 4 | All invoices land in one shared mailbox. The ERP and a history of coded invoices can be exported. | Not a 5 because supplier portal invoices must be downloaded by hand. |

Dimension score: 3.0

### B. Process stability

| # | Score | Evidence | Why not higher or lower |
|---|---|---|---|
| B1 | 3 | A coding guideline exists, but it is applied differently. Two coders gave different codes for 6 of 20 test invoices. | Not a 4 because the same invoice can get different codes. |
| B2 | 2 | Exceptions on about one invoice in three: missing purchase order, split costs, new supplier. | Not a 3 because exceptions are the normal case, not the edge case. |
| B3 | 3 | The chart of accounts changes about twice a year. Guideline updates are sent by email. | Not a 4 because changes are not versioned. |

Dimension score: 2.7

### C. Systems and integration

| # | Score | Evidence | Why not higher or lower |
|---|---|---|---|
| C1 | 4 | The ERP supports scheduled imports and the mailbox can be read by a service account. | Not a 5 because no API for supplier portals exists. |
| C2 | 3 | Invoices move by hand between mailbox, shared folder and ERP: three manual transfers. | Not a 4 because the transfers are frequent. |
| C3 | 4 | The existing platform licence includes document processing. IT security has approved it for internal use. | Not a 5 because production support is not agreed. |

Dimension score: 3.7

### D. Risk and compliance

Scored so that a higher score means lower or better-controlled risk.

| # | Score | Evidence | Why not higher or lower |
|---|---|---|---|
| D1 | 3 | Wrong coding gives wrong cost allocation and VAT errors. Most are caught in review, and payments have a separate approval. | A 3 because errors are moderately costly and mostly internal. |
| D2 | 4 | Purchase order matching and an approval workflow run before payment. Coding is reviewed above an amount limit. | Not a 5 because low-value invoices are not reviewed. |
| D3 | 3 | Coding changes are logged in the ERP, but corrections agreed by email are not recorded. | Not a 4 because part of the trail sits outside the system. |

Dimension score: 3.3

### E. People and change readiness

| # | Score | Evidence | Why not higher or lower |
|---|---|---|---|
| E1 | 4 | Named owner who knows the exceptions and has time in the project plan. | Not a 5 because time is shared with month-end. |
| E2 | 3 | Sponsor is supportive, but the project has no budget and competes with the close. | Not a 4 because there is no formal priority. |
| E3 | 4 | Interviews: the team finds the volume tedious and wants tools. A past tool change was adopted. | Not a 5 because exceptions make the team cautious about full automation. |

Dimension score: 3.7

### F. Value questions

| # | Score | Evidence | Why not higher or lower |
|---|---|---|---|
| F1 | 5 | About 600 invoices per month, arriving every day. | Highest volume of the ten processes. |
| F2 | 4 | Time log: about 45 hours per month across three people. | Not a 5 because part of the volume is routine and quick. |
| F3 | 4 | About one invoice in eight is recoded after review. | Not a 5 because most corrections are small. |

## Calculation

Dimension scores are rounded to one decimal before weighting, as in `scorecard.py`.

| Item | Calculation | Result |
|---|---|---|
| Readiness | 3.0 x 25% + 2.7 x 25% + 3.7 x 15% + 3.3 x 15% + 3.7 x 20% | 3.22 |
| Value | 5 x 40% + 4 x 35% + 4 x 25% | 4.40 |
| Blocker | Lowest dimension is 2.7, above the 2.0 level | None |
| Weakest dimension | Process stability | 2.7 |
| Quadrant | Value above 3.5, readiness below 3.5 | Fix groundwork |

These results match the P02 row in `outputs/results.csv`.

## What this means

P02 has the highest value in the set, but automating it now would automate the exceptions. The two lowest questions are A2 (inconsistent invoice formats) and B2 (one invoice in three is an exception). Both are about the process, not the technology.

Readiness is 3.22, and the threshold is 3.5. Raising only process stability to 3.5 gives about 3.42, which is not enough. Raising both data quality and process stability to 3.5, with the others unchanged, gives about 3.54. So the groundwork must cover both.

## Groundwork that would move the score

- Move invoices to one intake channel and ask the top 15 suppliers for a standard format (raises A2).
- Write a coding rules table by supplier and cost type, with a version number (raises B1 and B3).
- Classify exceptions into a short list and agree a handling rule for each (raises B2).
- Record coding corrections in the ERP, not in email (raises D3).
- Re-score after the changes and pilot if readiness reaches 3.5.

## What this example shows

- A high-value process can still be the wrong one to automate first.
- The score points to the specific questions that hold it back.
- The roadmap puts P02 in groundwork in Phase 1 and pilots it in Phase 2, if the re-score allows.
