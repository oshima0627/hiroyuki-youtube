# HANDOFF
最終更新: 2026-12-10 14:30 JST（12/10 日次）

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

## 今回やったこと（2026-12-10 日次）— 完了

- git pull 済み → status（14:2x JST）: 12/11 の am/pm は未予約。昇格判定: 48h超で未昇格の最大は W3Dv_a5ge30 1,635回（ほか rrAV3aHjRgk 1,633、v3xjprbUWtA 1,617、J0kwCI2aGG0 1,573、k6cQ9IX050Q 1,572）→ 1,700回超なし＝昇格なし・長尺なし。1,700回超は全て昇格済み（653l90JxsV4, XnpPzG1ERco, LKW8rHFJ8hQ, x-mDzFrlbC8, MABQb6Z4f8I, 9q1xPfUkK-Q。93NkdAOx0uo 等10月〜11月初の分も昇格済み）
- **12/11 am** recipes/shorts/2026-12-11-am.json → **twhVTvCwR50**「【ひろゆき】言語で性格が変わる？同じ質問でも英語と母国語で返事が違う理由【切り抜き】」41.0秒、private→2026-12-10T22:00Z（12/11 07:00 JST）。0YyAgmv5_Yc クリップ7650〜7720（既存 mp4 を再利用）の 30.6〜71.6秒（元動画 約7680.6秒〜）。冒頭「使う言語によって人は性格が変わるんですよ」。どちらでもない枠。施策E「言語・性格」。フルで見る→HbXbz_dTbYU。元動画タイトルが「政治家の不祥事で…」なので概要欄の【元動画】行に政治の語が出る（11/5 等と同じ元動画・同じ扱い。中身は政治ではない）
- **12/11 pm** recipes/shorts/2026-12-11-pm.json → **hRX1nTfupW0**「【ひろゆき】馬は他の馬と競ってる？前に馬がいないと気持ちいいと感じる「生存能力」の理由【切り抜き】」36.7秒、private→2026-12-11T09:00Z（18:00 JST）。pUsi5NQQgrA クリップ9015〜9125（新規取得、box で成功）の 12.8〜49.5秒（元動画 約9027.8秒〜）。冒頭「（その周り、あと）前に馬がいない状態を気持ちいいと感じるらしいんですよ」。どちらでもない枠。施策E「馬・競ってる」（「競走馬」は whisper small/medium とも「競争のは」で確証がないので不使用）。フルで見る→HbXbz_dTbYU。問いかけが3行になり施策F の1行が押し出されたので、問いかけを短くして再ビルド（最後の板に1行あり）
- サムネ: work/2026-12-11-am|pm/thumb.png（0.5秒目）で set_thumbnails --force → API 例外なし、照合は差分 55.3 / 29.0 で「差分が大きい」（12/10 分と同じ、縦長→16:9 のため）
- docs/growth-ledger.md: 実験B 2行、施策D 1行、施策E 2行（施策C・昇格は該当なし）
- 12/7週の集計（12/7〜12/13 公開分）: 仕事/お金枠 2本（据え置き＝終了扱い）、C① 3本＝上限、長尺 2本＝上限。12/14週の長尺も上限（iTaotdbfpfk・MbmP3CWIgIM）
- 不採用メモ: ISHh67atXTI 4581〜4617（天気頭痛。冒頭が前置きで、ぶつかる一言は8秒目以降）、pUsi5NQQgrA 6382〜6451（プレッパーは食料より武器。地雷・銃・「食料備蓄は意味ない」で不適）、Fydc3YFumow 9731〜9766（バゲットが美味しいのは硬水と湿度。冒頭が答えそのもの）、5wwIeF3KgbU 9990〜（子育ては全ての動物ができる。12/10 am の直後・子育て観で C① 寄り）

## 検証済みの事実（API / コマンド出力）

