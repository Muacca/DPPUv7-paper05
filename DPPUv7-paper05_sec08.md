# 8. 二振幅接続族の外側の変分

斉次metric-compatible接続は24成分を持ち、空間回転の下で二つのscalar、四つのvector、二つの対称tracefree行列に分解する。二振幅族はcontortionのscalar方向を保持する。丸い背景の周りで形状一次まで考えると、残りのspin-2変分は次式で表せる。

式(X-01)。

$$
\begin{aligned}
\delta K^0{}_{i}&=\delta K^i{}_{0}=U_{ij}e^j,\qquad
\delta K^i{}_{j}=\epsilon_{ijk}Z_{kl}e^l,\\
U&=\sum_{A}U_{A}T_{A},\quad Z=\sum_{A}Z_{A}T_{A},\qquad
u_{A}=rU_{A},\quad z_{A}=rZ_{A},\quad \beta=r'/r-rV/3=rb.
\end{aligned}
$$

係数 $`\beta`$ はP-01の接続変数 $`\mathcal B_{0}`$ の引き戻しである。固定背景上で $`dt=(r/N)d\tau`$ より $`E_{u_{A}}=E_{U_{A}}/N`$ 、 $`E_{z_{A}}=E_{Z_{A}}/N`$ となる。この次数ではEC scalarと定数結合の完全NY項からspin-2 sourceは生じない。各形状成分 $`q=q_{A}`$ に対し、曲率二乗項は次式を与える。

式(X-02)。

$$
\begin{aligned}
E_{u}^{\rm IRR}&=-4\alpha V_{3}[q^{(3)}+\beta(q''-8q)+(10-6\eta)q'],\\
E_{z}^{\rm IRR}&=4\alpha V_{3}[-(\eta+3)q''+8(\eta-3)q-6\beta q'],\\
E_{u}^{\rm TF}&=-4\alpha V_{3}[q^{(3)}+\beta(q''-8q)+(2\eta^2-12\eta+10)q'],\\
E_{z}^{\rm TF}&=4\alpha V_{3}[-3(\eta+1)q''+8(\eta-3)q-2(\eta+3)\beta q'].
\end{aligned}
$$

LCでは両sourceが零である。四つのvector方程式の形状一次項も零であり、scalar方程式の一次項も零となる。付録Dではこれらの射影前に全接続変分を導く。W-01はvector・axial族上の恒等式であり、tensor contortionの方程式X-02を課すものではない。

TF背景U-05により、保持された線形形状方程式と直接比較できる。初期点で全形状値・一階・二階微分を零とし、三階微分は $`d^3q_{1}/dt^3=1`$ だけを非零、四階微分をすべて零とする。この点で保持方程式は零となるが、除外された接続方程式は次の非零値を持つ。

式(X-03)。

$$
\left.\frac{E_{U_{1}}^{\rm TF}}{V_{3}}\right|_{\rm initial}=-512\sqrt2.
$$

保持された形状方程式の四階微分係数は $`4\alpha V_{3}r^3/N^3\ne0`$ である。したがって自由な三階微分初期データは、正則な縮約背景上で局所的な保持線形解に延長できるが、X-03は初期点で独立接続方程式に反する。これは、二振幅制限が全斉次TF接続方程式の整合的な線形切断を自動的には定めないことを示す。IRRのX-02も非零だが、その実source-free等方背景の拘束面はB-06の空集合であり、同じon-shell例は構成できない。

[論文の入口](README_ja.md) / [参考文献](REFERENCES.md)
