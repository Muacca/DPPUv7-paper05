## Appendix D. Weyl-squared local-jet diagnostic and ECW non-cancellation

本付録では Section 7 と Section 8.5 を補足する。

### D.1 Conformal silence

isotropic FLRW では、

$$
C_{\mu\nu\rho\sigma}=0.
$$

したがって、

$$
\int\sqrt{|g|}\,C^2
$$

は isotropic equations を変更しない。これは silence statement であり、stability theorem ではない。

### D.2 Canonical spin-2 quintet

$T_A$ を traceless symmetric orthonormal basis とする。

$$
\mathrm{tr}(T_A)=0,\qquad
\mathrm{tr}(T_AT_B)=\delta_{AB}.
$$

local jet は $q_A=0$ で評価し、 $\ddot q_A$ と lapse derivative coupling に関して quadratic な項を保持する。五つの single-component directions 全てで、

$$
H_{AA}^{\rm acc}=\frac{4V_3\alpha r^3}{N^3},
\qquad
\frac{\partial^3L}{\partial\dot N\,\partial\dot q_A\,\partial\ddot q_A}
=-\frac{4V_3\alpha r^3}{N^4}.
$$

この quadratic isotropic point では mixed Hessian entries は vanish する。

$$
H_{AB}^{\rm acc}=0,\qquad A\neq B.
$$

これは arbitrary finite-amplitude spin-2 mixing についての statement ではない。

### D.3 Restricted Ostrogradsky variables

代表的な local Lagrangian は

$$
L_{W,{\rm jet}}
=\frac12 C\sum_A\ddot q_A^2
+D\dot N\sum_A\dot q_A\ddot q_A
+\cdots
$$

ここで

$$
C=\frac{4V_3\alpha r^3}{N^3},
\qquad
D=-\frac{4V_3\alpha r^3}{N^4}.
$$

次を定義する。

$$
P_{X,A}=C\ddot q_A+D\dot N\dot q_A.
$$

$\alpha\neq0$ ではこれは invert できる。

$$
\ddot q_A
=\frac{N^3P_{X,A}}{4V_3\alpha r^3}
+\frac{\dot N}{N}\dot q_A.
$$

この diagnostic に $\dot N$ が現れることが、LCW obstruction class で用いる lapse-sensitive witness である。

### D.4 LCW-HD-LD class

LCW-HD-LD class は次で特徴づけられる。

| condition | value |
|---|---|
| Weyl coupling | $\alpha\neq0$ |
| isotropic branch | Weyl silent |
| spin-2 acceleration Hessian | rank $5$ |
| lapse witness | present |
| diagnostic level | local homogeneous jet |

この diagnostic で許容 window として残るのは $\alpha=0$ である。

### D.5 EC Weyl-source comparison

EC Weyl-source branches では、torsion terms が LCW metric witness を cancel するかを検査する。本稿の local jet では、ECW-minus-LCW contribution は $H_{AA}$ や $\dot N$ terms を cancel しない。したがって LCW witness は AX, VT, MX の全てで保持される。

### D.6 Mode classification

| mode | metric witness | torsion-momentum witness | result |
|---|---|---|---|
| AX | retained | present | quarantine strengthened |
| VT | retained | absent | quarantine retained |
| MX | retained | present | quarantine strengthened |

AX/MX では torsion-velocity terms が local canonical witnesses を追加する。VT ではこれらの追加 torsion-momentum terms は存在しないが、もとの lapse witness は残り、companion $P_Q$ terms が現れる。

### D.7 ECW non-cancellation criterion check

本稿で用いる criterion は、ECW torsion modes が LCW branch の spin-2 acceleration Hessian witness と lapse-sensitive $\dot N$ witness の両方を消すかどうかを問う local-jet diagnostic である。この criterion は次の三つの local facts から従う。

1. LCW branch は $\alpha\neq0$ で nonzero spin-2 acceleration Hessian と lapse witness を持つ。
2. LC Weyl source を EC Weyl source に置き換えても、AX/VT/MX local jet ではそれらの metric witnesses は差し引かれない。
3. 残る canonical diagnostics は rescue cancellation を示さない。AX/MX は torsion-momentum witnesses を追加し、VT は LCW $P_X$ witness を残したまま $P_Q$ companion witnesses を持つ。

この criterion check は、torsion variables の full time-dependent auxiliary-breakdown structure を解いたものではない。その強い問題は future work に残し、本稿では metric witness retention と canonical non-cancellation だけを local diagnostic の根拠として用いる。

したがって、tested local homogeneous spin-2 jet の範囲では、三つの EC Weyl-source modes は全て $\alpha=0$ baseline から隔離される。

### D.8 注意

- この結果は full finite-amplitude theorem ではない。
- この結果は full Dirac-Bergmann ghost theorem ではない。
- VT はこの jet では torsion-auxiliary breakdown とは呼ばない。
- $\alpha=0$ EC+NY branch は quarantine 対象から除外される。
