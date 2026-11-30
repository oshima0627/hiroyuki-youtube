# HANDOFF
最終更新: 2026-11-30 15:00 JST（11/30 日次）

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

## 今回やったこと（2026-11-30 日次）— 完了

- git pull（変更なし）→ status（14:2x JST）: 11/30 07:00 S4Y_7Kj-Urk 公開済、11/30 18:00 1-0a7CXlzqU は予約済。12/1 の am/pm は0本だった。直近の長尺は wpmnSdP8VNQ（11/18）
- 昇格判定: 48h超で1,700回超の未昇格ショートなし。最大は HYAvZDgu2mI 1,533回。長尺は作らず（次の空き枠 12/2(水)18:30）
- 12/1 am recipes/shorts/2026-12-01-am.json → **RrWmJK4_gIE**「【ひろゆき】3年で転職は良くない？ストレスのない仕事を若いうちに探した方が得な理由【切り抜き】」41.8秒、private→2026-11-30T22:00Z。2zED6c6zgx4 クリップ10090〜10180 の 30.7〜72.45秒（元動画 約10120.7秒〜）。仕事/お金枠 11/30週2本目。自動クロップ。施策E 検索語「転職・3年」。フルで見る→wpmnSdP8VNQ
- 12/1 pm recipes/shorts/2026-12-01-pm.json → **jF5mNErtSEs**「【ひろゆき】元彼と結婚すればよかった？今の夫と比べてしまう時は「別れた理由」を思い出すべき理由【切り抜き】」40.4秒、private→2026-12-01T09:00Z（18:00 JST）。g2N-OcbplbA クリップ5470〜5560 の 31.8〜72.2秒（元動画 約5501.8秒〜）。C① 11/30週2本目。crop [620,40,610]（スパチャカード回避）。施策E 検索語「元彼・結婚」。フルで見る→wpmnSdP8VNQ
- 両方とも概要欄2行目に補足（work/shorts/<id>/description.txt を編集）してからアップ
- docs/growth-ledger.md: 実験B 2行・施策C 1行（C① pm）・施策D 1行（pm）・施策E 2行（12/1公開分に前倒し適用）

## 検証済みの事実（API / コマンド出力）

- RrWmJK4_gIE / jF5mNErtSEs: channel UCqK3KYqEeeJiAWr4nSryJYQ、private、publishAt 2026-11-30T22:00:00Z / 2026-12-01T09:00:00Z、概要欄1行目は二択の問いかけ、フルで見る→wpmnSdP8VNQ（videos.list で確認、処理中）
- 出力音声 faster-whisper: am 冒頭「お金は稼げる程度ストレス高いとなると」末尾「…悪いことじゃないんじゃないかなと思います」。pm 冒頭「結局じゃ長い間付き合ってた人がいいよねっていうのは」末尾「…幸せにならない言い方な」（「生き方な(んで)」で切れる）。確認画像 work/tmp1201/d_am.png・d_pm2.png（3秒ごと）

## 未検証

- 2本とも全編通し視聴はしていない（3秒ごとのコマと音声書き起こしで確認）
- pytest は box に pytest が無く未実行

## 次にやること

1. 夕方 11/30: S4Y_7Kj-Urk（am）、yinIpQdRK0Q（前日 pm）。1-0a7CXlzqU（18:00）は 12/1 夕方
2. 夕方 12/1: RrWmJK4_gIE（am）、1-0a7CXlzqU（前日 pm）。jF5mNErtSEs（18:00）は 12/2 夕方
3. 12/1（火）日次: 12/2 の am と pm（施策E 適用）。11/30週の残り: C① あと0〜1本、仕事/お金枠 あと0〜1本（各週2〜3本、現在各2本）
4. 昇格判定: HYAvZDgu2mI（11/30 時点 1,533回）、7boaNmXZUoQ、kEbupEl42lU、6Rw-d__b-Fk、5XVkUCg8T5Y（12/1 07:00 に48h）、yinIpQdRK0Q（12/1 18:00）、S4Y_7Kj-Urk（12/2 07:00）、1-0a7CXlzqU（12/2 18:00）、RrWmJK4_gIE（12/3 07:00）、jF5mNErtSEs（12/3 18:00）。次の昇格長尺枠は 12/2(水)18:30（12/1 日次で候補があれば）、その次は 12/4(金)
5. 不要な private 動画 QN24TFpO6jk の削除はユーザー確認後
6. 題材探し: work/_kw.py "<正規表現>"、work/_peek.py <動画ID> <開始> <終了>、未使用一覧 `PYTHONPATH=. python3 work/_unused_1102.py`。単語タイムスタンプは `/workspace/wvenv/bin/python work/tmp1108/ww.py <wav> <開始> <終了>`（wav は mp4 から作るので t=0 はクリップ開始の2秒前。short.start = wav秒 − 2）。未使用候補メモ: 23vSB2fXjc8 約11770〜11799秒（マイホームは現金かローンか。答え部分だけだと約28秒で短い）、HJlwMtixqAA 約4966〜5003秒（38歳年収650万で転職？答えは約22秒）、2zED6c6zgx4 約6967〜7015秒（25歳VBA保守から転職。答えは約27秒）、Fydc3YFumow 約3988〜4048秒（副業が本業の数倍・大手自動車メーカーに残る。約60秒で長い）、9hfmiItOm8w 約2013〜2048秒（年収750万で家を買うか。答えは約27秒）、0YyAgmv5_Yc 約4765〜4857秒、cqCJYrPrdAA 約5108〜5144秒、6Pg_wE6hX7w 約3220〜3262秒（健康は断定に注意）

## 触ってはいけないところ

- 禁止プラン: _plan-kenko / _plan-kosodate / _plan-kigyo
- 政治禁止。「公式」「公認」禁止。偽エンゲージメント禁止。過去日時の publishAt 禁止
- Google からサインアウトしない・Cookie/プロファイルを消さない。セッション切れはユーザーに伝える
- /tmp は他 bot と衝突するので確認画像は work/ 内へ
- client_secret.json / token.json はコミットしない
