#!/usr/bin/env python3
"""
tests/test-validators.py
==============================================================================
Unit tests for scripts/validate-frontmatter.py and scripts/validate-filenames.py.

Run directly (the hyphenated file name is not importable by unittest discovery):

    python tests/test-validators.py -v
"""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path, PurePosixPath

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"

NOTE = """---
title: "Title"
description: "Summary."
category: "design"
type: "technique"
status: "draft"
date: 2026-12-30
updated: 2026-12-30
tags: ["example"]
---

# Title
"""


def load(name: str):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


frontmatter = load("validate-frontmatter")
filenames = load("validate-filenames")


class FrontMatterTests(unittest.TestCase):
    def check(self, content: str, rel_path: str = "notes/design/example.md"):
        return frontmatter.validate_content(content, PurePosixPath(rel_path))

    def test_valid_note_passes(self):
        self.assertEqual(self.check(NOTE), [])

    def test_front_matter_is_required_except_for_tool_owned_files(self):
        self.assertTrue(self.check("# Title\n"))
        self.assertEqual(self.check("# Title\n", "README.md"), [])

    def test_optional_files_are_validated_when_front_matter_is_present(self):
        self.assertTrue(self.check('---\ntitle: "T"\n---\n', "README.md"))

    def test_broken_front_matter_is_reported(self):
        self.assertTrue(self.check('---\ntitle: "T"\n'))
        self.assertTrue(self.check("---\ntitle: a: b\n---\n"))
        self.assertTrue(self.check("---\n- item\n---\n"))

    def test_note_field_errors(self):
        cases = {
            "category differs from directory": ('category: "design"', 'category: "common"'),
            "unknown type": ('type: "technique"', 'type: "memo"'),
            "unknown status": ('status: "draft"', 'status: "done"'),
            "date is not ISO 8601": ("\ndate: 2026-12-30", "\ndate: 12/30/2026"),
            "no tags": ('tags: ["example"]', "tags: []"),
            "empty description": ('"Summary."', '""'),
        }
        for label, (old, new) in cases.items():
            with self.subTest(label):
                self.assertIn(old, NOTE)
                self.assertEqual(len(self.check(NOTE.replace(old, new))), 1)

    def test_unknown_note_directory_is_reported(self):
        self.assertTrue(self.check(NOTE, "notes/misc/example.md"))

    def test_note_fields_do_not_apply_to_other_documents(self):
        minimal = '---\ntitle: "T"\ndescription: "D."\n---\n'
        for path in ("notes/README.md", "notes/design/README.md", "docs/adr/0001-x.md"):
            with self.subTest(path):
                self.assertEqual(self.check(minimal, path), [])


class FileNameTests(unittest.TestCase):
    def test_valid_paths(self):
        for path in (
            "README.md",
            "notes/design/README.md",
            "notes/investigation/trace-call-graph.md",
            ".github/workflows/ci.yml",
            ".agents/rules/doc-rules-general.md",
            "docs/adr/0001-organize-notes.md",
            "docs/adr/template.md",
        ):
            with self.subTest(path):
                self.assertEqual(filenames.validate_path(path), [])

    def test_invalid_paths(self):
        for path in (
            "notes/design/Call Graph.md",
            "notes/design/call_graph.md",
            "notes/design/CallGraph.md",
            "notes/design/設計.md",
            "notes/Design/README.md",
            ".agents/rules/naming.md",
            "docs/adr/1-short.md",
        ):
            with self.subTest(path):
                self.assertTrue(filenames.validate_path(path))


if __name__ == "__main__":
    unittest.main(argv=sys.argv)
