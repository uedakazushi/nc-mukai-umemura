# 対称第一関係から幾何的 thread への認識

2026-12-05 / v0.14

主稿 `atr:constant-rank` と `geo:section` に、束条件と滑らかさから canonical completion の AS-regular 性を得る証明を収めた。このノートは仮定・写像・残る分類問題を整理し、本文の証明は複製しない。

## 1. 入力と有限認識

C 上で q:Sym²W→B は concise、dim(W,B)=(4,3)、V=ker q とする。二次生成性と、線型 syzygy 行列が P(W*) の全点でrank6であることを仮定する。後者は現行稿の有限判定、すなわち次数6 Pfaffian P6≠0かつnet内にrank≤2 quadricなしにより認識する。

この束条件だけから、Tor積ηは全射、交代net Nの全非零形式はrank6、rankℓ2=14、Faenzi列は完全、対応するKronecker表現はθ安定となる。核心は二次形式pencilのannihilator Pについてdim P²≥34という補題であり、循環自己共役表示とt⁴への退化を用いる。`scripts/verify_pencil_product.py` が固定minorと普遍恒等式を検査する。

さらにX=Gr(3,V,N)の滑らかさを課す。これは35 Grassmann chart上の等方9式とJacobianの9-minorによる有限条件である。定階数6だけから滑らかさは従わず、その反例は主稿 `cnb:node` にある。

## 2. 幾何的比較の要点

- `geo:hb`, `geo:family`：等方UのKoszul syzygyをLΨへ持ち上げ、H0(E_P³(1))=0からΨp=0を得る。W⊗Zの単射性は三つの二次式の共通因子を排除する。Hilbert–Burchにより全点がarithmetically CMなtwisted cubicとなる。Xの被約性とfiberwise exactnessから平坦族を構成し、非被約な基底上の逆構成も保つ。比較相手はCM Hilbert locusであり、非CM境界を含む別のcompactificationは扱わない。
- `geo:fundamental`：定階数6 netに共通四次元等方空間がないこととHilbert–Burch解消から、0→Λ²U→W⊗E_X→B⊗U→Q*→0を各点で証明する。
- `geo:mukai2`, `geo:exceptional`：E_Xの双対の大域生成性、P(E_X*)上のξ⁴=8、K_Y=−2ξとKawamata–Viehweg消滅からtype(2,6)のMukai束を認識する。BKMの一意性・例外性と追加BBW表から四項例外束列を得る。
- `geo:fullness`：逆順双対列(O,Q,U*,E_X*)はcanonicalなrank/c1を持つ。Noginの還元とLemma4.1の共通I_p^aの曖昧さを、先頭Oからa=0として解消する。Polishchuk Thm1.2の追加Ext¹消滅は既知の完全列の側だけで確認し、循環せず完全性を得る。
- `geo:relations`, `geo:canonical-AS`：W*→Hom(E_X,U)の単射性はdim V=7>dim Sym²ker(a)=6から得る。基本完全列にHom(E_X,−)を適用して第一関係を元のqと同定し、第二の積は自然なTor contractionそのものである。Z*→H0(E_X*)は幾何的helixの次数一生成から同型となる。従ってoverlap次元8、κrank20、AS-regular延長が従う。

`verify_geometric_thread_bbw.py` は追加BBW表・Chern character・Euler行列の有理数演算だけを確認する。幾何的完全性、fullness、写像の一致は主稿の証明による。これらを形式証明器で検証したものではない。直接認識公式の独立した先行性は未確認である。

## 3. 完全分類へ残る課題

この結果で、指定した古典的開集合上にはcanonicalな安定AS切断がある。射影的MU fiberの境界排除とproper性を合わせると、MUを含むZariski開集合では全θ半安定completionがこの切断に一致する（主稿 `cpp:classical-open-uniqueness`）。半安定性を仮定しない全AS completionへの拡張は未証明である。MUと非零Jordanianの固定第一関係では全AS fiberの一意性を別に証明済み。

s=t=0かつcanonical exact-rank locusでは、束境界D6の全点で末端Ext²≥3、D2の全点で≥1を証明した（`apo:pfaffian-non-as`, `apo:d2-non-as`）。従って **canonical AS⇒束条件** が必要となる（`apo:canonical-bundle-necessary`）。滑らかさ、s=t=0、任意のcompletionのcanonical性の必要性は未証明であり、この結果を全対称第一関係のAS必要十分条件とは呼ばない。

