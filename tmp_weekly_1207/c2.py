from scripts.upload_youtube import get_credentials
from googleapiclient.discovery import build
ana=build("youtubeAnalytics","v2",credentials=get_credentials(),cache_discovery=False)
for s,e in (("2026-11-13","2026-11-27"),("2026-11-14","2026-11-27"),("2026-10-29","2026-11-08"),("2026-11-21","2026-11-27"),("2026-11-14","2026-11-20")):
    r=ana.reports().query(ids="channel==MINE",startDate=s,endDate=e,metrics="views,estimatedMinutesWatched",dimensions="insightTrafficSourceType",filters="creatorContentType==videoOnDemand",sort="-views").execute()
    print(s,e,r.get("rows"))
for vid in ("As5R0jCxHoM","kdcGL3JwZSM","cvvBcBDKDHk","pSkBQyXIKWo","S_-Wjubw8sE","wpmnSdP8VNQ","5jxVZtOwSnI","m4R7_9CT_o4","t8Q5wQp7nPQ"):
    r=ana.reports().query(ids="channel==MINE",startDate="2026-11-13",endDate="2026-11-27",metrics="views,estimatedMinutesWatched,averageViewPercentage",filters="video=="+vid).execute()
    r2=ana.reports().query(ids="channel==MINE",startDate="2026-11-13",endDate="2026-11-27",metrics="views",dimensions="insightTrafficSourceType",filters="video=="+vid).execute()
    print(vid,r.get("rows"),r2.get("rows"))
