# DPPUv7 — Scripts Directory

⇒ [日本語](README_ja.md)

**Paper**: "Lorentzian Einstein-Cartan Minisuperspace with Nieh-Yan Torsion: Hamiltonian Branches, Pontryagin Diagnostics, and Weyl-Source Obstructions" (paper05)

Python packages and execution scripts for symbolic and numerical computation in the Lorentzian Einstein-Cartan + Nieh-Yan framework on closed-FLRW S³ minisuperspace, covering Hamiltonian constraint analysis, Pontryagin channel diagnostics, and Weyl-source obstruction criteria.

---

## Directory Structure

```
script/
├── docs/                      # Technical documentation and conventions
├── dppu/                      # Main Python package (DPPUv7)
│   ├── action/                # EC action, Lagrangian, effective potential
│   ├── analysis/              # Wick classification and signature analysis
│   ├── curvature/             # Riemann, Ricci, Pontryagin, Weyl, SD diagnostics
│   ├── engine/                # Metric, LC connection, contortion, EC connection, spin-2 sector, pipeline
│   ├── forms/                 # Exterior algebra and Nieh-Yan form
│   ├── kk/                    # Kaluza-Klein photon effective theory
│   ├── scanning/              # Parameter scan, stability scan, SD diagnostics loader
│   ├── topology/              # Topology-specific engines (S³, T³, Nil³, Sol³, unified)
│   ├── torsion/               # Torsion modes, Ansatz, Nieh-Yan density
│   └── utils/                 # Common utilities
│
└── scripts/                   # Execution scripts
    ├── paper05/               # paper05 analysis scripts
    └── visualize/             # Figure generation scripts
```

### `docs/` — Documentation

Technical documentation and conventions:
- [DPPUv7 Engine CONVENTIONS](docs/CONVENTIONS.md) — Engine core conventions and specifications
- [DPPUv7 SymPy guideline](docs/SymPy_guideline.md) — SymPy usage guidelines and best practices
- [DPPUv7 LOGGING](docs/LOGGING.md) — Logging conventions and log format specifications

---

## Package Overview (dppu/)

| Module | Role | Key Classes / Functions |
|--------|------|------------------------|
| [`action`](dppu/action/README.md) | EC action, Lagrangian, effective potential | `build_lagrangian`, `ec_action`, `potential` |
| [`analysis`](dppu/analysis/) | Wick rotation classification and signature handling | `wick_classification` |
| [`curvature`](dppu/curvature/README.md) | Curvature tensors, Pontryagin, Weyl, SD diagnostics | `RiemannTensor`, `pontryagin`, `WeylTensor`, `sd_diagnostics` |
| [`engine`](dppu/engine/README.md) | Metric, LC/EC connection, contortion, spin-2, pipeline | `metric`, `levi_civita`, `ec_connection`, `contortion`, `spin2`, `pipeline` |
| [`forms`](dppu/forms/) | Exterior algebra and Nieh-Yan p-form | `exterior_algebra`, `nieh_yan` |
| [`kk`](dppu/kk/README.md) | KK photon effective theory (Γ×Γ shortcut + full Riemann) | `extract_maxwell`, `extract_mass`, `extract_cs` |
| [`scanning`](dppu/scanning/README.md) | Parameter scan, stability diagnostics, result loader | `parameter_scan`, `stability`, `scan_results_loader` |
| [`topology`](dppu/topology/README.md) | Topology-specific engines (S³, T³, Nil³, Sol³, unified) | `UnifiedEngine`, `S3Engine`, `T3Engine`, `Nil3Engine`, `Sol3Engine` |
| [`torsion`](dppu/torsion/README.md) | Torsion modes and Nieh-Yan density | `Mode`, `NyVariant`, `build_torsion_tensor` |
| [`utils`](dppu/utils/) | Common utilities | `epsilon_symbol`, `prove_zero`, `set_style` |

---

## Script Overview (scripts/)

### paper05/ — paper05 Analysis

