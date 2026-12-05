# defect 一の不安定候補：extension 空間への還元

2026-12-05 / v0.8

## 範囲と未解決点

W が通常の King 半安定性を強制するという証明・反例はまだ得ていない。
既存の (3,2),(4,3),(5,4) への限定には、Schur 性のほかに canonical overlap K の C 側の concise 性が必要である。
W の定義（普通 Schur＋固定第一関係で相対接空間零）だけから concise 性が従うことは現行資料では未証明なので、W 全体と AS に必要な非退化部分を区別する。

以下は、その非退化部分の不安定候補に対する有限次元の還元である。

## 1. extension 次元は2,3,2

不安定な Schur 表現 T=(C,F;β) に、部分表現

\[
U=(C',F'),\quad\dim U=(c,c-1),\quad
V=T/U,\quad\dim V=(7-c,8-c)
\]

を取る。c∈{3,4,5} とする。任意の h:V→U は
T→V→U→T という平方零自己準同型を与える。この対応は単射なので、Schur 性から

\[
\operatorname{Hom}(V,U)=0.
\]

三矢印 Kronecker quiver の二項複体を使えば

\[
\dim\operatorname{Ext}^1(V,U)
=-\chi(V,U)=-c^2+8c-13
=\begin{cases}2&c=3,5,\\3&c=4.\end{cases}
\]

従って、因子 U,V を固定した不安定候補は、高次元の矢印行列全体ではなく2次元または3次元の extension 空間にある。分裂 extension は Schur でないので、非零 class の射影化で考えられる。ただし U,V 自体の変動は別に残る。

## 2. incidence は connecting map の階数条件

第一関係の net N_b を固定する。κ_U,κ_V を式κ=ΣN_b⊗β_bの各因子への適用とし、

\[
a=\dim\operatorname{coker}\kappa_U,\qquad
b=\dim\ker\kappa_V
\]

と置く。U,V の次元差から

\[
\dim\ker\kappa_U=4+a,\qquad
\dim\operatorname{coker}\kappa_V=4+b.
\]

extension class e の行列を

\[
\beta_i=\begin{pmatrix}u_i&e_i\\0&v_i\end{pmatrix}
\]

と書くと、κも同じ二段ブロック形式となる。核・余核の完全列の connecting map は

\[
\mu(e):\ker\kappa_V\longrightarrow\operatorname{coker}\kappa_U,
\qquad [\sum_iN_i\otimes e_i].
\]

因子のsplittingの変更は coboundary であり、左右のκで消えるため、この写像は

\[
\mu:\operatorname{Ext}^1(V,U)\longrightarrow
\operatorname{Hom}(\ker\kappa_V,\operatorname{coker}\kappa_U)
\]

上の線型写像として定まる。r=rankμ(e) とすれば

\[
\dim\ker\kappa_T=4+a+b-r.
\]

従って **I8 の条件は a+b−r=4** である。なお、K がC側でconciseなら b−r>0 である。b−r=0ならκ_Tの核がR⊗C'内に入り、concise性に反するからである。

固定U,Vのもとで、incidenceを保つ一次extension変位の空間は

\[
Z_e=\{\dot e\in\operatorname{Ext}^1(V,U):
\mu(\dot e)(\ker\mu(e))\subset\operatorname{im}\mu(e)\}.
\]

従って、d=dim Ext¹(V,U) として

\[
\dim Z_e\ge d-(a-r)(b-r).
\]

ここでも単なる下界を等号とは扱わない。

## 3. W から得られる追加の必要条件

特に

\[
\operatorname{End}(U)=\operatorname{End}(V)=\mathbb C,
\qquad\operatorname{Hom}(U,V)=0
\]

を追加仮定する。この条件をすべての不安定候補に自動適用してはいけない。

このとき、extension classの一次変位のうち基底変更で自明となるものは Ce だけである。
実際、Tの二段ブロック分解に沿って infinitesimal basis change を書くと、下左ブロックはHom(U,V)を与えるので零である。対角ブロックはU,Vの自己準同型なのでスカラーであり、上右ブロックの coboundary を除くとCeだけが残る。
従って Z_e/Ce は固定Rの通常の相対接空間へ単射する。

**W に属するためには dim Z_e=1 が必要**であり、特に

\[
(a-r)(b-r)\ge d-1
=\begin{cases}1&c=3,5,\\2&c=4\end{cases}
\]

が必要となる。

例えば c=4, a=b=3, r=2 は I8 の数値条件を満たすが、上の追加仮定の下では
3−(3−2)(3−2)=2 次元以上のextension接方向が残るので W から排除される。
またμ(e)が全射なら固定因子のextension変形がすべてincidenceを保ち、d≥2なのでWにならない。

一般の因子では上の単射の証明に使ったHom(U,V)=0とSchur条件が欠ける。
したがってこの必要条件をそれらの仮定なしに引用しない。

## 4. 既存defect-one例のextensionによるSchur化の障害

主稿の既存反例 U=P, V=P^T について、有理数上で次を計算した。

- κ_U:16→12, κ_V:12→16 はともにrank10。従ってa=b=2。
- extension cocycle空間は27次元、coboundaryはrank21。
- Hom(V,U) は3次元で、Ext¹(V,U) は6次元。
- μ:Ext¹(V,U)→Mat(2,2) のrankは3。incidenceを保つextension classesは3次元の線型空間となる。

したがって非分裂extensionは存在するが、**どれもHom(V,U)から少なくとも3次元の平方零自己準同型を持ち、Schurではない**。
元の直和例を上右ブロックだけ動かしてもW候補には到達しない。これは一般の不安定Schur表現を排除するものではない。

再現入力は`scripts/verify_defect_one.py` の整数行列であり、`scripts/verify_extension_obstruction.py` がκとcoboundary・connecting mapを厳密に再生成する。
探索ログや生成行列の保存は必要ない。

## 次に必要な検査

U,VのBrill–Noether条件（a,b）とHom/End条件を同時に制御する必要がある。
固定因子の2/3/2次元extension空間では、上の小さい determinantal rank stratum の零次元点を調べればよいが、因子自身の変形方向がまだ残る。
Wの準有限性や開軌道性だけでGIT半安定性・propernessを結論してはいけない。rank stratumの外へ退化する軌道閉包は、それらの性質と両立する。
