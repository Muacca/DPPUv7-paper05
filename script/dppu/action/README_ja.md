# Action Layer

⇒ [English](README.md)

作用（action）を担当するモジュール群。

## 概要

ラグランジアン構成と有効ポテンシャルの計算を提供。
安定性分類は [scanning](../scanning/README_ja.md) 層に移動済み。

## モジュール

### lagrangian.py

Einstein-Cartan + Nieh-Yanラグランジアンの構成。

**作用:**

```
S = ∫ d⁴x √|g| L
L = R/(2κ²) + θ_NY × N
```

**主要関数:**

- `build_lagrangian(R, N, kappa, theta_NY)`: ラグランジアンを構成
- `integrate_angular(L, topology)`: 角度方向を積分

### potential.py

有効ポテンシャルの計算。

**有効ポテンシャル:**

角度積分後、r依存の有効ポテンシャルV(r)を抽出:

```
S = ∫ dr × V_eff(r)
```

**主要関数:**

- `extract_effective_potential(S_integrated)`: 有効ポテンシャルを抽出
- `find_extrema(V, r_range)`: 極値を探索
- `compute_barrier_height(V, r_min)`: バリア高さを計算

## 使用例

```python
from dppu.action import compute_lagrangian, compute_effective_potential

# ラグランジアン構成
L = compute_lagrangian(R, N, kappa=1.0, theta_NY=0.5)

# 有効ポテンシャル抽出
V_eff = compute_effective_potential(L, r)
```

## 依存関係

- [curvature](../curvature/README_ja.md): Ricciスカラー
- [torsion](../torsion/README_ja.md): Nieh-Yan密度
