#!/usr/bin/env python3
"""Generate the GROVE supplement figures for the AAAI two-column layout.

Four figures, all recomputed from retained artifacts with no new scorer pass:

  S1  complete-RC against the declared-reference threshold, per reference set.
      Section I already states that the generator ordering is threshold- and
      database-sensitive; drawn as curves, the crossing is visible and the
      operating point can be located on it.

  S2  what the reference gate is actually measuring. A gate pass is either a
      measured identity at or below tau or a completed search that returned no
      hit at all. The two are not the same evidence, and the paper reports only
      their sum.

  S3  the own-target rank distribution behind the two ranking tables. Summary
      statistics at three quantiles hide where each system's mass sits.

  S4  candidate-budget gains and paired effect sizes. The budget sweep shows
      how the three reported policies separate once N > 1; the paired panel
      shows the corresponding N = 3 deltas with bootstrap intervals. These are
      optimization-aligned implementation checks, not independent validation.

Style follows gen_fig_audit_plane.py: pgf/pdflatex so the glyphs are newtx
Type 1 outlines rather than the CID/Identity-H fonts the AAAI author kit
forbids inside embedded graphics, every label at or above 9 pt, family encoded
by colour and by shape or hatch so the figures survive greyscale, and each
figure saved at the exact physical size it is included at.
"""

from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("pgf")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PROCESSED = ROOT / "data" / "processed"

STABILITY = PROCESSED / "grove_rank_stability_final.json"
CENSORING = PROCESSED / "grove_reference_hit_censoring_audit.json"
TARGET_SPEC = PROCESSED / "grove_target_specificity_protrek.csv"
BESTOFN = PROCESSED / "grove_reviewer_bestofn_sweep.json"
PAIRED = PROCESSED / "grove_reviewer_paired_significance.json"
NN_FILES = [
    PROCESSED / "grove_w2_nn_ext.csv",
    PROCESSED / "grove_w2_progen2_nn.csv",
    PROCESSED / "grove_w2_esm3_nn.csv",
    PROCESSED / "grove_esm3_cond_nn.csv",
]

TEXT_WIDTH = 7.0
FIG_WIDTH_MM = 84.14
COLUMN_WIDTH = FIG_WIDTH_MM / 25.4
TAU_MAIN = 0.5

PROBE = "#B34700"
CONDITIONED = "#264653"
CONDITIONED_ALT = "#3E7C8B"
UNCONDITIONED = "#9AA5AC"
UNCONDITIONED_EDGE = "#4E565C"
NOHIT = "#C9CFD4"
MEASURED = "#264653"
FAILED = "#B34700"
GRID = "#D7DCE0"
GUIDE = "#B9C0C6"
TEXT = "#252A2E"
MUTED = "#4E565C"
WHITE = "#FFFFFF"

# label, artifact key, candidate-id prefix, family, colour, marker
SYSTEMS = [
    ("Retrieval", "retrieval", "retrieval", "probe", PROBE, "D"),
    ("CFP-Gen", "cfpgen", "cfpgen", "conditioned", CONDITIONED, "o"),
    ("ESM3 (InterPro)", "esm3_cond", "esm3cond", "conditioned", CONDITIONED_ALT, "^"),
    ("ESM3", "esm3", "esm3", "unconditioned", UNCONDITIONED_EDGE, "s"),
    ("ProGen2", "progen2", "progen2", "unconditioned", "#7C868D", "v"),
    ("ProtGPT2", "protgpt2", "protgpt2", "unconditioned", UNCONDITIONED, "P"),
]


def configure_style() -> None:
    plt.rcParams.update(
        {
            "pgf.texsystem": "pdflatex",
            "pgf.rcfonts": False,
            "pgf.preamble": r"\usepackage{newtxtext,newtxmath}",
            # The AAAI manuscript uses newtx/Times. These explicit fallbacks
            # keep the editable SVG portable without changing the PGF PDF.
            "font.family": "serif",
            "font.serif": ["TeX Gyre Termes", "Times New Roman", "DejaVu Serif"],
            "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
            "svg.fonttype": "none",
            "pdf.fonttype": 42,
            # AAAI: every label inside an illustration must be >= 9 pt.
            "font.size": 9.0,
            "axes.labelsize": 9.0,
            "xtick.labelsize": 9.0,
            "ytick.labelsize": 9.0,
            "legend.fontsize": 9.0,
            "legend.frameon": False,
            "figure.dpi": 300,
            "savefig.dpi": 300,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.linewidth": 0.7,
            "xtick.major.width": 0.7,
            "ytick.major.width": 0.7,
            "lines.linewidth": 1.2,
            "axes.grid": False,
        }
    )


