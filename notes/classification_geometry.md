# 第一 net・古典幾何・端因子

数学 v0.17 / 2026-12-05。必読ではない。入口は [研究方針](../00_research_plan.md)。

### 滑らかな第一判別曲線と端因子の認識

4×4 net Nのdetが滑らかな四次曲線Cを定める場合、0→O(−2)^4→O(−1)^4→i_*L→0からdeg L=2、H*(L)=0を得る。転置はω_C⊗L^-1に対応し、対称化はL²=ω_Cと同値である（Beauvilleの既知理論）。右核埋込みC→P³はL^-1(2)、左核埋込みはL(1)による。

最小端因子D3(N)はCとscheme同型で、全点κrank7である。q∈P(R)に対してF_q=〈N_bq〉^⊥、C_q=ker(B*⊗F_q→R*)から復元する。逆向きにはcokerκの線型形式zを用い、圧縮の排除からrank z=2、rank ψ=3を得る。cokerκの射影化から種数3曲線への射は定数となり、Schur性でfiberが一点だから余核は1次元である。非被約基底ではminor消滅と部分束を使い、閉点の全単射で代用しない。詳細は `ptd:smooth-quartic-endpoint`。

MUのD4は点評価によりMU三様体と一致し、古典開にも伝播する。点対の自然な非零Homが(4,3)/(3,4)型のSchur拡大を排除する。最小端因子と拡大写像を同時に扱う残りの問題は [completion_extensions.md](completion_extensions.md) に整理する。

### 第一 net と局所 completion

第一関係 R を4×4行列の net とみる。既知の族では

\[
\det M_t=\tfrac12q_t(q_t+12t^2x_0^2),\qquad q_t=x_0x_2-x_1^2-tx_0x_1.
\]

MU では二重二次曲線で共通可逆 symmetrizer が一次元。非零点では symmetrizer はなく、二つの滑らかな二次曲線が [0:0:1] で交点数4を持つ。共通 symmetrizer が一次元・可逆な locus S29 は滑らかな既約29次元である。Faenzi の自然な合成写像の核から可換族は S29 に入り、I8 の可換77次元枝から PGL7 の48方向を除くと、MU で S29 と étale 局所同型になる（`net:classical-germ`）。従ってこの形式近傍では対称化可能な第一 net の Artin 変形に可換 completion が存在し、基底変更を除き一意。全 S29 や遠方の fiber の分類ではない。

| 量 | MU | 非零 Jordanian |
| --- | ---: | ---: |
| I8 接空間 | 80 | 70 |
| 第一 net への接像 | 32 | 22 |
| 第一 net の GL4×GL3 軌道 | 20 | 22 |
| 第一 net を固定した fiber | 48 | 48 |
| その GL7 stabilizer | 1 | 1 |

fiber の接次元と PGL7 軌道の次元が48で一致するため、fiber は両点で滑らかで軌道は開。従って固定第一 net の completion は局所的に一意。48方向を除いた slice は第一 Grassmann の形式近傍へ閉埋込みになる。MU の接像32が全接空間に等しいことだけでは、すべての net が高次に completion を持つと結論できない。

MU第一関係のトーラス同変completionについて、C,Fの指標をV6型とし、u1…u6 h0h1h2h4h5h6 ℓ2≠0のchartを分類した。14本の基底直線を結ぶ13辺が木なので対角基底変更で正規化できる。κの各weight blockはcorank≤1で、rank20条件のidealは八個のdeterminantのidealに等しい。そのGroebner基底は `(h,f0+12,f1+10,f3+6,f4+4,f5+2)`、従ってMU一点である。この計算が扱わないchart外も含め、AS completionは主稿 `mug:global-uniqueness` の別証明でMU一軌道と決定した。有限incidenceの非AS点の分類とは区別する。

古典的な net では、apolar二次生成の有限判定（cubic multiplication rank20）を導入した。対称化可能なS29に属してもrank-one quadricを含めばこのrankは下がる。交代netの全形式rank6という条件も、等方三様体のJacobian rank9を保証しない。明示例ではrank8、四変数二次項のHessian det−4でnodeとなる。Mukai02の非退化性はN∧V*がdecomposable 3-formを含まないという別の条件なので、用語を入れ替えない。

再現コードは `scripts/verify_classification.py`。Q 上の包含・核・接写像を計算し、大きい overlap のみ mod1009 の階数下界と Q 上の明示核の次元下界を突き合わせる。canonical tensor は (4,3,7,8)、隣接関係次元 (4,14,4,14)、三次 overlap (8,4,3,7)、四次 overlap (1,1,1,1)。四次 potential は符号付き循環和 w−ρw+ρ²w−ρ³w を使う。支持空間の計算は各回転成分の±に依存しない。

