# completion の境界：Petri 制限と extension 問題

2026-12-05 / v0.17

## 範囲と再開先

W が第二netのKing半安定性を強制するという証明・反例は未完成である。第一netの半安定性は証明済みであり、現在の主経路は始点gateを保った逆向き射影rank locusの像の認識（主稿 `rev:projective-section`）。本ノートの§1–9は第二netの不安定候補を除く補助経路、§10は逆向きの厳密半安定な第一net、§11は定階数六の外の判別七次曲線を扱う。現在の強い必要条件の完全証明は主稿 [completion-petri.tex](../papers/sections/completion-petri.tex) に置く。以下はその帰結、固定因子の計算方法、まだ役立つ障害を整理する。canonical overlap の concise 性は三型への還元にも Petri 制限にも不要である。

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

MU第一関係の安定な(n,n−1) Kronecker moduliに、κrank≤7（n=3）/≤10（n=4）の射影的閉部分スキームD3,D4を置く。**両者は空ではない。** 各Borel固定閉点は一つで、明示代表U3/U4のκrankは7/10、Petri rankは4/9、接空間次元は2/3。必要なBorel interval型は全3/7型で、全パラメーターのminor恒等式と開軌道論により残りを排除する（`ep:borel-fixed`）。全成分がこの固定点を通る。さらにD4では、全点安定かつκrank10の三変数族を構成し、その微分が基底変更方向と独立であることを確認した。接空間次元3と合わせ固定点は滑らかであり、非滑らか集合へのBorel固定点定理から、D4全体が滑らかな既約射影三様体となる（`ep:four-smooth`）。さらに `ep:four-point-recognition` により点評価の射X_MU→D4はscheme同型である。逆写像はkerκᵗの2×3 syzygy行列のminorsから等方三平面を回復する。支配族上のapolar恒等式をD4の既約被約性で延長し、共通因子などの閉い悪条件を唯一のBorel固定点で排除する。

D3については、Borel列挙に依存しない全schemeの認識を得た。V3上の標準sl2作用をE,H,Fとすると

D3 = { [q] ∈ P(V3) : rank[Eq,Hq,Fq]≤2 }。

q=ax³+3bx²y+3cxy²+dy³の座標で、idealは四つの三次式

- a²d−3abc+2b³
- abd−2ac²+b²c
- acd−2b²d+bc²
- ad²−3bcd+2c³

により生成される。被約部分は純三乗のtwisted cubic=P1で、全schemeは次数6・算術種数3の二重構造。a=1 chartは C[b,u]/(u²)、c=b²+u、d=b³+3bu である。証明はcokerκの双対からF→V3*の階数2写像を回収し、その像Lとψ_Lの核から矢印を復元する。非被約な族上でも像・核を部分束として構成し、基底変更と共通line twistを除いて相互逆にする（`ptd:three-two-determinantal`）。閉点の全単射からscheme同型を推測したのではない。

したがって、端因子のrank locusがMUで空であることを示してproper性だけで近傍を排除する道は使えない。この結果は、次の拡大問題に入力する端因子を明示するものであり、不安定なW点や新しいAS対象が存在するという結果ではない。D3の二重構造と、MU全体のfull hullのnilradicalを混同しない。二重twisted cubic自体はPan–Russo §2の古典的Jacobian schemeであり、四三次式はそのJacobian minorと一致する。今回の認識は端因子moduliとのscheme同型である。D4については既存のFaenzi §5.3の一般V22のKronecker実現そのものを新規とせず、小行列式の定める全scheme、MU特殊化、拡大へのHom障害を今回の具体的認識として区別する。

再現は `scripts/verify_destabilizing_factors.py`（型・minor・安定性・接空間・D4の三変数族）、`scripts/verify_d3_rank_locus.py`（独立なsl2基底、四三次式、Groebner、局所環）、`scripts/verify_d4_point_reconstruction.py`（対称化基底、syzygy、minorsのapolar性、普遍Hom）。

## 6. 四対三型の全対のHom障害と古典開への伝播

定階数6の交代net η:V7→V7*の等方三平面LからT_L=(L,(V/L)*)を作る。T_Lとその双対は安定である。L≠Mなら包含・商写像M→V/Lと負の制限(V/M)*→L*が非零Hom(T_M,T_L^∨)を与える。対角では等方性の微分によりT_LXからこのHomへの単射がある。したがってXが滑らかな三様体なら全点対でHomは非零となる（`ep:point-Hom`）。

