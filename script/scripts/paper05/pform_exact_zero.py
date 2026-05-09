"""Paper05 check: form-Hodge Pontryagin exact zero in S3 EC branches.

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

from sympy import Matrix, S, cancel, factor, simplify

from dppu.curvature.pontryagin_lz import (
    classify_pontryagin_expression,
    pontryagin_density_lorentzian,
    pontryagin_density_lorentzian_by_epsilon,
)
from dppu.topology import FiberMode, TopologyType, make_engine
from dppu.torsion.mode import Mode
from dppu.torsion.nieh_yan import NyVariant


ETA = Matrix.diag(-1, 1, 1, 1)
MODES = [("AX", Mode.AX), ("VT", Mode.VT), ("MX", Mode.MX)]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check P_form=0 for paper05 S3 Lorentzian EC branches."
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
    R_abcd = engine.data["riemann_abcd"]
    params = engine.data["params"]
    metric = engine.data.get("metric_frame", ETA)
    metric_inv = engine.data.get("metric_inv_frame", ETA)

    p_hodge = pontryagin_density_lorentzian(
        R_abcd, metric, metric_inv, simplify_result=True
    )
    p_eps = pontryagin_density_lorentzian_by_epsilon(
        R_abcd, metric, metric_inv, simplify_result=True
    )
    status_hodge, expr_hodge = classify_pontryagin_expression(p_hodge)
    status_eps, expr_eps = classify_pontryagin_expression(p_eps)
    r = params["r"]
    eta = params["eta"]
    V = params["V"]
    if mode_name == "AX":
        witness_label = "R_1212"
        witness = factor(cancel(R_abcd[1, 2, 1, 2]))
        expected_witness = factor(cancel(-(eta - 2) * (eta + 2) / r**2))
    elif mode_name == "VT":
        witness_label = "R_1212"
        witness = factor(cancel(R_abcd[1, 2, 1, 2]))
        expected_witness = factor(cancel((V**2 * r**2 + 36) / (9 * r**2)))
    else:
        witness_label = "R_0123 and R_1212"
        witness = (
            factor(cancel(R_abcd[0, 1, 2, 3])),
            factor(cancel(R_abcd[1, 2, 1, 2])),
        )
        expected_witness = (
            factor(cancel(2 * V * eta / (3 * r))),
            factor(cancel((V**2 * r**2 - 9 * eta**2 + 36) / (9 * r**2))),
        )

    return {
        "mode": mode_name,
        "p_hodge": factor(cancel(expr_hodge)),
        "p_eps": factor(cancel(expr_eps)),
        "status_hodge": status_hodge,
        "status_eps": status_eps,
        "diff": factor(cancel(p_hodge - p_eps)),
        "witness_label": witness_label,
        "witness": witness,
        "expected_witness": expected_witness,
    }


def main() -> int:
    args = parse_args()
    log_path = setup_log(__file__, log_dir=args.output_dir)

    print("Paper05 P_form exact-zero check")
    print("=" * 72)
    print("topology=S3")
    print("signature=lorentzian")
    print("frame_convention=lz_native")
    print()

    ok: list[bool] = []
    for mode_name, mode in MODES:
        result = run_case(mode_name, mode)
        print(f"[{mode_name}]")
        print(f"P_form_hodge_status={result['status_hodge']}")
        print(f"P_form_epsilon_status={result['status_eps']}")
        print(f"P_form_hodge={result['p_hodge']}")
        print(f"P_form_epsilon={result['p_eps']}")
        print(f"cross_check_diff={result['diff']}")
        print(f"curvature_block_witness[{result['witness_label']}]={result['witness']}")
        ok.append(
            check(
                f"{mode_name} P_form hodge channel is exactly zero",
                result["status_hodge"] == "EXACT_ZERO" and result["p_hodge"] == S.Zero,
            )
        )
        ok.append(
            check(
                f"{mode_name} epsilon cross-check is exactly zero",
                result["status_eps"] == "EXACT_ZERO" and result["p_eps"] == S.Zero,
            )
        )
        ok.append(check(f"{mode_name} hodge and epsilon definitions agree", result["diff"] == S.Zero))
        if mode_name == "MX":
            witness_ok = all(simplify(a - b) == S.Zero for a, b in zip(result["witness"], result["expected_witness"]))
            witness_nonzero = any(a != S.Zero for a in result["witness"])
        else:
            witness_ok = simplify(result["witness"] - result["expected_witness"]) == S.Zero
            witness_nonzero = result["witness"] != S.Zero
        ok.append(check(f"{mode_name} representative curvature block matches the paper witness", bool(witness_ok)))
        ok.append(check(f"{mode_name} representative curvature block is generically nonzero", bool(witness_nonzero)))
        print()

    verdict = all(ok)
    print(f"overall_verdict={'PASS' if verdict else 'FAIL'}")
    teardown_log()
    return 0 if verdict else 1


if __name__ == "__main__":
    raise SystemExit(main())
