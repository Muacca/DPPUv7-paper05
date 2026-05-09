"""Paper05 check: internal-pair Pontryagin channel split.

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

from sympy import Matrix, Rational, S, cancel, factor, simplify, symbols

from dppu.topology import FiberMode, TopologyType, make_engine
from dppu.torsion.mode import Mode
from dppu.torsion.nieh_yan import NyVariant
from dppu.utils.epsilon import epsilon_tensor_up


ETA_INV = Matrix.diag(-1, 1, 1, 1)
MODES = [("AX", Mode.AX), ("VT", Mode.VT), ("MX", Mode.MX)]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check P_int channel split for paper05 S3 branches."
    )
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


def p_int_lz_pfaffian(R_abcd, metric_inv=ETA_INV, dim: int = 4):
    total = S.Zero
    for c in range(dim):
        for d in range(c + 1, dim):
            block = S.Zero
            for a in range(dim):
                for b in range(dim):
                    left = R_abcd[a, b, c, d]
                    if left == S.Zero:
                        continue
                    for e in range(dim):
                        for f in range(dim):
                            eps = epsilon_tensor_up(metric_inv, a, b, e, f)
                            if eps == 0:
                                continue
                            right = R_abcd[e, f, c, d]
                            if right != S.Zero:
                                block += eps * left * right
            total += Rational(1, 8) * block
    return cancel(total)


def run_case(mode_name: str, mode: Mode) -> dict[str, object]:
    engine = make_engine(
        TopologyType.S3,
        torsion_mode=mode,
        ny_variant=NyVariant.FULL,
        signature="lorentzian",
        frame_convention="lz_native",
        skip_antisymmetry_check=False,
        fiber_mode=FiberMode.NONE,
        enable_squash=False,
        enable_shear=False,
        enable_offdiag_shear=False,
    )
    engine.run()
    params = engine.data["params"]
    expr = factor(cancel(p_int_lz_pfaffian(engine.data["riemann_abcd"])))

    r = params["r"]
    eta = params["eta"]
    V = params["V"]
    theta_NY = symbols("theta_NY", real=True)
    if mode_name in {"AX", "VT"}:
        expected = S.Zero
        local_ny_scalar = S.Zero
    else:
        expected = 2 * V * eta * (-V**2 * r**2 + 9 * eta**2 - 36) / (9 * r**3)
        local_ny_scalar = 2 * V * eta / r

    return {
        "mode": mode_name,
        "expr": expr,
        "expected": factor(cancel(expected)),
        "matches": simplify(expr - expected) == S.Zero,
        "is_zero": simplify(expr) == S.Zero,
        "on_shell_expr": factor(cancel(expr.subs({eta: S.Zero, V: S.Zero}))),
        "local_ny_scalar": factor(cancel(theta_NY * local_ny_scalar)),
        "local_ny_on_shell": factor(cancel((theta_NY * local_ny_scalar).subs({eta: S.Zero, V: S.Zero}))),
    }


def main() -> int:
    args = parse_args()
    log_path = setup_log(__file__, log_dir=args.output_dir)

    print("Paper05 P_int channel split check")
    print("=" * 72)
    print("normalization=pfaffian_1_over_8")
    print()

    ok: list[bool] = []
    for mode_name, mode in MODES:
        result = run_case(mode_name, mode)
        print(f"[{mode_name}]")
        print(f"P_int={result['expr']}")
        print(f"expected={result['expected']}")
        print(f"P_int_on_real_auxiliary_solution={result['on_shell_expr']}")
        print(f"theta_NY_local_NY_scalar={result['local_ny_scalar']}")
        print(f"theta_NY_local_NY_scalar_on_shell={result['local_ny_on_shell']}")
        ok.append(check(f"{mode_name} expression matches paper formula", bool(result["matches"])))
        ok.append(check(f"{mode_name} P_int vanishes on the real auxiliary solution", result["on_shell_expr"] == S.Zero))
        ok.append(check(f"{mode_name} local NY scalar channel vanishes on the real auxiliary solution", result["local_ny_on_shell"] == S.Zero))
        if mode_name in {"AX", "VT"}:
            ok.append(check(f"{mode_name} P_int is zero", bool(result["is_zero"])))
        else:
            ok.append(check("MX P_int is off-shell nonzero", not bool(result["is_zero"])))
        print()

    verdict = all(ok)
    print(f"overall_verdict={'PASS' if verdict else 'FAIL'}")
    teardown_log()
    return 0 if verdict else 1


if __name__ == "__main__":
    raise SystemExit(main())
