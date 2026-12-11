import re,pathlib
p=pathlib.Path("/workspace/hiroyuki-youtube/scripts/build_short.py")
s=p.read_text()
old='''    fc = pick_font(44)
    d.text((PAD, y + 10), f"▶ {CTA}", font=fc, fill=(*GOLD, 255))
    return img
'''
new='''    fc = pick_font(44)
    d.text((PAD, y + 10), f"▶ {CTA}", font=fc, fill=(*GOLD, 255))
    # 施策F（2026-12-07 週次）: チャンネルの中身を1行だけ添える。登録のお願いはしない
    # （engagement.SPAMMY_OWN の「登録お願いします」系は使わない）。入らない時は出さない。
    if SERIES_LINE:
        fs = pick_font(34)
        ys = y + 10 + 44 + 18
        if ys + 40 <= H - 110:
            d.text((PAD, ys), SERIES_LINE, font=fs, fill=(*WHITE, 255))
    return img
'''
assert old in s
s=s.replace(old,new,1)
s=s.replace('END_SEC = 3.5            # 最後の一言テロップを出す秒数\n','END_SEC = 3.5            # 最後の一言テロップを出す秒数\nSERIES_LINE = "ひろゆきの一問一答を毎日投稿しています"  # 施策F（12/7〜）。空文字で無効\n',1)
assert "SERIES_LINE = " in s
p.write_text(s)
