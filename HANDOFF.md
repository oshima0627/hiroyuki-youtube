# HANDOFF
最終更新: 2026-12-06 15:00 JST（12/6 日次）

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
   - **最後のテロップ（施策F、12/7 の日次から＝12/8 07:00 公開分〜）**: build_short.py の SERIES_LINE が最後の3.5秒の下欄に「ひろゆきの一問一答を毎日投稿しています」を自動で1行足す。コンタクトシートで最後の板に入っているかだけ見る。登録のお願いは書かない。判定は 12/21 以降の週次（台帳の施策F）
4. 長尺: `build_episode.py`（`"opening": "cold"`）→ `thumbnail.py`（thumb.at は連結後の秒。note 画面に当たらないよう parts.txt の part_* 区間を選ぶ）→ `upload_youtube.py work/<id> --schedule <UTC>` → `set_thumbnails.py --only <published.jsonのキー> --force`
5. ショートのフルで見る変更: `PYTHONPATH=. python3 work/_update_short_full.py <ショートID> <長尺ID>`

## 今回やったこと（2026-12-06 日次）— 完了

- git pull（変更なし）→ status（14:23 JST）: 12/6 07:00 v3xjprbUWtA 公開済、12/6 18:00 W3Dv_a5ge30 予約済。12/7 の am/pm と長尺は0本だった
- **昇格**: LKW8rHFJ8hQ（12/4 07:00公開）が 2,312回で48h超 → 長尺 **s68RyBxjckU**「【ひろゆき】エビデンス・科学的根拠とは？体が違っても当てはまるのが科学な理由と、統計を自分に当てはめるときの注意点」6:01、private→2026-12-07T09:30Z（12/7 月 18:30 JST）。recipes/2026-12-07-evidence.json（cold open）。冒頭 g2N-OcbplbA 6900.9〜6906.0「逆です。体が違うけれども当てはめられるというのが科学的根拠です」→ 黄色い行で答えの予告 → 1問目 g2N-OcbplbA 6890〜6956、補足 2zED6c6zgx4 1437〜1480（論文は他の大学の先生がチェック＝査読）、ISHh67atXTI 7154〜7199（上司の調査は統計上の話、例外もある）→ まとめ → 終了画面用 outro 20秒。サムネは at 90・crop [0.25,0.2,0.5]（auto-crop は顔を外したので手動）、set_thumbnails で設定成功。LKW8rHFJ8hQ のフルで見るを wpmnSdP8VNQ→s68RyBxjckU に変更
- 12/7 am recipes/shorts/2026-12-07-am.json → **9q1xPfUkK-Q**「【ひろゆき】大学生の投資はやめるべき？利回り2%なら5万円で1000円、スキルに使う方がいい理由【切り抜き】」35.4秒、private→2026-12-06T22:00Z。O0YEy2NB3os クリップ7110〜7190 の 13.62〜49.05秒（元動画 約7123.6秒〜）。冒頭「（で、）絶対やらないことでいくと投資」。**仕事/お金枠（12/7週1本目）**。施策E「投資・利回り」。フルで見る→s68RyBxjckU
- 12/7 pm recipes/shorts/2026-12-07-pm.json → **k6cQ9IX050Q**「【ひろゆき】好きじゃなくても結婚していい？お見合い結婚が普通に成立していた理由【切り抜き】」35.7秒、private→2026-12-07T09:00Z（18:00 JST）。2pnqE4CFFNU クリップ9450〜9520 の 14.65〜50.3秒（元動画 約9464.65秒〜）。冒頭「もう別にいいんじゃない？子ども作れば。お見合い結婚なんてそんなもんだよ」（見出し帯は1行に収めるため後半「お見合い結婚なんてそんなもんだよ」、1.7秒目に発話）。**C①（12/7週1本目）**。施策E「結婚・お見合い結婚」。フルで見る→s68RyBxjckU
- 両ショートとも概要欄2行目に質問・相談の補足を入れてからアップ
- docs/growth-ledger.md: 昇格の記録1行、実験B 3行、施策C 2行（C①・C③）、施策D 1行、施策E 2行
- 不採用メモ: 23vSB2fXjc8 約11474〜11506（結婚は同棲の延長線でしかない）は最長でも32秒で尺不足。11413〜11447（婚姻届の判子は友達に押してもらえばいい）は手続きの事実関係が怪しいので不採用

## 検証済みの事実（API / コマンド出力）

