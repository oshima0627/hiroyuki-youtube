from scripts.upload_youtube import get_credentials
from googleapiclient.discovery import build
c=get_credentials(); ana=build("youtubeAnalytics","v2",credentials=c,cache_discovery=False)
r=ana.reports().query(ids="channel==MINE",startDate="2026-11-24",endDate="2026-12-07",metrics="views",dimensions="day,creatorContentType",sort="day").execute()
for x in r.get("rows",[]): print(x)
