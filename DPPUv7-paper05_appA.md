## Appendix A. Conventions / Hodge / epsilon

本付録は Section 2 の規約を表形式でまとめる。本文中の計算はすべてこの convention に従う。

### A.1 Signature and frame indices

| object | convention |
|---|---|
| signature | $(-,+,+,+)$ |
| frame metric | $\eta_{ab}=\mathrm{diag}(-1,+1,+1,+1)$ |
| time frame index | $0$ |
| spatial frame indices | $1,2,3$ |
| coframe | $e^0=Ndt,\ e^i=r\sigma^i$ |

### A.2 Epsilon symbol and tensor

epsilon symbol is combinatorial:

$$
\tilde\epsilon_{0123}=+1.
$$

Lorentzian epsilon tensor in an orthonormal frame satisfies

$$
\epsilon_{0123}=+1,\qquad
\epsilon^{0123}=-1.
$$

この符号差は任意の選択ではなく、時間 index を $\eta^{00}=-1$ で上げることから従う。

### A.3 Hodge table for two-forms

順序付き基底

$$
01,\ 02,\ 03,\ 12,\ 13,\ 23
$$

the Lorentzian Hodge dual is

| input | Hodge dual |
|---|---|
| $e^{01}$ | $-e^{23}$ |
| $e^{02}$ | $+e^{13}$ |
| $e^{03}$ | $-e^{12}$ |
| $e^{12}$ | $+e^{03}$ |
| $e^{13}$ | $-e^{02}$ |
| $e^{23}$ | $+e^{01}$ |

したがって、

$$
**=-1
$$

on 2-forms.

### A.4 Riemann and curvature two-form

curvature two-form は

$$
R^a{}_b=d\omega^a{}_b+\omega^a{}_c\wedge\omega^c{}_b.
$$

In components this matches

$$
R^a{}_{bcd}
=\partial_c\Gamma^a{}_{db}
-\partial_d\Gamma^a{}_{cb}
+\Gamma^a{}_{ce}\Gamma^e{}_{db}
-\Gamma^a{}_{de}\Gamma^e{}_{cb}.
$$

Appendix F の Nieh-Yan exact-form relation は、この curvature sign のもとで述べる。

### A.5 $S^3$ curvature normalization

主規約は

$$
{}^{(3)}R=\frac{6\chi}{r^2},\qquad \chi=1.
$$

Earlier DPPU computations often use $\chi=4$. When comparing expressions, replace

$$
4\longleftrightarrow \chi,\qquad
36\longleftrightarrow 9\chi.
$$

この付録では normalization rule だけを記録し、MX internal diagnostic の具体式は Appendix C.2 に置く。

### A.6 Legacy index map

Euclidean DPPU frame では

$$
(0,1,2)\ \text{for spatial directions},\qquad 3\ \text{for Euclidean fiber}.
$$

本稿の Lorentzian frame では、旧 index から新 index への写像を

$$
a_{\rm new}=(a_{\rm old}+1)\bmod 4.
$$

したがって、

| old | new | meaning |
|---|---|---|
| 0 | 1 | spatial |
| 1 | 2 | spatial |
| 2 | 3 | spatial |
| 3 | 0 | fiber to time |

置換 $(0,1,2,3)\mapsto(1,2,3,0)$ は奇置換である。したがって epsilon signs は写像後に再計算する必要があり、単なる relabelling では得られない。

### A.7 Lorentzian SD/ASD convention

2-form $\omega$ に対して、

$$
\omega^\pm=\frac12(\omega\mp i*\omega)
$$

gives

$$
*\omega^\pm=\pm i\,\omega^\pm.
$$

この convention は Appendix H の解釈でのみ用いる。main $\alpha=0$ Hamiltonian branch は real branch のままである。
