# 付録D. 形状一次での独立接続方程式

六つの順序付きbivector $`(01,02,03,12,13,23)`$ を用い、 $`a\lt b,c\lt d`$ の36曲率成分 $`\rho_{(ab)(cd)}=R_{abcd}`$ を並べる。pair対称性は仮定しない。全Lorentz normの対角計量は $`M_{(ab)(cd),(ab)(cd)}=4s_{a}s_{b}s_{c}s_{d}`$ である。各反対称pair基底tensorにA-01〜02を適用して射影行列 $`\Pi_{X}`$ を作る。従って二乗の勾配は次式となる。

式(X-04)。

$$
I_{X}=\rho^T\Pi_{X}^TM\Pi_{X}\rho,\qquad
\frac{\partial I_{X}}{\partial\rho}=2\Pi_{X}^TM\Pi_{X}\rho.
$$

この式は射影の随伴を明示的に含む。coframeを固定した独立接続摂動 $`J^a{}_{bk}`$ に対しK-03を微分する。

式(X-05)。

$$
\begin{aligned}
\delta R^a{}_{bcd}&=\frac{\delta_{c0}}N\dot J^a{}_{bd}-\frac{\delta_{d0}}N\dot J^a{}_{bc}
+J^a{}_{be}C^e{}_{cd}\\
&\quad+J^a{}_{ec}\Gamma^e{}_{bd}+\Gamma^a{}_{ec}J^e{}_{bd}
-J^a{}_{ed}\Gamma^e{}_{bc}-\Gamma^a{}_{ed}J^e{}_{bc}.
\end{aligned}
$$

$`\rho=\rho_{0}+\varepsilon\rho_{1}`$ 、 $`\delta\rho=\delta\rho_{0}+\varepsilon\delta\rho_{1}`$ と展開すると、形状一次の二乗変分は $`2(\Pi_{X}\rho_{1})^TM\Pi_{X}\delta\rho_{0}+2(\Pi_{X}\rho_{0})^TM\Pi_{X}\delta\rho_{1}`$ である。S-03の $`C^{[0]},C^{[1]}`$ 、それらのKoszul接続、背景contortionを代入する。lower添字で反対称な24接続方向のそれぞれについて $`V_{3}Nr^3`$ を掛け、scalar変分を加え、 $`\dot J`$ の係数を一回部分積分する。これで全接続Euler成分が得られる。

時間接続成分と二つの空間三次行列の反対称部分が四つのvector表現に対応し、その一次sourceは零となる。空間行列のtraceも零である。残る対称tracefree部分をK-01と縮約すると十個のsourceを得る。回転共変性により、形状spin 2から接続spin 2への各写像は五次元基底で単位行列に比例する。一成分の係数を $`\tau,u_{A},z_{A}`$ へ変換すれば、五方向すべてでX-02を得る。この導出は背景TF曲率が非零のときも背景と変分の交差項を保持する。

TFの非同値例ではU-06〜07が滑らかな局所等方背景を与える。その上のO-01は正則な線形四階方程式なので、初期値と三階までの微分を独立に指定できる。X-03で用いたデータでは初期点で $`q=q'=q''=0`$ 、 $`q^{(3)}=(r/N)^3d^3q/dt^3=128\sqrt2`$ となり、 $`E_{U_{1}}/V_{3}=NE_{u_{1}}/V_{3}=-512\sqrt2`$ を得る。保持方程式が決める四階微分はこの点で零となる。他の保持線形方程式と全背景接続方程式もこの点で零である。従って局所的な保持線形解は存在するが、初期点ですでに全接続方程式を満たせない。これは縮約等方TF背景上での形状一次の主張である。

[論文の入口](README_ja.md) / [参考文献](REFERENCES.md)
