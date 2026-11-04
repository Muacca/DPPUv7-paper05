# Manuscript source / 原稿ソース

`main.tex` includes the English sections and appendices. `figures/` contains the three figures used by the paper. `main.tex` は英語の各節・付録を読み込み、`figures/` の三図を使用する。

With a LaTeX installation providing pdfLaTeX and the packages named in `main.tex`, run the following twice from this directory. `main.tex` に列挙したパッケージを含むLaTeX環境で、このディレクトリから次を二回実行する。

```sh
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The output is `main.pdf`. The bibliography is included in `main.tex`. 出力は `main.pdf`。参考文献は `main.tex` 内に記載している。

Figure generation and symbolic calculations are described in the [calculation guide](../script/README.md) / [日本語の計算案内](../script/README_ja.md). Saved numerical and symbolic results are described in the [data guide](../data/revised/README.md).
