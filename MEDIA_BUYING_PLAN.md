# Mockers: Media Buying Plan (Dec 2026, 10k EGP test)

Built from our own data: 12 months of Meta spend, 60 days of store sales, unit costs and the owner's offers.
Goal: the most profitable orders per pound spent, then scale only what is proven.

---

## 1. The maths first (why this plan looks the way it does)

**Unit cost: hoodie/sweatshirt ~515 EGP, any tee 400 EGP (incl. print + packaging). Free shipping costs us ~80 EGP per order (Cairo/Giza; up to 205 for far zones). COD refusals 5-10%.**

| Basket | Price | Margin after item cost + free shipping | Max we can pay Meta and still profit |
|---|---|---|---|
| 1 Regular tee | 679 | 199 | ~0: never advertise tees alone |
| 1 Oversized heavy tee | 930 | 450 | ~250 |
| 1 Sweatshirt | 1,499 | 904 | ~600 |
| 1 Hoodie | 1,599 | 1,004 | ~650 |
| 2 Sweatshirts + free tee | 2,998 | 1,488 | ~1,000 |
| 2 Hoodies + free tee | 3,198 | 1,688 | ~1,100 |

With the 200 EGP post discount (no minimum, owner decision): a tee-only order breaks even (199 - 200), every hoodie/sweatshirt order stays clearly profitable.

- **Target CPA: 350 EGP. Kill line: 600 EGP.** Our best-ever ads ran 192-410 CPA, so 350 is realistic, not hopeful.
- **Ads sell hoodies and sweatshirts only.** Tees appear only as the free gift or an add-on.
- **Target ROAS: 4x or better** on purchase value (break-even is about 1.6-2x).

### Offer tweaks (small changes, big effect)
1. **Free shipping, no minimum:** keep it. For COD buyers it removes the last objection. It's the headline of every ad.
2. **Free tee above 3,000:** set the threshold to **2,990 EGP**. 2 sweatshirts = 2,998, so then *any two winter pieces* qualify. "Buy any 2 hoodies/sweatshirts, get a tee free" is a much easier sentence to sell than a number. The gift tee costs us 515 but lifts the order margin from ~950 to ~1,400.
3. **200 EGP for an Instagram post (no minimum, owner decision):**
   - The post must be **public, tag @mockers.eg, and stay up 30 days**. The DM must arrive **before the order ships** (we reduce the COD amount). Otherwise it becomes a code for the next order (which also brings repeat orders).
   - This offer is our **free content engine.** Every post is ad creative (reshare with permission), and we have no content production.

---

## 2. Before spending 1 pound (blockers, ~1 day)

| # | Fix | Who | Why |
|---|---|---|---|
| 1 | Raise the **Meta account spend limit** (Billing → Account spending limit) | Owner | Nothing has delivered since 24 Nov. |
| 2 | **Turn off** 11/12 sales, Awareness, Engagement, Catalog and "Mac Comedian" campaigns | Owner / Claude with OK | They spent ~3.85k for 0 sales. |
| 3 | Shopify: Egypt shipping rate → **0 EGP** | Claude (with OK) | Free shipping must match the ad. |
| 4 | Shopify automatic discount: **free tee on orders ≥ 2,990** (Buy X get Y) | Claude (with OK) | Mechanism for the bundle. |
| 5 | Announcement bar: "FREE SHIPPING • 2 hoodies/sweatshirts = FREE TEE"; free-tee progress line in cart | Claude (with OK) | Lifts order value without ad spend. |
| 6 | Turn on **WhatsApp chat** + the hidden **story-reviews** section (once stories are uploaded) | Claude (with OK) | Trust for COD buyers; add-to-cart fell 5.5% → 3.2%. |
| 7 | Pin an Instagram highlight "200 EGP OFF": how the post offer works | Owner | Explains the UGC offer in one tap. |
| 8 | Upload past customers (2H + JEX sheets, ~800 phones) as a **Meta Custom Audience** in Ads Manager | Owner | Cheapest buyers are past buyers. Meta hashes the list; it never goes into our repo. |

---

## 3. Free sales first (0 EGP spend)

