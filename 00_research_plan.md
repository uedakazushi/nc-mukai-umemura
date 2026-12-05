# 種数12型 AS-regular Z 代数：現行研究方針

2026-12-05 / v0.17

## 1. 最優先目標と完全分類の達成基準

**Faenzi/genus 12 型の AS-regular Z 代数を全分類する。** Mukai–Umemura（MU）の近傍、Jordanian 量子化、可換三様体から構成できる対象に分類範囲を限定しない。

基礎体は C。正向き局所有限 Z 代数に、両側大域次元4、両側 AS-Gorenstein index4、各頂点単純の有限生成射影による有限最小分解、Faenzi 四項 thread の全 Hilbert 型を課す。まず整数添字を保つ同型類を分類する。正確な定義と Euler 行列 G は主稿 `cls:as-type`。Noether 性、添字の平行移動・mutation・導来同値でさらに割る分類は追加問題とする。

完全分類の達成には、全対象を覆う構成データ、AS 性の必要十分条件、同型判定、全成分とその交差、他の対象が存在しないことの証明が必要である。有限型空間への還元、MU の形式二枝、既知族内の一意性だけでは達成としない。被約対象の分類と非被約モジュライ構造も区別する。

## 2. 再開時に読む資料

本書 → [AGENTS.md](AGENTS.md) → [研究ノート](notes/research_notes.md) の順に読む。主稿は本文を持つ日本語 LuaLaTeX の [papers/nc-mukai-umemura.tex](papers/nc-mukai-umemura.tex)。

| 資料 | 役割 |
| --- | --- |
| [主稿](papers/nc-mukai-umemura.tex) 第I部 | 全域復元、incidence、逆 Serre 条件、有限候補、Petri 制限 |
| 主稿 第II部 | 固定関係式の両側の分類、対称 net の幾何、射影的候補空間 |
| 主稿 第III部 | 量子化・剛性・MU 局所環・中心。分類の入力として保持 |
| [研究ノート](notes/research_notes.md) | 主張と証明の索引、本文外の障害・着想・再開先 |
| [extension 問題](notes/completion_extensions.md) | 不安定候補の三型、端因子と拡大写像の検査 |
| [apolar 幾何](notes/apolar_geometry.md) | canonical completion と束・三様体の比較 |
| [文献比較](notes/literature.md)・[書誌](papers/references.bib) | 一次資料の適用範囲、新規性の未確認点 |
| [再現手順](docs/reproduction.md) | 各計算の役割・依存、実際の検証範囲、組版方法 |

