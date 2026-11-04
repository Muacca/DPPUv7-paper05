# 旧規約との比較

[English](legacy_conventions.md) · [計算案内](README_ja.md)

v1の出力とv2以降の幾何学的規約を比較するための換算を示す。現在の計算は物理的な球面半径と幾何学的torsionを直接用いる。

旧  $`c=4`$  engineとの比較では、その半径parameterを  $`\rho`$ 、入力振幅を  $`(\eta_{\tau},V_{\tau})`$  とする。旧contortion規約では幾何学的torsionは  $`T=-\tau`$  である。現在の物理半径・振幅への同時変換は次のとおりである。

式(A-03)。

$$
\rho=2r,\quad\eta_{\tau}=-2\eta,\quad V_{\tau}=-V,\quad
V_{3}^{\mathrm{old}}=V_{3}/8,\quad p_{\rho}=p_{r}/2,\quad
\frac{V_{3}^{\mathrm{old}}\rho^3}{N^3}=\frac{V_{3}r^3}{N^3}.
$$

時間微分にも同じ定数因子を適用すると、体積・最高微分係数・曲率成分が一致する。旧APIのform-Hodge規約では、同じ幾何tensorに対し  $`P_{\rm form}^{\rm old}=-\mathcal P/2`$  である。付属コードは物理半径の規約を直接用いる。

## 内部双対縮約

共変スカラーとframe和は次のとおりである。

$$
\mathcal B=\frac1{16}\epsilon^{abef}R_{abcd}R_{ef}{}^{cd}=3(wy-xz),\qquad
\mathcal B_{\mathrm{frame}}=3(wy+xz).
$$

比較に用いる  $`\mathcal B_{\mathrm{frame}}`$  は、 $`c\lt d`$  の和で形式添字の重み  $`g^{cc}g^{dd}`$  を1にした量である。block  $`(x,y,z,w)=(1,2,3,4)`$  に対し  $`\cosh\chi=5/4`$ 、 $`\sinh\chi=3/4`$  のboostを施すと、 $`\mathcal B=15`$  は不変で、frame和は33から  $`231/4`$  へ変わる。静的な部分族  $`z=0`$  では両者は一致する。この比較はLorentz scalarに必要な計量因子を明示し、内部双対縮約と  $`\mathcal P`$  を定義する外積を区別する。
