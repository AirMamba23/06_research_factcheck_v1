# Research, Analysis & Fact-Checking v1.0 (`06_research_factcheck_v1`)

Standalone `L1 -> L2 -> L3 -> L4` concept for low-hallucination research, study analyses, and robust fact-checking.

- **Claude:** `claude/` → `~/.claude/` (Windows: `%USERPROFILE%\.claude\`)
- **Codex:** `codex/` → `~/.codex/` & `codex/skills/*` → `~/.agents/skills/` (Windows: `%USERPROFILE%\.codex\` & `%USERPROFILE%\.agents\skills\`)
- **Installer (dry-run):** `python3 -B install.py` (Windows: `py -3 -B install.py`)
- **Check:** `python3 -B claude/hooks/research_health_check.py .` (Windows: `py -3 -B claude\hooks\research_health_check.py .`)
