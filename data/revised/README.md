# Paper05 v2 data / 掲載データ

[Calculation guide](../../script/README.md) · [日本語の計算案内](../../script/README_ja.md) · [Manuscript](../../LaTeX/main.tex)

The data use geometric torsion, Lorentz signature (-,+,+,+), positive oriented volume and physical sphere radius r. The physical reference volume is V3=2π²; symbolic formulas retain V3. / 幾何学的torsion、Lorentz signature、正の向き付き体積、物理半径rを用いる。

| File | Contents / 内容 |
| --- | --- |
| `isotropic.json` | Dynamic isotropic curvature, contractions and primitives / 動的等方曲率・縮約・primitive |
| `reduction.json` | Isotropic action, boundary primitives and canonical equations / 等方作用・境界・canonical式 |
| `jets.json` | Shape-value-zero jet and partial derivative blocks (J-04–06) / 形状値零のjetと部分block |
| `shape_action.json` | Diagonal and noncommuting curvature by order, quadratic shape action of the two-amplitude torsion family, 9-variable Hessian with radius velocity and conditional ranks, all Euler equations, endpoint momenta and conformal operator / 曲率の次数別成分、二振幅torsion族の形状二次作用、半径速度を含む九変数Hessianと条件付きrank、全Euler式と境界・共形表示 |
| `weyl_identity.json` | Arbitrary vector–axial curvature, projections, Schouten coefficients and finite-diagonal identity / 任意成分の射影と証明係数・有限対角照合 |
| `connection_variation.json` | Independent isotropic equations, all 24 connection directions through first shape order, projection matrices, conformal sources and local TF comparison / 独立変分・全24方向・射影・局所比較 |
| `torsion_elimination.json` | Effective action, pulled-back endpoint, degeneracy obstruction and smooth crossing ODE / 有効作用・端点・退化条件・横断ODE |
| `relative_pontryagin.json` | Full relative 3-form, derivative and slice primitive / 相対三形式・微分・slice値 |
| `pulse.csv` | Prescribed off-shell pulse for Figure 2 / 図2の指定off-shell profile |
| `principal_blocks.csv` | Partial coefficients for Figure 3 / 図3の部分係数 |
| `manifest.json` | Definitions, symbolic-library version and hashes of ten data files / 定義・ライブラリ版・十データのhash |

## Symbols and order / 記号と次数

The `variation.results` entries in `shape_action.json` give `Hessian` in coordinate order `(a1,...,a5,rd,Nd,etad,Vd)`. `Hessian_analysis` records this order, the congruence, conditional ranks and kernel generators. Its `Delta_plus=r**2+16*alpha*kappa**2*eta**2` ($`\Delta_+`$ in H-01) is distinct from the vector-elimination `Delta`. The `zero_coupling_first_order` entry instead uses `(s1,...,s5,rd,Nd,etad,Vd)`, since the shape differential order drops at zero coupling. `curvature_square_only` explicitly excludes the scalar term. All these ranks precede gauge, constraint and auxiliary-field reduction.

`Hessian` は上記の九座標順序で保存する。`Hessian_analysis` に合同変換・条件付きrank・kernelを収録し、結合零の一階速度Hessianと曲率二乗部分のHessianは別項目で示す。`Delta_plus`（H-01の $`\Delta_+`$ ）はvector消去の`Delta`とは異なる。いずれのrankも物理自由度数を表さない。

JSON formulas use SymPy syntax. `rd,rdd,rthird`, `Nd,Ndd,Nthird`, `etad,etadd,etathird` and `Vd,Vdd` denote coordinate-time derivatives. `q1`–`q5` are the shapes; `s1`–`s5`, `a1`–`a5`, `qthird1`–`qthird5`, `qfourth1`–`qfourth5` are their successive derivatives in the normalized basis K-01. In the **diagonal** geometry subsection only, `u1,u2` are the independent diagonal entries, `d1,d2` their velocities and `a1,a2` their accelerations. The third entry is minus the sum. This subsection uses a separate symbol dictionary when converted to the five-component basis.

座標時間微分を上記の略号で表す。**対角幾何の節だけ**ではa1・a2は対角成分u1・u2の加速度であり、五成分基底のa1・a2とは別の記号辞書を用いる。

Shape values, velocities and accelerations are scaled together. Entries `curvature_by_order` contain coefficients of epsilon to orders 0,1,2 (no factorial); connection data contain orders 0,1. Flat 256-entry tensors use lexicographic `(a,b,c,d)` order, each index 0–3, with all indices lowered. The 36-entry projection matrices use ordered bivectors `(01,02,03,12,13,23)` for rows and columns of curvature before vectorization. Full Lorentz contractions include all pair multiplicities. Matrix entries and scalar expressions are exact strings.

形状値・速度・加速度は同時微小化する。256成分配列は全添字を下げた曲率を辞書式順序で並べる。次数係数には階乗を含めない。36成分の射影ではpair対称性を課さない。

In conformal expressions `q,qp,qpp,qppp,qpppp` denote one shape and derivatives with respect to tau, where d tau=N dt/r. `rp,rpp,np,npp,ep,epp` are conformal derivatives of r,N,eta. In `weyl_identity.json`, `u0`–`u3` are lower vector components, `ax0`–`ax3` upper axial components, `dui_j` and `daxi_j` are independent LC covariant derivatives (component i, derivative j). In the independent isotropic calculation `A,B` are the calligraphic connection variables of P-01, not the constant A of B-02 or the shape matrix A.

共形時間のprimeはtau微分であり、`rp,ep`等も同じ座標を用いる。独立等方計算の`A,B`はP-01の接続変数である。

The connection sources use frame amplitudes U,Z and conformal amplitudes u=rU,z=rZ, so E_u=E_U/N and E_z=E_Z/N on fixed backgrounds. The crossing example sets alpha=kappa=N=1 and V3=1 **only to display equations per unit reference volume**. It is a local isotropic reduced TF solution; its linear shape example tests additional connection equations. The off-shell pulse is a different prescribed profile. Hessian rank and formal Green symmetry refer to the stated reduced action.

接続振幅の変換と体積規格化は上記の通り。横断例は局所的な等方縮約TF解であり、図2の指定profileとは別である。`identities` records exact mathematical checks performed by each producer; it is not an external audit record.
