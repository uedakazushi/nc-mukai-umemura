# 主張・依存・証明の索引

数学 v1.373・統一原理 v2 / 2026-12-12。必読ではない。入口は [研究方針](../00_research_plan.md)。

## 1. 何を既知として扱うか

MU 量子化自体は Pym15 §4 Example 4.4 に明記されている。UDF、各入力での有限和による代数化、同変層・部分スキームの量子化を新しい存在定理として提示しない。先行研究の具体的比較は [literature.md](literature.md) を参照する。

中心・Ore 局所化の一般論は Beck–Lecoutre、二十面体不変式は Klein の理論、最高重み環の構造は complexity-one の Cox 理論と比較する。Faenzi の同変例外列も既知の入力である。

研究の中心は Faenzi 型 AS-regular Z 代数の全分類である。現在の基盤は、全域の有限 thread への復元、MU の被約形式二成分、第一 net と completion の厳密計算である。既知の復元・量子化の一般論と本型の具体的帰結を分け、新規性の最終確認は未了とする。

## 2. 主張・依存・証明の所在

| 主張 | 入力・証明所在 | 現在の状態 |
| --- | --- | --- |
| 対称性の一致・非可解対称性のMU認識 | `uni:symmetry-mismatch`, `uni:block-sl2-excluded`, `uni:nonsolvable-recognition`；既存 `mug:schur-sl2`, `rev:projective-mu` | 追加証明と依存補題を独立点検。Yかつ第一判別式非零が仮定。可解群や有限成分群の分類は含まない。全ASへの帰結は既存の第一判別式非零性を使う |
| 両端PetriによるHH縮約と上界 | `uni:hochschild-reduction`, `uni:hochschild-bounds` | 本文に証明。MU/JordanianをQ上で再構成しh=(3,12,14),(1,0,4)と照合。AS十分条件ではない |
| 行列式固定・支持変形による端点障害の完全列 | `uni:determinant-fixed-bound`, `uni:both-determinant-bounds`, `uni:picard-insufficient` | Schur条件下の一般線型代数。可逆層等の追加仮定は不要。固定部分0・支持変形12の非AS対照例を厳密検算 |
| 曲線上のPicard–Petriと共通基点による排除 | `uni:steiner-bundle`–`uni:dual-quartic`；Beauville00, HHN21 §3.3 | 全点余階数一と反射Steiner局所自由性の下で証明。特異・非被約曲線も含む。残余Hankel全体での非全射性は未証明。適用の新規性未確認 |
| 特異側の幾何的Serre比較 | `uni:ample-serre-closure`, `uni:serre-defects` | ample twistに閉じた例外部分圏から滑らかさを証明。標準的生成論の帰結。ASから束実現・比較欠損消滅を導く部分は未証明 |
| 完全Yoneda–Petriと両端の支持障害 | `uni:complete-yoneda-petri`, `uni:derived-trace-normal-petri`, `uni:complete-initial-petri` | 全点余階数一、反射η単射、rankκ20の下で本文証明。perfect二項複体により局所自由性不要。七次35–50–15、四次14–17–3。gateとの同値であり全AS条件との同値ではない |
| Petri四次式の余因子表示と一点での排除 | `uni:explicit-adjugate-petri`, `uni:explicit-petri-evaluation`, `uni:petri-point-commutator` | 多項式可除性・Čech同定・交換子因子化を証明。15×64行列と28点の恒等式証明書をQ上検算。残余T上の全積消滅は未証明 |
| 支持が十二次元動く局所族 | `uni:support-family-negative-control` | 14変数・独立2方程式のsmooth局所族、支持微分単射を解析的に証明。μrank15・νrank23・局所接12をQ上検算。第一End3で安定N4の反例ではない |
| 独立旗のminor idealと核直線の次数障害 | `uni:independent-flags-minor-ideal`, `uni:flag-kernel-scheme`, `uni:flag-degree-budget`, `uni:four-flags-excluded` | Laplace・局所消去・Hilbert–Burchで本文証明。整な判別曲線・全点余階数一。七次の同じ6次元始点内の4旗を排除。左右の旗を合算しない |
| 二旗の左右に共通する完全交叉残余 | `uni:two-flag-common-residual` | smooth判別と中央一次元表示が仮定。残余T=(detP,detQ)は長さab、3+1+3では9。非被約TもDVRで証明。T上のPetri積消滅は未証明 |
| 整な古典側のPicard・数値群と有限Serre比較 | `uni:numerical-k-four`, `uni:picard-smoothing`, `uni:integral-classical-picard`, `uni:serre-numerical-sheaf-criterion` | BKM B.6・BFM75・形式GAGAを入力に本文証明。整なXβでPic=ZH・K_num rank4。束列実現・四像の層性・generic比較は未解決 |
| 3RIと幾何的Serreの自動一致への反例 | `uni:serre-3ri-counterexample` | nodal Fano blow-up上のBeilinson列を直接構成し全四欠損を計算。Hom型(4,4,4)でFaenzi型の反例ではない。新規性は主張しない |
| すべての非零 Poisson 構造が `H∧E` | LPT13、BFT21、主稿 `alg:udf` 前の計算 | 既知結果の明示化 |
| C[t] 上の平坦・strong Noether 量子化 | 主稿 `alg:udf`, `alg:finiteness` | 本文に証明、論理点検済み。一般 UDF の帰結 |
| Euler 補正と Zhang twist | 主稿 `alg:zhang`, `alg:unimodular` | 本文に証明。Serre 偏極との一致は含まない |
| 最高重み環・E8 中心 | 主稿 `ico:highest-ring`, `ico:e8-center` | 本文に証明、独立点検、Hilbert 恒等式の厳密検算 |
| 三点を除く開集合の微分作用素表示 | 主稿 `ico:ore-weyl`, `ico:leaf-orbifold` | 本文に証明、合理式の逆変換を厳密検算 |
| 四十一の Hom 基底と積の同定 | 主稿 `der:tilting`–`der:multiplication` | Faenzi の自然な写像・MU 特有の同変対角解消から同定。数値の一致だけを根拠にしない |
| B_t の smooth proper 性 | 主稿 `der:smooth-proper` | 相対 bar 解消による証明。qgr(A_t) は別対象 |
| B_t の非可換 Fano minifold 性 | 主稿 `hel:central`–`hel:minifold`、BP94 Proposition 1.5、Loginov–Orlov Definition 2.6 / Proposition 2.7 | 相対 mutation・導来基底変換・トーラス作用・半連続性による証明。Euler 次数22・最大冪単性を厳密検算 |
| helix Z 代数の AS-regular 性・形式変形比較 | 主稿 `mod:as-regular`, `mod:deformation-equivalence`、ELO Proposition 6.7 / Theorem 8.11、DDL Theorem 5.15 | 大域次元・AS index4・多項式成長。有限 thread との形式同値。切断環 A との比較は含まない |
| 全 AS 型の有限 thread への復元 | `cls:global-bijection`、BP / ELO / HIO | 同型類上の全単射。strict 自己同型群の一致は含めない |
| I8・最小解消・非 AS 反例 | `cla:incidence`, `cla:koszul-thread`, `cla:counterexample` | 本文に証明。有限二次 Koszul と無限 AS を区別 |
| I8 の92次元非AS成分 | `cmp:non-as-component`、flag模型と有理数上の接空間rank38 | 本文に証明、独立点検、再現計算。全点でC-support≤4。 |
| 固定第一関係の有限性 | `rec:schur-tangent`, `rec:finite-completions` | 末端Ext複体と接空間を同定。任意のRで有限開軌道、相対商は非分岐・準有限。N(R)は非有効な存在。 |
| 固定第二関係の有限性 | `rec:initial-schur-tangent`, `rec:finite-first-relations` | 始点(0,0)の複体(1,16,32,64)、階数(15,17)から第一netのSchur性と固定Sでの相対剛性。PGL4商はGr(14,21)上準有限非分岐。対称性不要。Schur(4,4)のEuler制限により第一netは自動的にθ半安定。MU/Jordanianの始点ブロックをQ上で直接検算。 |
| 逆向き射影fiberと量子化直線 | `rev:projective-mu`, `rev:open-at-most-one`, `rev:quantization-line` | MU全7 Borel型・全polystable分割を排除し、Petri17・orbit31でfiber Spec C。proper伝播とトーラス作用により全量子化直線の引戻しA1、Jordanian固定第二netの全AS一意も得る。 |
| 滑らかな古典側の全第一net候補の安定性 | `rev:smooth-two-factor-bound`, `rev:three-factor-smooth-bound`, `rev:smooth-first-stable` | 安定(2,2)因子rankκ≥12、安定(3,3)因子≥15から全厳密半安定分割を排除。二次元は直接特異点構成、三次元はconormal・定階数pencil・射影性・Chern characterの矛盾。全det N型を含む。本文証明を複数AIで独立点検し、三pencilの線型恒等式をQ上で確認。 |
| 点別完全性による幾何的第一関係の認識 | `rev:fiberwise-mukai-recognition`–`rev:geometric-open-gate` | h=hT2、中央fiber完全性、幾何的第一関係が同値。端束のdet/acyclic/生成性を証明してBKMの一意性を使い、RHomで元Nを回収。16-minorのproper像の補集合が開gate。AS⇒gateは次の剛性認識で証明。 |
| K3剛性による全域一意性・有限AS判定・族 | `rev:rigid-geometric-recognition`, `rev:constant-beta-all-as-unique`, `rev:classical-finite-as-gate`, `rev:constant-beta-family-isomorphism` | 全smooth定階数6βでExt²Λ(I0,P0)=0 ⇔ F_N剛性 ⇔ 全点中央完全性 ⇔ 幾何N ⇔ AS。K3上の剛cohomology、端Mukai vector、有限不良点の別切断での排除を複数AIで独立点検。始点商Q_in×T≅Tを任意base change込みで証明。全射影rank locusの非AS成分は別。 |
| MUのZariski局所分類と逆向き像 | `loc:a1-invariant-ideal`–`loc:reverse-zariski-image` | 古典77次元族のétale被覆とPGL2不変境界排除でI8のMU開近傍全幾何学的点を既知二族で覆う。逆像R[[102]]、被約成分111/104・交差102・接114。本文証明とAI独立点検。全域分類ではない。 |
| 既知全領域の開性と閉残余 | `loc:nonmu-classical-open`, `loc:known-locus-open`, `loc:residual-generic-reduction` | 非MU古典点のI8_redはsmooth77次元、実際の古典AS開近傍を持つ。K=全古典族∪Jordanian軌道は開。Y=W_in∩Wの閉残余の全幾何genericが非ASなら、一つの有限Serre段で全排除できるという条件付き同値。一般点判定と全成分同定は未完了。 |
| Jordanian境界の自己同型制限 | `loc:jordanian-boundary-symmetry` | 境界ASでdim HH¹≥2。両端Schurからstabilizer→PGL(B)単射。smooth第一quartic・第二septicはこの境界外。非可解な連結対称群は `uni:nonsolvable-recognition` でMUへ帰着。可解な高対称ASの排除は未完成。 |
| Jordanian境界のGaと非零判別式 | `loc:jordanian-boundary-nilpotent`–`loc:jordanian-boundary-dual-discriminants` | Gaの極限はB上J3またはJ2+J1。非零の判別式は同一点を通る直線積または所定の滑らかな二次因子型。両方非零で二次因子があれば双対的な三組に限り、連結stabilizerはBorelまたはPGL₂。 |
| Jordanian境界の滑らかな二重conicの認識 | `loc:jordanian-boundary-smooth-double` | 矢印の印付きconicと接線平方の極限を既知の量子化族のt→0と照合し、第一netの半安定商の分離性とMU固定fiber一意性を適用。第一detが滑らかな平方ならMU、第二detのLQ³型は排除。 |
| Jordanian境界の接線平方が支配する場合 | `loc:jordanian-boundary-tangent-dominant` | 第二L⁵Qは排除。第一L²Qなら第二netは不安定・det≡0。第一のS同値類は安定二次因子と同型一次因子二つ。反対側の一矢印だけが可逆な極限と半安定商を用いる。 |
| Jordanian L²Q のBorel第一net標準形 | `loc:jordanian-tangent-first-normal-form`, `loc:jordanian-tangent-block-test` | 転置を許せば分裂商の一型および非分裂商の一変数族。Ga持上げのJordan型と例外パラメータを決定し、不安定第二netの部分・商について小blockの階数式を得た。AS completionの有無は未判定。 |
| Jordanian L²Q の不安定第二netの小因子 | `loc:jordanian-tangent-no-three` | 第一netの向きを揃えると最小destabilizer (3,2)は縮約階数不足で排除。最大商(2,3)のBorel固定三形を分類し、第一netの型とパラメータでさらに制限。 |
| Jordanian L²Q の安定(3,4)と(4,4)不安定化指標 | `loc:jordanian-tangent-four-three-forms`, `loc:jordanian-tangent-four-four-pairs` | 安定Borel固定(3,4)は極大小行列式の共通因子次数により五形。c_-=c_+=4の場合はHom(V,U)=0と縮約階数10から二組だけ残る。命題 `loc:jordanian-tangent-four-four-excluded` で拡大族の非剛性または末端微分の階数≤26により二組とも排除。 |
| Jordanian L²Q の最大商による排除 | `loc:jordanian-tangent-maximal-quotient-petri` | 最大商のPetri階数は一般値で2または3。(5,5)と肥点型商を排除。(4,5)の残る二形では最大部分のEndは二次元、連結写像は恒等的に零。 `loc:jordanian-tangent-excluded` で最大商から最小部分へのHomにより残る二形を排除し、第一L²Q型を全排除。 |
| Jordanian 境界の三本以上の直線因子 | `loc:jordanian-boundary-many-lines` | 両判別式が非零直線積で、一方が三本以上の異なる直線を持てば、反対側は第一でM⁴またはM³M′、第二でM⁷またはM⁶M′。Mは多数側の共通交点の双対線。 |
| Jordanian 境界の階数三中心矢印 | `loc:jordanian-boundary-line-rank-three`, `loc:jordanian-boundary-line-rank-three-dual` | 第一側に三本以上あり中心矢印が階数三なら、単位成分はアフィン群で、第一四根は冪単群の固定方向を無限遠とする等差形。第二の非零直線積は七重直線。 |
| トーラスの可逆矢印と Jordanian 七重直線 | `loc:torus-invertible-distinguished-arrow`, `loc:jordanian-boundary-line-rank-three-singular` | 異なる重みの唯一の矢印が可逆なら、重み分解から非スカラー自己準同型が出る。第一に三本以上あり中心矢印が階数三なら第二detは恒等的に零。第二が共通交点の双対七重直線なら単位成分は二次元冪単群。 |
| 階数三の直線型の第二 pencil | `loc:jordanian-boundary-line-rank-three-pencil` | 第一の四根に対応する第二pencilの階数和は高々20。安定な第二netではpencil一般階数5または6。6なら左右最小指数一、四点で階数5、隣接連結写像は零。特異二因子の重み差1–3で正則因子の重みは二択。 |
| 安定階数六の第二pencilの全排除 | `loc:jordanian-boundary-line-pencil-rank-six-excluded` | 33重み配置のうち28は線形階数で矛盾、残る5は有理数上のGröbner基底が{1}。安定第二netのpencilは一般階数五に限る。 |
| 安定階数五の正則部分の必要性 | `loc:jordanian-boundary-line-pencil-regular-summand` | 正則部分なしの34配置を排除。22は線形矛盾、8はGa方程式のGröbner基底が{1}、残る4もdet(X+Z)=0を加えて基底{1}。正則部分は一次元、左右最小指数は(1,1)。 |
| 一次正則因子の根の制限 | `loc:jordanian-boundary-line-pencil-marked-roots` | 有限の非指定根は逆元変数を加えた31配置のイデアルが全て単位。無限遠は最後の配置で縮約階数22。根は0,1,2,3に限る。 |
| 階数三の直線型の安定第二netの排除 | `loc:jordanian-boundary-line-pencil-stable-excluded` | 指定根では19個の対角pivotを消去した残余が階数一。三つの隣接写像のうち高々一つが非零。372配置をGa方程式とdet(X+Z)=0で全排除。 |
| 階数三の直線型の不安定第二net | `loc:jordanian-boundary-line-small-stable-quotient`, `loc:jordanian-boundary-line-destabilizer-indices` | 最大安定商(2,3)の縮約階数七の三形から、Petri階数で二形を排除。転置した最小部分(3,2)と合わせ、指標は(3,4),(4,4),(4,5)に限る。 |
| 階数三の直線型の中央一次因子の排除 | `loc:jordanian-boundary-line-middle-one-excluded` | (4,5)では中央因子はx。Endから中央因子へのExt¹への合成は二次元以上への全射だが、中央因子のEndを経由するため矛盾。転置で(3,4)も排除。(4,4)だけが残る。 |
| 階数三の直線型の(4,4)安定商 | `loc:jordanian-boundary-line-four-four-pencil` | 一般階数三の縮約階数十候補はPetri階数8・6で排除。一般階数二の右指数二も階数11で排除。商は右指数一で、左指数と正則次元は((0,1),0)か((0,0),1)。双対も同様。 |
| 階数三の直線型の不安定第二netの全排除 | `loc:jordanian-boundary-line-four-four-excluded` | (4,4)の残る二形の重みと階数10を確定。各族で商のPetri階数は高々5で必要階数10に反する。第二netは厳密半安定に限る。 |
| 階数三の直線型の厳密半安定分割 | `loc:jordanian-boundary-line-semistable-partitions` | 二次安定因子なし。三次因子は縮約階数8の一型。サイズは六分割で、三分割では全一次因子xかつ階数加法。 |
| 階数三の直線型の3+3+1排除 | `loc:jordanian-boundary-line-repeated-three-excluded` | 階数17の三次因子同士の拡大は一型。xとの階数保存拡大の射影空間が四次元で末端剛性に反する。全分割で一次因子はx。 |
| 階数三の直線型の四次・五次因子の排除 | `loc:jordanian-boundary-line-four-five-factors-excluded` | 四次因子の左右指数と重みを検査し安定性に矛盾。5+1+1では正則部の重根の分裂を排除し、階数保存拡大が末端剛性に反する。3+1+1+1+1だけが残る。 |
| 階数三の直線型の全排除 | `loc:jordanian-boundary-line-rank-three-excluded` | 第一判別式が三本以上の直線を含み共通交点の矢印が階数三なら、最後の厳密半安定分割3+1+1+1+1も末端Petri階数≤42。AS境界点なし。 |
| 四直線と二直線のJordanian境界 | `loc:jordanian-boundary-four-lines-two-lines-normal-form`, `loc:jordanian-boundary-four-lines-two-lines-second-weights` | 第一は固有値±1,±ρ（ρ=7,2,13/11）、中心矢印は連結な二群間または(1,2,1)型。第二の階数6矢印の核・余核は同重み、全重みは高々七。 |
| 四直線と二直線の第二netの巡回性 | `loc:jordanian-boundary-four-lines-two-lines-cyclic` | 転置を許せば第二は六次元次数付き代数の左正則加群と商zの拡大。六次部分の縮約階数16。次数一が一次元ならY=J₆、Z=−dᵢJ₆の四比。 |
| 四直線と二直線の一生成元型の排除 | `loc:jordanian-boundary-four-lines-two-lines-monogenic-excluded` | 600候補のうち144は縮約階数21、他は末端Petri階数≤38。完全支持の一変数族では有理函数体から全階数20特殊値に上界が及ぶ。 |
| 四直線と二直線のJordanian AS境界の全排除 | `loc:jordanian-boundary-four-lines-two-lines-excluded` | 二生成元型のHilbert函数は三種。縮約階数20の重み別配分43通りは全て重み一のPetri単射性に反する。 |
| 滑らかな古典的第二net全体でのAS存在 | `rev:constant-beta-existence`、KuzFano09 Theorem4.1、Polishchuk11 §1(1.1) | 元のβを積に持つ(E2,U,Q*,O)を全smooth定階数6βに構成。étale局所族からGIT切断を得る。存在の幾何入力は既知で、全域一意性と始点商の同型はK3剛性認識による。 |
| 候補数の一様上界と有限認識の特徴付け | `rec:uniform-candidate-count`, `rec:constructibility-equivalence`, `rec:algebraic-cover-criterion` | 準有限性から候補数は一様有界。AS locusの構成可能性・開性・一様有限判定が同値。全代数族被覆を証明すれば有限判定の存在が従う。一般代数幾何からの帰結、成立そのもの・有効上界は未証明。 |
| MU第一関係の全AS completion | `mug:global-uniqueness` | 同変性を仮定しない大域的一意性。SL2を強制する手証明、整数fusion225組の独立検算。 |
| Jordanian第一関係の全AS completion | `juc:uniqueness`, `juc:relative-untwist`, `juc:decorated-tangent` | Ga持上げと相対逆twistで通常Schur・相対剛性を保存。全fiber一意性を独立監査、行列恒等式はQで検算。 |
| 相対逆twistの一般原理 | `juc:general-untwist` | 任意次元のsolvable pairでSchur・相対剛性の候補空間がPGL(C)同変scheme同型。冪零liftの存在・一意性・正則性を独立点検。任意数値型のAS性保存は含めない。 |
| 量子化直線上の族の一意性 | `juc:line-trivialization` | 非分岐商のsectionと全閉fiber一意性から商A1、torsor A1×PGL7。第一関係とparameterのframingを残す。 |
| Jordanianの明示標準形 | `jor:regular-normal-form`, `jor:regular-incidence` | Schur候補の正規化、定数20minor、六つの逐次一次式、残余gauge軌道をQ上で再現。 |
| トーラス同変completionの一意性 | `tor:chart-classification`、木による正規化と六変数ideal | 指定した非消滅chart全域の分類。21-minor idealとのscheme上の一致も点検。 |
| 4-jet・接錐・nilradicalの有限長構造 | `jet:finite-determinacy`, `jet:hilbert-samuel`, `jet:nilradical-length` | 任意の高次係数へのfiltered証明を独立監査。N²長さ699、最大有限長部分779、接錐は純Cartan。必要な有限階数を再実行。 |
| 低次検査を通る非AS例 | `def:only-three-dimensions`, `def:concise-counterexample` | defect一を三次元組へ制限。明示例は全三次まで通るが第四の四次overlapで失敗。 |
| 可換枝の長さ4とnilradical指数3 | `sq:normal-cartan`, `sq:punctured-square-zero`, `nil:mu-index-three` | 本文に証明、独立点検。1155×1755整数行列の非零minor411 mod1009を再実行。 |
| 古典的認識の境界 | `cnb:apolar`, `cnb:symmetric-boundary`, `cnb:node`, `cnb:singular-conormal-rank`, `cnb:degenerate-hessian` | 定階数6の特異点ではconormal次元1、Jacobian rank8、局所hypersurface。Hessian rank3の具体例も得て、全特異点nodeという近道を排除。証明とQ上の検算。全AS排除・孤立性・高次局所型とは区別。 |
| apolar全Betti表とcanonical開部分 | `apo:betti`, `apo:s29-betti`, `apo:canonical-open` | Koszul/symmetrizer同定と密度による階数上界を証明・独立点検。30記号の恒等式と4つのnetを厳密検算。 |
| apolar束の有限認識と二境界 | `apo:finite-bundle-gate`, `apo:bundle-boundary-components` | s=t=0上でP6非消滅とrank≤2形式の不存在に同値。証明と独立例を点検・Q上で検算。AS成分数ではない。 |
| canonical束境界の非AS性 | `apo:pfaffian-non-as`, `apo:d2-non-as`, `apo:canonical-bundle-necessary` | s=t=0・canonical exact-rank locusでD6の全点に末端Ext²≥3、D2の全点に≥1。支配族の関数体上のPetri rank47/49と閉条件で全域排除。canonical AS⇒束条件。別completionの排除は含まない。 |
| Faenzi比較とTor積の自動定階数 | `fex:comparison`, `fex:exactness`, `atr:constant-rank` | 束条件からη全射、全非零Tor form rank6、rankℓ2=14、Faenzi列完全、θ安定を証明・独立点検。pencil積rank≥34が核心。さらに滑らかさからcanonicalなAS性を認識（`geo:canonical-AS`）。全AS分類は未完成。 |
| 88次元Frobenius・非Koszulの二次双対 | `apo:non-as-boundary`, `apo:frobenius-overlaps`, `apo:frobenius-not-koszul` | 全4次overlap・Schur性を通るが末端Ext²=14。全高次消滅と完全対は本文の証明、基礎階数はQで再現。別のAS completionは未排除。 |
| 射影的MU fiberと古典側の一般一意性 | `cpp:alternating-stable`, `bfb:projective-mu`, `cpp:classical-open-uniqueness` | 全Borel固定点排除とMU点の局所環から射影的fiberはSpec C。束条件・滑らかさのcanonical AS切断とproper性で、MUを含む開集合の全半安定completionはcanonical。第二netの全AS半安定性は未解決。 |
| 不安定候補の端因子とその幾何 | `ep:four-types`, `ep:four-point-recognition`, `ep:four-classical-open`, `ptd:three-two-determinantal` | MUのD3は既知Jacobian二重twisted cubic、D4は点評価によりMU三様体。D4の認識はproper性・source平坦性で古典開へ伝播し、全端因子対の非零Homから(4,3)/(3,4)型のSchur拡大を排除。族のline twistも明示。 |
| 滑らかな判別曲線と最小端因子 | `net:smooth-theta-recognition`, `net:right-kernel-curve`, `ptd:smooth-quartic-endpoint` | 一般4×4 netのdetが滑らかならD3(N)≅Cを非被約基底上の相互復元で証明。対称性は仮定しない。BeauvilleのL、L²=ω、左右の次数6埋込みを比較。非対称の厳密例はκrank7・接次元1。 |
| 第二netの階数と半安定性 | `cpp:corank-one-semistable`, `cpp:unstable-rank-drop` | 可逆成分ありなら半安定。任意の奇数次元で全点corank1なら交代性なしで安定。七次元不安定候補はdet β≡0かつrank≤5への落ち込みを持つ。Jordanianの可逆成分をQ上で確認。 |
| 定階数六の外の判別七次曲線 | [completion_extensions.md](completion_extensions.md) §11 | 既知Jordanianのdetは直線と三conicの積。滑らかなdet βを持つ別の固定βでは二次元の非AS polystable族があり、指定点のκrank20・Petri rank17・End次元3を厳密検算。射影rank条件だけからの排除の障害であり、新しいAS対象ではない。 |
| 第一の旗曲線の次数公式 | `sep:first-flag-sweep-degree` | 第一が安定、縮約階数≤20、第二判別が非零で一次・二次因子なし。左核 incidence の曲線上で長さ三の退化族の押出し次数は4m−3d。 |
| 整七次と安定第一の排除、滑らかな七次の全排除 | `sep:integral-septic-stable-excluded`, `sep:smooth-septic-excluded` | 整七次では安定第一の縮約階数≥21。滑らかな場合は全厳密半安定分割の排除と合わせて完了。以下の小旗の個別制約も保持。 |
| 可約な3+4と整七次の中間制約 | `sep:septic-three-four-sweep`, `sep:integral-septic-linear-factor` | 3+4 で安定第一の次数4または12の各押出しは一方の成分のみ。整七次に必要な一次因子は次の定理で排除。 |
| 核直線で割る商と一次商の排除 | `sep:kernel-line-quotient-varies`, `sep:stable-second-no-linear-end` | 第二が安定なら、第一の一次の部分・商は判別型を問わず存在しない。余階数二での商の変動と余階数六での一列変形を使う。 |
| 安定第二での分割と整七次の全排除 | `sep:stable-second-first-partition`, `sep:integral-septic-excluded` | 厳密半安定第一は2+2のみ。非零で一次・二次因子のない第二判別ではこれも排除。次数公式と合わせ整七次は全排除。 |
| 既約三次と既約四次の拡大 | `sep:strict-beta-quotient-varies`, `sep:strict-beta-first-stable` | 厳密半安定第二でも両端検査から第一が安定。一次商からの核直線が正方部分に入る場合は二つの拡大空間を比較する。 |
| 両側の鉛筆と三次成分の排除 | `sep:two-pencil-flags`–`sep:only-quartic-sweep` | 第一全点階数三以上なら三旗の閉埋め込みと三角形の障害、接線の残余点の次数により三次を排除。第二は Schur とする。 |
| 固定退化点と第一評価 | `sep:fixed-flag-point`, `sep:three-four-first-corank`, `sep:three-four-integral-first` | 第一判別式非零で階数二以下を排除。3+4のASでは第一は整四次で全点余階数一、四次の三重被覆。第二の安定因子が3,4なら縮約核次元は3,5で連結零。 |
| 3+4での滑らかな第一の排除 | `sep:quartic-sweep-triples`–`sep:quartic-sweep-stable-excluded` | 三点対応の中辺と両射影に共通の線束により四次側の核双対の次数は6,10。10は三次側の Euler 標数と評価束、6は転置との分裂で排除。特異な整四次は未解決。 |
| smooth septicの小さい半安定分割 | `sep:rank-eight-normal-form`–`sep:small-partitions-excluded` | 安定二次因子のκrank≥8、等号の両巡回標準形から一次因子との階数保存拡大が両方向で零。1⁴とSchurな2+1+1を全排除。Γ Ext¹=kerμと反復拡大でp=qも扱う。2+2の排除は下の定理を参照。安定N4は未解決。 |
| smooth septicの3+1始点必要条件 | `sep:three-one-initial` | 一次因子は曲線上、安定三次因子はκrank14。各拡大方向のμ（3→7）はrank2で、曲線上のrank≤2退化スキームの被約孤立点が必要。末端での全排除は次の定理を参照。 |
| smooth septicの3+1における特異三次因子の排除と商net | `sep:singular-three-excluded`, `sep:three-one-quotient-net` | det T≡0の安定三次因子は交代標準形となり、κrank≥15。残るrank14ではμのrank≤2退化スキームは(6,5)商netのκrank≤10と同じ。逆方向は転置で計算。 |
| smooth septicの3+1全排除 | `sep:three-one-terminal-excluded` | 始点条件下で第二netを(6,5)から(1,2)への拡大と見て変形する。固定第一netで階数20を保つ接空間に基底変更を除いて次元≥2が残り、末端剛性に反する。 |
| 部分表現による末端階数制限と smooth septic の2+2 | `sep:terminal-filtration-bound`, `sep:two-two-terminal-ranks` | 核の部分空間から商因子の余核への合成は恒等的に零。末端階数50から2+2の因子縮約階数は(8,12)に限り、拡大は階数加法的かつ非分裂。階数八因子の巡回形からβは対称化可能。全排除は下の定理を参照。 |
| smooth septic の2+2の小行列検査 | `sep:two-two-polynomial-reduction`, `sep:two-two-terminal-slice` | 階数12因子は多項式除法による4×4行列の階数2にスキームとして同値。固定第一netで末端変形を(m,ℓ)の十四変数へ落とす。階数保存拡大の全排除は下の定理を参照。 |
| smooth septicの2+2全排除と第一netの安定性 | `sep:two-two-excluded` | conicの共通点を避ける基底選択によりmとdet Pを互いに素にする。核からℓへの同型を使って階数保存拡大の分裂を両方向で証明。全厳密半安定分割を両端検査で排除。 |
| smooth septicの安定N4における低階数条件 | `sep:stable-four-low-rank` | κrank20なら矢印の非自明な線型結合はrank≥2。κの核と余核双対に階数一テンソルはない。階数二テンソルでは両支持が(2,3)部分netを与え、第二net側の階数低下は判別七次曲線上の長さ三の非共線スキーム。 |
| smooth septicの(2,3)部分netの例外locus | `sep:two-three-exceptional-locus`–`sep:two-three-geometric-converse` | 基底付きβの空間で余次元二・閉・既約、一般点では部分netがスキームとして一意。二組以上を持つ点の閉包は余次元四以上。長さ三の非共線スキームが核直線写像で支持直線に入ることと同値。一般βでは任意の安定N4で核・余核双対のrank≤2がない。 |
| smooth septicの安定N4の階数三核による復元 | `sep:rank-three-reconstruction`, `sep:rank-three-generic-flag` | βに(2,3)・(3,4)部分netがなければ、核の階数三テンソルは次元≥3の(3,5)支持旗族を与え、支持から第一側(3,4)部分netを復元する。一般旗ではκrank20かつ拡大写像単射のため、候補の全支持が例外旗に入る。 |
| smooth septicの復元部分netの階数三値と階数低下点 | `sep:rank-three-hom-bound`, `sep:rank-three-extension-at-drop` | κの核・余核は(3,5)部分netからβへのKronecker Hom・Ext¹。非零射はすべて単射でHom次元≤3、ゆえにr∈{18,19,20}。部分netの階数低下点があればr=20で、階数保存拡大は各点pでe♯(p⊗d)∈Cp。 |
| 一般smooth septicの排除 | `sep:rank-three-double-embedding`, `sep:generic-septic-excluded` | 二重埋め込みの旗は次元≤142、第二net像は次元≤141。超平面縮約のChern類から候補は階数≤19の旗を持つ。二つの部分net例外と二重埋め込み例外の閉包を除けばAS対象はない。 |
| 一般域を外れるsmooth septic候補の超平面退化 | `sep:septic-hyperplane-degeneracy` | (2,3)・(3,4)部分netがない範囲でr≤19の旗が固定βに次元≥2あるため候補像は余次元≥7。退化が曲面以上かrank5点ありなら余次元≥8。他の場合、退化は次数28・算術種数85の局所完全交叉曲線で、階数三テンソルはそのblow-up。 |
| smooth septicの(3,4)例外の一般点の排除 | `sep:three-four-locus`, `sep:generic-three-four-excluded` | (3,4)例外は既約次元144で一般の旗は一意。(2,3)例外との交叉は次元≤143。一意旗の支持に退化核を収められず、別の(3,5)支持の二重埋め込みの像は次元≤141。 |
| smooth septicの(2,3)例外の一般点と全候補像の余次元 | `sep:generic-two-three-excluded`, `sep:septic-as-codim-four` | 一意の(2,3)旗に対応する階数二核pencilは超平面退化を尽くせない。別の階数三支持の二重埋め込みの像は次元≤143。第二netAS候補像の閉包は余次元≥4。強化は下の定理を参照。 |
| 滑らかな七次判別曲線上の候補像の余次元七 | `sep:positive-flag-fibers`, `sep:septic-as-codim-seven` | 小さい旗が正次元動く第二net像は次元≤140。有限の場合は階数低下旗のfiberが次元≥2で、二重埋め込みのtorsionに対する安定性から旗像全体が次元≤142。 |
| 小さい旗が有限な範囲での余次元八 | `sep:septic-finite-flags-codim-eight` | 次元178の二重埋め込み三型で、固定第二netの接行列の階数120を厳密演算で証明。fiber次元≥38の像は次元≤139。正次元の旗の評価は次行。 |
| 滑らかな七次判別曲線の候補像の余次元八 | `sep:septic-as-codim-eight` | 正次元の(2,3)旗では両方の接空間が非零な二旗付きデータが次元≤141、旗の選択は次元≥2。従って候補の第二net像は全体で次元≤139。 |
| 核曲線の一点を通る(2,3)旗の有限性 | `sep:septic-finite-flags-through-point` | 核直線は次数21の閉埋め込みを与える。一点からの射影の次数2は余核直線束の非効果性、次数4は平面七次曲線のgonalityに反する。旗空間は高々曲線で、正次元成分の一般の二旗の始点は互いに素。 |
| 正次元の小旗を持つ例外の余次元九 | `sep:moving-two-three-codim-nine`, `sep:moving-small-flags-codim-nine` | 正次元の(2,3)・(3,4)旗はいずれも第二net像の次元≤138。(2,3)で一般の二つのtargetが互いに素なら次元≤136。候補像の次元139の成分では一般に両方の旗が有限。 |
| 滑らかな七次判別曲線の全候補像の余次元九 | `sep:septic-as-codim-nine` | 最大次元三型の階数低下を避ける射影直線と、次元177の型の最大階数の点を検算。固定第二netの接空間が38次元以上のデータは次元≤176、候補像は全体で次元≤138。 |
| 固定復元部分からの拡大の孤立性と始点検査 | `sep:septic-extension-initial-gate` | Hom(U,N)は包含の一次元。始点合格なら固定Uでの射影拡大類は定階数層の被約孤立点。r<20なら拡大行列写像は単射、r=20ならその核は拡大類の直線。全始点検査は孤立性と固定βでの制限変位像が三次元であることに同値。 |
| 第一判別式が恒等零となる組成因子と第二の階数低下 | `rec:first-net-zero-determinant`, `sep:zero-first-determinant-second-drop` | 安定四次では恒等零を排除。半安定四次の恒等零は標準三次交代因子と一次因子の場合だけ。始点を満たすなら第二netに階数≤5の評価が必要。 |
| 第一恒等零・第二被約なら共点の直線因子が二つ以上 | `sep:skew-three-one-regular-second`, `sep:zero-first-reduced-second-line` | 可逆評価を持つ第二netに対し交代三次＋一次の拡大は二次以下の多項式Pで表される。縮約残余は交換子とP(Y)で決まる。両端条件は一次因子の点を通る二つの相異なる直線因子を強制し、既約な第二判別式を排除。 |
| 第一恒等零・第二非零なら第二の台は共点二直線以下 | `sep:zero-first-pencil-two-lines` | Bのスカラー変形とPの根を固定するメビウス変形は縮約階数を保つ。末端有限性により第二判別式はdet(yI+zY)、Yの固有値はPの根のみ。Yは次数零、Bは次数一の整数次数付けを持つ。被約な第二判別式は全排除。 |
| 第一恒等零・第二非零での持上げと非半単純性 | `sep:zero-first-pencil-shear` | Y+tBが階数を保つため次数一のHで[H,Y]=B、[H,B]=0。Yが半単純ならB²=0・rank B=3で一次元直和因子が生じ矛盾。次数空間は高々五、一固有値なら高々四。 |
| 第一恒等零・第二非零での両端次数空間 | `sep:zero-first-pencil-extreme-grades` | 両端のスペクトルの交叉は平方零自己準同型を与えるので単一固有値型を排除。最終縮約ブロックは非全射で、二次数型では跡を動かす階数保存変形が生じる。残る次数空間は3–5個、五個なら次元は順序を除き(2,2,1,1,1)。 |
| 第一恒等零・第二非零の全排除 | `sep:zero-first-regular-second-excluded` | 縮約残余の核・余核を次数差ごとに分け、基底変位を除いた末端接条件の次元不等式を得る。3–5次数の全144配分で不等式が破れ、第一判別式が恒等零の候補は第二も恒等零に限られる。 |
| 両判別式が恒等零の場合の第二netの階数制限 | `sep:both-zero-second-rank-four` | 第二半安定なら一次因子の評価点で階数≤4。一般階数六ならどこかに階数≤4。一般階数五かつ一次因子の点の階数五なら不安定で、転置を許せば最小destabilizerは(4,3)か(5,4)、一般核は二次元。 |
| Schur第二netの一般階数四・五と指定点 | `sep:schur-rank-five-kernel-support`, `sep:both-zero-rank-five-at-p-excluded` | Schurなら一般階数≥4。一般階数四・五では一般の両核の矢印像の次元が核より大きい。交代因子の縮約階数≥16となり、両判別式零の指定点の階数は≤4。 |
| Schur第二netの一般階数四の排除と五の場合の指定点 | `sep:schur-rank-four-excluded`, `sep:rank-five-one-dimensional-characters`, `sep:both-zero-rank-five-at-p-three` | 一般階数は五以上。一般階数五では左右の核の像次元の和は七以上、半安定なら八。両判別式零では一次因子の評価点の階数は≤3、第二半安定なら≤2。 |
| 両判別式零・一般階数五の等号条件 | `sep:both-zero-rank-five-equality` | 指定点は階数3、交代因子の縮約は17、第二は不安定。核像の次元を(3,4)と取る向きで指定点の核の右最小指数2または3が最小不安定化部分を与え、第一の一次元因子は部分、交代因子は商。 |
| 第一恒等零での一般階数五の全排除 | `sep:both-zero-rank-five-excluded`, `sep:both-zero-rank-six-at-p-five` | 右最小指数3では縮約核が大きすぎ、2では核が最小不安定化部分で尽きる。階数保存拡大が一つあれば全拡大が階数保存となり始点有限性に反する。第二は恒等零・一般階数6で、指定点は階数≤5。 |
| 指定点が階数五の最小不安定化部分 | `sep:both-zero-rank-six-at-p-five-minimal` | 指定点の階数が五なら，同時転置後の最小不安定化部分は右最小 block（指数2・3・4）で，一般核の直線束の中心における矢印は零。指数4なら一次因子は商で，正規化した拡大列の係数 a は零。 |
| 指定点階数五の指数4排除 | `sep:both-zero-rank-six-at-p-five-index-four` | 指数4を全排除。一次因子が商の場合，安定商で解いた連結写像を持ち上げると，二次元の拡大空間を経由する写像が三次元の余核に全射となり矛盾する。 |
| 指定点階数五の指数2排除と指数3の必要条件 | `sep:both-zero-rank-six-at-p-five-index-two` | 商の縮約核次元は 4−e で，縮約階数は部分と商で加法的。指数2は非分裂の階数保存拡大がなく排除。指数3では商を固定すると第二拡大は高々一つ。一次因子が商なら a=0 かつ指定点の商核の全矢印像は一次元，部分なら商縮約核の生成テンソルの階数は二以上。 |
| 指定点階数五の一次因子の向き | `sep:both-zero-rank-six-at-p-five-character-quotient` | 指数3で一次因子が商なら，第二の最大不安定化商を動かして同じ第一 net と縮約階数20を保てる。末端有限性に反するので一次因子は部分。 |
| 第一恒等零で指定点階数は高々四 | `sep:both-zero-rank-six-at-p-four` | 指数3で一次因子が部分の場合，商縮約核の生成テンソルが階数2なら始点有限性，階数3なら末端有限性に反する。指定点階数5を全排除し，両判別式零では指定点階数≤4。 |
| 一般右核像が一次元の低階数指定点 | `sep:both-zero-rank-six-index-four-general`, `sep:both-zero-rank-six-pencil-orientation` | 一般右核の全矢印像が一次元なら右最小指数4は指定点階数によらず排除。残る指数2・3では，指定点が中心外で一次因子が部分なら指数2・指定点階数4，中心で一次因子が部分なら商の指定点階数≥2，商ならその縮約核次元<4−e。指定点階数0は Schur 性で排除。 |
| 指定点と一般右核の中心の一致を排除 | `sep:both-zero-rank-six-pencil-center-excluded` | 右最小指数2・3では指定点と一般右核の直線束の中心は一致しない。中心で Schur 性は e·rank V(p)≥6 を強制し，指数2・3の評価階数を固定する。一次因子の向きと商縮約核により分裂または両端有限性に反する。 |
| 一般右核像一次元では一次因子は商 | `sep:both-zero-rank-six-pencil-first-character-quotient` | 一般右核像が一次元の向きでは第一の一次因子は商に限る。右最小指数と指定点階数は (2,3),(2,4),(3,4)。部分の場合，商の縮約核の持ち上がる直線を固定すると，始点有限性または固定第一関係の有限性に反する。 |
| 指数2での商の縮約核と自己準同型 | `sep:both-zero-rank-six-pencil-index-two-contraction` | 指数2では商の縮約核次元と第二拡大の連結写像階数の組は (1,0),(1,1),(2,1)。商の自己準同型次元は連結写像階数に1を加えた値。(1,1) は指定点階数3に限る。連結写像が全射なら第一拡大の階数は商だけで決まる。 |
| 指数2での第一拡大係数の非消滅 | `sep:both-zero-rank-six-pencil-index-two-nonzero-a` | 指数2では第一拡大係数 a は非零。a=0 なら商の二矢印の共通核と像から自己準同型次元が3以上となり矛盾。指定点階数4は (k,d)=(2,1) に限る。 |
| 指数2・商縮約核2の作用素表示 | `sep:both-zero-rank-six-pencil-two-operator-graph` | 指数2・商縮約核次元2では商は五次元終点の二作用素と超平面で表され，交換子は超平面を殺す。第一連結写像の階数は指定点核上の二次多項式の階数。商Endは恒等と像が超平面内の階数1の作用素で張られる。 |
| 指数2・商縮約核2の固有値制約 | `sep:both-zero-rank-six-pencil-two-spectrum` | 指数2・商縮約核次元2では P が冪零。指定点の商核を殺す任意の多項式作用素 g(Q) も冪零で，指定点階数4では Q の固有値は第一拡大の二次式の根に限る。固定第一関係の有限性と P の変形による。 |
| 指数2・指定点階数4の作用素分岐 | `sep:both-zero-rank-six-pencil-two-rank-four-structure` | 指数2・指定点階数4で指定点の商核 D の Q 生成空間の最小多項式は第一拡大の二次式。D が Q 不変なら生成空間は二次元，そうでなければ三次元の ker P に等しく P,Q は可換。二次式の根が相異なる場合は生成空間が全固有空間の和であり，三次元可換分岐は同時共役不変量の変形で排除。残る二次元分岐では Jordan block は二個で，交換子は階数一。 |
| 指数2・指定点階数4は重根 | `sep:both-zero-rank-six-pencil-two-rank-four-repeated` | 指数2・指定点階数4では第一拡大の二次式は重根を持ち，Q の Jordan block は二つ以上。長い単一 block 上の P の変形が，Q と超平面を保つ同時共役では吸収できないことによる。 |
| 指数2・指定点階数4の重根 Jordan 型 | `sep:both-zero-rank-six-pencil-two-repeated-jordan-types` | 指数2・指定点階数4の重根では，指定点の商核が不変なら Jordan 型 (4,1) で商核は長短鎖を結ぶ形。不変でなければ (3,2) で生成空間は一方の鎖の高さ二以下と他方の底からなる二形。 |
| 右最小指数2では指定点階数4を全排除 | `sep:both-zero-rank-six-pencil-two-rank-four-excluded` | 一般右核像が一次元で右最小指数2なら指定点階数3のみ。階数4の残る (3,2) の二配置と (4,1) を同時共役不変量の変形と固定第一関係の有限性で全排除。 |
| 指数2・指定点階数3の作用素表示 | `sep:both-zero-rank-six-pencil-two-rank-three-graph` | 指数2・指定点階数3・商縮約核2では P は階数1で Q と可換。Q の商核上の三次元成分 A と対角係数 α の固有値は第一拡大の二次式 F の根で，rank F(A)=1。 |
| 指数2・指定点階数3で商縮約核は一次元 | `sep:both-zero-rank-six-pencil-two-rank-three-kernel-one` | 指数2・指定点階数3では商縮約核は一次元。核二次元の作用素表示で第一関係を固定した変形が商の同型不変量を変え，末端有限性に反する。 |
| 一般右核像一次元で指数2を全排除 | `sep:both-zero-rank-six-pencil-index-two-excluded` | 指数2・指定点階数3の商は第一拡大の二次式に応じ二標準形，第二拡大も一意。両標準形の縮約階数20で始点Petri階数8のため全排除。一般右核像一次元なら指数3・指定点階数4のみ。 |
| 右最小指数3の商縮約の二分岐 | `sep:both-zero-rank-six-pencil-index-three-quotient` | 指数3・指定点階数4の商では，中心矢印 Y が単射なら商縮約核は一次元で a≠0，第一拡大の必要条件は三次元行列 M 上の二式。Y が単射でなければ核は一次元で，縮約の第一・第二成分の同時核はそのベクトルから来る二次元。 |
| 右最小指数3の商の中心矢印は非単射 | `sep:both-zero-rank-six-pencil-index-three-center-noninjective` | 指数3・指定点階数4では商の中心矢印が非単射で，核は一次元。単射なら第一連結条件が第二拡大を分裂させる。非単射では第二拡大空間は E_Yw により三次元終点と同型。a≠0 なら (2,3) 安定商の縮約単射性に反するので a=0。 |
| 第一恒等零では一般左右核像ともに二次元 | `sep:both-zero-rank-six-kernel-images-at-least-two`, `sep:both-zero-rank-six-contraction-at-least-sixteen` | 第一恒等零なら第二の一般左右核の全矢印像の和はともに二次元。最後の指数3では第二拡大への自己準同型の作用がスカラーなので商は Schur。第一連結条件から独立な自己準同型が得られて矛盾。交代縮約階数≥16で，指定点階数4なら等号かつ第一連結写像零。 |
| 両核像二次元の五次余項と多項式ペアリング | `sep:both-zero-rank-six-five-dimensional-reduction`, `sep:both-zero-rank-six-polynomial-kernel-pairing` | 両核像二次元では交代縮約階数は16に五次正方余項の階数を加えた値。指定点階数4では余項が零で，二核の像のペアリングも零。多項式核のペアリングは係数行列式と対角で消える双斉次式の積となる。 |
| 指定点階数4・一次核の不安定化旗 | `sep:both-zero-rank-six-rank-four-linear-kernel` | 指定点階数4で右核一次なら最小部分は交代 net の (3,2) 商，第二商 (4,5) の交代縮約は階数10，拡大空間は二次元。部分の指定矢印が全射で第一の一次因子が商なら商Endは二次元。左右核とも一次なら最大商は双対 (2,3)，中間 (2,2) の残り二矢印は可換。 |
| 一次右核の指定矢印と商End | `sep:both-zero-rank-six-linear-kernel-evaluation` | rank4・一次右核で最小部分の指定矢印が全射なら，第一因子の両向きで商Endは二次元。商は (1,1)+(3,4) の直和または冪零自己準同型の像 (1,1)。指定矢印が階数一なら商評価階数と評価連結階数は (3,0),(2,1)，部分向きの (3,0) では第一拡大類は [1:0:0]。 |
| 両一次核の外側指定評価の制約 | `sep:both-zero-rank-six-both-linear-distinguished-outer-ranks` | 指定点階数4で左右核とも一次なら，外側 (3,2),(2,3) の指定評価は同時に階数2にならない。両方2なら中間は (0,I,A)，第一連結条件は aI+bA+cA²=0。中央因子を固定した四次元拡大族が固定第一関係の有限性に反する。 |
| 両一次核の混合外側評価を排除 | `sep:both-zero-rank-six-both-linear-mixed-outer-ranks` | 指定点階数4で左右核とも一次なら，外側二因子の指定評価は双方階数1。混合 (2,1) は中央階数0で末端有限性，中央階数1で始点有限性または二条件を課した拡大族の末端有限性に反する。 |
| 両一次核の三因子の指定評価は全て階数1 | `sep:both-zero-rank-six-both-linear-middle-singular` | 指定点階数4・両一次核では中央を含む三因子の指定評価がすべて階数1。中央階数2なら第二商が分裂，階数0なら固定第一関係の有限性に反する。第一の一次因子が商なら中央から最小部分への評価連結だけが非零で，第一拡大は [1:0:0] に限る。 |
| 指定点階数4・両一次核を全排除 | `sep:both-zero-rank-six-rank-four-both-linear-excluded` | 指定点階数4では第二の左右核がともに一次式となる候補を全排除。中央の核直線上の作用が非零なら第二商の拡大が分裂し，零なら固定第一関係の有限性に反する。 |
| 指定点を通る束と核空間の制約 | `sep:both-zero-rank-four-pencil-base-orders`、`sep:both-zero-rank-four-kernel-span-reduction` | 指定点での核生成元の位数を差し引くと束の最小指数を得る。階数4で左右に基点がなければ次数和≤4。核の組合せが恒等零なら左右の張る次元和≤8。両二次で非零なら誘導評価は一点で階数3，その外で階数4。 |
| 両二次核の双対式は零 | `sep:both-zero-rank-four-quadratic-pairing-zero` | 指定点階数4で左右の原始核がともに二次式なら双対式は零。非零なら五次ブロックの交代縮約は階数14で，外側の一次関係式を加えると階数15。全縮約の階数16と共通左右核の消滅は両立しない。 |
| 最小の核張りと両二次の外側評価 | `sep:both-zero-minimal-kernel-span`、`sep:both-zero-rank-four-quadratic-three-three-outer` | 次数aの原始核がa+1次元を張れば部分は(a+1,a)でSchur。a=2なら縮約は全射。指定点階数4で両二次核が各三次元を張れば，中間は可換(2,2)で，外側指定評価には階数1が必要。 |
| 両二次の混合外側評価での第一連結 | `sep:both-zero-rank-four-quadratic-mixed-outer`、`sep:both-zero-rank-four-quadratic-mixed-transverse` | 張り(3,3)、外側(2,1)なら中央階数1で，第一の一次因子は商。商側の二矢印が余核で独立なら第一拡大類は [-d:-e:1] で，第二拡大への線形式を得て全排除する。 |
| 両二次核が三次元ずつを張る場合は外側評価が双方階数1 | `sep:both-zero-rank-four-quadratic-mixed-excluded` | 混合型の従属像では中央の核直線上の固有値により第二商が分裂するか，第一関係を固定して中央因子を動かせる。従って混合型を転置も含めて全排除。 |
| 両二次核の最小旗の三因子評価は階数1 | `sep:both-zero-rank-four-quadratic-middle-singular` | 中央評価の階数0と2を排除。第一の一次因子を商に取ると指定点で中央から最小部分への連結だけが非零。 |
| 両二次核の張り(3,3)を全排除 | `sep:schur-net-evaluation-ext-bound`、`sep:both-zero-rank-four-quadratic-three-three-excluded`、`sep:both-zero-rank-four-quadratic-saturated-spans` | 外側の同時階数低下は評価拡大全射とEuler形式によりSchur性に反する。残る張りは転置を除き(3,4),(3,5),(4,4)。和が8なら部分・商の縮約階数は2u,2wで，(3,5)では指定評価の階数は部分1、商2または3。 |
| 両二次核の張り(3,5)の商標準形 | `sep:both-zero-rank-four-quadratic-three-five-quotient` | 商の右双対核が張る二次式超平面の消滅子を階数1または2に限定し，商と階数低下直線を表示。階数2では直線上の二点，階数1では核の基点で商評価の階数2。 |
| 両二次の張り(3,5)では第一の一次因子が部分、商評価が階数3 | `sep:both-zero-rank-four-quadratic-three-five-orientation` | 他の向きと商指定階数2では，商を固定して部分を動かせるため固定第一関係の有限性に反する。残る第一拡大行を商へ射影すると階数二型で c=0，階数一型で a=0。 |
| 両二次核の張り(3,5)を全排除 | `sep:both-zero-rank-four-quadratic-three-five-excluded` | 評価を保つ第二拡大空間は一次元で，非分裂なら残余線形式の全消滅が必要。商の縮約核から原始性または第一拡大類の非零性に反する。残る張りは転置を除き (3,4),(4,4)。 |
| 四次元を張る二次核側の標準形 | `sep:both-zero-rank-four-quadratic-four-span-forms` | 四次元側は(4,3)の部分またはその双対商で，縮約階数8。二次核の基点は二点または長さ二の非被約スキームに限られる。(3,4)では中央(1,1)を持つ。 |
| 両二次核の張り(3,4),(4,4)の指定評価 | `sep:both-zero-rank-four-quadratic-three-four-evaluation`、`sep:both-zero-rank-four-quadratic-four-four-evaluation` | (3,4)は部分評価1，(4,5)商評価3，第一の一次因子は部分。(4,4)は転置を除き外側評価(2,2),(1,2)。後者では第一の一次因子は部分で第一拡大類を二候補以下に限定。 |
| 両二次核の張り(4,4)で混合指定評価を全排除 | `sep:both-zero-rank-four-quadratic-four-four-mixed-excluded` | (1,2)の候補では評価線と縮約連結が独立な二条件。分裂代表で第一拡大残余が消えることが，商縮約核の指定係数成分の非零性と矛盾する。残る指定評価の対は (2,2)。 |
| 両二次核の張り(4,4)を全排除 | `sep:both-zero-rank-four-quadratic-four-four-excluded` | 残る外側評価(2,2)では第一連結条件が両側の評価低下直線を一致させる。同じ(1,1)因子を介する商から部分への非零準同型がSchur性に反する。 |
| 両二次核の張り(3,4)では最大商評価が階数3 | `sep:quadratic-three-span-fixed-first-row`、`sep:both-zero-rank-four-quadratic-three-four-maximal-quotient` | 固定第一拡大行に対する部分の条件をトレース・行列式の二式に還元。最大商評価が階数2なら45または44次元の拡大族が基底変更の43次元を超える。残る中央の評価は零で，中央形式は第一の二次形式の根。 |
| 両二次核の張り(3,4)で中央直前の拡大は非分裂 | `sep:both-zero-rank-four-quadratic-three-four-nonsplit-middle` | 分裂なら商縮約核のテンソル階数が二以上となることと残余式が矛盾する。非分裂なら部分の誘導行列Jの第二行が零で，評価を保つ中央拡大は一次元。 |
| 指定点階数4の両二次核を全排除 | `sep:both-zero-rank-four-both-quadratic-excluded` | 最後の張り(3,4)では中間と商を固定し，部分の不変量 dr+bs を動かす。非対角列で第一連結を補正でき，固定第一関係の有限性に反する。 |
| 指定点階数4の片側一次核を全排除 | `sep:both-zero-rank-four-linear-side-excluded` | 一次核の部分を変形し，第二拡大の一行を補正すれば第一関係と連結条件を保つ。部分の同型不変量が動き末端有限性に反する。残りは両次数≥2・一方≥3，少なくとも一方の核が指定点で消える。 |
| 指定点階数4・次数対(2,3)の双対式は零 | `sep:both-zero-rank-four-two-three-pairing-zero` | 非零双対式を det(q,r,Lq) で表す。三 Jordan 型は係数縮約階数18，残る階数一の作用素型も外側ブロックから全縮約階数16または共通核消滅と矛盾する。 |
| 指定点階数4の次数対(2,3)は張り(4,4)のみ | `sep:both-zero-rank-four-two-three-spans` | (3,4)は原始三次核の商縮約核がテンソル階数二以上なので三因子旗の排除が適用できる。(3,5)は商の極大小行列式に二重一次因子を強制し，核次数三以上に反する。従って(2,4)の零双対式も排除。 |
| 次数対(2,3)の階数一評価の標準形と第一拡大 | `sep:cubic-minimal-span-rank-one-evaluation`、`sep:two-three-four-four-cubic-evaluation` | 三次核側の階数一点は縮約核テンソル階数2の係数核点。外側評価は二次・三次の順に(2,2),(2,1)だけ。後者の第一拡大二次式は明示三次式の因子。 |
| 次数対(2,3)の混合指定評価を排除 | `sep:two-three-four-four-mixed-excluded` | 三次核側の階数一で評価連結と縮約連結は独立。第三終点だけに値を持つ分裂代表に第一連結を課すと，非零一次式と非零二次式の積が零になる。外側指定評価は(2,2)のみ。 |
| 指定点階数4で次数対(2,3)を全排除 | `sep:two-three-rank-four-excluded` | 外側評価(2,2)で評価・縮約の連結零は第二拡大を一次元に限定する。第一連結の残余は縮約連結の倍数となれず，最後の型では原始三次核に反する。 |
| 次数和6の核基点と双対式 | `sep:rank-four-factorized-pairing-excluded`、`sep:rank-four-degree-six-kernel-base-pairings` | (2,4)では右核が二次式空間全体を張り，指定点の左右消滅位数は(0,2)。一般束の最小指数は(2,2)。(3,3)で左核が二位消えると双対式は指定点を通る直線の式を因子に持つ。 |
| 指定点階数4の次数対(2,4)を全排除 | `sep:two-four-rank-four-excluded` | 双対式の二次係数が独立なら極限縮約の四ブロックの階数は2,5,8,3。従属する場合も指定座標の次数別消去または三次冪零型で階数18。残る次数対は(3,3)。 |
| 両三次核の非零双対式の基点位数は(1,1) | `sep:rank-four-bicubic-pairing-simple-base` | 片側二位消滅で得る双線型因子を階数一・二に分け，係数縮約と外側ブロックで全排除。残る非零双対式では一般束の最小指数は(2,2)。 |
| 指定点階数四の両三次核では双対式非零 | `sep:rank-four-bicubic-pairing-nonzero` | 零双対式を二つの連結条件で全排除。残る双対式を十三次元線型空間内に表示。 |
| 単純基点型の双対式の最高次係数は零 | `sep:rank-four-bicubic-leading-coefficient-zero` | 14ピボットの消去で残余階数は高々二。最高次係数が非零なら三つの小行列式で一次因子の積に帰着し排除。 |
| 単純基点型の双対式の一次係数は片側で積に分解 | `sep:rank-four-bicubic-linear-coefficient-factor` | 最高重みの四ブロックの階数下界。左右に共通一次因子があり，少なくとも一方の二次式対は比例する。 |
| 単純基点型の双対式の一次係数は両側で積に分解 | `sep:rank-four-bicubic-both-linear-coefficients-factor` | 指定評価階数四が混合型の双一次因子に対称性を強制し，交代縮約階数は十七以上。 |
| 両判別式恒等零では指定点評価階数は高々三 | `sep:both-zero-rank-four-excluded` | 最後の両三次核を一次部分の標準形と十四ピボット消去で全排除。 |
| 両判別式恒等零で指定点評価階数は二・三のみ | `sep:both-zero-low-rank-marked-pencils` | 指定点を通る一般束の最小指数，正則基本因子の長さと余因子の位数を四形に限定。 |
| 指定点階数二の非零双対式の二変数表示 | `sep:both-zero-marked-rank-two-pairing` | 指定評価の係数行列の階数二により，共通因子と二つの互いに素な形式の外積で表示。 |
| 指定点階数二の非零双対式で三次外積を排除 | `sep:both-zero-marked-rank-two-cubic-bezout-excluded` | 外積の次数1・2・3で係数縮約階数9・14・18。次数3では第一連結の消滅が共通二次因子を強制。 |
| 指定点階数二・二次外積で全第二縮約階数は18 | `sep:both-zero-marked-rank-two-quadratic-bezout-structure` | 二次核側から五次係数部分と二次元正則商を復元。両二次核では分裂。両三次核では左右の張りは六次元。 |
| 指定点階数二・二次外積の五次部分を持つ拡大を全排除 | `sep:both-zero-marked-rank-two-quadratic-bezout-five-extension` | 一次因子が部分なら分裂。商なら二次元の条件付き拡大空間の生成元のみ Schur の候補で，非スカラー商各型で一軌道。末端 Petri 階数36で両型を排除。 |
| 指定点評価階数二の非零双対式は外積次数一に限る | `sep:both-zero-marked-rank-two-quadratic-bezout-excluded` | 両三次核で外側の一次式を第一二次式の因子に限定。三標準形で外側の列が消え，左核が二次となり矛盾。 |
| 指定点評価階数二の非零双対式では一次核は現れない | `sep:both-zero-marked-rank-two-linear-kernel-excluded` | 三次交代部分と四次元正則商の拡大。一次因子が商なら非剛性，部分なら残る二形で末端 Petri 階数32。 |
| 指定点評価階数二・一次外積の外側は三正則行列束 | `sep:both-zero-rank-two-linear-bezout-outer-pencils` | 原始核の両因子は外側二束の最小多項式。第一拡大二次式の三束での評価階数和は高々一。 |
| 指定点評価階数二・一次外積の全縮約を階数一条件へ還元 | `sep:both-zero-rank-two-linear-bezout-exact-residual` | 交代ブロックを消去して，外側の非対角成分を含む四列の残余行列を明示。 |
| 両判別式恒等零で指定点評価階数二なら双対式は零 | `sep:both-zero-marked-rank-two-pairing-zero` | 左右の正則束は固有値を共有せず，中間束は消滅。階数一条件を生成条件または固定第一関係での非剛性により排除。 |
| 指定点階数二・零双対式の外側の行列束 | `sep:both-zero-marked-rank-two-zero-pairing-flags` | 核の張りは転置を除き四組。指定評価は外側で階数一ずつ。張りの和が八なら正則束の作用素から縮約階数を計算。 |
| 両判別式恒等零の指定点評価階数は三のみ | `sep:both-zero-marked-rank-two-excluded` | 階数二なら左右の核から得る部分と商は最小の終点・始点次元を持ち，指定評価階数一ずつから商→部分の非零 Hom が生じる。 |
| 指定点階数三・零双対式で張りの和が八なら (4,4) | `sep:both-zero-marked-rank-three-saturated-spans` | 外側評価階数は転置を除き(1,2)。指定評価を保つ拡大の次元は n−2。張り(3,5)は分裂または固定第一関係下の非剛性で排除。 |
| 指定点階数三・零双対式では張りの和は七以下 | `sep:both-zero-marked-rank-three-saturated-excluded` | 張り(4,4)では連結を保つ商の局所次元が基底変更軌道より大きく，固定第一関係下の有限性に反する。 |
| 指定点階数三・零双対式で最小像かつ階数一側の三次元張りを排除 | `sep:both-zero-marked-rank-three-small-minimal-spans-excluded` | 指定評価連結が Ext 空間を同定し，中間拡大と全体の一成分を分裂させる。 |
| 指定点階数三・零双対式で指定評価階数二側は非最小像 | `sep:both-zero-marked-rank-three-minimal-spans-excluded` | 階数一側は最小像。(2,3) 商が指定評価と縮約で単射なら商の変形で非剛性を得る。 |
| 指定点階数三・零双対式では三次交代型の商がない | `sep:both-zero-marked-rank-three-alternating-quotient-excluded` | 商を固定した連結保存族の局所次元は30以上，基底変更軌道は29以下で非剛性。 |
| 指定点階数三・零双対式の四次正方商は三次交代部分と一次因子の拡大 | `sep:both-zero-marked-rank-three-square-quotient-form` | (1,2) 商を Euler 形式で排除。四次商の拡大は指定点を通る直線とその直線上の第二根で決まり，縮約階数は11。 |
| 両判別式恒等零の双対式は非零 | `sep:both-zero-marked-rank-three-pairing-nonzero` | 最後の四次正方商で固定第一関係の連結保存族は局所次元17以上，基底変更軌道は16以下。 |
| 指定点階数三の一次核では四次元商は可換で指定階数一 | `sep:both-zero-marked-rank-three-linear-core-zero-eval-excluded` | 双対式の指定方向次数は片側零，他方高々一。一次核から三次交代部分を復元し，商の指定評価零を非剛性または Schur 性で排除。 |
| 指定点階数三・非零双対式に一次核は現れない | `sep:both-zero-marked-rank-three-linear-kernel-excluded` | 階数一の商評価と可換矢印を半単純・冪零に分け，第一連結と生成条件または固定第一関係下の非剛性で排除。 |
| 指定点階数三・指定双対係数階数二の外積次数 | `sep:both-zero-marked-rank-three-rank-two-bezout` | 外積次数三を縮約階数十八で排除。外積次数二で両核が三次の場合も縮約階数十八以上となり排除。 |
| 指定点階数三・二次外積を全排除 | `sep:both-zero-marked-rank-three-quadratic-bezout-one-quadratic` | 転置を除き (2,3) に絞った後、二つの外側対角成分が縮約階数十八以上を強制。 |
| 指定点階数三・一次外積の外側小行列式 | `sep:both-zero-marked-rank-three-linear-bezout-blocks` | 核の張りの和は十以下。外側の最大小行列式は外積因子で割れる。張りの和が十なら第二縮約階数十七で第一連結は零。 |
| 一次外積で張りの和が十の場合の第一連結 | `sep:both-zero-marked-rank-three-linear-bezout-saturated` | 外側は可換。第一連結が選ぶ側の外積因子は第一拡大行の二次式と指定像上の一次式の積を割る。指定評価零なら二次式を割る。 |
| 一次外積で第一連結が選ぶ四次核側の正則因子 | `sep:both-zero-marked-rank-three-linear-bezout-quartic-forms` | 正則因子は巡回的。指定矢印が半単純な一型と冪零な二型。右側では冪零二型に限る。 |
| 四次核側と一次因子を直接つなぐ成分 | `sep:both-zero-marked-rank-three-linear-bezout-quartic-corner` | 他の成分を固定。三つの階数・連結条件を保つ直接非対角成分は、分裂変更を除き単根なら一意、重根なら一次元（非空の場合）。 |
| 第一連結が選ぶ四次核側の重根を排除 | `sep:both-zero-marked-rank-three-linear-bezout-quartic-double-root-excluded` | 固定した左右核から全体の同型を直接成分の分裂変更へ還元。重根の一次元族は固定第一関係の有限性に反する。 |
| 第一連結が選ぶ四次核側では半単純型を排除 | `sep:both-zero-marked-rank-three-linear-bezout-quartic-semisimple-excluded` | 指定点を避ける一次因子とその拡大を動かす族は局所次元三以上、同型軌道次元二以下。残るのは相異なる固有値を持つ冪零型。 |
| 一次外積では第一連結が選ぶ四次核側を排除 | `sep:both-zero-marked-rank-three-linear-bezout-quartic-nilpotent-excluded` | 残る冪零型を明示縮約で判定。一次因子の根の二択は一次核への退化または固定第一関係下の非剛性に反する。 |
| 一次外積の四次核を全排除 | `sep:both-zero-marked-rank-three-linear-bezout-opposite-quartic-mark` | 非零指定評価の可換三型を動かし、局所次元二十八以上と同型軌道二十七以下の差から排除。両外側評価零の場合も第一拡大二次式が三次特性多項式を割るため残る根を変形でき、同じ次元差で排除。 |
| 一次外積で両側最小張りの四ブロック形 | `sep:both-zero-marked-rank-three-linear-bezout-minimal-spans` | 三次交代部分と三正則因子。外側行列式は外積因子、全正則因子は可換、第二縮約十七。指定対角階数が三なら第一連結は各因子でも零。 |
| 一次外積で張りの和九・可動外側像の標準形 | `sep:both-zero-marked-rank-three-linear-bezout-moving-image` | 両核二次。三次外側因子は同じ像を持つ独立階数一矢印。第一の一次因子が商なら第一拡大二次式は重根を持つ。 |
| 張りの和九・可動像を外積因子一致・単根に限定 | `sep:both-zero-marked-rank-three-linear-bezout-moving-image-orientation` | 右核から中間拡大を標準化。商の向きは第一指定余核への非零値で排除。部分の向きでは外積因子の不一致または重根から一次核が生じる。 |
| 張りの和九・可動像を全排除 | `sep:both-zero-marked-rank-three-linear-bezout-moving-image-excluded` | 残る単根型を一パラメータ表示に取り，末端 Petri 階数は有理関数体上で37、全点で37以下。 |
| 二次核五次元の固定像因子はスカラー | `sep:both-zero-marked-rank-three-linear-bezout-fixed-five-span` | 外側二次正方因子は B の単位行列倍で指定評価零。指定方向次数一なら中間拡大の二次式は x²,xz に標準化。 |
| 五次元固定像側の第一拡大の根 | `sep:both-zero-marked-rank-three-linear-bezout-fixed-five-span-first` | 指定方向次数一なら外積根は第一拡大行の根。第一の一次因子が商なら重根で、対角に残る二一次因子の少なくとも一方が外積因子に一致。 |
| 指定双対係数階数三の右側二次系 | `sep:both-zero-marked-rank-three-rank-three-quadratic-system` | 六行の係数部分は縮約階数十五。右核が三次以上なら両核三次・張り六、左側二式は二変数三次式の偏導関数。 |
| 三次式の偏導関数型に対する第一連結 | `sep:both-zero-marked-rank-three-rank-three-quadratic-system-first` | 第一の一次因子は部分。二次式が相異なる二因子を持ち、一方は B。三次式は両因子の三乗の非自明な線型結合。 |
| 指定双対係数階数三の偏導関数型を排除 | `sep:both-zero-marked-rank-three-rank-three-quadratic-system-gradient-excluded` | 最後の行への第一連結を指定評価で消去すると右核の第六成分まで右共通因子で割れ、原始性に反する。 |
| 指定双対係数階数三・右側二次系の六行型を全排除 | `sep:both-zero-marked-rank-three-rank-three-quadratic-system-six-rows-excluded` | 右二次核の場合も外側の二列を指定評価と縮約で標準化すると、一次因子が分裂して末端 Schur 性に反する。 |
| 指定双対係数階数三・右側二次系の五行型の縮約 | `sep:both-zero-marked-rank-three-rank-three-quadratic-system-five-rows` | 縮約は13–15。両核三次なら同じ平面の唯一の階数13型、第一拡大は重根で両外積因子と一致。 |
| 右側二次系の五行型の両三次核を全排除 | `sep:both-zero-marked-rank-three-rank-three-quadratic-system-five-rows-cubic-excluded` | 残る階数13の二重根型で、縮約と第一連結が右核の共通因子を強制。 |
| 指定双対係数階数三・右高次系は両三次核 | `sep:both-zero-marked-rank-three-rank-three-higher-right-system` | 左二次核なら高次右系は三次の二標準形に還元。縮約階数十七と外側行の条件から排除。 |
| 指定双対係数階数三の右高次系を全排除 | `sep:both-zero-marked-rank-three-rank-three-higher-right-system-excluded` | 左八成分を独立とした縮約は20。実際の関係で階数3以上を失えない。共通因子がある場合も外側階数または右二次系への転置で排除。 |
| 右側二次系の五行型では係数縮約階数十五を排除 | `sep:both-zero-marked-rank-three-rank-three-quadratic-system-rank-fifteen-excluded` | 外側の補 syzygy による縮約補正は非交代。残余階数二以下を強制すると一般階数不足または共通核・余核。 |
| 右側二次系の五行型では係数縮約階数十四も排除 | `sep:both-zero-marked-rank-three-rank-three-quadratic-system-rank-fourteen-excluded` | 全一次 syzygy net の縮約が単射なので補行・列が一次元の核・余核に非零に作用。残余階数三と両立せず。 |
| 係数縮約十三の外側矢印 | `sep:both-zero-marked-rank-three-rank-three-quadratic-system-rank-thirteen-outer` | 両側五次元張りを全排除。三角形にした商の冪零作用は，残る場合に末端の非スカラー自己準同型を与える。張り五・六で補行非零なら外側の一次式を固定。 |
| 係数縮約十三・張り五と六では補行を排除 | `sep:both-zero-marked-rank-three-rank-three-quadratic-system-rank-thirteen-mixed` | 下側非対角が非零なら両一次因子は x、第一拡大行は二重根。第一連結の最後の指定余核での値が非零。 |
| 指定双対係数階数三を全排除 | `sep:both-zero-marked-rank-three-rank-three-quadratic-system-triangular-excluded` | 残る三角形の四拡大空間を決定。末端 Schur 性を通る唯一の代表の Petri 階数は37。 |
| 一次外積で六次元を張る二次核の外側はスカラー | `sep:both-zero-marked-rank-three-linear-bezout-six-span-quadratic-excluded` | 外側可換対が非スカラーなら同一像を持つ二階数一矢印。第一連結は両向きで非零または左核一次を強制。 |
| 一次外積で六次元を張る二次核を全排除 | `sep:both-zero-marked-rank-three-linear-bezout-scalar-six-span-excluded` | スカラー因子の場合、第一の一次因子が部分なら一次核に退化。商なら一パラメータ表示の末端 Petri 階数は39以下。 |
| 一次外積の両三次核を全排除 | `sep:both-zero-marked-rank-three-linear-bezout-two-cubic-excluded` | 第一連結が外側二次因子に共通固有値を強制。商から部分への非零写像が末端 Schur 性に反する。 |
| 一次外積・両五張りでの単根と向き | `sep:both-zero-marked-rank-three-linear-bezout-two-five-distinct` | 重根なら外側の共通支持から非スカラー自己準同型。両二次核の指定方向次数(1,1)を排除。 |
| 両五張り・指定方向次数一の二次核と三次核 | `sep:both-zero-marked-rank-three-linear-bezout-two-five-nilpotent` | 三次核側の指定評価を階数一冪零に限定。半単純なら二次元以上の拡大族に対する同型軌道は一次元以下。 |
| 両五張りの二次・三次核で指定方向次数一を排除 | `sep:both-zero-marked-rank-three-linear-bezout-two-five-nilpotent-excluded` | 冪零の商で第一連結が左核の二位の極を消し、左核次数は二以下。 |
| 両五張りは両二次かつ指定方向次数は順不同で (1,2) | `sep:both-zero-marked-rank-three-linear-bezout-two-five-quadratic-only` | 二次核の指定方向次数二が指定階数三を使い切る。(2,3) は第一連結が外側に共通支持を強制し Schur 性に反する。両二次で指定方向次数が両方二なら指定階数は四以上。 |
| 一次外積で両五張りを排除 | `sep:both-zero-marked-rank-three-linear-bezout-two-five-excluded` | 最後の両二次の型で、第一連結により外側核二成分が外積因子を法として従属する。 |
| 四・六張りの両二次核で六次元側の正則因子 | `sep:both-zero-marked-rank-three-linear-bezout-four-six-quadratic` | 六次元側はスカラーまたは共通像を持つ二つの独立階数一矢印。後者では第一一次因子は部分、二根は相異なる。 |
| 四・六張りの両二次核で第一の一次因子の向きを限定 | `sep:both-zero-marked-rank-three-linear-bezout-four-six-quadratic-nonscalar` | 第一連結の中央成分を指定評価で消す条件から、非スカラー型と第一一次因子が部分のスカラー型を排除。 |
| 一次外積で四・六張りの両二次核を排除 | `sep:both-zero-marked-rank-three-linear-bezout-four-six-quadratic-excluded` | 商向きのスカラー型では縮約の持ち上げから非対角を一意に正規化でき、末端 Petri 階数は39。 |
| 四・六張りの三次核側の外側因子 | `sep:both-zero-marked-rank-three-linear-bezout-four-six-cubic` | 外積二次式が相異二因子なら二重スカラーと単純スカラー、平方なら階数一以下の平方零束を伴う単一スカラー。 |
| 四・六張りの三次核で相異二因子は指定点を通る | `sep:both-zero-marked-rank-three-linear-bezout-four-six-cubic-distinct-mark` | 指定点を避ける単純因子の拡大を動かすと、階数を保つ局所次元は3以上、固定商上の同型軌道は高々1。固定第一関係の有限性に反する。 |
| 四・六張りの異根型で全外側因子が指定点を通る場合の向き | `sep:both-zero-marked-rank-three-linear-bezout-four-six-cubic-distinct-orientation` | 六次元側を外側部分とすると第一一次因子は商で、E(p)p=0。逆向きでは指定余核と第一連結が右核の二成分を外積因子を法として従属させる。 |
| 四・六張りの異根型で残る向きと指定評価 | `sep:both-zero-marked-rank-three-linear-bezout-four-six-cubic-distinct-quotient` | 第一一次因子が商の向きでは、転置後の第一連結から二重スカラー側の核二成分が外積因子を法として従属。残る異根型では第一一次因子は部分、外側商は指定点外。 |
| 四・六張りで三次核を含む異根型を排除 | `sep:both-zero-marked-rank-three-linear-bezout-four-six-cubic-distinct-excluded` | 指定点外の一次商と部分向きの残存型は、縮約と第一連結で一つの標準形に定まり、末端 Petri 階数38。 |
| 四・六張りの平方因子型における指定評価と向き | `sep:both-zero-marked-rank-three-linear-bezout-four-six-cubic-square-mark` | 部分向きでは四次元側の外側商は指定点外。商向きで指定冪零矢印が非零なら共通核、零なら第一拡大式は重根で混合係数を制限。 |
| 四・六張りの平方因子型で部分向きを排除 | `sep:both-zero-marked-rank-three-linear-bezout-four-six-cubic-square-sub-excluded` | 部分向きでは第一連結と核の独立性から唯一の標準形を得る。その末端 Petri 階数は37。 |
| 四・六張りの平方因子型で非零指定矢印は二次元束に属する | `sep:both-zero-marked-rank-three-linear-bezout-four-six-cubic-square-nonzero-pencil` | 指定矢印が非零なら一次元の冪零束を排除。二次元束では右核恒等式の H₃ は外側一次因子を法として y² の非零倍。 |
| 四・六張りの平方因子型で非零指定矢印を排除 | `sep:both-zero-marked-rank-three-linear-bezout-four-six-cubic-square-nonzero-excluded` | 二次元束で第一連結は u=0、v=w を強制し、左核の外側成分が外側商の一次式で割れる。 |
| 一次外積で四・六張りを排除 | `sep:both-zero-marked-rank-three-linear-bezout-four-six-excluded` | 指定評価零の最後の型を二族に正規化し、各々の末端 Petri 階数は有理関数体上で36。一定階数上で全点を排除。 |
| 四・五張りの両二次核で中間因子と向きを限定 | `sep:both-zero-marked-rank-three-linear-bezout-four-five-quadratic` | 中間一次因子は四次元側の外側一次因子と同じで、非分裂二重商をなす。第一の一次因子は部分、外側二因子は第一拡大の相異なる根。二重商の指定評価は階数一、五次元側の指定方向次数は一。 |
| 一次外積で四・五張りの両二次核を排除 | `sep:both-zero-marked-rank-three-linear-bezout-four-five-quadratic-excluded` | 二重商の縮約核と第一連結から一つの標準形に帰着し、末端 Petri 階数36により排除。 |
| 一次外積で四・五張りを排除 | `sep:both-zero-marked-rank-three-linear-bezout-four-five-excluded` | 三次核を含む場合も中間一次因子は二重商を作る。第一連結の固有値条件が末端 Schur 性または指定階数に反する。 |
| 一次外積で四・四張りを排除 | `sep:both-zero-marked-rank-three-linear-bezout-four-four-excluded` | 中間因子を同時一般固有空間に分けると、いずれかの正則因子上の作用または直和射影が非スカラー自己準同型を与える。 |
| 一次外積と第一判別式恒等零を全排除 | `sep:both-zero-marked-rank-three-linear-bezout-excluded`, `sep:first-discriminant-nonzero` | 張り四組を全排除。既出の指定評価・双対係数階数の排除と合わせ、第一判別式は非零。 |
| 滑らかな七次第二判別曲線の候補は小さい旗を持つ | `sep:septic-small-flag-necessary` | 小旗がなければ階数三核テンソルの支持は判別曲線の核直線を含まない。曲線とGr(2,4)の積上の階数四商束に第五Chern数の矛盾。 |
| 小旗上の核支持と零次元退化の長さ | `sep:septic-small-flag-degeneracy-length` | (2,3)旗がなければ縮約退化は(3,4)旗の評価低下長さ6に集中。有限旗かつ各支持で核次元≤1なら退化スキームの長さ2940。 |
| 零次元退化点の八次接行列 | `sep:septic-small-flag-degeneracy-tangent`, `sep:septic-small-flag-degeneracy-nontransverse` | 核テンソルと曲線の変位から8×8の接行列を得る。被約な旗と評価低下点では、非零接方向は旗条件を一次で破り、p⊗d は第一双対からの四次元像に属する。 |
| 非横断点の双対接条件と第一判別式上の点 | `sep:septic-small-flag-dual-tangent` | 八次接行列の余核は縮約双対像と明示部分空間の交わりで判定。旗と評価低下点が被約なら非横断点に第一評価が特異な点 q が対応し、p と q は直交。逆に p⊗d が第一双対の像に入れば接次元≥3。両方が被約なら非被約点の接次元は3。 |
| 四次 target の旗を固定した第二拡大の末端検査 | `sep:septic-three-four-terminal-extension` | (3,4)旗の支持上の核次元1なら、24次元の拡大空間の射影接写像が単射。商の縮約階数は8または9。 |
| 小旗の双対制約と Hankel 表示 | `sep:septic-dual-small-flags-hankel` | 第二とその転置に (2,3) 旗がないなら、各 (3,4) 旗と商の縮約階数はともに10。支持上の核の二次元束から第一矢印は同時に Hankel。 |
| 小旗の評価退化スキームによる復元と拡大の末端検査 | `sep:septic-small-flag-extension-test` | 核直線像から (2,3)・(3,4) 旗の始点を復元し、固定部分と商の射影拡大方向を末端 Petri 検査に単射で写す。(2,3) 旗に対する対角縮約の核・余核次元は七組。 |
| 二次元の旗上縮約核の排除 | `sep:septic-two-three-double-kernel-excluded` | 二重埋め込みの均衡型で二次式による全射の核束は階数7・次数−14・切断1。一次捻りの切断数は7以下で縮約階数20に反する。(t,u) は四組に限る。 |
| 一次元の旗上縮約核と第一拡大の連結条件 | `sep:septic-two-three-single-kernel` | 第一の (2,3) 部分と (2,1) 商の連結は零。第二側の旗から商への射の次元を h、第一商の係数直線の欠損を ε とすると h≥1+ε、0≤2+h−u≤ε。始点条件で第一拡大の零化空間は一次元。 |
| 小旗の拡大空間と判別線型系 | `sep:septic-small-flag-determinant-system`, `sep:septic-two-three-zero-kernel-system`, `sep:septic-small-flag-difference-petri` | 退化スキームは互いに素で、判別式が拡大を全復元する。核が零の二組は線型の零条件と Segre 交叉に帰着。曲線上の二因子の差写像の微分欠損を旗から商への Hom で測る。 |
| 商固定の変形による余核次元五の排除 | `sep:septic-fixed-quotient-terminal-bound` | 商を固定した変位の末端像は商余核の消去空間に入る。旗の移動次元を Hom(H,G) で抑え、u≥5 を排除。(2,3) では商の極大小行列式の評価により Hom 次元も高々1で、(0,4),(1,3) が残る。 |
| 一意な旗の射と退化因子の割線 | `sep:septic-two-three-image-geometry` | 縮約型 (1,3) の一意な射の階数は (1,1),(2,2),(2,3)。(1,1) は退化因子を長さ2,4で切る共通直線と同値。(2,2) で像判別が滑らかな二次曲線なら旗退化全体と商退化の長さ7を含む。 |
| 小旗の自己拡大の縮約と退化因子の変位 | `sep:septic-two-three-self-extension` | 包含型では自己拡大の縮約連結が第一拡大の連結像で消え、階数14。自己拡大は固定第二 net 内の旗変位を誘導し、固定曲線上の退化因子の変位は全支持点で非零。 |
| 自己拡大の二重退化因子と商の縮約 | `sep:septic-self-extension-double-divisor` | 自己拡大部分の評価退化は固定曲線上で元の退化因子の二倍。商は係数階数2または3、縮約は階数4。全体の連結は階数2で核6・余核8。 |
| 自己拡大と残余商の貼合せの束表示 | `sep:septic-self-extension-plucker` | 36次元の拡大空間を商の核束から自己拡大の余核への写像で記述。係数階数3では全 Hom、階数2では零評価点での二条件。七次判別は二次の行列式。 |
| 自己拡大の二層に沿う末端検査 | `sep:septic-self-extension-filtered-petri` | 36次元の固定貼合せを18次元ずつに分ける。上層の核は基底変更の一線、下層は上層の13次元余核への写像で検査し、残る核次元を商の自己準同型次元と比較する。 |
| 残余商の共通核と転置側の小旗 | `sep:septic-self-extension-simple-summand` | Hom(H,J) は三次元で自己拡大空間への境界は単射。係数階数二の商の共通核では、転置側の (1,2) 旗の末端条件から連結の制限階数は1または2。 |
| 共通核への階数一連結と三次接触 | `sep:septic-self-extension-simple-contact` | 共通核への連結が階数一なら自己拡大類は共通核を経由する二次元の境界像に入る。残余商内の共通核の逆像の非零三次判別は、七次曲線上で元の二重退化因子を含む。 |
| 共通核の逆像を固定した七次線型系と残余三次曲線 | `sep:septic-common-kernel-residual-cubic` | 長さ15の退化因子と商の零評価点を通る七次式で拡大を復元。長さ9の残余と両旗の退化因子を合わせ、商の三次判別との交叉を同定。連結は階数一または零。 |
| 共通核の二つの逆像における第一連結 | `sep:septic-common-kernel-first-connecting` | 中間三次 net と共通核の全逆像の第一対角階数を決定。共通核への制限階数1では第一連結が両逆像上で零となり、中間三次 net の全縮約は階数8。 |
| 被約な退化三点における第一評価の階数 | `sep:septic-common-kernel-reduced-triangle` | 階数一分岐の中間三次判別は旗の退化支持点で滑らか。被約三点での第一評価が階数二なら対応する対辺が三次曲線の成分なので、階数二は高々一つ。 |
| 三つの階数三評価から定まる連結の核超平面 | `sep:septic-common-kernel-triangle-hyperplane` | 左核から作る二平面は相異なり、連結の核超平面は高々三候補。既約三次では高々一つ。固定核での拡大は追加列の非対角成分から復元され、線型次元は高々3。 |
| 自己拡大類による中間三次式の決定 | `sep:septic-common-kernel-triangle-cubic` | 核超平面を固定すると通常は一意。三巡の零パターンでは候補は二次 Veronese 曲線と真の線型部分空間の交叉なので高々二つ。 |
| 共通核を含む部分の再構成と固定貼合せの個数上界 | `sep:septic-common-kernel-reconstruction-bound` | 固定中間三次 net で共通核の逆像は高々二次元のアフィン表示。最後の商も固定した射影拡大の末端候補は Segre の次数により高々165。 |
| 共通核の逆像を固定した零評価点の有限性 | `sep:septic-common-kernel-moving-point` | 固定した抽象逆像を双対数上で内在的に復元することで、零評価点を動かしても貼合せ候補は被約孤立。点の二次元接空間は固定点検査の五次元余核へ単射。 |
| 共通核の逆像も動かした末端候補の有限性 | `sep:septic-common-kernel-moving-preimage` | 抽象小旗の固定だけで共通核までの旗を双対数上で復元する。逆像を動かす方向は最後の貼合せと商の接方向を割った三次元余核へ単射となり、固定第一 net・旗の候補は有限。 |
| 固定第一 net における旗の一変数変位 | `sep:septic-common-kernel-moving-first-flag` | 第一の旗スキームは評価左核直線の incidence。候補では第一商の零評価点が反射部分の退化点を避け、旗の接次元は1。固定旗の有限性を合わせると旗付き候補は高々一次元。 |
| 固定第二 net の旗の二次持ち上げと三次障害 | `sep:septic-common-kernel-flag-jet` | 共通核への階数一分岐の旗の非零接方向は二次まで持ち上がる。三次持ち上げは上側の追加列の引き戻し類が残余商からの三次元境界像に入ることと同値。 |
| 被約な退化三点での三次障害の定数性 | `sep:septic-common-kernel-flag-jet-linear` | 引き戻しは全射で三次持ち上げは三条件。階数保存変位では障害類は一定。第一評価が階数三なら固定核ごとの中間三次 net と共通核の逆像は一意。 |
| 零評価点を動かす末端候補の一様個数上界 | `sep:septic-common-kernel-moving-point-degree` | 固定第一 net と共通核の逆像に対し、商の点と最後の拡大を動かした末端候補は高々 27042·binom(29,8)。射影束の交点数による上界。 |
| 核が零の型の被約退化三点における評価階数 | `sep:septic-zero-kernel-reduced-triangle` | 一行を固定した17次元の拡大方向をその行の余核への射影核で検査。第一評価が階数二以下なら余分な階数保存変位が出るので、三点での階数は三以上。 |
| 核が零の型の非被約旗を含む係数方向の階数下界 | `sep:septic-zero-kernel-secant-bound` | 退化因子を長さ二で切る直線に対応する第一評価の階数は3以上。反射双対の長さ三の退化の台と同じ係数方向を与える。 |
| 核が零の型の三行検査と商の核の支持 | `sep:septic-zero-kernel-row-test` | 被約退化三点では連結の零条件を三行の余核検査と三核の和を法とする残余検査に分解。一行・二行固定の変位の単射性から商の縮約核の支持を制限。 |
| 三つの階数三評価に対する三行の縮約連結 | `sep:septic-zero-kernel-small-residual` | 行ごとの検査階数は (5,5,5) または (4,5,5)。対角成分を消去すると，残る連結の零条件は三行・三または四変数の写像で判定。 |
| 行の階数から商の退化点への制約 | `sep:septic-zero-kernel-row-reflection` | 行の欠損は反射小旗から商への準同型次元。反射退化が被約なら行階数4は排除、階数5では退化三点全てが商の退化に入り三つの (1,1) 部分が生じる。 |
| 五つの一次部分を持つ商と第一評価の階数 | `sep:septic-five-linear-columns` | 商縮約の階数は五評価の階数和から共通像次元を引いたもの。階数12では (2,2,2,3,3) のみ。第一判別は滑らかな二次曲線の Cremona 逆像で整な有理四次。 |
| 一列に支持された拡大による末端排除 | `sep:septic-zero-kernel-column-support` | 両型で任意の商始点の一次元商への縮約核射影は次元2以上。(0,4) の五列型を全排除。終点でも直和な四列では第一評価の階数和は10+t以上。 |
| 四つの一次部分を持つ商の残余列 | `sep:septic-four-linear-columns` | 第一評価の余階数は (0,4) で二組、(1,3) で三組。余階数二の係数二平面の共通評価核が残余列の射影。 |
| 転置小旗による四列型の排除 | `sep:septic-four-linear-columns-transpose` | 転置 (1,2) 旗から各第一評価の階数は残余列射影次元+1以下。二行の転置 (2,3) 旗も使い、(0,4) の四列型を全排除、(1,3) は二組。 |
| 同じ反射退化三角形を持つ二旗の必要条件 | `sep:septic-reflected-triangle-coincidence` | 第一始点二平面が交わると双対評価に共通核が生じる。従って二平面は補空間で、第一判別は整な有理四次。 |
| 三列の階数二評価による排除 | `sep:septic-three-linear-columns-rank-two` | 残る二列に支持された拡大は次元11以上、連結の階数は8以下。二つの被約反射旗を排除。 |
| 非被約反射退化のジェット検査 | `sep:septic-reflected-nonreduced-jets` | Hom 次元3以上なら退化は有限。非被約なら曲線的で商退化に含まれる。全行で Hom 次元3に等しく商に一次部分が生じる。 |
| 反射退化が与える接線と割線 | `sep:septic-reflected-tangent-secant` | 重複点の接線と二重点・単点の割線は商の一次部分を強制。相異なる直線は三本以下で三重交点なし。 |
| 同じ非被約反射退化を持つ二旗 | `sep:septic-reflected-shared-nonreduced` | 第一始点二平面は補空間。接線・割線の第一評価は階数2。三重点では第一判別のある直線制限は零か純四乗。 |
| 一致する非被約反射退化の排除 | `sep:septic-reflected-shared-nonreduced-excluded` | 商の (3,3) 部分の縮約核が六次元。補空間支持の拡大次元と連結階数の差により、二重点＋単点・三重点ともに排除。 |
| 反射退化の割線と単点の一意性 | `sep:septic-reflected-secant-subnet` | 割線が商の (2,2) 部分を一意に定め、その階数零点は単点。他の係数直線は単点を通れない。 |
| 異なる割線が与える直和 | `sep:septic-reflected-distinct-secant-sum` | 割線の交点で二つの像・核直線が独立なため (4,4) 直和となる。縮約階数和は10以上。 |
| 異なる反射割線の排除 | `sep:septic-reflected-distinct-secants-excluded` | 二つの (2,2) ブロックは交点で単位と二乗の対角形になり、商の極大小行列式は二次以上消える。二重点＋単点は共通割線・単点を持ち高々二つ。 |
| 共通反射割線の第一評価と縮約階数 | `sep:septic-reflected-common-secant-rank` | 割線の第一評価は階数2で連結階数は0か1。接線の第一評価は前者なら (3,3)、後者なら (2,3) か (3,3)。 |
| 転置二行旗による共通割線型の絞り込み | `sep:septic-reflected-common-secant-transpose` | 連結階数1・接線評価 (2,3) のみ。残余列への縮約核射影は階数2の接線行の余核条件で決まる。 |
| 曲線的三重点の一意性と反射割線 | `sep:septic-reflected-triple-uniqueness` | 三重点は高々一つ。二重点型と共存すれば三重点が単点に一致し、接線が割線に一致する。 |
| 三重点と二重点が共存する型の縮約階数 | `sep:septic-reflected-mixed-ranks` | 共通直線の第一評価は階数2。三重点部分と接線評価の階数対は (7,3),(8,2),(8,3)。 |
| 転置二行旗による混合型の排除 | `sep:septic-reflected-mixed-excluded` | 下二行の転置旗が要求する階数は、残余列への縮約核の射影から得る上界を1上回る。三旗は二重点型二つ・被約型一つに限られる。 |
| 共通割線配置における第三旗の復元 | `sep:septic-reflected-third-plane` | 第三始点二平面は二接線の旗内核で張られる。第一判別の単点双対直線への制限は三重根と単根を持つ。 |
| 三つの階数三評価を持つ被約小旗の排除 | `sep:septic-zero-kernel-three-rank-three-excluded` | 最後の二行商の転置旗は縮約階数7を要求するが、残余列射影から高々6。被約かつ三評価すべて階数3の (0,4) 分岐を全排除。 |
| 可逆評価の行に支持された末端検査 | `sep:septic-zero-kernel-invertible-row-support` | 固定係数の射影は商始点全体を支持し、二係数の像の和は次元2以上で、d列支持では連結階数は2d+1以上。階数2評価の像が旗の二平面の可逆像と一致する配置を排除。 |
| 曲線的三重点小旗の縮約と末端階数 | `sep:septic-zero-kernel-triple-flag` | 接線階数3で旗縮約核の零条件を明示。最初の二行の縮約階数は6以上。接線が可逆なら二次合成 YD⁻¹Y−X の階数2以上と同値。 |
| 三重点小旗の第三行と商縮約核の支持 | `sep:septic-zero-kernel-triple-row-support` | 二次曲線上で分裂変更を消去し、第三行の拡大次元は11。固定係数の縮約核像は始点全体を支持し、d列支持の連結階数は2d+1以上。 |
| 非被約小旗の各行に対する末端検査 | `sep:septic-zero-kernel-nonreduced-all-rows` | 非被約両型で任意の一行支持の拡大は11次元、補二行の縮約階数は6以上。二重点型の階数2評価にも像の制約。 |
| 終点直線に支持された拡大の統一検査 | `sep:septic-target-line-support` | t+u=4 の小旗で任意の終点直線に支持した拡大は次元15−2d。分裂変更を余次元2越しの延長で決め、支持条件を標準形によらず得る。 |
| 転置小旗の核と分裂の差による階数検査 | `sep:septic-opposite-row-splitting` | 七次曲線の退化外の各点で一行商の核始点を分裂のグラフとして復元。全縮約核の持上げとの差の階数は3または4。 |
| 七次曲線全体での転置小旗の縮約核束 | `sep:septic-opposite-kernel-bundle` | 全縮約核から階数4・次数56の核束への写像は全点で階数3以上。一般階数4なら余核は局所巡回で長さ56以下。 |
| 商の退化スキームと三次元正方部分 | `sep:septic-opposite-square-subbundle` | Z_G は (3,3) 旗スキーム。転置小旗への射影階数は部分縮約階数−4−t。全部分の階数は 7+t または 8+t。 |
| 非被約な商退化点の接方向と縮約微分 | `sep:septic-quotient-jet-rank` | 非被約性は正方部分の評価階数2と同値。縮約微分は旗の接準同型を介し、階数3の点で捩れ余核が長さ1かを判定。 |
| 商の退化の高次持ち上げと縮約小行列式 | `sep:septic-quotient-higher-jets` | 局所長 m は一次元余核に初めて非零の旗障害が出る次数。同じ m−1 次ジェットで縮約余核長を m まで計算。 |
| 正方部分の判別式による商退化の局所長 | `sep:septic-square-subnet-contact` | 局所長は 1+ordₚ(det D の C 上の制限)。飽和核の二列商への射影の共通零因子は次数12で、対応する点 p を含まない。 |
| 正方部分の判別式による三次式のジェット補間 | `sep:septic-square-subnet-cubic-interpolation` | 旗の判別のジェット十個が三次式の基底。局所の二変数の行列式は対角差で消される補間核の単位倍。 |
| 二つの商退化点の正方部分の交わり | `sep:septic-square-subnet-pair-ranks` | 一次元交わりは低階数の組で一次部分を強制。二次元交わりは縮約階数4+tか5+tで階数和を制約し、共通二次因子は商退化と長さ7で交わる。 |
| 正方部分で割った商退化と残余スキーム | `sep:septic-square-subnet-residual-scheme` | 退化は判別式による残余に一致。正方部分の次元1,2,3で交叉長4,7,9。含有条件の旗スキームも残余に一致。 |
| 低い縮約階数を取る退化点の一次部分への集中 | `sep:septic-low-square-flags-pencil` | (0,4) 型で階数7の正方部分が対ごとに一次元で交わるなら、四点以上の場合は同じ一次部分を含み、高々六点。 |
| 二次元ずつ交わる正方部分の個数と階数 | `sep:septic-square-subnet-clique` | 四点なら共通の対角四列型。(0,4) は高々三点、(1,3) の四点で階数は (8,8,8,9) または (9,9,9,9)。 |
| 像の二次判別上での七次交叉の分解 | `sep:septic-triple-flag-conic-splitting` | 滑らかな二次曲線または各直線成分上で，七次交叉は元の商退化と転置商退化の和。 |
| 階数対 (2,2) の像から得られる転置側の高重複退化 | `sep:septic-triple-flag-transposed-residual` | 転置商の退化は像の二次判別上にあり，小旗三重点で長さ6以上。可約時は接線接触次数により全分布を決定。 |
| 可約な像判別の二直線における末端階数制約 | `sep:septic-triple-flag-reducible-terminal-ranks` | 像縮約は階数5または6。共通二次曲線がなければ二直線の評価は階数2・3で非対角連結は零。 |
| 小旗三重点の階数対 (2,2) における可約判別 | `sep:septic-triple-flag-rank-two-reducible` | 二重接線を排除。可約なら接線と別の直線で商退化を長さ3・4に分ける。 |
| 三重点での商の右核と末端準同型の階数対 | `sep:septic-triple-flag-quotient-kernel-jet` | 一意な旗から商への射を三重点上の右核の二次ジェットで復元し，三つの階数対を判定。 |
| 滑らかな七次判別における係数直線外の三重例 | `sep:septic-off-pencil-triple-example` | 滑らかな七次曲線で小旗三重点と長さ三の第一商型階数低下が共存。対角縮約により (1,3) 型の末端条件からは排除。 |
| 不変二平面による係数直線外の局所長判定 | `sep:septic-first-quotient-off-pencil-jet-test` | モニック因数分解の二変数と二次小行列式で必要十分な局所長判定。 |
| 係数直線上の小旗三重点の排除 | `sep:septic-first-quotient-on-pencil-triple-excluded` | 係数直線上で第一商の階数低下の局所長は二以下。 |
| 係数直線上の小旗三重点と五次接触二次曲線 | `sep:septic-first-quotient-on-pencil-triple` | 第一商の係数直線上の小旗三重点では，五重分を含む一意な滑らかな二次曲線が別の高次接触点を通るという必要条件。上の定理でこの分岐を排除。 |
| 小旗三重点に付随する三割線と平面二次曲線 | `sep:septic-first-quotient-triple-flag-conic` | 係数直線外の三重点では三割線の長さ二部分は商退化と素であり，対応する四重点を通る二次曲線が一意。 |
| 係数直線外の階数低下と左核像の三割線 | `sep:septic-first-quotient-trisecants` | 係数直線外の階数低下は，直線切断の長さ二部分と左核像で同一直線に入ることと同値。 |
| 係数直線上の接触点と小旗退化の分離 | `sep:septic-first-quotient-contact-separation` | 三次以上の接触点では第一商は階数低下せず，小旗三重点に必要な高次接触は別点にある。 |
| 曲線上の局所環による鉛筆重複度の制約 | `sep:septic-first-quotient-curvilinear-bound` | 局所長は選んだ固有値の最大重複度以下。三重点の小旗退化には三次以上の接触が必要。 |
| 非横断鉛筆を含む第一商の階数低下の長さ | `sep:septic-first-quotient-rank-drop-length` | 不変二平面の部分スキームと同定し第一商の階数低下の長さは21以下，転置射影の捩れ長は28以下。 |
| 第一商の階数低下点と鉛筆の不変二平面 | `sep:septic-first-quotient-rank-drop-planes` | 階数低下は高々21点。係数直線の横断時は被約で，小旗の非被約退化を排除し転置射影の捩れ長は28以下。 |
| (1,3) 型の転置射影の一般階数 | `sep:septic-first-quotient-generic-rank` | 第一商の七切断は縮約核の商と同型。鉛筆の巡回性により転置射影は一般階数4。 |
| 旗の直線で割った束と第一商の縮約核 | `sep:septic-opposite-flag-kernel-quotient` | 旗の縮約核が第一の (2,3) 旗を定め，直線で割った束と第一商の縮約核との差は小旗退化。 |
| 一端の縮約核から得られる商退化因子 | `sep:septic-opposite-flag-kernel-line` | (1,3) で旗の縮約核が定める切断の零因子は `Z_G`。直線部分束で割ると階数低下因子の差は `Z_G` 以下。 |
| 二つの切断に共通する鉛筆因子 | `sep:septic-opposite-two-slices` | 一般の二係数点で共通する余分な因子は，双対点が七次曲線上にある第一判別の直線成分の重複度で決まる。 |
| 係数点で切った転置射影の四次小行列式 | `sep:septic-opposite-sliced-minors` | 左核座標の四次小行列式は，第一判別の鉛筆因子と転置射影の極大小行列式に分解。 |
| 転置射影の完全切断空間と捩れ長の上界 | `sep:septic-opposite-complete-sections` | 縮約核は値域束の全大域切断。一般階数4なら捩れ長は高々48。 |
| 被約商退化における階数八の正方部分の存在 | `sep:septic-reduced-quotient-high-square` | (0,4) の十点がすべて階数7となることを排除。従って曲線上の転置射影は一般階数4。 |
| Hankel 表示から二次形式で旗を復元 | `sep:septic-hankel-quadratic-kernel` | 二次核 J₂ は1–4次元、sJ₂ と tJ₂ は直和。射影二次核から(3,4)旗を点・接空間で単射に復元、有限旗なら J₂ は一次元。 |
| Hankel 核の双対性と最小自由分解 | `sep:septic-hankel-kernel-resolution` | 同じ Hankel 座標で双対側にも一次元の二次核。商加群の Hilbert 関数は (7,14,20,20,20,14,7)、socle は次数6のみで最小分解を決定。 |
| Hankel 二次核による末端接写像の分解 | `sep:septic-hankel-terminal-factorization` | 二次核の二条件を課した後の末端写像は6×6の双線型対。二次核条件の階数は最大27、末端階数50には14以上が必要。 |
| Hankel 二次核条件の重複と商の二次核 | `sep:septic-hankel-terminal-overlap` | 二次核条件の二成分の階数は各15、重複は両支持上にあり次元は3以上、3+商の二次核次元の最小値以下。一方の商の二次核が零なら残りの末端階数は23が必要十分。 |
| Hankel 二次核条件の重複を第一係数で決定 | `sep:septic-hankel-terminal-overlap-apolar` | 重複は第一 Hankel 係数だけで決まり、常に6以上、一般に6。両商の二次核は一般に3、残る末端写像は一般係数で階数26が必要十分。 |
| Hankel 型の相補な旗の一般係数での排除 | `sep:septic-hankel-complementary-flags-excluded` | 相補旗なら G≅H*。対称拡大の縮約連結は一般に階数18なのでその核は分裂変更のみ。残る交代拡大では七次第二判別式が恒等零。 |
| 七次曲線での旗と商の階数低下点および相補旗の全排除 | `sep:septic-three-four-disjoint-drop`, `sep:septic-hankel-complementary-flags-all-excluded` | 第二行列式は旗と商の極大小行列式イデアルの積に入るため、双方の長さ6の階数低下は互いに素。相補旗を全排除し、残る二旗の交わりは (1,2) または (0,1)。 |
| 非相補な Hankel 旗の対称性と三次接触条件 | `sep:septic-hankel-noncomplementary-contact` | 交代準同型は旗の有限な階数低下に反するため全係数で消え、(1,2) 型は滑らかさに反する。残る (0,1) 型では三次曲線切断が階数低下因子の二倍を含む。 |
| 交わり (0,1) の縮約と固定旗の末端検査 | `sep:septic-hankel-one-line-reduction` | 縮約階数20を (6+a) 次残余行列の階数 a に還元 (6≤a≤10)。末端合格なら固定旗の変位写像の階数は24。 |
| 両旗を含む末端条件の必要十分判定 | `sep:septic-hankel-one-line-full-terminal` | 固定旗48変位に h 次元の対称準同型変位を加えると、末端条件は階数23+hと同値。二次核条件の重複は3+h。 |
| 二つの三次曲線と最小縮約階数の排除 | `sep:septic-hankel-two-cubics` | 第二行列式は pd−uq。C 上の p の零因子は 2Z と三次曲線 p=q=0 の交点の和。a=6 では固定旗の末端階数が高々18なので全排除。 |
| 中央成分の末端検査と縮約階数七の排除 | `sep:septic-hankel-central-entry` | 判別式の変位 pqℓ は軌道方向を避けるので中央三変位は末端写像で単射。a=7 を排除。a=8 では右下縮約階数も8で、中央二平面上で三対称形式が独立。 |
| 中央補正の独立性と縮約階数八の排除 | `sep:septic-hankel-central-correction` | 中央補正は左右核射影上で三矢印の張る空間から独立。非対角ブロックの拡大縮小が非軌道接方向を与えるため a=8 を全排除。a=9 なら右下縮約階数≥7。 |
| 縮約階数九の最小右下ブロックと中央補正の検算 | `sep:septic-hankel-rank-nine-bottom-seven` | (a,右下階数)=(9,7) なら消去後の両非対角は階数一、中央射影は相異なる二平面。抽象旗の整数係数で a=10 の中央補正の独立例、a=9 の十単純点を有理数上で検算。 |
| 右下の三次曲線の切断因子 | `sep:septic-hankel-bottom-cubic-divisor` | q の切断因子は二つの旗の長さ6の階数低下因子と p=q の交点の和。E11 は階数0を持たず、階数1点は p の零点を避ける。直和三一次因子なら三角形。 |
| 右下ブロックの自己準同型と末端条件 | `sep:septic-hankel-bottom-endomorphisms` | 末端条件は右下自己準同型次元+3≤左右中央射影の次元の積を強制。(9,7) の右下は Schur、全直和分解を排除。 |
| 階数対 (9,7) における固定旗の末端写像 | `sep:septic-hankel-nine-seven-cross-ranks` | 固定旗の階数24は、両混合写像が階数5で、右下の軌道商10変位が非対角・中央像の余核へ単射となることと同値。 |
| 四つの旗による対角縮約階数の一致 | `sep:septic-hankel-four-flags-equal-ranks` | 四旗の縮約階数10を用いると左右の対角縮約階数が一致。(9,7),(9,8) などの不一致を全排除。末端候補は (9,9),(10,10) のみで、残余を三条件に還元。 |
| 右下ブロックを固定した双線型方程式 | `sep:septic-hankel-fixed-bottom-bilinear` | 両側の非対角ブロックを基底混合で割ると、縮約階数は補正の類を指定する双線型方程式。末端合格なら微分核は右下自己同型の軌道接空間。 |
| 右下ブロックの変位を含む固定旗の末端検査 | `sep:septic-hankel-moving-bottom-test` | 固定旗の階数24は、右下固定の微分条件と、右下縮約階数層の接商から三成分余核への障害写像の単射性と同値。 |
| 右下縮約核による非対角空間の制限 | `sep:septic-hankel-bottom-kernel-border` | (10,10) は非対角商が各一次元、右下 Schur、補正類が非零なら右下固定微分は軌道方向のみ。(9,9) では両非対角商が右下の左右核の双対へ単射。 |
| 階数九の非対角空間に対する Hankel 線型検査 | `sep:septic-hankel-nine-border-linear-test` | (9,9) の適合 Hankel 係数の非空開集合で各非対角商の次元は高々2。交代系は全射影点で単射、同時対称系の解は2次元。 |
| 第一判別四次曲線が既約な場合の非対角次元 | `sep:septic-hankel-nine-border-irreducible` | 安定 Hankel で同時対称空間は常に二次元。非零交代解なら第一判別式に一次または二次因子。既約四次の場合は全係数で (9,9) の両非対角商が高々2次元。 |
| 可約四次を含む階数九の非対角次元 | `sep:septic-hankel-nine-border-all-coefficients` | 安定な第一四次 net は各判別成分の一般点で評価階数3。交代解が存在する一次形式は有限なので、(9,9) の両非対角商は全係数で各次元2以下。 |
| 右下固定の解の個数と微分判定 | `sep:septic-hankel-fixed-bottom-finite-fibers` | 右下自己準同型は高々2次元。Schurなら階数一テンソル錐の線型切断で合格点は高々2。自己準同型2次元なら代数の積を介し、微分合格時の軌道は一つ。 |
| 二次元自己準同型を持つ右下ブロックの形 | `sep:septic-hankel-bottom-end-two-normal-form` | 直和型の縮約階数は(2,7)か(3,6)。冪零型は対角ℓ,m,ℓ、第一評価階数は2rank N(ℓ)+rank N(m)≤9。二つとも階数3でℓ,mが独立なら両核直線は全三矢印で直交。 |
| 右下の直和型における二次因子と対称化 | `sep:septic-hankel-split-bottom-two` | Schur 二次因子は対称型か上三角型。対称型では第二 net 全体を対称化できる。上三角型は対角階数和と縮約連結階数で判定。 |
| 対称第二 net の末端写像の対称・交代判定 | `sep:septic-hankel-symmetric-terminal-split` | 末端条件は対称重複次元6、固定旗交代階数6、対称残余階数17+hと同値。二旗の交代二次核条件は少なくとも3次元重複。 |
| 二旗の交代行空間の交わりと残余検査 | `sep:septic-hankel-two-flags-skew-overlap` | 交差ブロックで二つの Hankel 関係空間から交わりを計算。核 pencil の積に由来する四元は独立。両階数9・重複4なら残余交代条件は四次元商の外積上で階数1。 |
| 縮約階数十の中央補正の Hankel 性 | `sep:septic-hankel-central-correction-hankel` | 縮約階数十では中央補正は旗に適合する Hankel 行列。対称 (10,10) では両補正が二つの Hankel 空間の交わりに入り、交わり4次元なら補正の射影類は一意。 |
| 中央補正の射影写像と階数九での極限 | `sep:septic-hankel-central-projective-map` | 補正の射影写像は次数≤9。対称 (10,10) の末端合格なら両旗で微分単射。階数9への極限の分子は階数1 Hankel で中央三平面はℓS₂。 |
| 階数九の中央三平面と二旗の評価曲線 | `sep:septic-hankel-rank-nine-osculating` | 階数10への変形なしで中央三平面は ℓS₂、補正は Hankel、h=3。対称 (9,9) なら二旗の評価三次曲線が交わる。 |
| 階数九の対称準同型の評価による復元 | `sep:septic-hankel-rank-nine-evaluation-param` | 転置次数二核の中央射影で階数9を判定。既存有理数例では全評価点で核直線と準同型を一意復元し、階数9の閉包は既約有理十次曲線。 |
| 階数九の開係数での復元と二旗を固定した上界 | `sep:septic-hankel-rank-nine-open-param` | 非空開で階数9の閉包は既約有理十次曲線。相異なる二つの適合表示を固定した対称型の末端候補は共通評価点ごとに高々1、計高々5。 |
| 共通評価点での補正障害の有理数例 | `sep:septic-hankel-common-point-obstruction` | 唯一の共通評価点と両階数9が成立しても、中央補正の類が独立で対称(9,9)の貼合せが不可能な滑らかな第一四次の厳密例。 |
| 共通評価点を固定した族の一般排除 | `sep:septic-hankel-common-point-open-exclusion` | 共通点付き交わり4次元係数族は既約24次元で一般に対称(9,9)を排除。異なる中央 Hankel 超平面では貼合せは相互所属の二スカラー条件。 |
| 共通評価点を保つ持ち上げ直線上の補正障害 | `sep:septic-hankel-common-point-lift-line` | 一つの持ち上げ係数を動かしても両補正の商方向は異なる固定直線。復元チャート全点で対称(9,9)の末端合格を排除。 |
| 階数九の中央補正の次数二持ち上げ公式 | `sep:septic-hankel-rank-nine-lift-formula` | 転置次数二核で st,t² を持ち上げ、その一次式倍三つで中央補正を計算。九次逆行列は不要。 |
| 共通点を保つ三次元持ち上げ族の補正障害 | `sep:septic-hankel-common-point-lift-fiber` | 三矢印の評価平方係数を独立に変えても補正商類は異なる固定直線に入り、復元チャートで対称(9,9)を排除。 |
| 中央 Hankel 空間が一致する二表示の標準形 | `sep:septic-hankel-equal-central-normal-form` | 接線の一致・不一致で二標準形。四次Hankel空間の交わりはともに五次元で、中央制限の像は三次元または四次元。追加の共通点は三次式または四次式。 |
| 中央 Hankel 空間が一致する対称階数九配置の排除 | `sep:septic-hankel-equal-central-excluded` | 相異なる評価曲線では、共通の最高次ジェットから両旗が同じ矢印で核を持ち、第二判別七次曲線が特異。評価曲線が一致する場合も同型旗の階数低下で排除。 |
| 評価三次曲線の長さ五の交叉による排除 | `sep:septic-hankel-five-common-scheme-excluded` | 共通長さ五因子が両旗の同時階数低下を強制。共通二次錐と、滑らかな共通二次曲面上の異双次数を排除。共通接線と独立中央三矢印から共通二次曲面の一意性。 |
| 共通評価因子による階数低下と共通二次曲面の排除 | `sep:septic-hankel-common-quadric-excluded` | 共通評価因子の商で第一三矢印が高々一次元なら同じ矢印で両旗が階数低下。共通二次曲面なし、交叉長さは高々二。 |
| 中央制限の安定性と共通接線の排除 | `sep:septic-hankel-central-stable` | 中央制限に階数一テンソルが出ると両旗が同じ矢印で階数低下。中央netは安定、共通接線なし。中央円錐曲線の四点交叉では係数列の任意の二列が独立。 |
| 階数九の点評価の退化と持ち上げ係数 | `sep:septic-hankel-rank-nine-fixed-evaluation-drop` | 転置次数二核を対称準同型と同定。共通点での評価階数は二または三で、持ち上げ係数に依存しない二つの等式で判定。 |
| 点評価階数二での復元と貼合せ候補の有限上界 | `sep:septic-hankel-rank-nine-evaluation-pencil` | 評価階数二では準同型を射影直線で復元し、補正方向は次数高々一。二表示を固定した対称(9,9)末端候補は高々2。 |
| 階数十の旗の核直線と二次持ち上げ | `sep:septic-hankel-ten-kernel-cubic` | 対称準同型は三次元。階数十の核直線は三次曲面の滑らかな開部分で一意に復元でき、中央補正は基点なし二次鉛筆の持ち上げから定まる。 |
| 階数十の左右核直線と右下の復元 | `sep:septic-hankel-ten-mixed-kernel-lines` | 右下は安定。異なる下側二表示でも両核直線で一意復元。双対数上も成立。 |
| 異なる下側表示での中央補正の積条件 | `sep:septic-hankel-ten-mixed-lift` | 基点なし二次鉛筆の持ち上げによる三等式が右下補正の Hankel 性と同値。中央貼合せを一般逆行列なしで判定。 |
| 旗を区別する Hankel 空間 | `sep:septic-hankel-ten-upper-lower-distinct` | 同じ側の異なる旗は異なる Hankel 空間を持つ。階数対 (10,10) では上側は両下側と異なる。 |
| 一点で交わる評価三次曲線の鉛筆 | `sep:septic-hankel-ten-point-pencil` | 三曲線が相異なり一組が共通二次式を持たないなら、三曲線は同一点を通る行列式鉛筆に属する。 |
| 三組の共通二次曲面の一致 | `sep:septic-hankel-ten-pairwise-quadrics` | 相異なる三曲線が組ごとに共通二次曲面を持てば、全曲面が一致し三曲線は同一鉛筆に属する。 |
| 階数十の右下の片側核直線復元 | `sep:septic-hankel-ten-single-kernel-line` | 固定二表示で右下の線型解空間は高々四次元。片側核直線だけで双対数上まで一意復元。 |
| 固定表示の補正方向の接条件 | `sep:septic-hankel-ten-correction-tangent` | 上下の射影補正方向の差の微分は末端合格のため単射を要する。始域は高々五次元。 |
| 固定三表示の貼合せ方程式と孤立解の上界 | `sep:septic-hankel-ten-fixed-gluing-bound` | 双次数 (9,9) の式で中央貼合せを判定。末端合格の射影対は高々 590490。 |
| 固定四旗の交叉を保つ接空間 | `sep:septic-hankel-ten-fixed-incidence-tangent` | 表示と交叉条件を保つ階数保存接空間の軌道商は補正方向の差の微分核に一致。 |
| 固定表示の交差ブロック末端微分 | `sep:septic-hankel-ten-cross-terminal` | 交差変位を含む固定表示の軌道商は中央形式の十二次元商への線型写像の核。 |
| 対称階数十の交差変位による排除 | `sep:septic-hankel-ten-symmetric-cross-dimension` | 交差関係空間が六次元以上なら末端不合格。五次元なら対称末端微分は六次元同型を要する。 |
| 上側補正の三次表示と有理数例の排除 | `sep:septic-hankel-ten-cubic-correction-example` | 補行の行列式平方を除くと三次。既知の有理数例では両向きで六点すべて縮約階数低下。 |
| 上側補正の核直線に関する線型性 | `sep:septic-hankel-ten-linear-kernel-correction` | 準同型の階数低下スキームが被約零次元なら補正は核直線の線型像。同型なら補正直線一つにつき候補は高々一つ。 |
| 四次元右下の被約階数低下の場合の排除 | `sep:septic-hankel-ten-mixed-four-reduced-excluded` | 左右の階数低下が被約余次元二なら、四次元の右下解空間は末端不合格。 |
| 共通成分を持たない四次元右下の排除 | `sep:septic-hankel-ten-mixed-disjoint-components` | 左右の階数低下が余次元二で曲線成分を共有しなければ、非被約でも末端不合格。 |
| 対称二表示の核直線による貼合せ判定 | `sep:septic-hankel-ten-symmetric-cubic-line` | 補正の線型写像が両側で同型なら固定二表示の末端候補は高々三。共通直線上の二つの三次式の最大公約式で判定。 |
| 共通二次式を持たない二表示の一般点排除 | `sep:septic-hankel-ten-generic-two-displays-excluded` | 有理数例を含む非空開上で指定二曲線を含む (10,10) 貼合せを全排除。 |
| 共通二次曲面の補正直線と階数二準同型 | `sep:septic-hankel-ten-common-quadric-rank-two-excluded` | 上側の階数低下が被約零次元で補正が同型なら、共通滑らかな二次曲面を持つ上下の貼合せを全排除。 |
| 上側補正の被約性の除去と対称共通二次曲面の排除 | `sep:septic-hankel-ten-linear-correction-nonreduced`, `sep:septic-hankel-ten-symmetric-common-quadric-reduced` | 上側補正は階数低下が非被約零次元でも核直線に線型。対称共通二次曲面は上下とも被約零次元なら補正の階数を問わず排除。 |
| 共通二次曲面の階数低下に対する被約性の除去 | `sep:septic-hankel-ten-common-quadric-nonreduced` | 階数低下が非被約零次元でも共通補正を随伴次数環で制御。対称なら両側零次元で全排除。 |
| 対称商の階数低下の零次元性 | `sep:septic-hankel-ten-symmetric-rank-drop-finite` | 全射を含む対称準同型空間の階数低下は長さ六。対称共通二次曲面の (10,10) を全排除。 |
| 右下の左右階数低下スキームの一致 | `sep:septic-hankel-ten-mixed-rank-drop-agree` | 左右の極大小行列式スキームが一致。四次元で共通階数低下が余次元二なら末端不合格。 |
| 非対称な右下解空間の次元上界 | `sep:septic-hankel-ten-mixed-dimension-two` | 右下解空間は高々三次元。三次元なら第二 net が対称化できるので非対称では高々二次元。 |
| 非対称な共通二次曲面の固定表示での有限上界 | `sep:septic-hankel-ten-mixed-quadric-finite` | 右下射影直線の補正次数は高々 3−e。上側残余二次曲線により固定表示の末端候補は高々 2(3−e)。 |
| 共通二次曲面の右下の階数二共通解 | `sep:septic-hankel-ten-quadric-common-rank-two` | 右下解空間は両側階数二の元を含む。次元一は階数十を排除し、一般の二表示で次元一。 |
| 非対称共通二次曲面の右下階数低下の長さ | `sep:septic-hankel-ten-quadric-single-drop` | 末端条件は二次元の右下解空間と長さ一の階数低下を強制。固定三表示で右下高々一点、貼合せ高々二。 |
| 共通二次曲面分岐の全排除 | `sep:septic-hankel-ten-common-quadric-all-excluded` | 上下同側の旗が同一評価点で階数低下し第二判別曲線が特異。対称・非対称をともに排除。 |
| 一点交叉の評価平方と階数九境界 | `sep:septic-hankel-ten-point-boundary-exclusion` | 階数九の補正分子は共通点の評価平方。一点交叉の一般の上下二表示で階数十を排除。 |
| 核直線の三次曲面と評価平方の例外条件 | `sep:septic-hankel-ten-point-exceptional-line` | 核評価は全点で階数二以上。評価平方による貼合せには一点評価の極大小行列式の次数五の共通因子が必要。 |
| 一点交叉分岐と非対称階数十の全排除 | `sep:septic-hankel-ten-point-all-excluded` | 次数五の評価退化因子が四次基点式を割る矛盾。残る階数十の候補は上下評価曲線が互いに素な対称配置のみ。 |
| 両側に (2,3) 旗がない滑らかな七次分岐の全排除 | `sep:septic-hankel-ten-disjoint-moving-excluded` | 固定第一 net と固定上側曲線で下側曲線が動く。軌道内では上旗の一意性と反対側の終点の消去空間から下旗が決まり、末端剛性と矛盾する。 |
| 同じ Hankel 表示の動く旗の二次元性 | `sep:septic-moving-hankel-two-flags` | 同じ表示の相異なる旗の始点は互いに素、終点交叉は一次元。二次核は高々二次元。 |
| 固定 Hankel 表示の旗の一意性 | `sep:septic-fixed-hankel-flag-unique` | 同じ抽象旗二個は同一点で階数低下するため不可能。旗全体が無限でも各表示の左右二次核は一次元。 |
| 点評価退化の剰余環表示と第二共通点 | `sep:septic-hankel-rank-nine-evaluation-secant` | 最大公約式が一次の階数二退化は第二共通点を与える。逆に二共通点なら両点・両表示の評価階数は二。消去多項式が単元なら退化は第一モーメントのアフィン直線。 |
| 二共通点を持つ対称階数九配置の末端排除 | `sep:septic-hankel-rank-nine-two-common-points-excluded` | 最大公約式が一次の場合、評価核の準同型は階数一で、その核は禁じられた(2,3)旗。二共通点を排除し、固定二表示で末端候補は高々一つ。 |
| 二旗の共通商と同時階数低下の射影判定 | `sep:septic-hankel-common-five-quotient` | 両旗は共通五次元商を直線で割って得る。階数低下は次数六のSegre射影のファイバー。同時階数低下を起こす結線の族はGrassmannianで余次元二。 |
| 同時階数低下を与える持ち上げ直線の個数 | `sep:septic-hankel-simultaneous-drop-fifteen` | 階数二束の切断に還元。単射・零次元条件で長さ15。明示した有理数例では相異なる15直線。 |
| 中央補正の交叉四次式上での値 | `sep:septic-hankel-cross-quartic-lift` | 相手のHankel超平面への所属を、二次持ち上げから計算する準同型の一次元核内のベクトルの消滅として判定。 |
| 四つの中央評価点からの接線方向の復元 | `sep:septic-hankel-four-central-points-projection` | 四点を中心とするSegre射影は一般次数二。接線が四点を避け、消去多項式が単元なら点評価階数二を排除。 |
| 四点射影の分岐を与える四次式の一次条件 | `sep:septic-hankel-four-point-ramification` | 留数により四次式鉛筆上の分岐条件が一次。評価階数三で基点を避ける分岐ファイバーに第二の階数一テンソルはない。 |
| 四点補間による対称準同型の多項式表示 | `sep:septic-hankel-four-point-pairing-polynomial` | 四点での補間と原点の二ジェット関係により、対称準同型を二次行列多項式の恒等式で表示。 |
| 第一モーメントの三変数族における補正と分岐の一致 | `ex:septic-hankel-ramification-first-moment-family` | 固定中央三矢印の上で第一モーメントを独立に変え、二つの一次条件の一致を標数零で検証。 |
| 分岐正規形での四次元旗と対称準同型 | `sep:septic-hankel-ramified-pairing-normal-form` | 分岐条件の下で四次元旗の九列を表示し、対称準同型の復元を行列式が混合係数の積となる三変数系に還元。 |
| 分岐正規形での点評価と補正の留数表示 | `sep:septic-hankel-ramified-correction-residue` | 混合係数の積が非零なら点評価は階数三。交叉四次式上の補正値は四根での一つの留数和。 |
| 分岐正規形での補正消滅と非退化分岐の排除 | `sep:septic-hankel-ramified-correction-vanishes`, `sep:septic-hankel-ramification-open-exclusion` | 一般係数の多項式恒等式で留数分子が交叉四次式で割れる。非退化な分岐範囲の対称(9,9)末端候補を排除。 |
| 四単点を持ち両接線が基点を避ける対称階数九配置の排除 | `sep:septic-hankel-reduced-four-point-exclusion` | 補正と分岐の一次式の比例を係数空間に延長。分岐方向が基点の場合も同時階数低下で排除。 |
| 中央交叉に重根がある場合の対称階数九配置の排除 | `sep:septic-hankel-nonreduced-four-point-exclusion` | 長さ四の剰余環で分岐とジェット係数を扱い、消去多項式が単元で両接線が台を避ける場合を重根込みで全排除。 |
| 消去多項式が非単元の場合の対称階数九配置の排除 | `sep:septic-hankel-nonunit-four-point-exclusion` | 射影の接条件を非単元へ特殊化し、単根・重根を含め両接線が台を避ける場合を全排除。 |
| 消去多項式が単元の場合の全排除 | `sep:septic-hankel-unit-tangent-base-exclusion` | 混合成分の対称化がスカラーを除き共通。接線が台に当たる場合も、接線の矛盾またはジェットによる同時階数低下で排除。 |
| 階数九の右下 net の安定性 | `sep:septic-hankel-rank-nine-bottom-stable` | 正方部分表現と商の縮約階数下界の和は10以上。階数九では厳密半安定型を全排除。 |
| 右下の左右縮約核の階数二スキーム | `sep:septic-hankel-rank-nine-bottom-six` | 左右各長さ6。旗の核直線と離れ、階数一は両 net の安定性で排除。 |
| 階数二スキームの第一旗への埋込み | `sep:septic-hankel-rank-nine-bottom-first-flags` | 左右の長さ6を第一(2,3)旗スキームへ閉埋込み。第一判別四次が滑らかならその有効因子。 |
| 左右の階数二因子と中央三平面 | `sep:septic-hankel-rank-nine-bottom-central-divisor` | 滑らかな第一四次では左右の像は中央消去元が定める余核束切断の同一零因子。第二netの対称性は不要。 |
| 滑らかな第一四次での右下対称化 | `sep:septic-hankel-rank-nine-bottom-forced-symmetric` | 共通因子の一点から同じ第一旗の関係空間を復元し、階数二以下の第一評価の不存在で右下netを対称化。 |
| 対称右下を固定した非対称貼合せ | `sep:septic-hankel-rank-nine-nonsymmetric-fixed-bottom` | 非対角商は二次元、交代部零・対称部同型。因数分解により転置を除いて高々一候補、両下旗の中央評価点は共通。 |
| 共通評価点からの右下netの線型復元 | `sep:septic-hankel-rank-nine-bottom-linear-reconstruction` | 固定第一・中央三平面で線型空間の次元3なら右下は一意、次元4なら候補核は射影平面に入る。 |
| 固定旗における右下の一次復元 | `sep:septic-hankel-rank-nine-bottom-infinitesimal-reconstruction` | 固定右下微分に合格し、復元空間が3次元なら固定旗末端階数24。4次元なら軌道外の接方向は高々2次元。 |
| 対角階数を上げる変位と右下の交代方向 | `sep:septic-hankel-rank-nine-moving-skew` | 上側の階数九を破るスカラーは右下の核上の変位を指定し、その交代方向は軌道を除いて一意。 |
| 階数保存の上側一次変位の二障害 | `sep:septic-hankel-rank-nine-preserving-two-obstructions` | 復元空間3次元では、再構成した右下の一次対称化と補正写像の交代部零が持上げの必要十分条件。 |
| 一般 Hankel 係数での非対称階数九の排除 | `sep:septic-hankel-rank-nine-nonsymmetric-generic-excluded` | 右下が同じ上側旗の商になり、中央評価での一意性から三次判別式が比例。非空開で全評価点を排除。 |
| 同じ旗の商となる非対称階数九の排除 | `sep:septic-hankel-rank-nine-nonsymmetric-same-flag-excluded` | 共通核なら三次判別式が比例、異なる核なら中央三平面を固定した非軌道一次変位が生じる。滑らかな第一四次では復元空間4次元が必要。 |
| 四次元復元空間の係数正規形 | `sep:septic-hankel-rank-nine-exceptional-normal-form` | 10係数のずれたHankel列に正規化。例外射影の閉包は余次元2で、全評価点が例外となる滑らかな第一四次の実例もある。 |
| 例外右下復元の四次因子表示 | `sep:septic-hankel-rank-nine-exceptional-quartic-algebra` | 復元空間は長さ4の四次代数の双対。右下関係空間は固定Hankel四平面に明示二元を追加して得る。 |
| 例外右下の階数一評価 | `sep:septic-hankel-rank-nine-exceptional-rank-one-arrow` | 四次因子が中央評価点を避ける場合、右下の追加関係は共通矢印方向と二平面のテンソル積。右下はそこで階数一。 |
| 中央評価点を避ける四次因子の排除 | `sep:septic-hankel-rank-nine-exceptional-disjoint-excluded` | 共通矢印で上旗が階数低下し上対角判別式が零、右下は階数一。第二七次の滑らかさに反する。 |
| 評価階数が三の整第一四次での階数九の全排除 | `sep:septic-hankel-rank-nine-smooth-first-fully-excluded` | 四次因子の境界でも第三矢印で右下階数一と上側判別式零が重なる。整第一四次で全評価階数3なら(9,9)は全排除。 |
| 整第一四次の階数二評価と中央評価点 | `sep:septic-hankel-rank-nine-integral-corank-two-finite` | 左右の長さ6を中央射影平面の退化スキームで比較。固定第一Hankel表示で階数二評価点一つにつき許される中央評価点は高々6、次命題で5に改善。 |
| 階数二評価の例外点の二変数形式 | `sep:septic-hankel-rank-nine-corank-two-apolar-exceptions` | 評価核は二次形式の一次式倍。中央評価点はその根または共通アポーラー五次式の根で、一評価につき高々5、全体で高々15。 |
| 共通アポーラー五次式での統一上界 | `sep:septic-hankel-rank-nine-common-quintic-exceptions` | 共通五次式があれば全評価の中央候補は同じ五次式の根。重根も含む。 |
| 被約共通アポーラー五次式の排除 | `sep:septic-hankel-reduced-apolar-quintic-excluded` | 五評価の縮約階数下界が左右核二平面を強制し、五点の二次式一次元性から第二の正方部分表現を得て矛盾。 |
| 重根を含む共通アポーラー五次式の排除 | `sep:septic-hankel-apolar-quintic-excluded` | 長さ5の評価スキームの閉埋込みと二次式一次元性から、整第一四次・滑らかな第二七次で共通五次式を全排除。 |
| 中央核直線の残余と右下の対称化 | `sep:septic-hankel-rank-nine-integral-residual-symmetry` | 整第一四次の残る(9,9)では唯一の中央核直線を除いた左右の残余は同一の長さ3。右下netが対称化される。 |
| 整第一四次の残余復元空間 | `sep:septic-hankel-rank-nine-integral-residual-linear-kernel` | 右下核が入る復元空間は4次元で、対称条件の双対核は唯一の中央核直線に対応する階数一方向。 |
| 整特異第一四次の右下候補の二計算形 | `sep:septic-hankel-rank-nine-integral-residual-charts` | 階数二矢印は二根型と重根型。上旗の核ペンシルを避けるので右下候補はアフィン二平面で、追加関係はパラメータの一次式。 |
| 固定二行による右下の階数・対称化判定 | `sep:septic-hankel-rank-nine-integral-residual-two-row-test` | 可変なのは第三行のみ。階数九は高々3×3の単射、対称化行列式は斉次三次で可逆な核元を別途検査。 |
| 整特異第一四次の固定旗末端微分 | `sep:septic-hankel-rank-nine-integral-residual-jacobian` | 共通残余が一次まで固定され、対称化三次式と交代補正三成分の二変数Jacobi階数2が固定旗末端階数24と同値。 |
| 残余階数九での重根型排除と第二共通点 | `sep:septic-hankel-rank-nine-residual-second-evaluation` | 重根型では中央形式が従属して排除。二根型では上側と両下側の評価三次曲線が第二評価点を共有。 |
| 第一階数二評価と整第一の階数九を全排除 | `sep:septic-hankel-first-corank-two-excluded`, `sep:septic-hankel-integral-first-rank-nine-excluded` | 評価の核二次形式からHankel旗の禁じられた(2,3)部分を作る。整第一四次では(9,9)が全て消える。 |
| 第一判別式の直線因子の排除 | `sep:septic-hankel-first-line-component-excluded` | 直線上の対称階数3束は次数の偶奇に反する。整でない第一は二次曲線二本または二重二次曲線。 |
| 一線交叉Hankel分岐での階数九の全排除 | `sep:septic-hankel-all-first-rank-nine-excluded` | 二円錐曲線・二重円錐でも左右因子比較と交代解排除が成立し、(10,10)のみ残る。 |
| 階数十の中央補正と三つのHankel空間 | `sep:septic-hankel-ten-three-hankel-corrections` | 第二の対称性なしに右下補正は上側・左右下側の全Hankel空間に属す。交わりは4次元以上。 |
| 同じ下側Hankel空間での対称化 | `sep:septic-hankel-ten-same-bottom-hankel-symmetry` | 左右の評価三次曲線が一致すれば抽象旗も一致し、第二net全体を対称化。 |
| 共通滑らかな二次曲面上の評価三次曲線 | `sep:septic-hankel-ten-common-quadric-rulings` | 異なるruling型は長さ5の共通アポーラー因子を生じ排除。三曲線が載る場合は同じruling型の一つの鉛筆。 |
| 共通特異二次曲面の排除 | `sep:septic-hankel-ten-common-quadric-cone-excluded` | 円錐面解消上の交叉長4に頂点の寄与1を加えると共通アポーラー五次式が生じる。 |
| 二評価曲線の交叉長の二分 | `sep:septic-hankel-ten-evaluation-curve-intersection-dichotomy` | 共通二次式がなければ交叉長≤1。あれば一意な滑らかな二次曲面上で同ruling型、交叉長4。 |
| 互いに素な二評価曲線と第三表示 | `sep:septic-hankel-ten-disjoint-pair-no-third` | 共通四空間に三次逆系はなく、一次シジジーを二曲線に分解すると第三曲線は片方と一致。 |
| 共通二次曲面の基点と第一部分鉛筆 | `sep:septic-hankel-ten-quadric-base-first-pencil` | 長さ4の基点から第一の二次元部分鉛筆。鉛筆の判別因子は重複度込みで基点と同型、残る共通Hankel方向は階数2の二次汎関数。 |
| 共通二次曲面のruling低階数曲線 | `sep:septic-hankel-ten-quadric-ruling-low-rank` | 繊維制限の二次式の外積から階数≤2の有理正規曲線。中央補正直線への射は次数2–4。 |
| 対称階数九分岐の末端条件による排除 | `sep:septic-hankel-symmetric-nine-fully-excluded` | 非単元で接線が交叉の台に当たる最後の分岐を、共通根での混合係数と接空間の方程式で排除。対称(9,9)は全排除。 |
| 不安定Schur候補のPetri制限 | `ptd:three-types`, `ptd:rank-reduction` | conciseを仮定せず三型へ限定し、Wでは(a,b,r)が三組。手証明と整数列挙を点検。候補の不存在は未証明。 |
| Borel固定点の全分類 | `bfb:section`, `bfb:five-six-ranks`, `bfb:unique-fixed-point` | n=5,6の全17/55型で安定ならκrank≥16,18。n=7の全373型の非canonical部分を普遍支持、開軌道、多項式End、Schur補行列、gauge正規形で排除。零係数の枝も含めQ上で恒等式を確認。 |
| 古典的netの認識・復元 | `clr:section`、BKM Models Theorem 1.1 / Proposition B.6、Bundles Theorem 1.1 | S29のP29開集合表示、滑らかな交代netとV22の同型類の全単射、幾何的有限判定を証明・独立点検。BBW表を整数列挙で確認。既知分類の具体化。 |
| MU の被約形式 hull | `loc:reduced-hull`、Keller / LVdB / VdB / Yekutieli / LPT | 本文に完全証明、複数AIの独立監査。9次元と2次元の二成分、full hull は非被約 |
| 法則空間と I8 の完成局所環 | `loc:law-scheme`, `loc:transverse-a1`, `loc:incidence-scheme` | 軌道の滑らかな因子245 / 68。全域の成分分類ではない |
| 非可換成分と可換 locus の集合としての交点 | `mod:geometric-intersection`、KPS / Polishchuk | 指定数値型では MU 軌道だけ。局所の被約交差は上の局所定理で別途決定 |
| 第一関係の net と completion | `net:jordanian`, `cla:relative-rigidity`, `cla:symmetrizable-smooth` | Q 上の厳密計算と幾何的証明。MU/Jordanianの両fiberの全AS点を大域的一意性で決定。一般netの網羅は未証明 |
| 内在的 Serre 反標準環の Hilbert 級数 | 主稿 `hel:serre-ring` | 全次数で通常の反標準環と一致。明示的 Euler 補正模型との同型は未証明 |
| 非零 B_t の Hochschild 剛性 | 主稿 `der:rigidity`、[コード](../scripts/compute_hochschild.py)、[証明書](../certificates/hochschild_t1_mod1009.json) | 計算機補助証明。有理数による結合律・導分性、mod1009 の二つの非零小行列式を実行確認 |
| 非零 Cartan 微分 `d₂:V₈→V₁₂` | 主稿の混合障害の節、`der:rigidity`, `der:outer-derivation` | 重み、実際の導分の持上げ、局所化したスペクトル系列による証明。全局所変形空間は含まない |
| HH¹ の HH³ 上の一つの冪零 Jordan block | 主稿 `mix:gerstenhaber` | cochain 上の冪零性と随伴次数付きの E³≠0 による証明。正次数の Gerstenhaber 構造を決定 |
| 可換 Fano 三様体の導来圏ではない | 主稿 `der:nongeometric` | HH homology、Fano 分類、HH² の相違による帰結 |

