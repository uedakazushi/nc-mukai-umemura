# 課題別入口

2026-12-05 / 数学 v0.49・構成 v1。通常は一行だけ選ぶ。定理ラベルで該当範囲を検索し、必要な依存結果を追う。詳細は [主張索引](claims.md) で個別検索。課題は現在の状態へ置換する。

| 課題 | 最初に読む範囲（主稿は papers/sections/） | 検査・終了条件 |
| --- | --- | --- |
| A：閉残余（最優先） | [local-poisson.tex](../papers/sections/local-poisson.tex) `loc:known-locus-open`, `loc:residual-generic-reduction`；[recognition.tex](../papers/sections/recognition.tex) `rec:initial-schur-tangent`, `rec:terminal-gate`；[枠組みノート](classification_framework.md) の閉残余節 | 両端gateを保った成分・層の一般点を表示し、失敗段または新AS族を決定 |
| A1：smooth septicの安定N4 | [completion-compactification.tex](../papers/sections/completion-compactification.tex) `sep:rank-eight-normal-form`–`sep:septic-as-codim-seven`；[拡大ノート§11](completion_extensions.md) | 小因子のrankとconnecting map、始点Ext²/末端Petri。1⁴とSchurな2+1+1は排除済み。3+1も末端非剛性で排除済み。2+2も階数保存拡大の分裂により排除済み。安定N4は階数一矢印なし。核・余核の階数二テンソルはβの余次元二の例外でのみ可能。一般域では階数三の支持から復元し、次元≥3の例外旗族を調べる。復元部分のκrankは18–20。一般βは排除済み。小さい部分netなしの候補β像は余次元≥7。(2,3)・(3,4)例外の一般点も排除済み。AS候補像は余次元≥7で、残る例外閉集合を判定する。[検算](../scripts/verify_smooth_septic_non_as.py) |
| B：Jordanian境界 | [local-poisson.tex](../papers/sections/local-poisson.tex) `loc:jordanian-boundary-symmetry`–`loc:jordanian-boundary-line-middle-one-excluded`；[Jordanianノート](jordanian-completions.md) | 極限Gaと非零判別式の形を確定済み。第一detの滑らかな平方はMU、第二detのLQ³・L⁵Q型は排除済み。第一L²Qの標準形は一型と一変数族、第二netは不安定。最小不安定化部分(3,2)は排除。c_-=c_+=4は末端条件で全排除。(5,5)と肥点型商も排除。(4,5)の残る二形で最大部分のEndは二次元かつ連結写像は零。最大商から最小部分への非零Homで両形も排除。第一L²Q型は全排除。両側が直線積で一方に三本以上ある場合、反対側は高々二本。第一側に三本以上、共通交点の矢印が階数三なら四根は等差形で第二判別式は恒等的に零。第二側が双対な七重直線の候補は二次元冪単群に限る。階数三の場合、第二pencilの指定四点の階数和≤20。安定で一般階数六は全33重み配置のGa方程式で排除。一般階数五の正則部分なしも全34配置で排除。根を指定四点に制限し、そこでも残余階数一の条件で排除。階数三では小端因子と中央一次因子へのExtで(3,4),(4,5)を排除。(4,4)の両安定因子と厳密半安定の場合を検査。残る直線型と判別式零の両端条件を調べる。[既知判別式](../scripts/verify_regular_jordanian.py) |
| C：特異な定階数6 | [classical-net.tex](../papers/sections/classical-net.tex) `cnb:singular-conormal-rank`, `cnb:degenerate-hessian`；[completion-compactification.tex](../papers/sections/completion-compactification.tex) `rev:strict-first-partitions`, `rev:two-two-extension-condition`；[拡大§10](completion_extensions.md)・[apolar幾何§10](apolar_geometry.md) | 2+2のμ、3+1のrank≤14、安定N4の剛性。Picard/Weil因子と特異点。[Hessian例](../scripts/verify_singular_beta_hessian.py) |
| D：他の判別型・不安定第二net | [completion-petri.tex](../papers/sections/completion-petri.tex) `ptd:three-types`, `ptd:rank-reduction`；[拡大§1–8](completion_extensions.md) | det≡0でrank低下、不安定三型、中央m≤2、末端Petri・逆Serre。特異/非被約な非零detも別層 |
| E：古典認識（確立済み入力） | [completion-compactification.tex](../papers/sections/completion-compactification.tex) `rev:rigid-geometric-recognition`–`rev:constant-beta-family-isomorphism`；[幾何ノート](classification_geometry.md) | 必要な仮定だけ確認。追加AS候補列挙不要。全射影rank locusの一意性は主張しない |
| F：補助成果・公表監査 | [主張索引](claims.md)、[文献比較](literature.md)、[再現手順](../docs/reproduction.md) を主張名・引用キー・script名で検索 | full hull/中心/qgr比較は全分類への寄与または別指示時。既存証明・計算・新規性を区別 |

## Cloud Codexでの継続
本repo、Pythonとrequirements.txtの依存、LuaLaTeX/LuaTeX-ja・latexmk・BibTeXを環境に用意する。環境・認証は実行確認が必要。hub更新権限も確認し、接続不可なら本repo成果を先に保存して報告。最新mainから開始、AGENTSと方針を読んで一課題を選び、必要な定理・計算だけ読む。証明・反例・障害を現行原稿/ノートに統合し、変更範囲の検証、通常コミット・main反映・hub更新まで進める。複数タスクの並行変更は統合担当を明確にして保持する。Chatは方針・数学的着想・独立検討に使い、mainを正本とする。Cloud環境や自動pushの可否は実測せずに保証しない。