正本は [main](https://github.com/uedakazushi/nc-mukai-umemura)。公開リポジトリ段階であり、外部公表・投稿を実施したとは扱わない。詳細な証明・todo は本 repo、概要と他研究との関係は [research-hub](https://github.com/uedakazushi/research-hub) に置く。

## 3. 分類の現在地

| 到達点 | 証明の所在と限界 |
| --- | --- |
| 全対象の有限表示 | `cls:global-bijection`, `cla:incidence`。全ASを四頂点3RI代数とincidence I8へ移す。有限threadのKoszul性と全逆Serre反復は別条件。 |
| 両端の有限候補 | `rec:terminal-gate`, `rec:initial-schur-tangent`。末端階数(48,50)、始点階数(15,17)からSchur性・固定関係での剛性。両方向の商は準有限・非分岐。全AS第一netは自動的に半安定。 |
| 滑らかな古典側の完全な認識 | `rev:rigid-geometric-recognition`–`rev:classical-finite-as-gate`。全smooth定階数6の第二netで、始点Ext²(I0,P0)=0 ⇔ 三項複体の剛性 ⇔ 全点中央完全性 ⇔ 幾何的第一関係 ⇔ AS。全AS completionは一意。 |
| 古典側の族・第一netの安定性 | `rev:constant-beta-family-isomorphism`, `rev:smooth-first-stable`。始点商Q_in×T≅Tは任意base change込み。半安定rankκ≤20候補は全て安定なので、AS判定は単一Petri rank17となる。全射影rank locusの非AS成分は別。 |
| 既知族全体の開性 | `loc:nonmu-classical-open`, `loc:known-locus-open`。非MU古典点でI8_redは滑らか77次元で、全点が古典ASとなる実開近傍を持つ。全古典族とJordanian軌道の和KはI8の開集合。全I8の被約性は主張しない。 |
| 完全分類の閉残余への帰着 | `loc:residual-generic-reduction`。Y=W_in∩W、R=Y\K。全既知族での網羅は、Rの有限個の成分の幾何的一般点が全て非ASであることと同値。成立すれば一つの有限逆Serre段で全排除できる。一般点の判定・成分の同定は未完了。 |
| 非定階数六の小さい分割 | `sep:rank-eight-normal-form`–`sep:small-partitions-excluded`。det βがsmooth septicなら安定二次因子のκrank≥8。等号では両巡回標準形を持ち、一次因子との階数保存拡大は両方向で零。1⁴とSchurな2+1+1を全排除。2+2、3+1、安定N4は残る。 |
| Jordanian境界の制限 | `loc:jordanian-boundary-symmetry`。境界AS点はdim HH¹≥2。両端Schurならstabilizer→PGL(B)が単射なので、滑らかな第一四次・第二七次判別曲線の点はこの境界に入らない。高対称ASの全分類は未証明。 |
| MU/Jordanianの固定関係分類 | `mug:global-uniqueness`, `juc:uniqueness`, `rev:quantization-line`。同変性なしで両第一fiberは一意、逆向き量子化直線は全schemeとしてA1。MUの実Zariski近傍と逆向き閉像も認識。 |
| 特異な古典境界と障害例 | `cnb:singular-conormal-rank`, `cnb:degenerate-hessian`。conormal次元1・局所hypersurface性を証明したが、Hessian rank3の例がある。特異点を通るsmooth Cartier K3は存在せず、滑らかな場合の証明をそのまま延長できない。 |
| 有効な補助結果 | canonical束境界D6/D2の全排除、D3/D4のscheme認識、滑らかな第一quarticと端因子、MUのfull hull・4-jet・nilradical、Jordanian剛性・degree22 minifold・E8中心を保持する。詳細な証明索引は研究ノート§2。 |
| 全域の有限認識 | `rec:constructibility-equivalence`。全AS locusの構成可能性・開性・一様有限判定は同値だが、全域での成立と有効段数は未証明。候補数の一様上界と判定段数を区別する。 |

本文にある証明、今回のAI論理点検、実行した厳密計算は [再現手順](docs/reproduction.md) で区別する。形式証明器、人手による全体監査、先行性の最終確認は未了。完全分類はまだ完成していない。

## 4. 完全分類への現在の最短経路

### A. 既知開集合を除き、閉残余の一般点を調べる

研究の主対象は **Y=W_in∩W の閉部分 R=Y\K** とする。Kは滑らかな古典族と非零Jordanian軌道の和であり、開性を証明した。Rには既知成分の境界と、Kを避ける追加成分の両方が含まれる。この有限型閉部分の各既約成分について、幾何学的一般点を調べる。

各一般点が非ASなら、それぞれある有限の逆Serre検査で失敗する。その検査は開条件なので、一般点を含まない既約成分上では全点で失敗する。有限個の失敗段の最大値でR全体を排除でき、網羅性と一様有限判定を同時に得る。これは条件付きの還元であり、Rの成分や一般点の非AS性を既に求めたという意味ではない。

このため先に逆Serre反復を際限なく増やすことや、全逆向き射影rank locusの余分な非AS成分を全分類することは優先しない。第一netの半安定性が全ASで自動的なので、逆向き射影空間を受け皿に使いながら、両端gateを保持して残余を層別化する。connectednessやproper性だけから既知族の網羅を推論しない。

### B. 第二netの幾何に応じて残余を分ける

滑らかな定階数6の第二netは解決した入力である。K3切断上の剛性から全点完全性が従い、全ASは幾何的第一関係になる。この範囲の追加安定候補の点別列挙を続ける必要はない。

**特異な定階数6**では、厳密半安定型2+2と3+1、安定N4が残る。2+2の拡大写像μは4→16、3+1は三次元因子rank≤14を要求する。conormal次元1・固定二平面支持核の次元≤2を入力とし、Picard格子・因子性と剛性を比較する。Hessian非退化を仮定しない。K3上のPicard数1と、全点をsmooth K3で検査する二段階は特異境界では使えない。

**可逆成分を持つβ**では、滑らかな判別七次曲線の部分から始める。β=(I,X,X²+uℓ)という巡回標準形と拡大消滅でSchurな2+1+1型を排除した。次は2+2、3+1、安定N4の始点剛性を調べる。一般のsmooth septicは次数14のacyclic直線束で表示できる。実際に射影fiberには二次元の非AS polystable族があり、指定点はκrank20・Petri rank17でもEnd次元3である。rank条件だけから判別曲線の特異性を求める方法は使えない。

**det β≡0で階数が落ちるβ**も独立の残余として保持する。可逆成分ありなら半安定、全点rank6なら安定なので、不安定な第二netはこの範囲だけである。端因子D3/D4、中央m≤2、connecting map μと末端Petriを併用する。第二netのAS⇒半安定は有力な補助命題だが、分類の必須前提には置かない。

### C. 既知成分の境界と必要条件を混同しない

Jordanian境界のAS点はHH¹次元≥2なので、有限の導分方程式とPGL3の正次元部分群を使う。「この型の高対称ASはMUだけ」を証明できればJordanian境界の分類は閉じるが、この補題自体は未証明である。

第一netの対称化、標準Betti型s=t=0、canonical性、束条件、Xの滑らかさは別の条件である。canonical exact-rank locusのD6/D2排除は同じ第一netの別completionを排除しない。det Nがsmooth quarticなら(C,L)、deg L=2、H*(L)=0で表され、対称化はL²=ω_Cに相当するが、ASがtheta条件を強制するかは残る。既知Jordanianの七次判別式は直線と三conicの積であり、全非古典ASにこの形を課す根拠はまだない。

## 5. 着手順と達成の判定

1. **閉残余の層別化と一般点。** Yの両端gateを保ち、βのrank・判別曲線・第一netの安定因子型でRを分ける。まずsmooth septicの2+2、3+1、安定N4で剛性障害を求める。全Rの既約分解・一般点の表示は未実行であり、部分stratumの排除を全分類としない。
2. **Jordanian境界の高対称候補。** HH¹≥2とstabilizer⊂PGL(B)を入口に、有限の導分方程式を解く。滑らかな第一quartic・第二septicの候補は境界外なので、特異・非被約判別曲線を優先する。
3. **特異な古典境界。** Xの特異型・Picard群・Weil因子群を確定し、2+2のμ、3+1の低階数因子、安定N4の束複体を検査する。canonicalだけでなく全AS候補の排除または構成が達成基準。
4. **網羅性と有限認識。** 各閉残余成分の一般点で失敗するSerre段を得た場合は、成分全体へ伝播して `loc:residual-generic-reduction` を使う。新しい一般AS点が出た場合はその族・同型判定を構成し、既知開集合の更新を検討する。
5. **証明・先行性の監査。** 新しいK3認識、古典開性、巡回拡大消滅、境界制限を一次資料と独立点検にかける。full hullの残る係数、qgrとtilting、Serre環と中心の比較は保持しつつ、全被覆・排除より優先しない。

## 6. 研究一般の原則と保存許可

以下は上の研究固有の計画とは別の一般運用である。

- 数学的重要性、新規性、理解の深化、応用可能性、正確性、実現可能性から研究価値を最大化する。方針変更では現在の理由と元の目標の解決部分・残存部分を簡潔に説明し、履歴を蓄積しない。
- 証明済み、追加仮定付き、証明未完成、予想、計算的観察を区別する。仮定・依存結果・証明所在・未解決箇所を明記する。本文の証明、今回の論理点検、実行計算、形式証明器、新規性確認は別の状態である。
- 重要な文献は一次資料で確認し、定理番号・仮定・書誌情報を保持する。既知結果と本研究の貢献を Introduction で比較し、新規性未確認は明記する。他研究の結果も出典・版・仮定を明示する。
- 日本語 LuaLaTeX の主原稿 papers/nc-mukai-umemura.tex を維持し、研究成果を理解しやすい順序に統合する。独立稿を作る際は役割を README と本書に記す。未完成部分を完成と表示しない。
- ノートは現時点で有効な着想・計算・反例・方法の障害・文献比較を整理し、会話・作業日誌・解決済みtodo・過去版を蓄積しない。有用な証明・再現資産は軽量化を理由に削除しない。
- 現行一式だけから再開できるよう、方針・ノート・原稿・必要最小限のコード・入力・証明書・文献・再現手順を保持する。旧ZIP・バックアップ・重複稿・大量の再生成可能出力は収録しない。Gitの履歴改変は行わない。
- GitHub main が正本であり、通常コミットと main への反映は追加承諾なしで行う。長時間作業では15〜30分を目安に区切りよく保存する。並行変更を保持し、force push と GitHub Actions の追加・起動はしない。
- Library への定常的な二重保存・ZIP作成は不要。push失敗時の緊急保存または明示依頼時に使い、既存Libraryファイルを無断削除しない。GitHub管理前の研究では区切りごとに現行bundleを保存する一般原則を、本研究のGitHub段階と区別する。
- 主要文書に日付・版を付け、現行内容へ整理する。LuaLaTeX・latexmk・VS Code の設定、PDF/SyncTeX 出力先、参照・引用を整合させる。PDF・中間生成物はGitで追跡しない。
- 研究の区切りでは先に本repoの原稿・ノート・方針・READMEを保存し、その内容に基づき research-hub の到達点・確実性・核心・次の一手・依存・正本・再開先・実確認日を更新する。他研究と並行変更を保持し、対象repo保存とhub更新の成功を別々に確認する。実質的変化なしの日付だけの更新は不要。
- 公開範囲を維持し、アクセス権・著者・共同研究者・投稿や外部公表を推測しない。生成、検証、計算、組版、GitHub反映、Library保存、hub更新は実際に確認した範囲だけ報告する。
