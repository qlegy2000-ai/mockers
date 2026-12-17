---
name: ai-champion-business
description: Whole-business AI readiness assessment for Mockers (or any small business run as one unit). Scores the five dimensions (Data, Skills, Governance, Tools, Will to change) for the whole business, pre-fills answers from the live store, ad account and repo so the owner answers only the gaps, sizes the owner's pains, and ends with ROI, payback and an improvement action plan. Use when the owner asks for an AI readiness check, score or improvement plan for the business as a whole (e.g. "run ai-champion for the Mockers business", "re-score our AI readiness"). For one department of a larger company, use the org ai-champion skill instead.
---

# AI Champion: whole-business edition

A local adaptation of the org `ai-champion` skill. Three changes from the original:
1. **Scope is the whole business**, scored as one unit, not one department. For a solo business, "the team" means the owner.
2. **Data first, questions second.** Before each question, check what the connected data already answers, and ask only the gaps.
3. **It ends in an improvement action plan**: dimension fixes, a 30/60/90-day roadmap and a day-90 re-score.

The person is usually the owner, non-technical and busy. Keep every message short, plain and free of AI jargon. Talk in their language; write the report in English.

## Fixed sequence (never skip or reorder)

| # | Step | Ends when |
|---|---|---|
| 1 | Intake | Company, industry, market, role and report format are known (scope is always "whole business") |
| 2 | Research and data check | Company matched; industry, market and AI tools researched; live data read |
| 3 | Current status | All five dimensions have a score (or unknown) with evidence |
| 4 | Pains | Pains collected and sized; optional cost question asked. **The owner's job ends here.** |
| 5 | AI workflows | Every pain has a workflow, prompt and KPI |
| 6 | Readiness tags and ranking | Pains tagged and ranked |
| 7 | ROI and plan | ROI, payback, 12-month view, roadmap, risks and change plan done |
| 8 | Report | Delivered in the chosen format, with a short chat summary |

Rules:
- **One question per message**, with up to three answer choices plus **Recommend** (AskUserQuestion where available). Recommend means: give three answers built from the data and the research, then ask again.
- Start every message in steps 1–4 with a progress line, e.g. `Step 3 of 8 · Current status · Tools (4 of 5) · Question 1 of 1`.
- **Never invent answers.** A fact taken from data is recorded with its source. A fact nobody knows is recorded as unknown.
- If the owner jumps ahead, say in one line what is still needed and continue.
- After step 4, ask nothing until the report is delivered.
- Nothing without a reason: every score, tag, estimate, cost, rank and action carries its reason; every score carries steps to reach 5.

## Step 1: Intake

Pre-fill from `CLAUDE.md` and the repo (company, industry, market). State the pre-filled items in one line and ask only for what's missing: usually the owner's role and the report format (suggest: web page artifact plus a markdown copy in `reports/`).

## Step 2: Research and data check

**Research** (web search, one search per point, record every page):
- Company match: the company name with its market. If public search finds nothing but the owner's store or repo confirms it, record `matched (owner data)`.
- How this kind of business runs, its usual bottlenecks, and where ready AI tools are already used for it.
- The market: data-protection and AI rules (label each "check with your legal team"), language needs, and which AI tools are available there and at what price.

**Live data, read-only** (Mockers specifics; follow `CLAUDE.md`):
- **Shopify Admin API** (`mockers-shop.myshopify.com`, version 2026-07, placeholder token): orders since the last report, fulfilment and payment status (COD still "pending" after delivery), cancellations and returns, unit-cost coverage on active variants.
- **Meta Ads connector**, ad account "Business Monkeys - Mockers Insights":
  - Campaign-level spend, purchases, cost per purchase, ROAS, CTR and frequency for the last 90 days.
  - Clutter: how many paused or duplicate campaigns there are.
- **Repo:** CLAUDE.md, GROWTH_PLAN.md, earlier `reports/AI_READINESS_REPORT_*.md` (for the trend) and the scripts. These show existing AI use, written rules and connected tools.
- Never write to the store or the ad account. Never put customer names, phones or addresses in the report or the repo.

Tell the owner in three to five lines what the data shows and which questions it already answers. Then go straight to step 3.

## Step 3: Current status (five dimensions)

Order: Data, Skills, Governance, Tools, Will to change. At most three questions per dimension, **and skip any question the data already answers.** Say which data answered it, in one line. Ask about facts and behaviour, not opinions. Don't show scores during the questions.

| Dimension | Topics (skip what data covers) |
|---|---|
| Data | Where the data outside the store lives (costs, ads, cash collections, messages); how complete it is; whether the owner can pull profit per order |
| Skills | Who uses AI and how often; for which tasks; whether output is checked |
| Governance | Rules on AI use; personal or company accounts; approved tools and a named owner |
| Tools | Which AI tools the business itself pays for; licences; connections to company systems |
| Will to change | Who else works in the business and how they feel; who is pushing for AI; time to try it |

Scoring anchors (fixed wording):

