# 種数12型 AS-regular Z 代数と Mukai–Umemura 三様体

2026-12-06 / 数学 v1.357・統一原理 v2・構成 v1

Faenzi/genus12型AS-regular Z代数の完全分類を目指す。正本はmain、主原稿は日本語LuaLaTeXの公開研究草稿。全分類は未完、未投稿。

## 再開

[研究方針](00_research_plan.md) と [AGENTS.md](AGENTS.md) を読み、[課題別入口](notes/task_map.md) から必要な証明・計算へ進む。

## 主要到達点と残る課題

全対象を四頂点の有限threadへ復元し、両端Ext条件から固定相手の候補を有限化する。滑らかな定階数6の第二netでは全AS completionが一意で、始点Ext²消滅が有限の必要十分判定を与える。古典族とJordanian軌道の和Kは開であり、全分類は両端条件の交叉Yの閉残余Y\Kの一般点へ帰着する。

滑らかな七次判別曲線では全厳密半安定な第一netを排除し、安定N4が残る。候補β像は余次元9以上。第二 net とその転置の双方に (2,3) 旗がない場合を全排除した。残余は少なくとも片側に (2,3) 旗を持ち、商を固定した変形と退化因子の評価により、対角縮約の型は二組に限られる。一列だけの変位と転置側の小旗を使い、(0,4) の四列型・五列型を全排除した。三行検査では被約な反射退化は高々一つに限られる。七次曲線上の転置射影は値域束の全切断による評価で，一般階数4なら捩れ長は高々48。階数低下は左核座標の四次小行列式から二係数点の共通因子を取り，第一判別の双対直線成分を除いて得られる。(1,3) の転置射影は一般階数4で，第一商の係数直線が横断なら捩れ長は高々28。第一判別式恒等零とJordanian境界の複数の直線型も排除済み。詳細は [拡大ノート](notes/completion_extensions.md) と [Jordanianノート](notes/jordanian-completions.md) に置く。

統一的な方向では、非可解な連結対称性によるMU認識とHH縮約を保持し、端点障害を**完全Yoneda–Petriの二写像**で記述した。全点余階数一なら、反射の局所自由性を要求せず固定行列式・支持変形の両方を測れる。Petri四次式の余因子表示と一点での交換子判定も得た。核直線の次数から旗の配置を制限し、中央一次元の二旗では左右の残余が同じ完全交叉となることを示した。整な古典側ではPicard群と数値群を決定し、Serre比較を第一段四複体の層性と一般点での同型性へ帰着した。これらの全残余への適用は未完。[統一排除ノート](notes/uniform_exclusion.md) に証明所在・反例・次の手順をまとめる。

MU局所hull、canonical束境界・D3/D4、剛性、中心などの有効成果と証明は保持している。追加証明の点検と厳密検算を、原稿全体の再監査・形式証明・新規性の最終確認と区別する。

## 資料

- [主原稿](papers/nc-mukai-umemura.tex)（本文・証明の正本）
- [ノート索引](notes/research_notes.md)、[主張索引](notes/claims.md)、[文献比較](notes/literature.md)
- [再現手順](docs/reproduction.md)（計算の範囲・環境・組版）
- [research-hub](https://github.com/uedakazushi/research-hub)（概要・研究間の関係）

指数2のnc-del-pezzo、Euler degree40のnc-v5とは数値型が異なる。他repoの未公表定理には依存しない。

## 組版・検算

既存の `requirements.txt` を用いる。統一原理の有限検算は `python3 scripts/verify_uniform_obstructions.py`。MU/JordanianのHH縮約と非AS対照例を有理数上で再構成する。

組版はrepo直下で `latexmk papers/nc-mukai-umemura.tex`。LuaTeX-jaを含むTeX Live/MacTeX、LuaLaTeX、BibTeX、latexmkを使用し、PDF・SyncTeXはbuild/へ出力する。VS Codeの設定済みレシピを保持し、GitHub Actionsは用いない。
