# 全域分類の枠組みと局所環

数学 v0.17 / 2026-12-05。必読ではない。入口は [研究方針](../00_research_plan.md)。

## 5. 全域の分類模型と局所環

### 有限 thread と無限 AS 条件

分類対象は C 上の正向き局所有限 Z 代数、大域次元4、両側 AS index4、各頂点単純の有限生成射影による有限分解、指定 full Hilbert 型。指数と大域次元の一致により、右最小分解とその左双対で生成頂点の上下界を比較すると、すべての分解が線型になる（`cls:index-koszul`）。Noether 性は別条件である。

全対象を四頂点の有限 thread で復元できる。対応する有限代数 B は `T_B=S_B^{-1}[3]` に対して、すべての m≥0 で `T_B^m B` が次数零に集中する 3RI 代数である。同型類の全単射は BP/ELO の逆復元による。無限個の頂点スカラーゲージは有限 thread 上で恒等になり得るので、strict な自己同型群の一致と混同しない。

二次関係は R⊂A⊗B、S⊂B⊗C、dim(A,B,C)=(4,3,7)、dim(R,S)=(4,14) と表せる。overlap K=RC∩AS の次元8が I8 を定める。すべての I8 点の有限 thread は Koszul・大域次元3だが、`R=A b2`, `S=b0 C ⊕ b1〈c0,…,c4〉⊕ b2〈c0,c1〉` は無限 AS 延長を持たない。canonical w の BC 支持が2次元しかなく、必要な14次元の S を回復しないためである。

各有限 N までの 3RI 条件は有限 perfect complex の exactness という開条件 U_N。全条件は下降交叉 ∩U_N。Noetherian 性から下降開列の安定化は従わない。一方、既知の AS 点の Artin 変形では derived Nakayama により各反復の集中性を保つ。この形式保存性と有限型の開性を混同しない。

### 逆 Serre 検査と有限 completion

主稿 `rec:first-serre` の複体の項の次元は `(195,2104,4550,3864)`、最初の逆 Serre 条件は三つの階数 `(195,1909,2641)` に等しい。末端ブロック `k→End C→Hom(S,F)→Hom(K,Q)` の次元は `(1,49,98,64)`。Ext1=0 が Schur 性、Ext2=0 が固定Rの接空間と軌道方向の一致を与える。有限型 fiber の開軌道は有限個であり、一般の AS completion に適用できる。

逆向きにも、第二関係Sを固定すると始点ブロックk→End A→Hom(R,E)→Hom(K,Q)が次元(1,16,32,64)を持つ。二つのExt消滅は階数(15,17)に等しく、第一netのSchur性と固定Sのfiber tangent=軌道接空間を与える。PGL4の自由商Q_in→Gr(14,21)は準有限・非分岐であり、固定βの第一net候補も有限個となる。直接の微分計算による結果で、反対代数を同じ数値型に同一視していない。一般βの候補の一意性・対称化・AS十分性は別課題である。smooth定階数6側では `rev:classical-finite-as-gate` が始点Ext²消滅の必要十分性を与える。

第一netはSchur (4,4)のEuler不等式により必ず半安定である。従って全AS候補は、第二netの全射空間上の相対射影(4,4) rankκ≤20 locusへ入る。MUの第二netを固定したfiberはschemeとしてSpec C（`rev:projective-mu`）。Borel固定の全安定候補のκ階数はn=1,2,3で6,14,21、n=4の四型で20,27,28,27。真のpolystable分割の階数24,26,28,27は閾値を超え、唯一残る安定MU点の商接空間は48−17−31=0となる。双対矢印基底と既存MU行列との可逆intertwinerも `scripts/verify_reverse_mu_fiber.py` で厳密確認する。

相対射のproper性とMU fiberの一点性から、第二netの開近傍Ωで射は有限となる。単位写像の余核にNakayamaを用いると閉埋め込みが得られ、全点で第一netは安定・κrank20とできる（`rev:open-at-most-one`）。ΩではAS第一関係は高々一つである。さらに `loc:reverse-zariski-image` によりΩを縮めると、この閉像の全幾何学的点が古典またはJordanianなAS completionとなる。存在locusは閉像の支持であり、Ωの全βでの存在を主張しない。全量子化直線では既知切断とトーラス同変性により相対射影rank locusそのものがA1、始点gate商もA1、元のgateはA1×PGL4となる（`rev:quantization-line`, `rev:initial-line-trivialization`）。研究の主経路はMU近傍外の追加成分・厳密半安定境界へ移り、第二netの半安定性は補助課題となる。 Ω外の厳密半安定な第一netでは、同じGIT点に複数のSchur拡大が対応し得るため、射影商の点分類だけで元の同型類を尽くしたとは扱わない。

各Rの有限判定段数N(R)は有限軌道集合の下降列が安定することによる。**一度 `U_N(R)=U_{N+1}(R)` を観察しても、その後の安定は結論できない。** 段数の計算可能な上界や全R共通の段数はまだない。準有限商の存在は粗い大域モジュライの分離性を意味しない。

