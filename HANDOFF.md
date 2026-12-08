# HANDOFF
最終更新: 2026-12-08 15:40 JST（12/8 日次）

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

## 今回やったこと（2026-12-08 日次）— 完了

- git pull 済み → status（14:2x JST）: 12/9 の am/pm は未予約、HbXbz_dTbYU（12/9 18:30）は予約済み
- **12/9 am** recipes/shorts/2026-12-09-am.json → **-TBJRmPESpg**「【ひろゆき】過去のこと・振られたことは考えるべき？「よし、痩せよう」が正解な理由【切り抜き】」39.8秒、private→2026-12-08T22:00Z。N1Rylk50gpw クリップ1350〜1420 の 17.92〜57.75秒（元動画 約1368.0秒〜）。冒頭「まず過去のことを考えるのやめてください」。どちらでもない枠。施策E「過去・振られた」。概要欄2行目に相談内容と、つらさが続くときは専門家へ。フルで見る→HbXbz_dTbYU（当日 18:30 公開の長尺。12/7 am が当日長尺へ向けた前例に合わせた）
- **12/9 pm** recipes/shorts/2026-12-09-pm.json → **clOPzNGFIQ8**「【ひろゆき】宿題・成績は関係ある？宿題で頭は良くならないけど「習慣」は大事な理由【切り抜き】」36.9秒、private→2026-12-09T09:00Z（18:00 JST）。_o8W_QKNHEo クリップ5230〜5300 の 12.54〜49.45秒（元動画 約5244.5秒〜）。冒頭「基本的に宿題によって頭が良くなるということはないんですよ」。**C①（12/7週3本目＝上限）**。施策E「宿題・成績」。フルで見る→HbXbz_dTbYU
- **昇格**: MABQb6Z4f8I（12/5 18:00公開）1,702回 → 長尺 **iTaotdbfpfk**「【ひろゆき】アルコールは体に悪い？「酒は百薬の長」が嘘だと言う理由と、フレンチパラドックスの正体、それでも酒を飲む理由」9:25、private→2026-12-14T09:30Z（12/14 月 18:30 JST、12/14週の長尺1本目）。recipes/2026-12-14-alcohol.json（cold open、6Pg_wE6hX7w のみ）。冒頭 3233.95〜3237.25「アルコールって毒なんですよ」→ 1問目 3185.2〜3268.5 → 2問目 3270.2〜3394.1（フレンチパラドックス＝生存者バイアス）→ 3問目 3394.3〜3506.1（ストレスのない人はやらない方がいい）→ まとめ → outro 20秒。**part_03 の冒頭37秒に元動画のスパチャ（俳優の未成年飲酒・不祥事の質問）が写るので、part_03.mp4 に drawbox（y=750〜1080 黒）をかけて `build_episode.py --concat-only` で連結し直した**（元の part は work/tmp1209/part_03_orig.mp4）。タバコの「国としては勧めた方が」以降（3553〜）は政治・社会保障の話なので使っていない。サムネ at 80、set_thumbnails 成功。MABQb6Z4f8I のフルで見る→iTaotdbfpfk
  - 今日作った理由: 次の空き枠 12/14(月) まで6日あるが、11/12 に 11/16 分を作った前例どおり、判定した日に作って予約しておく方が月曜の日次の負担が減る（月曜は週次レビューもある）
- docs/growth-ledger.md: 昇格1行、実験B 3行、施策C 2行（C①・C③）、施策D 1行、施策E 2行
- 12/7週の集計: 仕事/お金枠 2本（9q1xPfUkK-Q・rrAV3aHjRgk）、C① 3本（k6cQ9IX050Q・2lIldlIWv0c・clOPzNGFIQ8）＝上限、長尺 2本＝上限
- 不採用メモ: 0YyAgmv5_Yc 約7662〜7705秒（使う言語で性格が変わる・論文の話。良い題材だが冒頭「英語を喋ってる時と…人格変わるんですよ」から答えの終わりまで42.6秒で尺超過、答えの途中で切ると33秒で不足。カット編集できれば使える）、23vSB2fXjc8 11755〜11798（35年ローンか現金か）は相談の読み上げ込みで43秒

## 検証済みの事実（API / コマンド出力）

