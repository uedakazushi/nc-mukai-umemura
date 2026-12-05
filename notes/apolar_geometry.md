# 対称第一関係から幾何的 thread への認識

2026-12-05 / v0.10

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

AS性から束条件や滑らかさが必要になることも未証明である。したがって、この有限な十分条件を全対称第一関係のAS必要十分条件とは呼ばない。非対称化可能な第一関係の像と、全AS completionのθ半安定性を引き続き調べる。

一次資料の正確な箇所と書誌情報は [文献比較](literature.md) および [references.bib](../papers/references.bib) を参照する。
