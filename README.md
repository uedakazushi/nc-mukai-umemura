# 非可換 Mukai–Umemura 三様体

2026-12-05 / v0.4

**最初に [現行研究方針](00_research_plan.md) を読む。最優先目標は、genus 12 の prime Fano 三様体の Faenzi 型と同じ数値型を持つ AS-regular Z 代数の全分類である。** 添字を保つ同型を最初の分類関係とし、全対象を覆う構成、AS 条件、同型判定、全成分と交差を目指す。Mukai–Umemura 三様体の既知の Jordanian 量子化、導来圏の剛性、二十面体中心の成果を分類の入力として保持する。

主原稿は日本語 LuaLaTeX の [papers/nc-mukai-umemura.tex](papers/nc-mukai-umemura.tex)。正本はこのリポジトリの `main`。本稿は公表用研究草稿であり、ポータル掲載・arXiv・投稿・受理は未実施である。

## 現在の中心結果

| 内容 | 状態と範囲 |
| --- | --- |
| MU の Jordanian 量子化の存在 | **既知**。Pym, *Quantum deformations of projective three-space* (2015), §4 Example 4.4 に明記されている。存在だけを新規性に数えない。 |
| 切断環の代数化と有限性 | UDF、局所冪零性、重み filtration から平坦・有限生成・strong Noether 性を再導出。 |
| 最高重み環と Euler 補正模型の中心 | `R^U=C[z,f,g,h]/(h²+g³+zf⁵)`、補正模型の中心 `C[p,q,r]/(r²+q³+p⁵)`、中心次数 `(6,10,15)` を証明。古典的不変式論と一般中心定理の具体化であり、独立の先行性は未確認。 |
| smooth proper な導来模型 | Faenzi の同変 tilting 束から41次元代数 `B_t` を構成。四頂点の相対 bar 解消により全パラメーターで証明。 |
| 次数22の非可換 Fano minifold | 相対 mutation、トーラス作用と半連続性により geometric helix を全ファイバーに延長。一定の Euler 行列の最大冪単性と併せて Loginov–Orlov の条件を証明。内在的 Serre 反標準環の Hilbert 級数も計算。 |
| 非零量子化の剛性 | **計算機補助証明**：`HH^i(B_τ)` の次元は `τ≠0` で `(1,1,0,4)`。有理数上の積・結合律と、有限体上の非零小行列式から標数零の `HH²=0` を証明。 |
| AS-regular な helix Z 代数 | geometric helix から大域次元4・AS index4・多項式成長の代数 `a_τ` を構成。De Deken–Lowen の定理で有限 thread `B_τ` と形式変形を同一視し、非零点の剛性を移す。Pym の切断環 `A_τ` との比較とは別。 |
| 可換点を通る複数成分 | 固定した四頂点・Hom 次元の積のスキームで、非零量子化の開軌道の閉包は247次元の既約成分。MU 点の局所次元は254以上なので、可換変形を含む別成分がある。**少なくとも二成分**であり、全成分の分類ではない。 |
| 非可換成分と可換幾何の交わり | 指定した Faenzi 型の数値標識を持つ滑らかな V22 locus との**集合としての交わりは MU の軌道だけ**。KPS の自己同型群の分類と軌道次元で証明。交差のスキーム構造は未決定。 |
| 可換方向への混合高次障害 | 剛性と表現論から、量子化方向の Hochschild スペクトル系列の `d₂:V₈→V₁₂` が非零の Cartan 積で単射と証明。全 Kuranishi 写像は未決定。 |
| Hochschild Gerstenhaber 構造 | `HH¹` の生成元は四次元 `HH³` 上で一つの長さ4の冪零 Jordan block として作用。正次数の cup 積は全て零。 |
| 可換 Fano 三様体による実現の不存在 | 非零 `Perf_l(B_τ)` は、滑らかな可換 Fano 三様体の導来圏とは同値でない。Hochschild homology と cohomology による証明。 |

**未解決の核心：** MU 点の成分の総数・交差のスキーム構造・全局所変形環、切断環の射影圏 `qgr(A_τ)` と有限次元模型 `Perf_l(B_τ)` の有限パラメーターでの導来同値、内在的 Serre 反標準環と Euler 補正模型の同定。helix Z 代数と有限 thread の形式比較は証明したが、明示的切断環との未証明の比較を通じて結果を移してはいない。新規性の最終確認は未了である。

ここで「可換 locus」は可換な三様体に由来するという意味であり、その tilting 代数自体の可換性ではない。非零量子化はすべて同型で剛的だが、その開軌道の閉包には可換 MU が入る。これを、二つの異なる点を保つ分離的な粗モジュライの図へそのまま読み替えない。

## 現行資料

- [研究方針](00_research_plan.md)：到達点、優先順位、具体的な次の一手、一般研究原則・保存許可。
- [主原稿](papers/nc-mukai-umemura.tex)：定理、十分な証明、残る構造問題。
- [研究ノート](notes/research_notes.md)：論文外の着想、計算の意味、障害、研究の再開先。
- [先行研究と新規性の比較](notes/literature.md)：一次資料の参照箇所・適用範囲・未確認点。
- [再現手順と検証状態](docs/reproduction.md)：数学、計算、組版、保存を区別した確認範囲。
- [Hochschild 計算](scripts/compute_hochschild.py) と [小行列式証明書](certificates/hochschild_t1_mod1009.json)。

## 再現

```sh
python3 -m pip install -r requirements.txt
python3 scripts/verify_structure.py
python3 scripts/compute_hochschild.py --check-certificate certificates/hochschild_t1_mod1009.json
latexmk papers/nc-mukai-umemura.tex
```

LuaLaTeX・LuaTeX-ja を含む TeX Live / MacTeX と `latexmk` が必要。PDF と SyncTeX は `build/` に生成され、Git では追跡しない。VS Code ではリポジトリ全体を開き、LaTeX Workshop の設定済みレシピを使う。実際の今回の組版状態は [再現手順](docs/reproduction.md) を参照する。

## 他研究との分担

本研究は指数1・種数12の MU 三様体を扱う。指数2の次数1・2を扱う `nc-del-pezzo` の研究とは対象を区別する。他研究の未公表の定理を入力にはしていない。全体の入口は [research-hub](https://github.com/uedakazushi/research-hub) であり、詳細な証明と課題は本リポジトリを正本とする。
