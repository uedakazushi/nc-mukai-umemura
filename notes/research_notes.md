# 主題別研究ノート

2026-12-05 / v0.6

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
| MU第一関係の全AS completion | `mug:global-uniqueness` | 同変性を仮定しない大域的一意性。SL2を強制する手証明、整数fusion225組の独立検算。 |
| トーラス同変completionの一意性 | `tor:chart-classification`、木による正規化と六変数ideal | 指定した非消滅chart全域の分類。21-minor idealとのscheme上の一致も点検。 |
| 可換枝の長さ4とnilradical指数3 | `sq:normal-cartan`, `sq:punctured-square-zero`, `nil:mu-index-three` | 本文に証明、独立点検。1155×1755整数行列の非零minor411 mod1009を再実行。 |
| 古典的認識の境界 | `cnb:apolar`, `cnb:symmetric-boundary`, `cnb:node` | 自前の初等証明とQ上の検算。全AS排除とは区別。 |
| MU の被約形式 hull | `loc:reduced-hull`、Keller / LVdB / VdB / Yekutieli / LPT | 本文に完全証明、複数AIの独立監査。9次元と2次元の二成分、full hull は非被約 |
| 法則空間と I8 の完成局所環 | `loc:law-scheme`, `loc:transverse-a1`, `loc:incidence-scheme` | 軌道の滑らかな因子245 / 68。全域の成分分類ではない |
| 非可換成分と可換 locus の集合としての交点 | `mod:geometric-intersection`、KPS / Polishchuk | 指定数値型では MU 軌道だけ。局所の被約交差は上の局所定理で別途決定 |
| 第一関係の net と completion | `net:jordanian`, `cla:relative-rigidity`, `cla:symmetrizable-smooth` | Q 上の厳密計算と幾何的証明。MU fiber の全AS点は別途大域的一意性で決定。Jordanian・一般netの網羅は未証明 |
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

可換点では `(1,3,12,14)` となる。剛性単独から全変形の網羅は従わない。被約形式 hull の二成分性は、以下の Poisson pair 比較を加えて証明する。full hull のnilradical指数は3と決定したが、高次係数と原点の詳細構造は未決定である。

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

各Rの有限判定段数N(R)は有限軌道集合の下降列が安定することによる。**一度 `U_N(R)=U_{N+1}(R)` を観察しても、その後の安定は結論できない。** 段数の計算可能な上界や全R共通の段数はまだない。準有限商の存在は粗い大域モジュライの分離性を意味しない。

MU 第一関係の fiber は `U1(R0)=PGL7·S_MU`。SL2の連結性が各開軌道を保ち、スカラー安定化群の中央拡大をsl2基底の修正で分裂させる。7次元Schur表現の中心parityと五型の排除によりβ=T1になる。係数零境界・別指標・非同変という場合分けは、この AS fiber の分類には不要となった。第二関係だけを変えて新しい AS 点を得ることはできない。

次の具体的な候補は、非零Jordanian第一関係の連結安定化群から同様に作用を持ち上げる方法である。非簡約群では完全可約性や上の五型分類を流用できない。一般Rでは `U1/PGL7` の像の方程式と有限fiberの同型判定が中心課題になる。

### 第一 net への射影に現れる余分な成分

`κ=ΣN_b⊗β_b:R4⊗C7→A4⊗F7` のrank20条件が全completionを記述する。RがA側でconciseなら、X_R=(R*,coker(A*→R*⊗B)) は次元(4,8)の3-Kronecker表現で、completionは次元(7,7)のT_βに対するHom=Ext1=8という条件である。

C=V3⊕V2、F=V1⊕V4、β=T2⊕T0を用いると、R0とR1の両方でκの二ブロックはrank8,12、KはCの最初の4次元だけを支持する。既知completionの支持次元7と異なるので遠方の別completionであり、AS延長を持たない。固定Rの接次元60、GL7軌道41、全I8接次元92。C_-4の選択12、S∩BC_-が10次元というSchubert stratum48、Rの選択32を合わせたflag模型が92次元の既約成分を与える。閉条件support_C K≤4により全成分が非AS。第一Grassmannへの射影は支配的であり、一般のRにcompletionが存在することだけではAS候補を選別できない。