形式証明器、外部査読、独立した人手による全体確認は未実施である。


第一が三直線、第二が M⁶M′ の場合は、M′ の双対点が第一の重複直線上にある。特異な第一矢印 D と第二の六次元巡回部分を得て、全縮約階数を rank K + rank D + rank(ker D → coker K) に還元した。この表示から階数20の全5493配分を列挙し、全てで重み別末端Petri単射性が破れるため、この分岐を排除した。主稿 `loc:jordanian-boundary-three-lines-two-lines-excluded`。

四直線と七重直線の組では、第一の中心矢印は階数二で X=[ab,D]、ba=bDa=0。階数一の冪単持上げ ab の共通支持は三以上。固定第一関係の有限性と末端Schur性により、第一だけにトーラスが見える場合も排除した。残る支持での両端条件は未判定。主稿 `loc:jordanian-boundary-four-lines-sevenfold`。

四直線と七重直線で共通支持が三なら、第四固有値は固定した第二netと三座標のデータから定まる七行行列束の階数低下点であり、高々七候補。三座標の縮約階数と第二pencilの一般階数の和が20を超えれば、そのpencilの正則根に限る。主稿 `loc:jordanian-boundary-sevenfold-three-support`。

第一が三直線以上、第二が双対な七重直線の場合、第二pencilの一般階数六では左右最小指数が二以下で、正則部分は少なくとも二次元。安定なら一般階数は五または六で、六では左右とも一または二。主稿 `loc:jordanian-boundary-sevenfold-minimal-indices`。

