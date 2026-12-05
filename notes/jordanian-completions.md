# Jordanian 第一関係の全 completion と同変表示の限界

2026-12-05 / v0.7

## 確定した分類と証明の所在

非零Jordanian第一関係R1の全AS completionは、同変性・Jordan型・既知族への特殊化を仮定せず、既知の一同型類だけである。主稿 `juc:uniqueness` に十分な証明を置いた。W=U1=ASとなり、末端二行列の階数(48,50)が必要十分。量子化直線に沿う候補空間はA1×PGL7、そのPGL7商はA1（`juc:line-trivialization`）。第一関係の表示とparameterを残した商である。

核心は、Ga lift NC から EC=1−exp(−2NC)、S0=exp(2H_B⊗NC)S1 を作る相対逆twistである。CのBorel作用を使わず、incidence・通常Schur・通常相対剛性を保存する。作用素も動かすArtin変形で冪零指数を固定すると証明が壊れるため、残余の冪零性だけを用いる。主稿 `juc:relative-untwist`, `juc:schur`, `juc:decorated-tangent` を参照し、ここでは証明を重複しない。

この方法は任意次元のsolvable pairにも適用でき、Schurかつ相対剛的な候補空間のPGL(C)同変scheme同型を与える（`juc:general-untwist`）。唯一の冪零liftの正則性も証明した。任意数値型のAS性の保存は含めない。

正則型では `jor:regular-normal-form`, `jor:regular-incidence` に明示標準形とrank20 idealの独立計算を置いた。再現は [verify_jordanian_untwist.py](../scripts/verify_jordanian_untwist.py) と [verify_regular_jordanian.py](../scripts/verify_regular_jordanian.py)。普遍証明を複数のAIが独立点検し、行列恒等式を有理数上で再実行した。人手・形式証明器・査読および新規性の最終確認は未了。

## 実際の安定化作用

既存のt=1の第一関係に対するtracefree stabilizerは一次元。標準単項式基底で A=V3,B=V2 の生成元は −log(1−E)/2 で、Jordan型はA=J4,B=J3となる。明示行列と関係の保存は `verify_ga_completions.py --repo-root .` でQ上に再現できる。一般W点のC,Fの型はあらかじめ指定せず、全分類定理の帰結として両方J7になる。

以下の表現論と反例は、Ga同変性・Schur性だけではこの結論を得られず、相対剛性の保存が必要である理由を整理するものである。

## 225 Jordan 型の必要条件

J_n を n 次元の単一冪零 Jordan block とする。標数零で

    J_a⊗J_b = J_(a+b−1) ⊕ J_(a+b−3) ⊕ … ⊕ J_(|a−b|+1),
    dim Hom_Ga(J_a,J_b) = min(a,b).

C,F の七次元 Jordan 型は各15種類、順序付き225組である。
Ga 同変自己準同型を定める線型写像の核は End_Kr(Tβ)^Ga なので、Schur 性の必要条件は

    dim End_Ga(C)+dim End_Ga(F)−dim Hom_Ga(J3⊗C,F) ≤ 1.

この条件を満たす組は **113組**。この113組が実際の Schur 表現になるとは主張しない。

### 自己準同型複体全体による強化

Ga 表現

    U=End(C)⊕End(F),       V=Hom(J3⊗C,F)

を取り、δ(X,Y)=Yβ−β(1⊗X) とする。
Schur 性なら kerδ は scalar pair (1_C,1_F) が張る J1。
この J1 は U の **直和因子**である。実際、(X,Y)↦tr(X)/7 は Ga 不変で、
scalar pair 上で恒等となる。従って U=J1⊕U0 と分裂し、δ は Ga-module の埋込み U0→V を与える。

Jordan block の長さが m 以上であるものの個数を b_m(M) と書くと、必要条件は

    b_m(U)−δ_(m,1) ≤ b_m(V)  (すべての m≥1).

