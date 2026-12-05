# 主題別研究ノート

2026-12-05 / v0.17

研究の再開は [現行方針](../00_research_plan.md) と [AGENTS.md](../AGENTS.md) から行う。本書は現在有効な知識を整理し、主稿の証明を全文重複しない。

## 1. 何を既知として扱うか

MU 量子化自体は Pym15 §4 Example 4.4 に明記されている。UDF、各入力での有限和による代数化、同変層・部分スキームの量子化を新しい存在定理として提示しない。先行研究の具体的比較は [literature.md](literature.md) を参照する。

中心・Ore 局所化の一般論は Beck–Lecoutre、二十面体不変式は Klein の理論、最高重み環の構造は complexity-one の Cox 理論と比較する。Faenzi の同変例外列も既知の入力である。

研究の中心は Faenzi 型 AS-regular Z 代数の全分類である。現在の基盤は、全域の有限 thread への復元、MU の被約形式二成分、第一 net と completion の厳密計算である。既知の復元・量子化の一般論と本型の具体的帰結を分け、新規性の最終確認は未了とする。

## 2. 主張・依存・証明の所在

| 主張 | 入力・証明所在 | 現在の状態 |
| --- | --- | --- |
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
| Jordanian境界の自己同型制限 | `loc:jordanian-boundary-symmetry` | 境界ASでdim HH¹≥2。両端Schurからstabilizer→PGL(B)単射。smooth第一quartic・第二septicはこの境界外。高対称ASをMUへ限定する証明は未完成。 |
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
| smooth septicの小さい半安定分割 | `sep:rank-eight-normal-form`–`sep:small-partitions-excluded` | 安定二次因子のκrank≥8、等号の両巡回標準形から一次因子との階数保存拡大が両方向で零。1⁴とSchurな2+1+1を全排除。Γ Ext¹=kerμと反復拡大でp=qも扱う。2+2、3+1、安定N4は未解決。 |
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

## 3. 二つの模型を区別する理由

- **切断環模型**：`A_t^(λ)`。各通常次数は元の切断環と同じで、qgr による非可換射影空間を与える。通常の環中心は λ に依存する。
- **導来模型**：`B_t=End(T)^op` の Jordanian 変形。道を左から右へ読むため、完全 **左** 加群の圏 `Perf_l(B_t)` を用いる。

両者は可換ファイバーと一次 Poisson 方向を共有するが、同じ一次変形類だけでは全次数・有限パラメーターの同値は決まらない。この比較では、Pym の同変束の量子化から比較用加群を作り、Ext 消滅・生成・自己準同型環を具体的に点検することから着手する。

導来模型の非可換 Fano 性はこれらの比較に依存せず証明した。Faenzi の中央の列は完全強例外な束の列であり、長さが次元+1なので helix の全項も束となる。BP94 の判定から中央の helix は幾何的。相対 mutation は有限回の cone で構成でき、固定した二対象間の RHom は C[t] 上完全である。その導来ファイバーの高次 Hom が非零になる閉集合はトーラス不変で、0を含まないので空である。無限個の消滅条件にも、それぞれこの議論を適用できる。

この方法は、閉軌道の消滅と、その閉軌道に特殊化する推移的な開軌道を持つ同変な族で再利用できる。別の研究への適用では、相対 perfection、mutation の基底変換、中央 helix の幾何性を個別に確認する。

第三の比較対象として、構造対象 P₃ と逆 Serre 関手 T=S⁻¹[3] から `R^Ser_τ=⊕Hom(P₃,T^mP₃)` が内在的に定まる。Loginov–Orlov Proposition 2.7 により `qprf(R^Ser_τ)≃Perf_l(B_τ)`。Hilbert 級数は `(1+10q+10q²+q³)/(1−q)⁴` であるが、この事実だけで A^(λ) と同定しない。

群作用の逆代数に関する符号は一次類を `π` と `−π` の間で交換し得る。指定した Poisson 類には `t↦−t` で合わせられる。剛性や非零ファイバーの同型類には影響しないが、明示的な比較写像では規約を固定する。

## 4. 剛性の計算が言っていること

相対 cochain の次元は `(4,251,915,672)`。非零パラメーターを1に正規化すると、δ¹ の247次小行列式は `370 mod1009`、δ² の668次小行列式は `243 mod1009`。非零なので標数零の階数もそれぞれ以上である。