### MU 第一関係での concise な非AS境界

`equivariant-completion.tex` の標準SL2第一netの基底を用い、第二の積の三行列を

\[
\beta_0 c_i=u_i f_{i-1},\quad
\beta_1 c_i=h_i f_i,\quad
\beta_2 c_i=\ell_i f_{i+1}
\]

とする。範囲外の項を零とし、係数は

\[
u_i=2i\ (1\le i\le6),\quad
(h_0,\ldots,h_6)=(-6,-4,0,1,0,4,6),\quad
(\ell_0,\ldots,\ell_5)=(-12,0,-8,-6,0,-2)
\]

と取る。この候補はκのrank20、一因子rank(4,3,7,8)、隣接支持(4,14,4,14)を満たす。しかし0始まりの添字で

\[
f_C=E_{4,3},\qquad f_F=\tfrac43E_{3,2},\qquad
f_F\beta_b=\beta_bf_C
\]

という非スカラー自己準同型があり、Schur条件に反する。従ってASではない。`scripts/verify_torus_boundary.py` が入力を再構成し、この恒等式をQ上で検査する。DABCの四次overlapの次元4もQ上で確認できる。これは支持次元が不足する既存の非AS成分とは異なり、MU第一関係のconciseな境界で末端検査の必要性を示す例である。全零パターンの探索を分類証明に使う必要はなく、MUのAS fiber全体は開軌道からの同変化で分類した。

### 滑らかな交代 net の認識・復元と、全 AS 分類への橋

主稿 `clr:section` に、独立点検済みの証明を統合した。既知のMukai分類の具体化として扱い、新規の幾何的分類やmoduli stackの同値を主張しない。

- S29は、contraction rank4かつ共通symmetrizerが一次元となるP(Sym²A⊗B)=P29の非空開集合。逆写像はframe Nと可逆symmetrizer Mからq_b=N_b M^(-t)で与え、frameに依存せず代数的に貼り合う。
- Ω_nd⊂Gr(3,Λ²V*)を全非零formがrank6の部分、Ω_smを等方三様体が滑らかな部分とすると、Ω_sm(C)/PGL7とsmooth prime V22の同型類は一対一に対応する。
- BKM Models Proposition B.6からlci・次数22・ω=O(-1)・H*(O)=Cを得る。Ω_sm上の縦Jacobianから族がsmooth properであり、非空開集合の連結性と一つの既知fiberのPicZから全fiberがprimeとなる。Ω_nd全体のflat性を別の前提にする必要はない。
- 20partitionのCauchy–Pieri–Bott表とKoszul複体から、tautological U|XがBKM Bundles Theorem1.1の一意なU3であると分かる。netはΛ²H0(U3*)→H0(Λ²U3*)のkernelとして内在的に復元される。表と完全な計算仕様は主稿、独立した整数列挙は `scripts/verify_classical_bbw.py` に保存した。
- rank6はP²上の七つの6×6主Pfaffianの無共通零点条件。smoothnessはGr(3,7)の35chartsで、等方9式と9×12 Jacobianの220個の9-minorのidealが単位idealとなること。この二段階は幾何的認識の有限判定であり、3RIの判定ではない。

逆向きの存在は `rev:constant-beta-existence` によりΩ_sm全体で得られる。Kuznetsov Thm4.1の(Q(−H),U*(−H),E2,O)をhelixで三回回し、rank2のE2(H)=E2*を使って逆順双対を取ると(E2,U,Q*,O)となる。Polishchuk §1(1.1)でvery strong性を得て、KuznetsovのHom次元3とtautological評価のcontractionにより第二積を符号込みで元のβと同定する。第一関係の対称性は存在の仮定ではない。相対Quotからétale局所族を作り、Mukai束の一意性でcoarse切断を貼る。K3剛性認識により全smooth定階数6βで全AS一意となり、始点商の基底Tへの射も同型となる。

全 AS 分類へ残る橋は次の通り。

- S29上では二次生成から全Betti表が従い、rankℓ2=14・rankκ=20の非空開上でcanonical completionが構成できる（主稿 `apo:section`）。束の全点rank6はP6≠0かつrank≤2quadricなしという有限条件へ還元し、D6・D2の全点のPetri欠損からcanonical ASに対する必要性も証明した。束条件からη全射とTor netの定階数6も従う。滑らかさを仮定すると幾何的threadとの比較からcanonical AS性も従う（`geo:canonical-AS`）。残るのは滑らかさ・canonical性・標準Betti型の必要性と、同じ第一関係上の他のAS候補の排除である。
- S29全域がapolar構成を満たすわけではない。rank-one quadricを含む明示例は二次生成を失うが、別の非可換AS完成の不存在はまだ示していない。
- 良い古典第一関係にcanonical AS completionが存在することと、同じRの全W/AS候補がそれに一致することを分ける。後者の一般的な一意性は未証明。
- 非対称化可能な一般RにおけるW/PGL7の像と、既知Jordanian以外の有限候補の有無を調べる。

