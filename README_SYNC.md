# Research, Analyse & Faktencheck v1.0 (`06_research_factcheck_v1`)

Eigenständiges `L1 -> L2 -> L3 -> L4` Konzept für halluzinationsarme Recherchen, Studienanalysen und belastbare Faktenchecks.

- **Claude:** `claude/` → `~/.claude/` (Windows: `%USERPROFILE%\.claude\`)
- **Codex:** `codex/` → `~/.codex/` & `codex/skills/*` → `~/.agents/skills/` (Windows: `%USERPROFILE%\.codex\` & `%USERPROFILE%\.agents\skills\`)
- **Installer (Dry-Run):** `python3 -B install.py` (Windows: `py -3 -B install.py`)
- **Check:** `python3 -B claude/hooks/research_health_check.py .` (Windows: `py -3 -B claude\hooks\research_health_check.py .`)
