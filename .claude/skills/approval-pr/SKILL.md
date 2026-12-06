---
name: approval-pr
description: コンビニ先生の Threads・Pinterest 投稿を承認にかけるPRを作る。火曜の承認会用の週次分、または個別の投稿のとき必ず使う。
---

# 承認PRの作り方（コンビニ先生）

承認＝火曜の承認会で、吉田さんがClaudeのチャットでOKを出すこと（2026-12-06）。このPRは月曜21時までに用意する入れ物で、チャットの承認を受けてClaudeがマージする。

## Threads（Metricool ブランド 8610963）

1. 画像を `media/<題材>/NN.jpg` に置く（公開リポジトリ。投稿で公開されるものだけ）
2. `social/threads-approved/<YYYYMMDD-題材>.json` を作る：`id`、`text`（本文そのもの）、`textSha256`、`publishAt`（JST）、`brandId: 8610963`、`media`（`file`・`sha256`・`alt` の配列。順番が投稿の順番）、`costJPY: 0`
3. `python3 tools/check_approval.py` を通す（本文SHA・画像SHA・alt・枚数・費用0円）
4. 事実と表現は別のClaude（サブエージェント `claim-judge`）に審査させ、結果をPR説明に書く
5. PR説明の先頭に「承認は火曜の承認会（Claudeチャット）で取る。マージ＝承認された投稿の予約」、投稿日時、本文の全文を引用で書く
6. 承認会では、本文と画像を吉田さんのチャットに貼る（リンクだけにしない）。OKの返信の全文・日時をPRにコメントし、修正・没の投稿の承認ファイルを外すコミットを足してから、Claudeがマージする
7. マージを確認したら、画像の公開URL（`https://raw.githubusercontent.com/ryoyoshida3939-cyber/konbini-sensei-media/main/media/...`）が開けることを確かめ、Metricool の `createScheduledPost` で予約する。予約前に `getScheduledPosts` で同じ日時・同じ本文がないことを確かめる
8. 予約結果（Metricoolの投稿ID・日時）を `social/threads-results/<id>.json` に保存し、公開時刻の後に公開を確認して報告する

## Pinterest

Pinterestのアカウント接続が済んでから、Threadsと同じ形で `social/pinterest-approved/` に出す。

## やらないこと

- チャットで承認されていない投稿を含んだまま承認PRをマージする
- 承認ファイルを main に直接 push する（フックで止まる）
- 既存のMetricool予約を承認なしに変更・削除する
