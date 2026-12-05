# 非可換 Mukai–Umemura 三様体の作業指示

2026-12-05 / v0.15

## 入口と正本

- 全体の入口：[research-hub](https://github.com/uedakazushi/research-hub)。再開時に該当研究の概要、他研究との関係、再開先を確認する。
- 最初に読む研究方針：`00_research_plan.md`。続いて本AGENTS.mdの適用される指示と `notes/research_notes.md`、必要な原稿・検証記録を確認する。
- 主たる公表用原稿：`papers/nc-mukai-umemura.tex`。リポジトリ直下からの相対パスであり、本文のある主原稿とする。節のソースを別ファイルから読み込んでもよい。独立した別論文には内容を表す名前を付け、役割をREADMEと研究方針に記す。
- 本研究の現行ソース・入力・再現資産の正本はGitHubの `main`。研究以外の日常todoは別に管理する。

共通原則の参照先は [CHATGPT_CUSTOM_INSTRUCTIONS.md](https://github.com/uedakazushi/research-hub/blob/main/CHATGPT_CUSTOM_INSTRUCTIONS.md)。実行に必要な規則は以下にも記載し、hubへ接続できない場合にも対象研究の既存資料に基づく作業と保存を進める。未確認のhub情報は推測しない。

## 研究と執筆

1. 数学的重要性、新規性、理解の深化、応用可能性、正確性、実現可能性から研究全体の価値を最大化する。方針は現在有効な目標、到達基準、成果、核心、次の具体的な課題へ書き換える。一般原則・保存許可と研究固有の計画を分ける。
2. 証明済み、追加仮定付き、証明未完成、予想、計算的観察を区別する。仮定、依存結果、証明の所在、未解決箇所を示す。原稿中の証明、今回の点検、計算、形式証明器、新規性の確認を混同しない。
3. 重要な既知結果と文献情報は一次資料で確認し、Introductionで既存結果との関係を具体的に説明する。他研究から用いる定理にも仮定と出典を付す。未確認の文献内容や新規性を推測しない。
4. 別指定がなければ日本語LuaLaTeXで書く。[論文テンプレート](https://github.com/uedakazushi/research-hub/blob/main/papers/paper-template.tex) と [導入手順](https://github.com/uedakazushi/research-hub/blob/main/papers/README.md) を参考にし、説明文・例を研究内容に置き換える。公表価値のある内容と十分な証明を現行論文に統合し、軽量化のために削らない。主原稿の改名・移動時は分割原稿のroot指定、input、文献、README、研究方針、ビルド・エディタ設定も更新する。
5. 研究ノートは現在有効な知識を整理する。論文外の着想、計算、例、反例、失敗した方法の本質的な障害、再取得困難な情報を保持し、論文の証明は参照する。旧会話、日誌、更新履歴、重複原稿を蓄積しない。
6. 誤りが判明したら、依存する主張と本文・要約・方針を訂正する。有用な反例や障害はノートに保持する。訂正をhubにも反映する。

## 保存と再現

- 現行資料だけで研究を再開できるようにする。必要なソース、入力、証明書、文献情報、依存関係、再現手順を保持する。元資料だけが持つ有用な内容を移行・検証前に失わない。
- 研究の区切りでは、追加の承諾を求めず、必要な通常コミットと `main` へのpushを行う。長時間作業では15〜30分を目安に切りのよいところで保存する。最新内容と並行変更を保持し、force pushとGitHub Actionsの追加・起動は行わない。
- research-hubの [.latexmkrc](https://github.com/uedakazushi/research-hub/blob/main/.latexmkrc)、[settings.json](https://github.com/uedakazushi/research-hub/blob/main/.vscode/settings.json)、[extensions.json](https://github.com/uedakazushi/research-hub/blob/main/.vscode/extensions.json) を参考に、既存の有効な設定を保持して本研究に合わせる。LuaLaTeX・latexmkとVS CodeのLaTeX Workshopから組版できるようにし、PDFの出力先とSyncTeXを整合させる。program magic commentによるレシピの迂回にも注意する。設定の検査、レシピ相当コマンドの実行、VS Code UIの操作を区別して検証結果を報告する。生成PDF、組版の中間ファイル、キャッシュ、旧版ZIPは原則Gitで追跡しない。数学的内容や検証可能性を損なう削除はしない。
- GitHub管理中はLibraryへの定常的な二重保存やZIP作成は不要。pushできない場合は現行成果を失わないよう緊急保存し、未反映の変更と理由を報告する。Libraryへの別途保存依頼には従う。既存Libraryファイルの削除は明示的な指示なしには行わない。
- 日付・版、ファイル名、参照、記法、主張の状態を整合させる。必要な範囲の組版・検算・参照確認を行い、生成、論理点検、計算、組版、pushの成否を別々に報告する。

## 研究の区切りにresearch-hubを更新する

1. 先に本repoの原稿・研究ノート・研究方針・READMEを現在の内容へ更新して保存する。
2. [research-hub](https://github.com/uedakazushi/research-hub) の最新READMEと適用される指示を読み、本研究の該当項目を更新する。主要到達点、主張の確実性、未解決の核心、次の一手、依存関係、正本・再開先、実際の資料確認日を反映する。誤りの訂正や重要な障害の発見も対象とする。
3. 詳細なtodo・証明・作業履歴をhubへ重複させず、概要と参照先を保つ。実質的な変化がなければ形式的な書換えや日付だけの更新はしない。文書の編集日、コミット日、数学的な検証日を区別する。
4. 他研究の記述と並行変更を保持し、必要な範囲を通常コミットでhubの `main` に反映する。保存された本repoの内容とhubの要約を対応させ、未保存の成果を反映済みと記さない。
5. 本repoの保存とhub更新の成否を別々に確認する。hubにアクセスできない場合や更新が失敗した場合も研究成果を保存し、未反映項目と理由を報告する。指定された公開範囲を維持する。


## 本研究固有の規則

- 最優先目標は Faenzi/genus 12 型の AS-regular Z 代数の全分類である。MU の形式近傍・Jordanian 族だけに対象を限定せず、全対象を覆う構成データ、AS 条件、同型判定、全成分と交差を目指す。数値型と分類関係は研究方針・主稿で固定する。局所分類や有限型パラメーター空間への還元を完全分類と表示しない。
- 優先順位は全候補の構成・排除・網羅性、AS条件の必要十分化、同型判定とする。MU/Jordanianの既に決着したfiber分類の反復、局所hullの高次係数や中心の詳述は、全分類の核心を進める場合に行う。
- 第一関係ごとの候補数、一様な候補数上界、逆Serre判定段数を区別する。有限個の代数族によるAS locus全被覆は一様有限判定の存在を導くが、有限標本・隣接二段の一致から停止を認定しない。
- 対称化、標準Betti型、canonical構成、束条件、滑らかさ、別completionの排除を別の条件として扱う。境界の一例や有限体のrank欠損を、境界全体・標数零・全AS候補へ拡張しない。
- READMEは短い入口、研究方針は現在の優先順位、主張と証明の詳しい索引は研究ノート、コードの一覧と実行範囲はdocs/reproduction.mdに置く。重複した長い主張一覧や全コマンド列を入口文書へ増殖させない。
- Pym, *Quantum deformations of projective three-space*, §4 Example 4.4 の MU 量子化を既知として扱う。Jordanian/UDF の存在や局所冪零性による代数化を新規成果と呼ばない。
- Beck–Lecoutre の一般的中心・Ore 局所化と、Faenzi の MU 上の同変完全強例外列を一次資料の番号付きで引用する。主稿では適用の仮定を再確認する。
- 切断環の量子化 A、有限次元 tilting 代数の量子化 B、qgr(A) と Perf(B) の比較、Serre/Fano 性、全非可換変形の分類を別々の主張として扱う。未証明の比較を同一視しない。
- 混合高次障害の表現論的な候補と実際の非零係数の計算を区別する。二次障害の消滅から全次数の非障害性を推論しない。
- モジュライでは、固定した四頂点・Hom 次元の積のスキーム、添字付き helix Z 代数の形式変形、スタック、粗モジュライを区別する。「可換 locus」は可換三様体由来を意味する。MU 点の被約形式 hull は二成分と決定しているが、full hull は非被約である。被約成分の交わり、full hull の冪零構造、全 AS-regular 代数の大域的な成分分類を区別する。局所の二成分を全域の二成分へ拡大しない。
- 非零 Jordanian 模型の `HH²=0` と全非可換対象の剛性を混同しない。AS-regular の定義は本文のホモロジー・成長条件に従い、Noether 性を別途証明せず追加しない。De Deken–Lowen の helix/thread 形式比較を、Pym の切断環との有限パラメーター比較の代用にしない。
- 主稿は日本語 LuaLaTeX の papers/nc-mukai-umemura.tex、文献は papers/references.bib。本文の証明と未解決箇所を現行状態へ統合する。
- 純粋な式の検算と幾何・ホモロジーの証明を区別する。計算スクリプトは scripts/verify_structure.py を入口とし、必要なら独立した再現資産だけを追加する。
- この public repo は 2026-12-05 の shinnosukeokawa permission 照会が read であり、共同編集権限は確認されていない。共同研究者・著者を推測しない。共有方針が変更されたら確認する。