これは ker N∩im N^(m−1) の次元に単射を適用すれば従う。
実際、この不等式は **抽象 Ga-module U0 が V へ埋め込めること**の必要十分条件である。
ただし、与えられた β から作った δ が単射となることや、その β の存在とは区別する。

全長さのこの条件を課しても **103組**が残る。
追加で除かれるのは、次の五組とその逆順の計10組：

| C の Jordan 型 | F の Jordan 型 |
|---|---|
| (7) | (4,3) |
| (7) | (4,2,1) |
| (6,1) | (3,3,1) |
| (6,1) | (3,2,2) |
| (5,2) | (2,2,2,1) |

単に dim ker N^m(U)−1≤dim ker N^m(V) を全 m に課すだけでは113組のままである。
以上は [verify_ga_completions.py](../scripts/verify_ga_completions.py) で再現できる必要条件である。相対逆twist定理により、この103組のうちR1のW点を持つのは(C,F)=(J7,J7)だけと分かった。これは型別のrank計算による排除ではない。一般のGa同変Kronecker表現のSchur実現性は、下記の例・有限探索と区別する。


## 全パラメータ表示

B=J3 の基底を N_B b0=0, N_B b1=b0, N_B b2=b1 と固定する。
C,F の任意の七次元 Jordan 型と作用 N_C,N_F に対し、

\[
D(X)=N_FX-XN_C\quad(X\in\operatorname{Hom}(C,F))
\]

と置く。Ga 同変な β:B⊗C→F の条件は

\[
D(\beta_0)=0,\quad D(\beta_1)=\beta_0,\quad
D(\beta_2)=\beta_1.
\]

従って全写像は一意に

\[
\beta=(D^2X,DX,X),\qquad X\in\ker D^3
\]

と表せる。これにより候補ごとの全写像空間は49×49整数行列 D の三乗の核だけで生成できる。
[verify_ga_schur.py](../scripts/verify_ga_schur.py) は有理数上の核を取り、各基底ベクトルの分母を払って整数入力にする。

## 103型を通る基本的な全射・単射条件

Schur な β は全射であり共通核を持たない。よって F は J3⊗C の商、C は J3*⊗F の部分加群である。
有限次元冪零 Jordan module は自己双対なので、Jordan block の長さ m 以上の個数を b_m とすれば

\[
b_m(F)\le b_m(J_3\otimes C),\qquad
b_m(C)\le b_m(J_3\otimes F)
\]

が必要。この整数不等式を全 m について追加しても、既存の103組はすべて残る。

## 非regularな Schur 表現の具体例

C=J4⊕J3, F=J3⊕J3⊕J1 とする。J の超対角を1、添字を0始まりとし、X の非零成分を

\[
X_{1,4}=X_{2,5}=X_{5,2}=X_{6,4}=1,\qquad
X_{3,0}=-3,\quad X_{6,1}=-1
\]

と定める。D³X=0 が成分計算で成り立つ。β=(D²X,DX,X) に対し、
β:B⊗C→F は全射、C→F³ は単射であり、自己準同型を定める

\[
\Delta:\operatorname{End}(C)\oplus\operatorname{End}(F)
\longrightarrow\operatorname{Hom}(B\otimes C,F),
\quad (U,V)\longmapsto V\beta-\beta(1\otimes U)
\]

の98列の行列は有理数上でrank97である。したがって End_Kr(β)=C。
ここで全射・共通核・自己準同型の階数はすべて有理数上の厳密消去で検査する。

非零 Jordanian 第一関係R1の B 上の生成元を J3 に共役し、対応する第一 net N_b を用いると、

\[
\operatorname{rank}\Bigl(\sum_bN_b\otimes\beta_b\Bigr)=26
\]

が有理数上で成立する。従ってこの例は必要なrank20を満たさず、I8の点ではない。
この例が証明するのは **Ga 同変性と Schur 性から C=F=J7 は従わない**こと、およびincidence条件を省略できないことである。
新しい AS completion や非AS incidence点を構成したものではない。