def save(fig: plt.Figure, stem: Path) -> None:
    """Write PDF and a raster preview at the designed physical size.

    bbox_inches is left unset so the PDF media box equals the figure size and
    LaTeX applies a scale factor of exactly 1.0.
    """
    fig.savefig(stem.with_suffix(".svg"))
    fig.savefig(stem.with_suffix(".pdf"))
    fig.savefig(stem.with_suffix(".png"), dpi=600)
    plt.close(fig)


def load_nearest_reference() -> dict[str, list[tuple[bool, float]]]:
    """Per system, one (returned_a_hit, identity) pair per candidate.

    An empty nearest_ref is a completed search that returned no hit. The CSV
    stores identity 0.0 on those rows, which is a fill value and not a measured
    identity, so the hit flag is carried separately.
    """
    by_system: dict[str, list[tuple[bool, float]]] = defaultdict(list)
    seen: set[str] = set()
    for path in NN_FILES:
        with path.open(encoding="utf-8", newline="") as handle:
            for row in csv.DictReader(handle):
                candidate_id = row["cand_id"]
                if candidate_id in seen:
                    continue
                seen.add(candidate_id)
                system = candidate_id.rsplit("_", 1)[0]
                has_hit = bool(row["nearest_ref"].strip())
                identity = float(row["nearest_ref_identity"])
                by_system[system].append((has_hit, identity))
    return by_system


# --------------------------------------------------------------------------
# S1: threshold and reference-set sensitivity
# --------------------------------------------------------------------------


def figure_threshold_sensitivity() -> None:
    with STABILITY.open(encoding="utf-8") as handle:
        artifact = json.load(handle)

    fig = plt.figure(figsize=(TEXT_WIDTH, 2.75))
    left, bottom, height = 0.055, 0.175, 0.735
    width = 0.385
    ax_a = fig.add_axes([left, bottom, width, height])
    ax_b = fig.add_axes([left + width + 0.105, bottom, width, height])

    panels = [
        (ax_a, "PDFBench", "(a) PDFBench reference (6{,}006 seq.)"),
        (ax_b, "Swiss-Prot", "(b) Swiss-Prot reference (575{,}503 seq.)"),
    ]

    y_lo, y_hi = -0.02, 0.85
    # Curve-end labels are spread apart in the vertical, so the offsets have to
    # be computed in points against the drawn panel rather than guessed.
    panel_points = height * fig.get_figheight() * 72.0
    points_per_unit = panel_points / (y_hi - y_lo)
    min_separation = 9.8  # 9 pt type plus leading

    for axis, refset, title in panels:
        block = artifact["reference_sets"][refset]
        thresholds = sorted(float(t) for t in block["thresholds"])
        axis.axvline(
            TAU_MAIN, color=GUIDE, linewidth=0.7, linestyle=(0, (3, 2)), zorder=1
        )
        ends: list[tuple[str, float, str]] = []
        for label, key, _prefix, _family, colour, marker in SYSTEMS:
            values = [
                block["thresholds"][f"{t:g}"]["values"].get(key) for t in thresholds
            ]
            if any(v is None for v in values):
                continue
            axis.plot(
                thresholds,
                values,
                color=colour,
                marker=marker,
                markersize=3.4,
                markeredgewidth=0.7,
                markerfacecolor=WHITE if label == "Retrieval" else colour,
                markeredgecolor=colour,
                zorder=3,
                clip_on=False,
            )
            ends.append((label, values[-1], colour))

        # Several systems converge to within less than one line of type at
        # tau = 0.9. Walk the endpoints from the top and push each label down
        # only as far as clearing its predecessor requires, so a label moves
        # off its own curve end by the smallest amount that keeps the column
        # readable.
        ends.sort(key=lambda item: item[1], reverse=True)
        placed = float("inf")
        for label, value, colour in ends:
            target = value if placed - value >= min_separation / points_per_unit \
                else placed - min_separation / points_per_unit
            target = min(target, value)
            placed = target
            # The full InterPro label is wider than the inter-panel gutter.
            # Anchor it just inside the endpoint so the following axes cannot
            # cover or clip the text.
            inside = label == "ESM3 (InterPro)"
            axis.annotate(
                label,
                xy=(thresholds[-1], value),
                xytext=(
                    -4.0 if inside else 3.0,
                    (target - value) * points_per_unit,
                ),
                textcoords="offset points",
                color=colour,
                fontsize=9.0,
                va="center",
                ha="right" if inside else "left",
                annotation_clip=False,
                bbox=(
                    {
                        "boxstyle": "square,pad=0.05",
                        "facecolor": WHITE,
                        "edgecolor": "none",
                        "alpha": 0.88,
                    }
                    if inside
                    else None
                ),
            )
        axis.set_xlim(0.06, 0.94)
        axis.set_ylim(y_lo, y_hi)
        axis.set_xticks([0.1, 0.3, 0.5, 0.7, 0.9])
        axis.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8])
        axis.set_xlabel(r"declared-reference threshold $\tau$", labelpad=1.5)
        axis.tick_params(length=2.6, pad=1.8, colors=TEXT)
        axis.set_title(title, fontsize=9.0, color=TEXT, pad=4.0, loc="left")
        for spine in ("left", "bottom"):
            axis.spines[spine].set_color(MUTED)
        axis.annotate(
            r"main $\tau$",
            xy=(TAU_MAIN, 0.845),
            xytext=(-2.5, 0.0),
            textcoords="offset points",
            fontsize=9.0,
            color=MUTED,
            ha="right",
            va="top",
        )

    ax_a.set_ylabel("complete RC pass rate", labelpad=2.0)
    save(fig, HERE / "fig_s_threshold_sensitivity")


