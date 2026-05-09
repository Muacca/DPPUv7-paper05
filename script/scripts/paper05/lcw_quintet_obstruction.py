"""Paper05 check: LCW spin-2 quintet obstruction.

Author: Muacca
Date: 2026-05-08
"""

from __future__ import annotations

import argparse
import os
import sys
from functools import lru_cache
from itertools import combinations
from types import SimpleNamespace


HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT_ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
PAPER_ROOT = os.path.normpath(os.path.join(SCRIPT_ROOT, ".."))

if SCRIPT_ROOT not in sys.path:
    sys.path.insert(0, SCRIPT_ROOT)

from dppu.utils.tee_logger import setup_log, teardown_log

from sympy import Matrix, S, cancel, diff, eye, factor, simplify, symbols
from sympy.tensor.array import MutableDenseNDimArray

from dppu.curvature.ricci import compute_ricci_scalar_from_tensor, compute_ricci_tensor
from dppu.curvature.riemann import compute_riemann_tensor, lower_first_index
from dppu.curvature.weyl import compute_weyl_scalar, compute_weyl_tensor
from dppu.engine.levi_civita import compute_christoffel_frame
from dppu.engine.spin2 import build_spin2_basis, validate_spin2_basis
from dppu.utils.epsilon import epsilon_3d


DIM = 4
METRIC = Matrix.diag(-1, 1, 1, 1)
METRIC_INV = METRIC
LABELS = ("T1", "T2", "T3", "T4", "T5")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check paper05 LCW-HD-LD local spin-2 obstruction."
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


def single_symbols() -> SimpleNamespace:
    r, rd, rdd = symbols("r rd rdd", real=True)
    N, Nd = symbols("N Nd", real=True)
    qAd, qAdd = symbols("qAd qAdd", real=True)
    alpha, V3 = symbols("alpha V3", real=True)
    return SimpleNamespace(
        r=r,
        rd=rd,
        rdd=rdd,
        N=N,
        Nd=Nd,
        qAd=qAd,
        qAdd=qAdd,
        alpha=alpha,
        V3=V3,
    )


def pair_symbols() -> SimpleNamespace:
    r, rd, rdd = symbols("r rd rdd", real=True)
    N, Nd = symbols("N Nd", real=True)
    qAd, qAdd = symbols("qAd qAdd", real=True)
    qBd, qBdd = symbols("qBd qBdd", real=True)
    alpha, V3 = symbols("alpha V3", real=True)
    return SimpleNamespace(
        r=r,
        rd=rd,
        rdd=rdd,
        N=N,
        Nd=Nd,
        qAd=qAd,
        qAdd=qAdd,
        qBd=qBd,
        qBdd=qBdd,
        alpha=alpha,
        V3=V3,
    )


def structure_constants(sy: SimpleNamespace, velocity_matrix: Matrix) -> MutableDenseNDimArray:
    C = MutableDenseNDimArray.zeros(DIM, DIM, DIM)
    K = (sy.rd / sy.r * Matrix.eye(3) + velocity_matrix) / sy.N
    for i in range(3):
        for j in range(3):
            C[i + 1, 0, j + 1] = cancel(K[i, j])
            C[i + 1, j + 1, 0] = -cancel(K[i, j])
    for i in range(3):
        for j in range(3):
            for k in range(3):
                eps = epsilon_3d(i, j, k)
                if eps:
                    C[i + 1, j + 1, k + 1] = 4 * eps / sy.r
    return C


def weyl_scalar_for_velocity(
    sy: SimpleNamespace,
    velocity_matrix: Matrix,
    derivative_pairs: tuple[tuple[object, object], ...],
):
    C = structure_constants(sy, velocity_matrix)
    Gamma = compute_christoffel_frame(C, DIM, metric_inv=METRIC_INV, metric=METRIC)

    def frame_deriv(idx: int, expr):
        if idx != 0:
            return S.Zero
        return cancel(sum(diff(expr, q) * qd for q, qd in derivative_pairs) / sy.N)

    Riemann = compute_riemann_tensor(Gamma, C, DIM, frame_deriv=frame_deriv)
    R_abcd = lower_first_index(Riemann, METRIC, DIM)
    Ricci = compute_ricci_tensor(Riemann, DIM)
    R_scalar = compute_ricci_scalar_from_tensor(Ricci, METRIC_INV, DIM)
    Weyl = compute_weyl_tensor(R_abcd, Ricci, R_scalar, METRIC, DIM)
    return factor(compute_weyl_scalar(Weyl, METRIC_INV, DIM))


