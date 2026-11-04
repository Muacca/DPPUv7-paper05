# 付録C. 形状展開と境界双線形形式

$`E_{ij}`$ を三次元の基本行列とすると、対称tracefree形状の規格化基底は次式で与えられる。

式(K-01)。

$$
\begin{aligned}
T_{1}&=\mathrm{diag}(1,-1,0)/\sqrt2,&T_{2}&=\mathrm{diag}(1,1,-2)/\sqrt6,\\
T_{3}&=(E_{12}+E_{21})/\sqrt2,&T_{4}&=(E_{13}+E_{31})/\sqrt2,&
T_{5}&=(E_{23}+E_{32})/\sqrt2.
\end{aligned}
$$

$`de^a=\tfrac12 C^a{}_{bc}e^{bc}`$ と定義し、 $`\mathsf Q,\mathsf S,\mathsf A`$ を同時に $`\varepsilon`$ 倍すると次の展開を得る。

式(S-03)。

$$
\begin{aligned}
C^i{}_{0j}&=H\delta_{ij}+\frac{\varepsilon}{N}\mathsf S_{ij}
+\frac{\varepsilon^2}{2N}[\mathsf Q,\mathsf S]_{ij}+O(\varepsilon^3),\\
C^i{}_{jk}&=\frac2r(\mathbf1+2\varepsilon\mathsf Q+2\varepsilon^2\mathsf Q^2)_{il}\epsilon_{ljk}+O(\varepsilon^3),\\
\dot C^i{}_{0j}&=\dot H\delta_{ij}+\varepsilon(\mathsf A/N-\dot N\mathsf S/N^2)_{ij}\\
&\quad+\frac{\varepsilon^2}{2N}([\mathsf Q,\mathsf A]-\dot N[\mathsf Q,\mathsf S]/N)_{ij}+O(\varepsilon^3).
\end{aligned}
$$

空間係数の時間微分は表示した多項式の微分で得られ、二次部分は因子 $`2/r`$ の中に $`2(\mathsf Q\mathsf S+\mathsf S\mathsf Q)-2(\dot r/r)\mathsf Q^2`$ を含む。 $`\mathsf Q=0`$ で評価すると次式になる。

式(K-02)。

$$
\begin{aligned}
C^i{}_{0j}&=H\delta_{ij}+\mathsf S_{ij}/N,&C^i{}_{jk}&=2\epsilon_{ijk}/r,\\
\dot C^i{}_{0j}&=\dot H\delta_{ij}+\mathsf A_{ij}/N-\dot N\mathsf S_{ij}/N^2,\\
\dot C^i{}_{jk}&=-\frac{\dot r}{r}C^i{}_{jk}
+\frac2r\sum_{a}\left(\mathsf S_{ia}\epsilon_{ajk}-\epsilon_{iak}\mathsf S_{aj}-\epsilon_{ija}\mathsf S_{ak}\right).
\end{aligned}
$$

$`s_{a}=g_{aa}`$ とすると、LC接続と曲率は次式で構成できる。第一行の表示添字 $`a,b,k`$ には和を取らない。

式(K-03)。

$$
\begin{aligned}
\Gamma^{a}{}_{bk}[C]&=\tfrac12s_{a}\left(s_{k} C^k{}_{ba}-s_{b} C^b{}_{ak}-s_{a} C^a{}_{kb}\right),\\
R^{a}{}_{bcd}&=\frac{\delta_{c0}}N\dot\Gamma^{a}{}_{bd}-\frac{\delta_{d0}}N\dot\Gamma^{a}{}_{bc}
+\Gamma^{a}{}_{ec}\Gamma^{e}{}_{bd}-\Gamma^{a}{}_{ed}\Gamma^{e}{}_{bc}
+\Gamma^{a}{}_{be}C^e{}_{cd}.
\end{aligned}
$$

$`K^0{}_{i}=K^i{}_{0}=-(V/3)e^i`$ 、 $`K^i{}_{j}=-(\eta/r)\epsilon_{ijk}e^k`$ とその微分を加える。対角形状 $`e^i=re^{u_{i}}\sigma^i`$ 、 $`\sum_{i}u_{i}=0`$ では正確な構造係数は $`h_{i}=H+\dot u_{i}/N`$ 、 $`c_{i}=2e^{2u_{i}}/r`$ である。boost係数は $`h_{i}-V/3`$ 、 $`e^k`$ 方向の空間係数は $`(c_{i}+c_{j}-c_{k})/2-\eta/r`$ となる。Cartan方程式とこれらの微分から $`R^{[0]},R^{[1]},R^{[2]}`$ を得る。