結合律により `δ²δ¹=0`、また `247+668=915` だから、二つの下界は同時に等号であり `HH²=0` が従う。これは有限体の値を標数零へそのまま推測する議論ではない。中心が一次元で δ⁰ の階数が3であることと合わせて `(HH⁰,HH¹,HH²,HH³)=(1,1,0,4)` を得る。

可換点では `(1,3,12,14)` となる。剛性単独から全変形の網羅は従わない。被約形式 hull の二成分性は、以下の Poisson pair 比較を加えて証明する。full hullのnilradical指数3・平方の長さ699・接錐は決定した。残る有限係数の同値類は未決定である。

非零パラメーター上では族は代数的に自明化できる。H に内的導分 `ad(e₀/2)` を加えると全 Hom 成分の重みが整数になり、E の重みは1のままである。そのトーラス作用が t を線形に変えるためである（主稿 `der:isotrivial`）。従って可換 MU は、剛性を持つ非可換 Fano minifold の非自明な特殊化として現れる。

### 局所モジュライと成分の接合

固定した Hom 六空間に対する積のスキーム `L⊂A^915` と基底変換群 `Γ`（次元251）を用いる。接空間は `ker δ²`、軌道接空間は `im δ¹`。非零点では両者の次元247が一致するので、その点は滑らかで軌道は開、軌道閉包 `C_nc` は247次元の既約成分になる。MU 点の軌道は245次元で、可換9方向を加えた254次元の形式族が閉埋込みを与える。従って可換族を含む別成分が同じ点を通る。全 Kuranishi 写像なしで得られる結論である。

非 MU の可換 V22 の自己同型群は次元0または1なので、その代数の Γ 軌道は248または247次元。247次元の開軌道の境界は高々246次元であり、これらの可換点は入れない。MU 上で指定した数値類の束は Polishchuk の一意性により固定列と同型である。ここでは完全例外列が K0 の基底をなし、Euler 形式が非退化なので数値類の一致が K0 類の一致を意味する。従って `C_nc∩L_geom=Γ·b0` が集合として成立する。

helix の `a_τ` と有限 thread の形式変形は DDL Theorem 5.15 で同値。非零点でも ELO の `QMod(a_τ)` と canonical helix を使えるため、Pym の `A_τ` と比較する必要はない。Noether 性を自動仮定せず、tails quotient と Z-generating 性を DDL Proposition 3.2 / Lemmas 3.7–3.8 により確認する。

「可換」は可換三様体由来という意味で、B0 自体も通常の意味では非可換。非零族は同型だが特殊ファイバーが異なるので、二つの点を区別する分離的な粗モジュライへそのまま写せない。剛性と退化の両立はスタックまたは軌道閉包で理解する。被約形式 hull の二成分とその交わりは次の比較で決定したが、full hull の冪零構造と全域の成分分類は残る。非可換枝自体は原点で A1 特異点を持つ。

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

### 滑らかな第一判別曲線と端因子の認識

4×4 net Nのdetが滑らかな四次曲線Cを定める場合、0→O(−2)^4→O(−1)^4→i_*L→0からdeg L=2、H*(L)=0を得る。転置はω_C⊗L^-1に対応し、対称化はL²=ω_Cと同値である（Beauvilleの既知理論）。右核埋込みC→P³はL^-1(2)、左核埋込みはL(1)による。

最小端因子D3(N)はCとscheme同型で、全点κrank7である。q∈P(R)に対してF_q=〈N_bq〉^⊥、C_q=ker(B*⊗F_q→R*)から復元する。逆向きにはcokerκの線型形式zを用い、圧縮の排除からrank z=2、rank ψ=3を得る。cokerκの射影化から種数3曲線への射は定数となり、Schur性でfiberが一点だから余核は1次元である。非被約基底ではminor消滅と部分束を使い、閉点の全単射で代用しない。詳細は `ptd:smooth-quartic-endpoint`。

MUのD4は点評価によりMU三様体と一致し、古典開にも伝播する。点対の自然な非零Homが(4,3)/(3,4)型のSchur拡大を排除する。最小端因子と拡大写像を同時に扱う残りの問題は [completion_extensions.md](completion_extensions.md) に整理する。

