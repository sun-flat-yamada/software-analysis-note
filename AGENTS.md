# AGENTS.md

AI エージェント共通の指示です。Claude Code は `CLAUDE.md` からこのファイルを読み込みます。

## 目的

ソフトウェアの分析設計ナレッジを集積する。新規設計の観点と、既存のコードベースやドキュメントからの調査、特定の両方を対象とする。

## 言語

- ユーザーへの返答、ノート、Issue、PR のタイトルと本文は日本語で書く。
- コミットメッセージは英語の Conventional Commits にする。
- コード、識別子、コードのコメントは英語にする。技術用語とエラーメッセージは原文のまま残す。

## 規約

作業の前に、該当する規約を読む。

- ノートや文書を書く: `.agents/rules/doc-rules-general.md`
- ファイルを作る、名前を変える: `.agents/rules/naming-rules-general.md`
- コミット、ブランチ、PR: `.agents/rules/git-rules-commit.md`
- すべての作業: `.agents/rules/security-rules-general.md`

## 進め方

- ノートを追加する前に `notes/` を検索し、同じ主題のノートがあれば更新する。
- 確認した事実と推測を書き分ける。確認していないことを事実として書かない。
- 構成や規約を変えるときは `docs/adr/` に理由を残す。
- 変更後に次を実行し、すべて通ることを確かめる。

```bash
python scripts/validate-filenames.py
python scripts/validate-frontmatter.py
python tests/test-validators.py
```