七重直線の第二pencilの一般階数六で左右いずれかの最小指数が二なら、正則根は高々二つ。混合指数(1,2),(2,1)では正則部分の重根が必要。主稿 `loc:jordanian-boundary-sevenfold-regular-roots`。

四直線と七重直線の縮約を、第二の可逆矢印の逆行列に線形な階数補正へ還元。一般階数六で支持条件を満たすとき、正則部分が全て一次blockで、根が第一の四点または指定有理函数の零点に限られる場合を、縮約階数のスカラー変形と末端Schur性により排除した。主稿 `loc:jordanian-boundary-sevenfold-bordered-rank`。

四直線と七重直線で一般階数六かつ支持条件を満たす場合、正則Jordan blockごとの定数補正階数を根と大きさから計算できる。可逆矢印の非零スカラー倍の必要候補は小行列式の最大公約式の単根で、個数は定数補正階数以下。主稿 `loc:jordanian-boundary-sevenfold-jordan-correction`。

四直線と七重直線で共通支持四・一般階数六の場合、異なる正則根ごとの最大Jordan長の和（第一側の四点では一を引く）は二以上。二次元の第一係数のうち定数補正に見えない方向があると始点接空間条件に反する。主稿 `loc:jordanian-boundary-sevenfold-full-support-jets`。

