#!/usr/bin/env python3
"""One spreadsheet formula that saves an hour: the unpaid chase list.

A single Excel 365 FILTER/MATCH spill returns only the invoices with
no matching payment ID, each beside the amount still owed, so
month-end reconciliation needs no helper column, no fill-down and no
row-by-row checking. The entry text is kept as named sections
(title, formula, example, when-to-use, checklist) so each of the
four required parts stays checkable on its own. The program writes
only under $MAKEFUN_OUTPUT_DIR (never beside itself, so a read-only
repository directory cannot break the run), deterministically,
inside the 1,000-character gate.
"""
import os

SECTIONS = {
    "title": "The unpaid chase list, with amounts, in one spill (Excel 365)",
    "formula": (
        "Paste in E2: =FILTER(A2:B501,(A2:A501<>\"\")*"
        "ISNA(MATCH(A2:A501,C2:C501,0)),\"All paid\")"
    ),
    "example": (
        "A Invoice | B Amount | C Paid ID | E2 spills E:F\n"
        "INV-101 | 120 | INV-102 | INV-101 | 120\n"
        "INV-102 | 80  | INV-104 | INV-103 | 45\n"
        "INV-103 | 45  |         |\n"
        "INV-104 | 60  |         |\n"
        "Only unpaid invoices spill, each with the amount still "
        "owed: chase INV-101 ($120) and INV-103 ($45)."
    ),
    "when": (
        "When: month-end, 500 invoices against a payment-ID export "
        "— one paste replaces an hour of Ctrl+F, ticking rows and "
        "re-typing amounts into a chase email."
    ),
    "errors": (
        "Errors: #SPILL! = clear E:F below row 2; \"00123\" (text) "
        "never matches 123 (number) — format A and C alike; "
        "trailing spaces also miss — TRIM both lists; duplicate "
        "IDs in A spill twice — de-duplicate first; extend A:B "
        "and C ranges together past row 501. Blanks in A are "
        "ignored; no misses returns \"All paid\"."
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
