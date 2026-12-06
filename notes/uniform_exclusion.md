# 統一的な排除原理

2026-12-06 / 統一原理 v2。証明の正本は主稿の [uniform-obstructions.tex](../papers/sections/uniform-obstructions.tex)。本ノートは適用条件、限界、次の研究課題を整理する。個別型の現在地は [completion_extensions.md](completion_extensions.md) と [jordanian-completions.md](jordanian-completions.md) を参照する。

## 1. 目的と現時点の結論

全 AS 分類という目標は維持し、個別の境界標準形の列挙と並行して、両端 Ext 条件から型に依存しない障害を取り出す。現在の有効な軸は次の四つである。

| 原理 | 証明したこと | 適用に残る問題 |
| --- | --- | --- |
| 連結対称性 | 両端条件下で第一・第二 net の連結 stabilizer が一致。第一判別式非零かつ非可解なら MU | 可解な対称性や対称性のない候補には別の障害が必要 |
| 判別曲線の変形 | 完全 Yoneda–Petri を Picard の μ と支持変形の ν に分離。反射側の局所自由性は不要 | 残る (2,3) 小旗の特殊層の安定 N4 で非全射性を示す |
| 旗の配置 | 核直線の次数による配置制約と、中央一次元の二旗の左右に共通する完全交叉残余 | 残余完全交叉で Petri 積が消えることは未証明 |
| 幾何的 Serre 比較 | 整な古典側では Pic=ZH・数値群rank4。四つの逆Serre像の層性と比較の一般点同型から滑らかさ | 束列の実現・層性・一般点の比較を AS から導く部分は未証明 |

これらから全分類が完了したとはしない。既存の両端 gate より強い数値条件が増えたわけでもない。目的は、同じ Ext 障害を幾何的・表現論的な理由から一括して非零と示すことである。

## 2. 対称性と Hochschild 複体

共通矢印空間 B の次元は三。両 net が Schur なら、その stabilizer H_R,H_S は PGL(B) に単射で入る。`uni:symmetry-mismatch` は

\[
\mathfrak h_R/(\mathfrak h_R\cap\mathfrak h_S)
\hookrightarrow\operatorname{Ext}^2_\Lambda(I_3,P_3)
\]

と逆側の単射を与える。従って Y=W_in∩W 上で H_R⁰=H_S⁰=H_u⁰。比較対象は判別曲線だけでなく、左右同値による net の stabilizer である。

`uni:nonsolvable-recognition`：Y 上かつ det N≠0 なら、H_u⁰ が非可解であることと canonical MU であることは同値。Levi の SL₂ の三次元作用は V₂ または V₁⊕V₀。後者は非零判別式により不変矢印を恒等にでき、四次元表現に必ず非スカラー自己準同型を作れるため排除される。前者は既存 `mug:schur-sl2` と `rev:projective-mu` に帰着する。Jordanian 軌道閉包への所属は不要。有限な非可解成分群はこの主張の対象ではない。

全 AS への帰結では、既存 `sep:first-discriminant-nonzero` を入力として使う。この大きな排除証明全体を今回再検証したわけではない。仮定 det N≠0 を明示した認識定理と区別する。

`uni:hochschild-reduction`：P_in,P_out⊂Hom(K,Q) の次元は17,50。J=P_in∩P_out とすると

\[
0\to HH^1(\Lambda)\to\mathfrak{sl}(B)\to J\to HH^2(\Lambda)\to0,
\qquad HH^3(\Lambda)=\operatorname{Hom}(K,Q)/(P_{\rm in}+P_{\rm out}).
\]

d=dim J に対し h₃=d−3、h₂=d−8+h₁。非 MU AS の連結群は可解なので h₁≤5、全 AS で h₂,h₃≤14。HH²=0 やこれらの上界を全逆 Serre 消滅の代用にしない。

## 3. 判別式を固定する変形と動かす変形

第二 net β が Schur、det β=f≠0、rank κ=20 とする。全147変位に対して

\[
D_\beta(\dot\beta)=\operatorname{tr}(\operatorname{adj}\beta\,\dot\beta),
\qquad L_\kappa(\dot\beta)=Q\Bigl(\sum_bN_b\otimes\dot\beta_b\Bigr)K
\]

