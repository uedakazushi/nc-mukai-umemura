# 種数12型 AS-regular Z 代数と Mukai–Umemura 三様体

2026-12-05 / v0.17

**最初に [現行研究方針](00_research_plan.md) を読む。最優先目標は Faenzi/genus 12 型 AS-regular Z 代数の完全分類である。** MU の変形に対象を限定せず、全対象の構成・AS 条件・同型判定・成分と交差・網羅性を求める。

正本はこのリポジトリの `main`。主原稿は日本語 LuaLaTeX の [papers/nc-mukai-umemura.tex](papers/nc-mukai-umemura.tex)。公開中の研究草稿であり、完全分類、公表前の最終監査、投稿は未完了。

## 分類の現在地

| 問題 | 現在の到達点 |
| --- | --- |
| 全対象をどう記述するか | 四頂点3RI代数との復元、二次関係の incidence I8、逆 Serre 条件へ全域で帰着。 |
| 第一関係を固定した候補 | 二行列の階数 (48,50) で定義する W の商 Q は準有限・非分岐。候補数は全第一関係にわたり一様有界。 |
| 第二の積を固定した候補 | 始点の階数(15,17)から第一の4×4 netにも準有限・非分岐なPGL4候補商。対称性や判別曲線の滑らかさは不要で、第一netは自動的にθ半安定。 |
| MU/Jordanianの第二netとMU近傍 | 逆向き射影的候補族の量子化直線への引戻しはA1。MUの実際のZariski近傍の全候補は古典族またはJordanianでありAS。逆向き閉像の被約成分は111/104次元、交差102次元。 |
| 既知全領域と完全分類の残部 | 全古典族とJordanian軌道の和KはI8の開集合。非MU古典点ではI8_redは滑らか77次元。両端gateの交叉YからKを除いた閉残余の有限個の一般点を調べればよいが、その判定は未完了。 |
| AS 条件の有限判定 | smooth定階数6の第二netでは始点Ext²(I0,P0)=0が必要十分。全域ではAS locusの構成可能性・開性・一様有限判定が同値だが、成立自体は未解決。 |
| MU と非零 Jordanian の第一関係 | 同変性を仮定せず、全 AS completion はそれぞれ既知の一同型類。 |
| 古典側の構成と一意性 | 滑らかな等方三様体を持つ全定階数6の第二netに、幾何的AS completionが存在し、全AS completionが一意。K3上の剛性から全点完全性を証明し、始点商も基底空間とscheme同型。 |
| 不安定候補の小因子 | MUの(3,2)因子は既知Jacobian二重twisted cubic、(4,3)因子空間はMU三様体。後者の認識は古典開へ伝播し、(4,3)/(3,4)型のSchur拡大を排除。 |
| 滑らかな第一判別曲線 | 対称性なしで(3,2)端因子schemeをdet Nの四次曲線と同定。対称化とtheta条件の対応を整理。ASによるtheta条件の強制は未証明。 |
| 第二netの階数 | 可逆成分があれば半安定、全点rank6なら安定。不安定候補は至る所特異でrank≤5への落ち込みを持つ。 |
| 滑らかな第二判別七次曲線 | 二次因子のκrank≥8と巡回性による拡大消滅から、1⁴とSchurな2+1+1分割を全排除。2+2、3+1、安定N4は未解決。 |
| Jordanianの境界 | 境界AS点はdim HH¹≥2。両端Schurならstabilizer⊂PGL(B)で、滑らかな第一quartic・第二septicの点はこの境界に入らない。 |
| canonical 束境界 | 標準Betti型・canonical exact-rank locusのD6全点で末端Ext²≥3、D2全点で≥1。canonical ASには束条件が必要。 |
| 滑らかな古典側の第一net | 安定二次元因子rankκ≥12・三次元因子≥15により、半安定(4,4)・rankκ≤20候補はすべて安定。特異なXでは2+2と3+1が残る。 |
| 幾何的第一関係の認識 | 自然な三項束複体の剛性・全点中央完全性・幾何的第一関係を認識。始点Ext²消滅がAS必要十分、半安定候補では単一Petri rank17。 |
| 全分類へ残る橋 | 特異な古典側の境界、定階数6外の第二net、MU近傍に接続しない追加成分、一般第一関係でのcanonical性・theta条件の必要性。 |
| 保持する構造結果 | MU の被約形式二枝、full hull の4-jet・nilradical、Jordanian の剛性・degree22 minifold、Euler 補正模型の E8 中心。 |