この準同型は任意の拡大0→U→T→V→0に非零平方零自己準同型T→V→U→Tを与える。MUではD4=X_MUなので、(4,3)/(3,4)、κrank(10,10)の安定端因子を持つ拡大はすべて非Schurである。

相対点評価g:X_T→D4_Tは束条件と滑らかさを持つ古典開T上で定義される。X/Tはsmooth、D4/Tはproperであり、MU fiberではgが同型である。properかつ準有限となるよう基底を縮め、O_D→g_*O_Xの余核をNakayamaで消す。sourceの平坦性で核の特殊化も零となるため、さらに基底を縮めてgは同型となる（`ep:proper-flat-isomorphism`, `ep:four-classical-open`）。MU上の多項式恒等式を全netへ直接延長した議論ではない。

従ってMUを含む非空古典開では、残る不安定W候補は安定な(3,2)部分表現または(2,3)商を持つ場合に限られる。全古典locus・全ASへの半安定性の証明はまだない。

## 7. 滑らかな第一判別曲線と三対二因子

det Nが滑らかな四次曲線Cなら、対称性を仮定せずD3(N)≅Cがschemeとして成立する（`ptd:smooth-quartic-endpoint`）。右核の次数6埋込みΓ_N⊂P(R)はΦ_N(q)=[N0q,N1q,N2q]の三次小行列式で定まる。F_q=imΦ_N(q)^⊥、C_q=ker(B*⊗F_q→R*)とそのcontractionで全端因子を回復する。

同型は非被約基底上の部分束と商束を使って証明した。cokerκの次元1は、P(cokerκ*)から種数3曲線への射が定数であることとSchur性から従う。`verify_smooth_quartic_endpoint.py` は非対称な滑らかquarticの例で、Jacobian三chartのideal=(1)、symmetrizer次元0、κrank7、Petri rank5、接空間1をQ上で確認する。非thetaでも端因子は存在するため、これだけでAS性や対称性は結論しない。

## 8. 第二netによる探索範囲の縮小

可逆なβ(x)があればθ半安定である。全非零β(x)がrank6なら、交代性を仮定せずθ安定となる。後者はP2上のkernel O(−4)、cokernel O(3)とChern characterの比較から証明した（`cpp:corank-one-semistable`）。従って不安定候補はdet β≡0で、少なくとも一点でrank≤5へ落ちる。

次はこの閉条件を、残る最小端因子、中央m≤2、μ(e)=0、Hom消滅、末端Petri単射性と同時に課す。最小=最大の場合のkerμ=Ceを使い、残った候補には他の逆Serreブロックを適用する。準有限性・開軌道性だけからGIT半安定性は推論しない。

## 9. 対角解消から見た接続写像（条件付きの計算）

Faenziの自然な対角解消が成立するXに限定する。一般のXはTheorem7.2、MUはProposition8.3で確認できる。0→K→B⊗U→Q*→0を代入すると、その対角解消は

\[
0\to E\boxtimes E\to B\otimes U\boxtimes U
\to(Q^*\boxtimes U)\oplus(U\boxtimes Q^*)
\to\mathcal O\to\mathcal O_\Delta\to0
\]

となる。元の解消からこの複体への包含の商はU⊠Q*上の恒等写像の二項複体であり、完全性は変わらない。中央の射は両因子の点評価、次の射は自然pairingの和で、符号は交代性に合わせる。

双対の(x,y) fiberは、端因子U=T_x^∨、V=T_yに対するcochain複体1→24→27→4となる。中央はKronecker coboundary、最後はqによるsyzygy同士のcontractionで、接続写像μのcochain表示である。対角外では完全、対角上では正則埋込みのKoszul fiberの次元(1,3,3,1)から次を得る。

| 点対 | Hom(V,U) | Ext¹(V,U) | rank μ | dim ker μ |
| --- | ---: | ---: | ---: | ---: |
| x≠y | 1 | 4 | 4 | 0 |
| x=y | 3 | 6 | 3 | 3 |

rank27→4の束写像の余核はExt³(O_Δ,O)というΔ上の直線束であり、零次Fitting idealはI_Δである。従ってcochain写像の4-minor rank-drop schemeは対角になる。Ext¹自体の次元は対角で跳ぶので、一定階数のExt束の間の写像としては記述しない。この条件付き比較の人手監査と先行性の最終確認は未了であり、本文の四対三型排除はこの精密化に依存しない。

[verify_petri_defect.py](../scripts/verify_petri_defect.py) はEuler数・Hom上界・Petri不等式の整数帰結を独立に検算する。候補の存在は認定しない。形式証明器は未使用である。

