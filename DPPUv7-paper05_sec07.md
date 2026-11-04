# 7. TF縮約でのvector振幅の消去

実変数の形状二次作用S-02で $`X=\mathrm{TF}`$ とする。形状依存部分は $`V`$ に依存しないため、その代数方程式は等方方程式に一致する。

式(U-01)。

$$
\begin{aligned}
\Delta&=r^2-16\alpha\kappa^2\eta^2,\\
E_{V}&=\frac{2NV_{3}r}{3\kappa^2}(\Delta V+48\alpha\kappa^2H\eta^2),\\
V_{\ast}&=-48\alpha\kappa^2H\eta^2/\Delta\qquad(\Delta\ne0).
\end{aligned}
$$

式(U-02)。

$$
\begin{aligned}
L_{\rm TF}^{[0:2]}&=L_{\rm eff}+\frac{V_{3}Nr\Delta}{3\kappa^2}(V-V_{\ast})^2,\\
L_{\rm eff}^{\rm iso}&=\frac{3V_{3}Nr(1-\eta^2)}{\kappa^2}
-\frac{3V_{3}r^3\dot r^2}{\kappa^2N\Delta}-\frac{12\alpha V_{3}r\dot\eta^2}{N},\\
B_{\rm eff}&=\frac{48\alpha V_{3}r^2\dot r\eta^2}{N\Delta}+6\theta V_{3}r^2\eta.
\end{aligned}
$$

$`L_{\rm eff}`$ の形状密度は変わらない。同じ組合せは共形時間の演算子O-01にも $`C_{\rm TF}=V_{3}\Delta/\kappa^2`$ として現れる。 $`\Delta=0`$ ではTF形状演算子の二階微分係数が消えるが、四階微分係数 $`4\alpha V_{3}`$ は消えない。元の端点条件の引き戻しには $`\delta V_{\ast}=0`$ も必要であり、この条件は $`\delta\dot r`$ と $`\delta N`$ に依存する。付録Bで境界条件の引き戻しを導く。

$`\Delta=0`$ では $`r>0`$ より $`\alpha>0`$ 、 $`\eta\ne0`$ となる。除算前の方程式 $`E_{V}=0`$ は $`H=0`$ を要求する。この集合に区間全体で留まる停留配置では $`r,\eta`$ が定数となり、axial方程式は次式に帰着する。

式(U-03)。

$$
E_{\eta}=-\frac{2V_{3}Nr\eta}{3\kappa^2}
\left(9+16\alpha\kappa^2V^2+24\alpha\kappa^2\sum_{A}\sigma_{A}^2\right)\ne0.
$$

したがって、この二次作用の実停留配置が $`\Delta=0`$ に区間全体で留まることはない。一方、孤立した通過点では条件が異なる。 $`\Delta=H=0`$ で除算前のvector方程式を微分し、等方lapse方程式を課すと次式を得る。

式(U-04)。

$$
\frac{\ddot r}{N}=\frac{2rV\dot\eta}{3\eta},\qquad
1-\eta^2+4\alpha\kappa^2(D_{t}\eta)^2=0.
$$

等方縮約TF方程式では、 $`\alpha=\kappa=N=1`$ 、方程式を $`V_{3}`$ で割った規格化で、次の初期データが局所的な横断解を与える。gauge $`N=1`$ はlapse方程式を導いた後に課す。

式(U-05)。

$$
\begin{aligned}
(r,\eta,V,\dot\eta)&=(4\sqrt2,\sqrt2,0,\tfrac12),\qquad \dot r=0,\\
(\dot V,\ddot r,\ddot\eta)&=(-\tfrac3{32},0,\tfrac{\sqrt2}{4}),\qquad
\dot\Delta=-16\sqrt2\ne0.
\end{aligned}
$$

付録Bでは $`E_{V}`$ を $`V`$ でなく $`\dot r`$ について解き、非零行列式を持つ残りの方程式から $`(\dot V,\ddot\eta)`$ を求め、lapse拘束の伝播を示す。これによりU-05を通る滑らかな局所縮約背景が得られる。第8節ではこの背景を用いて独立接続変分を調べる。

[論文の入口](README_ja.md) / [参考文献](REFERENCES.md)
