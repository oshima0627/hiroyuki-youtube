# HANDOFF
最終更新: 2026-12-02 15:00 JST（12/2 日次）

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
4. 長尺: `build_episode.py`（`"opening": "cold"`）→ `thumbnail.py`（thumb.at は連結後の秒。note 画面に当たらないよう parts.txt の part_* 区間を選ぶ）→ `upload_youtube.py work/<id> --schedule <UTC>` → `set_thumbnails.py --only <published.jsonのキー> --force`
5. ショートのフルで見る変更: `PYTHONPATH=. python3 work/_update_short_full.py <ショートID> <長尺ID>`

## 今回やったこと（2026-12-02 日次）— 完了

- git pull（変更なし）→ status（14:20 JST）: 12/2 07:00 O_tkKsflYRw 公開済、12/2 18:00 EjLtnUyJyck 予約済。12/3 の am/pm は0本だった。直近の長尺は wpmnSdP8VNQ（11/18）
- 昇格判定: 48h超で1,700回超の未昇格ショートなし（1,700回超は 653l90JxsV4・XnpPzG1ERco・qY_hj45hxC0・93NkdAOx0uo・84oRUIoiUoI でいずれも昇格済み）。最大は HYAvZDgu2mI 1,540回（次 CfPbeHlWoP8 1,470、6cq_CVu_sz8 1,446）。長尺は作らず（次の空き枠 12/4(金)18:30）
- 12/3 am recipes/shorts/2026-12-03-am.json → **-8kW5I15RWE**「【ひろゆき】睡眠時間は削れる？ショートスリーパーに後からはなれない理由【切り抜き】」40.4秒、private→2026-12-02T22:00Z。EXUXJaPlKmE クリップ7230〜7320 の 40.5〜80.9秒（元動画 約7270.5秒〜）。どちらでもない枠。crop [580,20,770]＋自動黒帯85px。施策E「睡眠時間・ショートスリーパー」。フルで見る→wpmnSdP8VNQ
- 12/3 pm recipes/shorts/2026-12-03-pm.json → **kvPx22y6iTw**「【ひろゆき】血圧・心拍数を下げるには？呼吸を遅くして体を動かさない「テンションを下げる」やり方【切り抜き】」36.0秒、private→2026-12-03T09:00Z（18:00 JST）。5wwIeF3KgbU クリップ8510〜8610 の 21.8〜57.75秒（元動画 約8531.8秒〜）。どちらでもない枠。crop [500,30,760]。施策E「血圧・心拍数」。フルで見る→wpmnSdP8VNQ
- 両方とも概要欄2行目に質問の補足（pm は「医療的な助言ではありません」も）を入れてからアップ
- docs/growth-ledger.md: 実験B 2行・施策D 1行（pm）・施策E 2行。C① なし（11/30週は上限）

## 検証済みの事実（API / コマンド出力）

- -8kW5I15RWE / kvPx22y6iTw: channel UCqK3KYqEeeJiAWr4nSryJYQ、private、publishAt 2026-12-02T22:00:00Z / 2026-12-03T09:00:00Z、概要欄1行目は二択の問いかけ、フルで見る→wpmnSdP8VNQ（videos.list で確認、処理中）
- 出力音声 faster-whisper small: am 冒頭「人間がじゃなんでそんな睡眠時間長いかっていうと」末尾「…後天的にショートスリーパーにはなれないんですよ」（元音声の medium では「なれないです」）。pm 冒頭「テンションを下げるっていうのが」末尾「血圧とか心拍数が下がるんですよ」。確認画像 work/tmp1203/e_am.png・e_pm.png（4秒ごと、スパチャカードは映っていない）

## 未検証

- 2本とも全編通し視聴はしていない（4秒ごとのコマと音声書き起こしで確認）
- pytest は box に pytest が無く未実行

## 次にやること

1. 夕方 12/2: O_tkKsflYRw（am）、jF5mNErtSEs（前日 pm）。EjLtnUyJyck（18:00）は 12/3 夕方
2. 夕方 12/3: -8kW5I15RWE（am）、EjLtnUyJyck（前日 pm）。kvPx22y6iTw（18:00）は 12/4 夕方
3. 12/3（木）日次: 12/4 の am と pm（施策E 適用）。11/30週は C①・仕事/お金枠とも3本で上限 → 12/6 公開分まで両方「どちらでもない枠」。12/7(月)公開分から新しい週
4. 昇格判定: HYAvZDgu2mI（12/2 時点 1,540回）、CfPbeHlWoP8（1,470）、6cq_CVu_sz8（1,446）、RrWmJK4_gIE（12/3 07:00 に48h）、jF5mNErtSEs（12/3 18:00）、O_tkKsflYRw（12/4 07:00）、EjLtnUyJyck（12/4 18:00）、-8kW5I15RWE（12/5 07:00）、kvPx22y6iTw（12/5 18:00）。12/4(金)18:30 枠は 12/3 日次で候補が出ても準備が厳しいので、その次は 12/7(月)
5. 不要な private 動画 QN24TFpO6jk の削除はユーザー確認後
6. 題材探し: work/_kw.py "<正規表現>"、work/_peek.py <動画ID> <開始> <終了>、未使用一覧 `PYTHONPATH=. python3 work/_unused_1102.py`。単語タイムスタンプは `/workspace/wvenv/bin/python work/tmp1108/ww.py <wav> <開始> <終了>`（wav は mp4 から作るので t=0 はクリップ開始の2秒前。short.start = wav秒 − 2）。medium 版 work/tmp1203/wwm.py。未使用候補メモ（どちらでもない枠向け）: EXUXJaPlKmE 約5859〜5960秒（他人の目を気にしないには海外旅行。答えが長い・-8kW5I15RWE と同じ元動画なので間を空ける）、4vmH4mejnjI 約7842〜7880秒（エビアン市は水道水がエビアン。答えだけだと約30秒で短い）、pUsi5NQQgrA 約7112〜7188秒（ほとんどの人は何も成し遂げず死ぬ、50年後誰も覚えていない。76秒で長い）、0ojMhUyiHB4 約1712〜1761秒（30歳で高校の勉強を学び直すなら独学と高卒認定。約45秒）、5wwIeF3KgbU 約8590〜8640秒（kvPx22y6iTw の続き・瞑想、同じ疑問なので使わない）。仕事・お金向け: 23vSB2fXjc8 約11770〜11799秒、HJlwMtixqAA 約4966〜5003秒、2zED6c6zgx4 約6967〜7015秒、9hfmiItOm8w 約2013〜2048秒、N1Rylk50gpw 約5305〜5361秒（面接が苦手→話すコツを身につけるのを諦めて得意を伸ばす。56秒で長い）

## 触ってはいけないところ

- 禁止プラン: _plan-kenko / _plan-kosodate / _plan-kigyo
- 政治禁止。「公式」「公認」禁止。偽エンゲージメント禁止。過去日時の publishAt 禁止
- Google からサインアウトしない・Cookie/プロファイルを消さない。セッション切れはユーザーに伝える
- /tmp は他 bot と衝突するので確認画像は work/ 内へ
- client_secret.json / token.json はコミットしない
