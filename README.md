# Research, Analysis & Fact-Checking v1.0

Concept for low-hallucination research, study analyses, and robust fact-checking.

Standalone, zero-dependency `L1 -> L2 -> L3 -> L4` concept for **Claude Code** and **OpenAI Codex** (1:1 parity).

## Contents
- `claude/` → `~/.claude/` (Rules, Hooks, Skills, Agents)
- `codex/` → `~/.codex/` (`AGENTS.md`, Hooks, Skills, Agents) and `codex/skills/*` → `~/.agents/skills/`
- `prompting/` → Playbook & deliverable template (`prompting/CITATION_CHECKLIST.template.md`)
- `install.py` → Cross-platform installer (dry-run by default, backup before overwriting)
- `INSTALL_PROMPT.md` → Ready-made copy-paste prompt for automatic installation by an AI assistant

## Quick Start (Windows / macOS / Linux)

**macOS / Linux:**
```bash
python3 -B install.py --verify-only      # Checks the repo (health + canary)
python3 -B install.py                    # Dry-run preview (changes nothing)
python3 -B install.py --confirm          # Installs Claude + Codex (with backup)
```

**Windows (PowerShell):**
```powershell
py -3 -B install.py --verify-only
py -3 -B install.py
py -3 -B install.py --confirm
```

To install only one of the two tools: `--target claude` or `--target codex`.

## Install Automatically via AI
Open [INSTALL_PROMPT.md](INSTALL_PROMPT.md), copy the prompt into your AI assistant (Claude Code / Codex), and run it in the cloned repo folder.

## Core Hooks & Tools
- **Guard:** `citation_audit_guard.py`
- **Functional tool:** `claim_consistency_check.py`
- **Health check:** `research_health_check.py`
- **Self-test:** `canary_test.py`

## License
[MIT](LICENSE)

## Author
Created by [AirMamba23](https://github.com/AirMamba23)
