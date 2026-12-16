# Roadmap: AI and automation in finance operations

This roadmap turns the scores in `results.csv` and the matrix in `matrix.png` into a phased plan. It is based on synthetic data, so it shows how the method works and is not a benchmark. Weights, thresholds and phase lengths are initial assumptions to be tested with a real client.

![Value versus readiness matrix](matrix.png)

## Summary

| Phase | Timing | Focus | Processes |
|---|---|---|---|
| 1 | 0 to 3 months | Pilot the ready, high-value processes. Start groundwork on the biggest gaps. | P01, P03, plus groundwork on P04 and P02 |
| 2 | 3 to 9 months | Scale what worked. Finish groundwork and pilot the next processes. | P02, P04, P05, and P06 if cheap |
| 3 | 9 months and later | Reassess quick wins and deprioritised processes. | P10, P06, P07, P08, P09 |

## Phase 1: pilot and start groundwork (0 to 3 months)

### P01 Monthly management fee calculation (readiness 3.96, value 4.00)

The strongest candidate. Data, stability, systems and people all score 4.0 or higher. The weakest dimension is risk (3.7), so keep the existing controls and add an automated check of inputs against fee schedules, with a reviewer sign-off.

- Pilot: automate input collection and calculation, with a variance check against the prior month.
- Success measures to agree up front: processing time per run, number of corrections, reviewer time.

### P03 Bank reconciliation (readiness 3.88, value 4.40)

High value and ready. Bank feeds are structured and the matching rules are stable. The weakest dimension is process stability (3.7), because exceptions still occur.

- Pilot: rule-based auto-matching, with unmatched items routed to a person.
- Document the exception types first, since they decide how far matching can be automated.

### Groundwork starts: P04 and P02

These have the highest value in the inventory (4.35 and 4.40) but are not ready yet. Start the groundwork now so they can move to Phase 2.

- P04 Portfolio-to-ledger reconciliation (readiness 2.91): the weakest dimension is systems (2.7). Two systems use different identifiers and rely on manual mapping tables. Build and own a maintained mapping table.
- P02 Invoice intake and coding (readiness 3.22): the weakest dimension is process stability (2.7). Many coding exceptions and mixed invoice formats. Standardise intake channels and coding rules.

## Phase 2: scale and fix groundwork (3 to 9 months)

- Extend what worked in P01 and P03 to similar processes, reusing the validation and exception-handling patterns.
- Re-score P04 and P02 after the groundwork. If they reach 3.5 on readiness, pilot them.
- P05 Month-end reporting pack (readiness 3.02, value 3.70): the weakest dimension is systems (2.7), because spreadsheets are linked by hand. Replace manual links with a governed data source before automating the pack. Reviewer commentary stays with people.
- P06 Expense accrual and prepayment schedules (readiness 3.71, value 3.00): a quick win. Do it if it is cheap, for example by reusing tools from the P01 pilot.

## Phase 3: reassess (9 months and later)

### P10 Payment approval and release (readiness 3.55, value 2.80)

The numbers put it in quick win, but risk scores 1.7, which is a blocker. Payments carry fraud and error risk and need segregation of duties. Do not remove human approval. Any automation should add checks around the payment, such as duplicate detection and bank-detail change alerts, and keep the audit trail.

### P07 Regulatory and investor reporting (readiness 2.80, value 2.95)

Blocked by risk (1.7). Errors are costly and the process needs strict sign-off. Consider automating data preparation only, with the audit trail intact, and keep submission and approval with people.

### P08 Vendor master data maintenance (readiness 2.30, value 2.65)

Blocked by people (2.0), because there is no clear owner or sponsor, and records are inconsistent. Appoint an owner and clean the data before any automation. This also supports P02 and P10.

### P09 Ad hoc management data requests (readiness 2.50, value 2.35)

Blocked by process stability (1.3), since every request differs. Low priority. A request intake template and a small library of reusable queries may help more than automation.

## Cross-cutting groundwork

| Theme | Why it matters | Processes affected |
|---|---|---|
| Systems integration and identifier mapping | Weakest dimension for P04, P05 and P06 | P04, P05, P06 |
| Exception handling and documentation | Weakest dimension for P02, P03 and P09 | P02, P03, P09 |
| Controls and audit trail | Blockers on risk | P07, P10 |
| Ownership and sponsorship | Blocker on people | P08 |

## Risks and assumptions

- Scores are judgement-based. In a real engagement each score needs evidence, such as error logs, process maps or interviews.
- A high score on one dimension does not offset a blocker on another.
- Phase timings assume available owners and sponsors. Without them, groundwork takes longer.
- Thresholds (3.5 on each axis) and weights are assumptions. The sensitivity check in `sensitivity.md` shows the Phase 1 picks (P01 and P03) stay in "Start here" unless the threshold rises to 4.0. The quick wins P06 and P10 and the month-end pack P05 are the most sensitive to these assumptions.
- Automation should keep human review for decisions with financial, regulatory or reputational impact.

## Next steps

1. Confirm owners and sponsors for P01 and P03.
2. Collect evidence for the Phase 1 scores and re-run the scorecard.
3. Agree success measures and a baseline for each pilot.
4. Start the mapping-table and intake-standardisation work for P04 and P02.
5. Reassess all scores at the end of Phase 1.
