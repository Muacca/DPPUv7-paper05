# DPPUv7-paper05: Lorentzian Einstein-Cartan Minisuperspace with Nieh-Yan Torsion: Hamiltonian Branches, Pontryagin Diagnostics, and Weyl-Source Obstructions

*Nieh-Yan torsion を持つ Lorentzian Einstein-Cartan minisuperspace：Hamiltonian branch、Pontryagin diagnostics、Weyl-source obstruction*

---

## Abstract

本稿では、Einstein-Cartan gravity with a Nieh-Yan term を Lorentzian closed-FLRW $S^3$ minisuperspace に縮約し、 $\alpha=0$ の EC+NY branch を主たる Hamiltonian-許容 branchとして定式化する。lapse $N(t)$ を変分まで保持し、EH bulk action, GHY 型境界項, 非伝播的 torsion variables $\eta(t),V(t)$ の代数制約を同一規約で扱うことで、closed-FLRW Hamiltonian constraint と torsion auxiliary sector が矛盾なく閉じることを示す。第二に、form-Hodge Pontryagin density $P_{\rm form}$ と internal-pair diagnostic $P_{\rm int}$ を分離し、本稿の Lorentzian 縮約 branch では $P_{\rm form}$ が厳密にゼロである一方、MX sector では $P_{\rm int}$ が別の internal channel として非零になり得ることを整理する。この非零性は Hamiltonian 許容性を破るものではない。第三に、 $Weyl^2$ coupling $\alpha$ を持つ Levi-Civita Weyl-source branch は、isotropic FLRW では共形平坦性により沈黙するが、homogeneous spin-2 local jet では lapse-sensitive spin-2 Weyl obstruction を示す。最後に、EC connection を Weyl source に用いる branch について、AX/VT/MX torsion modes のいずれもこの Weyl witness を局所的に cancel しないことを、検査済み spin-2 jet の範囲で local non-cancellation criterion として述べる。これは full ghost theorem ではなく、finite-amplitude EC-Weyl theorem でもないが、tested homogeneous spin-2 local-jet class の範囲で、 $\alpha=0$ baseline と $\alpha\neq0$ Weyl-source branch を分離するための十分な局所診断を与える。

---

## 1. Introduction

### 1.1 背景

DPPU series [1--5] では、Euclidean product geometry, homogeneous torsion modes, Pontryagin-type diagnostics, および geometric response dictionary が順に整備されてきた。本稿の目的は、それらを Lorentzian signature $(-,+,+,+)$ の closed-FLRW $S^3$ branch に移し、Euclidean response vocabulary をそのまま安定性主張として輸入するのではなく、Hamiltonian constraint, boundary variational consistency, Pontryagin channel split, Weyl higher-derivative obstruction という Lorentzian 側の判定基準で再構成することである。

対象は

$$
S^3\times [t_i,t_f],\qquad
ds^2=-N(t)^2dt^2+r(t)^2d\Omega_3^2
$$

で与えられる homogeneous Lorentzian minisuperspace である。Einstein-Cartan torsion framework は first-order gravity with spin/torsion の標準的背景 [6] として用いる。torsion は AX, VT, MX の非伝播的 modes として導入し、 $\eta(t)$ と $V(t)$ は速度項を持たない補助変数として扱う。主 branch では $Weyl^2$ term を action の dynamical sector には入れず、 $\alpha=0$ EC+NY baseline として閉じる。

Lorentzian torsion cosmologies and parity-violating gravitational models have also been studied through Chern-Simons modified gravity [12], parity-violating Friedmann/Copernican cosmologies [13,14], and Poincare-gauge torsion cosmology [15,16]. In many of these settings, the Pontryagin or Chern-Simons sector is introduced as a dynamical ingredient of the theory. The present work takes a different route: it keeps the $\alpha=0$ EC+NY branch as the main Hamiltonian-admissible baseline and uses Pontryagin-type quantities as diagnostic outputs of the reduced geometry. This distinction is essential for separating the form-Hodge density $P_{\rm form}$ from the internal-pair diagnostic $P_{\rm int}$.

### 1.2 主結果

本稿の主張は次の五点である。

ここで Hamiltonian-許容とは、lapse variation から得られる Hamiltonian constraint と、速度を持たない torsion auxiliary variables の代数方程式が同一の Lorentzian convention のもとで閉じる、という限定的な意味で用いる。これは安定性、unitarity、または full constraint closure を意味しない。

