---
title: "Git の規約"
description: "コミットメッセージ、ブランチ名、PR の書き方を定める規約。"
---

# Git の規約

## 1. コミット

英語の Conventional Commits にし、1 つのコミットに 1 つの変更をまとめる。

```text
<type>(<optional-scope>): <short imperative description>
```

| type | 使う場面 |
| :--- | :--- |
| `docs` | ノート、規約、ADR の追加と変更 |
| `feat` / `fix` | 検証スクリプトやフックの機能追加と不具合修正 |
| `test` / `ci` / `chore` | テスト、CI、その他の保守 |

`style`、`refactor`、`perf`、`build`、`revert` も使える。ノートのコミットでは scope にディレクトリ名を使う(例: `docs(investigation): add data flow tracing note`)。

`--no-verify` でフックを飛ばさない。

## 2. ブランチ

`main` から `<type>/<short-description>` を作る(例: `docs/trace-data-flow`)。

## 3. PR

- タイトルは type を英語、コロンの後を日本語にする(例: `docs(design): 境界の決め方を追加`)。
- 本文は日本語で書き、`.github/PULL_REQUEST_TEMPLATE.md` に沿う。
