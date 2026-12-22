#!/usr/bin/env python3
"""Regenerate named paper figures from curated sources; no live services needed."""

import argparse
import json
import re
from collections import Counter
from itertools import product
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Patch, PathPatch, Rectangle
from matplotlib.path import Path as MplPath
from performance import load_rows, save_heatmap
from validate_data import DATA, DOMAINS, ROOT, SCORE_FIELDS, read, score, validate

ML_ALGORITHM_TYPES = {
    "BiLSTM": "Deep Learning",
    "BirdNET": "Deep Learning",
    "CNN": "Deep Learning",
    "DCNN": "Deep Learning",
    "DT": "Traditional ML",
    "DenseNet121": "Deep Learning",
    "DenseNet169": "Deep Learning",
    "DenseNet201": "Deep Learning",
    "EfficientNet-B2": "Deep Learning",
    "GNB": "Traditional ML",
    "InceptionResNetV2": "Deep Learning",
    "InceptionV3": "Deep Learning",
    "KNN": "Traditional ML",
    "LDA": "Traditional ML",
    "LR": "Traditional ML",
    "LSTM": "Deep Learning",
    "MLP": "Traditional ML",
    "MobileNetV1": "Deep Learning",
    "MobileNetV2": "Deep Learning",
    "RF": "Traditional ML",
    "RNN": "Deep Learning",
    "ResNet": "Deep Learning",
    "ResNet101": "Deep Learning",
    "ResNet101V2": "Deep Learning",
    "ResNet152V2": "Deep Learning",
    "ResNet18": "Deep Learning",
    "ResNet22": "Deep Learning",
    "ResNet50": "Deep Learning",
    "ResNet50V2": "Deep Learning",
    "SVM": "Traditional ML",
    "VGG16": "Deep Learning",
    "VGGish": "Deep Learning",
    "WideResNet28-2": "Deep Learning",
    "XGB": "Traditional ML",
    "Xception": "Deep Learning",
}

ALGORITHM_FAMILY_MAPPING = {
    "BiLSTM": "LSTM",
    "BirdNET": "BirdNET",
    "CNN": "Basic CNN",
    "DCNN": "Basic CNN",
    "DT": "Tree-based",
    "DenseNet121": "DenseNet",
    "DenseNet169": "DenseNet",
    "DenseNet201": "DenseNet",
    "EfficientNet-B2": "Other - DL",
    "GNB": "Other - TML",
    "InceptionResNetV2": "Inception",
    "InceptionV3": "Inception",
    "KNN": "Other - TML",
    "LDA": "Linear",
    "LR": "Linear",
    "LSTM": "LSTM",
    "MLP": "MLP",
    "MobileNetV1": "MobileNet",
    "MobileNetV2": "MobileNet",
    "RF": "Tree-based",
    "RNN": "Basic RNN",
    "ResNet": "ResNet",
    "ResNet101": "ResNet",
    "ResNet101V2": "ResNet",
    "ResNet152V2": "ResNet",
    "ResNet18": "ResNet",
    "ResNet22": "ResNet",
    "ResNet50": "ResNet",
    "ResNet50V2": "ResNet",
    "SVM": "Other - TML",
    "VGG16": "VGG",
    "VGGish": "VGG",
    "WideResNet28-2": "ResNet",
    "XGB": "Tree-based",
    "Xception": "Other - DL",
}


def labels(value):
    return [
        s.strip() for s in re.split(r"[;,]", value) if s.strip() and s.strip() != "N/A"
    ]


def save(fig, out, stem):
    out.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(
            out / f"{stem}.{ext}", dpi=350, bbox_inches="tight", facecolor="white"
        )
    return fig


