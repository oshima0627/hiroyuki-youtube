# HANDOFF
最終更新: 2026-12-04 15:10 JST（12/4 日次）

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

## 今回やったこと（2026-12-04 日次）— 完了

- git pull（変更なし）→ status（14:20 JST）: 12/4 07:00 LKW8rHFJ8hQ 公開済、12/4 18:00 J0kwCI2aGG0 予約済。12/5 の am/pm は0本だった。直近の長尺は wpmnSdP8VNQ（11/18）
- 昇格判定: 48h超で1,700回超の未昇格ショートなし。最大は HYAvZDgu2mI 1,547回（次 CfPbeHlWoP8 1,470、6cq_CVu_sz8 1,453）。O_tkKsflYRw 951（48h超）。長尺は作らず（12/4(金)18:30 枠は見送り、次は 12/7(月)）
- 12/5 am recipes/shorts/2026-12-05-am.json → **x-mDzFrlbC8**「【ひろゆき】昆虫食・寄生虫は危ない？タンパク質も多くない昆虫を人間が食べない理由【切り抜き】」37.1秒、private→2026-12-04T22:00Z。_o8W_QKNHEo クリップ2920〜3000 の 16.4〜53.5秒（元動画 約2936.4秒〜）。冒頭「昆虫食うやつはね、死ぬ確率高いよ」。どちらでもない枠。crop [500,0,720]＋自動黒帯151px。施策E「昆虫食・寄生虫」。フルで見る→wpmnSdP8VNQ
- 12/5 pm recipes/shorts/2026-12-05-pm.json → **MABQb6Z4f8I**「【ひろゆき】アルコールは体に悪い？「酒は百薬の長」は嘘だと言う理由【切り抜き】」35.9秒、private→2026-12-05T09:00Z（18:00 JST）。6Pg_wE6hX7w クリップ3210〜3290 の 23.75〜59.6秒（元動画 約3233.75秒〜）。冒頭「アルコールって毒なんですよ」。どちらでもない枠。crop [760,0,1080]＋自動黒帯151px（1080p素材）。施策E「アルコール・百薬の長」。フルで見る→wpmnSdP8VNQ
- 両方とも概要欄2行目に前段の補足を入れてからアップ
- docs/growth-ledger.md: 実験B 2行・施策D 1行（pm）・施策E 2行。C① なし（11/30週は上限）

## 検証済みの事実（API / コマンド出力）

- x-mDzFrlbC8 / MABQb6Z4f8I: channel UCqK3KYqEeeJiAWr4nSryJYQ、private、publishAt 2026-12-04T22:00:00Z / 2026-12-05T09:00:00Z、概要欄1行目は二択の問いかけ、フルで見る→wpmnSdP8VNQ（videos.list で確認、処理中）
- 出力音声 faster-whisper small: am 冒頭「昆虫食うやつは死ぬ確率…高いよ」末尾「草を食ったから死んだんですよ」。pm 冒頭「アルコールって毒なんですよ」末尾「僕はそのアルコールも飲むし、タバコも吸うっていう」。確認画像 work/tmp1205/e_am.png・e_pm.png（4秒ごと、コメントカードは映っていない）

## 未検証

- 2本とも全編通し視聴はしていない（4秒ごとのコマと音声書き起こしで確認）
- pytest は box に pytest が無く未実行

## 次にやること

1. 夕方 12/4: LKW8rHFJ8hQ（am）、kvPx22y6iTw（前日 pm）。J0kwCI2aGG0（18:00）は 12/5 夕方
2. 夕方 12/5: x-mDzFrlbC8（am）、J0kwCI2aGG0（前日 pm）。MABQb6Z4f8I（18:00）は 12/6 夕方
3. 12/5（土）日次: 12/6 の am と pm（施策E 適用）。11/30週は C①・仕事/お金枠とも上限 → 12/6 公開分も「どちらでもない枠」。12/7(月)公開分から新しい週
4. 昇格判定: HYAvZDgu2mI（12/4 時点 1,547回）、CfPbeHlWoP8（1,470）、6cq_CVu_sz8（1,453）、-8kW5I15RWE（12/5 07:00 に48h）、kvPx22y6iTw（12/5 18:00）、LKW8rHFJ8hQ（12/6 07:00）、J0kwCI2aGG0（12/6 18:00）、x-mDzFrlbC8（12/7 07:00）、MABQb6Z4f8I（12/7 18:00）。次の長尺枠は 12/7(月)18:30
5. 不要な private 動画 QN24TFpO6jk の削除はユーザー確認後
6. 題材探し: work/_kw.py "<正規表現>"、work/_peek.py <動画ID> <開始> <終了>、未使用一覧 `PYTHONPATH=. python3 work/_unused_1102.py`。単語タイムスタンプは `/workspace/wvenv/bin/python work/tmp1108/ww.py <wav> <開始> <終了>`（wav は mp4 から作るので t=0 はクリップ開始の2秒前。short.start = wav秒 − 2）。冒頭を強くするには _kw.py で「嘘なんですよ|毒なんですよ|逆です|意味ない|しなくていい」等を探すと見つかりやすい。未使用候補メモ（どちらでもない枠向け）: BUxzb5vf8yQ 約7956〜8013秒（イライラを行動の理由にしたことは一度もない・イライラという感情はいらない。60秒近いので詰める）、_o8W_QKNHEo 約3086〜3128秒（コオロギは殻ごと粉にするのでプリン体を大量に摂る。今回の昆虫食と同じ場面続きなので間を空ける）、HJlwMtixqAA 約7139〜7156秒（掃除しなくていいんじゃない？短い）、Fydc3YFumow 約9721〜9766秒（フランスのバゲット）、4vmH4mejnjI 約7851〜7880秒（エビアン市）、EXUXJaPlKmE 約5859〜5960秒（他人の目を気にしないには海外旅行）。仕事・お金向け: 23vSB2fXjc8 約11770〜11799秒、HJlwMtixqAA 約4966〜5003秒、2zED6c6zgx4 約6967〜7015秒、9hfmiItOm8w 約2013〜2048秒

## 触ってはいけないところ

- 禁止プラン: _plan-kenko / _plan-kosodate / _plan-kigyo
- 政治禁止。「公式」「公認」禁止。偽エンゲージメント禁止。過去日時の publishAt 禁止
- Google からサインアウトしない・Cookie/プロファイルを消さない。セッション切れはユーザーに伝える
- /tmp は他 bot と衝突するので確認画像は work/ 内へ
- client_secret.json / token.json はコミットしない
