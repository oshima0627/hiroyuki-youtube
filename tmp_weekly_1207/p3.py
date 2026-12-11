import pathlib
h=pathlib.Path("/workspace/hiroyuki-youtube/HANDOFF.md"); s=h.read_text().splitlines(True)
for i,l in enumerate(s):
    if l.lstrip().startswith("- **タイトル（施策E、12/1 の日次から）**"):
        ind=l[:len(l)-len(l.lstrip())]
        s.insert(i+1, ind+"- **最後のテロップ（施策F、12/7 の日次から＝12/8 07:00 公開分〜）**: build_short.py の SERIES_LINE が最後の3.5秒の下欄に「ひろゆきの一問一答を毎日投稿しています」を自動で1行足す。コンタクトシートで最後の板に入っているかだけ見る。登録のお願いは書かない。判定は 12/21 以降の週次（台帳の施策F）\n"); break
else: raise SystemExit("no anchor")
h.write_text("".join(s))
e=pathlib.Path("/workspace/hiroyuki-youtube/docs/engagement.md"); t=e.read_text()
a="（詳細は docs/growth-ledger.md の施策E）。"
assert a in t
t=t.replace(a, a+"\n\nショート最後の3.5秒の下欄は施策F（2026-12-07 週次で開始）: 問いかけ＋「▶ あなたの反論をコメントで」の下に「ひろゆきの一問一答を毎日投稿しています」を1行（scripts/build_short.py の SERIES_LINE、空文字で無効）。登録・いいねのお願いは書かない（詳細は docs/growth-ledger.md の施策F）。",1)
e.write_text(t); print("ok")
