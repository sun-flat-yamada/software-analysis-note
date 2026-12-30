# software-analysis-note

ソフトウェアの分析と設計のナレッジを集めるリポジトリです。
新しく設計するときの観点だけでなく、既存のコードベースやドキュメントを調べて、構造や仕様、原因を特定するときの進め方も対象にします。

## 構成

| 場所 | 内容 |
| :--- | :--- |
| [`notes/design/`](notes/design/README.md) | 新規設計の観点、手法、判断基準 |
| [`notes/investigation/`](notes/investigation/README.md) | 既存のコードベースやドキュメントからの調査、特定の進め方 |
| [`notes/common/`](notes/common/README.md) | 両方で使う概念、図法、用語 |
| [`notes/template.md`](notes/template.md) | ノートのひな形 |
| [`docs/adr/`](docs/adr/) | このリポジトリの構成や規約を決めた理由 |
| [`.agents/rules/`](.agents/rules/) | 文書、命名、Git、セキュリティの規約 |

## ノートの追加

1. `notes/template.md` を `design`、`investigation`、`common` のいずれかにコピーし、英小文字のケバブケースで名前を付けます(例: `notes/investigation/trace-data-flow.md`)。
2. フロントマターと本文を書きます。項目の意味は [文書の規約](.agents/rules/doc-rules-general.md) にあります。
3. 同じディレクトリの `README.md` の一覧に 1 行追加します。
4. 検証してからコミットします。

このリポジトリは公開されています。調査対象の非公開情報は書かないでください([セキュリティの規約](.agents/rules/security-rules-general.md))。

## 準備と検証

Python 3.8 以上と PyYAML を使います。

```bash
python -m pip install PyYAML
python scripts/install-hooks.py        # コミット時の検査を有効にする
python scripts/validate-filenames.py
python scripts/validate-frontmatter.py
python tests/test-validators.py
```

## ライセンス

[MIT License](LICENSE)
