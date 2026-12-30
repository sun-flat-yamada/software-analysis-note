#!/usr/bin/env python3
"""
scripts/validate-filenames.py
==============================================================================
Checks file and directory names against .agents/rules/naming-rules-general.md.

Scans every file git tracks or would track, or only staged files (--staged).
Zero external dependencies (Python 3.8+).
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath
from typing import List

ALLOWED_UPPERCASE = frozenset({
    ".github/PULL_REQUEST_TEMPLATE.md",
    "AGENTS.md",
    "CLAUDE.md",
    "LICENSE",
})
INDEX_NAME = "README.md"

NAME_PATTERN = re.compile(r"^\.?[a-z0-9]+(?:[.-][a-z0-9]+)*$")
RULE_PATTERN = re.compile(r"^[a-z0-9]+-rules-[a-z0-9-]+\.md$")
ADR_PATTERN = re.compile(r"^\d{4}-[a-z0-9-]+\.md$")


def list_files(repo_root: Path, staged: bool) -> List[str]:
    command = (
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z"]
        if staged
        else ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"]
    )
    output = subprocess.check_output(command, cwd=str(repo_root)).decode("utf-8")
    return sorted({path for path in output.split("\0") if path})


def validate_path(rel_path: str) -> List[str]:
    if rel_path in ALLOWED_UPPERCASE:
        return []
    parts = PurePosixPath(rel_path).parts
    name = parts[-1]
    checked = parts[:-1] if name in (INDEX_NAME, "SKILL.md") else parts
    errors = [
        f"{rel_path}: '{part}' must be lowercase ASCII kebab-case."
        for part in checked
        if not NAME_PATTERN.match(part)
    ]
    if parts[:2] == (".agents", "rules") and not RULE_PATTERN.match(name):
        errors.append(f"{rel_path}: rule files must be named '<category>-rules-<scope>.md'.")
    if parts[:2] == ("docs", "adr") and name != "template.md" and not ADR_PATTERN.match(name):
        errors.append(f"{rel_path}: ADR files must be named 'NNNN-<slug>.md'.")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate file naming conventions.")
    parser.add_argument("--staged", action="store_true", help="Check only staged files.")
    args = parser.parse_args()

    files = list_files(Path(__file__).resolve().parent.parent, args.staged)
    errors = [error for path in files for error in validate_path(path)]
    if errors:
        print(f"[FAIL] {len(errors)} naming error(s):", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print(f"[PASS] {len(files)} file name(s) follow the naming rules.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
