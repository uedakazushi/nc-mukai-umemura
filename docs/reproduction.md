# 再現手順と確認範囲

2026-12-12 / 統一原理 v2（統合先の数学版は研究方針を参照）

## 第一の旗曲線による七次の排除

[次数公式と応用](../papers/sections/septic-flag-degree.tex) は記号的な証明である。安定性と商の階数からの反射旗、相対 Hilbert–Burch 解消の捻り、一般直線に制限した Euler 標数を点検した。独立に c₂(W*−E*(−1)) の混合係数を計算して 3e−2w と照合し、左核 incidence の四式の交叉数 4,6 および第一の四次が非被約な場合の重複度を確認した。厳密半安定型については整性で再使用できる議論を照合し、3+1 で一次因子の評価が余階数一の場合は滑らかさを使わず接条件を再計算した。さらに安定第二の一次商排除について、商の非等自明性、余階数の組と各接条件の次元、同時転置による適用を独立に点検した。全点主張には標本計算を使っていない。形式証明は未実施。

## 既約三次と既約四次の積

[第一の安定性・鉛筆](../papers/sections/septic-three-four.tex) と [滑らかな第一の排除](../papers/sections/septic-smooth-first.tex) は標数零の証明である。正方部分と核直線の二つの拡大変位、巡回鉛筆の非被約基底での因数分解、接線切断の残余点、垂直成分の重複度を点検した。滑らかな第一では三点対応の被約性、四頂点上の三辺、相対双対化、Clifford の等号条件と作用、核双対の次数6と10の排除を照合した。次数10での三次側の Euler 標数は −1、評価束とその部分束の次数は18と16。有限標本に依存しない。LuaLaTeX・latexmk で655頁と SyncTeX を生成し、14.513–14.526 のリンク先と本文を PDF 抽出で確認した。未解決の参照・引用や新設小節の行溢れはなく、既存の別箇所の Overfull 7件は残る。VS Code UI、形式証明、特異な第一への延長、既存原稿全体の再監査は未実施。

## 統一原理の現行検証範囲

`python3 scripts/verify_uniform_obstructions.py` を既存 `requirements.txt` の環境で実行した。全計算はQ上の厳密演算。MU/Jordanianの縮約rank20、Petri像の次元17/50、結合階数50/60、HH¹²³=(3,12,14)/(1,0,4)を再構成する。

非AS対照例では末端Petri38・行列式微分36・結合51、行列式固定部分0・支持変形12を確認した。第一Endは3なので始点gate合格とはしない。非零行列式と微分の全階数から、判別曲線上の全点余階数一も従う。`dual_support_petri()` は完全Yoneda–Petriのμrank15・ker μ49・νrank23を再現する。十四変数の局所切片では制約微分rank2、全行列式微分rank14、制約上の支持微分rank12を確認した。局所族の実際の滑らかさと支持写像の単射微分は本文にも証明がある。

`explicit_petri_quartics()` は余因子公式の15×64係数行列を作る。全64列について左右の基底変更消滅条件を確認し、斉次六次式を決定する28点の一意補間により、座標平方による可除性と三つのchart公式の一致を厳密に検査した。得られた四次式行列の階数は15で、その49次元核は独立に構成した双対支持写像のgraphからの核と一致する。有限標本で一般点を推測する検査ではなく、この具体例の多項式恒等式の完全検査である。一般の多項式恒等式と自然なPetri写像との同定には本文の証明を用いる。

SL₂補助恒等式、次数4/7の一意補間格子、行列式微分の小例も同スクリプトで確認する。滑らかさの既存Jacobian判定や全逆Serre条件は再実行しない。完全Yoneda–Petri、余因子公式、旗の次数と共通残余、Picard平滑化、数値Serre判定と反例は追加証明を独立点検した。一次文献と仮定は `notes/literature.md` に整理する。形式証明器は使用していない。

`python3 scripts/check_research_entry.py --strict` と `python3 scripts/verify_structure.py` は通過した。後者は全TeX入力・ラベル・引用の欠落を検査する。計算・論理点検・組版を区別し、並行して追加された個別Hankel排除全体を今回独立再検証したとはしない。

LuaLaTeX 1.18・latexmk 4.86で、数学v1.286に統一原理v2を統合した主原稿を組版し、PDF572頁とSyncTeXを生成した。未解決参照・引用、欠字は零。追加節のoverfull/underfullは零で、既存の他節にはoverfullが7件と旧字体指定の警告1件が残る。追加範囲の表示は569頁の中間版の43–61頁を全て確認し、符号規約追記後の572頁版は47–61頁を再確認した。欠け・重なり・欠字はなかった。全572頁の表示監査はしていない。その後に取り込む並行作業の既存節の追加は、当該組版に含めたと報告しない。

この作業環境のシステムTeXにはlualatex.fmtが欠けていたため、既存の互換TeXツリーのformat・LuaTeX-ja・フォントを環境変数で指定し、repoのlatexmk設定自体は変更せずに検証した。通常環境の再生成にはLuaLaTeX・LuaTeX-jaを含む完全なTeX Live/MacTeXが必要。`latexmk papers/nc-mukai-umemura.tex` でPDF・SyncTeXをbuild/へ生成する。VS Code UIの操作は未検証。

## 1. 現行証明と今回の検証範囲

以下は現行結果の検証状態であり、保持する全計算を今回再実行したという意味ではない。

v1.22では定理14.76と系14.77を追加し、両判別式恒等零で第二一般階数五の分岐を全排除した。残る一般階数六では一次因子の指定点の階数は五以下である。`python3 scripts/verify_smooth_septic_non_as.py` で右最小blockの核の次元と拡大行の評価を記号演算で照合した。LuaLaTeX・latexmk で313頁と SyncTeX を生成し、154–156頁の組版を確認した。残る一般階数六の判定および形式証明器による検証は未実施。

v1.23では命題14.78を追加した。指定点階数五では右最小指数は2・3・4で，指数4では一次因子が商かつ拡大列の係数 a=0 が必要となる。`python3 scripts/verify_smooth_septic_non_as.py` で指数2・3・4の縮約核と二直線の独立性を検算した。LuaLaTeX・latexmk で314頁と SyncTeX を生成し，156頁の命題の組版を確認した。残る指定点階数五の判定と形式証明器による検証は未実施。

v1.24では系14.79で指定点階数五の右最小指数4を排除した。右最小blockの全有限係数評価の階数と，二矢印の縦連結の階数を `python3 scripts/verify_smooth_septic_non_as.py` で有理数上の記号演算により照合した。LuaLaTeX・latexmk で315頁と SyncTeX を生成し，156–157頁の組版を確認した。指数2・3の判定と形式証明器による検証は未実施。

v1.25では系14.80–14.82で指定点階数五を全排除した。右最小blockの縮約余核の座標を `python3 scripts/verify_smooth_septic_non_as.py` で有理数上照合した。LuaLaTeX・latexmk で317頁と SyncTeX を生成し，157–159頁の組版を確認した。指定点階数四以下の判定と形式証明器による検証は未実施。

v1.26では系14.83–14.84で，一般右核像が一次元なら指定点階数によらず右最小指数4を排除し，指数2・3に向き別の必要条件を得た。中心での三項の縮約列と全非零係数の場合の階数を `python3 scripts/verify_smooth_septic_non_as.py` で照合した。LuaLaTeX・latexmk で318頁と SyncTeX を生成し，159–161頁の組版を確認した。残る候補の判定と形式証明器による検証は未実施。

v1.27では系14.85で指定点と右核直線束の中心が一致する分岐を両向きで排除した。中心での縮約余核への二成分の写像が全射となることを `python3 scripts/verify_smooth_septic_non_as.py` で照合した。LuaLaTeX・latexmk で320頁と SyncTeX を生成し，161–162頁の組版を確認した。中心外に残る候補の判定と形式証明器による検証は未実施。

v1.28では系14.86で，一般右核像が一次元の向きでは一次因子が商に限ることを示した。対称な商変形の次元25・35を `python3 scripts/verify_smooth_septic_non_as.py` で有理数上照合した。LuaLaTeX・latexmk で321頁と SyncTeX を生成し，162–163頁の組版を確認した。一次因子が商となる候補の判定と形式証明器による検証は未実施。

v1.29では系14.87で右最小指数2の商の縮約核・連結写像階数・自己準同型次元の可能性を特定した。証明の階数計算を点検し，既存の補助検算 `python3 scripts/verify_smooth_septic_non_as.py` を再実行した。LuaLaTeX・latexmk で321頁と SyncTeX を生成し，163頁の組版を確認した。残る型の判定と形式証明器による検証は未実施。

v1.30では系14.88で指数2の第一拡大係数 a が非零であることを示した。商縮約の第一・第二成分の持ち上げと自己準同型の次元を点検し，既存の補助検算 `python3 scripts/verify_smooth_septic_non_as.py` を再実行した。LuaLaTeX・latexmk で322頁と SyncTeX を生成し，164頁の組版を確認した。残る候補の判定と形式証明器による検証は未実施。

v1.31では系14.89で右最小指数2・商縮約核二次元の作用素表示を得た。縮約像のグラフと指定点核上の第一拡大の二次多項式を `python3 scripts/verify_smooth_septic_non_as.py` で有理数上照合した。LuaLaTeX・latexmk で323頁と SyncTeX を生成し，164–165頁の組版を確認した。この作用素表示を満たす候補の両端条件の判定と形式証明器による検証は未実施。

v1.32では系14.90で指数2・商縮約核二次元の作用素 P が冪零であり，指定点階数4では Q の固有値が第一拡大の二次式の根に限ることを示した。二種の変形で指定点核と縮約グラフを保つ式を `python3 scripts/verify_smooth_septic_non_as.py` で照合した。LuaLaTeX・latexmk で324頁と SyncTeX を生成し，165–166頁の組版を確認した。残る作用素の判定と形式証明器による検証は未実施。

v1.33では系14.91で指数2・指定点階数4を二分し，第一拡大の二次式が相異なる二根を持つ場合は可換分岐を排除した。Jordan 鎖の底の基底変更と可換射影を `python3 scripts/verify_smooth_septic_non_as.py` で有理数上照合した。LuaLaTeX・latexmk で325頁と SyncTeX を生成し，166–167頁の組版を確認した。非可換の残余・重根の場合の判定と形式証明器による検証は未実施。

v1.34では系14.92で指数2・指定点階数4の二次式を重根に限り，Q の単一 Jordan block も排除した。長い block の交換子の該当成分が零となる18ケースを `python3 scripts/verify_smooth_septic_non_as.py` で記号計算した。LuaLaTeX・latexmk で325頁と SyncTeX を生成し，167–168頁の組版を確認した。複数 block の重根候補の判定と形式証明器による検証は未実施。

v1.35では系14.93で指数2・指定点階数4の重根候補を，商核不変の (4,1) と商核非不変の (3,2) に限定した。排除に用いる二つの Jordan 型の中心化環の係数を `python3 scripts/verify_smooth_septic_non_as.py` で有理数上検算した。LuaLaTeX・latexmk で326頁と SyncTeX を生成し，168–169頁の組版を確認した。残る二型の両端条件の判定と形式証明器による検証は未実施。

v1.36では系14.94で右最小指数2の指定点階数4を全排除した。Jordan 型 (3,2) の中心化環が誘導する二つの作用の行列式の一致を `python3 scripts/verify_smooth_septic_non_as.py` で有理数上検算した。LuaLaTeX・latexmk で327頁と SyncTeX を生成し，169頁の組版を確認した。残る指数・評価階数の分岐の判定と形式証明器による検証は未実施。

v1.37では系14.95で右最小指数2・指定点階数3・商縮約核二次元の場合を，階数一の作用素 P と可換な Q の行列形に還元した。指定点の核上の多項式作用の二成分を `python3 scripts/verify_smooth_septic_non_as.py` で記号計算した。LuaLaTeX・latexmk で328頁と SyncTeX を生成し，169–170頁の組版を確認した。残る候補の判定と形式証明器による検証は未実施。

v1.38では系14.96で指数2・指定点階数3の商縮約核が二次元となる候補を排除した。商の同型不変量となるスカラーの変形式を `python3 scripts/verify_smooth_septic_non_as.py` で記号計算した。LuaLaTeX・latexmk で329頁と SyncTeX を生成し，170–171頁の組版を確認した。商縮約核が一次元の残余の判定と形式証明器による検証は未実施。

v1.39では系14.97–14.98で指数2・指定点階数3の二標準形と第二拡大を決定し，両形を始点条件で排除した。`python3 scripts/verify_smooth_septic_non_as.py` で縮約階数20，始点 Petri 階数8を両形について有理数上で再現した。LuaLaTeX・latexmk で330頁と SyncTeX を生成し，171–172頁の組版を確認した。指数3の残余の判定と形式証明器による検証は未実施。

v1.40では系14.99で右最小指数3の残余を中心矢印の単射性で二分した。単射の場合の第一連結写像の二成分を `python3 scripts/verify_smooth_septic_non_as.py` で記号計算した。LuaLaTeX・latexmk で332頁と SyncTeX を生成し，173–174頁の組版を確認した。残る両分岐の判定と形式証明器による検証は未実施。