を作る。D は全七次式の36次元空間へのアフィン微分であり、最初からスカラーを割らない。基底変更 G は97次元、D=0 を保つ部分 G₀ は96次元である。

`uni:determinant-fixed-bound` は

\[
0\to\mathcal P_\beta\to\operatorname{Ext}^2_\Lambda(I_3,P_3)
\to\mathcal N_\beta\to0
\]

を与える。P_β=(ker D∩ker L)/G₀、N_β は ker L/G の D による像を kf で割ったもの。r=rank L、j=rank(D,L) に対し

\[
\dim\mathcal P_\beta=51-j,\quad
\dim\mathcal N_\beta=j-r-1,\quad
\dim\operatorname{Ext}^2=50-r.
\]

この線型代数版には曲線の滑らかさ・余階数一・Steiner 束の局所自由性を要求しない。det β≡0 の Schur net では D(G)=0 なので固定行列式部分の次元は50−jとなる。第一側が Schur かつ det N≠0 なら対応する式は18−rank(D_N,L_N)。

## 4. 曲線上の幾何的解釈

非零の七次判別曲線 D 上の全閉点で rank β=6 なら、coker β=i_*M は D 上の可逆層で、deg M=21。D は Gorenstein、算術種数15、ω_D=O_D(4)。特異・可約・非被約でもよい。

さらに第一の反射解消 0→O(−1)⁴→O⁸→E→0 が局所自由な E を定めると仮定する。第一 net の安定性は十分条件。このとき V=E*|D⊗M は rank4、deg56、h⁰=h¹=8 であり、`uni:picard-petri` は

\[
\mathcal P_\beta\simeq\ker\{H^1(O_D)\xrightarrow{\cup} \operatorname{Hom}(H^0(V),H^1(V))\},
\]
\[
\dim\operatorname{Ext}^2_\Lambda(I_3,P_3)
\ge15-\operatorname{rank}\mu_V=51-\operatorname{rank}(D_\beta,L_\kappa)
\]

を与える。μ_V:H⁰(V)⊗H⁰(V*ω_D)→H⁰(ω_D) は64→15の Petri trace。AS の必要条件は**全射性**である。

全積が有限部分スキーム Z で消えれば Ext²≥h_Z(4)。一点で二つの切断評価像が直交すれば排除できる。一方の全切断がそこで消える場合も含む。評価像の次元の和が四以下という数値だけでは直交性は従わない。

第一判別四次曲線には双対平面 P(B*) 上の反射を用いる。β の反射 Steiner 束が局所自由、四次曲線上で rank N=3 なら、rank7・deg14 の束と64→3の Petri trace が得られる。行列による必要階数は79×48行列の18である。

## 5. 支持変形を含む完全な Petri 判定

`uni:complete-yoneda-petri` は反射を二項 perfect 複体 E•=[4O(−1)→8O] として用いる。η:A*→R*⊗B の単射性、rank κ=20、非零判別式、全点余階数一を仮定し、反射の余核の局所自由性は要求しない。F=i_*M とすると

\[
\Psi:K\otimes Q^*\longrightarrow\operatorname{Ext}^1_{\mathbb P^2}(F,F(-3)),
\qquad s\otimes t\longmapsto s(-3)[1]\circ t
\]

は末端 Φ_R の双対である。その標的には自然な完全列

\[
0\to H^1(O_D(-3))_{35}\to\operatorname{Ext}^1(F,F(-3))_{50}
\xrightarrow{\pi}H^0(\omega_D)_{15}\to0
\]

がある。μ=πΨ と置くと、分裂を選ばず ν:ker μ→H¹(O_D(−3)) が定まり、

\[
\dim P_\beta=15-\operatorname{rank}\mu,\qquad
\dim N_\beta=35-\operatorname{rank}\nu.
\]

末端 gate は μ と ν の両方の全射性と同値である。E が束なら μ は通常の trace、一般には導来 Hom の合成で定義する。第一四次曲線側も同様で、完全列の次元は14–17–3、障害次元は3−rank μ_in と14−rank ν_inとなる。AS の全段条件との同値ではない。

`dual_support_petri()` は Lᵗw=Dᵗa を解き、ν を a への射影として厳密に構成する。a(f)=0 は確認し、行列式の一座標を恣意的に捨てない。既存の非AS対照例では μ の階数15、ker μ の次元49、ν の階数23で、(dim P,dim N)=(0,12) を再現する。

