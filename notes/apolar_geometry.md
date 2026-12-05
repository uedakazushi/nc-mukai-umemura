# 対称第一関係から幾何的 thread への認識

2026-12-05 / v0.11

主稿 `atr:constant-rank` と `geo:section` に、束条件と滑らかさから canonical completion の AS-regular 性を得る証明を収めた。このノートは仮定・写像・残る分類問題を整理し、本文の証明は複製しない。

## 1. 入力と有限認識

C 上で q:Sym²W→B は concise、dim(W,B)=(4,3)、V=ker q とする。二次生成性と、線型 syzygy 行列が P(W*) の全点でrank6であることを仮定する。後者は現行稿の有限判定、すなわち次数6 Pfaffian P6≠0かつnet内にrank≤2 quadricなしにより認識する。

この束条件だけから、Tor積ηは全射、交代net Nの全非零形式はrank6、rankℓ2=14、Faenzi列は完全、対応するKronecker表現はθ安定となる。核心は二次形式pencilのannihilator Pについてdim P²≥34という補題であり、循環自己共役表示とt⁴への退化を用いる。`scripts/verify_pencil_product.py` が固定minorと普遍恒等式を検査する。

さらにX=Gr(3,V,N)の滑らかさを課す。これは35 Grassmann chart上の等方9式とJacobianの9-minorによる有限条件である。定階数6だけから滑らかさは従わず、その反例は主稿 `cnb:node` にある。

## 2. 幾何的比較の要点

- `geo:hb`, `geo:family`：等方UのKoszul syzygyをLΨへ持ち上げ、H0(E_P³(1))=0からΨp=0を得る。W⊗Zの単射性は三つの二次式の共通因子を排除する。Hilbert–Burchにより全点がarithmetically CMなtwisted cubicとなる。Xの被約性とfiberwise exactnessから平坦族を構成し、非被約な基底上の逆構成も保つ。比較相手はCM Hilbert locusであり、非CM境界を含む別のcompactificationは扱わない。
- `geo:fundamental`：定階数6 netに共通四次元等方空間がないこととHilbert–Burch解消から、0→Λ²U→W⊗E_X→B⊗U→Q*→0を各点で証明する。
- `geo:mukai2`, `geo:exceptional`：E_Xの双対の大域生成性、P(E_X*)上のξ⁴=8、K_Y=−2ξとKawamata–Viehweg消滅からtype(2,6)のMukai束を認識する。BKMの一意性・例外性と追加BBW表から四項例外束列を得る。
- `geo:fullness`：逆順双対列(O,Q,U*,E_X*)はcanonicalなrank/c1を持つ。Noginの還元とLemma4.1の共通I_p^aの曖昧さを、先頭Oからa=0として解消する。Polishchuk Thm1.2の追加Ext¹消滅は既知の完全列の側だけで確認し、循環せず完全性を得る。
- `geo:relations`, `geo:canonical-AS`：W*→Hom(E_X,U)の単射性はdim V=7>dim Sym²ker(a)=6から得る。基本完全列にHom(E_X,−)を適用して第一関係を元のqと同定し、第二の積は自然なTor contractionそのものである。Z*→H0(E_X*)は幾何的helixの次数一生成から同型となる。従ってoverlap次元8、κrank20、AS-regular延長が従う。

`verify_geometric_thread_bbw.py` は追加BBW表・Chern character・Euler行列の有理数演算だけを確認する。幾何的完全性、fullness、写像の一致は主稿の証明による。これらを形式証明器で検証したものではない。直接認識公式の独立した先行性は未確認である。

## 3. 完全分類へ残る課題

この結果で、指定した古典的開集合上にはcanonicalな安定AS切断がある。射影的MU fiberの境界排除とproper性を合わせると、MUを含むZariski開集合では全θ半安定completionがこの切断に一致する（主稿 `cpp:classical-open-uniqueness`）。半安定性を仮定しない全AS completionへの拡張は未証明である。MUと非零Jordanianの固定第一関係では全AS fiberの一意性を別に証明済み。

