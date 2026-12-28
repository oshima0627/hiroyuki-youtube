# HANDOFF
最終更新: 2026-12-28 日次

## デザイン刷新: 案B（シネマティック・グラスモーフィズム型）2026-12-26

大島さんの決定（2026-12-26 12:01 JST）。**次回以降に新しく生成する動画から自動で適用**される（`build_short.py` / `build_episode.py` が直接使う）。既存の投稿済み・予約済み動画は作り直さない。

- ショート 9:16（`scripts/build_short.py` + `scripts/glass.py` + `scripts/captions.py`）
  - 上下の大きな黒帯をやめ、切り出した映像の周りをぼかした背景で画面全体を使う。上に極細の3分割進捗バー（経過ぶんが赤）。
  - フックは上部の半透明ガラスカード（赤い点＋「ひろゆき切り抜き＋解説」）。0秒フックの文言はレシピのまま。
  - 話に同期した字幕をガラスカードで表示。文言と時刻は YouTube 自動字幕（`work/<動画ID>/subs.json`）から作る。自動字幕が無いときだけ whisper（`HIROYUKI_CAPTIONS_WHISPER=1` で併用可）。字幕が作れなくてもビルドは止めない。
  - 「長尺の解説動画は概要欄から」、終盤の問いかけ＋「ひろゆきの一問一答を毎日投稿しています」、「本人のチャンネルではありません」は Shorts の安全帯（x 48〜876、y 156〜1584）の内側に置く。
  - 左端にしか色が無い暗いスパチャカードを検出して、その上で切り出す（従来は見落とすことがあった）。
- 長尺 16:9（`scripts/build_episode.py` + `scripts/design_b_long.py`）
  - 上に半透明ガラスのバー。左にチャンネル表記、右に極細のチャプター進捗（いまの場面の点だけ赤）。
  - 場面の見出しは冒頭だけ大きなガラスカード、その後は細いガラスバー。
  - 解説板・まとめ・終了の問いは、直前の本編をぼかした背景にガラスカードで表示。
- レシピの形式は変わらない。施策H（22〜30秒、最大32秒）もそのまま。ショート1本のレンダリングは約50〜60秒。
- サンプル: `/workspace/hiroyuki-plan-b-samples/`（contact_sheet.png ほか）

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

## 今回やったこと（2026-12-28 日次）— 完了

- 昇格判定（公開48h以上で1,700回超・未昇格）: 新しい候補なし → 新規長尺なし（12/28・12/30 の長尺は予約済み＝12/28週は上限2本。次の枠は 2027-01-04(月) 18:30 JST）
- **12/29 am（仕事枠＝採用と見た目）** recipes/shorts/2026-12-29-am.json → **rBhSJZcYO18**「大企業に美男美女が多いのはなぜ？」27.1秒、private→2026-12-28T22:00:00Z。g2N-OcbplbA クリップ 7090〜7145、short.start=16.7 / end=43.75（元動画 約7106.7秒〜）。顔が左に寄る場面があるため short.crop=[470,0,800]。字幕は short.captions で手直し
- **12/29 pm（お金/買い物枠＝ブラックフライデー）** recipes/shorts/2026-12-29-pm.json → **-3JjKH_eJeo**「ブラックフライデーは何を買うべき？」28.3秒、private→2026-12-29T03:00:00Z。ISHh67atXTI クリップ 8555〜8610、short.start=9.95 / end=38.2（元動画 約8565.0秒〜）。字幕は short.captions で手直し
- 2本ともフルで見る→PuRFKQjK4vQ（parent 2026-12-28-gengo）
- **注意（枠の本数）**: 12/28週のお金/仕事枠は、12/28 pm の1本に今回の am（仕事）と pm（お金）を足して3本。指示は「今回は最大1本まで足してよい」だったので1本多い。2本とも予約済みで、削除・差し替えはしていない
- 見送り: M7KWrHANxHs 約6108秒「予約が埋まってるんだったら雑談しなくていい」（ネイリストの雑談）は、冒頭から約8秒間、黄色いコメント欄が口元に重なるため使わなかった
- 最初の候補出しは work/tmp1228/unused.py（work/_unused_1102.txt から今の使用済み区間を除く）と work/tmp1228/scan.py（字幕の言い回し検索）

## 前回（2026-12-27 日次）— 完了

