"""Score processes for AI readiness and value, classify them and plot the matrix.

Run from the repository root:  python analysis/scorecard.py
Inputs:  data/processes.csv
Outputs: outputs/results.csv, outputs/matrix.png, outputs/matrix.svg
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processes.csv"
OUT = ROOT / "outputs"

# Weights and thresholds are assumptions, documented in framework/scoring.md
READINESS_WEIGHTS = {
    "data_quality": 0.25,
    "process_stability": 0.25,
    "systems": 0.15,
    "risk": 0.15,
    "people": 0.20,
}
DIMENSION_ITEMS = {
    "data_quality": ["A1", "A2", "A3"],
    "process_stability": ["B1", "B2", "B3"],
    "systems": ["C1", "C2", "C3"],
    "risk": ["D1", "D2", "D3"],
    "people": ["E1", "E2", "E3"],
}
VALUE_WEIGHTS = {"F1": 0.40, "F2": 0.35, "F3": 0.25}
THRESHOLD = 3.5
BLOCKER_LEVEL = 2.0

QUADRANT_COLOURS = {
    "Start here": "#1479d4",
    "Fix groundwork": "#f59e0b",
    "Quick win": "#10b981",
    "Deprioritise": "#9ca3af",
}


def classify(readiness: float, value: float) -> str:
    high_readiness = readiness >= THRESHOLD
    high_value = value >= THRESHOLD
    if high_readiness and high_value:
        return "Start here"
    if high_value:
        return "Fix groundwork"
    if high_readiness:
        return "Quick win"
    return "Deprioritise"


def score(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    for dim, items in DIMENSION_ITEMS.items():
        out[dim] = out[items].mean(axis=1).round(1)
    out["readiness"] = sum(out[d] * w for d, w in READINESS_WEIGHTS.items()).round(2)
    out["value"] = sum(out[i] * w for i, w in VALUE_WEIGHTS.items()).round(2)
    weakest = out[list(DIMENSION_ITEMS)].idxmin(axis=1)
    out["weakest_dimension"] = weakest
    out["blocker"] = out[list(DIMENSION_ITEMS)].min(axis=1) <= BLOCKER_LEVEL
    out["quadrant"] = [classify(r, v) for r, v in zip(out["readiness"], out["value"])]
    return out


def plot(results: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(9, 7))
    ax.axvline(THRESHOLD, color="#cbd5e1", linestyle="--", linewidth=1)
    ax.axhline(THRESHOLD, color="#cbd5e1", linestyle="--", linewidth=1)
    for _, row in results.iterrows():
        ax.scatter(
            row["readiness"], row["value"], s=260,
            color=QUADRANT_COLOURS[row["quadrant"]],
            edgecolor="#ef4444" if row["blocker"] else "white",
            linewidth=2.5 if row["blocker"] else 1.5, zorder=3,
        )
        ax.annotate(row["process_id"], (row["readiness"], row["value"]),
                    ha="center", va="center", color="white", fontsize=8, weight="bold", zorder=4)
    corner = dict(fontsize=10, color="#64748b", weight="bold")
    ax.text(1.05, 4.9, "FIX GROUNDWORK", **corner)
    ax.text(4.95, 4.9, "START HERE", ha="right", **corner)
    ax.text(1.05, 1.1, "DEPRIORITISE", **corner)
    ax.text(4.95, 1.1, "QUICK WIN", ha="right", **corner)
    ax.set_xlim(1, 5)
    ax.set_ylim(1, 5)
    ax.set_xlabel("Readiness score (1 to 5)")
    ax.set_ylabel("Value score (1 to 5)")
    ax.set_title("AI readiness vs value: finance operations (synthetic data)")
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    handles = [plt.Line2D([0], [0], marker="o", linestyle="", markersize=10,
                          color=c, label=q) for q, c in QUADRANT_COLOURS.items()]
    handles.append(plt.Line2D([0], [0], marker="o", linestyle="", markersize=10,
                              markerfacecolor="white", markeredgecolor="#ef4444",
                              markeredgewidth=2, label="Blocker flagged"))
    ax.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, -0.2), ncol=5, frameon=False)
    fig.tight_layout()
    fig.savefig(OUT / "matrix.png", dpi=160, bbox_inches="tight")
    fig.savefig(OUT / "matrix.svg", bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    # sep=None detects comma or semicolon (Excel in some locales saves semicolons)
    results = score(pd.read_csv(DATA, sep=None, engine="python", encoding="utf-8-sig"))
    columns = ["process_id", "process", *DIMENSION_ITEMS, "readiness", "value",
               "weakest_dimension", "blocker", "quadrant"]
    results[columns].sort_values(["quadrant", "readiness"], ascending=[True, False]).to_csv(
        OUT / "results.csv", index=False)
    plot(results)
    print(results[["process_id", "process", "readiness", "value", "blocker", "quadrant"]]
          .to_string(index=False))


if __name__ == "__main__":
    main()
