# 非可換 Mukai–Umemura 三様体：現行研究方針

2026-12-05 / v0.10

## 1. 目標と達成基準

**最優先目標は、genus 12 の prime Fano 三様体の Faenzi 型の完全幾何的 helix と同じ数値型を持つ AS-regular Z 代数の分類である。** Mukai–Umemura（MU）の変形に限らず、この型の全対象を扱い、MU への特殊化や Poisson 量子化からの構成を分類対象の仮定にしない。

基礎体は C、添字を保つ Z 代数の同型を最初の分類関係とする。大域次元4、両側 AS-Gorenstein index4、局所有限性・最小射影分解の有限性・多項式成長を課し、Faenzi の四項 thread の Euler 行列およびその helix 延長から定まる Hilbert 数値型を固定する。Noether 性を要求する部分分類、添字の平行移動や mutation を忘れた圏の分類は、それぞれ追加問題として区別する。

達成基準は、(i) 全対象を覆う構成データと AS-regular 性の必要十分条件、(ii) そのデータの同型判定と軌道分類、(iii) モジュライの全成分と可換 locus の位置・成分間の交わり、(iv) 得られた候補がすべてであることの証明である。有限型のパラメーター空間への還元や MU の局所分類だけで、完全分類の達成としない。

MU 量子化の存在は Pym の既知の例であり、新規性の根拠にしない。非零量子化の剛性・MU 点の被約形式二成分・二十面体中心の成果は分類の入力として保持する。現在の重点を分類へ移す理由は、剛的な非可換軌道と可換 Fano 族を同じ枠組で位置づけ、両者で全対象が尽くされるかを問うことにある。full hull の冪零構造、切断環との比較、内在的中心の同定は残っており、分類への寄与に応じて進める。

## 2. 入口と資料の役割

