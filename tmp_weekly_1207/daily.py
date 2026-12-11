import json
from scripts.upload_youtube import get_credentials
from googleapiclient.discovery import build
ana=build("youtubeAnalytics","v2",credentials=get_credentials(),cache_discovery=False)
r=ana.reports().query(ids="channel==MINE",startDate="2026-11-07",endDate="2026-11-27",metrics="views,estimatedMinutesWatched,subscribersGained,subscribersLost",dimensions="day,creatorContentType",sort="day").execute()
for x in r.get("rows",[]): print(x)
r=ana.reports().query(ids="channel==MINE",startDate="2026-11-24",endDate="2026-11-24",metrics="views,estimatedMinutesWatched",dimensions="video",sort="-views",maxResults=10).execute()
print(r.get("rows"))
# SHORTS feed 90d, SHORTS_CONTENT_LINKS
for s,e in (("2026-08-30","2026-11-27"),("2026-11-13","2026-11-27"),("2026-11-21","2026-11-27"),("2026-10-31","2026-11-27")):
    r=ana.reports().query(ids="channel==MINE",startDate=s,endDate=e,metrics="views,estimatedMinutesWatched",dimensions="insightTrafficSourceType",filters="creatorContentType==shorts;insightTrafficSourceType==SHORTS").execute()
    r2=ana.reports().query(ids="channel==MINE",startDate=s,endDate=e,metrics="views,estimatedMinutesWatched",dimensions="insightTrafficSourceType",filters="creatorContentType==videoOnDemand").execute()
    print(s,e,"shortsfeed",r.get("rows"),"long",r2.get("rows"))
