# HANDOFF
最終更新: 2026-12-17 15:00 JST（12/17 日次）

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
   - **タイトル（施策E は 12/14 週次で終了＝効果なし）**: 形は今のまま据え置く（`【ひろゆき】` の直後の前半に動画内で実際に話している内容を表す語、後半「〜な理由」、末尾 `【切り抜き】`）。誇張・内容と合わないタイトルは禁止。**施策E 適用ログへの記入は 12/14 日次からやめる**
   - **pm の公開時刻（施策G、12/14 の日次＝12/15 公開分から）**: pm は **12:00 JST**（publishAt `YYYY-MM-DDT03:00:00Z`）。am は 07:00 のまま。plan_shorts.py の SLOTS も pm=12。施策D 適用ログの時刻は「12:00」。判定は 12/28 の週次（台帳の施策G）。戻すときは SLOTS の pm を 18 に
   - **最後のテロップ（施策F、12/7 の日次から＝12/8 07:00 公開分〜）**: build_short.py の SERIES_LINE が最後の3.5秒の下欄に「ひろゆきの一問一答を毎日投稿しています」を自動で1行足す。コンタクトシートで最後の板に入っているかだけ見る。登録のお願いは書かない。判定は 12/21 以降の週次（台帳の施策F）
4. 長尺: `build_episode.py`（`"opening": "cold"`）→ `thumbnail.py`（thumb.at は連結後の秒。note 画面に当たらないよう parts.txt の part_* 区間を選ぶ）→ `upload_youtube.py work/<id> --schedule <UTC>` → `set_thumbnails.py --only <published.jsonのキー> --force`
5. ショートのフルで見る変更: `PYTHONPATH=. python3 work/_update_short_full.py <ショートID> <長尺ID>`

## 今回やったこと（2026-12-17 日次）— 完了

- status: 12/17 07:00 T60-53k1oqk（1,142）・12/17 12:00 2MFXOkqFLv0（776）は公開済み。12/16 18:30 の長尺 MbmP3CWIgIM も公開済み。予約済み長尺 YcAIRg5qe-0（12/21）、HXrNsZvFFXY（12/23）、PuRFKQjK4vQ（12/28）。12/18 の am/pm は未予約だったので作成
- 昇格判定（公開48h以上で1,700回超・未昇格）: **該当なし**。48h超で未昇格の最大は rrAV3aHjRgk 1,652（次いで W3Dv_a5ge30 1,651、-TBJRmPESpg 1,649、h7oXArlh5PM 1,648＝12/17 12:00 に48h到達、v3xjprbUWtA 1,619）。1,700超えは全部昇格済み。長尺は作っていない
- 12/14週はお金枠・C① とも3本で上限なので、2本とも**どちらでもない枠**
- **12/18 am（施策D）** recipes/shorts/2026-12-18-am.json → **uwyr1EcWhPc**「【ひろゆき】フランスのバゲットはなぜ美味しい？湿度と硬水、日本で手に入らない理由【切り抜き】」36.0秒、private→2026-12-17T22:00Z（12/18 07:00 JST）。Fydc3YFumow クリップ9710〜9780 の 21.45〜57.4秒（元動画 約9731.5秒〜）。冒頭「フランスのバゲットと呼ばれるフランスパンが何で美味しいかっていうと、湿度が低くて水が硬水だからなんですよね」
- **12/18 pm（施策D/G 12:00）** recipes/shorts/2026-12-18-pm.json → **aB1gVnTMz2A**「【ひろゆき】人生で何か成し遂げないとダメ？ほとんどの人は何も成し遂げずに死んでいくと言う理由【切り抜き】」39.0秒、private→2026-12-18T03:00Z（12/18 12:00 JST）。pUsi5NQQgrA クリップ7095〜7195 の 17.15〜56.1秒（元動画 約7112.2秒〜）。冒頭「ほとんどの人は何も成し遂げずに死んでいくんですよ」。元動画の左下に視聴者コメントのカードが出て自動切り出しだと見切れたので short.crop=[620,40,760]（カードより上だけ）を手で指定
- 2本とも: 概要欄1行目は二択（アップロード前に description.txt を差し替えたが、upload 側が engagement.question＋「あなたの反論をコメントで👇」で上書きした。どちらも二択なのでそのまま）。フルで見る→MbmP3CWIgIM（parent 2026-12-16-toushi）。サムネ: work/2026-12-18-am|pm/thumb.png（0.5秒目）で set_thumbnails --force → API 例外なし、差分 70.3／34.5（従来と同じ「差分が大きい」表示）。最後の板に問いかけ＋SERIES_LINE が入っているのをフレームで確認（work/tmp1218/am_sheet3.png・pm_sheet3.png）
- 台帳: 実験B 2行、施策D 1行（12:00）。施策C・施策E は記入なし

## 検証済みの事実（API / コマンド出力）

