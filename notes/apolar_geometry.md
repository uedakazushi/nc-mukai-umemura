# 対称第一関係から幾何的 thread への認識

2026-12-05 / v0.16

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

一般の第二net β_b:C7→F7に対して、共通交代化の空間L_β={g:F→C* | gβ_b+(gβ_b)^t=0 for all b}は84×49の線型行列の核である。βがθ安定なら、非零gは必ず可逆で、dim L_βは0または1となる。実際、singular gでは(ker g^t⊂C, ker g⊂F)が正で等しい次元の部分表現となり安定性に反する。可逆g,hがあれば(g^−1h,(g^t)^−1h^t)がβの自己準同型となり、Schur性から比例する。従ってstable βの交代化は有限線型代数で判定できる。ただしAS⇒第二net安定は一般には未証明であり、交代化可能でも成分のrank-dropは別に調べる。可逆成分を持つβは奇数次交代行列と両立しないので、この空間に可逆gを持たない。

一方、det Nが滑らかな四次曲線C_Nなら、Beauvilleの次数2の非有効線束L_Nを持つ。対称化はL_N²=ω_Cと同値である。第一判別四次曲線とf_βは別対象であり、Schreyer §6、Theorem6.1・Corollary6.3では一般netのScorza対応を介して結び付けられる。κ(N,β)rank20から **任意のNがcanonicalなScorza theta pairに対応すること** は未証明である。既存のcanonicalな構成の輪を、他のNの不存在の証明として使わない。

このため固定βで4×4の第一netを動かす反対向きの有限候補問題が有用となる。始点ブロックの階数(15,17)から固定βの第一net候補は有限個であると証明した（`rec:finite-first-relations`）。Schur(4,4)表現のEuler制限により第一netは自動的に半安定である（`rec:first-net-semistable`）。MUの第二netの全射影的fiberはSpec Cで、量子化直線への引戻しはA1と決定した。MU開近傍の全候補も既知二族で覆われる。smooth定階数6側の始点gateは§9により全域で幾何的第一関係に一致する。一般βの近傍外と特異境界は未分類である。非零Jordanianではβ(1,1,1)が可逆（det=107053056）なので、AS⇒constant rank6は全域では成立しない。

## 7. 滑らかな古典的第二netからの存在

`rev:constant-beta-existence` は全点rank6でX_βが滑らかな任意の第二netに対し、(E2,U,Q*,O)から元のβを第二積に持つAS completionを与える。Kuznetsov Thm4.1の完全例外列、Polishchuk §1(1.1)のhelix延長、KuznetsovのHom次元3とtautological評価のcontraction同定による。第一netの対称性、apolar syzygy束条件、Scorza対応の一般性を追加しない。これは既知の幾何的定理からの構成であり、存在そのものの新規性を主張しない。

Mukai束の例外性・大域生成性から相対Quotにétale局所切断を作り、一意性により相対GITへ降下する。逆向きproper伝播と合わせると、第二netのMU開近傍では全AS completionが一意である。第一関係を固定する前向きの一意性とは基底が異なるため、§3の未解決点を無条件に解消したとはしない。全smooth古典的第二netでの唯一性は§9のK3剛性認識で解決した。一般第一関係のScorza theta pairへの全域表示や、同じ第一関係の別の第二netの排除とは区別する。

## 8. 点別完全性と幾何的第一関係の同値

滑らかな定階数6の交代βを固定し、N:R→A⊗B、dim R=dim A=4、rankκ=20とする。K_N=kerκ（次元8）からX_β上の束複体

\[
\mathcal F_N=[K_N\otimes\mathcal O_X\longrightarrow R\otimes\mathcal Q
                     \longrightarrow A\otimes\mathcal U^*]
\]

を次数−2,−1,0に置き、h_N(U)=dim(K_N∩(R⊗U))とする。主稿 `rev:fiber-complex-cohomology` のblock計算により、fiber cohomologyは

\[
(h_N(U),\ h_N(U)+h_{N^{\mathsf T}}(U)-4,\ h_{N^{\mathsf T}}(U))
\]

という次元を持つ。`rev:fiberwise-mukai-recognition` と `rev:fiber-middle-gate` は次の三条件の同値を証明する。

1. Nは幾何的thread (E2,U,Q*,O)の第一関係である。
2. 全点でh_N=h_Nt=2である。
3. 全点でF_Nの中央fiber cohomologyが零である。

