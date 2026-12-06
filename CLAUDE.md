# このリポジトリで作業するClaudeへ（コンビニ先生 / Konbini Sensei）

## 運営の原則（2026-12-06 吉田さん：ChatGPTからClaudeへ移管）

吉田さんへの報告は日本語で、短く、確認してほしい点を先に書く。

1. **承認＝火曜の承認会で、吉田さんがClaudeのチャットでOKを出すこと**（2026-12-06 吉田さん）。もしも日本・BRAND RIOTのあとに、その週の全投稿の本文と画像をチャットに貼って見せる（リンクだけにしない）。修正する投稿は吉田さんが名前を挙げ、挙がらなかった投稿は承認。承認ファイル `social/threads-approved/<id>.json`・`social/pinterest-approved/<id>.json` は承認PRで前日（月曜21時）までに用意し、チャットの承認を受けたらClaudeが返信の全文と日時をPRにコメントし、承認された投稿だけを残してマージする。チャットで承認されていない投稿はマージ・予約しない。手順はスキル `approval-pr`
2. **投稿経路は1つずつ。** Threads・Pinterest＝Metricool（ブランド Konbinisensei、ID 8610963）。旧LifeOSの配信アダプター・本人実行許可・署名は使わない
3. **実行担当はこの事業のClaude 1つ。** COO・Work A〜D・Muse経由の中継はしない
4. **鍵（Secrets）の値はAIが作らない。** 必要なときは吉田さんに画面と1操作だけを示す
5. **報告は結果と失敗だけ。** 投稿できたらURLと時刻、止まったら原因と吉田さんの次の1操作
6. **残す安全装置。** 本文SHA固定、画像SHA固定、alt（代替テキスト）必須、予約前の二重予約チェック、投稿後の読戻し。費用0円（追加購入なし）
7. **審査は制作と別のClaudeで。** 主張と出典の照合はサブエージェント `claim-judge`。食品表示・アレルギー・宗教上の食事制限は、安全を保証する書き方をしない
8. 画像は投稿で公開されるものだけをこのリポジトリ（公開）に置く。鍵・個人情報・未公開の素材は置かない

## 運営の決定（2026-12-06 吉田さん）

- 作業の置き場はこのリポジトリ。本部（business-hq）から、公開してよい物（投稿画像・本文・週の計画・審査結果）だけを移した。内部の記録は本部に残す
- 媒体：Threads（@konbinisensei）と Pinterest。Pinterestはアカウントを作ってMetricoolにつないでから出す。間に合わない週はThreadsだけで出す
- 教材の販売（Gumroad・Payhip）は保留。毎週の投稿が安定するまで触らない
- 投稿は各日20:30。公開の15分後にMetricoolで読み戻し、失敗したときだけ報告する

## ファイルの置き場

- `social/threads-approved/` 承認ファイル（Threads）。1件1ファイル
- `social/pinterest-approved/` 承認ファイル（Pinterest）
- `social/threads-results/` 予約・公開の結果
- `media/<題材>/` 投稿に使う画像（公開）。12/8号は `media/w50/`（Threads）と `media/w50-pinterest/`
- `docs/` 週の計画（`week-w50-plan.json`）と食品情報の審査結果
- `tools/check_approval.py` 承認ファイルの検査（PRのたびに自動で動く）