v1.41では系14.100で右最小指数3の単射中心矢印を排除し，非単射の場合に第一拡大係数 a=0 を得た。縮約余核の二成分の障害式を `python3 scripts/verify_smooth_septic_non_as.py` で記号計算した。LuaLaTeX・latexmk で333頁と SyncTeX を生成し，174–175頁の組版を確認した。非単射分岐の残余の判定と形式証明器による検証は未実施。

v1.42では定理14.101と系14.102で，第一恒等零なら第二の一般左右核像はともに二次元で，交代縮約階数は16以上とした。第一連結写像の階数と自己準同型の構成を点検し，補助検算 `python3 scripts/verify_smooth_septic_non_as.py` を再実行した。LuaLaTeX・latexmk で334頁と SyncTeX を生成し，175–176頁の組版を確認した。両核像二次元の残余の判定と形式証明器による検証は未実施。

v1.43では命題14.103と系14.104で左右核像二次元の五次余項と多項式的核のペアリングを得た。余項と縮約階数の一致を `python3 scripts/verify_smooth_septic_non_as.py` の四つの有理数例で検算した。LuaLaTeX・latexmk で335頁と SyncTeX を生成し，176–177頁の組版を確認した。残余の判定と形式証明器による検証は未実施。

v1.44では系14.105で指定点階数4かつ一次核の場合の不安定化構造を決定した。三次交代 net とその部分・商の縮約階数9・6・6を `python3 scripts/verify_smooth_septic_non_as.py` で有理数上照合した。LuaLaTeX・latexmk で336頁と SyncTeX を生成し，177–178頁の組版を確認した。旗に沿った両端条件の判定と形式証明器による検証は未実施。

v1.45では系14.106で指定点階数4・一次右核の場合の評価連結写像と商の自己準同型を絞った。階数一の指定矢印を持つ交代商で，縮約核への拡大行の評価を `python3 scripts/verify_smooth_septic_non_as.py` で記号計算した。LuaLaTeX・latexmk で337頁と SyncTeX を生成し，178–179頁の組版を確認した。残る商の両端条件と形式証明器による検証は未実施。

v1.46では系14.107で左右核が一次式で生成される場合に外側二因子の指定評価がともに階数2となる候補を排除した。中間因子上で第一連結写像の両向きが同じ二次式を与えることを `python3 scripts/verify_smooth_septic_non_as.py` で記号計算した。LuaLaTeX・latexmk で337頁と SyncTeX を生成し，179–180頁の組版を確認した。外側に階数一がある残余と形式証明器による検証は未実施。

v1.47では系14.108で左右核が一次式で生成される場合に外側指定評価の混合階数を排除した。階数一の外側商で第一連結写像の二成分を消去する計算を `python3 scripts/verify_smooth_septic_non_as.py` で有理数上検算した。LuaLaTeX・latexmk で339頁と SyncTeX を生成し，180–181頁の組版を確認した。両外側が階数一の残余と形式証明器による検証は未実施。

v1.48では系14.109で両一次核・指定点階数4における中央指定評価を階数一に限定し，第一拡大の形を特定した。評価余項の pivot 式と中央可逆時の分裂条件を `python3 scripts/verify_smooth_septic_non_as.py` で記号計算した。LuaLaTeX・latexmk で340頁と SyncTeX を生成し，181–182頁の組版を確認した。残る連結条件と形式証明器による検証は未実施。

v1.49では定理14.110で指定点階数4の両一次核を全排除した。中央指定矢印の半単純型と冪零型で，分裂変更の像と連結条件の核が一致することを `python3 scripts/verify_smooth_septic_non_as.py` で記号計算した。LuaLaTeX・latexmk で341頁と SyncTeX を生成し，182–183頁の組版を確認した。高次の核を含む残余と形式証明器による検証は未実施。

v1.21では命題14.75を追加し、両判別式零・一般階数五の等号条件と拡大の向きを決定した。`python3 scripts/verify_smooth_septic_non_as.py` で右最小指数2・3の block の縮約を有理数例で照合した。LuaLaTeX・latexmk で312頁と SyncTeX を生成し、153–154頁の組版を確認した。残る不安定型と一般階数六の判定および形式証明器による検証は未実施。

v1.20では命題14.72–系14.74を追加し、Schur第二netの一般階数四を排除した。一般階数五では、両判別式零の指定点の階数は三以下、第二半安定なら二以下である。既存の `python3 scripts/verify_smooth_septic_non_as.py` を再実行した。LuaLaTeX・latexmk で311頁と SyncTeX を生成し、152–153頁の組版を確認した。残る例外での両端条件と形式証明器による検証は未実施。

v1.19では命題14.70と系14.71を追加し、Schur な第二 net の一般階数四・五の核の矢印像を評価し、両判別式が恒等零の場合の一次因子の評価点で階数四以下を得た。既存の `python3 scripts/verify_smooth_septic_non_as.py` を再実行した。LuaLaTeX・latexmk で310頁と SyncTeX を生成し、151–152頁の組版を確認した。階数四以下の評価に残る候補の判定と形式証明器による検証は未実施。

v1.18では命題14.69を追加し、両判別式が恒等零の場合の第二 net の階数制限を証明した。`python3 scripts/verify_smooth_septic_non_as.py` で評価階数五・六の交代縮約の残余行列を有理数例で照合した。LuaLaTeX・latexmk で309頁と SyncTeX を生成し、150–151頁の組版を確認した。残る低階数の場合の判定と形式証明器による検証は未実施。

v1.17では定理14.68を追加し、第一恒等零・第二非零の分岐を全排除した。`python3 scripts/verify_smooth_septic_non_as.py` で3–5次数型の全144階数配分を列挙し、末端の次数別次元不等式を満たす組が零であることを確認した。LuaLaTeX・latexmk で308頁と SyncTeX を生成し、149–150頁の組版を確認した。両判別式が恒等零の場合の判定と形式証明器による検証は未実施。

v1.16では系14.67を追加し、第一恒等零・第二非零の場合に単一固有値と二次数型を排除した。`python3 scripts/verify_smooth_septic_non_as.py` で次数別縮約残余の直和と階数和を有理数例で照合した。LuaLaTeX・latexmk で307頁と SyncTeX を生成し、148–149頁の組版を確認した。残る3–5次数型の判定と形式証明器による検証は未実施。

v1.15では系14.66を追加し、第一恒等零・第二非零の場合の次数一の持上げ、半単純型の排除および非零次数空間の個数の上界を証明した。`python3 scripts/verify_smooth_septic_non_as.py` で Y+tB の変形が ker B 上で加える交換子の項を記号演算で照合した。LuaLaTeX・latexmk で306頁と SyncTeX を生成し、147–148頁の組版を確認した。残る非半単純型の全判定と形式証明器による検証は未実施。

v1.14では定理14.65を追加し、第一判別式が恒等零で第二判別式が非零ならその台は共点二直線以下であることを証明した。`python3 scripts/verify_smooth_septic_non_as.py` で非半単純な行列を含む例のメビウス変換に対し、多項式と交換子の変換式を厳密演算で照合した。LuaLaTeX・latexmk で305頁と SyncTeX を生成し、146–147頁の組版を確認した。非被約な共点直線型と第二恒等零の場合の全判定、および形式証明器による検証は未実施。

v1.13では命題14.63と系14.64を追加し、交代三次＋一次の縮約残余と、被約第二判別式の共点な二直線の必要性を証明した。`python3 scripts/verify_smooth_septic_non_as.py` で多項式拡大の Schur 補行列を厳密演算で照合した。LuaLaTeX・latexmk で304頁と SyncTeX を生成し、145–147頁の組版を確認した。非被約判別式・恒等零の場合の判定および形式証明器による検証は未実施。

v1.12では命題5.7と系14.62を追加し、第一判別式が恒等零の組成因子を同定し、第二の階数五以下の評価を必要条件として得た。`python3 scripts/verify_smooth_septic_non_as.py` で三次交代因子の縮約消去と定階数六の場合に用いる非対角成分の式を有理数例で照合した。LuaLaTeX・latexmk で303頁と SyncTeX を生成し、30–31頁、144–145頁および150頁の組版を確認した。階数五以下の例外域の判定と形式証明器による検証は未実施。

v1.11では命題14.93を追加し、固定部分からの射影拡大の被約孤立性と始点条件の分解を証明した。既存の `python3 scripts/verify_smooth_septic_non_as.py` を再実行した。LuaLaTeX・latexmk で302頁と SyncTeX を生成し、165–166頁の組版を確認した。新しい判定式の残存例外全体への適用と形式証明器による検証は未実施。

v1.10では定理14.92を追加し、滑らかな七次判別曲線の全 AS 候補像の余次元下界を九に上げた。`python3 scripts/verify_smooth_septic_non_as.py` で有限体上の射影直線三本について、二つの小行列式の最大公約式と無限遠の階数を検査した。次元177の型の接行列も検算した。LuaLaTeX・latexmk で301頁と SyncTeX を生成し、164–165頁の組版を確認した。残る候補の両端条件と形式証明器による検証は未実施。

v1.09では系14.90–14.91を追加した。`python3 scripts/verify_smooth_septic_non_as.py` で(2,3)・(3,4)の残る交わり型の接行列の階数22・24を有理数上で確認した。LuaLaTeX・latexmk で300頁と SyncTeX を生成し、163–165頁の組版を確認した。両端条件の全候補に対する判定と形式証明器による検証は未実施。

v1.08では命題14.89を追加し、核曲線の一点を通る旗の有限性と旗空間の次元上界を証明した。平面曲線の対合に関する引用箇所を確認し、既存の七次曲線の検算 `python3 scripts/verify_smooth_septic_non_as.py` を再実行した。LuaLaTeX・latexmk で299頁と SyncTeX を生成し、162–163頁の組版を確認した。正次元旗族の残る場合の両端条件および形式証明器による検証は未実施。

v1.07では定理14.88を追加し、滑らかな七次判別曲線のAS候補像の余次元八を正次元の小旗がある場合にも証明した。`python3 scripts/verify_smooth_septic_non_as.py` で二旗付きの二つの例外型の接行列の階数22を有理数上で確認した。LuaLaTeX・latexmk で298頁と SyncTeX を生成し、161–162頁の組版を確認した。残る候補の両端条件および形式証明器による検証は未実施。

v1.06では系14.87を追加した。小さい旗が有限な滑らかな七次判別曲線のAS候補像は余次元八以上。`python3 scripts/verify_smooth_septic_non_as.py` で分裂型・torsion 型の全列挙と最大次元三型の固定第二netの接行列の階数120を厳密演算で確認した。LuaLaTeX・latexmk で296頁と SyncTeX を生成し、160–161頁の組版を確認した。例外集合の全排除と形式証明器による検証は未実施。

v1.05では定理19.121を追加し、三直線・七重直線の Jordanian 境界を全排除した。`python3 scripts/verify_confluent_rank.py` で四次元安定商の冪単方程式が生成するイデアルの Gröbner 基底が [1] であることを確認した。LuaLaTeX・latexmk で296頁と SyncTeX を生成し、275頁の組版を確認した。少数直線型・判別式零および形式証明器による検証は残る。

v1.04では定理19.120を追加した。可逆矢印の逆行列の変形が縮約行列を保ち、安定商の行列式比を動かすことを証明した。`python3 scripts/verify_confluent_rank.py` で逆行列の公式、行列式の変化率と縮約行列の不変性を厳密演算で照合した。LuaLaTeX・latexmk で296頁と SyncTeX を生成し、274–275頁の組版を確認した。4+1+1+1 の判定および形式証明器による検証は未実施。

v1.03では補題19.116、定理19.117、命題19.118、系19.119を追加した。`python3 scripts/verify_confluent_rank.py` で左評価に用いるブロック恒等式と非分裂一次部分の socle が誘導する余核写像を完全演算で照合した。LuaLaTeX・latexmk で295頁と SyncTeX を生成し、271–274頁の組版を確認した。残る 4+1+1+1 と 5+1+1 の分類および形式証明器による検証は未実施。

v1.02では命題19.113と系19.114–19.115を追加した。階数保存拡大の次元、6+1の商と中間項の pencil、小次元の一次因子部分の縮約階数を点検した。`python3 scripts/verify_confluent_rank.py` で拡大行12例と三次元の一次因子部分64例を有理数上で照合した。LuaLaTeX・latexmk で292頁と SyncTeX を生成し、269–271頁の組版を確認した。残る候補の両端条件と形式証明器による検証は未実施。

v1.01では命題19.111と系19.112を追加した。三次元因子の階数保存変形、第一netの標準形の向きでの安定商の強制、縮約階数下界を点検した。`python3 scripts/verify_confluent_rank.py` で三次元因子の核・像を保つ変位と右指数二での行変位を記号計算で確認した。LuaLaTeX・latexmk で290頁と SyncTeX を生成し、267–269頁の組版を確認した。残る三分割の拡大の両端条件と形式証明器による検証は未実施。