def alluvial(
    paths,
    headings,
    *,
    colors=None,
    color_layer=None,
    node_colors=None,
    ordered=None,
    ylabel=None,
):
    """Render a three-stage flow; each input tuple contributes its supplied count."""
    layers = len(headings)
    counts = [Counter() for _ in headings]
    for path, n in paths.items():
        for i, label in enumerate(path):
            counts[i][label] += n
    total = sum(paths.values())
    if not total:
        raise ValueError("No valid paths to plot")
    fig, ax = plt.subplots(figsize=(13, 6))
    x = [0.04, 0.50, 0.96]
    width = 0.035
    gap = total * 0.012
    full = total + gap * max(len(c) - 1 for c in counts)
    positions = []
    for i, col in enumerate(counts):
        names = sorted(col)
        if ordered and ordered[i]:
            names = sorted(
                col,
                key=lambda a: (
                    ordered[i].index(a) if a in ordered[i] else len(ordered[i]),
                    a,
                ),
            )
        y = (full + total + gap * (len(names) - 1)) / 2
        pos = {}
        for name in names:
            pos[name] = (y - col[name], y)
            y -= col[name] + gap
        positions.append(pos)
    # Allocate the two ends of each ribbon independently for each node.
    for i in range(layers - 1):
        links = Counter()
        for path, n in paths.items():
            color_key = path[color_layer] if color_layer is not None else None
            links[(path[i], path[i + 1], color_key)] += n
        left = {k: v[1] for k, v in positions[i].items()}
        right = {k: v[1] for k, v in positions[i + 1].items()}
        for (a, b, color_key), n in sorted(
            links.items(),
            key=lambda item: (
                -positions[i][item[0][0]][1],
                -positions[i + 1][item[0][1]][1],
                str(item[0][2]),
            ),
        ):
            t1, t2 = left[a], right[b]
            left[a] -= n
            right[b] -= n
            x1, x2 = x[i] + width / 2, x[i + 1] - width / 2
            mid = (x1 + x2) / 2
            verts = [
                (x1, t1),
                (mid, t1),
                (mid, t2),
                (x2, t2),
                (x2, t2 - n),
                (mid, t2 - n),
                (mid, t1 - n),
                (x1, t1 - n),
                (x1, t1),
            ]
            codes = [
                MplPath.MOVETO,
                MplPath.CURVE4,
                MplPath.CURVE4,
                MplPath.CURVE4,
                MplPath.LINETO,
                MplPath.CURVE4,
                MplPath.CURVE4,
                MplPath.CURVE4,
                MplPath.CLOSEPOLY,
            ]
            ax.add_patch(
                PathPatch(
                    MplPath(verts, codes),
                    facecolor=(colors or {}).get(color_key, "#a8a8a8"),
                    alpha=0.58,
                    edgecolor="none",
                )
            )
    for i, col in enumerate(positions):
        for name, (bottom, top) in col.items():
            fill = (node_colors or {}).get((i, name), "#87c9df")
            ax.add_patch(
                Rectangle(
                    (x[i] - width / 2, bottom),
                    width,
                    top - bottom,
                    facecolor=fill,
                    edgecolor="#555555",
                    linewidth=0.5,
                )
            )
            ax.text(
                x[i] + (0.025 if i != 2 else -0.025),
                (bottom + top) / 2,
                name,
                ha="left" if i != 2 else "right",
                va="center",
                fontsize=9,
                bbox=dict(facecolor="white", alpha=0.72, edgecolor="none", pad=0.3),
            )
        ax.text(x[i], -full * 0.035, headings[i], ha="center", va="top", fontsize=11)
    ax.set_xlim(-0.015, 1.015)
    ax.set_ylim(-full * 0.09, full * 1.03)
    ax.set_xticks([])
    if ylabel:
        ax.set_ylabel(ylabel)
        ax.spines[["top", "right", "bottom"]].set_visible(False)
    else:
        ax.set_axis_off()
    if colors:
        ax.legend(
            handles=[Patch(facecolor=c, label=k) for k, c in colors.items()],
            loc="upper left",
            bbox_to_anchor=(1, 1),
            frameon=False,
        )
    return fig


