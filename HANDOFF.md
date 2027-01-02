# HANDOFF
最終更新: 2027-01-02 日次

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
   - **最後のテロップ（施策F は 12/28 週次で終了）**: SERIES_LINE は無効化済み。最後の問いかけ＋「あなたの反論をコメントで」が入っているかだけコンタクトシートで見る
   - **フックと切り出し**: 冒頭テロップは2行まで（40pxで2行に収まらないと末尾が切れる）。確認は work/tmp1229/hk.py '<文言>'。カード検出が顔の下を誤って拾い切り出しの下端が浅くなるときは short.cover=0 と crop（下端をスパチャカードの上、目安 860 前後）で固定する
4. 長尺: `build_episode.py`（`"opening": "cold"`）→ `thumbnail.py`（thumb.at は連結後の秒。note 画面に当たらないよう parts.txt の part_* 区間を選ぶ）→ `upload_youtube.py work/<id> --schedule <UTC>` → `set_thumbnails.py --only <published.jsonのキー> --force`
5. ショートのフルで見る変更: `PYTHONPATH=. python3 work/_update_short_full.py <ショートID> <長尺ID>`

## 今回やったこと（2027-01-02 日次）— 完了

- 昇格判定（公開48h以上で1,700回超・未昇格、2027-01-02 14時台 JST API）: 新しい候補なし → 新規長尺なし。1,700回超はすべて昇格済み（wmeJFgc2T7c 1,930回→AIFQYlVwAYk 等）。対象期間の次点 rrAV3aHjRgk 1,667回、W3Dv_a5ge30 1,660回、-TBJRmPESpg 1,652回
- **2027-01-03 am（どちらでもない枠）** recipes/shorts/2027-01-03-am.json → **RnPQQTkj9N4**「味噌は外国人には臭い？」31.60秒、private→2027-01-02T22:00:00Z。2zED6c6zgx4 クリップ 2538〜2580、short.start=5.60 / end=37.20（元動画 約2543.6〜2575.2秒）。答え（文化圏が違うと当たり前がずれる）まで含めるため30秒超・32秒以内。初回ビルドで冒頭の顔が左端に切れたため crop=[600,0,800] cover=0 で再ビルド。short.captions
- **2027-01-03 pm（どちらでもない枠）** recipes/shorts/2027-01-03-pm.json → **blDPRJ6f8hA**「ヘビは食べられる？」29.90秒、private→2027-01-03T03:00:00Z。Fydc3YFumow クリップ 4830〜4872、short.start=5.95 / end=35.85（元動画 約4835.95〜4863.85秒）。同じく crop=[620,0,780] cover=0 で再ビルド。short.captions
- 2本ともフルで見る→sfYP9_gL5Fk（parent 2026-12-30-compactcity）。サムネイルは冒頭フレームを API で設定（work/tmp0102/verify.py）、2本とも成功応答。処理中のため反映未確認（差分 約57〜63）
- 台帳: 実験B 2行、施策D 1行。施策C・施策E 記入なし
- 12/28週（〜1/3）確定: C① 3本、お金/仕事枠 3本、長尺 2本


## 前回（2027-01-01 日次）— 完了

