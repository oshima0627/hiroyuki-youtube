import json
d=json.load(open("/workspace/hiroyuki-youtube/tmp_weekly_1207/raw.json"))
print("subs",d["channel"]["statistics"])
for nm in ("cur","prev","d28","d90","m12"):
    for k in ("type_","chan_"):
        x=d.get(k+nm); print(k+nm,x["cols"] if nm=="cur" and k=="type_" else "",x["rows"])
for nm in ("cur","prev"):
    t=d["traffic_"+nm]; print("traffic",nm,[r for r in t["rows"]][:10])
