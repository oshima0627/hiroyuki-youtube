# HANDOFF
最終更新: 2026-12-15 15:00 JST（12/15 日次）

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

## 今回やったこと（2026-12-15 日次）— 完了

- status: 予約済み MbmP3CWIgIM（12/16 18:30）、YcAIRg5qe-0（12/21）、HXrNsZvFFXY（12/23）。12/16 の am/pm は未予約だったので作成
- 昇格判定（公開48h以上で1,700回超）: twhVTvCwR50（12/11 07:00、1,707回）が今日初めて超え → 台帳「昇格の記録」に1行。12/14週・12/21週は長尺上限なので 12/28(月) 18:30 に長尺を作成
- **12/16 am（仕事・お金枠・施策D）** recipes/shorts/2026-12-16-am.json → **RWZww1N8TV8**「【ひろゆき】ブルーカラーへの転職はあり？未経験でエンジニアを目指すより職人の方が食いっぱぐれが少ないと言う理由【切り抜き】」38.9秒、private→2026-12-15T22:00Z（12/16 07:00 JST）。23vSB2fXjc8 クリップ7170〜7245 の 26.7〜65.6秒（元動画 約7196.7秒〜）。冒頭「一人親方っていうのは基本的に食いっぱぐれないよね」
- **12/16 pm（C①・施策G 12:00）** recipes/shorts/2026-12-16-pm.json → **oGM5FiFFAbQ**「【ひろゆき】子供の習い事・体験学習は必要？お金を払うより親が一緒にいた方がいいと言う理由【切り抜き】」37.1秒、private→2026-12-16T03:00Z（12/16 12:00 JST）。2pnqE4CFFNU クリップ6470〜6540 の 22.65〜59.7秒（元動画 約6492.6秒〜）。冒頭「その体験学習とやらが本当に役に立たない可能性もある」
- 2本とも: 概要欄1行目は API で二択に差し替え、フルで見る→MbmP3CWIgIM（parent 2026-12-16-toushi＝当日 18:30 の長尺。12/9 と同じ扱い）。サムネ: work/2026-12-16-am|pm/thumb.png（0.5秒目）で set_thumbnails --force → API 例外なし、差分 83.6 前後（縦長→16:9 のため従来と同じ）。SERIES_LINE（施策F）と最後の問いかけが最後の板に入っているのをコンタクトシートで確認
- **長尺（昇格）** recipes/2026-12-28-gengo.json → **PuRFKQjK4vQ**（使う言語で性格は変わる？英語と日本語で返事が違う理由と、暖かい地域の人ほど温厚になる理由、3問・11:34、12/28 18:30 JST＝2026-12-28T09:30Z）。冒頭「使う言語によって人は性格が変わるんですよ」（0YyAgmv5_Yc 約7680.6秒）。1問目・2問目 0YyAgmv5_Yc 7641.6〜7850.8、3問目 9hfmiItOm8w 3278.1〜3395.4＋3488.6〜3536.55。サムネ at=60、API 設定済み（差分 1.1）。概要欄1行目は二択に差し替え。twhVTvCwR50 のフルで見る→PuRFKQjK4vQ
- 区間ファイルの注意（今回の実測）: fetch_clips の区間 mp4 は先頭位置が 0.3〜0.4 秒ぶれることがある。build_episode は常に pad=2 秒目から切るので、start の端数を直しても同じファイル名なら効かない。直すときは自分が作った区間ファイルを消して取り直す（今回 Q1/Q2/Q3 で実施）
- 台帳: 昇格1行、実験B 3行、施策C 2行（C①1・C③1）、施策D 1行（12:00）。施策E は記入しない
- 12/14週: C① 3本（OxR1j_BFvgY・fg7Xu5xYHRg・oGM5FiFFAbQ）＝上限、お金・仕事枠 3本（2I6uSsVNa2M・h7oXArlh5PM・RWZww1N8TV8）＝上限。**12/17〜12/20 公開分はどちらでもない枠にする**。長尺は 12/14週2本・12/21週2本（上限）、12/28週1本目が PuRFKQjK4vQ

## 検証済みの事実（API / コマンド出力）