| Script | Description |
|--------|-------------|
| `hamiltonian_constraint.py` | Symbolic verification of the reduced Hamiltonian constraint and torsion auxiliary closure in the α=0 EC+NY Lorentzian closed-FLRW branch (Section 4) |
| `eh_ghy_match.py` | Symbolic verification of the Einstein-Hilbert bulk action and GHY boundary term matching under endpoint boundary conditions (Section 5, Appendix F) |
| `qny_orientation.py` | Verification of the Nieh-Yan endpoint orientation and boundary variation: separate channel tracking of Q_NY = eᵃ∧Tₐ at ∂M (Section 5) |
| `pform_exact_zero.py` | Symbolic verification that the form-Hodge Pontryagin density P_form is exactly zero in the S³ EC Lorentzian reduction branch (Section 6) |
| `pint_channel_split.py` | Symbolic verification of the internal-pair Pontryagin diagnostic P_int channel split and its non-zero value in the MX sector (Section 6) |
| `lcw_quintet_obstruction.py` | Symbolic verification of the LCW spin-2 quintet higher-derivative obstruction in the α≠0 Levi-Civita Weyl-source branch (Section 7) |
| `ecw_non_cancellation_criterion.py` | Symbolic verification of the local ECW spin-2 jet non-cancellation criterion: AX/VT/MX torsion modes do not cancel the LCW-HD-LD witness (Section 8.5, Appendix D) |

#### paper05/ Execution Matrix

Each Paper05 verification script accepts `--output-dir DIR` and writes `<script_name>_YYYYMMDD_HHMMSS.log` to `../data/` by default. `run_paper05.sh --output-dir DIR` sets `DPPU_LOG_DIR` and overrides the log directory for every Paper05 verification script in one run.

| Script | Main direct-run option | Default output | `run_paper05.sh` |
|--------|------------------------|----------------|------------------|
| `hamiltonian_constraint.py` | `--output-dir DIR` | `../data/hamiltonian_constraint_<timestamp>.log` | yes |
| `eh_ghy_match.py` | `--output-dir DIR` | `../data/eh_ghy_match_<timestamp>.log` | yes |
| `qny_orientation.py` | `--output-dir DIR` | `../data/qny_orientation_<timestamp>.log` | yes |
| `pform_exact_zero.py` | `--output-dir DIR` | `../data/pform_exact_zero_<timestamp>.log` | yes |
| `pint_channel_split.py` | `--output-dir DIR` | `../data/pint_channel_split_<timestamp>.log` | yes |
| `lcw_quintet_obstruction.py` | `--output-dir DIR` | `../data/lcw_quintet_obstruction_<timestamp>.log` | yes |
| `ecw_non_cancellation_criterion.py` | `--output-dir DIR` | `../data/ecw_non_cancellation_criterion_<timestamp>.log` | yes |

---

### visualize/ — Figures

Figure scripts do not create execution logs. Use `--output` for the image file and `--dpi` for resolution.

| File | Description | Default output |
|------|-------------|----------------|
| `fig2_boundary_geometry.py` | Schematic of the spacetime cylinder M = S³×[tᵢ,tƒ] with EH/GHY endpoint orientation and separate Nieh-Yan endpoint channel (Figure 2) | `../LaTeX/figures/fig2_boundary_geometry.png` |
| `fig3_hessian_rank.py` | Discrete jump in the rank of the spin-2 acceleration Hessian H_{AB}^{acc} between α=0 and α≠0 (Figure 4 in final paper) | `../LaTeX/figures/fig4_hessian_rank.png` |

---

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run all scripts (from the script/ directory)
bash run_paper05.sh

# Run paper05 analysis scripts only
bash run_paper05.sh paper05

# Custom output directory
bash run_paper05.sh --output-dir /path/to/logs

# Run a single verification script
python scripts/paper05/hamiltonian_constraint.py --output-dir ../data

# Render a figure (no execution log)
python scripts/visualize/fig2_boundary_geometry.py --output ../LaTeX/figures/fig2_boundary_geometry.png --dpi 300
```
