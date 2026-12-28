---
name: citation-gate
description: "Run two-stage citation verification (deterministic ID/URL parser + semantic claim-to-source check) and step-by-step trajectory audit. Do NOT use for casual brainstorming."
---
# Two-Stage Citation & Trajectory Gate

1. **Stage 1 (Deterministic):** Run `citation_audit_guard.py [--live-check] <report.md>` to check IDs, URLs, and `[UNVERIFIED]` tags.
2. **Stage 2 (Semantic):** Verify each cited number/claim actually appears in the referenced source (catch *intrinsic* & *extrinsic* hallucinations per *HalluLens*).
3. **Trajectory Check:** Audit intermediate notes before writing final synthesis so early errors never compound.
