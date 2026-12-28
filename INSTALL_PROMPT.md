# Automatic Installation Prompt — Research, Analysis & Fact-Checking v1.0

Copy the following block 1:1 into **Claude Code** or **Codex** after you have cloned or unpacked this repository (in the folder that contains `install.py`).

---

```text
Install the concept "Research, Analysis & Fact-Checking v1.0" (06_research_factcheck_v1) provided here cleanly and completely on this system.

Procedure:
1. First check the current directory and confirm that `install.py`, `claude/`, and `codex/` are present.
2. Detect the operating system (Windows vs. macOS/Linux) and the working Python 3 command (`py -3` on Windows or `python3` on macOS/Linux).
3. First run the self-check without installing anything:
   - `<python> -B install.py --verify-only`
   If a check fails, stop and report the exact error.
4. Then run a dry-run:
   - `<python> -B install.py --target all`
   (If only Claude or only Codex is used, set `--target claude` or `--target codex`.)
5. Before overwriting, briefly ask me for confirmation if existing files were marked with `OVERWRITE`.
   Note: `install.py --confirm` automatically creates a backup of all overwritten files in the home folder under `.ai_concept_backup_06_research_factcheck_v1_<timestamp>/`.
6. Install the files to exactly the right target paths:
   - `claude/` -> `~/.claude/` (Windows: `%USERPROFILE%\.claude\`)
   - `codex/` -> `~/.codex/` (Windows: `%USERPROFILE%\.codex\`)
   - `codex/skills/*` -> `~/.agents/skills/` (Windows: `%USERPROFILE%\.agents\skills\`)
   To do this, run `<python> -B install.py --target <claude|codex|all> --confirm`.
7. After copying, verify:
   - All files have arrived (without `__pycache__` / `*.pyc`)
   - Health check (`research_health_check.py`) and `canary_test.py` are green
   - No unrelated project or Git files were changed.
8. At the end, give me a short overview of: target paths, number of copied files, backup path if applicable, and a pointer to `prompting/RESEARCH_FACTCHECK_PLAYBOOK.md`.
```

---

> **Security note:** The `install.py` script has **no external dependencies**, downloads nothing from the internet, and automatically creates backups before an existing file is overwritten.
>
> **Author:** [AirMamba23](https://github.com/AirMamba23)
