## Appendix I. Reproducibility and computational basis

本付録では、本稿の symbolic and auxiliary computational checks と本文 claim の対応をまとめる。

### I.1 規約と実装基盤

本稿の規約は Section 2 と Appendix A で固定される。裏付け計算は Python, SymPy, NumPy を用いて実行する。計算ライブラリは Lorentzian curvature engine, Hodge / epsilon utilities, torsion ansatz, Pontryagin diagnostics, and spin-2 local-jet modules によって構成される。

実装基盤は次の独立検査を通して使用する。

| validation item | role in the paper |
|---|---|
| Riemann/Ricci agreement in trivial spacetime limits | Section 3--4 の curvature reduction の基礎 |
| Lorentzian Hodge relation $**=-1$ on 2-forms | Section 2, Section 6, Appendix A/C |
| legacy index map round-trip consistency | Appendix A.6 |
| epsilon tensor raising sign $\epsilon^{0123}=-1$ | Appendix A/C |
| form-Hodge Pontryagin definition fixed under Lorentzian convention | Section 6.1, Appendix C |

### I.2 主要結果と再現用スクリプト

| main result | paper location | paper-local script |
|---|---|---|
| Hamiltonian constraint and auxiliary torsion closure, including true MX Hessian determinant | Section 4, Appendix B | `scripts/paper05/hamiltonian_constraint.py` |
| $P_{\rm form}=0$ in the Lorentzian form-Hodge channel, with representative nonzero curvature blocks | Section 6.1, Appendix C.1 | `scripts/paper05/pform_exact_zero.py` |
| $P_{\rm int}$ channel split, MX nonzero expression, on-shell vanishing, and local NY scalar channel | Section 6.2, Appendix C.2--C.4 | `scripts/paper05/pint_channel_split.py` |
| EH/GHY endpoint matching and EH endpoint variation coefficient | Section 5.1--5.2, Appendix B.2, Appendix G | `scripts/paper05/eh_ghy_match.py` |
| LCW spin-2 quintet obstruction | Section 7, Appendix D.2--D.4 | `scripts/paper05/lcw_quintet_obstruction.py` |
| ECW local spin-2 jet non-cancellation criterion | Section 8.5, Appendix D.5--D.7 | `scripts/paper05/ecw_non_cancellation_criterion.py` |
| $Q_{\rm NY}$ endpoint orientation | Section 5.3, Appendix F | `scripts/paper05/qny_orientation.py` |