v1.00では定理19.109と系19.110を追加した。根零の最後の安定型を評価余核と冪単方程式で排除し、厳密半安定の組成分割を絞った。`python3 scripts/verify_confluent_rank.py` で根零の縮約方程式の跡と三次元因子の縮約階数10を記号計算で確認し、既存検算も再実行した。LuaLaTeX・latexmk で288頁と SyncTeX を生成し、265–267頁の組版を確認した。残る厳密半安定型の両端条件と形式証明器による検証は未実施。

v0.99では命題19.106と系19.107–19.108を追加した。安定・一般階数五の特異部分と評価余核での交換子方程式を点検した。`python3 scripts/verify_confluent_rank.py` で最小指数blockの準同型と評価写像を記号計算で確認し、既存検算も再実行した。LuaLaTeX・latexmk で286頁と SyncTeX を生成し、263–265頁の組版を確認した。根零の残余、厳密半安定および形式証明器による検証は未実施。

v0.98では定理19.105を追加した。根−1の対角成分、正則部の跡および冪単方程式から安定・一般階数六の最後の形を排除した。`python3 scripts/verify_confluent_rank.py` で三つの対角・跡の恒等式を記号計算で確認し、既存検算も再実行した。LuaLaTeX・latexmk で284頁と SyncTeX を生成し、262–263頁の組版を確認した。安定・一般階数五、厳密半安定および形式証明器による検証は未実施。

v0.97では系19.104を追加した。根がすべて零の場合と根+1を含む場合のトレースおよび冪単方程式を点検した。`python3 scripts/verify_confluent_rank.py` で三つの跡の恒等式を記号計算で確認し、既存検算も再実行した。LuaLaTeX・latexmk で283頁と SyncTeX を生成し、261–262頁の組版を確認した。残る根−1の候補の両端条件と形式証明器による検証は未実施。

v0.96では命題19.102と系19.103を追加した。評価余核での交換子方程式、左特異成分の消滅と正則部の三形への制限を点検した。`python3 scripts/verify_confluent_rank.py` で商の交換子方程式を有理数上の16例で照合し、既存検算も再実行した。LuaLaTeX・latexmk で282頁と SyncTeX を生成し、259–261頁の組版を確認した。残る三形の両端条件と形式証明器による検証は未実施。

v0.95では命題19.100と系19.101を追加した。非対角補正の下界・等号条件と，評価像による商上のトレース矛盾を点検した。`python3 scripts/verify_confluent_rank.py` で縮約と非対角補正を有理数上の28例で照合した。LuaLaTeX・latexmk で280頁と SyncTeX を生成し、257–259頁の組版を確認した。残る(1,1)の両端条件と形式証明器による検証は未実施。

v0.94では命題19.98と系19.99を追加した。階数六の評価退化の等式と等号条件、指数(2,2)の冪単方程式による排除を点検した。`python3 scripts/verify_confluent_rank.py` で階数等式を有理数上の28例で照合し、五つのblock恒等式を記号計算で確認した。LuaLaTeX・latexmk で278頁と SyncTeX を生成し、255–257頁の組版を確認した。残る指数の両端条件と形式証明器による検証は未実施。

v0.93では命題19.96と系19.97を追加した。第一netの標準化、縮約消去とスカラー方向の末端条件を点検した。`python3 scripts/verify_confluent_rank.py` で標準形の冪単持上げを記号計算で検査し、縮約階数を有理数上の28例で直接計算と照合した。LuaLaTeX・latexmk で277頁と SyncTeX を生成し、254–255頁の組版を確認した。残る第二netの両端条件と形式証明器による検証は未実施。

v0.92では定理19.95を追加した。行変形の有限性、六次元因子の剰余評価と冪単方程式を点検し、`python3 scripts/verify_confluent_rank.py` で対称性条件を有理数上の570例（階数一は26例）で照合した。LuaLaTeX・latexmk で275頁と SyncTeX を生成し、252–254頁の組版を確認した。Jordan型(3,1)と形式証明器による検証は未実施。

v0.91では命題19.93と系19.94を追加した。組成因子の階数下界、等号の排除および一次因子商の拡大次元比較を点検した。`python3 scripts/verify_confluent_rank.py` で三次元因子・商の縮約階数と連結写像を有理数上の6例で照合し、既存の検算も再実行した。LuaLaTeX・latexmk で273頁と SyncTeX を生成し、250–252頁の組版を確認した。残る拡大の両端条件と形式証明器による検証は未実施。

v0.90では命題19.90・系19.91・定理19.92を追加した。一般階数六と五の可除性および冪単方程式を点検し、`python3 scripts/verify_confluent_rank.py` で評価行列240例（階数一以下は12例）を有理数上で照合した。LuaLaTeX・latexmk で271頁と SyncTeX を生成し、247–250頁の組版を確認した。厳密半安定候補と形式証明器による検証は未実施。

v0.89では系19.89を追加した。階数不等式・等号条件と始点接空間の議論を点検し、`python3 scripts/verify_confluent_rank.py` で既存311例と正則blockの始点条件210組を有理数上で照合した。LuaLaTeX・latexmk で268頁と SyncTeX を生成し、246–247頁の組版を確認した。残る候補の両端条件と形式証明器による検証は未実施。

v0.88では系19.87–19.88を追加した。伝達関数零の排除と第一 net の標準化を点検し、`python3 scripts/verify_confluent_rank.py` で有理数上の既存216例と標準形の正則・特異blockの95例を照合した。LuaLaTeX・latexmk で267頁と SyncTeX を生成し、244–246頁の組版を確認した。補正が正の候補の両端条件と形式証明器による検証は未実施。

v0.87では命題19.86を追加した。局所 Smith 指数の補正式と通常の行列階数を、`python3 scripts/verify_confluent_rank.py` で有理数上の216例について照合した。LuaLaTeX・latexmk で266頁と SyncTeX を生成し、243–244頁の組版を確認した。残る候補の両端条件と形式証明器による検証は未実施。

v0.86では命題19.85を追加した。第一 net の二形への縮約を点検し、Jordan 型 (3,1) の場合の行列恒等式を SymPy で照合した。LuaLaTeX・latexmk で265頁と SyncTeX を生成し、242–243頁の組版を確認した。両端の条件による二形の判定と形式証明器による検証は未実施。

v0.85では定理19.84を追加した。評価行の比例が二次blockに課す対称性を記号計算で照合し、零作用方向での両端の冪単方程式との矛盾を点検した。LuaLaTeX・latexmkで263頁とSyncTeXを生成し、241–242頁の組版を確認した。残る判別型と形式証明器の検証は未実施。

v0.84では命題19.83を追加した。補正像と評価行列の零行の関係、二零行の場合の正則方程式、半単純二重根の冪単持上げの矛盾を点検した。LuaLaTeX・latexmkで262頁とSyncTeXを生成し、240–242頁の組版を確認した。単根およびJordan型二重根と形式証明器の検証は未実施。

v0.83では命題19.82を追加した。無限小基底変更の正則block方程式、評価行列の階数上界と零行の補間を点検した。LuaLaTeX・latexmkで261頁とSyncTeXを生成し、239–240頁の組版を確認した。残る非対称支持の拡大と形式証明器の検証は未実施。

v0.82では命題19.81を追加した。評価と係数の階数の一致、二変数行列の因数分解、右指数二での縮約左核の計算を点検した。係数階数一・二の具体例も厳密計算で照合した。LuaLaTeX・latexmkで261頁とSyncTeXを生成し、239–240頁の組版を確認した。残る階数五と形式証明器の検証は未実施。

v0.81では定理19.80を追加した。可逆矢印の行変形と固定pencilの無限小基底変更の比較、六次元因子での重根条件を点検した。LuaLaTeX・latexmkで260頁とSyncTeXを生成し、237–239頁の組版を確認した。残る6+1と形式証明器の検証は未実施。

v0.80では定理19.79を追加した。可逆矢印の行変形で縮約像が保たれること、pencil自己同型の行列式条件、高次元因子の階数下界を点検した。LuaLaTeX・latexmkで259頁とSyncTeXを生成し、236–238頁の組版を確認した。残る二分割の拡大と形式証明器の検証は未実施。

v0.79では命題19.78を追加した。三次元因子の余核を三つの支持例で有理演算により照合し、socleと商の自己準同型次元による還元を点検した。LuaLaTeX・latexmkで258頁とSyncTeXを生成し、235–237頁の組版を確認した。支持四での拡大と形式証明器の検証は未実施。

v0.78では命題19.76と系19.77を追加した。connecting mapの階数条件による局所次元、両端を固定した拡大軌道の次元、各分割での整数下界を点検した。LuaLaTeX・latexmkで256頁とSyncTeXを生成し、234–235頁の組版を確認した。残余拡大の両端判定と形式証明器の検証は未実施。

v0.77では命題19.75を追加した。三次元因子の交代blockと評価行列の階数、高次元因子の縮約下界、組成分割への適用を点検した。LuaLaTeX・latexmkで255頁とSyncTeXを生成し、233–234頁の組版を確認した。残る組成分割の拡大条件と形式証明器の検証は未実施。

v0.76では定理19.74を追加した。階数六で左特異blockの二矢印の像の和を点検し、階数五では評価行列の次数と階数上界、および左特異block間の冪単持上げを点検した。LuaLaTeX・latexmkで254頁とSyncTeXを生成し、232–234頁の組版を確認した。厳密半安定な第二netと形式証明器の検証は未実施。

v0.75では命題19.73を追加した。階数下界の等号から補正像を戻す計算、特異寄与の上界、評価像と冪単作用による左特異成分の階数条件を点検した。LuaLaTeX・latexmkで253頁とSyncTeXを生成し、231–232頁の組版を確認した。残る非対称支持と形式証明器の検証は未実施。

v0.74では系19.72を追加した。共通支持上の正則blockでの跡、二つの固有直線の和とその商における矛盾を点検した。LuaLaTeX・latexmkで252頁とSyncTeXを生成し、230–231頁の組版を確認した。一方以上が共通支持外の場合と形式証明器の検証は未実施。

v0.73では系19.71を追加した。零作用方向の階数二の表示と一般固有空間上の跡の矛盾を点検した。LuaLaTeX・latexmkで251頁とSyncTeXを生成し、229–230頁の組版を確認した。残る正則型と形式証明器の検証は未実施。

v0.72では系19.70を追加した。二つの冪単持上げのblock方程式、半単純二重根の矛盾、評価点での像包含の適用を点検した。LuaLaTeX・latexmkで250頁とSyncTeXを生成し、228–229頁の組版を確認した。残るJordan型と形式証明器の検証は未実施。

v0.71では系19.69を追加した。正則根での左右の核と二種類の冪単block方程式を点検した。LuaLaTeX・latexmkで249頁とSyncTeXを生成し、227–228頁の組版を確認した。二重根の残余判定と形式証明器の検証は未実施。

v0.70では系19.68を追加した。Kronecker旗の保存、可逆矢印と冪単持上げのblock方程式、正則部分の非零性を点検した。LuaLaTeX・latexmkで249頁とSyncTeXを生成し、227–228頁の組版を確認した。重根の残余判定と形式証明器の検証は未実施。

v0.69では系19.67を追加した。Kronecker分解での評価像の交叉と冪単作用による右特異始点像の単射、および双対の議論を点検した。LuaLaTeX・latexmkで248頁とSyncTeXを生成し、226–227頁の組版を確認した。残余の両端判定と形式証明器の検証は未実施。

v0.68では系19.65–19.66を追加した。第一係数の線型補正の核、正則部分の次元下界、等号時の核・像の包含とスカラー一意性を点検した。LuaLaTeX・latexmkで247頁とSyncTeXを生成し、225–226頁の組版を確認した。残余の両端判定と形式証明器の検証は未実施。

v0.67では命題19.64を追加した。正則Jordan blockの補正階数を有理行列108例で独立に照合し、末端Petriによる単根条件を点検した。LuaLaTeX・latexmkで246頁とSyncTeXを生成し、224–225頁の組版を確認した。全正則データの両端判定と形式証明器の検証は未実施。

v0.66では命題19.63を追加した。補助空間を用いた階数式と特異・正則各blockでの消去を点検した。別途、有理行列30例で可逆矢印の三つのスカラー倍に対する階数の一致を照合した。LuaLaTeX・latexmkで245頁とSyncTeXを生成し、223–224頁の組版を確認した。未排除の正則型と形式証明器の検証は未実施。

v0.65では系19.62を追加した。各正則根の右核の商と冪単共通核の次元上界の適用を点検した。LuaLaTeX・latexmkで244頁とSyncTeXを生成し、222–223頁の組版を確認した。残る場合の両端条件と形式証明器の検証は未実施。

v0.64では命題19.61を追加した。冪単持上げの恒等式と共通核の次元評価を点検した。LuaLaTeX・latexmkで244頁とSyncTeXを生成し、222頁の命題と223頁への接続を確認した。残る最小指数と正則部分の両端条件、形式証明器の検証は未実施。

