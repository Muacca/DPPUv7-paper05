## 2. Conventions and legacy index map

本節では、本稿全体で用いる Lorentzian convention を固定する。記号規約の詳細表は Appendix A に置き、本文では計算に必要な最小限のものだけを述べる。

### 2.1 Signature, frame, orientation

signature は

$$
\eta_{ab}=\mathrm{diag}(-1,+1,+1,+1)
$$

とする。frame index は $a,b,\ldots=0,1,2,3$、空間 frame index は $i,j,k=1,2,3$ とする。時間方向は $a=0$ である。

orientation は

$$
\epsilon_{0123}=+1,\qquad \epsilon^{0123}=-1
$$

で固定する。上付き epsilon の符号反転は $\eta^{00}=-1$ に由来する。以後、epsilon symbol と epsilon tensor は区別する。

### 2.2 Coframe ansatz

Lorentzian closed-FLRW coframe を

$$
e^0=N(t)\,dt,\qquad e^i=r(t)\,\sigma^i
$$

で定義する。 $\sigma^i$ は $S^3\simeq SU(2)$ の left-invariant 1-form であり、

$$
\int_{S^3}\sigma^1\wedge\sigma^2\wedge\sigma^3=V_3
$$

と書く。unit-round normalization では $V_3=2\pi^2$ である。

本稿の Lorentzian 縮約 framework とは、この coframe, lapse $N(t)$, scale factor $r(t)$, 非伝播的 torsion variables $\eta(t),V(t)$ を用い、lapse variation の前に $N=1$ を置かない縮約手順を指す。

### 2.3 $S^3$ normalization

本文では unit-round $S^3$ normalization を主規約とし、

$$
{}^{(3)}R=\frac{6\chi}{r^2},\qquad \chi=1
$$

を標準にする。ただし、従来の DPPU series では構造定数の規格化により同じ式が $\chi=4$ で表示されることがある。両者は curvature normalization の選択であり、branch status を変えない。本稿の数式では $\chi$ を残しておき、従来規格化との比較が必要な表だけで $\chi=4$ を明示する。

### 2.4 Hodge dual

Lorentzian 4D で 2-form $\omega$ に対して

$$
**\omega=-\omega
$$

である。したがって self-dual / anti-self-dual decomposition は複素化を必要とする:

$$
\omega^\pm=\frac12(\omega\mp i*\omega),\qquad *\omega^\pm=\pm i\,\omega^\pm.
$$

この点は Euclidean DPPU の real SD/ASD decomposition と異なる。Appendix H では、この差を $P_{\rm int}$ の解釈に限って補足する。

### 2.5 Riemann convention

Riemann tensor は既存 DPPU convention と同じ符号で用いる:

$$
R^a{}_{bcd}
=\partial_c\Gamma^a{}_{db}
-\partial_d\Gamma^a{}_{cb}
+\Gamma^a{}_{ce}\Gamma^e{}_{db}
-\Gamma^a{}_{de}\Gamma^e{}_{cb}.
$$

Nieh-Yan exact-form identity の bulk sign はこの curvature convention に依存する。Appendix F では、この convention のもとで AX/MX の $dQ_{\rm NY}$ relation が全体符号を伴うことを明示する。これは exact-form 性の破れではなく、curvature sign convention の選択である。

### 2.6 Torsion conventions

Einstein-Cartan connection は

$$
\omega^a{}_b=\bar\omega^a{}_b+K^a{}_b
$$

と書く。torsion 2-form は

$$
T^a=de^a+\omega^a{}_b\wedge e^b
$$

であり、 $K^a{}_b$ は contortion である。本稿では torsion kinetic term を導入しない。 $\eta(t)$ と $V(t)$ は時間依存を許すが、canonical momenta は primary constraints となる補助変数である。

### 2.7 Legacy index map

Euclidean DPPU convention では、Euclidean $S^1$ fiber が frame index $a=3$ に置かれ、空間 indices は $0,1,2$ であった。本稿では Lorentzian time を $a=0$ に置き、空間 indices を $1,2,3$ とする。対応写像は

$$
a_{\rm new}=(a_{\rm old}+1)\bmod 4
$$

である。この写像は epsilon の並びに奇置換を含むため、Euclidean 表の epsilon tensor と Hodge dual をそのまま適用することはできない。Appendix A.6 に対応表を置く。

### 2.8 Scope of conventions

本稿では上記 convention を固定し、以後の branch classification はこの convention の下で述べる。別 signature, 別 Riemann sign, または別 $S^3$ normalization に移る場合は、表現式の符号や係数は変化し得るが、主張の対象は本稿の convention に限定する。
