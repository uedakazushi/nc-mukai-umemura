# 種数12型 AS-regular Z 代数：現行研究方針

2026-12-05 / v0.12

## 1. 最優先目標と完全分類の達成基準

**Faenzi/genus 12 型の AS-regular Z 代数を全分類する。** Mukai–Umemura（MU）の近傍、Jordanian 量子化、可換三様体から構成できる対象に分類範囲を限定しない。

基礎体は C。正向き局所有限 Z 代数に、両側大域次元4、両側 AS-Gorenstein index4、各頂点単純の有限生成射影による有限最小分解、Faenzi 四項 thread の全 Hilbert 型を課す。まず整数添字を保つ同型類を分類する。正確な定義と Euler 行列 G は主稿 `cls:as-type`。Noether 性、添字の平行移動・mutation・導来同値でさらに割る分類は追加問題とする。

完全分類の達成には、全対象を覆う構成データ、AS 性の必要十分条件、同型判定、全成分とその交差、他の対象が存在しないことの証明が必要である。有限型空間への還元、MU の形式二枝、既知族内の一意性だけでは達成としない。被約対象の分類と非被約モジュライ構造も区別する。

## 2. 再開時に読む資料

本書 → [AGENTS.md](AGENTS.md) → [研究ノート](notes/research_notes.md) の順に読む。主稿は本文を持つ日本語 LuaLaTeX の [papers/nc-mukai-umemura.tex](papers/nc-mukai-umemura.tex)。

| 資料 | 役割 |
| --- | --- |
| [主稿](papers/nc-mukai-umemura.tex) 第I部 | 全域復元、incidence、逆 Serre 条件、有限候補、Petri 制限 |
| 主稿 第II部 | 第一関係ごとの分類、対称 net の幾何、射影的 completion |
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
| 全対象の有限 thread への復元 | `cls:global-bijection`。四頂点3RI代数との同型類上の全単射。BP/ELO/HIO の既知理論の適用。 |
| 全候補を記述する I8 | `cla:incidence`。関係の次元 (4,14)、三次 overlap の次元8。有限 thread は Koszul だが無限 AS 条件は別。 |
| 小さい末端検査 W | `rec:terminal-gate`。二行列の階数 (48,50) が Schur 性・固定第一関係での剛性を与える。AS⊂U1⊂W。 |
| 候補の有限性と一様な候補数上界 | `rec:finite-completions`, `rec:uniform-candidate-count`。Q=W/PGL7 は第一 Grassmann 上で準有限・非分岐。各 fiber の候補数は一様有界。判定段数の一様上界とは異なる。 |
| 固定第二関係の有限候補 | `rec:initial-schur-tangent`, `rec:finite-first-relations`。始点ブロック(1,16,32,64)の階数(15,17)で第一netもSchur・相対剛的。PGL4商は第二Grassmann上で準有限・非分岐。対称性・滑らかさは不要。第一netは自動的にθ半安定（`rec:first-net-semistable`）。 |
| 一様有限判定の正確な条件 | `rec:constructibility-equivalence`。全幾何学的点の AS locus が構成可能 ⇔ 開 ⇔ ある有限段階 Q_N と一致。成立自体と有効上界は未証明。 |
| MU/Jordanian の固定第一関係 | `mug:global-uniqueness`, `juc:uniqueness`。同変性を仮定せず各一同型類。両 fiber では W=AS。 |
| 古典側の構成 | `apo:betti`, `apo:finite-bundle-gate`, `geo:canonical-AS`。標準 Betti 型上で束条件を有限認識。束条件と等方三様体の滑らかさから canonical AS completion を構成。 |
| canonical 束境界の全排除 | `apo:pfaffian-non-as`, `apo:d2-non-as`, `apo:canonical-bundle-necessary`。s=t=0・canonical exact-rank locusではD6の全点で末端Ext²≥3、D2の全点で≥1。canonical AS⇒束条件。同じ第一関係の別completionを排除しない。 |
| 射影的 MU fiber と伝播 | `bfb:projective-mu`, `cpp:classical-open-uniqueness`。半安定 MU fiber は Spec C。MU を含む古典側開集合では半安定 completion は canonical。第二 net の全 AS 半安定性は未解決。 |
| 不安定候補の端因子 | MUのD3は既知Jacobian二重twisted cubic、D4は点評価によりMU三様体そのもの（`ep:four-point-recognition`）。認識は古典開へ伝播し、(4,3)/(3,4)型のSchur拡大を排除（`ep:four-classical-open`）。 |
| 滑らかな第一判別曲線 | `ptd:smooth-quartic-endpoint`。対称性を仮定せずD3(N)をdet Nの四次曲線とscheme同定。対称化は非有効線束Lのtheta条件L²=ωと同値（既知Beauville理論）。ASがtheta条件を強制するかは未解決。 |
| 第二netによる不安定候補の制限 | `cpp:corank-one-semistable`, `cpp:unstable-rank-drop`。可逆成分ありなら半安定、全点rank6なら安定。従って不安定候補はdet β≡0かつrank≤5への落ち込みを持つ。 |
| 有限条件の限界 | `cmp:non-as-component` の92次元非AS成分、`apo:frobenius-not-koszul` の88次元 Frobenius・非Koszul例。これらは特定の候補・条件を排除し、同じ第一関係の全completionを排除する定理ではない。 |
| MU の局所構造と既知量子化 | 被約 hull は9次元可換枝と2次元冪零錐。full hull の nilradical 指数3、平方長699、4-jet 還元。非零 Jordanian は HH=(1,1,0,4) で剛的。degree22 minifold・E8中心の有効な証明と証明書も保持。 |

