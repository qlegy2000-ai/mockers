"""Rewrite the description of all tote products. Dry run by default; --run applies."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'catalog-build'))
sys.path.insert(0, os.path.join(HERE, '..', '..'))
from shopify_upload_file import gql
TITLES = json.load(open(f'{HERE}/titles.json'))
BODY = """<p><strong>{t}</strong> on a premium deep-black tote. Carries your stuff and your opinion.</p>
<ul>
<li><strong>Fabric:</strong> 100% cotton gabardine in deep black</li>
<li><strong>Premium quality:</strong> dense, smooth twill weave with a clean, sharp look</li>
<li><strong>Made for:</strong> college, uni, the beach, the gym and everyday carry</li>
<li><strong>Print:</strong> original Mockers design, centred on the front</li>
<li><strong>Made to order:</strong> printed just for you</li>
<li><strong>Egypt:</strong> free delivery, cash on delivery available</li>
</ul>
<p><strong>Care:</strong> wash inside out in cold water, hang to dry, do not iron over the print.</p>"""
M = 'mutation($p:ProductUpdateInput!){productUpdate(product:$p){userErrors{field message}}}'
run = '--run' in sys.argv
errs = 0
for c in json.load(open(f'{HERE}/created.json')):
    html = BODY.format(t=TITLES[c['design']])
    if not run:
        print(c['handle']); print(html); break
    r = gql(M, {'p': {'id': c['id'], 'descriptionHtml': html}})
    e = r['productUpdate']['userErrors']
    if e: errs += 1; print(c['handle'], e)
print('errors', errs) if run else None
