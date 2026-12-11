"""読み取り専用。週次レビュー 2026-12-07。"""
import json, datetime as dt, time
from scripts.upload_youtube import get_credentials
from googleapiclient.discovery import build
c=get_credentials()
yt=build("youtube","v3",credentials=c,cache_discovery=False)
ana=build("youtubeAnalytics","v2",credentials=c,cache_discovery=False)
ch=yt.channels().list(part="snippet,statistics,contentDetails",mine=True).execute()["items"][0]
assert ch["id"]=="UCqK3KYqEeeJiAWr4nSryJYQ", ch["id"]
out={"fetched_at":dt.datetime.now().isoformat(),"channel":ch,"errors":{}}
up=ch["contentDetails"]["relatedPlaylists"]["uploads"]; ids=[];tok=None
while True:
    r=yt.playlistItems().list(part="contentDetails",playlistId=up,maxResults=50,pageToken=tok).execute()
    ids+=[i["contentDetails"]["videoId"] for i in r["items"]]; tok=r.get("nextPageToken")
    if not tok: break
vids=[]
for i in range(0,len(ids),50):
    vids+=yt.videos().list(part="snippet,statistics,contentDetails,status",id=",".join(ids[i:i+50])).execute()["items"]
out["videos"]=vids
def q(key,**kw):
    kw.setdefault("ids","channel==MINE")
    for a in range(3):
        try:
            r=ana.reports().query(**kw).execute()
            out[key]={"cols":[h["name"] for h in r["columnHeaders"]],"rows":r.get("rows",[])}; return out[key]
        except Exception as e:
            err=str(e)[:300]; time.sleep(2)
    out["errors"][key]=err; print("ERR",key,err[:200])
END="2026-12-04"
P={"cur":("2026-11-28",END),"prev":("2026-11-21","2026-11-27"),"d28":("2026-11-07",END),
   "d90":("2026-09-06",END),"m12":("2025-12-05",END),"all":("2026-08-13",END)}
M="views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained,subscribersLost"
for nm,(s,e) in P.items():
    q("type_"+nm,startDate=s,endDate=e,metrics=M,dimensions="creatorContentType")
    q("chan_"+nm,startDate=s,endDate=e,metrics=M)
    q("traffic_"+nm,startDate=s,endDate=e,metrics="views,estimatedMinutesWatched",dimensions="insightTrafficSourceType,creatorContentType",sort="-views")
for nm in ("cur","prev"):
    s,e=P[nm]
    q("byvideo_"+nm,startDate=s,endDate=e,metrics=M,dimensions="video",sort="-views",maxResults=200)
q("byvideo_all",startDate="2026-08-13",endDate=END,metrics=M+",comments,likes,shares",dimensions="video",sort="-views",maxResults=200)
perv={}
for v in vids:
    pub=v["snippet"]["publishedAt"][:10]
    if pub<"2026-11-14": continue
    vid=v["id"]; d={}
    for k,kw in (("day",dict(metrics="views",dimensions="day",sort="day")),
                 ("traffic",dict(metrics="views,estimatedMinutesWatched",dimensions="insightTrafficSourceType",sort="-views")),
                 ("ret",dict(metrics="audienceWatchRatio,relativeRetentionPerformance",dimensions="elapsedVideoTimeRatio"))):
        r=q(f"pv_{vid}_{k}",startDate="2026-11-14",endDate=END,filters="video=="+vid,**kw)
        d[k]=r["rows"] if r else None
        out.pop(f"pv_{vid}_{k}",None)
    perv[vid]=d
out["per_video"]=perv
json.dump(out,open("/workspace/hiroyuki-youtube/tmp_weekly_1207/raw.json","w"),ensure_ascii=False)
print("done",len(vids),len(perv),list(out["errors"]))
