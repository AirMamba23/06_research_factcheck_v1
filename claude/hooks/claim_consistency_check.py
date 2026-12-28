#!/usr/bin/env python3
"""Functional Upgrade (Research & Factcheck v1): claim_consistency_check.py

Cross-checks inline citation tags `[S01]` against reference table/definition rows
`| S01 |` or `[S01]:`, catching:
- dangling/undefined inline citations (cited in prose, missing from bibliography)
- unused bibliography entries (listed, never cited)
- stale publication years older than `--min-year` (default: 2022)
Zero external dependencies.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

INLINE_ID_RE = re.compile(r"\[(S\d{2,3})\]")
DEF_ROW_RE = re.compile(r"^\|\s*(S\d{2,3})\s*\|", re.M)
DEF_LINE_RE = re.compile(r"^\[(S\d{2,3})\]:", re.M)
YEAR_RE = re.compile(r"\b(19\d{2}|20\d{2})\b")


def check_consistency(text: str, min_year: int = 2022) -> dict[str, object]:
    cited = set(INLINE_ID_RE.findall(text))
    defined = set(DEF_ROW_RE.findall(text)) | set(DEF_LINE_RE.findall(text))
    dangling = sorted(cited - defined)
    unused = sorted(defined - cited)
    stale_lines: list[str] = []
    for idx, ln in enumerate(text.splitlines(), start=1):
        if DEF_ROW_RE.match(ln) or DEF_LINE_RE.match(ln):
            years = [int(y) for y in YEAR_RE.findall(ln)]
            if years and max(years) < min_year:
                stale_lines.append(f"L{idx}: max_year={max(years)} < {min_year}")
    return {"cited": len(cited), "defined": len(defined), "dangling": dangling, "unused": unused, "stale": stale_lines}


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: claim_consistency_check.py <report.md> [--min-year YYYY]")
        return 2
    min_year = int(argv[argv.index("--min-year") + 1]) if "--min-year" in argv else 2022
    txt = Path(argv[1]).resolve().read_text(encoding="utf-8", errors="replace")
    res = check_consistency(txt, min_year=min_year)
    print(
        f"CLAIM_CONSISTENCY: cited={res['cited']} | defined={res['defined']} "
        f"| dangling={len(res['dangling'])} | unused={len(res['unused'])} | stale={len(res['stale'])}"
    )
    for d in res["dangling"]:
        print(f"  - [DANGLING_REF] [{d}] used without source definition")
    for s in res["stale"]:
        print(f"  - [STALE_SOURCE] {s}")
    return 1 if res["dangling"] else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
