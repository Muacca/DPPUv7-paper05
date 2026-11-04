# Lorentzian Einstein–Cartan Reduction

**Boundary Terms, Curvature Identities, and Homogeneous Variations**
Muacca — Version 2, revised 2026-11-04. First release: 2026-05-10.

[日本語](README_ja.md) · [PDF](DPPUv7-paper05.pdf) · [English LaTeX](LaTeX/main.tex) · [Changes](CHANGELOG.md)

This paper derives isotropic boundary terms and dynamic endpoint quantities, a vector–axial Weyl identity, and the action quadratic in five homogeneous shapes within the two-amplitude torsion family on arbitrary isotropic backgrounds. Its nine-variable Hessian, including the radius velocity, and endpoint momenta describe variations within this family. Independent connection variations supply additional spin-2 equations. The Ricci-tracefree reduction admits local crossings of its vector-elimination locus and a concrete test of the relation between retained and independent equations.

The three choices are LC-Weyl (`LC`), irreducible EC-Weyl (`EC_IRR`) and Ricci-tracefree EC (`EC_TRACEFREE`). They have different independent-connection equations even where their restricted curvature squares agree. Conditions and derivations are given in the manuscript.

## Manuscripts and supplement

The PDF and LaTeX contain the English paper. The Japanese sections are listed below. [Data](data/revised/README.md), [code](script/README.md) and [LaTeX](LaTeX/README.md) form the three-folder supplement; their links work when these folders are extracted together. [Legacy conventions](script/legacy_conventions.md) give the comparison dictionary.

| Section | Appendix |
| --- | --- |
| [1 Introduction](DPPUv7-paper05_sec01.md) | [A Projections and Weyl identity](DPPUv7-paper05_appA.md) |
| [2 Geometry and actions](DPPUv7-paper05_sec02.md) | [B Isotropic variation and elimination](DPPUv7-paper05_appB.md) |
| [3 Isotropic equations](DPPUv7-paper05_sec03.md) | [C Shape and boundary derivation](DPPUv7-paper05_appC.md) |
| [4 Signed boundary action](DPPUv7-paper05_sec04.md) | [D Independent connection](DPPUv7-paper05_appD.md) |
| [5 Relative endpoint quantities](DPPUv7-paper05_sec05.md) | [E Supplement](DPPUv7-paper05_appE.md) |
| [6 Quadratic shape action](DPPUv7-paper05_sec06.md) | [F Revision note](DPPUv7-paper05_appF.md) |
| [7 Vector-amplitude elimination](DPPUv7-paper05_sec07.md) | [References](REFERENCES.md) |
| [8 Additional connection equations](DPPUv7-paper05_sec08.md) | |
| [9 Conclusions](DPPUv7-paper05_sec09.md) | |

## Reproduce

Use Python 3.10 or later. Install [requirements](script/requirements.txt), then choose a new output directory for each command:

```sh
python -m pip install -r script/requirements.txt
python -B script/paper05.py render --data-dir data/revised --output-dir rendered
python -B script/paper05.py recompute --output-dir recomputed
python -B script/paper05.py render --data-dir recomputed --output-dir rendered_recomputed
```

Rendering reads saved data without symbolic recomputation. Recompute derives the curvature components, quadratic action, full Euler equations, connection variations and figure datasets; allow several minutes or longer depending on the machine. Existing output directories are rejected. See the [code guide](script/README.md).

Build the English PDF from the LaTeX directory with `pdflatex main.tex` twice. The only figures used are the three PNGs in LaTeX/figures.

## Citation and license

Cite Muacca, *Lorentzian Einstein–Cartan Reduction: Boundary Terms, Curvature Identities, and Homogeneous Variations*, v2 (2026). The existing [Zenodo record](https://doi.org/10.5281/zenodo.20084722) identifies the project; use the version and date in the retrieved manuscript to determine its formulas. [Repository](https://github.com/Muacca/DPPUv7-paper05). Materials are under the [MIT License](LICENSE.txt). Contact: muacca@dmwp.jp.