四直線と七重直線の一般階数六で支持条件を満たす場合、正則部は少なくとも四次元で、安定なら最小指数は(1,1)。正則部四では可逆矢印のスカラー候補は高々一つ。主稿 `loc:jordanian-boundary-sevenfold-regular-size`。

四直線と七重直線で第二pencilの指数が(1,1)なら、第一側の四点に載る正則Jordan blockは高々二つ。可逆矢印による右特異blockの始点像は対応する評価像の共通部分に入り、右特異blockの終点とは交わらない。主稿 `loc:jordanian-boundary-sevenfold-evaluation-blocks`。

四直線と七重直線で指数(1,1)の場合、正則部分で可逆なpencil方向の冪単持上げは正則部分上で非零。正則部分が相異なる四単根の場合を排除し、作用像が一次元ならその核を正則根の方向に制限。主稿 `loc:jordanian-boundary-sevenfold-nonzero-regular-action`。

四直線と七重直線で指数(1,1)の場合、正則部分への冪単作用が消える方向は単根でも可逆方向でもなく重根。重複度(2,1,1)では作用像は一次元で、その核は唯一の二重根方向。主稿 `loc:jordanian-boundary-sevenfold-vanishing-double-root`。

四直線と七重直線で指数(1,1)、正則根の重複度(2,1,1)の場合、二重根は長さ二のJordan blockで第一側の四点の外にある。半単純二重根と評価点上の二重根を冪単block方程式で排除。主稿 `loc:jordanian-boundary-sevenfold-semisimple-double-excluded`。