## 103型の有限な探索の範囲

全103組について整数基底の三つの指定specializationを調べると、**47組でSchur実現の証明となるrank97の小行列式が存在**する。
49×49のD³の核は先にQ上で構成しているため、有限体上の候補を標数零へ持ち上げる問題はない。
mod1009でrank97であれば標数零のrankは少なくとも97であり、スカラー対が核にあるため高々97。従ってrankは正確に97。

残る56組ではこの三つのspecializationからwitnessが得られなかっただけであり、非Schur性・不存在は証明していない。
47組についてもI8・W・ASの実現は主張しない。これは全103型の実現性分類ではない。

再現：

```sh
python3 scripts/verify_ga_schur.py
python3 scripts/verify_ga_schur.py --scan
```

第一コマンドは疎な例の全ての主張をQ上で検査する。第二コマンドは47組のpositive witnessと56組の未判定を分けて出力する。
大量の中間行列・探索ログは不要であり、コードの整数入力とseedから再生成できる。

## Jordanian軌道閉包の境界で使える自己同型と判別式

`loc:jordanian-boundary-nilpotent`。既知の正則Ga導分の射影直線を軌道とともに閉包し、固有射影で極限導分を得る。両端SchurからBへのLie写像は単射なので、極限もB上で非零冪零（J₃またはJ₂+J₁）。後者の不変多項式は二変数で、非零判別式の直線は全て同一点を通る。従ってJordanian境界の両端Schur点をトーラスだけで調べる必要はない。

`loc:jordanian-boundary-discriminants`。元の判別式をL^e∏(Q+c_j L²)と見て、[L]、[Q:S]（S∝L²）、各因子を射影グラフに記録する。極限でS=0なら因子が合一、Q+c_j S=0ならその因子だけ別の二次極限を持ち、他はL²。元の型が残ると判別式stabilizerは高々一次元でAS境界に反する。第一側の非零判別式は同一点を通る直線積、Q²、L²Q。第二側は同一点を通る直線積、LQ³、L⁵Q。Qは滑らか、同時にLが出ると接線。後者の滑らかな二次因子型の連結stabilizerはBorel、Q²の場合はBorelまたはPGL₂。

`loc:jordanian-boundary-dual-discriminants`。共通矢印基底では第一側の二次行列A₀と第二側Q+z²の変位を除いた形式が互いに逆で、A₀⁻¹l₀=2l′₀。正確には第二側の三因子はA₀⁻¹+d(l′₀)²（d=1,16,121）。第一側c=0,12との逆行列恒等式を `verify_regular_jordanian.py` で検算。両判別式が非零で少なくとも一つの滑らかな二次因子があれば、組は (Q²,L′(Q∨)³)、(L²Q,(L′)⁷)、((L′)⁴,L⁵Q) のいずれか。後二組では反対側の直線は基準二次形式の逆で移した接線。行列式零のケース、同一点を通る直線型、およびBorel/PGL₂同変条件からの全AS判定は未完。

### 滑らかな二重 conic の場合の境界の認識

`loc:jordanian-boundary-smooth-double`。第一detが滑らかな平方なら印付き(q₁,L²)の移動データの極限は[Q:0]でQ非退化。第二detがLQ³でも逆行列恒等式により、第一detが非零かどうかを問わず同じ印付き極限になる。滑らかなconicと接線を付値環上で標準形にし、残る相対係数を有限拡大でs²とする。既知の量子化族u_sに正則な座標置換x₂→x₂+s x₁を施せば、印付きデータがその標準形と一致する。印付きデータのstabilizerはGaと二次の成分群を持ち、符号s↔−sで非自明成分を吸収し、Ga部分はu₁のstabilizerの持上げで吸収する。従って残る基底変更は第一・第二の端のみ。第一netの半安定商の分離性とMU第一netの安定性から極限の第一関係はR₀、MU固定fiberの大域一意性によりAS対象はMU。MU第二detは恒等的に零なのでLQ³型は排除される。第一L²Q、第二L⁵Q、同一点を通る直線型や残る判別式零は未判定。