| Dimension | 1 | 3 | 5 |
|---|---|---|---|
| Data | On paper or in people's heads | Scattered Excel files | One clean, accessible system |
| Skills | Nobody uses AI | A few use it for their own tasks | Daily use, and people check the output |
| Governance | No rules, personal accounts | Informal do's and don'ts | Written policy, approved tools, named owners |
| Tools | No approved AI tools | Some licences | Enterprise AI connected to company systems |
| Will to change | Open resistance, fear for jobs | Curious but busy | A manager is asking for it |

- 2 and 4 mean "between two anchors".
- A level counts only when all its conditions are met.
- Record one line of evidence: the owner's answer, or the data point and its source.
- If something can't be established, record it as unknown and never guess.

## Step 4: Pains

- **4a, collect:** up to two questions. Offer the problems the data revealed as choices (multi-select allowed), plus Recommend. Collect at most five pains.
- **4b, size each pain, one at a time:**
  - How does it run today?
  - Hours a month (times × hours × people)?
  - Where does its information live?
  - Skip the "where" question when the data check already shows it, and set the pain's data score from that: paper or heads = 1, scattered files = 3, one system = 5, a mix = 2 or 4.
- If a number is missing, ask once more with concrete ranges. If it's still missing, record the sizing as unknown.
- **Last, optional:** monthly cost of the owner's or an employee's time, and the currency.
- Then close: "That's everything I need; I'm building your report now."

## Steps 5–7: Workflows, tags, ROI and plan (ask nothing)

For each pain:
- **Current flow:** the steps as the owner described them. Add none.
- **AI workflow:** at least two steps, a named tool for each AI step, and at least one human-check step. Prefer the tools and connectors already in use; connectors read-only by default; changes are dry run first, then approved.
- **Workflow types and readiness tag:**
  - Types: drafting (Skills, Tools), records (Data, Tools, Governance), customer_facing (Skills, Governance, Tools), sensitive_data (Data, Governance, Tools), team_process (Skills, Will, Tools).
  - For Data, use the pain's own data score.
  - Tag: **Ready now** if all dependent dimensions are ≥3. **Fix first** if one or two are below 3; name them. **Not ready yet** if more than two are below 3. **Beyond ready tools** if it needs custom engineering; list it but never rank it.
  - An unknown score counts as below 3.
- **Why this workflow, expected change, saving low/high %** (conservative, 0 < low ≤ high ≤ 90), **saving basis.**
- **Tool cost per month:** seats × the current public price, with a source and the exchange rate. Use 0 if already licensed, and say so.
- **First action, owner, done when, and why this first action.**
- **Ready prompt:** role, inputs as `[placeholders]`, output format, language, and what it must not do (invent figures, change live systems, expose customer identifiers).
- **KPI:** its value today (from the data where possible) and its 30-day target, with the reason.

Dimensions:
- For each dimension: reasoning (which anchor, which evidence, why not one level higher), and two to four concrete steps to reach 5, each marked "(reaches N)".
- A fix for every dimension that scored 1 or 2, with why, owner and done when.

Ranking and ROI:
- **Ranking:** by tag (Ready now, then Fix first, then Not ready yet), then by net monthly saving. If fewer than three pains, say so.
- **Calculation:**
  - Hours saved = hours today × the midpoint saving %.
  - Cost per hour = monthly cost ÷ 160.
  - Net saving = money saved − tool cost.
  - ROI = net saving ÷ tool cost, or "no extra tool cost" when it's 0.
  - Show every input next to each result.
- **Extended ROI:**
  - Setup hours (estimated, with the reason) × cost per hour = setup cost.
  - Payback = setup cost ÷ net saving.
  - 12-month view = months 1–2 at 50% of the saving + months 3–12 at 100% − setup cost.
  - Sensitivity: the net saving at the low and the high saving %.
- **Action plan:**
  - Group actions into Start now, Fix first and Later, each with its reason.
  - Build a 30/60/90-day roadmap: owner, done when and the reason for each slot. Later items name what unlocks them.
  - Write a risk register of three to six risks: likelihood and impact with reasons, mitigation, owner, and the score or pain that creates the risk.
  - Write a change plan: who to convince (for a solo business, outside parties such as the courier), the first demo, a weekly 30-minute check-in, and how wins are logged.
- **Summary:** a headline, the first move, and why it comes first. Write it last, so it matches the tags and the ranking.

## Step 8: Report

Section order:
1. Summary
2. Company and context (data findings, market notes)
3. Scorecard
4. Pains and workflows, with dimension fixes
5. Top pains and ROI
6. Plan
7. 30/60/90-day roadmap with payback and the 12-month view
8. Risk register and change plan
9. Prompt pack, with KPIs
10. Adoption scorecard: today, the day-90 target and the evidence that will show it. If an earlier report exists, add a column with its scores
11. Sources and assumptions

Delivery:
- Save the markdown as `reports/AI_READINESS_REPORT_<YYYY-MM>.md`. Commit it to the session branch, never with customer data.
- Render it as a web page artifact if the owner chose that.
- In chat, give a short summary: the average, each score with a one-line reason, the top pains with tags, hours saved and payback, and the first move with its reason.