s=t=0かつcanonical exact-rank locusでは、Pfaffian境界D6の全点で末端Ext²≥3を証明した（`apo:pfaffian-non-as`）。従ってこの範囲ではcanonical AS⇒P6≠0が必要である。束条件のもう一方のrank≤2境界D2、滑らかさ、s=t=0、他completionの排除は未証明である。したがって、この有限な十分条件を全対称第一関係のAS必要十分条件とは呼ばない。非対称化可能な第一関係の像と、全AS completionのθ半安定性を引き続き調べる。

一次資料の正確な箇所と書誌情報は [文献比較](literature.md) および [references.bib](../papers/references.bib) を参照する。

## 4. D2 を支配する六変数正規形

一般のD2の点はrank2のquadricを指定して、GL4の合同変換とGL3のnetの基底変更により次の形へ移せる。

\[
Q_0=\operatorname{diag}(1,1,0,0),\qquad
Q_1=\operatorname{diag}(1,-1,1,1),\qquad
Q_2=\begin{pmatrix}
0&1&u&v\\1&0&w&x\\u&w&y&0\\v&x&0&z
\end{pmatrix}.
\]

支配性の理由は次の通り。`ker Q0`への一般の`Q1`の制限は非退化なので、Q0を保つ合同変換でQ1の交差blockを消し、下側blockを単位行列にする。上側2×2の自己共役作用素は一般には異なる二固有値を持つので対角化できる。Q1のスカラー倍とQ0の加算で上側固有値を`1,−1`にし、下側の基底を再規格化する。残る下側O2で一般のQ2の下側2×2blockを対角化する。Q2にQ0,Q1の線型結合を加えて先頭二対角成分を零とし、Q2のスカラー倍で01成分を1にする。これらは一般点での操作であり、すべての境界点の正規形を主張しない。

この支配族でcanonical行列の関数体上のPetri rankを高々49と示せれば、D6と同じ閉条件の延長により、`D2∩U0∩Ucan`全体で末端Ext²が非零となる。そのときcanonical AS⇒束条件が得られる。**この関数体上の階数上界は未確認。**

## 5. D2上の厳密な一点と再現手順

\[
Q_0=\operatorname{diag}(1,1,0,0),\quad Q_1=\operatorname{diag}(1,2,3,4),\quad
Q_2=\begin{pmatrix}2&1&3&2\\1&5&2&3\\3&2&7&1\\2&3&1&11\end{pmatrix}.
\]

この点は`D2\D6`に属する。`P6²=3600`、`s=t=0`、`rank ℓ2=14`、`rank κ=20`、末端複体の階数`(1,48,49)`をQ上で確認した。従ってcanonical completionはSchurで、`dim Ext²(I3,P3)=1`となり非ASである。一本の例からD2の一般点や全点へ階数欠損を拡張してはいけない。

```bash
python3 scripts/verify_symmetric_boundary.py --d2-example
```

## 6. 核Zを固定する変位では障害を見つけられない

canonical completionで`K=Z`と`S=im ℓ2`を固定すると、`δκ Z=0`は`δβ ℓ2=0`と同値である。実際、前者のW*の各成分は後者の`ℓ2(e_a,−)`への制限である。`rank ℓ2=14`なら、これは`δβ=Xβ`というFの基底変換だけを与える。従って分類に有効な非gaugeなPetri核ベクトルは**Zの変位を許す**必要がある。少数の射に支持する変位を探す際も、`δκ Z=0`ではなく`δκ Z∈im κ`を課す。

次の具体的な着手は、上の六変数族で有理Petri核ベクトルを一本構成し、既知の97次元のGL(F)×GL(V)軌道方向との独立性を有理数点で検証することである。全64×147行列の関数体消去を必要とはしない。D6では少数の列に支持する核の証明書が有効だったため、D2でも基底の選択と支持の縮小を先に行う。
