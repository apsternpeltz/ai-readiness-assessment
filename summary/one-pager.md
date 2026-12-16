# AI readiness assessment: finance operations

Executive summary. Illustrative example based on synthetic data, not a real client.

## Purpose

To identify which of ten finance processes are ready for AI and automation now, which need groundwork first, and in what order to act.

## Approach

Each process was scored from 1 to 5 on five readiness dimensions: data quality (25%), process stability (25%), people and change (20%), systems and integration (15%) and risk and compliance (15%). A separate value score covers volume (40%), effort (35%) and errors or rework (25%). A process is flagged with a blocker if any readiness dimension scores 2.0 or lower. Both axes use a threshold of 3.5. The weights and threshold are initial assumptions, to be tested with the client.

![Value versus readiness matrix](../outputs/matrix.png)

## Findings

| Group | Processes | Meaning |
|---|---|---|
| Start here (2) | Monthly management fee calculation (3.96 readiness, 4.00 value); Bank reconciliation (3.88, 4.40) | High value and ready. Pilot first. |
| Fix groundwork (3) | Invoice intake and coding (3.22, 4.40); Portfolio-to-ledger reconciliation (2.91, 4.35); Month-end reporting pack (3.02, 3.70) | High value, but weak process stability or systems. Fix before automating. |
| Quick win (2) | Expense accruals and prepayments (3.71, 3.00); Payment approval and release (3.55, 2.80) | Ready, lower value. Do only if cheap. Payment approval carries a risk blocker. |
| Deprioritise (3) | Regulatory and investor reporting; Vendor master data; Ad hoc data requests | Low readiness and low value. All three carry blockers. |

Four processes carry blockers: risk for payment approval and regulatory reporting, people for vendor master data, and process stability for ad hoc requests.

## Recommendations

1. Pilot fee calculation and bank reconciliation in the first three months, with agreed baselines for processing time, corrections and reviewer time.
2. Start groundwork on portfolio-to-ledger reconciliation (a maintained identifier mapping) and invoice intake (standardised channels and coding rules).
3. Keep human approval on payments. Add checks around the process, such as duplicate and bank-detail change alerts, rather than removing sign-off.
4. Name an owner and sponsor for vendor master data before any automation.
5. Re-score all processes after phase 1 using evidence from the pilots.

## Caveats

Scores are judgement-based. In a real engagement each score would be backed by evidence such as error logs, process maps and interviews. The results are illustrative and not benchmarks.

See `outputs/roadmap.md` for the full phased plan and `framework/` for the scoring method.
