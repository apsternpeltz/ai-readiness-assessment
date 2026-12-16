# AI Readiness Assessment: Finance Operations

A practical framework for assessing whether a finance operations function is ready to adopt AI and automation, with a worked example and a prioritised roadmap.

> Status: work in progress. The example uses synthetic data only. No real company or client data is included.

## The question

Which finance processes are ready for AI and automation today, which need groundwork first, and in what order should they be tackled?

## Why this matters

Many AI initiatives stall because the process, data or people are not ready, not because the technology fails. A short, structured assessment helps a team pick use cases that can actually reach production and be adopted.

## Framework

Each process is scored from 1 (not ready) to 5 (fully ready) on five dimensions.

| Dimension | What it asks |
|---|---|
| Data quality and availability | Is the data accurate, structured, accessible and documented? |
| Process stability | Is the process standardised and repeatable, or full of exceptions? |
| Systems and integration | Can the process connect to the tools needed (APIs, exports, Power Platform)? |
| Risk and compliance | What are the control, audit and regulatory requirements? How costly is an error? |
| People and change readiness | Is there an owner, sponsor, skills and appetite to adopt the change? |

The overall readiness score is a weighted average. Weights are configurable and documented in `framework/scoring.md`.

Processes are also scored on value (volume, effort, error rate), so they can be placed on a value versus readiness matrix:

- High value and high readiness: start here.
- High value and low readiness: fix the groundwork first.
- Low value and high readiness: quick wins if cheap.
- Low value and low readiness: deprioritise.

## Worked example

A synthetic finance operations function with about 8 to 10 typical processes, for example:

- Monthly fee and expense calculations
- Invoice intake and coding
- Bank and portfolio reconciliations
- Month-end reporting packs
- Data validation and reporting controls

The example produces a scorecard, a value versus readiness matrix and a phased roadmap.

## Planned repo structure

```
ai-readiness-assessment/
  README.md
  framework/
    scoring.md          # dimensions, scales, weights
    questionnaire.md    # questions used to score each dimension
  data/
    processes.csv       # synthetic process inventory and scores
  analysis/
    scorecard.py        # calculates scores and builds the matrix
  outputs/
    matrix.png          # value vs readiness chart
    roadmap.md          # phased recommendations
  summary/
    one-pager.md        # client-style executive summary
```

## Method

1. Define the dimensions, scales and weights.
2. Build a questionnaire so scores are evidence-based and repeatable.
3. Score a synthetic process inventory.
4. Calculate readiness and value scores with Python and visualise the matrix.
5. Turn the results into a prioritised, phased roadmap with risks and next steps.

## Tools

Python (pandas, matplotlib), Markdown, CSV.

## Limitations

Scores are judgement-based and depend on the quality of the evidence. The example is illustrative and uses synthetic data, so its results are not benchmarks.

## Author

Andreas Stern-Peltz. See the [portfolio](https://apsternpeltz.github.io).