四直線と七重直線で指数(1,1)の場合、冪単作用が正則部分で消える方向は正則部分の階数二以下。複数根ならその方向は非半単純な三重根以上。従って重複度(2,1,1)を全排除、(2,2)は忠実な作用のみ。主稿 `loc:jordanian-boundary-sevenfold-zero-action-rank`。

四直線と七重直線で指数(1,1)、重複度(2,2)の場合、共通支持上にある根は長さ二のJordan型であり、対応する一般固有空間への作用の核を定める。両根が共通支持上にある場合は、可逆矢印のblock方程式で排除。主稿 `loc:jordanian-boundary-sevenfold-two-double-evaluations`。

四直線と七重直線で安定な一般階数六の第二pencilは正則部四の場合を全排除。残るのは転置を除き指数(1,2)、aの支持三・bの支持四、正則部三次元で相異なる二根ともaの支持上。階数下界の等号と補正像の包含で得た。主稿 `loc:jordanian-boundary-sevenfold-rank-six-tight`。

四直線と七重直線の組では、第二netが安定な場合を全排除。一般階数六の非対称支持は左特異blockの二矢印の像の和が三次元になることで矛盾。一般階数五は評価行列の階数≤1と冪単方程式から、正則部零、一の双方を排除した。主稿 `loc:jordanian-boundary-sevenfold-stable-excluded`。

