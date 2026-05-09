## Appendix F. Nieh-Yan boundary orientation and sign conventions

本付録では $Q_{\rm NY}$ の exact-form primitive, endpoint orientation, sign convention を記録する。

### F.1 Definition

Nieh-Yan 4-form は

$$
N_{\rm NY}=T^a\wedge T_a-e^a\wedge e^b\wedge R_{ab}.
$$

exact-form primitive は

$$
Q_{\rm NY}=e^a\wedge T_a,
\qquad
dQ_{\rm NY}=N_{\rm NY}
$$

up to the global curvature sign convention specified in Appendix A.

### F.2 Direct evaluation for AX

AX では、

$$
T^i{}_{jk}=\frac{2\eta}{r}\epsilon^i{}_{jk}.
$$

torsion 2-forms は

$$
T^1=\frac{2\eta}{r}e^{23},\qquad
T^2=\frac{2\eta}{r}e^{31},\qquad
T^3=\frac{2\eta}{r}e^{12}.
$$

したがって、

$$
e^i\wedge T_i
=\frac{2\eta}{r}
\left(e^1\wedge e^{23}
+e^2\wedge e^{31}
+e^3\wedge e^{12}\right)
=\frac{6\eta}{r}e^{123}.
$$

ゆえに、

$$
\int_{\Sigma_t}Q_{\rm NY}^{\rm AX}
=6V_3r^2\eta.
$$

### F.3 VT and MX

VT では、

$$
T^i\propto e^0\wedge e^i.
$$

したがって $e^i\wedge T_i$ は repeated $e^i$ を含み vanish する。

$$
Q_{\rm NY}^{\rm VT}=0.
$$

MX is the sum of AX and VT; therefore

$$
Q_{\rm NY}^{\rm MX}=Q_{\rm NY}^{\rm AX}
=\frac{6\eta}{r}e^{123}.
$$

### F.4 Bulk exact-form sign

With the curvature sign convention of Appendix A, AX/MX satisfy

$$
dQ_{\rm NY}=-(T^a\wedge T_a-e^a\wedge e^b\wedge R_{ab})
$$

となる。一方、VT は両辺が自明にゼロである。これは convention statement であり、exact-form tracking の failure ではない。frame-curvature sign convention を反転すると AX/MX の bulk relation は反転するが、endpoint functional は変わらない。

### F.5 Endpoint orientation

oriented boundary は

$$
\partial\mathcal{M}=\Sigma_{t_f}-\Sigma_{t_i}.
$$

したがって、

$$
\int_{\partial\mathcal{M}}Q_{\rm NY}
=Q_{\rm NY}(t_f)-Q_{\rm NY}(t_i).
$$

AX/MX では、

$$
\int_{\partial\mathcal{M}}Q_{\rm NY}
=6V_3(r_f^2\eta_f-r_i^2\eta_i).
$$

VT では、

$$
\int_{\partial\mathcal{M}}Q_{\rm NY}=0.
$$

### F.6 Boundary condition compatibility

Under the endpoint condition

$$
\delta r=\delta\eta=\delta V=0
$$

one has

$$
\delta\left[6V_3(r_f^2\eta_f-r_i^2\eta_i)\right]=0.
$$

したがって $Q_{\rm NY}$ endpoint channel は main boundary strategy と両立する。

### F.7 注意

- MX local scalar $\theta_{\rm NY}2V\eta/r$ は exact endpoint functional と同一ではない。
- $P_{\rm form}=0$ does not imply $Q_{\rm NY}=0$ off shell.
- Orientation reversal changes the sign of the whole endpoint expression; it does not define a new branch.