### 余因子公式と一点での排除

`uni:explicit-adjugate-petri` は μ の値を実際の四次式として与える。行優先の双対座標 w=Lᵗa の各7×7ブロックを転置して W_i:F→C とする。Σβ_iW_i=ΣW_iβ_i=0 の下で、巡回順 (i,j,k) に対し

\[
h_W(x)=\frac{\operatorname{tr}\bigl(\operatorname{adj}\beta(x)
(\beta_jW_i\beta_k-\beta_kW_i\beta_j)\bigr)}{x_i^2}
\]

は四次多項式で、三つの表示は一致する。可除性は幾何的仮定なしの多項式恒等式であり、全点余階数一なら Čech 計算で μ と、規約に依る全体符号を除いて同定できる。符号は像・核・階数・点での消滅に影響しない。`explicit_petri_quartics(beta,L.T)` が15×64係数行列を返し、`explicit_petri_numerators` は判別曲線上でも計算できる。負の対照例について、六次式を決定する28点による恒等式証明書と、支持写像から得る49次元核との一致をQ上で確認した。

`uni:petri-point-commutator`：p=[0:0:1]、adj β(p)=kℓ とし、r_b=(1_R⊗ℓβ_b)K、q_b=Q(1_A⊗β_bk) と置く。点評価行列は q₁N₂r₀−q₀N₂r₁ で、N₀ が可逆なら

\[
q_1(N_1N_0^{-1}N_2-N_2N_0^{-1}N_1)r_1
\]

になる。この合成が零の点が一つでもあれば μ は非全射で、末端Ext²は非零である。全体を零にする必要はなく、中央交換子の r₁ の像が q₁ の核に入ればよい。共通残余T上でこの包含が成立するかが次の検査対象である。

型を無視した β⁻¹ の積は使わない。特に W_i:F→C と β⁻¹:F→C の合成 β⁻¹W_i は型が合わず、両空間を座標的に同一視した式は左右基底変更で不変にならない。

`uni:support-family-negative-control` はこの十二方向が実際の滑らかな局所族をなすことも証明する。β=(I,D,D²+1wᵗ)、D=diag(d_i) の十四変数に、固定二点での行列式零という二つの独立な方程式を課す。行列式の z=0 制限が d_i を、残る各直線上の制限が w_i を一次で検出するため、支持写像の微分は単射である。d_i が相異なり w_i≠0 なら全点余階数一も直接確認できる。この例の第一Endは三次元で、始点Schurにも失敗する。残る安定N4の反例ではない。

## 6. 特異な古典側：数値生成から四複体の判定へ

`uni:ample-serre-closure`：X が射影 Gorenstein、ω_X=O_X(−H)、H ample とする。O_X を含む有限強例外束列の生成する C が C(H)⊂C 又は C(−H)⊂C なら、C=DbCoh(X)=Perf(X) かつ X は滑らか。これは標準的な ample 生成の帰結である。

`uni:serre-numerical-sheaf-criterion`：X が整で例外列が数値 Grothendieck 群を生成すると仮定する。G_j=iS_C⁻¹(E_j)[dim X] が全て通常の coherent sheaf で、比較 E_j(H)→G_j が一般点で同型なら、比較は全域で同型になる。左直交性から余核は数値零となり、Hilbert 多項式零と Serre 消滅・大域生成から余核が消える。G_j の局所自由性は不要である。

`uni:numerical-k-four` は Picard 数一の整な射影 lci 三様体で K_num(Perf X)_Q の次元が四であることを、lci Riemann–Roch の四座標から証明する。従って四項例外列は数値基底になる。さらに `uni:picard-smoothing` と `uni:integral-classical-picard` により、**整な**定階数六の古典的 X_β は Pic(X_β)=ZH、K_num rank4 を持つ。非退化 net の一般 pencil、BKM Proposition B.6 のlci・H²(O)=0、線束の形式的延長と代数化を使う。全ての定階数六の X_β が整であるとは証明していない。

従って整な古典側の具体的な未解決ゲートは、(i)四項強例外束列の実現、(ii)第一逆Serreの四つの像G_jの層性、(iii)比較射の一般点での同型性である。Morita規約を合わせて M_j=ν₃⁻¹P_j とすれば G_j=M_j⊗ᴸ_B T であり、3RIによるM_jのmodule性からG_jの層性は自動ではない。長さ三以下のprojective resolutionを束へ移した複体の負次数cohomology（Tor_i^B(M_j,T), i>0）を調べる。

