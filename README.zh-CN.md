# pdf-table-pull-lite

🌐 [English](README.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**免费，无需 API 密钥，在你自己的电脑上运行，文件不会上传到任何地方。**

从文字型 PDF 中提取表格，每个表格保存为一个 CSV 文件。CSV 为带 BOM 的 UTF-8，可直接用 Excel 打开。

不想安装、想在云端使用？按用量付费的版本在 Apify 上: [Apify](https://apify.com/tidybytetools/pdf-table-pull?ref=readme_zh-cn)

## 安装

```
pip install pdf-table-pull-lite
```

```
pipx install pdf-table-pull-lite
```

## 用法

```
pdf-table-pull-lite statement.pdf                 # CSV -> statement_tables/
pdf-table-pull-lite statement.pdf -o out/ -p 2-5  # pages 2-5
pdf-table-pull-lite statement.pdf -s text         # tables without border lines
```

需要 Excel 输出、扫描版 PDF 或跨页表格合并？请用付费版: **[Gumroad](https://tidybyte.gumroad.com/l/hkxqxh?utm_source=github&utm_medium=readme_zh-cn&utm_campaign=pdf-table-pull-lite)**

Python 3.10 及以上 / Windows、Mac、Linux / MIT 许可证

## 链接

- [网站](https://tidybytetools.com/zh/)
- [Apify](https://apify.com/tidybytetools/pdf-table-pull?ref=readme_zh-cn)
- [PyPI](https://pypi.org/project/pdf-table-pull-lite/)
- 完整说明、选项和限制请看英文 README: [README.md](README.md)

> 本翻译是英文版的摘要。如有不一致，以英文版为准。