次に調べる部分空間条件：KがC-conciseならすべてのC'に対し dim β(BC')≥dim C'−1（`cmp:subspace-bound`）。差が2以上なら制限κの核が8次元以上になりK全体がC'に支持されるためである。差1の層が3RIを持ち得るか、さらにKroneckerの安定性へ進めるかは未決。一般の差2のflag模型は c=dim C',f=c−2 として期待次元 c²−9c+112 を持つが、c=4以外の非空性・接次元・成分性は未検証であり、確定した成分数に加えない。

### 被約形式 hull と非被約性

全結合変形の functor と Poisson pair `(X_A,π_A)` の変形 functor を、高次 Hochschild 構造・global formality・twisted quantization の自然性で比較する。基礎多様体も動く。Fano の H1(O)=H2(O)=0 が strictification の条件であり、H1(T)=0 を仮定しない。

反標準 Hilbert scheme の201次元の滑らかな germ から、PGL14 の192次元軌道に横断的な9次元代数的 slice S を取る。指定された低次の同型を保って Artin 小拡大を持ち上げられることが、相対 Poisson scheme が hull を与える証明の要点である。相対 bivector 束 E は階数3、F=f_*(-K) は階数14。

相対 bracket Q:Sym²E→F の零点 P の被約部分は、LPT の分類から可換零切断と MU 上の nilpotent cone の和になる。有限型 scheme に Nullstellensatz を適用し、その後 excellence で completion と reduction を交換する。結果は

\[
R_{\mathrm{red}}=\mathbb C[[\mu_1,\ldots,\mu_9]]\times_{\mathbb C}
\mathbb C[[a,b,c]]/(a^2+bc).
\]

full ideal I は (a,b,c)² 内にあるが、μ_i a, μ_i b, μ_i c は radical に入るので、これらは非零 nilpotent。可換枝の原点以外にも bivector 接方向3が残り、非被約性は原点だけに支持されない。法方向 Cartan 微分から原点以外の可換枝の長さ4の square-zero 構造が従う。原点では N²≠0, N³=0 を Cartan 行列と Nakayama で証明した。未計算なのは Q_μ の全係数と N² の詳細である。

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

### 次回監査対象：滑らかな交代 net からの可換幾何の復元

これは独立監査前の証明案。対称第一 net 全域との同一視や、全 AS completion の分類を含まない。

V=C7 とし、Ω_nd⊂Gr(3,Λ²V*) を全非零 form が rank6 の開集合とする。
X_N⊂Gr(3,V) の等方 locus が滑らかな部分を Ω_sm と置く。

候補となる正確な主張は、**集合としての同型類**について

    Ω_sm(C)/PGL(V)  ↔  smooth prime V22 の同型類

である。moduli stack の同値はここでは主張しない。

#### 滑らかな net の像が prime であること

Prop.B.6 により Ω_nd 上の全 fiber は rank9 の正則切断の零点で、純次元3。
universal family は lci で flat、Ω_sm 上では smooth proper である。
Ω_sm は非空な開集合なので irreducible で、複素解析的にも連結。
少なくとも一つの fiber は BKM Theorem1.1 により smooth prime V22。
smooth proper family の整数コホモロジーが局所定数であることと
H1(O)=H2(O)=0 を使えば、全 smooth fiber の Picard 群は Z。
O(1)=-K の三次積22より、その class は primitive である。
従って全 fiber は smooth prime V22。全射性は BKM Theorem1.1。

#### net の復元に必要な有限 BBW 表

G=Gr(3,7)、U を tautological rank3 bundle とする。
E=(Λ²U*)⊗N* で X_N は E の正則切断の零点。
次の表で挙げない H^q(G,F⊗Λ^jE*) は零となる。

| F | (j,q) | 非零コホモロジー |
|---|---|---|
| O | (0,0) | C |
| U | なし | 0 |
| U* | (0,0) | V* |
| End(U) | (0,0) | C |
| Λ²U* | (0,0) | Λ²V* |
| Λ²U* | (1,0) | N |

Cauchy 分解は

    Λ^j((Λ²U)⊗N)
      = ⊕_{λ⊂3×3, |λ|=j} S_λ(U*)⊗O(-j)⊗S_{λ^t}N.

Λ²U=U*⊗O(-1) を使用した。各項に F を tensor するには、F=U なら
Pieri の vertical 2-strip と追加 twist -1、F=U* なら 1-strip、
F=End(U) なら 2-strip→1-strip と twist -1、F=Λ²U* なら2-stripを使う。
S_μ(U*)⊗O(t) の Bott sequence は

    (μ1+t+6, μ2+t+5, μ3+t+4, 3,2,1,0).