1. $\alpha=0$ EC+NY Lorentzian closed-FLRW branch は、lapse variation による Hamiltonian constraint と torsion auxiliary constraints のもとで Hamiltonian-許容である (Section 4)。
2. form-Hodge Pontryagin density $P_{\rm form}$ は本稿の Lorentzian 縮約 branch で厳密にゼロである。一方、internal-pair diagnostic $P_{\rm int}$ は別の診断量であり、MX sector では非零になり得る (Section 6)。
3. $\alpha\neq0$ Levi-Civita Weyl-source branch は、isotropic FLRW では共形平坦性により沈黙するが、homogeneous spin-2 local jet では lapse-sensitive higher-derivative obstruction を持つ。本稿ではこれを LCW-HD-LD class と呼ぶ (Section 7)。
4. $\alpha\neq0$ EC Weyl-source branch は、本稿で扱う homogeneous spin-2 local jet において、AX/VT/MX のいずれでも LCW-HD-LD witness を cancel しない。AX/MX では torsion-momentum witness が追加され、VT は追加 witness を持たないが、同じ local non-cancellation criterion で non-rescuing と判定される (Section 8.5 and Appendix D)。
5. EH/GHY 境界処理と endpoint boundary conditions は両立する。Nieh-Yan exact-form primitive $Q_{\rm NY}=e^a\wedge T_a$ は $P_{\rm form}$ や $P_{\rm int}$ とは別の boundary channel として追跡する。bulk exact-form relation の全体符号は Appendix F の frame-curvature sign convention に従う (Section 5 and Appendix F)。

これらの主張により、 $\alpha=0$ main branch と $\alpha\neq0$ Weyl-source diagnostic branches を明確に仕分けた Lorentzian branch taxonomy が得られる。

### 1.3 DPPU series papers と本稿の関係

paper01--paper03/03ec では、Einstein-Cartan + Nieh-Yan minisuperspace の Euclidean 側で、effective potential, homogeneous $S^3\times S^1$ mode dictionary, および Pontryagin-type response が構成された。

paper03 で現れた MX sector の internal nonzero channel は、本稿で $P_{\rm int}$ として再解釈する。これは form-Hodge Pontryagin density $P_{\rm form}$ とは異なる index contraction であり、Lorentzian continuation 後も両者を区別する。

paper04 では、 $T^3$, $S^3$, $Nil^3$, $Sol^3$ の四つの Thurston geometries に対する Euclidean geometric response dictionary と selection rules が整理された。本稿はそのうち $S^3$ branch の Lorentzian 拡張に焦点を当てる。

また、paper04 の geometric response dictionary は、本稿で Lorentzian closed-FLRW branch を再構成する出発点である。Euclidean frame index と本稿の Lorentzian frame index の対応は Appendix A.6 の legacy index map にまとめ、Euclidean response vocabulary と Lorentzian Hamiltonian vocabulary の橋渡しとして用いる。

なお、paper01 の Type I/II/III vocabulary は、Euclidean potential landscape の分類として有用であるが、Lorentzian では Hamiltonian constraint と turning-point structure の言葉に読み替える必要がある。この読み替えは Section 9 と Appendix H で行う。

### 1.4 論文構成

- [Section 2](DPPUv7-paper05_sec02.md) は signature, epsilon, Hodge, coframe, legacy index map を固定する。
- [Section 3](DPPUv7-paper05_sec03.md) は Lorentzian closed-FLRW minisuperspace と torsion modes を定義する。
- [Section 4](DPPUv7-paper05_sec04.md) は reduced action と Hamiltonian constraint を導出する。
- [Section 5](DPPUv7-paper05_sec05.md) は EH/GHY boundary lemma と endpoint boundary conditions の variational consistency を述べる。
- [Section 6](DPPUv7-paper05_sec06.md) は $P_{\rm form}$, $P_{\rm int}$, $Q_{\rm NY}$, $P_X$, $P_Q$ の診断量分離を導入する。
- [Section 7](DPPUv7-paper05_sec07.md) は $Weyl^2$ local-jet diagnostic と LCW-HD-LD obstruction class を定義する。
- [Section 8](DPPUv7-paper05_sec08.md) は Lorentzian branch taxonomy と ECW local non-cancellation criterion を与える。
- [Section 9](DPPUv7-paper05_sec09.md) は Type I/II/III の再解釈、weak anomaly analogy, future work を述べる。

