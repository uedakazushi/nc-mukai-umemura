# 統一的な排除原理

2026-12-06 / 統一原理 v1。証明の正本は主稿の [uniform-obstructions.tex](../papers/sections/uniform-obstructions.tex)。本ノートは適用条件、限界、次の研究課題を整理する。個別型の現在地は [completion_extensions.md](completion_extensions.md) と [jordanian-completions.md](jordanian-completions.md) を参照する。

## 1. 目的と現時点の結論

全 AS 分類という目標は維持し、個別の境界標準形の列挙と並行して、両端 Ext 条件から型に依存しない障害を取り出す。現在の有効な軸は次の三つである。

| 原理 | 証明したこと | 適用に残る問題 |
| --- | --- | --- |
| 連結対称性 | 両端条件下で第一・第二 net の連結 stabilizer が一致。第一判別式非零かつ非可解なら MU | 可解な対称性や対称性のない候補には別の障害が必要 |
| 判別曲線の変形 | 末端 Ext² を行列式固定方向と行列式を動かす方向に分離。可逆層の場合、前者を Picard–Petri の核と同定 | 残る安定 N4、特に Hankel (10,10) で少なくとも一方が非零であることは未証明 |
| 幾何的 Serre 比較 | 強例外束列の部分圏が正または負の反標準 twist に閉じれば X は滑らか | 抽象的 AS 条件から束列の実現と比較欠損の消滅を導く橋渡しが未証明 |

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

## 5. Picard 条件だけでは検出できない障害

`uni:picard-insufficient` は [既存の整数入力](../scripts/verify_smooth_septic_non_as.py) に対して

| 量 | 値 |
| --- | ---: |
| rank κ | 20 |
| rank L_out | 38 |
| rank D_β | 36 |
| rank(D_β,L_out) | 51 |
| dim P_β | 0 |
| dim N_β = dim terminal Ext² | 12 |

を有理数上で確認する。D_β の全階数36から、全余因子が同時に消える点がないこと、従って全点余階数一も従う。Picard 上の Petri は単射なのに、判別曲線を動かす障害が十二次元ある。

この例の第一 net の End は三次元であり、始点 Schur 条件にも失敗する。従って残る安定 N4 での追加構造の可能性までは否定しない。しかし、固定曲線の Picard 変形だけで一般の末端条件を回復できるという方針は成立しない。

## 6. 特異な古典側：必要な Serre 比較

`uni:ample-serre-closure`：X が射影 Gorenstein、ω_X=O_X(−H)、H ample とする。O_X を含む有限強例外ベクトル束列が生成する C が C(H)⊂C または C(−H)⊂C を満たせば、C=DbCoh(X)=Perf(X)、従って X は滑らか。証明は本文に置く。標準的な ample 生成の帰結として扱う。

包含 i:C→Perf(X) とその左随伴 l に対して S_C⁻¹=l S_X⁻¹i は自動だが、比較写像 S_X⁻¹i(E)→iS_C⁻¹(E) が同型とは限らない。その fiber Δ⁻(E) は左直交にあり、四つの生成元で全て零なら上の原理を適用できる。

**未証明の核心**は、抽象的 AS 条件から幾何的な強例外束列の実現と Δ⁻(E_i)=0 を導くことである。有限 thread の smooth proper 性だけでは不十分で、これは全 incidence で既に成立する。特異三様体の点を通る Cartier 曲面は embedding dimension≥3 なので、その点を滑らかな K3 切断で調べることもできない。

特異閉点 x では右射影 P(k(x))→k(x) の錐 F_x は非零で nonperfect な右直交対象となる。十分大きいある m で RHom(O(−mH),F_x)≠0 となり、幾何的反標準反復が C の外へ出る。ただし、その m の一様上界や抽象 AS 検査の失敗段との一致は未証明。

## 7. 優先する次の一手

1. **残存する安定 N4 の幾何で P_β または N_β を非零にする。** 滑らかな七次で残る (2,3) 旗を用い、固定した部分と商の拡大方向から K,Q と二つの行列 D,L を作り、行列式固定部分と支持移動部分を分ける。
2. P_β を狙う場合、V と V*ω_D の評価を K,Q の既存表示から復元し、全 Petri 積の共通基点または評価像の直交性を幾何的に証明する。64→15という次元だけでは非全射性は出ない。標本の階数不足から全点の排除を推測しない。
3. P_β=0 の範囲では、N_β の非零な支持変形を作るか、支持変形も零となることが既知の古典・Jordanian認識を強制するかを調べる。§5の例は支持変形を捨ててはいけない理由である。
4. 特異な定階数六については Δ⁻(E_i) を束複体で明示し、AS の全逆 Serre 条件がその消滅を含意するかを調べる。先に束の実現を確認する。

## 8. 文献・検証の状態

