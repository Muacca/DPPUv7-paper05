# Paper05 v2の計算と図

論文（[LaTeX原稿](../LaTeX/main.tex)）で幾何と作用を定義する。幾何学的torsion、signature (-,+,+,+)、正の向き付き体積、物理的丸球面半径r、V3=2π²を用いる。式ではV3を記号のまま残し、係数図では明示的にV3=1とする。

Python 3.10以降を用い、三つのフォルダ `data/`・`script/`・`LaTeX/` が並ぶディレクトリから実行する。

```sh
python -m pip install -r script/requirements.txt
python -B script/paper05.py recompute --output-dir recomputed
python -B script/paper05.py render --data-dir data/revised --output-dir rendered
```

両出力先は新規でなければならない。再計算した結果を描く場合は `--data-dir recomputed` と別の新規出力先を指定する。renderはmanifestに記載した保存データのhashを検査し、記号producerを呼ばない。再計算は数分以上かかる場合がある。manifestはSymPy版を記録する。依存版が変わると記号式の文字列や画像bytesが変わる場合があるが、数学的恒等式の変化とは限らない。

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

rd/rdd/Nd/etad/Vdは座標時間微分。s1–s5とa1–a5は付録Cの正規直交基底でのshape速度・加速度。arrayの添字は0,1,2,3で、R[a,b,c,d]は全添字を下げる。内部添字対を全総和し、共変縮約にはLorentz符号を保持する。`internal_contraction(...,False)` は明示的比較のためだけに旧frame和を返す。

LC・EC_IRR・EC_TRACEFREEは本文で定義した三つの作用を示す。付録Aで曲率射影とNY規格化を定義する。[旧規約の比較案内](legacy_conventions_ja.md)に半径・torsion・Hodgeの換算とframe和の比較を記載する。保存ファイルの内容・記法は[データ案内](../data/revised/README.md)、PDFの組版は[LaTeX案内](../LaTeX/README.md)を参照。

`recompute` derives all formulas from symbolic geometry and actions. Mathematical identities are checked while producing each dataset; a nonzero residual raises an error. `render` reads only JSON/CSV and uses no symbolic modules. / 再計算は幾何・作用から式を導き、恒等式の非零残差があれば停止する。描画はJSON・CSVだけを読み、記号計算moduleを使わない。
