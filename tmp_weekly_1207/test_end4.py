import sys,json,glob
sys.path.insert(0,"/workspace/hiroyuki-youtube")
from PIL import ImageChops
import scripts.build_short as bs
ok=n=0
for f in sorted(glob.glob("/workspace/hiroyuki-youtube/recipes/shorts/2026-1[12]-*.json"))[-30:]:
    r=json.load(open(f)); q=bs.short_question(r)
    if not q: continue
    s=r.get("short",{}); cov=int(s.get("cover",0))
    bs.SERIES_LINE="ひろゆきの一問一答を毎日投稿しています"; a=bs.render_end_line(q,cov,0)
    bs.SERIES_LINE=""; b=bs.render_end_line(q,cov,0)
    n+=1; ok+= ImageChops.difference(a,b).getbbox() is not None
print(ok,n)
