# 付録A. 曲率射影とvector・axial Weyl恒等式

曲率成分は全添字を下げ、 $`R_{ab}=\tfrac12R_{abcd}e^c\wedge e^d`$  とする。各添字対は反対称である。このmetric-compatible曲率に対してRicci tensor、scalar、trace減算を定義する。

式(A-01)。

$$
\begin{aligned}
\mathrm{Ric}_{bd}&=g^{ac}R_{abcd},\qquad R=g^{bd}\mathrm{Ric}_{bd},\\
(\mathrm{TF}R)_{abcd}&=R_{abcd}-\tfrac12\bigl(g_{ac}\mathrm{Ric}_{bd}-g_{ad}\mathrm{Ric}_{bc}
-g_{bc}\mathrm{Ric}_{ad}+g_{bd}\mathrm{Ric}_{ac}\bigr)\\
&\hspace{12mm}+\tfrac R6(g_{ac}g_{bd}-g_{ad}g_{bc}).
\end{aligned}
$$

式(A-02)。

$$
\begin{aligned}
\mathcal A_{abcd}&=\tfrac12(R_{abcd}+R_{cdab}),\\
\mathcal U_{abcd}&=\tfrac13(\mathcal A_{abcd}+\mathcal A_{acdb}+\mathcal A_{adbc}),\\
W_{\mathrm{EC}}&=\mathrm{TF}(\mathcal A-\mathcal U).
\end{aligned}
$$

対称な対交換部分は21成分を持ち、その1次元の四形式部分を除くと20成分の代数的Riemann tensorとなり、対称Ricci部分を引くと10成分が残る。一方、36成分の元曲率から直接16成分のRicci部分を引くTFには20成分が残る。残余の対交換反対称tracefree部分9成分と四形式部分1成分は、完全Lorentz縮約で既約Weyl部分と直交する。これが二つの二次作用を区別する。両操作は冪等であり、torsionless Riemann tensorでは通常のWeyl射影と一致する。

完全NY恒等式の全添字交代記号縮約では、 $`T^a\wedge T_{a}`$  の係数が  $`1/4`$ 、 $`e^a\wedge e^b\wedge R_{ab}`$  の係数が  $`1/2`$  である。これは  $`[0123]=+1`$  の向き付けた記号による外積係数であり、添字を上げたLorentz epsilonに替えると負符号が加わる。



W-01の証明では、pair対称化と四形式除去の合成を $`\Pi_{\rm alg}`$ と記す。対称tensor $`S`$ に対し $`(g\mathbin{\wedge}S)_{abcd}=g_{ac}S_{bd}-g_{ad}S_{bc}-g_{bc}S_{ad}+g_{bd}S_{ac}`$ と定義する。LC正規frameの一点で曲率差を次のように分ける。

式(W-02)。

$$
\begin{aligned}
(D_{u})_{abcd}&=g_{ad}\bar\nabla_{c}u_{b}-g_{bd}\bar\nabla_{c}u_{a}
-g_{ac}\bar\nabla_{d}u_{b}+g_{bc}\bar\nabla_{d}u_{a},\\
(D_{a})_{abcd}&=\epsilon_{abdl}\bar\nabla_{c}a^l-\epsilon_{abcl}\bar\nabla_{d}a^l,\\
Q_{abcd}&=g^{ef}(K_{aec}K_{fbd}-K_{aed}K_{fbc}),\qquad R-\bar R=D_{u}+D_{a}+Q.
\end{aligned}
$$

$`D_{u}`$ のpair対称化では微分の対称部分が負符号で残る。 $`D_{a}`$ では四次元の五添字反対称化が零であるため、pair対称部分は四形式となり $`\Pi_{\rm alg}`$ が除く。 $`Q`$ を展開するとvector・axialの混合項もpair対称化後には四形式だけを与える。二つの非混合項にepsilonの二重縮約を用いると次式を得る。

式(W-03)。

$$
\begin{aligned}
\Pi_{\rm alg} D_{u}&=g\mathbin{\wedge}[-\bar\nabla_{(a}u_{b)}],\qquad \Pi_{\rm alg} D_{a}=0,\\
\Pi_{\rm alg} Q&=g\mathbin{\wedge}S,\qquad
S_{ab}=u_{a}u_{b}-\tfrac12u^2g_{ab}-a_{a}a_{b}+\tfrac12a^2g_{ab}.
\end{aligned}
$$

$`a_{a}=g_{ab}a^b`$ 、 $`u^2=g^{ab}u_{a}u_{b}`$ 、 $`a^2=g_{ab}a^aa^b`$ とする。 $`g\mathbin{\wedge}S`$ を縮約すると $`\mathrm{Ric}=2S+g\thinspace\mathrm{tr}S`$ 、scalar $`6\thinspace\mathrm{tr}S`$ を得る。A-01へ代入すればtensor全体が相殺される。したがってW-02の三項すべての既約Weyl射影が零となり、W-01が点ごとに、従って任意の滑らかな場について成立する。この導出は四次元と指定したcontortion型を用いる箇所も明示する。

[論文の入口](README_ja.md) / [参考文献](REFERENCES.md)