WhatsApp is parked for now (owner, 28 Nov).
- **Instagram stories daily:** 1 design close-up, 1 customer repost, 1 offer reminder.
- **Reshare every customer post** that comes in for the 200 EGP offer (social proof, plus content for ads).

## 4. Campaign structure (Meta, 3 campaigns only)

Small budgets die when split thin. So: few ad sets, broad targeting, let the pixel (Purchase EMQ 8/10) do the work.

**Location: all of Egypt** (shipping is free nationwide; Meta finds the buyers, 76% are Cairo). **Age 22-45 as a suggestion.** No international.

### A. SCALE: "Winners" (Advantage+ Sales / ASC), 55% of budget
- Objective Sales → Purchase. One campaign, broad audience. Existing customers capped at 20%.
- **Reuse the winning posts by post ID** (keeps their likes/comments): the 30.6s reel (video 27146229395058380, ~177 purchases across 3 ads, CPA 192) and the 6.6s "Special discounts" reel (CPA 319). Swap the first-frame text and caption to the new offer.
- Add the 2 best new creatives from Campaign B every week.
- **Don't relaunch/duplicate to "reset":** edits and constant relaunches are what wrecked Jun-Oct (CPM 80 → 158).

### B. TEST: "Creative lab" (ABO), 30% of budget
- One ad set, broad Cairo/Giza, Purchase optimisation, **3-4 ads at a time**, one new concept each:
  1. **"Design is the joke":** 9:16 reel, 6-8 designs, each print full-screen and readable for 1.5s, end card "Free shipping • 2 pieces = free tee". (Built from our mockups + artwork; this matches the winning reel's style.)
  2. **"Pick your personality":** carousel of 5 hoodie designs by theme (The Office, Breaking Bad, overthinkers, introverts, sarcasm).
  3. **Bundle maths:** "2 hoodies 3,198 + tee worth 930 = FREE + shipping FREE" static/reel.
  4. **UGC/reviews:** customer story screenshots + real posts (as they arrive from the 200 EGP offer).
- Hook rule: the print must be **large and readable in the first second**; text overlay names the joke, not the product.

### C. RETARGET + PAST BUYERS, 15% of budget
- Audiences: site visitors 30 days, add-to-cart 14 days, IG engagers 60 days, past-customer list. Exclude purchasers 7 days.
- Message: "Still thinking? Free shipping, cash on delivery, 2 pieces = free tee." + reviews creative.

---

## 5. Budget: start at 10k, then let the results pay for the scale-up (v2, 29 Nov)

The 10k is the **test money only**. From week 2 the budget is raised **only if last week's numbers earned it** (COD cash comes back ~7-10 days after each order, so each week's growth is paid by the week before).

| Week | Daily budget if gate passed | Gate to unlock this week (previous 7 days) | If the gate fails |
|---|---|---|---|
| W1 1-7 Dec | 400 | (test) | - |
| W2 8-14 Dec | 800 | CPA ≤ 450 and Shopify sales ÷ Meta spend ≥ 4 | stay at 400, swap the losing ads |
| W3 15-21 Dec | 1,500 | CPA ≤ 450 and ratio ≥ 4 | stay at last week's level |
| W4 22-31 Dec (New Year push) | 2,000-3,000 | CPA ≤ 450 and ratio ≥ 4 | stay at last week's level |

Max total December spend in the best case: ~55k, but never more than the previous week has paid back. Budget split stays ~50% Scale / 30% Test / 20% Retarget.

### New levers in v2 (all cheap, most free)
1. **Shopify Email to past customers (free up to 10,000 emails/month):** 3 sends (1 Dec launch, 10 Dec "2 pieces = free tee", 22 Dec "last order day for New Year"). Expected 12-22 orders.
2. **Abandoned-checkout emails** switched on (Shopify automation, free): recovers 5-10% of abandoned checkouts.
3. **Micro-creator seeding:** 6 Egyptian pop-culture/meme creators (5k-50k followers), 2 pieces each (~6k cost in product), in exchange for 1 reel + story with the 2-piece offer. Their reels become our best ads (Partnership ads), the cheapest way to get the video style that sold best for us.
4. **Gift angle for December:** "the gift for your sarcastic friend" creative + caption; New Year deadline in the last 10 days ("order by 26 Dec to wear it on New Year's Eve").
5. **Bigger orders:** free tee at 2 pieces, then suggest the 199 flask in cart. Target average order 2,100+ (was 1,676).
6. **More new ads every week:** 3 new ads weekly (customer posts from the 200 EGP offer + mockups); kill rules in section 6 decide.
7. **Lookalikes:** 1% lookalike of buyers + the uploaded past-customer list as audience suggestions in Campaign A.

