from scripts.upload_youtube import get_credentials
from googleapiclient.discovery import build
c=get_credentials(); ana=build("youtubeAnalytics","v2",credentials=c,cache_discovery=False)
r=ana.reports().query(ids="channel==MINE",startDate="2026-11-07",endDate="2026-12-04",metrics="views",dimensions="day",filters="creatorContentType==shorts",sort="day").execute()
rows=r.get("rows",[]); print(rows)
print("11/17-12/4", sum(x[1] for x in rows if x[0]>="2026-11-17"))
r=ana.reports().query(ids="channel==MINE",startDate="2026-11-21",endDate="2026-12-04",metrics="views",dimensions="insightTrafficSourceType",filters="creatorContentType==videoOnDemand").execute(); print(r.get("rows"))
r=ana.reports().query(ids="channel==MINE",startDate="2026-11-28",endDate="2026-12-04",metrics="subscribersGained,subscribersLost",dimensions="day").execute(); print(r.get("rows"))