- 昇格判定（公開48h以上で1,700回超・未昇格）: 新しい候補なし → 新規長尺なし（12/28・12/30 の長尺は予約済み＝12/28週は上限2本）
- **12/28 am（C①結婚観、12/28週1本目）** recipes/shorts/2026-12-28-am.json → **RkRQq096cVs**「結婚する意味はある？」25.0秒、private→2026-12-27T22:00:00Z。short.crop=[600,60,800]（y0=0 だと字幕が口元にかかるため下げた）
- **12/28 pm（お金/不動産枠、12/28週1本目）** recipes/shorts/2026-12-28-pm.json → **uU_lhIY7Zvk**「不動産投資は庶民でもできる？」22.8秒、private→2026-12-28T03:00:00Z。short.crop=[760,0,720]
- 2本ともフルで見る→PuRFKQjK4vQ（parent 2026-12-28-gengo。12/28 18:30 の公開まではリンク先が非公開）
- 題材探しは work/tmp1227/cand.py '<検索語の正規表現>' <件数>（使用済みの区間を除いて字幕から候補を出す）
- フィード未配信: 12/19 07:00 -lyWtPW3Cko 〜 12/26 12:00 xoa6KRc130U の16本が 12/27 午後の API で 3〜38回のまま（継続中）

## 前回（2026-12-26 日次）

- 昇格判定（公開48h以上で1,700回超・未昇格）: 新しい候補なし → 新規長尺なし（12/28・12/30 の長尺は予約済み）
- **12/27 am（どちらでもない枠）** recipes/shorts/2026-12-27-am.json → **wmeJFgc2T7c**「大学の専攻は心理学がおすすめ？」24.7秒、private→2026-12-26T22:00:00Z。short.crop=[660,0,754]
- **12/27 pm（どちらでもない枠）** recipes/shorts/2026-12-27-pm.json → **x7xvGkmaDEY**「食料・水の備蓄は何年分必要？」26.4秒、private→2026-12-27T03:00:00Z。short.crop=[680,0,770]
- 案B デザインを初めて本番の動画に適用。2本ともフルで見る→HXrNsZvFFXY（parent 2026-12-23-jishin）
- **字幕の注意**: 自動字幕から作る同期字幕は、冒頭の言葉が落ち、誤変換も残った（「水備蓄」→「水美備」など）。build_short.py に **short.captions**（[[開始, 終了, 文], ...]、秒は short.start 基準）を追加し、2本とも手で合わせた。次回からもビルド後に captions.json を見て、崩れていれば short.captions を書く
- **クリップの秒の注意**: work/clips のファイルは clip.start の2秒前から始まる。ファイルを文字起こしした秒から2を引いた値が short.start / end
- フィード未配信: 12/19 07:00 -lyWtPW3Cko 以降に公開されたショート16本が 12/26 午後の API で 0〜38回のまま（継続中）

## 前回（2026-12-25 日次）

- 昇格判定（公開48h以上で1,700回超・未昇格）: 台帳のある期間では新しい候補なし → 新規長尺なし
- **12/26 am（どちらでもない枠）** recipes/shorts/2026-12-26-am.json → **Gr_QlAYFvx8**「テレビのワイプはいらない？」26.2秒、private→2026-12-25T22:00:00Z。short.crop=[680,0,802]
- **12/26 pm（どちらでもない枠）** recipes/shorts/2026-12-26-pm.json → **xoa6KRc130U**「AI時代は人間力が大事？」24.4秒、private→2026-12-26T03:00:00Z。short.crop=[715,0,706]
- どちらも自動の切り出しだと横を向いた時に顔が左端にかかるため crop を手動指定。2本ともフルで見る→HXrNsZvFFXY（parent 2026-12-23-jishin）
- ビルド結果の場所は work/shorts/<id>/video.mp4。確認画像と音声は work/tmp1225/
- フィード未配信: 12/19 07:00 -lyWtPW3Cko 以降に公開されたショート14本が 12/25 14:30 前後の API で 0〜38回のまま（継続中）

## 前回（2026-12-24 日次）

