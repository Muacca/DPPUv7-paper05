# Lorentzian Einstein–Cartan Reduction: Boundary Terms, Curvature Identities, and Homogeneous Variations

Muacca — Version 2、2026-11-04。初版：2026-05-10。

[English](README.md) · [英語PDF](DPPUv7-paper05.pdf) · [英語LaTeX](LaTeX/main.tex) · [版間変更](CHANGELOG.md)

等方境界作用、動的端点量、vector・axial Weyl恒等式、二振幅torsion族における任意等方背景上の五成分斉次形状二次作用を導く。半径速度を含む九変数Hessianと端点運動量は、この族内の変分構造を示す。独立接続変分から追加のspin-2方程式を求め、Ricci-tracefree縮約の局所横断背景上で保持方程式との関係を調べる。

三作用はLC-Weyl (`LC`)、既約EC-Weyl (`EC_IRR`)、Ricci-tracefree EC (`EC_TRACEFREE`)。制限された曲率二乗が一致しても、独立接続方程式は異なり得る。成立条件と導出を本文・付録に示す。

| 本文 | 付録 |
| --- | --- |
| [1 導入](DPPUv7-paper05_sec01.md) | [A 射影とWeyl恒等式](DPPUv7-paper05_appA.md) |
| [2 幾何と作用](DPPUv7-paper05_sec02.md) | [B 等方変分と消去](DPPUv7-paper05_appB.md) |
| [3 等方方程式](DPPUv7-paper05_sec03.md) | [C 形状と境界の導出](DPPUv7-paper05_appC.md) |
| [4 符号付き境界作用](DPPUv7-paper05_sec04.md) | [D 独立接続](DPPUv7-paper05_appD.md) |
| [5 相対端点量](DPPUv7-paper05_sec05.md) | [E 添付資料](DPPUv7-paper05_appE.md) |
| [6 形状二次作用](DPPUv7-paper05_sec06.md) | [F 改訂注記](DPPUv7-paper05_appF.md) |
| [7 vector振幅消去](DPPUv7-paper05_sec07.md) | [参考文献](REFERENCES.md) |
| [8 追加接続方程式](DPPUv7-paper05_sec08.md) | |
| [9 結論](DPPUv7-paper05_sec09.md) | |

## 再現と添付資料

添付は `data`、`script`、`LaTeX` の三フォルダで構成する。[データ案内](data/revised/README.md)、[計算手順](script/README_ja.md)、[組版手順](LaTeX/README.md)、[旧規約の対応](script/legacy_conventions_ja.md)を参照。Python 3.10以降で以下を実行する。

```sh
python -m pip install -r script/requirements.txt
python -B script/paper05.py render --data-dir data/revised --output-dir rendered
python -B script/paper05.py recompute --output-dir recomputed
python -B script/paper05.py render --data-dir recomputed --output-dir rendered_recomputed
```

出力先には新規ディレクトリを指定する。renderは保存データだけを読み、recomputeは曲率成分・作用・Euler式・接続変分を再導出する。再計算には環境により数分以上かかる。

## 引用とライセンス

Muacca, *Lorentzian Einstein–Cartan Reduction: Boundary Terms, Curvature Identities, and Homogeneous Variations*, v2 (2026)。既存の[Zenodo record](https://doi.org/10.5281/zenodo.20084722)については、取得した原稿の版・日付を確認して引用する。[Repository](https://github.com/Muacca/DPPUv7-paper05)、[MIT License](LICENSE.txt)。連絡先：muacca@dmwp.jp。
