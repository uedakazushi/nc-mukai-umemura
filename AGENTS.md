# nc-mukai-umemura 作業指示

2026-12-05 / 構成 v1（数学 v0.75）

## 再開・文脈管理（必須）
- [research-hub](https://github.com/uedakazushi/research-hub) の該当項目を確認し、最新mainの `00_research_plan.md` と適用される AGENTS.md を読む。この2文書のみ通常の必読とする。hub全体、README、全ノート、全原稿、全文献、全検証記録の通読を要求しない。
- [notes/task_map.md](notes/task_map.md) から一課題を選び、該当行のラベル・見出し・コードだけ読む。例：`rg -n -F 'sep:small-partitions-excluded' papers/sections` で位置を特定し、sed等で必要範囲を読む。必要な仮定と依存する証明は追加で読む。索引を証明確認の代用にしない。
- 入口は現行内容へ置換する。目安は方針8KiB、AGENTS8KiB、README4KiB、課題別入口8KiB（UTF-8）。超過時は重複・詳細を課題別ノートへ移し、入口を再整理。読込み予算であり数学内容・証明・再現資産の削除理由ではない。例外は必要性を説明し、必要範囲だけを読む。新しい必読文書を安易に増やさない。日誌・会話・全試行履歴・旧版・全コマンド列を入口へ追記しない。`python3 scripts/check_research_entry.py` で確認する。
- 課題の終了条件は証明、厳密な反例、または再利用可能な障害の明確化。長いタスクは小区切りで保存、次の着手を具体化。未証明を完了としない。

## 数学・原稿
- 最優先はFaenzi/genus12型の全AS分類。固定関係の有限性、局所二成分、既知族の開性を全域分類と同一視しない。全構成・排除・必要十分条件・同型・成分を目指す。既に閉じた滑らかな古典・MU/Jordanian fiberを理由なく再計算しない。
- 価値・正確性・実現可能性を総合し、方針変更の理由と元目標の達成・残存範囲を明示。仮定・依存・証明所在、証明済み/条件付き/未完成/予想/計算観察、既知と新規を区別。一次資料・定理番号を確認しIntroductionで比較。誤りは依存する主張と本文・要約・方針・hubまで訂正、有用な反例を保持。
- 主原稿 `papers/nc-mukai-umemura.tex`、文献 `papers/references.bib`。日本語LuaLaTeX、[共通テンプレート](https://github.com/uedakazushi/research-hub/blob/main/papers/paper-template.tex) と [導入手順](https://github.com/uedakazushi/research-hub/blob/main/papers/README.md) を参考にする。独立稿は内容に即した名と役割をREADME/方針に記す。改名・分割時はroot/input/文献/参照/設定を整合。必要な証明を軽量化のため失わない。
- 候補数一様上界と逆Serre段数、有限標本と全点、標数零の下界と有限体の欠損を区別。対称化・Betti型・canonical性・束条件・滑らかさ・別completion排除は別条件。Pym §4 Example4.4のMU量子化は既知。Beck–Lecoutreの中心/Ore、Faenziの例外列は適用域を確認。Poisson切断環A、tilting模型B、qgr(A)とPerf(B)、内在Serre偏極を同一視しない。HH²=0の一模型から全非可換剛性を推論しない。被約hull・冪零構造・スタック・粗商を区別。二次障害消滅から全高次消滅を推論しない。Noether性を勝手に追加しない。
- 主張索引 `notes/claims.md`、ノート入口 `notes/research_notes.md`、再現範囲 `docs/reproduction.md`。既存検証・今回の実行・形式証明を区別。検証結果の累積ログではなく現行状態を記録。

## 保存と再現（追加承諾不要）
- GitHub mainが正本。作業開始・保存直前に最新headと並行変更を確認、通常コミットでmainへ反映。15〜30分を目安に切りよく保存。force push・GitHub Actions追加/起動は禁止。未コミット状態や会話だけを再開前提にしない。
- 必要なソース・入力・証明書・依存・再現手順・文献を保持。旧ZIP・バックアップ・キャッシュ・中間生成物・重複実装は現行一式に含めない。数学・再現性は削らない。Libraryの定常二重保存・ZIP不要。push失敗時の緊急保存または明示依頼時のみLibraryを使用、既存Libraryは無断削除しない。
- LuaLaTeX/latexmk・VS Code設定は [hubの設定](https://github.com/uedakazushi/research-hub/blob/main/.latexmkrc) と .vscode/ を参考に維持。PDFとSyncTeXはbuild/、Git非追跡。magic commentでレシピを迂回しない。変更範囲の参照・引用・組版・計算を確認。VS Code UI未実施等も区別。計算は必要なscriptに絞り全再実行を常時要求しない。
- 先に本repoの原稿・ノート・方針・READMEを現行化し保存。その後hubの最新READMEの該当項目・適用AGENTSを確認、主要到達点・確実性・未解決の核心・次の一手・依存・正本/再開先・実資料確認日を実質的変化時に更新。他研究・並行変更を保持。詳細todo/証明をhubに重複させない。対象repoとhubの反映成否を別々に確認し未反映は理由を報告。公開範囲を変えない。public repoのread権限は共同研究の根拠ではない（2026-12-05再確認）。著者・共同研究者・外部公表/投稿を推測しない。
- 生成、論理点検、厳密計算、組版、形式証明、GitHub反映、Library、hub更新は実際の確認範囲だけ報告。[共通原則](https://github.com/uedakazushi/research-hub/blob/main/CHATGPT_CUSTOM_INSTRUCTIONS.md)と整合させる。
