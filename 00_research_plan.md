# 種数12型 AS-regular Z 代数：現行研究方針

2026-12-05 / v0.16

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
| 全対象の有限 thread への復元 | `cls:global-bijection`。四頂点3RI代数との同型類上の全単射。BP/ELO/HIO の既知理論の適用。 |
| 全候補を記述する I8 | `cla:incidence`。関係の次元 (4,14)、三次 overlap の次元8。有限 thread は Koszul だが無限 AS 条件は別。 |
| 小さい末端検査 W | `rec:terminal-gate`。二行列の階数 (48,50) が Schur 性・固定第一関係での剛性を与える。AS⊂U1⊂W。 |
| 候補の有限性と一様な候補数上界 | `rec:finite-completions`, `rec:uniform-candidate-count`。Q=W/PGL7 は第一 Grassmann 上で準有限・非分岐。各 fiber の候補数は一様有界。判定段数の一様上界とは異なる。 |
| 固定第二関係の有限候補 | `rec:initial-schur-tangent`, `rec:finite-first-relations`。始点ブロック(1,16,32,64)の階数(15,17)で第一netもSchur・相対剛的。PGL4商は第二Grassmann上で準有限・非分岐。対称性・滑らかさは不要。第一netは自動的にθ半安定（`rec:first-net-semistable`）。 |
| 逆向き射影空間と量子化直線 | `rev:projective-mu`, `rev:quantization-line`。MU/Jordanianの第二netの射影的fiberはSpec C、量子化直線への全scheme引戻しはA1。全AS第一関係は各一同型類。 |
| MUの実際のZariski近傍 | `loc:zariski-known-cover`, `loc:reverse-zariski-image`。I8の開近傍は全幾何学的点が古典またはJordanianでAS。逆向き閉像の完成はR[[102]]、被約成分111/104・交差102・接114。近傍外は未分類。 |
| 滑らかな古典側の第一netの安定性 | `rev:smooth-two-factor-bound`, `rev:three-factor-smooth-bound`, `rev:smooth-first-stable`。二次元因子rankκ≥12、三次元因子≥15により全厳密半安定分割を排除。半安定(4,4)・rankκ≤20なら安定。特異Xでは2+2と3+1が残る。 |
| 滑らかな古典側の全AS一意性と有限判定 | `rev:rigid-geometric-recognition`–`rev:classical-finite-as-gate`。始点Ext²(I0,P0)=0 ⇔ 三項束複体の剛性 ⇔ 全点中央完全性 ⇔ 幾何的第一関係 ⇔ AS。全smooth定階数6 βで一意。半安定候補では単一Petri rank17で判定。 |
| 古典側の始点候補商 | `rev:constant-beta-family-isomorphism`。全smooth定階数6 βの基底T上でQ_in×T≅T。非被約基底へのbase changeも含む。全射影rank locusの余分な非AS成分を排除するものではない。 |
| 一様有限判定の正確な条件 | `rec:constructibility-equivalence`。全幾何学的点の AS locus が構成可能 ⇔ 開 ⇔ ある有限段階 Q_N と一致。成立自体と有効上界は未証明。 |
| MU/Jordanian の固定第一関係 | `mug:global-uniqueness`, `juc:uniqueness`。同変性を仮定せず各一同型類。両 fiber では W=AS。 |
| 古典側の構成 | `geo:canonical-AS`, `rev:constant-beta-existence`。第一関係側の束条件＋滑らかさに加え、全点rank6で等方三様体が滑らかな任意の第二netに幾何的AS completionを構成。全smooth古典的第二netで全AS一意性も証明した。第一関係を固定した一般の別completionはなお別問題。 |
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

### B. 自動半安定な第一 net を用いる逆向き射影空間を優先する

**最優先の経路は、第二 net β を固定し、始点gateを保った候補商の像を、半安定な (4,4) 第一 net の射影的 rankκ≤20 空間の中で分類することである。** 始点gateから第一netはSchurとなり、四次元のEuler不等式だけで半安定性が従う。この射影空間は全AS候補を受け止めるので、第二netのAS⇒半安定を分類の必須前提に置く必要はなくなった。

