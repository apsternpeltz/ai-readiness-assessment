# Questionnaire

Use this questionnaire to score one process at a time. Score every question from 1 to 5 using the anchors in `scoring.md`. Write down the evidence for each answer, such as a document, a sample, a system, or a person you spoke to. If you cannot find evidence, score conservatively and mark the answer as an assumption.

## Process information

- Process name:
- Owner:
- Function and team:
- Frequency (daily, weekly, monthly):
- Systems and tools used:
- Date of assessment and assessor:

## A. Data quality and availability

| # | Question | Evidence to look for |
|---|---|---|
| A1 | How complete and accurate is the input data? | Error logs, rejected records, sample checks |
| A2 | How structured and consistent is the data (formats, definitions, identifiers)? | Data dictionary, sample files from several months |
| A3 | Can the data be accessed when needed, with permission and without manual retyping? | Access rights, export options, data location |

## B. Process stability

| # | Question | Evidence to look for |
|---|---|---|
| B1 | Is the process documented and followed the same way by everyone? | Procedure documents, comparison of how two people run it |
| B2 | How often do exceptions or special cases occur? | Count of exceptions in a recent period |
| B3 | How stable are the rules and inputs over time? | Change history, number of rule changes in the last year |

## C. Systems and integration

| # | Question | Evidence to look for |
|---|---|---|
| C1 | Do the source systems offer exports, APIs or connectors? | System documentation, IT confirmation |
| C2 | How many manual transfers happen between systems? | Process map, number of copy and paste steps |
| C3 | Can a new solution run in the existing environment (licences, security, support)? | IT policy, available platforms such as Power Platform |

## D. Risk and compliance

Score higher when risk is lower or well controlled.

| # | Question | Evidence to look for |
|---|---|---|
| D1 | How costly or severe would an error be (financial, regulatory, reputational)? | Past incidents, materiality thresholds |
| D2 | Are controls clear, and could they be preserved or improved if the process is automated? | Control descriptions, audit findings |
| D3 | Is an audit trail available, and could decisions be explained? | Logs, approval records, regulatory requirements |

## E. People and change readiness

| # | Question | Evidence to look for |
|---|---|---|
| E1 | Is there a named process owner with time to support the change? | Role description, interview |
| E2 | Is there a sponsor who will remove blockers and fund the work? | Sponsor name, budget or priority statement |
| E3 | Do the users have the skills and willingness to adopt the new way of working? | Interviews, training history, attitude to past changes |

## F. Value questions

| # | Question | Evidence to look for |
|---|---|---|
| F1 | How often is the process run and how large is the volume? | Transaction counts, calendar |
| F2 | How many hours and people does one run take? | Time log, interviews |
| F3 | How often are errors found and corrected? | Rework log, number of corrections |

## Scoring sheet

| Item | Score (1 to 5) | Evidence or assumption |
|---|---|---|
| A1, A2, A3 | | |
| B1, B2, B3 | | |
| C1, C2, C3 | | |
| D1, D2, D3 | | |
| E1, E2, E3 | | |
| F1, F2, F3 | | |

Calculate the dimension scores, readiness score, value score and quadrant using `scoring.md`, or run `analysis/scorecard.py` once the scores are entered in `data/processes.csv`.