四直線と七重直線の第二netで安定因子の次元二は排除。因子次元1,3,4,5,6の縮約階数は順に2,11,≥11,≥14,≥16。組成分割は6+1、5+1+1、4+1+1+1、3+1+1+1+1に限られる。主稿 `loc:jordanian-boundary-sevenfold-stable-constituents`。

四直線と七重直線で非一次因子と一次因子商を固定した拡大に、末端有限性から次元不等式を得た。3+1⁴では商の縮約階数9かつEnd次元≥5、6+1では六次元因子の階数17または18。4+1³で因子階数11・商階数6なら商は分裂。主稿 `loc:jordanian-boundary-sevenfold-extension-low-ranks`。

四直線と七重直線の3+1⁴では、三次元因子の縮約余核から一次因子のconnecting mapは階数一と判明。商は(E₀₁,E₀₂)の三次元加群とxの直和に限られ、三次元安定因子を部分に取った向きでaの支持三を排除。主稿 `loc:jordanian-boundary-sevenfold-three-factor-quotient`。

四直線と七重直線で、右指数一の場合の可逆矢印の行変形と固定第一関係の有限性により3+1⁴と4+1³を全排除。6+1の安定因子は縮約階数18、5+1+1の安定因子は階数十五以上。主稿 `loc:jordanian-boundary-sevenfold-small-constituents-excluded`。