MUの第二netに対する射影的fiber全体はSpec Cであり、proper性からMU開近傍Ωで相対射が閉埋め込みとなる。量子化族のトーラス作用により、Jordanianの第二netも同じ一点性を持ち、全量子化直線への引戻しは直線そのものとなる。

MUの形式二枝を実際のZariski近傍へ移す問題も解決した。古典77次元族のétale被覆と、PGL2不変なA1横断切片の境界排除により、I8のMU開近傍は全幾何学的点が古典またはJordanianである。逆向き閉像Zの全点もASで、完成はR[[102]]、被約成分111/104、交差102、接114となる。Ωの全βに候補が存在するのではなく、存在locusがこの閉像の支持に一致する。

**滑らかな定階数6の第二netは、全AS一意性と有限判定まで解決した。** 三項複体F_N=[K_N⊗O→R⊗Q→A⊗U*]は、始点のExt²(I0,P0)=0から剛的となる。反標準K3への制限は剛性を保ち、各cohomology sheafも剛的である。Picard数1のK3上では局所自由性とMukai vectorから両端rank2・中央零を強制し、残る有限不良点はそこを通る別のsmooth K3切断で排除する。従って全点でh=hT=2となり、幾何的認識定理を適用できる。

この範囲では **AS ⇔ 始点Ext²(I0,P0)=0 ⇔ 幾何的第一関係** であり、非分岐な始点商も幾何的切断によって基底Tと同型になる。一般のrankκ20候補がすべて幾何的という主張は不要で、剛性を満たさない候補を有限条件で排除できる。半安定候補は既に全て安定なので、判定は32→64のPetri行列のrank17一つとなる。

このため最短経路は、解決したsmooth古典側の点別行列分類から、**特異な等方三様体を持つ定階数6の境界と、定階数6でない第二netの全AS像**へ移る。conormal条件単独では4×3核空間の次元和≤4は従わず、安定Hankel netによる厳密な障害例を得た。実際のκ核では固定二平面支持の次元を2以下に抑えられるが、全域認識を閉じた入力はK3上の剛性である。この障害と補題はapolar幾何ノートに保持する。

定階数6の外では、β=(I,D,D²+uvᵗ)に滑らかな判別七次曲線を持たせ、固定βの射影fiberに二次元の非AS polystable点族を構成した。指定の一点ではκrank20・Petri rank17でもEnd(N)は三次元である。従って射影rank locusやPetri階数だけからdet βの特異性を結論することはできず、始点gateを保持することが短縮の要点となる。既知Jordanianの七次判別式は直線と三つのconicの積であり、軌道の識別に使えるが、全非古典ASでの必要性は未証明。入力と再現はextensionノート§11に置く。

特異なX_βでは、従来の2+2型の4→16拡大写像μと3+1型のrank≤14因子が引き続き問題となる。K3のPicard数1を無条件に仮定せず、conormal次元1・局所hypersurface性は証明したが、Hessian rank3の反例もある。特異点の高次型・因子性・切断のPicard格子を先に確定する。MU近傍外の一般βの追加AS成分は独立した残存部分である。

第二netの不安定候補を除外する従来の方法も補助経路として保持する。可逆成分があれば半安定、全点rank6なら交代性なしで安定なので、不安定候補はdet β≡0かつrank≤5への落ち込みを持つ。MUのD4を点評価の三様体として認識し古典開へ伝播した結果、純粋な(4,3)/(3,4)端因子の拡大は非零HomによりSchurでない。残る(3,2)部分因子・(2,3)商はD3の曲線表示、中央m≤2、connecting map μとともに扱う。詳細の正本は[extensionノート](notes/completion_extensions.md)。

### C. 対称 net の十分条件を、仮定を分けて必要条件へ近づける

対称化可能性、標準 Betti 型 s=t=0、canonical 構成が定義されること、束条件、等方三様体の滑らかさ、同じ第一関係での他 completion の不存在は別の命題である。現在の束条件・滑らかさからの構成を、これら全部の必要性へ読み替えない。