## 10. 定階数六の第二netと第一netの安定因子

この節ではβを固定して(4,4)の第一net Nを動かす。全非零β_bがrank6なら、既知理論で交代化でき、第二net自身はSchurである。主稿 `rev:two-factor-rank-bound` の一般下界rankκ≥10は、低階数locusの全三strataの次元36/47/48と合同軌道49の比較による。

滑らかなX_βでは `rev:smooth-two-factor-bound` が下界を12へ上げる。rank≤10の核からP1上の評価束を作り、次数≥2の直線束成分の二連続syzygyから等方三平面と非零conormal核を構成するためである。さらに `rev:three-factor-smooth-bound` は、det Nの仮定なしで安定(3,3)因子のrankκ≥15を与える。

| 第一netの安定因子分割 | 定階数6だけでの条件 | X_βが滑らかな場合 |
| --- | --- | --- |
| 1+1+1+1 | 階数24で排除 | 排除 |
| 2+1+1 | 階数22以上で排除 | 階数24以上 |
| 2+2 | 両因子の階数10、μ(e)=0が必要 | 階数24以上で排除 |
| 3+1 | 三次元因子の階数14以下が必要 | 階数21以上で排除 |

従って滑らかな古典的第二netでは、半安定(4,4)・rankκ≤20の全候補は安定である（`rev:smooth-first-stable`）。三次元因子の証明は、conormal零恒等式で点別核型を(4,0),(0,4),(2,2)へ限定し、前二者を行列式自明な大域生成束で排除する。2/2型は共通kernelを持つ定階数二pencilとなり、Nを対称化する。核束のP1族が固定P2内の非退化conicを与え、Xの射影性によりconicは一定となる。核束M⊕Mのch2=22m²ℓと、Lagrangian束からのch2=3ℓが矛盾する。証明の正本は主稿、三pencilの係数検算は `scripts/verify_three_factor_pencils.py`。

特異なX_βでは二つの残存型を引き続き区別する。2+2の始点gate候補はSchurなので、安定因子U,Vは異なり、Homの両方向が零、Ext¹(V,U)は4次元である。核・余核はいずれも4次元であり、μ_β:Ext¹(V,U)→Hom(kerκ_V,cokerκ_U)は4→16の線型写像となる。rankκ_N=20+rankμ_β(e)だから、非零核に属する非分裂拡大だけが残る。特異境界でのμの単射性と、三次元因子のrank≤14 locusの空性は未証明である。

滑らかな定階数六の場合は、始点Ext²(I0,P0)=0からK3切断上の剛性を使って中央完全性を導き、全AS第一関係の一意性まで解決した（主稿 `rev:rigid-geometric-recognition`–`rev:constant-beta-family-isomorphism`、[apolar_geometry.md](apolar_geometry.md) §8–9）。以下では定階数六の外で、この有限判定をそのまま使えない理由を具体化する。

## 11. 定階数六の外：判別七次曲線と始点gate

### 11.1. 既知Jordanian軌道の判別式

`verify_regular_jordanian.py` の正規形で、E_{i−1,i}=i、F_{i,i−1}=7−i（1≤i≤6）、H=diag(3,2,1,0,−1,−2,−3) と置く。

\[
\beta_0=E,\qquad \beta_1=-H/2,\qquad
\beta_2=-F/4-H/2+6I-5E+2E^2-E^3/5-2E^4/15+E^5/30.
\]

この基底では、q=4xz−y²−2yz として

\[
\det(x\beta_0+y\beta_1+z\beta_2)
=\frac{27}{8}zq(q+15z^2)(q+120z^2).
\]

これはQ[x,y,z]上で検算した恒等式である。判別曲線は直線z=0と三つの滑らかなconicの和となり、conicは[1:0:0]だけで互いに交わり、各交点数は4である。既知Jordanian軌道を認識する不変量として使えるが、任意の非古典AS候補にこの因数分解が必要だという証明はない。検算は既存の [verify_regular_jordanian.py](../scripts/verify_regular_jordanian.py) に統合した。

### 11.2. 滑らかな七次曲線を持つ非AS候補

逆向きの射影的rank条件だけでは、滑らかな判別七次曲線を排除できない。具体的に

\[
D=\operatorname{diag}(0,1,2,3,4,5,6),\quad
u=(1,1,1,1,1,1,1)^t,\quad v=(1,2,3,5,7,11,13)^t,
\]
\[
\beta_0=I_7,\qquad\beta_1=D,\qquad\beta_2=D^2+uv^t
\]

