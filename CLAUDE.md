# このリポジトリで作業するClaudeへ（コンビニ先生 / Konbini Sensei）

## 運営の原則（2026-12-06 吉田さん：ChatGPTからClaudeへ移管）

吉田さんへの報告は日本語で、短く、確認してほしい点を先に書く。

1. **承認＝吉田さんがClaudeのチャットでOKを出すこと**（2026-12-06 吉田さん）。週の分は火曜の承認会で、もしも日本・BRAND RIOTのあとに、企画ごとに英文本文・日本語の要約・画像を見せる。修正する企画は吉田さんが名前を挙げ、挙がらなかった企画は承認。進め方は business-hq のスキル `approval-meeting`。Threads・Pinterestの投稿は `social/threads-approved/<id>.json`・`social/pinterest-approved/<id>.json` を承認PRで用意し、チャットの承認を受けたらClaudeが返信の全文と日時をPRにコメントし、承認した企画だけを残してマージする。チャットで承認されていない投稿はマージ・予約しない。LifeOSのサイトやPR画面では承認を取らない。手順はスキル `approval-pr`
2. **投稿経路は1つずつ。** Threads・Pinterest＝Metricool（ブランド Konbinisensei、ID 8610963）。旧LifeOSの配信アダプター・本人実行許可・署名は使わない
3. **実行担当はこの事業のClaude 1つ。** COO・Work A〜D・Muse経由の中継はしない
4. **鍵（Secrets）の値はAIが作らない。** 必要なときは吉田さんに画面と1操作だけを示す
5. **報告は結果と失敗だけ。** 投稿できたらURLと時刻、止まったら原因と吉田さんの次の1操作
6. **残す安全装置。** 本文SHA固定、画像SHA固定、alt（代替テキスト）必須、予約前の二重予約チェック、投稿後の読戻し。費用0円（追加購入なし）
7. **審査は制作と別のClaudeで。** 主張と出典の照合はサブエージェント `claim-judge`。食品表示・アレルギー・宗教上の食事制限は、安全を保証する書き方をしない
8. 画像は投稿で公開されるものだけをこのリポジトリ（公開）に置く。鍵・個人情報・未公開の素材は置かない

## ファイルの置き場

- `social/threads-approved/` 承認ファイル（Threads）。1件1ファイル
- `social/pinterest-approved/` 承認ファイル（Pinterest）
- `social/threads-results/` 予約・公開の結果
- `media/<題材>/` 投稿に使う画像（公開）