Beauville, *Determinantal hypersurfaces*, Michigan Math. J.48 (2000),39–64, [arXiv:math/9910030](https://arxiv.org/abs/math/9910030), Propositions3.1,3.3 を線型行列式表示の比較に用いる。Hitching–Hoff–Newstead, *Nonemptiness and smoothness of twisted Brill–Noether loci*, Ann. Mat. Pura Appl.200 (2021),685–709, [DOI](https://doi.org/10.1007/s10231-020-01009-x), [arXiv:1804.01260](https://arxiv.org/abs/1804.01260), §3.3・Proposition3.5・Corollary3.6 の cup product/Petri trace 比較を一次本文で確認した。一般曲線・一般束の Petri 単射性を、この特殊な平面曲線・束への全射性の証明に流用しない。

本数値型への適用、非可解対称性認識、障害の分離の独立した新規性は未確認。今回、追加した証明と必要な既存補題を独立に点検し、[verify_uniform_obstructions.py](../scripts/verify_uniform_obstructions.py) により MU/Jordanian の HH 縮約、上記対照例、行列式微分、SL₂ 補助恒等式を有理数上で検算した。形式証明器による確認、既存原稿全体の再監査、全残余の排除は未実施。組版と保存の確認範囲は [再現手順](../docs/reproduction.md) を参照する。

## 9. 個別解析から得た共通の階数障害

- 正方 net の滑らかな判別曲線上では、各評価の核は一次元である。同じ側の複数の旗で、同じ矢印評価点における核の像が二次元以上を張れば、全 net の余階数は二以上となり、余因子公式で判別曲線の特異点が生じる。特に始点が互いに素な二旗では、階数低下スキームの台が交われない。これは末端の微分計算より前に使える。
- 一線交叉の `(10,10)` Hankel 分岐では、共通二次曲面の長さ四の基点が共通評価空間を与える。その中の第一部分鉛筆を消す評価点は上下で一致し、基点四次式の関係テンソルが各旗の非零核を与える。このため共通二次曲面の対称・非対称分岐が一括して消える（主稿 `sep:septic-hankel-ten-common-quadric-all-excluded`）。共通二次式を持たない表示では、同様に階数低下点を一致させられるかは未決。
- Hankel 補正の射影化では、対角縮約階数九の境界で補正分子が階数一になる。中央射影の核が一点評価の消去超平面であれば、その分子は評価平方に一致する。補正写像が核直線の線型同型であれば、この境界を使って評価平方の方向を階数十の像から除外できる（`sep:septic-hankel-ten-point-boundary-exclusion`）。一点交叉で一般の上下二表示を排除できるが、線型写像が退化する場合は残る。
- 評価退化の重複度も排除に使える。固定旗の一点評価を局所消去し、退化因子を法とした垂直直線に階数九の補正恒等式を延長することで、次数五の評価退化因子が四次基点式を割る矛盾を得る。これにより一点交叉および非対称な階数十の全排除が成立した（`sep:septic-hankel-ten-point-all-excluded`）。
- 固定第一 net のもとで補助表示を動かし、固定した補助データをもつ軌道内でその表示の値が有限個に限られれば、表示側の次元下界が末端非剛性を与える。最後の一線交叉 Hankel 分岐では、下側表示の九条件と二つの核直線条件を課した局所次元は五以上、同一評価曲線の表示は四次元なので、この方法で全排除した（`sep:septic-hankel-ten-disjoint-moving-excluded`）。個別の一次変位全体を列挙する必要はない。
- 同じ Hankel 表示から得る旗では、二つの係数包含をまとめた写像の核を取ると、旗の交わりを定階数線型空間の問題に移せる。滑らかな判別と安定性で階数一・二の関係を排除し、三次正方行列の行列式から共通二次核を高々二次元に制限した（`sep:septic-moving-hankel-two-flags`）。正次元旗を持つ残余の圧縮であり、末端障害の非零までは示していない。
- 同じ抽象旗の異なる包含が互いに素な始点を持つ場合、その抽象旗の階数低下点は両包含に共通である。評価行列の階数低下の非空性を Chern 類で保証すれば、判別曲線の滑らかさと矛盾する。固定 Hankel 表示ではこれにより左右の二次核を一次元に決定でき、旗族全体の有限性は不要となる（`sep:septic-fixed-hankel-flag-unique`）。

- 固定した上側表示から左右の上旗が一意に復元できるとき、交差ブロックの零条件により反対側の上旗の終点の消去空間が下旗の始点を決める。下旗から下側表示が復元されるため、旗全体が正次元に動いても、上側表示を固定した軌道内で下側表示は一定である。この組合せで両側に (2,3) 旗のない滑らかな七次分岐を排除した（`sep:septic-hankel-ten-disjoint-moving-excluded`）。
- 小旗の極大小行列式の生成次数から、退化スキームでの核直線像は旗の始点全体を張る。抽象旗を固定したとき、基底変更で自明な拡大変位は双対数上でも旗を固定する。このため射影拡大空間の接方向に末端検査を制限しても基底変更との余分な重複が生じない（`sep:septic-small-flag-extension-test`）。
- 同一旗から生じる二つの核テンソルが第一 net への全点単射な pencil を与えると、pencil の余核束で第一 net を乗法表示に移せる。二次式二成分の均衡型では安定性が各点で矢印係数の独立性を保証し、第二判別が直線を含まないことが束写像の全射性を保証する。縮約の核次元を捻りの前後で比較し、旗上の二次元核を排除した（`sep:septic-two-three-double-kernel-excluded`）。