def methods_flows(rows):
    triples = set()
    for r in rows:
        for alg, taxon in product(
            labels(r["ML Algorithm Specific"]), labels(r["Taxa Order"])
        ):
            if alg not in ML_ALGORITHM_TYPES or alg not in ALGORITHM_FAMILY_MAPPING:
                raise ValueError(f"Unmapped algorithm: {alg}")
            triples.add(
                (r["id"], ML_ALGORITHM_TYPES[alg], taxon, ALGORITHM_FAMILY_MAPPING[alg])
            )
    return Counter(t[1:] for t in triples)


def features_flows(rows):
    triples = set()
    for r in rows:
        for prep, rep, category in product(
            labels(r["Preprocessing Methods"]),
            labels(r["Data Representation"]),
            labels(r["ML Algorithm Category"]),
        ):
            triples.add((r["id"], prep, rep, category))
    return Counter(t[1:] for t in triples)


def quality_boxplot(rows):
    values = [
        [sum(score(r[f]) for f in fields) / (2 * len(fields)) for r in rows]
        for fields, _ in DOMAINS
    ]
    values.append([sum(score(r[f]) for f in SCORE_FIELDS) / 26 for r in rows])
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.boxplot(
        values,
        patch_artist=True,
        widths=0.42,
        boxprops=dict(facecolor="#a0b2b4", edgecolor="#0e3c41"),
        medianprops=dict(color="#0e3c41"),
        whiskerprops=dict(color="#0e3c41"),
        capprops=dict(color="#0e3c41"),
    )
    ax.set_xticks(
        range(1, 6),
        [
            "Data quality",
            "Method practices",
            "Transparency",
            "Research completeness",
            "Total score",
        ],
    )
    ax.set_ylabel("Score")
    ax.set_xlabel("Score category")
    ax.set_ylim(0.2, 1.04)
    ax.grid(color="#dddddd")
    ax.set_axisbelow(True)
    fig.tight_layout()
    return fig


def prisma(counts):
    c = counts
    assert c["wos"] + c["pubmed"] == c["identified"]
    assert c["identified"] - c["duplicates"] - c["non_english"] == c["screened"]
    assert c["screened"] - c["title_abstract_excluded"] == c["sought"]
    assert c["sought"] - c["not_retrieved"] == c["assessed"]
    assert c["assessed"] - sum(c["full_text_excluded"].values()) == c["included"]
    assert len(read(DATA / "included_studies.csv")) == c["included"]
    fig, ax = plt.subplots(figsize=(10, 9))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")

    def box(x, y, w, h, body, shade="white"):
        ax.add_patch(
            FancyBboxPatch(
                (x, y),
                w,
                h,
                boxstyle="round,pad=.03,rounding_size=.08",
                facecolor=shade,
                edgecolor="#333",
                linewidth=1.1,
            )
        )
        ax.text(
            x + w / 2,
            y + h / 2,
            body,
            ha="center",
            va="center",
            fontsize=10,
            linespacing=1.4,
        )

    def arrow(a, b):
        ax.annotate(
            "", xy=b, xytext=a, arrowprops=dict(arrowstyle="->", color="#333", lw=1.1)
        )

    box(0.6, 9.3, 9, 0.48, "Identification of studies via databases", "#e7e7e7")
    left = [
        (
            8.05,
            1.0,
            f"Records identified (n = {c['identified']:,})\nWeb of Science (n = {c['wos']:,})\nPubMed (n = {c['pubmed']})",
        ),
        (6.6, 0.8, f"Records screened (n = {c['screened']:,})"),
        (5.2, 0.8, f"Reports sought for retrieval\n(n = {c['sought']})"),
        (3.3, 0.8, f"Reports assessed for eligibility\n(n = {c['assessed']})"),
        (0.65, 0.8, f"Studies included in review\n(n = {c['included']})"),
    ]
    for y, h, body in left:
        box(0.6, y, 3.8, h, body)
    for (y, _h, _), (ny, nh, _) in zip(left, left[1:], strict=False):
        arrow((2.5, y), (2.5, ny + nh))
    right = [
        (
            8.05,
            1.0,
            f"Removed before screening (n = {c['duplicates'] + c['non_english']})\nDuplicates (n = {c['duplicates']})\nNon-English (n = {c['non_english']})",
        ),
        (6.6, 0.8, f"Records excluded (n = {c['title_abstract_excluded']:,})"),
        (5.2, 0.8, f"Reports not retrieved (n = {c['not_retrieved']})"),
        (
            2.65,
            2.1,
            f"Full-text reports excluded (n = {sum(c['full_text_excluded'].values())})\n"
            + "\n".join(f"{k} (n = {v})" for k, v in c["full_text_excluded"].items()),
        ),
    ]
    for (y, h, body), (ly, lh, _) in zip(right, left, strict=False):
        box(5.2, y, 4.4, h, body)
        arrow((4.4, ly + lh / 2), (5.2, ly + lh / 2))
    return fig