とする。L_i=x+iy+i²z、a_i=v_i（0≤i≤6）なら、行列式補題は

\[
p(x,y,z)=\prod_{i=0}^6L_i+
z\sum_{i=0}^6a_i\prod_{j\ne i}L_j
\]

を与える。C=V(p)は滑らかである。三偏微分が生成するidealは、x,y,zを一つずつ1とする三つのchartですべて(1)となることをQ上のGröbner計算で確認した。軽い再現ではF_101上で同じ計算を行う。この有限体計算から標数零へ移れる理由は、射影的Jacobian零点集合のSpec Zへの像が閉であり、一般点を含めば全ての閉点を含むためである。有限体の標本から一般性を推測してはいない。

安定な(2,2) netを

\[
T_0=\begin{pmatrix}1&0\\0&0\end{pmatrix},\quad
T_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
T_2=\begin{pmatrix}0&0\\0&1\end{pmatrix}
\]

と取る。任意の非零source直線の三矢印による像は二次元なので安定であり、Schur complementから

\[
\kappa_{T,\beta}=
\begin{pmatrix}I_7&D\\D&D^2+uv^t\end{pmatrix},\qquad
\operatorname{rank}\kappa_{T,\beta}=8
\]

となる。P=(0,−1,1)、Q=(2,−3,1)はそれぞれ(L_0,L_1)、(L_1,L_2)の共通零点で、β(P)、β(Q)の階数は6である。そこで

\[
N_b=T_b\oplus P_b\oplus Q_b\quad(b=0,1,2)
\]

と置くと、Nは(2,2)+(1,1)+(1,1)型のpolystable第一netで、κの階数は8+6+6=20となる。Nの矢印を縦に積んだ行列はrank4、βは全射なので、これはI8と逆向き射影rank locusの点を与える。

三つの安定因子は互いに非同型なのでEnd(N)の次元は3であり、始点検査では

\[
\operatorname{rank}\epsilon^1=13,\qquad
\dim\operatorname{Ext}^1_\Lambda(I_0,P_0)=2.
\]

従ってASではない。さらにこの具体点ではQ上のPetri行列の階数が17であり、Ext²_Λ(I0,P0)の次元も32−13−17=2である。**rank ε²=17だけを使う判定には、滑らかな定階数六という仮定が不可欠である。** なおdiag(v_i)β_bはすべて対称であり、この非AS例は第二netの対称化可能性も満たす。

固定したβのままP,QをCの異なる二点に動かしても、各β(P),β(Q)はrank6であり、同じ構成が成立する。Jordan–Hölder因子は unordered pair {P,Q} を識別するので、固定βの射影fiberにはSym²Cの対角外でパラメーター付けられる二次元の非AS polystable点族がある。この議論は同じβの別の安定第一netによるAS completionの存在・不存在を決めない。また、Petri rank17をこの二次元族の全点について主張してはいない。

再現は [verify_smooth_septic_non_as.py](../scripts/verify_smooth_septic_non_as.py)。`--rational-smoothness` を付けると三chartをQ上で直接検算し、指定のP,Qに対するEnd、κ、Petriの階数も厳密に確認する。

### 11.3. 残る曲線上の認識問題

一般の7×7 net βでdet βが滑らかな七次曲線Cなら、線型解消

\[
0\longrightarrow C_0\otimes O_{\mathbb P^2}(-1)
\xrightarrow{\beta}F_0\otimes O_{\mathbb P^2}
\longrightarrow i_*L\longrightarrow0
\]

の余核はC上の直線束である。ここでdim C_0=dim F_0=7。Hilbert多項式からg(C)=15、deg L=21となり、解消をO(−1)で捻ればL(−1)は次数14のacyclic直線束となる。

次の課題は、この曲線・直線束データと、第一netのEnd(N)=Cおよび始点の剛性Ext¹_Γ(M_N,M_N)=0を結ぶことである。rankκ=20だけから判別曲線の特異性やJordanian因数分解を導く経路は上の例で遮られる。始点gateを保持した候補商の像を調べ、特定の非AS族を排除したことと、そのβにAS対象が全くないことを区別する。

### 11.4. 一次・二次因子の全拡大の排除

