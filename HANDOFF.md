# HANDOFF
最終更新: 2026-12-07 15:00 JST（12/7 日次）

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

## 今回やったこと（2026-12-07 日次）— 完了

- git pull 済み → status（14:2x JST）: 12/8 の am/pm は未予約、12/7週の長尺は s68RyBxjckU の1本だった
- **12/8 am** recipes/shorts/2026-12-08-am.json → **rrAV3aHjRgk**「【ひろゆき】フラット35・固定金利は損？金利が上がる時代に「勝ち組」になりそうな理由【切り抜き】」41.6秒（ffprobe 42S）、private→2026-12-07T22:00Z。23vSB2fXjc8 クリップ11820〜11890 の 17.25〜58.8秒（元動画 約11837.3秒〜）。冒頭「（多分）フラット35勝ち組になるんじゃないですかね」。**仕事/お金枠（12/7週2本目）**。施策E「フラット35・固定金利」。概要欄2行目にチャット「フラット35は草」への返答である旨と、特定のローン・購入を勧めない旨。フルで見る→s68RyBxjckU
- **12/8 pm** recipes/shorts/2026-12-08-pm.json → **2lIldlIWv0c**「【ひろゆき】大学・学歴はいらない？やりたいことが決まっていないなら大学を出た方がいい理由【切り抜き】」37.5秒、private→2026-12-08T09:00Z（18:00 JST）。4vmH4mejnjI クリップ5380〜5450 の 20.8〜58.3秒（元動画 約5400.8秒〜）。冒頭「（なので）宇宙飛行士になりたいと思った時に、やっぱり大学行ってないと難しいよね」、見出し帯は後半「大学行ってないと難しいよね」。**C①（12/7週2本目）**。施策E「大学・学歴」。フルで見る→s68RyBxjckU。※アップ直後は概要欄が問いかけ1行だけになっていた（ローカルの description.txt を書き換えるスクリプトの不具合で空にしていた）ため、videos.update で本文を入れ直して確認済み
- **昇格**: x-mDzFrlbC8（12/5 07:00公開）3,925回 → 長尺 **HbXbz_dTbYU**「【ひろゆき】昆虫食・寄生虫は危ない？人間が昆虫を食べてこなかった理由と、コオロギを主食にすると心配な痛風の話」8:25、private→2026-12-09T09:30Z（12/9 水 18:30 JST）。recipes/2026-12-09-konchu.json（cold open）。冒頭 _o8W_QKNHEo 2936.4〜2939.9「昆虫食うやつはね、死ぬ確率高いよ」→ 黄色い行で答えの予告 → 1問目 2923.6〜3027.4（タンパク質が多くない・寄生虫）→ 2問目 3062.2〜3127.9（コオロギは殻ごと粉→プリン体・痛風、少量なら別。「マジで何も考えてない」「お前らアホだな」は外した）→ 3問目 3144.5〜3241.5（蜂の子は大丈夫、昆虫より野菜、鶏を育てる）→ まとめ → outro 20秒。概要欄に健康判断は専門家へ・特定の食品や企業を否定しない旨。サムネ at 80・crop [0.37,0.2,0.6]、set_thumbnails で設定成功。x-mDzFrlbC8 のフルで見るを HbXbz_dTbYU に変更
- docs/growth-ledger.md: 昇格の記録1行、実験B 3行、施策C 2行（C①・C③）、施策D 1行、施策E 2行
- 12/7週の集計: 仕事/お金枠 2本（9q1xPfUkK-Q・rrAV3aHjRgk）、C① 2本（k6cQ9IX050Q・2lIldlIWv0c）、長尺 2本（s68RyBxjckU・HbXbz_dTbYU）＝上限
- 不採用メモ: 4vmH4mejnjI 5395.7〜（「高卒の宇宙飛行士って…いないんじゃないかな」から始める案）は終わりまで44秒で尺超過。23vSB2fXjc8 11755〜11830（35年ローンか現金か＋ローン残して引っ越し）はまだ未使用

## 検証済みの事実（API / コマンド出力）