上表の「証明の所在」は本文に証明があることを示す。今回の論理点検・計算の実行・形式証明器による確認・先行性の最終確認は [再現手順](docs/reproduction.md) で別々に記す。形式証明器、人手による全体監査、先行性の最終確認は未了。

## 4. 最短経路の再評価

### A. 一様判定段数の探索を分類の前提にしない

最も直接的な目標は、準有限な候補商 Q の中で AS locus の像を、有限個の代数族と排除条件によって決めることである。有限表示の代数族で AS locus 全体を覆えれば、Chevalley と `rec:constructibility-equivalence` により一様な有限判定段数の存在は後から従う。先に際限なく逆 Serre 反復の段数を増やす必要はない。

候補数が一様有界でも段数は一様とは限らない。第一関係を一点固定した計算や、連続した二段での検査結果の一致を、全次数の停止証明として使わない。MU に接続しない成分を排除する仕事を優先する。

### B. 半安定 completion の既存分類を、全 AS 分類へ接続する

現在の有力な橋は **AS completion の第二 net の θ 半安定性**である。証明できれば、既存の射影的 MU fiber と proper 性の議論から、指定された古典側開集合の全 AS completion 一意性が得られる。

不安定な W 点の正 defect 部分表現は (3,2),(4,3),(5,4) に限られる。第二netに可逆な成分がある場合は半安定であり、全点rank6の場合は交代性なしで安定と証明した。従って検査すべき不安定候補は **det β≡0 かつどこかでrank≤5** の閉条件に入る。

MUのD4を点評価の三様体としてscheme認識し、proper性とsourceの平坦性によってMUを含む古典側開集合へ同定を伝播した。この範囲では任意の(4,3)/(3,4)安定端因子間に非零Homがあるため、それらの拡大はSchurでない。残る不安定W候補は、安定な(3,2)部分表現または(2,3)商を持つ場合である。第一判別曲線が滑らかなら、前者の全端因子schemeはその四次曲線と一致する。MUでは二重twisted cubicとなる。これらを拡大class・中央m≤2・Petri単射性と同時に扱う。[extensionノート](notes/completion_extensions.md)を詳細の正本とする。

### C. 対称 net の十分条件を、仮定を分けて必要条件へ近づける

