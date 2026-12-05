# 非可換 Mukai–Umemura 三様体

2026-12-05 / v0.10

**最初に [現行研究方針](00_research_plan.md) を読む。最優先目標は、genus 12 の prime Fano 三様体の Faenzi 型と同じ数値型を持つ AS-regular Z 代数の全分類である。** 添字を保つ同型を最初の分類関係とし、全対象を覆う構成、AS 条件、同型判定、全成分と交差を目指す。Mukai–Umemura 三様体の既知の Jordanian 量子化、導来圏の剛性、二十面体中心の成果を分類の入力として保持する。

主原稿は日本語 LuaLaTeX の [papers/nc-mukai-umemura.tex](papers/nc-mukai-umemura.tex)。正本はこのリポジトリの `main`。本稿は公表用研究草稿であり、ポータル掲載・arXiv・投稿・受理は未実施である。

## 現在の中心結果

| 内容 | 状態と範囲 |
| --- | --- |
| 全 AS 型から有限 thread への大域的復元 | 指定 Euler 行列の四頂点 3-representation-infinite 代数と、整数添字を保つ AS-regular Z 代数の同型類が一対一に対応。既知の helix 復元定理を本型へ適用。 |
| 二次関係の分類空間 | `I8⊂Gr(4,12)×Gr(14,21)` と基底変換群の軌道へ帰着。全 I8 は有限 thread として Koszul・大域次元3だが、AS 延長を持たない具体的な反例がある。第一関係ごとの有限判定段数の存在は証明済み。一様で有効な判定段数は未解決。 |
| AS 延長を持たない大域成分 | **I8 の92次元既約成分を構成し、全点が非ASと証明**。第一 Grassmann を支配する。MU/Jordanian と同じ第一関係にも遠方の非AS completion がある。 |
| Completion の Kronecker 表示 | κ=ΣN_b⊗β_b の28×28行列rank20、または次元(4,8)と(7,7)の3-Kronecker表現間のHom次元8として記述。3RIは追加条件。 |
| 固定第一関係の有限分類 | 末端の二つの階数条件 (48,50) から Kronecker 表現の Schur 性と相対剛性が従い、**任意の第一関係で AS completion の同型類は有限個**。候補の相対商は第一 Grassmann 上で非分岐・準有限。 |
| MU 第一関係の全 AS completion | **同変性を仮定せず、MU の一同型類だけと完全分類**。開軌道から SL2 同変性を強制する。この fiber では末端二行列の階数 (48,50) が AS 延長の必要十分条件。 |
| 相対逆twistの一般原理 | solvable pairを持つ第一関係について、通常Schurかつ相対剛的な候補空間がPGL(C)同変に同型。任意の次元で成立し、任意数値型のAS性保存は結論に含めない。 |
| 非零 Jordanian 第一関係の全 AS completion | **相対逆twistにより既知Jordanianの一同型類だけと完全分類**。Borel作用・同変性・Jordan型を仮定しない。二階数(48,50)が必要十分。量子化直線上の候補商はA1、候補空間はA1×PGL7。全基底変換を忘れた粗モジュライではない。 |
| Jordanian の明示標準形 | 正則型のSchur候補19変数を七変数へ正規化。定数20minorとSchur補行列からrank20 idealは被約直線、その直線は残余gaugeの一軌道と厳密に決定。 |
| トーラス chart の明示式 | 指定した13係数の非消滅条件下の正規化 incidence ideal は MU 一点の maximal ideal。上の大域的一意性とは別の具体的計算。 |
| 対称netの全Betti表とcanonical構成 | concise netの全Betti表を三次生成欠損tとsymmetrizer超過次元sから決定。S29では二次生成だけでSchreyer表が従う。rankℓ2=14・rankκ=20の非空開集合上で第二関係を構成。 |
| apolar束の有限判定と二つの境界 | s=t=0の下で全点syzygy rank6は、次数6 Pfaffian P6≠0とrank≤2 quadricなしに同値。束条件の不良locusは二つの既約因子。双方の独立例を厳密確認。AS moduliの成分数ではない。 |
| 束条件からのTor積・定階数の自動性 | 束条件下でηは全射、Tor netの全非零形式はrank6。従ってrankℓ2=14、Faenzi列は完全、Tor contractionはθ安定。階数≥3の二次形式pencilのannihilator積rank≥34から証明。さらに等方三様体が滑らかなら元の二つの積がfull very strong threadと一致し、κrank20とcanonicalなAS延長が従う。 |
| 不安定候補へのPetri制限 | Schur性だけでdestabilizerは(3,2),(4,3),(5,4)。W上では(cokerκU,kerκV,rank接続写像)=(1,3,0),(2,2,0),(3,1,0)に限られる。半安定性の証明は未完。 |
| Frobenius双対でもASにならない例 | 全Betti表・Schur性・θ半安定性・全巡回四次条件を満たす具体例で末端Ext²=14。二次双対は**88次元Frobeniusかつ非Koszul**。有限threadのKoszul性とは別。 |
| 射影的MU completionと古典側の一般一意性 | **射影的rankκ≤20のθ半安定MU fiberはSpec C。** 一定最大階数の奇数交代netはθ安定。五・六次元の全17/55型でκrank≥16,18、七次元の全373型で非canonicalなBorel固定安定型を排除した。MU点の局所環とBorel固定点定理で境界全体が消える。束条件・滑らかさによるcanonical AS切断とproper性から、MUを含むZariski開集合で全θ半安定completionがcanonical。一方、全AS⇒θ半安定と全第一関係の網羅は未証明。 |
| 古典的 net の境界 | 対称・concise netのapolar二次生成はrank-one quadricなしと同値。対称化可能でも二次生成が破れる例、全skew formがrank6でも等方三様体にnodeを持つ例を明示。 |
| MU の被約形式局所分類 | hull の被約環は `C[[μ1,…,μ9]] ×_C C[[a,b,c]]/(a²+bc)`。**9次元と2次元のちょうど二成分**が原点で交わる。全結合変形と Poisson pair の比較・代数的スライス・LPT の分類から証明。 |
| full hull の冪零構造 | 法方向微分は非零 Cartan 積。原点を除く可換枝は長さ4の square-zero thickening、非零 Poisson 錐上は滑らか。**N²≠0, N³=0、N²の長さ699**、そのHilbert関数は(108,261,330)。正規化後のfull idealはμ4-jetで決まり、接錐は純Cartan環。残る有限係数の同値類は未決定。 |
| 第一関係の net と completion | MU では対称化可能、非零 Jordanian では不可能。判別曲線は二重二次曲線から、交点数4を持つ二つの滑らかな二次曲線になる。固定した第一関係の completion は両点の近傍で基底変更を除き一意。MU 近傍の対称化可能な net の29次元 germ は可換枝と対応する。 |
| MU の Jordanian 量子化の存在 | **既知**。Pym, *Quantum deformations of projective three-space* (2015), §4 Example 4.4 に明記されている。存在だけを新規性に数えない。 |
| 切断環の代数化と有限性 | UDF、局所冪零性、重み filtration から平坦・有限生成・strong Noether 性を再導出。 |
| 最高重み環と Euler 補正模型の中心 | `R^U=C[z,f,g,h]/(h²+g³+zf⁵)`、補正模型の中心 `C[p,q,r]/(r²+q³+p⁵)`、中心次数 `(6,10,15)` を証明。古典的不変式論と一般中心定理の具体化であり、独立の先行性は未確認。 |
| smooth proper な導来模型 | Faenzi の同変 tilting 束から41次元代数 `B_t` を構成。四頂点の相対 bar 解消により全パラメーターで証明。 |
| 次数22の非可換 Fano minifold | 相対 mutation、トーラス作用と半連続性により geometric helix を全ファイバーに延長。一定の Euler 行列の最大冪単性と併せて Loginov–Orlov の条件を証明。内在的 Serre 反標準環の Hilbert 級数も計算。 |
| 非零量子化の剛性 | **計算機補助証明**：`HH^i(B_τ)` の次元は `τ≠0` で `(1,1,0,4)`。有理数上の積・結合律と、有限体上の非零小行列式から標数零の `HH²=0` を証明。 |
| AS-regular な helix Z 代数 | geometric helix から大域次元4・AS index4・多項式成長の代数 `a_τ` を構成。De Deken–Lowen の定理で有限 thread `B_τ` と形式変形を同一視し、非零点の剛性を移す。Pym の切断環 `A_τ` との比較とは別。 |
| 法則空間の二つの局所成分 | 被約完成局所環の成分は次元254と247。後者は既知の剛的軌道閉包で、MU 軌道に横断的な A1 特異点を持つ。I8 の対応する次元は77と70。**全域の成分が二つという主張ではない。** |
| 非可換成分と可換幾何の交わり | 指定した Faenzi 数値標識の滑らかな V22 locus との集合としての交わりは MU の軌道だけ。MU での被約形式成分の交わりは、滑らかな軌道の245次元 germ。 |
| 可換方向への混合高次障害 | 剛性と表現論から、量子化方向の Hochschild スペクトル系列の `d₂:V₈→V₁₂` が非零の Cartan 積で単射と証明。全 Kuranishi 写像は未決定。 |
| Hochschild Gerstenhaber 構造 | `HH¹` の生成元は四次元 `HH³` 上で一つの長さ4の冪零 Jordan block として作用。正次数の cup 積は全て零。 |
| 可換 Fano 三様体による実現の不存在 | 非零 `Perf_l(B_τ)` は、滑らかな可換 Fano 三様体の導来圏とは同値でない。Hochschild homology と cohomology による証明。 |