有限型の準有限商Qには全第一関係・代数閉体拡大に共通する候補数上界Mがある。しかし段数の一様有界性は別である。Q_N=U_N/PGL7とし、閉点に限らず全幾何学的点でAS集合A=∩|Q_N|を定めると、Aが構成可能、Aが開、あるNでA=|Q_N|となることは同値である。証明はétale affine atlas上で一般化安定な構成可能集合の開性を使い、補集合の有限個のgeneric pointを一つの有限段階で覆う。詳細は `rec:constructibility-equivalence`。これは有限判定が成立したという定理ではない。

この特徴付けにより、**有限表示の代数族による全幾何学的AS点の被覆を先に証明し、一様有限段数を帰結として得る**方針が可能になる。恒等射A1→A1と開集合列A1\{1,…,N}は、各fiberの候補数1・個別の有限停止があっても一様停止は従わない反例である。本研究のAS locusが実際にこの挙動を持つとは主張しない。

末端二行列の階数が(48,50)となる開集合をWとすると、U1⊂Wであり、有限開軌道・非分岐準有限商の議論はW全体で成立する。MU 第一関係の fiber は `W(R0)=U1(R0)=AS(R0)=PGL7·S_MU`。SL2の連結性が各開軌道を保ち、スカラー安定化群の中央拡大をsl2基底の修正で分裂させる。7次元Schur表現の中心parityと五型の排除によりβ=T1になる。係数零境界・別指標・非同変という場合分けは、この AS fiber の分類には不要となった。第二関係だけを変えて新しい AS 点を得ることはできない。

非零Jordanian第一関係の全fiberも `W(R1)=U1(R1)=AS(R1)=PGL7·S_J` と決定した。Ga liftから相対逆twistを作り、三重tensorの可逆写像でincidenceを保つ。通常Schur性はGa不変Endとtrace分裂、通常の相対剛性は作用素付き接空間の次元49+dim(Q^Ga)で回復する。Artin変形でJordan型・冪零指数・tracefree条件を固定しないことが肝要である。MU側でnilpotent liftが一意なので逆写像は既知Jordanianだけとなる。証明の正本は `juc:section`。

任意次元のsolvable pairについても、相対逆twistは通常Schur・相対剛性の候補空間のPGL(C)同変scheme同型を与える（`juc:general-untwist`）。唯一の冪零Ga liftが線型方程式の一意解として正則に依存する。一般数値型のAS性の保存は別問題。

量子化直線に沿っては、unramified商のcanonical sectionが全閉fiberを尽くすため、商は直線そのもの、候補空間はA1×PGL7となる。正則型の具体的な標準形も `jor:regular-incidence` で独立に決定した。Ga同変Schurだけでは非正則型も存在する有用な例を [Jordanian completion ノート](jordanian-completions.md) に保持する。一般Rでは `W/PGL7` の像の方程式と有限fiberの同型判定が中心課題になる。

### MUの実際のZariski近傍と境界の認識

被約形式hullの二枝だけでは、既知族の像がMUのZariski近傍を覆うとは結論できない。たとえばA²→A²、(u,v)↦(u,uv)は支配的でも、その像D(x)∪{(0,0)}は原点の開近傍を含まない。

`loc:zariski-known-cover` では二つの追加の入力を使う。古典側ではS29の束条件・smoothness開とPGL7の77次元族が古典成分へétaleになる。Jordanian側ではMUのPGL2に不変な代数的横断切片を選び、A1完成のgr_d≅V_{2d}の既約性とNakayamaから、非零不変idealは極大idealの冪であると示す。従って真の不変境界は切片の原点しか持たない。excellent性と完成の等次元性でactual二成分を分離し、étale開像に戻すことで全幾何学的点の被覆を得る。hullの同型に同変性を仮定する必要はない。

I8の全schemeの完成R[[68]]から、第二quotientのGL7 frame49方向を加え、第一netの自由なPGL4軌道15方向を除くと、逆向き閉像はR[[102]]となる。被約成分111/104、交差102、接114である。GL7のscalarもβを変えるため49を48へ替えない。独立にGL3×GL7×GL7の107方向から自明中心2とMU stabilizer3を除くと軌道102となる。`verify_reverse_mu_fiber.py` はβ側Petri50・結合50・消去後33・軌道102・横断重みV8⊕V2をQ上で確認する。

この被覆は幾何学的対象の分類であり、被約族の和を非被約I8そのものと同一視しない。全域の追加AS成分、full hullの残る係数は別の問題である。

### 全古典領域の開性と、閉残余の一般点

非MUの任意のsmooth V22ではa=h0(T)≤1であり、a≤1の代数的変形基底Sを選べる。LPTの分類から相対Poisson schemeの被約部分は零切断だけとなる。変形比較により被約hullは6+a次元の正則環であり、軌道71−a方向を加えるとI8_redは77次元で滑らかである。例外Mukai束をétale局所で延長したcanonical族と軌道の横断方向を合わせ、接同型から実際のétale開像を得る。不変sliceは不要なので、Autの単位成分がGaの場合も含む。証明は `loc:nonmu-classical-open`。