### 第一 net と局所 completion

第一関係 R を4×4行列の net とみる。既知の族では

\[
\det M_t=\tfrac12q_t(q_t+12t^2x_0^2),\qquad q_t=x_0x_2-x_1^2-tx_0x_1.
\]

MU では二重二次曲線で共通可逆 symmetrizer が一次元。非零点では symmetrizer はなく、二つの滑らかな二次曲線が [0:0:1] で交点数4を持つ。共通 symmetrizer が一次元・可逆な locus S29 は滑らかな既約29次元である。Faenzi の自然な合成写像の核から可換族は S29 に入り、I8 の可換77次元枝から PGL7 の48方向を除くと、MU で S29 と étale 局所同型になる（`net:classical-germ`）。従ってこの形式近傍では対称化可能な第一 net の Artin 変形に可換 completion が存在し、基底変更を除き一意。全 S29 や遠方の fiber の分類ではない。

| 量 | MU | 非零 Jordanian |
| --- | ---: | ---: |
| I8 接空間 | 80 | 70 |
| 第一 net への接像 | 32 | 22 |
| 第一 net の GL4×GL3 軌道 | 20 | 22 |
| 第一 net を固定した fiber | 48 | 48 |
| その GL7 stabilizer | 1 | 1 |

fiber の接次元と PGL7 軌道の次元が48で一致するため、fiber は両点で滑らかで軌道は開。従って固定第一 net の completion は局所的に一意。48方向を除いた slice は第一 Grassmann の形式近傍へ閉埋込みになる。MU の接像32が全接空間に等しいことだけでは、すべての net が高次に completion を持つと結論できない。

MU第一関係のトーラス同変completionについて、C,Fの指標をV6型とし、u1…u6 h0h1h2h4h5h6 ℓ2≠0のchartを分類した。14本の基底直線を結ぶ13辺が木なので対角基底変更で正規化できる。κの各weight blockはcorank≤1で、rank20条件のidealは八個のdeterminantのidealに等しい。そのGroebner基底は `(h,f0+12,f1+10,f3+6,f4+4,f5+2)`、従ってMU一点である。この計算が扱わないchart外も含め、AS completionは主稿 `mug:global-uniqueness` の別証明でMU一軌道と決定した。有限incidenceの非AS点の分類とは区別する。

古典的な net では、apolar二次生成の有限判定（cubic multiplication rank20）を導入した。対称化可能なS29に属してもrank-one quadricを含めばこのrankは下がる。交代netの全形式rank6という条件も、等方三様体のJacobian rank9を保証しない。明示例ではrank8、四変数二次項のHessian det−4でnodeとなる。Mukai02の非退化性はN∧V*がdecomposable 3-formを含まないという別の条件なので、用語を入れ替えない。

再現コードは `scripts/verify_classification.py`。Q 上の包含・核・接写像を計算し、大きい overlap のみ mod1009 の階数下界と Q 上の明示核の次元下界を突き合わせる。canonical tensor は (4,3,7,8)、隣接関係次元 (4,14,4,14)、三次 overlap (8,4,3,7)、四次 overlap (1,1,1,1)。四次 potential は符号付き循環和 w−ρw+ρ²w−ρ³w を使う。支持空間の計算は各回転成分の±に依存しない。

### MU 第一関係での concise な非AS境界

`equivariant-completion.tex` の標準SL2第一netの基底を用い、第二の積の三行列を

\[
\beta_0 c_i=u_i f_{i-1},\quad
\beta_1 c_i=h_i f_i,\quad
\beta_2 c_i=\ell_i f_{i+1}
\]

とする。範囲外の項を零とし、係数は

\[
u_i=2i\ (1\le i\le6),\quad
(h_0,\ldots,h_6)=(-6,-4,0,1,0,4,6),\quad
(\ell_0,\ldots,\ell_5)=(-12,0,-8,-6,0,-2)
\]

と取る。この候補はκのrank20、一因子rank(4,3,7,8)、隣接支持(4,14,4,14)を満たす。しかし0始まりの添字で

\[
f_C=E_{4,3},\qquad f_F=\tfrac43E_{3,2},\qquad
f_F\beta_b=\beta_bf_C
\]