Appendices A--I は規約、Hamiltonian 導出、Pontryagin 計算、Weyl local-jet diagnostic、診断量の独立性、Nieh-Yan boundary orientation、boundary variation strategies、legacy Euclidean vocabulary の Lorentzian 読み替え、再現性に関する計算基盤を補足する。

```mermaid
%% Lorentzian Branch Taxonomy Tree
%% Source: Section 8.6 branch taxonomy table
flowchart LR
    ROOT["Lorentzian closed-FLRW<br/>S^3 minisuperspace"]:::root

    ROOT --> MAIN["alpha = 0<br/>EC + NY baseline"]:::groupMain
    ROOT --> LCW["alpha != 0<br/>LC Weyl-source"]:::groupLCW
    ROOT --> ECW["alpha != 0<br/>EC Weyl-source"]:::groupECW

    MAIN --> H0["LZ-H0<br/>EH reference<br/>admissible"]:::admissible
    MAIN --> H1["LZ-H1 / AX<br/>main admissible"]:::admissible
    MAIN --> H2["LZ-H2 / VT<br/>main admissible"]:::admissible
    MAIN --> H3["LZ-H3 / MX<br/>conditional<br/>P_int tracked"]:::conditional

    LCW --> W0["LZ-W0<br/>isotropic bridge<br/>conformal silence"]:::bridge
    LCW --> LZLCW["LZ-LCW<br/>spin-2 jet<br/>locally obstructed"]:::obstructed

    ECW --> EAX["ECW-AX<br/>quarantine strengthened"]:::quarantineStrong
    ECW --> EVT["ECW-VT<br/>quarantine retained<br/>not strengthened"]:::quarantineWeak
    ECW --> EMX["ECW-MX<br/>quarantine strengthened"]:::quarantineStrong

    classDef root fill:#ffffff,color:#111111,stroke:#111111,stroke-width:1.6px
    classDef groupMain fill:#ffffff,color:#111111,stroke:#111111,stroke-width:1.4px
    classDef groupLCW fill:#ffffff,color:#111111,stroke:#111111,stroke-width:1.4px
    classDef groupECW fill:#ffffff,color:#111111,stroke:#111111,stroke-width:1.4px
    classDef admissible fill:#ffffff,color:#111111,stroke:#111111,stroke-width:1.2px
    classDef conditional fill:#ffffff,color:#111111,stroke:#111111,stroke-width:1.2px,stroke-dasharray: 4 3
    classDef bridge fill:#ffffff,color:#111111,stroke:#111111,stroke-width:1.2px,stroke-dasharray: 4 3
    classDef obstructed fill:#ffffff,color:#111111,stroke:#111111,stroke-width:1.8px
    classDef quarantineStrong fill:#ffffff,color:#111111,stroke:#111111,stroke-width:1.8px
    classDef quarantineWeak fill:#ffffff,color:#111111,stroke:#111111,stroke-width:1.4px,stroke-dasharray: 4 3
```

**Fig. 1: Lorentzian branch taxonomy.**  The $\alpha=0$ EC+NY branches form the main Hamiltonian-admissible baseline, while the $\alpha\neq0$ Weyl-source branches are separated as LCW obstruction and ECW quarantine diagnostics.

---

## 本文ファイル

- [§1 Introduction](DPPUv7-paper05_sec01.md)
- [§2 Conventions and legacy index map](DPPUv7-paper05_sec02.md)
- [§3 Lorentzian minisuperspace and coframe gauge](DPPUv7-paper05_sec03.md)
- [§4 Reduced action and Hamiltonian constraint](DPPUv7-paper05_sec04.md)
- [§5 Boundary variational consistency](DPPUv7-paper05_sec05.md)
- [§6 Pontryagin and Nieh-Yan diagnostic channels](DPPUv7-paper05_sec06.md)
- [§7 Weyl-squared local-jet diagnostic](DPPUv7-paper05_sec07.md)
- [§8 Lorentzian branch classification](DPPUv7-paper05_sec08.md)
- [§9 Discussion](DPPUv7-paper05_sec09.md)

## Appendices