- work/tmp1216/verify.py（2026-12-15 実行）: RWZww1N8TV8 private→2026-12-15T22:00Z PT39S、oGM5FiFFAbQ private→2026-12-16T03:00Z PT38S、PuRFKQjK4vQ private→2026-12-28T09:30Z PT11M34S、全て channel UCqK3KYqEeeJiAWr4nSryJYQ、タイトルに「公式」「公認」なし。ショート2本のフルで見る→MbmP3CWIgIM、twhVTvCwR50 のフルで見る→PuRFKQjK4vQ を確認
- 出力音声の whisper medium で冒頭を確認（am 0.00秒「一人親方っていうのは…」、pm 冒頭「その体験学習とやらが…」、長尺 0秒「使う言語によって人は性格が変わるんですよ」）。確認画像 work/tmp1216/sheet_am.png・sheet_pm.png・long1.png・top.png

## 未検証

- ショート2本・長尺とも全編通し視聴はしていない（コマと音声の区切りで確認）
- 長尺の冒頭の呼びかけ帯・終盤の呼びかけは build_episode の自動挿入とコマ数枚で確認（33秒に帯、660秒にまとめ、685秒に終了画面板）
- ショートの custom サムネが実際に表示に使われるか。pytest は未実行

## 次にやること

1. **夕方ルーチン 12/15（今日）**: 2I6uSsVNa2M（12/14 18:00）・fg7Xu5xYHRg（12/15 am）・h7oXArlh5PM（12/15 pm 12:00）の3本。**12/16 夕方は RWZww1N8TV8（am）・oGM5FiFFAbQ（pm）の2本**（問いかけ投稿・固定、関連動画）。twhVTvCwR50→PuRFKQjK4vQ の関連動画設定も夕方ルーチンで
2. 12/16（水）日次: 12/17 の am（07:00）と pm（12:00、publishAt `2026-12-16T22:00:00Z` / `2026-12-17T03:00:00Z`）。12/14週のお金枠・C① は各3本で上限 → どちらでもない枠。フルで見るは前日 12/16 の長尺 MbmP3CWIgIM（parent 2026-12-16-toushi）
3. 長尺の予定: MbmP3CWIgIM 12/16、YcAIRg5qe-0 12/21、HXrNsZvFFXY 12/23、PuRFKQjK4vQ 12/28。新しい昇格が出たら 12/30(水) 18:30（12/28週2本目＝上限）、その次は 1/4(月)
4. 昇格判定: 48h超で未昇格の上位は rrAV3aHjRgk 1,652、-TBJRmPESpg 1,649、W3Dv_a5ge30 1,648、hRX1nTfupW0 1,605、OxR1j_BFvgY（12/16 07:00 に48h）など
5. 要確認（12/14 週次の続き）: clOPzNGFIQ8（12/9 18:00）が6回で止まりフィードに配信されていない。削除・再アップはしない。Studio を開く機会に「制限」欄を確認
6. 不要な private 動画 QN24TFpO6jk の削除はユーザー確認後
7. 題材探し: work/_kw.py "<正規表現>"、work/_peek.py <動画ID> <開始> <終了>、未使用一覧 `PYTHONPATH=. python3 work/_unused_1102.py`。単語タイムスタンプは `/workspace/wvenv/bin/python work/tmp1211/wwm.py <wav> <開始> <終了>`（medium、25秒程度に分ける。wav は区間 mp4 から作ると t=0 はクリップ開始の2秒前。short.start = wav秒 − 2）。未使用候補メモ（今回見て使わなかったもの）: 9hfmiItOm8w 2020〜2048（年収750万で買える家は値下がりする・28秒で短い）、2zED6c6zgx4 6402〜6434（車が故障したら直すか買い替えか・32秒）、5wwIeF3KgbU 5101〜5153（お金の不安は年間コストを確認・株の配当の話を含むので注意）、23vSB2fXjc8 11755〜11798（35年ローンでマイホーム・冒頭が質問の読み上げ）。どちらでもない枠: Fydc3YFumow 9823〜9840（パエリアはウサギ肉料理）

## 触ってはいけないところ

- 禁止プラン: _plan-kenko / _plan-kosodate / _plan-kigyo
- 政治禁止。「公式」「公認」禁止。偽エンゲージメント禁止。過去日時の publishAt 禁止
- Google からサインアウトしない・Cookie/プロファイルを消さない。セッション切れはユーザーに伝える
- /tmp は他 bot と衝突するので確認画像は work/ 内へ
- client_secret.json / token.json はコミットしない