対称化可能性、標準 Betti 型 s=t=0、canonical 構成が定義されること、束条件、等方三様体の滑らかさ、同じ第一関係での他 completion の不存在は別の命題である。現在の束条件・滑らかさからの構成を、これら全部の必要性へ読み替えない。

s=t=0かつcanonical exact-rank locusでは、束条件の二境界D6・D2の全点を排除した。D6は末端Ext²≥3、D2は≥1である。両方とも支配的六変数族の関数体上のPetri核を構成し、既約性と小行列式の閉条件で全点へ延長する。従ってこの範囲では **canonical AS⇒束条件** が必要となった。

ここで次に調べるべきものは、同じ境界の標本追加ではなく、等方三様体の滑らかさの必要性、s,tの不良、別completionの有無である。束条件＋滑らかさ⇒canonical ASは既に証明済みなので、特異な等方三様体のときに幾何的比較のどの部分が残るかを確定し、必要性の残る一段を狙う。

### D. 非対称側と追加成分を見落とさない

MU/Jordanian の二つの第一関係軌道の分類は完了している。次は Q→Gr(4,12) の像、特に対称化不可能で Jordanian 軌道にも入らない第一関係を調べる。可換族と既知の剛的非可換軌道が全対象を尽くすことは予想的な候補であり、全分類定理ではない。滑らかなdet Nの範囲では、一般の第一netを(C,L)、deg L=2・H*(L)=0で表し、対称化可能性をL²=ω_Cという具体的な条件へ移した。ただし非thetaの場合にもD3(N)≅Cは非空である。端因子の存在だけではLをthetaへ制限できない。

第二netがconstant rank6なら既知理論で交代化でき、dual-socle quarticを得る。しかしその四次曲線とdet NはScorza対応を介する別対象であり、κrank20の任意のNがcanonicalな対称表示になるという網羅性は未証明。固定βで4×4の第一netを動かす反対向きの有限候補定理を証明した。始点の二行列の階数(15,17)がSchur性・相対剛性を与え、PGL4商は第二Grassmann上で準有限・非分岐である。この小さい候補問題を7×7側と併用する。Jordanianのβ(1,1,1)は可逆であり、全ASにconstant rank6を課すことはできない。

## 5. 着手順と停止基準

1. **残る最小端因子と拡大。** 古典開ではc=4の純粋な両端型を除外できた。D3(N)の曲線表示とその双対を使い、(3,2)部分表現または(2,3)商を持つ候補へμ(e)=0、Hom消滅、中央m≤2、det β≡0・rank-drop、他の逆Serreブロックを順に課す。曲線の認識を新しいW/AS対象の存在と混同しない。
2. **第一関係の像を両向きから認識。** det Nが滑らかな範囲でAS⇒L²=ωを狙う。始点gateによる固定βの有限候補定理と第一netの自動半安定性を入力に、射影的(4,4)GITモジュライのrankκ≤20 locusの余分な点・境界を排除する。まず既知の定階数βからcanonicalな第一net以外が残るかを調べる。第一・第二の四次曲線を無条件に同一視しない。
3. **canonical 必要性と全被覆。** 束境界の排除を入力として、特異な等方三様体、s,tの不良、非canonical completionを検査する。得られた候補族の全幾何学的点での網羅を示した範囲で `rec:algebraic-cover-criterion` を適用する。

4. **分類に必要な局所モジュライ構造。** full hull の実際の2,3,4次係数、qgr と tilting の比較、Serre 環と中心の同定は有効な未解決問題だが、全対象の被覆・排除より優先しない。保存済みの証明・計算・着想は削除しない。
5. **先行性と証明の監査。** Pym §4 Example 4.4 の MU 量子化、Faenzi の同変例外列、BP/ELO/HIO/Grant–Iyama の一般定理は既知の入力。各新しい認識・排除定理の仮定と証明を独立点検し、一次資料との比較を更新する。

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