重複する成分があれば消滅する。残るのは上の表の各項だけである。
20個の λ⊂3×3 とこの Pieri 展開を Python の有限列挙で確認した。実行用の独立ファイルは未保存であり、次回は上の完全な有限仕様から再生成する。
この確認は別担当による独立数学監査ではない。

Koszul spectral sequence より U|X は BKM Bundles Theorem1.1 の一意な U3 となり、
さらに

    0→N→Λ²V*→H0(X_N,Λ²U3*)→0

が得られる。X_N≅X_N' は U3 の一意性により U3 を保ち、
H0(U3*)=V* の基底変更を通じて PGL(V) に持ち上がる。
最後の kernel 等式が N を復元するので、上の同型類対応は単射。

#### 有限な smoothness gate

本文の 12→9 differential d_(N,U) が全等方 U において全射であることが必要十分。
Grassmannian の有限個の affine chart で、等方性の9式と Jacobian の全9-minorを
合わせて零点がないことを判定できる。射影性により悪い net の像は閉集合。
これは幾何的 smoothness の有限判定であり、3RI の有限判定ではない。

#### 全 AS 分類のために残る橋

次回検証できる簡単な大域表示：S29 は P(Sym²A⊗B)=P29 の開集合と
同型になるはずである。写像は対称 tensor q の contraction A*→A⊗B の像を取る。
逆に R の frame N:F→A⊗B と共通 symmetrizer M:A→F* を選べば、
q_b=N_b M^(-t):A*→A は対称である。frame を N→Ng, M→g^tM と
変えても q は不変で、M のスカラー倍は q の射影類を変えない。
rank15 層では symmetrizer kernel は直線束なので、この逆写像は代数的に glue する。
これは第一関係だけの記述であり、completion の存在を含まない。未独立監査。

- S29 の全 net が canonical apolar construction の仮定を満たすわけではない。
  明示例 (I,diag(1,2,3,4),J) は apolar 二次生成すら失う。
- apolar 二次生成が成立しても、必要な Betti 表や syzygy bundle の局所自由性は別途必要。
- skew net の rank6 は lci を与えるが smoothness は保証しない。本文の node 例がこれを区別する。
- 良い対称 net から得られる canonical completion と、同じ第一関係を持つ全3RI completion の一致は未証明。
- 既に MU の第一関係を固定しても、遠方に非ASな I8 completion が存在する。
  局所一意性を全 I8 の大域一意性へ拡張できない。
- Ω_sm/PGL7 の古典的分類が成立しても、非可換第一 net とその completion を尽くさない。

## 6. 混合高次障害の具体的な課題

`V_d=Sym^d C²` とする。MU では `HH¹=V₂`, `HH²=V₈⊕V₂`, `HH³=V₁₂⊕V₀`。複素構造方向と bivector 方向の二次括弧は消え、Poisson 方向だけには冪零錐の二次式が残る。

量子化方向の Hochschild スペクトル系列の E₂ 頁は次数1,2,3で `(C·E,V₈,V₁₂)`。`D_t=−log(1−tE)/t` は実際の導分として E を持ち上げるので、次数1からの後続微分は零である。重み `H−t∂t` により d_r は H 重みを r だけ上げる。V₈ の最高重み4は、r≥3では標的 V₁₂ の最高重み6を超えるので殺せない。非零量子化の HH²=0 と局所化したスペクトル系列から d₂ が最高重み線上非零と従う。D_t の Lie 作用から E 同変性が得られ、d₂ は非零スカラー倍の Cartan 積 `x⁴·:V₈→V₁₂` となる。

この内在的な微分は混合型 `μπ²` の非消滅を検出する。最小 L∞ 模型との同定には同変な移送・規約を指定し、数値係数は固定していない。任意の最小模型では `Sym²V₈⊗V₂→V₁₂` も表現論的に可能だが、相対 Poisson 座標では π に一次の項を除ける。前者だけで full hull の全係数を記述したとはしない。通常の t 進スペクトル系列では低い filtration 次数に torsion が残るため、E∞ を説明なしに一般ファイバーと同一視してはいけない。有限自由複体の Smith 標準形または全整数 filtration を用いた局所化を介する。

相対 bracket の法方向微分を、kernel V4からcokernel V12への写像として内在的に定義した。πの一次持上げσの式 ∂̄σ=−[μ,π] から DQ_μ(π²)=2[π,σ] mod V0を得る。最小L∞模型で [HH²,V8]=0であるため、固定π方向のd2はMCの二次係数に依存せず、既存のJordanian d2≠0が移る。従って DQ は非零Cartan積である。