古典的側では、S29をP29の開集合と明示し、滑らかな交代netからのV22とnetの相互復元、PfaffianとJacobianによる有限な幾何的認識を整理した。これは既知のMukai分類の具体化であり、一般の対称第一関係の全AS完成を分類したという主張ではない。

**未解決の核心：** 第一関係が変わる全 `I8` における AS 条件の有効な有限判定と、全軌道・全成分の網羅。MU と非零 Jordanian の両第一関係の全 AS completion は決定し、一般の第一関係でも完成の同型類の有限性まで証明した。MUを含む古典側開集合では半安定completionの一意性も証明した。全ASのθ半安定性、束条件・滑らかさの必要性、MUに接続しない追加対象の有無は未決定である。局所的にはnilradicalの指数3・平方の長さ699・接錐を決定し、full idealをμ4-jetへ還元した。残るのは次数2,3,4の係数の座標同値類である。切断環の射影圏 `qgr(A_τ)` と有限次元模型 `Perf_l(B_τ)` の有限パラメーターでの比較、内在的 Serre 反標準環と Euler 補正模型の同定も未解決。一般の復元・量子化定理と今回の具体的帰結を区別し、新規性の最終確認は未了である。

ここで「可換 locus」は可換な三様体に由来するという意味であり、その tilting 代数自体の可換性ではない。非零量子化はすべて同型で剛的だが、その開軌道の閉包には可換 MU が入る。これを、二つの異なる点を保つ分離的な粗モジュライの図へそのまま読み替えない。

