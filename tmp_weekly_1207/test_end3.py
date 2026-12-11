import sys,json,glob
sys.path.insert(0,"/workspace/hiroyuki-youtube")
from scripts.build_short import render_end_line, short_question, H
ok=0;n=0
for f in sorted(glob.glob("/workspace/hiroyuki-youtube/recipes/shorts/2026-1[12]-*.json"))[-30:]:
    r=json.load(open(f)); q=short_question(r)
    if not q: continue
    cov=int(r.get("short",{}).get("cover",0)) if isinstance(r.get("short"),dict) else 0
    im=render_end_line(q,cov,0); bb=im.getbbox(); n+=1
    fits = bb[3] > 1800  # 追記行まで描かれたか（最下端が H-110 付近）
    ok+=fits
    print(f.split("/")[-1], len(q), bb[3], q[:40])
print(ok,n)
