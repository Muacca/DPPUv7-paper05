## 4. Reduced action and Hamiltonian constraint

本節では、 $\alpha=0$ EC+NY branch の reduced action と Hamiltonian constraint を導出する。主眼は、新しい Friedmann 方程式を発見することではなく、Lorentzian convention のもとで lapse variation, torsion auxiliary equations, and boundary separation が同時に整合することを示す点にある。

### 4.1 Einstein-Hilbert reference

$$
A=\frac{3V_3}{\kappa^2}
$$

と置く。GHY 境界項と整合する total derivative を分離した後、EH bulk Lagrangian は

$$
L_{\rm EH}
=A\left(\chi Nr-\frac{r\dot r^2}{N}\right).
$$

direct Ricci reduction と ADM reduction の一致、および分離される total derivative の詳細は Appendix B.1--B.2 に置く。

canonical momentum は

$$
p_r=\frac{\partial L_{\rm EH}}{\partial\dot r}
=-\frac{2Ar\dot r}{N}.
$$

Hamiltonian は

$$
H=N\mathcal{C}_{\rm EH},\qquad
\mathcal{C}_{\rm EH}
=-\frac{p_r^2}{4Ar}-A\chi r.
$$

したがって vacuum closed-FLRW reference では

$$
\mathcal{C}_{\rm EH}=0
\quad\Longleftrightarrow\quad
\frac{\dot r^2}{N^2}+\chi=0.
$$

この式は vacuum reference の constraint であり、実時間 vacuum solution の存在を主張するものではない。matter や cosmological term を加えれば通常の Friedmann form に移る。

### 4.2 EC+NY reduced branch functions

$\alpha=0$ EC+NY branch では reduced Lagrangian を

$$
L_{\rm red}
=Ar\left(NF-\frac{\dot r^2}{N}\right)
$$

と整理できる。branch function $F$ は、unit-round curvature parameter $\chi$ を残して次のように書ける。ここで H0/H1/H2/H3 labels は Section 8 の Lorentzian branch taxonomy における LZ-H0/LZ-H1/LZ-H2/LZ-H3 と対応する。なお、 $\chi=4$ の場合は $S^3$ normalization 表示となる。

| branch | torsion content | $F$ |
|---|---|---|
| H0 | none | $\chi$ |
| H1 / AX | $\eta$ | $\chi-\eta^2$ |
| H2 / VT | $V$ | $\chi+\dfrac{V^2r^2}{9}$ |
| H3 / MX | $\eta,V$ | $\chi-\eta^2+\dfrac{V^2r^2}{9}+\dfrac{2}{3}V\eta\kappa^2r\theta_{\rm NY}$ |

### 4.3 Hamiltonian constraint

一般 branch function $F$ に対して

$$
p_r=-\frac{2Ar\dot r}{N},\qquad
\mathcal{C}
=-\frac{p_r^2}{4Ar}-ArF.
$$

lapse variation は

$$
\frac{\partial L_{\rm red}}{\partial N}
=Ar\left(F+\frac{\dot r^2}{N^2}\right)=0
$$

を与える。すなわち

$$
\boxed{\mathcal{C}=0}
\qquad\Longleftrightarrow\qquad
\frac{\dot r^2}{N^2}+F=0.
$$

torsion auxiliary equations を代入した $F_\ast$ に対して同じ形が保たれる。実数 $\theta_{\rm NY}$ の $\alpha=0$ branch では下記のように $F_\ast=\chi$ に戻るため、torsion は Hamiltonian constraint の構造を破らない。

### 4.4 Torsion auxiliary equations

$N$ と $r$ を固定した algebraic variation により、

$$
\frac{\partial F}{\partial\eta}=0,\qquad
\frac{\partial F}{\partial V}=0
$$

が得られる。AX では $\eta=0$、VT では $V=0$ である。MX では

$$
V\kappa^2r\theta_{\rm NY}-3\eta=0,
$$

$$
Vr+3\eta\kappa^2\theta_{\rm NY}=0
$$

となる。連立すると

$$
Vr(1+\kappa^4\theta_{\rm NY}^2)=0.
$$

したがって real $\theta_{\rm NY}$ では

$$
V=0,\qquad \eta=0
$$

が得られる。複素 parameter で $1+\kappa^4\theta_{\rm NY}^2=0$ を許す場合には degeneracy が生じるが、これは本稿の main real branch の範囲外とする。

### 4.5 Primary and secondary constraints

total Hamiltonian は

$$
H_T=N\mathcal{C}
+\lambda_Np_N+\lambda_\eta p_\eta+\lambda_Vp_V
$$

である。primary constraints は

$$
p_N=0,\qquad p_\eta=0,\qquad p_V=0.
$$

preservation conditions はまず

$$
\dot p_N=-\mathcal{C}\approx0,
\qquad
\dot p_\eta=-ArN\,\partial_\eta F\approx0,
\qquad
\dot p_V=-ArN\,\partial_VF\approx0
$$

を与える。したがって $\partial_\eta F=0$ と $\partial_VF=0$ は、 $\eta,V$ の multipliers を直接決める式ではなく、primary constraints $p_\eta=p_V=0$ から生じる secondary auxiliary constraints である。次の段階でこれら secondary constraints を保存すると、schematically

$$
\frac{d}{dt}
\begin{pmatrix}
\partial_\eta F\\
\partial_VF
\end{pmatrix}=
H_{\rm aux}
\begin{pmatrix}
\lambda_\eta\\
\lambda_V
\end{pmatrix}
+\text{known }(r,N,p_r)\text{ terms}
\approx0
$$

となる。real $\theta_{\rm NY}$ branch では auxiliary Hessian $H_{\rm aux}=\partial^2F/\partial(\eta,V)^2$ が非退化であるため、 $\lambda_\eta,\lambda_V$ が固定され、追加の auxiliary tertiary constraint は生じない。したがって torsion は非伝播的補助変数として閉じる。

### 4.6 Claim 1

以上より、 $\alpha=0$ EC+NY Lorentzian closed-FLRW branch は、lapse variation による Hamiltonian constraint と torsion auxiliary equations の両方に対して admissible である。この主張は、 $\alpha\neq0$ Weyl-source branch の admissibility を含まない。 $Weyl^2$ sector は Section 7 で別の局所診断対象として扱う。

### 4.7 射程と制限

- 本節は full Bianchi IX anisotropic Hamiltonian を扱わない。
- 本節の Hamiltonian 許容性は $\alpha=0$ branch に限定される。
- vacuum closed-FLRW reference constraint は実時間 vacuum solution の存在主張ではない。
- $\alpha\neq0$ Weyl-source branch については Section 7--8 の local-jet obstruction statement を参照する。
