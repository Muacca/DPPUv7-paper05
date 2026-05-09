## Appendix H. Legacy Euclidean vocabulary and Lorentzian interpretive tables

本付録では、Euclidean DPPU series で使ってきた SD/ASD, internal chirality, Type I/II/III vocabulary を Lorentzian 本文主張から分離して整理する。ここでの表は Section 9 の discussion を読むための legacy dictionary であり、main Hamiltonian claim を追加するものではない。

### H.1 Lorentzian SD/ASD

Lorentzian 2-forms では $**=-1$ であるため、

$$
\omega^\pm=\frac12(\omega\mp i*\omega)
$$

satisfies

$$
*\omega^\pm=\pm i\omega^\pm.
$$

したがって SD/ASD split は complex である。main $\alpha=0$ branch は real のままなので、complex decomposition は internal channels の interpretive diagnostic としてのみ用いる。Hodge convention の詳細は Appendix A.7 に置く。

### H.2 Relation to $P_{\rm int}$

$P_{\rm int}$ can be viewed as an internal-pair chiral diagnostic in the Lorentzian continuation. MX nonzero in $P_{\rm int}$ records an internal channel split, while

$$
P_{\rm form}=0
$$

records the form-Hodge cancellation. These two statements are compatible because they contract different index pairs.

Lorentzian MX expression は Euclidean expression と $V^2r^2$ の符号が異なる。この符号差の具体式は Appendix C.3 に置き、ここでは complex SD/ASD language が main real branch ではなく interpretive diagnostic に限られることだけを用いる。

### H.3 Type I/II/III reinterpretation

paper04 までの Euclidean selection rules では、effective potential landscape の分類として Type I/II/III vocabulary が用いられた。Lorentzian branch では、この語を stable vacuum claim としてそのまま使わず、Hamiltonian constraint と turning-point structure の言葉で読み替える。

| Euclidean type | Euclidean meaning | Lorentzian reinterpretation |
|---|---|---|
| Type I | metastable well with barrier | turning-point structure or bounded classical region candidate |
| Type II | rolling without barrier | monotonic classical evolution candidate |
| Type III | boundary / sticking / unstable | constraint boundary or degenerate branch candidate |

この表は vocabulary bridge であり、それ自体では Lorentzian stability を割り当てない。実際の tunneling rate, global solution space, finite-amplitude anisotropic branch は本稿の範囲外である。

### H.4 Branch placement

| topic | main text placement | appendix role |
|---|---|---|
| real $\alpha=0$ EC+NY branch | Section 4, Section 8 | none |
| $P_{\rm int}$ MX channel | Section 6 | interpretive relation to internal chirality language |
| Type I/II/III | Section 9.1 | detailed vocabulary table |
| complex SD/ASD | not main claim | convention bridge only |

### H.5 注意

- Complex SD/ASD does not define the real physical branch of this paper.
- Type I does not imply Lorentzian stable vacuum.
- Type II does not imply dynamical instability.
- Type III requires branch-specific constraint analysis.