v0.63では命題19.60を追加した。ブロック消去による階数式、固定第二関係の有限性、始点接空間による単根条件を点検した。LuaLaTeX・latexmkで243頁とSyncTeXを生成し、221–222頁の組版を確認した。第二netの残余判定と形式証明器の検証は未実施。

v0.62では命題19.59を追加した。両頂点の冪単持上げの恒等式と固定第一関係の有限性の適用を点検した。LuaLaTeX・latexmkで242頁とSyncTeXを生成し、220–221頁の組版を確認した。残る支持での両端条件と形式証明器の検証は未実施。

v0.61では定理19.58を追加した。verify_regular_jordanian.py の check_three_lines_two_lines_weights を対象実行し、九つの Hilbert 函数で階数20と両立する全5493配分が重み別 Petri 次元条件に反することを整数演算で検算した。LuaLaTeX・latexmkで241頁とSyncTeXを生成し、219–220頁の組版を確認した。形式証明器は未実施。

v0.60では命題19.57を追加した。逆形式の係数比を有理数で照合し、Schur性による巡回性と核から余核への写像を含む階数式を点検した。LuaLaTeX・latexmkで240頁とSyncTeXを生成し、218–219頁の組版を確認した。末端条件の判定と形式証明器の検証は未実施。

v0.59では定理19.56を追加した。verify_regular_jordanian.pyのcheck_four_lines_two_lines_two_generator_weightsを対象実行し、縮約階数20と両立する全43配分で重み1のPetri単射性が破れることを整数演算で検算した。LuaLaTeX・latexmkで239頁とSyncTeXを生成し、最終ログと217–218頁の組版を確認した。形式証明器は未実施。

v0.58では系19.55を追加した。verify_regular_jordanian.pyのcheck_four_lines_two_lines_one_generatorを対象実行し、全600候補を有理数と有理函数体上で検算した。144候補の縮約階数21、他456候補の末端Petri階数の上限38を確認した。LuaLaTeX・latexmkで238頁とSyncTeXを生成し、最終ログと216–217頁の組版を確認した。形式証明器は未実施。

v0.57では命題19.54を追加した。階数六の可逆部分と核・余核の正規化、Schur性による片側化と巡回性、末端軌道開性からの正則加群の同定、Smith付値による一生成元の場合の制限を論理点検した。LuaLaTeX・latexmkで238頁とSyncTeXを生成し、最終ログと215–216頁の組版を確認した。形式証明器は未実施。

v0.56では命題19.52・系19.53を追加した。双対因子の付値条件から得る根の比、三項等差列がないこと、長さ二の道の係数の非零性を有理数上で点検した。第二netの階数と重みの制限を論理点検した。LuaLaTeX・latexmkで237頁とSyncTeXを生成し、最終ログと214–215頁の組版を確認した。形式証明器は未実施。

v0.55では命題19.51を追加した。verify_regular_jordanian.pyのcheck_rank_three_line_last_partitionを対象実行し、Gaと連結写像の線型方程式、最終八形・族の縮約階数20と末端Petri階数の上界42を厳密に検算した。LuaLaTeX・latexmkで235頁とSyncTeXを生成し、最終ログと212–214頁の組版を確認した。形式証明器は未実施。

v0.54では命題19.50を追加した。四次因子の二種類の指数配置、五次因子の正則部分の重根条件と、二重一次因子の連結写像の階数上界を論理点検した。LuaLaTeX・latexmkで234頁とSyncTeXを生成し、最終ログと211–212頁の組版を確認した。形式証明器は未実施。

v0.53では命題19.49を追加した。verify_regular_jordanian.pyのcheck_rank_three_line_repeated_three_factorを対象実行し、三次因子の自己拡大の四つの重み差で連結写像を厳密に検算した。階数17の代表に対する一次因子との両連結階数1を確認し、6+1の階数上界は論理点検した。LuaLaTeX・latexmkで233頁とSyncTeXを生成し、最終ログと210–211頁の組版を確認した。形式証明器は未実施。

v0.52では命題19.48を追加した。verify_regular_jordanian.pyのcheck_rank_three_line_stable_factorsを対象実行し、一次因子の縮約階数3・4、三次因子の階数8と一般階数11を確認し、消去した小行列式で特殊値を検査した。LuaLaTeX・latexmkで231頁とSyncTeXを生成し、最終ログと209–210頁の組版を確認した。形式証明器は未実施。

v0.51では系19.47を追加した。verify_regular_jordanian.pyのcheck_rank_three_line_four_four_residual_petriを対象実行し、階数十となる七つの商の族でPetri階数が高々五であることを有理函数体上で確認した。LuaLaTeX・latexmkで230頁とSyncTeXを生成し、最終ログと208–209頁の組版を確認した。形式証明器は未実施。

v0.50では命題19.46を追加した。verify_regular_jordanian.pyのcheck_rank_three_line_four_four_pencilsを対象実行し、対角pencilの四点に対応する縮約階数、商のPetri階数8・6、右最小指数二の縮約階数11を有理数上で確認した。LuaLaTeX・latexmkで229頁とSyncTeXを生成し、最終ログと206–208頁の組版を確認した。形式証明器は未実施。

v0.49では系19.45を追加した。中央一次因子の候補、縮約階数、V*からxへの非零射を点検し、押し出しと遺伝性による全射が一次元空間を経由する矛盾を確認した。LuaLaTeX・latexmkで228頁とSyncTeXを生成し、最終ログと206頁の組版を確認した。形式証明器は未実施。

v0.48では命題19.43・系19.44を追加した。verify_regular_jordanian.pyのcheck_rank_three_line_small_quotientsを対象実行し、縮約階数・Petri階数・端因子間の非零射を有理数上で検算した。LuaLaTeX・latexmkで227頁とSyncTeXを生成し、最終ログと204–206頁の組版を確認した。形式証明器は未実施。

v0.47では系19.41・19.42を追加した。verify_regular_jordanian.pyで有限非指定根と無限遠の各31配置、および指定根の372配置を有理数上で検査した。無限遠の最後の代表の縮約階数22と、指定根の残余階数一から得る隣接条件を点検した。LuaLaTeX・latexmkで226頁とSyncTeXを生成し、最終ログと203–204頁の組版を確認した。形式証明器は未実施。

v0.46では系19.40を追加した。verify_regular_jordanian.pyで正則部分のない二標準形の全34重み配置を有理数上で検査し、22の線形矛盾、8のGa方程式の矛盾、残る4のdet(X+Z)=0を含む矛盾を確認した。旧33配置も再検算した。LuaLaTeX・latexmkで225頁とSyncTeXを生成し、最終ログと203頁の組版を確認した。形式証明器は未実施。

v0.45では系19.39を追加した。verify_regular_jordanian.pyで全33重み配置を有理数上で検査し、28配置の線形矛盾と、残る5配置のGröbner基底{1}を確認した。LuaLaTeX・latexmkで224頁とSyncTeXを生成し、最終ログと202–203頁の組版を確認した。形式証明器は未実施。

v0.44では命題19.38を追加した。縮約のブロック階数、pencilのKronecker分解とGa・トーラスの重みを点検し、最小指数一の行列例で四点の階数とHom消滅を記号検算した。LuaLaTeX・latexmkで223頁とSyncTeXを生成し、最終ログと201–202頁の組版を確認した。形式証明器は未実施。

v0.43では命題19.36・系19.37を追加した。重み分解から得る自己準同型と両判別式への適用を論理点検した。LuaLaTeX・latexmkで222頁とSyncTeXを生成し、最終ログと200–201頁の組版を確認した。形式証明器は未実施。

v0.42では命題19.24・系19.25を追加した。冪単群の持上げの交換子、重みごとの漸化式と平方比を記号検算し、verify_regular_jordanian.pyも再実行した。LuaLaTeX・latexmkで222頁とSyncTeXを生成し、最終ログと191–192頁の組版を確認した。形式証明器は未実施。

v0.41では命題19.23を追加した。印付き二次因子の逆行列について相対付値が正・零・負の各場合を点検し、極限での最高重複度を証明した。単元係数の消去が起きる場合と起きない場合を対角行列の例で記号検算した。LuaLaTeX・latexmkで220頁とSyncTeXを生成し、最終ログと190–191頁の組版を確認した。形式証明器は未実施。

v0.40では命題19.31・系19.32を追加した。verify_regular_jordanian.pyで最大商のPetri微分と最小部分へのHomの10組を有理函数体上で厳密に検算した。縮約階数七の開集合でPetri階数は一般値以下、特殊値でHom次元は一般値以上となる。LuaLaTeX・latexmkで219頁とSyncTeXを生成し、最終ログと197–198頁の組版を確認した。形式証明器は未実施。

v0.39では命題19.30を追加した。verify_regular_jordanian.pyで対角縮約と連結写像、定数小行列式による特殊化、唯一の残存拡大の末端微分の一般階数26を厳密に検算した。LuaLaTeX・latexmkで218頁とSyncTeXを生成し、最終ログと196–197頁の組版を確認した。形式証明器は未実施。

v0.38では命題19.28・系19.29を追加した。verify_regular_jordanian.pyで縮約階数、Homの25組、一般拡大の連結写像の階数を有理函数体上で厳密に検算した。LuaLaTeX・latexmkで217頁とSyncTeXを生成し、最終ログと194–196頁の組版を確認した。形式証明器は未実施。

v0.37では命題19.27を追加した。安定(2,3)行列の共通直線因子の場合、Hilbert–Burchによる固定長さ三スキームの場合、およびパラメータ上の縮約階数を点検した。verify_regular_jordanian.pyで函数体上の上界と例外座標の小行列式を厳密に検算し、最小destabilizerの(3,2)型が必要階数7に達しないことを確認した。LuaLaTeX・latexmkで216頁とSyncTeXを生成し、最終ログに参照・引用・組版警告がないことと193–194頁を確認した。形式証明器は未実施。

v0.36では命題19.25・注意19.26を追加した。Kronecker拡大類の冪零作用と重み、分裂商の一意性、非分裂商の代表の規格化と同型不変性を点検した。verify_regular_jordanian.pyで二標準形の冪零持上げ方程式とJordan型をλを変数として検算した。LuaLaTeX・latexmkで215頁とSyncTeXを生成し、最終ログに参照・引用・組版警告がないことと192–193頁を確認した。形式証明器は未実施。

v0.35では定理19.24を追加した。接線平方が支配する付値の場合のトーラス正規化、反対側の可逆な単一矢印への極限、半安定商の分離性と第一netのブロック極限を点検した。`verify_regular_jordanian.py --repo-root .` で二つの印付きconicについて最上位矢印の階数三と行列式の最初の非零係数を有理数上で検算した。LuaLaTeX・latexmkで213頁とSyncTeXを生成し、最終ログに参照・引用・組版警告がないことと191–192頁を確認した。形式証明器は未実施。

v0.34では定理19.23を追加した。印付きconicと接線平方の付値環上の正規化、相対指標の二次の成分群、既知Gaによる持上げ、半安定商の分離性からMU第一関係を回収する議論を点検した。LuaLaTeX・latexmkで212頁とSyncTeXを生成し、最終ログに参照・引用・組版警告がないことと190–191頁を確認した。形式証明器は未実施。

v0.33では命題19.20・定理19.21・系19.22を追加した。射影グラフでの冪零作用の極限、判別式の因子グラフ、逆行列による反対側の付値制限を点検した。既存の `verify_regular_jordanian.py --repo-root .` を再実行し、両側の判別二次形式の逆行列恒等式と既知Jordanianの階数・判別式を有理数上で確認した。LuaLaTeX・latexmkで211頁とSyncTeXを生成し、最終ログに参照・引用・組版警告がないことと187–190頁を確認した。形式証明器は未実施。

v0.32では補題14.85・定理14.86を追加した。正次元旗の接空間の零例、有限旗を除く退化核incidenceの次元、torsionのsocleに対する安定性と各型の次元を点検した。次数とtorsion長の有限列挙を整数演算で照合し、全データ次元の最大値178を確認した。LuaLaTeX・latexmkで209頁とSyncTeXを生成し、最終ログに参照・引用・組版警告がないことと159–160頁を確認した。形式証明器は未実施。

v0.31では定理14.83・系14.84を追加した。階数二核のpencilの二つの分裂型、支持の包含が強制する(1,1)部分表現、退化点を共有する二つのtorsion層のHomと軌道次元を点検した。許される次数・torsion長について最大次元178・179・180を整数演算で照合した。LuaLaTeX・latexmkで207頁とSyncTeXを生成し、最終ログに参照・引用・組版警告がないことと157–158頁を確認した。形式証明器は未実施。

v0.30では命題14.81・定理14.82を追加した。同じ次元型の二旗と混合旗の次元、支持の階数制約、一点torsionを持つpencilの余核層に基づく次元評価を点検した。許される交わりと分裂型について整数演算でも最大値を照合した。LuaLaTeX・latexmkで205頁とSyncTeXを生成し、最終ログに参照・引用・組版警告がないことと156–157頁を確認した。形式証明器は未実施。

