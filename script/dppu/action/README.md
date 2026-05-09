# Action Layer

⇒ [日本語](README_ja.md)

Module group for action computations.

## Overview

Provides Lagrangian construction and effective potential computation.
Stability classification has been moved to the [scanning](../scanning/README.md) layer.

## Modules

### lagrangian.py

Einstein-Cartan + Nieh-Yan Lagrangian construction.

**Action:**

```
S = ∫ d⁴x √|g| L
L = R/(2κ²) + θ_NY × N
```

**Key functions:**

- `build_lagrangian(R, N, kappa, theta_NY)`: Construct Lagrangian
- `integrate_angular(L, topology)`: Integrate over angular directions

### potential.py

Effective potential computation.

**Effective potential:**

After angular integration, extract the r-dependent effective potential V(r):

```
S = ∫ dr × V_eff(r)
```

**Key functions:**

- `extract_effective_potential(S_integrated)`: Extract effective potential
- `find_extrema(V, r_range)`: Search for extrema
- `compute_barrier_height(V, r_min)`: Compute barrier height

## Usage

```python
from dppu.action import compute_lagrangian, compute_effective_potential

# Construct Lagrangian
L = compute_lagrangian(R, N, kappa=1.0, theta_NY=0.5)

# Extract effective potential
V_eff = compute_effective_potential(L, r)
```

## Dependencies

- [curvature](../curvature/README.md): Ricci scalar
- [torsion](../torsion/README.md): Nieh-Yan density
