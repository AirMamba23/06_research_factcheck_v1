#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Author: AirMamba23 (https://github.com/AirMamba23)
"""Standalone cross-platform installer for Research, Analysis & Fact-Checking v1.0.

Safe by default: runs in DRY-RUN mode unless --confirm is passed.
Backs up existing files before overwriting when --confirm is used.

Usage:
  python3 -B install.py                            # dry-run preview (claude + codex)
  python3 -B install.py --target claude --confirm  # install Claude Code files only
  python3 -B install.py --target codex --confirm   # install Codex files only
  python3 -B install.py --target all --confirm     # install both + verify
  python3 -B install.py --verify-only              # run health check + canary test

Windows users can replace `python3` with `py -3`.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

CONCEPT_NAME = "06_research_factcheck_v1"
HEALTH_SCRIPT = "research_health_check.py"
SKIP_PARTS = {"__pycache__", ".git"}


def should_skip(path: Path) -> bool:
    if any(part in SKIP_PARTS for part in path.parts):
        return True
    if path.suffix in {".pyc", ".pyo"}:
        return True
    return False


def collect_mappings(pkg: Path, home: Path, target: str) -> list[tuple[Path, Path]]:
    pairs: list[tuple[Path, Path]] = []
    if target in ("claude", "all"):
        pairs.append((pkg / "claude", home / ".claude"))
    if target in ("codex", "all"):
        pairs.append((pkg / "codex", home / ".codex"))
        pairs.append((pkg / "codex" / "skills", home / ".agents" / "skills"))
    return pairs


def copy_with_backup(
    src: Path,
    dst: Path,
    backup_root: Path | None,
    home: Path,
    confirm: bool,
) -> tuple[int, int]:
    copied = 0
    backed_up = 0
    if not src.is_dir():
        return 0, 0
    for f in sorted(src.rglob("*")):
        if not f.is_file() or should_skip(f.relative_to(src)):
            continue
        rel = f.relative_to(src)
        target_file = dst / rel
        if confirm:
            if target_file.exists() and backup_root is not None:
                try:
                    b_rel = target_file.relative_to(home)
                except ValueError:
                    b_rel = Path(target_file.name)
                b_dst = backup_root / b_rel
                b_dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(target_file, b_dst)
                backed_up += 1
            target_file.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, target_file)
        else:
            status = "OVERWRITE" if target_file.exists() else "NEW"
            print(f"  [DRY-RUN {status}] {f.relative_to(src.parent.parent)} -> {target_file}")
        copied += 1
    return copied, backed_up


def run_verify(pkg: Path) -> int:
    checks = [
        ("health_check", pkg / "claude" / "hooks" / HEALTH_SCRIPT, [str(pkg)]),
        ("canary_test", pkg / "claude" / "hooks" / "canary_test.py", []),
    ]
    failed = 0
    for label, script, extra in checks:
        if not script.is_file():
            print(f"[SKIP] {label}: missing {script}")
            continue
        cmd = [sys.executable, "-B", str(script), *extra]
        res = subprocess.run(cmd, cwd=str(pkg), capture_output=True, text=True)
        out = (res.stdout or "").strip()
        err = (res.stderr or "").strip()
        if res.returncode == 0:
            print(f"[PASS] {label}: {out}")
        else:
            print(f"[FAIL] {label} (exit {res.returncode}): {out} {err}")
            failed += 1
    return failed


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=f"Install {CONCEPT_NAME} safely.")
    parser.add_argument(
        "--target",
        choices=("claude", "codex", "all"),
        default="all",
        help="Which AI tool config to install (default: all).",
    )
    parser.add_argument(
        "--confirm",
        action="store_true",
        help="Actually copy files (default is dry-run preview).",
    )
    parser.add_argument(
        "--no-backup",
        action="store_true",
        help="Disable automatic backup of overwritten files.",
    )
    parser.add_argument(
        "--verify-only",
        action="store_true",
        help="Only run health check and canary self-test inside this repo.",
    )
    args = parser.parse_args(argv)

    pkg = Path(__file__).resolve().parent
    if args.verify_only:
        return 1 if run_verify(pkg) else 0

    home = Path.home()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_root = None if (args.no_backup or not args.confirm) else home / f".ai_concept_backup_{CONCEPT_NAME}_{timestamp}"

    total_copied = 0
    total_backed_up = 0
    for src, dst in collect_mappings(pkg, home, args.target):
        c_count, b_count = copy_with_backup(src, dst, backup_root, home, args.confirm)
        total_copied += c_count
        total_backed_up += b_count

    if not args.confirm:
        print(f"DRY-RUN COMPLETE: {CONCEPT_NAME} (target={args.target}, {total_copied} file(s))")
        print("Re-run with --confirm to install (automatic backup enabled).")
        return 0

    print(f"INSTALLED: {CONCEPT_NAME} (target={args.target}, {total_copied} file(s) copied, {total_backed_up} backed up)")
    if total_backed_up and backup_root is not None:
        print(f"BACKUP SAVED TO: {backup_root}")
    return 1 if run_verify(pkg) else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