- 昇格判定（公開48h以上で1,700回超・未昇格、2027-01-01 14時台 JST API）: 台帳のある期間では新しい候補なし → 新規長尺なし。1,700回超の未昇格は昇格施策開始前の古いショートのみ（全体最多 zM9PSQYdD50 2,493回、2026-09-24公開）。対象期間の次点 rrAV3aHjRgk 1,667回、W3Dv_a5ge30 1,657回
- **2027-01-02 am（どちらでもない枠）** recipes/shorts/2027-01-02-am.json → **OSQ2aq95-NY**「エビアンの町ではどんな水を飲む？」28.70秒、private→2027-01-01T22:00:00Z。4vmH4mejnjI クリップ 7846〜7886、short.start=5.25 / end=33.95（元動画 約7851.25〜7879.95秒）。crop=[670,0,790] cover=0、short.captions
- **2027-01-02 pm（どちらでもない枠）** recipes/shorts/2027-01-02-pm.json → **YpdboNSQ0z4**「昔の絵には何が込められていた？」23.90秒、private→2027-01-02T03:00:00Z。5xJ3ZzEnyI8 クリップ 812〜850、short.start=0.00 / end=23.90（元動画 約812.00〜835.90秒）。初回ビルドで冒頭の顔が左端に切れたため crop=[540,0,868] cover=0 で再ビルド。short.captions
- 2本ともフルで見る→sfYP9_gL5Fk（parent 2026-12-30-compactcity）。サムネイルは冒頭フレームを API で設定し、2本とも API は成功を返した。処理完了後に再設定したが反映は未確認
- 見送り: Fydc3YFumow 約6131秒（エスカルゴ）は直前の既存長尺 2026-09-07-gaishoku と同じエスカルゴの話のため使わなかった。素材取得はすべて box で成功（5xJ3ZzEnyI8 は403の後、再試行で成功）
- 12/28週（〜1/3）: C① 3本、お金/仕事枠 3本、長尺 2本（12/28 PuRFKQjK4vQ、12/30 sfYP9_gL5Fk）
- 台帳: 実験B 2行、施策D 1行。施策C・施策E 記入なし

## 前回（2026-12-31 日次）— 完了

- 昇格判定（公開48h以上で1,700回超・未昇格、12/31 14:16 JST API）: 台帳のある期間では新しい候補なし → 新規長尺なし。1,700回超の未昇格は昇格施策開始前の古いショートのみ（全体最多 zM9PSQYdD50 2,493回、2026-09-24公開）。対象期間の次点 rrAV3aHjRgk 1,667回、W3Dv_a5ge30 1,657回
- **2027-01-01 am（どちらでもない枠）** recipes/shorts/2027-01-01-am.json → **Vq89Uj0YrTg**「バトル漫画は最初から戦えばいい？」25.94秒、private→2026-12-31T22:00:00Z。2zED6c6zgx4 クリップ 3608〜3648、short.start=5.66 / end=31.60（元動画 約3613.66〜3639.60秒）。crop=[790,40,830] cover=0、short.captions
- **2027-01-01 pm（どちらでもない枠）** recipes/shorts/2027-01-01-pm.json → **2_tmEoHJSkw**「AIにできないことは何？」25.39秒、private→2027-01-01T03:00:00Z。jPOui7xHeOw クリップ 5965〜6010、short.start=6.56 / end=31.95（元動画 約5971.56〜5996.95秒）。初回ビルドで冒頭の顔が左端に切れたため crop=[750,0,805] cover=0 で再ビルド。short.captions
- 2本ともフルで見る→sfYP9_gL5Fk（parent 2026-12-30-compactcity）。サムネイルは冒頭フレームを API で設定し、2本とも API は成功を返した。動画処理中のため反映確認はできていない
- 見送り: 2pnqE4CFFNU 約6933秒（努力が報われない可能性）は約20秒で短すぎた。pUsi5NQQgrA 約7040秒（無駄なことと人生）は直前の既存ショート 2026-12-18-pm と内容が近いため使わなかった
- 台帳: 実験B 2行、施策D 1行。施策C・施策E 記入なし

## 前回（2026-12-30 日次）— 完了

