# pdf-table-pull-lite

🌐 [English](README.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**Gratis. Sin clave de API. Funciona en tu propia computadora, así que tus archivos no salen de ella.**

Una herramienta que saca las tablas de un PDF con texto y guarda cada una como archivo CSV. Los CSV se abren directo en Excel (UTF-8 con BOM).

¿La quieres en la nube sin instalar nada? La versión de pago por uso está en Apify: [Apify](https://apify.com/tidybytetools/pdf-table-pull?ref=readme_es)

## Instalar

```
pip install pdf-table-pull-lite
```

```
pipx install pdf-table-pull-lite
```

## Cómo usarla

```
pdf-table-pull-lite statement.pdf                 # CSV -> statement_tables/
pdf-table-pull-lite statement.pdf -o out/ -p 2-5  # pages 2-5
pdf-table-pull-lite statement.pdf -s text         # tables without border lines
```

¿Necesitas salida a Excel, PDF escaneados o unir tablas entre páginas? La versión de pago lo hace: **[Gumroad](https://tidybyte.gumroad.com/l/hkxqxh?utm_source=github&utm_medium=readme_es&utm_campaign=pdf-table-pull-lite)**

Python 3.10 o más nuevo / Windows, Mac y Linux / licencia MIT

## Enlaces

- [Sitio web](https://tidybytetools.com/es/)
- [Apify](https://apify.com/tidybytetools/pdf-table-pull?ref=readme_es)
- [PyPI](https://pypi.org/project/pdf-table-pull-lite/)
- Las instrucciones completas, opciones y límites están en el README en inglés: [README.md](README.md)

> Esta traducción es un resumen del README en inglés. Si algo no coincide, vale la versión en inglés.