### 接線平方が支配する場合

`loc:jordanian-boundary-tangent-dominant`。第一L²Qまたは第二L⁵Qでは、残る滑らかな因子を基準に印付きデータを正則基底変更で戻すと、接線平方の相対係数ρは極を持つ。s²=ρとしてconicを保つトーラス、符号、既知のGaで一般点の矢印作用を揃える。双対側では一矢印だけが支配し、その矢印は可逆（双対側の各因子で接線平方の係数は非零）。従って相手側のnetが半安定なら、同一の(1,1)因子の直和とS同値でSchurに反する。ゆえに第二L⁵Qは排除、第一L²Qなら第二netは不安定でdet≡0。第二detはLQ³も排除済みなので、零か同一点を通る直線積に限る。

残る第一L²Qでは、u=s⁻¹でxA+uyB+u²zCの形に移す。Aの階数は3、最初の行列式項はu²x²Qの非零倍。Aをdiag(I₃,0)としたときBの右下成分は零。最後の行・列をu⁻¹倍して、極限[[xI₃,ya],[yb,zd]]（ba,d≠0）を得る。ker bとaの張る直線に分けると安定二次因子と同型な一次因子二つの直和で、これが第一netのS同値類。非分裂な第一netと不安定第二netの三型（`ptd:three-types`）の交わりの判定が残る。

### L²Q型の第一netのBorel標準形

`loc:jordanian-tangent-first-normal-form`。第一netはSchurなので、同型な一次因子Sを部分と商の両端に持てない。転置を許せば安定二次因子Tを部分とし、商PはS²かSの非分裂自己拡大。Borel作用でExt¹(S,S)・Ext¹(S,T)の不変直線は各一つ。P=S²ならExt¹(S,T)への二列が基底でなければSchur性に反し、一型になる。非分裂P=(I₂,J₂,0)ならsocleへの制限が非零の不変直線に入り、余る重み−1の成分はPの単冪自己同型で消す。重み−2の上三角成分を標準化すると、第三矢印だけにE=[[0,λ],[1,0]]が残る。λは固定矢印基底の同型不変量。いずれもBorel不変なSchur第一netだがAS completionは主張しない。

`loc:jordanian-tangent-block-test`。第二netの部分や商γ=(X,Y,Z)に対し、縮約は対角[[X,Y],[Y,Z]]、I₂⊗X+J⊗Yと、上三角E⊗Zから計算できる。三不安定型のrank7/13、10/10、13/7をこの式とconnecting mapで検査する。Gaのtraceless liftについて、分裂商の(A,R)型は(J₄,J₃+J₁)。非分裂商ではAはλ=−1でJ₃+J₁、他はJ₄。Rはλ=−1/2でJ₂+J₂、他はJ₃+J₁。明示liftの恒等式は `verify_regular_jordanian.py` でλを変数のまま検算できる。

### 最小不安定化部分 (3,2) の排除

`loc:jordanian-tangent-no-three`。向きをTが部分となるように揃えると、第二netの最小destabilizerと最大destabilizerは一意性からBorel固定。安定(2,3)の極大小行列式に共通因子がなければ、長さ三非共線のHilbert–Burch点スキームがBorelの唯一固定点に支持される。極大idealの平方または固定接線に接するz=a y², y³=0（a≠0）。共通因子があれば、安定性と共通核・共通像のpencilにより共通固定直線z=0を持つ一型だけである。

これらの行列を転置した(3,2)と、第一netの二標準形の縮約は全パラメータでrank≤6。末端gateが要求するrank7と矛盾するため最小のc₋=3を除外する。最大側c₊=5の商(2,3)では、分裂商の場合は極大ideal平方型を除外。非分裂商の場合は直線型でλ≠0、曲線型でa+λ≠0が必要。上界は函数体での行簡約、下界は小行列式とその零になる座標の分岐を `verify_regular_jordanian.py` で確認する。λ、aの有限標本のみから一般化していない。