主稿 `sep:rank-eight-normal-form`–`sep:small-partitions-excluded` に全点の証明を統合した。det βがsmooth septicなら、安定(2,2)因子Tのκrankは8以上である。等号ではTを§11.2の対称形にし、β=(I,X,X²+uℓ)と書ける。既約なdetからβが安定なので、uはXの巡回ベクトル、ℓは双対的に巡回的となる。

p∈Cに対するL(t)=p0+p1t+p2t²、k∈ker β(p)を用いると、Ext¹_Kr(S_p,T)はC[t]_≤3 / L·C[t]_≤1である。拡大のconnecting mapはP(t)の三次係数をP3として

\[
[P]\longmapsto[P(X)k+P_3Xu\ell(k)]\in V/\mathbb Cu.
\]

p2≠0,ℓ(k)≠0の場合はkの巡回性、p2≠0,ℓ(k)=0の場合はkの最小多項式が正確に二次であること、p2=0の場合はu,Xu,kの独立性から、全点で単射となる。転置により逆向きも単射であり、階数を保つ非自明な拡大は存在しない。

従って半安定N4・κrank≤20では、分割1⁴はrank≥24で排除される。2+1+1では全階数が8+6+6に等しく、各Jordan–Hölder段で階数が加法的となる。三頂点代数Γの加群Mへ移すとExt¹_Γ=ker μであり、二次因子と一次因子の両方向Ext¹が零になる。これは一次因子の反復拡大にも伝わるため、p=qの自己拡大も含めてTが直和因子となり、NはSchurでない。

この結果は§11.2の非AS族と整合する。**smooth septicで残る厳密半安定な始点候補は2+2と3+1、ほかに安定N4である。** 3+1の始点条件は次節で絞り、両端条件での排除は§11.7で行う。三場合のμ式・coboundary・両向きrank2のQ上検算は既存の `verify_smooth_septic_non_as.py` に統合した。全点の結論は本文の巡回性の証明による。

### 11.5. 3+1：始点剛性と曲線上の退化点

`sep:three-one-initial`。安定三次因子Tと一次因子S_pは両方向Hom=0で、各方向のKronecker Ext¹は三次元。曲線外でS_pの縮約が可逆なら、階数20はrankκ_T=13で全拡大に保たれる。曲線上でrankκ_T=13なら階数20はconnecting mapの非零条件である。いずれも射影拡大空間の二次元接空間が始点Ext²に入る。部分表現の一階変形をHom(部分,商)が記述し、その消滅が軌道方向への吸収を防ぐ。

残るのは曲線上でrankκ_T=14の場合で、拡大方向ごとにμは階数3→7の束写像。階数保存拡大は射影核にあり、始点剛性はμのrank2および曲線上のrank≤2退化スキームの被約孤立性を強制する。rank2の点では3×3 minorの微分を全て個別に計算する代わりに、T_pC→Hom(ker μ_p,coker μ_p)の非零性を検査すればよい。この検査はTを固定しており、Tが動く変形や末端は含まない。次はrank14の安定Tを調べ、二方向の退化点候補に末端条件を適用する。

### 11.6. 特異三次因子の排除と商net

`sep:singular-three-excluded`。det T≡0の安定三次因子に階数一の矢印があれば、その核平面から像直線で割った二次元空間への残りのpencilが特異となる。共通核または共通像が安定性に反する。階数二の空間の既存分類からTは三次交代標準形となる。β=(I,X,Y)とすれば縮約階数は14+rank[X,Y]。可換ならβの判別式が分解するので、始点条件のrank14は起こらない。

`sep:three-one-quotient-net`。残るTに対し、D=ker β(p)とL=Σβ_b(D)（次元2）で割った商β̄は(6,5)型で、部分表現をβに引き戻すと重み6f−5cで安定と分かる。S_pからTへの拡大ではrank μ=rank κ_{T,β̄}−8で、μのrank≤2退化スキームは15×18行列κ_{T,β̄}のrank≤10スキームと一致する。逆拡大は転置。次節ではこの小行列式の点を個別に求めず、末端条件を排除する。

### 11.7. 3+1の末端非剛性と全排除

`sep:three-one-terminal-excluded`。第一netがTを部分、S_pを商に持つ場合、第二netをG=(6,5)からH=(1,2)への拡大として変形する。Gは系の商net、Hはpに対応する核直線とその矢印像の平面。始点条件の下でκ_{N,H}は単射、κ_{N,G}はrank15または16。κ_{S_p,H}=0なので小因子間の余核写像には核直線Jがあり、像は二次元。元の第二netではJがTのconnecting mapの像に一致し、Nのconnecting mapはκ_{T,G}の八次元核上で零になる。この自然性から、どちらの階数の場合も階数20を保つ接条件は高々16本。射影拡大空間は次元≥19なので少なくとも三方向残り、中間項を固定して動く部分表現の接方向は滑らかな七次曲線に沿う一方向に限られる。従って基底変更を除いて少なくとも二方向残る。逆拡大は同時転置。これでsmooth septicの3+1は両端条件で全排除される。2+2の排除は§11.10で行う。

