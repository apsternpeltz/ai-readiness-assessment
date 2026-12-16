# Sensitivity check

Each scenario changes one assumption and re-classifies every process. Based on synthetic data.

4 of 10 processes keep the same quadrant in all 9 scenarios.

| Process | Baseline | Scenarios with a different quadrant | Changed in |
|---|---|---|---|
| P10 Payment approval and release | Quick win | 4 of 9 | threshold_3.75, threshold_4.0, equal_readiness_weights, risk_heavy |
| P06 Expense accrual and prepayment schedules | Quick win | 3 of 9 | threshold_3.0, threshold_3.75, threshold_4.0 |
| P05 Month-end reporting pack | Fix groundwork | 3 of 9 | threshold_3.0, threshold_3.75, threshold_4.0 |
| P01 Monthly management fee calculation | Start here | 1 of 9 | threshold_4.0 |
| P02 Invoice intake and coding | Fix groundwork | 1 of 9 | threshold_3.0 |
| P03 Bank reconciliation | Start here | 1 of 9 | threshold_4.0 |
| P04 Portfolio-to-ledger reconciliation | Fix groundwork | 0 of 9 | - |
| P07 Regulatory and investor reporting | Deprioritise | 0 of 9 | - |
| P08 Vendor master data maintenance | Deprioritise | 0 of 9 | - |
| P09 Ad hoc data requests from management | Deprioritise | 0 of 9 | - |

Blockers do not depend on the weights or thresholds above: a process is flagged whenever a readiness dimension scores 2.0 or lower.