- videos.list（14:5x JST）: rrAV3aHjRgk / 2lIldlIWv0c / HbXbz_dTbYU は channel UCqK3KYqEeeJiAWr4nSryJYQ、private、publishAt 2026-12-07T22:00:00Z / 2026-12-08T09:00:00Z / 2026-12-09T09:30:00Z、概要欄1行目は二択の問いかけ、ショート2本のフルで見る→s68RyBxjckU、x-mDzFrlbC8 のフルで見る→HbXbz_dTbYU。タイトルに「公式」「公認」なし
- 出力音声 faster-whisper small: am 冒頭「多分フラット35勝ち組みになるんじゃないですかね」末尾「…なりつつあるんじゃないかなと思います」。pm 冒頭「なので宇宙(飛行士)になりたいと思ったときにやっぱり大学行ってないと難しいよね」末尾「学歴はいらないっちゃいらない」。長尺冒頭「昆虫食うやつはね、死ぬ確率高いよ」。確認画像 work/tmp1208/out_am.png・out_pm.png（4秒ごと）・end_am.png（最後の板に施策Fの「ひろゆきの一問一答を毎日投稿しています」あり。pm も out_pm.png 最後のコマで確認）、長尺 work/tmp1208/ep.png（24秒ごと）、サムネ work/tmp1208/thumb_v3.png

## 未検証

- 3本とも全編通し視聴はしていない（コマと音声書き起こしで確認）
- 長尺の 2問目の「殻の部分＝尿酸・プリン体」の説明はひろゆきさんの説明の紹介で、事実関係の裏取りはしていない（ノートで少量なら別・専門家確認を明記）
- pytest は box に pytest が無く未実行

## 次にやること

1. 夕方 12/7: 9q1xPfUkK-Q（am）、W3Dv_a5ge30（前日 pm）、長尺 s68RyBxjckU（関連動画・問いかけコメント固定・終了画面）。k6cQ9IX050Q（18:00）は 12/8 夕方
2. 夕方 12/8: rrAV3aHjRgk（am）、k6cQ9IX050Q（前日 pm）。2lIldlIWv0c（18:00）は 12/9 夕方。長尺 HbXbz_dTbYU は 12/9 夕方（関連動画・問いかけコメント・終了画面）
3. 12/8（火）日次: 12/9 の am と pm（施策E・施策F 適用）。12/7週の残り: 仕事/お金枠あと0〜1本、C①あと0〜1本、長尺は上限（次は 12/14 月 18:30 から）
4. 昇格判定: MABQb6Z4f8I（12/7 14:2x 時点 1,675回、12/7 18:00 に48h）、HYAvZDgu2mI（1,548）、J0kwCI2aGG0（1,551）、v3xjprbUWtA（1,593、12/8 07:00 に48h）、W3Dv_a5ge30（1,536、12/8 18:00）、9q1xPfUkK-Q（1,535、12/9 07:00）、k6cQ9IX050Q（12/9 18:00）、rrAV3aHjRgk（12/10 07:00）、2lIldlIWv0c（12/10 18:00）。1,700回超えが出たら 12/14(月) 18:30 以降の長尺へ
5. 不要な private 動画 QN24TFpO6jk の削除はユーザー確認後
6. 題材探し: work/_kw.py "<正規表現>"、work/_peek.py <動画ID> <開始> <終了>、未使用一覧 `PYTHONPATH=. python3 work/_unused_1102.py`。単語タイムスタンプは `/workspace/wvenv/bin/python work/tmp1108/ww.py <wav> <開始> <終了>`（wav は mp4 から作るので t=0 はクリップ開始の2秒前。short.start = wav秒 − 2）。全文書き起こしは work/tmp1208/tr.py <wav...>。見出し帯（short.hook）は1行に収まる約20字以内。ショートは42秒を超えやすいので単語タイムスタンプで尺を先に測る。**description.txt を書き換えるときは読み込んでから書く（open(p,"w") と read を同じ式にしない）**。未使用候補メモ: 仕事・お金向け 23vSB2fXjc8 約11755〜11830秒（35年ローンか現金か、ローン残して引っ越し）、HJlwMtixqAA 約4966〜5003秒（38歳年収650万「650万なら十分じゃないですか」、短め）、2zED6c6zgx4 約6967〜7015秒（25歳VBA保守→転職賛成）。C①向け 5wwIeF3KgbU 約8686〜8704秒（61歳で再婚…結婚しなくていい、短い）。どちらでもない枠: HJlwMtixqAA 約7139〜7156秒、Fydc3YFumow 約9721〜9766秒、4vmH4mejnjI 約7851〜7880秒、EXUXJaPlKmE 約5859〜5960秒

## 触ってはいけないところ

- 禁止プラン: _plan-kenko / _plan-kosodate / _plan-kigyo
- 政治禁止。「公式」「公認」禁止。偽エンゲージメント禁止。過去日時の publishAt 禁止
- Google からサインアウトしない・Cookie/プロファイルを消さない。セッション切れはユーザーに伝える
- /tmp は他 bot と衝突するので確認画像は work/ 内へ
- client_secret.json / token.json はコミットしない
