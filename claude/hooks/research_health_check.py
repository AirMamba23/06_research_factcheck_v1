#!/usr/bin/env python3
"""L1 Guard (Research & Factcheck v1): research_health_check.py"""
from __future__ import annotations

import sys
from pathlib import Path


def main(argv: list[str]) -> int:
    root = Path(argv[1]).resolve() if len(argv) > 1 else Path.cwd().resolve()
    issues: list[str] = []
    for p in (root / "claude" / "rules" / "00-L2-core.md", root / "codex" / "AGENTS.md"):
        if not p.is_file() or len(p.read_text(encoding="utf-8", errors="replace").splitlines()) > 38:
            issues.append(f"L2 missing or >38 lines: {p}")
    cs = {p.parent.name for p in (root / "claude" / "skills").glob("*/SKILL.md")}
    xs = {p.parent.name for p in (root / "codex" / "skills").glob("*/SKILL.md")}
    if cs != xs:
        issues.append(f"skill parity mismatch: {sorted(cs)} vs {sorted(xs)}")
    if issues:
        print("RESEARCH_HEALTH_CHECK: FAIL\n" + "\n".join(f"  - {i}" for i in issues))
        return 1
    print("RESEARCH_HEALTH_CHECK: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