v0.29では命題14.80を追加した。超平面縮約の極大小行列式の高さ、例外旗のfiber次元、階数五の場合の二重埋め込みの次元、Hilbert–Burch解消と局所的なblow-up方程式を点検した。Hilbert多項式の値も整数演算で照合した。LuaLaTeX・latexmkで204頁とSyncTeXを生成し、最終ログに参照・引用・組版警告がないことと155–156頁を確認した。形式証明器は未実施。

v0.28では命題14.78・定理14.79を追加した。全点単射のpencilの分裂型、九つの組の次元表、基底変更の安定化群、超平面縮約束のChern類を点検した。次元表の九値を整数演算でも照合した。LuaLaTeX・latexmkで203頁とSyncTeXを生成し、最終ログに参照・引用・組版警告がないことと154–155頁を確認した。形式証明器は未実施。

v0.27では命題14.76・系14.77を追加した。Kronecker拡大複体の商、傾きによる像の排除、定階数行列空間の余次元、階数低下点における拡大代表の条件を点検した。LuaLaTeX・latexmkで202頁とSyncTeXを生成し、最終ログに参照・引用・組版警告がないことと153頁を確認した。新結果は線型代数による証明で、形式証明器は未実施。

v0.26では命題14.74–14.75を追加した。階数三の核テンソルの存在と支持fiberの一意性、第一部分netの復元、拡大の接空間を点検した。`verify_smooth_septic_non_as.py` で新しい(3,5)旗の証明書をF₁₀₁上で実行し、階数5・20・9を確認した。標数零への移行は小行列式の非零性による。LuaLaTeX・latexmkで201頁とSyncTeXを生成し、最終ログと151–153頁を確認した。形式証明器は未実施。

v0.25では命題14.71・注意14.72–14.73を追加した。(2,3)部分netのincidenceの次元、異なる二組の部分空間の六ケースの次元上界、一般の旗の被約一意性と長さ三スキームからの逆構成を点検した。LuaLaTeX・latexmkで199頁とSyncTeXを生成し、最終ログに参照・引用・組版警告がないことと150–151頁の画像を確認した。形式証明器は未実施。

v0.24では命題14.70を追加した。安定性によるpencilの単射性、定階数三を排除するChern character、両側支持の階数不等式、極大小行列式による長さ三スキームとの同定を論理点検した。LuaLaTeX・latexmkで198頁とSyncTeXを生成し、最終ログに参照・引用・組版警告がないことと149–150頁の画像を確認した。形式証明器は未実施。

v0.23では定理14.69を追加した。二つの行列式conicの共通点を使う基底選択、巡回多項式とdet Pの互いに素性、connecting mapの消滅が拡大の分裂を強制する多項式次数の議論を点検した。§11.9の固定例で基底変更後の四つの行列式を有理数上で検算した。新定理の全点の結論は非空開条件と多項式の証明による。LuaLaTeX・latexmkで197頁とSyncTeXを生成し、最終ログに参照・引用・組版警告がないことと148–149頁を確認した。形式証明器は未実施。

v0.22では命題14.66・注意14.67–14.68を追加した。二種類のモニック除法による行列消去、双対数環上の巡回基底、Laurent係数の線型表示を点検した。有理数行列で階数公式と線型表示を検算し、滑らかなβの固定例で因子階数8・12と両方向connecting rank4を確認した（拡大ノート§11.9に行列と非零小行列式）。LuaLaTeX・latexmkで196頁とSyncTeXを生成し、最終ログと147–148頁を確認した。形式証明器は未実施。

v0.21では命題14.64・系14.65を追加した。部分・商に由来する末端写像の零成分、整数不等式による(8,12)への限定、巡回形の対称双線型形式を点検した。LuaLaTeX・latexmkで194頁とSyncTeXを生成し、最終ログに参照・引用・組版警告がないことと145–146頁の画像を確認した。新結果は線型代数による証明であり、形式証明器は未実施。

v0.20では定理 `sep:three-one-terminal-excluded` を追加した。余核写像の核直線とconnecting mapの像の一致、商の二つの階数に対する十六本以下の接条件、固定中間項内の部分表現の一階変形を点検した。LuaLaTeX・latexmkで193頁とSyncTeXを生成し、最終ログに参照・引用・組版警告がないことと144–145頁の画像を確認した。新定理は拡大の接空間による証明で、数値標本・形式証明器は用いていない。

v0.19では命題14.61と系14.62を追加し、階数一矢印から生じる特異pencil、交代標準形のSchur補行列、商netの安定性と小行列式イデアルの一致を論理点検した。LuaLaTeX・latexmkで192頁とSyncTeXを生成し、最終ログに参照・引用・組版警告がないことと143–144頁の画像を確認した。新結果は行列計算と安定性による証明で、数値標本・形式証明器は用いていない。

v0.18では命題 `sep:three-one-initial` の拡大の階数公式、双対数環上の部分表現の剛性、rank2近傍での退化スキームとの同型を論理点検した。既存の `verify_smooth_septic_non_as.py` を再実行し、滑らかさと既存の階数・巡回拡大の検算を確認した。新命題の証明は拡大族の接空間による。LuaLaTeX・latexmkで191頁とSyncTeXを生成し、最終ログに参照・引用・組版警告がないことと、命題・証明の142–143頁の画像を確認した。形式証明器とVS Code UIは未実施。

v0.17の論理点検は、滑らかな定階数6 βに対する二次元因子rankκ≥12、三次元因子rankκ≥15、全厳密半安定分割の排除、中央fiber完全性による幾何的第一関係の認識と有限な開gateである。二次元因子ではP1評価束の分裂から実際の特異点を構成する証明を独立点検した。三次元因子では全点の(4,0)/(0,4)/(2,2)分類、三つの定階数二pencil、対称化、相対conicの正則性、affine空間への射の定数性、P1束の自明化、Chern characterの矛盾を複数AIで独立点検した。行列式の非零性や一般性を追加していない。

`verify_three_factor_pencils.py` を構成担当と別担当が有理数上で実行し、三型のconormal線型解、mixed型のdet=a³、二つのcommon-kernel pencilからのHankel対称形、三次交代空間の忠実な誘導作用、conicの二次minorを確認した。この小さい証明書は係数恒等式だけを検査し、幾何的な排除は本文の証明による。既存の `verify_geometric_thread_bbw.py` のChern character・Euler数も今回再実行して確認した。

点別認識では、二つのtautological束の安定性、端束のdet=−H、H0/H1消滅からSerre双対によるacyclic性、転置による両端のMukai認識、RHomによる元Nの回収、h+hT4から2/2への帰着を独立点検した。BKM arXiv v3のDefinition5.1、Theorem5.3、Corollary5.9を親担当と独立担当が一次本文で確認した。この点別認識に、以下のK3剛性による全点化を組み合わせた。

K3による全域認識は、反標準切断とSerre双対、hyperExtのE2^{1,0}の永久性、Picard数1のK3上の剛層の局所自由性、端束のrank4排除（大域切断8対7）、端束の安定性とMukai vector、全候補(a,b)の排除、有限不良点を通る任意のsmooth K3でのtorsion消滅を親担当と三つの独立AI担当が点検した。Γの右射影とU*,Q,Oの向き、16→32→64の自己Ext複体、始点Ext²との次数のずれも確認した。BKM Propositions3.9–3.10、Lemmas3.7,3.11,5.2、Ishii–Uehara §3(3.1)を一次本文で確認した。数値標本を一般化した証明ではなく、幾何的な証明である。

相対Mukai族からの切断、非分岐対角による降下、全点を覆う開埋込みからQ_in×T≅Tとなる族の認識も独立点検した。Stacks Tags05W1,024Tを一次資料で確認。全smooth定階数6の第二netでのAS一意性と、始点Ext²=0の有限必要十分性を得るが、全射影rank locusの非AS成分を同定してはいない。

非MU古典点の認識では、全smooth V22へのtilting・global formality比較、非reductiveな自己同型群の場合の通常の横断切片、被約Poisson schemeの零切断、例外Mukai束のétale局所延長、HKRの自然性と77次元の実際のétale開像を複数AIで独立点検した。親担当もKPS Theorem1.1.2、LPT Theorem9.1、BFT Theorem A・Appendix AのMM1.10を一次本文で確認した。これにより既知全領域Kの開性を得た。Jordanian境界のHH¹≥2、両端Schurによるstabilizer→PGL(B)単射、閉残余の幾何genericへの条件付き還元も論理点検した。残余成分の全列挙や各genericの非AS判定は未実行である。

補助ノートでは、固定二平面に支持されるκ核の次元≤2と4×3定階数二空間の分類を論理点検した。`verify_four_factor_conormal_barrier.py` を構成担当と別担当がQ上で実行し、安定Hankel4のdetの滑らかさ（三Jacobian chart）、全conormal恒等式、rank2 minor、実際のκ核関係を不可能にするdet−109を確認した。この例はconormal条件だけの不十分性を示し、実際のAS候補の反例とは扱わない。

特異境界では、conormal tensorのrank1/2排除と3×3可逆行列空間の次元上界からJacobian rank8・局所hypersurface性を論理点検した。`verify_singular_beta_hessian.py` はAの四maximal minors、六点のrank、九式のJacobian、接空間、唯一のconormal、Hessian rank3とdet0を構成担当と別担当がQ上で再実行した。全域rank6はmaximal minorsによる六点への帰着と合わせる。零方向の縮約cubic=0は計算的観察として出力するが、高次型・孤立性の結論には使用しない。

`verify_smooth_septic_non_as.py` では、滑らかな判別七次曲線の三Jacobian chartを構成担当と親担当がQ上で確認し、F_101上の軽量モードも別途確認した。κの因子階数8,6,6・全階数20、End次元3、始点Petri rank17・Ext¹/Ext²の各次元2をQ上で検算した。指定点の検算と、曲線上の異なる二点を動かす二次元の非AS族の証明を区別する。`verify_regular_jordanian.py` も親担当が再実行し、既知正規形の七次判別式がzq(q+15z²)(q+120z²)の27/8倍である恒等式を追加確認した。いずれも他の候補のAS性や全域の網羅を判定しない。

smooth septicの2+1+1全Schur排除については、可逆β0の選択、二次因子のrank8標準形、u/ℓの両巡回性、connecting mapの三つの全点場合分け、Γ加群のHom完全忠実性とExt¹=kerμ、各Jordan–Hölder段のrank加法、p=qを含む反復拡大の分裂を三つのAI担当が独立点検した。小さいQ上の検算を上のseptic scriptに統合し、親担当も最終統合版のdefaultを実行した。多項式coboundary恒等式、巡回次元7/7、三場合の両向きμrank2を確認。全点定理の証明を標本計算で代用していない。Q上の三Jacobian計算部分は変更せず、既に確認した結果を保持する。

定階数6のβに対する安定(2,2)因子のrankκ≥10は、全三strataの次元36/47/48、独立な線型条件27/28、symplectic factorizationのfiber、Schur合同軌道49を複数AIで独立点検した。標本計算に依存しない証明であり、この下界自体に標本の大量計算や重複コードは不要である。この一般下界は特異Xを含む範囲で保持する。滑らかな場合は上記の強い下界で全厳密半安定分割を排除し、2+2のμ（4→16）と3+1のrank≤14は特異境界の残存条件として区別した。

MUの実際のZariski被覆では、H不変graph切片、excellent性によるactual成分分離、A1不変idealのNakayama証明、古典77次元族のétale性、境界の開像、全幾何学的点と非被約schemeの区別を複数AIで論理点検した。逆向き像の滑らかな因子は68+49−15=102であり、一般の形式冪級数環のcancellationは使わない。

`verify_reverse_mu_fiber.py` を拡張し、β側Petri50、結合Petri50、β障害33、接114、基底変更軌道102、横断重みV8⊕V2をQ上で実行確認した。重み部分の次元和114/102も確認した。`verify_reverse_jordanian_scaling.py` はUDF第二積の多項式可逆factorizationと第一・第二積のトーラス共変性をQ[t,s,s^-1]上で確認する。全量子化直線の射影的fiber認識は、これらの恒等式に加え、本文のMU一点性・proper伝播・既知切断の証明による。

滑らかな定階数6の第二net全体への幾何的AS存在は、Kuznetsov Thm4.1とPolishchuk §1(1.1)を一次本文で確認し、helix rotation・逆順双対・Hom次元3とcontractionによる元の積の符号込みの同定を論理点検した。既存の幾何的thread用BBW・Chern/Eulerの有理数検算も再実行した。既知の幾何定理の適用であり、新しい存在定理としての先行性を主張しない。

主稿は三部構成で、第I部は全域復元・incidence・逆Serre・両側の有限候補・Petri制限、第II部は固定関係式の両側の分類と古典幾何、第III部は量子化・剛性・MU局所環・中心を扱う。既存の有効な証明、反例、計算コード、証明書を保持する。詳しい主張索引は [研究ノート](../notes/research_notes.md) に置く。

