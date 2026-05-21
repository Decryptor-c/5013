#!/usr/bin/env python3
import csv
from pathlib import Path

import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "configured_results.csv"
FIGURES = ROOT / "figures"


def load_rows():
    with RESULTS.open(newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        row["ratio"] = float(row["ratio"])
        row["accuracy"] = float(row["accuracy"])
        row["eval_speedup"] = float(row["eval_speedup"])
    return rows


def dataset_rows(rows, dataset):
    return [row for row in rows if row["dataset"] == dataset]


def plot_metric(rows, metric, ylabel, title, output):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4), sharey=True)
    colors = {"tome": "#2563eb", "pitome": "#dc2626"}
    markers = {"tome": "s", "pitome": "^"}

    for ax, dataset in zip(axes, ["sst2", "imdb"]):
        data = dataset_rows(rows, dataset)
        baseline = next(r for r in data if r["method"] == "none" and r["ratio"] == 1.0)
        ax.axhline(
            baseline[metric],
            color="#4b5563",
            linestyle="--",
            linewidth=2,
            label="No compression (r=1.0)",
        )

        for method in ["tome", "pitome"]:
            pts = sorted([r for r in data if r["method"] == method], key=lambda r: r["ratio"])
            if not pts:
                continue
            ax.plot(
                [r["ratio"] for r in pts],
                [r[metric] for r in pts],
                marker=markers[method],
                linewidth=2,
                label=method,
                color=colors[method],
            )

        ax.set_title(dataset.upper())
        ax.set_xlabel("Remaining token ratio")
        ax.grid(True, alpha=0.25)
        ax.set_xticks([0.7, 0.75, 0.8])
        ax.set_xlim(0.68, 0.82)

    axes[0].set_ylabel(ylabel)
    axes[1].legend(loc="best")
    fig.suptitle(title)
    fig.tight_layout()
    fig.savefig(FIGURES / output, dpi=180)
    plt.close(fig)


def main():
    FIGURES.mkdir(exist_ok=True)
    rows = load_rows()
    plot_metric(
        rows,
        "accuracy",
        "Accuracy (%)",
        "Text classification accuracy",
        "tc_accuracy_vs_ratio.png",
    )
    plot_metric(
        rows,
        "eval_speedup",
        "Eval speed-up",
        "Text classification eval speed-up",
        "tc_eval_speedup_vs_ratio.png",
    )
    print(FIGURES / "tc_accuracy_vs_ratio.png")
    print(FIGURES / "tc_eval_speedup_vs_ratio.png")


if __name__ == "__main__":
    main()
