## 5. Boundary variational consistency: EH/GHY lemma and endpoint BC

Lorentzian interval $[t_i,t_f]$ を持つ minisuperspace では、total derivative を単に除外するのではなく、境界 functional と endpoint boundary conditions を明示する必要がある。本節では EH/GHY sector と Nieh-Yan endpoint sector を分離して述べる。

![Fig. 2 — Spacetime cylinder](LaTeX/figures/fig2_boundary_geometry.png)

**Fig. 2: Spacetime cylinder, EH/GHY lemma, and oriented Q_NY endpoint**

### 5.1 EH/GHY lemma

Appendix B.2 の direct Ricci-scalar reduction から分離される total derivative は

$$
B_{\rm EH}
=\frac{3V_3r^2\dot r}{\kappa^2N}.
$$

一方、constant- $t$ slice の induced metric は $h_{ij}=r^2\gamma_{ij}$ であり、future normal $n=N^{-1}\partial_t$ を用いると

$$
K_{ij}=\frac{\dot r}{Nr}h_{ij},\qquad
K=\frac{3\dot r}{Nr}.
$$

したがって GHY slice functional は

$$
S_{\rm GHY}[\Sigma_t]
=\frac{1}{\kappa^2}\int_{\Sigma_t}\sqrt{h}\,K
=\frac{3V_3r^2\dot r}{\kappa^2N}
=B_{\rm EH}.
$$

向き付き境界では

$$
S_{\rm GHY,\partial}
=B_{\rm EH}(t_f)-B_{\rm EH}(t_i)
$$

となる。これは Section 4 の bulk action と整合する。

### 5.2 Boundary variation

GHY completion 後の EH sector の boundary variation は、最小変数集合では

$$
\delta(S_{\rm EH}+S_{\rm GHY})_{\partial}
=-\frac{6V_3r\dot r}{\kappa^2N}\,\delta r
$$

の形に整理される。したがって endpoint data として $\delta r=0$ を課す Dirichlet strategy は EH endpoint variation を消し、境界変分として整合する。lapse $N$ は variation 前に gauge fixing しないが、GHY-completed first-order boundary variation には独立の $\delta N$ endpoint datum は現れない。

### 5.3 Nieh-Yan endpoint channel

Nieh-Yan exact-form identity [7] に対応する primitive を

$$
Q_{\rm NY}=e^a\wedge T_a
$$

と定義する。

この exact-form statement は、Appendix F.4 の frame-curvature sign convention と一緒に読む。現在の convention では AX/MX の bulk identity に全体符号の反転が現れるが、これは exactness failure ではなく、endpoint functional の向き付き差には影響しない。

AX/MX では off shell に

$$
\int_{\Sigma_t}Q_{\rm NY}=6V_3r(t)^2\eta(t)
$$

を持ち、VT ではゼロである。したがって oriented endpoint contribution は

$$
\Delta Q_{\rm NY}
=6V_3\left(r_f^2\eta_f-r_i^2\eta_i\right)
$$

である。この boundary functional は $P_{\rm form}$ とは別の対象であり、 $P_{\rm form}=0$ から off-shell triviality は従わない。

### 5.4 Endpoint boundary conditions

本稿の既定 endpoint condition は

$$
\delta r=\delta\eta=\delta V=0
\qquad\text{at}\qquad t_i,t_f
$$

である。この condition のもとでは

$$
\delta\Delta Q_{\rm NY}=0
$$

となり、Nieh-Yan endpoint channel は variation principle と両立する。代替として $\delta Q_{\rm NY}=0$ または $Q_{\rm NY}=0$ を境界条件として課す flux-type strategy も考えられるが、AX/MX ではより制約的である。詳細は Appendix G に置く。

### 5.5 Boundary placement

本稿では

- EH/GHY matching と Dirichlet endpoint strategy を main text の boundary lemma として扱う。
- $Q_{\rm NY}$ の orientation, sign convention, exact-form relation は Appendix F に置く。
- $Weyl^2$ boundary completion は本稿の main branch では扱わず、future work とする。

### 5.6 射程と制限

- total derivative を bulk-only として除外することは本稿の main strategy ではない。
- $Q_{\rm NY}$ endpoint channel は Hamiltonian admissibility を単独で決定するものではない。
- $P_{\rm form}=0$ は $Q_{\rm NY}=0$ を含意しない。
- $Weyl^2$ boundary completion は Section 7 の local obstruction statement を消すためには用いない。
