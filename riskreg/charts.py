"""Heat maps and charts for the risk report (matplotlib, no display needed)."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

from .scoring import RATING_COLORS, RATING_ORDER, rating  # noqa: E402

LIKELIHOOD_LABELS = ["Rare", "Unlikely", "Possible", "Likely", "Almost\ncertain"]
IMPACT_LABELS = ["Minimal", "Minor", "Moderate", "Major", "Severe"]


def _draw_matrix(ax, df: pd.DataFrame, prefix: str, title: str) -> None:
    for likelihood in range(1, 6):
        for impact in range(1, 6):
            color = RATING_COLORS[rating(likelihood * impact)]
            ax.add_patch(plt.Rectangle((impact - 0.5, likelihood - 0.5), 1, 1,
                                       facecolor=color, edgecolor="white", linewidth=2, alpha=0.85))
            in_cell = df[(df[f"{prefix}_likelihood"] == likelihood) & (df[f"{prefix}_impact"] == impact)]
            if len(in_cell):
                ids = [rid.replace("R-", "") for rid in in_cell["risk_id"]]
                lines = [", ".join(ids[i:i + 3]) for i in range(0, len(ids), 3)]
                ax.text(impact, likelihood + 0.18, str(len(in_cell)), ha="center", va="center",
                        fontsize=15, fontweight="bold", color="#1B1B1B")
                ax.text(impact, likelihood - 0.2, "\n".join(lines), ha="center", va="center",
                        fontsize=7, color="#1B1B1B")
    ax.set_xlim(0.5, 5.5)
    ax.set_ylim(0.5, 5.5)
    ax.set_xticks(range(1, 6), IMPACT_LABELS, fontsize=8)
    ax.set_yticks(range(1, 6), LIKELIHOOD_LABELS, fontsize=8)
    ax.set_xlabel("Impact", fontsize=10)
    ax.set_ylabel("Likelihood", fontsize=10)
    ax.set_title(title, fontsize=12, fontweight="bold", pad=10)
    ax.set_aspect("equal")
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(length=0)


def heatmaps(df: pd.DataFrame, path: Path) -> Path:
    """Side-by-side inherent vs. residual heat maps."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 6.2))
    _draw_matrix(axes[0], df, "inherent", "Current risk (before treatment)")
    _draw_matrix(axes[1], df, "residual", "Target residual risk (after treatment)")
    handles = [plt.Rectangle((0, 0), 1, 1, color=RATING_COLORS[r]) for r in RATING_ORDER]
    fig.legend(handles, RATING_ORDER, loc="lower center", ncol=4, frameon=False, fontsize=9)
    fig.text(0.5, 0.955, "Large number = risks in cell · small numbers = risk IDs",
             ha="center", fontsize=8, color="#555")
    fig.tight_layout(rect=(0, 0.05, 1, 0.95))
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=160)
    plt.close(fig)
    return path


def rating_comparison(df: pd.DataFrame, path: Path) -> Path:
    """Grouped bar chart: number of risks per rating, inherent vs residual."""
    inherent = [int((df["inherent_rating"] == r).sum()) for r in RATING_ORDER]
    residual = [int((df["residual_rating"] == r).sum()) for r in RATING_ORDER]
    fig, ax = plt.subplots(figsize=(7, 4))
    x = range(len(RATING_ORDER))
    width = 0.38
    bars1 = ax.bar([i - width / 2 for i in x], inherent, width, label="Current", color="#7F8C8D")
    bars2 = ax.bar([i + width / 2 for i in x], residual, width, label="Target residual", color="#2E86C1")
    for bars in (bars1, bars2):
        ax.bar_label(bars, fontsize=9, padding=2)
    ax.set_xticks(list(x), RATING_ORDER)
    ax.set_ylabel("Number of risks")
    ax.set_title("Risks by rating: before vs. after treatment", fontweight="bold")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False)
    fig.tight_layout()
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=160)
    plt.close(fig)
    return path
