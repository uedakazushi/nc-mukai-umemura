# 不安定な completion：Petri 制限と extension 問題

2026-12-05 / v0.11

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

## 5. 端因子の空でないrank locusと三対二因子の全認識

最小・最大destabilizerを使うと、不安定なW点は (3,2) の安定部分表現、(2,3) の安定商、または (4,3)/(3,4) の安定な両端を持つ。κ階数は順に7,7,10,10。独立に(5,4)型の安定因子を列挙する必要はない（主稿 `ep:four-types`）。

MU第一関係の安定な(n,n−1) Kronecker moduliに、κrank≤7（n=3）/≤10（n=4）の射影的閉部分スキームD3,D4を置く。**両者は空ではない。** 各Borel固定閉点は一つで、明示代表U3/U4のκrankは7/10、Petri rankは4/9、接空間次元は2/3。必要なBorel interval型は全3/7型で、全パラメーターのminor恒等式と開軌道論により残りを排除する（`ep:borel-fixed`）。全成分がこの固定点を通る。さらにD4では、全点安定かつκrank10の三変数族を構成し、その微分が基底変更方向と独立であることを確認した。接空間次元3と合わせ固定点は滑らかであり、非滑らか集合へのBorel固定点定理から、D4全体が滑らかな既約射影三様体となる（`ep:four-smooth`）。D4の同型型・偏極・MUとの同定は未証明。

D3については、Borel列挙に依存しない全schemeの認識を得た。V3上の標準sl2作用をE,H,Fとすると

D3 = { [q] ∈ P(V3) : rank[Eq,Hq,Fq]≤2 }。

q=ax³+3bx²y+3cxy²+dy³の座標で、idealは四つの三次式

- a²d−3abc+2b³
- abd−2ac²+b²c
- acd−2b²d+bc²
- ad²−3bcd+2c³

により生成される。被約部分は純三乗のtwisted cubic=P1で、全schemeは次数6・算術種数3の二重構造。a=1 chartは C[b,u]/(u²)、c=b²+u、d=b³+3bu である。証明はcokerκの双対からF→V3*の階数2写像を回収し、その像Lとψ_Lの核から矢印を復元する。非被約な族上でも像・核を部分束として構成し、基底変更と共通line twistを除いて相互逆にする（`ptd:three-two-determinantal`）。閉点の全単射からscheme同型を推測したのではない。

したがって、端因子のrank locusがMUで空であることを示してproper性だけで近傍を排除する道は使えない。この結果は、次の拡大問題に入力する端因子を明示するものであり、不安定なW点や新しいAS対象が存在するという結果ではない。D3の二重構造と、MU全体のfull hullのnilradicalを混同しない。二重twisted cubic自体はPan–Russo §2の古典的Jacobian schemeであり、四三次式はそのJacobian minorと一致する。今回の認識は端因子moduliとのscheme同型である。D4についてもFaenzi §5.3の一般V22のKronecker実現との比較を要する。

再現は `scripts/verify_destabilizing_factors.py`（型の全列挙・minor・安定性・接空間・D4の三変数族）と `scripts/verify_d3_rank_locus.py`（独立なsl2基底、四三次式、Groebner、局所環）。

## 6. 次に必要な検査

D3の決定因子表示とD4の三変数族・射影性を使い、安定端因子と中央m≤2を同時に置いたincidenceを構成する。Schur性にはHom(V,U)=0が必要で、拡大のconnecting map μ(e)=0を追加する。最小=最大の場合はdim Ext¹(V,U)=2,3,2とkerμ=Ceが必要。端因子の存在だけからこの同時条件が解けるとは限らない。

残った候補には末端Petriの通常相対剛性と他の逆Serreブロックを適用する。準有限性・開軌道性だけでGIT半安定性やpropernessを推論しない。

[verify_petri_defect.py](../scripts/verify_petri_defect.py) はEuler数、Hom上界、Petri不等式の有限な整数帰結を独立に検算する。候補の存在を認定するコードではない。数学的証明と実行計算、形式証明器による確認は区別し、形式証明器は未使用である。