- work/tmp1218/verify.py（2026-12-17 実行）: uwyr1EcWhPc private→2026-12-17T22:00Z PT36S、aB1gVnTMz2A private→2026-12-18T03:00Z PT39S、どちらも channel UCqK3KYqEeeJiAWr4nSryJYQ、フルで見る→MbmP3CWIgIM、タイトル・概要欄・タグに「公式」「公認」なし、概要欄1行目は二択
- 出力音声の whisper medium で冒頭を確認（am 0.00秒「フランスのバゲット」〜6.9秒「硬水だからなんですよね」、pm 0.00秒「ほとんどの人は何も成し遂げず死んでいくんですよ」）。末尾も確認（am 35.0秒「結構海外にあったりするので」、pm 38.8秒「誰が作ったか知らないでしょ」）

## 未検証

- ショート2本とも全編通し視聴はしていない（コマと音声の区切りで確認）
- ショートの custom サムネが実際に表示に使われるか。pytest は未実行

## 次にやること

1. **夕方ルーチン 12/17（今日）**: T60-53k1oqk（am）・2MFXOkqFLv0（pm）の2本（問いかけ投稿・固定、関連動画）。**12/18 夕方は uwyr1EcWhPc・aB1gVnTMz2A**
2. 12/18（金）日次: 12/19 の am（07:00）と pm（12:00、publishAt `2026-12-18T22:00:00Z` / `2026-12-19T03:00:00Z`）。12/14週はお金枠・C① 上限 → 12/20 公開分まではどちらでもない枠。フルで見るは直近公開の長尺 MbmP3CWIgIM（12/21 18:30 に YcAIRg5qe-0 が公開されたら、それ以降の日次は YcAIRg5qe-0 へ）。12/21週（12/21〜12/27 公開）は再びお金枠・C① を各2〜3本
3. 長尺の予定: YcAIRg5qe-0 12/21、HXrNsZvFFXY 12/23、PuRFKQjK4vQ 12/28。新しい昇格が出たら 12/30(水) 18:30（12/28週2本目＝上限）、その次は 1/4(月)
4. 昇格判定: 48h超で未昇格の上位は rrAV3aHjRgk 1,652、W3Dv_a5ge30 1,651、-TBJRmPESpg 1,649、h7oXArlh5PM 1,648。2I6uSsVNa2M 1,530、fg7Xu5xYHRg 1,522。RWZww1N8TV8（1,361）は 12/18 07:00、oGM5FiFFAbQ（931）は 12/18 12:00 に48h
5. 要確認（12/14 週次の続き）: clOPzNGFIQ8（12/9 18:00）が6回で止まりフィードに配信されていない。削除・再アップはしない。Studio を開く機会に「制限」欄を確認
6. 不要な private 動画 QN24TFpO6jk の削除はユーザー確認後
7. 題材探し: work/_kw.py "<正規表現>"、work/_peek.py <動画ID> <開始> <終了>、未使用一覧 work/_unused_1102.txt（行頭 R 無しが候補。12/14 時点のもの）。単語タイムスタンプは `/workspace/wvenv/bin/python work/tmp1211/wwm.py <wav> <開始> <終了>`（medium、25秒程度に分ける。wav は区間 mp4（work/clips/）から作ると t=0 はクリップ開始の2秒前。short.start = wav秒 − 2）。未使用候補メモ（どちらでもない枠）: 9hfmiItOm8w 7971〜8008（パリの人は2〜3日に1回しか風呂に入らない、湿度が低く汗をかかない・約37秒。12/18 am のバゲットと同じ「フランスの湿度」なので12/18 には入れず、12/19 以降に）、daulqJwmooE 4128〜4183（パリの水道水は硬水でお茶・コーヒーが美味しくならない、日本の軟水の方が美味しい・約55秒で長い。直後に軽井沢のパンの話があり、バゲットと重なるので間を空ける。前後に政治の話があるので区間外に注意）、5wwIeF3KgbU 7464〜7545（クマよけの鈴は逆効果説。81秒と長く安全の話なので扱うなら「説」と明記）、4vmH4mejnjI 7851〜7880（エビアン市は水道水がエビアン・29秒で短い）、23vSB2fXjc8 2744〜2826（冷凍食品の温めムラをなくす工夫・82秒で長い）。お金枠（12/21週以降）: 9hfmiItOm8w 2020〜2048（年収750万で買える家は値下がりする・28秒で短い）、2zED6c6zgx4 6402〜6434（車が故障したら直すか買い替えか・32秒）、5wwIeF3KgbU 5101〜5153（お金の不安は年間コストを確認・株の配当の話を含むので注意）、23vSB2fXjc8 11755〜11798（35年ローンでマイホーム・冒頭が質問の読み上げ）

## 触ってはいけないところ

- 禁止プラン: _plan-kenko / _plan-kosodate / _plan-kigyo
- 政治禁止。「公式」「公認」禁止。偽エンゲージメント禁止。過去日時の publishAt 禁止
- Google からサインアウトしない・Cookie/プロファイルを消さない。セッション切れはユーザーに伝える
- /tmp は他 bot と衝突するので確認画像は work/ 内へ
- client_secret.json / token.json はコミットしない