### 安定 Borel 固定 (3,4) と c₋=c₊=4 の二組

`loc:jordanian-tangent-four-three-forms`。安定(3,4)の一般階数は3。階数2なら右核ベクトルの次数≤2で、定数・一次の場合は圧縮、二次の場合は独立な二行の外積との次数比較から全行がその二行の定数結合になり排除される。極大小行列式の最大公約因子の次数2では、左の一次syzygyから交代3×3と対称二次形式qの最終行を得る。qの固定直線はz²と4xz−y²。次数1ではprimitiveな左二次syzygyが張るBorel不変部分空間を分類し、安定性と列空間の不変性でA₁,A₂を得る。次数0では固定点上の長さ六でconicに含まれないスキーム。アフィン重み(1,2)で基底1,u,v,u²,uv,v²とし、u³=a uv、u²v=d v²とするとGa条件は(a−6)d+2a=0。これに対応するHilbert–Burch行列がH_aである。

`loc:jordanian-tangent-four-four-pairs`。c₋=c₊=4では安定な(4,3)部分Uと(3,4)商VについてHom(V,U)=0、両縮約階数10が必要。函数体で計算したHomの下界と縮約階数により(U,V)=(D_{4xz−y²}ᵗ,A₁),(D_{4xz−y²}ᵗ,H_a)に限る。V=D_{4xz−y²}は例外λ=−1/3でも階数11なので除外。明示行列と全パラメータの必要条件は `verify_regular_jordanian.py` で検証できる。この二組は次の末端検査で排除される。c₊=5の型は未判定。

### c₋=c₊=4 の末端排除

`loc:jordanian-tangent-four-four-excluded`。両対角縮約階数10の開集合で連結写像は束写像。分裂商の第一netでは一般階数1なので全候補で1以下となり、固定因子の射影拡大類が正次元動く。非分裂商でV=H_aの場合、候補では連結写像が階数2でなければならず、階数2の開集合では第一netを固定しても商H_aと拡大類を同時に動かせる。いずれも固定第一関係で末端軌道が開であることに反する。非分裂商でV=A₁の場合は定数小行列式を持つ基底で連結写像の階数が常に2で、唯一の射影拡大類は右上block xE₁₁で代表される。この代表の末端微分の一般階数は26で、縮約階数20のどの特殊値でも26以下となる。必要階数50に反する。残る指標は(4,5),(5,5)。

### 最大商の Petri 階数と (5,5) の排除

`loc:jordanian-tangent-maximal-quotient-petri`。最大部分U=(5,4)と商V=(2,3)では、末端の商側部分変形は次元8−dim End(U)。Petri像を商の余核へ射影した階数はV自身のPetri階数以下で、射影の核は高々3。肥点型VのPetri階数は高々2、残る二形では高々3なので、肥点型と安定Uを排除する。従って(4,5)だけが残り、dim End(U)=2。Schur性によりEnd(U)からExt¹(V,U)への押し出し写像は同型なので、実際の拡大類の連結写像が零であれば全拡大類で零となる。系 `loc:jordanian-tangent-excluded`。最大商Vの二形と最小部分U₋の五形について、Homの10組の函数体上の次元はすべて正。特殊値でも消えない。従ってT→V→U₋→Tが非零の平方零自己準同型となり、Schur性に反する。第一判別式L²QのJordanian AS境界は全排除。

### 三本以上の異なる直線と双対側の重複度

`loc:jordanian-boundary-many-lines`。両判別式が非零直線積で、一方が三本以上の異なる直線を持つ場合、印付き平方の付値が正・零・負である三場合に分ける。付値が非零なら反対側の二次因子は全て同じ直線の平方。多数側の階数二の極限を持つ因子をD⊕sで表し、接線の係数を(u,v)とすると、q=uᵀD⁻¹u=−v²/s。反対側の逆形式のランク一変位では、最も負の付値を持つ成分の係数1−hⱼqが消え得るのは一因子だけ。その因子も非対角成分が負の付値を持つため極限は共通交点の双対線Mで割れる。従って反対側は第一でM⁴またはM³M′、第二でM⁷またはM⁶M′。両側とも二本以下の場合、片側の判別式が零の場合、および両端条件による直線型そのものの排除は未判定。