### 11.8. 2+2の末端階数制限

`sep:terminal-filtration-bound`：第一netの部分Uと商V′に対し、βを動かす末端接写像ではker κ_Uからcoker κ_V′への成分が零。よってrank δ²≤64−ab（a=dim ker κ_U、b=dim coker κ_V′）。smooth septicの2+2では各安定因子のrank≥8、全階数20よりa,b≤6とa+b≥8。末端のab≤14と合わせると{a,b}={2,6}のみ。従って因子階数は8と12で、階数加法性が従う。始点Schur性から非分裂で、階数8の巡回形からβは対称化可能（`sep:two-two-terminal-ranks`）。

次の検査では階数8の因子を固定してβ=(I,X,X²+uℓ)と正規化し、階数12の因子に対するKronecker Ext¹から核・余核間への写像の核を求める。もし非零核があれば、階数加法性により末端接写像は二つの対角成分と次元12の上三角成分を持つ。対角成分を合わせた写像の階数をdとすればd≥38が必要であり、その核上の上三角成分の階数が少なくとも50−dであることも必要。§11.10ではこの末端接計算に先立って階数保存拡大を排除する。

### 11.9. 階数12の因子を検査する4×4行列

`sep:two-two-polynomial-reduction`。階数8の因子の巡回標準形ではV=C[t]/(m), u=1。二因子が非同型なら行列式conicが異なるので、β₀と階数12の因子の第2添字の矢印を同時に可逆にする基底を選べる。後者で左から割ったモニック行列多項式をP(t)=t²I+At+Bとする。次数1以下の二成分qについてmq=P k_q+r_qと除法し、M(q)=r_q−ℓ(k_q)とすれば、rankκ_{T′,β}=10+rank M。補助変数q付きの18×18行列をmまたはPで割る消去により、小行列式イデアルの同値も従う。

`sep:two-two-terminal-slice`。階数加法性から、固定Nに対する末端接条件を階数8因子の接条件の中で検査できる。βの左右基底変更を除く座標はmの七係数とℓの七成分。4×4行列Mのrank2の接条件とconnecting map=0の接条件が残る。最初は高々4本、後者は高々12本。階数保存型の非分裂拡大の存在と、両端条件の判定は未完。

固定Pではさらに Z=t倍（C[t]²/P C[t]²上）、E=一次係数を定数列にする写像とおくと、M=m(Z)−E g(Z)（g=[m Σ_{j=0}^6 ℓ(t^j)t^{-j−1}]の非負冪部分）。(m,g)は十四変数の別座標で、この表示によりMは固定Pに対してアフィン線型になる。証明は本文のLaurent係数の比較による。

特にZの特性多項式がmを割り、g(Z)が可逆ならM=−E g(Z)は階数2である。この条件は階数12だけを保証する。滑らかさや非分裂拡大、両端条件とは区別して、具体候補の探索に使える。

この階数の組自体は実現する。§11.2の滑らかなβを使い、T′=(B,A,I₂) として A=diag(0,−6)、Bの行を (1,1),(10,10) とする。I₂があるため安定性はAとBの共通不変直線の不存在と同値で、Aの二本の固有直線はいずれもBで保たれない。P=t²I₂+tA+Bの行列式はt(t−1)(t−2)(t−3)。各根λではP(λ)の左核がZの固有値λを与える（余りをλで評価し、そのcovectorを掛ける）。よってこれがZの特性多項式で、m=∏_{j=0}^6(t−j)を割る。§11.2の重みa_jからg(t)=m(t)Σ_j a_j/(t−j)が得られ、g(j)=a_jm′(j)≠0である。従ってg(Z)は可逆でMの階数は2。これは同一の滑らかなβについて安定因子の縮約階数8と12が共存する例である。拡大が非分裂で階数保存となることは含まない。

