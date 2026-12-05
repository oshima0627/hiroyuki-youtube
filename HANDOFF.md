# HANDOFF
最終更新: 2026-12-05 14:30 JST（12/5 日次）

## ▶ 最初に実行するコマンド（Linux ボックス）

```bash
cd /workspace/hiroyuki-youtube && PYTHONPATH=. python3 scripts/ops_youtube.py --status
curl -s 127.0.0.1:50021/version   # VOICEVOX（/workspace/voicevox）。返らなければ起動する（話者13）
```

`.venv` は無い。`yt_dlp` は `/workspace/.ytvenv/bin/python` で `fetch_clips.py` を回す（`sys.executable -m yt_dlp` のため）。faster-whisper は `/workspace/wvenv`（wav を numpy で渡す。small で十分。work/tmp1108/ww.py に単語タイムスタンプ版あり）。

## いま何をしているのか

ひろゆき切り抜きチャンネル「ひろゆき解説ch【切り抜き】」(UCqK3KYqEeeJiAWr4nSryJYQ) の日次運用。Linux ボックス（/workspace/hiroyuki-youtube）で回す。ASUS_i9 は使わない（fetch 失敗時だけ親が判断）。

## Linux ボックスでの手順

1. `work/` は git 管理外。字幕は work/<動画ID>/subs.json（work/_cap/*.ja.json3 は一部のみ）。未使用一覧は `python3 work/_unused_1102.py` → work/_unused_1102.txt
2. レシピを recipes/ に作る。**クリップ取得**: `PYTHONPATH=. /workspace/.ytvenv/bin/python scripts/fetch_clips.py recipes/<id>.json --browser none`
3. ショート: `build_short.py <recipe>` → `publish_shorts.py`（予約まで）。ショートは thumb.png が無いので set_thumbnails 対象外
   - **タイトル（施策E、12/1 の日次から）**: `【ひろゆき】` の直後、前半（`【ひろゆき】` を除いて最初の20字以内が目安）に、動画内で実際に話している内容を表す検索語を2つ入れる（例「医療保険・生命保険はいらない？」）。後半の「〜な理由」と末尾 `【切り抜き】` は従来どおり。題材・冒頭・尺・本数・フルで見るは変えない。誇張・内容と合わないタイトルは禁止。台帳 docs/growth-ledger.md の「施策E 適用ログ」に日付・動画ID・検索語2つを書く
4. 長尺: `build_episode.py`（`"opening": "cold"`）→ `thumbnail.py`（thumb.at は連結後の秒。note 画面に当たらないよう parts.txt の part_* 区間を選ぶ）→ `upload_youtube.py work/<id> --schedule <UTC>` → `set_thumbnails.py --only <published.jsonのキー> --force`
5. ショートのフルで見る変更: `PYTHONPATH=. python3 work/_update_short_full.py <ショートID> <長尺ID>`

## 今回やったこと（2026-12-05 日次）— 完了

- git pull（変更なし）→ status（14:16 JST）: 12/5 07:00 x-mDzFrlbC8 公開済、12/5 18:00 MABQb6Z4f8I 予約済。12/6 の am/pm は0本だった。直近の長尺は wpmnSdP8VNQ（11/18）
- 昇格判定: 48h超で1,700回超の未昇格ショート（10/28 施策以降）なし。最大は HYAvZDgu2mI 1,547回。LKW8rHFJ8hQ が 2,290回だが公開 12/4 07:00 で48h未満（12/6 07:00 に48h）。長尺は作らず
- 12/6 am recipes/shorts/2026-12-06-am.json → **v3xjprbUWtA**「【ひろゆき】スポーツで長生きできる？「スポーツは体に悪い」と言う理由【切り抜き】」35.4秒、private→2026-12-05T22:00Z。c2X5ZUIpRSk クリップ2640〜2710 の 15.2〜50.6秒（元動画 約2655.2秒〜）。冒頭「基本的にはね、スポーツは体に悪いんですよ」。どちらでもない枠。crop [660,190,680]＋cover 24（自動検出のカード上端706は誤検出気味なので手動）。施策E「スポーツ・長生き」。フルで見る→wpmnSdP8VNQ
- 12/6 pm recipes/shorts/2026-12-06-pm.json → **W3Dv_a5ge30**「【ひろゆき】イライラする感情はいらない？感情に行動を決めさせない理由【切り抜き】」39.7秒、private→2026-12-06T09:00Z（18:00 JST）。BUxzb5vf8yQ クリップ7990〜8060 の 13.0〜52.65秒（元動画 約8001.0秒〜、直前の「でも」は外した）。冒頭「イライラというのはいらないんですよ」。どちらでもない枠。crop [680,110,540]、黒帯0px。施策E「イライラ・感情」。フルで見る→wpmnSdP8VNQ
- 両方とも概要欄2行目に前段の補足を入れてからアップ（build 後に work/shorts/<id>/description.txt を編集）
- docs/growth-ledger.md: 実験B 2行・施策D 1行（pm）・施策E 2行。C① なし（11/30週は上限）

## 検証済みの事実（API / コマンド出力）

- v3xjprbUWtA / W3Dv_a5ge30: channel UCqK3KYqEeeJiAWr4nSryJYQ、private、publishAt 2026-12-05T22:00:00Z / 2026-12-06T09:00:00Z、概要欄1行目は二択の問いかけ、フルで見る→wpmnSdP8VNQ（videos.list で確認、処理中）
- 出力音声 faster-whisper small: am 冒頭「基本的にはスポーツは体に悪いんですよ」末尾「30歳以上もなかなかできないことが多いんですよ」。pm 冒頭「イライラというのはいらないんですよ」末尾「僕の行動を変えようとするんです」。確認画像 work/tmp1206/out_am.png・out_pm.png（4秒ごと、コメントカードは映っていない）

## 未検証

- 2本とも全編通し視聴はしていない（4秒ごとのコマと音声書き起こしで確認）
- pytest は box に pytest が無く未実行

## 次にやること

1. 夕方 12/5: x-mDzFrlbC8（am）、J0kwCI2aGG0（前日 pm）。MABQb6Z4f8I（18:00）は 12/6 夕方
2. 夕方 12/6: v3xjprbUWtA（am）、MABQb6Z4f8I（前日 pm）。W3Dv_a5ge30（18:00）は 12/7 夕方
3. 12/6（日）日次: 12/7 の am と pm（施策E 適用）。12/7(月)公開分から新しい週（C①・仕事/お金枠のカウントはリセット）
4. 昇格判定: **LKW8rHFJ8hQ（12/5 時点 2,290回、12/6 07:00 に48h）→ 12/6 日次で1,700回超なら 12/7(月)18:30 の長尺に昇格**（同じ疑問「エビデンス・科学的根拠とは」。元動画 g2N-OcbplbA）。他: HYAvZDgu2mI（1,547）、J0kwCI2aGG0（1,533、12/6 18:00 に48h）、x-mDzFrlbC8（12/7 07:00）、MABQb6Z4f8I（12/7 18:00）、v3xjprbUWtA（12/8 07:00）、W3Dv_a5ge30（12/8 18:00）
5. 不要な private 動画 QN24TFpO6jk の削除はユーザー確認後
6. 題材探し: work/_kw.py "<正規表現>"、work/_peek.py <動画ID> <開始> <終了>、未使用一覧 `PYTHONPATH=. python3 work/_unused_1102.py`。単語タイムスタンプは `/workspace/wvenv/bin/python work/tmp1108/ww.py <wav> <開始> <終了>`（wav は mp4 から作るので t=0 はクリップ開始の2秒前。short.start = wav秒 − 2）。冒頭を強くするには _kw.py で「嘘なんですよ|毒なんですよ|逆です|意味ない|しなくていい」等を探すと見つかりやすい。未使用候補メモ（どちらでもない枠向け）: _o8W_QKNHEo 約3086〜3128秒（コオロギは殻ごと粉にするのでプリン体を大量に摂る。今回の昆虫食と同じ場面続きなので間を空ける）、HJlwMtixqAA 約7139〜7156秒（掃除しなくていいんじゃない？短い）、Fydc3YFumow 約9721〜9766秒（フランスのバゲット）、4vmH4mejnjI 約7851〜7880秒（エビアン市）、EXUXJaPlKmE 約5859〜5960秒（他人の目を気にしないには海外旅行）。仕事・お金向け: 23vSB2fXjc8 約11770〜11799秒、HJlwMtixqAA 約4966〜5003秒、2zED6c6zgx4 約6967〜7015秒、9hfmiItOm8w 約2013〜2048秒、c2X5ZUIpRSk 約2600〜2655秒（ボディビルダーは健康的ではない。今回の続きの前段なので間を空ける）

## 触ってはいけないところ

- 禁止プラン: _plan-kenko / _plan-kosodate / _plan-kigyo
- 政治禁止。「公式」「公認」禁止。偽エンゲージメント禁止。過去日時の publishAt 禁止
- Google からサインアウトしない・Cookie/プロファイルを消さない。セッション切れはユーザーに伝える
- /tmp は他 bot と衝突するので確認画像は work/ 内へ
- client_secret.json / token.json はコミットしない
