"""Paper05 LCW spin-2 acceleration Hessian rank diagram.

Visualizes the discrete jump in the rank of the spin-2 acceleration
Hessian H_{AB}^{acc} between alpha = 0 and alpha != 0.  In the final
paper numbering this is Figure 4; the script name is kept for continuity
with the first draft.

Default output: LaTeX/figures/fig4_hessian_rank.png (300 dpi)

Author: Muacca
Date: 2026-05-08
"""

from __future__ import annotations

import argparse
import os

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap


HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT_ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
PAPER_ROOT = os.path.normpath(os.path.join(SCRIPT_ROOT, ".."))
DEFAULT_OUT = os.path.normpath(
    os.path.join(PAPER_ROOT, "LaTeX", "figures", "fig4_hessian_rank.png")
)

LABELS = ["T1", "T2", "T3", "T4", "T5"]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Render Paper05 Hessian rank figure.")
    parser.add_argument("--output", default=DEFAULT_OUT)
    parser.add_argument("--dpi", type=int, default=300)
    return parser.parse_args()


def ensure_output_dir(output: str) -> None:
    out_dir = os.path.dirname(output)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)


def hessian(alpha_value: float) -> np.ndarray:
    """Return a normalized 5x5 acceleration Hessian."""
    if alpha_value == 0.0:
        return np.zeros((5, 5))
    return np.eye(5)


def draw_matrix(ax, H: np.ndarray, alpha_label: str, rank_label: str,
                accent_color: str, neutral_color: str) -> None:
    cmap = LinearSegmentedColormap.from_list(
        "hess", [neutral_color, accent_color], N=256,
    )
    vmax = max(1.0, float(np.max(H)))
    ax.imshow(H, cmap=cmap, vmin=0.0, vmax=vmax, aspect="equal")

    for i in range(5):
        for j in range(5):
            is_zero = H[i, j] == 0.0
            ax.text(
                j,
                i,
                "0" if is_zero else "C",
                ha="center",
                va="center",
                fontsize=14,
                color="#475569" if is_zero else "#111827",
                fontweight="bold",
            )

    ax.set_xticks(range(5))
    ax.set_yticks(range(5))
    ax.set_xticklabels(LABELS, fontsize=11)
    ax.set_yticklabels(LABELS, fontsize=11)
    ax.tick_params(top=True, labeltop=True, bottom=False, labelbottom=False)

    ax.set_xticks(np.arange(-0.5, 5, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, 5, 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=2)
    ax.tick_params(which="minor", length=0)

    ax.set_title(f"{alpha_label}\n{rank_label}", fontsize=12, pad=12)


def draw_summary(ax) -> None:
    ax.axis("off")
    ax.text(
        0.0,
        0.96,
        "LCW-HD-LD obstruction class",
        ha="left",
        va="top",
        fontsize=12.5,
        fontweight="bold",
        color="#111827",
        transform=ax.transAxes,
    )

    body = (
        r"$H^{\rm acc}_{AB}=C\,\delta_{AB}$,"
        r"  $C=\dfrac{4V_3\alpha r^3}{N^3}$"
        "\n\n"
        r"$\alpha=0$:  $\mathrm{rank}=0$"
        "\n"
        r"$\alpha\neq0$:  $\mathrm{rank}=5$"
        "\n\n"
        r"$D=-\dfrac{4V_3\alpha r^3}{N^4}$"
        "\n"
        r"gives the $\dot N$ witness in"
        "\n"
        r"$P_{X,A}=C\ddot q_A+D\dot N\dot q_A$."
        "\n\n"
        r"Scope: local homogeneous spin-2"
        "\n"
        r"jet diagnostic only; not a full"
        "\n"
        r"Dirac-Bergmann ghost theorem."
    )
    ax.text(
        0.0,
        0.80,
        body,
        ha="left",
        va="top",
        fontsize=10.8,
        color="#1f2937",
        transform=ax.transAxes,
        linespacing=1.25,
    )


def main() -> int:
    args = parse_args()
    ensure_output_dir(args.output)

    fig = plt.figure(figsize=(13.2, 4.85), constrained_layout=True)
    gs = fig.add_gridspec(1, 3, width_ratios=[1.0, 1.0, 0.95], wspace=0.26)

    ax_left = fig.add_subplot(gs[0, 0])
    ax_right = fig.add_subplot(gs[0, 1])
    ax_text = fig.add_subplot(gs[0, 2])

    draw_matrix(
        ax_left,
        hessian(0.0),
        alpha_label=r"$\alpha=0$  (EC+NY baseline)",
        rank_label=r"$\mathrm{rank}\,H^{\rm acc}_{AB}=0$",
        accent_color="#bbf7d0",
        neutral_color="#f1f5f9",
    )
    draw_matrix(
        ax_right,
        hessian(1.0),
        alpha_label=r"$\alpha\neq0$  (LC Weyl-source)",
        rank_label=r"$\mathrm{rank}\,H^{\rm acc}_{AB}=5$",
        accent_color="#fecaca",
        neutral_color="#f1f5f9",
    )
    draw_summary(ax_text)

    fig.suptitle(
        r"LCW spin-2 acceleration Hessian rank",
        fontsize=12.5,
        y=1.03,
    )
    fig.savefig(args.output, dpi=args.dpi, bbox_inches="tight",
                facecolor="white", edgecolor="none")
    print(f"[OK] wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