四直線と七重直線の5+1+1を全排除。残る6+1で指数(1,1)の場合、可逆矢印のS=B_WRとH=B_LWに対し、ker Hはim Sに含まれる重根の固有直線で、im Sは正則作用素で不変。主稿 `loc:jordanian-boundary-sevenfold-five-constituent-excluded`。

四直線と七重直線の6+1で、六次元安定因子の一般pencil階数四を評価行列の階数二と多項式因数分解で排除。一般階数五の左右指数は(1,1)、または右指数二かつbの支持三に限る。主稿 `loc:jordanian-boundary-sevenfold-six-pencil`。

四直線と七重直線の6+1で指数(1,1),(2,2)を排除。六次元因子を部分に取った向きで指数(2,1)、支持(a,b)=(4,3)に限り、転置側の評価行列とその特異部分は階数一、特異部分は零行を持つ。主稿 `loc:jordanian-boundary-sevenfold-six-asymmetric`。

四直線と七重直線の6+1を転置した向きで、特異評価部分の零行は唯一でその点は正則根。可逆矢印の右特異始点から左特異終点への成分は単射で、像はその評価点の像。零行の点の半単純二重根は排除。主稿 `loc:jordanian-boundary-sevenfold-asymmetric-zero-root`。

第一が四直線で第二が非零のJordanian AS境界を全排除。七重直線の6+1の残余で評価行列は可逆二次blockの対称性を強制するが、正則部分で零となる冪単生成元の両端方程式がそれに矛盾。主稿 `loc:jordanian-boundary-four-lines-nonzero-excluded`。

