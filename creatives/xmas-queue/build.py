"""Build preview.html (static, local images) and mk-xmas-queue.liquid (Shopify section) from one markup."""
import json, html, os
D = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: open(os.path.join(D, f)).read()
CSS, JS, MK = rd('queue.css'), rd('queue.js'), rd('markup.html')
P = json.load(open(os.path.join(D, 'people.json')))
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">'
TXT = dict(KICKER='Now serving &middot; Gift season &middot; until 31 Dec',
           TITLE="Everyone's thinking it. <em>They're</em> wearing it.",
           BLURB="Gifts with opinions, for people who have them. Cheaper than therapy. Louder than a card.",
           TK_LABEL='Gift ticket', NOTE='Applied automatically at checkout.',
           CTA='Shop the gifts', INTERVAL='4500')
ROWS = [('Buy 3 hoodies / sweatshirts', '4th FREE', 0), ('Any 2 hoodies / sweatshirts', 'FREE tee', 0),
        ('Delivery all over Egypt', 'FREE', 1), ('Cash on delivery', 'Yes', 1)]
row = lambda l, v, i: f'<div class="mkq__row"><span class="mkq__mono" style="color:#6b6a66">{i:02d}</span><b>{l}</b><span class="d"></span><span class="v">{v}</span></div>'

# ---------- preview ----------
def split(t):
    d = t.split(' Oversized')[0]
    return d, t[len(d):].strip()
people, items = [], []
for p in P:
    d, g = split(p['title'])
    meta = f"{g} · {p['colour']}" + (' · back print' if p['back'] else '')
    url = f"https://mockers.shop/products/{p['handle']}"
    people.append(f'<div class="mkq__p" data-design="{html.escape(d)}" data-garment="{html.escape(g)}" data-meta="{html.escape(meta)}" data-price="LE {p['price']:,}" data-url="{url}"><img src="cutouts/{p["cut"]}" alt="{html.escape(d)} {html.escape(g)} in {p["colour"]}" draggable="false"></div>')
    items.append(f'<li><a class="mkq__item" href="{url}"><span class="mkq__thumb"><img src="cutouts/{p["cut"]}" alt=""></span><span><span class="mkq__mono" style="color:#6b6a66">{html.escape(g)}</span><span class="mkq__it-n" style="display:block">{html.escape(d)}</span><span class="mkq__it-row"><span class="mkq__mono">{p["colour"]} · LE {p["price"]:,}</span><span class="mkq__shop">SHOP</span></span></span></a></li>')