有限 thread の Koszul 性や有限次数の Frobenius 条件だけでは AS 性は従わない。92次元の非AS成分と88次元の Frobenius・非Koszul例を保持する。全 AS completion の分類と canonical completion の認識、局所の二成分と大域の全成分を区別する。

**次の一手：** 両端gateを課した閉残余を第二netの幾何と第一netの安定因子で層別化する。まずsmooth septicの2+2・3+1・安定N4、Jordanian境界のHH¹≥2、特異な定階数6境界を調べる。各残余成分の一般点が非ASと証明できれば、一つの有限Serre段で全排除できる。全残余の成分同定とこの非AS判定は未完了。詳細は [研究方針](00_research_plan.md) と [研究ノート](notes/research_notes.md)。

## 現行資料の役割

| 読む目的 | 再開先 |
| --- | --- |
| 目標・優先順位・保存規則 | [00_research_plan.md](00_research_plan.md)、[AGENTS.md](AGENTS.md) |
| 定理と十分な証明 | [主原稿](papers/nc-mukai-umemura.tex)：第I部「全域の分類」、第II部「固定関係式・古典幾何」、第III部「量子化・局所構造」 |
| 各主張の状態・本文外の障害 | [notes/research_notes.md](notes/research_notes.md) |
| 不安定候補・拡大 | [notes/completion_extensions.md](notes/completion_extensions.md) |
| apolar 構成と幾何的 thread | [notes/apolar_geometry.md](notes/apolar_geometry.md) |
| Jordanian 分類の方法と残す反例 | [notes/jordanian-completions.md](notes/jordanian-completions.md) |
| full hull の有限係数の課題 | [notes/quartic-gauge.md](notes/quartic-gauge.md) |
| 一次文献・新規性の比較 | [notes/literature.md](notes/literature.md)、[papers/references.bib](papers/references.bib) |
| 計算の入口・証明書・確認範囲 | [docs/reproduction.md](docs/reproduction.md) |

研究ノートの主張索引に、これまでの有効な結果と証明の所在を保持する。README と研究方針には長い主張一覧や全計算の実行列を重複させない。

## 組版と計算

Python の依存は [requirements.txt](requirements.txt)。基本の整合性検査と主稿の組版はリポジトリ直下で行う。

```sh
python3 -m pip install -r requirements.txt
python3 scripts/verify_structure.py
latexmk papers/nc-mukai-umemura.tex
```

分類計算は [verify_classification.py](scripts/verify_classification.py)、逆 Serre 条件は [verify_inverse_serre.py](scripts/verify_inverse_serre.py)。課題別のコードと証明書の一覧、必要な引数、今回実行した範囲は [再現手順](docs/reproduction.md) にまとめる。構造の簡単な検算を全証明の検証と扱わない。

LuaTeX-ja を含む TeX Live / MacTeX、LuaLaTeX、latexmk、BibTeX を使う。PDF と SyncTeX は `build/`、Git では非追跡。VS Code ではリポジトリ全体を開き、設定済み LaTeX Workshop レシピを用いる。GitHub Actions は使用しない。

## 研究間の関係と主張の扱い

本研究は指数1・種数12、Euler degree22 の型を扱う。指数2の次数1・2を扱う nc-del-pezzo、Euler degree40 の nc-v5 とは数値型を区別する。他研究の未公表の定理を入力にはしていない。全体の入口は [research-hub](https://github.com/uedakazushi/research-hub)。

MU 量子化の存在は Pym の既知の例である。既存一般定理の適用、本文の証明、今回の独立点検、計算機補助証明、新規性の最終確認を区別する。形式証明器と独立した人手による全体確認は未実施。切断環の qgr、有限次元 tilting 模型、内在的 Serre 反標準環の未証明の比較を同一視しない。