- 昇格判定（公開48h以上で1,700回超・未昇格）: 台帳のある期間では新しい候補なし → 新規長尺なし
- **12/25 am（どちらでもない枠）** recipes/shorts/2026-12-25-am.json → **3eRnDforIWw**「優しそうな人は本当に優しい？」24.1秒、private→2026-12-24T22:00:00Z
- **12/25 pm（どちらでもない枠）** recipes/shorts/2026-12-25-pm.json → **SnfWLRIo-O4**「二次関数がわからない時はどうする？」22.0秒、private→2026-12-25T03:00:00Z。自動の切り出しで顔が左に切れたため short.crop=[470,5,790]・cover=0 を手動指定
- 2本ともフルで見る→HXrNsZvFFXY（parent 2026-12-23-jishin）
- 見送り: 2zED6c6zgx4 約9425〜9445秒「目標は達成できないのが当たり前」は1問が約20秒で施策H の22秒に足りない。4vmH4mejnjI 約7851秒「エビアンは水道水がエビアン」は事実の裏が取れなかった
- フィード未配信: 12/19 07:00 -lyWtPW3Cko 以降に公開されたショート12本が 12/24 14:25 時点で 0〜29回のまま（継続中）

## 前回（2026-12-23 日次）

- 昇格判定（公開48h以上で1,700回超・未昇格）: なし → 新規長尺なし。長尺 HXrNsZvFFXY は 12/23 18:30 予約済み
- **12/24 am（どちらでもない枠）** recipes/shorts/2026-12-24-am.json → **5NYHVNIfr04**「口頭とテキスト、誤解されにくいのはどっち？」30.5秒、private→2026-12-23T22:00:00Z
- **12/24 pm（仕事枠 12/21週3本目）** recipes/shorts/2026-12-24-pm.json → **XJLBZRhH5rw**「ブラック企業はZ世代が上司になればなくなる？」22.8秒、private→2026-12-24T03:00:00Z。顔が左で切れたため short.crop=[590,0,690] を手動指定
- 2本ともフルで見る→HXrNsZvFFXY（parent 2026-12-23-jishin。12/23 18:30 公開なのでショート公開時には見られる）
- **faster-whisper の注意**: 12/23 から compute_type="int8" だと文字起こしが空になる。**float32 の small を使う**（work/tmp1223/w2.py）。medium の float32 は出力なしで落ちた（原因未確認、メモリ不足の可能性）
- yt-dlp は O0YEy2NB3os で1回 bot 確認エラー、同じコマンドの再実行で取得できた
- フィード未配信: 12/19 07:00 -lyWtPW3Cko 以降に公開された10本が 12/23 14:20 時点で 0〜29回のまま（継続中）

## 前回（2026-12-22 日次）

- status 確認: 12/22 am DDu75K9EnnU・12/22 pm 2RMSa_2OlGk・長尺 YcAIRg5qe-0（12/21 18:30）は公開済み。12/23 の am/pm は未予約 → 2枠とも新規作成
- 昇格判定（公開48h以上で1,700回超・未昇格）: なし（1,700回超はすべて昇格済み。未昇格の最大は 2026-12-06-pm の 1,654回）→ 長尺なし
- **施策H 2日目（尺 22〜30秒、最大32秒）**
- **12/23 am（施策D・施策C① 子育て/教育観 12/21週3本目＝上限）** recipes/shorts/2026-12-23-am.json → **qztrT-7ns8Q**「【ひろゆき】子供からゲームを取り上げれば勉強する？「別のことをするだけ」で効果がないと言う理由【切り抜き】」24.1秒（API PT25S）、private→2026-12-22T22:00:00Z（12/23 07:00 JST）。g2N-OcbplbA クリップ 4685〜4735、レシピ short.start=14.05 / end=38.15（元動画 約4699.2秒〜）。冒頭「ゲームを取り上げたら別のことをするだけです」
- **12/23 pm（施策D/G 12:00・どちらでもない枠）** recipes/shorts/2026-12-23-pm.json → **WQN4B_RApD0**「【ひろゆき】勉強と漫画・創作はどっちが厳しい？「勉強の世界には二番煎じがない」と言う理由【切り抜き】」28.9秒（API PT29S）、private→2026-12-23T03:00:00Z（12/23 12:00 JST）。2zED6c6zgx4 クリップ 3510〜3558、レシピ short.start=10.65 / end=39.50（元動画 約3520.8秒〜）。冒頭「勉強の世界って二番煎じとかなくて」
- 2本とも概要欄1行目は二択＋「あなたの反論をコメントで👇」、フルで見る→YcAIRg5qe-0（parent 2026-12-21-uranai）。コンタクトシートで顔位置・最後の問いかけ＋SERIES_LINE、出力音声の faster-whisper medium で冒頭・末尾を確認済み（work/tmp1222/）
- クリップ取得メモ: PATH に /home/box/.deno/bin を通した /workspace/tora-kirinuki/.venv/bin/yt-dlp --js-runtimes deno --remote-components ejs:github --extractor-args "youtube:player_client=web_embedded" で 1080p 取得成功
- 台帳: 実験B 2行、施策C 1行（C① qztrT-7ns8Q）、施策D 1行（12:00 WQN4B_RApD0）