保存した境界証明の検証では、D2の六変数支配族について、Q(u,v,w,x,y,z)上の8成分Petri核、κの左核、独立した零積検査、有理点の全基底・分母・s=t=0、gauge97・核追加98・Petri49を実行確認した。最終コードは構成担当と別担当が独立実行してexit 0を確認した。D6の関数体証明書も追加依存を入れた環境で再実行し、gauge97・核追加100・Petri47を確認した。支配性・既約性・閉条件によるD2/D6全域延長は複数のAI担当が論理点検した。両境界の全点排除とcanonical AS⇒束条件は、標準Betti型・canonical exact-rank locusに限定した結論である。

端因子では、D4のsyzygy基底・apolar minor恒等式・固定点の共通因子排除・6変数の普遍HomをQ上で独立実行した。D4≅X_MUの族上復元（共通直線束twistを含む）、proper性とsource平坦性による古典開への伝播、四対三型のSchur障害を独立に論理点検した。滑らかなdet Nに対するD3(N)≅Cは非被約な基底上の相互復元まで点検し、非対称な厳密例のJacobian三chart、symmetrizer次元0、κrank7、Petri rank5、接空間1を再実行した。これらは新しいAS対象の存在を認定する計算ではない。

始点の逆Serreブロック(0,0)を直接同定し、固定第二関係の有限候補・PGL4商の準有限非分岐性を証明、独立点検した。MU/Jordanianの同ブロックだけを既存実装でQ上直接消去し、項(1,16,32,64)、微分rank(1,15,17)、Ext(0,0,0,47)を確認した。さらにJordanianのβ(1,1,1)のdet=107053056を既存の積からQ上で確認した。一般のcorank一netの安定性、Schur(4,4)第一netの自動半安定性は本文の証明による。

固定β_MUの逆向き射影rank locusでは、n≤4の全7 Borel型と全polystable分割をQ上で再実行し、唯一点のPetri17・基底変更31・積PG=0・商接空間0を確認した。別担当が既存helperを使わず全3n²成分の同変方程式から独立に再構成し、全型・階数・双対係数−2・既存MU第一関係への可逆intertwinerを再現した。相対GITの基底変更、strictly semistable閉部分の排除、全schemeの一点性、開近傍への閉埋め込みと既知族への引戻しの証明も独立点検した。主資産は `verify_reverse_mu_fiber.py` 一本とし、独立監査の重複実装や再生成可能な出力は収録しない。

既存の端因子Borel全3/7型・D3のJacobian二重構造・D4の滑らかさ、MU/Jordanian全fiber分類、射影的MU fiber、束条件からの幾何的thread、Hochschild証明書、full hullの有限階数・nilradicalの結果は現行成果として保持する。これらの全計算や逆Serre全十六ブロックをこの改訂で再実行したとは扱わない。構成可能性と一様有限認識の同値も本文の証明として保持し、その成立自体・有効上界は未証明である。

全第一関係のAS像・軌道・成分の網羅、第二netの一般的なAS半安定性、ASによるtheta条件、滑らかさ・canonical性の必要性、full hullの残る係数、qgrとtilting模型の比較は未解決。形式証明器、独立した人手の全体監査、査読、新規性の最終確認は未実施である。

Python 3、NumPy、SymPy、python-flintを使用する。今回の環境はPython 3.12.16、NumPy 2.3.5、SymPy 1.14.0、python-flint 0.9.0。関数体証明書の基底順序と多変数gcdを再現できるよう、後二者を `requirements.txt` で固定する。FLINTはD2の `--d2-generic` に必要である。数学的階数の判定に浮動小数点計算は用いない。

```sh
python3 -m pip install -r requirements.txt
python3 scripts/verify_structure.py
python3 scripts/verify_destabilizing_factors.py
python3 scripts/verify_d3_rank_locus.py
python3 scripts/verify_d4_point_reconstruction.py
python3 scripts/verify_reverse_mu_fiber.py
python3 scripts/verify_reverse_jordanian_scaling.py
python3 scripts/verify_smooth_quartic_endpoint.py
python3 scripts/verify_symmetric_boundary.py
python3 scripts/verify_symmetric_boundary.py --d2-example
python3 scripts/verify_symmetric_boundary.py --d2-generic
python3 scripts/verify_classification.py
python3 scripts/verify_completion_obstruction.py
python3 scripts/verify_torus_completion.py
python3 scripts/verify_inverse_serre.py
python3 scripts/verify_sl2_completions.py
python3 scripts/verify_defect_one.py
python3 scripts/verify_ga_completions.py --repo-root .
python3 scripts/verify_jordanian_untwist.py
python3 scripts/verify_regular_jordanian.py
python3 scripts/verify_ga_schur.py
python3 scripts/verify_classical_bbw.py
python3 scripts/verify_apolar_completion.py
python3 scripts/verify_apolar_bundle_gate.py
python3 scripts/verify_mu_git_fixed.py
python3 scripts/verify_borel_boundary.py --max-dim 7
python3 scripts/verify_borel_small_factors.py
python3 scripts/verify_borel_seven.py
python3 scripts/verify_pencil_product.py
python3 scripts/verify_geometric_thread_bbw.py
python3 scripts/verify_three_factor_pencils.py
python3 scripts/verify_four_factor_conormal_barrier.py
python3 scripts/verify_singular_beta_hessian.py
python3 scripts/verify_smooth_septic_non_as.py
python3 scripts/verify_smooth_septic_non_as.py --rational-smoothness
python3 scripts/verify_petri_defect.py
python3 scripts/verify_extension_obstruction.py
python3 scripts/verify_torus_boundary.py
python3 scripts/verify_schouten_module.py
python3 scripts/verify_schouten_nilradical.py
python3 scripts/verify_schouten_quartic.py
python3 scripts/verify_classical_net_boundaries.py
python3 scripts/verify_cartan_nilpotence.py
python3 scripts/compute_hochschild.py
python3 scripts/compute_hochschild.py --check-certificate certificates/hochschild_t1_mod1009.json
```

`verify_structure.py` は最高重み環の Hilbert 有理式、Klein 不変式の三つの合理式恒等式、重み・次数、Euler 行列からの Serre 作用の最大冪単性・Euler 次数22・内在的反標準環の全次数 Hilbert 有理式、主稿の引用・参照・input を確認する。構造恒等式は以前の実行結果を保持し、今回は追加した引用・参照・inputを含め同コードを再実行した。すべて一致した。

`verify_classification.py` は `compute_hochschild.py` の有理数上の積から二点の関係核・canonical tensor・接写像・軌道写像を作る。既存の全体検査はexit 0確認済みの結果を保持する。Jordanianの第二netの可逆成分は既存積から直接確認済みの結果を保持する。浮動小数点近似による判定はない。

| 確認対象 | τ=0 | τ=1 | 根拠 |
| --- | --- | --- | --- |
| 一因子 rank | (4,3,7,8) | (4,3,7,8) | mod1009 の最大階数から Q 上も最大 |
| 隣接関係 rank | (4,14,4,14) | (4,14,4,14) | Q 上の核・列空間 |
| 三次 / 四次 overlap | (8,4,3,7) / (1,1,1,1) | 同左 | Q 上の明示包含と mod1009 rank 上界が一致 |
| I8 接空間 / 固定第一 net fiber 接空間 | 80 / 48 | 70 / 48 | Q 上の厳密消去 |
| 第一 net 軌道 / 第一 net への接像 | 20 / 32 | 22 / 22 | Q 上の厳密消去 |
| GL7 stabilizer | スカラーのみ | スカラーのみ | End(C) 内の全線型保存条件の核が1次元 |
| 共通 symmetrizer | 1次元・可逆 | 零 | 18×16の Q 上の線型方程式 |

さらに全 t における8×8 pivot minor=-128、主稿に記載した明示行列、`det M_t=q_t(q_t+12t²x0²)/2`、明示 symmetrizer の行列式1/2を有理数係数の恒等式として確認した。退化 incidence 反例の overlap 次元8と BC 支持階数2も検算した。コードは別のAIが静的に監査し、有限体から標数零への不等式、cyclic indexing、fiber tangent、全 stabilizer と Lie algebra の区別を確認した。これらは任意の候補の全次数の Koszul exactness を検査するコードではない。

### 新しい分類結果の再現

以下は現行再現資産と確認済みの範囲である。変更のない既存計算は最終コードのexit 0確認を保持する。今回実行した範囲は上記に明示し、全件を今回再実行したとはしない。