という非スカラー自己準同型があり、Schur条件に反する。従ってASではない。`scripts/verify_torus_boundary.py` が入力を再構成し、この恒等式をQ上で検査する。DABCの四次overlapの次元4もQ上で確認できる。これは支持次元が不足する既存の非AS成分とは異なり、MU第一関係のconciseな境界で末端検査の必要性を示す例である。全零パターンの探索を分類証明に使う必要はなく、MUのAS fiber全体は開軌道からの同変化で分類した。

### 滑らかな交代 net の認識・復元と、全 AS 分類への橋

主稿 `clr:section` に、独立点検済みの証明を統合した。既知のMukai分類の具体化として扱い、新規の幾何的分類やmoduli stackの同値を主張しない。

- S29は、contraction rank4かつ共通symmetrizerが一次元となるP(Sym²A⊗B)=P29の非空開集合。逆写像はframe Nと可逆symmetrizer Mからq_b=N_b M^(-t)で与え、frameに依存せず代数的に貼り合う。
- Ω_nd⊂Gr(3,Λ²V*)を全非零formがrank6の部分、Ω_smを等方三様体が滑らかな部分とすると、Ω_sm(C)/PGL7とsmooth prime V22の同型類は一対一に対応する。
- BKM Models Proposition B.6からlci・次数22・ω=O(-1)・H*(O)=Cを得る。Ω_sm上の縦Jacobianから族がsmooth properであり、非空開集合の連結性と一つの既知fiberのPicZから全fiberがprimeとなる。Ω_nd全体のflat性を別の前提にする必要はない。
- 20partitionのCauchy–Pieri–Bott表とKoszul複体から、tautological U|XがBKM Bundles Theorem1.1の一意なU3であると分かる。netはΛ²H0(U3*)→H0(Λ²U3*)のkernelとして内在的に復元される。表と完全な計算仕様は主稿、独立した整数列挙は `scripts/verify_classical_bbw.py` に保存した。
- rank6はP²上の七つの6×6主Pfaffianの無共通零点条件。smoothnessはGr(3,7)の35chartsで、等方9式と9×12 Jacobianの220個の9-minorのidealが単位idealとなること。この二段階は幾何的認識の有限判定であり、3RIの判定ではない。

逆向きの存在は `rev:constant-beta-existence` によりΩ_sm全体で得られる。Kuznetsov Thm4.1の(Q(−H),U*(−H),E2,O)をhelixで三回回し、rank2のE2(H)=E2*を使って逆順双対を取ると(E2,U,Q*,O)となる。Polishchuk §1(1.1)でvery strong性を得て、KuznetsovのHom次元3とtautological評価のcontractionにより第二積を符号込みで元のβと同定する。第一関係の対称性は存在の仮定ではない。相対Quotからétale局所族を作り、Mukai束の一意性でcoarse切断を貼る。K3剛性認識により全smooth定階数6βで全AS一意となり、始点商の基底Tへの射も同型となる。

全 AS 分類へ残る橋は次の通り。

- S29上では二次生成から全Betti表が従い、rankℓ2=14・rankκ=20の非空開上でcanonical completionが構成できる（主稿 `apo:section`）。束の全点rank6はP6≠0かつrank≤2quadricなしという有限条件へ還元し、D6・D2の全点のPetri欠損からcanonical ASに対する必要性も証明した。束条件からη全射とTor netの定階数6も従う。滑らかさを仮定すると幾何的threadとの比較からcanonical AS性も従う（`geo:canonical-AS`）。残るのは滑らかさ・canonical性・標準Betti型の必要性と、同じ第一関係上の他のAS候補の排除である。
- S29全域がapolar構成を満たすわけではない。rank-one quadricを含む明示例は二次生成を失うが、別の非可換AS完成の不存在はまだ示していない。
- 良い古典第一関係にcanonical AS completionが存在することと、同じRの全W/AS候補がそれに一致することを分ける。後者の一般的な一意性は未証明。
- 非対称化可能な一般RにおけるW/PGL7の像と、既知Jordanian以外の有限候補の有無を調べる。

MUおよび非零Jordanianの全AS fiberは既に一軌道と決定した。incidenceには非AS completionもあるため、上のAS一意性を全I8の一意性と読み替えない。

