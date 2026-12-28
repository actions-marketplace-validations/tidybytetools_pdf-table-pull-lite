"""Regression tests built from the public benchmark corpus (tidybytetools/benchmark, corpus/pdf).
Each case has a known right answer in fixtures/bench/truth.json."""
import json, os, re, sys, unittest
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
BX = os.path.join(HERE, "fixtures", "bench")
TRUTH = json.load(open(os.path.join(BX, "truth.json"), encoding="utf-8"))
TABLE_CASES = sorted(TRUTH["tables"]) + ["L2-merged-cells", "L3-borderless"]


def norm(c):
    return re.sub(r"\s+", " ", str(c or "")).strip()


def truth_tables(name):
    if name in TRUTH["tables"]:
        return TRUTH["tables"][name], set()
    t = TRUTH["layout"][name]
    return t["tables"], {tuple(x) for x in t["span_cells"]}


def grid_ok(truth, got, spans):
    """Share of truth cells found at the same row and column in the best matching table."""
    best = 0
    for g in got:
        ok = 0
        for i, r in enumerate(truth):
            for j, c in enumerate(r):
                v = norm(g[i][j]) if i < len(g) and j < len(g[i]) else None
                ok += v == norm(c) or ((i, j) in spans and v == "")
        best = max(best, ok)
    return best / sum(len(r) for r in truth)


def merge_pages(truth, got):
    hdr = [norm(c) for c in truth[0]]; rows = []
    for g in got:
        if g and len(g[0]) == len(truth[0]):
            for r in g:
                if [norm(c) for c in r] == hdr and rows:
                    continue
                rows.append(r)
    return [rows] if rows else []


def words(s):
    return re.findall(r"[a-z0-9]+", (s or "").lower())


def recall(texts, out):
    t = Counter(w for x in texts for w in words(x)); o = Counter(words(out))
    return sum((t & o).values()) / max(1, sum(t.values()))


def ocr_available():
    import shutil
    for mod in ("rapidocr", "rapidocr_onnxruntime"):
        try:
            __import__(mod)
            return True
        except Exception:
            pass
    return shutil.which("tesseract") is not None

import pdf_table_pull_lite as lite


class BenchCases(unittest.TestCase):
    def test_every_bench_table_auto(self):
        for name in TABLE_CASES:
            with self.subTest(name=name):
                tables, scanned = lite.extract(os.path.join(BX, name + ".pdf"), fallback=False)
                got = [t["rows"] for t in tables]
                truth, spans = truth_tables(name)
                for t in truth:
                    g = merge_pages(t, got) if name.startswith("05") else got
                    self.assertEqual(grid_ok(t, g, spans), 1.0, f"{name}: {got}")

    def test_no_fake_tables_in_prose(self):
        for name in ("L1-two-column", "L4-headers-footers"):
            with self.subTest(name=name):
                tables, _ = lite.extract(os.path.join(BX, name + ".pdf"), fallback=False)
                self.assertEqual(tables, [])

    def test_borderless_table_only_once(self):
        tables, _ = lite.extract(os.path.join(BX, "08-borderless-between-text.pdf"), fallback=False)
        self.assertEqual(len(tables), 1)
        self.assertEqual(tables[0]["rows"][0], ["City", "Population", "Area km2"])

    def test_triage_flags_scan(self):
        tri = lite.triage(os.path.join(BX, "L5-scanned.pdf"))
        self.assertEqual(tri[0]["flag"], "scanned")

    def test_scanned_page_skipped_without_ocr(self):
        tables, scanned = lite.extract(os.path.join(BX, "L5-scanned.pdf"))
        self.assertEqual(scanned, [1])


if __name__ == "__main__":
    unittest.main()