out = MK
for k, v in TXT.items(): out = out.replace('{{%s}}' % k, v)
out = out.replace('{{CTA_LINK}}', 'https://mockers.shop/collections/winter-collection')
out = out.replace('{{ROWS}}', ''.join(row(l, v, i + 1) for i, (l, v, _) in enumerate(ROWS)))
out = out.replace('{{PEOPLE}}', ''.join(people)).replace('{{ITEMS}}', ''.join(items))
open(os.path.join(D, 'preview.html'), 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Gift line preview</title>{FONTS}<style>body{{margin:0;background:#efede8}}{CSS}</style></head><body>{out}<script>{JS}</script></body></html>')

# ---------- liquid section ----------
LP = ('{%- for block in section.blocks -%}{%- assign p = block.settings.product -%}{%- if p and block.settings.image -%}'
      '{%- assign d = p.title | split: " Oversized" | first -%}{%- assign g = p.title | remove_first: d | strip -%}'
      '{%- capture meta -%}{{ g }} · {{ block.settings.colour }}{% if block.settings.back %} · back print{% endif %}{%- endcapture -%}'
      '<div class="mkq__p" {{ block.shopify_attributes }} data-design="{{ d | escape }}" data-garment="{{ g | escape }}" data-meta="{{ meta | strip | escape }}" data-price="{{ p.price | money_without_trailing_zeros | escape }}" data-url="{{ p.url }}">'
      '{{ block.settings.image | image_url: height: 1000 | image_tag: alt: "", draggable: "false", loading: "eager", height: 1000 }}</div>'
      '{%- endif -%}{%- endfor -%}')
LI = ('{%- for block in section.blocks -%}{%- assign p = block.settings.product -%}{%- if p and block.settings.image -%}'
      '{%- assign d = p.title | split: " Oversized" | first -%}{%- assign g = p.title | remove_first: d | strip -%}'
      '<li><a class="mkq__item" href="{{ p.url }}"><span class="mkq__thumb">{{ block.settings.image | image_url: height: 200 | image_tag: alt: "", loading: "lazy" }}</span>'
      '<span><span class="mkq__mono" style="color:#6b6a66">{{ g }}</span><span class="mkq__it-n" style="display:block">{{ d }}</span>'
      '<span class="mkq__it-row"><span class="mkq__mono">{{ block.settings.colour }} · {{ p.price | money_without_trailing_zeros }}</span><span class="mkq__shop">SHOP</span></span></span></a></li>'
      '{%- endif -%}{%- endfor -%}')
LR = ''.join(
    ('{%- if localization.country.iso_code == "EG" -%}' if eg else '') +
    '{%- if section.settings.r' + str(i) + '_l != blank -%}' + row('{{ section.settings.r%d_l }}' % i, '{{ section.settings.r%d_v }}' % i, i) + '{%- endif -%}' +
    ('{%- endif -%}' if eg else '')
    for i, (_, _, eg) in enumerate(ROWS, 1))
liq = MK.replace('{{PEOPLE}}', LP).replace('{{ITEMS}}', LI).replace('{{ROWS}}', LR)
for k in ['KICKER', 'TITLE', 'BLURB', 'TK_LABEL', 'NOTE', 'CTA']:
    liq = liq.replace('{{%s}}' % k, '{{ section.settings.%s }}' % k.lower())
liq = liq.replace('{{INTERVAL}}', '{{ section.settings.interval | times: 1000 }}').replace('{{CTA_LINK}}', '{{ section.settings.cta_link | default: "/collections/winter-collection" }}')
schema = {
 "name": "Mockers gift line", "tag": "div", "class": "mk-xmas-queue",
 "settings": [
  {"type": "text", "id": "kicker", "label": "Small top line", "default": "Now serving · Gift season · until 31 Dec"},
  {"type": "text", "id": "title", "label": "Heading (use <em> for the yellow word)", "default": "Everyone's thinking it. <em>They're</em> wearing it."},
  {"type": "text", "id": "blurb", "label": "Sub-text", "default": "Gifts with opinions, for people who have them. Cheaper than therapy. Louder than a card."},
  {"type": "text", "id": "tk_label", "label": "Ticket label", "default": "Gift ticket"},
 ] + sum([[{"type": "text", "id": f"r{i}_l", "label": f"Offer {i}" + (" (Egypt visitors only)" if eg else ""), "default": l},
           {"type": "text", "id": f"r{i}_v", "label": f"Offer {i} value", "default": v}] for i, (l, v, eg) in enumerate(ROWS, 1)], []) + [
  {"type": "text", "id": "note", "label": "Ticket note", "default": "Applied automatically at checkout."},
  {"type": "text", "id": "cta", "label": "Ticket button", "default": "Shop the gifts"},
  {"type": "url", "id": "cta_link", "label": "Ticket button link"},
  {"type": "range", "id": "interval", "label": "Seconds per person", "min": 3, "max": 8, "step": 0.5, "unit": "s", "default": 4.5},
 ],
 "blocks": [{"type": "person", "name": "Person in line", "settings": [
  {"type": "product", "id": "product", "label": "Product"},
  {"type": "image_picker", "id": "image", "label": "Cut-out photo (transparent PNG)"},
  {"type": "text", "id": "colour", "label": "Colour shown", "default": "Black"},
  {"type": "checkbox", "id": "back", "label": "Back print photo", "default": False}]}],
 "max_blocks": 12,
 "presets": [{"name": "Mockers gift line"}]}
section = (FONTS + '\n<style>' + CSS + '</style>\n' + liq + '\n<script>' + JS + '</script>\n{% schema %}\n' + json.dumps(schema, indent=1, ensure_ascii=False) + '\n{% endschema %}\n')
open(os.path.join(D, 'mk-xmas-queue.liquid'), 'w').write(section)
print('ok', len(section))