- 本書 → [AGENTS.md](AGENTS.md) → [主題別研究ノート](notes/research_notes.md) の順に読む。
- 主原稿は [papers/nc-mukai-umemura.tex](papers/nc-mukai-umemura.tex)。既知の構成の正確な再導出、今回の数学的帰結、未解決の比較を一つの現在形の原稿に置く。
- 一次文献の適用範囲・新規性の比較は [notes/literature.md](notes/literature.md)、書誌情報は [papers/references.bib](papers/references.bib)。大量の外部PDFは収録しない。
- 組版・計算・保存の確認範囲は [docs/reproduction.md](docs/reproduction.md)。計算の入口は [scripts/verify_structure.py](scripts/verify_structure.py)。
- 正本は [nc-mukai-umemura/main](https://github.com/uedakazushi/nc-mukai-umemura)。公表状況は public repository の段階。ポータル・arXiv・投稿・受理は未実施。

## 3. 既知の入力と研究の位置

1. Mukai–Umemura と Donaldson：X の SL2 作用、開軌道 PGL2/A5、反標準境界、R1=C⊕Sym12。
2. Loray–Pereira–Touzet と Belmans–Fatighenti–Tanturri：Poisson 錐は sl2 の冪零錐。固定 X の全非零 Poisson 構造は一つの自己同型軌道。
3. Coll–Gerstenhaber–Giaquinto、Giaquinto–Zhang：solvable pair の universal deformation formula。**Pym §4 Example 4.4 は MU 量子化を明示している**。
4. Beck–Lecoutre：solvable pair の中心、自己同型、Ore 局所化。多項式環に対する AS-regular/CY の定理を、特異な反標準 cone に自動適用しない。
5. Faenzi Lemma 7.1、Proposition 8.3：MU にも適用できる SL2 同変完全強例外列と対角解消。一般 V22 だけの結果と取り違えない。
6. Polishchuk §1、Bondal–Polishchuk / ELO：全 V22 の長さ4の full very strong collection、geometric helix と大域次元4の Gorenstein Z 代数。De Deken–Lowen Theorems 5.13 / 5.15 は helix と有限 thread の形式変形を比較する。
7. Herschend–Iyama–Oppermann Definition 2.7 / Theorem 4.35 と Grant–Iyama Theorems 3.13–3.14 / Corollary 4.3：高次表現無限性、4-preprojective 代数、符号付き四次 potential。
8. Keller、Lowen–Van den Bergh、Van den Bergh、Yekutieli：Hochschild complex の高次構造・全結合変形・Poisson pair の比較。Fano の H1(O)=H2(O)=0 により twisted object を通常の変形へ戻す。
9. Kuznetsov–Prokhorov–Shramov Theorem 1.1.2：滑らかな V22 の連結自己同型群は MU の PGL2 を除き次元0または1。非可換成分の境界に現れる可換三様体を制限する。

既存論文の適用・標準的帰結と、MU 固有の新規成果候補を本文・ノートで区別する。包括的な優先権の確認は未完了である。

## 4. 分類に使う現在の成果と比較課題

### A. 明示的な環と中心

R=⊕H0(X,−mKX)、[H,E]=E を用い、A^(0) の積を Σ t^n H^{overline n}(a)E^n(b)/n! とする。局所冪零性で C[t] 上に定義でき、重み filtration により有限生成・strong Noether 性を得る。Z(A^(0)_t)=C[z] を確認する。

次数導分 D を用いた H→H+λD は同じ射影 Poisson 構造の別の持上げである。Zhang twist による同値と、λ=−1 の Euler 補正模型の中心 `C[p,q,r]/(r²+q³+p⁵)`、次数 `(6,10,15)` を証明した。λ=−5 では中心が `C[g,h]` となるため、E8 中心を射影圏だけの同値不変量とは扱わない。unimodular lift と圏の内在的な反標準偏極の一致は未証明である。

### B. 有限次元の導来模型

Faenzi の例外列 T の B=End(T)^op に同じ UDF を適用した。道を左から右へ読む規約で、圏は完全左加群の `Perf_l(B_t)` とする。四頂点の directed 構造から有限長の相対 bar 解消を作り、smooth proper 性を全パラメーターで証明した。41次元の積を transvectant で明示し、一次変形類を導来 Morita 同値の下で π と照合した。幾何学的入力には Faenzi §8 の MU 固有の検証を用い、一般 V22 の結果の特殊化で代用しない。

相対 mutation とトーラス作用を用い、中央ファイバーの geometric helix を全ファイバーへ延長した。Euler 行列の最大冪単性と合わせて、**Euler 次数22の非可換 Fano minifold** であることを証明した。内在的 Serre 反標準環は古典的反標準環と同じ Hilbert 級数を持つ。一方、qgr(A_t) と Perf_l(B_t) の比較、Serre 反標準環と Euler 補正模型の同定、heart と構造対象の保存は未解決。形式近傍の一致だけから有限パラメーターで同値と結論しない。

### C. 剛性と高次変形障害

HH1(X)=V2、HH2(X)=V8⊕V2、HH3(X)=V12⊕V0（Vd=Sym^d C2）を出発点とする。二次障害は V2 上の冪零錐の式で、混合二次項は消える。三次以上には情報が残り得る。

非零量子化では **`(dim HH⁰,dim HH¹,dim HH²,dim HH³)=(1,1,0,4)`** を証明した。相対 cochain の次元は `(4,251,915,672)`。有理数上の結合律と mod1009 の非零小行列式から標数零の階数を確定する計算機補助証明であり、証明書の再検査も実行済みである。従って非零ファイバーは形式的に剛性を持ち、滑らかな可換 Fano 三様体の導来圏ではない。

さらに、剛性と重み・外的導分の持上げから、量子化方向の Hochschild スペクトル系列の **`d₂:V₈→V₁₂` は非零の Cartan 積で単射** と証明した。これは可換方向が二次の量子化係数で障害を受けることを示す。全 Kuranishi 写像は未決定。証明所在は主稿 `der:rigidity` と混合障害の節、有限計算はコードと証明書を参照する。新規性の最終確認は未了である。

### D. 分類の全域を覆う有限 thread への帰着

両側 AS index と大域次元がともに4なので、有限生成射影による単純加群の分解を仮定すれば Koszul 性が自動的に従う。BP / ELO の復元により、整数添字を保つ同型類は、Euler 行列 G を持つ四頂点 3-representation-infinite 代数の同型類と全域で一対一に対応する。多項式成長は G から従う。自己同型群までの strict な同値や粗モジュライの存在は含めない（主稿 `cls:global-bijection`）。

隣接空間の次元は (4,3,7)。二次関係 R⊂C4⊗C3、S⊂C3⊗C7 の次元は (4,14) で、三次 overlap の次元8という incidence 空間 I8⊂Gr(4,12)×Gr(14,21) に帰着する。I8 の有限代数はすべて Koszul・大域次元3だが、無限 AS 延長を持たない明示的な反例がある。AS 条件は `(S_B^{-1}[3])^m B` の全 m≥0 での次数零集中、すなわち 3RI 条件である。有限段階の開条件の下降交叉として表せる。第一関係ごとの有限判定段数の存在は以下で証明したが、一様で有効な判定段数は未証明（`cls:incidence-3ri`, `cls:open-approximations`, `cla:counterexample`）。

第一関係 R の net N_b と第二の積 β_b:C7→F7 を用いると、completion は `κ=ΣN_b⊗β_b` の階数20条件であり、3-Kronecker 表現 X_R（次元(4,8)）と T_β（次元(7,7)）の Hom 次元8に等しい。**I8 には第一 Grassmann を支配する92次元の既約成分 C_bad があり、その全点が非AS**である。C=V3⊕V2、F=V1⊕V4、β=T2⊕T0 により MU/Jordanian の同じ第一関係を持つ遠方 completion も構成した。K の C-support≤4 が排除理由。したがって有限 incidence 全体の成分を AS 成分と読み替えない（`cmp:kronecker`, `cmp:non-as-component`）。

### E. 固定第一関係の有限性と MU・Jordanian fiber の完全分類

最初の逆 Serre 条件 `Ext^q(DΛ,Λ)=0 (q=0,1,2)` を次元 `(195,2104,4550,3864)` の複体、階数条件 `(195,1909,2641)` で具体化した。その末端ブロックは `k→End(C)→Hom(S,F)→Hom(K,Q)`、次元 `(1,49,98,64)`。Ext1 は Kronecker 表現 Tβ の自己準同型をスカラーで割ったもの、Ext2 は固定第一関係の接空間を PGL7 軌道方向で割ったものである（`rec:first-serre`, `rec:schur-tangent`）。

**任意の第一関係 R を固定すると、末端ブロックの二つの階数が (48,50) となる開部分 W は有限個の自由な PGL7 軌道に分かれる。** 最初の逆 Serre 条件 U1 は W に含まれる。 従って AS completion の同型類は有限個であり、各 R に対する有限判定段数 N(R) が存在する。相対商 W/PGL7 は第一 Grassmann 上の非分岐・準有限な代数空間である。一様な段数・有効な停止判定・商の分離性は含めない（`rec:finite-completions`）。

**MU の第一関係 R0 に対する全 AS completion は、同変性を仮定せず MU の一同型類だけである。** 有限個の開軌道から SL2 同変性を強制し、中央拡大を Lie algebra 上で具体的に分裂させる。Schur 性と7次元の表現論から C=F=V6、β=T1 だけが残る。従ってこの fiber では末端の二つの階数 (48,50) だけが AS 延長の必要十分条件であり、W=U1=AS locus となる（`mug:global-uniqueness`）。手証明に加え、15×15組の整数 fusion 計算でも独立確認した。

**非零 Jordanian 第一関係 R1 の全 AS completion も、同変性・Jordan型・既知族への特殊化を仮定せず、既知の一同型類だけである。** 有限開軌道から Ga 作用を持ち上げ、E_C=1−exp(−2N_C)、S0=exp(2H_B⊗N_C)S1 による相対逆twistを構成した。三重tensorの可逆写像でincidenceを保ち、trace分裂から通常のSchur性、作用素も動かす接空間の次元49+dim(Q^Ga)から通常の相対剛性を保つ。MU側の一意性へ帰着するため、103組の型別消去は不要となる。第一関係の量子化直線への引戻しは、商がA1、候補空間がA1×PGL7となる（`juc:uniqueness`, `juc:line-trivialization`）。すべての基底変換を忘れた粗モジュライをA1とする主張ではない。

この相対逆twistは任意次元にも一般化できる。第一関係が指定したsolvable pairに不変なら、通常Schur・相対剛性で定義した候補空間の間にPGL(C)同変なスキーム同型を与える。冪零Ga liftは一意で正則に依存し、一般の接空間公式はn²+dim(Q^Ga)となる（`juc:general-untwist`）。任意数値型のAS性の保存を自動的に結論する命題ではない。

正則Jordan型では独立に19変数を七変数へ正規化し、rank20のidealが被約直線、その直線が残余gaugeの一軌道であることをQ上の定数minorと逐次一次式で証明した（`jor:regular-normal-form`, `jor:regular-incidence`）。第一関係がこの二つの基底変換軌道に入らない全 AS 型の分類は残る。

### F. MU の被約形式局所分類と非被約構造

相対 Poisson 変形と全結合変形の比較を用い、MU の hull の被約環を
`C[[μ1,…,μ9]] ×_C C[[a,b,c]]/(a²+bc)` と決定した。9次元の可換枝と2次元の錐の二成分が原点で交わる。full hull は π=(a,b,c) に二次の14本の相対 Schouten 方程式で定まり、非被約である。非被約性は可換枝の原点以外にも続く。法方向微分を非零 Cartan 積 `V8⊗V4→V12` と同定し、原点を除く可換枝では長さ4の square-zero thickening、非零 Poisson 錐上では滑らかであると証明した。原点の nilradical N は **N²≠0, N³=0**、従って指数はちょうど3である。証明は Cartan 積の1155×1755整数行列の最大階数と Nakayama による。**N²の長さは699、極大イデアルによるHilbert関数は(108,261,330)**、Nの最大有限長部分の長さは779と決定した。相対π二次模型を q=ac−b² に正規化すると、そのfull idealはμ次数4までで決まる。任意の高次係数に対して、π次数2の加群はHilbert関数(5,32,108,240,330)・長さ715を持ち、full hullの接錐は純Cartan環、Hilbert–Samuel重複度は4となる。残るのはμ次数2,3,4の係数とその座標同値類（`jet:finite-determinacy`, `jet:nilradical-length`）。原稿のfiltered argumentを独立監査し、必要な有限階数は再実行した。接錐の決定をfull hullの形式同型型の決定と読み替えない。

積のスキーム L では245軌道方向を加えた次元254,247の被約形式成分となり、交わりは245次元の軌道 germ。既知の非可換成分は横断的な A1 表面特異点を持つ。I8 では68軌道方向を加え、次元77,70となる。大域的には非可換成分と指定した可換 V22 locus の集合としての交わりが MU 軌道だけであることも証明済み。これらは全 AS 型の大域二成分定理ではない。

### G. 第一関係の具体的な認識

R を4×4行列の net とみると、MU では共通可逆 symmetrizer が一次元、非零 Jordanian 点では零である。族の判別式は `q_t(q_t+12t²x0²)/2`, `q_t=x0x2−x1²−tx0x1`。可換 MU で二重二次曲線、非零点で一点に交点数4を持つ二つの滑らかな二次曲線となる。

両点で第一関係を固定した completion の fiber は滑らかな48次元で、PGL7 の開軌道である。従って completion は基底変更を除き局所的に一意。共通 symmetrizer が一次元かつ可逆な第一 net の locus は滑らかな29次元。MU 近傍では PGL7 方向を除いた可換枝と étale 局所同型で、対称化可能な net の Artin 変形は局所一意な可換 completion を持つ（`net:classical-germ`）。これらは主稿 `cla:relative-rigidity`, `net:jordanian`, `cla:symmetrizable-smooth` と厳密計算 `scripts/verify_classification.py` による。MU と非零 Jordanian の固定第一関係の遠方も含む全 AS completion は上の大域的一意性で決定した。一般 net の AS 判定、全第一関係の軌道の網羅は未解決である。

トーラス同変で C,F の指標を V6 と同じに固定し、13個の係数の非消滅を課した開 chart では、固定第一関係 R0 の completion は **全域で MU の一同型類のみ**と証明した。六変数の正規化後の incidence ideal は被約一点の maximal ideal になる。これは incidence ideal の明示的な計算であり、全 AS completion の一意性は同変性を強制する別の証明で得た（`tor:chart-classification`, `mug:global-uniqueness`）。

古典的認識では、concise な対称 net の apolar ideal の二次生成性と rank-one quadric を含まないことを同値とした。S29 内で二次生成が破れる例、および全非零形式がrank6でも等方三様体が通常二重点を持つ交代 net を与えた。対称化・apolar性・滑らかさ・3RIを別々に確認する（`cnb:apolar`, `cnb:node`）。

さらに、S29をP(Sym²A⊗B)=P29の明示的な非空開集合と同定し、滑らかなrank6交代netのPGL7軌道とsmooth prime V22の同型類との全単射を、既知のMukai分類・Mukai束の一意性・独立検算したBBW表から具体化した。netはΛ²H0(U3*)→H0(Λ²U3*)の核で復元される。七つの6-Pfaffianと35 Grassmann chartの等方9式・Jacobian 9-minorが有限な幾何的認識条件を与える（`clr:section`）。これは古典的幾何の認識であり、一般の対称第一関係のAS完成一意性を含まない。

対称 net の認識はさらに有限線型代数へ進んだ。任意の concise net の apolar algebra の全 Betti 表は、三次生成の欠損 t と共通 symmetrizer の超過次元 s の二数で決まる。特に S29 上では二次生成だけで Schreyer の全 Betti 表が従う。ℓ2:W⊗Z→B⊗V の一般点でのrank14は密度により全二次生成locusでrank≤14へ延長し、rankℓ2=14かつrankκ=20の非空開集合上でcanonical completionを構成した（`apo:betti`, `apo:canonical-open`）。束の局所自由性・Tor netの定階数・AS性はこの結論に含まれない。

束条件の認識は完了した。s=t=0の下でsyzygyの全点rank6は、12×12交代行列の次数6 Pfaffian P6≠0と、netがrank≤2 quadricを含まないことに同値である。この開集合の補集合はちょうど二つの既約因子であり、双方の独立例も厳密検算した（`apo:finite-bundle-gate`, `apo:bundle-boundary-components`）。これは入力空間の束の境界であり、AS moduliの成分数ではない。Pfaffian不変式と定階数行列・charge3 instantonの関係は既知文献と比較した。

束の条件下ではČech二次extensionの比較写像をq*と同定し、Sym²V→D4の単射性と余核V*⊗Mを証明した。Faenzi列の唯一のcohomologyはTor積ηの余核であり、rankℓ2=11+rankη。さらにcokerηはH0(Sym²E*(2))*⊗detW^-1に等しい。従ってcanonical開集合と束の条件の交わりでは全列が完全となり、第二の積はTor netの交代contractionに一致する（`fex:comparison`, `fex:exactness`, `fex:eta-obstruction`）。束条件だけからη全射とTor netの全非零形式のrank6が従うことも証明した（`atr:pencil-product`, `atr:constant-rank`）。二次形式pencilのannihilator Pについてdim P²≥34を、循環自己共役標準形の退化とdet=−1の34次minorで証明する。34≤28+rankγ_b+1と交代性からrankγ_b=6となる。従って束locus全体でrankℓ2=14、Faenzi列は完全で、βはθ安定。さらにTor等方三様体Xが滑らかなら、全等方UのHilbert–Burch表示からCM twisted-cubic族と自然なrank2束E_Xを構成し、(E_X,U,Q*,O)がfull very strongであることを証明した（`geo:section`）。Noginのcanonical基底への還元で残る共通I_p^aを先頭Oから除き、Polishchukの一意性を用いる。自然なHom同型と元のq,βの積の一致まで確定したため、この範囲ではκrank20とcanonical completionのAS性が従う（`geo:canonical-AS`）。MUを含む開集合での半安定completion一意性は次節で証明する。全ASへの拡張と、束条件・滑らかさの必要性は未証明。

**全 Betti 表、Schur性、θ半安定性、全巡回四次overlap、Frobenius二次双対まで満たす非AS例**を構成した。f=x0(x1²+x2²+x3²)+x1³+x1x2x3の三偏微分netから得られ、末端複体の階数は(1,48,36)、Ext²(I3,P3)は14次元である。巡回二次代数の二次双対は全次数Hilbert関数(4,22,36,22,4)、総次元88のFrobenius代数だが、Koszulではない（`apo:non-as-boundary`, `apo:frobenius-not-koszul`）。同じ第一関係の別のAS completionの不存在は未証明。この反例は、一様な有限判定そのものの不存在を意味せず、列挙した有限条件の不十分性を示す。

### H. 射影的な境界の制御

全非零形式がrank2dの(2d+1)×(2d+1)交代netは、θ(c,f)=f−cに関して安定である。Pfaffian完全列とP2上のChern characterで証明した。θ半安定Kronecker moduli内のrankκ≤20を課した射影的MU fiberでは、**全SL2固定点はcanonical MU一点**であり、その点は孤立被約である。残余境界があれば必ず閉SL2軌道P1を含む（`cpp:alternating-stable`, `cpp:mu-fixed`, `cpp:mu-boundary`）。

Borel固定のstable因子を重み付きJordan intervalへ還元し、非canonicalな全型を排除した。n≤4ではkerκ≤1（n=2,3は可逆）、n=5,6の全17/55型では安定ならrankκ≥16,18なので、混合分割は存在しない（`bfb:five-six-ranks`）。n=7の全373型は、普遍支持・開軌道・多項式End・Schur補行列でcanonical MUと11型へ縮約する。うち8型は5-minorのgcd=1と軌道次元で、残る3型は基底変更と非零minorで排除する。最後の自己双対型では係数零の二枝でrankκ≥24、非零枝では定数5-minor −675/484からrankκ≥21である（`bfb:last-type`）。従ってBorel固定閉点はcanonical MUだけである。その点が局所環Cを持つ開閉点であることと、射影的な補集合へのBorel固定点定理から、**射影的MU fiber全体がSpec C**となる（`bfb:projective-mu`）。

束条件と滑らかさを満たす古典側開集合には、canonicalな安定AS切断がある。射影的MU fiberの一点性とproper性を合わせ、MUを含むZariski開集合T°で半安定rankκ≤20 completion空間がT°自身に同型であることを証明した（`cpp:classical-open-uniqueness`）。全AS候補のθ半安定性を証明すれば、この開集合での全AS completion一意性へ強まる。準有限・非分岐・分離だけでは一意性を伝播できない反例も保持した。不安定なSchur候補については [extensionノート](notes/completion_extensions.md) に、defect一の因子を固定したExt¹次元2,3,2と小行列rank条件への還元を保持する。

## 5. 次の課題と具体的な着手順

1. **AS completionのθ半安定性と全第一関係の像。** MUを含む古典側開集合の半安定completionはcanonicalだけと決定したため、最初にAS⇒θ半安定を証明し、この一意性を全AS候補へ広げる。不安定Schur候補の三型還元にconcise性は不要で、W上では(cokerκU,kerκV,rankμ(e))=(1,3,0),(2,2,0),(3,1,0)。両端の安定因子と中央dim(m,m),m≤2のBrill–Noether条件を解き、固定因子のμの必要階数1,2,1を検査する。さらにW/PGL7→Gr(4,12)の像と全fiberを記述し、Wを通過した不安定候補の逆Serre反復を調べる。各Rの有限判定段数N(R)の有効上界を求める際も、Frobenius二次双対だけではKoszul exactnessを保証しないことに注意する。
2. **canonical completionのAS範囲と古典幾何の認識。** S29上のBetti表とℓ2によるcanonical構成の非空開は確定した。syzygyの全点rank6はP6≠0・rank≤2quadricなしで判定済み。束条件だけからη全射・Tor net定階数6・Faenzi列の完全性・θ安定性まで確定した。滑らかな等方三様体上の幾何的threadとの一致とcanonicalなAS性も証明した。次はAS性が束条件・滑らかさを必要とする範囲と、同じ第一関係上の別候補の排除を調べ、有限な十分条件を分類上の必要十分条件へ強める。canonical AS completionの存在と同じRの別候補の排除を分ける。非対称化可能な第一関係におけるW/PGL7の像がJordanian軌道以外にも現れるかを調べる。全対象が可換族と既知の非可換軌道で尽くされるかは未証明。Ga型別探索の障害は [Jordanianノート](notes/jordanian-completions.md) に保持する。
3. **full hull の残る有限係数。** 4-jet還元、純Cartan接錐、N²の長さ699は確定した。残るμ次数2,3,4の係数と座標同値類を計算する。同変なμ二次項のgauge商は一次元で、κ=77h12−3536h16≠0なら純Cartan環と同型でない抽象例を証明した（[quartic gauge ノート](notes/quartic-gauge.md)）。次は実際のMU相対Schouten族のκを求め、残る三次・四次係数を扱う。Cartan初期項・SL2同変性・Jacobiだけではfull hull全体を決定できない。
4. **幾何的復元と比較。** 分類に寄与する範囲で Pym の qgr 模型・量子 tilting 模型・内在的 Serre 反標準環、中心・境界・点対象を比較する。E8 中心の有効な証明は保持する。
5. **先行性と証明の監査。** 一般の復元・高次 preprojective・量子化の既知定理と、本数値型での incidence、局所環、net の具体的帰結を区別して引用追跡する。新規性の最終確認、人手の全体監査、形式証明器による確認は未了。

完全分類は未完成である。全域の構成・排除・復元を前進させる仕事を優先する。

## 6. 研究一般の原則と保存許可

以下は上の研究固有の計画とは別の一般運用である。

- 数学的重要性、新規性、理解の深化、応用可能性、正確性、実現可能性から研究価値を最大化する。方針変更では現在の理由と元の目標の解決部分・残存部分を簡潔に説明し、履歴を蓄積しない。
- 証明済み、追加仮定付き、証明未完成、予想、計算的観察を区別する。仮定・依存結果・証明所在・未解決箇所を明記する。本文の証明、今回の論理点検、実行計算、形式証明器、新規性確認は別の状態である。
- 重要な文献は一次資料で確認し、定理番号・仮定・書誌情報を保持する。既知結果と本研究の貢献を Introduction で比較し、新規性未確認は明記する。他研究の結果も出典・版・仮定を明示する。
- 日本語 LuaLaTeX の主原稿 papers/nc-mukai-umemura.tex を維持し、研究成果を理解しやすい順序に統合する。独立稿を作る際は役割を README と本書に記す。未完成部分を完成と表示しない。
- ノートは現時点で有効な着想・計算・反例・方法の障害・文献比較を整理し、会話・作業日誌・解決済みtodo・過去版を蓄積しない。有用な証明・再現資産は軽量化を理由に削除しない。
- 現行一式だけから再開できるよう、方針・ノート・原稿・必要最小限のコード・入力・証明書・文献・再現手順を保持する。旧ZIP・バックアップ・重複稿・大量の再生成可能出力は収録しない。Gitの履歴改変は行わない。
- GitHub main が正本であり、通常コミットと main への反映は追加承諾なしで行う。長時間作業では15〜30分を目安に区切りよく保存する。並行変更を保持し、force push と GitHub Actions の追加・起動はしない。
- Library への定常的な二重保存・ZIP作成は不要。push失敗時の緊急保存または明示依頼時に使い、既存Libraryファイルを無断削除しない。GitHub管理前の研究では区切りごとに現行bundleを保存する一般原則を、本研究のGitHub段階と区別する。
- 主要文書に日付・版を付け、現行内容へ整理する。LuaLaTeX・latexmk・VS Code の設定、PDF/SyncTeX 出力先、参照・引用を整合させる。PDF・中間生成物はGitで追跡しない。
- 研究の区切りでは先に本repoの原稿・ノート・方針・READMEを保存し、その内容に基づき research-hub の到達点・確実性・核心・次の一手・依存・正本・再開先・実確認日を更新する。他研究と並行変更を保持し、対象repo保存とhub更新の成功を別々に確認する。実質的変化なしの日付だけの更新は不要。
- 公開範囲を維持し、アクセス権・著者・共同研究者・投稿や外部公表を推測しない。生成、検証、計算、組版、GitHub反映、Library保存、hub更新は実際に確認した範囲だけ報告する。
