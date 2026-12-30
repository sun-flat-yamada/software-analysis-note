---
title: "命名の規約"
description: "ファイルとディレクトリの命名規則と、大文字を使える例外を定める規約。"
---

# 命名の規約

- ファイルとディレクトリは、英小文字、数字、ハイフンのケバブケースにする。空白、アンダースコア、日本語は使わない。
- ノートの名前は主題を表す語にする(例: `trace-data-flow.md`)。日付や連番は付けない。
- 規約は `<category>-rules-<scope>.md`、ADR は `NNNN-<slug>.md` とする。
- 大文字を使えるのは `README.md`、`AGENTS.md`、`CLAUDE.md`、`SKILL.md`、`LICENSE`、`.github/PULL_REQUEST_TEMPLATE.md` だけである。

`scripts/validate-filenames.py` がコミット時と CI で検査する。