MUおよび非零Jordanianの全AS fiberは既に一軌道と決定した。incidenceには非AS completionもあるため、上のAS一意性を全I8の一意性と読み替えない。

### apolar束の二つの境界

s=t=0とする。p∈P(W*)でH_p={f cubic : ∂u f∈U for u∈ker p}と置くと、rank L(p)=7−dim H_p。余分なcubicのpolar mapのrank1/2/3を調べ、rank2を共通symmetrizerで排除すると、束条件はP6≠0とrank≤2quadricなしに同値となる。P6は古典的polar Pfaffianで、その既約性はOttavianiのsecant記述による。rank≤2因子の既約性は6次元の低階数形式とGr(2,9)のincidenceで証明した。証明と独立例は主稿 `apo:polar-rank`–`apo:bundle-boundary-components`、検算は `scripts/verify_apolar_bundle_gate.py`。両因子の交わりは空でなく、既存の三偏微分非AS例もその一つである。この二因子をAS moduliの二成分と読み替えない。

### apolar境界が示すKoszul exactnessの独立性

主稿 [apolar completion節](../papers/sections/apolar-completion.tex) に全証明を収めた。二つの欠損 t=dim D3/WI2、s=dim Sym(q)−1 が全Betti表を決める。核心はTor3,4≅(Sym(q)/C·id)⊗detWというKoszul微分の同定である。S29でs=0となるため、Betti表は二次生成とは独立の追加条件ではなくなった。

f=x0(x1²+x2²+x3²)+x1³+x1x2x3の三偏微分netはt=s=0で、ℓ2rank14・κrank20、Schurかつθ半安定、全巡回の三次(8,4,3,7)・四次(1,1,1,1)を満たす。しかし末端δ2rank36で相対接空間14次元となり、ASでない。二次双対はHilbert(4,22,36,22,4)の88次元Frobenius代数で全高次は零、しかも非Koszulである。これは全次数の二次双対の次元・Frobenius性を確認しても無限延長のKoszul複体の完全性が残ることを示す。一般の有限AS判定の不存在という主張ではない。

この例の線型syzygy行列は[1:0:0:0]でrank5。Tor積は全射だが交代netの共通radicalは3次元で、等方Grassmannianは6次元Schubert locusを含む。同じ第一関係の別のAS completionは未排除。Tor2,4≅B*の同定は、全点rank6の束条件とdeterminant lineの自明化を付けて証明した。Čech二次extensionによりSym²V→D4の単射性と余核V*⊗Mを得た。Faenzi列の唯一の障害はcokerη≅H0(Sym²E*(2))*⊗detW^-1であり、rankℓ2=11+rankη。束条件単独からη全射と定階数6が従い、このlocus全体で完全列とTor contractionの同定が成立する。核心は二次形式pencilのannihilator Pに対するdim P²≥34である。循環自己共役標準形をt⁴のFrobenius対へ退化し、rank34の固定minorを用いる。詳細は `atr:pencil-product`–`atr:constant-rank`、恒等式の検算は `scripts/verify_pencil_product.py`。さらに等方三様体が滑らかなら、Hilbert–Burch族、Mukai束、Nogin/Polishchukによるfullness、自然な二つの積の比較からcanonical AS性が従う。詳細は `geo:section` と [幾何的認識ノート](apolar_geometry.md)。

### canonical な二つの境界の排除

`s=t=0`、`rankℓ2=14`、`rankκ=20` のcanonical locusでは、D6の全点で末端Ext²(I3,P3)≥3である（主稿 `apo:pfaffian-non-as`）。五つの一般点の二乗から得る六変数族がD6を群作用込みで支配し、Q(u,v,w,x,y,z)上の三本の有理Petri核を、97次元の基底変更方向と独立に構成する。一般Petri rankは47であり、閉条件でD6全体のrank≤47を得る。canonical ASにはP6≠0が必要である。再現は `scripts/verify_symmetric_boundary.py`。有限体の欠損からの推測ではない。

