# Utils Layer

⇒ [日本語](README_ja.md)

Module group providing shared utilities.

## Overview

Common functionality used across multiple modules: epsilon (totally antisymmetric) symbols,
symbolic computation helpers, logging, and printing utilities.

## Modules

### epsilon.py

Totally antisymmetric epsilon symbol (formerly `levi_civita.py`).

**Key functions:**

- `epsilon_3d(i, j, k)`: 3D epsilon symbol
- `epsilon_4d(mu, nu, rho, sigma)`: 4D epsilon symbol
- `epsilon_nd(indices)`: n-dimensional epsilon symbol

**3D:**

```python
from dppu.utils import epsilon_3d

eps = epsilon_3d(0, 1, 2)  # = +1
eps = epsilon_3d(1, 0, 2)  # = -1
eps = epsilon_3d(0, 0, 2)  # = 0
```

**4D:**

```python
from dppu.utils import epsilon_4d

eps = epsilon_4d(0, 1, 2, 3)  # = +1
eps = epsilon_4d(1, 0, 2, 3)  # = -1
```

**Properties:**

- Totally antisymmetric: sign flips under any 2-index swap
- Zero for repeated indices
- Normalization: ε₀₁₂₃ = +1 (or ε₀₁₂ = +1)

### symbolic.py

Helper functions for symbolic computation.

**Key functions:**

- `prove_zero(expr)`: Prove an expression is zero
- `find_nonzero_witness(expr, params)`: Search for non-zero counterexamples
- `generate_test_points(param_ranges, n_points)`: Generate test points

**Zero proof:**

```python
from dppu.utils import prove_zero
import sympy as sp

x = sp.Symbol('x')
expr = x**2 - x**2

is_zero, proof_type = prove_zero(expr)
# is_zero=True, proof_type='symbolic'
```

**Counterexample search:**

```python
from dppu.utils import find_nonzero_witness

expr = some_complex_expression
witness = find_nonzero_witness(expr, {'r': (0.1, 5.0), 'eta': (-5, 5)})

if witness:
    print(f"Non-zero at: {witness['params']}")
    print(f"Value: {witness['value']}")
else:
    print("No non-zero witness found")
```

### logger.py

Computation progress logging (moved from `engine/logger.py`).

**ComputationLogger:**

Log output to file and console:

```python
from dppu.utils import ComputationLogger

logger = ComputationLogger('dppu_run.log')
logger.step(1, "E4.1", "Parameter setup")
logger.info("Setting r = 1.0")
logger.success("Step completed")
```

**NullLogger:**

Disable log output (for testing):

```python
from dppu.utils import NullLogger

logger = NullLogger()  # No output
```

> **Note:** `ComputationLogger` and `NullLogger` are also re-exported from `dppu.engine` for backward compatibility.

### tee_logger.py

Tee-style logger that writes output to both console and file simultaneously.

### printing.py

Formatted console output helpers for pipeline logging.

**Key functions:**

- `hline()`: Print horizontal separator line
- `print_header(title)`: Print section header
- `print_sub(label, value)`: Print label-value pair

## Usage Examples

### Epsilon symbol in torsion construction

```python
from dppu.utils import epsilon_3d

# Axial torsion T^{ijk} = (2η/r) ε^{ijk}
def build_axial_torsion(eta, r):
    T = {}
    for i in range(3):
        for j in range(3):
            for k in range(3):
                T[(i,j,k)] = (2*eta/r) * epsilon_3d(i, j, k)
    return T
```

### 4D epsilon in Hodge dual

```python
from dppu.utils import epsilon_4d

# (*R)^{ab}_{cd} = (1/2) ε_{cdef} R^{ab,ef}
def hodge_dual(R):
    R_star = np.zeros((4,4,4,4))
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    for e in range(4):
                        for f in range(4):
                            R_star[a,b,c,d] += 0.5 * epsilon_4d(c,d,e,f) * R[a,b,e,f]
    return R_star
```

## Mathematical Background

### Epsilon Symbol Definition

**3D:**
```
ε_{ijk} = { +1  (i,j,k) is an even permutation of (0,1,2)
          { -1  (i,j,k) is an odd permutation of (0,1,2)
          {  0  any index is repeated
```

**4D:**
```
ε_{abcd} = { +1  (a,b,c,d) is an even permutation of (0,1,2,3)
           { -1  (a,b,c,d) is an odd permutation of (0,1,2,3)
           {  0  any index is repeated
```

### Identities

```
ε_{ijk} ε_{ilm} = δ_{jl}δ_{km} - δ_{jm}δ_{kl}
ε_{abcd} ε_{abef} = 2(δ_{ce}δ_{df} - δ_{cf}δ_{de})
```

## Dependencies

- SymPy (symbolic computation)
- NumPy (numerical computation)

## Related Modules

- [curvature](../curvature/README.md): Hodge dual computation
- [torsion](../torsion/README.md): Torsion construction
- [engine](../engine/README.md): Pipeline (re-exports logger)
