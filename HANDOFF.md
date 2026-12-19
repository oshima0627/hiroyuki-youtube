# HANDOFF
最終更新: 2026-12-19 14:50 JST（12/19 日次）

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

## 今回やったこと（2026-12-19 日次）— 完了

- status: 12/19 07:00 -lyWtPW3Cko・12/19 12:00 m3ruOZTYMPQ は公開済み。予約済み長尺 YcAIRg5qe-0（12/21）、HXrNsZvFFXY（12/23）、PuRFKQjK4vQ（12/28）、sfYP9_gL5Fk（12/30）。12/20 の am/pm は未予約だったので作成
- 昇格判定（公開48h以上で1,700回超・未昇格）: なし（1,700回超のショートはすべて昇格済み。直近未昇格の最大は uwyr1EcWhPc 1,384回・RWZww1N8TV8 1,382回）→ 長尺なし
- 12/14週はお金枠・C① とも3本で上限なので、12/20 の2本とも**どちらでもない枠**（12/14週の最終日）
- **12/20 am（施策D）** recipes/shorts/2026-12-20-am.json → **JIeZRhcNWX8**「【ひろゆき】若返り医療やアンチエイジングは可能？寿命が伸びる医療行為は「今んとこない」と言う理由【切り抜き】」39.7秒、private→2026-12-19T22:00:00Z（12/20 07:00 JST）。0YyAgmv5_Yc クリップ5155〜5220 の 13.80〜53.50秒（元動画 約5168.8秒〜）。冒頭「残念ながら寿命が伸びる手術だったり医療行為というのは今んとこ僕が知る限りないですね」
- **12/20 pm（施策D/G 12:00）** recipes/shorts/2026-12-20-pm.json → **GifmAtQbNlQ**「【ひろゆき】周りと好みが違うのは損？大衆が見ないものを見るから「情報量の格差」で得する理由【切り抜き】」38.9秒、private→2026-12-20T03:00:00Z（12/20 12:00 JST）。EXUXJaPlKmE クリップ6675〜6745 の 13.60〜52.50秒（元動画 約6688.6秒〜、short.crop=[660,40,650], cover=0）。冒頭「僕、周りと好みが違うのでだいぶ得したなと思ってます」
- ショート2本とも: 概要欄1行目は二択＋「あなたの反論をコメントで👇」、フルで見る→MbmP3CWIgIM（parent 2026-12-16-toushi）。最後の板に問いかけ＋SERIES_LINE が入っているのをフレームで確認（work/tmp1219/am_end.jpg・pm_end.jpg）。サムネは 0.5秒目画像で set_thumbnails --force を試行済み
- 台帳: 実験B 2行（am/pm）、施策D 1行（12:00）。施策C・施策E・昇格は記入なし

## 検証済みの事実（API / コマンド出力）

- YouTube Data API 確認（2026-12-19 実行）: JIeZRhcNWX8 private→2026-12-19T22:00:00Z、GifmAtQbNlQ private→2026-12-20T03:00:00Z、channel UCqK3KYqEeeJiAWr4nSryJYQ、タイトル・概要欄・タグに「公式」「公認」なし、フルで見る→MbmP3CWIgIM
- 出力音声の faster-whisper medium で冒頭・末尾を確認（am 0.00秒「残念ながら寿命が伸びる手術だったり医療行為というのは」〜39.28秒「ないです」、pm 0.00秒「好みが違うのでだいぶ得したなと思ってます」〜38.52秒「日本のドラマあんまり元々見ないんですよ」）。コンタクトシートで顔位置・スパチャ除外・最後の問いかけ＋SERIES_LINE を確認済み

## 未検証

- 2本とも全編通し視聴はしていない（冒頭・末尾の音声とコンタクトシート・末尾フレームで確認）

## 次にやること

1. **夕方ルーチン 12/19（今日）**: -lyWtPW3Cko（am）・m3ruOZTYMPQ（pm）の2本（問いかけ投稿・固定、関連動画）。**12/20 夕方は JIeZRhcNWX8・GifmAtQbNlQ**
2. 12/20（日）日次: 12/21 の am（07:00）と pm（12:00、publishAt `2026-12-20T22:00:00Z` / `2026-12-21T03:00:00Z`）。**12/21週（12/21〜12/27 公開）は再びお金枠・C① を各2〜3本**。フルで見るは 12/21 18:30 に YcAIRg5qe-0 が公開されるまでは直近公開の長尺 MbmP3CWIgIM（公開後の日次からは YcAIRg5qe-0 へ）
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
