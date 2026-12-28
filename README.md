# Research, Analyse & Faktencheck v1.0

Konzept für halluzinationsarme Recherchen, Studienanalysen und belastbare Faktenchecks.

Eigenständiges, zero-dependency `L1 -> L2 -> L3 -> L4` Konzept für **Claude Code** und **OpenAI Codex** (1:1 Parität).

## Inhalt
- `claude/` → `~/.claude/` (Rules, Hooks, Skills, Agents)
- `codex/` → `~/.codex/` (`AGENTS.md`, Hooks, Skills, Agents) und `codex/skills/*` → `~/.agents/skills/`
- `prompting/` → Playbook & Deliverable-Template (`prompting/CITATION_CHECKLIST.template.md`)
- `install.py` → Plattformübergreifender Installer (Dry-Run standardmäßig, Backup vor Überschreiben)
- `INSTALL_PROMPT.md` → Fertiger Copy-Paste-Prompt für die automatische Installation durch eine KI

## Schnellstart (Windows / macOS / Linux)

**macOS / Linux:**
```bash
python3 -B install.py --verify-only      # Prüft das Repo (Health + Canary)
python3 -B install.py                    # Dry-Run Vorschau (ändert nichts)
python3 -B install.py --confirm          # Installiert Claude + Codex (mit Backup)
```

**Windows (PowerShell):**
```powershell
py -3 -B install.py --verify-only
py -3 -B install.py
py -3 -B install.py --confirm
```

Nur eines der beiden Tools installieren: `--target claude` oder `--target codex`.

## Automatisch per KI installieren
Öffne [INSTALL_PROMPT.md](INSTALL_PROMPT.md), kopiere den Prompt in deine KI (Claude Code / Codex) und führe ihn im geklonten Repo-Ordner aus.

## Kern-Hooks & Werkzeuge
- **Guard:** `citation_audit_guard.py`
- **Funktions-Tool:** `claim_consistency_check.py`
- **Health-Check:** `research_health_check.py`
- **Self-Test:** `canary_test.py`

## Lizenz
[MIT](LICENSE)

## Autor
Erstellt von [AirMamba23](https://github.com/AirMamba23)
