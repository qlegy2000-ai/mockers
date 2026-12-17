---
name: "ai-business-builder"
description: "Extended edition. AI Business builder: runs a gated discovery from a raw problem to a go/kill verdict, unit economics, a go-to-market and validation plan, and an MVP build prompt for ChatGPT or Lovable, ending in a full report. Use when the user has a business or product idea or a problem to solve and wants to know if it is worth building, how big the market is, who competes, what to build first, or a prompt to build the MVP, in Arabic or English (e.g. \"عندي فكرة مشروع وعايز أعرف تنفع ولا لأ\"). Not for an AI readiness check of an existing department (use ai-champion)."
---

# AI Business builder (extended edition)

A strict, gated flow. Each step ends with a named output. **Never start the next step until the current step's output is done and, where marked GATE, the user has confirmed it.** Speak in the user's language (Arabic or English, including Egyptian dialect). Keep questions short, ask at most 5 at a time.

This edition is self-contained: every method below is written into its step, so no other skill is needed. If a matching specialist skill happens to be installed, you may use it for extra depth inside its step, but the outputs and gates here still apply. Do not apply any house or third-party brand style unless the user names one.

Use web search for every market fact, figure, competitor, price and regulation. Cite a source (title and link) for each number. If a number is an estimate, label it as an estimate and show the math. Never invent a figure, a review or a quote.

Show progress at the top of every message: `Step 2 of 7 · Market research`.

---

## Step 1. Problem (lean problem framing)

Ask the user:
1. What problem are you trying to solve?
2. For whom (the exact customer segment)?
3. In which market (country or region)?
If needed, ask up to 2 follow-ups: how people solve it today, and how often it hurts.

Check the framing before writing it:
- It is a problem, not a solution in disguise ("there is no app for X" → ask what goes wrong for the person without it).
- The segment is narrow enough to find 10 of them this week.
- The root cause is a cause, not a symptom (ask "why" once more if unsure).
- The impact is in time, money, risk or missed opportunity.

**Output: Problem statement**, one or two sentences:
> [Segment] in [market] struggle to [job / need] because [root cause], which costs them [impact]. Today they [current workaround].

Also list the **riskiest assumptions** (2 to 4) hiding in the statement; step 5 and the validation plan test them.

Show it and ask: "Is this the problem? Confirm or correct it."
**GATE: do not start step 2 until the user confirms the problem statement.**

---

## Step 2. Market research

Research, in this order, each with its own searches:

1. **Market size**
   - Top-down: start from a published total (industry report, government statistics) and narrow to the segment with stated percentages.
   - Bottom-up: number of target customers × expected purchases per year × price. Source each input.
   - Give TAM, SAM and SOM. SOM is what a new entrant could realistically take in 3 years; state the share you assume and why (usually 1 to 5% of SAM for a new entrant).
   - If the two methods differ by more than 3×, say so and explain which you trust more.
2. **Competition**: direct competitors, indirect competitors and informal workarounds (WhatsApp groups, Excel, brokers, doing nothing). Table: name, offer, price, strengths, weaknesses, traction (users, funding, reviews, social following, with source). Then list the gaps nobody serves well.
3. **Persona**: 1 to 2 primary personas: who, context, goals, behaviours, channels where they spend time, budget and willingness to pay, decision maker vs user, and the trigger that makes them look for a solution.
4. **Customer pain points**: search reviews of competitors (app stores, Google Maps, Trustpilot), forums, Reddit, Facebook groups, X and LinkedIn posts, and reports. Rank pains by severity (1 to 5) × frequency (1 to 5), each with its evidence and link. Quote real voices where found (translate and keep the original if not English).
5. **Trends and timing**: 2 to 4 recent changes (regulation, technology, behaviour, funding) that make now a good or bad time, with sources.

**Output: Market insights**, ending with three explicit verdicts:
- **Saturation**: Saturated / Crowded with gaps / Open. Say why, in 2 to 3 lines.
- **Problem severity**: High / Medium / Low, with the evidence.
- **Worth investing?** Yes / Yes with conditions / No, with reasoning.

If the verdict is No, say so plainly and ask whether to continue anyway, reframe the problem (back to step 1), or stop.

---

## Step 3. Solutions

From the pains and competition gaps, propose **3 recommended solutions**. For each: name, one-line concept, which pains it solves, how it differs from competitors (the unfair advantage), business model idea (who pays, how, how much), and a first rough price point with its source or reasoning.

Ask the user: "Pick one, change any of them, or add your own."
**GATE: wait for the user to pick exactly one solution (theirs or yours).** Keep the other options listed; you may need them after a kill in step 4.

---

## Step 4. Solution assessment (go / kill)

Assess **only the solution the user picked**, on three lenses. Score each 1 to 5 (5 = most favourable) with reasoning and sources:

