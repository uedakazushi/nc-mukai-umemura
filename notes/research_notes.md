# 主題別研究ノート

2026-12-05 / v0.4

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
| MU の被約形式 hull | `loc:reduced-hull`、Keller / LVdB / VdB / Yekutieli / LPT | 本文に完全証明、複数AIの独立監査。9次元と2次元の二成分、full hull は非被約 |
| 法則空間と I8 の完成局所環 | `loc:law-scheme`, `loc:transverse-a1`, `loc:incidence-scheme` | 軌道の滑らかな因子245 / 68。全域の成分分類ではない |
| 非可換成分と可換 locus の集合としての交点 | `mod:geometric-intersection`、KPS / Polishchuk | 指定数値型では MU 軌道だけ。局所の被約交差は上の局所定理で別途決定 |
| 第一関係の net と completion | `net:jordanian`, `cla:relative-rigidity`, `cla:symmetrizable-smooth` | Q 上の厳密計算と幾何的証明。遠方の網羅は未証明 |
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

可換点では `(1,3,12,14)` となる。剛性単独から全変形の網羅は従わない。被約形式 hull の二成分性は、以下の Poisson pair 比較を加えて証明する。full hull の高次係数・冪零指数は未決定である。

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

### 被約形式 hull と非被約性

全結合変形の functor と Poisson pair `(X_A,π_A)` の変形 functor を、高次 Hochschild 構造・global formality・twisted quantization の自然性で比較する。基礎多様体も動く。Fano の H1(O)=H2(O)=0 が strictification の条件であり、H1(T)=0 を仮定しない。

反標準 Hilbert scheme の201次元の滑らかな germ から、PGL14 の192次元軌道に横断的な9次元代数的 slice S を取る。指定された低次の同型を保って Artin 小拡大を持ち上げられることが、相対 Poisson scheme が hull を与える証明の要点である。相対 bivector 束 E は階数3、F=f_*(-K) は階数14。

相対 bracket Q:Sym²E→F の零点 P の被約部分は、LPT の分類から可換零切断と MU 上の nilpotent cone の和になる。有限型 scheme に Nullstellensatz を適用し、その後 excellence で completion と reduction を交換する。結果は

\[
R_{\mathrm{red}}=\mathbb C[[\mu_1,\ldots,\mu_9]]\times_{\mathbb C}
\mathbb C[[a,b,c]]/(a^2+bc).
\]

full ideal I は (a,b,c)² 内にあるが、μ_i a, μ_i b, μ_i c は radical に入るので、これらは非零 nilpotent。可換枝の原点以外にも bivector 接方向3が残り、非被約性は原点だけに支持されない。未計算なのは Q_μ の全係数と冪零指数である。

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

再現コードは `scripts/verify_classification.py`。Q 上の包含・核・接写像を計算し、大きい overlap のみ mod1009 の階数下界と Q 上の明示核の次元下界を突き合わせる。canonical tensor は (4,3,7,8)、隣接関係次元 (4,14,4,14)、三次 overlap (8,4,3,7)、四次 overlap (1,1,1,1)。四次 potential は符号付き循環和 w−ρw+ρ²w−ρ³w を使う。支持空間の計算は各回転成分の±に依存しない。

## 6. 混合高次障害の具体的な課題

`V_d=Sym^d C²` とする。MU では `HH¹=V₂`, `HH²=V₈⊕V₂`, `HH³=V₁₂⊕V₀`。複素構造方向と bivector 方向の二次括弧は消え、Poisson 方向だけには冪零錐の二次式が残る。

量子化方向の Hochschild スペクトル系列の E₂ 頁は次数1,2,3で `(C·E,V₈,V₁₂)`。`D_t=−log(1−tE)/t` は実際の導分として E を持ち上げるので、次数1からの後続微分は零である。重み `H−t∂t` により d_r は H 重みを r だけ上げる。V₈ の最高重み4は、r≥3では標的 V₁₂ の最高重み6を超えるので殺せない。非零量子化の HH²=0 と局所化したスペクトル系列から d₂ が最高重み線上非零と従う。D_t の Lie 作用から E 同変性が得られ、d₂ は非零スカラー倍の Cartan 積 `x⁴·:V₈→V₁₂` となる。

この内在的な微分は混合型 `μπ²` の非消滅を検出する。最小 L∞ 模型との同定には同変な移送・規約を指定し、数値係数は固定していない。任意の最小模型では `Sym²V₈⊗V₂→V₁₂` も表現論的に可能だが、相対 Poisson 座標では π に一次の項を除ける。前者だけで full hull の全係数を記述したとはしない。通常の t 進スペクトル系列では低い filtration 次数に torsion が残るため、E∞ を説明なしに一般ファイバーと同一視してはいけない。有限自由複体の Smith 標準形または全整数 filtration を用いた局所化を介する。

具体的な着手：相対 bracket Q_μ:Sym²E_μ→F_μ の μ 微分と非零 Cartan 微分を比較する。原点で kernel は V4、cokernel は V12。誘導一次写像 V8⊗V4→V12 が非零 Cartan 積と同定できれば、非零 μ での単射性から近傍の Q_μ は full rank6となり、μ≠0 の可換零切断上での square-zero 構造を導ける見込みがある。ただし、この係数同定は未完了であり条件付きの着想として保持する。必要なら Hochschild 複体の同変縮約で確認する。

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