- 昇格判定（公開48h以上で1,700回超・未昇格、12/30 14:14 JST API）: 台帳のある期間では新しい候補なし → 新規長尺なし。1,700回超の未昇格は昇格施策開始前の古いショートのみ。次点 rrAV3aHjRgk 1,665回、W3Dv_a5ge30 1,656回
- **12/31 am（C①恋愛観、12/28週3本目＝上限）** recipes/shorts/2026-12-31-am.json → **98u00porD1U**「彼女への興味が薄れるのはなぜ？」31.1秒、private→2026-12-30T22:00:00Z。pUsi5NQQgrA クリップ 8220〜8268、short.start=9.45 / end=40.55（元動画 約8229.45〜8260.55秒）。答え（振られた後に後悔する）まで含めるため30秒を超えたが32秒以内。crop=[650,0,810] cover=165、short.captions
- **12/31 pm（どちらでもない枠）** recipes/shorts/2026-12-31-pm.json → **VYR62PHlvOE**「忘れることが多いのは悪いこと？」29.9秒、private→2026-12-31T03:00:00Z。VYJ-zTB8TVY クリップ 3440〜3512、short.start=12.95 / end=42.85（元動画 約3452.95〜3482.85秒）。元クリップが1280×720のため crop=[400,0,720] cover=0、short.captions
- 2本ともフルで見る→sfYP9_gL5Fk（parent 2026-12-30-compactcity）
- 見送り: EXUXJaPlKmE 約4417秒（若い親と祖父母）はスパチャが口元に重なる。pUsi5NQQgrA 約1629秒（彼女の些細な嘘）は切り出すと冒頭の顔・口元が欠けた。pUsi5NQQgrA の同じ場面の追加取得は、既存キャッシュで確認できたため途中で中止
- 台帳: 実験B 2行、施策C 1行（C①）、施策D 1行。施策E 記入なし
- **ビルドの注意**: build_short.py を2本並列で実行したら両方とも途中で終了し、video.mp4 が48バイトになった。逐次実行で成功。short.captions 指定時、build_short.py は captions.json を書き換えないので、自動字幕の確認は work/tmp1230/autocap.py と同じく build_captions を直接呼ぶ

## 前回（2026-12-29 日次）— 完了

- 昇格判定: **wmeJFgc2T7c（12/27 07:00・心理学）が 1,770回**で条件を満たした → 長尺 recipes/2027-01-04-shinri.json → **AIFQYlVwAYk**「大学で心理学を学ぶ意味はある？」9:42、private→2027-01-04T09:30:00Z。3問（心理学をすすめる理由 0YyAgmv5_Yc 2区間、本人が心理学科に進んだ理由 23vSB2fXjc8、残るスキル a3zM5hCv-Uo＋2pnqE4CFFNU）。opening cold、thumb.at=290、サムネ API 設定済み（差分 0.9）。wmeJFgc2T7c のフルで見るを HXrNsZvFFXY→AIFQYlVwAYk に変更。a3zM5hCv-Uo は直後に政党名が出るため 4476.2秒で切った
- 次点の未昇格: rrAV3aHjRgk 1,662回（12/29 14:1x JST）
- **12/30 am（C①人間関係、12/28週2本目）** recipes/shorts/2026-12-30-am.json → **c_XU3aGfHIg**「友達とは一度喧嘩した方がいい？」27.4秒、private→2026-12-29T22:00:00Z。Ngq77T-6GMU クリップ 1500〜1560、short.start=14.7 / end=42.1（元動画 約1514.7秒〜）。crop=[580,60,800] cover=0、short.captions
- **12/30 pm（どちらでもない枠）** recipes/shorts/2026-12-30-pm.json → **26SAnooDnpE**「うどんは冷凍の方が美味しい？」27.2秒、private→2026-12-30T03:00:00Z。g2N-OcbplbA クリップ 1230〜1285、short.start=9.0 / end=36.2（元動画 約1239.0秒〜）。右端に別の人が映るため crop=[560,60,780] cover=0、short.captions
- 2本ともフルで見る→sfYP9_gL5Fk（parent 2026-12-30-compactcity）
- 台帳: 昇格1行、実験B 3行、施策C 2行（C①・C③）、施策D 1行

## 前回（2026-12-28 日次）— 完了

- 12/29 am rBhSJZcYO18（仕事枠）、12/29 pm -3JjKH_eJeo（お金枠）。これで12/28週のお金/仕事枠は3本＝上限
- 見送り: M7KWrHANxHs 約6108秒（ネイリストの雑談）は、冒頭から約8秒間、黄色いコメント欄が口元に重なるため使わなかった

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

## 検証済みの事実（API / コマンド出力）

- YouTube Data API 確認（2027-01-02 日次）: RnPQQTkj9N4 private→2027-01-02T22:00:00Z（PT32S、processing）、blDPRJ6f8hA private→2027-01-03T03:00:00Z（processing）。channel UCqK3KYqEeeJiAWr4nSryJYQ。タイトル・概要欄・タグに「公式」「公認」なし。概要欄1行目は二択問いかけ。2本ともフルで見る→sfYP9_gL5Fk。サムネイル設定 API は2本とも成功応答
- 出力音声の faster-whisper small float32 で0秒目を確認。2本とも short.captions を手動設定。コンタクトシート（work/tmp0102/sheet2_am.png・sheet2_pm.png）で顔位置・スパチャ除外・最後の問いかけ＋「あなたの反論をコメントで」を確認。verify_shorts.py 実行済み

