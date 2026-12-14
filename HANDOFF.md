# HANDOFF
最終更新: 2026-12-14 14:55 JST（12/14 日次）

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

## 今回やったこと（2026-12-14 日次）— 完了

- status: 予約済み iTaotdbfpfk（12/14 18:30）、2I6uSsVNa2M（12/14 18:00）、MbmP3CWIgIM（12/16 18:30）。12/15 の am/pm は未予約だったので作成
- 昇格判定（公開48h以上で1,700回超）: acBvS2c-hSo（1,764回）と IHl0MgVtNEk（1,701回）が今日初めて超え → 台帳「昇格の記録」に1行ずつ。12/14週は長尺上限なので 12/21(月) 18:30 と 12/23(水) 18:30 に長尺を作成
- **12/15 am（C①・施策D）** recipes/shorts/2026-12-15-am.json → **fg7Xu5xYHRg**「【ひろゆき】子育ては男女どっちも当たり前？海外経験のある男性は育児を手伝う率が高いと言う理由【切り抜き】」39.7秒、private→2026-12-14T22:00Z（12/15 07:00 JST）。2zED6c6zgx4 クリップ2590〜2665 の 19.7〜59.4秒（元動画 約2609.5秒〜）。冒頭「海外経験のある男性の方が子育て手伝う率は高くなります」
- **12/15 pm（お金・住まい枠・施策G 12:00）** recipes/shorts/2026-12-15-pm.json → **h7oXArlh5PM**「【ひろゆき】コンパクトシティは成立する？成立していない例が多く、国道沿いの町は廃墟になると言う理由【切り抜き】」36.7秒、private→2026-12-15T03:00Z（12/15 12:00 JST）。EXUXJaPlKmE クリップ1195〜1275 の 27.0〜63.7秒（元動画 約1222.3秒〜）。冒頭「これでじゃあ社会が成立するのかと言うと、成立してない例のが多いんですよね」。クリップを中途で切っているので末尾は「廃墟になるんですよ」で終わる
- 2本とも: 概要欄1行目は API で二択に差し替え、フルで見る→iTaotdbfpfk（parent 2026-12-14-alcohol）。サムネ: work/2026-12-15-am|pm/thumb.png（0.5秒目）で set_thumbnails --force → API 例外なし、差分 84.4/71.9（縦長→16:9 のため従来と同じ）。SERIES_LINE（施策F）が最後の板に入っているのをコンタクトシートで確認
- **長尺（昇格）** recipes/2026-12-21-uranai.json → **YcAIRg5qe-0**（占い・誕生日の性格診断は当たる？…、3問・5:57、12/21 18:30 JST＝2026-12-21T09:30Z）。冒頭「あなた嘘嫌いですよね、と言うと大体の人はそうなる」（g2N-OcbplbA 約4315秒）。サムネ at=85、API 設定済み（差分 1.1）。acBvS2c-hSo のフルで見る→YcAIRg5qe-0
- **長尺（昇格）** recipes/2026-12-23-jishin.json → **HXrNsZvFFXY**（自信満々な人と正しい人、人はどっちについていく？…、3問・8:13、12/23 18:30 JST＝2026-12-23T09:30Z）。冒頭「実は人ってあの正しい人についてくわけじゃなくて、自信を持ってる人についてくんすよ」（5wwIeF3KgbU 約9638秒）。サムネ at=50、API 設定済み。IHl0MgVtNEk のフルで見る→HXrNsZvFFXY
- 台帳: 昇格2行、実験B 4行、施策C 3行（C①1・C③2）、施策D 1行。施策E は記入しない
- 12/14週: C① 2本（OxR1j_BFvgY・fg7Xu5xYHRg）、お金枠 2本（2I6uSsVNa2M・h7oXArlh5PM）、長尺 2本（上限）。12/21週の長尺は YcAIRg5qe-0・HXrNsZvFFXY で2本＝上限

## 検証済みの事実（API / コマンド出力）