点別完全性から端束E,Gを作り、H0(im(KO→RQ))=KによりH0(E)=H1(E)=0を得る。Qの安定性と像のrank6からdet E=−Hを強制し、Serre双対でacyclic性を得る。転置側も同様で、G*の双対は大域生成、h0=8、高次cohomology零となる。BKM Definition5.1の全条件を確認してTheorem5.3を適用し、E≅G*≅E2と認識する。最後にRHom(U*,−), RHom(Q,−)で元の評価写像のkernel Nまで回収する。詳細な証明は主稿に統合しており、数値一致だけで束や写像を同定していない。

条件3から条件2へは、二つの上半連続函数の和が4なので各々一定となること、Q/U*の安定性、端束のChern characterから(0,4),(1,3),(3,1),(4,0)を除く。幾何的completionから逆向きの条件を得る完全列は連続左変異によるもので、`geo:fundamental`とは別の完全列である。

`rev:geometric-open-gate` はこの認識を有限な開条件へ移す。普遍X上のblockdiag(d−2,d−1)の16-minorが全て消える閉locusを候補空間へproper射影し、その像の補集合を取ればよい。非被約moduliのscheme同型を主張せず、幾何学的点の認識として用いる。

**AS⇒中央fiber完全性は§9で証明した。** 一般点での完全性だけでは足りず、K3剛性を用いて全X上のrank-dropを排除する。

剛性認識に用いる制限加群を記す。Γを頂点1,2,3の部分代数、M_N=P0|_Γとすると、次元ベクトルは(4,8,8)で、射影分解は

\[
0\to K_N\otimes P_3\to R\otimes P_2\to A\otimes P_1\to M_N\to0.
\]

自己Ext複体の項は(16,32,64)、始点gateで微分rank(15,17)なので(End,Ext¹,Ext²)の次元は(1,0,47)となる。M_Nは剛的でも例外対象ではない。Mukai束の一意性をこの制限加群へ直接適用できない理由であり、これは計算的推測ではなく始点複体の帰結である。


## 9. K3切断による全域認識と有限AS判定

主稿 `rev:k3-rigid-cohomology`–`rev:constant-beta-family-isomorphism` に完全な証明を収めた。仮定はβの全非零成分rank6、X_βの滑らかさ、Nの包含とrankκ=20である。第一netの対称性やdet Nの条件は追加しない。

Γの右射影e1Γ,e2Γ,e3Γは、強例外列(O,Q,U*)が生成する部分圏のU*,Q,Oに対応する。従って§8のM_Nの射影解消はF_Nへ送られ、

\[
\operatorname{Ext}^2_{\Lambda_N}(I_0,P_0)
\cong\operatorname{Ext}^1_\Gamma(M_N,M_N)
\cong\operatorname{Ext}^1_X(F_N,F_N).
\]

この一つの空間の消滅から幾何的第一関係を認識できる。例外性をM_Nに誤って課さず、その剛性を使う。

- 反標準切断Sへの制限三角と三次元Serre双対により、F_Nの剛性は任意のsmooth K3切断へ制限される。surface hyperExtのE2^{1,0}は永久項なので、各cohomology sheafも剛的である。
- 非常に一般のSはPic(S)=ZH。剛な層のtorsion部分も剛的であり、K3上のχ(T,T)=−c1(T)²≤0とχ=2End>0が矛盾する。従ってcohomologyはtorsionfree、既知の剛層の局所自由性により束となる。
- 両端E,Gのrankをa,bとするとa+b≥4。EとG*のH0,H1は零で、Q_Sの安定性から正の端はc1=−H、rank≤4。rank4では像束I≅Q_Sなのにh0(I)=8,h0(Q_S)=7となる。従って1≤a,b≤3である。
- E,G*はPicard数1とH0=0から安定、剛的なのでspherical。v(E)=(a,−H,12/a)、v(G)=(b,H,12/b)、v(F_N|S)=(4,0,12)。中央Tのvectorは(a+b−4,0,12/a+12/b−12)で、rank零・局所自由性とrigidityを合わせると(a,b)=(2,2),T=0だけが残る。
- 不良点の閉集合Dはample Sと交わらないため有限。任意のx∈Dを通る別のsmooth K3切断S'を選ぶ。中央cohomologyと端のtorsionは有限支持で剛的となるので零。端は剛torsionfreeなので局所自由となり、xでもfiber完全性を得る。S'にPicard数1は要求しない。

