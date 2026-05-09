"""Paper05 check: local ECW spin-2 jet non-cancellation criterion.

Author: Muacca
Date: 2026-05-08
"""

from __future__ import annotations

import argparse
import os
import sys
from functools import lru_cache
from types import SimpleNamespace


HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT_ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
PAPER_ROOT = os.path.normpath(os.path.join(SCRIPT_ROOT, ".."))

if SCRIPT_ROOT not in sys.path:
    sys.path.insert(0, SCRIPT_ROOT)

from dppu.utils.tee_logger import setup_log, teardown_log

from sympy import Matrix, S, cancel, diff, factor, series, simplify, symbols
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
MODES = ("AX", "VT", "MX")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check paper05 ECW local spin-2 non-cancellation criterion."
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


def present(flag: bool) -> str:
    return "PRESENT" if flag else "ABSENT"


def jet_symbols() -> SimpleNamespace:
    r, rd, rdd = symbols("r rd rdd", real=True)
    N, Nd = symbols("N Nd", real=True)
    qAd, qAdd = symbols("qAd qAdd", real=True)
    alpha, V3 = symbols("alpha V3", real=True)
    eta, etad = symbols("eta etad", real=True)
    V, Vd = symbols("V Vd", real=True)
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
        eta=eta,
        etad=etad,
        V=V,
        Vd=Vd,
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


def lz_native_torsion(mode: str, sy: SimpleNamespace) -> MutableDenseNDimArray:
    T = MutableDenseNDimArray.zeros(DIM, DIM, DIM)
    if mode in {"AX", "MX"}:
        for i in range(1, 4):
            for j in range(1, 4):
                for k in range(1, 4):
                    eps = epsilon_3d(i - 1, j - 1, k - 1)
                    if eps:
                        T[i, j, k] += 2 * sy.eta * eps / sy.r
    if mode in {"VT", "MX"}:
        trace = [sy.V, S.Zero, S.Zero, S.Zero]
        for a in range(DIM):
            for b in range(DIM):
                for c in range(DIM):
                    val = (METRIC[a, c] * trace[b] - METRIC[a, b] * trace[c]) / 3
                    if val != S.Zero:
                        T[a, b, c] += val
    return T


def contortion_from_torsion(T: MutableDenseNDimArray) -> MutableDenseNDimArray:
    K_low = MutableDenseNDimArray.zeros(DIM, DIM, DIM)
    K = MutableDenseNDimArray.zeros(DIM, DIM, DIM)
    for a in range(DIM):
        for b in range(DIM):
            for c in range(DIM):
                K_low[a, b, c] = cancel((T[a, b, c] + T[b, c, a] - T[c, a, b]) / 2)
    for a in range(DIM):
        for b in range(DIM):
            for c in range(DIM):
                K[a, b, c] = cancel(sum(METRIC_INV[a, d] * K_low[d, b, c] for d in range(DIM)))
    return K


def add_contortion(Gamma: MutableDenseNDimArray, K: MutableDenseNDimArray) -> MutableDenseNDimArray:
    out = MutableDenseNDimArray.zeros(DIM, DIM, DIM)
    for a in range(DIM):
        for b in range(DIM):
            for c in range(DIM):
                out[a, b, c] = cancel(Gamma[a, b, c] + K[a, b, c])
    return out


def weyl_scalar_for_mode(mode: str, label: str, sy: SimpleNamespace):
    basis = build_spin2_basis()
    C = structure_constants(sy, sy.qAd * basis[label])
    Gamma = compute_christoffel_frame(C, DIM, metric_inv=METRIC_INV, metric=METRIC)
    if mode != "OFF":
        Gamma = add_contortion(Gamma, contortion_from_torsion(lz_native_torsion(mode, sy)))

    pairs = (
        (sy.r, sy.rd),
        (sy.rd, sy.rdd),
        (sy.N, sy.Nd),
        (sy.qAd, sy.qAdd),
        (sy.eta, sy.etad),
        (sy.V, sy.Vd),
    )

    def frame_deriv(idx: int, expr):
        if idx != 0:
            return S.Zero
        return cancel(sum(diff(expr, q) * qd for q, qd in pairs) / sy.N)

    Riemann = compute_riemann_tensor(Gamma, C, DIM, frame_deriv=frame_deriv)
    R_abcd = lower_first_index(Riemann, METRIC, DIM)
    Ricci = compute_ricci_tensor(Riemann, DIM)
    R_scalar = compute_ricci_scalar_from_tensor(Ricci, METRIC_INV, DIM)
    Weyl = compute_weyl_tensor(R_abcd, Ricci, R_scalar, METRIC, DIM)
    return factor(compute_weyl_scalar(Weyl, METRIC_INV, DIM))


