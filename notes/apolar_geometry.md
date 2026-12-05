# Tor net から幾何的 thread への残る橋

2026-12-05 / v0.9

ここで証明するのは、**CM twisted cubic に対応する点における条件付きの束の完全列**である。
Tor net の等方 Grassmannian の全点がそのような曲線に対応すること、scheme としての
Hilbert 空間との同定、得られる列の fullness・very strong 性は、このノートでは未証明。
従って以下だけで canonical completion の AS 性を認識したとは扱わない。

## 1. 定階数 6 の net に共通四次元等方空間はない

V を七次元、N ⊂ Λ²V* を三次元とし、すべての非零 σ ∈ N の階数が 6 とする。
共通等方な四次元部分空間 H ⊂ V があったと仮定する。

各 σ に対し H は最大等方部分空間なので、rad(σ) ⊂ H であり、pairing は
V/H → H* の階数 3 の単射を誘導する。
従って P(N) ≅ P² 上で

\[
0\to(V/H)\otimes\mathcal O(-1)
 \to H^*\otimes\mathcal O\to L\to0
\]

という line bundle L の完全列を得る。
しかし Whitney の公式は c₁(L) = 3h、c₂(L) = 6h² を与え、
line bundle の c₂ = 0 に矛盾する。従って H は存在しない。

この帰結として、任意の共通等方 U ⊂ V、dim U = 3 において評価

\[
N\otimes U\longrightarrow(V/U)^*,\quad
\sigma\otimes u\mapsto[v\mapsto\sigma(u,v)]
\]

は全射である。全射でなければ、その双対の核の非零元 v mod U によって
U + kv が共通等方な四次元空間になるからである。

## 2. CM twisted cubic の点での完全列

前提として、q: Sym²W → B が concise・二次生成で、syzygy 行列が全点 rank 6、
rank ℓ₂ = 14 を満たすとする。主稿 `fex:comparison`–`fex:eta-obstruction` の結果により

\[
\operatorname{Sym}^2V\to D_4\quad\text{は単射},\qquad
\beta:B\otimes V\to V^*\otimes M
\]

は Tor 積の交代 contraction に一致する。
定数 line M はこの節では自明化する。
Tor net の全非零形式が rank 6 であると仮定する。

さらに、点 U ∈ Gr(3,V,η) に対して U の三つの二次式が CM twisted cubic Γ の
ideal を生成し、その線型 syzygy 空間 E_Γ の次元が 2 であり、Hilbert–Burch 分解

\[
0\to E_\Gamma\otimes D(-3)
 \to U\otimes D(-2)\to I_\Gamma\to0
\]

を持つことを仮定する。
この条件の下で

\[
0\to\bigwedge^2U\to W\otimes E_\Gamma
 \xrightarrow{q\otimes1}B\otimes U
 \xrightarrow{\beta}(V/U)^*\to0
\tag{*}
\]

は完全である。

**証明。** Hilbert–Burch 分解の次数 4 部分から

\[
W\otimes E_\Gamma
=\ker(D_2\otimes U\to D_4)
\]

であり、左辺の包含は単射である。
q ⊗ 1 の核は V ⊗ U なので、その制限の核は

\[
\ker(V\otimes U\to D_4)
=\bigwedge^2V\cap(V\otimes U)=\bigwedge^2U.
\]

最初の等式では Sym²V → D₄ の単射性を使う。
最後の等式は、反対称 tensor の第二因子が U に入れば第一因子も U に入ることによる。
従って中央写像の階数は 8 − 3 = 5。

U の等方性から β(B ⊗ U) ⊂ (V/U)* であり、§1 によりこの写像は全射、階数 4。
二つの写像の合成は全体の恒等式 β ℓ₂ = 0 により零なので、
九次元空間 B ⊗ U の中で五次元の像と五次元の核が一致する。∎

CM twisted cubic の flat family が与えられれば、U と E_Γ はそれぞれ rank 3,2 の
束をなし、同じ一定階数の議論によって (*) は束の完全列になる。
これは Faenzi Proposition 6.4 の列について、global section の完全性だけに頼らず、
各点で完全性を証明する方法である。

## 3. 明確に残る部分

Schreyer Theorem 5.1 の逆構成には、H⁰(E_P³(1)) = 0 と β₃,₄ = 0 が使われる。
この二条件は今回の束の条件から従うため、一般性を外した同定の見通しはよい。
ただし、すべての等方 U について Hilbert–Burch 条件を証明し、その構成が
scheme の族に両立することを、このノートではまだ確認していない。

その後にも、E_Γ、U、Q*、O の列が目的の full very strong collection であることと、
その有限 thread の積が現在の q、β と一致することを確認する必要がある。
古典的 X が smooth prime V₂₂ であることだけから、与えられた有限 thread の AS 性を
自動的に結論しない。

一次参照：

- Faenzi, Theorem 4.5、Proposition 6.4、Lemma 6.6、Theorem 7.2:
  https://dfaenzi.perso.math.cnrs.fr/publis/v22.pdf
- Schreyer, Theorem 5.1（arXiv pp.13–14）:
  https://arxiv.org/pdf/math/9911044

この条件付き線型補題自体の独立した新規性は未確認である。
