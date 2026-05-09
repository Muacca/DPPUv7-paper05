## Appendix B. Hamiltonian derivations and constraint diagnostics

本付録では Section 4 の背後にある導出をまとめる。

### B.1 ADM reduction

次の metric を考える。

$$
ds^2=-N^2dt^2+r^2d\Omega_3^2,
$$

extrinsic curvature は

$$
K_{ij}=\frac{\dot r}{Nr}h_{ij},\qquad
K=\frac{3\dot r}{Nr}.
$$

したがって、

$$
K_{ij}K^{ij}=\frac{3\dot r^2}{N^2r^2},\qquad
K^2=\frac{9\dot r^2}{N^2r^2},
$$

また、

$$
{}^{(3)}R=\frac{6\chi}{r^2}.
$$

ADM bulk Lagrangian は

$$
L_{\rm ADM}
=\frac{V_3r^3N}{2\kappa^2}
\left({}^{(3)}R+K_{ij}K^{ij}-K^2\right)
=A\left(\chi Nr-\frac{r\dot r^2}{N}\right),
$$

ここで $A=3V_3/\kappa^2$ である。これは Section 4 の $L_{\rm EH}$ と同じである。

### B.2 Direct Ricci reduction

次の Ricci scalar を用いる。

$$
\bar R
=\frac{6}{N^2}
\left(
\frac{\ddot r}{r}
-\frac{\dot N\dot r}{Nr}
+\frac{\dot r^2}{r^2}
+\frac{N^2\chi}{r^2}
\right),
$$

これより

$$
L_{\rm before}
=A\left(
\frac{r^2\ddot r}{N}
+\frac{r\dot r^2}{N}
+\chi Nr
-\frac{r^2\dot r\dot N}{N^2}
\right).
$$

$L_{\rm before}$ と $L_{\rm EH}$ の差は

$$
\frac{d}{dt}\left(\frac{Ar^2\dot r}{N}\right).
$$

これは Appendix G の GHY slice functional と一致する。

### B.3 Branch functions

$\alpha=0$ EC+NY branches は共通して

$$
L_{\rm red}
=Ar\left(NF-\frac{\dot r^2}{N}\right).
$$

branch functions は

| branch | $F$ |
|---|---|
| H0 | $\chi$ |
| AX | $\chi-\eta^2$ |
| VT | $\chi+\dfrac{V^2r^2}{9}$ |
| MX | $\chi-\eta^2+\dfrac{V^2r^2}{9}+\dfrac{2}{3}V\eta\kappa^2r\theta_{\rm NY}$ |

canonical momentum と constraint は

$$
p_r=-\frac{2Ar\dot r}{N},
$$

$$
\mathcal C
=-\frac{p_r^2}{4Ar}-ArF.
$$

### B.4 Auxiliary equations

AX では、

$$
\partial_\eta F=-2\eta=0
\quad\Longrightarrow\quad
\eta=0.
$$

VT では、

$$
\partial_VF=\frac{2Vr^2}{9}=0
\quad\Longrightarrow\quad
V=0.
$$

MX では、

$$
\partial_\eta F=-2\eta+\frac23V\kappa^2r\theta_{\rm NY}=0,
$$

$$
\partial_VF=\frac{2Vr^2}{9}+\frac23\eta\kappa^2r\theta_{\rm NY}=0.
$$

同値に、

$$
V\kappa^2r\theta_{\rm NY}-3\eta=0,
\qquad
Vr+3\eta\kappa^2\theta_{\rm NY}=0.
$$

実際の $(\eta,V)$ auxiliary Hessian の determinant は

$$
-\frac{4r^2}{9}\left(1+\kappa^4\theta_{\rm NY}^2\right).
$$

正の overall factor を除けば、非退化性を支配する因子は $-(1+\kappa^4\theta_{\rm NY}^2)$ である。real $\theta_{\rm NY}$ ではこれは非零であり、 $\eta=V=0$ が従う。Section 4.5 の Dirac-style 言語では、 $\partial_\eta F=\partial_VF=0$ は secondary auxiliary constraints であり、この非退化 Hessian が次段階で auxiliary multipliers を固定する。

### B.5 Constraint table

| branch | Hamiltonian constraint | auxiliary sector | result |
|---|---|---|---|
| H0 | $\mathcal C=0$ | none | reference |
| H1 / AX | $\mathcal C=0$ | $\eta=0$ | admissible |
| H2 / VT | $\mathcal C=0$ | $V=0$ | admissible |
| H3 / MX | $\mathcal C=0$ | $\eta=V=0$ for real $\theta_{\rm NY}$ | conditionally admissible |

H3 に対して conditionally と書くのは、MX に追加の internal diagnostic bookkeeping が必要だからである。これは Hamiltonian failure ではない。

### B.6 Proper-time gauge

variation の後には $N=1$ を選んでよい。このとき constraint は

$$
\dot r^2+F_*=0.
$$

real $\alpha=0$ auxiliary branch では $F_*=\chi$ である。matter term や cosmological term は通常の方法で追加できるが、本稿で解析する最小 branch には含めない。
