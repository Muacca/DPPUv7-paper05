# 2. 幾何・作用・変分領域

向き付けた正規直交frameを用い、signatureは  $`(-,+,+,+)`$ 、 $`\epsilon_{0123}=+1`$ 、 $`\epsilon^{0123}=-1`$  とする。正の体積形式は  $`e^{0123}`$  である。 $`r,N>0`$  とし、以下の左不変形式により物理半径を  $`r`$  に正規化する。構造方程式の空間添字は総和するので、循環する各空間外積の係数は2である。

式(G-01)。

$$
\begin{aligned}
e^0&=N\thinspace dt,& e^i&=r\sigma^i,& d\sigma^i&=\epsilon_{ijk}\sigma^j\wedge\sigma^k,\\
V_{3}&=2\pi^2,& D_{t}&=N^{-1}d/dt,& H&=\dot r/(Nr).
\end{aligned}
$$

幾何学的torsionをCartanの第一方程式で定義する。空間式は  $`(i,j,k)=(1,2,3)`$  とその循環置換に対し、表示された外積について追加の総和を取らない。振幅はすべて実数とし、ベクトルtorsionのframe成分を  $`V/3`$  と定める。

式(G-02)。

$$
T^a=de^a+\omega^a{}_{b}\wedge e^b,\qquad
T^0=0,\qquad T^i=\frac V3 e^{0i}+\frac{2\eta}{r}e^{jk}.
$$

式(G-03)。

$$
\begin{aligned}
a&=(1-\eta)/r,& b&=H-V/3,\\
\omega^0{}_{i}&=\omega^i{}_{0}=b e^i,&
\omega^i{}_{j}&=a\epsilon_{ijk}e^k.
\end{aligned}
$$

G-03をG-02へ代入すると指定torsionを得る。同じ接続を静的制限の前に微分すると、以下の四つの曲率blockを得る。

式(G-04)。

$$
\begin{aligned}
R^a{}_{b}&=d\omega^a{}_{b}+\omega^a{}_{c}\wedge\omega^c{}_{b},\\
R^0{}_{i}&=x e^{0i}+w e^{jk},& R^j{}_{k}&=z e^{0i}+y e^{jk},\\
x&=D_{t}b+Hb,& y&=b^2+(1-\eta^2)/r^2,\\
z&=-\dot\eta/(Nr),& w&=2b\eta/r,\qquad R=6(x+y).
\end{aligned}
$$

一定の  $`\theta`$  に対し、三つの曲率二乗作用はEC scalarと完全Nieh–Yan項を共有する。 $`\kappa^2>0`$ 、実数の  $`\alpha`$  を用いる。第3–4節では、半径とtorsion振幅を端点で固定した  $`\alpha=0`$  の境界値問題を扱う。第6節では一般の結合について形状二次作用と端点条件を調べる。

式(G-05)。

$$
\begin{aligned}
S_{X}&=\int_{M} e^{0123}\left(\frac{R_{\mathrm{EC}}}{2\kappa^2}+\alpha I_{X}\right)
+\theta\int_{M} dQ+S_{\mathrm{GHY}},\\
Q&=e^a\wedge T_{a},\qquad
dQ=T^a\wedge T_{a}-e^a\wedge e^b\wedge R_{ab}.
\end{aligned}
$$

式(G-06)。

$$
I_{\mathrm{LC}}=W_{\mathrm{LC}\thinspace abcd}W_{\mathrm{LC}}^{abcd},\quad
I_{\mathrm{IRR}}=W_{\mathrm{EC}\thinspace abcd}W_{\mathrm{EC}}^{abcd},\quad
I_{\mathrm{TF}}=(\mathrm{TF}R)_{abcd}(\mathrm{TF}R)^{abcd}.
$$

IRRは付録Aで定義する10成分の既約Weyl射影、TFは一般のmetric-compatible曲率に対する20成分のRicci-tracefree残余である。第3–5節はG-02の等方族を用い、第6節ではcoframeを明示的に変形し、同じframe定義のtorsion振幅を保持する。



第6〜7節はcoframeと二つのframe定義torsion振幅を族の中で変分し、第8節はcoframeを固定して残りの接続成分を独立に変分する。第6節では一般の曲率二乗結合について、形状二次作用と端点条件を与える。

[論文の入口](README_ja.md) / [参考文献](REFERENCES.md)
