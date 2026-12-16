"""Test how stable the quadrant results are when weights and thresholds change.

Run from the repository root:  python analysis/sensitivity.py
Inputs:  data/processes.csv
Outputs: outputs/sensitivity.csv, outputs/sensitivity.md
"""
import pandas as pd

from scorecard import BLOCKER_LEVEL, DATA, OUT, READINESS_WEIGHTS, THRESHOLD, VALUE_WEIGHTS, score

# Each scenario changes one thing against the baseline. All are illustrative assumptions.
SCENARIOS = {
    "baseline": {},
    "threshold_3.0": {"threshold": 3.0},
    "threshold_3.25": {"threshold": 3.25},
    "threshold_3.75": {"threshold": 3.75},
    "threshold_4.0": {"threshold": 4.0},
    "equal_readiness_weights": {"readiness": dict.fromkeys(READINESS_WEIGHTS, 0.20)},
    "data_heavy": {"readiness": {"data_quality": 0.35, "process_stability": 0.25,
                                 "systems": 0.10, "risk": 0.10, "people": 0.20}},
    "risk_heavy": {"readiness": {"data_quality": 0.20, "process_stability": 0.20,
                                 "systems": 0.10, "risk": 0.30, "people": 0.20}},
    "people_heavy": {"readiness": {"data_quality": 0.20, "process_stability": 0.20,
                                   "systems": 0.15, "risk": 0.15, "people": 0.30}},
    "equal_value_weights": {"value": {"F1": 1 / 3, "F2": 1 / 3, "F3": 1 / 3}},
}


def classify(readiness: float, value: float, threshold: float) -> str:
    high_r, high_v = readiness >= threshold, value >= threshold
    if high_r and high_v:
        return "Start here"
    if high_v:
        return "Fix groundwork"
    if high_r:
        return "Quick win"
    return "Deprioritise"


def run_scenario(scored: pd.DataFrame, changes: dict) -> pd.Series:
    r_w = changes.get("readiness", READINESS_WEIGHTS)
    v_w = changes.get("value", VALUE_WEIGHTS)
    threshold = changes.get("threshold", THRESHOLD)
    readiness = sum(scored[d] * w for d, w in r_w.items()).round(2)
    value = sum(scored[i] * w for i, w in v_w.items()).round(2)
    return pd.Series([classify(r, v, threshold) for r, v in zip(readiness, value)],
                     index=scored.index)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    scored = score(pd.read_csv(DATA, sep=None, engine="python", encoding="utf-8-sig"))
    table = scored[["process_id", "process"]].copy()
    for name, changes in SCENARIOS.items():
        table[name] = run_scenario(scored, changes)
    scenario_cols = list(SCENARIOS)
    table["blocker"] = scored["blocker"]
    table["scenarios_changed"] = (table[scenario_cols[1:]]
                                  .ne(table["baseline"], axis=0).sum(axis=1))
    table["stable"] = table["scenarios_changed"] == 0
    table.to_csv(OUT / "sensitivity.csv", index=False)

    n = len(SCENARIOS) - 1
    lines = ["# Sensitivity check", "",
             "Each scenario changes one assumption and re-classifies every process. "
             "Based on synthetic data.", "",
             f"{int(table['stable'].sum())} of {len(table)} processes keep the same quadrant "
             f"in all {n} scenarios.", "",
             "| Process | Baseline | Scenarios with a different quadrant | Changed in |",
             "|---|---|---|---|"]
    for _, row in table.sort_values("scenarios_changed", ascending=False).iterrows():
        changed = [c for c in scenario_cols[1:] if row[c] != row["baseline"]]
        lines.append(f"| {row['process_id']} {row['process']} | {row['baseline']} | "
                     f"{len(changed)} of {n} | {', '.join(changed) or '-'} |")
    lines += ["", "Blockers do not depend on the weights or thresholds above: a process is "
              f"flagged whenever a readiness dimension scores {BLOCKER_LEVEL} or lower."]
    (OUT / "sensitivity.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