## 6. Rules (no feelings, just numbers)

**Kill an ad when:**
- spent 350 (1 target CPA) with **no add-to-cart**, or
- spent 700 (2x CPA) with **no purchase**, or
- CTR (link) < 0.8% after 3,000 impressions.

**Scale when:**
- an ad set has CPA ≤ 300 for **3 days in a row** → +20% budget, max once every 48h.
- a test creative has CPA ≤ 350 with 2+ purchases → move it into Campaign A (by post ID).

**Never:**
- edit a winning ad (copy it instead), or restart campaigns to "refresh",
- run awareness/engagement for sales,
- advertise tees alone.

**Every morning (5 min):** spend, purchases, CPA, CTR, CPM, add-to-cart rate, and **blended MER = Shopify total sales ÷ Meta spend** (the honest number; Meta over/under-counts COD).

---

## 7. Forecast v2 (29 Nov model: `forecast_dec.py`, calibrated to our own history)

Sales = paid (spend ÷ cost per order × average order) + email to past customers + creator seeding + organic floor. Cost per order rises ~10-12% each time the budget doubles.

| December 1-31 | Weak (gate fails, stay at 400/day) | Base (= Dec 2025 level) | Strong (= Mar-May 2026 level) |
|---|---|---|---|
| Cost per order (start → end) | 550 | 400 → 510 | 290 → 360 |
| Average order | 1,850 | 2,100 | 2,250 |
| Meta spend | 12.4k | 38.9k | 54.5k |
| Paid orders | 23 | 80 | 158 |
| Paid sales | 42k | 168k | 355k |
| Email to past customers | 11k | 25k | 50k |
| Creator seeding | 6k | 13k | 27k |
| Organic | 13k | 16k | 19k |
| **Total December sales** | **~72k** | **~221k** | **~450k** |
| Sales ÷ ad spend | 5.8x | 5.7x | 8.3x |
| **Left after all costs + ads** | **~+19k** | **~+61k** | **~+155k** |
| First 3 weeks only | ~50k | ~125k | ~238k |

**What 500k in a month needs:** ~190-210 paid orders → 47k-74k of ad spend at a cost per order of 250-350 and an average order of 2,000-2,250, plus email and creators. That is the Strong column plus about 10% more. It is only possible if the week-1 numbers come in at the Strong level, and the weekly gates are what protect the money if they don't.

Most likely outcome: **Base (~220k in December)**: 3x the November run-rate, profitable at every step.

## 7b. What is built (28 Nov 2026)

**Store (live):** automatic discount "FREE SHIPPING (Egypt)" (no minimum); automatic "FREE TEE with 2 hoodies/sweatshirts (2,990+)" (any tee type, customer adds the tee, it drops to 0; tested in cart); announcement bar on every page. Script: `setup_offers.py`. Theme backup: `live-backup/theme-20261128/header-group.json`.

**Meta (drafts, not published, 400 EGP/day total):**
| Campaign | ID | Budget | Ad set | Ads |
|---|---|---|---|---|
| DEC26 / A Scale / Sales / Winter | 120249657970910701 | 190/day (CBO) | Egypt, 21+, age 22-45 as suggestion, Purchase | A1 new reel "Design is the joke" (14s); A2 best-ever video with winter copy |
| DEC26 / B Creative Test / Sales | 120249657971010701 | 150/day (ad set) | same | B1 carousel of 8 best sellers; B2 bundle static (4:5 + 9:16) |
| DEC26 / C Retarget / Sales | 120249657971040701 | 60/day (CBO) | Site visitors / ATC / buyers 120d only | C1 bundle; C2 carousel |

