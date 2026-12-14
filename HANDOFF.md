# HANDOFF
最終更新: 2026-12-13 14:50 JST（12/13 日次）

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

## 今回やったこと（2026-12-13 日次）— 完了

- status（14:2x JST）: 予約済み hUV20o061FQ（12/13 18:00）、iTaotdbfpfk（12/14 18:30）、MbmP3CWIgIM（12/16 18:30）。12/14 の am/pm は未予約だったので作成
- 昇格判定: 未昇格（48h超）の最大は IHl0MgVtNEk 1,699回（1,700超えず）→ 昇格なし・長尺なし（12/14週は上限）
- **12/14 am（C①）** recipes/shorts/2026-12-14-am.json → **OxR1j_BFvgY**「【ひろゆき】結婚・同棲は何が違う？書類手続きをしても日常は変わらないと言う理由【切り抜き】」41.0秒、private→2026-12-13T22:00Z（12/14 07:00 JST）。23vSB2fXjc8 クリップ11450〜11520 の 24.5〜65.5秒（元動画 約11474.5秒〜）。冒頭「同棲の延長線でしかないんですよ」（ASR は「同性」。文脈上は同棲）。概要欄1行目は API で二択に差し替え済み
- **12/14 pm（お金枠・施策D 18:00）** recipes/shorts/2026-12-14-pm.json → **2I6uSsVNa2M**「【ひろゆき】節約・お金を使わないが先？使う時だけ判断すると勝手にお金が貯まると言う理由【切り抜き】」35.3秒、private→2026-12-14T09:00Z（18:00 JST）。2zED6c6zgx4 クリップ2110〜2175 の 16.35〜51.6秒（元動画 約2126.4秒〜）。冒頭「割とそのお金を使わないということを前提で暮らしているので」。末尾約3秒は無音（次は千代田区補選の話＝政治のため意図的に切った）
- フルで見る→2本とも HbXbz_dTbYU。サムネ: work/2026-12-14-am|pm/thumb.png（0.5秒目）で set_thumbnails --force → API 例外なし、照合は差分 78.4/81.5（縦長→16:9 のため従来と同じ）
- 台帳: 実験B 2行、施策C 1行（C①）、施策D 1行、施策E 2行。12/14週: C① 1本、お金枠 1本、長尺 2本（予約済み）

## 検証済みの事実（API / コマンド出力）

- work/tmp1214/verify.py: OxR1j_BFvgY private→2026-12-13T22:00Z、2I6uSsVNa2M private→2026-12-14T09:00Z、channel UCqK3KYqEeeJiAWr4nSryJYQ、フルで見る→HbXbz_dTbYU、タイトルに「公式」「公認」なし
- 出力音声の whisper medium で冒頭の語を確認（am 0.00秒「同性の延長線でしかないんですよ」、pm 0.00秒「割と…お金を使わないということを前提で」）。確認画像 work/tmp1214/sheet_am.png・sheet_pm.png

## 未検証

- 2本とも全編通し視聴はしていない（コマと音声で確認）
- pm の「祟り」の語（字幕と whisper で割れる。タイトル・タグには不使用）
- ショートの custom サムネが実際に表示に使われるか
- pytest は box に pytest が無く未実行

## 次にやること

1. 夕方 12/12: acBvS2c-hSo（am）、hRX1nTfupW0（前日 pm）。s7jetx0rucU（18:00）は 12/13 夕方
2. **夕方ルーチン（施策G、12/15 から）**: pm が 12:00 公開になるので、夕方は**その日の am と pm の2本**をまとめて処理（問いかけ投稿・固定、関連動画）。12/15 夕方だけ 2I6uSsVNa2M（12/14 18:00）も含めて3本
2. 夕方 12/13: BOdrITmnvLg（am）、s7jetx0rucU（前日 pm）。hUV20o061FQ（18:00）は 12/14 夕方
3. 12/14（月）日次: 12/15 の am（07:00）と pm（**12:00**、施策G）。12/14週はお金枠1本・C①1本（各2〜3本、上限3）。長尺は上限（iTaotdbfpfk・MbmP3CWIgIM）なので作らない
4. 要確認（12/14 週次）: clOPzNGFIQ8（12/9 18:00）が4回で止まりフィードに配信されていない。削除・再アップはしない。Studio を開く機会に「制限」欄を確認
4. 昇格判定: IHl0MgVtNEk（1,695・境界）、od6jyrpQh-8（12/12 18:00 に48h）、twhVTvCwR50（12/13 07:00）、hRX1nTfupW0（12/13 18:00）、acBvS2c-hSo（12/14 07:00、12/12 1,678）。1,700回超えが出たら 12/14週は上限なので次の空き枠＝12/18(金) 18:30 以降（台帳に記録）
5. 不要な private 動画 QN24TFpO6jk の削除はユーザー確認後
6. 題材探し: work/_kw.py "<正規表現>"、work/_peek.py <動画ID> <開始> <終了>、未使用一覧 `PYTHONPATH=. python3 work/_unused_1102.py` → work/_unused_1102.txt（行頭 R 以外が未使用）。単語タイムスタンプは `/workspace/wvenv/bin/python work/tmp1211/wwm.py <wav> <開始> <終了>`（medium。長い区間だと途中が抜けることがあるので25秒程度に分けて回す。wav は mp4 から作るので t=0 はクリップ開始の2秒前。short.start = wav秒 − 2）。施策Eの検索語はショートの区間内で話している語か必ず確かめる。見出し帯（short.hook）は約20字以内、問いかけ（engagement.question）は2行に収まる約24字以内。未使用候補メモ: 仕事・お金向け 23vSB2fXjc8 約11755〜11830秒（質問読み上げから始まる）、EXUXJaPlKmE 1187〜1251（コンパクトシティが失敗する理由・住まい）、4vmH4mejnjI 3001〜3060（若者が旅行しなくなった経済的理由）。どちらでもない枠: Fydc3YFumow 9823〜9840（パエリアは元々ウサギ肉料理。短いので前後を足す必要）、2zED6c6zgx4 3892〜3945（飢饉の時代は何でも食べた。犬食の話を含むので要注意）

## 触ってはいけないところ

- 禁止プラン: _plan-kenko / _plan-kosodate / _plan-kigyo
- 政治禁止。「公式」「公認」禁止。偽エンゲージメント禁止。過去日時の publishAt 禁止
- Google からサインアウトしない・Cookie/プロファイルを消さない。セッション切れはユーザーに伝える
- /tmp は他 bot と衝突するので確認画像は work/ 内へ
- client_secret.json / token.json はコミットしない
