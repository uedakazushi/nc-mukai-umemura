# 不安定な completion：Petri 制限と extension 問題

2026-12-05 / v0.9

## 範囲と再開先

W が King 半安定性を強制するという証明・反例は未完成である。現在の強い必要条件の完全証明は主稿 [completion-petri.tex](../papers/sections/completion-petri.tex) に置く。以下はその帰結、固定因子の計算方法、まだ役立つ障害を整理する。canonical overlap の concise 性は三型への還元にも Petri 制限にも不要である。

## 1. Schur 性と Petri 写像が残す三型

全射 β:B⊗C→F、dim(C,F)=(7,7) に対し、Schur 性だけから正 defect の部分表現 U は dim U=(c,c−1), c=3,4,5 に限られる。根拠は Hom(T/U,U)=0 と三矢印 Kronecker の Euler 形式である。defect d≥2 は判別式49−42d+5d²<0に反する。

Wでは50次元のExt¹(T,T)からHom(kerκ,cokerκ)へのPetri写像が単射である。片側の因子を動かす二つの部分変形に適用すると、追加のHom/End仮定なしに次の表を得る（主稿 `ptd:rank-reduction`）。

| c | dim U | dim V=T/U | a=dim cokerκU | b=dim kerκV | rank μ(e) | rank κU,κV |
| --- | --- | --- | ---: | ---: | ---: | --- |
| 3 | (3,2) | (4,5) | 1 | 3 | 0 | (7,13) |
| 4 | (4,3) | (3,4) | 2 | 2 | 0 | (10,10) |
| 5 | (5,4) | (2,3) | 3 | 1 | 0 | (13,7) |

第一関係のA-supportもWでは自動的に全体となる（`ptd:first-support`）。支持が3次元ならPetri像は高々8次元となり、単射性に矛盾する。

## 2. 固定因子の extension と接方向

任意の不安定 Schur T に対し Hom(V,U)=0 なので

\[
 d=\dim\operatorname{Ext}^1(V,U)=-c^2+8c-13
 =2,3,2.
\]

因子U,Vのsplittingを選んでβを上三角ブロックに書くと、拡大class e のconnecting mapは

\[
 \mu(e):\ker\kappa_V\longrightarrow\operatorname{coker}\kappa_U,
 \qquad\mu(e)=[\sum_b N_b\otimes e_b].
\]

coboundaryは左右のκで消えるため、これはExt¹(V,U)上の線型写像μを定める。r=rankμ(e)とすると

\[
 \dim\ker\kappa_T=4+a+b-r,
 \qquad (R,S)\in\mathcal I_8\iff a+b-r=4.
\]

一般のincidence点で固定因子の一次extension変位は

\[
 Z_e=\{\dot e:\mu(\dot e)(\ker\mu(e))\subset\operatorname{im}\mu(e)\},
 \quad\dim Z_e\ge d-(a-r)(b-r).
\]

End(U)=End(V)=CとHom(U,V)=0を仮定すると、基底変更で自明な方向はCeだけであり、Z_e/Ceは通常の相対接空間へ単射する。従ってWには(a−r)(b−r)≥d−1が必要である。例えばc=4,a=b=3,r=2は排除されるが、現在では上表のより強い必要条件が追加仮定なしでこの例を排除する。

## 3. 最小・最大 destabilizer と残余条件

defect一の部分表現は和・交わりで閉じ、一意な最小U_-と最大U_+を持つ。両端U_-とT/U_+はそれぞれのslopeで安定。中央M=U_+/U_-はdim(m,m), m≤2のθ半安定表現であり、W上ではkerκM,cokerκMともm次元である。

m=1ならMの矢印をℓ=(ℓ0,ℓ1,ℓ2)としてrank(Σℓb Nb)=3。m=2なら8×8のκMはrank6。この小さい条件を、第一netの判別曲線に沿って検査できる。

U_-=U_+の場合、両因子のSchur性とHom(U,V)=0は自動である。上表のr=0と相対剛性から

\[
 \ker\mu=\mathbb Ce,\qquad\operatorname{rank}\mu=d-1=1,2,1.
\]

ただしμ(e)=0は線型写像μ全体が零という意味ではない。標的Hom(kerκV,cokerκU)の次元は3,4,3なので、これらの階数条件は数値的に両立する。不安定なW点の存在・不存在は依然未決定。

## 4. 既存 defect-one 例を上三角に変形する方法の障害

主稿の既存反例U=P,V=Pᵗについて、有理数上で次を確認した。

- κU:16→12とκV:12→16はともにrank10で、a=b=2。
- extension cocycle空間は27次元、coboundaryはrank21。
- Hom(V,U)は3次元、Ext¹(V,U)は6次元。
- μ:Ext¹(V,U)→Mat(2,2)はrank3で、incidenceを保つ拡大classは3次元。

非分裂拡大もすべてHom(V,U)由来の少なくとも3次元の平方零自己準同型を持ち、Schurにならない。元の直和の上右ブロックだけを動かしてもW候補へ到達しない。入力は `scripts/verify_defect_one.py`、再現は [verify_extension_obstruction.py](../scripts/verify_extension_obstruction.py)。

## 5. 次に必要な検査

三型の安定因子または中央m≤2を持つ因子について、表のBrill–Noether条件とconnecting mapの階数条件を同時に解く。残った候補には他の逆Serreブロックを適用する。準有限性・開軌道性だけでGIT半安定性やpropernessを推論しない。

[verify_petri_defect.py](../scripts/verify_petri_defect.py) はEuler数、Hom上界、Petri不等式の有限な整数帰結を独立に検算する。候補の存在を認定するコードではない。数学的証明と実行計算、形式証明器による確認は区別し、形式証明器は未使用である。
