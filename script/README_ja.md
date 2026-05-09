# DPPUv7 — スクリプトディレクトリ

⇒ [English](README.md)

**論文**: "Lorentzian Einstein-Cartan Minisuperspace with Nieh-Yan Torsion: Hamiltonian Branches, Pontryagin Diagnostics, and Weyl-Source Obstructions"（paper05）

Lorentzian Einstein-Cartan + Nieh-Yan フレームワークにおける closed-FLRW S³ minisuperspace を対象とした記号・数値計算のための Python パッケージ群と実行スクリプト。Hamiltonian constraint 解析・Pontryagin チャンネル診断・Weyl-source obstruction 判定を扱う。

---

## ディレクトリ構成

```
script/
├── docs/                      # 技術ドキュメントと規約
├── dppu/                      # メイン Python パッケージ（DPPUv7）
│   ├── action/                # EC 作用・ラグランジアン・有効ポテンシャル
│   ├── analysis/              # Wick 回転分類とシグネチャ解析
│   ├── curvature/             # Riemann・Ricci・Pontryagin・Weyl・SD 診断
│   ├── engine/                # 計量・LC/EC 接続・Contortion・spin-2・パイプライン
│   ├── forms/                 # 外積代数と Nieh-Yan p-form
│   ├── kk/                    # Kaluza-Klein 光子有効理論
│   ├── scanning/              # パラメータスキャン・安定性診断・結果ローダー
│   ├── topology/              # トポロジー別エンジン（S³・T³・Nil³・Sol³・統一）
│   ├── torsion/               # トーションモード・Ansatz・Nieh-Yan 密度
│   └── utils/                 # 共通ユーティリティ
│
└── scripts/                   # 実行スクリプト
    ├── paper05/               # paper05 固有の解析スクリプト
    └── visualize/             # 図表生成スクリプト
```

### `docs/` — ドキュメント

技術ドキュメントと規約：
- [DPPUv7 Engine CONVENTIONS](docs/CONVENTIONS_ja.md) — エンジンコアの規約と仕様
- [DPPUv7 SymPy guideline](docs/SymPy_guideline_ja.md) — SymPy 使用ガイドラインとベストプラクティス
- [DPPUv7 LOGGING](docs/LOGGING_ja.md) — ロギング規約とログフォーマット仕様

---

## パッケージ概要（dppu/）

| モジュール | 役割 | 主要クラス・関数 |
|-----------|------|----------------|
| [`action`](dppu/action/README_ja.md) | EC 作用・ラグランジアン・有効ポテンシャル | `build_lagrangian`, `ec_action`, `potential` |
| [`analysis`](dppu/analysis/) | Wick 回転分類とシグネチャ処理 | `wick_classification` |
| [`curvature`](dppu/curvature/README_ja.md) | 曲率テンソル群・Pontryagin・Weyl・SD 診断 | `RiemannTensor`, `pontryagin`, `WeylTensor`, `sd_diagnostics` |
| [`engine`](dppu/engine/README_ja.md) | 計量・LC/EC 接続・Contortion・spin-2・パイプライン | `metric`, `levi_civita`, `ec_connection`, `contortion`, `spin2`, `pipeline` |
| [`forms`](dppu/forms/) | 外積代数と Nieh-Yan p-form | `exterior_algebra`, `nieh_yan` |
| [`kk`](dppu/kk/README_ja.md) | KK 光子有効理論（Γ×Γ ショートカット＋全 Riemann 検証） | `extract_maxwell`, `extract_mass`, `extract_cs` |
| [`scanning`](dppu/scanning/README_ja.md) | パラメータスキャン・安定性診断・結果ローダー | `parameter_scan`, `stability`, `scan_results_loader` |
| [`topology`](dppu/topology/README_ja.md) | トポロジー別エンジン（S³・T³・Nil³・Sol³・統一） | `UnifiedEngine`, `S3Engine`, `T3Engine`, `Nil3Engine`, `Sol3Engine` |
| [`torsion`](dppu/torsion/README_ja.md) | トーション構造 | `Mode`, `NyVariant`, `build_torsion_tensor` |
| [`utils`](dppu/utils/) | 共通ユーティリティ | `epsilon_symbol`, `prove_zero`, `set_style` |

---

## 実行スクリプト概要（scripts/）

### paper05/ — paper05 固有解析

