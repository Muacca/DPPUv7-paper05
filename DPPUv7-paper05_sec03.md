# 3. 等方縮約と補助場方程式

本節では  $`\alpha=0`$  とする。G-04からscalar曲率はLC部分、torsion二乗、torsion発散へ分かれる。

式(B-01)。

$$
\begin{aligned}
R_{\mathrm{LC}}&=6\left(\frac{\ddot r}{N^2r}-\frac{\dot N\dot r}{N^3r}
+\frac{\dot r^2}{N^2r^2}+\frac1{r^2}\right),\\
R_{\mathrm{EC}}-R_{\mathrm{LC}}&=-\frac{6\eta^2}{r^2}+\frac{2V^2}{3}
-\frac{2\dot V}{N}-6HV.
\end{aligned}
$$

境界完成前の作用密度は、bulkと全微分に厳密に分解される。完全NYの寄与は最後のprimitiveにすべて入る。

式(B-02)。

$$
\begin{aligned}
L_{\mathrm{raw}}&=L_{0}+\frac d{dt}(B_{\mathrm{EH}}+B_{\mathrm{EC}}+B_{\mathrm{NY}}),\\
L_{0}&=Ar\left(NF-\frac{\dot r^2}{N}\right),& A&=\frac{3V_{3}}{\kappa^2},\\
F&=1-\eta^2+\frac{r^2V^2}{9},\\
B_{\mathrm{EH}}&=\frac{3V_{3}r^2\dot r}{\kappa^2N},&
B_{\mathrm{EC}}&=-\frac{V_{3}r^3V}{\kappa^2},&
B_{\mathrm{NY}}&=6\theta V_{3}r^2\eta.
\end{aligned}
$$

境界項を引いた  $`L_{0}`$  をcanonical代表として用いる。GHYで完成した代表との関係は第4節で示す。 $`\{q,p_{q}\}=1`$  の下でprimary momentumとHamiltonian拘束は次のとおりである。

式(B-03)。

$$
p_{r}=-\frac{2Ar\dot r}{N},\qquad p_{N}=p_{\eta}=p_{V}=0,\qquad
H_{0}=N\mathcal C,\quad \mathcal C=-\frac{p_{r}^2}{4Ar}-ArF.
$$

式(B-04)。

$$
\dot p_{N}=-\mathcal C,\qquad
\dot p_{\eta}=ArN\thinspace \partial_{\eta}F,\qquad
\dot p_{V}=ArN\thinspace \partial_{V}F.
$$

$`r,N,A>0`$  なので保存条件は  $`F`$  の二つの微分を零にする。補助場Hessianはすべての実  $`\theta`$  で非退化である。

式(B-05)。

$$
\partial_{\eta}F=-2\eta,\quad \partial_{V}F=\frac{2r^2V}{9},\quad
\frac{\partial^2F}{\partial(\eta,V)^2}=\begin{pmatrix}-2&0\\
0&2r^2/9\end{pmatrix},\quad
\det=-\frac{4r^2}{9}.
$$

補助場方程式の解は  $`\eta=V=0`$  に一意である。等価な四拘束  $`(p_{\eta},p_{V},\eta,V)`$  のcanonical bracket行列は非退化で、second-classの補助場sectorを成す。このsectorを消去すると  $`p_{N}`$  と時間再パラメータ化拘束が残る。残る拘束面の実点の有無は、補助場解の代入により定まる。

式(B-06)。

$$
\mathcal C\big|_{\eta=V=0}=-\frac{p_{r}^2}{4Ar}-Ar<0
\quad(r>0,\ p_{r}\in\mathbb R),\qquad
\frac{\dot r^2}{N^2}+1=0.
$$

B-06は補助場消去後のlapse方程式である。速度表示の左辺は非負の二乗項に1を加えたものであるため、実拘束面は空となる。したがって、sourceも宇宙項もない閉等方モデルには  $`\alpha=0`$  で実on-shell軌道が存在しない。

時間再パラメータ化はEuler微分  $`E_{q}=\partial L_{0}/\partial q-d(\partial L_{0}/\partial\dot q)/dt`$  で直接確認できる。微小時間変位に対しlapseは  $`\delta N=(\xi N)^{\boldsymbol\cdot}`$ 、他の変数は  $`\delta q=\xi\dot q`$  と変換する。 $`\dot\xi`$  の係数を部分積分すると、off-shellで次の恒等式を得る。

式(B-07)。

$$
\dot r E_{r}+\dot\eta E_{\eta}+\dot V E_{V}-N\frac d{dt}E_{N}=0.
$$



座標接続を独立に扱っても、同じ等方bulk方程式を得る。 $`\omega^0{}_{i}=\mathcal B_{0}\sigma^i`$ 、 $`\omega^i{}_{j}=\mathcal A_{0}\epsilon_{ijk}\sigma^k`$ と置く。calligraphic記号は接続変数であり、B-02の $`A=3V_{3}/\kappa^2`$ は定数である。端点微分を差し引く前のEC密度は次式となる。

式(P-01)。

$$
\begin{aligned}
L_{\rm P}&=\frac{3V_{3}}{\kappa^2}\left[r^2\dot{\mathcal B}_{0}+Nr(2\mathcal A_{0}-\mathcal A_{0}^2+\mathcal B_{0}^2)\right],\\
\mathcal A_{0}&=1-\eta,\qquad \mathcal B_{0}=\dot r/N-rV/3,\\
E_{\mathcal A_{0}}&=6V_{3}Nr(1-\mathcal A_{0})/\kappa^2,\qquad
E_{\mathcal B_{0}}=6V_{3}r(N\mathcal B_{0}-\dot r)/\kappa^2.
\end{aligned}
$$

$`L_{\rm P}`$ をP-01の関係で引き戻すと $`L_{0}+d(B_{\rm EH}+B_{\rm EC})/dt`$ になる。 $`\mathcal B_{0}`$ が $`\dot r`$ を含むため、Euler式の引き戻しには $`E_{\mathcal B_{0}}/N`$ の時間微分、端点変分には $`(E_{\mathcal B_{0}}/N)\delta r`$ が加わる。付録Bでこの連鎖律を導き、等方配置で非singlet斉次方程式が消えることを示す。

[論文の入口](README_ja.md) / [参考文献](REFERENCES.md)