対角計算から全二次不変量が定まる理由は、 $`\mathsf Q,\mathsf S,\mathsf A`$ がそれぞれspin-2表現であり、その不変双線形形式が規格化を除き一意だからである。二次scalarは $`\mathsf Q^2,\mathsf S^2,\mathsf A^2,\mathsf Q\mathsf S,\mathsf Q\mathsf A,\mathsf S\mathsf A`$ のtraceの六つで尽くされる。独立な対角値と微分が全六係数を定める。S-03は非可換行列に対する直接構成も与える。 $`\mathcal F=\sum_{A}\mathcal F_{A}T_{A}`$ と置くと、射影LCのelectric tensor $`E^{\rm W}_{ij}`$ は $`-\mathcal F/2`$ 、magnetic tensor $`B^{\rm W}_{ij}`$ のnormは $`3\mathsf S/(Nr)`$ のnormに等しい。Lorentz norm $`8(E^{\rm W}_{ij}E^{\rm W}_{ij}-B^{\rm W}_{ij}B^{\rm W}_{ij})`$ がS-01のLC項を与え、W-01からIRRも従う。

TFでは $`W^{[n]}=\mathrm{TF}R^{[n]}`$ とするとnormの二次係数は $`\langle W^{[1]},W^{[1]}\rangle+2\langle W^{[0]},W^{[2]}\rangle`$ である。後者を保持するとLC二次項に加えて $`-8\eta^2\sum_{A}\sigma_{A}^2/r^2`$ を得る。scalar縮約は $`\sum_{A}(\sigma_{A}^2-8q_{A}^2/r^2)`$ を与える。形状値を零に制限した微分だけのTaylor多項式を上付き $`(2)`$ で表すと、次式となる。

式(J-04)。

$$
\begin{aligned}
I_{\mathrm{LC}}^{(2)}=I_{\mathrm{IRR}}^{(2)}
&=2\sum_{A=1}^{5}\left(\mathcal E_{A}^{\thinspace 2}-\frac{36\sigma_{A}^2}{r^2}\right),\\
I_{\mathrm{TF}}^{(2)}-I_{\mathrm{IRR}}^{(2)}
&=-\frac{12\dot\eta^2}{N^2r^2}-\frac{48b^2\eta^2}{r^2}
-\frac{8\eta^2}{r^2}\sum_{A=1}^{5}\sigma_{A}^2.
\end{aligned}
$$

J-04の $`L_{X}^{(2)}=\alpha V_{3}Nr^3I_{X}^{(2)}`$ の部分座標blockは次式となる。

式(J-05)。

$$
\begin{aligned}
\frac{\partial^2L_{X}^{(2)}}{\partial\ddot q_{A}\partial\ddot q_{B}}
&=\frac{4\alpha V_{3}r^3}{N^3}\delta_{AB},\\
\frac{\partial^2L_{X}^{(2)}}{\partial\ddot q_{A}\partial(\dot\eta,\dot V)}&=(0,0),\\
\frac{\partial^2L_{X}^{(2)}}{\partial\ddot q_{A}\partial\dot q_{B}}
&=\frac{4\alpha V_{3}r^2(N\dot r-r\dot N)}{N^4}\delta_{AB}.
\end{aligned}
$$

式(J-06)。

$$
\frac{\partial^2L_{X}^{(2)}}{\partial(\dot\eta,\dot V)^2}
=\begin{cases}0_{2\times2},&X=\mathrm{LC},\mathrm{IRR},\\
\mathrm{diag}(-24\alpha V_{3}r/N,0),&X=\mathrm{TF}.
\end{cases}
$$

形状加速度と半径速度の交差成分は $`\partial^2L_X^{[0:2]}/(\partial\ddot q_A\partial\dot r)=4\alpha V_3r^2\dot q_A/N^3`$ となる。H-01の平方完成は $`\delta\ddot q\mapsto\delta\ddot q+(N/r)v\delta\dot r-v\delta\dot N`$ という行列式1の可逆な三角変換を与える。したがって $`\mathsf W_X`$ は $`\mathrm{diag}(\gamma_q\mathbf1_5,\gamma_{r,X},0,\chi_X\gamma_\eta,0)`$ に合同である。scalar項は $`\gamma_{r,X}`$ に $`-6V_3r/(\kappa^2N)`$ を与え、残りの半径係数はTFの $`b^2\eta^2`$ 項に由来する。端点primitiveは $`r,\eta,V`$ の関数なので、その全時間微分のHessianはこの座標で零となる。

