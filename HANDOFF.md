# HANDOFF
最終更新: 2026-12-09 15:10 JST（12/9 日次）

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

## 今回やったこと（2026-12-09 日次）— 完了

- git pull 済み → status（14:2x JST）: 12/10 の am/pm は未予約。昇格判定 9q1xPfUkK-Q 1,711回（48h超）→ 昇格
- **12/10 am** recipes/shorts/2026-12-10-am.json → **IHl0MgVtNEk**「【ひろゆき】自信を持ってる人と正しい人、どっちについていく？正解が分からない時に人が選ぶ方【切り抜き】」38.6秒、private→2026-12-09T22:00Z。5wwIeF3KgbU クリップ9628〜9698 の 10.05〜48.6秒（元動画 約9638.05秒〜）。冒頭「（なので）実は人って、正しい人についていくわけじゃなくて、自信を持ってる人についてくんですよ」。どちらでもない枠。施策E「自信・正しい人」。フルで見る→HbXbz_dTbYU。最初のタイトルは「自信満々な人と…」だったが、「自信満々」はクリップ外の発言だったので API でタイトル・タグ・概要欄ハッシュタグを直した
- **12/10 pm** recipes/shorts/2026-12-10-pm.json → **od6jyrpQh-8**「【ひろゆき】透明人間になると目が見えない？光が眼球を素通りしてピントが合わない理由【切り抜き】」35.8秒、private→2026-12-10T09:00Z（18:00 JST）。_o8W_QKNHEo クリップ2030〜2100 の 8.75〜44.5秒（元動画 約2038.75秒〜）。冒頭「透明人間は目が見えないという結論になってしまったんですよ」。どちらでもない枠。施策E「透明人間・目が見えない」。直後の「女湯」を思わせる冗談の手前で切った。フルで見る→HbXbz_dTbYU
- ショート2本にも thumb.png（0.5秒目のコマ）を置いて set_thumbnails を試した: API は例外なしで通るが、照合は「差分が大きい」（縦長画像が16:9に変換されるため照合できない）。取得したmaxresは0.5秒目のコマに見える。work/2026-12-10-am|pm/thumb.png は set_thumbnails 用のコピー
- **昇格**: 9q1xPfUkK-Q → 長尺 **MbmP3CWIgIM**「【ひろゆき】大学生の5万円は投資か自己投資か？利回り2%と年収アップを比べた答えと、向いていなかった時の考え方」7:35、private→2026-12-16T09:30Z（12/16 水 18:30 JST、12/14週の長尺2本目＝上限）。新規レシピ recipes/2026-12-16-toushi.json（cold open）。冒頭 O0YEy2NB3os 7123.7〜7126.8「絶対やらないことでいくと投資」→ 解説と答えの予告＋呼びかけ帯 → 1問目 O0YEy2NB3os 7093.6〜7181.5（5万円を2%で1000円）→ 2問目 jmADUo9Vcho 4784.8〜4825.3（向いていなければインデックス投資）→ 3問目 N1Rylk50gpw 3281.4〜3340.6（自己投資＝経営ではない、400→700万で75%）→ まとめ → outro 20秒。元動画の再生は 190.7秒/454.7秒。**part_02・part_03 のスパチャカードの投稿者名「@NISA-金融課税強化反対」（政策スローガン）とアイコンを drawbox（カード色 0xFDC221）で隠して `--concat-only`**（元は work/tmp1210/part_0{2,3}_orig.mp4）。クリップは scratch 取得（work/clips/*_7076-7184 等）から ffmpeg で切り出して clip_path 名で置いた。サムネ at 120、set_thumbnails 成功。9q1xPfUkK-Q のフルで見る→MbmP3CWIgIM（固定コメント・概要欄の追記なし）
- docs/growth-ledger.md: 昇格1行、実験B 3行、施策C 1行（C③）、施策D 1行、施策E 2行
- 12/7週の集計（変化なし）: 仕事/お金枠 2本、C① 3本＝上限、長尺 2本＝上限。12/14週の長尺: iTaotdbfpfk（12/14）・MbmP3CWIgIM（12/16）で上限
- 不採用メモ: 9hfmiItOm8w 3371〜3407（南の人が温厚なのは「のんびりしてると死ぬ」から。検索語の「南」「温厚」が冒頭以降の音声に無い）、9hfmiItOm8w 8038〜8080（毎日風呂は不要・風邪引きやすい説。健康の断定が強いので見送り）、ISHh67atXTI 4581〜4657（頭痛で天気が分かるは勘違い。冒頭の一言の位置が合わない）

## 検証済みの事実（API / コマンド出力）

- ops_youtube.py --status（15:0x JST）: IHl0MgVtNEk private→2026-12-09T22:00 39S、od6jyrpQh-8 private→2026-12-10T09:00 36S、MbmP3CWIgIM private→2026-12-16T09:30 7M35S（processing 中）。いずれも channel UCqK3KYqEeeJiAWr4nSryJYQ。概要欄1行目は二択の問いかけ。ショート2本のフルで見る→HbXbz_dTbYU、9q1xPfUkK-Q のフルで見る→MbmP3CWIgIM。タイトルに「公式」「公認」なし
- ショート出力音声は元クリップの wav と相互相関 1.0 で一致（am 開始 wav12.05〜終了50.62、pm 10.75〜46.5）。単語タイムスタンプ（元 wav、faster-whisper small）で冒頭・末尾の語を確認。出力 wav の直接書き起こしは whisper が空/ループになり使えなかった
- 確認画像: work/tmp1210/sheet_am.png・sheet_pm.png・four.png（最後の板に施策Fの1行あり）、長尺 work/tmp1210/ep.png、p3fix.png（投稿者名隠し）、サムネ work/2026-12-16-toushi/thumb.png、th4.png（候補）

## 未検証

- 3本とも全編通し視聴はしていない（コマと音声で確認）
- 長尺の「投資のリターンは年3%くらい」「400→700万」はひろゆきさんの見立ての紹介で、裏取りはしていない（概要欄に投資を勧める/やめさせるものではない旨と元本割れリスク）
- ショートの custom サムネが実際に表示に使われるか
- pytest は box に pytest が無く未実行

## 次にやること

1. 夕方 12/9: -TBJRmPESpg（am）、2lIldlIWv0c（前日 pm）、長尺 HbXbz_dTbYU（関連動画・問いかけコメント・終了画面）。clOPzNGFIQ8（18:00）は 12/10 夕方
2. 夕方 12/10: IHl0MgVtNEk（am）、clOPzNGFIQ8（前日 pm）。od6jyrpQh-8（18:00）は 12/11 夕方
3. 12/10（木）日次: 12/11 の am と pm（施策E・施策F）。12/7週の残り: お金枠は終了扱い、C①は上限、長尺は上限。12/14週の長尺も上限（iTaotdbfpfk・MbmP3CWIgIM）→ 次の昇格枠は 12/21週
4. 昇格判定: rrAV3aHjRgk（12/10 07:00 に48h、12/9 1,626）、k6cQ9IX050Q（1,566）、2lIldlIWv0c（12/10 18:00）、-TBJRmPESpg（12/11 07:00）、clOPzNGFIQ8（12/11 18:00）、IHl0MgVtNEk（12/12 07:00）、od6jyrpQh-8（12/12 18:00）。W3Dv_a5ge30（1,625）・v3xjprbUWtA（1,616）も継続観察。1,700回超えが出たら 12/21週（12/21 月 or 12/23 水 18:30）
5. 不要な private 動画 QN24TFpO6jk の削除はユーザー確認後
6. 題材探し: work/_kw.py "<正規表現>"、work/_peek.py <動画ID> <開始> <終了>、未使用一覧 `PYTHONPATH=. python3 work/_unused_1102.py`。単語タイムスタンプは `/workspace/wvenv/bin/python work/tmp1108/ww.py <wav> <開始> <終了>`（wav は mp4 から作るので t=0 はクリップ開始の2秒前。short.start = wav秒 − 2）。**施策Eの検索語はショートの区間内で話している語か、単語タイムスタンプで必ず確かめる**（今回クリップ外の語を入れかけた）。見出し帯（short.hook）は1行に収まる約20字以内。**description.txt を書き換えるときは読み込んでから書く**。長尺で元動画のスパチャが写る区間は part_XX.mp4 に drawbox → `--concat-only`。未使用候補メモ: 仕事・お金向け 23vSB2fXjc8 約11755〜11830秒、HJlwMtixqAA 約4966〜5003秒、2zED6c6zgx4 約6967〜7015秒。どちらでもない枠: 0YyAgmv5_Yc 約7660〜7705秒（言語で性格が変わる、42.6秒で尺注意）、ISHh67atXTI 約4581〜4657秒（天気頭痛は予知ではない）、5wwIeF3KgbU 約9694〜9720秒以降（リーダーの作られ方・動物の話。今回の am の直後なので疑問を重ねないよう注意）

## 触ってはいけないところ

- 禁止プラン: _plan-kenko / _plan-kosodate / _plan-kigyo
- 政治禁止。「公式」「公認」禁止。偽エンゲージメント禁止。過去日時の publishAt 禁止
- Google からサインアウトしない・Cookie/プロファイルを消さない。セッション切れはユーザーに伝える
- /tmp は他 bot と衝突するので確認画像は work/ 内へ
- client_secret.json / token.json はコミットしない
