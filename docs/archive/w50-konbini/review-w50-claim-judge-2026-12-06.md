# 12/8号 5企画 主張審査（claim-judge）

- 審査日：2026-12-06 JST（制作とは別の審査役）
- 対象：`media/w50/<企画>/caption.txt`・`alt.json`・画像17枚、`media/w50-pinterest/pins.json`・画像5枚（`media/w50-pinterest/<id>.png`。pins.json の `images/<id>.png` にはファイルがない）、`docs/week-w50-plan.json`
- 方法：12/4の審査結果は根拠に使わず、出典を開き直して主張を1つずつ照合。画像は全22枚を目で見て確認
- 未確認：画像・本文のSHA256（計算できる環境がなかった）、実機での表示

## 総合判定：要修正（不合格 0件／要修正 3件／合格 2件）

直す点は、gf-fryer の本文1文、ishiru のピン画像1語、per-pack の出典記録。どれも小さな修正で済む。halal の出典記録の書き換えは公開物には関係しないが、直しておくことを勧める。

| 企画 | 判定 | 必ず直す点 |
|---|---|---|
| 脱脂粉乳（milk-powder） | 合格 | なし（推奨のみ） |
| ハラール認証の範囲（halal-sauce） | 合格 | なし（pins.json の出典要約を直すことを推奨） |
| 100gと1包装（per-pack） | 要修正 | 出典URLが開けず、ページ番号も違う。本文・画像はそのままでよい |
| 共有する揚げ油（gf-fryer） | 要修正 | 「油が別ならグルテンフリー」と読める余地をなくす1文を足す |
| いしる（ishiru） | 要修正 | ピン画像の "traditional ishiru" の "traditional" を外す |

## 出典の確認結果

| 出典 | 開けたか | 確認できた内容 |
|---|---|---|
| 日本乳業協会 https://nyukyou.jp/dairyqa/2107_004_362/ | 開けた | 「牛乳の脂肪分を除いたものから、ほとんどすべての水分を除去し、粉末状にしたもの」。乳等命令の定義は「生乳、牛乳又は特別牛乳の乳脂肪分を除去したものからほとんど全ての水分を除去し、粉末状にしたもの」 |
| 農林水産省 にっぽん伝統食図鑑 https://www.maff.go.jp/j/keikaku/syokubunka/traditional-foods/menu/isiri_isiru.html | 開けた | 「能登地方に伝わる魚醤」「原料には、いかの内臓をはじめ、さばの骨や内臓、いわしなどが使用される」。いしるはいわし、いしりはいかで作るとも書かれている |
| 消費者庁 早わかり食品表示ガイド（出典に書かれたURL）…`food_labeling_cms201_261030_02.pdf#page=14` | 開けない（取得エラー） | — |
| 消費者庁 早わかり食品表示ガイド 令和8年10月版（現行）https://www.caa.go.jp/policies/policy/food_labeling/information/pamphlets/assets/food_labeling_cms201_261120_01.pdf | 開けた | p.13「栄養成分の量及び熱量については、100ｇ、100ml、一食分、一包装などの「食品単位」当たりの量を表示してください。」。p.36「製品一個当たりを単位とすることは可能」。熱量の単位は kcal（p.22） |
| JNTO https://www.japan.travel/en/guide/muslim-travelers/ | 開けた | "there is no central agency for halal accreditation." / "Even in restaurants that call themselves halal-friendly, food may not be prepared in a separate halal-only kitchen." / 料理酒・みりんが多くの料理に使われる。pins.json に要約されている「店の説明だけでは認証範囲は決まらない」という文はページにない |
| NIDDK https://www.niddk.nih.gov/health-information/digestive-diseases/celiac-disease/eating-diet-nutrition | 開けた | グルテンを含む穀物は wheat, barley, rye, triticale。大麦は malt, malt extract などにも入る。"Cross-contact can occur at any time, including when foods are grown, processed, stored, prepared, or served." 揚げ油の記述はない |
| Coeliac UK https://www.coeliac.org.uk/living-with-coeliac-disease/food-and-drink/cooking-at-home/cross-contamination/ | 開けた | "Use clean oil or a separate fryer for frying gluten free foods"（家庭向けのページ） |

## 企画ごとの照合

### 1. 脱脂粉乳（ks-w50-milk-powder）：合格

| 主張（媒体） | 出典・該当箇所 | 一致 | 直し方 |
|---|---|---|---|
| 脱脂粉乳 = skimmed milk powder（本文・画像2・ピン） | 日本乳業協会「スキムミルクとも呼ばれています」 | 一致 | — |
| "the fat was removed from milk, and the milk was dried"（本文）／"Removing fat and water"（画像2） | 同ページ「脂肪分を除いたものから、ほとんどすべての水分を除去し、粉末状に」 | 一致 | — |
| "made from milk… a dairy ingredient"（alt2・画像2・ピン） | 同上 | 一致 | — |
| 原材料の抜粋「小麦粉、砂糖、脱脂粉乳」 | 架空。本文に "Practice label, no real product."、画像に "Practice ingredient excerpt"／"Practice exercise" とある | 架空であることを明示している | — |
| 安全面："If it's absent, keep reading the other ingredients"（本文・画像3・ピン） | — | 「書いていなければ食べてよい」とは読めない | — |