## 未検証

- 2本とも全編通し視聴はしていない。サムネイルは2本とも反映未確認（処理中に設定）。確認は work/tmp0101/recheck.py と同じ方法

## 次にやること

1. **夕方ルーチン 2027-01-02**: OSQ2aq95-NY・YpdboNSQ0z4（関連動画 sfYP9_gL5Fk、暮らし・雑学・考え方のリスト `PLJ_4FLVdS24U`）。**2027-01-03 の夕方**: RnPQQTkj9N4（味噌）・blDPRJ6f8hA（ヘビ）（関連動画 sfYP9_gL5Fk、どちらも暮らし・雑学・考え方のリスト）。スタジオ操作は夕方ルーチンに任せる
2. **2027-01-03（日）日次**: 2027-01-04 の am（2027-01-03T22:00:00Z）と pm（2027-01-04T03:00:00Z）。**1/4週（1/4〜1/10）のカウントはリセット**: C① 0本、お金/仕事枠 0本、長尺 1本（AIFQYlVwAYk 1/4）。C① 週2〜3本、お金/仕事枠 週2〜3本を1/4から入れられる。施策H の尺 22〜30秒（最大32秒）。フルで見る: 1/4 公開分は前日・当日の長尺が AIFQYlVwAYk（1/4 18:30 公開、予約中）なので、それへ向けるか直近公開の sfYP9_gL5Fk にするかは手順7に従って判断（当日の長尺＝AIFQYlVwAYk）
3. 長尺の予定: AIFQYlVwAYk 2027-01-04 18:30（1/4週1本目）。次の新しい昇格が出たら **2027-01-06(水) 18:30 JST**（2027-01-06T09:30:00Z）。1/4週は上限2本。次点 rrAV3aHjRgk（2027-01-02 1,667回）
4. 要確認: フィード配信。2027-01-02 14時台の API で 12/29 公開の rBhSJZcYO18 は9回、-3JjKH_eJeo は2回（未配信のまま）。12/30 公開 c_XU3aGfHIg 978回、26SAnooDnpE 1,318回、12/31 公開 98u00porD1U 1,058回、VYR62PHlvOE 941回。2027-01-01 公開の Vq89Uj0YrTg は9回（未配信）、2_tmEoHJSkw は1,239回。2027-01-02 公開の OSQ2aq95-NY 1,288回、YpdboNSQ0z4 677回。削除・再アップはしない
5. 不要な private 動画 QN24TFpO6jk の削除はユーザー確認後
6. 題材探し: work/tmp1227/cand.py '<検索語の正規表現>' <件数>、work/tmp1228/unused.py [正規表現]、work/tmp1228/scan.py '<言い回しの正規表現>'、work/tmp1229/topics.py '<題名の正規表現>'、work/_peek.py <動画ID> <開始> <終了>。隣接区間でも既存ショートと同じ疑問なら避ける。単語タイムスタンプは /workspace/wvenv/bin/python work/tmp1228/w2.py small <wav>（float32）。Sq1YChd0RqQ・_Qc2ZF3MLO0 は共演・他人の番組の話が多いので避ける。2027-01-02 に見た未使用候補（どちらでもない枠向け）: jHWUy2IiZvs 約190〜290秒（パリの猛暑で地中の電線の被膜が溶けて停電。1本にまとめるには長い）、daulqJwmooE 約7356秒（ヘラクレスオオカブトを食べた人を褒めた話）

## 触ってはいけないところ

- 禁止プラン: _plan-kenko / _plan-kosodate / _plan-kigyo
- 政治禁止。「公式」「公認」禁止。偽エンゲージメント禁止。過去日時の publishAt 禁止
- Google からサインアウトしない・Cookie/プロファイルを消さない。セッション切れはユーザーに伝える
- /tmp は他 bot と衝突するので確認画像は work/ 内へ
- client_secret.json / token.json はコミットしない
