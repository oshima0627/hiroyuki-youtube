import json,re,datetime as dt
d=json.load(open("raw.json"))
ba={r[0]:r for r in d["byvideo_all"]["rows"]}
cols=d["byvideo_all"]["cols"]
def dur(s):
    m=re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?",s); h,mi,se=[int(x or 0) for x in m.groups()]; return h*3600+mi*60+se
now=dt.datetime.fromisoformat(d["fetched_at"])
out=[]
for v in d["videos"]:
    p=v["snippet"]["publishedAt"]
    if p<"2026-11-14": continue
    vid=v["id"]; s=dur(v["contentDetails"]["duration"]); pv=d["per_video"].get(vid,{})
    pubjst=dt.datetime.fromisoformat(p.replace("Z","+00:00")).astimezone(dt.timezone(dt.timedelta(hours=9)))
    pubpt=(dt.datetime.fromisoformat(p.replace("Z","+00:00"))-dt.timedelta(hours=8)).date()
    days={r[0]:r[1] for r in (pv.get("day") or [])}
    def firstn(n):
        last=pubpt+dt.timedelta(days=n-1)
        if last>dt.date(2026,12,4): return None
        return sum(days.get((pubpt+dt.timedelta(days=i)).isoformat(),0) for i in range(n))
    ret=pv.get("ret") or []
    r30=None
    if ret:
        x=min(30/s,1.0); best=min(ret,key=lambda r:abs(r[0]-x)); r30=round(best[1],2)
    tr={t[0]:t[1] for t in (pv.get("traffic") or [])}
    tot=sum(tr.values()) or 1
    a=ba.get(vid)
    out.append(dict(pub=pubjst.strftime("%m/%d %H:%M"),id=vid,sec=s,views=int(v["statistics"].get("viewCount",0)),
      age_h=round((now-pubjst.replace(tzinfo=None)).total_seconds()/3600,1),com=int(v["statistics"].get("commentCount",0)),
      avp=a[4] if a else None,avd=a[3] if a else None,r30=r30,f2=firstn(2),f3=firstn(3),
      tr={k:v for k,v in sorted(tr.items(),key=lambda x:-x[1])},subs=a[5] if a else None,title=v["snippet"]["title"],
      status=v["status"]["privacyStatus"]))
out.sort(key=lambda o:o["pub"])
json.dump(out,open("agg.json","w"),ensure_ascii=False,indent=0)
for o in out:
    print(o["pub"],o["id"],o["sec"],o["status"][:3],"v",o["views"],"age",o["age_h"],"com",o["com"],"avp",o["avp"],"r30",o["r30"],"f2",o["f2"],"f3",o["f3"],"sub",o["subs"],o["tr"],o["title"][:40])
