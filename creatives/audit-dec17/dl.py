import json, os, hashlib, urllib.request, concurrent.futures as cf
ps = json.load(open('products.json')); os.makedirs('th', exist_ok=True)
jobs = []
for p in ps:
    for m in p["media"]["nodes"]:
        if not m.get("image"): continue
        u = m["image"]["url"]; f = 'th/' + m["id"].split('/')[-1] + '.jpg'
        if not os.path.exists(f): jobs.append((u + ('&' if '?' in u else '?') + 'width=360', f))
def get(j):
    u, f = j
    for _ in range(3):
        try:
            urllib.request.urlretrieve(u, f); return 1
        except Exception: pass
    return 0
with cf.ThreadPoolExecutor(24) as ex: print(sum(ex.map(get, jobs)), "of", len(jobs))
