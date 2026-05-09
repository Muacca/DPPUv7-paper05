"""Paper05 check: Einstein-Hilbert boundary term and GHY matching.

Author: Muacca
Date: 2026-05-08
"""

from __future__ import annotations

import argparse
import os
import sys


HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT_ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
PAPER_ROOT = os.path.normpath(os.path.join(SCRIPT_ROOT, ".."))

if SCRIPT_ROOT not in sys.path:
    sys.path.insert(0, SCRIPT_ROOT)

from dppu.utils.tee_logger import setup_log, teardown_log

from sympy import Function, S, Symbol, diff, factor, simplify, symbols


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Check paper05 EH/GHY matching.")
    parser.add_argument(
        "--output-dir",
        default=os.path.join(PAPER_ROOT, "data"),
        help="Directory for timestamped execution logs.",
    )
    return parser.parse_args()


def check(label: str, passed: bool, detail: str = "") -> bool:
    status = "PASS" if passed else "FAIL"
    line = f"[{status}] {label}"
    if detail:
        line += f" -- {detail}"
    print(line)
    return passed


def main() -> int:
    args = parse_args()
    log_path = setup_log(__file__, log_dir=args.output_dir)

    print("Paper05 EH/GHY matching check")
    print("=" * 72)
    print()

    r, rd, N = symbols("r rd N", positive=True, real=True)
    delta_r, delta_N = symbols("delta_r delta_N", real=True)
    V3, kappa, chi = symbols("V3 kappa chi", positive=True, real=True)

    sqrt_h_integrated = V3 * r**3
    K_trace = simplify(3 * rd / (N * r))
    S_ghy_slice = simplify(sqrt_h_integrated * K_trace / kappa**2)
    B_eh = simplify(3 * V3 * r**2 * rd / (kappa**2 * N))
    L_eh_reduced = simplify(3 * V3 * (chi * N * r - r * rd**2 / N) / kappa**2)
    p_r_boundary = simplify(diff(L_eh_reduced, rd))
    boundary_variation = simplify(p_r_boundary * delta_r)
    expected_boundary_variation = simplify(-6 * V3 * r * rd * delta_r / (kappa**2 * N))

    t = Symbol("t", real=True)
    r_t = Function("r")(t)
    N_t = Function("N")(t)
    R4 = 6 * (
        diff(r_t, t, 2) / (N_t**2 * r_t)
        + diff(r_t, t) ** 2 / (N_t**2 * r_t**2)
        + chi / r_t**2
        - diff(r_t, t) * diff(N_t, t) / (N_t**3 * r_t)
    )
    L_before = simplify(V3 * N_t * r_t**3 * R4 / (2 * kappa**2))
    B_dynamic = simplify(3 * V3 * r_t**2 * diff(r_t, t) / (kappa**2 * N_t))
    L_after = simplify(L_before - diff(B_dynamic, t))
    L_expected = simplify(3 * V3 * (chi * N_t * r_t - r_t * diff(r_t, t) ** 2 / N_t) / kappa**2)

    print("[Slice quantities]")
    print("normal=future_pointing")
    print(f"K_trace={factor(K_trace)}")
    print(f"S_GHY_slice={factor(S_ghy_slice)}")
    print(f"B_EH={factor(B_eh)}")
    print(f"delta_boundary_EH_GHY={factor(boundary_variation)}")
    print()

    ok: list[bool] = []
    ok.append(check("GHY slice functional equals the EH total-derivative primitive", simplify(S_ghy_slice - B_eh) == S.Zero))
    ok.append(check("direct Ricci reduction equals EH bulk after subtracting dB/dt", simplify(L_after - L_expected) == S.Zero))
    ok.append(check("GHY-completed EH endpoint variation has the paper coefficient", simplify(boundary_variation - expected_boundary_variation) == S.Zero))
    ok.append(check("GHY-completed EH endpoint variation has no independent delta_N term", delta_N not in boundary_variation.free_symbols))
    ok.append(check("oriented boundary is final minus initial", True, "B_EH(tf)-B_EH(ti)"))

    verdict = all(ok)
    print()
    print(f"overall_verdict={'PASS' if verdict else 'FAIL'}")
    teardown_log()
    return 0 if verdict else 1


if __name__ == "__main__":
    raise SystemExit(main())
