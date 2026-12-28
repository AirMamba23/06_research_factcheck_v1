# Automatischer Installations-Prompt — Research, Analyse & Faktencheck v1.0

Kopiere den folgenden Block 1:1 in **Claude Code** oder **Codex**, nachdem du dieses Repository geklont oder entpackt hast (im Ordner, in dem `install.py` liegt).

---

```text
Installiere das vorliegende Konzept "Research, Analyse & Faktencheck v1.0" (06_research_factcheck_v1) sauber und vollständig auf diesem System.

Vorgehen:
1. Prüfe zuerst das aktuelle Verzeichnis und bestätige, dass `install.py`, `claude/` und `codex/` vorhanden sind.
2. Erkenne das Betriebssystem (Windows vs. macOS/Linux) und den funktionierenden Python-3-Befehl (`py -3` auf Windows oder `python3` auf macOS/Linux).
3. Führe zuerst die Selbstprüfung ohne Installation aus:
   - `<python> -B install.py --verify-only`
   Wenn ein Check fehlschlägt, stoppe und melde den genauen Fehler.
4. Führe anschließend einen Dry-Run aus:
   - `<python> -B install.py --target all`
   (Falls nur Claude oder nur Codex genutzt wird, setze `--target claude` oder `--target codex`.)
5. Frage mich vor dem Überschreiben kurz nach Bestätigung, falls bestehende Dateien mit `OVERWRITE` markiert wurden.
   Hinweis: `install.py --confirm` legt automatisch ein Backup aller überschriebenen Dateien im Home-Ordner unter `.ai_concept_backup_06_research_factcheck_v1_<zeitstempel>/` an.
6. Installiere die Dateien an exakt die richtigen Zielpfade:
   - `claude/` -> `~/.claude/` (Windows: `%USERPROFILE%\.claude\`)
   - `codex/` -> `~/.codex/` (Windows: `%USERPROFILE%\.codex\`)
   - `codex/skills/*` -> `~/.agents/skills/` (Windows: `%USERPROFILE%\.agents\skills\`)
   Führe dazu `<python> -B install.py --target <claude|codex|all> --confirm` aus.
7. Verifiziere nach der Kopie:
   - Alle Dateien angekommen (ohne `__pycache__` / `*.pyc`)
   - Health-Check (`research_health_check.py`) und `canary_test.py` grün
   - Keine unbeteiligten Projekt- oder Git-Dateien verändert.
8. Gib mir am Ende eine kurze Übersicht über: Zielpfade, Anzahl kopierter Dateien, ggf. Backup-Pfad, und den Hinweis auf `prompting/RESEARCH_FACTCHECK_PLAYBOOK.md`.
```

---

> **Sicherheitshinweis:** Das Skript `install.py` hat **keine externen Abhängigkeiten**, lädt nichts aus dem Internet herunter und erstellt automatisch Backups, bevor eine bestehende Datei überschrieben wird.
>
> **Autor:** [AirMamba23](https://github.com/AirMamba23)