## 前回（2026-12-21 日次・再開分）

- 14:13 の日次が 14:22 に使用量上限で停止。再開時に git pull（87758be 週次まで）・status・API（uploads 全件と search）を確認し、12/22 の am/pm・長尺のアップロードや予約、work/ の作業途中ファイルは無し → 2枠とも新規作成
- 昇格判定（公開48h以上で1,700回超・未昇格）: なし（1,700回超はすべて昇格済み。未昇格の最大は rrAV3aHjRgk・W3Dv_a5ge30 の 1,653回）→ 長尺なし
- **施策H 初日（尺 22〜30秒、最大32秒）**
- **12/22 am（施策D・施策C① 結婚/恋愛観 12/21週2本目）** recipes/shorts/2026-12-22-am.json → **DDu75K9EnnU**「【ひろゆき】結婚相手との会話がつまらないのは自分のせい？「相手は自分を楽しませるもの」だと理想の相手は見つからないと言う理由【切り抜き】」22.3秒、private→2026-12-21T22:00:00Z（12/22 07:00 JST）。g2N-OcbplbA クリップ 7025〜7070、レシピ short.start=13.05 / end=35.35（元動画 約7038.3秒〜）。冒頭「それはあなたに問題があります」
- **12/22 pm（施策D/G 12:00・お金/住まい枠＝賃貸の退去費用 12/21週2本目）** recipes/shorts/2026-12-22-pm.json → **2RMSa_2OlGk**「【ひろゆき】賃貸の退去費用でカビの修繕費は払うべき？生活で起きるカビは「金払う必要ない」と言う理由【切り抜き】」25.9秒、private→2026-12-22T03:00:00Z（12/22 12:00 JST）。EXUXJaPlKmE クリップ 4840〜4885、レシピ short.start=11.05 / end=36.9（元動画 約4851.2秒〜）。冒頭「引っ越しの場合って基本的にその生活によって起こり得ることなので」
- 2本とも概要欄1行目は二択＋「あなたの反論をコメントで👇」、フルで見る→MbmP3CWIgIM（parent 2026-12-16-toushi。作成時点 15時前で YcAIRg5qe-0 は 18:30 公開前のため）。コンタクトシートで顔位置・最後の問いかけ＋SERIES_LINE を確認（work/tmp1221/）
- 台帳: 実験B 2行、施策C 1行（C① DDu75K9EnnU）、施策D 1行（12:00 2RMSa_2OlGk）

## 前回（2026-12-20 日次）にやったこと


- status: 12/20 07:00 JIeZRhcNWX8・12/20 12:00 GifmAtQbNlQ は公開済み。予約済み長尺 YcAIRg5qe-0（12/21）、HXrNsZvFFXY（12/23）、PuRFKQjK4vQ（12/28）、sfYP9_gL5Fk（12/30）。12/21 の am/pm は未予約だったので作成
- 昇格判定（公開48h以上で1,700回超・未昇格）: なし（1,700回超のショートはすべて昇格済み。直近未昇格の最大は W3Dv_a5ge30 1,653回・rrAV3aHjRgk 1,652回・-TBJRmPESpg 1,652回）→ 長尺なし
- **12/21週（12/21〜12/27 公開）の開始日**: am=施策C①（1本目）、pm=お金・不動産枠（1本目）
- **12/21 am（施策D・施策C① 恋愛観 12/21週1本目）** recipes/shorts/2026-12-21-am.json → **7lHSiHihzmc**「【ひろゆき】恋人いない歴＝年齢が増えている原因は？リスク管理ができるほど「頭が良くなった」からと言う理由【切り抜き】」39.1秒、private→2026-12-20T22:00:00Z（12/21 07:00 JST）。0YyAgmv5_Yc クリップ4460〜4525 の 20.80〜59.90秒（元動画 約4480.8秒〜）。冒頭「人類って年々IQ高くなってるんですよね」
- **12/21 pm（施策D/G 12:00・お金/不動産枠 12/21週1本目）** recipes/shorts/2026-12-21-pm.json → **6JWfp2Pzj3c**「【ひろゆき】相続税の支払い期限10ヶ月で不動産を売ると損？広い土地ほど「大体買い叩かれる」理由【切り抜き】」40.7秒、private→2026-12-21T03:00:00Z（12/21 12:00 JST）。pUsi5NQQgrA クリップ2625〜2695 の 9.90〜50.60秒（元動画 約2634.9秒〜）。冒頭「不動産を10ヶ月以内に売るって、大体買い叩かれるんですよ」
- ショート2本とも: 概要欄1行目は二択＋「あなたの反論をコメントで👇」、フルで見る→MbmP3CWIgIM（parent 2026-12-16-toushi）。コンタクトシートで顔位置・スパチャ除外・最後の問いかけ＋SERIES_LINE を確認済み（work/tmp1220/sheet_am.png・sheet_pm2.png）
- クリップ取得メモ: /workspace/.ytvenv は 403/bot確認で落ちたため、bgutil-pot-provider（127.0.0.1:4416）対応の `/workspace/tora-kirinuki/.venv/bin/yt-dlp --js-runtimes deno --remote-components ejs:github --extractor-args "youtube:player_client=web_embedded"` で1080p取得に成功
- 台帳: 実験B 2行（am/pm）、施策C 1行（C① 7lHSiHihzmc）、施策D 1行（12:00 6JWfp2Pzj3c）。施策E・昇格は記入なし