s=t=0かつcanonical exact-rank locusでは、束条件の二境界D6・D2の全点を排除した。D6は末端Ext²≥3、D2は≥1である。両方とも支配的六変数族の関数体上のPetri核を構成し、既約性と小行列式の閉条件で全点へ延長する。従ってこの範囲では **canonical AS⇒束条件** が必要となった。

ここで次に調べるべきものは、同じ境界の標本追加ではなく、等方三様体の滑らかさの必要性、s,tの不良、別completionの有無である。束条件＋滑らかさ⇒canonical ASは既に証明済みなので、特異な等方三様体のときに幾何的比較のどの部分が残るかを確定し、必要性の残る一段を狙う。

### D. 非対称側と追加成分を見落とさない

MU/Jordanian の二つの第一関係軌道の分類は完了している。次は Q→Gr(4,12) の像、特に対称化不可能で Jordanian 軌道にも入らない第一関係を調べる。可換族と既知の剛的非可換軌道が全対象を尽くすことは予想的な候補であり、全分類定理ではない。滑らかなdet Nの範囲では、一般の第一netを(C,L)、deg L=2・H*(L)=0で表し、対称化可能性をL²=ω_Cという具体的な条件へ移した。ただし非thetaの場合にもD3(N)≅Cは非空である。端因子の存在だけではLをthetaへ制限できない。

第二netがconstant rank6なら既知理論で交代化でき、dual-socle quarticを得る。しかしその四次曲線とdet NはScorza対応を介する別対象である。等方三様体が滑らかなら幾何的AS completionの存在はScorzaの一般性を使わず全域で得られた。始点の剛性条件を満たすNは全域で幾何的第一関係と認識できるが、rankκ20だけの任意のNを幾何的とする主張や、Scorza theta pairの全域表示は別問題である。Jordanianのβ(1,1,1)は可逆であり、全ASにconstant rank6を課すことはできない。

## 5. 着手順と停止基準

1. **定階数六の外のAS像と追加成分。** 始点・末端gateを保った逆向き候補商を使い、可逆成分を持つ第二net、至る所特異だが階数落ち込みを持つ第二netを分けて調べる。滑らかな判別七次曲線では次数14のacyclic直線束の表示と始点のSchur性・剛性を結ぶことから着手する。二次元の非AS族は既にあるので、射影fiber全体の空性を狙わない。MUのZariski被覆とJordanian軌道は入力とし、そこに接続しない成分の存在・排除を明示する。有限標本や局所二成分性から大域の網羅を推定しない。
2. **特異な定階数六境界。** X_βの特異点・Picard群・Weil因子群を調べ、K3切断上の剛性議論の延長条件を特定する。二次元因子rank10からの特異点構成、2+2のμ:Ext¹→Hom（4→16）、3+1因子、安定N4の固定二平面核上界を使う。全候補へのAS排除が目標であり、canonical completionだけの失敗を全排除へ読み替えない。
3. **残る最小端因子とtheta条件。** 古典開で残る(3,2)部分表現・(2,3)商を、D3(N)の曲線表示、μ(e)=0、Hom消滅、中央m≤2、第二netのrank-drop、他の逆Serreブロックで検査する。det Nが滑らかな範囲ではAS⇒L²=ωを狙う。第二netの半安定性は有力な補助命題であり、逆向き分類の前提ではない。
4. **canonical必要性と全被覆。** 束境界の排除を入力として、s,tの不良、非canonical completionを検査する。全AS像の族と排除が揃った範囲で `rec:algebraic-cover-criterion` を適用する。smooth古典側では有限AS判定と族の同型が完成しており、同じ検査の反復を優先しない。
5. **分類に必要な局所モジュライ構造。** full hullの実際の2,3,4次係数、qgrとtiltingの比較、Serre環と中心の同定は有効な未解決問題だが、全対象の被覆・排除より優先しない。保存済みの証明・計算・着想は削除しない。
6. **先行性と証明の監査。** PymのMU量子化、Faenziの同変例外列、BP/ELO/HIO/Grant–Iyama、BKMとIshii–Ueharaの一般定理は既知の入力。新しい認識・排除・有限AS判定の仮定と証明を独立点検し、一次資料との比較を更新する。主稿の証明、AI点検、厳密計算、人手の査読、形式証明器を区別する。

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