# --------------------------------------------------------------------------
# S2: what a reference-gate pass is made of
# --------------------------------------------------------------------------


def figure_gate_composition() -> None:
    by_system = load_nearest_reference()

    rows = []
    for label, _key, prefix, _family, _colour, _marker in SYSTEMS:
        records = by_system[prefix]
        n = len(records)
        no_hit = sum(1 for has_hit, _ in records if not has_hit)
        measured = sum(
            1 for has_hit, identity in records if has_hit and identity <= TAU_MAIN
        )
        failed = n - no_hit - measured
        rows.append(
            {
                "label": label,
                "n": n,
                "no_hit": no_hit / n,
                "measured": measured / n,
                "failed": failed / n,
                "no_hit_count": no_hit,
                "gate": (no_hit + measured) / n,
            }
        )

    fig = plt.figure(figsize=(TEXT_WIDTH, 2.80))
    ax_a = fig.add_axes([0.055, 0.245, 0.545, 0.615])
    ax_b = fig.add_axes([0.745, 0.245, 0.235, 0.615])

    positions = np.arange(len(rows))
    no_hit = np.array([r["no_hit"] for r in rows])
    measured = np.array([r["measured"] for r in rows])
    failed = np.array([r["failed"] for r in rows])

    ax_a.bar(
        positions,
        no_hit,
        width=0.62,
        color=NOHIT,
        edgecolor=MUTED,
        linewidth=0.6,
        hatch="////",
        label=r"no returned hit $\rightarrow$ gate pass",
    )
    ax_a.bar(
        positions,
        measured,
        width=0.62,
        bottom=no_hit,
        color=MEASURED,
        edgecolor=MEASURED,
        linewidth=0.6,
        label=r"returned hit, id $\leq\tau$ $\rightarrow$ gate pass",
    )
    ax_a.bar(
        positions,
        failed,
        width=0.62,
        bottom=no_hit + measured,
        color=WHITE,
        edgecolor=FAILED,
        linewidth=0.8,
        label=r"returned hit, id $>\tau$ $\rightarrow$ gate fail",
    )

    for position, row in zip(positions, rows):
        if row["no_hit"] > 0.08:
            ax_a.text(
                position,
                row["no_hit"] / 2.0,
                rf"{row['no_hit'] * 100:.0f}\%",
                ha="center",
                va="center",
                fontsize=9.0,
                color=TEXT,
            )
        ax_a.text(
            position,
            1.025,
            rf"$n={row['n']}$",
            ha="center",
            va="bottom",
            fontsize=9.0,
            color=MUTED,
        )

    ax_a.set_xticks(positions)
    ax_a.set_xticklabels(
        [
            "ESM3\n(InterPro)" if r["label"] == "ESM3 (InterPro)" else r["label"]
            for r in rows
        ]
    )
    ax_a.set_ylim(0.0, 1.0)
    ax_a.set_yticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax_a.set_yticklabels(["0", ".25", ".50", ".75", "1"])
    ax_a.set_ylabel("fraction of candidates", labelpad=2.0)
    ax_a.tick_params(length=2.6, pad=1.8, colors=TEXT)
    ax_a.set_title(
        r"(a) what a declared-reference gate pass is made of ($\tau=0.5$)",
        fontsize=9.0,
        color=TEXT,
        pad=12.0,
        loc="left",
    )
    for spine in ("left", "bottom"):
        ax_a.spines[spine].set_color(MUTED)

    with CENSORING.open(encoding="utf-8") as handle:
        censoring = json.load(handle)

    groups = [
        ("451 diagnostic", censoring["diagnostic_451"]),
        ("CFP-Gen (260)", censoring["cfpgen_260"]),
    ]
    offsets = np.arange(len(groups))
    bar_width = 0.3
    group_counts: dict[str, list[int]] = {}
    for index, (kind, colour, hatch) in enumerate(
        [("no_hit", NOHIT, "////"), ("returned_hit", MEASURED, None)]
    ):
        values = [block[kind]["mean_alignment"] for _, block in groups]
        counts = [block[kind]["n"] for _, block in groups]
        bars = ax_b.bar(
            offsets + (index - 0.5) * bar_width,
            values,
            width=bar_width,
            color=colour,
            edgecolor=MUTED if hatch else colour,
            linewidth=0.6,
            hatch=hatch,
        )
        group_counts[kind] = counts
        for bar, value in zip(bars, values):
            ax_b.text(
                bar.get_x() + bar.get_width() / 2.0,
                value + 0.25,
                f"{value:.1f}",
                ha="center",
                va="bottom",
                fontsize=9.0,
                color=TEXT,
            )

    ax_b.set_xticks(offsets)
    # Per-bar n labels collide at this axes width, so each group carries one
    # "no hit / returned hit" pair on a second line instead.
    ax_b.set_xticklabels(
        [
            f"{name}\n${no} / {hit}$"
            for (name, _), no, hit in zip(
                groups, group_counts["no_hit"], group_counts["returned_hit"]
            )
        ]
    )
    ax_b.tick_params(axis="x", length=0.0, pad=4.0, colors=TEXT)
    ax_b.tick_params(axis="y", length=2.6, pad=1.8, colors=TEXT)
    ax_b.set_ylim(0.0, 12.0)
    ax_b.set_yticks([0, 4, 8, 12])
    ax_b.set_ylabel("mean ProTrek alignment", labelpad=2.0)
    ax_b.set_title(
        "(b) alignment by search outcome",
        fontsize=9.0,
        color=TEXT,
        pad=12.0,
        loc="left",
    )
    for spine in ("left", "bottom"):
        ax_b.spines[spine].set_color(MUTED)

    # One legend for both panels: the fill and hatch carry the same meaning in
    # each, and panel (b) pools the two returned-hit classes.
    fig.legend(
        handles=[
            Patch(
                facecolor=NOHIT,
                edgecolor=MUTED,
                hatch="////",
                linewidth=0.6,
                label=r"no returned hit $\rightarrow$ gate pass",
            ),
            Patch(
                facecolor=MEASURED,
                edgecolor=MEASURED,
                linewidth=0.6,
                label=r"returned hit, id $\leq\tau$ $\rightarrow$ gate pass",
            ),
            Patch(
                facecolor=WHITE,
                edgecolor=FAILED,
                linewidth=0.8,
                label=r"returned hit, id $>\tau$ $\rightarrow$ gate fail",
            ),
        ],
        loc="lower center",
        bbox_to_anchor=(0.5, 0.005),
        ncol=3,
        handlelength=1.4,
        handleheight=0.9,
        handletextpad=0.5,
        columnspacing=1.6,
        borderpad=0.0,
    )

    save(fig, HERE / "fig_s_gate_composition")
    return rows


