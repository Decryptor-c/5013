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
        row["Rsum"] = float(row["Rsum"])
    return rows


def plot_rsum(rows):
    labels = [f'{r["method"]}\nr={r["ratio"]:g}' for r in rows]
    values = [r["Rsum"] for r in rows]
    colors = {"none": "#4b5563", "tome": "#2563eb", "pitome": "#dc2626"}

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(labels, values, color=[colors[r["method"]] for r in rows])
    ax.set_ylabel("Rsum")
    ax.set_ylim(550, 575)
    ax.set_title("Flickr30k BLIP retrieval Rsum")
    ax.grid(True, axis="y", alpha=0.25)
    for i, value in enumerate(values):
        ax.text(i, value + 0.35, f"{value:.2f}", ha="center", fontsize=9)
    fig.tight_layout()
    fig.savefig(FIGURES / "itr_rsum.png", dpi=180)
    plt.close(fig)


def main():
    FIGURES.mkdir(exist_ok=True)
    rows = load_rows()
    plot_rsum(rows)
    print(FIGURES / "itr_rsum.png")


if __name__ == "__main__":
    main()