従って全古典族とJordanian軌道の和KはI8のG不変開集合である。両端gateの交叉Yに対し、閉残余R=Y\Kの有限個の既約成分を調べる。各幾何学的一般点が非ASなら、それぞれ一つの有限開条件U_nを満たさない。既約空間の非空開集合は一般点を含むので、その成分全体が同じU_nで排除される。有限個のnの最大値でY∩U_n=Kとなる（`loc:residual-generic-reduction`）。これは全一般点の非AS性を仮定した正確な還元であり、現時点の一様有限判定ではない。既知成分の境界もRの成分に含まれる。全I8の成分や有限個の閉点標本だけを調べることとは異なる。

Jordanian軌道の閉包Dは70次元で境界は高々69次元なので、境界AS点で71−dim HH¹≤69、従ってdim HH¹≥2となる。両端Schurならstabilizer→PGL(B)は単射であり、滑らかな第一四次曲線・第二七次曲線の自己同型Lie代数は零なので、そのような点はDの境界に入らない（`loc:jordanian-boundary-symmetry`）。「HH¹次元≥2のASはMUだけ」という補題は未証明だが、Jordanian境界を閉じる十分な目標である。全残余の分類には、別の成分・古典境界も必要である。

### 第一 net への射影に現れる余分な成分

`κ=ΣN_b⊗β_b:R4⊗C7→A4⊗F7` のrank20条件が全completionを記述する。RがA側でconciseなら、X_R=(R*,coker(A*→R*⊗B)) は次元(4,8)の3-Kronecker表現で、completionは次元(7,7)のT_βに対するHom=Ext1=8という条件である。

C=V3⊕V2、F=V1⊕V4、β=T2⊕T0を用いると、R0とR1の両方でκの二ブロックはrank8,12、KはCの最初の4次元だけを支持する。既知completionの支持次元7と異なるので遠方の別completionであり、AS延長を持たない。固定Rの接次元60、GL7軌道41、全I8接次元92。C_-4の選択12、S∩BC_-が10次元というSchubert stratum48、Rの選択32を合わせたflag模型が92次元の既約成分を与える。閉条件support_C K≤4により全成分が非AS。第一Grassmannへの射影は支配的であり、一般のRにcompletionが存在することだけではAS候補を選別できない。

一般のI8でKがC-conciseなら、すべてのC'に対し dim β(BC')≥dim C'−1（`cmp:subspace-bound`）。差が2以上なら制限κの核が8次元以上になりK全体がC'に支持されるためである。一方、Schur部分ではconcise性を使わず、商から部分表現へのHomが作る平方零endomorphismとEuler形式により、正の差は1、次元型は(c,f)=(3,2),(4,3),(5,4)だけに限られる（`ptd:three-types`）。残る三層が3RIを持ち得るか、AS性からKronecker半安定性が従うかは未決。一般の差2のflag模型は c=dim C',f=c−2 として期待次元 c²−9c+112 を持つが、c=4以外の非空性・接次元・成分性は未検証であり、確定した成分数に加えない。

すべての一因子・隣接支持・三次overlapを満たすdefect一の非AS例を `def:concise-counterexample` に記載した。四次overlapは(1,1,1,5)、末端Extは(0,4,10,20)となる。これは三次までの検査の限界であり、四次や末端検査も通る反例ではない。行列入力と再現コードは `scripts/verify_defect_one.py`。

### 被約形式 hull と非被約性

全結合変形の functor と Poisson pair `(X_A,π_A)` の変形 functor を、高次 Hochschild 構造・global formality・twisted quantization の自然性で比較する。基礎多様体も動く。Fano の H1(O)=H2(O)=0 が strictification の条件であり、H1(T)=0 を仮定しない。

反標準 Hilbert scheme の201次元の滑らかな germ から、PGL14 の192次元軌道に横断的な9次元代数的 slice S を取る。指定された低次の同型を保って Artin 小拡大を持ち上げられることが、相対 Poisson scheme が hull を与える証明の要点である。相対 bivector 束 E は階数3、F=f_*(-K) は階数14。

相対 bracket Q:Sym²E→F の零点 P の被約部分は、LPT の分類から可換零切断と MU 上の nilpotent cone の和になる。有限型 scheme に Nullstellensatz を適用し、その後 excellence で completion と reduction を交換する。結果は

\[
R_{\mathrm{red}}=\mathbb C[[\mu_1,\ldots,\mu_9]]\times_{\mathbb C}
\mathbb C[[a,b,c]]/(a^2+bc).
\]

full ideal I は (a,b,c)² 内にあるが、μ_i a, μ_i b, μ_i c は radical に入るので、これらは非零 nilpotent。可換枝の原点以外にも bivector 接方向3が残り、非被約性は原点だけに支持されない。法方向 Cartan 微分から原点以外の可換枝の長さ4の square-zero 構造が従う。原点では N²≠0, N³=0 を Cartan 行列と Nakayama で証明した。さらにN²の長さ699・Hilbert関数(108,261,330)、full hullの純Cartan接錐と4-jet還元を決定した。未計算なのは残るμ次数2,3,4の係数とその同値類である。