- videos.list（15:3x JST）: -TBJRmPESpg / clOPzNGFIQ8 / iTaotdbfpfk は channel UCqK3KYqEeeJiAWr4nSryJYQ、private、publishAt 2026-12-08T22:00:00Z / 2026-12-09T09:00:00Z / 2026-12-14T09:30:00Z、尺 PT40S / PT37S / PT9M25S。概要欄1行目は二択の問いかけ、ショート2本のフルで見る→HbXbz_dTbYU、MABQb6Z4f8I のフルで見る→iTaotdbfpfk。タイトルに「公式」「公認」なし
- 出力音声 faster-whisper small: am 冒頭「まず過去のことを考えるのをやめてください」末尾「過去のことを考えるのってマジで無意味だと思うんですよね」。pm 冒頭「基本的に宿題によって頭が良くなると…」末尾「家でやります」。長尺冒頭「アルコールって毒なんですよ」。確認画像 work/tmp1209/out_am.png・out_pm.png（4秒ごと、最後の板に施策Fの1行あり）・end_am.png、長尺 work/tmp1209/ep.png（24秒ごと）・both.png（スパチャ隠し）、サムネ work/2026-12-14-alcohol/thumb.png

## 未検証

- 3本とも全編通し視聴はしていない（コマと音声書き起こしで確認）
- 長尺の「全く飲まない方が健康にいいという論文」、ショート pm の「宿題の論文」はひろゆきさんの説明の紹介で、裏取りはしていない（概要欄に専門家確認・勧めるものではない旨）
- pytest は box に pytest が無く未実行

## 次にやること

1. 夕方 12/8: rrAV3aHjRgk（am）、k6cQ9IX050Q（前日 pm）。2lIldlIWv0c（18:00）は 12/9 夕方
2. 夕方 12/9: -TBJRmPESpg（am）、2lIldlIWv0c（前日 pm）、長尺 HbXbz_dTbYU（関連動画・問いかけコメント・終了画面）。clOPzNGFIQ8（18:00）は 12/10 夕方
3. 12/9（水）日次: 12/10 の am と pm（施策E・施策F）。12/7週の残り: 仕事/お金枠あと0〜1本、C①は上限、長尺は上限。12/14週の長尺は iTaotdbfpfk で1本目（あと1本＝12/16 水 か 12/18 金）
4. 昇格判定: v3xjprbUWtA（12/8 1,601回、48h超）、W3Dv_a5ge30（1,538、48h超）、9q1xPfUkK-Q（1,681、12/9 07:00 に48h）、k6cQ9IX050Q（1,555、12/9 18:00）、rrAV3aHjRgk（1,581、12/10 07:00）、2lIldlIWv0c（12/10 18:00）、-TBJRmPESpg（12/11 07:00）、clOPzNGFIQ8（12/11 18:00）。1,700回超えが出たら 12/16(水) 18:30 の長尺へ（12/14週2本目）
5. 不要な private 動画 QN24TFpO6jk の削除はユーザー確認後
6. 題材探し: work/_kw.py "<正規表現>"、work/_peek.py <動画ID> <開始> <終了>、未使用一覧 `PYTHONPATH=. python3 work/_unused_1102.py`。単語タイムスタンプは `/workspace/wvenv/bin/python work/tmp1108/ww.py <wav> <開始> <終了>`（wav は mp4 から作るので t=0 はクリップ開始の2秒前。short.start = wav秒 − 2）。全文書き起こしは work/tmp1208/tr.py <wav...>。見出し帯（short.hook）は1行に収まる約20字以内。**description.txt を書き換えるときは読み込んでから書く**。長尺で元動画のスパチャが写る区間は part_XX.mp4 に drawbox → `--concat-only`。未使用候補メモ: 仕事・お金向け 23vSB2fXjc8 約11755〜11830秒（35年ローンか現金か、ローン残して引っ越し）、HJlwMtixqAA 約4966〜5003秒（38歳年収650万、短め）、2zED6c6zgx4 約6967〜7015秒（25歳VBA保守→転職賛成、48秒で長い）。どちらでもない枠: 0YyAgmv5_Yc 約7660〜7705秒（言語で性格が変わる、尺注意）、9hfmiItOm8w 約3333〜3410秒（南の人が温厚なのは「のんびりしてると死ぬ」から・論文）、HJlwMtixqAA 約7139〜7156秒、Fydc3YFumow 約9721〜9766秒、4vmH4mejnjI 約7851〜7880秒

## 触ってはいけないところ

- 禁止プラン: _plan-kenko / _plan-kosodate / _plan-kigyo
- 政治禁止。「公式」「公認」禁止。偽エンゲージメント禁止。過去日時の publishAt 禁止
- Google からサインアウトしない・Cookie/プロファイルを消さない。セッション切れはユーザーに伝える
- /tmp は他 bot と衝突するので確認画像は work/ 内へ
- client_secret.json / token.json はコミットしない
