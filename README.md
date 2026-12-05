# 種数12型 AS-regular Z 代数と Mukai–Umemura 三様体

2026-12-05 / 数学 v0.96・構成 v1

最優先はFaenzi/genus12型AS-regular Z代数の完全分類。MU/Jordanianだけに限定しない。正本main、公開研究草稿・未投稿、全分類は未完。

## 再開
[研究方針](00_research_plan.md) と [AGENTS.md](AGENTS.md) のみ必読。[課題別入口](notes/task_map.md) から必要箇所へ進む。滑らかな定階数6の第二netでは全AS一意性・始点Ext²=0の有限判定が確立。全古典族とJordanian軌道の和Kの開性から、残る核心は両端条件を課した閉残余Y\\Kの一般点の分類。滑らかな七次判別曲線では両端条件で全厳密半安定分割を排除し、安定な四次因子の判定が残る。そこでは階数一以下の矢印が排除され、一般域では階数三の縮約核から第一部分netを復元でき、一般の(3,5)旗からの非分裂拡大を排除した。さらに、滑らかな判別七次曲線を持つ一般の第二netにはAS対象が存在しない。残るのは三つの例外閉集合上の候補である。(2,3)・(3,4)部分netを持たない範囲で、候補の第二net像は余次元7以上。(2,3)・(3,4)例外の一般点も排除し、滑らかな七次判別曲線上のAS候補の第二net像は全体で余次元7以上。Jordanian境界では極限のGa作用と非零判別式の双対的制限を得た。第一判別式が滑らかな二重conicならMUであり、第二判別式のLQ³型・L⁵Q型は排除。第一判別式がL²Qなら第二netは不安定で、第一netは一型と一変数族に絞れ、第二netの最小不安定化部分は(3,2)にならない。最小・最大の不安定化部分がともに(4,3)なら、部分と商は二組に限られ、いずれも末端剛性に反する。最大商のPetri階数と最小部分への非零Homにより残る不安定化指標も排除し、第一判別式L²Q型を全排除した。両判別式が直線積なら、一方が三本以上の異なる直線を持つ場合、反対側の直線は高々二本である。第一側に三本以上あり共通交点の矢印が階数三なら、四根は等差形で、末端Schur性により第二判別式は恒等的に零となる。第二pencilの四点での階数和は20以下で、安定な場合はGa方程式により一般階数六を排除し、一般階数五に限られる。正則部分は一次元で、左右の最小指数はともに(1,1)で、一次正則因子の根は指定四点に限られ、そこでも残余階数一の条件で安定な第二netは全排除される。安定・不安定な第二netと最後の厳密半安定分割3+1+1+1+1を排除し、第一側に三本以上あり共通交点の第一矢印が階数三の境界は存在しない。第一が四直線、第二がM⁶M′の組も、六次元正則加群への還元と重み別の末端条件で全排除した。

## 資料
- [主原稿](papers/nc-mukai-umemura.tex)（日本語LuaLaTeX、本文・証明の正本）
- [ノート索引](notes/research_notes.md)、[主張索引](notes/claims.md)、[文献比較](notes/literature.md)
- [再現手順](docs/reproduction.md)（計算の実行範囲・環境・組版）
- [research-hub](https://github.com/uedakazushi/research-hub)（概要・研究間の関係）

指数2のnc-del-pezzo、Euler degree40のnc-v5とは型が異なる。他repoの未公表定理に依存しない。

## 組版・検算
repo直下で必要に応じ `python3 -m pip install -r requirements.txt`、`python3 scripts/verify_structure.py`、`latexmk papers/nc-mukai-umemura.tex`。LuaTeX-jaを含むTeX Live/MacTeX、LuaLaTeX、BibTeX、latexmkを用いる。PDF・SyncTeXはbuild/。VS Codeの設定済みレシピを使用。GitHub Actionsは用いない。

三直線と M⁶M′ の組も全排除。四直線と七重直線は共通支持三・四へ還元。最小指数≤2。四直線と第二非零を排除。三直線・七重直線の安定階数六は(1,1)、正則部三形。
