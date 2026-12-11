import json,statistics as S,datetime as dt
a={o["id"]:o for o in json.load(open("agg.json"))}
daily={'11-17':1149,'11-18':1097,'11-19':1364,'11-20':1284,'11-21':1397,'11-22':1404,'11-23':1403,'11-24':2631,'11-25':2766,'11-26':2555,'11-27':2590}
act=sum(daily.values()); rem=(dt.date(2027,2,14)-dt.date(2026,11,27)).days
print("actual 11/17-27",act,"remain days",rem)
for nm,rate in (("28d",47858/28),("7d",14746/7),("D4days",(2631+2766+2555+2590)/4)):
    print(nm,round(rate),"proj shorts90 at 2/14",round(act+rate*rem))
print("need/day for 300k",round((300000-act)/rem),"for 1M",round((1000000-act)/rem))
print("subs: net28",8-4,"proj",round(24+4/28*rem,1),"gross-only",round(24+8/28*rem,1),"need/day to 50",round((50-24)/rem,2))
lm=6026; print("long h",round(lm/60,1),"proj28",round((lm+239/28*rem)/60,1),"proj7",round((lm+58/7*rem)/60,1),"need min/day to 150h",round((150*60-lm)/rem,1))
C1=["XnpPzG1ERco","Qk1k0JJCyAE","Z7ZIj6mrBGo","lIl_deIHrE0","5RekW-bgrB4","Jy27D8k9HwE","6cq_CVu_sz8","HYAvZDgu2mI"]
OT=["OD7nJkdkB0M","h1i3_HsIsmQ","3qdS3FVuX_8","Ke2zw5ZPiA0","adtWAjiQlnQ","gkdeigFmqug","Z577uA8RdyY","Ft6HR0-36rA","oXeLGa2taWo"]
def summ(ids,nm):
    f2=[a[i]["f2"] for i in ids]; v=[a[i]["views"] for i in ids]; ap=[a[i]["avp"] for i in ids]; c=[a[i]["com"] for i in ids]; r=[a[i]["r30"] for i in ids]
    print(nm,len(ids),"f2 med",S.median(f2),"range",min(f2),max(f2),"views med",S.median(v),"avp med",round(S.median(ap),1),"r30 med",S.median(r),"com med",S.median(c),"com",c, ">=1500 f2",sum(x>=1500 for x in f2))
summ(C1,"C1"); summ(OT,"other")
OT_nogk=[i for i in OT if i!="gkdeigFmqug"]; summ(OT_nogk,"other(no gkde)")
AM=["adtWAjiQlnQ","6cq_CVu_sz8","Ft6HR0-36rA","HYAvZDgu2mI"]; PM=["gkdeigFmqug","Z577uA8RdyY","oXeLGa2taWo"]
PRE=["OD7nJkdkB0M","Z7ZIj6mrBGo","lIl_deIHrE0","h1i3_HsIsmQ","5RekW-bgrB4","3qdS3FVuX_8","Ke2zw5ZPiA0","Jy27D8k9HwE"]
summ(AM,"D am"); summ(PM,"D pm"); summ(PRE,"pre 11/16-23 am")
