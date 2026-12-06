"""Build noon ContentService/PricingService payloads from reports/marketplace/noon_batch1.csv.

One noon product = one design + garment + colour, its sizes as SKUs.
One noon group per design + garment, varying by colour_name.
Writes JSON to the path given (default ./noon_payloads.json). Nothing is sent: the noon MCP
connector does the writes after the owner's OK.
"""
import csv, json, sys, collections

SRC = "reports/marketplace/noon_batch1.csv"
CAT = {"Hoodies": "apparel-hoodies_sweatshirts-hoodie", "Sweatshirts": "apparel-hoodies_sweatshirts-sweatshirt"}
FAMILY = {"Black": "black", "Offwhite": "white", "Purple": "purple", "Beetroot Purple": "purple",
          "Aegean Blue": "blue", "Dark Blue": "blue", "Iron Grey": "grey", "Dark Green": "green"}
AR = {"Black": "أسود", "Offwhite": "أوف وايت", "Purple": "بنفسجي", "Beetroot Purple": "بنفسجي بنجري",
      "Aegean Blue": "أزرق إيجه", "Dark Blue": "كحلي", "Iron Grey": "رمادي حديدي", "Dark Green": "أخضر داكن"}
SIZES = ["XS", "S", "M", "L", "XL", "2XL"]


def v(x, lang=None):
    d = {"value": x}
    if lang:
        d["language"] = lang
    return d


def build():
    rows = list(csv.DictReader(open(SRC, encoding="utf-8-sig")))
    prods = collections.OrderedDict()
    for r in rows:
        prods.setdefault((r["group_sku"], r["colour"]), []).append(r)
    products, groups, prices = [], collections.OrderedDict(), []
    for (grp, col), rs in prods.items():
        r0 = rs[0]
        hood = r0["category"].endswith("Hoodies")
        rs.sort(key=lambda r: SIZES.index(r["size"]))
        imgs = [u for u in dict.fromkeys(r0[k] for k in ("image_1", "image_2")) if u]
        title_ar = r0["title_ar"].rsplit(" - ", 1)[0] + " - " + AR[col]
        bullets_en = ["100% Egyptian cotton, double-layered fabric for extra warmth",
                      "Unisex oversized fit",
                      "Sarcastic slogan print, made to order in Egypt by Mockers",
                      "Sizes XS to 2XL"]
        bullets_ar = ["قطن مصري 100%، قماش طبقتين لدفء أكثر",
                      "مقاس أوفرسايز للجنسين",
                      "طباعة عبارة ساخرة، تُصنع حسب الطلب في مصر بواسطة Mockers",
                      "المقاسات من XS إلى 2XL"]
        attrs = {
            "product_title": {"values": [v(r0["title_en"], "LANGUAGE_EN"), v(title_ar, "LANGUAGE_AR")]},
            "long_description": {"values": [v(r0["description_en"], "LANGUAGE_EN"),
                                            v("هودي/سويت شيرت أوفرسايز من Mockers بعبارة ساخرة. قطن مصري 100%، قماش طبقتين، مقاس أوفرسايز للجنسين. مطبوع في مصر.", "LANGUAGE_AR")]},
            "feature_bullet": {"values": [dict(v(b, "LANGUAGE_EN"), sort=i + 1) for i, b in enumerate(bullets_en)]
                                         + [dict(v(b, "LANGUAGE_AR"), sort=i + 1) for i, b in enumerate(bullets_ar)]},
            "department": {"values": [v("unisex")]},
            "colour_name": {"values": [v(col, "LANGUAGE_EN"), v(AR[col], "LANGUAGE_AR")]},
            "colour_family": {"values": [v(FAMILY[col])]},
            "fit": {"values": [v("oversized")]},
            "material": {"values": [v("egyptian_cotton")]},
            "material_composition": {"values": [v("100% Cotton", "LANGUAGE_EN"), v("100% قطن", "LANGUAGE_AR")]},
            "neckline": {"values": [v("hooded_neck" if hood else "crew_neck")]},
            "sleeve_type": {"values": [v("long_sleeve")]},
            "pattern": {"values": [v("slogan")]},
            "occasion": {"values": [v("casual")]},
            "item_condition": {"values": [v("new")]},
            "item_pack_quantity": {"values": [v("single")]},
            "country_of_origin": {"values": [v("egypt")]},
            "sizing_standard": {"values": [v("international")]},
            "care_instructions": {"values": [v("machine_wash_at_30_c_do_not_bleach")]},
            "model_number": {"values": [v(grp)]},
        }
        products.append({"key": f"{grp}|{col}", "group": grp, "body": {
            "skus": [{"partner_sku": r["partner_sku"], "size": r["size"]} for r in rs],
            "brand": r0["brand"], "category": CAT[r0["category"].split(" > ")[-1]],
            "images": [{"url": u, "sort": i + 1} for i, u in enumerate(imgs)],
            "attributes": attrs}})
        groups.setdefault(grp, CAT[r0["category"].split(" > ")[-1]])
        prices += [{"partner_sku": r["partner_sku"], "country_code": "eg", "price": float(r["price_egp"]),
                    "is_active": True} for r in rs]
    return products, groups, prices


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "noon_payloads.json"
    p, g, pr = build()
    json.dump({"products": p, "groups": g, "prices": pr}, open(out, "w"), ensure_ascii=False, indent=1)
    print(f"{len(p)} products, {len(g)} groups, {len(pr)} SKU prices -> {out}")
    print(json.dumps(p[0]["body"], ensure_ascii=False)[:600])