| スクリプト | 説明 |
|-----------|------|
| `hamiltonian_constraint.py` | α=0 EC+NY Lorentzian closed-FLRW branch における縮約 Hamiltonian constraint とトーション auxiliary closure の記号的検証（Section 4） |
| `eh_ghy_match.py` | endpoint 境界条件のもとでの Einstein-Hilbert bulk 作用と GHY 境界項の整合性の記号的検証（Section 5, Appendix F） |
| `qny_orientation.py` | Nieh-Yan endpoint 向きと境界変分の検証：∂M における Q_NY = eᵃ∧Tₐ の別チャンネル追跡（Section 5） |
| `pform_exact_zero.py` | S³ EC Lorentzian 縮約 branch で form-Hodge Pontryagin density P_form が厳密にゼロになることの記号的検証（Section 6） |
| `pint_channel_split.py` | internal-pair Pontryagin diagnostic P_int チャンネル分離と MX sector での非零性の記号的検証（Section 6） |
| `lcw_quintet_obstruction.py` | α≠0 Levi-Civita Weyl-source branch における LCW spin-2 quintet higher-derivative obstruction の記号的検証（Section 7） |
| `ecw_non_cancellation_criterion.py` | 局所 ECW spin-2 jet non-cancellation criterion の記号的検証：AX/VT/MX トーションモードはいずれも LCW-HD-LD witness を cancel しない（Section 8.5, Appendix D） |

#### paper05/ 実行仕様

各 Paper05 検証スクリプトは `--output-dir DIR` を受け取り、既定では `../data/` に `<script_name>_YYYYMMDD_HHMMSS.log` を書き出します。`run_paper05.sh --output-dir DIR` は `DPPU_LOG_DIR` を設定して、全 Paper05 検証スクリプトのログ出力先を一括で上書きします。

| スクリプト | 直接実行時の主な引数 | 既定出力 | `run_paper05.sh` |
|-----------|----------------------|----------|------------------|
| `hamiltonian_constraint.py` | `--output-dir DIR` | `../data/hamiltonian_constraint_<timestamp>.log` | 対象 |
| `eh_ghy_match.py` | `--output-dir DIR` | `../data/eh_ghy_match_<timestamp>.log` | 対象 |
| `qny_orientation.py` | `--output-dir DIR` | `../data/qny_orientation_<timestamp>.log` | 対象 |
| `pform_exact_zero.py` | `--output-dir DIR` | `../data/pform_exact_zero_<timestamp>.log` | 対象 |
| `pint_channel_split.py` | `--output-dir DIR` | `../data/pint_channel_split_<timestamp>.log` | 対象 |
| `lcw_quintet_obstruction.py` | `--output-dir DIR` | `../data/lcw_quintet_obstruction_<timestamp>.log` | 対象 |
| `ecw_non_cancellation_criterion.py` | `--output-dir DIR` | `../data/ecw_non_cancellation_criterion_<timestamp>.log` | 対象 |

---

### visualize/ — 図表

図生成スクリプトは実行ログを作成しません。`--output` で画像ファイルを指定し、`--dpi` で解像度を指定します。

| ファイル | 説明 | 既定出力 |
|---------|------|----------|
| `fig2_boundary_geometry.py` | 時空シリンダー M = S³×[tᵢ,tƒ] の模式図：EH/GHY endpoint 向きと Nieh-Yan endpoint チャンネルの分離（Figure 2） | `../LaTeX/figures/fig2_boundary_geometry.png` |
| `fig3_hessian_rank.py` | α=0 と α≠0 の間での spin-2 加速度 Hessian H_{AB}^{acc} のランクの離散的ジャンプ（論文最終版の Figure 4） | `../LaTeX/figures/fig4_hessian_rank.png` |

---

## クイックスタート

```bash
# 依存パッケージのインストール
pip install -r requirements.txt

# 全スクリプトの実行（script/ ディレクトリから）
bash run_paper05.sh

# paper05 解析スクリプトのみ実行
bash run_paper05.sh paper05

# 出力ディレクトリを指定して実行
bash run_paper05.sh --output-dir /path/to/logs

# 単体実行
python scripts/paper05/hamiltonian_constraint.py --output-dir ../data

# 図生成（ログなし）
python scripts/visualize/fig2_boundary_geometry.py --output ../LaTeX/figures/fig2_boundary_geometry.png --dpi 300
```