| コード | 確認結果と証明への使い方 |
| --- | --- |
| `verify_petri_defect.py` | Schur性のEuler制限、Hom上界とPetri不等式から三組(a,b,r)のみを整数全列挙。候補の存在は認定しない。 |
| `verify_borel_boundary.py --max-dim 7` | 重み0..2n−1の全interval、Schur/Hom/強いHall必要条件を列挙。型数1,1,1,4,17,55,373。端点別の候補索引で全列挙を短縮し、n≤6の型と順序は既存列挙と一致。小次元の開軌道witnessもQ上で確認。 |
| `verify_borel_small_factors.py` | 全17/55型を再生成し、普遍支持不等式・開軌道・多項式End・Schur補行列のminor idealから、安定なn=5,6でκrank≥16,18を厳密検算。 |
| `verify_pencil_product.py` | nilpotent pencilのannihilator積rank34、固定34次minor=−1、余核関係、普遍Frobenius対det=1、重み付き退化をQ上の恒等式で確認。一般pencilからの退化・Torへの帰結は本文の証明による。 |
| `verify_borel_seven.py` | 全373型から普遍支持で59、開軌道13・多項式End29・I5三型・I3+I3二型を排除。11型でSchur補行列の5-minorを再生成しgcd=1を確認、余次元と軌道次元から8型を排除。双対2型のgauge正規化と非零minor、最後の86型の零係数二枝と非零枝をすべて検査し、非canonicalな残存型は空。証明書は `certificates/borel_seven.json`。全373型の列挙を別実行した出力で最終証明書も再検算した。 |
| `verify_geometric_thread_bbw.py` | U*⊗U*とその−1 twistの全20partitionのBBW項、E_XのChern character、Euler行列、χ(E_X*)=8、ξ⁴=8を厳密確認。幾何的完全性とfullnessは原稿の証明による。 |
| `verify_three_factor_pencils.py` | smooth βの三次元因子排除に使う三つの定階数二pencilとconormalの全線型解、mixedのdet=a³、Hankel形、交代三次空間、Veronese conic minorのQQ上の恒等式。全域排除・相対conic・Chern類の議論は本文による。 |
| `verify_four_factor_conormal_barrier.py` | 安定Hankel4 netの三Jacobian chart ideal=(1)、三次元rank2空間のconormal恒等式、rank2 minor、実際のκ核を否定する六関係のdet−109をQ上で確認。一般βのAS性は検査しない。 |
| `verify_singular_beta_hessian.py` | 定階数6の特異例の四maximal minors・六例外点・Jacobian rank8・四次元接空間・Hessian rank3をQ上で確認。高次型や孤立性は判定しない。 |
| `verify_smooth_septic_non_as.py` | 滑らかな判別七次曲線を三chartのJacobian ideal=(1)で確認。defaultはF_101＋射影的proper性、`--rational-smoothness` はQ上で直接確認。κrank8+6+6=20、End次元3、ε1/ε2階数13/17をQ上で確認。巡回型のcoboundary恒等式と三場合の両向きμrank2もQ上で確認。全2+1+1排除は本文の全点証明による。この計算はv0.18の3+1の始点条件を検証するものではない。一次外積で両二次核の張りが (4,6) の標準形では全縮約階数20・末端Petri階数39をQ上で確認。 同じ張りの異根型で三次核を含む標準形は全縮約階数20・末端Petri階数38。 平方因子の部分向きの標準形は全縮約階数20・末端Petri階数37。商向き・指定評価零の二族はともに全縮約階数20・末端Petri階数36を有理関数体上で確認。 張り (4,5) の両二次核標準形も全縮約階数20・末端Petri階数36をQ上で確認。 Hankel 二次核条件の随伴方程式の対称・反対称階数は有理数上で9・15。 相補旗の対称拡大の縮約連結階数は18。 |
| `verify_apolar_bundle_gate.py` | MUはP6=5かつrank≤2なし。rank2例はP6=−1かつL(e0)rank5。polar例はP6=0・rank≤2なし・L(p)rank5。3chartのGröbner基底とpolar空間次元もQ上で確認。一般定理は本文の証明による。 |
| `verify_completion_obstruction.py` | 両第一netでκの二ブロックrank8,12、C-support4。Q上の接写像rank38からI8接次元92・固定R接次元60、GL7軌道41。flag模型の次元92は本文の幾何学的証明と組み合わせる。 |
| `verify_inverse_serre.py` | 全十六ブロックでQ上のd²=0を確認。MU/Jordanianはmod1009の階数下界と複体の上界の一致からExt次元(0,0,0,1223)。既存の非AS completionはQ上の消去で(0,162,941,2002)。一般の全反復の検査ではない。 始点gate(15,17)を出力へ追加し、保存済みの(0,0) MU/Jordanian二例はQ直接消去で確認済み。 |
| `verify_sl2_completions.py` | 7次元SL2表現15種の225組にEuler指標のSchur必要条件を課すと(V6,V6)だけ。整数算術のみ。本文の手証明を独立に検算。 |
| `verify_defect_one.py` | 整数行列の独立入力から一因子(4,3,7,8)、隣接支持(4,14,4,14)、全三次overlap(8,4,3,7)、四次(1,1,1,5)、末端Ext(0,4,10,20)を確認。四次まで通る反例ではない。 |
| `verify_ga_completions.py --repo-root .` | 七次元 Jordan 型225組から必要条件で113組、自己準同型複体の Jordan 埋込み条件で103組へ絞る。第一関係R1のtracefree安定化次元1、A=J4・B=J3、生成元 −log(1−E)/2 をQ上で確認。候補の実現性・W・ASの判定ではない。 |
| `verify_jordanian_untwist.py` | 既知積のtwist恒等式をQ上で確認。異なるJordan型と双対数行列で作用素変換・三重tensor・exp/logの逆関係を検算。作用素変形の冪零指数増加とtracefree非保存も確認。通常Schur・剛性の保存は本文の普遍証明による。 |
| `verify_regular_jordanian.py` | 19変数のGa同変表示、七変数標準形、定数20minor=820125/256、rank20 idealの六つの逐次一次式、残余gaugeの推移性と既知Jordanian積との一致をQ上で確認。第二判別式=(27/8)zq(q+15z²)(q+120z²)もQ[x,y,z]上で確認。全Jordan型の排除は相対逆twistの別証明による。 |
| `verify_ga_schur.py` | 型(4,3)/(3,3,1)の非正則Ga同変Schur例をQ上で検査し、surjective rank7、End複体rank97、κ rank26を確認。I8に入らない。任意のオプション `--scan` は103型の指定三specializationで47型のSchur witnessをmod1009で証明し、56型は未判定。非Schur性の排除計算ではない。 |
| `verify_apolar_completion.py` | 30係数のKoszul/symmetrizer恒等式、MU・Schur非AS境界・非二次生成境界・s=3対角netの全Tor表を検算。境界の全一因子・pair・三次・四次をQで消去し(4,3,7,8),(4,14,4,14),(8,4,3,7),(1,1,1,1)を確認。末端rank(1,48,36)、MUは(1,48,50)。Tor netの共通radical3、点wise syzygy rank5、行列Hilbert恒等式と半安定性の14×14minor証明書det=−1984も厳密検算。Frobenius・非Koszul性は本文の証明と合わせる。 |
| `verify_mu_git_fixed.py` | 小次元のSL2 Schur必要型を整数fusionで列挙。n=2,3,4,5の既約型κはQ上可逆、V2⊕V0型のdetκ=36000000 a^8b^4c^4、MUはrank20。全SL2固定polystable点の分類は本文の幾何・安定性証明と合わせる。Borel固定点や境界全体の検査ではない。 |
| `verify_extension_obstruction.py` | 既存defect一例の因子でκrank10,10、coboundary rank21、connecting map rank3をQで検査。Hom(V,U)=3から全上三角extensionが非Schurとなる。一般の不安定候補は排除しない。 |
| `verify_destabilizing_factors.py` | (3,2)/(4,3)の全3/7型、open-orbit witnesses、全係数のminor恒等式、安定性、κrank7/10、Petri rank4/9、接空間重み、D4の三変数族・定数10-minor・多項式恒等式・微分の独立性をQ上で確認。`verify_borel_boundary.py`・`verify_classification.py`の線型代数を利用。 |
| `verify_symmetric_boundary.py` | defaultはD6の18列・3本の関数体Petri核、gauge97・追加100・Petri47。`--d2-generic` はD2の8列・1本の関数体Petri核、gauge97・追加98・Petri49、P6²=1を検査。いずれも全基底・分母・s=t=0・ell14・κ20を確認。全境界への延長は本文の支配性・既約性・閉条件による。`--d2-example` は独立なD2一点の末端rank(1,48,49)だけを検査。 |
| `verify_d4_point_reconstruction.py` | 既存族から対称netへの定数基底変更、2×3 syzygy行列とapolar minorsの全パラメーター恒等式、固定点の独立性・gcd1、6変数の非零Homと対角の3微分をQ上で検査。D4の全scheme認識と古典開伝播は本文の証明による。 |
| `verify_reverse_mu_fiber.py` | n≤4全Borel型・全真分割のκ階数、MU点のPetri17・gauge31・商接0・既存MU第一関係との同一視。βを動かしたPetri50・結合50・障害33・接114・軌道102・横断V8⊕V2もQ上で確認。全scheme認識は本文の証明による。 |
| `verify_reverse_jordanian_scaling.py` | Q[t,s,s^-1]上でUDF第二積のfactorizationと多項式逆、第一・第二積のトーラス共変性を確認。全fiberの分類の幾何的部分は本文を参照。 |
| `verify_smooth_quartic_endpoint.py` | 非対称化可能な4×4 netでdetのJacobian三chartのideal=(1)、symmetrizer次元0、安定(3,2)端因子、κrank7、Petri rank5、接空間1をQ上で確認。一般のD3(N)≅Cは本文の族上復元による。 |
| `verify_d3_rank_locus.py` | 独立な標準sl2基底、安定代表、κrank7、四三次maximal minors、六S-polynomial、初期ideal(b,c)^3、Hilbert級数、C[b,u]/(u²)、古典的Jacobian schemeとのidealの一致をQで確認。scheme同型は本文の族上復元の証明による。 |
| `verify_classical_bbw.py` | 3×3 boxの20partition、Cauchy–Pieri展開、Bott列を整数で全列挙し、五つのbundle twistの非零cohomology表を確認。Mukai束とnetの復元は一次資料を用いる本文の幾何的証明と合わせる。 |
| `verify_torus_boundary.py` | MU第一関係の別のconcise非AS境界で、指定した非スカラー自己準同型と四次overlap次元4をQ上で確認。他の巡回overlapのmod1009出力だけから標数零の値を主張しない。 |
| `verify_schouten_module.py` | μ次数1～5・π次数2の整数行列の最大階数、独立minor積96,630,609,284,400 mod1009。任意の高次係数への適用は本文のfiltered証明による。 |
| `verify_schouten_nilradical.py` | 六つの追加rank。欠損する(μ,π)=(2,3)はQ上で294、他はmod1009の最大階数証明。長さと接錐は本文の証明と組み合わせる。 |
| `verify_schouten_quartic.py` | 二つのtransvectant恒等式を各225係数の有理数計算で確認し、独立minorの整数行列式4999151930572800を計算。gauge商と形式環非同型はノートの内在的二次関係・完全可約性の証明による。実際のMU係数を計算していない。 |
| `verify_torus_completion.py` | 正規化の13辺が木であること、定数のcorank-bound minors、八determinantのidealがMU一点のmaximal idealになることをQ上で確認。任意のトーラス型は扱わない。 |
| `verify_classical_net_boundaries.py` | 対称例のsymmetrizer次元1、apolar cubic rank19。交代例の六例外点でrank6、Jacobian rank8、Hessian det−4をQ上で確認。全非零parameterのrank6は四つのminorと本文の有限ケース分けによる。 |
| `verify_cartan_nilpotence.py` | 1155×1755整数Cartan行列のrank1155 mod1009、選んだminorの独立determinant再計算411。標数零の全射性と本文のNakayamaからN³=0。N²≠0は225−117の証明による。 |

Hankel 旗の対称性に用いる `check_hankel_flag_symmetry_ranks()` を単独実行し、対称連結階数18と交代 Hom 方程式の階数12を有理数上で確認した。交代 Hom の全係数での消滅と三次接触は主稿の証明による。交代ブロックを用いた $4\times3$ の極大小行列式が階数二の型で一次式、階数三の型で二次式により割り切れることを記号計算でも確認した。 固定旗の残余行列への消去は、左上縮約階数 $a=6,7,8,9,10$ の各有理数行列例で全階数と左右核上の制限を確認した。これらはブロック消去の検算例である。 判別式のブロック展開 $pd-uq$ を12組の整数行列で検算した。因子の等式と最小縮約階数の排除は主稿の証明による。 `check_hankel_central_correction()` は抽象旗で中央補正を加えた階数4と、階数低下を与える次数10の正方因子なしの多項式、準同型の極大小行列式の最大公約式が定数であることを有理数上で確認する。 `check_hankel_nine_border_linear_test()` は同時対称系の階数10を有理数上で、交代系の全射影点での階数12を標数101の二小行列式の最大公約式と無限遠の階数で確認する。 `check_two_hankel_cross_overlap()` は二つの合同な Hankel 表示の交差関係行列の階数26を有理数上で、第一判別四次の滑らかさを標数101の三 Jacobian chart で確認する。 この例で二つの四次 Hankel 行列空間の交わりは4次元であり、付随する評価三次曲線が交わらないことも有理数上の最大公約式と無限遠で確認する。`check_hankel_central_correction()` は別の有理数例で中央補正の Hankel 性も検査する。 同じ旗で転置次数一核零、次数二核三次元、復元の二評価の全点階数を有理数上の最大公約式と無限遠で確認し、階数9の一点を再構成する。

4-jet還元と高次係数を含むfiltered argumentを独立監査して本文へ統合した。`verify_schouten_module.py`、`verify_schouten_nilradical.py`、`verify_cartan_nilpotence.py` の入力階数の再実行結果を保持している。とくに欠損する315×351行列は全重みblockをQ上で消去しrank294を確定しており、有限体の欠損を標数零へ推測していない。接錐への移行、N²長さ699とH⁰_n(N)長さ779も論理点検した。古典的netのBBW復元は独立点検と再現コードの整備を終え、主稿の `clr:section` に統合した。

`compute_hochschild.py` は41次元の積を有理数で生成し、二つのファイバーの全84個の非自明な結合律、全1681組の H/E 導分性を確認する。正規化相対 Hochschild 微分を構成し、mod1009 の階数を計算する。可換点では `(3,245,658)`、非零点では `(3,247,668)` が得られる。

証明書モードは階数探索を行わず、保存された行・列の小行列を再構成し、行列式 `370` と `243` を独立に再計算する。サイズは247と668、和は cochain 次元915。標数零の階数の下界と複体の関係から `HH²=0` を証明する。証明書は既存の模型で再検査済みであり、今回の分類計算では積・証明書を変更せず、この大規模階数計算を再実行していない。証明書を作り直すときだけ次を使う。

```sh
python3 scripts/compute_hochschild.py --write-certificate certificates/hochschild_t1_mod1009.json
```

巨大な行列・実行ログは保存しない。行列は明示積から再生成でき、小行列の添字と検査用ハッシュを証明書に保持している。

混合微分と Gerstenhaber 構造の証明は、この厳密階数計算に加えて重み・持ち上がる導分・局所化したスペクトル系列を使う。新たな数値近似や未記録の行列計算に依存しない。Fano/minifold 性の証明は BP94 の中央 helix 判定と相対 mutation・導来基底変換・半連続性による。両者の証明を独立に点検したが、全 Kuranishi 写像と qgr(A) の比較は未実施である。

## 2. 組版

必要な環境：LuaTeX-ja を含む TeX Live / MacTeX、`lualatex`、`latexmk`、`bibtex`。研究全体の雛形は research-hub の `papers/paper-template.tex`、`papers/README.md`、`.latexmkrc`、`.vscode/` を参照した。

```sh
latexmk papers/nc-mukai-umemura.tex
```

出力は `build/nc-mukai-umemura.pdf` と `build/nc-mukai-umemura.synctex.gz`。主原稿の位置は `papers/`、分割原稿は `papers/sections/`、参照は主原稿から相対指定する。VS Code ではリポジトリ全体を開き、LaTeX Workshop のレシピを使う。program magic comment によるレシピの迂回はしない。

**v0.17の組版確認：** 2026-12-05にv0.17をLuaLaTeX・latexmkで組版し、190頁のPDFとSyncTeXを生成した。最終ログに未解決の参照・引用、LaTeX warning、overfull/underfull、missing characterはない。要旨、smooth septicの巡回標準形・拡大消滅・小分割排除、非MU古典点の開近傍、既知領域の開性、Jordanian境界、閉残余の一般点への還元を現行PDFの8代表頁（1, 139, 140, 141, 166, 167, 168, 169頁）で表示確認した。K3認識と特異境界の証明も同日の組版・代表頁確認を終えている。413ラベル、52文献項目中48引用、88個のMarkdown相対リンクを検査し、参照切れはない。全190頁を拡大して再点検したという意味ではない。

実行ホストの標準TeX環境はlualatex formatが欠けていたため、利用可能な補完済みTeX treeを環境変数で指定して実行した。主稿・共通latexmk設定には環境固有のパスを埋め込んでいない。再生成には上記の完全なLuaLaTeX/LuaTeX-ja環境が必要。VS CodeのUI操作は未実施。

## 3. 保存と再開可能性

コード、証明書、文献、主稿、研究ノート、研究方針、ビルド・エディタ設定を GitHub の `main` に通常コミットで保存する。PDF・中間生成物・キャッシュ・外部論文PDFは追跡しない。GitHub Actions は追加・起動しない。