@lru_cache(maxsize=None)
def lagrangian_for_mode(mode: str, label: str):
    sy = jet_symbols()
    C2 = weyl_scalar_for_mode(mode, label, sy)
    return sy, cancel(sy.V3 * sy.alpha * sy.N * sy.r**3 * C2)


def spin2_quadratic_jet(expr, sy: SimpleNamespace):
    eps = symbols("eps", real=True)
    scaled = expr.subs({sy.qAd: eps * sy.qAd, sy.qAdd: eps * sy.qAdd})
    poly = series(scaled, eps, 0, 3).removeO().expand()
    kept = sum(poly.coeff(eps, n) for n in range(3))
    return factor(cancel(kept))


def ordinary_dt(expr, sy: SimpleNamespace):
    Ndd, qA3, etadd, Vdd = symbols("Ndd qA3 etadd Vdd", real=True)
    pairs = (
        (sy.r, sy.rd),
        (sy.rd, sy.rdd),
        (sy.N, sy.Nd),
        (sy.Nd, Ndd),
        (sy.qAd, sy.qAdd),
        (sy.qAdd, qA3),
        (sy.eta, sy.etad),
        (sy.etad, etadd),
        (sy.V, sy.Vd),
        (sy.Vd, Vdd),
    )
    return cancel(sum(diff(expr, q) * qd for q, qd in pairs))


def has_symbol_name(expr, name: str) -> bool:
    return any(str(sym) == name for sym in getattr(expr, "free_symbols", set()))


def diagnose(mode: str, label: str) -> dict[str, object]:
    sy_lcw, L_lcw = lagrangian_for_mode("OFF", label)
    sy_ecw, L_ecw_full = lagrangian_for_mode(mode, label)
    zero_lcw = {sy_lcw.qAd: S.Zero, sy_lcw.qAdd: S.Zero}
    zero_ecw = {sy_ecw.qAd: S.Zero, sy_ecw.qAdd: S.Zero}

    L_ecw = spin2_quadratic_jet(L_ecw_full, sy_ecw)
    PX = factor(cancel(diff(L_ecw, sy_ecw.qAdd)))
    PQ = factor(cancel(diff(L_ecw, sy_ecw.qAd) - ordinary_dt(PX, sy_ecw)))
    P_eta = factor(cancel(diff(L_ecw, sy_ecw.etad).subs(zero_ecw)))
    P_V = factor(cancel(diff(L_ecw, sy_ecw.Vd).subs(zero_ecw)))

    H_lcw = factor(cancel(diff(L_lcw, sy_lcw.qAdd, 2).subs(zero_lcw)))
    D_lcw = factor(cancel(diff(L_lcw, sy_lcw.Nd, sy_lcw.qAd, sy_lcw.qAdd).subs(zero_lcw)))
    H_ecw = factor(cancel(diff(L_ecw, sy_ecw.qAdd, 2).subs(zero_ecw)))
    D_ecw = factor(cancel(diff(L_ecw, sy_ecw.Nd, sy_ecw.qAd, sy_ecw.qAdd).subs(zero_ecw)))

    return {
        "mode": mode,
        "label": label,
        "H_lcw": H_lcw,
        "D_lcw": D_lcw,
        "H_ecw": H_ecw,
        "D_ecw": D_ecw,
        "H_retained": simplify(H_ecw - H_lcw) == S.Zero and H_ecw != S.Zero,
        "D_retained": simplify(D_ecw - D_lcw) == S.Zero and D_ecw != S.Zero,
        "PX": PX,
        "PQ": PQ,
        "PX_dotN": has_symbol_name(PX, "Nd"),
        "PQ_Nd": has_symbol_name(PQ, "Nd"),
        "PQ_Ndd": has_symbol_name(PQ, "Ndd"),
        "PQ_qA3": has_symbol_name(PQ, "qA3"),
        "P_eta": P_eta,
        "P_V": P_V,
        "torsion_momentum": simplify(P_eta) != S.Zero or simplify(P_V) != S.Zero,
    }


