# Scoring guide

This guide explains how each process is scored for AI readiness and for value, and how the two scores are combined.

## 1. Readiness dimensions

Each dimension is scored from 1 to 5 using the questionnaire in `questionnaire.md`. The dimension score is the average of its three questions, rounded to one decimal. For every dimension, a higher score means more ready.

| Dimension | Weight | Why this weight |
|---|---|---|
| Data quality and availability | 25% | Poor data is the most common reason AI and automation fail. |
| Process stability | 25% | An unstable process cannot be automated reliably. |
| Systems and integration | 15% | Often solvable with tooling, so it is weighted lower. |
| Risk and compliance | 15% | Higher risk means more controls are needed, which lowers readiness. |
| People and change readiness | 20% | Adoption decides whether a solution is actually used. |

Readiness score = sum of (dimension score x weight). Weights can be changed in `analysis/scorecard.py`, and any change should be documented in the results.

### Scale anchors

| Dimension | 1 (not ready) | 3 (partly ready) | 5 (ready) |
|---|---|---|---|
| Data quality and availability | Data is scattered, inconsistent, mostly manual or on paper | Data is mostly digital but needs regular cleaning and has some gaps | Data is complete, structured, validated and accessible when needed |
| Process stability | Steps vary by person, many exceptions, no documentation | Main flow is defined, but exceptions are frequent or handled informally | Standardised, documented, low exception rate, clear rules |
| Systems and integration | Work happens in spreadsheets or email, no export or API | Systems offer exports or limited connectors, some manual transfers | Stable systems with APIs or reliable connectors to the target tools |
| Risk and compliance | Errors are costly or regulated, controls are unclear, no audit trail | Controls exist but would need redesign, errors are moderately costly | Low error impact, clear controls, audit trail can be preserved |
| People and change readiness | No process owner, no sponsor, low skills or strong resistance | Owner exists, sponsor is interested, skills are partly in place | Named owner and sponsor, skills available, team wants the change |

### Blocker rule

If any single dimension scores 2.0 or lower, the process is flagged with a blocker, even if the weighted score is high. The blocker is shown in the roadmap as groundwork that must be done first.

## 2. Value score

Value is scored from 1 to 5 using three questions, averaged with these weights.

| Factor | Weight | 1 | 3 | 5 |
|---|---|---|---|---|
| Volume and frequency | 40% | Rare or small | Monthly or moderate volume | Daily or very high volume |
| Effort and cost | 35% | Under 2 hours per run | 2 to 10 hours per run | Over 10 hours per run or many people involved |
| Error and rework rate | 25% | Rarely wrong | Occasional corrections | Frequent errors or rework |

Value score = sum of (factor score x weight).

## 3. Classification

Use a threshold of 3.5 for both axes.

| Quadrant | Readiness | Value | Action |
|---|---|---|---|
| Start here | 3.5 or higher | 3.5 or higher | Pilot first |
| Fix groundwork | Below 3.5 | 3.5 or higher | Address the weakest dimension, then revisit |
| Quick win | 3.5 or higher | Below 3.5 | Do if cheap and low effort |
| Deprioritise | Below 3.5 | Below 3.5 | Leave for now |

## 4. Roadmap phases

- Phase 1 (0 to 3 months): pilot the Start here processes and begin groundwork on blockers.
- Phase 2 (3 to 9 months): scale proven solutions and tackle the Fix groundwork processes.
- Phase 3 (9 months and later): reassess Quick wins and Deprioritised processes.

## 5. Limitations

Scores are judgement-based. Record the evidence behind every score so another person can reproduce it, and treat the thresholds and weights as assumptions to be tested with the client.
