# Paper05 v2 calculation and figures

The paper ([LaTeX source](../LaTeX/main.tex)) defines the geometry and action. The package uses geometric torsion, signature (-,+,+,+), positive oriented volume, physical round radius r, and V3=2π². Symbolic V3 remains in formulas; coefficient plots set V3=1 explicitly.

Use Python 3.10 or later. Run from the directory containing the three sibling folders `data/`, `script/` and `LaTeX/`:

```sh
python -m pip install -r script/requirements.txt
python -B script/paper05.py recompute --output-dir recomputed
python -B script/paper05.py render --data-dir data/revised --output-dir rendered
```

Both output paths must be new. For a rendering of recomputed results, use `--data-dir recomputed` and a different output path. `render` verifies the saved-file hashes in the manifest and never invokes the symbolic producer. Symbolic recomputation can take several minutes or longer. The stored manifest records the SymPy version; symbolic expression formatting or raster bytes can change across dependency versions without implying a change of mathematical identity.

| Module | Calculation / 計算 |
| --- | --- |
| `geometry.py`, `reduction.py`, `jets.py` | Cartan forms, projections, isotropic action and round-value jet / 幾何・等方作用・丸い点のjet |
| `diagonal_geometry.py`, `matrix_geometry.py` | Curvature through shape degree two, including noncommuting matrices / 形状二次曲率と非可換行列 |
| `weyl_identity.py` | Vector–axial projection identity and algebraic proof coefficients / 射影恒等式と証明の係数 |
| `shape_action.py`, `shape_variation.py` | Quadratic action, nine-variable Hessian and rank conditions, all Euler equations and boundary momenta / 作用・九変数Hessianとrank条件・全Euler式・運動量 |
| `conformal_operator.py` | Time transformation, operator and Green form / 時間変換・演算子・Green形式 |
| `palatini.py` | Independent isotropic coframe/connection equations and chain rule / 独立等方変分と連鎖律 |
| `torsion_elimination.py` | Regular elimination and local crossing chart / 正則消去と局所横断ODE |
| `relative_pontryagin.py` | Two-connection transgression / 相対transgression |
| `connection_variation.py`, `connection_comparison.py` | All 24 connection equations and comparison with retained equations / 全24接続方程式と保持式との比較 |
| `symbolic.py`, `extended_results.py`, `results.py` | Exact differentiation and dataset assembly / 厳密微分とデータ構成 |
| `render.py` | Saved-data figures and boundary schematic / 保存データの図と境界模式図 |

Symbols rd/rdd/Nd/etad/Vd are coordinate-time derivatives. s1–s5 and a1–a5 are shape velocities and accelerations in the orthonormal basis of Appendix C. All tensor indices in arrays are 0,1,2,3; R[a,b,c,d] is all lowered. Internal-pair sums are complete, and Lorentz signs are retained in every covariant contraction. `internal_contraction(...,False)` exposes the legacy frame sum for the explicit comparison only.

LC, EC_IRR and EC_TRACEFREE identify the three actions defined in the paper. Appendix A defines the curvature projections and NY normalization. The [legacy comparison note](legacy_conventions.md) gives the radius, torsion and Hodge conversions and the frame-sum comparison. See the [data guide](../data/revised/README.md) for saved-file contents and notation, and the [LaTeX guide](../LaTeX/README.md) for PDF compilation.

`recompute` derives all formulas from symbolic geometry and actions. Mathematical identities are checked while producing each dataset; a nonzero residual raises an error. `render` reads only JSON/CSV and uses no symbolic modules. / 再計算は幾何・作用から式を導き、恒等式の非零残差があれば停止する。描画はJSON・CSVだけを読み、記号計算moduleを使わない。
