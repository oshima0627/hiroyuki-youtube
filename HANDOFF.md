# HANDOFF
最終更新: 2026-12-01 14:30 JST（12/1 日次）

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

## 今回やったこと（2026-12-01 日次）— 完了

- git pull（変更なし）→ status（14:17 JST）: 12/1 07:00 RrWmJK4_gIE 公開済、12/1 18:00 jF5mNErtSEs 予約済。12/2 の am/pm は0本だった。直近の長尺は wpmnSdP8VNQ（11/18）
- 昇格判定: 48h超で1,700回超の未昇格ショートなし。最大は HYAvZDgu2mI 1,537回（次 CfPbeHlWoP8 1,470、6cq_CVu_sz8 1,446）。長尺は作らず（次の空き枠 12/4(金)18:30）
- 12/2 am recipes/shorts/2026-12-02-am.json → **O_tkKsflYRw**「【ひろゆき】家計簿で無駄遣いは減る？「何が無駄かは買う時に決める」方がお金が残る理由【切り抜き】」37.7秒、private→2026-12-01T22:00Z。ISHh67atXTI クリップ8340〜8440 の 39.3〜77.0秒（元動画 約8379.3秒〜）。仕事/お金枠 11/30週3本目（上限）。crop [620,20,760]（視聴者コメント表示を回避）。施策E「家計簿・無駄遣い」。フルで見る→wpmnSdP8VNQ
- 12/2 pm recipes/shorts/2026-12-02-pm.json → **EjLtnUyJyck**「【ひろゆき】マッチングアプリはうまくいかない？「7割は金を払うだけ」と分かった上で使うなら自己責任な理由【切り抜き】」36.3秒、private→2026-12-02T09:00Z（18:00 JST）。HJlwMtixqAA クリップ7270〜7345 の 29.3〜65.6秒（元動画 約7299.3秒〜）。C① 11/30週3本目（上限）。crop [560,20,720]（スパチャカードの上だけ）。施策E「マッチングアプリ・うまくいかない」。フルで見る→wpmnSdP8VNQ
- 両方とも概要欄2行目に補足（work/shorts/<id>/description.txt を編集）してからアップ
- docs/growth-ledger.md: 実験B 2行・施策C 1行（C① pm）・施策D 1行（pm）・施策E 2行

## 検証済みの事実（API / コマンド出力）

- O_tkKsflYRw / EjLtnUyJyck: channel UCqK3KYqEeeJiAWr4nSryJYQ、private、publishAt 2026-12-01T22:00:00Z / 2026-12-02T09:00:00Z、概要欄1行目は二択の問いかけ、フルで見る→wpmnSdP8VNQ（videos.list で確認、処理中）
- 出力音声 faster-whisper: am 冒頭「でも家計簿ってこんな無駄遣いしたわーっていうのがわかるだけで」末尾「…人形を買うなって話なんですよ」。pm 冒頭「まあ上手く言ってる人より上手く言ってない人の方が多いので」末尾「…自己責任でどうぞってあったんですけど」。確認画像 work/tmp1202/e_am.png・e_pm.png（4秒ごと）

## 未検証

- 2本とも全編通し視聴はしていない（4秒ごとのコマと音声書き起こしで確認）
- pytest は box に pytest が無く未実行

## 次にやること

1. 夕方 12/1: RrWmJK4_gIE（am）、1-0a7CXlzqU（前日 pm）。jF5mNErtSEs（18:00）は 12/2 夕方
2. 夕方 12/2: O_tkKsflYRw（am）、jF5mNErtSEs（前日 pm）。EjLtnUyJyck（18:00）は 12/3 夕方
3. 12/2（水）日次: 12/3 の am と pm（施策E 適用）。11/30週は C①・仕事/お金枠とも3本で上限 → 12/3〜12/6 公開分は両方「どちらでもない枠」
4. 昇格判定: HYAvZDgu2mI（12/1 時点 1,537回）、CfPbeHlWoP8（1,470）、6cq_CVu_sz8（1,446）、S4Y_7Kj-Urk（12/2 07:00 に48h）、1-0a7CXlzqU（12/2 18:00）、RrWmJK4_gIE（12/3 07:00）、jF5mNErtSEs（12/3 18:00）、O_tkKsflYRw（12/4 07:00）、EjLtnUyJyck（12/4 18:00）。次の昇格長尺枠は 12/4(金)18:30（12/2〜12/3 日次で候補があれば）、その次は 12/7(月)
5. 不要な private 動画 QN24TFpO6jk の削除はユーザー確認後
6. 題材探し: work/_kw.py "<正規表現>"、work/_peek.py <動画ID> <開始> <終了>、未使用一覧 `PYTHONPATH=. python3 work/_unused_1102.py`。単語タイムスタンプは `/workspace/wvenv/bin/python work/tmp1108/ww.py <wav> <開始> <終了>`（wav は mp4 から作るので t=0 はクリップ開始の2秒前。short.start = wav秒 − 2）。未使用候補メモ: 23vSB2fXjc8 約11770〜11799秒（マイホームは現金かローンか。答え部分だけだと約28秒で短い）、HJlwMtixqAA 約4966〜5003秒（38歳年収650万で転職？答えは約22秒）、2zED6c6zgx4 約6967〜7015秒（25歳VBA保守から転職。答えは約27秒）、Fydc3YFumow 約3988〜4048秒、9hfmiItOm8w 約2013〜2048秒（年収750万で家を買うか。答えは約27秒、QC24A3gd2jc と疑問が近い）、0YyAgmv5_Yc 約4765〜4857秒（飲み会に参加しないとコネが減る。長い・Qk1k0JJCyAE の直後）、cqCJYrPrdAA 約5108〜5144秒、6Pg_wE6hX7w 約6905〜6977秒（専業主婦を許す価値観。答えが長い）、ISHh67atXTI 約8503〜8557秒（飲み会に行かず友達の家でお金を使わない。O_tkKsflYRw の続き、同じ疑問に近いので間を空ける）

## 触ってはいけないところ

- 禁止プラン: _plan-kenko / _plan-kosodate / _plan-kigyo
- 政治禁止。「公式」「公認」禁止。偽エンゲージメント禁止。過去日時の publishAt 禁止
- Google からサインアウトしない・Cookie/プロファイルを消さない。セッション切れはユーザーに伝える
- /tmp は他 bot と衝突するので確認画像は work/ 内へ
- client_secret.json / token.json はコミットしない
