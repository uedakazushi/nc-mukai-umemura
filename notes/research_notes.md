# 主題別研究ノート（索引）

2026-12-05 / 数学 v1.03・構成 v1

必読ではない。[課題別入口](task_map.md) で選んだ課題だけ参照する。以下は旧来の節番号に対応する現行の正本であり、詳細本文は一か所だけに置く。

## 1. 何を既知として扱うか
[既知の入力・主張索引](claims.md)、[文献比較](literature.md)。

## 2. 主張・依存・証明の所在
[主張索引](claims.md)。定理ラベルや主張名で検索する。

## 3. 二つの模型を区別する理由
[導来模型](derived_models.md)。

## 4. 剛性の計算が言っていること
[剛性・局所モジュライ](derived_models.md)。

## 5. 全域の分類模型と局所環
[有限thread・逆Serre・既知開集合・閉残余・被約hull](classification_framework.md)、[第一net・古典幾何・端因子](classification_geometry.md)。
詳しい拡大は [completion_extensions.md](completion_extensions.md)、束・conormalは [apolar_geometry.md](apolar_geometry.md)、Jordanianは [jordanian-completions.md](jordanian-completions.md)。

## 6. 混合高次障害の具体的な課題
[混合障害と有限ジェット](local_obstructions.md)、[quartic gauge](quartic-gauge.md)。

## 7. E8 中心の意味と限界
[中心](center_and_points.md)。

## 8. 境界と点対象：保存する着想
[境界と点対象](center_and_points.md)。

## 9. 保存と次の再開

現在の主稿・コード・証明書・文献だけで研究を再開できる。最優先はI8全域のAS条件と全軌道の分類である。全smooth定階数6βではK3剛性から全AS一意性・有限判定・始点商のscheme同型を得た。全古典族とJordanian軌道は開なので、次は両端gateを課した閉残余の各成分の一般点に集中する。smooth septicの三つの例外閉集合で残る安定N4（一般βと全厳密半安定分割は排除）、Jordanian境界の極限Ga・双対的な判別式制限・滑らかな二重conicのMU認識・第一L²Q型の全排除後に残る直線型と判別式零の検査、特異な古典境界が具体的な入口である。conormalだけでは足りない厳密例、固定二平面κ核の次元≤2、4×3定階数二空間の補助分類は [apolar幾何ノート](apolar_geometry.md) §10に保持する。full hullの残る冪零係数、切断環・Serre偏極の比較は全分類への寄与に応じて進める。原稿、論理点検、計算、組版、保存の状態は [再現手順](../docs/reproduction.md) を参照する。

幾何的threadへの認識は [apolar_geometry.md](apolar_geometry.md) に整理した。束条件からTor定階数6、滑らかさを加えると全点CM twisted cubic対応・基本完全列・full very strong例外列・元のq,βとの積の一致を得て、canonical AS性まで認識する。全ASの網羅と同じ第一関係上の別completion排除は未解決。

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

階数一では伝達関数hの恒等零をSchur性とトーラスの議論で排除。第一netはD固定・スカラー・同時転置を許してhの分子の射影類ごとに高々一形。一般階数六の第二pencilでは正則・特異blockの補正を決定し、全補正零を排除。階数六では正則部分の大きさmと特異補正σにm＋σ≥4、σ≤1が必要。指数(2,2)を排除し、安定(2,1),(1,2)は分子が第一の根で消える場合に限る。等号では補助写像の合成が零。両側巡回なら最大block長から根の重複度を引いた正部分の和が二以上。等号を多項式の可除性に移して(1,1)を排除。混合指数は正則部の最小多項式を第一の非巡回側に一致させ、二つの冪単持上げの交換関係により排除。一般階数五も補助写像の階数一と剰余多項式の可除性および冪単方程式で全排除。階数一持上げで第二netは厳密半安定に限る。厳密半安定の分割は6+1、5+1+1、4+1+1+1、3+1+1+1+1。安定因子の縮約階数下界は次元3,4,5,6で11,12,15,18。6+1の因子階数18・連結写像零。3+1⁴の商は共通像を持つ三次元加群とxの直和で、aは巡回。可逆矢印の行変形と末端有限性で三・四・五次元因子を排除。6+1の残る混合指数も、評価の階数一と剰余多項式・冪単方程式で排除。階数一持上げは全排除し、Jordan型(3,1)のみ残る。主稿 `loc:jordanian-boundary-three-lines-rank-one-excluded`。 残るJordan型(3,1)は第一netを一形に正規化し、縮約階数20を14次正方行列の階数6に還元。第二pencilの一般階数六では重み付き評価退化数≥4。可逆矢印のスカラー候補は小行列式の最大公約式の単根に限る。階数六の重み付き退化数は4と積の二つの階数補正・残余階数の和に等しい。安定で階数六なら重根の矢印階数≤5。指数(2,2)は根零の一次block二つに限った上で冪単方程式により全排除。非対角補正に根零の一次block数の下界を加えると正則部は四次元以上となり、混合指数も全排除。安定階数六は(1,1)に限り、商上のトレース条件により根零で長さ二のJordan blockが必要。一般固有空間から評価余核への写像は非零で、根零の可逆矢印成分に固有値−1を強制。商上の冪単作用により右特異始点から左特異終点への成分は零。根の重複度(2,1,1),(2,2)と長さ二block二つを排除し、正則部は根零の長さ二一つと一次二つ、一次は両方零または零と±1。正則部の全根零の場合と根+1に一次blockがある場合をトレースと冪単方程式で排除。根零の長さ二・一と根−1の長さ一も対角成分・跡と冪単方程式で排除し、(3,1)持上げで安定な第二pencilは一般階数五に限る。安定階数五では正則部なしと根0,±1以外を核と像の条件で排除し、評価余核の交換子方程式から根±1も排除。左右各二つの指数一と根零の一次正則blockだけが残る。根零の最後の安定階数五も評価余核と冪単方程式により排除。第二netは両持上げ型を通じ厳密半安定に限る。(3,1)の組成分割は6+1、5+1+1、4+1+1+1、3+1⁴。三次元因子は核・像を保つ一変数変形で排除。残る三分割では標準形の向きで非一次因子は一意な安定商。縮約階数下界は次元4,5,6で12,15,18、6+1では18かつ連結写像零。6+1の階数保存拡大は一次元で、商pencilは一般階数五、指数(1,1)、正則部は根零の一次三つまたは長さ二・一。中間項は右指数零・左指数一で長さ二の正則blockを一つ加える。4+1³では一次因子部分の階数6とY=Z²が同値。左評価条件と冪単方程式により6+1を全排除。5+1+1は一次因子部分が分裂し、商階数16・階数保存拡大次元2・正則部は根零二形。5+1+1の全体は一般階数五・右指数(0,0)・正則根零。残る両端条件は未判定。主稿 `loc:jordanian-boundary-three-lines-j31-five-middle-pencil`。