μ≠0でのCartan multiplicationは単射なので、maximal minorsのinitial idealはm_μ-primary。よって原点を除く近傍でQのrankは6、Poisson idealは(π)²となる。非零Poisson錐上ではJacobian rank10で滑らか。nilradicalの平方は原点に支持される。

qをparameter付きの線形座標変換で定数化すると、N=m_μ(π)R。π次数3の有限A加群M3における初期Cartan関係を1155×1755整数行列で検査するとfull row rankで、独立minorは411 mod1009。これがm³M3=m⁴M3を与え、NakayamaでN³=0。一方π次数2では一次関係13本が独立なので、μ次数2の関係は高々117次元、ambient225との差でN²≠0。高次μ係数を任意に許した論証であり、初期idealだけの観察ではない。主稿 `nil:universal-cube-zero` に十分な証明がある。

### 次回監査対象：相対模型の4-jetへの還元

#### 状態と次の課題

**実行済み**：下記の整数行列を SL2 の重みごとの小行列に分解し、mod1009 の最大階数と、選ばれた minor の独立な determinant 再計算を確認した。最大ブロックは355×355であり、6435×6435の全行列は生成しない。再現資産は `scripts/verify_schouten_module.py`。

**証明案あり・未独立監査**：この有限計算から、任意の高次係数を持つ Schouten 行列について、π 次数2の加群の associated graded、長さ715、μ 次数4への方程式の切断を導く議論を以下に記す。本文の確定成果は主稿の nilradical index3 までとし、本ノートの帰結は次回の優先監査対象にする。

次の具体的な問題は、μ 次数2,3,4の残る係数と、その基礎座標・fiber 座標・方程式の変更による同値類を決定することである。Cartan の μ 一次項だけで full hull が定まるとは、まだ示していない。

#### 1. 仮定と正規化

\[
A=\mathbb C[[u_0,\ldots,u_8]],\qquad\mathfrak m=(u_0,\ldots,u_8)
\]

とする。相対 Poisson 模型は fiber 変数 π=(a,b,c) に関して斉次二次であり、原点の Schouten 写像は rank1、値は非退化二次式 q=ac−b²。kernel-to-cokernel の μ 一次微分は非零 Cartan 積 V8⊗V4→V12 であると仮定する。この仮定は MU に対して主稿 `sq:normal-cartan` で証明済みの内容である。

parameter に依存する fiber の線形変換で一つの方程式を q そのものにし、残る方程式から q の倍数を除く。すると

\[
I=(q,g_0,\ldots,g_{12}),\qquad
g_k\in\mathfrak m\cdot A\otimes C_2,
\quad C=\mathbb C[a,b,c]/(q).
\]

ここで C_d は π 次数d、dim C_d=2d+1。q の正規化は対称行列 C(u) に対し、C(0)^{-1}C(u) の逆平方根を使って行える。完備環 A 上の二項級数なので収束の問題はない。

C≅C[s²,st,t²] として (a,b,c)=(s²,st,t²) と書く。binary form

\[
u(x,y)=\sum_{i=0}^8u_i x^{8-i}y^i,\qquad
\pi(x,y)=ax^2+2bxy+cy^2
\]

を用いると、q=0 の下で π(x,y)²=(sx+ty)^4。したがって g_k の μ 一次項は、非零の一様スカラーを生成元の変更で除いて

\[
f_k=\sum_{i+b=k}\binom4b u_i s^{4-b}t^b
\quad(0\leq k\leq12)
\]

となる。

#### 2. π 次数2の加群と有限計算

\[
M_2=A^5/\operatorname{im}\Phi,
\qquad \Phi=\Phi_1+\Phi_2+\cdots,
\quad\Phi_e\text{ は μ 次数e},
\]

と書く。線形行列は

\[
(\Phi_1)_{b,k}=\binom4b u_{k-b}
\quad(0\leq b\leq4,\ 0\leq k\leq12)
\]

で、添字が0,…,8を外れる u は0とする。

S=gr_m A=C[u_0,…,u_8] と書く。次数dの線形写像

\[
L_d:S_{d-1}^{13}\longrightarrow S_d^5
\]

の階数を次の通り確認した。

| d | target dimension | source dimension | rank over Q | cokernel dimension |
|---:|---:|---:|---:|---:|
| 1 | 45 | 13 | 13 | 32 |
| 2 | 225 | 117 | 117 | 108 |
| 3 | 825 | 585 | 585 | 240 |
| 4 | 2475 | 2145 | 2145 | 330 |
| 5 | 6435 | 6435 | 6435 | 0 |

