#!/usr/bin/env python3
"""
Read-only Shopify order + product-cost extract for the Mockers media-buying audit.

  SHOP=mockers-shop.myshopify.com TOKEN=proxy-injected python3 shopify_readonly_extract.py

Guarantees
- Sends GraphQL *queries* only. Any document containing the word "mutation" is refused.
- Requests no customer names, emails, phones or street addresses. Customer IDs are
  replaced by a salted one-way hash (salt kept only in memory) so repeat buyers can be
  counted without storing identifiers.
- Writes row-level output ONLY to media-buying/private/ (git-ignored). Aggregates are
  produced separately by analyse_orders.py.
"""
import hashlib, json, os, re, secrets, sys, time, urllib.request, urllib.error

API = "2026-07"
HERE = os.path.dirname(os.path.abspath(__file__))
PRIVATE = os.path.join(HERE, "..", "private")
SALT = secrets.token_hex(16)


def gql_factory(shop, token):
    url = f"https://{shop}/admin/api/{API}/graphql.json"

    def gql(q, v=None):
        if re.search(r"\bmutation\b", q, re.I):
            raise SystemExit("REFUSED: mutation documents are not allowed in this tool")
        body = json.dumps({"query": q, "variables": v or {}}).encode()
        req = urllib.request.Request(url, data=body, headers={
            "X-Shopify-Access-Token": token, "Content-Type": "application/json"})
        for a in range(6):
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    out = json.load(r)
            except urllib.error.HTTPError as e:
                if e.code in (429, 500, 502, 503):
                    time.sleep(2 * (a + 1)); continue
                raise RuntimeError(f"HTTP {e.code}: {e.read()[:400].decode(errors='replace')}")
            if out.get("errors"):
                if "THROTTLED" in json.dumps(out["errors"]):
                    time.sleep(3); continue
                raise RuntimeError(json.dumps(out["errors"])[:600])
            return out
        raise RuntimeError("retries exhausted")
    return gql


ORDERS_Q = """
query($cursor: String) {
  orders(first: 50, after: $cursor, sortKey: CREATED_AT) {
    pageInfo { hasNextPage endCursor }
    nodes {
      name createdAt processedAt cancelledAt cancelReason closed test
      displayFinancialStatus displayFulfillmentStatus returnStatus
      paymentGatewayNames sourceName tags
      currentSubtotalPriceSet { shopMoney { amount currencyCode } }
      currentTotalPriceSet { shopMoney { amount currencyCode } }
      totalPriceSet { shopMoney { amount } }
      totalDiscountsSet { shopMoney { amount } }
      totalShippingPriceSet { shopMoney { amount } }
      totalRefundedSet { shopMoney { amount } }
      totalOutstandingSet { shopMoney { amount } }
      discountCodes
      shippingAddress { province countryCodeV2 }
      customer { id numberOfOrders }
      customerJourneySummary {
        customerOrderIndex daysToConversion
        firstVisit { source sourceType referrerUrl landingPage
          utmParameters { source medium campaign content term } }
        lastVisit { source sourceType referrerUrl landingPage
          utmParameters { source medium campaign content term } }
      }
      lineItems(first: 30) { nodes {
        title quantity sku
        originalUnitPriceSet { shopMoney { amount } }
        discountedTotalSet { shopMoney { amount } }
        variant { id title inventoryItem { unitCost { amount } } }
        product { id title productType handle }
      } }
    }
  }
}"""


def strip_url(u):
    """Keep path + utm/fbclid presence only; drop other query params."""
    if not u:
        return u
    base, _, qs = u.partition("?")
    keep = [p for p in qs.split("&") if p.split("=")[0].startswith("utm_")]
    flags = []
    if "fbclid=" in qs: flags.append("fbclid=1")
    if "gclid=" in qs: flags.append("gclid=1")
    return base + ("?" + "&".join(keep + flags) if keep or flags else "")


def main():
    shop, token = os.environ.get("SHOP"), os.environ.get("TOKEN")
    if not shop or not token:
        sys.exit("Set SHOP and TOKEN (TOKEN=proxy-injected in cloud sessions)")
    gql = gql_factory(shop, token)
    os.makedirs(PRIVATE, exist_ok=True)
    rows, cursor = [], None
    while True:
        d = gql(ORDERS_Q, {"cursor": cursor})["data"]["orders"]
        for o in d["nodes"]:
            c = o.pop("customer") or {}
            o["customer_hash"] = hashlib.sha256((SALT + (c.get("id") or "")).encode()).hexdigest()[:12] if c.get("id") else None
            o["customer_lifetime_orders"] = c.get("numberOfOrders")
            cj = o.get("customerJourneySummary") or {}
            for k in ("firstVisit", "lastVisit"):
                v = cj.get(k) or {}
                for f in ("referrerUrl", "landingPage"):
                    if v.get(f): v[f] = strip_url(v[f])
            rows.append(o)
        if not d["pageInfo"]["hasNextPage"]:
            break
        cursor = d["pageInfo"]["endCursor"]
    out = os.path.join(PRIVATE, "orders_readonly.json")
    json.dump({"extracted_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "shop": shop, "api": API, "orders": rows}, open(out, "w"), indent=1)
    print(f"{len(rows)} orders -> {out}")


if __name__ == "__main__":
    main()
