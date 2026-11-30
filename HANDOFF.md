# HANDOFF
最終更新: 2026-11-29 14:40 JST（11/29 日次）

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

## 今回やったこと（2026-11-29 日次）— 完了

- git pull（変更なし）→ status（14:22 JST）: 11/29 07:00 5XVkUCg8T5Y 公開済、11/29 18:00 yinIpQdRK0Q は private→2026-11-29T09:00Z で予約済。11/30 の am/pm は0本だった。直近の長尺は wpmnSdP8VNQ（11/18）
- 昇格判定: 48h超で1,700回超の未昇格ショートなし。最大は HYAvZDgu2mI 1,531回（48h到達済み）、次いで CfPbeHlWoP8 1,470回。長尺は作らず（11/30(月)18:30 枠は空のまま）
- 11/30 am recipes/shorts/2026-11-30-am.json → **S4Y_7Kj-Urk**「【ひろゆき】新卒で一般職かピラティスのインストラクターか？大きい会社なら一般職の方が「潰しが効く」理由【切り抜き】」35.1秒、private→2026-11-29T22:00Z。daulqJwmooE クリップ11220〜11300 の 18.1〜53.15秒（元動画 約11238.4秒〜）。仕事/お金枠 11/30週1本目。crop [520,170,630]。フルで見る→wpmnSdP8VNQ
- 11/30 pm recipes/shorts/2026-11-30-pm.json → **1-0a7CXlzqU**「【ひろゆき】小学生の偏差値は気にするべき？「小学生に偏差値とかどうでもよくない？」と考える理由【切り抜き】」38.5秒、private→2026-11-30T09:00Z（18:00 JST）。M7KWrHANxHs クリップ8130〜8220 の 23.3〜61.75秒（元動画 約8153.5秒〜）。C① 11/30週1本目。crop [660,150,600]＋自動黒帯65px。フルで見る→wpmnSdP8VNQ
- 両方とも概要欄2行目に質問の範囲を手で補足してからアップ（work/shorts/<id>/description.txt を編集）
- docs/growth-ledger.md: 実験B 2行・施策C 1行（C① pm）・施策D 1行（pm）

## 検証済みの事実（API / コマンド出力）

- S4Y_7Kj-Urk / 1-0a7CXlzqU: channel UCqK3KYqEeeJiAWr4nSryJYQ、private、publishAt 2026-11-29T22:00:00Z / 2026-11-30T09:00:00Z、概要欄1行目は二択の問いかけ、フルで見る→wpmnSdP8VNQ（videos.list で確認）
- 出力音声 faster-whisper: am 冒頭「一般職、それなりの大きい会社であれば一般職のがいいと思います」末尾「…した方がいいんじゃないかなと思います」。pm 冒頭「小学生に偏差値とかどうでもよくない」末尾「別に年取るとできるようになるんですよ」。確認画像 work/tmp1130/d_am.png・d_pm.png（3秒ごと）

## 未検証

- 2本とも全編通し視聴はしていない（3秒ごとのコマと音声書き起こしで確認）
- pytest は box に pytest が無く未実行

## 次にやること

1. 夕方 11/29: 5XVkUCg8T5Y（am）、6Rw-d__b-Fk（前日 pm）。yinIpQdRK0Q（18:00）は 11/30 夕方
2. 夕方 11/30: S4Y_7Kj-Urk（am）、yinIpQdRK0Q（前日 pm）。1-0a7CXlzqU（18:00）は 12/1 夕方
3. 11/30（月）日次: 12/1 の am と pm。11/30週の残り: C① あと1〜2本、仕事/お金枠 あと1〜2本（各週2〜3本）
4. 昇格判定: HYAvZDgu2mI（11/29 時点 1,531回）、7boaNmXZUoQ、kEbupEl42lU（48h は 11/30 07:00）、6Rw-d__b-Fk（11/30 18:00）、5XVkUCg8T5Y（12/1 07:00）、yinIpQdRK0Q（12/1 18:00）、S4Y_7Kj-Urk（12/2 07:00）、1-0a7CXlzqU（12/2 18:00）。11/30(月)18:30 枠は翌日の日次時点で過ぎるので、次の昇格長尺枠は 12/2(水)18:30
5. 不要な private 動画 QN24TFpO6jk の削除はユーザー確認後
6. 題材探し: work/_kw.py "<正規表現>"、work/_peek.py <動画ID> <開始> <終了>、未使用一覧 `PYTHONPATH=. python3 work/_unused_1102.py`。単語タイムスタンプは `/workspace/wvenv/bin/python work/tmp1108/ww.py <wav> <開始> <終了>`（wav は mp4 から作るので t=0 はクリップ開始の2秒前。short.start = wav秒 − 2）。subs.json の秒は数秒ずれることがあるので尺は必ず単語タイムスタンプで測る。未使用候補メモ: g2N-OcbplbA 約5501〜5553秒（元彼の方が良かった？別れた理由を思い出す。結婚観C①、ただし通すと約50秒で長い）、23vSB2fXjc8 約11755〜11798秒（マイホームは現金かローンか。答え部分だけだと約28秒）、0YyAgmv5_Yc 約4765〜4857秒（飲み会に行かない若者は情報とコネを減らしている。長いので切り所要検討）、cqCJYrPrdAA 約5108〜5144秒、5wwIeF3KgbU 約1436〜1466秒、6Pg_wE6hX7w 約3220〜3262秒（健康は断定に注意）

## 触ってはいけないところ

- 禁止プラン: _plan-kenko / _plan-kosodate / _plan-kigyo
- 政治禁止。「公式」「公認」禁止。偽エンゲージメント禁止。過去日時の publishAt 禁止
- Google からサインアウトしない・Cookie/プロファイルを消さない。セッション切れはユーザーに伝える
- /tmp は他 bot と衝突するので確認画像は work/ 内へ
- client_secret.json / token.json はコミットしない
