import sys
sys.path.insert(0,"/workspace/hiroyuki-youtube")
from scripts.build_short import render_end_line, H, VIDEO_Y, VIDEO_H
q="好きじゃなくても結婚していい？お見合い結婚が普通に成立していた理由、あなたはアリ？ナシ？イエス？ノー？"
for cov,ec in ((0,0),(115,115),(0,200)):
    im=render_end_line(q,cov,ec); bb=im.getbbox(); print(cov,ec,bb,H,VIDEO_Y,VIDEO_H)
    im.save(f"/workspace/hiroyuki-youtube/tmp_weekly_1207/end_{cov}_{ec}.png")