この例のconnecting mapは両方向とも有理数上で階数4。再現にはκ_Uの左核とκ_Vの右核をRREF自由変数順の標準基底で取り、各矢印bと行優先の行列単位E_ijについて左核行列 × (E_ij⊗β_b) × 右核行列を行優先で縦ベクトル化する。得られた12×12行列の先頭4列に対し、零始まりの行(0,1,2,5)（部分T）と(0,1,2,8)（部分T′）の小行列式はそれぞれ9/50と288/5。安定な非同型因子なのでExt¹は四次元であり、両方向とも階数保存の非分裂拡大を持たない。この計算は一点の判定であり、全域の消滅は§11.10で証明する。

### 11.10. 滑らかな七次判別曲線での2+2の全排除

`sep:two-two-excluded`。安定二次因子二つの行列式conicが交わる各点vvᵗについて、vを殺すcovector η_vを取る。階数8の因子の合同基底を(α,γ)とし、β(α,α)と各β(α,η_v)を可逆、かつ各α(v)を非零に選ぶ。βの判別式が直線を含まないため、各vの可逆性は非空開条件。標準形でdet Pの根λ=γ(v)/α(v)に対しX−λIが可逆になる。従ってmとdet Pは互いに素にできる。§11.9の例もα=(1,1), γ=(0,1)でこの状況に移る（β₁′−λβ₀′の行列式はλ=0,1/2,2/3,3/4の順に3628800, −4725, 8960/81, −14175/1024）。

この基底でker κ_{T′}→C², k↦ℓ(k)は同型。拡大の上三角成分を行多項式Q（次数≤3）で表すと、階数保存条件はR=Q−tQ₃Pに対しRP⁻¹がmを法として定数行となること。deg R≤2<deg mなのでRは定数行のP倍。従って拡大はcoboundaryである。逆向きは転置。これで両端検査を満たすsmooth septicの第一netは安定N4に限られる。

### 11.11. 安定N4の低階数条件

`sep:stable-four-low-rank`。rank≤1の矢印を第一矢印とすると、その核H₀の次元は≥3。残る二矢印のpencilはH₀上で全係数点において単射（失敗すると直線の像が一次元以下になり安定性に反する）。対応するβのpencilには可逆点があり、(I,X)と正規化してXを上三角化するとκ|_{H₀⊗C₀}が単射となる。従ってrankκ≥21で候補外。

κの核の階数d≤2のテンソルは、両側支持上で二つの写像の合成を零にする。両側の矢印像の次元の和は≤3dだが、安定性から各々≥d+1。従ってd=1は不可、d=2では双方が(2,3)部分netとなる。第二側の3×2行列の極大小行列式はdet βをイデアルに含み、Hilbert–Burchから判別七次曲線上の非共線な長さ三スキームを得る。これは曲線の核直線の像と支持直線P(D)の交わりである。さらに階数二テンソルによって第一側の矢印像の双対はker[(B⊗D)→L]と同定され、その三つのDへの射影が制限した第一netの双対矢印となる。余核双対は転置で扱う。この条件は核内の階数二テンソルの存在までは主張しない。

またdet N≡0なら一般階数は3である。一般階数2なら階数2以下の接条件が共通(2,2)圧縮を強制する。全点rank3も核・余核の直線束のChern characterがa+b=4、a²−b²=4を強制するため不可能。従ってrank2点は存在する。

### 11.12. 第二net側の(2,3)部分表現の例外locus

`sep:two-three-exceptional-locus`。滑らかな判別七次曲線を持つ基底付きβの空間は次元147。(2,3)部分netを添えるとGrassmannianの次元22に対し条件24本で、incidenceは既約次元145。§11.2の例で座標固有直線二本の和DをD+Cuに送るので滑らかな部分も空でない。二組の旗の交わりの次元を(i,j)とすると、安定性からi=2は同じ旗、i=1ならj≥2。独立条件は一矢印につき16−i(1+j)、旗の次元は22+(2−i)(5+i)+(3−j)(4+j)。異なる二組を持つ点の像は閉包を取っても次元≤143なので、例外locusは閉既約余次元2で一般点の旗はスキームとして一意。転置側の例外も合わせて除くと、一般βに対する任意の安定N4の縮約核と余核双対に階数二以下はない。閉残余の各成分のβへの像がこの一般域に入るとは限らない。

`sep:two-three-geometric-converse`。判別曲線の核直線写像で、長さ三の非共線なZがP(D)に写るなら、部分射B⊗D→F₀の核のD側を一次形式で射影することで、Zの係数直線の張るB全体が得られる。よってその核は次元≥3、安定性から像はちょうど三次元。従って(2,3)部分netとこの支持直線の条件は同値。該当するβは安定H=(2,3)と安定G=(5,4)の拡大で、傾きからHom(G,H)=0、Euler形式からExt¹(G,H)の次元は23。この拡大変形で末端剛性を判定する課題は未完。