次は、束条件を持つが等方三様体が特異な場合の幾何的比較を調べる。境界の標本追加を優先せず、残る仮定の必要性と同じ第一関係の別completionを検査する。

一次資料の正確な箇所と書誌情報は [文献比較](literature.md) および [references.bib](../papers/references.bib) を参照する。

## 4. 二境界の関数体証明書

両境界の全域排除には、支配的正規形の関数体上でPetri核を構成し、厳密な有理点で基底変更方向との独立性を確認する。その上で、小行列式の消滅という閉条件を既約境界の全canonical exact-rank locusへ延長する。個別点の欠損を一般点の上界へ外挿してはいない。

| 境界 | 一般点のPetri rank | 軌道接空間 | 追加核方向 | 末端Ext²下界 |
| --- | ---: | ---: | ---: | ---: |
| D6：P6=0 | 47 | 97 | 3 | 3 |
| D2：rank≤2 quadricあり | 49 | 97 | 1 | 1 |

D2で使う六変数の支配族は

\[
Q_0=E_{01}+E_{10},\quad Q_1=I_4,\quad
Q_2=\begin{pmatrix}1&0&u&v\\0&-1&w&x\\u&w&y&0\\v&x&0&z\end{pmatrix}.
\]

支配性の完全な証明は `apo:d2-hyperbolic-normal-form` の前後にある。従来のdiag(1,1,0,0)、diag(1,−1,1,1)を持つ正規形から、固定複素合同と六変数の可逆線型変換で得る。β0の8成分だけで非gauge核方向を作れるため、全64×147行列の関数体消去は不要である。

`scripts/verify_symmetric_boundary.py --d2-generic` は Q(u,v,w,x,y,z) 上で κの左核、選んだ64×8行列の階数7、核ベクトルの零積を厳密に検査する。多変数gcdはpython-flint 0.9.0を使い、浮動小数点・有限体の欠損は用いない。特化(2,3,5,7,11,13)で、全基底・分母・s=t=0・ell2rank14・κrank20、P6²=1、gauge97・核追加98・Petri49を確認する。D6は同スクリプトのdefaultで再現する。

独立なD2一点の `--d2-example` も保持する。P6²=3600、末端rank(1,48,49)となる具体例であり、全境界証明と単点検算の役割を区別する。入力行列はコードが正本で、ここに複製しない。

## 5. 核Zを固定する変位では障害を見つけられない

canonical completionでK=ZとS=im ell2を固定すると、δκ Z=0はδβ ell2=0と同値である。前者のW*の各成分は後者のell2(e_a,−)への制限であり、rank ell2=14ならδβ=XβというFの基底変更だけを与える。分類に有効な非gauge Petri核方向は **Zの変位を許す** 必要がある。少数の射に支持を絞るときも、δκ Z=0ではなくδκ Z∈im κを課す。D6/D2の証明書はこの条件を使う。

## 6. 第二netからの逆向き認識と四次曲線の区別

βが7×7で全非零成分rank6なら、Manivel–Miró-Roig Proposition39により基底変更で交代化できる。その最大PfaffianはHilbert関数(1,3,6,3,1)のArtin Gorenstein環を与え、dual-socle quartic f_βを復元する。この構成は第一net Nを使わない。

一方、det Nが滑らかな四次曲線C_Nなら、Beauvilleの次数2の非有効線束L_Nを持つ。対称化はL_N²=ω_Cと同値である。第一判別四次曲線とf_βは別対象であり、Schreyer §6、Theorem6.1・Corollary6.3では一般netのScorza対応を介して結び付けられる。κ(N,β)rank20から **任意のNがcanonicalなScorza theta pairに対応すること** は未証明である。既存のcanonicalな構成の輪を、他のNの不存在の証明として使わない。

このため固定βで4×4の第一netを動かす反対向きの有限候補問題が有用となる。始点ブロックの階数(15,17)から固定βの第一net候補は有限個であると証明した（`rec:finite-first-relations`）。Schur(4,4)表現のEuler制限により第一netは自動的に半安定である（`rec:first-net-semistable`）。MUの第二netの全射影的fiberはSpec Cで、量子化直線への引戻しはA1と決定した。MU開近傍の全候補も既知二族で覆われる。次はその近傍外のrankκ≤20 locusから非canonicalな候補を排除する。非零Jordanianではβ(1,1,1)が可逆（det=107053056）なので、AS⇒constant rank6は全域では成立しない。