## 検証済みの事実（API / コマンド出力）

- YouTube Data API 確認（2026-12-21 再開分）: DDu75K9EnnU private→2026-12-21T22:00:00Z、2RMSa_2OlGk private→2026-12-22T03:00:00Z、channel UCqK3KYqEeeJiAWr4nSryJYQ、処理 succeeded（API 尺 PT23S / PT26S）、タイトル・概要欄に「公式」「公認」なし、概要欄1行目は二択問いかけ、フルで見る→MbmP3CWIgIM
- 出力音声の faster-whisper medium で冒頭・末尾を確認（am 0.00秒「それはあなたに問題があります」〜21.10秒「と思います」、pm 0.00秒「引っ越しの場合って基本的にその生活によって起こり得ることなので」〜25.18秒「と思います」）。コンタクトシートで顔位置・最後の問いかけ＋SERIES_LINE を確認済み
- 前回（12/20）: 7lHSiHihzmc private→2026-12-20T22:00:00Z、6JWfp2Pzj3c private→2026-12-21T03:00:00Z

## 未検証

- 2本とも全編通し視聴はしていない（冒頭・末尾の音声とコンタクトシートで確認）

## 次にやること

1. **夕方ルーチン 12/28（今日）**: RkRQq096cVs（am）・uU_lhIY7Zvk（pm）の関連動画・コメント固定。長尺 PuRFKQjK4vQ は 18:30 公開。施策I の再生リスト追加も夕方ルーチンの担当
2. 12/29（火）日次: 12/30 の am（2026-12-29T22:00:00Z）と pm（2026-12-30T03:00:00Z）。施策H の尺 22〜30秒（最大32秒）。12/28週は C① 1本、お金/仕事枠 3本（上限2〜3本に到達）なので、12/30 分は C① を最大1本まで、お金/仕事枠は足さない。フルで見るは sfYP9_gL5Fk（parent 2026-12-30-compactcity。12/30 18:30 公開まではリンク先が非公開）
3. 長尺の予定: PuRFKQjK4vQ 12/28、sfYP9_gL5Fk 12/30（12/28週は2本上限到達）。次の新しい昇格が出たら **2027-01-04(月) 18:30 JST**
4. 要確認: 12/19 07:00 -lyWtPW3Cko 以降のショートがフィードに配信されていなかった件（12/26 公開分から回復）。削除・再アップはしない
5. 不要な private 動画 QN24TFpO6jk の削除はユーザー確認後
6. 題材探し: work/tmp1227/cand.py '<検索語の正規表現>' <件数>、work/tmp1228/unused.py [正規表現]、work/tmp1228/scan.py '<言い回しの正規表現>'、work/_peek.py <動画ID> <開始> <終了>。単語タイムスタンプは /workspace/wvenv/bin/python work/tmp1228/w2.py small <wav>（float32）

## 触ってはいけないところ

- 禁止プラン: _plan-kenko / _plan-kosodate / _plan-kigyo
- 政治禁止。「公式」「公認」禁止。偽エンゲージメント禁止。過去日時の publishAt 禁止
- Google からサインアウトしない・Cookie/プロファイルを消さない。セッション切れはユーザーに伝える
- /tmp は他 bot と衝突するので確認画像は work/ 内へ
- client_secret.json / token.json はコミットしない