### 11.13. 階数三の核テンソルからの復元と例外旗

`sep:rank-three-reconstruction`。βに(2,3)・(3,4)部分netがない域で、κrank20ならP(K)=P⁷は余次元4の階数≤3 locusと次元≥3で交わり、全て階数3である。両側支持H,Dに対し矢印像の和の次元は4と5。A*→W_D=ker(B⊗D→F₀)が同型になるため、成分射影を双対化して第一部分net U_Dを復元する。同じDに独立な核テンソルが二つあれば、射影直線上の4×4行列式が零となり矛盾するので、支持旗族も次元≥3である。元のNはU_Dを部分、(1,0)を商とする非分裂拡大。Ext¹は九次元。縮約階数r=rank κ_{U_D}は13≤r≤20で、r=13なら階数20条件は射影拡大空間で開となる。中間項を固定した部分超平面の変形は高々三次元しかなく、始点剛性に反する。

`sep:rank-three-generic-flag`。βに(3,5)旗を添えた既約incidenceは次元151。r=20かつ拡大の追加列C₀→coker κ_{U_D}を取る写像の階数9は非空開条件。`build/venv/bin/python scripts/verify_smooth_septic_non_as.py`（別環境ではrequirements.txtを入れたpython）で、固定整数行列の旗に対しF₁₀₁で制限行列・縮約・追加列の階数5,20,9を検証できる。これらはそれぞれ標数零の上界にも等しいので、同じ行列で標数零に持ち上がる。標本に滑らかさを要求せず、既約incidence上の別の非空開条件として交わらせる。r=20で追加列が零なら非分裂拡大はない。従って候補があれば、固定β内に次元≥3の例外旗族が必要である。例外旗のfiber次元と末端条件は未判定。

復元したU_Dについて、κ_Uの核はHom_{Kr}(H_D,β)（H_D=(D,L)）とも書ける。実際、テンソルを線型写像f:D→C₀と見れば、核条件はΣ_bβ_b f(w_b)=0が全てのw=(w_b)∈W_Dで成り立つこと。これは(B⊗D)→F₀がLを経由することと同値で、一意のg:L→F₀が得られ、(f,g)が表現の射となる。従ってr=21−dim Hom(H_D,β)。例外旗のr低下はこのHom空間の増大として検査できる。

### 11.14. 復元部分の縮約階数は18–20

`sep:rank-three-hom-bound`。H_D=(D,L)に対するKronecker拡大複体からHom(L,F₀)の像を除くとκ_{U_D,β}そのものが残るので、kerとcokerはそれぞれHom(H_D,β)とExt¹(H_D,β)。βに(2,3)・(3,4)部分netがないとき、H_Dは傾き5/3で安定。非零射の像はsource次元1なら商・部分の傾きに反し、次元2なら禁止された(2,3)、次元3の真の商なら禁止された(3,4)となる。よって全非零射が成分ごとに単射。target成分は7×5で定階数5なので、階数低下locusの余次元3からHom次元≤3。従って復元部分の縮約階数r=21−dim Homは18,19,20のいずれか。H_D(p)の核に非零dがあれば各射のsource成分はdをker β(p)の直線に送る。非零射がdを殺せないためHomは一次元、すなわちr=20。

`sep:rank-three-extension-at-drop`。このr=20の状況では追加列の拡大条件はφ_e=0。追加列をe♯:W_D→Bとすると、階数低下点pのw=p⊗dで評価してim β(e♯w)⊂im β(p)を得る。転置安定性によりβ(p)の左核でのpairingを殺す係数点はpのみなので、e♯w∈Cpが必要。coboundaryはw上でスカラー倍のpを加えるため、この条件は拡大類に対しwell-defined。階数18・19ではH_Dの矢印行列は平面上全点で単射となり、余核をrank2束として扱える。全排除・末端条件は未判定。

拡大条件の再現では、W_Dの射影三空間とSegre(P(B)×P(D))の交わりからp⊗dを取り、Hom(W_D,B)→⊕_p B/Cp, e↦(e(p⊗d) mod Cp)を作れる。これは縮約全体を作る前に使える必要条件である。対象の点でこの線型写像の階数が9なら、次元3のcoboundary以外の核はなく、その旗からの非分裂拡大は排除される。ただしそのような階数低下点の配置や階数9をここでは仮定している。