def main() -> int:
    args = parse_args()
    log_path = setup_log(__file__, log_dir=args.output_dir)

    print("Paper05 ECW non-cancellation criterion check")
    print("=" * 72)
    print("route=EC Weyl-source velocity-slice local homogeneous spin-2 jet")
    print("spatial_norm=4")
    print()

    ok: list[bool] = []
    try:
        ok.append(check("canonical spin-2 basis validates", validate_spin2_basis()))
    except AssertionError as exc:
        ok.append(check("canonical spin-2 basis validates", False, str(exc)))

    mode_summaries: dict[str, dict[str, bool]] = {}
    for mode in MODES:
        print(f"[{mode}]")
        results = [diagnose(mode, label) for label in LABELS]

        h_retained = all(bool(r["H_retained"]) for r in results)
        d_retained = all(bool(r["D_retained"]) for r in results)
        px_dotn = all(bool(r["PX_dotN"]) for r in results)
        pq_nd = all(bool(r["PQ_Nd"]) for r in results)
        pq_ndd = all(bool(r["PQ_Ndd"]) for r in results)
        pq_qa3 = all(bool(r["PQ_qA3"]) for r in results)
        torsion_momentum = any(bool(r["torsion_momentum"]) for r in results)

        for r in results:
            print(
                f"{r['label']}: H_retained={r['H_retained']}, "
                f"dotN_retained={r['D_retained']}, "
                f"PX_dotN={present(bool(r['PX_dotN']))}, "
                f"PQ_Nd={present(bool(r['PQ_Nd']))}, "
                f"PQ_Ndd={present(bool(r['PQ_Ndd']))}, "
                f"torsion_momentum={present(bool(r['torsion_momentum']))}"
            )
        representative = results[0]
        print(f"representative_H={representative['H_ecw']}")
        print(f"representative_dotN={representative['D_ecw']}")
        print(f"representative_P_eta={representative['P_eta']}")
        print(f"representative_P_V={representative['P_V']}")

        ok.append(check(f"{mode} retains the LCW acceleration Hessian witness", h_retained))
        ok.append(check(f"{mode} retains the LCW dotN witness", d_retained))
        ok.append(check(f"{mode} keeps P_X dotN witness", px_dotn))
        ok.append(check(f"{mode} has P_Q Nd companion witness", pq_nd))
        ok.append(check(f"{mode} has P_Q Ndd companion witness", pq_ndd))
        ok.append(check(f"{mode} has P_Q qA3 companion witness", pq_qa3))

        if mode in {"AX", "MX"}:
            ok.append(check(f"{mode} adds torsion-momentum witness", torsion_momentum))
        else:
            ok.append(check("VT has no torsion-momentum witness in this jet", not torsion_momentum))

        mode_summaries[mode] = {
            "h_retained": h_retained,
            "d_retained": d_retained,
            "px_dotn": px_dotn,
            "pq_nd": pq_nd,
            "pq_ndd": pq_ndd,
            "pq_qa3": pq_qa3,
            "torsion_momentum": torsion_momentum,
        }
        print()

    criterion_ok = (
        all(v["h_retained"] and v["d_retained"] and v["px_dotn"] for v in mode_summaries.values())
        and mode_summaries["AX"]["torsion_momentum"]
        and not mode_summaries["VT"]["torsion_momentum"]
        and mode_summaries["MX"]["torsion_momentum"]
        and all(v["pq_nd"] and v["pq_ndd"] and v["pq_qa3"] for v in mode_summaries.values())
    )
    ok.append(check("local ECW non-cancellation criterion conditions hold", criterion_ok))

    verdict = all(ok)
    print()
    print(f"overall_verdict={'PASS' if verdict else 'FAIL'}")
    teardown_log()
    return 0 if verdict else 1


if __name__ == "__main__":
    raise SystemExit(main())