`uni:serre-3ri-counterexample` は一般的な自動一致に対する明示反例を与える。X=Bl_{V(x₀,x₁x₂)}P³ は一つのnodeを持つGorenstein Fanoで、−K_X=4L−Dはvery ample。(O,O(L),O(2L),O(3L)) のEndは全段3RIを満たすBeilinson代数だが、比較欠損は Δ⁻(T_j)=O_D((j+4)L)[−4]≠0 である。隣接Hom型(4,4,4)なのでFaenzi型の反例ではない。数値生成を欠くため上の十分条件と矛盾しない。

### 有限支持の場合の層性：既知の acyclicity lemma の適用

CM三様体上のベクトル束複体 F⁻³→F⁻²→F⁻¹→F⁰ で、負コホモロジーが有限個の閉点に支持されるなら、全ての負コホモロジーは零である。これは [Stacks, Tag 00N0, Lemma 10.102.8](https://stacks.math.columbia.edu/tag/00N0) の特別な場合。原文を確認した既知結果であり、新規性は主張しない。

局所コホモロジーによる直接証明も短い。閉点の局所環はCM・次元3なので、自由項の局所コホモロジーは次数3だけにあり、RΓ_m(F)は次数0以上に集中する。他方、E₂^{p,q}=H_m^p(H^qF)でq<0の項は有限長だからp=0だけにある。E₂^{0,q}への入射微分はなく、出射先は負のqかつp>0で零。従ってこの項は負次数の極限項に残るため零である。

第一逆Serre像が長さ3以下の束複体で表される状況では、上の数値Serre判定の層性を「負コホモロジーが有限支持」に弱められる。AS条件が特異点以外でのexactnessを強制すること、および特異集合が有限であることは未証明で、一般の特異fiberへ自動適用しない。

特異点の非perfect残余と反標準twistによる検出は有効だが、一様段数は未証明。特異三様体の点を通る Cartier 曲面を滑らかなK3として扱わない。

## 7. 優先する次の一手と分担

1. **Chatの主課題：残る(2,3)小旗の特殊層のPetri障害を調べる。** §5の余因子公式・交換子因子化を、まず長さ3の小旗退化スキームで評価する。中央一次元の二旗がある場合は、§9の次数九のTで全64積を評価する。Tが非被約ならイデアルによる消滅と台の一点での消滅を区別する。後者一つでも排除には十分だが、現時点では未証明。特定標本の階数欠損を全残余の証明としない。
2. μが全射の範囲では、νの像が35次元を張らない理由を探す。固定した部分・商の拡大方向からK,QとD,Lを作る。固定表示内の変形と第二net全体の変形を区別し、支持方向を捨てない。
3. **Codex側の個別解析との接点：** 第二netと転置の両側に(2,3)旗がない場合は、旗の有限性を仮定せず排除済み。残余は少なくとも片側に(2,3)旗を持つ特殊層。個別解析と評価退化点は `completion_extensions.md` が正本。こちらの二旗残余Tは基底空間上の完全交叉であり、既存の貼合せパラメーター上の双次数(9,9)との同一視は未証明。
4. **特異な古典側：** 整性・四項束列の実現を確認した上で、第一逆Serre四複体の負cohomologyと比較のgeneric rankを調べる。数値群の計算と全段AS検査は別の問題である。

## 8. 文献・検証の状態

Beauville, *Determinantal hypersurfaces*, Michigan Math. J.48 (2000),39–64, [arXiv:math/9910030](https://arxiv.org/abs/math/9910030), Propositions3.1,3.3 を線型行列式表示の比較に用いる。Hitching–Hoff–Newstead, *Nonemptiness and smoothness of twisted Brill–Noether loci*, Ann. Mat. Pura Appl.200 (2021),685–709, [DOI](https://doi.org/10.1007/s10231-020-01009-x), [arXiv:1804.01260](https://arxiv.org/abs/1804.01260), §3.3・Proposition3.5・Corollary3.6 の cup product/Petri trace 比較を一次本文で確認した。一般曲線・一般束の Petri 単射性を、この特殊な平面曲線・束への全射性の証明に流用しない。

本数値型への適用、非可解対称性認識、完全Yoneda–Petri、旗の次数・残余の同定、Serre比較判定の独立した新規性は未確認。今回、追加した証明と必要な既存補題を独立に点検し、[verify_uniform_obstructions.py](../scripts/verify_uniform_obstructions.py) により MU/Jordanian の HH 縮約、上記対照例、行列式微分、SL₂ 補助恒等式を有理数上で検算した。形式証明器による確認、既存原稿全体の再監査、全残余の排除は未実施。組版と保存の確認範囲は [再現手順](../docs/reproduction.md) を参照する。

## 9. 個別解析から得た共通の階数障害

- 正方 net の滑らかな判別曲線上では、各評価の核は一次元である。同じ側の複数の旗で、同じ矢印評価点における核の像が二次元以上を張れば、全 net の余階数は二以上となり、余因子公式で判別曲線の特異点が生じる。特に始点が互いに素な二旗では、階数低下スキームの台が交われない。これは末端の微分計算より前に使える。
- 一線交叉の `(10,10)` Hankel 分岐では、共通二次曲面の長さ四の基点が共通評価空間を与える。その中の第一部分鉛筆を消す評価点は上下で一致し、基点四次式の関係テンソルが各旗の非零核を与える。このため共通二次曲面の対称・非対称分岐が一括して消える（主稿 `sep:septic-hankel-ten-common-quadric-all-excluded`）。共通二次式なしの有限旗分岐は、以下の評価退化因子と表示の変形により排除される。
- Hankel 補正の射影化では、対角縮約階数九の境界で補正分子が階数一になる。中央射影の核が一点評価の消去超平面であれば、その分子は評価平方に一致する。補正写像が核直線の線型同型であれば、この境界を使って評価平方の方向を階数十の像から除外できる（`sep:septic-hankel-ten-point-boundary-exclusion`）。退化する補正も含む一点交叉の排除には、次の重複度を用いる。
- 評価退化の重複度も排除に使える。固定旗の一点評価を局所消去し、退化因子を法とした垂直直線に階数九の補正恒等式を延長することで、次数五の評価退化因子が四次基点式を割る矛盾を得る。これにより一点交叉および非対称な階数十の全排除が成立した（`sep:septic-hankel-ten-point-all-excluded`）。
- 固定第一 net のもとで補助表示を動かし、固定した補助データをもつ軌道内でその表示の値が有限個に限られれば、表示側の次元下界が末端非剛性を与える。最後の一線交叉 Hankel 分岐では、下側表示の九条件と二つの核直線条件を課した局所次元は五以上、同一評価曲線の表示は四次元なので、この方法で全排除した（`sep:septic-hankel-ten-disjoint-moving-excluded`）。個別の一次変位全体を列挙する必要はない。
- 同じ Hankel 表示から得る旗では、二つの係数包含をまとめた写像の核を取ると、旗の交わりを定階数線型空間の問題に移せる。滑らかな判別と安定性で階数一・二の関係を排除し、三次正方行列の行列式から共通二次核を高々二次元に制限した（`sep:septic-moving-hankel-two-flags`）。正次元旗を持つ残余の圧縮であり、末端障害の非零までは示していない。
- 同じ抽象旗の異なる包含が互いに素な始点を持つ場合、その抽象旗の階数低下点は両包含に共通である。評価行列の階数低下の非空性を Chern 類で保証すれば、判別曲線の滑らかさと矛盾する。固定 Hankel 表示ではこれにより左右の二次核を一次元に決定でき、旗族全体の有限性は不要となる（`sep:septic-fixed-hankel-flag-unique`）。

- 固定した上側表示から左右の上旗が一意に復元できるとき、交差ブロックの零条件により反対側の上旗の終点の消去空間が下旗の始点を決める。下旗から下側表示が復元されるため、旗全体が正次元に動いても、上側表示を固定した軌道内で下側表示は一定である。この組合せで両側に (2,3) 旗のない滑らかな七次分岐を排除した（`sep:septic-hankel-ten-disjoint-moving-excluded`）。
- 小旗の極大小行列式の生成次数から、退化スキームでの核直線像は旗の始点全体を張る。抽象旗を固定したとき、基底変更で自明な拡大変位は双対数上でも旗を固定する。このため射影拡大空間の接方向に末端検査を制限しても基底変更との余分な重複が生じない（`sep:septic-small-flag-extension-test`）。
- 同一旗から生じる二つの核テンソルが第一 net への全点単射な pencil を与えると、pencil の余核束で第一 net を乗法表示に移せる。二次式二成分の均衡型では安定性が各点で矢印係数の独立性を保証し、第二判別が直線を含まないことが束写像の全射性を保証する。縮約の核次元を捻りの前後で比較し、旗上の二次元核を排除した（`sep:septic-two-three-double-kernel-excluded`）。
- 第一の部分と商だけで縮約階数を使い切る場合、全体の縮約連結は零である。同じ連結を第二の部分・商に制限すると、部分側の像は Hom の境界像に入り、商側の階数は部分側の余核次元で抑えられる。一次元の (2,3) 旗上縮約核に適用すると第二側の旗から商への非零射が必要となる（`sep:septic-two-three-single-kernel`）。
- 固定した小旗と商の拡大変位は判別の支持方向だけで検出できる。退化スキームは互いに素であり、二つの Hilbert–Burch 解消の積によって拡大空間はそれらを通る七次式の線型系に一致する。固定曲線上で両退化因子を動かす差写像の微分は、旗から商への Hom の次元だけ階数が下がる（`sep:septic-small-flag-determinant-system`, `sep:septic-small-flag-difference-petri`）。
- 商を固定し旗と拡大だけを動かすと、末端微分は商から来る余核方向を全て殺す。基底変更による旗の移動を Hom(H,G) で補正した上で、末端障害に正の下界を与えられる。さらに商の極大小行列式の評価が旗の非共線な退化スキーム上で一定の核直線を与えることは、商の共通核につながるため排除できる（`sep:septic-fixed-quotient-terminal-bound`）。
- 旗から商への階数 (1,1) の射は、旗の左核と商の右核が同じ直線上で一定となる条件に等しい。極大小行列式がその直線上で共通因子を持つことから、退化因子の交叉長さは正確に2と4になる。階数 (2,2) の像判別が滑らかな場合には、商の核直線射の次数を二次曲線上で計算して交叉長さ7を得る（`sep:septic-two-three-image-geometry`）。
- 第一・第二両側の縮約連結を比較すると、旗から商への包含を引き戻した自己拡大の連結は第一拡大の連結像で消える。固定第二 net 内の旗の一次変位として読むと、退化因子は判別曲線内で動き、各支持点での非消滅は評価余階数一から従う（`sep:septic-two-three-self-extension`）。
- 同一の小旗の自己拡大では、局所極大小行列式の一次部分は一つの元から生じる。滑らかな判別式がその元を曲線上で元の退化イデアルの平方に押し込むため、自己拡大部分の評価退化は固定曲線上の二重因子になる（`sep:septic-self-extension-double-divisor`）。
- 長方形の部分と商を固定したとき、貼合せを商の評価核から部分の評価余核への写像に移せる。自己拡大 (4,6) と商 (3,1) の場合は二行二列の行列式が七次判別となる。係数階数が落ちる商では零評価点での二条件を課すと拡大空間を回復できる（`sep:septic-self-extension-plucker`）。
- 自己拡大の二層に沿って固定貼合せの末端微分を分解できる。先に上層の微分を取り、下層で商余核に消える変位を上層の余核へ送ると、上層での補正可能性を線型写像で検査できる。旗の一意性が双対数上で成り立つため、基底変更方向の次元も正確に引ける（`sep:septic-self-extension-filtered-petri`）。
- 元の部分表現と反対向きの小旗を使うと、残余商の共通核への連結の制限を下から抑えられる。滑らかな七次で商の係数階数が2の場合、同時転置後の (1,2) 旗の末端検査により、この連結が零となる配置を排除した（`sep:septic-self-extension-simple-summand`）。
- 共通核への連結が階数一の場合、第一拡大が消す直線は、共通核を引き戻した二次元の境界像に含まれる。自己拡大の上右列がその共通核の列で因数分解するため、商の一部の三次判別は固定七次曲線上で二重退化因子を含む（`sep:septic-self-extension-simple-contact`）。
- 核直線の商への射影を二段階で取ると零因子は加算される。途中の商の極大小行列式ベクトルから共通退化因子を除くことにより、最終商へ残る二成分の共通零点と中間の正方行列式の因子を区別できる。この方法で共通核分岐の残余三次曲線を同定した（`sep:septic-common-kernel-residual-cubic`）。
- 第一拡大の連結を第二の二つの逆像で比較すると、その商の縮約が全射であるため、上の連結の像が下の連結の像を全射的に与える。これにより共通核への連結の階数一分岐では中間三次 net の縮約階数も8に決まる（`sep:septic-common-kernel-first-connecting`）。
- 被約な小旗退化三点を座標点に取ると、縮約連結を各第一評価の余核に射影できる。独立な二評価の像の和が安定性から全終点を張るので、階数一連結のとき階数二の第一評価は中間三次判別の直線成分を強制する（`sep:septic-common-kernel-reduced-triangle`）。
- 階数三の第一評価の左核から得る係数行空間は、安定性により互いに異なる二平面である。三行のうち二つ以上の余核射影が生きていると、階数一連結の核超平面は有限個の直線の消去に限られる。固定核で追加列を線型に絞れる（`sep:septic-common-kernel-triangle-hyperplane`）。
- 固定した自己拡大類を各退化点で評価すると、追加列の係数と引き戻しの線型形式の値の積に分解される。行ごとの係数比と組み合わせると追加列は射影的に一意となるか、二次 Veronese 曲線上に限られる。座標点での核を比較し、後者も二候補までに絞った（`sep:septic-common-kernel-triangle-cubic`）。
- 階数一連結の商への射影が既に階数一なら、残る上側で核を固定する条件は線型である。自己拡大に固有な単冪変換を割って貼合せの自由度を下げ、最後の固定商での末端候補は階数一 Segre 多様体の次数で一様に抑えられる（`sep:septic-common-kernel-reconstruction-bound`）。
- 抽象的な中間部分 net を固定しても、商の零評価点を動かせる場合がある。中間部分の旗を部分と商の一意性から双対数上で復元できれば、この動く点の接方向は固定点での末端検査の余核で独立に検査できる（`sep:septic-common-kernel-moving-point`）。
- 抽象小旗を固定するだけで二段の旗と商の共通核を復元できると、中間部分そのものの変位も基底変更に埋もれない。自己拡大の平方零自己準同型だけを先に割ることで、変位を下層の法空間の余核で独立に検査できる（`sep:septic-common-kernel-moving-preimage`）。
- 固定第一 net の旗を左核直線と係数点から復元すると、旗の接次元を第一部分の一点評価で読める。被約な退化三点の場合に接次元が増える点は、反対側で第一商の係数直線が三点の対辺になる条件と一致するため、末端候補から外れる（`sep:septic-common-kernel-moving-first-flag`）。
- 固定第二 net 内の小旗を graph で記述すると、旗から商への射の平方に当たる障害を共通核からの持ち上げで消せる。さらに三次の障害は上側の追加列を引き戻した拡大類として計算できる（`sep:septic-common-kernel-flag-jet`）。

### 核直線の次数と二旗の共通残余

`uni:independent-flags-minor-ideal` はm本の直和始点について I_{n−m+1}(β)⊂ΣI_i を与え、共通退化スキームの重複度・Jacobian長さを制約する。m≥3でpairwise intersection零だけを直和と同一視しない。

整な次数nの判別曲線で全点余階数一なら、核直線写像γの超平面束の次数はn(n−1)/2である。`uni:flag-kernel-scheme` は(a,a+1)旗の退化スキームがγ⁻¹P(U)で長さa(a+1)/2であることを示す。始点が同じ真部分空間に収まり二つずつ交わらなければ、これらの長さの和はn(n−1)/2以下。n=7では同じ六次元空間内の(3,4)旗四つを排除する。

現行の「四旗」はβの二旗と転置βの二旗であり、上の同一始点内の四旗ではない。同じ側の二旗の長さは12なので、次数21との間に9が残る。滑らかなDで中央一次元の行列表示 β=[[P,u,0],[v,ℓ,w],[0,z,Q]] を取ると、`uni:two-flag-common-residual` は両側の残余が同じT=(det P=det Q=0)であることを証明する。3+1+3では長さ9。非被約なTも含め局所DVRの重複度で示している。

このT上で全Petri積が消えること、Tの像と既存貼合せパラメーターの次数9が同じ構造であることは未証明である。整な特異曲線への残余因子等式の拡張も追加検討を要する。