d≤4は full column rank、d=5は正方行列の full rankである。mod1009 の階数は Q 上の階数の下界であり、列数の上界と一致するので、表は標数零の確定値である。独立に再計算した各 weight block の非零 minor determinant の積は、d=1,…,5でそれぞれ 96,630,609,284,400 mod1009。

再現コマンド（repo内へ移す場合は既定の配置で動く）：

```sh
python scripts/verify_schouten_module.py
```

このコードは既存の `compute_hochschild.py` の modular elimination と独立 minor checker を再利用する。

#### 3. Higher coefficients から追加の初期関係が生じない範囲

以下が今回の証明案の要点である。rank-drop locus が原点だけという事実だけでは、この associated graded の等式は言えない。

v∈A^13 の最初の非零斉次部分を v_e とする。e+1≤4 なら、L_{e+1} の単射性から

\[
\operatorname{in}_{\mathfrak m}(\Phi v)=\Phi_1v_e\ne0.
\]

従って次数1,…,4では、higher Φ_e による cancellation から新しい initial relation が生じることはなく、initial image は Φ_1 の像そのものである。

一方、L_5 の全射性により

\[
\mathfrak m^5M_2=\mathfrak m^6M_2
=\mathfrak m(\mathfrak m^5M_2).
\]

m^5 M2 は有限生成 A 加群なので、Nakayama により m^5 M2=0。線形行列の cokernel にも同じ次数5での消滅がある。ゆえに

\[
\operatorname{gr}_{\mathfrak m}M_2
\simeq\operatorname{coker}\bigl(S(-1)^{13}\xrightarrow{\Phi_1}S^5\bigr).
\]

Hilbert function は

\[
(5,32,108,240,330),\qquad\operatorname{length}_A M_2=715.
\]

Buchsbaum–Rim complex の maximal-grade criterion から線形行列の同じ Hilbert function を得る道も考えられるが、本ノートの議論ではその文献の未確認の適用を使わない。上の5個の有限線形写像と、低次数の cancellation が不可能なことだけを使う。

#### 4. Full relative ideal の μ 4-jetへの還元

上の証明は高次係数 Φ_2,Φ_3,…を任意として行ったので、常に

\[
\mathfrak m^5(a,b,c)^2\subset I.
\]

g_k の μ 次数4までの切断を g_k^{≤4} とし、

\[
J=(q,g_0^{\le4},\ldots,g_{12}^{\le4})
\]

とする。J も同じ一次 Cartan 行列を持つため、同じ Nakayama 議論により m^5(a,b,c)^2⊂J。一方、g_k−g_k^{≤4} は m^5(a,b,c)^2 に入る。従って

\[
I\subset J,\qquad J\subset I,
\qquad\text{すなわち } I=J.
\]

**提案する帰結**：q を定数化した相対 π 二次模型の full ideal は、μ 次数4までの係数で定まる。通常の総次数では6までの方程式である。これは相対 π 二次という構造を使った有限決定性であり、任意の最小 L_infinity 表示の6-jetから直ちに同じ結論を主張するものではない。

#### 5. 次回の監査・分類作業

1. 上の filtered argument、q 正規化後の M2 presentation、I=J の双方の包含を独立監査する。
2. 重み分解の整数行列と、既存の法方向 Cartan の座標・双対 convention を照合する。現在は (a,b,c)=(s²,st,t²)、π=ax²+2bxy+cy² を固定している。
3. μ 次数2,3,4の係数を相対 Schouten family から計算する。基礎の形式座標変更、q を保つ fiber の線形変更、方程式の可逆な組替えに対する同値類を調べる。
4. すべての高次係数が消せるか、消えない有限個の invariant があるかを決める。現段階では純粋な Cartan ideal (q,coefficients of u·π²) への同型は未証明。

本ノートの原稿化・独立監査・公表上の先行性確認は別々に扱う。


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

現在の主稿・コード・証明書・文献だけで有限次元計算を再開できる。最優先は I8 の全域における AS 条件と全軌道の分類である。MU の被約形式局所環は決定済みで、full hull の冪零係数は追加課題。切断環・Serre 偏極の比較は分類への寄与に応じて進める。原稿の生成、数学的点検、計算、LuaLaTeX組版、GitHub反映の状態は [再現手順](../docs/reproduction.md) を参照する。
