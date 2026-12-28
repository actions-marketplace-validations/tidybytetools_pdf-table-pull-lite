<p>
  <a href="https://github.com/tidybytetools">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tidybytetools/pdf-table-pull-lite/main/assets/tidybytetools-lockup-dark.png">
      <img alt="Tidy Byte Tools" src="https://raw.githubusercontent.com/tidybytetools/pdf-table-pull-lite/main/assets/tidybytetools-lockup-light.png" height="44">
    </picture>
  </a>
</p>

# pdf-table-pull-lite

<!-- tbt-top-cta -->
[![Run it hosted, no install](https://img.shields.io/badge/Run%20it%20hosted-no%20install-0b7285?style=for-the-badge)](https://apify.com/tidybytetools/pdf-table-pull?ref=readme_top_button)

**One-line install:** `pipx install pdf-table-pull-lite` (or `pip install pdf-table-pull-lite`). Hosted runs are pay per use on Apify. Apify's free plan includes monthly credit, enough to try it.

**Install in Claude Code:** `claude mcp add pdf-table-pull-lite -- uvx --from "pdf-table-pull-lite[mcp]" pdf-table-pull-lite-mcp`  
**Use it when you ask:** "Pull the tables out of this PDF as CSV."

[![Tests](https://github.com/tidybytetools/pdf-table-pull-lite/actions/workflows/tests.yml/badge.svg)](https://github.com/tidybytetools/pdf-table-pull-lite/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/tidybytetools/pdf-table-pull-lite/blob/main/LICENSE)
[![Version](https://img.shields.io/github/v/release/tidybytetools/pdf-table-pull-lite?label=version)](https://github.com/tidybytetools/pdf-table-pull-lite/releases)
[![Apify](https://apify.com/actor-badge?actor=tidybytetools/pdf-table-pull)](https://apify.com/tidybytetools/pdf-table-pull?ref=readme)
[![Listed on mcpservers.org](https://mcpservers.org/badge.svg)](https://mcpservers.org/servers/tidybytetools/pdf-table-pull-lite)
[![PyPI](https://img.shields.io/pypi/v/pdf-table-pull-lite)](https://pypi.org/project/pdf-table-pull-lite/)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/tidybytetools/pdf-table-pull-lite/badge)](https://scorecard.dev/viewer/?uri=github.com/tidybytetools/pdf-table-pull-lite)
[![Glama](https://glama.ai/mcp/servers/tidybytetools/pdf-table-pull-lite/badges/score.svg)](https://glama.ai/mcp/servers/tidybytetools/pdf-table-pull-lite)

🌐 [English](README.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**Free. No API key. Runs on your own computer, so your PDFs stay with you.**

A tool that pulls the tables out of a text PDF and saves each one as a CSV file.

Need it in the cloud with no install? The pay-per-use version is on [Apify](https://apify.com/tidybytetools/pdf-table-pull?ref=readme).

## Is this the right tool?

**Use it when** your PDF has real text (not a scan) and you want each table as a CSV file from one command, or from an AI app through MCP.

**Skip it when:**
- The PDF is a scan or photo. This tool skips those pages and tells you which ones. You need OCR (the paid version has it).
- You want full control over every table setting in code. Use [pdfplumber](https://github.com/jsvine/pdfplumber) or [Camelot](https://github.com/camelot-dev/camelot) directly.
- The layout is hard (merged cells, tables with no clear columns). Check the CSV by hand, or try a layout-model tool such as [Docling](https://github.com/docling-project/docling), which is a much bigger install.

**Alternative to:** pdfplumber, Camelot and tabula-py, when you want a ready command and a list of skipped scan pages instead of code.

## Example

From a real text PDF (`ruled.pdf` in the tests folder), the first table was saved as this CSV:

```csv
Region,Q1,Q2
North,"1,200","1,350"
South,980,(40)
```

The same file also had 3 more tables. The tool writes one CSV file per table. Scanned, image-only pages are skipped and listed. This free tool does not write Excel and does not do OCR.

![A terminal run of pdf-table-pull-lite pulling the first table from a PDF into a CSV file](docs/demo.gif)

Need Excel output, scanned PDFs or tables joined across pages? The paid version does that: **[pdf-table-pull on Gumroad](https://tidybyte.gumroad.com/l/hkxqxh?utm_source=github&utm_medium=readme&utm_campaign=pdf-table-pull-lite)**

Runs on your own computer, so your PDFs are never uploaded anywhere. MIT license. Python 3.10 or newer, on Windows, Mac and Linux.

Also searched as: ES: extraer tablas de PDF, PDF a CSV / PT: extrair tabelas de PDF / DE: PDF-Tabellen extrahieren / FR: extraire des tableaux PDF / JA: PDFテーブル抽出、PDFをCSVに

## Benchmark

- PDF tables: pdf-table-pull-lite puts 100.0% of table cells in the right place. Docling gets 83.3%, and PyMuPDF find_tables gets 100.0% (a tie with the best).

![Benchmark chart](https://tidybytetools.com/benchmarks/charts/pdf-tables.png)

Where we lose: peak memory (66.1 vs 62.7 for pdfplumber); files per second (31.68 vs 72.29 for Camelot stream).

All numbers, charts, losses and how to rerun it: [tidybytetools.com/benchmarks](https://tidybytetools.com/benchmarks/). Benchmark run: 2026-12-21 17:01 UTC.

## Links

- **[Website](https://tidybytetools.com/tools/pdf-table-pull/?utm_source=github&utm_medium=readme&utm_campaign=pdf-table-pull-lite)** — product page with prices and options
- **[Apify (no-install cloud version)](https://apify.com/tidybytetools/pdf-table-pull?ref=readme)** — pay only for what you use
- **[Pro version on Gumroad](https://tidybyte.gumroad.com/l/hkxqxh?utm_source=github&utm_medium=readme&utm_campaign=pdf-table-pull-lite)** — Excel output, scanned PDFs, tables joined across pages

<!-- mcp-name: io.github.tidybytetools/pdf-table-pull-lite -->
<!-- mcp-name: com.tidybytetools/pdf-table-pull-lite -->

## Install

```
pip install pdf-table-pull-lite
```

The basic install is small. The MCP server for your AI app is optional and needs the `mcp` extra, which pulls in a bigger package:

```
pip install "pdf-table-pull-lite[mcp]"
```

Or use pipx, which keeps it in its own space:

```
pipx install pdf-table-pull-lite
```

Want the newest code from GitHub instead?

```
pip install git+https://github.com/tidybytetools/pdf-table-pull-lite
```

## Use it

```
pdf-table-pull-lite statement.pdf                 # CSVs go in statement_tables/
pdf-table-pull-lite statement.pdf -o out/ -p 2-5  # only pages 2 to 5
pdf-table-pull-lite statement.pdf -s text         # tables with no border lines
```

Example run:

```
Found 2 table(s).
  page1_table1: 2 rows x 3 columns
  page1_table2: 2 rows x 2 columns
Saved: statement_tables/page1_table1.csv
Saved: statement_tables/page1_table2.csv
```

You get one CSV per table, named after its page. The CSVs open straight in Excel (they're saved as UTF-8 with a BOM so accents show correctly).

`--strategy` (`-s`): `auto` (the default) finds tables with ruled borders first, then tables with no border lines from how the words line up (3 or more rows in steady columns, so normal paragraphs and two-column text are not mistaken for tables). `lines` is ruled tables only, `text` is borderless only. If [PyMuPDF](https://github.com/pymupdf/PyMuPDF) happens to be installed, it is asked as a second opinion on pages that look like a table we could not read; `fallback=False` in Python turns that off. Big turned or very light watermark text (like `DRAFT`) is ignored.

Python: `from pdf_table_pull_lite import triage` gives a cheap per-page check (text amount, image cover, broken characters) and flags scanned pages.

When you run it in a terminal it ends with one short line about the paid version. `--quiet` turns it off, and it never shows when output is piped or redirected.

## Known limits

- **Scanned PDFs.** Pages that are just an image (no text layer) are skipped, and the tool tells you which ones.
- **Tables that continue onto the next page** come out as separate CSVs, one per page.
- **Odd layouts.** Tables with merged cells or no clear columns can come out with cells in the wrong spot. Check the CSV.
- **CSV only.** No Excel or JSON output, no number cleanup (so `(40)` stays as text), and no password-protected PDFs.

## Lite vs paid

| | lite (free) | [pdf-table-pull](https://tidybyte.gumroad.com/l/hkxqxh?utm_source=github&utm_medium=readme&utm_campaign=pdf-table-pull-lite) |
|---|---|---|
| Text PDFs, ruled or spaced tables | yes | yes |
| CSV output | yes | yes |
| Excel (one sheet per table) and JSON output | no | yes |
| Scanned PDFs (OCR) | no | yes |
| Join tables across pages | no | yes |
| Numbers cleaned (`1,200` → 1200, `(40)` → -40) | no | yes |
| Password-protected PDFs | no | yes |

## How it compares to other free tools

All of these are free and open source. Pick what fits you.

| | pdf-table-pull-lite | [pdfplumber](https://github.com/jsvine/pdfplumber) | [Camelot](https://github.com/camelot-dev/camelot) | [tabula-py](https://github.com/chezou/tabula-py) |
|---|---|---|---|---|
| What it is | Command line tool | Python library | Python library + CLI | Python wrapper for Tabula |
| Needs Java | no | no | no | yes |
| One command to get CSVs | yes | no, you write code | yes | yes |
| Picks border or spacing mode for you | yes (`auto`) | no | no | yes (guess) |
| Tells you which pages are scans | yes | no | no | no |
| Built-in MCP server for AI apps | yes | no | no | no |
| Lots of tuning knobs | no | yes | yes | some |

This tool is built on pdfplumber. If you want full control in your own code, use pdfplumber or Camelot directly.

## Use it with your AI app (MCP)

There is a small free MCP server (it needs the `mcp` extra: `pip install "pdf-table-pull-lite[mcp]"`, or just use the `uvx` command below). It gives your AI app one tool, `extract_pdf_tables`. No API key or account is needed. It needs [uv](https://docs.astral.sh/uv/), which gives you the `uvx` command.

Run it by hand to check it starts (it waits quietly for an app to talk to it):

```
uvx --from "pdf-table-pull-lite[mcp]" pdf-table-pull-lite-mcp
```

Pick your app below and copy the block. Restart the app after you save.

### Claude Desktop

Open **Settings > Developer > Edit Config**. That opens `claude_desktop_config.json`. Add this:

```json
{
  "mcpServers": {
    "pdf-table-pull-lite": {
      "command": "uvx",
      "args": ["--from", "pdf-table-pull-lite[mcp]", "pdf-table-pull-lite-mcp"]
    }
  }
}
```

If Claude says it can't find `uvx`, run `which uvx` (Mac/Linux) or `where uvx` (Windows) and put that full path in `"command"`.

### Cursor

Put the same block in `~/.cursor/mcp.json` (all projects) or `.cursor/mcp.json` (one project):

```json
{
  "mcpServers": {
    "pdf-table-pull-lite": {
      "command": "uvx",
      "args": ["--from", "pdf-table-pull-lite[mcp]", "pdf-table-pull-lite-mcp"]
    }
  }
}
```

### VS Code

VS Code uses `servers`, not `mcpServers`. Put this in `.vscode/mcp.json` in your project, or run **MCP: Open User Configuration** to use it everywhere:

```json
{
  "servers": {
    "pdf-table-pull-lite": {
      "type": "stdio",
      "command": "uvx",
      "args": ["--from", "pdf-table-pull-lite[mcp]", "pdf-table-pull-lite-mcp"]
    }
  }
}
```

Or add it with one command:

```
code --add-mcp '{"name":"pdf-table-pull-lite","type":"stdio","command":"uvx","args":["--from","pdf-table-pull-lite[mcp]","pdf-table-pull-lite-mcp"]}'
```

### Cline

In the Cline panel, click the **MCP Servers** icon, open **Configure**, then click **Configure MCP Servers**. Add this inside `mcpServers`:

```json
{
  "mcpServers": {
    "pdf-table-pull-lite": {
      "command": "uvx",
      "args": ["--from", "pdf-table-pull-lite[mcp]", "pdf-table-pull-lite-mcp"],
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

### Codex

One command:

```
codex mcp add pdf-table-pull-lite -- uvx --from "pdf-table-pull-lite[mcp]" pdf-table-pull-lite-mcp
```

Or add this to `~/.codex/config.toml`:

```toml
[mcp_servers.pdf-table-pull-lite]
command = "uvx"
args = ["--from", "pdf-table-pull-lite[mcp]", "pdf-table-pull-lite-mcp"]
```

### Gemini CLI

This repo is also a Gemini CLI extension. Install it with:

```
gemini extensions install https://github.com/tidybytetools/pdf-table-pull-lite
```

Tool: `extract_pdf_tables(path, pages="", strategy="auto", output_dir="")`. It returns a list with the CSV text of each table. If you set `output_dir`, it saves the CSVs there and returns the file paths instead.

## Use it in GitHub Actions

Pull the tables out of PDFs in your repo, or out of a PDF report your workflow downloads, every time it runs. You get one CSV per table and a preview on the run page.

```yaml
name: PDF tables
on: [push, workflow_dispatch]
permissions:
  contents: read
jobs:
  tables:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: tidybytetools/pdf-table-pull-lite@v1
        with:
          files: reports/**/*.pdf
          artifact-name: pdf-tables   # download the CSVs from the run page
```

Each PDF gets its own folder of CSVs inside `pdf-tables/`, named after the PDF's path. For example `reports/june.pdf` gives `pdf-tables/reports/june/page1_table1.csv`.

It runs the code in the same tag you pick, with a fixed pdfplumber version. No API key, no account, and your PDFs are not sent anywhere outside GitHub. It works on Linux, Windows and Mac runners. Scanned pages (just a picture, no text) are skipped with a warning.

### Inputs

| Input | Default | What it does |
|---|---|---|
| `files` | `**/*.pdf` | Which PDFs to read. Glob patterns, one per line or split by commas. |
| `exclude` | `node_modules/**`, `**/node_modules/**`, `vendor/**` | Patterns to skip. |
| `output-dir` | `pdf-tables` | Folder for the CSV files. |
| `pages` | (empty) | Pages to read in every PDF, like `1,3-5`. Empty reads all pages. |
| `strategy` | `auto` | `lines` (tables with borders), `text` (lined up by spaces), or `auto` (lines, then text). |
| `fail-if-no-tables` | `false` | Fail when a PDF has no tables. |
| `fail-on-scanned` | `false` | Fail when a PDF has scanned pages with no text. |
| `fail-if-no-files` | `true` | Fail when no files match. |
| `artifact-name` | (empty) | If set, upload the CSVs as an artifact with this name. Hidden folders like `.github/` are included. |
| `python-version` | (empty) | Python to set up. Empty uses the runner's Python (3.10 or newer). |

### Outputs

| Output | What it is |
|---|---|
| `files` | How many PDFs were read. |
| `tables` | How many tables were saved as CSV. |
| `scanned-files` | How many PDFs have scanned pages. |
| `output-dir` | The folder with the CSV files. |

## For AI agents

- **Use when:** you have a local PDF with real text (you can select the words) and need its tables as rows.
- **Don't use when:** the PDF is a scan or photo, it has a password, or you need Excel. Those pages get skipped. Use the paid version for those.
- **Input:** a file path, plus optional `pages` like `1,3-5` and `strategy` (`auto`, `lines`, `text`).
- **Output:** a list of CSV strings, one per table, first row is the header. Empty list means no tables were found.
- CLI exit code is 0 on success and 1 on error (message on stderr). See also [`llms.txt`](https://github.com/tidybytetools/pdf-table-pull-lite/blob/main/llms.txt).

## Tests

```
pip install pdfplumber "mcp<2"
python3 -m unittest discover tests
```

## FAQ

**What PDFs work?**
Text PDFs where you can select the words. Scanned (picture-only) pages are skipped.

**Do my PDFs leave my computer?**
No. The tool runs on your computer. Nothing is uploaded.

**How is this different from the Pro version?**
Pro adds Excel and JSON output, OCR for scans, and tables joined across pages.

**Does it work with AI apps?**
Yes. It includes a free MCP server. No API key.
## License

MIT. See `LICENSE`.