非零結合では、五つの形状加速度と半径速度のminorは $`\gamma_q^5\gamma_{r,X}`$ 、TFで $`\dot\eta`$ を加えたminorは $`\gamma_q^5\gamma_{r,X}\gamma_\eta`$ となる。 $`\Delta_+=0`$ でも形状加速度・axial速度のminor $`\gamma_q^5\gamma_\eta`$ は非零であり、 $`k_r`$ が独立な零ベクトルとして加わる。これにより第6節のrankとkernelが従う。 $`\Delta_+=0`$ はU-01の $`\Delta=0`$ と異なり、前者では $`\Delta=2r^2>0`$ である。Hessianの追加零ベクトルだけから新たなgauge対称性は導かれない。向きを保つ時間変換では密度は $`dt`$ とともに変換し、Hessianは非特異な座標合同変換を受けるためrankは変わらない。

曲率二乗部分だけなら、この合同変換の $`\gamma_{r,X}`$ を $`-96\chi_X\alpha V_3\eta^2/(Nr)`$ に置き換える。非零結合での九変数rankはLC・IRRが5、TFは $`\eta\ne0`$ で7、 $`\eta=0`$ で6となり、結合零ではこの部分は消える。一方、 $`\alpha=0`$ の全一階作用では、五つの形状速度係数 $`V_3r^3/(\kappa^2N)`$ と半径係数 $`-6V_3r/(\kappa^2N)`$ が残り、他の速度成分は零となる。この通常の速度Hessianはrank 6であり、加速度を含む同じ九座標を用いたH-01のrank 1とは区別される。

式(V-03)。

$$
\begin{aligned}
\pi_{r}&=-\frac{6V_{3}r\dot r}{\kappa^2N}+4\alpha V_{3}r^2\sum_{A}\mathcal F_{A}\sigma_{A}
-96\chi_{X}\alpha V_{3}b\eta^2,\\
E_{q_{A}}&=-8V_{3}Nrq_{A}/\kappa^2-32\alpha V_{3}Nr\mathcal F_{A}-\dot p_{A},\\
0&=\sum_{A}\dot q_{A}E_{q_{A}}+\dot rE_{r}+\dot\eta E_{\eta}+\dot VE_{V}-N\dot E_{N}.
\end{aligned}
$$

形状変分を二回部分積分すると $`p_{A}\delta q_{A}+P_{A}\delta\dot q_{A}`$ を得る。他の変数を一回部分積分して各運動量を求めればV-01〜03となる。最終行は $`\delta q=\xi\dot q`$ 、 $`\delta N=(\xi N)^{\boldsymbol\cdot}`$ から、場の方程式を使わずに従う。別の表示として、 $`\sigma_{A}`$ を独立変数とし乗数項 $`\lambda_{A}(\dot q_{A}-N\sigma_{A})`$ を加えることもできる。このとき密度に $`\dot N`$ はなく、 $`\sigma_{A}`$ の運動量は $`NP_{A}`$ 、 $`\sigma_{A}`$ の方程式は $`\lambda_{A}=p_{A}`$ を与え、V-02が直接得られる。

式(O-03)。

$$
\begin{aligned}
P_{\tau}&=4\alpha V_{3}(q''-8q),\qquad
p_{\tau}=(C_{X}-112\alpha V_{3})q'-4\alpha V_{3}q^{(3)},\\
\mathcal G_{X}(u,v)&=4\alpha V_{3}(uv^{(3)}-u'v''+u''v'-u^{(3)}v)
-(C_{X}-80\alpha V_{3})(uv'-u'v),\\
u\mathscr E_{X}v-v\mathscr E_{X}u&=(\mathcal G_{X}(u,v))'.
\end{aligned}
$$

最終行はその前の行を微分すると得られる。同時にこれは反対称端点pairing $`v p_{\tau}[u]+v'P_{\tau}[u]-u p_{\tau}[v]-u'P_{\tau}[v]`$ でもある。 $`q,q'`$ の固定でこの形式は消える。固定背景では $`q'=r\sigma`$ なのでV-02に一致する。端点項 $`-[P_{\tau}q']`$ を加えると変分は $`p_{\tau}\delta q-q'\delta P_{\tau}`$ となり、 $`q,P_{\tau}`$ の固定も十分な選択肢となる。これらは指定端点データでの形式的Green対称性を示す。

[論文の入口](README_ja.md) / [参考文献](REFERENCES.md)