第一三直線と第二七重直線では第一中心矢印は階数二。第一の共通冪単持上げは階数一でDの重根が長さ二Jordan型、または持上げが(3,1)で明示的な固有値関係を満たす。主稿 `loc:jordanian-boundary-three-lines-sevenfold-first`。

階数一では伝達関数hの恒等零をSchur性とトーラスの議論で排除。第一netはD固定・スカラー・同時転置を許してhの分子の射影類ごとに高々一形。一般階数六の第二pencilでは正則・特異blockの補正を決定し、全補正零を排除。階数六では正則部分の大きさmと特異補正σにm＋σ≥4、σ≤1が必要。指数(2,2)を排除し、安定(2,1),(1,2)は分子が第一の根で消える場合に限る。等号では補助写像の合成が零。両側巡回なら最大block長から根の重複度を引いた正部分の和が二以上。等号を多項式の可除性に移して(1,1)を排除。混合指数は正則部の最小多項式を第一の非巡回側に一致させ、二つの冪単持上げの交換関係により排除。一般階数五も補助写像の階数一と剰余多項式の可除性および冪単方程式で全排除。階数一持上げで第二netは厳密半安定に限る。厳密半安定の分割は6+1、5+1+1、4+1+1+1、3+1+1+1+1。安定因子の縮約階数下界は次元3,4,5,6で11,12,15,18。6+1の因子階数18・連結写像零。3+1⁴の商は共通像を持つ三次元加群とxの直和で、aは巡回。可逆矢印の行変形と末端有限性で三・四・五次元因子を排除。6+1の残る混合指数も、評価の階数一と剰余多項式・冪単方程式で排除。階数一持上げは全排除し、Jordan型(3,1)のみ残る。主稿 `loc:jordanian-boundary-three-lines-rank-one-excluded`。 残るJordan型(3,1)は第一netを一形に正規化し、縮約階数20を14次正方行列の階数6に還元。第二pencilの一般階数六では重み付き評価退化数≥4。可逆矢印のスカラー候補は小行列式の最大公約式の単根に限る。階数六の重み付き退化数は4と積の二つの階数補正・残余階数の和に等しい。安定で階数六なら重根の矢印階数≤5。指数(2,2)は根零の一次block二つに限った上で冪単方程式により全排除。非対角補正に根零の一次block数の下界を加えると正則部は四次元以上となり、混合指数も全排除。安定階数六は(1,1)に限り、商上のトレース条件により根零で長さ二のJordan blockが必要。一般固有空間から評価余核への写像は非零で、根零の可逆矢印成分に固有値−1を強制。商上の冪単作用により右特異始点から左特異終点への成分は零。根の重複度(2,1,1),(2,2)と長さ二block二つを排除し、正則部は根零の長さ二一つと一次二つ、一次は両方零または零と±1。正則部の全根零の場合と根+1に一次blockがある場合をトレースと冪単方程式で排除。根零の長さ二・一と根−1の長さ一も対角成分・跡と冪単方程式で排除し、(3,1)持上げで安定な第二pencilは一般階数五に限る。安定階数五では正則部なしと根0,±1以外を核と像の条件で排除し、評価余核の交換子方程式から根±1も排除。左右各二つの指数一と根零の一次正則blockだけが残る。根零の最後の安定階数五も評価余核と冪単方程式により排除。第二netは両持上げ型を通じ厳密半安定に限る。(3,1)の組成分割は6+1、5+1+1、4+1+1+1、3+1⁴。三次元因子は核・像を保つ一変数変形で排除。残る三分割では標準形の向きで非一次因子は一意な安定商。縮約階数下界は次元4,5,6で12,15,18、6+1では18かつ連結写像零。6+1の階数保存拡大は一次元で、商pencilは一般階数五、指数(1,1)、正則部は根零の一次三つまたは長さ二・一。中間項は右指数零・左指数一で長さ二の正則blockを一つ加える。4+1³では一次因子部分の階数6とY=Z²が同値。左評価条件と冪単方程式により6+1を全排除。5+1+1は一次因子部分が分裂し、商階数16・階数保存拡大次元2・正則部は根零二形。5+1+1の全体は一般階数五・右指数(0,0)・正則根零。5+1+1は排除。商の冪単方程式はK=0と長さ二の正則blockを強制する。可逆矢印の逆行列を階数一だけ変位させると縮約行列が一定で、安定商の不変量 (det B)²/(det S det H) が変わるため、末端有限性に反する。4+1³も排除。四次元安定商の最小指数は(1,1)で、一次元正則部の冪単方程式は1=h₂g−ps₂を与えるが、h₂g∈{−1,0}、ps₂∈{0,1}で矛盾する。三直線・七重直線の分岐は全排除。主稿 `loc:jordanian-boundary-three-lines-j31-four-excluded`。
