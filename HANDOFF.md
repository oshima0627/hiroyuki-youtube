# HANDOFF
最終更新: 2026-12-12 14:50 JST（12/12 日次）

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

## 今回やったこと（2026-12-12 日次）— 完了

- status（14:2x JST）: 予約済み s7jetx0rucU（12/12 18:00）、iTaotdbfpfk（12/14 18:30）、MbmP3CWIgIM（12/16 18:30）。12/13 の am/pm が未予約だったので作成
- 昇格判定: 48h超で未昇格の最大は IHl0MgVtNEk 1,695回（12/10 07:00公開、14:4x JST に API で再確認）→ 1,700回超なし＝昇格なし・長尺なし（12/14週は上限）。od6jyrpQh-8 1,480 は 12/12 18:00 に48h
- **12/13 am** recipes/shorts/2026-12-13-am.json → **BOdrITmnvLg**「【ひろゆき】ウナギの養殖は完全養殖じゃない？天然の赤ちゃんが減ると養殖もダメな理由【切り抜き】」36.1秒、private→2026-12-12T22:00Z（12/13 07:00 JST）。jPOui7xHeOw クリップ7130〜7215（新規取得）の 29.4〜65.5秒（元動画 約7159.4秒〜）。冒頭「ウナギの養殖って言っても完全養殖やってないんですよ」。どちらでもない枠。施策E「ウナギ・完全養殖」
- **12/13 pm** recipes/shorts/2026-12-13-pm.json → **hUV20o061FQ**「【ひろゆき】呪いは思い込み？呪われた人に被害が出るのは事実だと言う理由【切り抜き】」40.1秒、private→2026-12-13T09:00Z（18:00 JST）。2pnqE4CFFNU クリップ760〜830（新規取得、1回再試行で成功）の 13.8〜53.9秒（元動画 約773.8秒〜）。冒頭「呪われたせいであの人ビジネス失敗した…これ事実なんですよ」。どちらでもない枠。施策E「呪い・思い込み」（「祟り」は whisper で「語り」と割れたので不使用。問いかけも祟りを外して作り直し）。元動画タイトルが「ロシア、NATOと戦争するってよ…」なので概要欄の【元動画】行に戦争の語が出る（12/7 pm k6cQ9IX050Q と同じ元動画・同じ扱い。中身は政治ではない）
- フルで見る→2本とも HbXbz_dTbYU（直近公開長尺）。サムネ: work/2026-12-13-am|pm/thumb.png（0.5秒目）で set_thumbnails --force → API 例外なし、照合は差分 76.4/79.2 で「差分が大きい」（縦長→16:9 のため。従来と同じ）
- docs/growth-ledger.md: 実験B 2行、施策D 1行、施策E 2行（施策C・昇格は該当なし）。12/7週（〜12/13公開分）の確定: お金枠2本、C①3本、長尺2本
- 不採用メモ: 5wwIeF3KgbU 7464〜7546（熊よけ鈴は逆効果説。80秒あり35〜42秒に切れない・安全情報で「説」）、HJlwMtixqAA 3856〜（りんごは自ら農薬を作る。質問が政党の無農薬政策）、_o8W_QKNHEo 419〜（完璧の語源。特定の人の見た目評価の話）、23vSB2fXjc8 2838〜（冷凍食品の添加物。本人が出た CM の PR）、2pnqE4CFFNU 686〜（祟りがあると思う人は本当に病気になる。35〜42秒に収まらず今回は後半を使用。前半は使用済みに近いので使うなら長尺向け）

## 検証済みの事実（API / コマンド出力）

- work/tmp1213/verify.py（14:4x JST）: BOdrITmnvLg private→2026-12-12T22:00Z PT37S、hUV20o061FQ private→2026-12-13T09:00Z PT41S、channel UCqK3KYqEeeJiAWr4nSryJYQ、概要欄1行目は二択の問いかけ、フルで見る→HbXbz_dTbYU、タイトルに「公式」「公認」なし
- 出力音声は元クリップ wav と相互相関で位置一致（am 出力0秒=wav31.4 r=1.0、pm 出力0秒=wav15.8 r=0.93）。単語タイムスタンプ（medium）: 実行出力のみ（work/tmp1213/w_am.txt・w_pm.txt は一部区間が欠けた初回分）
- 確認画像: work/tmp1213/sheet_am.png・sheet_pm.png・pm_end.png（0秒目の見出し帯と最後の板、施策F の1行あり）

## 未検証

- 2本とも全編通し視聴はしていない（コマと音声で確認）
- pm の「祟り」の語（字幕と whisper で割れる。タイトル・タグには不使用）
- ショートの custom サムネが実際に表示に使われるか
- pytest は box に pytest が無く未実行

## 次にやること

1. 夕方 12/12: acBvS2c-hSo（am）、hRX1nTfupW0（前日 pm）。s7jetx0rucU（18:00）は 12/13 夕方
2. 夕方 12/13: BOdrITmnvLg（am）、s7jetx0rucU（前日 pm）。hUV20o061FQ（18:00）は 12/14 夕方
3. 12/13（日）日次: 12/14 の am と pm。12/14週はお金枠・C① とも0本から数え直し（各2〜3本、上限3）。長尺は上限（iTaotdbfpfk・MbmP3CWIgIM）なので作らない
4. 昇格判定: IHl0MgVtNEk（1,695・境界）、od6jyrpQh-8（12/12 18:00 に48h）、twhVTvCwR50（12/13 07:00）、hRX1nTfupW0（12/13 18:00）、acBvS2c-hSo（12/14 07:00、12/12 1,678）。1,700回超えが出たら 12/14週は上限なので次の空き枠＝12/18(金) 18:30 以降（台帳に記録）
5. 不要な private 動画 QN24TFpO6jk の削除はユーザー確認後
6. 題材探し: work/_kw.py "<正規表現>"、work/_peek.py <動画ID> <開始> <終了>、未使用一覧 `PYTHONPATH=. python3 work/_unused_1102.py` → work/_unused_1102.txt（行頭 R 以外が未使用）。単語タイムスタンプは `/workspace/wvenv/bin/python work/tmp1211/wwm.py <wav> <開始> <終了>`（medium。長い区間だと途中が抜けることがあるので25秒程度に分けて回す。wav は mp4 から作るので t=0 はクリップ開始の2秒前。short.start = wav秒 − 2）。施策Eの検索語はショートの区間内で話している語か必ず確かめる。見出し帯（short.hook）は約20字以内、問いかけ（engagement.question）は2行に収まる約24字以内。未使用候補メモ: 仕事・お金向け 23vSB2fXjc8 約11755〜11830秒（質問読み上げから始まる）、EXUXJaPlKmE 1187〜1251（コンパクトシティが失敗する理由・住まい）、4vmH4mejnjI 3001〜3060（若者が旅行しなくなった経済的理由）。どちらでもない枠: Fydc3YFumow 9823〜9840（パエリアは元々ウサギ肉料理。短いので前後を足す必要）、2zED6c6zgx4 3892〜3945（飢饉の時代は何でも食べた。犬食の話を含むので要注意）

## 触ってはいけないところ

- 禁止プラン: _plan-kenko / _plan-kosodate / _plan-kigyo
- 政治禁止。「公式」「公認」禁止。偽エンゲージメント禁止。過去日時の publishAt 禁止
- Google からサインアウトしない・Cookie/プロファイルを消さない。セッション切れはユーザーに伝える
- /tmp は他 bot と衝突するので確認画像は work/ 内へ
- client_secret.json / token.json はコミットしない
