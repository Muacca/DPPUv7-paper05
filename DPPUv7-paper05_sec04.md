# 4. 符号付き境界作用と端点変分

空間的sliceの外向き時間的単位法線は  $`n_{f}=+N^{-1}\partial_{t}`$ 、 $`n_{i}=-N^{-1}\partial_{t}`$  であり、 $`\epsilon_{n}=n^a n_{a}=-1`$  である。 $`K=h^{\mu\nu}\nabla^{\mathrm{LC}}_{\mu} n_{\nu}`$  と定義すれば  $`K_{f}=+3H_{f}`$ 、 $`K_{i}=-3H_{i}`$  となる。境界作用の定式化 [GH1977, HH1996] に従い、signature因子を含むmetric GHY項を用いる。

式(E-01)。

$$
S_{\mathrm{GHY}}=\frac1{\kappa^2}\sum_{s=i,f}\epsilon_{n}\int_{\Sigma_{s}}\sqrt h K_{s}
=-\left[B_{\mathrm{EH}}\right]_{i}^{f}.
$$

したがって  $`\alpha=0`$  の完成作用から半径加速度の境界primitiveは消える。残るtorsion端点項は  $`r,\eta,V`$  に依存し、 $`N`$  に依存しない。

式(E-02)。

$$
S_{0}=\int_{t_{i}}^{t_{f}}L_{0}\thinspace dt+[B_{\mathrm{EC}}+B_{\mathrm{NY}}]_{i}^{f},\qquad
\delta r=\delta\eta=\delta V=0\quad\text{at }t_{i},t_{f}.
$$

この端点条件は  $`\delta\dot r`$  や  $`\delta N`$  を固定せずに残る境界変分を消す。付録Bでは加速度を含むEH密度から相殺を直接示す。

![fig1_boundary_geometry](LaTeX/figures/fig1_boundary_geometry.png)

$`\alpha=0`$  の境界変分問題。外向き法線は逆方向を向く。符号付きGHY項はEH primitiveを消し、NYは向きを揃えた  $`Q`$  のslice積分の差となる。

$`B=B_{\mathrm{EC}}+B_{\mathrm{NY}}`$  の全微分を加えるとcanonical momentumは  $`\partial_{q} B`$  だけ移動する。完成した代表のprimary torsion momentumは移動した拘束であり、B-03の零momentumは  $`L_{0}`$  に対する記述である。このcanonical変換はbulk Euler方程式もB-06も変えない。

式(E-03)。

$$
\begin{aligned}
p'_{r}-p_{r}&=-\frac{3V_{3}r^2V}{\kappa^2}+12\theta V_{3}r\eta,\\
p'_{\eta}-p_{\eta}&=6\theta V_{3}r^2,&
p'_{V}-p_{V}&=-\frac{V_{3}r^3}{\kappa^2},& p'_{N}-p_{N}&=0.
\end{aligned}
$$

[論文の入口](README_ja.md) / [参考文献](REFERENCES.md)
