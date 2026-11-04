# 付録B. 等方変分と補助場消去

$`L_{\rm EH}=V_{3}Nr^3R_{\rm LC}/(2\kappa^2)`$  のGHY追加前の端点変分には  $`\delta\dot r`$  と  $`\delta N`$  が現れる。その係数はそれぞれ  $`B_{\rm EH}`$  の微分と一致し、E-01がlapse端点項を含めて両方を相殺する。

式(D-01)。

$$
\begin{aligned}
\frac{\partial L_{\mathrm{EH}}}{\partial\ddot r}&=\frac{3V_{3}r^2}{\kappa^2N}
=\frac{\partial B_{\mathrm{EH}}}{\partial\dot r},\\
\frac{\partial L_{\mathrm{EH}}}{\partial\dot N}&=-\frac{3V_{3}r^2\dot r}{\kappa^2N^2}
=\frac{\partial B_{\mathrm{EH}}}{\partial N},\\
\frac{\partial L_{\mathrm{EH}}}{\partial\dot r}-\frac d{dt}\frac{\partial L_{\mathrm{EH}}}{\partial\ddot r}
-\frac{\partial B_{\mathrm{EH}}}{\partial r}&=-\frac{6V_{3}r\dot r}{\kappa^2N}=p_{r}.
\end{aligned}
$$

式(D-02)。

$$
\delta S_{0}\big|_{\partial M}=\left[p_{r}\delta r+\delta(B_{\mathrm{EC}}+B_{\mathrm{NY}})\right]_{i}^{f},\qquad
\lbrace (p_{\eta},p_{V},\eta,V),(p_{\eta},p_{V},\eta,V)\rbrace 
=\begin{pmatrix}0&-\mathbf1_{2}\\
\mathbf1_{2}&0\end{pmatrix}.
$$

表示したbracket行列の行列式は1である。元のsecondary拘束とは  $`r,N>0`$  で非零の因子だけ異なるため、補助場rankは同じである。消去後は  $`\{p_{N},\mathcal C\}=0`$ 、 $`\{\mathcal C,\mathcal C\}=0`$  となる。



P-01を独立な $`(r,N,\mathcal A_{0},\mathcal B_{0})`$ で変分すると、P-01に加えて $`E_{N}^{\rm P}=3V_{3}r(2\mathcal A_{0}-\mathcal A_{0}^2+\mathcal B_{0}^2)/\kappa^2`$ と $`E_{r}^{\rm P}=3V_{3}[2r\dot{\mathcal B}_{0}+N(2\mathcal A_{0}-\mathcal A_{0}^2+\mathcal B_{0}^2)]/\kappa^2`$ を得る。以下の縦線は $`(r,N,\eta,V)`$ への引き戻しを表す。 $`E_{\mathcal B_{0}}\delta\dot r/N`$ を部分積分すると次式となる。

式(P-02)。

$$
\begin{aligned}
E_{\eta}&=-E_{\mathcal A_{0}}|,\qquad E_{V}=-rE_{\mathcal B_{0}}|/3,\\
E_{N}&=E_{N}^{\rm P}|-\dot rE_{\mathcal B_{0}}|/N^2,\\
E_{r}&=E_{r}^{\rm P}|-VE_{\mathcal B_{0}}|/3-\frac d{dt}(E_{\mathcal B_{0}}|/N),\\
\Theta&=\left[\frac{3V_{3}r^2}{\kappa^2}\delta\mathcal B_{0}|
+\frac{E_{\mathcal B_{0}}|}{N}\delta r-\delta B_{\rm EH}+\delta B_{\rm NY}\right]_{i}^f\\
&=\left[p_{r}\delta r+\delta(B_{\rm EC}+B_{\rm NY})\right]_{i}^f.
\end{aligned}
$$

等方配置では空間回転共変性により、接続の二つのscalar方程式とcoframeのlapse・radius方程式だけが不変sourceを持ち得る。他の接続表現に不変sourceはなく、空間coframe sourceは $`\delta_{ij}`$ に比例し、非対角成分と時間・空間混合成分は零となる。従って上のscalar変分が、この配置の非零斉次方程式をすべて与える。全成分の式を添付資料に収録する。

正則なTF消去では $`B_{\rm eff}=B(r,\eta,V_{\ast})`$ を連鎖律で変分する。 $`V_{\ast}`$ で評価した偏微分を用いると $`\delta B_{\rm eff}=B_{r}\delta r+B_{\eta}\delta\eta+B_{V}\delta V_{\ast}`$ となる。 $`L_{V}|_{V_{\ast}}=0`$ のため、有効bulk運動量は元の運動量の引き戻しに等しい。この二点から、元の条件 $`\delta V_{\ast}=0`$ を含むU-02の端点引き戻しを得る。

局所横断解の存在には $`E_{N}`$ を保持した後で $`N=1`$ とする。 $`r>0`$ 、 $`\eta\ne0`$ 、 $`\alpha\ne0`$ の近傍では、 $`E_{V}=0`$ をradius速度について解ける。

式(U-06)。

$$
\dot r=f(r,\eta,V)=-\frac{r\Delta V}{48\alpha\kappa^2\eta^2},\qquad
\ddot r=f_{r} f+f_{\eta}\dot\eta+f_{V}\dot V.
$$

U-06を等方 $`E_{r},E_{\eta}`$ に代入する。 $`(\dot V,\ddot\eta)`$ の係数行列の行列式は $`-3V_{3}^2r^5/(\eta^2\kappa^4)`$ で、 $`\Delta=0`$ でも非零である。 $`\zeta=\dot\eta`$ と置くと、U-06と次式により滑らかなvector fieldを明示できる。

式(U-07)。

$$
\begin{aligned}
\dot\eta&=\zeta,\\
\dot V&=\frac{-80V^2\alpha\eta^2\kappa^2r^4+7V^2r^6+192V\alpha\eta\zeta\kappa^2r^4}{96\alpha\eta^2\kappa^2r^4}\\
&\quad+\frac{-9216\alpha^3\eta^4\zeta^2\kappa^6-2304\alpha^2\eta^6\kappa^4+2304\alpha^2\eta^4\kappa^4}{96\alpha\eta^2\kappa^2r^4},\\
\dot\zeta&=\frac{V^2r^4-192V\alpha^2\eta^3\zeta\kappa^4+12V\alpha\eta\zeta\kappa^2r^2+144\alpha\eta^4\kappa^2}{576\alpha^2\eta^3\kappa^4}.
\end{aligned}
$$

U-05の近傍で右辺は滑らかなので、 $`(r,\eta,V,\zeta)`$ に常微分方程式の局所存在定理を適用できる。時間再parametrization恒等式により、この等方flow上で $`\dot E_{N}=\dot rE_{r}+\dot\eta E_{\eta}+\dot V E_{V}=0`$ となり、初期点のlapse拘束は保存される。U-05をU-06〜07と $`E_{N}`$ に代入すると、表示した微分値と零拘束を得る。 $`\dot\Delta\ne0`$ より得られる局所解は退化集合を横断する。この証明では $`\Delta`$ で除算せず、通過点で正則な方程式の座標表示を用いている。

[論文の入口](README_ja.md) / [参考文献](REFERENCES.md)
