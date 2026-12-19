import json, collections, re
from analyse import TARGET, SHORT, design  # re-runs analyse prints; fine
P=json.load(open('products.json'))
LIGHT={"White","Offwhite","Pink"}
YELLOW=["DISAPPOINTED","JUDGEMENTAL","MY THERAPIST","OLD PEOPLE","STOP WARS","MOANA","FIVE BEERS","CHOOSE VIOLENCE","ANTI-STALKING","ANTI STALKING","MIDDLE FINGERS","WORD FILTER","WTF","NATIONAL PSYCHOTIC","FUNNY HOW","PROS","KILL BIC","NICEST ASSHOLE","PERSONALITY DISORDER","LIES","ITALIEN","BOOOOOBS","THERAPY","FRIENDLY"]
by=collections.defaultdict(list)
for p in P: by[design(p["title"])].append(p)
rows=[]; tot=collections.Counter()
for d,ps in sorted(by.items()):
    sale={(SHORT[p["productType"]],c) for p in ps for c,v in p["colours"].items() if v["sale"]}
    L=any(c in LIGHT for _,c in sale); D=any(c not in LIGHT for _,c in sale)
    gaps=[]
    for p in ps:
        ln=SHORT[p["productType"]]
        for c in TARGET[p["productType"]]:
            if ln=="HV" and c=="Dark Green": continue
            if c in LIGHT and not L: continue
            if c not in LIGHT and not D: continue
            if c=="Pink" and any(y in d for y in YELLOW): continue
            if (ln,c) not in sale:
                gaps.append(f"{ln} {c}"); tot[ln]+=1
    if gaps: rows.append((d,"light+dark" if L and D else ("light only" if L else "dark only"),gaps))
print("\nUNEXPECTED GAPS (design is sold in that ink family elsewhere but this colour is off):",sum(tot.values()),dict(tot))
for r in rows: print(" ",r[0],"|",r[1],"|",", ".join(r[2]))
json.dump(rows,open('gaps.json','w'),indent=1)
