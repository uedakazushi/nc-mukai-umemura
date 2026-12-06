# 非可換 Mukai–Umemura 三様体：先行研究と適用範囲

2026-12-06 / v0.19

研究方針は [00_research_plan.md](../00_research_plan.md)、証明の正本は [主原稿](../papers/nc-mukai-umemura.tex)、書誌情報は [references.bib](../papers/references.bib) に置く。本書の引用キーは BibTeX と共通である。以下の節・定理番号は、特記しない限りリンク先で確認した版による。文献PDFの生成日、arXiv投稿日、オンライン公開日、巻号の刊行年を区別する。

## 層性判定に使う既知補題

Stacks Project, Tag 00N0, Lemma 10.102.8（Acyclicity lemma）を一次本文で確認。CM次元3・長さ3以下の自由複体・負コホモロジー有限長という特別な場合を統一排除ノート§6で使用する。既知結果の適用であり、ASから有限支持が従うとはしていない。[原文](https://stacks.math.columbia.edu/tag/00N0)。

## 統一的な排除原理で用いる比較

Hitching–Hoff–Newstead, *Nonemptiness and smoothness of twisted Brill–Noether loci*, Ann. Mat. Pura Appl.200 (2021),685–709（`HHN21`）、[DOI](https://doi.org/10.1007/s10231-020-01009-x)、[arXiv:1804.01260v2](https://arxiv.org/pdf/1804.01260) の§3.3、Proposition3.5、Corollary3.6を一次本文で確認した。cup productの双対がPetri traceであることは既知であり、本稿の新しい一般原理として扱わない。同論文の一般曲線・一般束の単射性を、本研究の特殊な束の全射性へ流用しない。

Beauville00, Propositions3.1,3.3の線型行列式表示と曲線上の線束の対応を照合した。本稿 `uni:spectral-bundle` は全閉点で余階数一という明示的仮定から可逆層を直接構成し、特異・非被約曲線を含めて必要な比較を証明する。`uni:picard-petri` の本数値型の端点Extへの適用、対称性によるMU認識、障害の完全列の独立した先行性は未確認。ample twistに閉じた例外部分圏からの生成・滑らかさは標準的議論の帰結とする。


完全Yoneda–Petri・余因子四次式の双対性には Stacks [Tag 0AA4](https://stacks.math.columbia.edu/tag/0AA4)（Cartier divisorの右随伴）と [0FY7](https://stacks.math.columbia.edu/tag/0FY7)（proper GorensteinのPerf上のSerre関手）を用いる。2026-12-06に一次本文を確認した。反射側のperfect複体化、35–50–15および14–17–3の端点障害への適用を本文で直接証明する。曲線Petri理論一般の新規性は主張しない。

数値群の四座標計算には Baum–Fulton–MacPherson, *Riemann–Roch for singular varieties*, Publ. Math. IHÉS45 (1975),101–145（BFM75、[DOI](https://doi.org/10.1007/BF02684299)）のIntroduction Corollary p.103とChapter IV Proposition1.4 p.132を[一次PDF](https://www.numdam.org/article/PMIHES_1975__45__101_0.pdf)で確認した。lciではTodd classがvirtual tangentのTodd classとなることが入力である。Picard平滑化には Stacks [0C6Q](https://stacks.math.columbia.edu/tag/0C6Q), Lemma37.4.1と [0886](https://stacks.math.columbia.edu/tag/0886), Proposition30.25.4を使い、rank・degreeの補足は[0B5B](https://stacks.math.columbia.edu/tag/0B5B)の一般曲線RRで確認した。

BKMModels26 Proposition B.6のlci・反標準・次数22・H^{>0}(O)=0を再確認した。同命題の「projectively normal」の証明は制限写像の全射性を示しており、それだけから全fiberの整性を追加してはならない。本稿は整なfiberに限定し、平滑化からPic=ZHを別に証明する。Serre自動一致への反例に用いるBeilinson代数の3RI性は[HIO14一次PDF](https://opperman.folk.ntnu.no/n-repinf.pdf), Example2.15, pp.8–9の既知の例である。blow-up例と条件付き比較判定の独立した先行性は未確認。

旗のminor ideal・Hilbert–Burch長さ・核直線の次数は標準的な行列式と曲線の計算を入力とし、本稿では必要部分を直接証明する。二旗の左右の共通完全交叉残余の同定と、本型への統一排除としての独立した新規性は未確認である。

## 1. 研究の位置を決める既知結果

**Mukai–Umemura 三様体の Jordanian 量子化の存在は既知である。** Pym15, §4 Example 4.4 がこの三様体を明示している。局所冪零性によって形式級数が各入力について有限和となること、代数的パラメーターへ特殊化できること、非零パラメーター間の同型も同論文の一般構成に含まれる。したがって「各 Poisson 構造を代数化できる」「初めて非可換 MU を構成した」という主張を新規性の根拠にしない。

現在の成果候補は、既知の量子化を具体的に調べた際の、Euler 補正に伴う次数付き中心の変化、二十面体不変式による整モデルと Ore 表示、有限次元導来模型の非零量子化の剛性、幾何的 helix の保存による degree $22$ の非可換 Fano minifold 性、および量子化方向の Hochschild スペクトル系列の非零 Cartan 微分 $d_2:V_8\to V_{12}$ である。これらの証明・計算と、独立した先行性の確認は別の状態である。特に中心の一般原理は BL26、不変式そのものは古典的であり、それらの適用だけを一般的新理論と位置付けない。

| 論点 | 確認した先行研究 | 本研究で必要な追加内容 |
|---|---|---|
| MU の代数的 Jordanian 量子化 | Pym15, Lemma 3.3, §4 Lemma 4.1, Example 4.4 | 存在を既知として採用し、内部構造を求める |
| solvable pair の中心・自己同型・局所化 | BL26, Lemma 2.9, Theorem 2.17, Proposition 2.33 | MU の最高重み環、次数、Euler 補正を明示する |
| 二十面体不変式・共変式 | Fisher12, Theorem 3.3; Nash14, §2; Prokhorov92, p.225 | 切断環への延長と中心条件を組み合わせる |
| ほぼ等質な SL2 三様体の Cox 環 | Vezier20a, Theorem 3.2.3; Vezier20b, §5.4 | 本例の表示を独立に証明し、量子化との関係を調べる |
| MU の同変完全強例外列 | Faenzi04, Lemma 7.1, Proposition 8.3 | End 代数の積を明示し、量子化後の Hochschild 複体を計算する |
| 非可換 Fano / minifold | BP94, Proposition 1.5; Orlov26; LoginovOrlov26a/b | 有限次元模型で geometric helix の保存を証明し、明示的切断環との比較を残す |
| helix Z 代数と有限 thread の形式変形 | Polishchuk11 §1; ELO11 Proposition 6.7 / Theorem 8.11; DDL11 Theorems 5.13 / 5.15 | 既知の比較を本模型へ適用し、計算した剛性と局所可約性を移す |
| 非可換成分と可換 V22 locus の交点 | KPS18 Theorem 1.1.2; Polishchuk11 Theorem 1.2 | 固定数値標識の積のスキームで軌道次元を比較し、集合としての交点を MU に限定する |

## 2. Universal deformation formula と次数付き代数

### CGG89 と GZ98：構成自体の出典

Coll–Gerstenhaber–Giaquinto, *An explicit deformation formula with noncommuting derivations* (1989) が二次元可解 Lie 代数の変形公式の出典である。**原論文本文は未取得**であり、書誌と帰属を Pym15・GZ98・BL26 の文献欄から照合した。原論文の未読の定理番号は付さない。

Giaquinto–Zhang, *Bialgebra actions, twists, and universal deformation formulas*, J. Pure Appl. Algebra 128 (1998), 133–151, [arXiv:hep-th/9411140](https://arxiv.org/abs/hep-th/9411140), [本文](https://arxiv.org/pdf/hep-th/9411140) では、module algebra の twist と二次元可解 Lie 代数の UDF を扱う。Theorem 2.20 は関連する対称化された公式を与える。入力代数が可換であることは一般的 twist 構成の必須条件ではなく、同変 End 代数にも適用できる。ただし、この事実を任意の全加群圏間の同値と読み替えてはならない。

### 相対逆twistと全completion分類で追加した内容

GZ98 の Definition 1.2 / Theorem 1.3 は twisting element とmodule algebraの結合性を扱う。2026-12-05に上記arXiv本文の該当箇所を再確認した。そこから、未知のcompletionすべてにBorel作用が存在することや、通常の相対変形の剛性が保存されることを自動的に結論しない。

主稿 `juc:relative-untwist` では、既知のA,BのH作用と未知CのGa作用だけで相対逆twistを構成し、三重tensorの二表示からincidenceを保存する。`juc:schur` はtrace分裂により通常Schurを、`juc:decorated-tangent` は作用素も動かす接空間から通常の相対剛性を保存する。これをMU第一関係の全分類へ適用したJordanian第一関係の全分類は、一般UDFの存在定理と区別する。正則型の独立した明示標準形も本文に記載した。これらの個別の先行性は最終確認前である。

量子化直線上の族の一意性には、Stacks Project [Tag 05W1](https://stacks.math.columbia.edu/tag/05W1), Lemma 67.38.9（algebraic spacesのunramified射の対角はopen immersion）を用いる。sectionを対角のbase changeとして開埋込みとし、全閉fiberの一意性から同型を得る。scheme版は [Tag 024T](https://stacks.math.columbia.edu/tag/024T), Proposition 41.6.1。両一次資料を2026-12-05に確認した。商は第一関係のframingとparameterを残したものである。

### Pym15：MU への適用は明示済み

Pym, *Quantum deformations of projective three-space*, Adv. Math. 281 (2015), 1216–1241, [arXiv:1403.6444](https://arxiv.org/abs/1403.6444), [本文](https://arxiv.org/pdf/1403.6444) を確認した。

- Lemma 3.3 は、片方の導分が局所冪零ならば UDF の各積がパラメーターの多項式となることを示す。
- §4 Lemma 4.1 は、射影多様体への affine 群の作用と同変 ample line bundle から切断環を量子化する。Fano の反標準線束も対象となる。
- **Example 4.4 が Mukai–Umemura 三様体を明記する。** 同変イデアル・部分多様体・層を変形する枠組みも §4 にある。
- Example 4.5 は MU の同変束と Hitchin の構成を述べ、Painlevé VI との関係の研究を提案する。したがって「量子 MU と Painlevé を結ぶ」という着想自体にも先行性がある。

同論文の二元十二次形式の射影軌道模型と、完全反標準線形系の模型は区別する。後者は $R_1=\mathbb C\oplus\operatorname{Sym}^{12}\mathbb C^2$ による $\mathbb P^{13}$ への埋込みである。Pym の一般的な同変切断環の構成はこの完全反標準環にも適用できる。非零パラメーター間の同型は、本稿では重みトーラス作用を用いて直接証明する。

### LS19：多項式環の場合の詳細な構造

Lecoutre–Sierra, *A new family of Poisson algebras and their deformations*, Nagoya Math. J. 233 (2019), 32–86, [arXiv:1611.04306](https://arxiv.org/abs/1611.04306), [本文](https://arxiv.org/pdf/1611.04306) は、多項式環上の単一 Jordan block の solvable pair から $R(n,a)$ を構成する。

参照箇所は Proposition 2.2（代数化）、Corollary 3.6（strong Noether 性）、Theorem 3.8（AS-regular）、Theorem 4.2（固定 $n$ での Zhang twist）、Corollary 4.17（Calabi–Yau パラメーター）、Theorem 6.1（点スキームの被約部分）、Theorem 7.1（素スペクトル）、Theorem 8.11（商斜体）である。Theorem 6.1 の結論は次数 $1,\ldots,n$ の有理正規曲線からなる**被約部分**であり、点スキーム全体の scheme 構造の決定ではない。

MU の $\operatorname{Sym}^{12}$ 成分上の線形導分は、符号・反対代数・基底の規約を調整すると $R(12,-6)$ 型の周囲の多項式代数に対応する。しかし反標準切断環はその特異な商である。周囲の AS-regular 性、点スキーム、Nakayama 自己同型を商へ無条件に移してはならない。

### BL26：一般的な定理と多項式環限定の定理

Beck–Lecoutre, *Rank two Artin–Schelter regular algebras from noncommuting derivations*, J. Noncommut. Geom. 20 (2026), 1225–1277, [出版本文](https://ems.press/journals/jncg/articles/14299871), [arXiv:2402.09832](https://arxiv.org/abs/2402.09832) を確認した。

著者の規約は $[\Delta,\Gamma]=\Delta$ と

\[
a*b=\sum_{n\ge0}\Delta^n(a)\binom{\Gamma}{n}(b)
\]

である。本稿の $[H,E]=E$ と

\[
a\star_t b=\sum_{n\ge0}\frac{t^n}{n!}H^{\overline n}(a)E^n(b)
\]

は、$\Delta=-tE,\ \Gamma=-H$ とした**反対代数**に一致する。中心の適用にはこの反対代数は影響しないが、Ore 関係式や Nakayama の符号には注意が必要である。

| 参照箇所 | 内容と適用範囲 |
|---|---|
| Lemma 2.9 | 整域、$\Delta\ne0$、$\ker\Delta\ne\ker\Gamma$ のもとで、量子中心・Poisson 中心を共通核で与える |
| Theorem 2.17, Lemma 2.18 | $(1+\Delta)^a$ の自己同型と加法的合成則、$\log(1+\Delta)$ の導分性 |
| Proposition 2.22 | filtration と semiclassical structure |
| Proposition 2.33 | 局所 slice を用いる Ore 拡大表示 |
| Proposition 2.34 | 商斜体に関する追加結果。多項式・線形・対角化等の仮定を確認して用いる |
| Theorem 5.5, Corollary 5.6 | 多項式環・線形 solvable pair の AS-regular 性 |
| Theorem 8.9, Corollary 8.12 | 対角化等を仮定した Nakayama / Calabi–Yau 判定 |

前半の一般的な中心・自己同型・slice の結果は本研究で利用できる。後半の AS-regular / Calabi–Yau 結果を MU の特異な反標準 cone に直接適用しない。本稿の中心判定と slice 表示には、適用条件を見える形にした独立の証明も置く。

### Zhang96、AZ94、Dolgushev09

Zhang96, *Twisted graded algebras and equivalences of graded categories*, Proc. London Math. Soc. 72 (1996), 281–311, [DOI](https://doi.org/10.1112/plms/s3-72.2.281) と AZ94, *Noncommutative projective schemes*, Adv. Math. 109 (1994), 228–287, [DOI](https://doi.org/10.1006/aima.1994.1087) は、出版社の書誌・要旨を確認した。**原論文の本文全体は未取得**である。Zhang twist の具体的適用は LS19, Theorem 4.2 および Pym15, §2.2 の確認可能な説明と、本稿の直接計算で支える。読んでいない原論文の個別定理を確認済みとは記さない。

Dolgushev09, *The Van den Bergh duality and the modular symmetry of a Poisson variety*, Selecta Math. 14 (2009), 199–228, [arXiv:math/0612288](https://arxiv.org/abs/math/0612288), [本文](https://arxiv.org/pdf/math/0612288), Theorem 3 は、滑らかな affine 多様体、平凡な標準束、形式量子化という設定で unimodularity と双対化 bimodule を結ぶ。この定理は**形式 Poisson 類全体**を対象とする。特異な切断環の有限パラメーター量子化や、先頭 Poisson 項だけの発散計算から Calabi–Yau 性を結論する根拠にはならない。

## 3. MU の幾何・Poisson 構造・導来模型

### 古典的幾何と Donaldson の二つの資料

MU83, Mukai–Umemura, *Minimal rational threefolds*, LNM 1016 (1983), 490–518, [DOI](https://doi.org/10.1007/BFb0099976) は書誌を確認した。**原章の本文は未確認**である。実際に用いる開軌道、反標準切断、表現論的模型は以下の本文で確認した。

- Donaldson07, *A note on the α-invariant of the Mukai–Umemura 3-fold*, [arXiv:0711.4357](https://arxiv.org/abs/0711.4357), [本文](https://arxiv.org/pdf/0711.4357)：§3 の幾何的記述。開軌道 $\mathrm{PGL}_2/A_5$ と不変な反標準境界の構造を用いる。
- Donaldson08b, *Kähler geometry on toric manifolds, and some other manifolds with large symmetry*, Handbook of Geometric Analysis No.1, ALM 7 (2008), 29–75, [arXiv:0803.0985v2](https://arxiv.org/abs/0803.0985v2), [本文](https://arxiv.org/pdf/0803.0985)：§5.1 の $\mathbb C\oplus V_{12}$ による模型と §5.3 の変形表現 $V_8$。ここで $V_d=\operatorname{Sym}^d\mathbb C^2$。

Donaldson08b の arXiv 版 §5.1 にある中間の表現分解には次元が合わない項がある。使用する正しい分解は

\[
\Lambda^3 V_6=V_{12}\oplus V_8\oplus V_6\oplus V_4\oplus V_0,
\qquad V_2\otimes V_6=V_8\oplus V_6\oplus V_4.
\]

前者は次元 $35$、後者は次元 $21$ であり、文字の直接計算でも確認できる。反標準切断の結論 $R_1=V_0\oplus V_{12}$ は整合する。arXiv v2 の改訂履歴にある別節の修正と、この箇所を取り違えない。

### LPT13 と BFT21：Poisson 錐と軌道空間を区別する

Loray–Pereira–Touzet, *Foliations with trivial canonical bundle on Fano 3-folds*, Math. Nachr. 286 (2013), 921–940, [arXiv:1112.3871v3](https://arxiv.org/abs/1112.3871v3), [本文](https://arxiv.org/pdf/1112.3871) の Table 1、§8、Remark 8.2、§9 を確認した。MU の affine 型成分の射影パラメーターは一次元であり、$h^0(\bigwedge^2T_X)=3$ である。著者サイトにある古い版とは表・成分数が異なる箇所があるため、本研究では arXiv v3 を参照版とする。

Belmans–Fatighenti–Tanturri, *Polyvector fields for Fano 3-folds*, Math. Z. 304, Article 12 (2023), [arXiv:2104.07626v3](https://arxiv.org/abs/2104.07626v3), [本文](https://arxiv.org/pdf/2104.07626), [出版版](https://doi.org/10.1007/s00209-023-03261-2) は、Fano 三様体の polyvector cohomology を比較する主要資料である。引用キー `BFT21` は初稿年を含むが、刊行年は 2023 年とする。

Example 2.7 は $\mathbb P(\operatorname{Pois}(X_{\mathrm{MU}}))\subset\mathbb P^2$ を一点と記している。しかし生のパラメーター空間として正しいのは、$\mathfrak{sl}_2$ の nilpotent cone の射影化である**滑らかな二次曲線 $\mathbb P^1$**である。非零 Poisson 構造の自己同型軌道が一つ、という主張とは両立する。LPT13 の Table 1 と Schouten 括弧の直接計算に基づき、原稿ではパラメーター空間と軌道商を明確に区別する。

Pym18, *Constructions and classifications of projective Poisson varieties*, Lett. Math. Phys. 108 (2018), 573–632, [公開本文](https://pmc.ncbi.nlm.nih.gov/articles/PMC5818673/) は全体像の補助資料である。MU の量子化の優先権は、総説からの推測ではなく Pym15 の明示的な例で判断する。

### Kuz96 と Faenzi04：一般 $V_{22}$ と MU での適用

Kuznetsov, *An exception set of vector bundles on the varieties $V_{22}$*, Vestnik Moskov. Univ. Ser.1 Mat. Mekh. (1996), no.3, 41–44, [書誌・原文](https://www.mathnet.ru/eng/vmumm2012) の四頁のロシア語本文を確認した。Theorem 3 の強例外列はパラメーター空間の稠密部分集合に対する主張である。最終頁の注意は、より広い範囲の例外列の存在を述べる際にも MU に対応する $X_{a_0}$ を例外として残している。したがって Kuz96 だけを引用して、MU 上の完全強例外列が確認できたとはしない。書誌の英題は MathNet の表記を採用した。

Faenzi, *Bundles over Fano threefolds of type $V_{22}$*, Ann. Mat. Pura Appl. 186 (2007), 1–24, [著者本文](https://dfaenzi.perso.math.cnrs.fr/publis/v22.pdf), [DOI](https://doi.org/10.1007/s10231-005-0161-9) を確認した。引用キー `Faenzi04` に対して刊行年は 2007 年とする。

一般 $V_{22}$ に対する主定理だけでは、特別な MU への適用は済まない。Lemma 7.1 の強例外性と **§8 Proposition 8.3 の MU への適用**を併せて用いる。同変 Hom 空間・積の入力は §6 の式 (6.1), (6.3), (6.8)、§8 の式 (8.2) 等にある。現行原稿の有限次元模型は、この幾何学的同定と、独立の積・導分・Hochschild 複体の検証を分けて記述する。

### BP94：中央ファイバーの幾何的 helix

Bondal–Polishchuk, *Homological properties of associative algebras: the method of helices*, Russian Acad. Sci. Izv. Math. 42 (1994), 219–260, [一次資料](https://www.mathnet.ru/eng/im877), Proposition 1.5（英訳 p.225）を確認した。強例外列で生成される helix において、全ての $i<j$ で負次数の Hom が消えれば、その helix は geometric であるという判定である。英語 PDF を取得して該当本文を確認した。Proposition 3.3（p.231）は、滑らかな射影 $n$ 次元多様体上の完全例外 coherent sheaf 列が geometric であることと、その長さが $n+1$ であることの同値を直接述べる。

Faenzi の四項の完全強例外列は束からなり、$\dim X=3$ なので helix の周期は $T_{i+4}=S^{-1}(T_i)[3]=T_i\otimes\omega_X^{-1}$ となる。従って全ての helix 項は束であり、負次数 Hom が消えるため BP94 の判定が適用できる。Faenzi §8.1 はこの周期と変異を具体的な完全列で記述している。この議論は「強例外列なら一般に geometric」と仮定するものではなく、長さと次元の一致、および中央ファイバーで全項が束であることを使う。

### KuzFano09：任意の滑らかなV22の完全例外列

Kuznetsov, *Derived categories of Fano threefolds*, Proc. Steklov Inst. Math. 264 (2009), 110–122, [DOI](https://doi.org/10.1134/S0081543809010143), [書誌](https://www.mathnet.ru/eng/tm800), [arXiv:0809.0225](https://arxiv.org/abs/0809.0225), [本文](https://arxiv.org/pdf/0809.0225) の§4.1、Theorem 4.1（arXiv v1 p.6）を2026-12-05に確認した。任意のsmooth prime X22に対し、Mukai束E2,E3とQ=V/E3を用いた(Q(−H),E3*(−H),E2,O)がfull exceptionalである。古いKuz96の稠密部分集合に限定された主張とは適用範囲が異なる。Polishchuk §1(1.1)による三回のhelix rotation、rank2のE2(H)=E2*、逆順双対から本稿の(E2,U,Q*,O)を得る。さらにhelix定理を適用して高次Ext消滅を保証し、fullという語だけからstrong性を推測しない。

`rev:constant-beta-existence` はこの既知の入力を滑らかな交代第二net全体に適用し、同定理のHom次元3とtautological完全列から第二積が元のβとなることを符号込みで明示する。第一netの全域一意性や対称化はこの文献の結論には含めない。

### Polishchuk11、ELO11、DDL11：very strong と形式変形比較

Polishchuk, *Simple helices on Fano threefolds*, Canad. Math. Bull. 54 (2011), 520–526, [DOI](https://doi.org/10.4153/CMB-2010-106-x), [本文](https://arxiv.org/pdf/0710.4195) の §1、式 (1.1) を確認した。smooth V22 を含む b2=1, b3=0 の Fano 三様体には完全例外束列があり、長さ4の列を反標準 twist で延長すると geometric / simple helix になる。前向きの非零次数 Hom がすべて消える、という本稿の very strong の意味を満たす。Theorem 1.2 は同じ K0 類の例外束の一意性を、反標準 twist との Ext1 消滅のもとで与える。本例で数値類から K0 類へ進める理由は、完全例外基底の Euler 行列が unimodular であることである。

Efimov–Lunts–Orlov, *Deformation theory of objects in homotopy and derived categories III: abelian categories*, Adv. Math. 226 (2011), 3857–3911, [本文](https://arxiv.org/pdf/math/0702840) の Proposition 6.7、Theorems 8.11 / 8.13 / 8.14、Proposition 8.21 を確認した。geometric helix の Z 代数は Koszul、co-Koszul、大域次元は thread 長であり、Koszul dual の Frobenius 条件から AS-Gorenstein 性を得る。本模型では長さ4で、一定の Euler 行列から三次の Hom 成長・累積四次成長が従う。Noether 性や coherence はこれらの結論の仮定ではない。同論文 Remark 8.23 は coherence を追加問題として明記する。

De Deken–Lowen, *Abelian and derived deformations in the presence of Z-generating geometric helices*, J. Noncommut. Geom. 5 (2011), 477–505, [DOI](https://doi.org/10.4171/JNCG/83), [一次本文](https://ems.press/content/serial-article-files/30497) を確認した。Theorem 5.13（pp.501–502）は helix の Artin 変形への一意な持上げを与え、(4) が geometric 性と前向き Hom の平坦性を保つ。Theorem 5.15（pp.503–504）は `Def_ab(C) ≃ Def_lin(a) ≃ Def_lin(B)` を与え、右の同値は有限 thread への制限である。Proposition 3.2、Lemmas 3.7–3.8 は局所有限・次数一生成の Z 代数の tails quotient を正当化する。

本稿での適用では、中央は Qcoh(X) と負の反標準 twist の ample sequence、非零点は ELO の QMod(a) と canonical helix を使う。各 thread は derived category を compact に生成し、前向き Hom が元の a を回復するので Z-generating 条件が成立する。この既知の比較により本研究の有限計算と成分の帰結が helix Z 代数に移る。比較定理自体を新規成果と扱わず、Pym の別の切断環 A との有限パラメーター比較へも読み替えない。

### KPS18：成分の境界に入る可換三様体

Kuznetsov–Prokhorov–Shramov, *Hilbert schemes of lines and conics and automorphism groups of Fano threefolds*, Japanese J. Math. 13 (2018), 109–185, [DOI](https://doi.org/10.1007/s11537-017-1714-6), [一次本文](https://arxiv.org/pdf/1605.02010) の Theorem 1.1.2（arXiv v3 p.5）を確認した。smooth V22 の無限自己同型群は、MU の PGL2、加法群型の Ga⋊μ4、乗法群型の Gm⋊μ2 に限る。他は有限であり、非 MU では h0(T)≤1 である。

本稿の固定 Hom 次元のスキームでは可換三様体の軌道次元が `248−h0(T)`、非零量子化の開軌道の次元が247になる。境界の次元は246以下なので非 MU の可換点は境界に入れず、標識した可換 locus との交わりは MU の軌道だけとなる（主稿 `mod:geometric-intersection`）。この帰結の先行性は未確認。スキームとしての交差や、全非可換成分の分類を KPS の定理から導いたとはしない。

## 4. 二十面体不変式、Cox 環、中心

### Klein 不変式の確認可能な出典

Fisher12, *The Hessian of a genus one curve*, Proc. London Math. Soc. 104 (2012), 613–648, [arXiv:math/0610403v2](https://arxiv.org/abs/math/0610403v2), [本文](https://arxiv.org/pdf/math/0610403), Theorem 3.3 は、Klein の不変式環の記述を与える。その $n=5$ が二十面体の場合である。

Nash14, *On Klein’s icosahedral solution of the quintic*, Expo. Math. 32 (2014), 99–120, [arXiv:1308.0955](https://arxiv.org/abs/1308.0955), [本文](https://arxiv.org/pdf/1308.0955), §2 の式 (2.4)–(2.7) は十二次・二十次・三十次不変式と Hessian / Jacobian の規格化を明示する。通常の規格化では

\[
T_{30}^2+G_{20}^3=1728F_{12}^5.
\]

主原稿では複素スカラーの変更によって $T^2+G^3+F^5=0$ とする。これは規格化の相違であり、定数 $1728$ を無説明に落とす操作ではない。Nash の多項式と Hessian / Jacobian の定数は、記載式を用いた有理数係数の記号計算でも照合した。

Prokhorov92, *Invariant submanifolds in spaces of binary forms*, Russian Math. Surveys 47 (1992), 224–225, [本文・書誌](https://www.mathnet.ru/eng/rm4557) の p.225 には、MU 軌道に対する二次 Hessian 共変式と三次 Jacobian 共変式が明記されている。したがって $f=zF\in R_1$、$g=z^2G\in R_2$、$h=z^3T\in R_3$ の構成は、MU と無関係な古典式の類推に留まらない。

Doyle–McMullen89, *Solving the quintic by iteration*, Acta Math. 163 (1989), 151–180, [著者本文](https://people.math.harvard.edu/~ctm/papers/home/text/papers/icos/icos.pdf), §5 は不変式と例外軌道の長さ $12,20,30$ を記述する。これらは葉の商 $[\mathbb P^1/A_5]$ の分岐次数 $5,3,2$ の出典となる。Hitchin10, *Vector bundles and the icosahedron*, Contemp. Math. 522 (2010), 71–87, [arXiv:0906.4208](https://arxiv.org/abs/0906.4208), §4 は MU・束・二十面体の別の幾何学的接続を与える。

### 一般的な Cox 環理論との比較

Vézier, *Equivariant Cox ring*, Transformation Groups 28 (2023), 1721–1774, [arXiv:2009.08675v2](https://arxiv.org/abs/2009.08675v2), [本文](https://arxiv.org/pdf/2009.08675), Theorem 3.2.3 は、rational complexity-one の同変 Cox 環の最大冪単不変式を生成元・関係式で扱う。Proposition 3.3.2 に trinomial ring の記述がある。引用キーは `Vezier20a`、刊行年は 2023 年とする。

同著者の *Cox rings of almost homogeneous $\mathrm{SL}_2$-threefolds*, [arXiv:2009.08676v2](https://arxiv.org/abs/2009.08676v2), [本文](https://arxiv.org/pdf/2009.08676), §5.4 は binary icosahedral stabilizer を含む。MU を名前で挙げる箇所は今回の本文検索では見つかっていない。MU は Picard 数一で反標準束が生成元なので、本研究の $R$ は Cox 環と一致し、$R^U$ はこの一般理論の具体例に位置付く。従って $R^U$ の可換な表示自体の新規性は主張しない。

### 現行原稿での具体化とその限界

[原稿の二十面体節](../papers/sections/icosahedral.tex) は、共変式と Hilbert 級数比較を用いて

\[
R^U=\mathbb C[z,f,g,h]/(h^2+g^3+zf^5),
\quad \deg(z,f,g,h)=(1,1,2,3),
\quad \operatorname{wt}_H(z,f,g,h)=(0,6,10,15)
\]

を独立に証明する。その後 BL26 型の中心判定を用い、非零量子化パラメーターで

\[
Z(A^{(0)})=\mathbb C[z],\qquad
Z(A^{(-1)})=
\mathbb C[p,q,r]/(r^2+q^3+p^5),
\quad \deg(p,q,r)=(6,10,15)
\]

を得る。ここで $A^{(-1)}$ は $H$ を $H-D$ に置き換え、$p=z^5f$、$q=z^8g$、$r=z^{12}h$ とした模型である。共通核の条件が $a=5b+8c+12d$ に帰着するため、中心上では追加の量子補正を必要としない。

この中心計算には原稿に証明があり、最高重み基底・次数・中心条件・Hilbert 級数の論理を点検した。**「Euler 補正した量子 MU の中心が次数 $(6,10,15)$ の $E_8$ 環になる」という具体的な記述の先行性は未確認**である。関連語を組み合わせた検索で同じ結果は見つからなかったが、検索不発は新規性の証明ではない。

$A^{(0)}$ と $A^{(-1)}$ の Zhang twist 関係と、中心が異なることは両立する。通常の次数付き環の中心は、射影圏の同値だけで不変とは限らない。また punctured cone の体積形式で $H-D$ が unimodular lift になることは、切断環の Calabi–Yau 性や、その偏極が圏の Serre 反標準偏極に一致することを単独では証明しない。

## 5. 2026 年の Fano minifold 論文との関係

### Orlov26：本文を確認できた定義と条件

Orlov, *Three-dimensional Fano minifolds*, Russian Math. Surveys 81 (2026), 391–393, [本文](https://www.mathnet.ru/eng/rm10306), [DOI](https://doi.org/10.4213/rm10306e) は全文 HTML を確認した。regular proper triangulated category $\mathcal D$、例外対象 $E$、Serre 関手 $S$ に対して $T=S^{-1}[n]$ と置き、

\[
R=\bigoplus_{p\ge0}\operatorname{Hom}(E,T^pE)
\]

という反標準環、高次 Hom の消滅、$\mathcal D\simeq\operatorname{qprf}(R)$ を用いて非可換 Fano の条件を定める。幾何学型の成長条件や minifold の条件はさらに別に課される。Theorems 2–5 は新しい degree $72$ の模型を扱う。

したがって本研究の四頂点有限次元代数 $B_t$ について、smooth proper 性と完全例外列、あるいは $\mathrm{HH}^2(B_t)=0$ だけでは、この意味の非可換 Fano を得たとは言えない。現行原稿では geometric helix の全ファイバーでの保存を別途証明し、この追加条件を満たす。Serre 関手から作る反標準環と明示的な切断環量子化 $A^{(\lambda)}_t$ の比較は未解決である。

### LoginovOrlov26a/b：一次本文で確認した射程

両論文の arXiv v1 の PDF と TeX ソースを取得し、Introduction、定義、主定理、MU に関する箇所を確認した。以下は全文の証明を独立検証したという意味ではない。

Loginov–Orlov, *Non-commutative Fano varieties and three-dimensional minifolds*, [arXiv:2609.39766v1](https://arxiv.org/abs/2609.39766v1), [本文](https://arxiv.org/pdf/2609.39766), 初稿 2026-09-30：Theorems I–II は geometric helix の Euler 行列の正値性と五つの mutation 類を与える。**p.4 は圏そのものの分類ではないことを明記している。** Definition 2.6 は smooth proper 性、長さ $n+1$ の完全例外列、生成する helix の geometric 性、$S^{-1}[n]$ の $K_0\otimes\mathbb Q$ 上の最大冪単性を要求する。Proposition 2.7 は geometric helix から Definition 2.1 の Fano 条件を導くため、本研究の次の比較に直接有用である。

**§7.1（p.36）は MU の affine 群による量子化を Pym15 Example 4.4 に明示的に帰属し、同節の変形が Definition 2.6 の minifold 条件を満たすことは証明しない、と記している。** したがって同論文を MU の量子化の minifold 性・Serre 幾何の証明として引用することはできない。

Loginov–Orlov, *Three-dimensional noncommutative Fano minifolds*, [arXiv:2610.31250v1](https://arxiv.org/abs/2610.31250v1), [本文](https://arxiv.org/pdf/2610.31250), 初稿 2026-10-22：Theorem A、Proposition B、Theorem C は $M_{72}(p,q)$ の代数と圏を構成する。Theorem C と Theorem 6.1 は geometric helix、Serre 関手、反標準環を具体的に与える。MU は Introduction で古典的 $X_{22}$ の特別例として挙げられるが、この構成の対象は degree $72$ である。

両一次本文の関連箇所と全文検索では、量子 MU の Hochschild コホモロジー、degree $22$ の量子化の $\mathrm{HH}^2$ 消滅、Cartan 微分の計算は見つからなかった。この限定された比較により、本研究の剛性・混合障害をこれら二論文の既知結果とみなす根拠はない。ただし、これは全先行文献に対する優先権の証明ではない。原稿では Euler 行列の分類、本研究の固定模型の形式的剛性、全 degree $22$ 非可換圏の分類を明確に分ける。

本研究の [helix 節](../papers/sections/helix.tex) は、中央ファイバーに上記の BP94 判定を適用し、相対変異を有限回の cone で構成する。各固定対の derived Hom は $\mathbb C[t]$ 上完全であり、非零次数の導来ファイバーのコホモロジーが消えない場所は閉集合である。元の $\mathrm{SL}_2$ トーラスは $t\mapsto s^2t$ として作用し、非零点全体に推移的に作用する。中央で消える条件の非消滅場所は従って空となる。この議論を各 helix 対へ個別に適用するので、無限個の開集合の共通部分の非空性を仮定しない。全ファイバーに geometric helix を得て、一定の Euler 行列から最大冪単性と degree $22$ を確認し、LoginovOrlov26a, Definition 2.6 / Proposition 2.7 の非可換 Fano minifold を得る。

この主張の対象は $\operatorname{Perf}(B_t)$ である。Pym の $\operatorname{qgr}(A_t)$ との同値は未証明なので、LO26a §7.1 に残された Pym の切断環模型の minifold 性がそのまま解決したとは記さない。内在的な Serre 反標準環には $\operatorname{qprf}$ 表示と古典的反標準環に等しい Hilbert 関数を得るが、積や中心が $A^{(0)}_t$ または $A^{(-1)}_t$ と一致するとは主張しない。

## 6. AS 型の大域的復元と局所量子化の比較

### BP / ELO と高次表現論

BP94 Theorems 4.2, 4.5 と ELO11 Proposition 6.7, Theorems 8.11, 8.13 の正逆の helix 構成を一次本文で確認した。大域次元と AS index が4である対象は、単純加群の有限分解を仮定すると Koszul になり、この逆復元が適用できる。全対象の同型類を四頂点 thread へ移す一般原理は既知理論であり、本研究の新規性に数えない。BP Proposition 5.1 の圏は socle の周期整合的な自明化を含むので、追加標識なしに strict 自己同型群まで有限 thread と一致すると主張しない。

Herschend–Iyama–Oppermann, *n-representation infinite algebras*, Adv. Math. 252 (2014), 292–342, [DOI](https://doi.org/10.1016/j.aim.2013.09.023), [arXiv:1205.1272](https://arxiv.org/abs/1205.1272), [著者本文](https://opperman.folk.ntnu.no/n-repinf.pdf)：Definition 2.7 / Proposition 2.9 と Theorem 4.35 を確認した。ν3=S[-3] の逆反復の次数零集中が 3RI 条件。高次 preprojective algebra は Gorenstein parameter1 の graded bimodule4-CY。Noether/coherence は後続の qgr 議論で別に課す条件であり、本復元に勝手に追加しない。四項をまとめる次数の parameter1 と元の Z 添字の AS index4 を区別する。

Grant–Iyama, *Higher preprojective algebras, Koszul algebras, and superpotentials*, Compos. Math. 156 (12) (2020), 2588–2627, [DOI](https://doi.org/10.1112/S0010437X20007538), [arXiv:1902.07878v3](https://arxiv.org/abs/1902.07878v3)：Definitions 3.4–3.5 / Remark 3.6 / Definition 3.8、Theorems 3.13–3.14、Corollary 4.3、Theorem 4.21 を確認した。四次 coevaluation tensor w の微分には符号付き循環和 `w−ρw+ρ²w−ρ³w` を用いる。ordinary cyclic class として符号を落とさない。3RI と Koszul の仮定から元の関係を二次 Jacobi 関係として回収できることが、I8 の明示的非 AS 反例の根拠である。

Faenzi04 Definition 3.2、Lemma 6.1、Remark 6.5、Corollary 6.8 は、対称 net Ψ から第一関係 ψ(A_F) を与える。MU の具体例は §8.2 / Proposition 8.3。従って可換 V22 の第一関係は対称化可能であり、本稿の明示的 MU net と整合する。既存の対称 net の幾何と、本稿で計算した非対称な Jordanian net・completion の局所一意性を区別する。

### 逆 Serre 検査・商空間の標準入力

Grant–Iyama20 Theorem 2.7 の Koszul 両側解消を一次本文で確認し、`Ext(DΛ,Λ)` の有限複体に使用した。Definitions 4.2、Theorem 4.5、Proposition 4.6 の n-hereditary 二分法と表現有限軌道の性質も確認した。本数値型の固定第一関係の有限性・MU completion の大域的一意性は、この解消と具体的な次元 `(1,49,98,64)` による帰結として区別する。

The Stacks project の [Tag 06PH](https://stacks.math.columbia.edu/tag/06PH)（自由な平坦・局所有限表示群作用の fppf 商と torsor）、[Tag 04GA](https://stacks.math.columbia.edu/tag/04GA)（有限型かつ相対微分零と非分岐性）、[Tag 03ZG](https://stacks.math.columbia.edu/tag/03ZG)（非分岐射の局所準有限性）を2026-12-05に一次本文で確認した。商 `U1/PGL7` の存在・非分岐性に使う。MU の同変性強制は商空間の存在に依存せず、開軌道と具体的な Lie algebra の分裂で証明した。

King, *Moduli of representations of finite dimensional algebras*, Quart. J. Math. Oxford (2) **45** (1994), 515–530、[一次本文](https://www.math.uni-bielefeld.de/~sek/sem/stability/king.pdf)：Definition 1.1とProposition 3.1を2026-12-05に確認した。本稿はθ(c,f)=f−cの半安定性を使用する。Schur性からこのθに対する半安定性を無条件に推論しない。defect一の残る三次元組はEuler形式による本文の初等的排除である。

### 候補数と有限認識の構成可能性

2026-12-05に Stacks Project [Tag 03H6](https://stacks.math.columbia.edu/tag/03H6)、[Tag 03JA](https://stacks.math.columbia.edu/tag/03JA)、[Tag 0903](https://stacks.math.columbia.edu/tag/0903)、[Tag 0ECX](https://stacks.math.columbia.edu/tag/0ECX) の一次本文を確認した。順に、準コンパクト代数空間のaffine étale全射被覆、準コンパクトな始域を持つ局所準有限射の普遍的fiber上界、構成可能かつ一般化安定な集合の開性、代数空間のChevalley定理を用いる。

主稿 `rec:uniform-candidate-count` はこれらの一般結果をQ=W/PGL7へ適用する。`rec:constructibility-equivalence` はAS集合A=∩|Q_N|について、構成可能性⇔開性⇔一様有限段階での認識を示す。開性から有限段階への移行は、étale atlas上の閉補集合の有限個のgeneric pointを使う直接証明である。候補数上界だけでは段数の上界は従わない。これらは標準的な代数幾何の帰結であり、一般理論自体を新規性として主張しない。

有限表示の代数族で全幾何学的AS点を被覆できればChevalleyにより構成可能性が従う。未知の全被覆やAS開性を既に証明したという意味ではなく、分類研究の論理順序を明確にする帰結として用いる。

### 全結合変形と Poisson pair

| 一次資料 | 確認した箇所と適用 |
| --- | --- |
| Keller, *Derived invariance of higher structures on the Hochschild complex*, 2003 preprint（著者版2018-05-16）[本文](https://webusers.imj-prg.fr/~bernhard.keller/publ/dih.pdf) | Theorem 3.2 / §4。tilting 同値を通じた Hochschild complex の B∞ 不変性。刊行誌は推測しない。 |
| Lowen–Van den Bergh, *Hochschild cohomology of abelian categories and ringed spaces*, Adv. Math. 198 (2005), 172–221 [DOI](https://doi.org/10.1016/j.aim.2004.11.010), [本文](https://arxiv.org/pdf/math/0405227) | Theorems 6.1, 7.5.1 / Corollaries 7.7.2–7.7.3。群だけでなく Ho(B∞) 内の比較。 |
| Van den Bergh, *On global deformation quantization in the algebraic case*, J. Algebra 315 (2007), 326–395 [DOI](https://doi.org/10.1016/j.jalgebra.2007.02.012), [著者本文](https://cantate.be/site/algebraic_quantization.pdf) | Theorems 1.1, 3.1 / Introduction (1.6)、Proposition 4.1、§7.5。Dolbeault模型・MC twist・自己同型との適合も確認。global formality、affine covering の線型圏、twisted associative deformation。 |
| Yekutieli, *Twisted deformation quantization of algebraic varieties*, Adv. Math. 268 (2015), 241–305 [DOI](https://doi.org/10.1016/j.aim.2014.09.003), [本文v5](https://arxiv.org/pdf/0905.0488) | Corollary 7.5 / Theorems 10.6, 11.1 / Corollary 11.2。係数環に自然な量子化、H1(O)=H2(O)=0 による ordinary/twisted の同型類比較。引用キー Yekutieli14 は確認した2014年v5を指し、書誌の刊行年は2015年。 |

Yekutieli の Poisson deformation は基礎可換多様体の変形も含む。H1(T)=0 を課して固定層上の star product に限定する Corollary 11.3 を本件へ適用しない。比較は Artin 係数環上の同型類 functor であり、自己同型群を含む strict な群oidの同値を無条件には述べない。

LPT13 Theorem 9.1 の指数1の場合は、非零 Poisson 構造を持つ滑らかな Picard数1 Fano 三様体が MU に限ることを実際に述べる。BFT21 Theorem A / Appendix A, MM1.10 は全V22でbivector cohomologyの族での不変性を与え、h0=3・高次零である。h0(−K)=14、h1(T)=6+h0(T)も同じ表と標準消滅から分かる。2026-12-05に親担当と独立担当がこの適用範囲を一次本文で確認した。

本稿はこれらに代数的Hilbert slice、指定された低次同型を保つlifting、excellent completionを加えてMUの被約hullを求める。さらに `loc:nonmu-classical-open` は、KPS18 Theorem1.1.2の非MUでh0(T)≤1という結果を使い、非MUの相対Poisson schemeの被約部分を零切断と認識する。例外Mukai束のétale局所延長による実際の族から、古典AS点だけを持つ77次元の開近傍を得る。非reductiveなAutの場合も不変sliceを仮定しない。既知Poisson分類・自己同型群分類を新規結果とはせず、この具体的なAS候補空間の認識の先行性は未確認とする。

`loc:jordanian-boundary-symmetry` のHH¹下界は軌道次元と境界次元の比較、`loc:residual-generic-reduction` はNoetherian空間の有限個の既約成分と開条件の一般点への安定性という一般論の帰結である。後者は全残余の一般点が非ASと判定された場合の有限判定であり、その仮定を既知文献から導いたものではない。

### 古典的 net の一般性・非退化性・滑らかさ


### Schreyer

Frank-Olaf Schreyer, *Geometry and Algebra of Prime Fano 3-folds of Genus 12*,
Compositio Math. **127** (2001), no. 3, 297–319.
DOI: https://doi.org/10.1023/A:1017529016445

- 著者 arXiv: https://arxiv.org/pdf/math/9911044
- 刊行版: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FE421C30C0D861DF6B742635B001E14C/S0010437X01000495a.pdf/div-class-title-geometry-and-algebra-of-prime-fano-3-folds-of-genus-12-div.pdf
- Theorem 1.1 / Corollary 1.2（刊行 pp.297–298、arXiv p.2）：全 prime V22 の三つの記述と、一般の入力からの逆構成。moduli 間の主張は双有理。
- Theorem 3.5（刊行 p.307、arXiv p.9）：Scorza 写像 M3→M3,even は双有理。忘却写像の次数36という主張と混同しない。
- §4、式 (4.1)（刊行 pp.307–308、arXiv p.10）：対称 4×4 線型表示の cokernel による theta characteristic。判別四次曲線が滑らかなら非有効な偶 theta characteristic。
- Lemma 4.1（刊行 p.308、arXiv pp.10–11）：**一般の net** の apolar algebra の Betti 表。rank-one quadric の不存在との iff は本文に書かれていない。
- Proposition 4.2（刊行 pp.308–309）：**一般の net** の syzygy から rank-2 bundle。線型 syzygy 行列の階数が低下する場合を証明中で明確に分ける。
- Theorem 5.1（刊行 p.311、arXiv p.13）：H(q) と isotropic Grassmannian の同定は **一般の net**。

刊行版 pp.307–309, 311 は PDF の画像を直接確認済み。文字コードが壊れて抽出されるため、機械抽出テキストだけに頼っていない。

### Mukai

Shigeru Mukai, *New developments in the theory of Fano threefolds: vector bundle
method and moduli problems*, Sugaku Expositions **15** (2002), no. 2, 125–150.
原著は『数学』**47** (1995), no. 2, 125–144。

- 著者掲載の英訳 PDF: https://www.kurims.kyoto-u.ac.jp/~mukai/paper/Sugaku_1995.pdf
- Definition 5.3 / Theorem 5.4（印刷 p.137、PDF p.13）：非退化性は
  P(N∧V*) が Gr(3,V*) と交わらないこと。単なる「全非零 skew form の rank が6」という定義ではない。
- 当該ページを実画像で確認済み。node 例を Theorem 5.4 の反例と呼ばない。

### Bayer–Kuznetsov–Macrì：models

Arend Bayer, Alexander Kuznetsov, Emanuele Macrì, *Mukai models of Fano varieties*,
J. reine angew. Math. **836** (2026), 111–162.
DOI: https://doi.org/10.1515/crelle-2026-0024

- arXiv v2: https://arxiv.org/pdf/2501.16157 （2025-06-27、45頁）
- 刊行版: https://www.degruyterbrill.com/document/doi/10.1515/crelle-2026-0024/pdf?licenseType=open-access
- Theorem 1.1（arXiv p.2）：全 smooth prime V22 は rank-6 skew net の等方 Grassmannian として得られる。より一般に factorial terminal を扱う。
- Definition 4.1（arXiv p.16）：g=12 での非退化性は全非零線型結合の rank が6。
- Proposition B.6（arXiv p.43）：この条件から lci Fano 三様体・次数22・ω=O(-1)、projective normality、H>0(O(t))=0 (t≥0) が従う。**滑らかさを結論しない**。
- §1.3（arXiv p.8）：Mukai Theorem 5.4 の smoothness criterion の証明を復元できなかったと明記。
- Proposition 4.5（arXiv pp.19–20）：prime genus12 K3 の Gushel image を含む skew net variety の一意性。含む三つの skew forms は Λ²V*→H0(Λ²U_S*) の核から復元される。
- Appendix A：Koszul–Borel–Bott–Weil の既存計算。以下の U と End(U) による twist の表そのものを明記した箇所は未確認なので、自前の有限計算として区別する。

刊行年、巻、頁、DOI は出版社で確認済み。定理の頁指定は明記した arXiv v2 のもの。

### Bayer–Kuznetsov–Macrì：bundles

Arend Bayer, Alexander Kuznetsov, Emanuele Macrì, *Mukai bundles on Fano threefolds*,
Compositio Math. **162** (2026), no. 1, 59–99.
DOI: https://doi.org/10.1017/S0010437X26102917

- arXiv v3: https://arxiv.org/pdf/2402.07154 （2025-09-24）
- 刊行版: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D148AFC78AC047B4089B0886C053517A/S0010437X26102917a.pdf/mukai-bundles-on-fano-threefolds.pdf
- Theorem 1.1（arXiv p.2）：g=rs≥6 の smooth prime Fano における rank-r Mukai bundle U_r の一意性。r,c1=K,H*(U_r)=0,Ext*(U_r,U_r)=C,U_r* の大域生成、h0=r+s、H>0(U_r*)=0が特徴付け。
- Definition5.1（p.32）・Theorem5.3（p.33）・Corollary5.9（p.38）：Mukai sheafの認識には例外性を仮定せず、rank/c1・acyclic性・双対の大域生成とh0/higherを確認すればよい。一意性の後に局所自由性から例外性を得る。2026-12-05に一次本文を再確認し、`rev:fiberwise-mukai-recognition` でもこの順序を用いた。

2026-12-05に親担当と独立担当がarXiv本文の上記箇所を再閲覧し、刊行書誌もCambridge公式ページで確認した。主稿 `clr:section` のBBW表・Koszul微分・net復元を独立点検し、整数列挙を再実行した。既知の古典的分類を新規AS分類と扱わない。

### Faenzi

既存 bib key `Faenzi04`。著者 PDF: https://dfaenzi.perso.math.cnrs.fr/publis/v22.pdf

- Definition 3.2、Lemma 6.1 (26)、Remark 6.5、Corollary 6.8 (47)–(48)：第一関係 R は対称 net Ψ の contraction ψ:W→W*⊗V の像。
- Definition 3.4、Remark 4.1、Theorem 4.5：apolar syzygy による canonical completion。Theorem 4.5は一般netに対する完全列であり、ℓ2=(Ψ⊗1)qのrank14を与える。2026-12-05に本文の該当証明を再確認した。一般性を無条件に外さない。
- §8.2、Proposition 8.3：MU を含む明示構成。現行本文の MU germ の議論はこの範囲を使用する。


### apolar束の有限判定と既知の定階数行列

- Ottaviani–Sernesi, *On singular Lüroth quartics*, Science China Mathematics 54 (2011), 1757–1766, DOI 10.1007/s11425-010-4123-3, [arXiv:0911.2101v2](https://arxiv.org/abs/0911.2101)。§2、preprint pp.6–7の12×12交代行列の次数6 Pfaffian、polar quadricsの古典的解釈、rank≤2 quadric locusの記載を2026-12-05に一次PDFで確認した。
- Ottaviani, *Symplectic bundles on the plane, secant varieties and Lüroth quartics revisited*, [arXiv:math/0702151v1](https://arxiv.org/abs/math/0702151)。§4、Theorem4.1と直後のRemark、pp.6–7を確認。P6=0がO(1,2)で埋め込んだP2×P3の5-secant varietyという既約超曲面であることを、`apo:bundle-boundary-components`に使用する。不変式やその既約性を本研究の新規結果とはしない。
- Manivel–Miró-Roig, *Matrices of linear forms of constant rank from vector bundles on projective spaces*, [arXiv:2304.08055v1](https://arxiv.org/abs/2304.08055)。Theorem52、pp.33–34を2026-12-05に一次PDFで確認。7×8・全点rank6の行列に対応するcharge3 instantonを、natural cohomologyとE(2) globally generatedの条件で扱う。一般の定階数行列の新分類を主張しない。引用先Gruson–Skiti, Math. Ann.298(1994),253–273のLemme1.1・Proposition1.1.1・§§1.3–1.4は本ターンで原論文の本文を未確認。

本稿 `apo:polar-rank` と `apo:finite-bundle-gate` は、s=t=0下のsyzygyの全点rank6を、P6≠0とrank≤2quadricの不存在へ直接同値変形する。証明はpolar cubicの空間H_pと、12×12行列の核のrank1/2/3の分類による。古典的なpolar解釈を退化点へ無説明に延長して使っていない。二つの障害の独立例をQ上で検算し、rank≤2 locusは三つのaffine chartのGröbner基底で判定した。これらの有限認識公式・境界の記述の独立した先行性は未確認。

本稿 `apo:pfaffian-non-as` では、Ottaviani §4 Theorem 4.1直後のRemarkを2026-12-05に再確認し、n=4の第五secantが既約Pfaffian因子D6となることを使う。一般の五点はP3のprojective frameであり、GL4×GL3で六変数の正規形に移る。この支配族の関数体上でPetri rank47を認証し、canonical exact-rank locusのD6全点で末端Ext²≥3へ延長する。Pfaffian因子の記述は既知の入力で、canonical ASへの非消滅障害の独立した先行性は未確認。rank≤2因子D2についても、支配的な六変数正規形と8成分の関数体Petri核によりgeneric rank49を証明し、canonical exact-rank locus全域にExt²≥1を延長した（`apo:d2-non-as`）。両者から束条件の必要性を得るが、任意のcompletionのcanonical性を主張しない。

### apolar構成で証明した範囲

Schreyer Lemma4.1は一般netのBetti表を与える。本稿 `apo:betti` はKoszul微分を共通symmetrizerと同定し、任意のconcise netの全Betti表を二欠損t,sで記述した。S29では二次生成から全Betti表が従う。Tor積そのものはSchreyer §5・Faenzi Remark4.1の既知構成である。

Faenzi Thm4.5の一般点でのℓ2rank14を、核束上の15-minorの消滅と密度で全二次生成concise locusへrank≤14として延長した。これは同定B*や束の条件を全域へ拡張する議論ではない。全点rank6のsyzygy条件の下では、Schreyer Prop4.2・Cor4.3の完全列とSerre双対性を直接適用し、Tor2,4≅B*⊗detZ⊗(detV)^−1⊗(detW)^−1を証明した。比較写像は二次extensionのČech代表からq*と同定でき、Sym²V→D4の単射性と余核V*⊗Mを証明した。Faenzi列の唯一の障害はcokerηで、rankℓ2=11+rankη、さらにcokerη≅H0(Sym²E*(2))*⊗detW^-1をderived Sym²で示した。さらに本稿 `atr:pencil-product`–`atr:constant-rank` は、rank≥3の二次形式pencilのannihilator積rank≥34を証明し、束条件だけからη全射・Tor net定階数6・全列の完全性を導く。Frobenius対の重み付き退化と有理数上の34次minorにより、定階数の主張を一般点からの単なる半連続性で代用しない。この直接証明の独立した先行性は未確認であり、その後の `geo:section` は、束条件と滑らかさから元のq,βを幾何的threadの積と同定し、canonical AS性を認識する。同じ第一関係上の他のcompletionの排除とは区別する。

三偏微分netのSchur非AS例、88次元Frobenius非Koszul双対、奇数交代netのθ安定性、MU射影的rank locusのSL2固定点分類は本稿に証明を置いた。初等的帰結・具体例としての先行性は未確認である。King94 Proposition4.3（p.523）のprojectivity、Propositions3.1–3.2の安定性・polystableの対応を一次PDFで再確認し、`cpp:section`に使用した。全Borel固定点の排除と孤立被約なMU点から射影的fiber全体を決定し、指定した古典側開集合の半安定completion一意性へ伝播する。第二netの全AS半安定性は未証明なので、全ASの一般分類とはしない。

### 束条件からの幾何的 thread の比較に用いる一次資料

2026-12-05に次の本文の該当箇所を確認した。

- Schreyer, [arXiv:math/9911044](https://arxiv.org/pdf/math/9911044), Theorem5.1、pp.13–14。元の定理は一般netを仮定する。本稿 `geo:hb`–`geo:family` は明示した束条件から全等方UのHilbert–Burch表示と族の同定を直接証明し、一般性を外して引用することはしない。
- Bayer–Kuznetsov–Macrì, *Mukai bundles on Fano threefolds*, [arXiv:2402.07154](https://arxiv.org/abs/2402.07154), Definition5.1、Lemma5.2、Theorem5.3、Corollary5.9。Mukai sheafの定義はrank/c1・acyclic性・双対の大域生成性とh0/higher cohomologyであり、例外性を仮定に含めない。E_Xについて各条件を証明してから一意性・例外性を適用する。
- Esnault–Viehweg, *Lectures on Vanishing Theorems* (1992), [著者公開本文](https://page.mi.fu-berlin.de/esnault/books/esvibuch.pdf), Lemma5.8(a), p.47、およびCorollary5.12(c), p.49。P(E_X*)上のξはnef、ξ⁴=8でbig、K_Y=−2ξなので、3ξに対するKV消滅からH>0(E_X*)=0を得る。Kawamataの1982年原論文は出版社書誌のみ確認し、この適用の本文確認には著者による再証明を備えた上記文献を用いる。
- Nogin, *Helices on some Fano threefolds: constructivity of semiorthogonal bases of K0*, Ann. Sci. ÉNS(4)27(1994),129–172, [DOI](https://doi.org/10.24033/asens.1691)、[本文](https://www.numdam.org/article/ASENS_1994_4_27_2_129_0.pdf)。Theorem8.3, p.163はcanonical rank/c1への還元を与える。Lemma4.1, p.148の共通I_p^aの曖昧さは、本稿の逆順双対列の先頭がOであることからa=0として除く。任意のK0基底を同じ類へ移せるとは仮定しない。
- Polishchuk, [arXiv:0710.4195](https://arxiv.org/pdf/0710.4195), §1、式(1.1)、Theorem1.2とTheorem1.1の証明。既知full束列の存在、変異で束にとどまる性質、幾何的helix延長を確認。Theorem1.2の追加Ext¹消滅は比較する第一の束だけに要求されるため、既知full列側へ適用することで循環を避ける。

`geo:relations` の自然なHom同型と元の二つの積の一致は本稿の直接証明による。`rev:fiberwise-mukai-recognition`–`rev:geometric-open-gate` は、未知の第一関係に対する中央fiber完全性を幾何的第一関係と同値にする。Mukai束の既知の一意性の適用と、元の関係式の回収を分けている。`rev:smooth-two-factor-bound` の特異点構成は定階数pencilの評価列とGrothendieck分裂を用いる。`rev:three-factor-smooth-bound` の三次定階数二の空間・pencil分類はP1/P2/P3上の核と余核の直線束および線型syzygyから本文で証明し、未確認の行列空間分類の文献に依存しない。三次元因子の排除と全第一net安定性は本稿のconormal・相対conic・Chern類の議論による。これらの認識・排除の独立した先行性は未確認である。

### K3切断上の剛性と始点の有限AS判定

2026-12-05に以下の一次本文を親担当・独立担当で確認した。

- BKM Bundles [arXiv:2402.07154v3](https://arxiv.org/html/2402.07154v3)、Proposition3.9（Picard数1のK3上のspherical束はslope安定）、Proposition3.10（剛torsionfree層は局所自由）、Lemma3.11（Hom(F1,F2)=0の完全列で剛性が両端へ移る）、Lemma5.2（very general antiK3のPicard数1）。これらはMukaiの既知結果を含み、本研究の独自定理と扱わない。Lemma3.7(a)は次数零の部分層のdouble dualを自明化するために用いる。
- Akira Ishii–Hokuto Uehara, *Autoequivalences of derived categories on the minimal resolutions of A_n-singularities on surfaces*, J. Differential Geom.71 (2005),385–435、[arXiv:math/0409151v2](https://arxiv.org/abs/math/0409151)。§3,式(3.1)のhyperExt spectral sequenceを確認。surface上のE2^{1,0}の永久性から剛複体の各cohomologyが剛となる帰結を本文で示す。原論文のspherical objectの分類を今回のF_Nへそのまま適用しない。
- Stacks [Tag05W1](https://stacks.math.columbia.edu/tag/05W1)（代数空間の非分岐射の対角は開埋込み）と [Tag024T](https://stacks.math.columbia.edu/tag/024T)（その切断は開埋込み）。相対Mukai束による切断と全点一意性から始点商Q_in×T≅Tを得る。properやflatの追加仮定は用いない。

`rev:rigid-geometric-recognition` の新たな認識は、Γの制限加群の剛性をF_Nへ移し、Picard数1のK3上で端rankとMukai vectorを絞った後、有限不良点を別のsmooth K3切断で除くものである。既知の剛層定理だけでは元の第一関係は認識されず、三項複体の数値・大域切断と元Nの回収を合わせる必要がある。`rev:classical-finite-as-gate` のExt²Λ(I0,P0)=0という有限AS必要十分条件と、`rev:constant-beta-family-isomorphism` の族上の同型の独立した先行性は未確認である。適用は全smooth定階数6の第二netであり、特異境界・非定階数の全AS分類とは区別する。

補助的な固定二平面κ核の上界では、Pfaffian核写像の閉埋込みとO(3)の性質はBKM Models [Appendix B.1, Lemma B.1](https://arxiv.org/html/2501.16157v2#A2.SS1)の既知結果である。直線・conicの不存在、三次Veronese評価列とNのconcise性を合わせた核次元≤2の証明はapolar幾何ノート§10に記す。conormalだけの形式的反例は実際のβのκ核ではなく、証明の不足する入力を区別するために保持する。

特異側の適用範囲は、Yuri Prokhorov, *Singular Fano threefolds of genus 12*, [arXiv:1508.04371v3](https://arxiv.org/abs/1508.04371), §1 Theorem1.1（terminal Gorenstein・main series・Q-factorialならsmooth）と、BKM Models §1.3（nonfactorial側のK3 Picard rankの障害）を2026-12-05に一次本文で確認した。定階数6はBKM Models PropositionB.6のlci/Fano性を与えるが、terminal・Q-factorial性を与えるとは書かない。主稿 `cnb:singular-conormal-rank` の局所hypersurface性と `cnb:degenerate-hessian` のHessian rank3例はこの仮定の差を保った補助結果であり、特異側の全AS排除を主張しない。

## 7. 現在の成果の分類と残る比較

| 内容 | 現在の位置付け | 未確認・未解決部分 |
|---|---|---|
| 固定 MU の非零 Poisson 構造が一つの自己同型軌道 | 既知の幾何と直接の $\mathfrak{sl}_2$ 計算 | 生の Poisson 錐と軌道商を混同しない |
| 反標準切断環の代数的 Jordanian 量子化 | Pym15 で既知 | 新規成果とはしない |
| $R^U$ の四生成元・一関係表示 | 古典的入力・Cox 環理論の具体化。本稿に独立の証明 | 表示自体の新規性を主張しない |
| Euler 補正後の $E_8$ 中心・明示的 Ore 表示 | 本稿に証明を記載した具体的帰結 | 同じ量子 MU の明示計算の先行性は未確認 |
| 41 次元同変 End 代数とその量子化 | Faenzi の入力を用いる明示模型 | 幾何学的同定と式・計算を個別に確認する |
| 非零 $B_t$ の Hochschild 次元 $(1,1,0,4)$ | [導来節](../papers/sections/derived.tex)に証明と有限計算の根拠。実行範囲は再現資料を参照 | 本書で独立に階数計算を実行したとはしない。先行性は未確認 |
| MU の被約形式 hull の二成分と A1 横断特異点 | [局所Poisson節](../papers/sections/local-poisson.tex)に変形 functor 比較・代数的 slice・LPT に基づく証明 | full hullの有限係数の同値類、大域分類、先行性は未確定。指数3・N²長さ699・接錐は別節で決定 |
| 92次元の全点非AS成分・Kronecker表示 | [completion節](../papers/sections/completion-obstruction.tex)にflag構成・接空間計算・排除の証明 | この成分はASモジュライの追加成分ではない。先行性未確認 |
| 固定第一関係の有限性・MU/Jordanian両fiberの全AS分類 | [逆Serre節](../papers/sections/recognition.tex)、[MU completion節](../papers/sections/mu-completion.tex)、[Jordanian completion節](../papers/sections/jordanian-completion.tex)。有限軌道からの群作用持上げ・相対逆twistで両fiberを一軌道と決定。一般次元のSchur相対剛性候補空間も同型 | 一般Rの全軌道・一様な有限判定は未解決。具体的分類定理の先行性未確認 |
| トーラス同変chartの明示計算 | [同変completion節](../papers/sections/equivariant-completion.tex)の指定開chartはMU一点 | AS fiber全体は上の大域的一意性で決定。incidenceの非AS点とは区別 |
| 相対Schouten・4-jet・nilradical | [Schouten節](../papers/sections/schouten.tex)にd2比較・Cartan行列・filtered証明。N²長さ699、最大有限長部分779、純Cartan接錐 | 残るμ次数2,3,4の係数の同値類と先行性は未確定 |
| 古典的netの認識・復元 | [古典的復元節](../papers/sections/classical-recovery.tex)。BKMの分類と束の一意性、独立検算したBBW表からnetを内在的に復元。S29のP29開集合表示も証明 | 既知分類の具体化。束条件・滑らかさ下のcanonical AS比較は証明。全AS completionへの網羅は未解決 |
| apolar全Betti表・束の有限判定・Faenzi比較・88次元反例 | [apolar節](../papers/sections/apolar-completion.tex)にKoszul/symmetrizer公式と厳密計算付き反例 | 束条件下の比較・η自動全射・Tor定階数6・全列は証明。滑らかさの下でcanonical AS認識も証明。全ASの網羅と別AS completionの排除は未解決。直接証明の先行性未確認 |
| smooth古典第二netの全AS一意性と有限認識 | `rev:rigid-geometric-recognition`–`rev:constant-beta-family-isomorphism`。K3上の剛性、Mukai vector、有限不良点の排除、始点候補商のsection | 全smooth定階数6 βで全AS一意、Ext²始点消滅が必要十分、Q_in×T≅T。既知K3層理論の適用と本型の認識を区別。独立した先行性は未確認。 |
| 射影的MU fiberと古典側の半安定completion | [射影的境界節](../papers/sections/completion-compactification.tex)。Borel固定点の全分類とMU局所環からfiberはSpec C、proper性で古典側の開集合へ一意性が伝播 | 第二netの全AS半安定性と全第一関係の網羅は未証明。具体的帰結の先行性未確認 |
| 不安定候補のPetri制限とBorel固定点の全分類 | [Petri節](../papers/sections/completion-petri.tex)・[Borel節](../papers/sections/borel-boundary.tex)に証明と厳密な有限列挙 | 三つの欠損組を決定。17/55型から五・六次元因子を排除し、七次元の全373型のうち非canonicalな全型を排除。数値的Petri制限だけでは第二netの全AS半安定性は未決。先行性未確認 |
| 古典的netの境界 | [古典的net節](../papers/sections/classical-net.tex)にapolar補題と二つの反例 | 初等的整理の新規性は主張しない。全AS排除には用いない |
| 全 AS 型の四頂点3RIへの復元 | [分類節](../papers/sections/classification.tex)に正逆構成 | BP/ELO/HIO の一般定理の適用。有限認識・全軌道は未解決 |
| I8 の関係・反例・net と completion | [関係節](../papers/sections/relations.tex)、[第一net節](../papers/sections/first-net.tex)、厳密再現コード | 本型固有の具体的帰結。遠方の全分類と先行性は未確定 |
| AS-regular helix Z 代数と有限 thread の形式変形の同値 | BP / ELO / DDL の既知結果の適用 | 一般比較定理は本研究の新規性に数えない。Pym の切断環とは別対象 |
| 固定した非零 Poisson 方向に沿う $d_2:V_8\to V_{12}$ の非零 Cartan 積 | 主稿の混合障害の節。剛性、重み、実際の導分の持上げから内在的微分を決定 | 最小 $L_\infty$ 模型の数値係数・全 Kuranishi 写像・全分類は未決定。先行性は未確認 |
| $\operatorname{Perf}(B_t)$ と $D^b\operatorname{qgr}(A_t)$ の比較 | 独立した比較問題 | 形式近傍の議論だけで有限パラメーター同値を主張しない |
| $\operatorname{Perf}(B_t)$ の非可換 Fano minifold 性・Euler degree $22$ | [helix 節](../papers/sections/helix.tex)に幾何的 helix の保存と数値条件の証明 | Pym の明示的切断環の射影圏との比較は含まない。先行性は未確認 |
| 内在的な Serre 反標準環の $\operatorname{qprf}$ 表示と Hilbert 関数 | helix と LO26a, Proposition 2.7 の適用。Hilbert 関数は全次数で決定 | $A^{(\lambda)}_t$ との積・中心・Zhang 対応は未同定 |
| 二十面体 orbifold の圏からの内在的復元 | 研究課題 | 分数体の中心だけでは三点と重複度 $(2,3,5)$ は復元されない |

非零 Poisson 方向を $x^2\in V_2$ に規格化したとき、現行原稿の新しい到達点は $d_2=c\,x^4\cdot:V_8\to V_{12}$、$c\ne0$ である。$E_2$ 頁で残る $V_8$ に対し、実際の導分 $-\log(1-tE)/t$ が $E$ を持ち上げること、重み、非零ファイバーの $\mathrm{HH}^2=0$ を合わせて示す。これにより $\mu\pi^2$ 型の混合高次障害の非消滅が検出される。スペクトル系列は有限自由複体の局所化を介して用い、通常の $t$ 進 $E_\infty$ と一般ファイバーを無説明に同一視しない。これは特定の形式族に沿う内在的微分の主張であり、最小 $L_\infty$ 模型の全高次積や全変形空間を求めたという主張ではない。

最優先課題は Faenzi 型 AS-regular Z 代数の大域分類である。MU の被約形式二成分とその交わりは決定したが、full hullのnilradical指数3・平方の長さ699・接錐も決定した。残る係数は4-jetへ還元され、その同値類は未決定である。並ぶ比較問題は、Pym の既知の量子切断環、Faenzi の量子 End 代数、内在的な Serre 反標準環の三つである。geometric helix と minifold 性の証明により、第三の環とその $\operatorname{qprf}$ 表示は存在する。同じ UDF から構成したことや Hilbert 関数の一致、helix Z 代数との形式比較を、第一の環との有限パラメーター比較の証明の代用にしない。点対象や Painlevé VI への接続は、既知の提案・ambient の点スキーム・本研究の商の対象を区別した上で進める。

## 8. 調査の到達範囲

2026-12-05 に、MU / Mukai–Umemura / $V_{22}$ と quantum、noncommutative、Jordanian、deformation、Hochschild、rigidity、tilting、center / centre、$E_8$、Cox、icosahedral を組み合わせ、一般的な solvable-pair 文献と幾何学文献を横断して調査した。直接の MU 量子化の先行例は Pym15 まで遡り、Cox 環・二十面体不変式・同変例外列・最新の minifold 文献を比較対象に含めた。

一次本文を読めた範囲、書誌・要旨のみの範囲は各項に明記した。CGG89、MU83、Zhang96、AZ94 の未確認部分を、二次資料や検索要約で確認済みの事実へ置き換えていない。LoginovOrlov26a/b は一次本文を取得し、上記の関連箇所を照合した。BP94 の中央 helix の判定も一次資料で確認した。検索の網羅性を証明したとは言えず、E8 中心、非零量子化の剛性、非零 Cartan 微分、有限次元模型の minifold 性、具体的な被約局所環・net・completion・可換 locus との交わりの優先権は未確定である。新規性評価の次の具体的な作業は、この数値型の AS / 3RI 分類、MU の被約局所変形環、量子化の剛性・net・中心に関する引用追跡である。


## 小さい端因子空間と既知幾何

2026-12-05に以下の一次本文を確認した。

- Pan–Russo, *Cremona transformations and special double structures*, Manuscripta Math.117 (2005),491–510, DOI [10.1007/s00229-005-0573-2](https://doi.org/10.1007/s00229-005-0573-2)、§2冒頭pp.503–504。twisted cubicの二次式netのJacobian schemeは次数6・算術種数3の二重構造で、nilpotent idealはO_P1(−4)、抽象的には平面double conicとの同型を記す。出版社metadataで巻117を照合した。本稿D3の四三次式はJacobian(ac−b²,ad−bc,bd−c²)のmaximal minorsと符号・順序を除いて一致し、Q上で検算した。したがって二重曲線自体は既知であり、今回の結果は安定端因子rank locusからのscheme上の同定として位置付ける。
- Faenzi, *Bundles over Fano threefolds of type V22*, §5.3、Lemmas5.7–5.8（刊行p.12）。三矢印dimension(3,4)のKronecker moduliとHilb6(P2)の開部分の対応、および一般のquarticに対するVSP(6,f)の零点表示を記す。本稿は双対方向のrankκ≤10 locusを、MUではsyzygyのminorsによって全schemeで認識し、proper性とsource平坦性で古典開へ伝播する。既知のKronecker実現そのものを新規性とせず、明示的な決定因子scheme・特殊化・拡大のHom障害を区別する。

D3とMUの直線Hilbert schemeの自然な同定は未証明。D4の点評価同型と古典開への伝播は本稿に証明を置いたが、端因子認識と拡大問題への適用の網羅的な先行性は未確認。既知の幾何対象が現れることと、本研究のAS分類の網羅性は別の主張である。


### 滑らかな行列式四次曲線と逆向き認識

- Beauville, *Determinantal hypersurfaces*, Michigan Math. J.48 (2000),39–64、DOI [10.1307/mmj/1030132707](https://doi.org/10.1307/mmj/1030132707)、[arXiv:math/9910030v2](https://arxiv.org/abs/math/9910030)。Propositions3.1・3.3の非有効次数g−1線束との対応、Proposition4.2(a)のtheta characteristicと対称表示を一次本文で確認した。原稿 `net:smooth-theta-recognition` はその適用であり新規性を主張しない。転置の線束ω_C⊗L^-1、左右の次数6核埋込みを併記する。
- Schreyer [arXiv:math/9911044v1](https://arxiv.org/abs/math/9911044)、§4 Lemma4.1直前はtheta(1)によるvertices曲線、§6 Theorem6.1・Corollary6.3は一般netのScorza–Tor–Pfaffianの構成の輪を扱う。第一判別曲線はdual-socle quarticのScorza covariant curveに対応する。二つの四次曲線そのものを同じと扱わず、構成の輪が恒等になる範囲は開集合であることを保持する。
- Manivel–Miró-Roig [arXiv:2304.08055v1](https://arxiv.org/abs/2304.08055)、pp.25–27 Proposition39とその直前を一次本文で確認した。7×7 constant-rank-6 netのPfaffian表示を用いる。本稿 `cpp:corank-one-semistable` の交代性を仮定しない安定性は、核・余核の直線束から直接証明し、既知の行列分類と区別する。

本稿 `ptd:smooth-quartic-endpoint` は、対称性なしで三対二端因子の全決定因子schemeを滑らかな第一判別曲線と同定する。この具体的認識の先行性は未確認。非thetaの線束でも端因子は存在するので、AS必要性を導く際には拡大・逆Serre条件が別途必要である。

`rec:finite-first-relations` は、始点(0,0)のExtを直接計算して固定第二関係のPGL4候補商を構成する。自由商・非分岐性・準有限性には [Stacks06PH](https://stacks.math.columbia.edu/tag/06PH)、[04GA](https://stacks.math.columbia.edu/tag/04GA)、[03ZG](https://stacks.math.columbia.edu/tag/03ZG) の既知理論を使う。2026-12-05に各箇所の一次本文を確認した。候補の有限性を対称化・一意性・AS性の十分条件としない。

`rec:first-net-semistable` は四対四Schur表現のEuler不等式から全AS第一netの半安定性を証明する。これとKingの射影的GIT、Borel固定点定理、既存の四次元以下の全interval型を組み合わせ、`rev:projective-mu` では固定β_MUの射影的rank locus全体を被約一点と決定した。Reynolds演算子による相対GITの基底変更、有限射の単位写像とNakayamaにより、`rev:open-at-most-one` のMU開近傍での閉埋め込みを得る。これらの一般的な道具は既知であり、具体的な階数排除・固定第二netの全AS一意性・近傍への適用の先行性は未確認。全βの存在や全AS像の網羅性は未証明である。

Faenzi Theorem7.2の一般XおよびProposition8.3のMUの自然な対角解消は、端因子の拡大接続写像μのrank-dropを対角として読む条件付き計算にも使う。一般の滑らかなXへ仮定なしに延長せず、計算の式・限界は [completion_extensions.md](completion_extensions.md) §9に置く。

### MUのZariski被覆で用いる代数幾何

2026-12-05に Stacks Project の [07QS](https://stacks.math.columbia.edu/tag/07QS)、[07NU](https://stacks.math.columbia.edu/tag/07NU)、[0AW6](https://stacks.math.columbia.edu/tag/0AW6)、[0257](https://stacks.math.columbia.edu/tag/0257) を一次本文で確認した。有限型複素局所環のexcellent性、被約性・正則性の完成判定、universally catenary local domainの完成の等次元性、étale判定と開性に用いる。

`loc:zariski-known-cover` の追加部分は、H不変な代数的横断切片、A1接錐の既約次数成分による不変境界排除、古典族のétale開像を組み合わせる点である。これによって実際のMU近傍を覆うが、全域の二成分性は主張しない。一般道具は既知であり、この具体的分類への適用と逆向き閉像の認識の独立した先行性は最終未確認である。

`rev:two-factor-rank-bound` のrank下界10は、交代ブロックの低階数locusの全次元評価とSchur合同軌道49次元の比較による。全定階数6 netの交代化はManivel–Miró-Roig Proposition39と直前の議論を既知入力とする。この具体的階数評価・厳密半安定第一netへの適用の先行性は未確認である。
