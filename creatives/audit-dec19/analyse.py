import json, re, collections
P = json.load(open('products.json'))
TARGET = {"Hoodie":["Black","Offwhite","Purple","Aegean Blue","Iron Grey"],
 "Sweatshirt":["Black","Offwhite","Dark Green","Dark Blue","Beetroot Purple"],
 "Oversized Heavy Premium":["Black","White","Beetroot Purple","Dark Green"],
 "Oversized Light-Soft":["Black","White","Aegean Blue","Burgundy","Pink"],
 "Regular Fit T-Shirt":["Black","White","Burgundy","Aegean Blue"]}
SHORT={"Hoodie":"HD","Sweatshirt":"SW","Oversized Heavy Premium":"HV","Oversized Light-Soft":"LS","Regular Fit T-Shirt":"RF"}
def design(t):
    t=re.sub(r'\s*-?\s*(Oversized )?(Hoodie|Sweatshirt|Heavy Premium( T-Shirt)?|Light-Soft( T-Shirt)?|Regular Fit( T-Shirt)?|T-Shirt)\s*$','',t,flags=re.I)
    return re.sub(r'\s+Oversized$','',t.strip()).upper().strip(' -')
extra=collections.Counter(); missing=collections.Counter(); designs=collections.defaultdict(dict)
src=collections.Counter(); per=[]
for p in P:
    ty=p["productType"]; d=design(p["title"]); designs[d][SHORT[ty]]=p
    media={m["id"]:(m.get("image") or {}).get("url","") for m in p["media"]["nodes"]}
    sale=[c for c,v in p["colours"].items() if v["sale"]]
    for c in sale:
        if c not in TARGET[ty]: extra[(SHORT[ty],c)]+=1
    for c in TARGET[ty]:
        if c not in sale: missing[(SHORT[ty],c)]+=1
    for c in sale:
        ms=p["colours"][c]["media"]; u=media.get(ms[0],"") if ms else ""
        f=u.split('/')[-1].split('?')[0]
        if not u: k="NO PHOTO"
        elif re.search(r'_(M|F)\.jpg$',f): k="1 Dec recoloured AI blank (_M/_F)"
        elif '__' in f: k="redone Dec 9-17 (tee-redo / colour-redo)"
        else: k="other (owner / older / Placeit)"
        src[(SHORT[ty],k)]+=1
        per.append(dict(design=d,line=SHORT[ty],handle=p["handle"],colour=c,kind=k,file=f,url=u))
json.dump(per,open('per_colour.json','w'),indent=0)
print("ON SALE but NOT in owner list:"); [print(" ",k,v) for k,v in sorted(extra.items())]
print("In owner list but NOT on sale (products count):"); [print(" ",k,v) for k,v in sorted(missing.items())]
print("Photo source of on-sale colours:"); [print(" ",k,v) for k,v in sorted(src.items())]
full=[d for d,v in designs.items() if len(v)==5]; part={d:sorted(set(SHORT.values())-set(v)) for d,v in designs.items() if len(v)<5}
print(len(designs),"designs;",len(full),"on all 5 lines;",len(part),"missing lines")
json.dump(part,open('missing_lines.json','w'),indent=1)
for d,m in sorted(part.items()): print(" ",d,"missing",m)