## 7. 滑らかな古典的第二netからの存在

`rev:constant-beta-existence` は全点rank6でX_βが滑らかな任意の第二netに対し、(E2,U,Q*,O)から元のβを第二積に持つAS completionを与える。Kuznetsov Thm4.1の完全例外列、Polishchuk §1(1.1)のhelix延長、KuznetsovのHom次元3とtautological評価のcontraction同定による。第一netの対称性、apolar syzygy束条件、Scorza対応の一般性を追加しない。これは既知の幾何的定理からの構成であり、存在そのものの新規性を主張しない。

Mukai束の例外性・大域生成性から相対Quotにétale局所切断を作り、一意性により相対GITへ降下する。逆向きproper伝播と合わせると、第二netのMU開近傍では全AS completionが一意である。第一関係を固定する前向きの一意性とは基底が異なるため、§3の未解決点を無条件に解消したとはしない。全smooth古典的第二netでの唯一性と第一netのcanonicalなScorza認識が次の問題である。

## 8. 未知の第一netからMukai束へ進むための具体的条件

滑らかな定階数6の交代βを固定し、N:R→A⊗B、dim R=dim A=4、rankκ=20とする。K_N=kerκ（次元8）からX_β上の束複体

\[
\mathcal F_N=[K_N\otimes\mathcal O_X\longrightarrow R\otimes\mathcal Q
                     \longrightarrow A\otimes\mathcal U^*]
\]

を次数−2,−1,0に置く。第一写像はR⊗VからR⊗Qへの射影、第二写像はκをU*へ射影したもので、等方性によりR⊗U上で消える。U∈X_βにおいてh_N(U)=dim(K_N∩(R⊗U))と置く。転置netについても同様に定めると、fiber cohomologyの次元は

\[
(h_N(U),\ h_N(U)+h_{N^{\mathsf T}}(U)-4,\ h_{N^{\mathsf T}}(U)).
\]

証明は点ごとの分裂V=U⊕Q、V*=U^⊥⊕U*からκ=[[a,b],[0,c]]と書く線型代数である。交代性よりcの転置は符号を除き転置netのUへの制限だから、rank a=12−h_N、rank c=12−h_{N^T}となる。ρ:ker c→coker aをbが誘導する写像とすると、rankκ=rank a+rank c+rankρよりrankρ=h_N+h_{N^T}−4。さらにK_N→ker cの像はkerρ、核はker aであり、上の三項が得られる。

従って全等方Uでh_N+h_{N^T}≥4である。両方が全点で2なら複体は中央で完全、両端cohomologyはrank2の束になる。**AS条件からこの点別の二つの値が2になるかは未証明**であり、rankκ=20のみから既に従ったとはしない。この条件を示し、得られたrank2束をMukai束として認識することが、全域一意性への幾何的な着手点となる。

幾何的completionでは実際に両端はE2,E2*であり、h_N=h_{N^T}=2となる。数値一致ではなく、完全列(O,Q,U*,E2*)の評価写像による連続左変異から

\[
0\to\mathcal E_2\to K_N\otimes\mathcal O_X\to R\otimes\mathcal Q
 \to A\otimes\mathcal U^*\to\mathcal E_2^*\to0
\]

を得る。具体的にA=Hom(U*,E2*)とし、次数一生成・quadratic–Koszul性からRHom(Q,L_{U*}E2*)=R[1]、RHom(O,L_Q L_{U*}E2*)=K_N[2]となる。連続変異の四項複体（次数−3,−2,−1,0）はSerre変異公式によりS_X(E2*)=E2*(−H)[3]=E2[3]である。従って上の完全性と端束の同定が従う。これはgeo:fundamentalの別の完全列と混同しない。

別の近道の障害も明確である。Γを頂点1,2,3の部分代数、M_N=P0|_Γとすると、次元ベクトルは(4,8,8)で、射影分解は

\[
0\to K_N\otimes P_3\to R\otimes P_2\to A\otimes P_1\to M_N\to0.
\]

自己Ext複体の項は(16,32,64)、始点gateで微分rank(15,17)なので(End,Ext¹,Ext²)の次元は(1,0,47)となる。M_Nは剛的でも例外対象ではない。Mukai束の一意性をこの制限加群へ直接適用できない理由であり、これは計算的推測ではなく始点複体の帰結である。
