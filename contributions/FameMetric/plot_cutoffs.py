"""Render a two-cutoff follower concentration chart from an aggregate CSV."""
import argparse
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

PLATFORMS = ["instagram", "x", "facebook"]
LABELS = ["Instagram", "X", "Facebook"]


def render(csv_path: Path, output: Path) -> None:
    with csv_path.open(encoding="utf-8-sig", newline="") as stream:
        records = list(csv.DictReader(stream))

    fig, axes = plt.subplots(1, 2, sharex=True, sharey=True, figsize=(10, 4.4))
    sections = (
        ("Leading 1,000 accounts", "fixed-rows", "#345b9e"),
        ("Leading 1% of accounts", "top-1-percent", "#106a64"),
    )
    for ax, (heading, cutoff, color) in zip(axes, sections):
        for index, (platform, label) in enumerate(zip(PLATFORMS, LABELS)):
            row, = [
                item for item in records
                if item["platform"] == platform and item["cutoff"] == cutoff
                and (cutoff != "fixed-rows" or item["leading_rows"] == "1000")
            ]
            share = 100 * int(row["leading_followers"]) / int(row["archive_followers"])
            ax.barh(index, share, color=color, height=0.42, zorder=3)
            ax.text(share + 0.7, index, f"{share:.1f}%", va="center", fontsize=11)
            ax.text(0.2, index - 0.33, f'{label} · {int(row["leading_rows"]):,} accounts',
                    fontsize=9, va="center", color="#273544")
        ax.set_title(heading, fontweight="bold", loc="left", pad=9)
        ax.spines[:].set_visible(False)
        ax.tick_params(axis="both", length=0, labelleft=False, pad=6)
        ax.set_xticks([0, 10, 20, 30, 40, 50], labels=["0%", "10%", "20%", "30%", "40%", "50%"])
        ax.set_xlim(0, 50)
        ax.set_ylim(2.49, -0.57)
        ax.grid(axis="x", color="#d7dce2", zorder=0)

    fig.suptitle("Same follower archive, different cutoff", x=0.07, y=0.94,
                 ha="left", fontsize=21, fontweight="bold")
    fig.text(0.07, 0.85, "Share of summed follower counts within each measured archive",
             fontsize=11, color="#273544")
    fig.text(0.07, 0.09, "November 2026 UTC snapshots. Archive sizes: Instagram 47,921; X and Facebook 100,000 each.",
             fontsize=9)
    fig.text(0.07, 0.043, "Source: FameMetric aggregate export. Account-follower counts may include the same people.",
             fontsize=9)
    fig.subplots_adjust(left=0.07, right=0.95, top=0.77, bottom=0.19, wspace=0.12)
    fig.savefig(output, dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    render(args.csv, args.output)
