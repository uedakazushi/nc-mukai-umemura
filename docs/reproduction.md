# 再現手順と確認範囲

2026-12-05 / v0.1

## 1. 数学・計算の状態

主原稿には UDF の結合性、重み filtration、Zhang twist、最高重み環と E8 中心、局所 Ore 表示、四頂点代数の積と bar 解消、Hochschild 剛性の証明を記載した。Faenzi の MU 固有の同変対角解消と自然な合成写像を用いて、計算する有限次元代数を幾何学的に同定した。

独立した複数の AI による論理点検を行ったが、人手の全体確認、査読、形式証明器による検証は未実施である。包括的な先行性確認も未完了であり、既知の構成と新規成果候補は文献比較ノートで区別する。

Python 3、NumPy、SymPy を使用する。浮動小数点計算は用いない。

```sh
python3 -m pip install -r requirements.txt
python3 scripts/verify_structure.py
python3 scripts/compute_hochschild.py
python3 scripts/compute_hochschild.py --check-certificate certificates/hochschild_t1_mod1009.json
```

`verify_structure.py` は最高重み環の Hilbert 有理式、Klein 不変式の三つの合理式恒等式、重み・次数、主稿の引用・参照・input を確認する。

`compute_hochschild.py` は41次元の積を有理数で生成し、二つのファイバーの全84個の非自明な結合律、全1681組の H/E 導分性を確認する。正規化相対 Hochschild 微分を構成し、mod1009 の階数を計算する。可換点では `(3,245,658)`、非零点では `(3,247,668)` が得られる。

証明書モードは階数探索を行わず、保存された行・列の小行列を再構成し、行列式 `370` と `243` を独立に再計算する。サイズは247と668、和は cochain 次元915。標数零の階数の下界と複体の関係から `HH²=0` を証明する。証明書を作り直すときだけ次を使う。

```sh
python3 scripts/compute_hochschild.py --write-certificate certificates/hochschild_t1_mod1009.json
```

巨大な行列・実行ログは保存しない。行列は明示積から再生成でき、小行列の添字と検査用ハッシュを証明書に保持している。

## 2. 組版

必要な環境：LuaTeX-ja を含む TeX Live / MacTeX、`lualatex`、`latexmk`、`bibtex`。研究全体の雛形は research-hub の `papers/paper-template.tex`、`papers/README.md`、`.latexmkrc`、`.vscode/` を参照した。

```sh
latexmk papers/nc-mukai-umemura.tex
```

出力は `build/nc-mukai-umemura.pdf` と `build/nc-mukai-umemura.synctex.gz`。主原稿の位置は `papers/`、分割原稿は `papers/sections/`、参照は主原稿から相対指定する。VS Code ではリポジトリ全体を開き、LaTeX Workshop のレシピを使う。program magic comment によるレシピの迂回はしない。

**今回の組版確認：** 初回の実行では環境に `lualatex.fmt` と LuaTeX-ja のクラスがなく、組版を完了できなかった。環境の修復・組版結果を確認した場合にのみ、この記述を更新する。静的な TeX の引用・ラベル・input 検査と、実際の組版・PDF表示確認を区別する。VS Code UI の動作確認は未実施。

## 3. 保存と再開可能性

コード、証明書、文献、主稿、研究ノート、研究方針、ビルド・エディタ設定を GitHub の `main` に通常コミットで保存する。PDF・中間生成物・キャッシュ・外部論文PDFは追跡しない。GitHub Actions は追加・起動しない。

正本への反映と research-hub 更新は別々に確認する。保存された版の識別は Git のコミットで行い、過去版対応表や作業ログを現行一式に蓄積しない。
