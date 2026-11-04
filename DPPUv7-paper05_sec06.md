# 6. 斉次形状の二次作用

四次元のmetric-compatible接続でcontortionがvector・axial型なら、既約曲率射影は次の恒等式を満たす。斉次性や場の方程式を課す前の任意の滑らかな場に成立する。代数的証明を付録Aに示す。

式(W-01)。

$$
K_{abc}=g_{ac}u_{b}-g_{bc}u_{a}+\epsilon_{abcd}a^d
\quad\Longrightarrow\quad W_{\rm EC}(\bar\omega+K)=W_{\rm LC}(\bar\omega).
$$

$`u_{b}`$ は共変、 $`a^d`$ は反変成分である。本稿の族は $`u_{0}=-V/3`$ 、 $`a^0=\eta/r`$ と空間成分零に対応する。tensor型contortionの変分は第8節で扱う。等方族の曲率二乗は次式となる。

式(J-01)。

$$
I_{\mathrm{LC}}^{\mathrm{iso}}=I_{\mathrm{IRR}}^{\mathrm{iso}}=0,\qquad
I_{\mathrm{TF}}^{\mathrm{iso}}=-\frac{12\dot\eta^2}{N^2r^2}-\frac{48b^2\eta^2}{r^2}.
$$

形状展開には五つの規格化された対称tracefree行列を用いる。次式の $`\mathsf A`$ は形状加速度であり、等方接続変数 $`\mathcal A_{0}`$ とは異なる。

式(J-02)。

$$
e^i=r(e^{\mathsf Q})^i{}_{j}\sigma^j,\qquad
\mathsf Q=\sum_{A=1}^{5}q_{A}T_{A},\quad
\mathrm{tr}(T_{A}T_{B})=\delta_{AB},\quad
\mathsf S=\dot{\mathsf Q},\quad\mathsf A=\ddot{\mathsf Q}.
$$

$`(q_{A},\dot q_{A},\ddot q_{A})`$ を同時に $`\varepsilon`$ 倍し、二次まで保持する。 $`r,N,\eta,V`$ とその時間微分は任意とする。このcoframeでtorsion成分をG-02に保つ。固有時間変数を次のように定義する。形状速度 $`\sigma_{A}`$ はG-01の左不変形式 $`\sigma^i`$ とは別の量である。

式(J-03)。

$$
\sigma_{A}=D_{t}q_{A}=\frac{\dot q_{A}}N,\qquad
\mathcal E_{A}=D_{t}^2q_{A}+H D_{t}q_{A}
=\frac{\ddot q_{A}}{N^2}-\frac{\dot N\dot q_{A}}{N^3}+\frac{\dot r\dot q_{A}}{N^2r}.
$$

式(S-01)。

$$
\begin{aligned}
\mathcal F_{A}&=\mathcal E_{A}-8q_{A}/r^2,\qquad \chi_{X}=\begin{cases}1,&X=\mathrm{TF},\\
0,&X=\mathrm{LC},\mathrm{IRR},\end{cases}\\
R_{\rm EC}^{[2]}&=\sum_{A}(\sigma_{A}^2-8q_{A}^2/r^2),\\
I_{X}^{[0:2]}&=2\sum_{A}(\mathcal F_{A}^2-36\sigma_{A}^2/r^2)
+\chi_{X}\left(I_{\rm TF}^{\rm iso}-\frac{8\eta^2}{r^2}\sum_{A}\sigma_{A}^2\right).
\end{aligned}
$$

上付き $`[2]`$ は斉次二次係数、 $`[0:2]`$ はTaylor多項式全体を表し、J-04の上付き $`(2)`$ はその $`q_{A}=0`$ への制限を表す。一次係数はすべて零である。符号付きGHY項を含む完成作用は次式となる。

式(S-02)。

$$
\begin{aligned}
L_{X}^{[0:2]}&=L_{0}+\frac{V_{3}Nr^3}{2\kappa^2}\sum_{A}(\sigma_{A}^2-8q_{A}^2/r^2)
+\alpha V_{3}Nr^3 I_{X}^{[0:2]},\\
S_{X}^{[0:2]}&=\int L_{X}^{[0:2]}dt+[B_{\rm EC}+B_{\rm NY}]_{i}^f.
\end{aligned}
$$

$`\det e^{\mathsf Q}=1`$ 、 $`\mathrm{tr}(\dot e^{\mathsf Q}e^{-\mathsf Q})=0`$ なので、形状変形は空間体積と平均外部曲率を変えない。B-02の三つのprimitiveが端点項として保たれる。付録CでS-01と $`q_{A}=0`$ への制限J-04を導く。

低階jetを固定して、bulk密度を $`z=(\ddot q_1,\ldots,\ddot q_5,\dot r,\dot N,\dot\eta,\dot V)`$ で二回微分する。S-02における半径の最高微分である半径速度も含める。 $`v=(\sigma_1,\ldots,\sigma_5)^T`$ とすると、Hessianは次の二次形式で定まる。

式(H-01)。

$$
\begin{aligned}
\delta z^T\mathsf W_X\delta z
&=\gamma_q\lVert\delta\ddot q+(N/r)v\delta\dot r-v\delta\dot N\rVert^2
+\gamma_{r,X}(\delta\dot r)^2+\chi_X\gamma_\eta(\delta\dot\eta)^2,\\
\gamma_q&=\frac{4\alpha V_3r^3}{N^3},\qquad \gamma_\eta=-\frac{24\alpha V_3r}{N},\\
\gamma_{r,X}&=-\frac{6V_3r}{\kappa^2N}-\frac{96\chi_X\alpha V_3\eta^2}{Nr},\qquad
\Delta_+=r^2+16\alpha\kappa^2\eta^2.
\end{aligned}
$$

