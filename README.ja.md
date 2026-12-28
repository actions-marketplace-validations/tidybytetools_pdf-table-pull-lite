# pdf-table-pull-lite

🌐 [English](README.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**無料・APIキー不要・自分のパソコンで動くので、ファイルは外に送られません。**

テキストのPDFから表を取り出し、表ごとにCSVファイルとして保存するツールです。CSVはUTF-8(BOM付き)なのでExcelでそのまま開けます。

インストールせずクラウドで使いたい場合は、従量課金版が Apify にあります: [Apify](https://apify.com/tidybytetools/pdf-table-pull?ref=readme_ja)

## インストール

```
pip install pdf-table-pull-lite
```

```
pipx install pdf-table-pull-lite
```

## 使い方

```
pdf-table-pull-lite statement.pdf                 # CSV -> statement_tables/
pdf-table-pull-lite statement.pdf -o out/ -p 2-5  # pages 2-5
pdf-table-pull-lite statement.pdf -s text         # tables without border lines
```

Excel出力、スキャンPDF、ページをまたぐ表の結合が必要なら有料版へ: **[Gumroad](https://tidybyte.gumroad.com/l/hkxqxh?utm_source=github&utm_medium=readme_ja&utm_campaign=pdf-table-pull-lite)**

Python 3.10 以上 / Windows・Mac・Linux / MITライセンス

## リンク

- [Webサイト](https://tidybytetools.com/ja/)
- [Apify](https://apify.com/tidybytetools/pdf-table-pull?ref=readme_ja)
- [PyPI](https://pypi.org/project/pdf-table-pull-lite/)
- 詳しい説明・オプション・制限事項は英語の README をご覧ください: [README.md](README.md)

> この翻訳は英語版の要約です。内容が違う場合は英語版が正しいです。