- work/tmp1211/verify.py（14:2x JST）: twhVTvCwR50 private→2026-12-10T22:00Z（processing 中で duration P0D）、hRX1nTfupW0 private→2026-12-11T09:00Z PT37S、いずれも channel UCqK3KYqEeeJiAWr4nSryJYQ、概要欄1行目は二択の問いかけ、フルで見る→HbXbz_dTbYU、タイトルに「公式」「公認」なし
- verify_shorts.py 2026-12-11-am/pm（＋12/10 の2本）: 尺差 +0.00、1080x1920、異常0本。引数なしの実行は 9月の -v2 レシピ6本（成果物なし）を異常として出すが既知の残骸
- 出力音声は元クリップ wav と相互相関で位置一致（am 開始 wav32.6〜73.6 r=0.93、pm 14.8〜51.5 r=1.0）。単語タイムスタンプ: work/tmp1211/w_lang.txt・w_horse.txt
- 確認画像: work/tmp1211/four.png（0秒目と最後の板、施策F の1行あり）、sheet_am.png・sheet_pm.png
- clOPzNGFIQ8（12/9 18:00 公開）が status で 6回のまま（同日 am の -TBJRmPESpg は 1,624回）。原因未確認

## 未検証

- 2本とも全編通し視聴はしていない（コマと音声で確認）
- pm の「優秀な競走馬は」の語（音声認識が割れる）
- ショートの custom サムネが実際に表示に使われるか
- pytest は box に pytest が無く未実行

## 次にやること

1. 夕方 12/10: IHl0MgVtNEk（am）、clOPzNGFIQ8（前日 pm）。od6jyrpQh-8（18:00）は 12/11 夕方。clOPzNGFIQ8 の再生が伸びていない理由（制限・処理状態）を Studio で見る
2. 夕方 12/11: twhVTvCwR50（am）、od6jyrpQh-8（前日 pm）。hRX1nTfupW0（18:00）は 12/12 夕方
3. 12/11（金）日次: 12/12 の am と pm（施策E・施策F）。12/7週の残り（12/12・12/13 公開分）: お金枠は終了扱い、C①は上限、長尺は上限 → どちらでもない枠。12/14週からはお金枠・C① とも0本から数え直し
4. 昇格判定: -TBJRmPESpg（12/11 07:00 に48h、12/10 1,624）、IHl0MgVtNEk（12/12 07:00、12/10 1,482）、od6jyrpQh-8（12/12 18:00）、twhVTvCwR50（12/13 07:00）、hRX1nTfupW0（12/13 18:00）。W3Dv_a5ge30（1,635）・rrAV3aHjRgk（1,633）・v3xjprbUWtA（1,617）も継続観察。1,700回超えが出たら 12/21週（12/21 月 or 12/23 水 18:30）
5. 不要な private 動画 QN24TFpO6jk の削除はユーザー確認後
6. 題材探し: work/_kw.py "<正規表現>"、work/_peek.py <動画ID> <開始> <終了>、未使用一覧 `PYTHONPATH=. python3 work/_unused_1102.py` → work/_unused_1102.txt（行頭 R 以外が未使用）。単語タイムスタンプは `/workspace/wvenv/bin/python work/tmp1108/ww.py <wav> <開始> <終了>`（medium 版 work/tmp1211/wwm.py。wav は mp4 から作るので t=0 はクリップ開始の2秒前。short.start = wav秒 − 2）。施策Eの検索語はショートの区間内で話している語か必ず確かめる。見出し帯（short.hook）は約20字以内、問いかけ（engagement.question）は2行に収まる約24字以内（3行だと施策F の1行が押し出される）。未使用候補メモ: 仕事・お金向け 23vSB2fXjc8 約11755〜11830秒、HJlwMtixqAA 約4966〜5003秒、2zED6c6zgx4 約6967〜7015秒。どちらでもない枠: g2N-OcbplbA 約4299〜4350秒（占いが当たって見える理由。35〜42秒に収まる切り方は 4314.9〜4350.5）、pUsi5NQQgrA 約9064〜9118秒（群れの最後尾が食われる・勝ちたいより死にたくない。今回の pm と疑問が重なるので使うなら別日・長尺向け）、0YyAgmv5_Yc 約7722〜7752秒（日本語はオブラートに包む。今回の am の直後なので重ねない）

## 触ってはいけないところ

- 禁止プラン: _plan-kenko / _plan-kosodate / _plan-kigyo
- 政治禁止。「公式」「公認」禁止。偽エンゲージメント禁止。過去日時の publishAt 禁止
- Google からサインアウトしない・Cookie/プロファイルを消さない。セッション切れはユーザーに伝える
- /tmp は他 bot と衝突するので確認画像は work/ 内へ
- client_secret.json / token.json はコミットしない