- [Appendix A: Conventions / Hodge / epsilon](DPPUv7-paper05_appA.md)
- [Appendix B: Hamiltonian derivations and constraint diagnostics](DPPUv7-paper05_appB.md)
- [Appendix C: $P_{\rm form}$ / $P_{\rm int}$ computation details](DPPUv7-paper05_appC.md)
- [Appendix D: Weyl-squared local-jet diagnostic and ECW quarantine](DPPUv7-paper05_appD.md)
- [Appendix E: Diagnostic channel independence table](DPPUv7-paper05_appE.md)
- [Appendix F: Nieh-Yan boundary orientation and sign conventions](DPPUv7-paper05_appF.md)
- [Appendix G: Boundary variations and BC strategies](DPPUv7-paper05_appG.md)
- [Appendix H: Legacy Euclidean vocabulary and Lorentzian interpretive tables](DPPUv7-paper05_appH.md)
- [Appendix I: Reproducibility and computational basis](DPPUv7-paper05_appI.md)

---

## 参考文献

1. Muacca, "Topology-Dependent Phase Classification of Effective Potentials in Einstein-Cartan + Nieh-Yan Minisuperspace," Zenodo, 10.5281/zenodo.18213677 (2026).
2. Muacca, "Structural Robustness of Isotropic $S^3$ Vacua in Einstein-Cartan Minisuperspace via Chiral Equilibrium and Weyl Stability," Zenodo, 10.5281/zenodo.18815498 (2026).
3. Muacca, "Unified Geometric Landau EFT of Homogeneous $S^3\times S^1$ Minisuperspace in Einstein-Cartan + Nieh-Yan Theory," Zenodo, 10.5281/zenodo.19144481 (2026).
4. Muacca, "Homogeneous Three-Topology Comparison and Mode Dictionary in Einstein–Cartan + Nieh–Yan Theory: Geometric Structure of EC–Weyl Coupling," Zenodo, 10.5281/zenodo.19425147 (2026).
5. Muacca, "Euclidean Geometric Response Dictionary and Selection Rules for Four Thurston Geometries," Zenodo, 10.5281/zenodo.19775695 (2026).
6. F. W. Hehl, P. von der Heyde, G. D. Kerlick, and J. M. Nester, "General relativity with spin and torsion: Foundations and prospects," Rev. Mod. Phys. **48**, 393--416 (1976).
7. H. T. Nieh and M. L. Yan, "An identity in Riemann-Cartan geometry," J. Math. Phys. **23**, 373--374 (1982), doi:10.1063/1.525379.
8. O. Chandia and J. Zanelli, "Topological invariants, instantons, and the chiral anomaly on spaces with torsion," Phys. Rev. D **55**, 7580--7585 (1997), doi:10.1103/PhysRevD.55.7580.
9. K. S. Stelle, "Renormalization of higher-derivative quantum gravity," Phys. Rev. D **16**, 953--969 (1977), doi:10.1103/PhysRevD.16.953.
10. M. Ostrogradski, "Memoires sur les equations differentielles relatives au probleme des isoperimetres," Mem. Acad. Imper. Sci. St.-Petersbourg **6**, 385 (1850).
11. J. Nissinen and G. E. Volovik, "On thermal Nieh-Yan anomaly in topological Weyl materials," JETP Lett. **110**, 789--792 (2020), doi:10.1134/S0021364019240020.
12. S. Alexander and N. Yunes, "Chern-Simons modified general relativity," Phys. Rept. **480**, 1--55 (2009), arXiv:0907.2562, doi:10.1016/j.physrep.2009.07.002.
13. J. Magueijo and T. Zlosnik, "Parity violating Friedmann Universes," Phys. Rev. D **100**, 084036 (2019), arXiv:1908.05184, doi:10.1103/PhysRevD.100.084036.
14. S. Alexander, L. Jenks, P. Jirousek, J. Magueijo, and T. Zlosnik, "Gravity waves in parity-violating Copernican Universes," Phys. Rev. D **102**, 044039 (2020), arXiv:2001.06373, doi:10.1103/PhysRevD.102.044039.
15. P. Baekler, F. W. Hehl, and J. M. Nester, "Poincare gauge theory of gravity: Friedman cosmology with even and odd parity modes. Analytic part," Phys. Rev. D **83**, 024001 (2011), arXiv:1009.5112, doi:10.1103/PhysRevD.83.024001.
16. K.-F. Shie, J. M. Nester, and H.-J. Yo, "Torsion cosmology and the accelerating universe," Phys. Rev. D **78**, 023522 (2008), arXiv:0805.3834, doi:10.1103/PhysRevD.78.023522.
