# 課題別入口

2026-12-06 / 数学 v1.302・統一原理 v2・構成 v1。定理ラベルで該当範囲を検索し、必要な依存結果を追う。詳細は [主張索引](claims.md) で個別検索。課題は現行化する。

| 課題 | 最初に読む範囲（主稿は papers/sections/） | 検査・終了条件 |
| --- | --- | --- |
| U：統一的排除（Chat） | [uniform-obstructions.tex](../papers/sections/uniform-obstructions.tex) `uni:complete-yoneda-petri`, `uni:explicit-adjugate-petri`, `uni:flag-degree-budget`, `uni:two-flag-common-residual`, `uni:integral-classical-picard`, `uni:serre-numerical-sheaf-criterion`；[統一排除ノート§7・9](uniform_exclusion.md) | (2,3)小旗の退化スキーム上で余因子公式・交換子からPetri積を評価し、二旗の共通残余Tも補助に使う。μが全射ならνの非全射性。整な古典側の第一逆Serre四複体の層性・generic rank。現行の四旗は左右2+2で同一側四旗ではない。[有限検算](../scripts/verify_uniform_obstructions.py) |
| A：閉残余（最優先） | [local-poisson.tex](../papers/sections/local-poisson.tex) `loc:known-locus-open`, `loc:residual-generic-reduction`；[recognition.tex](../papers/sections/recognition.tex) `rec:initial-schur-tangent`, `rec:terminal-gate`；[枠組みノート](classification_framework.md) の閉残余節 | 両端gateを保った成分・層の一般点を表示し、失敗段または新AS族を決定 |
| A1：smooth septicの安定N4 | [completion-compactification.tex](../papers/sections/completion-compactification.tex) `sep:septic-small-flag-necessary`, `sep:generic-two-three-excluded`, `sep:septic-small-flag-extension-test`；[拡大ノート§11](completion_extensions.md) | 厳密半安定分割は全排除。安定N4の候補β像は余次元≥9。第二 net と転置の双方に (2,3) 旗がない場合を全排除。(2,3) 旗の例外 locus の一般点も排除済み。商固定の変形と退化因子の評価で対角縮約の必要型は (0,4) と (1,3) の二組（`sep:septic-fixed-quotient-terminal-bound`）。(0,4) は七次線型系で連結が零になる部分、(1,3) は一意な射の階数対と退化因子の割線（`sep:septic-two-three-image-geometry`）を第一拡大の零条件に重ねる。包含型では自己拡大の二重退化因子と階数二の連結を使い、商との固定貼合せには二層の末端検査と、共通核を先に貼った七次線型系と中間三次判別の階数8と、被約退化三点での対辺条件を使う（`sep:septic-common-kernel-reduced-triangle`）。 |
| B：Jordanian境界 | [local-poisson.tex](../papers/sections/local-poisson.tex) `loc:jordanian-boundary-symmetry`–`loc:jordanian-boundary-three-lines-j31-four-excluded`；[Jordanianノート](jordanian-completions.md) | 極限Ga・判別式制限を使用。第一L²Q、第一四直線・第二非零、第一三直線・第二七重直線は排除済み。少数直線型と第二判別式零が残る。非可解な連結群は新しい統一認識でMUへ帰着する。可解な群を次に調べる。 |
| C：特異な定階数6 | [classical-net.tex](../papers/sections/classical-net.tex) `cnb:singular-conormal-rank`, `cnb:degenerate-hessian`；[completion-compactification.tex](../papers/sections/completion-compactification.tex) `rev:strict-first-partitions`, `rev:two-two-extension-condition`；[拡大§10](completion_extensions.md)・[apolar幾何§10](apolar_geometry.md) | 2+2のμ、3+1のrank≤14、安定N4の剛性。Picard/Weil因子と特異点。[Hessian例](../scripts/verify_singular_beta_hessian.py) |
| D：他の判別型・不安定第二net | [completion-petri.tex](../papers/sections/completion-petri.tex) `ptd:three-types`, `ptd:rank-reduction`；[拡大§1–8](completion_extensions.md) | det≡0でrank低下、不安定三型、中央m≤2、末端Petri・逆Serre。特異/非被約な非零detも別層 |
| E：古典認識（確立済み入力） | [completion-compactification.tex](../papers/sections/completion-compactification.tex) `rev:rigid-geometric-recognition`–`rev:constant-beta-family-isomorphism`；[幾何ノート](classification_geometry.md) | 必要な仮定だけ確認。追加AS候補列挙不要。全射影rank locusの一意性は主張しない |
| F：補助成果・公表監査 | [主張索引](claims.md)、[文献比較](literature.md)、[再現手順](../docs/reproduction.md) を主張名・引用キー・script名で検索 | full hull/中心/qgr比較は全分類への寄与または別指示時。既存証明・計算・新規性を区別 |

## Cloud Codexでの継続
本repo、Pythonとrequirements.txtの依存、LuaLaTeX/LuaTeX-ja・latexmk・BibTeXを環境に用意する。環境・認証は実行確認が必要。hub更新権限も確認し、接続不可なら本repo成果を先に保存して報告。最新mainから開始、AGENTSと方針を読んで一課題を選び、必要な定理・計算だけ読む。証明・反例・障害を現行原稿/ノートに統合し、変更範囲の検証、通常コミット・main反映・hub更新まで進める。複数タスクの並行変更は統合担当を明確にして保持する。Chatは方針・数学的着想・独立検討に使い、mainを正本とする。Cloud環境や自動pushの可否は実測せずに保証しない。