これで **AS ⇔ 始点Ext²(I0,P0)=0 ⇔ F_N剛性 ⇔ 全点中央完全性 ⇔ 幾何的第一関係** となる。行列の判定はrankε1+rankε2=32で、成立時に(15,17)となる。半安定候補は主稿 `rev:smooth-first-stable` により安定なので、単一条件rankε2=17だけでよい。

さらにTをsmooth定階数6交代βの空間とすると、始点候補商Q_in×T→Tは非分岐で、Mukai束のétale局所族から切断を持つ。一意性で切断が貼り合い、非分岐射の切断は開埋込み、全幾何学的点を覆うのでQ_in×T≅Tとなる。非被約基底へのbase changeも含む。全射影rank≤20空間の非AS成分やrank<20の点まで排除したとは言わない。

既知入力はBKM Bundles Propositions3.9–3.10、Lemmas3.7,3.11,5.2、およびIshii–Uehara §3 (3.1)。主稿の証明を複数AIで独立点検し、一次本文を確認した。形式証明器、人手の全体監査、独立した先行性の最終確認は未了。

## 10. 四次元第一netの核の制限とconormalだけを使う方法の障害

以下は完全分類の境界研究に使う補助結果であり、§9の証明には不要である。

### 固定二平面に支持される核は高々二次元

βが定階数6、Nが安定な(4,4) netなら、任意の二平面L⊂Vについて

\[
\dim\bigl(\ker\kappa_N\cap(R\otimes L)\bigr)\le2.
\]

X_βの滑らかさ、rankκ=20、Nの対称性は不要である。

**証明。** βの核写像φ:P(B)→P(V)は閉埋込みでφ*O(1)=O(3)である（BKM Models Appendix B.1, Lemma B.1）。像に直線や非退化conicがあれば、その逆像のO(3)の次数が1または2となり不可能である。また二つの独立なβ_bが同じ核直線を持つと、六次元商に降りるpencilのPfaffian三次式が零点を持つので定階数に反する。従ってT_u:B→V*, b↦β_buは全u≠0でrank≥2、各P(L)の一般点ではrank3である。後者はrank2が全点で続くなら核写像b:P(L)→P(B)がφ∘b=直線包含を与え、1=3deg b*O(1)となることからも分かる。

Nの安定性から非零rについてB*→A,b*↦N_brはrank≥2であり、上のT_uもrank≥2なので、κ_Nの核にrank1 tensorはない。三次元P⊂kerκ_N∩(R⊗L)を仮定し、T_{u0}が単射となる基底(u0,u1)を選ぶ。任意の射影pencil P→Rは単射なので、P1上で

\[
0\longrightarrow P\otimes O(-1)\longrightarrow R\otimes O
\longrightarrow O(3)\longrightarrow0
\]

を得る。大域切断のR≅H0(O(3))と標準syzygyから、Lの基底を変えずにPの基底をr_j⊗u0+r_{j+1}⊗u1（j=0,1,2）とできる。各α∈A*に対しv_j=Σ_b α(N_b r_j)b∈Bと置くとT_{u0}v_j+T_{u1}v_{j+1}=0。T_{u0}は単射なので、この四項列はv3∈Bで一意に決まり、その空間は次元≤3。一方A*からこの列への写像は、Nの全像がAを張るため単射であり、dim A*=4に反する。□

### 4×3の定階数二の空間と残るrank3 tensor

P⊂Hom(U*,R)、dim U=3,dim R=4の全非零元がrank2ならdim P≤3である。dim P=3なら、共通核直線を持つ型、または固定R'3に値を取り三次交代行列に同値な型だけである。

**証明。** P(P)上の3O(−1)→4Oの核をO(−a)、余核を大域生成rank2束Fとする。a≥1で、

\[
c(F)=\frac{1-az}{(1-z)^3}
=1+(3-a)z+(6-3a)z^2+(10-6a)z^3+\cdots.
\]

dim P≥4ならP3上のc3(F)=0から10−6a=0となり不可能。dim P=3では大域生成性によりc2(F)≥0、従ってa≤2。a=1なら核が定数なので共通核線を持つ。a=2ならc1(F)=z,c2(F)=0。一般切断は消えず、0→O→F→O(1)→0が分裂する。F→Oへの定数商から行列の像はR'3に入り、主稿 `rev:three-matrix-spaces` が交代標準形を与える。□

