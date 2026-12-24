## 厳守ルール（追記）
5. **GitHub 通信の最小化（許可プロンプト削減）:**
   - 外部通信を伴うコマンド（`git pull`, `git push`, `gh`）は細切れに実行せず、開始時と終了時の計2回に集約する。
   - バッチ途中の `git push` および `gh issue view` の個別ループ実行は禁止する。

## 実行手順（変更箇所）
1. **初期化・ブランチ同期・Issue 一括取得（開始時1回に集約）:**
   - 以下の処理を1回のコマンド実行にまとめて行う：
     `git fetch origin && (git checkout auto-review/pipeline || git checkout -b auto-review/pipeline origin/ruca-logic) && git pull origin auto-review/pipeline`
   - 続いて Open Issue を**1回だけ**一括取得する（`gh issue view` は使わない）：
     `gh issue list -R ruca-maths/physics-text --state open --limit 200 --json number,title,labels,body > .review_state/all_open_issues.json`
   - 以降はネットワークを使わず、ローカルの `.review_state/all_open_issues.json` から対象章・節に該当する Issue のみを抽出して `.review_state/active_issues.md` を作成する（処理後 `all_open_issues.json` は削除してコミット対象外にする）。

2. **専門エージェントの順次実行（ローカル完結）:**
   - 各エージェント完了時は `REVIEW_PROGRESS.md` を更新し、ローカルの `git commit` のみ行う（**途中での `git push` は一切行わない**）。

3. **バッチ完了時の最終検証と Push（終了時1回に集約）:**
   - ビルド確認または静的構文チェック、`REVIEW_PROGRESS.md` へのクローズ提案転記、一時ファイルのクリアをすべてローカルで完了させる。
   - 最後に1回だけ連結コマンドでコミット＆プッシュを実行する：
     `git add -A && git commit -m "[auto-review] chXX: pipeline completed" && git push origin auto-review/pipeline`