@lru_cache(maxsize=None)
def single_lagrangian(label: str):
    sy = single_symbols()
    basis = build_spin2_basis()
    velocity_matrix = sy.qAd * basis[label]
    pairs = (
        (sy.r, sy.rd),
        (sy.rd, sy.rdd),
        (sy.N, sy.Nd),
        (sy.qAd, sy.qAdd),
    )
    C2 = weyl_scalar_for_velocity(sy, velocity_matrix, pairs)
    return sy, cancel(sy.V3 * sy.alpha * sy.N * sy.r**3 * C2)


@lru_cache(maxsize=None)
def pair_lagrangian(label_a: str, label_b: str):
    sy = pair_symbols()
    basis = build_spin2_basis()
    velocity_matrix = sy.qAd * basis[label_a] + sy.qBd * basis[label_b]
    pairs = (
        (sy.r, sy.rd),
        (sy.rd, sy.rdd),
        (sy.N, sy.Nd),
        (sy.qAd, sy.qAdd),
        (sy.qBd, sy.qBdd),
    )
    C2 = weyl_scalar_for_velocity(sy, velocity_matrix, pairs)
    return sy, cancel(sy.V3 * sy.alpha * sy.N * sy.r**3 * C2)


def main() -> int:
    args = parse_args()
    log_path = setup_log(__file__, log_dir=args.output_dir)

    print("Paper05 LCW quintet obstruction check")
    print("=" * 72)
    print("route=LC velocity-slice local homogeneous spin-2 jet")
    print("spatial_norm=4")
    print()

    ok: list[bool] = []
    try:
        ok.append(check("canonical spin-2 basis validates", validate_spin2_basis()))
    except AssertionError as exc:
        ok.append(check("canonical spin-2 basis validates", False, str(exc)))

    H_values = []
    D_values = []
    for label in LABELS:
        sy, L = single_lagrangian(label)
        zero = {sy.qAd: S.Zero, sy.qAdd: S.Zero}
        H = factor(cancel(diff(L, sy.qAdd, 2).subs(zero)))
        D = factor(cancel(diff(L, sy.Nd, sy.qAd, sy.qAdd).subs(zero)))
        expected_H = 4 * sy.V3 * sy.alpha * sy.r**3 / sy.N**3
        expected_D = -4 * sy.V3 * sy.alpha * sy.r**3 / sy.N**4
        H_values.append(H)
        D_values.append(D)
        print(f"[{label}]")
        print(f"H_AA={H}")
        print(f"dotN_witness_coeff={D}")
        ok.append(check(f"{label} acceleration Hessian coefficient matches", simplify(H - expected_H) == S.Zero))
        ok.append(check(f"{label} dotN witness coefficient matches", simplify(D - expected_D) == S.Zero))
        print()

    sy0, _ = single_lagrangian("T1")
    C = 4 * sy0.V3 * sy0.alpha * sy0.r**3 / sy0.N**3
    H_matrix = Matrix.diag(*H_values)
    expected_H_matrix = C * eye(5)
    det_H = factor(cancel(H_matrix.det()))
    print("[Rank and determinant]")
    print(f"H_matrix={H_matrix}")
    print(f"det_H={det_H}")
    ok.append(check("diagonal Hessian matrix matches C*I_5", H_matrix.equals(expected_H_matrix)))
    ok.append(check("Hessian rank is five for generic alpha", H_matrix.rank() == 5))
    ok.append(check("determinant is C^5", simplify(det_H - C**5) == S.Zero))
    ok.append(check("alpha=0 drops the LCW acceleration Hessian rank", H_matrix.subs(sy0.alpha, S.Zero).rank() == 0))
    print()

    print("[Mixed acceleration entries]")
    mixed_zero = True
    for label_a, label_b in combinations(LABELS, 2):
        sy, L = pair_lagrangian(label_a, label_b)
        zero = {
            sy.qAd: S.Zero,
            sy.qAdd: S.Zero,
            sy.qBd: S.Zero,
            sy.qBdd: S.Zero,
        }
        mixed = factor(cancel(diff(L, sy.qAdd, sy.qBdd).subs(zero)))
        print(f"{label_a}_{label_b}: H_AB={mixed}")
        if mixed != S.Zero:
            mixed_zero = False
    ok.append(check("all off-diagonal acceleration Hessian entries vanish at the tested jet", mixed_zero))
    print()

    dotn_present = all(v != S.Zero for v in D_values)
    ok.append(check("dotN witness is present in every spin-2 direction", dotn_present))

    verdict = all(ok)
    print()
    print(f"overall_verdict={'PASS' if verdict else 'FAIL'}")
    teardown_log()
    return 0 if verdict else 1


if __name__ == "__main__":
    raise SystemExit(main())
