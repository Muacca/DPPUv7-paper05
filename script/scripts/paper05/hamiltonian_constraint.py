"""Paper05 check: reduced Hamiltonian constraint and auxiliary closure.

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

from sympy import Function, Matrix, S, Symbol, cancel, diff, factor, simplify, solve, symbols


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check the paper05 reduced Hamiltonian constraint."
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


def main() -> int:
    args = parse_args()
    log_path = setup_log(__file__, log_dir=args.output_dir)
    ok: list[bool] = []

    print("Paper05 Hamiltonian constraint check")
    print("=" * 72)
    print()

    t = Symbol("t", real=True)
    r_t = Function("r")(t)
    N_t = Function("N")(t)
    V3, kappa, chi = symbols("V3 kappa chi", positive=True, real=True)

    rd_t = diff(r_t, t)
    rdd_t = diff(r_t, t, 2)
    Nd_t = diff(N_t, t)

    A_t = 3 * V3 / kappa**2
    R3 = 6 * chi / r_t**2
    KijKij = 3 * rd_t**2 / (N_t**2 * r_t**2)
    K2 = 9 * rd_t**2 / (N_t**2 * r_t**2)

    R4 = 6 * (
        rdd_t / (N_t**2 * r_t)
        + rd_t**2 / (N_t**2 * r_t**2)
        + chi / r_t**2
        - rd_t * Nd_t / (N_t**3 * r_t)
    )
    L_before = simplify(V3 * N_t * r_t**3 * R4 / (2 * kappa**2))
    B_eh = simplify(A_t * r_t**2 * rd_t / N_t)
    L_after_from_r4 = simplify(L_before - diff(B_eh, t))
    L_after_adm = simplify(
        V3 * N_t * r_t**3 * (R3 + KijKij - K2) / (2 * kappa**2)
    )
    L_after_expected = simplify(A_t * (chi * N_t * r_t - r_t * rd_t**2 / N_t))

    print("[EH reduction]")
    print(f"L_before={factor(L_before)}")
    print(f"B_EH={factor(B_eh)}")
    print(f"L_EH={factor(L_after_expected)}")
    ok.append(
        check(
            "direct R4 reduction equals EH bulk plus total derivative",
            simplify(L_after_from_r4 - L_after_expected) == S.Zero,
        )
    )
    ok.append(
        check(
            "ADM reduction equals the same EH bulk Lagrangian",
            simplify(L_after_adm - L_after_expected) == S.Zero,
        )
    )
    print()

    r, N = symbols("r N", positive=True, real=True)
    rd, p_r = symbols("rd p_r", real=True)
    eta, V, theta_NY = symbols("eta V theta_NY", real=True)
    A = 3 * V3 / kappa**2

    F_H0 = chi
    F_AX = chi - eta**2
    F_VT = chi + V**2 * r**2 / 9
    F_MX = chi - eta**2 + V**2 * r**2 / 9 + 2 * V * eta * kappa**2 * r * theta_NY / 3

    F = symbols("F", real=True)
    L_red = A * r * (N * F - rd**2 / N)
    p_expr = simplify(diff(L_red, rd))
    rd_solution = solve(p_r - p_expr, rd)[0]
    H_canonical = simplify((p_r * rd - L_red).subs(rd, rd_solution))
    C_expected = simplify(-p_r**2 / (4 * A * r) - A * r * F)
    lapse_variation = simplify(diff(L_red, N))
    lapse_normalized = simplify(lapse_variation / (A * r))
    standard_constraint = simplify(F + rd**2 / N**2)

    print("[Canonical constraint]")
    print(f"p_r={factor(p_expr)}")
    print(f"H={factor(H_canonical)}")
    print(f"C={factor(C_expected)}")
    print(f"dL_dN_normalized={factor(lapse_normalized)}")
    ok.append(
        check("Hamiltonian is N times the canonical constraint", simplify(H_canonical - N * C_expected) == S.Zero)
    )
    ok.append(
        check("lapse variation gives the normalized Friedmann constraint", simplify(lapse_normalized - standard_constraint) == S.Zero)
    )
    print()

    print("[Branch functions]")
    branch_functions = {
        "H0": F_H0,
        "AX": F_AX,
        "VT": F_VT,
        "MX": F_MX,
    }
    for name, expr in branch_functions.items():
        print(f"{name}: F={factor(expr)}")

    ok.append(check("AX auxiliary equation gives eta=0", solve(diff(F_AX, eta), eta) == [S.Zero]))
    ok.append(check("VT auxiliary equation gives V=0", solve(diff(F_VT, V), V) == [S.Zero]))

    eq_eta = simplify(diff(F_MX, eta) * 3 / 2)
    eq_v = simplify(diff(F_MX, V) * 9 / (2 * r))
    reduced_eq_eta = simplify(eq_eta + 3 * eta - V * kappa**2 * r * theta_NY)
    reduced_eq_v = simplify(eq_v - V * r - 3 * eta * kappa**2 * theta_NY)
    aux_hessian = Matrix(
        [
            [diff(F_MX, eta, eta), diff(F_MX, eta, V)],
            [diff(F_MX, V, eta), diff(F_MX, V, V)],
        ]
    )
    aux_hessian_det = factor(cancel(aux_hessian.det()))
    expected_aux_hessian_det = -4 * r**2 * (1 + kappa**4 * theta_NY**2) / 9

    aux_matrix = Matrix(
        [
            [diff(V * kappa**2 * r * theta_NY - 3 * eta, eta), diff(V * kappa**2 * r * theta_NY - 3 * eta, V)],
            [diff(V * r + 3 * eta * kappa**2 * theta_NY, eta), diff(V * r + 3 * eta * kappa**2 * theta_NY, V)],
        ]
    )
    aux_det = factor(cancel(aux_matrix.det()))
    expected_aux_det = -3 * r * (1 + kappa**4 * theta_NY**2)

    print()
    print("[MX auxiliary closure]")
    print(f"eq_eta_normalized={factor(eq_eta)}")
    print(f"eq_V_normalized={factor(eq_v)}")
    print(f"aux_hessian_det={aux_hessian_det}")
    print(f"aux_det={aux_det}")
    ok.append(check("MX eta equation has paper normalization", reduced_eq_eta == S.Zero))
    ok.append(check("MX V equation has paper normalization", reduced_eq_v == S.Zero))
    ok.append(
        check(
            "MX true auxiliary Hessian determinant has the expected factor",
            simplify(aux_hessian_det - expected_aux_hessian_det) == S.Zero,
        )
    )
    ok.append(check("MX auxiliary determinant has real-branch nonzero factor", simplify(aux_det - expected_aux_det) == S.Zero))
    ok.append(
        check(
            "MX equations imply V*r*(1+kappa^4*theta_NY^2)=0",
            simplify(
                (V * r + 3 * eta * kappa**2 * theta_NY).subs(
                    eta, V * kappa**2 * r * theta_NY / 3
                )
                - V * r * (1 + kappa**4 * theta_NY**2)
            )
            == S.Zero,
        )
    )

    verdict = all(ok)
    print()
    print(f"overall_verdict={'PASS' if verdict else 'FAIL'}")
    teardown_log()
    return 0 if verdict else 1


if __name__ == "__main__":
    raise SystemExit(main())
