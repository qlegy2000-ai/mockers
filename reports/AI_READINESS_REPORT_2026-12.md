# Mockers: AI readiness report and improvement plan

Scope: the whole Mockers business, assessed as one unit (owner's choice; Mockers is run solo).
Prepared 17 Dec 2026 for the founder/owner. Plan only: nothing on the live store or the ad account was changed.

---

## 1. Summary

**Headline:** Mockers scores **3.4 / 5**. The owner already uses AI daily and checks the output, but it runs on personal accounts, and profit data is missing, so the two biggest time sinks can't be fully handed to AI yet.

**First move:** move the AI subscription and its connectors (Shopify, Meta Ads, Canva, CodeWords) onto an account Mockers owns and pays for, and write a one-page AI and customer-data rule sheet. This takes about a day.

**Why first:** both ranked pains (ads, cash and profit) are tagged *Fix first*, and they are blocked by the same two scores: Tools 2 and Governance 2. One fix unlocks both. Together the two pains are worth about **31 hours a month (≈ EGP 15,600)** once running.

| | Score |
|---|---|
| Data | 3 |
| Skills | 5 |
| Governance | 2 |
| Tools | 2 |
| Will to change | 5 |
| **Average** | **3.4** |

---

## 2. Company and context

- **Company match: `matched`.** Public web search found nothing for "Mockers". The owner's own store and repo confirm it: `mockers-shop.myshopify.com` / mockers.shop is an Egyptian sarcastic-slogan apparel brand (hoodies, sweatshirts, oversized and regular tees), print on demand, Shopify Basic, EGP.
- **Live data checked (read-only, 17 Dec 2026):**
  - **Shopify:** 29 orders since 26 Nov (6 unfulfilled and pending payment, plus 1 paid order waiting to ship); 2 cancellations in the last 48 orders.
  - **Product costs:** none of the 250 active variants checked has a unit cost.
  - **COD:** of the 23 orders fulfilled since 13 Nov, 16 still show payment "pending". Delivered cash orders are not being reconciled in Shopify.
- **Meta:** the Mockers ad account is "Business Monkeys - Mockers Insights".
  - **Last 90 days:** about EGP 42k spent for 62 purchases (≈ EGP 680 per purchase).
  - **December campaigns:** DEC26 A Scale returned 5.3× (EGP 5,170 spent, 12 purchases) and DEC26 C Retarget 5.5× (EGP 1,105, 3 purchases).
  - **Clutter:** the account holds about 100 paused, duplicate or never-run campaigns.
- **How the business runs (industry research):** Egyptian online fashion still runs mostly on cash on delivery. Refused COD orders and returns are the main hidden cost. Usual fixes are pre-delivery confirmation and address checks, plus fast courier cash remittance.
- **AI in small apparel e-commerce (research):** the usual uses are product descriptions, customer-service replies and producing many ad variants. Advice is to start with one narrow task and check accuracy by hand. Evidence of results for small apparel brands is thin (mostly vendor claims).
- **Market notes (check with your legal team):**
  - **Data protection:** Egypt's Personal Data Protection Law 151/2020 requires explicit consent to process personal data. Its Executive Regulations (Decision 816/2025, issued 1 Nov 2025) start a one-year compliance period.
  - **Electronic marketing:** law-firm commentary says it needs prior consent, a licence, sender identification and a free opt-out. This matters before using the customer list for SMS, email or WhatsApp marketing.
  - **AI rules:** the National Generative AI Guidelines (March 2026) are non-binding. No binding AI law was found.
- **AI tools in Egypt:**
  - **Usage:** ChatGPT holds about 75% of chatbot use, Gemini about 15%, Claude about 2% (StatCounter, May 2026).
  - **Price:** ChatGPT Plus is listed at about EGP 1,000 a month (third-party source).
  - **Egyptian Arabic:** the government tools Karnak and Bel Masry target Egyptian colloquial Arabic. No independent check of ChatGPT, Claude or Gemini quality on Egyptian Arabic was found.

---

## 3. Scorecard

Anchors: Data 1 = paper or heads, 3 = scattered Excel files, 5 = one clean, accessible system. Skills 1 = nobody uses AI, 3 = a few use it for their own tasks, 5 = daily use, and people check the output. Governance 1 = no rules, personal accounts, 3 = informal do's and don'ts, 5 = written policy, approved tools, named owners. Tools 1 = no approved AI tools, 3 = some licences, 5 = enterprise AI connected to company systems. Will to change 1 = open resistance, fear for jobs, 3 = curious but busy, 5 = a manager is asking for it.

### Data: 3
- **Evidence:** "Scattered sheets and no WhatsApp communications; ads are on Meta Ads through our Facebook ad account." Checked: products and orders sit in Shopify, but no variant has a unit cost and 16 of 23 fulfilled orders since 13 Nov are still "pending".
- **Reasoning:** This matches "scattered Excel files". Orders and ads each live in one good system, but costs, courier collections and profit sit in separate sheets that aren't linked. It is not 4 because the data needed for the key decision (profit per order, so a target cost per purchase) is incomplete: costs are missing and cash isn't reconciled. It is not 2 because the core records are digital and in proper systems.
- **Steps to reach 5:**
  1. Enter the unit cost for every product type in Shopify once, with a dry-run script and owner approval (reaches 4 for costs).
  2. Ask the courier for the weekly COD statement as CSV and mark delivered orders paid in Shopify within 7 days (reaches 4).
  3. Build one monthly profit sheet generated from Shopify and Meta, never typed by hand (reaches 5).

### Skills: 5
- **Evidence:** Only the owner uses AI, and Mockers is solo. Ads run "mostly via Claude". The owner says they "always review" output (dry runs, proofreading).
- **Reasoning:** Both conditions of 5 are met for the whole team, which is one person: daily use and checking the output. The repo backs this up with dry-run scripts, written plans and approval rules.
- **Steps to stay at 5:**
  1. Keep the prompt pack (section 9) in the repo, so the work survives a busy week or a new hire.
  2. Before hiring anyone, write a two-page "how we use AI at Mockers" onboarding note from this report.

### Governance: 2
- **Evidence:** "Personal, me only." The AI accounts are personal; the written rules (plan only, dry run first, no customer data in the repo, tokens as network secrets) exist only for the owner's Claude project. Project notes say the Shopify token is broad (orders, customers, payments).
- **Reasoning:** Between 1 and 3. Personal accounts are the level-1 condition, but there are real written do's and don'ts, which goes beyond level 1. It is not 3 because business and customer data flow through personal accounts with no company-level rules. If the owner leaves the account or it is suspended, the business loses its tools and history.
- **Steps to reach 5:**
  1. Move the AI subscription and connectors to a Mockers-owned account paid by Mockers (reaches 3).
  2. Write a one-page AI and customer-data rule sheet. Cover what never goes into a prompt (customer names and phones), live changes need approval, and connectors are read-only by default. Narrow the Shopify token to the scopes in use (reaches 4).
  3. Name the owner as AI owner, keep an approved-tool list, review it quarterly, and have a lawyer confirm what PDPL needs before marketing to the customer list (reaches 5).

### Tools: 2
- **Evidence:** "Only ads are paid from Mockers; subscriptions are personal." Checked: Claude is connected to Shopify (Admin API), Meta Ads, Canva and CodeWords.
- **Reasoning:** Between 1 and 3. Mockers pays for no AI tool, which is level 1. But the personal tools are already connected to company systems, which is well past level 1 in practice. It is not 3 because the business holds no licence of its own.
- **Steps to reach 5:**
  1. Mockers pays for its own AI plan (reaches 3). Reference: Claude Max 5x at $100/month ≈ EGP 5,433. This moves an existing personal cost; it is not new spend.
  2. Reconnect Shopify, Meta (ideally through a Business Manager system user), Canva and CodeWords under the Mockers account (reaches 4).
  3. Run scheduled, read-only reports on CodeWords or Claude scheduled tasks: a daily ad check and a weekly cash match (reaches 5; needs a few hours of setup, no engineer).

### Will to change: 5
- **Evidence:** "No team, solo." The owner is the one asking for AI and already uses it daily.
- **Reasoning:** The level-5 condition, "a manager is asking for it", is met: the decision maker is the user. There's no resistance because there's no one else to convince.
- **Steps to stay at 5:**
  1. Block two fixed 90-minute AI slots a week (one for ads, one for cash), so it doesn't slip in busy weeks.
  2. Track hours saved monthly against the KPIs in section 9.

---

## 4. Pains and workflows

### Pain 1: Ads (creatives, building, daily checks)
- **Current flow:** Claude builds and checks campaigns through the Meta connector. The owner approves changes and makes the creatives. About 50+ hours a month.
- **AI workflow:**
  1. **Claude (Meta connector, read-only):** every morning, pull all active ads and apply the kill/scale rules from GROWTH_PLAN.md. Output a keep/kill/scale table with reasons.
  2. **Human check:** the owner reads the table and approves changes in one batch.
  3. **Claude:** apply only the approved changes. Once a month, list stale campaigns for archiving, with approval.
  4. **Claude:** for each new design, write six caption variants (three Egyptian Arabic, three English) and flag wording that may break Meta ad policy.
  5. **Human check:** the owner picks captions. Creatives stay in Canva, where Canva's AI tools can resize them.
- **Tools:** Claude with the Meta Ads, Shopify and Canva connectors (already in use), moved to a Mockers-paid plan.
- **Workflow types:** records, customer_facing, drafting.
- **Why this workflow:** Claude already does most of the build work. The time left goes into the daily review and caption writing, which are rule-based and text-heavy: the parts AI does best. Creatives and approvals stay human because brand tone and ad money are at stake.
- **Expected change:** a 15-minute morning decision instead of a long manual review; faster caption testing; a cleaner account where winners are easy to see.
- **Saving:** low 25%, high 40%.
  - **Basis:** AI takes over the data pull, the rule checks and the caption drafting.
  - **Stays manual:** creative design, approvals and campaign strategy, which are most of the 50 hours.
- **Tool cost per month:** EGP 0 extra, because the licence already exists (personal). Moving it to Mockers is counted under the Tools fix.
- **First action:** run the daily review prompt (section 9) for 5 days and compare it with your own decisions. **Owner:** founder. **Done when:** you agree with at least 4 of 5 days' recommendations.
- **Why this first action:** it proves the rules match your judgment before you trust AI with daily decisions on real ad money.
- **KPI:** hours on ads per month. Today ≈ 50; target ≤ 38 at day 30 (−25%, the low end of the saving range, since month one includes setup).
- **Readiness tag: Fix first.** It depends on Data (this pain's data score 4: Meta and Shopify are proper systems, creatives in Canva), Skills 5, Governance 2 and Tools 2. Two dimensions are below 3: Governance and Tools.

### Pain 2: Cash and profit tracking
- **Current flow:** the owner matches the courier's COD statement against Shopify orders by hand in a sheet, and keeps a per-order sheet with cost, shipping, ad spend and collection status. It takes so long that it's often skipped. Done properly, about 25 hours a month.
- **AI workflow:**
  1. **One-off:** enter unit costs in Shopify with a dry-run script, owner approval first.
  2. **Weekly:** download the courier COD statement (CSV).
  3. **Claude (Shopify read-only plus Meta spend):** match each courier line to its order. List mismatches (missing, wrong amount, refused) and work out profit per order and per delivered order.
  4. **Human check:** the owner reviews the mismatches and chases the courier where needed.
  5. **Claude:** mark the matched orders paid in Shopify (dry run first, owner approval).
- **Tools:** Claude with the Shopify connector (in use); a sheet or the CodeWords sandbox for the CSV.
- **Workflow types:** records, sensitive_data.
- **Why this workflow:** the work is matching and arithmetic across three sources: exactly what AI does fast and consistently. The owner only handles exceptions. Real profit per order also sets the target cost per purchase for the ads.
- **Expected change:** reconciliation actually happens every week instead of being skipped; refused-order losses become visible; ad targets are based on real profit.
- **Saving:** low 50%, high 70%.
  - **Basis:** matching and calculation, most of the 25 hours, become automatic.
  - **Stays manual:** downloading statements, reviewing exceptions, chasing the courier and approving updates.
- **Tool cost per month:** EGP 0 extra; the same licence as Pain 1.
- **First action:** enter unit costs for the five product types and get last month's courier statements as CSV. **Owner:** founder. **Done when:** every active variant has a cost and November's statements are on file.
- **Why this first action:** without costs, AI can match cash but can't compute profit, and profit is the number the ads plan is waiting for (target CPA = profit per order ÷ 2).
- **KPI:** fulfilled orders still "pending" payment more than 14 days after fulfilment. Today: 16 of 23 fulfilled orders since 13 Nov show pending (age not checked). Target: 0 at day 30, because a weekly match clears every delivered order within 7 days.
- **Readiness tag: Fix first.** It depends on Data (this pain's data score 3: courier statements, Shopify and sheets), Governance 2 and Tools 2. Two dimensions are below 3: Governance and Tools. It also handles customer and financial data, so the Governance fix matters most here.

### Dimension fixes (scores of 1 or 2)
| Fix | Why | Owner | Done when |
|---|---|---|---|
| Move the AI plan and connectors to a Mockers-owned, Mockers-paid account | Tools 2 and Governance 2 block both pains; personal accounts put business data and continuity at risk | Founder | Mockers' card is billed; all four connectors work under the Mockers account |
| One-page AI and customer-data rules, plus a narrowed Shopify token | Governance 2; Pain 2 touches customer and financial data | Founder | Rule sheet saved in the repo; token scopes cut to products, orders and inventory read plus the approved writes |

---

## 5. Top pains and ROI

Only two pains were raised, so the top three holds two. The cost basis is EGP 80,000 a month for the owner's time ÷ 160 working hours = **EGP 500/hour**.

| Rank | Pain | Tag | Hours today | Saving % (mid) | Hours saved/month | Money saved/month | Tool cost | Net saving/month | ROI |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Ads | Fix first | 50 | 32.5% | 16.25 | EGP 8,125 | 0 | EGP 8,125 | no extra tool cost |
| 2 | Cash and profit | Fix first | 25 | 60% | 15.0 | EGP 7,500 | 0 | EGP 7,500 | no extra tool cost |
| | **Total** | | 75 | | **31.25** | **EGP 15,625** | | **EGP 15,625** | |

- **Rank 1, Ads:** it has the same tag as Cash and the higher net saving (EGP 8,125 vs 7,500).
- **Rank 2, Cash and profit:** a slightly lower monthly saving. Its value beyond hours (real profit, fewer lost COD payments) is not counted, so this is a conservative order.
- **If Mockers takes over a Claude Max 5x plan** (~EGP 5,433/month at 54.33 EGP/$): the combined net becomes EGP 10,192/month. That is about 2.9× the plan's cost.

---

## 6. Plan

- **Start now:** nothing. There are no *Ready now* pains, because both depend on the Tools and Governance fixes. Those fixes take about a day, so the gap is short.
- **Fix first:**
  1. Move the AI account (owner: founder; done when billed to Mockers; reason: unblocks both pains).
  2. AI and data rule sheet plus narrowed token (founder; saved in the repo; reason: Governance 2 and customer data in Pain 2).
  3. Pain 1, the daily ad review (founder; 4 of 5 days agreed; reason: rank 1).
  4. Pain 2, costs plus weekly cash match (founder; 0 stale "pending" orders; reason: rank 2 and unlocks the real target CPA).
- **Later:**
  - Scheduled automatic reports on CodeWords (unlocked once both workflows run by hand for 4 weeks).
  - Marketing to the customer list by SMS, email or WhatsApp (unlocked by a PDPL legal check).
  - A customer-messages workflow, if DMs grow with ad spend (not raised as a pain today).

---

## 7. 30/60/90-day roadmap and payback

| Days | Action | Owner | Done when | Why this slot |
|---|---|---|---|---|
| 1–30 | Move AI plan and connectors to a Mockers account | Founder | Mockers billed; connectors live | Unblocks everything |
| 1–30 | Rule sheet plus narrowed Shopify token | Founder | In repo; token re-issued | Governance before customer data flows |
| 1–30 | Enter unit costs in Shopify (dry run, then approve) | Founder | 100% of active variants have a cost | Needed for profit and target CPA |
| 1–30 | Daily ad-review prompt, 5-day trial | Founder | 4 of 5 days agreed | Rank 1, fastest payback |
| 1–30 | Archive stale campaigns (list first, approve) | Founder | Only live and recent campaigns visible | Cleaner decisions |
| 31–60 | Weekly courier CSV match, mark orders paid | Founder | 0 orders pending >14 days | Needs costs and the token fix first |
| 31–60 | Set target CPA from real profit | Founder | Target written into the daily prompt | Needs 4 weeks of profit data |
| 31–60 | Caption-variant workflow for new drops | Founder | Every new design launches with 6 captions | Builds on the stable ad routine |
| 61–90 | Scheduled reports (daily ads, weekly cash) on CodeWords | Founder | Reports arrive without a prompt | Only after both run reliably by hand |
| 61–90 | PDPL legal check before customer-list marketing | Founder plus lawyer | Written answer on consent and licence | Unlocks retention marketing |
| 90 | Re-score with the adoption scorecard | Founder | Section 10 filled in | Measures progress |

**Payback and 12-month view (setup at EGP 500/hour)**

| Pain | Setup hours (why) | Setup cost | Net saving/month | Payback | 12-month view* | Net/month at low / high saving |
|---|---|---|---|---|---|---|
| Ads | 6 h: tune the review prompt, archive campaigns, caption template | EGP 3,000 | EGP 8,125 | 0.4 months (~11 days) | EGP 86,375 | EGP 6,250 / 10,000 |
| Cash and profit | 8 h: enter costs, map the courier CSV, first two matches | EGP 4,000 | EGP 7,500 | 0.5 months (~16 days) | EGP 78,500 | EGP 6,250 / 8,750 |

*12-month view = (2 months at 50% of the saving + 10 months at 100%) − setup cost. Ads: 8,125 + 81,250 − 3,000 = 86,375. Cash: 7,500 + 75,000 − 4,000 = 78,500.

---

## 8. Risk register and change plan

| Risk | Likelihood (why) | Impact (why) | Mitigation | Owner | Tied to |
|---|---|---|---|---|---|
| Customer names or phones pasted into a personal AI account | High: personal accounts today | Medium: PDPL exposure | Company account; rule sheet bans customer identifiers in prompts; Claude reads Shopify directly | Founder | Governance 2, Pain 2 |
| AI changes live ads or the store without approval | Medium: connectors can write | High: wasted ad money, wrong prices | Read-only by default; dry-run then approve (existing rule) | Founder | Tools 2, Pain 1 |
| Sarcastic captions break Meta ad policy or offend | High: designs like "NEED WEED" and "NICEST ASSHOLE" | Medium: rejected ads, account flags | Prompt flags policy risk; human picks; keep explicit designs for organic posts | Founder | Pain 1 |
| Weak Egyptian Arabic in captions | Medium: no benchmark found | Medium: low engagement | Test Arabic against English variants; owner edits Arabic by hand | Founder | Pain 1 |
| Broad Shopify token | Medium | High: orders, customers and payments exposed | Narrow scopes in the Governance fix | Founder | Governance 2 |
| Solo dependency: everything sits with one person | High | High: work stops when you're busy or away | Prompt pack and roadmap in the repo; scheduled reports by day 90 | Founder | Skills 5, Will 5 |

**Change plan (solo business):**
- **Who to convince first:** nobody internal. The only outside party is the courier, who must send weekly COD statements as CSV. Ask in week 1.
- **First demo:** run the daily ad review for 5 mornings next to your own judgment (Pain 1, rank 1).
- **Weekly 30-minute check-in (Sunday):** hours spent on ads and cash this week, orders still pending, ad decisions you disagreed with, and one prompt to improve.
- **Sharing wins:** add a line to this file each month (hours saved, EGP of refused COD found), so future hires and partners see what works.

---

## 9. Prompt pack

### Pain 1: Ads, daily review (Claude with the Meta Ads connector)
```
You are the media-buying assistant for Mockers, an Egyptian apparel brand.
Use the Meta Ads connector READ-ONLY on the ad account "Business Monkeys - Mockers Insights".
Read every ACTIVE campaign, ad set and ad for yesterday and the last 3 days: spend, purchases,
cost per purchase, purchase ROAS, link CTR, frequency.
Target cost per purchase: [paste target CPA in EGP].
Shopify orders yesterday: [paste number].
Rules:
- Kill: cost per purchase above 1.5x target after 2 days, OR link CTR under 0.8%, OR prospecting frequency above 3.5.
- Scale +20%: cost per purchase at or below target 3 days in a row.
- Otherwise keep.
Output in English:
1) A table, one row per ad: name, spend, purchases, cost per purchase, ROAS, CTR, frequency,
   recommendation (keep / kill / scale +20%), one-line reason.
2) Three lines: total spend, Meta purchases vs Shopify orders, blended ROAS.
Do NOT pause, activate, edit or create anything: only propose. Never invent a number; write "no data".
```
**KPI:** hours on ads per month. Today ≈ 50; target ≤ 38 at day 30.

### Pain 1: Ads, caption variants
```
You are the copywriter for Mockers, an Egyptian sarcastic-slogan apparel brand.
Design and slogan: [paste design name and slogan]. Product and price: [paste]. Offer: [paste or "none"].
Write 6 ad captions for Instagram/Facebook: 3 in Egyptian Arabic (Arabic script), 3 in English.
Each: hook of at most 8 words, body of at most 25 words, call to action.
Tone: sarcastic and playful; never mock religion, gender, nationality or bodies.
Flag any caption likely to break Meta ad policy (profanity, drugs) and offer a safer version.
Output as a table: language, hook, body, CTA, policy flag.
Do not invent discounts, prices or delivery times that are not given above.
```
**KPI:** share of new designs launched with 6 tested captions. Today unknown; target 100% of December/January drops.

### Pain 2: Cash and profit, weekly match (Claude with the Shopify connector)
```
You are the bookkeeping assistant for Mockers (EGP, cash on delivery).
Inputs:
- Courier COD statement: [attach CSV: order number, amount collected, status, courier fee]
- Unit cost per product type: [paste table]
- Shipping cost per order: [paste]
- Meta ad spend for the same dates: [paste, or read it READ-ONLY from the Meta Ads connector]
Read the matching Shopify orders READ-ONLY for the same dates.
Match every courier line to a Shopify order by order number (fallback: amount + date).
Output in English:
1) Mismatch table: in Shopify but not in the statement, amount differs, refused/returned,
   collected but still "pending" in Shopify.
2) Per-order profit: price - unit cost - shipping - courier fee - (ad spend / delivered orders).
3) Totals: cash collected, refusal rate, net profit, profit per delivered order,
   suggested target cost per purchase = profit per delivered order / 2.
4) A list of order numbers safe to mark "paid" (for my approval).
Do NOT change anything in Shopify. Do NOT show customer names, phones or addresses.
Write "unknown" for any missing cost; never guess.
```
**KPI:** fulfilled orders still "pending" more than 14 days after fulfilment. Today: 16 of 23 fulfilled since 13 Nov are pending; target 0 at day 30.

---

## 10. Adoption scorecard (re-score on day 90, about 17 Mar 2027)

| Dimension | Today | Target day 90 | Evidence that will show it |
|---|---|---|---|
| Data | 3 | 4 | Every active variant has a unit cost; no delivered order pending >14 days; monthly profit sheet generated, not typed |
| Skills | 5 | 5 | Prompt pack in use and updated; onboarding note written |
| Governance | 2 | 4 | AI account owned by Mockers; rule sheet in the repo; Shopify token narrowed |
| Tools | 2 | 4 | Mockers-paid AI plan; Shopify, Meta, Canva and CodeWords connected under the company account |
| Will to change | 5 | 5 | Two weekly AI slots kept; monthly win log filled in |
| **Average** | **3.4** | **4.4** | |

---

## 11. Sources and assumptions

**Sources**
- Owner data: live Shopify Admin API (read-only, 17 Dec 2026); Meta Ads connector, account "Business Monkeys - Mockers Insights", last 90 days; repo files CLAUDE.md, GROWTH_PLAN.md, PRODUCT_IMAGES_WORKFLOW.md.
- [eGrow: Egypt COD e-commerce 2026](https://www.egrow.com/en/blog/egypt-cod-ecommerce-2026) (vendor of a COD platform)
- [eGrow: COD launch checklist 2026](https://www.egrow.com/en/blog/easyorders-cod-launch-checklist-2026)
- [Egyptian Streets: the rise of online shopping in Egypt (Jun 2026)](https://egyptianstreets.com/2026/06/24/the-rise-of-online-shopping-how-e-commerce-became-one-of-egypts-fastest-growing-industries/)
- [Parcel and Postal Technology International: Egyptian last mile](https://www.parcelandpostaltechnologyinternational.com/analysis/why-the-egyptian-last-mile-is-set-to-boom.html)
- [Ken Research: Egypt e-commerce logistics market](https://www.kenresearch.com/industry-reports/egypt-e-commerce-logistics-market.md)
- [Mordor Intelligence: Egypt e-commerce market](https://www.mordorintelligence.com/industry-reports/egypt-ecommerce-market/market-size)
- [ECDB: fashion in Egypt](https://ecdb.com/resources/sample-data/market/eg/fashion)
- [Shopify: generative AI use cases](https://www.shopify.com/enterprise/blog/generative-ai-use-cases)
- [Shopify: how brands use AI](https://www.shopify.com/pk/blog/how-brands-use-ai)
- [Klaviyo: AI tools for small businesses](https://www.klaviyo.com/blog/ai-tools-for-small-businesses)
- [CMS: Egypt PDPL executive regulations issued](https://cms.law/en/are/legal-updates/egypt-s-pdpl-executive-regulations-issued-one-year-compliance-countdown-begins)
- [Clyde & Co: Egypt regulatory update on data privacy (Jan 2026)](https://www.clydeco.com/fr/insights/2026/01/egypt-regulatory-update-on-data-privacy)
- [Legal500 / Ibrachy & Dermarkar: overview of the PDPL executive regulations](https://www.legal500.com/firms/15843-ibrachy-dermarkar/c-egypt/news-and-developments/overview-of-the-executive-regulations-of-the-egyptian-personal-data-protection-law)
- [Andersen Egypt: Law No. 151 of 2020 (text)](https://eg.andersen.com/wp-content/uploads/2026/02/Law-No.-151-of-2020.pdf)
- [OECD.AI: Egypt National Generative AI Guidelines](https://oecd.ai/en/dashboards/policy-initiatives/egypts-national-generative-ai-guidelines)
- [Digital Policy Alert: Egypt's National Generative AI Guidelines](https://digitalpolicyalert.org/change/18744-egypts-national-generative-ai-guidelines)
- [Ahram Online: human oversight of high-impact government AI decisions](https://english.ahram.org.eg/News/583341.aspx)
- [StatCounter: AI chatbot market share, Egypt](https://gs.statcounter.com/ai-chatbot-market-share/all/egypt)
- [Zemith: ChatGPT price in Egypt](https://www.zemith.com/de/learn/chatgpt-price-egypt) (third-party reseller)
- [Nile-Chat: Egyptian language models (arXiv)](https://arxiv.org/html/2507.04569v1)
- [Claude Max plan pricing](https://claude.com/pricing/max) and [Claude pricing](https://claude.com/pricing)
- [Rio Times: Egypt pound/dollar rate, 10 Dec 2026](https://riotimesonline.com/egypt-pound-dollar-rate-10-december-2026)
- [BankLive: USD to EGP in Egyptian banks](https://banklive.net/en/exchange-rate-usd-to-egp-today)

**Assumptions and estimates**
- **Scope:** the whole business assessed as one unit at the owner's request. Mockers is solo, so "team" means the owner.
- **Cost per hour:** EGP 500 = EGP 80,000 a month (owner's figure) ÷ 160 working hours.
- **Saving ranges** are estimates (Ads 25–40%, Cash 50–70%), based on which steps AI takes over; see each pain.
- **Hours today:** Ads ≈ 50 h/month (owner: "50+"); Cash ≈ 25 h/month if done properly (owner), though it is often skipped today.
- **Setup hours:** Ads 6 h, Cash 8 h (my estimate: prompt tuning, cost entry, first runs).
- **Ramp:** months 1–2 counted at 50% of the saving.
- **Exchange rate:** EGP 54.33 per USD (Central Bank of Egypt sell rate, 10 Dec 2026, via Rio Times).
- **Tool cost** counted as 0 because the licence already exists (personal). Moving it to Mockers would cost ~EGP 5,433/month, if Mockers takes the Max 5x plan.
- **Meta figures** are Meta-attributed (7-day click / 1-day view), not delivered COD orders.
- **Data scores per pain:** Ads 4 and Cash 3. The owner's answers covered where this information lives; the scores were set from systems I checked myself, not asked separately.
- **Legal points** come from law-firm commentary, not the regulation text: check with your legal team.
