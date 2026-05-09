## Appendix E. Diagnostic channel firewall and independence table

本付録では Section 6 で用いた diagnostic-channel dictionary をまとめる。

### E.1 Table of five diagnostics

| symbol | definition level | mathematical role | placement |
|---|---|---|---|
| $P_{\rm form}$ | differential-form curvature density | form-Hodge Pontryagin diagnostic | main text and Appendix C |
| $P_{\rm int}$ | internal-pair curvature contraction | Pfaffian-like internal diagnostic | Appendix C and Discussion |
| $P_X$ | reduced canonical momentum diagnostic | Weyl higher-derivative / lapse witness | Section 7 and Appendix D |
| $P_Q$ | companion canonical diagnostic | migration or companion witness | Section 8.5 and Appendix D |
| $Q_{\rm NY}$ | exact-form boundary primitive | Nieh-Yan endpoint functional | Section 5 and Appendix F |

The following schematic records the same separation as a firewall: arrows mark relations that must not be read as equivalences.

```mermaid
%% Five-Channel Diagnostic Firewall
%% Source: Section 6.3 and Appendix E
flowchart TB
    TITLE["Diagnostic-channel firewall"]:::title

    TITLE --> PFORM
    TITLE --> PINT
    TITLE --> PX
    TITLE --> PQ
    TITLE --> QNY

    PFORM["P_form<br/>form-Hodge curvature density<br/>result: exact zero<br/>does not imply P_int = 0"]:::zero
    PINT["P_int<br/>internal-pair contraction<br/>MX: off-shell nonzero<br/>not Hamiltonian failure"]:::mixed
    PX["P_X<br/>canonical Weyl diagnostic<br/>dotN witness retained<br/>not Pontryagin density"]:::witness
    PQ["P_Q<br/>companion Weyl diagnostic<br/>migration / companion witness<br/>not cancellation by itself"]:::companion
    QNY["Q_NY<br/>Nieh-Yan 3-form primitive<br/>oriented endpoint channel<br/>not implied zero by P_form"]:::boundary

    PFORM -. "separate contraction" .-> PINT
    PFORM -. "separate endpoint" .-> QNY
    PX -. "same local jet, different role" .-> PQ
    PQ -. "do not identify" .-> QNY

    SUMMARY["Required reading:<br/>P_form = 0 is a form-channel statement only.<br/>P_X and P_Q are canonical obstruction diagnostics.<br/>Q_NY is an exact-form boundary functional.<br/>Anomaly/chirality language is weak analogy only."]:::summary

    PFORM --> SUMMARY
    PINT --> SUMMARY
    PX --> SUMMARY
    PQ --> SUMMARY
    QNY --> SUMMARY

    classDef title fill:#ffffff,color:#111111,stroke:#111111,stroke-width:1.6px,font-weight:bold
    classDef zero fill:#ffffff,color:#111111,stroke:#111111,stroke-width:1.2px
    classDef mixed fill:#ffffff,color:#111111,stroke:#111111,stroke-width:1.2px
    classDef witness fill:#ffffff,color:#111111,stroke:#111111,stroke-width:1.2px
    classDef companion fill:#ffffff,color:#111111,stroke:#111111,stroke-width:1.2px
    classDef boundary fill:#ffffff,color:#111111,stroke:#111111,stroke-width:1.2px
    classDef summary fill:#ffffff,color:#111111,stroke:#111111,stroke-width:1.2px,stroke-dasharray: 4 3
```

**Fig. 4: Five-channel diagnostic firewall.**  The figure separates the form-Hodge Pontryagin statement, the internal-pair diagnostic, the two canonical Weyl obstruction diagnostics, and the Nieh-Yan endpoint functional.

### E.2 $P_{\rm form}$ vs $P_{\rm int}$

$P_{\rm form}$ は form indices に Hodge duality を作用させる。 $P_{\rm int}$ は internal curvature-pair indices を contract する。Riemann-Cartan geometry では、これら二つの contractions を同一視するために必要な pair-exchange symmetry は一般には成り立たない。したがって、

$$
P_{\rm form}=0
$$

から

$$
P_{\rm int}=0.
$$

は従わない。

MX sector はこの split を具体的に実現する。

### E.3 $P_X$ and $P_Q$

$P_X$ と $P_Q$ は Weyl local jet を canonical obstruction diagnostics に落とした後にのみ現れる。これらは Pontryagin densities ではない。restricted Weyl jet では、

$$
P_{X,A}=C\ddot q_A+D\dot N\dot q_A
$$

が lapse witness を示す diagnostic である。本稿では full Dirac-Bergmann closure の代替としてではなく、restricted jet の Euler-Lagrange / Ostrogradsky equation において

$$
N_d\equiv \dot N,\qquad N_{dd}\equiv \ddot N
$$

に係る companion coefficients を集めた reduced canonical diagnostic として $P_Q$ を用いる。 $P_X$ がなお $\dot N$ witness を含む場合、 $P_Q$ companion migration は local cancellation criterion の成立を意味しない。ここで cancellation とは、spin-2 acceleration Hessian witness と lapse-sensitive $\dot N$ witness の両方が消えることである。

### E.4 $Q_{\rm NY}$

$Q_{\rm NY}$ は 3-form

$$
Q_{\rm NY}=e^a\wedge T_a.
$$

である。これは endpoint functional であり、Pontryagin density ではない。AX/MX は $P_{\rm form}=0$ の場合でも nonzero off-shell endpoint channel を持ち得る。

### E.5 Mode-by-diagnostic matrix

| mode | $P_{\rm form}$ | $P_{\rm int}$ | $Q_{\rm NY}$ | $P_X$ | $P_Q$ | torsion-momentum |
|---|---|---|---|---|---|---|
| AX, $\alpha=0$ | exact zero | exact zero | off-shell nonzero endpoint | not used | not used | not used |
| VT, $\alpha=0$ | exact zero | exact zero | exact zero | not used | not used | not used |
| MX, $\alpha=0$ | exact zero | off-shell nonzero | off-shell nonzero endpoint | not used | not used | not used |
| LCW, $\alpha\neq0$ | not the relevant test | not the relevant test | not the relevant test | LCW witness retained | not used | not used |
| ECW-AX | not the relevant test | not the relevant test | boundary channel separate | LCW witness retained | companion witness present | torsion witness added |
| ECW-VT | not the relevant test | not the relevant test | boundary channel separate | LCW witness retained | companion witness present | zero in this jet |
| ECW-MX | not the relevant test | not the relevant test | boundary channel separate | LCW witness retained | companion witness present | torsion witness added |

### E.6 注意

- $P_X/P_Q$ は $P_{\rm form}/P_{\rm int}$ と同一視しない。
- $P_{\rm form}=0$ は Nieh-Yan boundary triviality を意味しない。
- $P_{\rm form}=0$ は anomaly-inflow absence を意味しない。
- $P_{\rm int}$ nonzero は Hamiltonian inadmissibility を意味しない。
- Section 9.2 の anomaly/chirality terminology は解釈上の類比であり、theorem ではない。
