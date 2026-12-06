---
name: approval-pr
description: コンビニ先生の Threads・Pinterest 投稿を承認にかけるPRを作る。火曜の承認会用の週次分、または個別の投稿のとき必ず使う。
---

# 承認PRの作り方（コンビニ先生）

承認＝吉田さんがこのPRを main にマージすること。

## Threads（Metricool ブランド 8610963）

1. 画像を `media/<題材>/NN.jpg` に置く（公開リポジトリ。投稿で公開されるものだけ）
2. `social/threads-approved/<YYYYMMDD-題材>.json` を作る：`id`、`text`（本文そのもの）、`textSha256`、`publishAt`（JST）、`brandId: 8610963`、`media`（`file`・`sha256`・`alt` の配列。順番が投稿の順番）、`costJPY: 0`
3. 本文のSHA-256と画像のSHA-256をコマンドで再計算して、ファイルの値と一致することを確かめる
4. 事実と表現は別のClaude（サブエージェント `claim-judge`）に審査させ、結果をPR説明に書く
5. PR説明の先頭に「マージ＝この投稿の承認です」、投稿日時、本文の全文を引用で書く
6. マージを確認したら（`gh api repos/{owner}/{repo}/pulls/<n>` の `merged` と `merged_by.login == ryoyoshida3939-cyber`）、画像の公開URL（`https://raw.githubusercontent.com/ryoyoshida3939-cyber/konbini-sensei-media/main/media/...`）が開けることを確かめ、Metricool の `createScheduledPost` で予約する。予約前に `getScheduledPosts` で同じ日時・同じ本文がないことを確かめる
7. 予約結果（Metricoolの投稿ID・日時）を `social/threads-results/<id>.json` に保存し、公開時刻の後に公開を確認して報告する

## Pinterest

Pinterestのアカウント接続が済んでから、Threadsと同じ形で `social/pinterest-approved/` に出す。

## やらないこと

- 承認PRを自分でマージする（チャットでの明示指示がある場合を除く）
- 承認ファイルを main に直接 push する（フックで止まる）
- 既存のMetricool予約を承認なしに変更・削除する