- videos.list（14:5x JST）: 9q1xPfUkK-Q / k6cQ9IX050Q / s68RyBxjckU は channel UCqK3KYqEeeJiAWr4nSryJYQ、private、publishAt 2026-12-06T22:00:00Z / 2026-12-07T09:00:00Z / 2026-12-07T09:30:00Z、概要欄1行目は二択の問いかけ、ショート2本と LKW8rHFJ8hQ のフルで見る→s68RyBxjckU。タイトル・タグに「公式」「公認」なし
- 出力音声 faster-whisper small: am 冒頭「で絶対やらないことでいくと投資」末尾「なんか誤差じゃないですか」。pm 冒頭「もう別にいいんじゃない?子供を作れば お見合い結婚なんてそんなもんだよ」末尾「僕は間違いだと思うんですよね」。確認画像 work/tmp1207/out_am.png・out_pm.png（4秒ごと）、長尺 work/tmp1207/ep.png（24秒ごと）

## 未検証

- 3本とも全編通し視聴はしていない（コマと音声書き起こしで確認）
- pytest は box に pytest が無く未実行

## 次にやること

1. 夕方 12/6: v3xjprbUWtA（am）、MABQb6Z4f8I（前日 pm）。W3Dv_a5ge30（18:00）は 12/7 夕方
2. 夕方 12/7: 9q1xPfUkK-Q（am）、W3Dv_a5ge30（前日 pm）、長尺 s68RyBxjckU（関連動画・問いかけコメント固定・終了画面）。k6cQ9IX050Q（18:00）は 12/8 夕方
3. 12/7（月）日次: 12/8 の am と pm（施策E 適用）。12/7週の残り: 仕事/お金枠あと1〜2本、C①あと1〜2本、長尺はあと1本（水・金 18:30）
4. 昇格判定: **x-mDzFrlbC8（12/6 時点 3,224回、12/7 07:00 に48h）→ 12/7 日次で1,700回超なら 12/9(水)18:30 の長尺に昇格**（昆虫食・寄生虫。元動画 _o8W_QKNHEo 約3086〜3128秒のコオロギとプリン体の続きが深掘り材料）。他: MABQb6Z4f8I（1,645、12/7 18:00 に48h）、HYAvZDgu2mI（1,548）、J0kwCI2aGG0（1,545）、v3xjprbUWtA（1,524、12/8 07:00）、W3Dv_a5ge30（12/8 18:00）、9q1xPfUkK-Q（12/9 07:00）、k6cQ9IX050Q（12/9 18:00）
5. 不要な private 動画 QN24TFpO6jk の削除はユーザー確認後
6. 題材探し: work/_kw.py "<正規表現>"、work/_peek.py <動画ID> <開始> <終了>、未使用一覧 `PYTHONPATH=. python3 work/_unused_1102.py`。単語タイムスタンプは `/workspace/wvenv/bin/python work/tmp1108/ww.py <wav> <開始> <終了>`（wav は mp4 から作るので t=0 はクリップ開始の2秒前。short.start = wav秒 − 2）。見出し帯（short.hook）は1行に収まる約20字以内にする（長いと縮小されて読めない）。未使用候補メモ: 仕事・お金向け 23vSB2fXjc8 約11755〜11798秒（35年ローンか現金か、28秒と短め）、HJlwMtixqAA 約4966〜5003秒、2zED6c6zgx4 約6967〜7015秒。C①向け 4vmH4mejnjI 約5381〜5437秒（やりたいことが決まってないなら大学、決まってるなら学歴はいらない）、5wwIeF3KgbU 約8686〜8704秒（61歳で再婚…結婚しなくていい、短い）。どちらでもない枠: _o8W_QKNHEo 約3086〜3128秒（長尺昇格に使うなら残す）、HJlwMtixqAA 約7139〜7156秒、Fydc3YFumow 約9721〜9766秒、4vmH4mejnjI 約7851〜7880秒、EXUXJaPlKmE 約5859〜5960秒

## 触ってはいけないところ

- 禁止プラン: _plan-kenko / _plan-kosodate / _plan-kigyo
- 政治禁止。「公式」「公認」禁止。偽エンゲージメント禁止。過去日時の publishAt 禁止
- Google からサインアウトしない・Cookie/プロファイルを消さない。セッション切れはユーザーに伝える
- /tmp は他 bot と衝突するので確認画像は work/ 内へ
- client_secret.json / token.json はコミットしない