smooth X_βの点UでH_U=kerκ_N∩(R⊗U)、Ht_U=kerκ_Nt∩(A*⊗U)とする。dim H_U≥3かつHt_U≠0ならH_Uはrank3 tensorを含む。さもなくば上の二型に入り、共通核型は固定L2上界に反する。交代型では非零w∈Ht_Uに対し全skew3行列vについて(w^tN_b|R')vが対称となる。Λ²C³上のLie作用の忠実性からw^tN_b|R'=0、従ってN_b(R'3)⊂ker w^t（次元≤2）となり安定性に反する。dim H_U≥4ならHt_Uの仮定なしでrank3 tensorが必要である。この結果だけではrank3の場合を排除しない。

### conormalの形式的条件だけでは次元和を抑えられない

安定Hankel4 net N_j=(n_{j,r+s})と、H=Htを次の三次元空間とする：

\[
D(a,b,c)=\begin{pmatrix}a&0&0\b&a&0\c&b&0\0&c&0\end{pmatrix}.
\]

Hankel係数を

\[
(n_{0,k})=(1,0,2,-1,1,3,0),\quad
(n_{1,k})=(0,1,-1,2,0,1,2),\quad
(n_{2,k})=(2,-1,0,1,3,-2,1)
\]

とする。det(xN0+yN1+zN2)は滑らかな平面四次式であり、その既約性が等次元圧縮を排除するのでNは安定。Dの二次minor a²,c²,b²−acから非零元は全てrank2だが、任意v,w∈Hについてw^tN_jvは対称である。従って安定性・rank1の不存在・conormal式だけではdim H+dim Ht≤4は従わない。

これは実際のβを持つκ核の反例ではない。実際にH⊂kerκ_Nなら、p_j=β_j u0,q_j=β_j u1はΣ_j(n_{j,k}p_j+n_{j,k+1}q_j)=0（k=0,…,5）を満たす。この六本の係数行列のdetは−109で、全p_j,q_j=0となりrank6に反する。[厳密検算](../scripts/verify_four_factor_conormal_barrier.py)は三つのJacobian chartのideal=(1)、対称式、rank2のminor、det−109をQ上で確認する。一般の固定L2上界は上の証明による。


## 11. 特異な定階数六境界の具体的な入口

主稿 `cnb:singular-conormal-rank` は、任意の等方点UでJacobian双対の核C_U⊂B⊗Λ²Uの非零元が必ずrank3であることを示す。rank1は一つのβの二次元核を、rank2は二つの独立なβの共通核線を強制し、いずれも定階数6に反する。全非零元が可逆な3×3行列空間は次元≤1なので、特異点ではJacobian rank8、embedding dimension4となる。BKM Models PropositionB.6のpure3 lciと合わせ、局所hypersurface表示を得る。

全特異点がnodeになるとは限らない。`cnb:degenerate-hessian` は既存の4×3行列Aを保って下段交代blockを変え、全パラメータでβrank6であるにもかかわらず、指定点のJacobian rank8・Hessian rank3となる例を与える。四つのA-maximal minorsで例外パラメータを六点へ限定し、それ以外と六点の双方でrank6を証明する。[再現コード](../scripts/verify_singular_beta_hessian.py)の有限点計算だけから全域を推定していない。高次の局所解析型、孤立性、全特異locusは未判定である。

既知の関連結果として、Prokhorov, *Singular Fano threefolds of genus 12*, [arXiv:1508.04371v3](https://arxiv.org/abs/1508.04371), Theorem1.1は、terminal Gorenstein・Pic=ZK・Q-factorialという仮定の下で種数12のFano三様体が滑らかであると述べる。定階数6だけからこれらの仮定を足すことはできない。BKM Models §1.3はnonfactorial側でK3 hyperplaneのPicard rankが少なくとも2となる障害を明記する。従って次は、AS条件が必要な特異点条件や因子性を強制するか、またはPicard数の大きいK3上で現れる剛torsionと端束のMukai vectorをどう排除するかである。さらに、embedding dimension4の特異点xを通るCartier surfaceはembedding dimensionが少なくとも3なので、二次元のsmooth曲面にはならない。従って§9の最後の「任意の不良点を通るsmooth K3切断」という操作も、特異点では使えない。smooth切断への剛性制限自体はGorenstein lci上のperfect複体へ延長できるが、Picard格子と特異点上の切断の両方に別の排除原理が必要である。局所hypersurface性だけではこの橋を閉じていない。
