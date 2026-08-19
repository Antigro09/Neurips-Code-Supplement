"""Generate figures from the archive audit produced by analyze_archives.py."""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
ANALYSIS = json.loads((ROOT / "audit" / "archive_analysis.json").read_text())

GRAY = "#808080"
LIGHT_GRAY = "#E7E7E7"
SALMON = "#E8A0A0"
PALE_SALMON = "#F8E5E5"
CRIMSON = "#D1495B"
TREND = "#D62728"
DARK = "#333333"

plt.rcParams.update(
    {
        "font.family": "serif",
        "font.size": 8,
        "axes.titlesize": 9,
        "axes.labelsize": 8,
        "xtick.labelsize": 7,
        "ytick.labelsize": 7,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    }
)


def _box(ax, xy, width, height, text, *, face, edge, fontsize=7, lw=1.0):
    patch = FancyBboxPatch(
        xy,
        width,
        height,
        boxstyle="round,pad=0.015,rounding_size=0.025",
        facecolor=face,
        edgecolor=edge,
        linewidth=lw,
    )
    ax.add_patch(patch)
    ax.text(
        xy[0] + width / 2,
        xy[1] + height / 2,
        text,
        ha="center",
        va="center",
        fontsize=fontsize,
        color=DARK,
        linespacing=1.2,
    )
    return patch


def _arrow(ax, p1, p2, *, color=DARK, lw=1.0):
    ax.add_patch(
        FancyArrowPatch(
            p1,
            p2,
            arrowstyle="-|>",
            mutation_scale=8,
            linewidth=lw,
            color=color,
            shrinkA=2,
            shrinkB=2,
        )
    )


