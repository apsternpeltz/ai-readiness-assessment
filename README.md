# AI Readiness Assessment: Finance Operations

A practical framework for assessing whether a finance operations function is ready to adopt AI and automation, with a worked example and a prioritised roadmap.

> Status: work in progress. The example uses synthetic data only. No real company or client data is included.

## The question

Which finance processes are ready for AI and automation today, which need groundwork first, and in what order should they be tackled?

## Why this matters

Many AI initiatives stall because the process, data or people are not ready, not because the technology fails. A short, structured assessment helps a team pick use cases that can actually reach production and be adopted.

## Framework

Each process is scored from 1 (not ready) to 5 (fully ready) on five dimensions.

| Dimension | Weight | What it asks |
|---|---|---|
| Data quality and availability | 25% | Is the data accurate, structured, accessible and documented? |
| Process stability | 25% | Is the process standardised and repeatable, or full of exceptions? |
| Systems and integration | 15% | Can the process connect to the tools needed (APIs, exports, Power Platform)? |
| Risk and compliance | 15% | What are the control, audit and regulatory requirements? How costly is an error? |
| People and change readiness | 20% | Is there an owner, sponsor, skills and appetite to adopt the change? |

The overall readiness score is a weighted average. Any dimension scoring 2.0 or lower is flagged as a blocker. Weights and thresholds are initial assumptions, not industry standards. They are documented in `framework/scoring.md` and can be changed in `analysis/scorecard.py`.

Processes are also scored on value (volume 40%, effort 35%, error rate 25%), so they can be placed on a value versus readiness matrix with a threshold of 3.5 on each axis:

- High value and high readiness: start here.
- High value and low readiness: fix the groundwork first.
- Low value and high readiness: quick wins if cheap.
- Low value and low readiness: deprioritise.

## How data gets in

The questionnaire in `framework/questionnaire.md` has 18 questions (A1 to F3). The assessor scores each from 1 to 5 and records the evidence. The scores go into `data/processes.csv`, one row per process.

Three full assessments show what good evidence looks like. Each score has its evidence, a note on why it is not one point higher or lower, and the calculation:

- [`framework/worked-example-p01.md`](framework/worked-example-p01.md): a process that is ready for a pilot (Start here).
- [`framework/worked-example-p02.md`](framework/worked-example-p02.md): a high-value process that needs groundwork first (Fix groundwork).
- [`framework/worked-example-p10.md`](framework/worked-example-p10.md): a process that looks like a quick win but has a risk blocker.

The scoring workbook `data/scoring_template.xlsx` makes this easier. It has an Input sheet with 1 to 5 dropdowns and question hints, and a Results sheet that calculates the scores live. To feed the script, save the Input sheet as CSV UTF-8 over `data/processes.csv`.

The sample data is synthetic: all scores and evidence notes were written for illustration.

## Worked example

Ten synthetic finance operations processes, scored and placed on the matrix.

![Value versus readiness matrix](outputs/matrix.png)

| Quadrant | Processes |
|---|---|
| Start here | Monthly management fee calculation (P01), Bank reconciliation (P03) |
| Fix groundwork | Invoice intake and coding (P02), Portfolio-to-ledger reconciliation (P04), Month-end reporting pack (P05) |
| Quick win | Expense accrual and prepayment schedules (P06), Payment approval and release (P10) |
| Deprioritise | Regulatory and investor reporting (P07), Vendor master data maintenance (P08), Ad hoc management data requests (P09) |

Four processes carry blockers (P07, P08, P09, P10). P10 is a quick win on the numbers, but its risk score is 1.7, so any automation should add checks around payments and keep human approval.

## Sensitivity check

Because the weights and the 3.5 threshold are assumptions, `analysis/sensitivity.py` re-classifies every process under nine alternative settings (different thresholds, and equal, data-heavy, risk-heavy and people-heavy weights). In the synthetic example, 4 of 10 processes keep the same quadrant in every scenario. The two "Start here" processes change only if the threshold rises to 4.0, while payment approval (P10) is the most sensitive. Results are in [`outputs/sensitivity.md`](outputs/sensitivity.md).

## Roadmap and summary

The results are turned into a three-phase plan in [`outputs/roadmap.md`](outputs/roadmap.md): pilot P01 and P03 first, start groundwork on P04 and P02, scale in phase 2, and reassess the blocked processes in phase 3.

A client-style executive summary is in [`summary/one-pager.md`](summary/one-pager.md).

## Run it

```
pip install pandas matplotlib
python analysis/scorecard.py
python analysis/sensitivity.py
```

The first script reads `data/processes.csv` (comma or semicolon separated) and writes `outputs/results.csv`, `outputs/matrix.png` and `outputs/matrix.svg`. The second writes `outputs/sensitivity.csv` and `outputs/sensitivity.md`.

## Repo structure

```
ai-readiness-assessment/
  README.md
  framework/
    scoring.md          # dimensions, scales, weights
    questionnaire.md    # questions used to score each dimension
    worked-example-p01.md  # full P01 assessment with evidence per question
    worked-example-p02.md  # full P02 assessment with evidence per question
    worked-example-p10.md  # full P10 assessment with evidence per question
  data/
    processes.csv       # synthetic process inventory and scores
    scoring_template.xlsx  # Excel input and live scoring workbook
  analysis/
    scorecard.py        # calculates scores and builds the matrix
    sensitivity.py      # tests how stable results are to weights and thresholds
  outputs/
    results.csv         # calculated scores and quadrants
    matrix.png          # value vs readiness chart
    matrix.svg
    sensitivity.md      # sensitivity check results
    roadmap.md          # phased recommendations
  summary/
    one-pager.md        # client-style executive summary
```

## Limitations

Scores are judgement-based and depend on the quality of the evidence. The example is illustrative and uses synthetic data, so its results are not benchmarks.

## Author

Andreas Stern-Peltz. See the [portfolio](https://apsternpeltz.github.io).