Old campaigns paused: "Mac Comedian" and the "Everyone else is boring" boost. Creative files: built by `build_ad_creatives.py` from the website mockups.

## 8. Division of work

| Claude | Owner |
|---|---|
| Build reels/carousels from mockups + artwork (no AI, no Canva credits) | Raise Meta spend limit, approve campaigns before they go live |
| Shopify: free shipping, free-tee discount, announcement bar (done 28 Nov); reviews section when stories are uploaded | Upload customer list to Meta (optional) |
| Set up campaigns as **paused drafts** in Meta for review | Handle UGC DMs (200 EGP) and reshare posts |
| Daily numbers + kill/scale calls | Post daily stories |

## 9. SAME SHIT DIFFERENT YEAR: gift-season push (owner request 1 Dec 2026). Status: PROPOSED, not live

**Why this design:** the joke *is* the New Year. It works for Christmas, New Year's Eve and Coptic Christmas, so one creative set runs 3 Dec to 2 Jan.

**Gift windows in Egypt (delivery takes up to 4–5 days):**
| Occasion | Date | Order-by date in the ads |
|---|---|---|
| Western Christmas (expats, Catholics/Protestants, Secret Santa / office gift swaps) | 25 Dec | 20 Dec |
| New Year's Eve (everyone; biggest window) | 31 Dec | 26 Dec |
| Coptic Christmas (most Egyptian Christians) | 7 Jan | 2 Jan |

**Structure:** new campaign `DEC26 D | SSDY Gifting`, Sales objective, Purchase on Mockers Pixel, ad-set budgets.
- **D1 Gift-givers (prospecting), 110 EGP/day:** Egypt, 22–45, Advantage+ audience with suggestions: Gifts, Christmas, New Year, Secret Santa, Online shopping, plus the existing pop-culture interests. Excludes purchasers (last 180 days). Creatives: reel (9:16), feed static (4:5), carousel (1:1).
- **D2 Warm gift reminder, 40 EGP/day:** website visitors and add-to-carts 120d, IG/FB engagers 365d, past-buyer customer list (owner uploads in Ads Manager; never stored in the repo). Creatives: carousel with the order-by card, feed static.
- **Copy rotation:** until 20 Dec "Christmas"; 21–26 Dec "New Year's Eve"; 27 Dec–2 Jan "Coptic Christmas / start 2027 honest". Change the primary text only, never the creative, so learning is not reset.
- Budget: 150 EGP/day × 31 days ≈ 4,650 EGP. Needs the owner's OK and a top-up. Funded partly by pausing B3 (price drop: 0 clicks so far).
- Same kill rules as section 6. Push the hoodie and sweatshirt only; no tee discounts.
- Creatives (built 1 Dec from the live product mockups): scratchpad `ssdy/out/`, i.e. `1_feed_4x5.jpg`, `2_card0-5.jpg`, `3_reel_9x16.mp4`.
- **Audiences ready (1 Dec):** customer list `mockers_past_buyers.csv` (id 120249705103960701, 759 phones from the 2H and JEX courier sheets, uploaded by the owner); lookalike EG 1% (id 120249705108550701). D2 includes past buyers; D1 excludes them and adds the lookalike as a signal. The working CSV was deleted after upload; no customer data is in the repo.


## 10. 2 Dec 2026 update (owner: card limit 3,000 EGP, stop what doesn't work, make better ads)
- Paused: campaign B (507 EGP, 0 add-to-cart), A1 reel (0 clicks), C1 bundle (0 add-to-cart). B1 paused 1 Dec (kill rule).
- Running: A2 best-ever video (665 EGP, 3 purchases, CPA ~222, CTR 4%) and C2 retarget carousel (210 EGP, 2 purchases, CPA ~105). 250 EGP/day.
- Hard cap: campaign spend caps A 2,721.58 / C 1,257.22 EGP = exactly 3,000 EGP new spend; delivery stops automatically at the cap. Never raise caps without the owner.
- Lesson: only video (A2) and retargeting worked; static/creative-lab ads bought clicks, no carts. New ads must be short videos built like the best ad (hook in 2s, print readable, price + free shipping).
