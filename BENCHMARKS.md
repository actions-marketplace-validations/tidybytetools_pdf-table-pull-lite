# Benchmarks for pdf-table-pull-lite

These numbers come from our benchmark run of 2026-12-21 17:01 UTC. Every number is taken from results/results.json. Charts and the full comparison: https://tidybytetools.com/benchmarks/

- PDF tables: pdf-table-pull-lite puts 100.0% of table cells in the right place. Docling gets 83.3%, and PyMuPDF find_tables gets 100.0% (a tie with the best).

![pdf-tables](benchmarks/pdf-tables.png)

## Where we lose

- PDF to Markdown and tables: Peak memory, MB: **66.1** (pdf-table-pull-lite (TBT)) vs 62.7 (pdfplumber)
- PDF to Markdown and tables: Files per second: **31.68** (pdf-table-pull-lite (TBT)) vs 72.29 (Camelot stream)

## How it was tested

- Every test file is made by a script, so the right answer is known. Each tool runs with its default settings.
- Cold start is the median of 3 fresh runs. Peak memory is the most memory the process used.
- The plain-AI (LLM) baseline was not run (no LLM API key in the environment).
- Setup: Python 3.12, pinned packages, rerun every Monday by GitHub Actions.
