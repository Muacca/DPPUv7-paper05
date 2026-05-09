## 6. Pontryagin and Nieh-Yan diagnostic channels

本節では、 $P_{\rm form}$, $P_{\rm int}$, $P_X$, $P_Q$, $Q_{\rm NY}$ を相互に独立した診断量として導入する。これらは同じ「奇パリティ」または「境界」言語の近傍に現れるが、数学的 level も paper role も異なる。

### 6.1 $P_{\rm form}$ preservation in the Lorentzian branch

form-Hodge Pontryagin density を

$$
P_{\rm form}
=\frac14 R^{ab}{}_{cd}(*R_{ab})^{cd}
$$

と定義する。Hodge star は form indices に作用し、Lorentzian signature では $**=-1$ である。

本稿の Lorentzian closed-FLRW EC branch では、AX/VT/MX の全てについて

$$
P_{\rm form}=0
$$

が成り立つ。このゼロは curvature block が全て消えるという意味ではなく、form-Hodge contraction における代数的 cancellation による。したがって $P_{\rm form}=0$ は強い form-channel statement である一方、別の contraction で定義される診断量まで消すものではない。

### 6.2 $P_{\rm int}$ channel split and MX internal nonzero

internal-pair diagnostic $P_{\rm int}$ は、curvature pair の internal indices 側に Pfaffian 型 contraction を取る量である。Lorentzian では metric-aware epsilon により $\epsilon^{0123}=-1$ が入るため、Euclidean expression と同じ符号構造にはならない。curvature normalization $\chi$ を残すと、MX sector では標準 Pfaffian normalization において

$$
P_{\rm int}^{\rm MX}
=\frac{2V\eta(-V^2r^2+9\eta^2-9\chi)}{9r^3}
$$

である。AX と VT では $P_{\rm int}=0$ である。従来の $\chi=4$ 表示、Euclidean comparison、および contraction の詳細は Appendix C に置く。

この $P_{\rm int}^{\rm MX}$ は internal diagnostic channel であり、form-Hodge Pontryagin density ではない。したがって

$$
P_{\rm form}=0,\qquad P_{\rm int}^{\rm MX}\neq0
$$

は矛盾ではない。また、 $P_{\rm int}$ の非零性は $\alpha=0$ Hamiltonian constraint を破らない。MX branch では、local Nieh-Yan scalar channel

$$
\Lambda_{\rm NY}^{\rm MX}(t)
=\theta_{\rm NY}\frac{2V(t)\eta(t)}{r(t)}
$$

も現れるが、これは exact endpoint functional $Q_{\rm NY}$ とは別の reduced local scalar である。

さらに、real auxiliary solution では $\eta=V=0$ となるため、 $P_{\rm int}^{\rm MX}$ と $\Lambda_{\rm NY}^{\rm MX}$ は on shell で vanish する。したがってここでの nonzero statement は off-shell diagnostic dictionary に属し、Hamiltonian inadmissibility の主張ではない。

### 6.3 Five diagnostic quantities

本稿で使う五つの診断量は同じ algebraic channel ではない。 $P_{\rm form}$ は form-Hodge Pontryagin diagnostic、 $P_{\rm int}$ は internal-pair diagnostic、 $Q_{\rm NY}$ は exact-form boundary primitive である。一方、 $P_X$ と $P_Q$ は Section 7--8.5 で用いる Weyl local-jet の canonical obstruction diagnostics であり、Pontryagin densities ではない。

したがって、 $P_{\rm form}=0$ から $P_{\rm int}=0$ や $Q_{\rm NY}=0$ は従わない。また、 $P_X$ の lapse witness が残る場合、 $P_Q$ companion witness の存在は local cancellation criterion の成立を意味しない。ここで cancellation とは、spin-2 acceleration Hessian witness と lapse-sensitive $\dot N$ witness の両方が消えることを指す。五つの channel の full table、mode-by-diagnostic matrix、および視覚的 firewall は Appendix E に置く。

### 6.4 $Q_{\rm NY}$ as a boundary channel

Nieh-Yan exact-form primitive は

$$
Q_{\rm NY}=e^a\wedge T_a
$$

である。これは endpoint functional を持つ boundary channel であり、 $P_{\rm form}$ や $P_{\rm int}$ とは別の対象である。したがって、 $P_{\rm form}=0$ であっても $Q_{\rm NY}$ の off-shell endpoint functional は消えるとは限らない。bulk exact-form identity の全体符号は frame-curvature convention に依存するため、endpoint formula は Section 5.3 で用い、sign convention と boundary orientation は Appendix F で詳述する。

### 6.5 射程と制限

- $P_{\rm form}=0$ から $P_{\rm int}=0$ は従わない。
- $P_{\rm form}=0$ から $Q_{\rm NY}=0$ は従わない。
- $P_{\rm int}^{\rm MX}\neq0$ は Hamiltonian inadmissibility を意味しない。
- $P_X$ と $P_Q$ は canonical obstruction diagnostics であり、Pontryagin densities ではない。
- anomaly / chirality の言葉は Section 9.2 の weak analogy に限定する。
