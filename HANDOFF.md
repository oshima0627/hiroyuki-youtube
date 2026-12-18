# HANDOFF
最終更新: 2026-12-18 14:40 JST（12/18 日次）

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

## 今回やったこと（2026-12-18 日次）— 完了

- status: 12/18 07:00 uwyr1EcWhPc（1,230）・12/18 12:00 aB1gVnTMz2A（880）は公開済み。12/16 18:30 の長尺 MbmP3CWIgIM も公開済み。予約済み長尺 YcAIRg5qe-0（12/21）、HXrNsZvFFXY（12/23）、PuRFKQjK4vQ（12/28）。12/19 の am/pm は未予約だったので作成
- 昇格判定（公開48h以上で1,700回超・未昇格）: **h7oXArlh5PM**（コンパクトシティは成立する？・12/15 12:00 公開・公開約74h・1,752回）が条件到達 → 昇格長尺を作成・予約
- 12/14週はお金枠・C① とも3本で上限なので、12/19 の2本とも**どちらでもない枠**
- **12/19 am（施策D）** recipes/shorts/2026-12-19-am.json → **-lyWtPW3Cko**「【ひろゆき】パリの人は2〜3日に1回しか風呂に入らない？それでも臭くならない湿度と汗の理由【切り抜き】」36.3秒（API: PT37S）、private→2026-12-18T22:00:00Z（12/19 07:00 JST）。9hfmiItOm8w クリップ7955〜8025 の 16.50〜52.80秒（元動画 約7971.5秒〜）。冒頭「パリの人は2、3日に1回しか風呂入らないとかシャワー浴びないとか普通ですよ」
- **12/19 pm（施策D/G 12:00）** recipes/shorts/2026-12-19-pm.json → **m3ruOZTYMPQ**「【ひろゆき】「感謝」という言葉は日本で生まれた？韓国へ逆輸入されカムサハムニダになったと言う理由【切り抜き】」40.6秒（API: PT41S）、private→2026-12-19T03:00:00Z（12/19 12:00 JST）。0YyAgmv5_Yc クリップ1305〜1375 の 11.70〜52.30秒（元動画 約1316.7秒〜）。冒頭「例えば感謝っていう言葉とかって、割と後の方に作られた言葉で…韓国に逆輸入されてるんですよね」
- ショート2本とも: 概要欄1行目は二択＋「あなたの反論をコメントで👇」、フルで見る→MbmP3CWIgIM（parent 2026-12-16-toushi）。サムネ: work/2026-12-19-am|pm/thumb.png（0.5秒目）で set_thumbnails --force → API 例外なし、差分 46.7／67.4（従来と同じ「差分が大きい」表示）。最後の板に問いかけ＋SERIES_LINE が入っているのをフレームで確認（work/tmp1219/am_end.png・pm_end.png）
- **12/30 昇格長尺（C③）** recipes/2026-12-30-compactcity.json → **sfYP9_gL5Fk**「【ひろゆき】コンパクトシティは本当に成立する？産業のない街が廃墟になる理由と、病院が減ると逆に高齢化が進む仕組み」9:19（API: PT9M20S）、private→2026-12-30T09:30:00Z（12/30 18:30 JST、12/28週の2本目＝上限）。EXUXJaPlKmE 3問の深掘り（冒頭 1255.2〜1258.9、1問目 1199.4〜1290.1、2問目 1332.0〜1436.0、3問目 1652.1〜1759.8）＋VOICEVOX解説＋終了画面余白20秒。サムネ（at=210秒）は API 設定・平均差分 1.0 で成功。昇格元ショート h7oXArlh5PM のフルで見るを iTaotdbfpfk→sfYP9_gL5Fk に更新済み（施策C②終了のため固定コメント・概要欄上部追記はなし）
- 台帳: 昇格の記録 1行、実験B 3行（am/pm/長尺）、施策D 1行（12:00）。施策C・施策E は記入なし

## 検証済みの事実（API / コマンド出力）

- YouTube Data API 確認（2026-12-18 実行）: -lyWtPW3Cko private→2026-12-18T22:00:00Z PT37S、m3ruOZTYMPQ private→2026-12-19T03:00:00Z PT41S、sfYP9_gL5Fk private→2026-12-30T09:30:00Z PT9M20S、すべて channel UCqK3KYqEeeJiAWr4nSryJYQ、タイトル・概要欄・タグに「公式」「公認」なし、概要欄1行目は二択。ショート2本のフルで見る→MbmP3CWIgIM、h7oXArlh5PM のフルで見る→sfYP9_gL5Fk を確認
- 出力音声の faster-whisper medium で冒頭を確認（am 0.00秒「パリの人は2,3日に1回しか風呂入らないとかシャワー浴びないとか」、pm 0.00秒「例えば感謝という言葉とかって 割と後の方に作られた言葉で」、長尺 0.52〜3.98秒「コンパクトシティじゃなくて廃墟になるんですよ」）。ショート末尾も small で確認済み

## 未検証

- 3本とも全編通し視聴はしていない（冒頭・末尾の音声とコマ・サムネ画像で確認）
- ショートの custom サムネが実際に表示に使われるか。pytest は未実行

## 次にやること

1. **夕方ルーチン 12/18（今日）**: uwyr1EcWhPc（am）・aB1gVnTMz2A（pm）の2本（問いかけ投稿・固定、関連動画）。**12/19 夕方は -lyWtPW3Cko・m3ruOZTYMPQ**
2. 12/19（土）日次: 12/20 の am（07:00）と pm（12:00、publishAt `2026-12-19T22:00:00Z` / `2026-12-20T03:00:00Z`）。12/14週はお金枠・C① 上限 → 12/20 公開分まではどちらでもない枠。フルで見るは直近公開の長尺 MbmP3CWIgIM（12/21 18:30 に YcAIRg5qe-0 が公開されたら、それ以降の日次は YcAIRg5qe-0 へ）。12/21週（12/21〜12/27 公開）は再びお金枠・C① を各2〜3本
3. 長尺の予定: YcAIRg5qe-0 12/21、HXrNsZvFFXY 12/23、PuRFKQjK4vQ 12/28、sfYP9_gL5Fk 12/30（12/28週も2本上限到達）。次の新しい昇格が出たら **2027-01-04(月) 18:30 JST**
4. 要確認（12/14 週次の続き）: clOPzNGFIQ8（12/9 18:00）が6回で止まりフィードに配信されていない。削除・再アップはしない。Studio を開く機会に「制限」欄を確認
5. 不要な private 動画 QN24TFpO6jk の削除はユーザー確認後
6. 題材探し: work/_kw.py "<正規表現>"、work/_peek.py <動画ID> <開始> <終了>、未使用一覧 work/_unused_1102.txt（行頭 R 無しが候補。12/14 時点のもの）。単語タイムスタンプは `/workspace/wvenv/bin/python work/tmp1211/wwm.py <wav> <開始> <終了>`

## 触ってはいけないところ

- 禁止プラン: _plan-kenko / _plan-kosodate / _plan-kigyo
- 政治禁止。「公式」「公認」禁止。偽エンゲージメント禁止。過去日時の publishAt 禁止
- Google からサインアウトしない・Cookie/プロファイルを消さない。セッション切れはユーザーに伝える
- /tmp は他 bot と衝突するので確認画像は work/ 内へ
- client_secret.json / token.json はコミットしない
