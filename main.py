#!/usr/bin/env python3
"""One spreadsheet formula that saves an hour: the unpaid list.

A single Excel 365 FILTER/MATCH spill returns only the invoice IDs
with no matching payment ID, so month-end reconciliation needs no
helper column, no fill-down and no row-by-row checking. The entry
text is kept as
named sections (title, formula, example, when-to-use, checklist) so
each of the four required parts stays checkable on its own. The
program writes only under $MAKEFUN_OUTPUT_DIR (never beside itself),
deterministically, inside the 1,000-character gate.
"""
import os

SECTIONS = {
    "title": "The unpaid list in one spill — no helper column (Excel 365)",
    "formula": (
        "Paste in E2: =FILTER(A2:A501,(A2:A501<>\"\")*"
        "ISNA(MATCH(A2:A501,C2:C501,0)),\"All paid\")"
    ),
    "example": (
        "A Invoice | C Paid ID | E2 spills down\n"
        "INV-101 | INV-102 | INV-101\n"
        "INV-102 | INV-104 | INV-103\n"
        "INV-103 |         |\n"
        "INV-104 |         |\n"
        "Only INV-101 and INV-103 have no payment, so only they spill."
    ),
    "when": (
        "When: month-end, 500 invoices in A against payment IDs in C "
        "— get the exact chase list in seconds instead of Ctrl+F-ing "
        "or ticking every row by hand."
    ),
    "errors": (
        "Errors: #SPILL! = clear the cells below E2; \"00123\" (text) "
        "never matches 123 (number) — format both ID columns the same "
        "way; trailing spaces (\"INV-101 \") also miss — TRIM the "
        "source lists; duplicate invoice IDs each appear — "
        "de-duplicate A first; if you extend past row 501, extend "
        "both ranges together. Blanks in A are already ignored, and "
        "no misses returns \"All paid\"."
    ),
}

ORDER = ["title", "formula", "example", "when", "errors"]


def entry_text():
    return "\n".join(SECTIONS[name] for name in ORDER) + "\n"


def main():
    text = entry_text()
    assert 1 <= len(text) <= 1000, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
