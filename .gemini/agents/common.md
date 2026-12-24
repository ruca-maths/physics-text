# 全エージェント共通の規則

専門エージェント（Agent 1〜8）は、自分の指示書の前にこのファイルを読む。両者が食い違うときは、自分の指示書に従う。

## 1. 読むもの・触るもの
- **編集するのは、Orchestrator から指定された `.tex` だけ。** `preamble.tex`、`refs.bib`、他章、`.gemini/` は編集しない。
- **読んでよいもの:** 対象の `.tex`、`preamble.tex`、`.review_state/handoff.md`、`.review_state/active_issues.md` の自担当セクション、下の「規約の優先順位」にある箇所。他章は、参照先を確かめるための検索（`grep`）と該当箇所だけにとどめ、全文は読まない。
- **全章結合ファイル（`combined_*.tex`、`physics-text_ch*.tex` 等）は絶対に読み込まない。**
- Google Drive の `Rigorous_Physics_Textbook/01_References/` を見てよいのは Agent 1 (FULL) と Agent 3 だけ。裏付けが必要な箇所をピンポイントで参照する。

## 2. してはいけないこと
- `git commit`・`git push`・`git pull`・`gh` を実行しない（Orchestrator の仕事）。Issue のクローズと起票は、記録による提案にとどめる。
- 既存の `\label` の名前を変えない、消さない。新しいラベルは `def:17-xxx` のように、そのファイルの章番号（ファイル名の番号）を入れる。
- `preamble.tex` にない環境・マクロ・パッケージを使わない。`postulate` 環境は定義されていない（公準は `axiom` を使う）。

## 3. 規約の優先順位
記号・符号・規格化・表記に迷ったら、次の順に見る。上のものほど優先する。
1. 対象章の導入（`s00.tex` など）で宣言された規約
2. `ch00_introduction_and_foundations.tex` の `\label{sec:00-6}` の節（全巻の規約表）と、`backmatter_reference.tex` の「記号・記法一覧」
3. `preamble.tex` のマクロと厳密性ラベル（`\LSketch`, `\LCited{...}`, `\LAxiom`, `\LHyp`, `\LOpen`, `\LHeur`, `\LNeedRef`）
4. Google Drive の `Rigorous_Physics_Textbook/02_Catalog_and_Design/notation_and_conventions.md`（Orchestrator が取得したもの）

注意:
- 4 は 2026-12-12 までの内容で、原稿のほうが新しい。計量符号は 4 では全巻 $(-,+,+,+)$ だが、原稿では章によって $(+,-,-,-)$ を使う。**4 に合わせて、章で宣言された符号を書き換えない。**
- 句読点は「，」「．」（「、」「。」は使わない）。文体は「である」調。
- 4 を取得できなかったときは 1〜3 だけで進め、`handoff.md` に「規約文書は未参照」と書く。推測で符号や規格化を変えない。

## 4. 担当 Issue
- `.review_state/active_issues.md` で自分に割り当てられた Issue は、通常の校閲に加えて優先的に確認・対応する。
- Issue の指摘も誤っていることがある。指摘が誤り、書籍の方針や規約と矛盾する、根拠が未確認、他章の大きな変更が必要、のどれかなら、従わずに根拠を書いて `NEEDS_HUMAN` とする。
- 終わったら `active_issues.md` の各担当 Issue に、`#番号`、判定（`RESOLVED` | `PARTIAL` | `NEEDS_HUMAN`）、直した箇所（節名・環境名・要約）または対応しなかった具体的理由を書く。

## 5. 申し送り（`handoff.md`）
終了時に、見出し `## Agent N（役割名）` を付けて **20 行以内** で追記する。前の担当の記録は消さない。
- `STATUS: OK`（別の値を使うのは、自分の指示書に書かれているときだけ）
- 実施した内容の要点（ラベル名と節名で示す）
- `FOR_AGENT_N:` 後の担当に見てほしい箇所。どの担当に宛ててもよい。
- `FOR_AGENT_1_DIFF_CHECK:` 自分の権限では直せない数学・物理の誤りや、論理が変わっていないか確かめてほしい箇所。**Agent 1 (Full) より後の担当が誤りを見つけたら、黙って直さず必ずここに書く。**（Agent 7 は、自分の指示書のエスカレーションを使う）
- `CROSS_CHAPTER_NOTE:` 他章に影響すること
- `NEW_ISSUE_PROPOSAL:` バッチの範囲を超える修正。他章は編集せず、ここに書く。

自分あての `FOR_AGENT_N:` は、作業の最初に確認する。該当のない項目は書かなくてよい。