## 現行資料

- [研究方針](00_research_plan.md)：到達点、優先順位、具体的な次の一手、一般研究原則・保存許可。
- [主原稿](papers/nc-mukai-umemura.tex)：定理、十分な証明、残る構造問題。
- [研究ノート](notes/research_notes.md)：論文外の着想、計算の意味、障害、研究の再開先。
- [先行研究と新規性の比較](notes/literature.md)：一次資料の参照箇所・適用範囲・未確認点。
- [再現手順と検証状態](docs/reproduction.md)：数学、計算、組版、保存を区別した確認範囲。
- [分類の有限計算](scripts/verify_classification.py)：tensor、overlap、接空間、completion、第一 net の厳密検証。
- [逆 Serre 検査](scripts/verify_inverse_serre.py)、[MU completion の表現論](scripts/verify_sl2_completions.py)、[defect一の境界例](scripts/verify_defect_one.py)の再現コード。
- [Jordanian completion の全分類と方法上の障害](notes/jordanian-completions.md)、[相対逆twistの検算](scripts/verify_jordanian_untwist.py)、[明示標準形](scripts/verify_regular_jordanian.py)、[非正則Schur例](scripts/verify_ga_schur.py)。
- [apolar束の有限判定](scripts/verify_apolar_bundle_gate.py)、[対称net・非Koszul境界の検算](scripts/verify_apolar_completion.py)、[射影的MU fiberの固定点検算](scripts/verify_mu_git_fixed.py)、[不安定候補のextension還元](notes/completion_extensions.md)。
- [Borel固定境界の有限列挙](scripts/verify_borel_boundary.py)、[五・六次元因子の排除](scripts/verify_borel_small_factors.py)、[七次元の全Borel固定点分類](scripts/verify_borel_seven.py)、[幾何的threadのBBW検算](scripts/verify_geometric_thread_bbw.py)、[pencil積の検算](scripts/verify_pencil_product.py)、[Petri制限の整数検算](scripts/verify_petri_defect.py)、[幾何的threadへの橋](notes/apolar_geometry.md)。
- [Ga 表現型の必要条件](scripts/verify_ga_completions.py)。AS候補の全分類は相対逆twist定理で完了し、型別探索は不要。
- [高次係数のgauge障害](notes/quartic-gauge.md)と[共変式の厳密検算](scripts/verify_schouten_quartic.py)。実際のMU係数は未計算。
- [4-jetの有限階数](scripts/verify_schouten_module.py)と[nilradicalの長さ](scripts/verify_schouten_nilradical.py)の再現コード。
- [大域 completion の排除](scripts/verify_completion_obstruction.py)、[トーラス部分分類](scripts/verify_torus_completion.py)、[古典的境界](scripts/verify_classical_net_boundaries.py)、[nilradical 指数](scripts/verify_cartan_nilpotence.py)の再現コード。
- [Hochschild 計算](scripts/compute_hochschild.py) と [小行列式証明書](certificates/hochschild_t1_mod1009.json)。

