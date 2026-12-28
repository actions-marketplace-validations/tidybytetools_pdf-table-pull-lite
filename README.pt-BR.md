# pdf-table-pull-lite

🌐 [English](README.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**Grátis. Sem chave de API. Roda no seu próprio computador, então seus arquivos ficam com você.**

Uma ferramenta que extrai as tabelas de um PDF com texto e salva cada uma como arquivo CSV. Os CSV abrem direto no Excel (UTF-8 com BOM).

Quer usar na nuvem sem instalar? A versão paga por uso está no Apify: [Apify](https://apify.com/tidybytetools/pdf-table-pull?ref=readme_pt-br)

## Instalar

```
pip install pdf-table-pull-lite
```

```
pipx install pdf-table-pull-lite
```

## Como usar

```
pdf-table-pull-lite statement.pdf                 # CSV -> statement_tables/
pdf-table-pull-lite statement.pdf -o out/ -p 2-5  # pages 2-5
pdf-table-pull-lite statement.pdf -s text         # tables without border lines
```

Precisa de saída em Excel, PDFs escaneados ou juntar tabelas entre páginas? A versão paga faz isso: **[Gumroad](https://tidybyte.gumroad.com/l/hkxqxh?utm_source=github&utm_medium=readme_pt-br&utm_campaign=pdf-table-pull-lite)**

Python 3.10 ou mais novo / Windows, Mac e Linux / licença MIT

## Links

- [Site](https://tidybytetools.com/pt/)
- [Apify](https://apify.com/tidybytetools/pdf-table-pull?ref=readme_pt-br)
- [PyPI](https://pypi.org/project/pdf-table-pull-lite/)
- As instruções completas, opções e limites estão no README em inglês: [README.md](README.md)

> Esta tradução é um resumo do README em inglês. Se algo não bater, vale a versão em inglês.