正本への反映と research-hub 更新は別々に確認する。保存された版の識別は Git のコミットで行い、過去版対応表や作業ログを現行一式に蓄積しない。

v1.50では命題14.111と系14.112を追加した。`python3 scripts/verify_smooth_septic_non_as.py` で両二次核の非零双対式の係数行列の階数 (4,4,3) と，全矢印の係数が左右それぞれ五次元を張ることを有理数上で検算した。LuaLaTeX・latexmk で342頁と SyncTeX を生成し，PDFの命題・系と参照をテキスト抽出で確認した。残る候補の排除および形式証明器による検証は未実施。

v1.51では系14.113で指定点階数4・両二次核の非零双対式を全排除した。検算スクリプトで五次ブロックの交代縮約階数14，核ベクトル，補列追加後の階数15と一次関係式空間の基底を有理数上で確認した。LuaLaTeX・latexmk で343頁と SyncTeX を生成し，PDFの系と参照をテキスト抽出で確認した。双対式が零の候補および形式証明器による検証は未実施。

v1.52では命題14.114と系14.115を追加した。最小の核張りから得る部分の次元と縮約の全射性は極大小行列式と双対関係式で証明した。両二次核が三次元ずつを張るときの排除には，既存の中央ブロックの連結公式と拡大軌道の次元を用いた。既存検算スクリプトを再実行し，LuaLaTeX・latexmk で344頁と SyncTeX を生成した。PDFの命題・系と参照をテキスト抽出で確認した。残る指定評価と形式証明器による検証は未実施。

v1.53では系14.116・命題14.117・系14.118で両二次核の混合外側評価を絞り，商側の指定核の二矢印像が指定余核で独立な場合を排除した。商の連結原像と中央の線形障害を検算スクリプトで有理数上の記号計算により照合した。LuaLaTeX・latexmk で346頁と SyncTeX を生成し，PDFの命題・系をテキスト抽出で確認した。従属像の分岐と形式証明器による検証は未実施。

v1.54では命題14.119で両二次核が各三次元を張る場合の混合外側評価を転置も含めて全排除した。有理数上で従属像の連結原像と中央因子の変形を記号検算し，補正後の障害式の不変性と階数一を確認した。LuaLaTeX・latexmk で348頁と SyncTeX を生成し，PDFの命題をテキスト抽出で確認した。外側評価が双方階数一となる分岐と形式証明器による検証は未実施。

v1.55では命題14.120で両二次核が各三次元を張るときの中央指定評価を階数一に限定した。可逆中央の場合に用いる可換二次行列の像と共通核の次元式を，有理数上の対角・冪零・スカラーの代表で照合した。LuaLaTeX・latexmk で349頁と SyncTeX を生成し，190頁の命題をテキスト抽出で確認した。最後の連結条件と形式証明器による検証は未実施。

v1.56では補題14.121で評価拡大の全射性を証明し，定理14.122で両二次核が各三次元を張る場合を全排除した。系14.123で次元和八の縮約階数と (3,5) の指定評価を限定した。既存の検算スクリプトを再実行し，LuaLaTeX・latexmk で350頁と SyncTeX を生成して参照を確認した。残る次元対の排除と形式証明器による検証は未実施。

v1.57では命題14.124で両二次核が張る次元対 (3,5) の商を標準化した。全一次関係式の三つの交代縮約階数 (15,13,15)，双対核の基底，階数一型の商の極大小行列式を有理数上で検算した。LuaLaTeX・latexmk で351頁と SyncTeX を生成し，192頁の命題をテキスト抽出で確認した。第一連結条件と形式証明器による検証は未実施。

v1.58では命題14.125で張り (3,5) の第一の一次因子を部分に，商の指定評価を階数三に限定した。三つの係数チャートで商の縮約核・指定余核の基底と第一拡大行の射影を記号検算した。LuaLaTeX・latexmk で352頁と SyncTeX を生成し，194頁の命題をテキスト抽出で確認した。残る連結条件と形式証明器による検証は未実施。

v1.59では定理14.126で指定点階数四の両二次核が張る次元対 (3,5) を転置も含め全排除した。第二拡大の残余線形式を三つの商標準形の縮約核で評価し，任意の非対角列に対する係数の階数を有理数上の記号計算で検算した。LuaLaTeX・latexmk で353頁と SyncTeX を生成し，194頁の定理をテキスト抽出で確認した。残る次元対と形式証明器による検証は未実施。

v1.60では命題14.127で，両二次核の四次元側から得られる部分と双対商を二形に限定した。四つの一次関係式空間，縮約階数 (11,11,9,9)，双対核の基底と終点商の極大小行列式を有理数上で検算した。LuaLaTeX・latexmk で354頁と SyncTeX を生成し，195頁の命題をテキスト抽出で確認した。指定点における連結条件と形式証明器による検証は未実施。

v1.61では命題14.128・14.129で両二次核の残る張り (3,4),(4,4) の指定評価を限定した。(4,4) の階数一側で，接ベクトル型の二チャートの縮約核と第一拡大行の射影を有理数上で検算した。LuaLaTeX・latexmk で356頁と SyncTeX を生成し，197頁の命題をテキスト抽出で確認した。残る第二拡大と形式証明器による検証は未実施。

v1.62では定理14.130で両二次核の張り (4,4) の混合指定評価を全排除した。接ベクトル型の縮約余核と第一拡大行を因数分解する双対行を記号検算した。LuaLaTeX・latexmk で357頁と SyncTeX を生成し，198頁の定理をテキスト抽出で確認した。残る階数対 (2,2) と形式証明器による検証は未実施。

v1.63では定理14.131で指定点階数四の両二次核が張る次元対 (4,4) を全排除した。四つの係数チャートで第一拡大行の指定余核への射影を有理数上で検算した。LuaLaTeX・latexmk で357頁と SyncTeX を生成し，199頁の定理をテキスト抽出で確認した。残る張り (3,4) と形式証明器による検証は未実施。

v1.64では補題14.132・命題14.133で両二次核の張り (3,4) における最大商の指定評価を階数三に限定した。部分の第一拡大行の双対因数分解を有理数上で記号検算し，残余条件と基底変更の次元を主稿で明示した。LuaLaTeX・latexmk で359頁と SyncTeX を生成し，200頁の補題・命題をテキスト抽出で確認した。中央評価零の残余と形式証明器による検証は未実施。

v1.65では命題14.134で張り (3,4) の中央直前の拡大が非分裂であることを示し，部分の誘導行列を第二行が零の形に限定した。分裂変更の像と第一拡大行の残余を有理数上で記号検算した。LuaLaTeX・latexmk で360頁と SyncTeX を生成し，201頁の命題をテキスト抽出で確認した。最大商との残余連結と形式証明器による検証は未実施。

v1.66では定理14.135で指定点階数四の両二次核を全排除した。最後の張り (3,4) で部分の同型不変量と第一連結を保つ補正係数を有理数上で記号検算した。LuaLaTeX・latexmk で361頁と SyncTeX を生成し，202頁の定理をテキスト抽出で確認した。異なる次数の組と形式証明器による検証は未実施。

v1.67では定理14.136で指定点階数四の片側一次核を全排除した。一次核からの変形における第一拡大行の因数分解と，第二拡大の行補正を有理数上で記号検算した。LuaLaTeX・latexmk で362頁と SyncTeX を生成し，203頁の定理をテキスト抽出で確認した。指定点を基点に持つ高次核と形式証明器による検証は未実施。

v1.68では定理14.137で指定点階数四・次数対 (2,3) の非零双対式を全排除した。非階数一の三 Jordan 型の係数縮約階数十八と，相異なる固有値の場合の小行列式を有理数上で記号検算した。LuaLaTeX・latexmk で363頁と SyncTeX を生成し，204頁の定理をテキスト抽出で確認した。双対式が零の拡大と形式証明器による検証は未実施。

v1.69では定理14.139で指定点階数四・次数対 (2,3) の張りを (4,4) に限定し，(2,4) の零双対式も排除した。三因子旗の排除に必要な商縮約核の仮定を抽出し，張り (3,5) で共通二重一次因子を強制する残余式を有理数上で記号検算した。LuaLaTeX・latexmk で364頁と SyncTeX を生成し，206頁の定理をテキスト抽出で確認した。残る張りと形式証明器による検証は未実施。

v1.70では補題14.140・命題14.141で原始三次核側の階数一評価を標準化し，次数対 (2,3) の外側指定評価を (2,2),(2,1) に限定した。縮約核の射影超平面と第一拡大の三次式の係数を有理数上で記号検算した。LuaLaTeX・latexmk で366頁と SyncTeX を生成し，207頁の補題と命題をテキスト抽出で確認した。第二拡大の残余と形式証明器による検証は未実施。

v1.71では定理14.142で次数対 (2,3) の混合指定評価を排除し，外側の階数対を (2,2) に限定した。三次核側の縮約余核と分裂代表に対する第一連結の係数を，有理数上で記号検算した。LuaLaTeX・latexmk で367頁と SyncTeX を生成し，208頁の定理をテキスト抽出で確認した。両側階数二の残余と形式証明器による検証は未実施。

v1.72では定理14.143で指定点階数四の次数対 (2,3) を転置も含め全排除した。二次核側の四チャートについて，部分として用いるときの双対行の因数分解と，商として用いるときの縮約核テンソルの階数を有理数上で検算した。LuaLaTeX・latexmk で368頁と SyncTeX を生成し，209頁の定理をテキスト抽出で確認した。残る次数対 (2,4),(3,3) と形式証明器による検証は未実施。

v1.73では補題14.138で直線因子型の排除を抽出し，命題14.145で次数和六の核基点と双対式を制限した。二つの双対式の対角消滅空間の次元を有理数上で検算した。LuaLaTeX・latexmk で369頁と SyncTeX を生成し，210頁の命題をテキスト抽出で確認した。残る係数縮約の判定と形式証明器による検証は未実施。

v1.74では定理14.146で指定点階数四の次数対 (2,4) を転置も含め全排除した。極限の四つの係数縮約ブロックと，二次係数が従属する場合の次数別消去の係数を有理数上で記号検算した。LuaLaTeX・latexmk で370頁と SyncTeX を生成し，211頁の定理をテキスト抽出で確認した。残る次数対 (3,3) と形式証明器による検証は未実施。

v1.75では命題14.147で両三次核の非零双対式における指定点の左右消滅位数を (1,1) に限定した。階数二の双線型標準形の係数縮約，小行列式と例外パラメータの階数を有理数上で検算した。LuaLaTeX・latexmk で371頁と SyncTeX を生成し，212頁の命題をテキスト抽出で確認した。単純基点型・双対式零と形式証明器による検証は未実施。

`check_rank_nine_common_point_gluing()` は、共通評価点の一意性、両対角縮約階数9、中央補正を加えた階数5と次数二持ち上げ公式の一致を有理数上で確認し、第一判別四次の滑らかさを標数101の三 Jacobian chart で確認する。

`python3 scripts/verify_rank_nine_lift_fiber.py` は SymPy と python-flint 0.9.0 を用い、三つの評価平方係数を独立に変えた族で両補正の商座標がそれぞれ固定直線に入ることを有理係数多項式の恒等式として検証する。

`check_rank_nine_lift_line()` は同じ共通評価点で第一の $s^6$ 係数一つを変え，補正の二つの商方向が $\mathbb Q(u)$ 上で相異なる固定方向であることを確認する。

`python3 scripts/verify_rank_nine_simultaneous_drops.py` は、共通五次元商から得る同時階数低下の条件を標数101で検証する。三つの射影 chart で誘導写像の単射性と、零スキームが平方因子のない十五次式で与えられることを確認する。

`check_rank_nine_common_point_gluing()` は，両表示の交叉四次式について，次数二持ち上げから得る一次元核のベクトルと中央補正の評価を有理数上で照合する。

`check_rank_nine_common_point_gluing()` は中央補正を消す四次式と，四点射影の分岐を与える一次式が，明示した例の第二表示で同じ点を指定することも有理数上で確認する。留数和は多項式の剰余計算で評価する。

同じ `verify_rank_nine_lift_fiber.py` の `check_first_moment_ramification()` は、中央三矢印を固定し (s^5t) の三係数を独立変数とした族で、留数による分岐一次式と次数二持ち上げによる補正値が、四次式の鉛筆上で同じ零点を持つことを標数零の多項式演算で検証する。

`python3 scripts/verify_rank_nine_ramified_identity.py` は SymPy と python-flint 0.9.0 を用い，分岐正規形の十一個の独立係数について三つの多項式恒等式を標数零で検証する。併せて交叉四次式の根で二次行列多項式が可逆となる有理数例を確認する。

`python3 scripts/verify_septic_off_pencil_triple.py` は SymPy で命題 `sep:septic-off-pencil-triple-example` の行列式を計算する。法101の三アフィン開集合で偏微分イデアルが単位イデアルとなることと，標数零で小旗の三重点・階数低下の三次未満のジェット恒等式を検証する。局所長の上界と標数零への滑らかさの移行は主稿の証明による。併せて対角縮約階数十・四を確認する。
