# Driver-based December forecast (1-31 Dec 2026). All EGP.
import math, json
CM = 0.48   # contribution margin on revenue after item cost, free shipping, free-tee share, 20% UGC use (200), 7.5% COD refusals
weeks = [("W1 1-7 Dec",7),("W2 8-14",7),("W3 15-21",7),("W4 22-31",10)]
S = {
 # daily ad budget per week (only if previous week's gate passed), base CPA at 400/day, AOV, CPA elasticity per budget doubling
 "Weak":     dict(budget=[400,400,400,400],   cpa0=550, aov=1850, el=0.12, email=6,  infl=3,  organic=13000),
 "Base":     dict(budget=[400,800,1500,2000], cpa0=400, aov=2100, el=0.12, email=12, infl=6,  organic=15000),
 "Strong":   dict(budget=[500,1000,2000,3000],cpa0=280, aov=2250, el=0.10, email=22, infl=12, organic=18000),
}
out={}
for name,p in S.items():
    rows=[]; tot=dict(spend=0,orders=0,rev=0)
    for (wk,days),b in zip(weeks,p["budget"]):
        spend=b*days; cpa=p["cpa0"]*(1+p["el"]*math.log2(b/400)) ; o=spend/cpa; rev=o*p["aov"]
        rows.append((wk,b,spend,round(cpa),round(o),round(rev)))
        tot["spend"]+=spend; tot["orders"]+=o; tot["rev"]+=rev
    em=p["email"]*p["aov"]; inf=p["infl"]*p["aov"]; org=p["organic"]*31/30
    total=tot["rev"]+em+inf+org
    infl_cost= (6 if name!="Weak" else 3)*515*2
    contrib= total*CM - tot["spend"] - infl_cost
    first3 = sum(r[5] for r in rows[:3]) + (em+inf)*0.75 + org*21/31
    spend3 = sum(r[2] for r in rows[:3])
    out[name]=dict(rows=rows,ad_spend=tot["spend"],ad_orders=round(tot["orders"]),ad_rev=round(tot["rev"]),email=round(em),infl=round(inf),organic=round(org),
                   total=round(total),mer=round(total/tot["spend"],1),contrib=round(contrib),first3=round(first3),spend3=spend3)
for k,v in out.items():
    print(f"\n== {k}: Dec total {v['total']:,} | ad spend {v['ad_spend']:,} | MER {v['mer']}x | contribution after ads+seeding {v['contrib']:,} | first 3 weeks {v['first3']:,} on {v['spend3']:,} spend")
    for r in v["rows"]: print("  ",r)
    print("   email",v["email"],"influencers",v["infl"],"organic",v["organic"],"ad orders",v["ad_orders"],"ad rev",v["ad_rev"])
# what it takes for 500k in December
for cpa,aov in [(250,2250),(300,2100),(350,2000)]:
    need_ad_rev=500000-20000-18*2100-10*2100
    spend=need_ad_rev/aov*cpa
    print(f"500k needs ad revenue {need_ad_rev:,.0f} -> {need_ad_rev/aov:.0f} ad orders -> spend {spend:,.0f} at CPA {cpa}, AOV {aov}")
json.dump(out,open('/tmp/claude-0/-home-user-mockers/dd0bf87d-ebca-5fbf-842c-46ca251c415d/scratchpad/forecast.json','w'))