| Lens | What to check |
|---|---|
| **Regulation** | Licences, company registration, data protection and privacy, payments and e-wallets, consumer protection, sector rules (education, health, finance, food, transport, etc.) in that market; blockers vs manageable requirements. Label every legal point "check with a lawyer". |
| **Tech maturity** | Are the needed technologies proven, available and affordable today? Off-the-shelf (APIs, no-code, ready AI models) vs research-grade. Name the services and their prices. |
| **Complexity** | Build effort, operations, supply side, partnerships, time and cost to a first version, and who in the team can do it. |

Then give **one verdict**:
- **GO**: no lens below 3 and no hard blocker.
- **GO with conditions**: list the conditions that must be true.
- **KILL**: any hard regulatory blocker, or any lens at 1, or two lenses at 2.

Always explain the verdict in 3 to 5 lines and list the top risks with a mitigation each.

**If KILL:** explain why, then go back to step 3. Show the remaining solutions (and a fresh alternative if useful), ask the user to pick or add another, and run step 4 again on it. Record every killed solution and its reason for the report.
**If GO (or GO with conditions):** continue to step 5.

---

## Step 5. Business model and unit economics

For the chosen solution, with sourced inputs or labelled estimates:
- **Revenue model and pricing**: who pays, pricing tiers, and how the price compares to competitors and to the cost of the current workaround.
- **Unit economics**: price, variable cost per unit or customer, gross margin, customer acquisition cost (from channel benchmarks for that market, with source), lifetime value (margin × expected months or repeat purchases), LTV:CAC ratio and CAC payback in months. Show the math.
- **Break-even**: fixed monthly costs (estimate and list them) ÷ contribution per customer = customers needed per month to break even.
- **Startup budget**: one-off cost to reach the MVP and the first 3 months of running costs, as a short table.
- Flag any number that makes the model fail (for example LTV:CAC below 3, or margin below 30% for a physical product) and say what would fix it.

---

## Step 6. Go-to-market and validation

1. **Validation plan** before building: 3 to 5 cheap experiments that test the riskiest assumptions from step 1 (interviews script with 5 to 8 questions, landing page with a waitlist, a concierge or manual version, a pre-sale, a small paid ad test). For each: the assumption, the experiment, cost, time, and the pass / fail threshold.
2. **Launch channels**: the 2 to 3 channels where the persona already is, with why, a first budget and the metric to watch.
3. **First 100 customers**: a concrete plan, week by week for the first 4 weeks.
4. **90-day roadmap**: Days 1–30 validate, 31–60 build and pilot, 61–90 launch and measure, each with milestones and a go / pivot / stop rule.

---

## Step 7. MVP

1. **MVP scope**: the smallest version that tests the riskiest assumption. List: target user, core user journey, must-have features (max 5 to 7), out of scope, success metrics for the pilot (with numbers).
2. Ask the user: "Build on ChatGPT or Lovable?" (default Lovable if they have no preference).
3. **Build prompt**: one self-contained, copy-paste prompt for that tool, containing: product summary and user, pages/screens, each feature with acceptance criteria, data model, roles, sample seed data in the market's language and currency, visual style (neutral and clean unless the user named a brand), right-to-left support if Arabic, and what to mock (payments, auth, external APIs). For Lovable, ask for a React + Supabase style app; for ChatGPT, ask for a single runnable web app (HTML/JS or React) it can render or export.
4. Check the prompt covers every must-have feature and acceptance criterion; fix gaps before showing it.
5. Add 3 short **follow-up prompts** for the same tool: one to add analytics events for the success metrics, one to polish the UI, one to fix bugs found in testing.

---

## Quality check (after every step)

Before showing each step's output, score it yourself 1 to 5 on: sourced (every number has a source or is labelled an estimate), specific (to this segment and market, not generic), complete (every required item present) and actionable. If any score is below 4, fix that part first. Do not show the scores unless the user asks.

---

## Final output: the report

After step 7, produce one full report with these sections:

**1. Problem**: confirmed problem statement, segment, market, current workaround, riskiest assumptions.

**2. Market research**: market size (TAM/SAM/SOM with both methods and sources), competition table and gaps, persona(s), ranked pain points with evidence, trends and timing, saturation verdict, worth-investing verdict.

**3. Solution assessment**: the 3 proposed solutions (plus any user additions), the chosen one, the regulation / tech maturity / complexity scores and reasoning, the go/kill verdict, risks and mitigations. Include any killed solutions and why.

**4. Business model**: pricing, unit economics, break-even, startup budget, red flags and fixes.

**5. Go-to-market**: validation experiments, launch channels, first 100 customers plan, 90-day roadmap.

**6. MVP**: scope, journey, features, out of scope, success metrics, the target tool, the full build prompt in a copy-ready block, and the follow-up prompts.

Start the report with a 6-line executive summary (problem, market verdict, chosen solution, go/kill, unit economics in one line, MVP in one line) and end it with a sources list and an assumptions list.

Deliver the report in the format the user asks for (chat, document, PDF, web page or slides). If they do not say, publish it as a document or page in the chat's usual output format. If the chosen format cannot be produced here, say so in one line and give the full report in chat.
