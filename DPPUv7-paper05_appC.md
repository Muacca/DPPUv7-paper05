## Appendix C. $P_{\rm form}$ / $P_{\rm int}$ computation details

本付録では Section 6 で用いた二つの Pontryagin-type contractions を記録する。

### C.1 Form-Hodge channel

form-Hodge density は

$$
P_{\rm form}
=\frac14 R^{ab}{}_{cd}(*R_{ab})^{cd}.
$$

Hodge star は internal pair $(a,b)$ ではなく form pair $(c,d)$ に作用する。Appendix A の Lorentzian Hodge table により

$$
**=-1
$$

が 2-forms 上で成り立つ。本稿で扱う homogeneous EC branches では、この contraction において curvature blocks が cancel する。

| mode | $P_{\rm form}$ |
|---|---|
| AX | $0$ |
| VT | $0$ |
| MX | $0$ |

これは curvature が自明に消えるという意味ではない。 $S^3$ normalization では、代表的に

$$
R_{12,12}^{\rm AX}
=-\frac{(\eta-2)(\eta+2)}{r^2},
\qquad
R_{12,12}^{\rm VT}
=\frac{V^2r^2+36}{9r^2},
$$

また MX では

$$
R_{01,23}^{\rm MX}
=\frac{2V\eta}{3r},
\qquad
R_{12,12}^{\rm MX}
=\frac{V^2r^2-9\eta^2+36}{9r^2}
$$

のような finite curvature blocks が残る。form-Hodge contraction は form-pair duality と Lorentzian raising sign を含むため、これらの代表 block が直接 $P_{\rm form}$ の非零項になるのではなく、全体 contraction で exact zero になる。これが main text で用いる form-channel claim である。

### C.2 Internal-pair channel

internal-pair diagnostic は internal indices に対する Pfaffian-like contraction である。代表的な Lorentzian normalization は

$$
P_{\rm int}=\sum_{c \lt d}\frac18
{\epsilon}_{\eta}^{abef}{R}_{ab,cd}{R}_{ef,cd}.
$$

ここで $\epsilon_\eta^{0123}=-1$ である。この contraction は Hodge-channel density と同じではない。

older curvature normalization $\chi=4$ の $S^3$ MX では、

$$
P_{\rm int}^{\rm MX}
=\frac{2V\eta(-V^2r^2+9\eta^2-36)}{9r^3}.
$$

In symbolic $\chi$ notation this is

$$
P_{\rm int}^{\rm MX}
=\frac{2V\eta(-V^2r^2+9\eta^2-9\chi)}{9r^3}.
$$

AX と VT sectors は vanish する。

$$
P_{\rm int}^{\rm AX}=P_{\rm int}^{\rm VT}=0.
$$

### C.3 Euclidean comparison

In the Euclidean internal channel, the MX expression has the opposite sign in the $V^2r^2$ term:

$$
P_{\rm int,E}^{\rm MX}
=\frac{2V\eta(V^2r^2+9\eta^2-9\chi)}{9r^3}.
$$

Lorentzian sign change は矛盾ではない。これは Lorentzian epsilon raising と Lorentzian EC curvature structure から従う。

### C.4 Summary table

| quantity | AX | VT | MX | role |
|---|---:|---:|---:|---|
| $P_{\rm form}$ | $0$ | $0$ | $0$ | main form-Hodge diagnostic |
| $P_{\rm int}$ | $0$ | $0$ | nonzero off shell | internal-pair diagnostic |
| $\Lambda_{\rm NY}^{\rm MX}$ | n/a | n/a | $\theta_{\rm NY}2V\eta/r$ | local NY scalar channel |

nonzero MX entries は real auxiliary solution $\eta=V=0$ 上では vanish するが、off-shell に存在することが diagnostic dictionary にとって重要である。