## 再現

```sh
python3 -m pip install -r requirements.txt
python3 scripts/verify_structure.py
python3 scripts/verify_classification.py
python3 scripts/verify_completion_obstruction.py
python3 scripts/verify_torus_completion.py
python3 scripts/verify_inverse_serre.py
python3 scripts/verify_sl2_completions.py
python3 scripts/verify_defect_one.py
python3 scripts/verify_ga_completions.py --repo-root .
python3 scripts/verify_classical_bbw.py
python3 scripts/verify_apolar_completion.py
python3 scripts/verify_apolar_bundle_gate.py
python3 scripts/verify_mu_git_fixed.py
python3 scripts/verify_borel_boundary.py --max-dim 7
python3 scripts/verify_borel_small_factors.py
python3 scripts/verify_borel_seven.py
python3 scripts/verify_pencil_product.py
python3 scripts/verify_geometric_thread_bbw.py
python3 scripts/verify_petri_defect.py
python3 scripts/verify_extension_obstruction.py
python3 scripts/verify_jordanian_untwist.py
python3 scripts/verify_regular_jordanian.py
python3 scripts/verify_ga_schur.py
python3 scripts/verify_torus_boundary.py
python3 scripts/verify_schouten_module.py
python3 scripts/verify_schouten_nilradical.py
python3 scripts/verify_schouten_quartic.py
python3 scripts/verify_classical_net_boundaries.py
python3 scripts/verify_cartan_nilpotence.py
python3 scripts/compute_hochschild.py --check-certificate certificates/hochschild_t1_mod1009.json
latexmk papers/nc-mukai-umemura.tex
```

LuaLaTeX・LuaTeX-ja を含む TeX Live / MacTeX と `latexmk` が必要。PDF と SyncTeX は `build/` に生成され、Git では追跡しない。VS Code ではリポジトリ全体を開き、LaTeX Workshop の設定済みレシピを使う。実際の今回の組版状態は [再現手順](docs/reproduction.md) を参照する。

## 他研究との分担

本研究は指数1・種数12の Faenzi 型 AS-regular Z 代数の分類を扱い、MU 三様体とその量子化を主要な基点とする。指数2の次数1・2を扱う `nc-del-pezzo` の研究とは対象を区別する。他研究の未公表の定理を入力にはしていない。全体の入口は [research-hub](https://github.com/uedakazushi/research-hub) であり、詳細な証明と課題は本リポジトリを正本とする。