画像と alt の照合：
- 画像1の質問は "You eat vegan. Which of these ingredients tells you to put the snack back?"、alt1 は "Which ingredient comes from milk?"。意味はほぼ同じなので合格とする。直すなら alt1 を画像の文に合わせる。
- そのほかの画像は alt と一致している。ロゴ・商品名・認証マーク・顔はない。

推奨（必須ではない）：乳由来の原料は 乳糖・ホエイ・バター・乳たんぱく など別の名前でも出てくる。"keep reading" の具体例として1語足すと、より役に立つ。

### 2. ハラール認証の範囲（ks-w50-halal-sauce）：合格

| 主張（媒体） | 出典・該当箇所 | 一致 | 直し方 |
|---|---|---|---|
| "halal-friendly" の表示があっても、認証の範囲は料理ごとに確かめる（本文・画像2〜4・ピン） | JNTO "Even in restaurants that call themselves halal-friendly, food may not be prepared in a separate halal-only kitchen." | 趣旨は一致 | — |
| "ask for the certifier's information"（本文・画像4・ピン） | JNTO "there is no central agency for halal accreditation." | 趣旨は一致（認証団体が一つではないので、どこの認証かを聞く意味がある） | — |
| この料理はハラール認証の対象ですか？ = "Does the halal certification cover this dish?" | 日本語として自然で、訳も正確 | 一致 | — |
| 認証の範囲 = scope of the certification、ハラール認証 = halal certification | 訳として正確 | 一致 | — |
| 安全面：店や料理を認証済みとは言っていない。範囲がはっきりしないときは "choose an option you can verify" | — | 保証する書き方はない | — |

画像と alt の照合：
- 画像3の見出しは "Point to the dish on the menu."、alt3 は "Point to the dish"。差は小さいので問題ない。
- そのほかの画像は alt と一致している。実在の認証マーク・ロゴ・顔はない。各画像に "Practice dialogue / Halal" がある。

出典記録の修正（推奨・公開物には関係しない）：pins.json の `sources.halal.scope`「An establishment's description alone cannot establish the scope of halal accreditation.」は JNTO の本文にない。JNTO の原文 "Even in restaurants that call themselves halal-friendly, food may not be prepared in a separate halal-only kitchen." と "there is no central agency for halal accreditation." に置き換える。

推奨（必須ではない）：JNTO によると、料理酒・みりんは多くの料理に使われる。「たれ」こそ使われやすいので、"including the sauce" の理由として一言添えると説得力が増す。

### 3. 100gと1包装（ks-w50-per-pack）：要修正（出典記録だけ。本文・画像はそのままでよい）

| 主張（媒体） | 出典・該当箇所 | 一致 | 直し方 |
|---|---|---|---|
| 栄養成分は 100g当たり や 1包装当たり など、決まった単位で表示される | 消費者庁 早わかり食品表示ガイド 令和8年10月版 p.13「100ｇ、100ml、一食分、一包装などの「食品単位」当たりの量を表示」 | 一致 | — |
| 当たり = per、100g当たり = per 100 grams、1包装当たり = per package | 同上 p.13・p.22「食品単位当たり」 | 一致 | — |
| 400 × 50 ÷ 100 = 200 kcal | 計算は正しい。"On our invented label"（本文）、"practice label/bag"（画像・alt）で仮定と明示している | 一致 | — |
| 出典URL `food_labeling_cms201_261030_02.pdf#page=14`（pins.json `sources.unit`、12/4審査、週の計画の参照） | 開けない。現行版は `food_labeling_cms201_261120_01.pdf` で、該当箇所は **p.13** | **不一致** | pins.json の `sources.unit.url` を https://www.caa.go.jp/policies/policy/food_labeling/information/pamphlets/assets/food_labeling_cms201_261120_01.pdf#page=13 に、title を「…令和8年10月版 p.13」に直す。12/4審査の表のリンクも同じく直す |

画像と alt の照合：3枚とピンは本文・alt と一致している。数値はすべて 400 / 50 / 200 でそろっている。ロゴ・商品名はない。

推奨（必須ではない）：画像2の見出し "Follow the word before "per."" は、英語の per の前と読み違えやすい。"Read what comes before 当たり." にすると誤解がない。

### 4. 共有する揚げ油（ks-w50-gf-fryer）：要修正

