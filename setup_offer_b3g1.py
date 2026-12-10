#!/usr/bin/env python3
"""Owner-approved 10 Dec 2026: automatic 'Buy 3 hoodies/sweatshirts, get the 4th FREE' (cheapest of the
4 is free, once per order) until 31 Dec 2026, running ALONGSIDE the free-tee offer and free shipping. Tested 10 Dec (draftOrderCalculate): the two BXGY offers do NOT stack, Shopify gives the customer the bigger one.
Also lets the existing free-tee BXGY combine with other product discounts (it was productDiscounts:false).
  SHOP=... TOKEN=proxy-injected python3 setup_offer_b3g1.py [--run]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shopify_upload_file import gql
DRY = "--run" not in sys.argv
cid = lambda h: gql('query($h:String!){ collectionByHandle(handle:$h){ id } }', {"h": h})["collectionByHandle"]["id"]
cols = [cid("hoodie"), cid("sweatshirt")]
FREE_TEE = "gid://shopify/DiscountAutomaticNode/1536636584105"
d = {"title": "BUY 3 HOODIES/SWEATSHIRTS, GET THE 4TH FREE", "startsAt": "2026-12-10T00:00:00+02:00",
     "endsAt": "2026-12-31T23:59:59+02:00", "usesPerOrderLimit": "1",
     "customerBuys": {"value": {"quantity": "3"}, "items": {"collections": {"add": cols}}},
     "customerGets": {"value": {"discountOnQuantity": {"quantity": "1", "effect": {"percentage": 1.0}}},
                      "items": {"collections": {"add": cols}}},
     "combinesWith": {"productDiscounts": True, "shippingDiscounts": True, "orderDiscounts": False}}
print("new:", d["title"], cols, d["startsAt"], "->", d["endsAt"])
print("update free tee", FREE_TEE, "combinesWith productDiscounts -> true")
if DRY: print("DRY RUN"); sys.exit()
r = gql("""mutation($d:DiscountAutomaticBxgyInput!){ discountAutomaticBxgyCreate(automaticBxgyDiscount:$d){
  automaticDiscountNode{ id } userErrors{ field message } } }""", {"d": d})["discountAutomaticBxgyCreate"]; print(r)
r = gql("""mutation($id:ID!,$d:DiscountAutomaticBxgyInput!){ discountAutomaticBxgyUpdate(id:$id, automaticBxgyDiscount:$d){
  automaticDiscountNode{ id } userErrors{ field message } } }""",
  {"id": FREE_TEE, "d": {"combinesWith": {"productDiscounts": True, "shippingDiscounts": True, "orderDiscounts": False}}})["discountAutomaticBxgyUpdate"]; print(r)
