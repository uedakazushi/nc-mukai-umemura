# 再現手順と確認範囲

2026-12-05 / v0.3

## 1. 数学・計算の状態

主原稿には UDF の結合性、重み filtration、Zhang twist、最高重み環と E8 中心、局所 Ore 表示、四頂点代数の積と bar 解消、Hochschild 剛性、非零 Cartan 微分、Gerstenhaber 構造、geometric helix と非可換 Fano minifold 性の証明を記載した。Faenzi の MU 固有の同変対角解消と自然な合成写像を用いて、計算する有限次元代数を幾何学的に同定した。

AS-regular な helix Z 代数の構成、四頂点代数との形式変形関手の同値、積のスキームにおける少なくとも二つの既約成分の存在、および剛的な軌道の閉包と指定した数値型の滑らかな可換 locus との集合としての交わりを、第5節で証明した。適用する Bondal–Polishchuk / Efimov–Lunts–Orlov、De Deken–Lowen、Polishchuk、Kuznetsov–Prokhorov–Shramov の一次資料を確認し、Grothendieck 圏・生成性・標識・自己同型群の仮定を明記した。これらの証明は独立に論理点検した。Noether 性、全 AS-regular Z 代数の大域モジュライの構成、成分の総数、交差のスキーム構造を確認したという意味ではない。

独立した複数の AI による論理点検を行ったが、人手の全体確認、査読、形式証明器による検証は未実施である。包括的な先行性確認も未完了であり、既知の構成と新規成果候補は文献比較ノートで区別する。

Python 3、NumPy、SymPy を使用する。浮動小数点計算は用いない。

```sh
python3 -m pip install -r requirements.txt
python3 scripts/verify_structure.py
python3 scripts/compute_hochschild.py
python3 scripts/compute_hochschild.py --check-certificate certificates/hochschild_t1_mod1009.json
```

`verify_structure.py` は最高重み環の Hilbert 有理式、Klein 不変式の三つの合理式恒等式、重み・次数、Euler 行列からの Serre 作用の最大冪単性・Euler 次数22・内在的反標準環の全次数 Hilbert 有理式、主稿の引用・参照・input を確認する。これらの検査を実行し、すべて一致した。

`compute_hochschild.py` は41次元の積を有理数で生成し、二つのファイバーの全84個の非自明な結合律、全1681組の H/E 導分性を確認する。正規化相対 Hochschild 微分を構成し、mod1009 の階数を計算する。可換点では `(3,245,658)`、非零点では `(3,247,668)` が得られる。

証明書モードは階数探索を行わず、保存された行・列の小行列を再構成し、行列式 `370` と `243` を独立に再計算する。サイズは247と668、和は cochain 次元915。標数零の階数の下界と複体の関係から `HH²=0` を証明する。証明書を作り直すときだけ次を使う。

```sh
python3 scripts/compute_hochschild.py --write-certificate certificates/hochschild_t1_mod1009.json
```

巨大な行列・実行ログは保存しない。行列は明示積から再生成でき、小行列の添字と検査用ハッシュを証明書に保持している。

混合微分と Gerstenhaber 構造の証明は、この厳密階数計算に加えて重み・持ち上がる導分・局所化したスペクトル系列を使う。新たな数値近似や未記録の行列計算に依存しない。Fano/minifold 性の証明は BP94 の中央 helix 判定と相対 mutation・導来基底変換・半連続性による。両者の証明を独立に点検したが、全 Kuranishi 写像と qgr(A) の比較は未実施である。

## 2. 組版

必要な環境：LuaTeX-ja を含む TeX Live / MacTeX、`lualatex`、`latexmk`、`bibtex`。研究全体の雛形は research-hub の `papers/paper-template.tex`、`papers/README.md`、`.latexmkrc`、`.vscode/` を参照した。

```sh
latexmk papers/nc-mukai-umemura.tex
```

出力は `build/nc-mukai-umemura.pdf` と `build/nc-mukai-umemura.synctex.gz`。主原稿の位置は `papers/`、分割原稿は `papers/sections/`、参照は主原稿から相対指定する。VS Code ではリポジトリ全体を開き、LaTeX Workshop のレシピを使う。program magic comment によるレシピの迂回はしない。

**今回の組版確認：** v0.3 の主原稿を LuaLaTeX・BibTeX・latexmk で組版し、31頁の PDF と SyncTeX を生成した。この実行環境の不完全な TeX 配布に不足していた標準パッケージと format を repo 外で補い、実際の repo の `.latexmkrc` と主原稿を使って実行した。通常の完全な日本語 TeX Live / MacTeX では上記のコマンドを使う。未解決の引用・参照、欠字、overfull / underfull box はない。全31頁の一覧画像と第5節の主要頁の拡大画像を点検し、表・行列・本文・文献の表示を確認した。SyncTeX の入力先は repo 内の主原稿を指す。LuaTeX-ja の array patch に関する互換性通知が一件残るが、該当する表・行列の表示は正常である。VS Code の設定とレシピ相当コマンドは確認し、UI の操作は未実施。

## 3. 保存と再開可能性

コード、証明書、文献、主稿、研究ノート、研究方針、ビルド・エディタ設定を GitHub の `main` に通常コミットで保存する。PDF・中間生成物・キャッシュ・外部論文PDFは追跡しない。GitHub Actions は追加・起動しない。

正本への反映と research-hub 更新は別々に確認する。保存された版の識別は Git のコミットで行い、過去版対応表や作業ログを現行一式に蓄積しない。
