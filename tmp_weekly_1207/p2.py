import pathlib
p=pathlib.Path("/workspace/hiroyuki-youtube/docs/growth-ledger.md"); s=p.read_text()
t=open("/workspace/hiroyuki-youtube/tmp_weekly_1207/tail.md").read().replace("09:0x","09:03")
s=s.replace("12/7 09:05 JST","12/7 09:03 JST")
s=s.replace("- 登録: 11/24〜12/4 は Analytics で +6/−1（基準 11/7〜11/20 は +3/−1）。","- 登録: 11/24〜12/4 は Analytics で +5/−1（11/24〜11/27 +1/−1、11/28〜12/4 +4/−0）。")
p.write_text(s.rstrip("\n")+"\n"+t); print("ok")