### apolar束の二つの境界

s=t=0とする。p∈P(W*)でH_p={f cubic : ∂u f∈U for u∈ker p}と置くと、rank L(p)=7−dim H_p。余分なcubicのpolar mapのrank1/2/3を調べ、rank2を共通symmetrizerで排除すると、束条件はP6≠0とrank≤2quadricなしに同値となる。P6は古典的polar Pfaffianで、その既約性はOttavianiのsecant記述による。rank≤2因子の既約性は6次元の低階数形式とGr(2,9)のincidenceで証明した。証明と独立例は主稿 `apo:polar-rank`–`apo:bundle-boundary-components`、検算は `scripts/verify_apolar_bundle_gate.py`。両因子の交わりは空でなく、既存の三偏微分非AS例もその一つである。この二因子をAS moduliの二成分と読み替えない。

### apolar境界が示すKoszul exactnessの独立性

主稿 [apolar completion節](../papers/sections/apolar-completion.tex) に全証明を収めた。二つの欠損 t=dim D3/WI2、s=dim Sym(q)−1 が全Betti表を決める。核心はTor3,4≅(Sym(q)/C·id)⊗detWというKoszul微分の同定である。S29でs=0となるため、Betti表は二次生成とは独立の追加条件ではなくなった。

f=x0(x1²+x2²+x3²)+x1³+x1x2x3の三偏微分netはt=s=0で、ℓ2rank14・κrank20、Schurかつθ半安定、全巡回の三次(8,4,3,7)・四次(1,1,1,1)を満たす。しかし末端δ2rank36で相対接空間14次元となり、ASでない。二次双対はHilbert(4,22,36,22,4)の88次元Frobenius代数で全高次は零、しかも非Koszulである。これは全次数の二次双対の次元・Frobenius性を確認しても無限延長のKoszul複体の完全性が残ることを示す。一般の有限AS判定の不存在という主張ではない。

この例の線型syzygy行列は[1:0:0:0]でrank5。Tor積は全射だが交代netの共通radicalは3次元で、等方Grassmannianは6次元Schubert locusを含む。同じ第一関係の別のAS completionは未排除。Tor2,4≅B*の同定は、全点rank6の束条件とdeterminant lineの自明化を付けて証明した。Čech二次extensionによりSym²V→D4の単射性と余核V*⊗Mを得た。Faenzi列の唯一の障害はcokerη≅H0(Sym²E*(2))*⊗detW^-1であり、rankℓ2=11+rankη。束条件単独からη全射と定階数6が従い、このlocus全体で完全列とTor contractionの同定が成立する。核心は二次形式pencilのannihilator Pに対するdim P²≥34である。循環自己共役標準形をt⁴のFrobenius対へ退化し、rank34の固定minorを用いる。詳細は `atr:pencil-product`–`atr:constant-rank`、恒等式の検算は `scripts/verify_pencil_product.py`。さらに等方三様体が滑らかなら、Hilbert–Burch族、Mukai束、Nogin/Polishchukによるfullness、自然な二つの積の比較からcanonical AS性が従う。詳細は `geo:section` と [幾何的認識ノート](apolar_geometry.md)。

### canonical な二つの境界の排除

`s=t=0`、`rankℓ2=14`、`rankκ=20` のcanonical locusでは、D6の全点で末端Ext²(I3,P3)≥3である（主稿 `apo:pfaffian-non-as`）。五つの一般点の二乗から得る六変数族がD6を群作用込みで支配し、Q(u,v,w,x,y,z)上の三本の有理Petri核を、97次元の基底変更方向と独立に構成する。一般Petri rankは47であり、閉条件でD6全体のrank≤47を得る。canonical ASにはP6≠0が必要である。再現は `scripts/verify_symmetric_boundary.py`。有限体の欠損からの推測ではない。

D2でも同じcanonical locusの全点で末端Ext²(I3,P3)≥1、一般点で等号が成立する（`apo:d2-non-as`）。六変数の支配的な双曲正規形で八成分に支持されたPetri核を有理関数体上で構成し、97次元のgaugeと独立な一本を得た。一般Petri rank49と閉条件から全点へ延長する。したがってcanonical ASには二つの境界をともに避ける束条件が必要である（`apo:canonical-bundle-necessary`）。証明の入口、固定Z変位がgaugeのみとなる障害、有限分母の扱いは [apolar_geometry.md](apolar_geometry.md)、再現は `scripts/verify_symmetric_boundary.py --d2-generic`。標準Betti型や滑らかさの必要性、同じ第一関係の非canonical completionは別の問題として残る。

