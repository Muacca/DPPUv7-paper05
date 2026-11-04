# 5. 時間依存曲率と相対端点量

NY密度とPontryagin密度を正の体積形式の係数として定義し、内部添字対を全総和する。

式(C-01)。

$$
\begin{aligned}
Q&=\frac{6\eta}{r}e^{123},& Q_{\Sigma}&=6V_{3}r^2\eta,\\
dQ&=\mathcal N e^{0123},& \mathcal N&=\frac{6(2\eta\dot r+r\dot\eta)}{Nr^2},\\
\sum_{a,b}R_{ab}\wedge R^{ab}&=\mathcal P e^{0123},&
\mathcal P&=12(yz-xw).
\end{aligned}
$$

外積を直接取ると  $`T^a\wedge T_{a}=(4V\eta/r)e^{0123}`$  を得る。曲率側の同じ項は完全NYの組合せで相殺し、C-01の微分が残る。Pontryagin密度では三つのboost対が  $`-12xw`$ 、三つの回転対が  $`12yz`$  を与える。これらの式により静的・時間依存profileの局所密度とslice量が定まる。

区間の恒等式には同一接続の局所Chern–Simons primitiveを用いればよい。以下のmatrix traceの定義で、slice値と微分は次のとおりである。

式(C-02)。

$$
\begin{aligned}
\mathrm{CS}_{\mathcal P}&=-\mathrm{tr}\left(\omega\wedge d\omega+\frac23\omega\wedge\omega\wedge\omega\right),\\
\int_{\Sigma}\mathrm{CS}_{\mathcal P}&=V_{3}\Phi,&
\Phi&=8-12\eta+4\eta^3-12\eta r^2b^2,\\
\frac d{dt}\Phi&=Nr^3\mathcal P,&
\int_{M}\mathcal P e^{0123}&=V_{3}[\Phi]_{i}^{f}.
\end{aligned}
$$

多項式を微分し  $`D_{t}b=x-Hb`$  を用いると、C-01が項ごとに再現される。定数項はframeの選択によって固定される。端点primitiveが等しいと全積分は零となり、その間の局所密度は非零になり得る。図2は指定したoff-shell profileでこの関係を示す。

式(C-03)。

$$
r=N=1,\quad V=\dot V=\dot r=\ddot r=\dot N=0,\quad
\eta=\tfrac12,\quad \dot\eta=1
\quad\Longrightarrow\quad \mathcal P=-9,\quad\mathcal N=6.
$$

C-03は動的密度が非零となる純軸性の例である。相補的な縮約として、形式添字対をLorentz計量で上げた内部双対スカラーを用いる。

式(C-04)。

$$
\mathcal B=\frac1{16}\epsilon^{abef}R_{abcd}R_{ef}{}^{cd}=3(wy-xz).
$$

| 族 | NY / Pontryagin | 内部スカラー / slice量 |
| --- | --- | --- |
| 静的：全時間微分が零 | $`\mathcal N=\mathcal P=0`$ | $`\mathcal B=3wy`$ 、 $`Q_{\Sigma}`$  は非零可 |
| 動的AX： $`V=0`$ | 両者とも一般に非零 | $`\mathcal B`$  も一般に非零、C-01–04 |
| 動的VT： $`\eta=\dot\eta=0`$ | $`\mathcal N=\mathcal P=0`$ | $`\mathcal B=Q_{\Sigma}=0`$ |
| 動的MX | 両者とも一般に非零 | C-01–04の異なる式 |
| 補助場shell：恒等的に  $`\eta=V=0`$ | $`\mathcal N=\mathcal P=0`$ | $`\mathcal B=Q_{\Sigma}=0`$  |

静的AXおよびVTでは  $`\mathcal B=0`$ 、静的MXでは  $`\mathcal B\ne0`$  となり得る。任意のtorsionless profileは補助場shellの行に含まれる。AX・VT・MXは指定族の軸性・ベクトル・混合振幅を表す。

![fig2_dynamic_pulse](LaTeX/figures/fig2_dynamic_pulse.png)

区間  $`[-2,2]`$  のoff-shell pulse  $`\eta=(2/5)e^{-t^2}`$ 、 $`r=N=1`$ 、 $`V=0`$ 。局所NY・Pontryagin密度は非零だが、端点primitiveが等しいため全積分は零となる。primitiveの縦軸は  $`V_{3}`$  で除している。



同じcoframeのLC接続 $`\bar\omega`$ を参照に選ぶと、相対primitiveを構成できる。 $`K=\omega-\bar\omega`$ 、 $`\bar D K=dK+\bar\omega\wedge K+K\wedge\bar\omega`$ と置く。 $`\mathcal P(\omega)e^{0123}=-\mathrm{tr}(R\wedge R)`$ の規約で、次の形式を定める。

式(T-01)。

$$
\begin{aligned}
\mathcal T_{\mathcal P}(\omega,\bar\omega)
&=-2\mathrm{tr}(K\wedge\bar R)-\mathrm{tr}(K\wedge\bar D K)
-\tfrac23\mathrm{tr}(K\wedge K\wedge K),\\
d\mathcal T_{\mathcal P}&=-\mathrm{tr}(R\wedge R)+\mathrm{tr}(\bar R\wedge\bar R).
\end{aligned}
$$

導出には $`\omega_{s}=\bar\omega+sK`$ を用いる。この曲率は $`R_{s}=\bar R+s\bar D K+s^2K\wedge K`$ である。Bianchi恒等式とtraceの巡回性から $`\partial_{s}[-\mathrm{tr}(R_{s}\wedge R_{s})]=-2d\mathrm{tr}(K\wedge R_{s})`$ が従い、 $`s=0`$ から $`1`$ まで積分するとT-01を得る。同時local Lorentz変換では $`K`$ 、 $`\bar R`$ 、 $`\bar D K`$ が共役変換するので、相対形式は不変である。

式(T-02)。

$$
\int_{\Sigma}\mathcal T_{\mathcal P}
=V_{3}(\Phi-8)=V_{3}(-12\eta+4\eta^3-12\eta r^2b^2),\qquad
\int_{\Sigma}\mathrm{CS}_{\mathcal P}(\bar\omega)=8V_{3}.
$$

等方LCのPontryagin密度は零であり、T-02の時間微分はC-02と同じ密度を与える。相対slice値は参照接続で零となる。この量は同じframeの同定を用いて二つの接続を比較する端点量であり、量子化電荷の割当ては行わない。

[論文の入口](README_ja.md) / [参考文献](REFERENCES.md)