def pipeline_figure():
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.35))
    for ax in axes:
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis("off")

    left, right = axes
    left.set_title("(a) Audited probe-ranking adaptation", fontweight="bold")
    _box(left, (0.02, 0.65), 0.28, 0.18, "Frozen states\n+ task labels", face="white", edge=GRAY, fontsize=6.2)
    _box(left, (0.36, 0.65), 0.28, 0.18, "Fixed evaluators\n+ five interventions", face=LIGHT_GRAY, edge=GRAY, fontsize=6.2)
    _box(left, (0.70, 0.65), 0.28, 0.18, "Cell score\nmax over methods", face=PALE_SALMON, edge=CRIMSON, fontsize=6.2)
    _arrow(left, (0.30, 0.74), (0.36, 0.74))
    _arrow(left, (0.64, 0.74), (0.70, 0.74), color=CRIMSON)

    _box(left, (0.20, 0.22), 0.26, 0.17, "Candidate probes\n60 per cell", face="white", edge=DARK)
    _box(left, (0.58, 0.22), 0.26, 0.17, "Repeated target\none value per cell", face=PALE_SALMON, edge=CRIMSON)
    _arrow(left, (0.46, 0.305), (0.58, 0.305), color=CRIMSON)
    _arrow(left, (0.825, 0.65), (0.71, 0.39), color=CRIMSON)
    left.text(0.50, 0.08, "The adaptation cannot rank candidates by construction.", ha="center", color=CRIMSON, fontsize=7.2)

    right.set_title("(b) Candidate diagnostic $D_{cand}$", fontweight="bold")
    _box(right, (0.02, 0.65), 0.28, 0.18, "Candidate probe\n(disjoint fold)", face="white", edge=DARK, fontsize=6.2)
    _box(right, (0.36, 0.65), 0.28, 0.18, "Jacobian direction\n(intervention fold)", face=PALE_SALMON, edge=CRIMSON, fontsize=6.2)
    _box(right, (0.70, 0.65), 0.28, 0.18, "Projection + score\n(same fold)", face="white", edge=GRAY, fontsize=6.2)
    _arrow(right, (0.30, 0.74), (0.36, 0.74), color=CRIMSON)
    _arrow(right, (0.64, 0.74), (0.70, 0.74), color=CRIMSON)

    _box(right, (0.17, 0.22), 0.29, 0.17, "Bagged evaluators\nseparate training data", face=LIGHT_GRAY, edge=GRAY)
    _box(right, (0.56, 0.22), 0.29, 0.17, "$D_{cand}$\nmean across evaluators", face=PALE_SALMON, edge=CRIMSON)
    _arrow(right, (0.78, 0.65), (0.70, 0.39), color=GRAY)
    _arrow(right, (0.46, 0.305), (0.56, 0.305), color=CRIMSON)
    right.text(0.50, 0.08, "The scored object is the candidate-derived edit.", ha="center", color=DARK, fontsize=7.2)

    fig.tight_layout(w_pad=1.2)
    fig.savefig(OUT / "fig_pipeline.pdf", bbox_inches="tight")
    fig.savefig(OUT / "fig_pipeline.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def circularity_figure():
    data = json.loads(
        (ROOT / "reported_code" / "results" / "ws4" /
         "attacker_evaluator.json").read_text()
    )
    cells = list(data["cells"].items())
    model_short = {
        "google-bert_bert-base-uncased": "BERT",
        "google_gemma-2-2b": "Gemma",
        "openai-community_gpt2": "GPT-2",
        "meta-llama_Llama-3.2-3B": "Llama",
        "EleutherAI_pythia-160m": "Pythia",
        "Qwen_Qwen2.5-1.5B": "Qwen",
    }

    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.65), gridspec_kw={"width_ratios": [1.45, 1.0]})
    ax, ax2 = axes

    ordered = sorted(cells, key=lambda kv: kv[1]["methods"]["AlterRep"]["gap"], reverse=True)
    y = np.arange(len(ordered))
    matched = np.array([v["methods"]["AlterRep"]["matched_C_mean"] for _, v in ordered])
    split = np.array([v["methods"]["AlterRep"]["split_C_mean"] for _, v in ordered])
    labels = [f"{model_short.get(k.split('|')[0], k.split('|')[0])}-{k.split('|')[1].upper()}" for k, _ in ordered]
    for yi, m, s in zip(y, matched, split):
        ax.plot([s, m], [yi, yi], color=SALMON, lw=1.2, zorder=1)
    ax.scatter(matched, y, s=24, color=CRIMSON, edgecolor=DARK, linewidth=0.35, label="matched", zorder=3)
    ax.scatter(split, y, s=24, color=GRAY, marker="s", edgecolor=DARK, linewidth=0.35, label="split", zorder=3)
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    ax.invert_yaxis()
    ax.set_xlim(-0.02, 1.03)
    ax.set_xlabel("AlterRep target damage $C$")
    ax.set_title("(a) Evaluator coupling varies by cell", fontweight="bold")
    ax.grid(axis="x", alpha=0.22)
    ax.legend(frameon=False, ncol=2, loc="upper left")

    method_labels = ["Alt.\nmatched", "Alt.\nsplit", "FGSM\nsplit", "PGD\nsplit", "INLP", "RLACE"]
    distributions = [
        [v["methods"]["AlterRep"]["matched_C_mean"] for _, v in cells],
        [v["methods"]["AlterRep"]["split_C_mean"] for _, v in cells],
        [v["methods"]["FGSM"]["split_C_mean"] for _, v in cells],
        [v["methods"]["PGD"]["split_C_mean"] for _, v in cells],
        [v["controls"]["INLP"]["C_mean"] for _, v in cells],
        [v["controls"]["RLACE"]["C_mean"] for _, v in cells],
    ]
    colors = [CRIMSON, GRAY, SALMON, SALMON, GRAY, GRAY]
    xpos = np.arange(len(distributions))
    for i, (vals, color) in enumerate(zip(distributions, colors)):
        jitter = np.linspace(-0.11, 0.11, len(vals))
        ax2.scatter(np.full(len(vals), i) + jitter, vals, s=12, color=color, alpha=0.65, edgecolor="none", zorder=2)
        ax2.plot([i - 0.22, i + 0.22], [np.mean(vals), np.mean(vals)], color=DARK, lw=1.8, zorder=3)
    ax2.set_xticks(xpos)
    ax2.set_xticklabels(method_labels)
    ax2.set_ylim(-0.03, 1.04)
    ax2.set_ylabel("target damage $C$")
    ax2.set_title("(b) Cell values and grand means", fontweight="bold")
    ax2.grid(axis="y", alpha=0.22)
    ax2.text(0.5, 0.10, f"gap={np.mean(matched - split):.3f}", ha="center", fontsize=7)

    fig.tight_layout(w_pad=1.0)
    fig.savefig(OUT / "fig_circularity.pdf", bbox_inches="tight")
    fig.savefig(OUT / "fig_circularity.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def construct_figure():
    synth = ANALYSIS["synthetic"]
    labels = [
        "linear\npooled", "linear\nconditioned",
        "nonlinear\npooled", "nonlinear\nconditioned",
    ]
    original = np.array([
        synth["linear"]["headtohead_archived"]["tau"]["R_v1_max"],
        np.nan,
        synth["nonlinear"]["headtohead_archived"]["tau"]["R_v1_max"],
        np.nan,
    ])
    accuracy = np.array([
        synth["linear"]["by_architecture"]["all"]["tau_accuracy_eval_vs_recovery"],
        synth["linear"]["conditioned_candidate_ranking"]["accuracy_eval"]["within_replicate_alpha"]["tau_b"],
        synth["nonlinear"]["by_architecture"]["all"]["tau_accuracy_eval_vs_recovery"],
        synth["nonlinear"]["conditioned_candidate_ranking"]["accuracy_eval"]["within_replicate_alpha"]["tau_b"],
    ])
    diagnostic = np.array([
        synth["linear"]["headtohead_archived"]["tau"]["R_cand"],
        synth["linear"]["conditioned_candidate_ranking"]["R_cand"]["within_replicate_alpha"]["tau_b"],
        synth["nonlinear"]["headtohead_archived"]["tau"]["R_cand"],
        synth["nonlinear"]["conditioned_candidate_ranking"]["R_cand"]["within_replicate_alpha"]["tau_b"],
    ])
    x = np.arange(4)
    width = 0.25
    fig, ax = plt.subplots(figsize=(3.35, 2.55))
    ax.bar(x - width, original, width, color=GRAY, edgecolor=DARK, linewidth=0.4, label="$R_{P1\\mathrm{-}max}$")
    ax.bar(x, accuracy, width, color=SALMON, edgecolor=DARK, linewidth=0.4, label="candidate accuracy")
    ax.bar(x + width, diagnostic, width, color=CRIMSON, edgecolor=DARK, linewidth=0.4, label="$D_{cand}$")
    for position in (1, 3):
        ax.text(position - width, 0.025, "const.", ha="center", va="bottom", fontsize=5.8, color=GRAY, rotation=90)
    ax.axhline(0, color=DARK, lw=0.6)
    ax.axhline(0.5, color=TREND, ls="--", lw=1.0, label="registered validity threshold")
    ax.text(3.45, 0.97, "SP3 FAIL\n93.3% saturation", ha="right", va="top", fontsize=6.2, color=CRIMSON)
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylim(-0.25, 1.0)
    ax.set_ylabel("Kendall $\\tau_b$ with planted recovery")
    ax.set_title("Candidate ranking survives conditioning", fontweight="bold")
    ax.grid(axis="y", alpha=0.22)
    ax.legend(frameon=False, fontsize=5.9, loc="lower left", bbox_to_anchor=(0.0, 0.01), ncol=2)
    fig.tight_layout()
    fig.savefig(OUT / "fig_construct.pdf", bbox_inches="tight")
    fig.savefig(OUT / "fig_construct.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def prereg_figure():
    fig, axes = plt.subplots(2, 1, figsize=(3.35, 3.15))
    ax, ax2 = axes

    p2 = ANALYSIS["phase2"]
    pooled = p2["model_task_block_bootstrap"]
    within = p2["within_cell_rank"]["model_task_block_bootstrap"]
    estimates = [pooled["rho"], within["rho"]]
    lows = [pooled["ci_low"], within["ci_low"]]
    highs = [pooled["ci_high"], within["ci_high"]]
    ypos = [1, 0]
    for y, estimate, low, high, marker in zip(ypos, estimates, lows, highs, ("o", "s")):
        ax.errorbar(estimate, y, xerr=[[estimate - low], [high - estimate]], fmt=marker,
                    color=CRIMSON, ecolor=CRIMSON, capsize=3, ms=5)
    ax.axvline(0, color=GRAY, lw=0.9)
    ax.axvline(0.5, color=TREND, lw=1.1, ls="--")
    ax.set_xlim(-0.42, 0.62)
    ax.set_ylim(-0.65, 1.65)
    ax.set_yticks(ypos)
    ax.set_yticklabels(["pooled raw $A$", "within-cell ranks"])
    ax.set_xlabel("Spearman association")
    ax.set_title("(a) Model-task block intervals", fontweight="bold")
    ax.grid(axis="x", alpha=0.22)

    hit_data = p2["architecture_hit"]["model_task_block_bootstrap"]
    hit, hlo, hhi = hit_data["estimate"], hit_data["ci_low"], hit_data["ci_high"]
    ax2.errorbar(hit, 0, xerr=[[hit - hlo], [hhi - hit]], fmt="s", color=CRIMSON, ecolor=CRIMSON, capsize=3, ms=5)
    ax2.axvline(1 / 3, color=GRAY, lw=0.9, label="chance")
    ax2.axvline(0.5, color=TREND, lw=1.1, ls="--", label="registered threshold")
    ax2.set_xlim(0.18, 0.58)
    ax2.set_yticks([])
    ax2.set_xlabel("rank-1 architecture hit rate")
    ax2.set_title("(b) Registered architecture hit", fontweight="bold")
    ax2.text(0.98, 0.12, f"${hit:.3f}$  [${hlo:.3f}$, ${hhi:.3f}$]",
             transform=ax2.transAxes, ha="right", va="bottom", fontsize=7)
    ax2.grid(axis="x", alpha=0.22)
    ax2.legend(frameon=False, fontsize=7, loc="upper left")

    fig.tight_layout(h_pad=1.25)
    fig.savefig(OUT / "fig_preregistered.pdf", bbox_inches="tight")
    fig.savefig(OUT / "fig_preregistered.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def main():
    pipeline_figure()
    circularity_figure()
    construct_figure()
    prereg_figure()


if __name__ == "__main__":
    main()