### 小さい端因子の全認識と排除方法の限界

不安定W点に必要な安定端因子の型は(3,2),(2,3)、または(4,3)/(3,4)の組へ縮約できる（`ep:four-types`）。MUでのrank≤7/10 locus D3/D4は実在し、各Borel固定閉点は一つである。D3全schemeは [Eq,Hq,Fq] のrank≤2 locusであり、被約支持はpurecubeのP1、a=1 chartは C[b,u]/(u²)。cokerκから像L、ψ_Lの核とannihilatorを回収する族上の構成により、単なる点集合でなくスキームとして同定する。D4は滑らかな既約射影三様体であり、2×3 syzygy行列の最大小行列式から逆写像を構成してMU三様体そのものとscheme同型にした（`ep:four-point-recognition`）。proper性と源のflat性により、この同型はMUを含む古典側の非空Zariski開集合へ広がる（`ep:four-classical-open`）。

この開集合では、点に付随する(3,4)表現と双対(4,3)表現の任意の対の間に自然な非零Homがある。これが拡大の平方零endomorphismを生むため、純粋な(4,3)/(3,4)の組はSchurでなく排除できる。残る不安定候補には(3,2)部分因子または(2,3)商因子が必要である。因子対・中央m≤2・connecting map μ・残りの逆Serre条件の同時incidenceは未解決。明示代表、方程式、証明への参照は [completion_extensions.md](completion_extensions.md) に置く。

### properな候補空間と不安定completion

主稿 [completionの射影的境界](../papers/sections/completion-compactification.tex) は、奇数次元の任意の定余階数一netのθ安定性を、交代性を仮定せず証明する。また、rankκ≤20の射影的MU fiber全体がSpec Cである。全Borel固定閉点がcanonical MUだけであり、その点の局所環はCで開閉となる。もし補集合が非空なら射影性とBorel固定点定理から別の固定点が存在するので矛盾する。固定点が有限であることだけでは射影的fiber有限性は従わず、MU点の局所環を使うことが不可欠である。

束条件と滑らかさの古典側開集合にcanonical安定AS切断を構成したため、上記の一点性とproper性から、MUを含むZariski開集合で全θ半安定completionの一意性が従う（`cpp:classical-open-uniqueness`）。この射影的completion空間の議論を全AS completionへ広げるために残る条件は、第二netのAS⇒θ半安定である。第一netの半安定性は始点gateとSchur (4,4)の補題から既に従う。単に準有限・非分岐・分離であるだけでは足りず、T⊔(T−{t0})→Tの例がproper性の役割を示す。Borel固定点分類は、n=5,6の全17/55型、n=7の全373型を扱う。七次元の非canonicalな全型は、普遍支持・開軌道・多項式End、Schur補行列の余次元評価、残る三型のgauge正規形で排除した。最後の自己双対型（index86）でも、t0=0またはt5=0なら三角24次minor、両非零なら定数5-minor −675/484で排除できる。証明は `bfb:section`、再現は `scripts/verify_borel_boundary.py --max-dim 7` と `scripts/verify_borel_small_factors.py` と `scripts/verify_borel_seven.py`。一般点のrankを特殊点へ延長する議論は使わず、多項式Endの核次元の上半連続性と、安定性が強制する非零係数を使う。

不安定側の現行還元は [completion_extensions.md](completion_extensions.md) と主稿 `ptd:section` に記す。Schur性だけでdestabilizerは(3,2),(4,3),(5,4)へ限定でき、W上のPetri単射性から(a,b,r)=(1,3,0),(2,2,0),(3,1,0)となる。最小・最大destabilizerの両端は安定、中央はdim(m,m),m≤2の半安定因子。両端が一致する場合のHom/End仮定は自動となり、固定因子のμの必要階数は1,2,1。これらは数値的に矛盾せず、一般の不安定W候補はまだ排除していない。既存P⊕Pᵗの全上三角拡大が非Schurである障害は同ノートに保持する。apolar非AS反例は2×2行列代入の14×14det=−1984により半安定なので、半安定性だけでも排除できない。

