#!/usr/bin/env python3
"""L1 Guard (Research & Factcheck v1): citation_audit_guard.py

Stage-1 deterministic citation checker (HALLMARK / CiteAudit pattern):
- extracts arXiv IDs, DOIs, and HTTP(S) URLs from a markdown report
- validates arXiv YYMM plausibility (MM must be 01..12)
- flags `[UNVERIFIED]` / `[CITATION NEEDED]` markers
- warns on quantitative percentage claims lacking nearby citation markers
- optional `--live-check` probes HTTP HEAD with GET fallback (stdlib urllib)
"""
from __future__ import annotations

import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ARXIV_RE = re.compile(r"\barXiv:\s*([0-9]{4}\.[0-9]{4,5}(?:v[0-9]+)?)\b", re.I)
DOI_RE = re.compile(r"\b10\.[0-9]{4,9}/[-._;()/:A-Z0-9]+\b", re.I)
URL_RE = re.compile(r"https?://[^\s)\]>]+")
UNVERIFIED_RE = re.compile(r"\[UNVERIFIED\]|\[CITATION NEEDED\]", re.I)
PCT_CLAIM_RE = re.compile(r"\b\d{1,3}(?:[.,]\d+)?\s*%")
SRC_MARKER_RE = re.compile(r"(arXiv:|10\.\d{4,9}/|https?://|\[[A-Z0-9-]+\])", re.I)


def invalid_arxiv_ids(ids: list[str]) -> list[str]:
    bad: list[str] = []
    for aid in ids:
        mm = int(aid[2:4])
        if mm < 1 or mm > 12:
            bad.append(f"{aid} (invalid month {mm:02d})")
    return bad


def uncited_percentage_lines(text: str) -> list[str]:
    warns: list[str] = []
    for idx, ln in enumerate(text.splitlines(), start=1):
        s = ln.strip()
        if not s or s.startswith("#") or s.startswith("```"):
            continue
        if PCT_CLAIM_RE.search(s) and not SRC_MARKER_RE.search(s):
            warns.append(f"L{idx}: {s[:90]}")
    return warns


def live_probe(url: str) -> str:
    headers = {"User-Agent": "research-cite-guard/1.1"}
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=6) as resp:
                return f"HTTP {resp.status} ({method})"
        except urllib.error.HTTPError as exc:
            if method == "HEAD" and exc.code in (403, 405):
                continue
            return f"HTTP {exc.code} ({method})"
        except Exception as exc:
            return f"ERR ({exc})"
    return "ERR"


def main(argv: list[str]) -> int:
    live = "--live-check" in argv
    args = [a for a in argv[1:] if a != "--live-check"]
    if not args:
        print("Usage: citation_audit_guard.py [--live-check] <report.md>")
        return 2
    path = Path(args[0]).resolve()
    if not path.is_file():
        print(f"CITATION_AUDIT_GUARD: ERROR file not found: {path}")
        return 2
    txt = path.read_text(encoding="utf-8", errors="replace")
    arxiv_ids = sorted(set(ARXIV_RE.findall(txt)))
    dois = sorted(set(DOI_RE.findall(txt)))
    urls = sorted(set(URL_RE.findall(txt)))
    unverified = len(UNVERIFIED_RE.findall(txt))
    bad_arxiv = invalid_arxiv_ids(arxiv_ids)
    uncited = uncited_percentage_lines(txt)

    print(
        f"CITATION_AUDIT_GUARD: arxiv={len(arxiv_ids)} (bad={len(bad_arxiv)}) "
        f"| doi={len(dois)} | urls={len(urls)} | unverified={unverified} | uncited_pct={len(uncited)}"
    )
    for b in bad_arxiv:
        print(f"  - [INVALID_ARXIV] {b}")
    for u in uncited[:10]:
        print(f"  - [UNCITED_PCT] {u}")
    if live:
        for aid in arxiv_ids:
            print(f"  - arXiv:{aid} -> {live_probe(f'https://arxiv.org/abs/{aid}')}")
        for u in urls[:20]:
            print(f"  - {u[:70]} -> {live_probe(u)}")
    return 1 if (unverified > 0 or bad_arxiv) else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