- work/tmp1215/verify.py（2026-12-14 実行）: fg7Xu5xYHRg private→2026-12-14T22:00Z、h7oXArlh5PM private→2026-12-15T03:00Z、YcAIRg5qe-0 private→2026-12-21T09:30Z、HXrNsZvFFXY private→2026-12-23T09:30Z、全て channel UCqK3KYqEeeJiAWr4nSryJYQ、タイトルに「公式」「公認」なし、acBvS2c-hSo→YcAIRg5qe-0・IHl0MgVtNEk→HXrNsZvFFXY のフルで見る変更を確認
- 出力音声の whisper medium で冒頭を確認（am 0.00秒「海外経験のある男性の方が子育て手伝う」、pm 0.00秒「これでじゃあ社会が成立するのか…」、uranai 0秒「じゃあ あなた嘘嫌いですよね…」、jishin 0秒「実は人って…自信を持っている人についていくんです」）。確認画像 work/tmp1215/sheet_am.png・sheet_pm.png・long1.png・jall.png

## 未検証

- ショート2本・長尺2本とも全編通し視聴はしていない（コマと音声で確認）
- HXrNsZvFFXY の duration は再確認で PT8M14S（処理済み）
- 長尺2本の冒頭の呼びかけ帯・終盤の呼びかけは build_episode の自動挿入を信頼（コマで全て見てはいない）
- ショートの custom サムネが実際に表示に使われるか。pytest は未実行

## 次にやること

1. **夕方ルーチン 12/14（今日）**: OxR1j_BFvgY（12/14 am）と hUV20o061FQ（12/13 18:00 pm の繰り越し）。2I6uSsVNa2M（12/14 18:00）は 12/15 夕方。**12/15 夕方は 2I6uSsVNa2M・fg7Xu5xYHRg（am）・h7oXArlh5PM（pm 12:00）の3本**（問いかけ投稿・固定、関連動画）
2. 12/15（火）日次: 12/16 の am（07:00）と pm（12:00、publishAt `2026-12-15T22:00:00Z` / `2026-12-16T03:00:00Z`）。12/14週のお金枠・C① は各2本（上限3）
3. 長尺は 12/14週・12/21週とも上限（iTaotdbfpfk 12/14、MbmP3CWIgIM 12/16、YcAIRg5qe-0 12/21、HXrNsZvFFXY 12/23）。新しい昇格が出ても 12/28(月) 18:30 以降
4. 昇格判定: 48h超で未昇格のショートの再生を status で確認（od6jyrpQh-8、twhVTvCwR50、hRX1nTfupW0 など）
5. 要確認（12/14 週次の続き）: clOPzNGFIQ8（12/9 18:00）が4回で止まりフィードに配信されていない。削除・再アップはしない。Studio を開く機会に「制限」欄を確認
6. 不要な private 動画 QN24TFpO6jk の削除はユーザー確認後
7. 題材探し: work/_kw.py "<正規表現>"、work/_peek.py <動画ID> <開始> <終了>、未使用一覧 `PYTHONPATH=. python3 work/_unused_1102.py` → work/_unused_1102.txt（行頭 R 以外が未使用）。単語タイムスタンプは `/workspace/wvenv/bin/python work/tmp1211/wwm.py <wav> <開始> <終了>`（medium、25秒程度に分ける。wav は区間 mp4 から作ると t=0 はクリップ開始の2秒前。short.start = wav秒 − 2。長尺の区間ファイルも同じで、ファイル名は int(start)-int(end) なので端数違いで再取得されない点に注意）。未使用候補メモ: 仕事・お金向け 23vSB2fXjc8 約11755〜11830秒、4vmH4mejnjI 3001〜3060（若者が旅行しなくなった経済的理由）。どちらでもない枠: Fydc3YFumow 9823〜9840（パエリアはウサギ肉料理）、2zED6c6zgx4 3892〜3945（犬食の話を含むので要注意）。EXUXJaPlKmE 1187〜1195 の質問読み上げ部分はコンパクトシティ回で未使用（長尺化するなら）

## 触ってはいけないところ

- 禁止プラン: _plan-kenko / _plan-kosodate / _plan-kigyo
- 政治禁止。「公式」「公認」禁止。偽エンゲージメント禁止。過去日時の publishAt 禁止
- Google からサインアウトしない・Cookie/プロファイルを消さない。セッション切れはユーザーに伝える
- /tmp は他 bot と衝突するので確認画像は work/ 内へ
- client_secret.json / token.json はコミットしない
