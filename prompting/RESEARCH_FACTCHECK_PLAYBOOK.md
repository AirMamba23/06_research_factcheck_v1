# Research, Analyse & Faktencheck — Playbook & Wissenschaftliche Basis

**Nicht in `CLAUDE.md`/`AGENTS.md` laden.**

## Studien-Grundlage (2025–2026)
- *HALLMARK* (`arXiv:2607.18360`): 2.526 BibTeX-Einträge, 14 Halluzinationstypen → **zweistufige Kaskade** (regelbasierter Parser + LLM-Judge) schlägt reine End-to-End-Prüfung.
- *CiteAudit* (`arXiv:2602.23452`): Mehrstufige Verifikations-Pipeline (Metadaten → Retrieval → Urteil) gegen Ghost-Zitate.
- *Why Your Deep Research Agent Fails?* (`arXiv:2601.22984`): Zwischenschritte (**Full Research Trajectory**) prüfen, bevor sich Halluzinationen aufsummieren.
- *HalluLens* (`arXiv:2504.17550`, ACL): Klare Trennung zwischen **intrinsischen** und **extrinsischen** Halluzinationen.
- *Citation-Bias-Audits* (arXiv 2025–2026): Halluzinierte Zitate bevorzugen systematisch berühmte Autoren → aktives Gegenbeweis- & Quellen-Audit.

## Startprompts (Copy-Paste)
- **Studien-Recherche:** `Recherchiere [THEMA] ab [JAHR]. Nur abgerufene Primärquellen (nie aus dem Gedächtnis). Tagge FACT/INFERENCE/UNVERIFIED und suche aktiv Gegenbeweise.`
- **Faktencheck:** `Prüfe [BERICHT.md] zweistufig mit citation_audit_guard.py + citation-verifier auf kaputte/erfundene IDs, nicht belegte Prozentangaben und fehlende Gegenstudien.`
