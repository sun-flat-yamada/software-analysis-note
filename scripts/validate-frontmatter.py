#!/usr/bin/env python3
"""
scripts/validate-frontmatter.py
==============================================================================
Checks the YAML front matter of every Markdown file against
.agents/rules/doc-rules-general.md. Notes under notes/ must also carry the
fields that make them searchable. Requires PyYAML.
"""

from __future__ import annotations

import datetime
import re
import sys
from pathlib import Path, PurePosixPath
from typing import List

try:
    import yaml
except ImportError:
    print("Error: PyYAML is required (python -m pip install PyYAML).", file=sys.stderr)
    sys.exit(1)

# GitHub or an AI tool shows or loads these verbatim, so front matter is
# optional. It is still validated when present.
FRONTMATTER_OPTIONAL = frozenset({
    ".github/PULL_REQUEST_TEMPLATE.md",
    "AGENTS.md",
    "CLAUDE.md",
    "README.md",
})
IGNORED_DIRS = frozenset({".git", ".venv", "venv", "node_modules", "__pycache__"})

NOTE_CATEGORIES = frozenset({"design", "investigation", "common"})
NOTE_TYPES = frozenset({"concept", "technique", "procedure", "checklist", "case"})
NOTE_STATUSES = frozenset({"draft", "active", "deprecated"})

FRONTMATTER_PATTERN = re.compile(r"\A---\n(.*?)\n---(?:\n|\Z)", re.DOTALL)


def is_note(rel_path: PurePosixPath) -> bool:
    return len(rel_path.parts) >= 3 and rel_path.parts[0] == "notes" and rel_path.name != "README.md"


def is_filled(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate_note_fields(data: dict, rel_path: PurePosixPath) -> List[str]:
    errors: List[str] = []
    directory = rel_path.parts[1]
    if directory not in NOTE_CATEGORIES:
        errors.append(f"Unknown note directory '{directory}' (expected one of {sorted(NOTE_CATEGORIES)})")
    if data.get("category") != directory:
        errors.append(f"Field 'category' must match the directory '{directory}'")
    if data.get("type") not in NOTE_TYPES:
        errors.append(f"Field 'type' must be one of {sorted(NOTE_TYPES)}")
    if data.get("status") not in NOTE_STATUSES:
        errors.append(f"Field 'status' must be one of {sorted(NOTE_STATUSES)}")
    for field in ("date", "updated"):
        if not isinstance(data.get(field), datetime.date):
            errors.append(f"Field '{field}' must be an unquoted YYYY-MM-DD date")
    if not data.get("tags"):
        errors.append("Field 'tags' must have at least one tag")
    return errors


def validate_content(content: str, rel_path: PurePosixPath) -> List[str]:
    if not content.startswith("---\n"):
        if rel_path.as_posix() in FRONTMATTER_OPTIONAL:
            return []
        return ["Missing front matter"]
    match = FRONTMATTER_PATTERN.match(content)
    if not match:
        return ["Front matter has no closing '---'"]
    try:
        data = yaml.safe_load(match.group(1))
    except (yaml.YAMLError, ValueError) as error:
        return [f"YAML parse error: {error}"]
    if not isinstance(data, dict):
        return ["Front matter is not a YAML mapping"]

    title_field = "name" if rel_path.name == "SKILL.md" else "title"
    errors = [
        f"Missing or empty field '{field}'"
        for field in (title_field, "description")
        if not is_filled(data.get(field))
    ]
    if "tags" in data and not isinstance(data["tags"], list):
        errors.append("Field 'tags' must be a list")
    if is_note(rel_path):
        errors.extend(validate_note_fields(data, rel_path))
    return errors


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    checked = 0
    failed = 0
    for file_path in sorted(root.rglob("*.md")):
        relative = file_path.relative_to(root)
        if IGNORED_DIRS.intersection(relative.parts):
            continue
        checked += 1
        errors = validate_content(file_path.read_text(encoding="utf-8"), PurePosixPath(relative.as_posix()))
        if errors:
            failed += 1
            print(f"- {relative.as_posix()}", file=sys.stderr)
            for error in errors:
                print(f"    * {error}", file=sys.stderr)
    if failed:
        print(f"[FAIL] {failed} of {checked} Markdown file(s) have front matter errors.", file=sys.stderr)
        return 1
    print(f"[PASS] {checked} Markdown file(s) have valid front matter.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
