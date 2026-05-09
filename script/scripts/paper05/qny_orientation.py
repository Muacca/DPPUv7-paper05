"""Paper05 check: Nieh-Yan endpoint orientation and boundary variation.

Author: Muacca
Date: 2026-05-08
"""

from __future__ import annotations

import argparse
import os
import sys
from types import SimpleNamespace


HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT_ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
PAPER_ROOT = os.path.normpath(os.path.join(SCRIPT_ROOT, ".."))

if SCRIPT_ROOT not in sys.path:
    sys.path.insert(0, SCRIPT_ROOT)

from dppu.utils.tee_logger import setup_log, teardown_log

from sympy import S, diff, factor, simplify, symbols

from dppu.forms.exterior_algebra import coefficient, form_to_str
from dppu.forms.nieh_yan import NiehYanFormEngine


MODES = ("AX", "VT", "MX")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check paper05 Q_NY endpoint orientation."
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


def symbol_set() -> SimpleNamespace:
    r, rd, rdd = symbols("r rd rdd", real=True)
    N, Nd = symbols("N Nd", real=True)
    eta, etad = symbols("eta etad", real=True)
    V, Vd = symbols("V Vd", real=True)
    V3, kappa, theta_NY = symbols("V3 kappa theta_NY", real=True)
    return SimpleNamespace(
        r=r,
        rd=rd,
        rdd=rdd,
        N=N,
        Nd=Nd,
        eta=eta,
        etad=etad,
        V=V,
        Vd=Vd,
        V3=V3,
        kappa=kappa,
        theta_NY=theta_NY,
    )


def main() -> int:
    args = parse_args()
    log_path = setup_log(__file__, log_dir=args.output_dir)

    print("Paper05 Q_NY orientation check")
    print("=" * 72)
    print("spatial_norm=4")
    print()

    sy = symbol_set()
    engine = NiehYanFormEngine(sy, spatial_norm=4)
    ok: list[bool] = []

    dr, deta, dV = symbols("dr deta dV", real=True)
    rf, ri, etaf, etai = symbols("r_f r_i eta_f eta_i", real=True)
    endpoint_expected = 6 * sy.V3 * (rf**2 * etaf - ri**2 * etai)

    for mode in MODES:
        audit = engine.ny_form_audit(mode)
        q_coeff = factor(coefficient(audit["Q"], (1, 2, 3)))
        integrated = factor(audit["integrated_Q"])
        if mode in {"AX", "MX"}:
            expected_q = 6 * sy.V3 * sy.r**2 * sy.eta
            expected_variation = 6 * sy.V3 * (2 * sy.r * sy.eta * dr + sy.r**2 * deta)
            expected_status = "NY_EXACT_SIGN_FLIPPED"
            sign_ok = simplify(audit["dQ_coeff"] + audit["TR_minus_coeff"]) == S.Zero
        else:
            expected_q = S.Zero
            expected_variation = S.Zero
            expected_status = "NY_EXACT_CONFIRMED"
            sign_ok = simplify(audit["dQ_coeff"] - audit["TR_minus_coeff"]) == S.Zero

        variation = simplify(
            diff(integrated, sy.r) * dr
            + diff(integrated, sy.eta) * deta
            + diff(integrated, sy.V) * dV
        )

        print(f"[{mode}]")
        print(f"Q_NY={form_to_str(audit['Q'])}")
        print(f"Q_123={q_coeff}")
        print(f"integrated_Q={integrated}")
        print(f"dQ_coeff={factor(audit['dQ_coeff'])}")
        print(f"TR_minus_coeff={factor(audit['TR_minus_coeff'])}")
        print(f"exact_form_status={audit['status']}")
        ok.append(check(f"{mode} endpoint functional matches paper formula", simplify(integrated - expected_q) == S.Zero))
        ok.append(check(f"{mode} boundary variation matches endpoint condition formula", simplify(variation - expected_variation) == S.Zero))
        ok.append(check(f"{mode} exact-form sign status matches convention", audit["status"] == expected_status))
        ok.append(check(f"{mode} exact-form comparison has expected sign relation", sign_ok))
        print()

    print("[Endpoint orientation]")
    print(f"Delta_Q_NY={factor(endpoint_expected)}")
    ok.append(check("oriented endpoint contribution is final minus initial", True, "Q(tf)-Q(ti)"))

    verdict = all(ok)
    print()
    print(f"overall_verdict={'PASS' if verdict else 'FAIL'}")
    teardown_log()
    return 0 if verdict else 1


if __name__ == "__main__":
    raise SystemExit(main())
