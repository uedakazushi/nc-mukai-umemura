# 再現手順と確認範囲

2026-12-05 / v0.10

## 1. 数学・計算の状態

主原稿には UDF の結合性、重み filtration、Zhang twist、最高重み環と E8 中心、局所 Ore 表示、四頂点代数の積と bar 解消、Hochschild 剛性、非零 Cartan 微分、Gerstenhaber 構造、geometric helix と非可換 Fano minifold 性の証明を記載した。Faenzi の MU 固有の同変対角解消と自然な合成写像を用いて、計算する有限次元代数を幾何学的に同定した。

分類について、以下の証明を主稿へ統合した。一次資料の適用仮定と論理を独立に点検した。

- 全 Faenzi 型 AS-regular Z 代数の同型類と、四頂点3RI代数の同型類の全単射。BP/ELO/HIO の一般理論の適用と、数値型・有限性条件を明記。
- I8 の scheme/stack 記述、有限 thread の自動 Koszul 解消、四階 tensor、incidence 条件だけでは AS にならない反例。
- Keller/LVdB/VdB/Yekutieli の高次構造・量子化比較、Hilbert slice、指定した低次同型の持上げ、LPT の分類と excellent completion による MU の被約形式 hull。full hull の非被約性、法則空間と I8 の軌道因子も証明。
- 第一関係の明示 net、判別式、symmetrizer、固定第一関係の completion の局所一意性、対称化可能な29次元 locus と可換枝の局所同定。

さらに、28×28のκ／3-Kronecker Homによる全completionの表示、92次元の非AS既約成分、MUのトーラス同変開chartの全分類、apolar二次生成判定と古典的境界例を統合した。相対Schouten写像の法方向微分を非零Cartan積と比較し、punctured可換枝の長さ4のsquare-zero構造と、原点のnilradicalの指数3を証明した。flag模型、scheme上のdeterminantal条件、MCの二次係数への非依存性、Nakayamaへの移行を独立に点検した。

最初の逆 Serre 条件の十六ブロックの複体を構成し、末端ブロックのExt1・Ext2をSchur性と固定第一関係の相対接空間に同定した。末端二行列の階数(48,50)だけで定まるWについて、有限開軌道・準有限非分岐商・各Rごとの有限判定段数の存在を独立監査した。MU第一関係の全AS completion の一意性は、SL2作用の持上げと五つの表現型の手証明による。別の整数fusion225組の計算も一致した。

非零Jordanian第一関係の全AS completionも相対逆twistで一軌道と決定した。通常Schur性のtrace分裂、作用素付き接空間の次元49+dim(Q^Ga)、Ga liftの一意性と正則性を独立点検した。一般次元の候補空間同型と量子化直線上のA1×PGL7の自明化も主稿に証明した。さらに古典的netの復元をBKMの一次資料・有限BBW表から点検し、S29の明示的大域座標と幾何的有限認識を記載した。

対称netの全Betti表をKoszul複体とsymmetrizerから決定し、密度によるℓ2rank上界とcanonical completionの非空開を証明した。determinant lineを残した束条件付き双対同定も独立点検した。Schurで全巡回四次条件を通る非AS例は、別基底・別のTor代表・別の商による独立検算を行った。88次元Frobenius双対の全高次消滅と非Koszul性は本文の証明による。さらに奇数交代netのθ安定性、射影的MU rank locusの全Borel固定点分類を証明・独立点検した。MU点の局所環CとBorel固定点定理から射影的MU fiberはSpec Cである。指定した古典側開集合のcanonical安定AS切断とproper性を合わせ、MUを含む開集合での全半安定completion一意性も得る。全AS半安定性は未証明である。

束の有限判定はpolar cubicと積分条件による手証明を本文へ記載し、独立担当も三つのrank分岐を確認した。P6とrank≤2の二障害の独立例、およびMUの通過を `verify_apolar_bundle_gate.py` でQ上に検算した。Faenzi比較はČech二次extensionとSerre双対性、追加障害はderived Sym²のhypercohomologyで証明し、次数・符号・determinant lineを独立点検した。束条件だけでAS性を認識するものではない。さらにpencil積の階数34からTorの全射性・定階数6を証明し、等方三様体が滑らかな範囲では幾何的threadとの積を保つ同定まで得た。Hilbert–Burchの全点/族への適用、KVとBKMの仮定、Noginの共通I_p^aの解消とPolishchukの一意性、自然なHomとq,βの積の一致を独立監査した。追加BBW/RRは有理数上で再実行した。

既知の復元・量子化定理そのものを本研究の新規成果として扱わない。全域の軌道の網羅、一様な有限 AS 判定、full hull の残るμ次数2,3,4の係数の同値類、Pym の切断環との有限パラメーター比較、Noether 性は確認していない。MU 点の被約形式成分の総数は二つと決定したが、全域の成分総数は未決定である。

