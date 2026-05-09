## 8. Lorentzian branch classification

本節では、 $\alpha=0$ main branch, Weyl-source diagnostic branches, and EC Weyl-source quarantine branches を同じ表で整理する。branch labels は本節で正式に導入する。

### 8.1 LZ-H0: no-torsion baseline

LZ-H0 は pure EH Lorentzian closed-FLRW reference branch である。Hamiltonian constraint は Section 4.1 の

$$
\mathcal{C}_{\rm EH}
=-\frac{p_r^2}{4Ar}-A\chi r=0
$$

であり、boundary treatment は Section 5 の EH/GHY lemma に従う。これは比較基準であり、torsion response を持たない。

### 8.2 LZ-H1/H2/H3: $\alpha=0$ EC+NY branches

LZ-H1 は AX, LZ-H2 は VT, LZ-H3 は MX の $\alpha=0$ EC+NY branches である。real $\theta_{\rm NY}$ では torsion auxiliary equations が代数的に閉じるため、H1/H2/H3 は Hamiltonian constraint と矛盾しない。

H3 / MX は H1/H2 と比べて条件付きの扱いを必要とする。理由は、MX sector では Section 6.2 の $P_{\rm int}^{\rm MX}$ と local Nieh-Yan scalar が別の diagnostic channel として現れるからである。ただし、これは $P_{\rm form}=0$ と矛盾せず、Hamiltonian admissibility を破るものでもない。

### 8.3 LZ-W0: Weyl conditional diagnostic

LZ-W0 は torsionless Weyl diagnostic slice である。isotropic FLRW では $Weyl^2$ が共形平坦性により沈黙するため、 $\alpha\neq0$ の影響は見えない。しかしこの silence は anisotropic spin-2 directions を調べない statement である。したがって LZ-W0 は main dynamical branch ではなく、Section 7 への bridge として扱う。

### 8.4 LZ-LCW: obstructed Weyl-source branch

LZ-LCW は $\alpha\neq0$ Levi-Civita Weyl-source branch である。Section 7 の LCW obstruction class により、homogeneous spin-2 local jet では rank-five acceleration Hessian と $\dot N$ witness が現れる。したがって LZ-LCW は局所的に obstructed と分類する。ただしこれは full ghost theorem ではない。

### 8.5 Local ECW spin-2 jet quarantine

EC connection を Weyl source に用いる $\alpha\neq0$ branches を ECW-AX, ECW-VT, ECW-MX と呼ぶ。ここで ECW は EC Weyl-source を表す本稿内の branch label である。

本稿の local diagnostic は、time-dependent contortion を含む EC Weyl-source sector の full auxiliary-breakdown analysis ではなく、より保守的な non-cancellation statement として読む。AX/MX の torsion-momentum witnesses は auxiliary sector の追加解析を動機づけるが、本稿で必要な主張は、tested local jet において LCW metric witness が torsion modes によって消えない、という弱いが直接検査可能な statement である。

**Local ECW spin-2 non-cancellation criterion.**
本稿で扱う Lorentzian homogeneous $S^3$ spin-2 local jet において、 $\alpha\neq0$ の EC Weyl-source branch では、AX/VT/MX のいずれも LCW-HD-LD metric witness を cancel しない。ここで cancel とは、spin-2 acceleration Hessian witness $H_{AB}^{\rm acc}$ と lapse-sensitive $\dot N$ witness の両方を消すことを意味する。AX/MX はさらに torsion-momentum witness を追加し、VT は追加 torsion-momentum witness を持たないが、 $P_X$ の $\dot N$ witness と $P_Q$ companion witness を残す。

mode ごとの分類は次の通りである。

| branch | LCW witness | ECW effect | classification |
|---|---|---|---|
| ECW-AX | retained | torsion-momentum witness added | strengthened local quarantine |
| ECW-VT | retained | no torsion-momentum witness, but no cancellation | quarantine retained |
| ECW-MX | retained | torsion-momentum witness added | strengthened local quarantine |

VT の扱いには二つの異なる見方がある。source decomposition では VT の contortion time-derivative contribution が消えるため、LCW metric witness を新規に強めるわけではない。一方、canonical obstruction diagnostic では $P_X$ の $\dot N$ dependence を除去せず、 $P_Q$ companion witness も現れる。このため VT は torsion-auxiliary breakdown ではないが、cancelling branch でもない。

### 8.6 Branch taxonomy table

| branch | definition | status in this paper |
|---|---|---|
| LZ-H0 | pure EH reference | admissible reference |
| LZ-H1 | $\alpha=0$ EC+NY AX | main admissible baseline |
| LZ-H2 | $\alpha=0$ EC+NY VT | main admissible baseline |
| LZ-H3 | $\alpha=0$ EC+NY MX | conditionally admissible; internal channel tracked |
| LZ-W0 | isotropic Weyl diagnostic | conditional bridge only |
| LZ-LCW | $\alpha\neq0$ LC Weyl-source | locally obstructed |
| ECW-AX | $\alpha\neq0$ EC Weyl-source AX | locally quarantined, strengthened |
| ECW-VT | $\alpha\neq0$ EC Weyl-source VT | locally quarantined, not strengthened |
| ECW-MX | $\alpha\neq0$ EC Weyl-source MX | locally quarantined, strengthened |

### 8.7 射程と制限

- ECW quarantine は local homogeneous spin-2 jet の statement である。
- full ECW ghost theorem は主張しない。
- finite-amplitude EC-Weyl theorem は主張しない。
- $\alpha=0$ EC+NY baseline は quarantine 対象ではない。
- $P_Q$ companion witness は genuine cancellation of the lapse-sensitive witness ではない。