def coverage_figure(path):
    """Use the original comprehensive species list, including species with no model."""
    rows = read(path)
    if not rows or not {
        "species",
        "order",
        "zoonotic_relevance",
        "model_evidence",
    } <= set(rows[0]):
        raise ValueError(
            "Figure 2 input must contain species, order, zoonotic_relevance, model_evidence"
        )
    if len({r["species"].strip() for r in rows}) != len(rows):
        raise ValueError("Figure 2 requires one row per distinct species")
    for r in rows:
        if (
            not r["species"].strip()
            or not r["order"].strip()
            or r["zoonotic_relevance"] not in {"Reservoir", "Unclear/Unknown"}
            or r["model_evidence"] not in {"Model published", "No model published"}
        ):
            raise ValueError(f"Invalid coverage source entry: {r['species']}")
    paths = Counter(
        (r["order"], r["zoonotic_relevance"], r["model_evidence"]) for r in rows
    )
    return alluvial(
        paths,
        ["Order", "Zoonotic relevance", "Model evidence"],
        colors={"Model published": "#e8796b", "No model published": "#46b8c2"},
        color_layer=2,
        ordered=[
            [
                "Artiodactyla",
                "Carnivora",
                "Chiroptera",
                "Non-Human Primates",
                "Rodentia",
                "Scandentia",
            ],
            ["Reservoir", "Unclear/Unknown"],
            ["Model published", "No model published"],
        ],
        node_colors={(i, k): "white" for i in range(3) for p in paths for k in [p[i]]},
        ylabel="Number of species",
    )


def generate(out, coverage=None):
    errors, _, _ = validate()
    if errors:
        raise ValueError("; ".join(errors))
    out = Path(out)
    rows = read(DATA / "study_extraction.csv")
    methods = methods_flows(rows)
    node_colors = {(0, "Deep Learning"): "#440154", (0, "Traditional ML"): "#fde725"}
    for cat, _, family in methods:
        node_colors[(2, family)] = node_colors[(0, cat)]
    fig = alluvial(
        methods,
        ["ML category", "Taxonomic order", "Algorithm family"],
        node_colors=node_colors,
    )
    save(fig, out, "supplementary_E1_methods")
    plt.close(fig)
    fig = alluvial(
        features_flows(rows), ["Preprocessing", "Data representation", "ML category"]
    )
    save(fig, out, "supplementary_E2_features")
    plt.close(fig)
    fig = quality_boxplot(read(DATA / "quality_assessment.csv"))
    save(fig, out, "supplementary_F_quality")
    plt.close(fig)
    fig, _ = save_heatmap(load_rows(), out)
    plt.close(fig)
    fig = prisma(json.loads((DATA / "prisma_counts.json").read_text()))
    save(fig, out, "supplementary_D_prisma")
    plt.close(fig)
    if coverage:
        fig = coverage_figure(coverage)
        save(fig, out, "figure_2_species_coverage")
        plt.close(fig)
    else:
        print(
            "Figure 2 skipped: original comprehensive species list is required (--coverage-csv)."
        )
    print(f"Named figures saved to {out}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "results/figures/paper")
    parser.add_argument(
        "--coverage-csv",
        type=Path,
        help="Complete original Figure 2 species-level source CSV",
    )
    args = parser.parse_args()
    generate(args.output, args.coverage_csv)