独立した複数の AI による論理点検を行ったが、人手の全体確認、査読、形式証明器による検証は未実施である。包括的な先行性確認も未完了であり、既知の構成と新規成果候補は文献比較ノートで区別する。

Python 3、NumPy、SymPy を使用する。浮動小数点計算は用いない。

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

`verify_classification.py` は `compute_hochschild.py` の有理数上の積から二点の関係核・canonical tensor・接写像・軌道写像を作る。このコードは前段階で最終版の exit 0 を確認済みであり、今回は変更していない。浮動小数点近似による判定はない。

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

以下は現行コードに対して確認済みの結果である。v0.10では構造参照検査、pencil積の固定minorと普遍退化恒等式、Borel固定因子の五・六次元全排除、七次元の全interval列挙・全非canonical型の排除証明書と幾何的threadのBBW/RRを実行した。変更のない既存計算については、それまでの最終コードのexit 0確認を保持し、全件を今回再実行したとはしない。

| コード | 確認結果と証明への使い方 |
| --- | --- |
| `verify_petri_defect.py` | Schur性のEuler制限、Hom上界とPetri不等式から三組(a,b,r)のみを整数全列挙。候補の存在は認定しない。 |
| `verify_borel_boundary.py --max-dim 7` | 重み0..2n−1の全interval、Schur/Hom/強いHall必要条件を列挙。型数1,1,1,4,17,55,373。端点別の候補索引で全列挙を短縮し、n≤6の型と順序は既存列挙と一致。小次元の開軌道witnessもQ上で確認。 |
| `verify_borel_small_factors.py` | 全17/55型を再生成し、普遍支持不等式・開軌道・多項式End・Schur補行列のminor idealから、安定なn=5,6でκrank≥16,18を厳密検算。 |
| `verify_pencil_product.py` | nilpotent pencilのannihilator積rank34、固定34次minor=−1、余核関係、普遍Frobenius対det=1、重み付き退化をQ上の恒等式で確認。一般pencilからの退化・Torへの帰結は本文の証明による。 |
| `verify_borel_seven.py` | 全373型から普遍支持で59、開軌道13・多項式End29・I5三型・I3+I3二型を排除。11型でSchur補行列の5-minorを再生成しgcd=1を確認、余次元と軌道次元から8型を排除。双対2型のgauge正規化と非零minor、最後の86型の零係数二枝と非零枝をすべて検査し、非canonicalな残存型は空。証明書は `certificates/borel_seven.json`。全373型の列挙を別実行した出力で最終証明書も再検算した。 |
| `verify_geometric_thread_bbw.py` | U*⊗U*とその−1 twistの全20partitionのBBW項、E_XのChern character、Euler行列、χ(E_X*)=8、ξ⁴=8を厳密確認。幾何的完全性とfullnessは原稿の証明による。 |
| `verify_apolar_bundle_gate.py` | MUはP6=5かつrank≤2なし。rank2例はP6=−1かつL(e0)rank5。polar例はP6=0・rank≤2なし・L(p)rank5。3chartのGröbner基底とpolar空間次元もQ上で確認。一般定理は本文の証明による。 |
| `verify_completion_obstruction.py` | 両第一netでκの二ブロックrank8,12、C-support4。Q上の接写像rank38からI8接次元92・固定R接次元60、GL7軌道41。flag模型の次元92は本文の幾何学的証明と組み合わせる。 |
| `verify_inverse_serre.py` | 全十六ブロックでQ上のd²=0を確認。MU/Jordanianはmod1009の階数下界と複体の上界の一致からExt次元(0,0,0,1223)。既存の非AS completionはQ上の消去で(0,162,941,2002)。一般の全反復の検査ではない。 |
| `verify_sl2_completions.py` | 7次元SL2表現15種の225組にEuler指標のSchur必要条件を課すと(V6,V6)だけ。整数算術のみ。本文の手証明を独立に検算。 |
| `verify_defect_one.py` | 整数行列の独立入力から一因子(4,3,7,8)、隣接支持(4,14,4,14)、全三次overlap(8,4,3,7)、四次(1,1,1,5)、末端Ext(0,4,10,20)を確認。四次まで通る反例ではない。 |
| `verify_ga_completions.py --repo-root .` | 七次元 Jordan 型225組から必要条件で113組、自己準同型複体の Jordan 埋込み条件で103組へ絞る。第一関係R1のtracefree安定化次元1、A=J4・B=J3、生成元 −log(1−E)/2 をQ上で確認。候補の実現性・W・ASの判定ではない。 |
| `verify_jordanian_untwist.py` | 既知積のtwist恒等式をQ上で確認。異なるJordan型と双対数行列で作用素変換・三重tensor・exp/logの逆関係を検算。作用素変形の冪零指数増加とtracefree非保存も確認。通常Schur・剛性の保存は本文の普遍証明による。 |
| `verify_regular_jordanian.py` | 19変数のGa同変表示、七変数標準形、定数20minor=820125/256、rank20 idealの六つの逐次一次式、残余gaugeの推移性と既知Jordanian積との一致をQ上で確認。全Jordan型の排除は相対逆twistの別証明による。 |
| `verify_ga_schur.py` | 型(4,3)/(3,3,1)の非正則Ga同変Schur例をQ上で検査し、surjective rank7、End複体rank97、κ rank26を確認。I8に入らない。任意のオプション `--scan` は103型の指定三specializationで47型のSchur witnessをmod1009で証明し、56型は未判定。非Schur性の排除計算ではない。 |
| `verify_apolar_completion.py` | 30係数のKoszul/symmetrizer恒等式、MU・Schur非AS境界・非二次生成境界・s=3対角netの全Tor表を検算。境界の全一因子・pair・三次・四次をQで消去し(4,3,7,8),(4,14,4,14),(8,4,3,7),(1,1,1,1)を確認。末端rank(1,48,36)、MUは(1,48,50)。Tor netの共通radical3、点wise syzygy rank5、行列Hilbert恒等式と半安定性の14×14minor証明書det=−1984も厳密検算。Frobenius・非Koszul性は本文の証明と合わせる。 |
| `verify_mu_git_fixed.py` | 小次元のSL2 Schur必要型を整数fusionで列挙。n=2,3,4,5の既約型κはQ上可逆、V2⊕V0型のdetκ=36000000 a^8b^4c^4、MUはrank20。全SL2固定polystable点の分類は本文の幾何・安定性証明と合わせる。Borel固定点や境界全体の検査ではない。 |
| `verify_extension_obstruction.py` | 既存defect一例の因子でκrank10,10、coboundary rank21、connecting map rank3をQで検査。Hom(V,U)=3から全上三角extensionが非Schurとなる。一般の不安定候補は排除しない。 |
| `verify_classical_bbw.py` | 3×3 boxの20partition、Cauchy–Pieri展開、Bott列を整数で全列挙し、五つのbundle twistの非零cohomology表を確認。Mukai束とnetの復元は一次資料を用いる本文の幾何的証明と合わせる。 |
| `verify_torus_boundary.py` | MU第一関係の別のconcise非AS境界で、指定した非スカラー自己準同型と四次overlap次元4をQ上で確認。他の巡回overlapのmod1009出力だけから標数零の値を主張しない。 |
| `verify_schouten_module.py` | μ次数1～5・π次数2の整数行列の最大階数、独立minor積96,630,609,284,400 mod1009。任意の高次係数への適用は本文のfiltered証明による。 |
| `verify_schouten_nilradical.py` | 六つの追加rank。欠損する(μ,π)=(2,3)はQ上で294、他はmod1009の最大階数証明。長さと接錐は本文の証明と組み合わせる。 |
| `verify_schouten_quartic.py` | 二つのtransvectant恒等式を各225係数の有理数計算で確認し、独立minorの整数行列式4999151930572800を計算。gauge商と形式環非同型はノートの内在的二次関係・完全可約性の証明による。実際のMU係数を計算していない。 |
| `verify_torus_completion.py` | 正規化の13辺が木であること、定数のcorank-bound minors、八determinantのidealがMU一点のmaximal idealになることをQ上で確認。任意のトーラス型は扱わない。 |
| `verify_classical_net_boundaries.py` | 対称例のsymmetrizer次元1、apolar cubic rank19。交代例の六例外点でrank6、Jacobian rank8、Hessian det−4をQ上で確認。全非零parameterのrank6は四つのminorと本文の有限ケース分けによる。 |
| `verify_cartan_nilpotence.py` | 1155×1755整数Cartan行列のrank1155 mod1009、選んだminorの独立determinant再計算411。標数零の全射性と本文のNakayamaからN³=0。N²≠0は225−117の証明による。 |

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

**組版確認の状態：** 2026-12-05に現行v0.10をLuaLaTeX・latexmkで組版し、130頁のPDFとSyncTeXを生成した。最終ログに未解決の参照・引用、LaTeX warning、overfull/underfull、missing characterはない。初稿128頁の全頁一覧と幾何的thread・Borel排除を含む主要18頁を独立担当が視認した。最終130頁では要旨・序論・scopeと最後のBorel排除・射影的fiber・伝播系を含む変更9頁を独立担当が拡大して視認し、親担当も伝播系の頁を確認した。48文献entry、44引用entry、299ラベルについて未解決の引用・参照はなく、Markdownの相対リンク94箇所にも欠落はない。VS Codeの設定とレシピ相当コマンドは確認済み、UIの操作は未実施。

## 3. 保存と再開可能性

コード、証明書、文献、主稿、研究ノート、研究方針、ビルド・エディタ設定を GitHub の `main` に通常コミットで保存する。PDF・中間生成物・キャッシュ・外部論文PDFは追跡しない。GitHub Actions は追加・起動しない。

正本への反映と research-hub 更新は別々に確認する。保存された版の識別は Git のコミットで行い、過去版対応表や作業ログを現行一式に蓄積しない。
