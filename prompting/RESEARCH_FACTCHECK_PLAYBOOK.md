# Research, Analysis & Fact-Checking — Playbook & Scientific Basis

**Do not load into `CLAUDE.md`/`AGENTS.md`.**

## Research Basis (2025–2026)
- *HALLMARK* (`arXiv:2607.18360`): 2,526 BibTeX entries, 14 hallucination types → a **two-stage cascade** (rule-based parser + LLM judge) outperforms purely end-to-end checking.
- *CiteAudit* (`arXiv:2602.23452`): Multi-stage verification pipeline (metadata → retrieval → judgment) against ghost citations.
- *Why Your Deep Research Agent Fails?* (`arXiv:2601.22984`): Check intermediate steps (**full research trajectory**) before hallucinations compound.
- *HalluLens* (`arXiv:2504.17550`, ACL): Clear separation between **intrinsic** and **extrinsic** hallucinations.
- *Citation Bias Audits* (arXiv 2025–2026): Hallucinated citations systematically favor famous authors → active counter-evidence & source audit.

## Starter Prompts (Copy-Paste)
- **Study research:** `Research [TOPIC] from [YEAR] onward. Retrieved primary sources only (never from memory). Tag FACT/INFERENCE/UNVERIFIED and actively search for counter-evidence.`
- **Fact check:** `Check [REPORT.md] in two stages with citation_audit_guard.py + citation-verifier for broken/fabricated IDs, unsupported percentages, and missing opposing studies.`
