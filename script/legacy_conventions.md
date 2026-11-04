# Comparison with legacy conventions

[日本語](legacy_conventions_ja.md) · [Calculation guide](README.md)

This note provides conversions for comparing v1 outputs with the geometric conventions used from v2 onward. The current calculation uses the physical sphere radius and geometric torsion directly.

For comparisons with the earlier $`c=4`$ engine, let $`\rho`$ be its radius parameter and $`(\eta_{\tau},V_{\tau})`$ its input amplitudes. Its contortion convention gives geometric torsion $`T=-\tau`$. The simultaneous dictionary to the present physical radius and amplitudes is

Equation (A-03).

$$
\rho=2r,\quad\eta_{\tau}=-2\eta,\quad V_{\tau}=-V,\quad
V_{3}^{\mathrm{old}}=V_{3}/8,\quad p_{\rho}=p_{r}/2,\quad
\frac{V_{3}^{\mathrm{old}}\rho^3}{N^3}=\frac{V_{3}r^3}{N^3}.
$$

Time derivatives transform by the same constant factors, giving the same volume, highest-derivative coefficient and curvature components. For the form-Hodge convention used by the earlier API, $`P_{\rm form}^{\rm old}=-\mathcal P/2`$ on the same geometric tensor. The accompanying code uses the physical-radius convention directly.

## Internal-dual contractions

Covariant scalar and frame sum:

$$
\mathcal B=\frac1{16}\epsilon^{abef}R_{abcd}R_{ef}{}^{cd}=3(wy-xz),\qquad
\mathcal B_{\mathrm{frame}}=3(wy+xz).
$$

For comparison, $`\mathcal B_{\mathrm{frame}}`$ is the sum over $`c\lt d`$ with unit form-index weights in place of $`g^{cc}g^{dd}`$. For blocks $`(x,y,z,w)=(1,2,3,4)`$, a boost with $`\cosh\chi=5/4`$ and $`\sinh\chi=3/4`$ leaves $`\mathcal B=15`$, while the frame sum changes from $`33`$ to $`231/4`$. The two expressions coincide on the static subfamily $`z=0`$. This comparison makes explicit the metric factors required for a Lorentz scalar and distinguishes the internal-dual contraction from the exterior product defining $`\mathcal P`$.