| 主張（媒体） | 出典・該当箇所 | 一致 | 直し方 |
|---|---|---|---|
| 小麦・大麦・ライ麦にはグルテンが含まれる（本文・画像2・ピン） | NIDDK "wheat, barley, rye, and triticale" | 一致（ライ小麦は省いているが、誤りではない） | — |
| 小麦 = wheat、大麦 = barley、ライ麦 = rye | 訳として正確 | 一致 | — |
| "Shared oil can transfer gluten."（本文・画像3・ピン） | Coeliac UK "Use clean oil or a separate fryer for frying gluten free foods"、NIDDK「交差接触は調理・提供のどの段階でも起きる」 | 一致 | — |
| 小麦を使ったものと同じ油で揚げていますか？ = "Is it fried in the same oil as foods that contain wheat?" | 日本語として自然で、訳も正確 | 一致 | — |
| 安全面：「材料」と「油」の2つを確かめれば足りるように読める（本文 "ingredients are one question. The fryer is another."、画像1 "One snack. Two questions." "For a gluten-free choice, check what went in and how it was cooked."） | NIDDK "Cross-contact can occur at any time, including when foods are … prepared, or served." | **一部不一致**：質問への答えが「いいえ」でも、トング・トレー・ケースの共用などで交差接触は起こりうる。いまの Threads 本文では「油が別なら食べてよい」と読める余地がある（ピンの説明文には "one part of your decision" とあり、この点に配慮されている） | Threads 本文の "Shared oil can transfer gluten." の後に1文足す。案："A "no" is not a gluten-free guarantee: tongs, trays and display cases can be shared too." |

画像と alt の照合：4枚とピンは本文・alt と一致している。ロゴ・顔はない。"Practice dialogue / Gluten-Free" の表記がある。

推奨（必須ではない）：
- NIDDK によると、大麦は 麦芽・麦芽エキス の形でも入る。画像2の3語だけを探す読者が見落とさないよう、alt または本文に 麦芽 (malt) を1語足すとよい。
- 質問の対象は「小麦を使ったもの」だけ。グルテンを含む食品全体ではないが、揚げ物での実用上は許容範囲とする。

### 5. いしる（ks-w50-ishiru）：要修正

| 主張（媒体） | 出典・該当箇所 | 一致 | 直し方 |
|---|---|---|---|
| いしるは能登の伝統的な魚介の調味料（本文・ピン） | 農水省「能登地方に伝わる魚醤のこと」 | 一致 | — |
| 原料はいか・いわしなど（本文 "squid or fish"、画像2 "いか / いわし"、ピン "squid or fish such as sardines"） | 農水省「いかの内臓をはじめ、さばの骨や内臓、いわしなどが使用される」 | 一致 | — |
| "The source can vary by maker."（画像2・alt2・ピン） | 農水省には「作り手ごとに違う」という一般的な記述はない。いしる（いわし）といしり（いか）で原料が違うことは書かれている | おおむね一致（言い過ぎではない） | 推奨："varies by area and maker" |
| このたれには、いしるを使っていますか？ = "Is ishiru used in this sauce?" | 日本語として自然で、訳も正確 | 一致 | — |
| ピン画像 "choose another dish if it contains **traditional** ishiru" | — | **不一致（安全面）**："traditional" が付いているため、伝統的でないいしるならヴィーガンでもよいと読める。植物性のいしるがあることを示す一次資料はない。Threads 本文は "contains this seasoning" で、こちらは問題ない | ピンの `artwork.v2` を "For a vegan meal, choose another dish if it contains ishiru. Check the other ingredients too." に直し、画像を作り直す |

画像と alt の照合：
- 画像3は "If the answer is yes, pick a different dish… If unclear, check before choosing." で、alt3 は "If unclear, ask before choosing." 意味は同じ。
- 画像3と alt3 には「他の原材料も確認する」がない（本文とピンにはある）。
- ロゴ・顔はない。"Practice exercise / Vegan" の表記がある。

推奨（必須ではない）：
- 本文の "a sauce lists いしる" のあとに「いしるを使っていますか？」と聞く流れは、すでに書いてあることを聞き直す形になっている。"you see いしる on the menu" に直すと筋が通る。
- 画像3の alt に "Check the other ingredients too." を足す。だしなど、他の動物性原料がありうるため。
- 魚醤であることを示すため、"fish sauce" を1語入れてもよい。

## 3つの観点の横断確認

- 画像：22枚すべてに、実在の企業ロゴ・商品名・認証マーク・人物の顔・写真はない。入っているのは自社の文字ロゴ "Konbini Sensei" だけ。どの画像にも "Practice exercise／dialogue" の表記があり、架空のラベルであることは十分に示されている。
- 安全：アレルギー・ハラール・ヴィーガンについて、認証や安全を約束する表現はない。どの企画にも「書いていない・わからない → ほかを確認する／ほかを選ぶ」の流れがある。例外は上の gf-fryer（油の質問だけで足りるように読める）と ishiru のピン（"traditional"）の2点。
- 他媒体の文章の転載：見当たらない。
- 出典記録：per-pack の消費者庁URLは開けない（現行版 p.13 に差し替える）。halal の JNTO 要約には原文にない文がある。12/4審査も同じ開けないリンクを根拠にしていた。
