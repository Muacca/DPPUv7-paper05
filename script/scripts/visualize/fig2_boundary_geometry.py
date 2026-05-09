"""Paper05 boundary geometry and Q_NY endpoint orientation.

Schematic of the spacetime cylinder M = S^3 x [t_i, t_f] with the
EH/GHY endpoint orientation and the separate Nieh-Yan endpoint channel

    int_{partial M} Q_NY = Q_NY(t_f) - Q_NY(t_i)
                         = 6 V_3 (r_f^2 eta_f - r_i^2 eta_i)   for AX/MX
                         = 0                                    for VT.

Default output: LaTeX/figures/fig2_boundary_geometry.png (300 dpi)

Author: Muacca
Date: 2026-05-08
"""

from __future__ import annotations

import argparse
import os

import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, FancyArrowPatch, Rectangle


HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT_ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
PAPER_ROOT = os.path.normpath(os.path.join(SCRIPT_ROOT, ".."))
DEFAULT_OUT = os.path.normpath(
    os.path.join(PAPER_ROOT, "LaTeX", "figures", "fig2_boundary_geometry.png")
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Render Paper05 boundary figure.")
    parser.add_argument("--output", default=DEFAULT_OUT)
    parser.add_argument("--dpi", type=int, default=300)
    return parser.parse_args()


def ensure_output_dir(output: str) -> None:
    out_dir = os.path.dirname(output)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)


def boxed_text(ax, x, y, text, *, ha, color, facecolor, edgecolor, fontsize=10.5):
    ax.text(
        x,
        y,
        text,
        ha=ha,
        va="center",
        fontsize=fontsize,
        color=color,
        bbox=dict(
            boxstyle="round,pad=0.35",
            facecolor=facecolor,
            edgecolor=edgecolor,
            linewidth=0.9,
        ),
    )


