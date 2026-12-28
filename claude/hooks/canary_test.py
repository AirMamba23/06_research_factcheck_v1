#!/usr/bin/env python3
"""Self-test canary for citation_audit_guard.py (no git repo required)."""
from __future__ import annotations

import citation_audit_guard as g

bad_ids = g.invalid_arxiv_ids(["2613.12345", "2602.23452", "2500.00001"])
assert len(bad_ids) == 2, f"expected 2 invalid arXiv IDs, got {bad_ids}"

sample = "Our model improves accuracy by 42%.\nPer [S01], accuracy rose 12% (arXiv:2602.23452).\n"
uncited = g.uncited_percentage_lines(sample)
assert len(uncited) == 1, f"expected 1 uncited pct line, got {uncited}"
print("CANARY_06_RESEARCH: PASS (arXiv month check + uncited pct check passed)")