D2でも同じcanonical locusの全点で末端Ext²(I3,P3)≥1、一般点で等号が成立する（`apo:d2-non-as`）。六変数の支配的な双曲正規形で八成分に支持されたPetri核を有理関数体上で構成し、97次元のgaugeと独立な一本を得た。一般Petri rank49と閉条件から全点へ延長する。したがってcanonical ASには二つの境界をともに避ける束条件が必要である（`apo:canonical-bundle-necessary`）。証明の入口、固定Z変位がgaugeのみとなる障害、有限分母の扱いは [apolar_geometry.md](apolar_geometry.md)、再現は `scripts/verify_symmetric_boundary.py --d2-generic`。標準Betti型や滑らかさの必要性、同じ第一関係の非canonical completionは別の問題として残る。

### 小さい端因子の全認識と排除方法の限界

不安定W点に必要な安定端因子の型は(3,2),(2,3)、または(4,3)/(3,4)の組へ縮約できる（`ep:four-types`）。MUでのrank≤7/10 locus D3/D4は実在し、各Borel固定閉点は一つである。D3全schemeは [Eq,Hq,Fq] のrank≤2 locusであり、被約支持はpurecubeのP1、a=1 chartは C[b,u]/(u²)。cokerκから像L、ψ_Lの核とannihilatorを回収する族上の構成により、単なる点集合でなくスキームとして同定する。D4は滑らかな既約射影三様体であり、2×3 syzygy行列の最大小行列式から逆写像を構成してMU三様体そのものとscheme同型にした（`ep:four-point-recognition`）。proper性と源のflat性により、この同型はMUを含む古典側の非空Zariski開集合へ広がる（`ep:four-classical-open`）。

この開集合では、点に付随する(3,4)表現と双対(4,3)表現の任意の対の間に自然な非零Homがある。これが拡大の平方零endomorphismを生むため、純粋な(4,3)/(3,4)の組はSchurでなく排除できる。残る不安定候補には(3,2)部分因子または(2,3)商因子が必要である。因子対・中央m≤2・connecting map μ・残りの逆Serre条件の同時incidenceは未解決。明示代表、方程式、証明への参照は [completion_extensions.md](completion_extensions.md) に置く。

### properな候補空間と不安定completion

主稿 [completionの射影的境界](../papers/sections/completion-compactification.tex) は、奇数次元の任意の定余階数一netのθ安定性を、交代性を仮定せず証明する。また、rankκ≤20の射影的MU fiber全体がSpec Cである。全Borel固定閉点がcanonical MUだけであり、その点の局所環はCで開閉となる。もし補集合が非空なら射影性とBorel固定点定理から別の固定点が存在するので矛盾する。固定点が有限であることだけでは射影的fiber有限性は従わず、MU点の局所環を使うことが不可欠である。

束条件と滑らかさの古典側開集合にcanonical安定AS切断を構成したため、上記の一点性とproper性から、MUを含むZariski開集合で全θ半安定completionの一意性が従う（`cpp:classical-open-uniqueness`）。この射影的completion空間の議論を全AS completionへ広げるために残る条件は、第二netのAS⇒θ半安定である。第一netの半安定性は始点gateとSchur (4,4)の補題から既に従う。単に準有限・非分岐・分離であるだけでは足りず、T⊔(T−{t0})→Tの例がproper性の役割を示す。Borel固定点分類は、n=5,6の全17/55型、n=7の全373型を扱う。七次元の非canonicalな全型は、普遍支持・開軌道・多項式End、Schur補行列の余次元評価、残る三型のgauge正規形で排除した。最後の自己双対型（index86）でも、t0=0またはt5=0なら三角24次minor、両非零なら定数5-minor −675/484で排除できる。証明は `bfb:section`、再現は `scripts/verify_borel_boundary.py --max-dim 7` と `scripts/verify_borel_small_factors.py` と `scripts/verify_borel_seven.py`。一般点のrankを特殊点へ延長する議論は使わず、多項式Endの核次元の上半連続性と、安定性が強制する非零係数を使う。

不安定側の現行還元は [completion_extensions.md](completion_extensions.md) と主稿 `ptd:section` に記す。Schur性だけでdestabilizerは(3,2),(4,3),(5,4)へ限定でき、W上のPetri単射性から(a,b,r)=(1,3,0),(2,2,0),(3,1,0)となる。最小・最大destabilizerの両端は安定、中央はdim(m,m),m≤2の半安定因子。両端が一致する場合のHom/End仮定は自動となり、固定因子のμの必要階数は1,2,1。これらは数値的に矛盾せず、一般の不安定W候補はまだ排除していない。既存P⊕Pᵗの全上三角拡大が非Schurである障害は同ノートに保持する。apolar非AS反例は2×2行列代入の14×14det=−1984により半安定なので、半安定性だけでも排除できない。

