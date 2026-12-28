# Changelog

What changed in pdf-table-pull-lite, newest first.

## 1.4.0 - 2026-12-15

- **Borderless tables found.** `auto` now finds tables with no border lines from how the words line up (3 or more rows in steady columns), instead of pdfplumber's text strategy. On the public [benchmark](https://github.com/tidybytetools/benchmark) cases this fixes the two borderless tables that sat between paragraphs (0% before), and it no longer turns whole pages of running text into fake tables. Tests built from the benchmark cases are in `tests/test_bench_cases.py`.
- If PyMuPDF is installed, it is used as a second opinion on pages that look like a table we could not read (`extract(..., fallback=False)` turns it off). It is never required.
- Watermark text (big turned or very light, like `DRAFT`) is ignored. New `triage()` gives a cheap per-page check and flags scanned pages.

- **Much smaller install.** The `mcp` package is now an optional extra: `pip install "pdf-table-pull-lite[mcp]"`. The basic install no longer pulls in about 30 MB of MCP code. The MCP server works the same when the extra is installed. Without it, `pdf-table-pull-lite-mcp` prints what to install and stops.
- MCP app setups now start the server with `uvx --from "pdf-table-pull-lite[mcp]" pdf-table-pull-lite-mcp`. The old short command `uvx pdf-table-pull-lite mcp` prints the install hint instead of starting.

## 1.3.5 - 2026-12-08

- Fix: a table with only a line under the header and a line at the bottom (no vertical lines) came out as one column of squashed text. Auto mode now falls back to the spacing method when the ruled method finds no table with two or more columns. Found by our own six-PDF test, see the [comparison](https://tidybytetools.com/guides/pdf-table-extractors-tested/). New test and fixture added.

## 1.3.4 - 2026-12-02

- Every argument of the MCP tools now has a plain description, so AI helpers know what to send. No other changes.

## 1.3.3 - 2026-12-02

- Links now point to tidybytetools.com. The package is also listed in the MCP Registry as `com.tidybytetools/pdf-table-pull-lite`, under our own domain. No code changes.

## 1.3.2 - 2026-12-02

- MCP Registry listing: plainer description, an icon, and links to the hosted paid version ([Apify](https://apify.com/tidybytetools/pdf-table-pull?ref=mcp-registry)). No code changes.

## 1.3.1 - 2026-11-09

- Point Homepage, Documentation, and the MCP Registry websiteUrl at the official product page on [tidybytetools.github.io](https://tidybytetools.github.io/tools/pdf-table-pull/).
- README: add a clear Links section (Website, Apify cloud version where it exists, Pro on Gumroad) and a short FAQ.

## 1.3.0 - 2026-11-09

- Fix: if the CSV files were saved under a hidden folder like `.github/`, the artifact upload said no files were found. The upload now includes those folders.
- New: a GitHub Action (`action.yml`). Add `uses: tidybytetools/pdf-table-pull-lite@v1` to a workflow to pull the tables out of PDFs into CSV files.
- The action can read many PDFs at once, upload the CSVs as an artifact, and show a preview of the first tables on the run page.
- It warns about scanned pages. Set `fail-on-scanned` or `fail-if-no-tables` to `"true"` to fail the step instead.
- The command-line tool and MCP server did not change.

## 1.2.1 - 2026-11-04

- Fix: installing from the MCP Registry now starts the MCP server. Before, it started the plain command-line tool by mistake.
- New: `pdf-table-pull-lite mcp` starts the MCP server. `uvx pdf-table-pull-lite mcp` works too. The old `pdf-table-pull-lite-mcp` command still works.
- To read a file that is named `mcp`, use `./mcp`.

## 1.2.0 - 2026-11-04

- MCP tool now has safety labels (tool annotations) so AI apps know what it does:
  readOnlyHint false, destructiveHint true, idempotentHint true, openWorldHint false.
- The tool description now says when to use it and when not to.
- Needs mcp 1.10 or newer.

## 1.1.0 - 2026-11-04

- New: a free MCP server, `pdf-table-pull-lite-mcp`. It gives AI apps one tool, `extract_pdf_tables`.
- New: `llms.txt` with short notes for AI agents.
- You can install it from PyPI with `pip install pdf-table-pull-lite`.

## 1.0.0 - 2026-11-04

- First release.
- Pulls the tables out of a text PDF and saves each one as a CSV file.
- Picks border or spacing mode for you, and tells you which pages are scans.