## 6. 混合高次障害の具体的な課題

`V_d=Sym^d C²` とする。MU では `HH¹=V₂`, `HH²=V₈⊕V₂`, `HH³=V₁₂⊕V₀`。複素構造方向と bivector 方向の二次括弧は消え、Poisson 方向だけには冪零錐の二次式が残る。

量子化方向の Hochschild スペクトル系列の E₂ 頁は次数1,2,3で `(C·E,V₈,V₁₂)`。`D_t=−log(1−tE)/t` は実際の導分として E を持ち上げるので、次数1からの後続微分は零である。重み `H−t∂t` により d_r は H 重みを r だけ上げる。V₈ の最高重み4は、r≥3では標的 V₁₂ の最高重み6を超えるので殺せない。非零量子化の HH²=0 と局所化したスペクトル系列から d₂ が最高重み線上非零と従う。D_t の Lie 作用から E 同変性が得られ、d₂ は非零スカラー倍の Cartan 積 `x⁴·:V₈→V₁₂` となる。

この内在的な微分は混合型 `μπ²` の非消滅を検出する。最小 L∞ 模型との同定には同変な移送・規約を指定し、数値係数は固定していない。任意の最小模型では `Sym²V₈⊗V₂→V₁₂` も表現論的に可能だが、相対 Poisson 座標では π に一次の項を除ける。前者だけで full hull の全係数を記述したとはしない。通常の t 進スペクトル系列では低い filtration 次数に torsion が残るため、E∞ を説明なしに一般ファイバーと同一視してはいけない。有限自由複体の Smith 標準形または全整数 filtration を用いた局所化を介する。

相対 bracket の法方向微分を、kernel V4からcokernel V12への写像として内在的に定義した。πの一次持上げσの式 ∂̄σ=−[μ,π] から DQ_μ(π²)=2[π,σ] mod V0を得る。最小L∞模型で [HH²,V8]=0であるため、固定π方向のd2はMCの二次係数に依存せず、既存のJordanian d2≠0が移る。従って DQ は非零Cartan積である。

μ≠0でのCartan multiplicationは単射なので、maximal minorsのinitial idealはm_μ-primary。よって原点を除く近傍でQのrankは6、Poisson idealは(π)²となる。非零Poisson錐上ではJacobian rank10で滑らか。nilradicalの平方は原点に支持される。

qをparameter付きの線形座標変換で定数化すると、N=m_μ(π)R。π次数3の有限A加群M3における初期Cartan関係を1155×1755整数行列で検査するとfull row rankで、独立minorは411 mod1009。これがm³M3=m⁴M3を与え、NakayamaでN³=0。一方π次数2では一次関係13本が独立なので、μ次数2の関係は高々117次元、ambient225との差でN²≠0。高次μ係数を任意に許した論証であり、初期idealだけの観察ではない。主稿 `nil:universal-cube-zero` に十分な証明がある。

### 有限ジェットと未決定係数

正規化 `q=ac−b²`、`g_k=f_k+O(μ²)π²` の下で、full idealは `(q,g_k^{≤4})` に等しい。主稿 `jet:filtered-lemma` と `jet:finite-determinacy` に証明を統合した。低次の単射性でinitial relationのcancellationを排除し、次数5の全射性とNakayamaを使う。本文の証明はここへ重複しない。

| π次数e | μ-Hilbert関数 | 長さ |
| --- | --- | ---: |
| 2 | (5,32,108,240,330) | 715 |
| 3 | (7,24,21) | 52 |
| 4 | (9,16) | 25 |
| 5 | (11,8) | 19 |
| e≥6 | (2e+1) | 2e+1 |

full hullの接錐は `(q,coeff(u·π²))` という純Cartan環であり、Hilbert–Samuel重複度は4。nilradicalの平方の長さは699、その極大イデアルHilbert関数は(108,261,330)。nilradicalの最大有限長部分 `H⁰_n(N)` の長さは779である。

残る課題は、μ次数2,3,4の係数の実計算と、基礎座標・fiber座標・方程式変更による同値類である。相対π二次模型という構造を使った4-jet還元であり、任意のL∞表示の総次数6を比較なしに切る主張ではない。また接錐の同定だけではfull環の形式同型を得ない。