### 階数三の共通交点の矢印

`loc:jordanian-boundary-line-rank-three`。第一側に少なくとも三本の異なる直線があり中心矢印Xが階数三なら、可逆矢印をIにしてXはJ₄となる。二つの独立な平行移動があれば、一方の持上げPはXと可換で別の矢印Dとの交換子がX。PのX一次係数は非零でなければならないため、他方の持上げもXと可換となりX²=0が強制され矛盾する。従って単位成分はトーラスと一次元冪単群。四つの重み空間は一次元で、Dの固有値dᵢは(p₁−i+1)dᵢ一定を満たす。四根は固定方向を無限遠とする等差数列である。

`loc:jordanian-boundary-line-rank-three-dual`。第二がM⁶M′でM′≠Mなら、M′に双対な点のpencil方向は逆形式の例外因子の非対角方向D⁻¹u。ここを無限遠とした四根は二組の±rとなり、平方の比が1+48/d、d=1,16,121。等差条件の9または1/9と両立しない。従って第二が非零直線積ならM⁷である。この七重直線の場合は次の Schur 条件で排除する。

### トーラスの重みと七重直線の排除

`loc:torus-invertible-distinguished-arrow`。矢印空間のトーラス重みが(m,n,n)でm≠nなら、重みmの可逆矢印で両頂点を同一視したとき、他の二矢印はともに重みを同じ向きに移す。最低重みから最高重みへの非零写像を他で零とすれば、全矢印と可換する非スカラー自己準同型を得る。

`loc:jordanian-boundary-line-rank-three-singular`。第一判別式に相異なる直線が三本以上ある場合、共通交点の双対線は第二矢印空間でトーラスの重複重みの平面である。従って第二判別式がその七乗なら、末端Schur性によりトーラスは存在せず、安定化群の単位成分は二次元冪単群に限られる。第一の共通交点の矢印が階数三ならトーラスが必要なので、第二判別式は恒等的に零。次はこの零型の末端条件と、中心矢印階数二以下の冪単群の場合を調べる。

### 階数三の直線型における第二 pencil の必要条件

`loc:jordanian-boundary-line-rank-three-pencil`。第一を(J₄,diag(0,1,2,3),I₄)に直すと、第二の縮約はZ+iYを対角、Xを直下に持つ。四つの対角階数の和は20以下なので、定階数六は排除。第二が安定ならpencilの左右の最小指数に零がなく、一般階数は5または6。6なら正則部分のサイズは4で、根は0,1,2,3に一つずつ、左右の最小指数は一ずつ、隣接する核から次の余核へのXは零。トーラスの重みとGaのPX−XQ=Yから、左・右特異blockの重みをp,qとしたとき、正則blockの重みはp+1またはq−1。安定性とSchur性で1≤q−p≤3。一般階数6の重み配置は次の検算で全排除する。

### 安定な一般階数六の第二 pencil の排除

`loc:jordanian-boundary-line-pencil-rank-six-excluded`。左右特異blockの重み差d=1,2,3に対し四正則blockの重みは1またはd−1に正規化される（左特異blockは重み0）。全33配置で、隣接連結写像が零となる次数−1のXと、pencilを保つ次数一の(P,Q)の線形基底を求め、PX−XQ=Yを検査する。28配置は積係数を独立に扱った線形系ですでに矛盾。残る5配置も実際の積係数で有理数上のGröbner基底が{1}。同じ検算はverify_regular_jordanian.pyで再現できる。従って安定第二netのpencilは一般階数五だけで、この場合の正則部分は高々一次。一般階数五と不安定第二netは未判定。
