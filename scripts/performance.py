#!/usr/bin/env python3
"""Reproduce the study-level Supplementary G heatmap and descriptive summaries."""

import argparse
import csv
import math
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parents[1]
METRICS = ["Accuracy", "Precision", "Recall", "Specificity", "F1 Score", "UAR"]
ORDERS = [
    "Primates",
    "Chiroptera",
    "Artiodactyls",
    "Carnivora",
    "Rodentia",
    "Multiple orders",
]
JEANTET = "10.1016/j.ecoinf.2023.102256"
RUAN = "10.1016/j.apacoust.2022.108939"
BATIST = "10.1002/ajp.23599"
MANRIQUEZ = "10.1080/09524622.2024.2354468"
# Cells containing metrics reconstructed from published class-level data.
REVIEW_DERIVED = {
    "9": {"Precision", "Recall", "F1 Score"},
    "12": {"Accuracy", "Precision", "Recall", "Specificity", "F1 Score"},
    "13": {"Precision", "Recall"},
    "17": {"Precision", "Recall", "Specificity", "F1 Score"},
}


def load_rows(path=ROOT / "data/processed/study_extraction.csv"):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    counts = Counter(r["id"] for r in rows)
    seen = Counter()
    for r in rows:
        r["group"] = (
            r["Taxa Order"].strip() if ";" not in r["Taxa Order"] else "Multiple orders"
        )
        seen[r["id"]] += 1
        suffix = f" ({chr(96 + seen[r['id']])})" if counts[r["id"]] > 1 else ""
        r["label"] = f"{r['Authors'].split()[0]} {r['Year']}{suffix}"
        for metric in METRICS:
            value = r[metric].strip()
            if value.lower() in ("", "n/a", "na", "nan"):
                r[metric] = None
            else:
                value = float(value)
                if not 0 <= value <= 1:
                    raise ValueError(
                        f"{r['label']}: {metric} must be a proportion in [0, 1]"
                    )
                r[metric] = 100 * value
    return sorted(
        rows,
        key=lambda r: (
            ORDERS.index(r["group"]) if r["group"] in ORDERS else len(ORDERS),
            r["group"],
            int(r["Year"]),
            r["label"],
        ),
    )


def summary_rows(rows):
    """Dataset-level descriptive summaries; no pooling across classes or metrics."""
    groups = defaultdict(list)
    for row in rows:
        # Multi-order studies are shown only in the study-level figure.
        if row["group"] != "Multiple orders":
            groups[row["group"]].append(row)
    for group in sorted(groups):
        for metric in METRICS:
            values = [r[metric] for r in groups[group] if r[metric] is not None]
            if values:
                yield [
                    group,
                    metric,
                    len(values),
                    round(mean(values), 4),
                    round(stdev(values), 4) if len(values) > 1 else "",
                    round(min(values), 4),
                    round(max(values), 4),
                ]


def write_summary(rows, output):
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(
            [
                "order",
                "metric",
                "n_extraction_entries",
                "mean_percent",
                "sample_sd_percent",
                "min_percent",
                "max_percent",
            ]
        )
        writer.writerows(summary_rows(rows))
    return output


def plot_heatmap(rows):
    import matplotlib.pyplot as plt
    import numpy as np
    from matplotlib.colors import Normalize
    from matplotlib.patches import Rectangle

    values = np.array(
        [[np.nan if r[m] is None else r[m] for m in METRICS] for r in rows]
    )
    finite = values[np.isfinite(values)]
    vmin = min(50, math.floor(finite.min() / 10) * 10) if finite.size else 0
    cmap = plt.get_cmap("Blues").copy()
    cmap.set_bad("#f1f1f1")
    norm = Normalize(vmin=vmin, vmax=100)
    fig, ax = plt.subplots(figsize=(11, max(8, len(rows) * 0.39 + 1.6)))
    fig.subplots_adjust(left=0.35, right=0.90, top=0.94, bottom=0.12)
    image = ax.imshow(values, cmap=cmap, norm=norm, aspect="auto")
    notes = {RUAN: "*"}
    labels = [
        r["label"] + notes.get(r["DOI/Link"].split("doi.org/")[-1].lower(), "")
        for r in rows
    ]
    ax.set_xticks(range(len(METRICS)), METRICS)
    ax.set_yticks(range(len(rows)), labels)
    ax.xaxis.tick_top()
    ax.tick_params(axis="both", length=0, labelsize=10, pad=5)
    for spine in ax.spines.values():
        spine.set_visible(False)
    for i, row in enumerate(values):
        for j, value in enumerate(row):
            ax.add_patch(
                Rectangle(
                    (j - 0.5, i - 0.5),
                    1,
                    1,
                    fill=False,
                    edgecolor="white",
                    linewidth=1.5,
                )
            )
            if np.isnan(value):
                text, color = "–", "#999999"
            else:
                text = f"{value:.2f}".rstrip("0")
                if text.endswith("."):
                    text += "0"
                if METRICS[j] in REVIEW_DERIVED.get(rows[i]["id"], set()):
                    text += "§"
                rgb = cmap(norm(value))[:3]
                color = (
                    "white"
                    if sum(
                        a * b
                        for a, b in zip(rgb, (0.2126, 0.7152, 0.0722), strict=True)
                    )
                    < 0.52
                    else "#151515"
                )
            ax.text(j, i, text, ha="center", va="center", fontsize=9, color=color)
    start = 0
    for end in range(1, len(rows) + 1):
        if end == len(rows) or rows[end]["group"] != rows[start]["group"]:
            ax.text(
                -0.43,
                (start + end - 1) / 2,
                rows[start]["group"],
                transform=ax.get_yaxis_transform(),
                ha="center",
                va="center",
                fontweight="bold",
                fontsize=10,
                clip_on=False,
            )
            if end < len(rows):
                ax.plot(
                    [-0.63, 1],
                    [end - 0.5, end - 0.5],
                    transform=ax.get_yaxis_transform(),
                    color="#222222",
                    linewidth=2.0,
                    solid_capstyle="butt",
                    clip_on=False,
                    zorder=5,
                )
            start = end
    cbar = fig.colorbar(image, ax=ax, shrink=0.60, pad=0.025)
    cbar.set_label("Performance value (%)")
    cbar.outline.set_visible(False)
    fig.text(
        0.04,
        0.072,
        "– Not reported or no comparable aggregate available.  * Manually assisted post-processing.",
        fontsize=9,
    )
    fig.text(
        0.04,
        0.044,
        "§ Review-calculated from published class results/matrices; macro unless accuracy. See metric notes.",
        fontsize=9,
    )
    return fig, ax


def save_heatmap(rows, output):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    fig, ax = plot_heatmap(rows)
    for ext in ("png", "pdf"):
        fig.savefig(
            output / f"supplementary_g_performance_heatmap.{ext}",
            dpi=600,
            bbox_inches="tight",
        )
    return fig, ax


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input", type=Path, default=ROOT / "data/processed/study_extraction.csv"
    )
    parser.add_argument(
        "--output", type=Path, default=ROOT / "results/figures/supplementary_g"
    )
    args = parser.parse_args()
    rows = load_rows(args.input)
    write_summary(rows, args.output / "performance_by_order.csv")
    save_heatmap(rows, args.output)
    print(
        f"Generated Supplementary G from {len(rows)} extraction entries ({len({r['id'] for r in rows})} studies): {args.output}"
    )


if __name__ == "__main__":
    main()
