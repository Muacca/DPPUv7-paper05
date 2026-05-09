## 3. Lorentzian minisuperspace and coframe gauge

本節では、closed-FLRW ansatz, Levi-Civita connection, EC torsion modes, および spin-2 local jet の変数を定義する。ここで固定した ansatz が Section 4--8 のすべての縮約計算の土台になる。

### 3.1 Closed-FLRW metric

時空は

$$
\mathcal{M}=S^3\times[t_i,t_f]
$$

であり、計量は

$$
ds^2=-N(t)^2\,dt^2+r(t)^2\,d\Omega_3^2
$$

とする。 $d\Omega_3^2=\delta_{ij}\sigma^i\sigma^j$ は unit-round $S^3$ の metric であり、空間曲率は

$$
{}^{(3)}R=\frac{6\chi}{r^2}
$$

である。本文の主規約は $\chi=1$ である。

### 3.2 Coframe and volume

coframe は

$$
e^0=N\,dt,\qquad e^i=r\,\sigma^i
$$

である。volume form は

$$
\mathrm{vol}_4=e^0\wedge e^1\wedge e^2\wedge e^3
=Nr^3\,dt\wedge\sigma^1\wedge\sigma^2\wedge\sigma^3.
$$

したがって minisuperspace action の空間積分では $V_3$ が全体係数として現れる。

### 3.3 Levi-Civita curvature

Levi-Civita connection は

$$
\bar\omega^0{}_i=\frac{\dot r}{Nr}\,e^i,\qquad
\bar\omega^i{}_j=\frac{\sqrt{\chi}}{r}\epsilon^i{}_{jk}e^k
$$

と書ける。Ricci scalar は lapse を保持した形で

$$
\bar R
=\frac{6}{N^2}
\left(
\frac{\ddot r}{r}
-\frac{\dot N\dot r}{Nr}
+\frac{\dot r^2}{r^2}
+\frac{N^2\chi}{r^2}
\right).
$$

この式から total derivative

$$
\frac{d}{dt}\left(\frac{3V_3r^2\dot r}{\kappa^2N}\right)
$$

を分離すると、Section 4 で用いる EH bulk Lagrangian が得られる。

### 3.4 Einstein-Cartan connection

EC connection は

$$
\omega^a{}_b=\bar\omega^a{}_b+K^a{}_b
$$

であり、curvature は

$$
R^a{}_b[\omega]
=\bar R^a{}_b+\bar D K^a{}_b+K^a{}_c\wedge K^c{}_b
$$

である。 $K^a{}_b$ は torsion 2-form $T^a$ と等価な contortion variable であり、本稿では $\eta(t),V(t)$ によって homogeneous に parametrise する。

### 3.5 AX, VT, and MX torsion modes

AX mode は spatial axial torsion であり、

$$
T^i{}_{jk}=\frac{2\eta(t)}{r(t)}\epsilon^i{}_{jk},\qquad
T^0{}_{ij}=0
$$

を非零成分とする。VT mode は vector torsion であり、

$$
T^i{}_{0j}=\frac{V(t)}{N(t)}\delta^i_j,\qquad
T^i{}_{j0}=-\frac{V(t)}{N(t)}\delta^i_j
$$

を非零成分とする。MX mode は AX と VT の重ね合わせであり、 $\eta(t)$ と $V(t)$ の両方を含む。

いずれの mode でも $\dot\eta,\dot V$ を持つ kinetic term は導入しない。したがって torsion variables は Section 4 で algebraic constraints によって処理される。

### 3.6 Spin-2 local jet variables

$Weyl^2$ term の検査には、traceless symmetric $3\times3$ matrices の正規直交基底

$$
T_A,\qquad A=1,\ldots,5,\qquad
\mathrm{tr}(T_A)=0,\quad \mathrm{tr}(T_AT_B)=\delta_{AB}
$$

を用いる。anisotropic perturbation は局所的に

$$
h_{ij}=r(t)^2
\left[\exp\left(\sum_{A=1}^{5}q_A(t)T_A\right)\right]_{ik}
\left[\exp\left(\sum_{A=1}^{5}q_A(t)T_A\right)\right]_{jk}
$$

の quadratic jet として扱う。Section 7 では $q_A=0$ 近傍で $\ddot q_A$ と $\dot N$ への依存を抽出する。これは full finite-amplitude Bianchi IX analysis ではない。

### 3.7 Minisuperspace assumptions

本稿では次の仮定を置く。

1. spatial dependence は homogeneous ansatz により除外される。
2. shift は closed isotropic sector と両立する物理自由度を持たないため $0$ とする。
3. lapse $N(t)$ は variation の後にのみ gauge fixing できる。
4. $\alpha=0$ branch では dynamical variable は $r(t)$ のみであり、 $N,\eta,V$ は制約変数または補助変数である。
5. $\alpha\neq0$ Weyl-source branch は Section 7--8 の局所診断対象であり、main Hamiltonian branch ではない。

本稿の Lorentzian curvature, Hodge, and Pontryagin diagnostics は、同一の凍結規約に基づく symbolic implementation で確認する。実装基盤は、trivial spacetime limit での Riemann/Ricci 一致、Lorentzian Hodge relation $**=-1$、legacy index map の round-trip consistency、および form-Hodge Pontryagin density の定義固定を独立に検査している。再現性に関する対応表は Appendix I にまとめる。