この区別を検証するため、同じCartan一次項を持つ抽象相対二次模型で、μ二次係数の同変gauge商が一次元となることを証明した。三つの共変式の係数を(h16,h12,h8)とすると κ=77h12−3536h16 の非零性が、任意の形式環同型を許しても純Cartan環との非同型を検出する。q方程式の混合を含む証明・L∞模型・有限長加群との区別は [quartic gauge ノート](quartic-gauge.md) を参照。共変式恒等式は225係数を有理数で確認し、形式同型の議論も独立点検した。これはMUの実際のκを計算した結果ではなく、SL2同変性とJacobi恒等式だけではその値を決められないという障害である。


## 7. E8 中心の意味と限界

最高重み環は `R^U=C[z,f,g,h]/(h²+g³+zf⁵)`、次数は `(1,1,2,3)`、H重みは `(0,6,10,15)`。自然な持上げでは中心が `C[z]`、Euler 補正 `H−D` では `C[z⁵f,z⁸g,z¹²h]` が E8 環になる。

これは graded lift に依存する。例えば `H−5D` では中心は `C[g,h]` であり、無理数 λ の `H+λD` では中心は定数だけとなる。いずれも Zhang twist により射影圏は同値である。従って E8 中心を単に qgr の同値不変量と呼ぶのは誤りである。

`H−D` は滑らかな punctured cone の自然な体積形式に対して unimodular な唯一の持上げである。この条件が圏の内在的な反標準関手 `S^{-1}[3]` を選び出すことは未証明であり、Nakayama/Serre の同定が必要である。

三点を除いた量子化の開集合は `C[J,J^{-1},(1+J)^{-1}]⊗D(G_m)` と明示できる。整な拡張で J=0,−1,∞ の重複度3,2,5をどのように回復できるかは、中心体だけでは解けない問題である。

## 8. 境界と点対象：保存する着想

不変反標準境界は cuspidal tangent developable であり、正規化は `(ℓ,m)↦ℓ^{11}m` による `P¹×P¹`。引き戻した偏極は `O(11,1)`。局所 cusp の導手は対角に沿う二重構造に関係する。同変な導手の正方形を twist し、有限な左右加群拡張として非可換な貼合せを得る方向を検討する。ここで内在的な非可換正規化・maximal order の性質は未証明である。

Lecoutre–Sierra の ambient `R(n,a)` の被約点スキームは有理正規曲線の集合として記述される。MU 境界上の `ℓ=∞`, `m=∞`, `ℓ=m` は次数1,11,12の曲線を与え、点対象候補として自然である。しかし ambient の結果から MU の点スキームの全スキーム構造・シフト・余分な点の不存在はまだ導いていない。

Pym の Painlevé VI と同変束の提案は既知の研究提案である。現在の E8 中心や剛性から Painlevé 方程式との対応を確立したとは扱わない。

## 9. 保存と次の再開

現在の主稿・コード・証明書・文献だけで研究を再開できる。最優先はI8全域のAS条件と全軌道の分類である。全smooth定階数6βではK3剛性から全AS一意性・有限判定・始点商のscheme同型を得た。全古典族とJordanian軌道は開なので、次は両端gateを課した閉残余の各成分の一般点に集中する。smooth septicで残る2+2・3+1・安定N4、Jordanian境界のHH¹≥2、特異な古典境界が具体的な入口である。conormalだけでは足りない厳密例、固定二平面κ核の次元≤2、4×3定階数二空間の補助分類は [apolar幾何ノート](apolar_geometry.md) §10に保持する。full hullの残る冪零係数、切断環・Serre偏極の比較は全分類への寄与に応じて進める。原稿、論理点検、計算、組版、保存の状態は [再現手順](../docs/reproduction.md) を参照する。

幾何的threadへの認識は [apolar_geometry.md](apolar_geometry.md) に整理した。束条件からTor定階数6、滑らかさを加えると全点CM twisted cubic対応・基本完全列・full very strong例外列・元のq,βとの積の一致を得て、canonical AS性まで認識する。全ASの網羅と同じ第一関係上の別completion排除は未解決。