上記の座標順序で $`k_N=(v,0,1,0,0)`$ 、 $`k_r=(-Nv/r,1,0,0,0)`$ と書き、 $`e_\eta,e_V`$ を各座標の単位ベクトルとする。非零結合でのrankとkernelは次のとおりである。

| 作用 | 条件 | rank | kernelの生成元 |
| --- | --- | --- | --- |
| LC・IRR | 全域 | 6 | $`k_N`$ 、 $`e_\eta`$ 、 $`e_V`$ |
| TF | $`\Delta_+\ne0`$ | 7 | $`k_N`$ 、 $`e_V`$ |
| TF | $`\Delta_+=0`$ | 6 | $`k_N`$ 、 $`k_r`$ 、 $`e_V`$ |

$`\gamma_{r,\mathrm{TF}}=-6V_3\Delta_+/(\kappa^2Nr)`$ である。TFの例外集合には $`\alpha<0`$ 、 $`\eta\ne0`$ が必要であり、正結合ならrankは常に7となる。これらはgauge・拘束・補助場の縮約前のrankであり、物理自由度数ではない。付録Cに非零minorと、第7節のvector消去の退化集合との区別を示す。

$`\alpha=0`$ では、同じ九座標でのHessianの非零成分は $`\partial^2L_0/\partial\dot r^2=-6V_3r/(\kappa^2N)`$ だけとなり、rankは1である。このとき形状の微分次数が下がり、 $`(\dot q_1,\ldots,\dot q_5,\dot r,\dot N,\dot\eta,\dot V)`$ に関する通常の速度Hessianはrank 6を持つ。形状の運動項は残っている。図3は部分block J-05〜06を表示する。

![部分Hessian係数](LaTeX/figures/fig3_principal_blocks.png)

図3： $`\alpha=r=N=V_{3}=1`$ での形状加速度・torsion速度の部分Hessian係数。物理的球面は $`V_{3}=2\pi^2`$ であり、図は単位参照体積あたりを示す。H-01は半径速度・lapse速度とそれらの交差成分も含む。

式(V-01)。

$$
\begin{aligned}
P_{A}&=\frac{4\alpha V_{3}r^3}{N}\mathcal F_{A},\\
p_{A}&=V_{3}r^3\left[\frac{\sigma_{A}}{\kappa^2}-4\alpha(D_{t}\mathcal F_{A}+2H\mathcal F_{A})
-\frac{16\alpha(9+\chi_{X}\eta^2)}{r^2}\sigma_{A}\right],\\
\pi_{N}&=-\sum_{A}P_{A}\sigma_{A},\qquad \pi_{\eta}=-\frac{24\chi_{X}\alpha V_{3}r\dot\eta}{N},\qquad \pi_{V}=0.
\end{aligned}
$$

$`P_{A}=\partial L/\partial\ddot q_{A}`$ 、 $`p_{A}=\partial L/\partial\dot q_{A}-\dot P_{A}`$ と定義し、残りは一階微分運動量とする。 $`\delta\dot q_{A}=N\delta\sigma_{A}+\sigma_{A}\delta N`$ により、lapseの端点項が相殺される。全端点変分と十分な固定端点条件は次式となる。

式(V-02)。

$$
\begin{aligned}
\Theta_{X}&=\left[\pi_{r}\delta r+\sum_{A}(p_{A}\delta q_{A}+NP_{A}\delta\sigma_{A})
+\pi_{\eta}\delta\eta+\delta(B_{\rm EC}+B_{\rm NY})\right]_{i}^f,\\
\delta r&=\delta\eta=\delta V=\delta q_{A}=\delta\sigma_{A}=0\quad\text{at both endpoints}.
\end{aligned}
$$

端点lapseは自由であり、 $`\delta\dot r`$ の固定も不要である。 $`\alpha=0`$ では $`P_{A}=0`$ なので、 $`\sigma_{A}`$ の固定条件は不要となる。これは第4節の等方端点条件を拡張する。付録Cに $`\pi_{r}`$ 、bulk Euler恒等式、一階の固有時間速度変数との対応を示す。

固定背景上の形状演算子には $`d\tau=Ndt/r`$ を用い、primeを $`d/d\tau`$ とする。五つの形状成分はそれぞれ同じ密度とEuler演算子を持つ。

式(O-01)。

$$
\begin{aligned}
\mathcal L_{\tau,X}&=\frac{V_{3}r^2}{2\kappa^2}(q'^2-8q^2)
+2\alpha V_{3}[(q''-8q)^2-36q'^2]-8\chi_{X}\alpha V_{3}\eta^2q'^2,\\
C_{X}&=V_{3}r^2/\kappa^2-16\chi_{X}\alpha V_{3}\eta^2,\\
\mathscr E_{X}q&=4\alpha V_{3}(q^{(4)}+20q''+64q)-(C_{X}q')'-8V_{3}r^2q/\kappa^2.
\end{aligned}
$$

式(O-02)。

$$
\mathscr E_{\rm square,LC}=\mathscr E_{\rm square,IRR}
=4\alpha V_{3}(\partial_{\tau}^2+4)(\partial_{\tau}^2+16).
$$

O-02は純粋な曲率二乗部分の因数分解である。全演算子は背景依存係数を持つO-01である。付録CでGreen境界形式と二種類の十分な端点条件を導く。

[論文の入口](README_ja.md) / [参考文献](REFERENCES.md)
