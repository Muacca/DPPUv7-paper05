# Engine Layer

⇒ [English](README.md)

計算パイプラインの基盤を提供するモジュール群。

## 概要

15ステップの計算パイプラインとチェックポイント機能を提供。
ロギングは [utils](../utils/README_ja.md) 層（`dppu.utils.logger`）に移動済み。
`ComputationLogger` と `NullLogger` は後方互換性のため `dppu.engine` からの再エクスポートが継続。

## モジュール

### pipeline.py

計算パイプラインの基底クラス。

**BaseFrameEngine:**

全トポロジーエンジンの抽象基底クラス。15ステップの計算を順次実行:

1. **E4.1**: パラメータ設定
2. **E4.2**: 計量とフレーム定義
3. **E4.3**: Christoffel記号（一般Koszul公式）
4. **E4.4**: トーションテンソル構成
5. **E4.5**: Contortionテンソル
6. **E4.6**: Einstein-Cartan接続
7. **E4.7**: Riemannテンソル（厳密検証付き）
8. **E4.8**: Ricciスカラー
9. **E4.9**: トーションスカラー
10. **E4.10**: Nieh-Yan密度（全バリアント）
11. **E4.11**: ラグランジアン構成
12. **E4.12**: 角度積分
13. **E4.13**: 有効ポテンシャル抽出
14. **E4.14**: 安定性解析
15. **E4.15**: サマリー

**抽象メソッド（サブクラスで実装）:**

```python
@abstractmethod
def _define_structure_constants(self):
    """構造定数 C^a_{bc} を定義"""

@abstractmethod
def _define_metric(self):
    """フレーム計量 η_{ab} を定義"""

@abstractmethod
def _get_volume_factor(self):
    """体積因子を返す"""
```

### checkpoint.py

計算状態の保存・復元。

**CheckpointManager:**

各ステップの状態をpickleで保存:

```python
from dppu.engine import CheckpointManager

ckpt = CheckpointManager('checkpoints/', enabled=True)

# 保存
ckpt.save('E4.7', {'R': riemann_tensor})

# 復元
data = ckpt.load('E4.7')
```

**チェックポイントの有効化:**

```bash
python scripts/paper01/run_s3s1.py --mode MX --ny-variant FULL \
    --checkpoint-dir ./checkpoints
```

## 使用例

```python
from dppu.topology import TopologyType, make_engine
from dppu.torsion import Mode, NyVariant
from dppu.engine import ComputationLogger, CheckpointManager

# ロガーとチェックポイントを設定
logger = ComputationLogger('run.log')
ckpt = CheckpointManager('ckpt/', enabled=True)

# エンジン実行
engine = make_engine(
    TopologyType.S3,
    Mode.MX,
    NyVariant.FULL,
    logger,
    ckpt,
    enable_squash=True,
)
engine.run()
```

## パイプラインのカスタマイズ

特定ステップのみ実行:

```python
engine = make_engine(TopologyType.S3, Mode.MX, NyVariant.FULL, enable_squash=True)

# ステップ1-7のみ実行（曲率計算まで）
engine.run(stop_after='E4.7')

# ステップ7から再開
engine.run(resume_from='E4.7')
```

## 依存関係

- SymPy (シンボリック計算)
- pickle (チェックポイント)

## 関連モジュール

- [topology](../topology/README_ja.md): トポロジー固有エンジン
- [utils](../utils/README_ja.md): ロガー（`ComputationLogger`, `NullLogger`）
