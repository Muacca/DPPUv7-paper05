## 7. Weyl-squared local-jet diagnostic: conformal silence and the LCW-HD-LD obstruction class

本節では、 $Weyl^2$ coupling $\alpha$ を持つ branch を main Hamiltonian branch から切り離し、local spin-2 jet における obstruction として扱う。 $Weyl^2$ 型の高階微分重力は Stelle 型の higher-derivative gravity [9] の文脈に属するが、本稿では Ostrogradsky 型の高階微分診断 [10] を restricted local jet の witness としてのみ用いる。 $\alpha=0$ EC+NY baseline は本節の obstruction 対象ではない。

### 7.1 Conformal silence on isotropic FLRW

closed-FLRW metric は conformally flat である。したがって isotropic ansatz 上では

$$
C_{\mu\nu\rho\sigma}C^{\mu\nu\rho\sigma}=0
$$

であり、 $Weyl^2$ term は $r(t),N(t)$ の isotropic equations に直接寄与しない。この性質を本稿では isotropic Weyl silence と呼ぶ。

ただし、これは $Weyl^2$ dynamics が ghost-free であることを意味しない。isotropic sector は spin-2 anisotropic perturbations を見ていないため、より広い homogeneous anisotropic local jet で検査する必要がある。

### 7.2 Anisotropic spin-2 activation

traceless symmetric basis $T_A$ ( $A=1,\ldots,5$) に沿った local jet を考える。quadratic acceleration sector では

$$
L_{W,{\rm jet}}
=\frac12 C\sum_A \ddot q_A^2
+D\,\dot N\sum_A \dot q_A\ddot q_A
+\text{lower-derivative terms}
$$

の形が現れる。係数は

$$
C=\frac{4V_3\alpha r^3}{N^3},\qquad
D=-\frac{4V_3\alpha r^3}{N^4}.
$$

したがって acceleration Hessian は

$$
H_{AB}^{\rm acc}
=\frac{\partial^2L_{W,{\rm jet}}}
{\partial\ddot q_A\partial\ddot q_B}
=\frac{4V_3\alpha r^3}{N^3}\delta_{AB}.
$$

$\alpha\neq0$ では rank は 5 であり、五つの canonical spin-2 directions が全て activated される。また $\dot N$ を含む witness が存在する。

![Fig. 3 — LCW Hessian rank](LaTeX/figures/fig3_hessian_rank.png)

**Fig. 3: LCW spin-2 acceleration Hessian rank.**  The $\alpha=0$ baseline has zero spin-2 acceleration Hessian, while the $\alpha\neq0$ LC Weyl-source branch has rank five and a lapse-sensitive $P_X$ witness. The diagram is a local homogeneous spin-2 jet diagnostic.

### 7.3 Restricted Ostrogradsky diagnostic

restricted jet において

$$
P_{X,A}
=C\ddot q_A+D\,\dot N\,\dot q_A
$$

を canonical obstruction diagnostic として用いると、

$$
\ddot q_A
=\frac{N^3}{4V_3\alpha r^3}P_{X,A}
+\frac{\dot N}{N}\dot q_A
$$

が得られる。これは full Dirac-Bergmann closure ではないが、 $\alpha\neq0$ branch に higher-derivative / lapse-sensitive witness が存在することを示す局所診断である。

### 7.4 The LCW-HD-LD obstruction class

本稿では、上記の obstruction を

$$
\text{LCW-HD-LD class}
$$

または LCW obstruction class と呼ぶ。初出での長い説明は「lapse-sensitive higher-derivative homogeneous spin-2 obstruction class」である。この class は次の三条件で特徴づけられる。

| item | statement |
|---|---|
| isotropic sector | conformally silent |
| homogeneous spin-2 local jet | acceleration Hessian rank $5$ for $\alpha\neq0$ |
| lapse sensitivity | $\dot N$ witness present in restricted canonical diagnostic |

$\alpha=0$ では Weyl sector が消え、この class は発動しない。したがって Section 4 の main EC+NY baseline は本節の obstruction に含まれない。

### 7.5 射程と制限

- 本節は $Weyl^2$ ghost-free theorem を主張しない。
- $\alpha<0$ の符号選択は Hessian sign を変えるが、derivative order と lapse witness を消さないため、安定性救済とは扱わない。
- full Dirac-Bergmann constraint closure は本稿の範囲外である。
- finite-amplitude anisotropic Hamiltonian は future work とする。