# --------------------------------------------------------------------------
# S3: own-target rank distribution
# --------------------------------------------------------------------------


def figure_rank_distribution() -> None:
    ranks: dict[str, list[int]] = defaultdict(list)
    with TARGET_SPEC.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row["err"] or row["task"] != "keyword_w2":
                continue
            ranks[row["system"]].append(int(row["rank"]))

    series = [
        ("Retrieval", "retrieval", PROBE, "-", 1.35),
        ("CFP-Gen", "cfpgen", CONDITIONED, "-", 1.35),
        ("ESM3 (InterPro)", "esm3_cond", CONDITIONED_ALT, "-", 1.35),
        (
            "ESM3 (uncond.)",
            "esm3",
            UNCONDITIONED_EDGE,
            (0, (5.0, 1.8)),
            1.05,
        ),
        ("ProGen2 (uncond.)", "progen2", "#7C868D", (0, (2.5, 1.5)), 1.05),
        (
            "ProtGPT2 (uncond.)",
            "protgpt2",
            UNCONDITIONED,
            (0, (7.0, 1.5, 1.4, 1.5)),
            1.05,
        ),
    ]

    # One quiet legend strip keeps every system identifiable without placing
    # text over the tightly converging curves. The plot remains exactly one
    # AAAI column wide.
    fig = plt.figure(figsize=(COLUMN_WIDTH, 3.05))
    axis = fig.add_axes([0.165, 0.145, 0.80, 0.61])

    pool = 260
    grid = np.arange(1, pool + 1)
    axis.axvspan(1, 5, color="#F2F5F6", linewidth=0.0, zorder=0)
    axis.text(
        np.sqrt(5),
        0.975,
        "Recall@5",
        color=MUTED,
        fontsize=9.0,
        ha="center",
        va="top",
        zorder=4,
    )
    uniform_handle = axis.plot(
        grid,
        grid / pool,
        color=GUIDE,
        linewidth=0.8,
        linestyle=(0, (1, 2)),
        label="Uniform reference",
        zorder=1,
    )[0]
    series_handles = []
    for label, key, colour, dash, linewidth in series:
        values = np.sort(np.asarray(ranks[key], dtype=float))
        curve = np.searchsorted(values, grid, side="right") / values.size
        series_handles.append(
            axis.step(
                grid,
                curve,
                where="post",
                color=colour,
                linewidth=linewidth,
                linestyle=dash,
                label=label,
                zorder=3,
            )[0]
        )

    # Column one carries the three highlighted systems plus the theoretical
    # reference; column two names the three unconditioned controls.
    legend_handles = series_handles[:3] + [uniform_handle] + series_handles[3:]
    axis.legend(
        handles=legend_handles,
        loc="lower left",
        bbox_to_anchor=(0.0, 1.035, 1.0, 0.20),
        mode="expand",
        ncol=2,
        handlelength=2.0,
        handletextpad=0.45,
        columnspacing=0.8,
        labelspacing=0.32,
        borderaxespad=0.0,
        borderpad=0.0,
    )

    axis.set_xscale("log")
    axis.set_xlim(1, pool)
    axis.set_ylim(0.0, 1.0)
    axis.set_xticks([1, 5, 20, 100, 260])
    axis.set_xticklabels(["1", "5", "20", "100", "260"])
    axis.set_yticks([0.0, 0.25, 0.5, 0.75, 1.0])
    axis.set_yticklabels(["0", ".25", ".50", ".75", "1"])
    axis.set_xlabel("own-target rank in the 260-text pool", labelpad=1.5)
    axis.set_ylabel("cumulative fraction", labelpad=2.0)
    axis.tick_params(length=2.6, pad=1.8, colors=TEXT)
    axis.minorticks_off()
    for spine in ("left", "bottom"):
        axis.spines[spine].set_color(MUTED)

    save(fig, HERE / "fig_s_rank_distribution")