def draw_cylinder(ax) -> None:
    """Draw a compact spacetime cylinder with oriented endpoint data."""
    cyl_left = 0.0
    cyl_right = 6.0
    cyl_bottom = 0.9
    cyl_top = 3.35
    ell_w = 0.48
    ell_h = 1.22
    mid_y = (cyl_bottom + cyl_top) / 2

    bulk = Rectangle(
        (cyl_left, cyl_bottom),
        cyl_right - cyl_left,
        cyl_top - cyl_bottom,
        facecolor="#f1f5f9",
        edgecolor="none",
        zorder=1,
    )
    ax.add_patch(bulk)

    ax.plot([cyl_left, cyl_left], [cyl_bottom, cyl_top],
            color="#475569", linewidth=1.5, zorder=2)
    ax.plot([cyl_right, cyl_right], [cyl_bottom, cyl_top],
            color="#475569", linewidth=1.5, zorder=2)

    for cx, label_color in [(cyl_left, "#0369a1"), (cyl_right, "#be123c")]:
        ax.add_patch(
            Ellipse(
                (cx, mid_y),
                width=2 * ell_w,
                height=2 * ell_h,
                facecolor="none",
                edgecolor=label_color,
                linewidth=1.5,
                linestyle=(0, (4, 3)),
                zorder=3,
            )
        )

    for cx, fcolor, ecolor in [
        (cyl_left, "#bae6fd", "#0369a1"),
        (cyl_right, "#fecdd3", "#be123c"),
    ]:
        ax.add_patch(
            Ellipse(
                (cx, mid_y),
                width=2 * ell_w,
                height=2 * ell_h,
                facecolor=fcolor,
                edgecolor=ecolor,
                linewidth=2.0,
                alpha=0.86,
                zorder=4,
            )
        )

    ax.text(cyl_left, cyl_top + 0.35, r"$\Sigma_{t_i}$",
            ha="center", fontsize=15, color="#0369a1", fontweight="bold")
    ax.text(cyl_right, cyl_top + 0.35, r"$\Sigma_{t_f}$",
            ha="center", fontsize=15, color="#be123c", fontweight="bold")

    ax.text((cyl_left + cyl_right) / 2, cyl_top - 0.42,
            r"bulk:  $\mathcal{M} = S^3 \times [t_i,t_f]$",
            ha="center", fontsize=11, color="#374151", style="italic")
    ax.text((cyl_left + cyl_right) / 2, mid_y,
            r"$ds^2=-N(t)^2dt^2+r(t)^2d\Omega_3^2$",
            ha="center", fontsize=12.5, color="#1f2937")
    ax.text((cyl_left + cyl_right) / 2, cyl_bottom + 0.34,
            r"EH/GHY endpoint orientation:  $B_{\rm EH}(t_f)-B_{\rm EH}(t_i)$",
            ha="center", fontsize=10.5, color="#334155")

    ax.annotate(
        "",
        xy=(cyl_right + 0.8, cyl_bottom - 0.45),
        xytext=(cyl_left - 0.8, cyl_bottom - 0.45),
        arrowprops=dict(arrowstyle="->", color="#374151", lw=1.6),
    )
    ax.text((cyl_left + cyl_right) / 2, cyl_bottom - 0.72,
            r"time  $t$", ha="center", fontsize=11, color="#374151")

    boxed_text(
        ax,
        cyl_left - 0.85,
        cyl_bottom + 0.45,
        r"$Q_{\rm NY}(t_i)=6V_3 r_i^2\eta_i$" "\n" r"(VT: $0$)",
        ha="right",
        color="#0369a1",
        facecolor="#e0f2fe",
        edgecolor="#0369a1",
    )
    boxed_text(
        ax,
        cyl_right + 0.85,
        cyl_bottom + 0.45,
        r"$Q_{\rm NY}(t_f)=6V_3 r_f^2\eta_f$" "\n" r"(VT: $0$)",
        ha="left",
        color="#be123c",
        facecolor="#ffe4e6",
        edgecolor="#be123c",
    )

    ax.add_patch(
        FancyArrowPatch(
            (cyl_left + 0.08, cyl_top + 0.95),
            (cyl_right - 0.08, cyl_top + 0.95),
            connectionstyle="arc3,rad=-0.18",
            arrowstyle="->",
            linewidth=1.8,
            color="#7c3aed",
            mutation_scale=20,
        )
    )
    ax.text(
        (cyl_left + cyl_right) / 2,
        cyl_top + 1.55,
        r"$\partial\mathcal{M}=\Sigma_{t_f}-\Sigma_{t_i}$" "\n"
        r"$\int_{\partial\mathcal{M}}Q_{\rm NY}"
        r"=Q_{\rm NY}(t_f)-Q_{\rm NY}(t_i)$",
        ha="center",
        va="center",
        fontsize=12,
        color="#5b21b6",
        fontweight="bold",
    )

    ax.text(
        (cyl_left + cyl_right) / 2,
        cyl_bottom - 1.25,
        r"AX, MX:   $\Delta Q_{\rm NY}=6V_3(r_f^2\eta_f-r_i^2\eta_i)$"
        "\n"
        r"VT:           $\Delta Q_{\rm NY}=0$"
        "\n"
        r"Note:  $P_{\rm form}=0$ does not imply $Q_{\rm NY}=0$ off shell.",
        ha="center",
        va="top",
        fontsize=11,
        color="#1f2937",
        bbox=dict(
            boxstyle="round,pad=0.5",
            facecolor="#fef3c7",
            edgecolor="#b45309",
            linewidth=1.0,
        ),
    )


def main() -> int:
    args = parse_args()
    ensure_output_dir(args.output)

    fig, ax = plt.subplots(figsize=(13.5, 6.0))
    ax.set_xlim(-2.1, 8.1)
    ax.set_ylim(-1.2, 5.45)
    ax.set_aspect("equal")
    ax.axis("off")

    draw_cylinder(ax)

    ax.set_title(
        "Boundary orientation and Q$_{\\rm NY}$ endpoint channel",
        fontsize=12.5,
        pad=8,
    )

    fig.tight_layout()
    fig.savefig(args.output, dpi=args.dpi, bbox_inches="tight",
                facecolor="white", edgecolor="none")
    print(f"[OK] wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