# --------------------------------------------------------------------------
# S4: candidate-budget sweep and paired effect sizes
# --------------------------------------------------------------------------


def figure_selection_gain() -> dict[str, object]:
    """Plot the three manuscript policies and every paired N=3 comparison.

    The retained artifact also contains a margin-only ablation. It is excluded
    here because the manuscript's candidate-prioritization comparison is
    explicitly First / Highest / GROVE (Tables 10--12); the ablation remains
    available in the source JSON and is not part of this figure's claim.
    """
    with BESTOFN.open(encoding="utf-8") as handle:
        budget_artifact = json.load(handle)
    with PAIRED.open(encoding="utf-8") as handle:
        paired_artifact = json.load(handle)

    task_specs = [
        ("keyword_cfpgen", "Keyword", 260),
        ("description_prodva", "Description", 300),
    ]
    policies = [
        ("default", "First", "#8A9298", "o", (0, (3.0, 1.8))),
        ("best_protrek", "Highest", "#4F718E", "s", "-"),
        ("verifier", "GROVE", PROBE, "^", "-"),
    ]
    x_shift = {"default": -0.025, "best_protrek": 0.0, "verifier": 0.025}

    fig = plt.figure(figsize=(TEXT_WIDTH, 2.70))
    ax_kw = fig.add_axes([0.075, 0.205, 0.205, 0.59])
    ax_desc = fig.add_axes([0.335, 0.205, 0.205, 0.59], sharey=ax_kw)
    ax_effect = fig.add_axes([0.655, 0.205, 0.315, 0.59])

    fig.text(0.020, 0.935, "a", fontsize=9.0, fontweight="bold", color=TEXT)
    fig.text(
        0.307,
        0.935,
        "Candidate-budget sweep",
        fontsize=9.0,
        ha="center",
        color=TEXT,
    )
    fig.text(0.595, 0.935, "b", fontsize=9.0, fontweight="bold", color=TEXT)
    fig.text(
        0.812,
        0.935,
        r"Paired $\Delta$RC at $N=3$",
        fontsize=9.0,
        ha="center",
        color=TEXT,
    )

    legend_handles: list[Line2D] = []
    summaries: dict[str, object] = {"tasks": {}, "comparisons": []}
    for axis, (task_key, task_label, n_specs) in zip(
        (ax_kw, ax_desc), task_specs
    ):
        task = budget_artifact["tasks"][task_key]
        budgets = np.asarray(task["supported_n"], dtype=float)
        task_summary: dict[str, object] = {"n": n_specs, "policies": {}}
        for policy_key, policy_label, colour, marker, linestyle in policies:
            values = np.asarray(
                [task["sweep"][str(int(n))]["policies"][policy_key]["grounded_success"] for n in budgets],
                dtype=float,
            )
            intervals = np.asarray(
                [task["sweep"][str(int(n))]["policies"][policy_key]["wilson95"] for n in budgets],
                dtype=float,
            )
            shifted = budgets + x_shift[policy_key]
            yerr = np.vstack((values - intervals[:, 0], intervals[:, 1] - values))
            axis.errorbar(
                shifted,
                values,
                yerr=yerr,
                color=colour,
                marker=marker,
                markersize=4.0,
                markerfacecolor=WHITE if policy_key == "default" else colour,
                markeredgecolor=colour,
                markeredgewidth=0.8,
                linestyle=linestyle,
                linewidth=1.25,
                elinewidth=0.65,
                capsize=1.8,
                capthick=0.65,
                zorder=4 if policy_key == "verifier" else 3,
            )
            if axis is ax_kw:
                legend_handles.append(
                    Line2D(
                        [0],
                        [0],
                        color=colour,
                        marker=marker,
                        markerfacecolor=WHITE if policy_key == "default" else colour,
                        markeredgecolor=colour,
                        markersize=4.0,
                        linewidth=1.25,
                        linestyle=linestyle,
                        label=policy_label,
                    )
                )
            task_summary["policies"][policy_label] = values.tolist()

        final = task["sweep"]["3"]["policies"]["verifier"]["grounded_success"]
        axis.annotate(
            f"{final:.3f}",
            xy=(3.025, final),
            xytext=(3.5, 0.0),
            textcoords="offset points",
            fontsize=9.0,
            color=PROBE,
            ha="left",
            va="center",
        )
        axis.set_title(f"{task_label} ($n={n_specs}$)", fontsize=9.0, pad=4.0)
        axis.set_xlim(0.82, 3.19)
        axis.set_xticks([1, 2, 3])
        axis.set_xlabel("candidate budget $N$", labelpad=1.5)
        axis.set_ylim(0.34, 0.90)
        axis.set_yticks([0.4, 0.5, 0.6, 0.7, 0.8, 0.9])
        axis.tick_params(length=2.6, pad=1.8, colors=TEXT)
        axis.yaxis.grid(True, color=GRID, linewidth=0.45, alpha=0.65, zorder=0)
        for spine in ("left", "bottom"):
            axis.spines[spine].set_color(MUTED)
        summaries["tasks"][task_key] = task_summary

    ax_kw.set_ylabel("RC pass rate", labelpad=2.0)
    plt.setp(ax_desc.get_yticklabels(), visible=False)
    ax_desc.tick_params(axis="y", length=0.0)
    fig.legend(
        handles=legend_handles,
        loc="upper center",
        bbox_to_anchor=(0.307, 0.895),
        ncol=3,
        handlelength=1.5,
        handletextpad=0.4,
        columnspacing=1.0,
        borderpad=0.0,
    )

    effect_rows = [
        ("keyword_cfpgen", "Keyword vs First", "verifier_vs_default", PROBE, "o"),
        ("keyword_cfpgen", "Keyword vs Highest", "verifier_vs_best_protrek", PROBE, "s"),
        ("description_prodva", "Description vs First", "verifier_vs_default", CONDITIONED_ALT, "o"),
        ("description_prodva", "Description vs Highest", "verifier_vs_best_protrek", CONDITIONED_ALT, "s"),
    ]
    y_positions = np.asarray([3.35, 2.55, 1.35, 0.55])
    ax_effect.axhspan(2.15, 3.75, color="#F7F3EF", linewidth=0.0, zorder=0)
    ax_effect.axhspan(0.15, 1.75, color="#EFF5F5", linewidth=0.0, zorder=0)
    ax_effect.axvline(0.0, color=GUIDE, linewidth=0.8, linestyle=(0, (3, 2)), zorder=1)
    for y, (task_key, label, comparison_key, colour, marker) in zip(
        y_positions, effect_rows
    ):
        comparison = paired_artifact["tasks"][task_key]["comparisons"][comparison_key]
        value = float(comparison["paired_delta"])
        lo, hi = (float(v) for v in comparison["bootstrap95"])
        ax_effect.errorbar(
            value,
            y,
            xerr=np.asarray([[value - lo], [hi - value]]),
            fmt=marker,
            color=colour,
            markerfacecolor=colour if marker == "o" else WHITE,
            markeredgecolor=colour,
            markeredgewidth=0.9,
            markersize=4.6,
            elinewidth=1.1,
            capsize=2.4,
            capthick=0.8,
            zorder=3,
        )
        ax_effect.text(
            hi + 0.006,
            y,
            f"+{value:.3f}",
            fontsize=9.0,
            color=colour,
            ha="left",
            va="center",
        )
        summaries["comparisons"].append(
            {"label": label, "delta": value, "bootstrap95": [lo, hi]}
        )

    ax_effect.set_xlim(-0.01, 0.29)
    ax_effect.set_ylim(0.0, 3.9)
    ax_effect.set_xticks([0.0, 0.1, 0.2])
    ax_effect.set_xlabel(r"paired $\Delta$RC (GROVE $-$ baseline)", labelpad=1.5)
    ax_effect.set_yticks(y_positions)
    ax_effect.set_yticklabels(
        ["KW / First", "KW / Highest", "Desc / First", "Desc / Highest"]
    )
    ax_effect.tick_params(length=2.6, pad=1.8, colors=TEXT)
    ax_effect.xaxis.grid(True, color=GRID, linewidth=0.45, alpha=0.65, zorder=0)
    for spine in ("left", "bottom"):
        ax_effect.spines[spine].set_color(MUTED)

    save(fig, HERE / "fig_s_selection_gain")
    return summaries


def main() -> None:
    configure_style()
    figure_threshold_sensitivity()
    rows = figure_gate_composition()
    figure_rank_distribution()
    selection = figure_selection_gain()

    print("gate composition at tau = 0.5")
    for row in rows:
        share = row["no_hit"] / row["gate"] if row["gate"] else float("nan")
        print(
            f"  {row['label']:<10} n={row['n']:>4} "
            f"no-hit={row['no_hit']:>6.1%} measured={row['measured']:>6.1%} "
            f"gate={row['gate']:>6.3f} no-hit share of passes={share:>6.1%}"
        )
    print("selection gains at N = 3")
    for comparison in selection["comparisons"]:
        lo, hi = comparison["bootstrap95"]
        print(
            f"  {comparison['label']:<24} delta={comparison['delta']:.3f} "
            f"bootstrap95=[{lo:.3f}, {hi:.3f}]"
        )


if __name__ == "__main__":
    main()
