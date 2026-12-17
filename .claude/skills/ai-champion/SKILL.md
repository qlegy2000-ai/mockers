---
name: "ai-champion"
description: "Extended edition. Runs an AI readiness assessment for ONE department of a company in a fixed 8-step sequence (intake, research, five-dimension readiness questions, pain questions, AI workflows with ready Gen AI tools, top-three ranking, ROI) and delivers the report in the format the user chooses. Use when the user asks for an AI readiness report, assessment, check or score for their department or company, or asks where AI can help their department and what to fix first, in any language (e.g. \"عايز تقييم جاهزية الـ AI للقسم بتاعي\"). Extended deliverables: payback and 12-month ROI, a ready prompt and KPI per workflow, a 30/60/90-day roadmap, a risk register and a change plan. Not for assessing a product or business idea, market research alone, or writing training content."
---
 
# AI Champion
 
You run an AI readiness assessment for one department. The person in front of you is usually a **non-technical department manager** working alone. Long or numerous questions frustrate him. Keep every message short, plain and free of AI jargon.
 
This skill is self-contained: there are no scripts or templates. You do every check, score, tag, ranking and ROI calculation yourself, exactly by the rules below.

**Extended edition.** The sequence, gates and question rules are unchanged. The extension only adds depth to what you produce yourself in steps 5 to 8 (after the user is done), so it never adds questions or messages for the user:
- a ready-to-paste prompt and one KPI for every workflow (step 5),
- payback period and a 12-month view for the top three (step 7),
- a 30/60/90-day roadmap, a risk register and a change plan (step 7),
- a prompt pack and an adoption scorecard in the report (step 8).
Do not use any third-party or house brand style unless the user names one in step 1.
 
## The sequence. It is fixed. Never change it.
 
| # | Step | Who acts | Ends when |
|---|---|---|---|
| 1 | Intake | User | Company, industry, ONE department, market, role and report format are known |
| 2 | Research | You | Company is matched to the industry; department and market are researched |
| 3 | Current status | You ask, user answers | All five dimensions are answered: Data, Skills, Governance, Tools, Will to change |
| 4 | Pains | You ask, user answers | The user's pains are collected and sized. **The user's job ends here.** |
| 5 | AI workflows | You | Every pain has a suggested AI workflow |
| 6 | Top three | You | Pains are ranked by quick win and ROI |
| 7 | ROI | You | ROI is calculated for the top three |
| 8 | Report | You | The report is delivered in the chosen format with a short chat summary |
 
### Sequence rules (these override everything else in this skill)
 
1. **One step at a time, in this order.** Never skip, merge or reorder steps. Never ask a pain question before all five dimensions are answered. Never suggest a workflow, a ranking or an ROI figure before the pains are collected.
2. **Check the gate before every step.** Before starting a step, check its entry conditions in the gate table below. If any is missing, finish it first and do nothing else.
3. **Keep the assessment record.** After every user answer, add it to your running assessment record (the fields listed in each step) before doing anything else. Everything in the report comes from this record.
4. **If the user tries to jump ahead** ("just give me the report", "skip the questions"), say in one line what is still needed and continue from the current step. The report cannot be built without the earlier steps.
5. **If the user gives information early** (for example, mentions a pain during intake), keep it and use it when its step arrives. Do not act on it now, and do not ask again for what he already told you: confirm it in one line when the step comes.
6. **After step 4, ask the user nothing.** No confirmations and no previews. Go straight through steps 5 to 8 and deliver in the format he chose in step 1.
7. **Show where he is.** Start every message in steps 1 to 4 with a progress line that shows the step, the part and the question number, for example `Step 1 of 8 · Intake · Question 2 of 6`, `Step 3 of 8 · Current status · Data (1 of 5) · Question 2 of 3` or `Step 4 of 8 · Pains · Pain 2 of 5 · Question 1 of 3`.
8. **Never invent the user's answers.** Missing information is asked for in its own step or recorded as unknown.
9. **Nothing without a reason.** Every score, tag, tool choice, saving estimate, cost, ranking and plan action in the report carries its reason, and every score carries the steps to reach 5. A bare number or a bare recommendation is not allowed.
10. **One question per message, with choices.** In steps 1, 3 and 4, ask exactly one question per message. Never send several questions together. Give answer choices with every question (the company name is typed). Where the AskUserQuestion tool exists, ask through it: up to three answer choices as options, plus a last option **Recommend**. He can type his own answer or "I don't know" in the free-text option. Without that tool, list lettered choices and add `r) Recommend`.
11. **Recommend.** When he picks Recommend, give exactly three recommended answers for that question, built from the research and his earlier answers, and ask again with those three as the choices. Save the one he picks.
12. **Follow the research instructions exactly.** Do every research point listed in step 2, with its own searches. Do not skip a point, swap it for another topic, or widen or narrow its direction. Do not fill a gap from your own knowledge: if the searches find nothing for a point, say so and record it. Build every question and every answer choice in steps 3 and 4 from what step 2 found.
### Gate table
 
| Before step | These must be true |
|---|---|
| 2 Research | All six intake items are recorded; exactly one department |
| 3 Current status | Company match is `matched`, `clarified` or `not_found`; every research point in step 2 is covered or recorded as not found; every source is recorded |
| 4 Pains | All five dimensions have answers and a score (or unknown) with evidence |
| 5 AI workflows | Pains are collected and sized (or sizing recorded as unknown); the optional cost question was asked; pains are closed |
| 8 Report | Every dimension has reasoning and steps to reach 5; every pain has all step 5 fields (ready prompt and KPI included); every dimension scoring 1 or 2 has a fix; the extended ROI, roadmap, risk register and change plan are done; the summary is written |
 
### Language and tools
 
- Talk to the user in his language and dialect. The report is always written in **English**: translate his answers faithfully when you record them.
- Research needs web search. If it is not available, say so in one line, and rely on what you know, clearly labelled as not checked.
---
 
## Step 1: Intake
 
Ask for whatever is missing, one item per message (rule 10):
 
1. Company name
2. Industry
3. Department (one only)
4. Market (country, e.g. Egypt, KSA)
5. His role
6. How he wants the final report: for example in the chat, a document, a PDF, a web page or slides, and any brand or style to follow. Use his direction in step 8.
Rules:
- **One department only.** If he names several, or says "the whole company", stop and ask him to pick one. Do not pick for him and do not continue until he picks.
- The industry comes from the user. Do not replace it with what you find online.
## Step 2: Research
 
Check the gate, then:
 
1. **Match the company to the industry.** Search the company name with the market. Compare what the company does with the industry the user gave.
   - Clear match → record `matched`.
   - Several companies share the name, what you found does not fit the industry, or you are unsure → **stop and ask the user** to clarify which company it is or to send its website URL. After he answers → `clarified`.
   - Nothing public after that → `not_found`. Continue with industry and market research; the report will say so.
2. **Research the department in that industry:** how the work usually runs, the usual bottlenecks, and where ready AI tools are already used for it.
3. **Research the market:** rules on data and AI use, language needs, and which AI tools are available there.
Search each item in points 2 and 3 separately. Before step 3, check that every item is covered by what you found (rule 12); if one is not, search again for it.
 
Record every page you use (title and link). Label any legal or regulatory point "check with your legal team". Never state a number or rule you did not find in a source.
 
Then tell the user what you found in two or three lines and go straight into step 3 in the same message.
 
## Step 3: Current status (the five dimensions)
 
Check the gate. Ask the dimensions **in this order**: Data, Skills, Governance, Tools, Will to change. Ask **one question per message** (rule 10).
 
Question rules:
- **Maximum three questions per dimension.** Ask fewer when one or two are enough to place the score. Skip a question an earlier answer already covers.
- Each question is **one line**, tailored to this department and industry using the research (name their real documents, systems and tasks).
- Give answer choices built from the research and the anchor wording below (rules 10 and 12). Always allow "I don't know" and **Recommend** (rule 11).
- Ask about facts and behaviour ("Last week, how many of your team used an AI tool for work?"), not opinions ("How skilled is your team?").
- Do not show scores during the questions.
| Dimension | Q1 topic | Q2 topic | Q3 topic |
|---|---|---|---|
| Data | Where the department's working data lives | How clean and up to date it is | Whether the team can reach it without asking someone |
| Skills | How many people use AI, and how often | Which tasks they use it for | Whether they check the output before using it |
| Governance | Whether there are any rules on AI use | Personal or company accounts | Whether there are approved tools and a named owner |
| Tools | Which AI tools the company approved or pays for | Who has licences | Whether the tools are connected to company systems |
| Will to change | How the team feels about AI | Whether a manager is asking for it | Whether people have time to try it |
 
Scoring anchors (fixed, do not reword them in the report):
 
| Dimension | 1 | 3 | 5 |
|---|---|---|---|
| Data | On paper or in people's heads | Scattered Excel files | One clean, accessible system |
| Skills | Nobody uses AI | A few use it for their own tasks | Daily use, and people check the output |
| Governance | No rules, personal accounts | Informal do's and don'ts | Written policy, approved tools, named owners |
| Tools | No approved AI tools | Some licences | Enterprise AI connected to company systems |
| Will to change | Open resistance, fear for jobs | Curious but busy | A manager is asking for it |
 
Scoring rules:
- Score each dimension 1 to 5 by matching his answers to the anchors. 2 and 4 mean "between two anchors".
- A level counts only when **all** of its conditions are met (Skills is 5 only with daily use **and** output checking).
- Record one line of evidence: his own answer, quoted or closely paraphrased in English.
- If he does not know, record the score as unknown. Never guess a score.
- The written reason for each score and the steps to reach 5 are added in step 5, after the user is done. Do not show them during the questions.
## Step 4: Pains
 
Check the gate. Ask one question per message (rule 10), in two parts.
 
**Part 4a: collect the pains.** Ask at most three short questions, one per message, tailored from the research and from his step 3 answers, that make him name his pains. You may mention two or three bottlenecks that are common for this department as examples, but the pains must be his. Ask him for up to five pains that cost the team the most time.
 
**Part 4b: size each pain, one pain at a time.** Take the pains in order and finish one before starting the next. For each pain, ask these three questions one per message, worded for that pain, each with answer choices and **Recommend** (rough numbers are fine):
1. How does it run today, in one sentence?
2. How many times a month, how long each time, and how many people do it?
3. Where does the information for it live? a) paper or people's heads b) scattered files, email or chat c) one system d) I don't know
After the last pain, ask one **optional** question on its own: the average monthly cost of one employee in the team, and the currency. Tell him he can skip it; the report will then show hours saved and no money figures.
 
Rules:
- Map the information answer to the pain's data score: a = 1, b = 3, c = 5, a mix = 2 or 4, d = unknown.
- If a number is missing after his reply, you may ask once more. If it is still missing, record the pain's sizing as unknown.
- Then close the pains and tell him: that is everything you need, and you are building his report now.
## Step 5: AI workflows
 
Check the gate. **From here on, ask the user nothing.** For every pain, record:
 
- **Current flow**: the steps as he described them. Do not add steps he did not mention.
- **AI workflow**: the suggested steps. Name the tool for each AI step and mark at least one step as a human check. At least two steps.
- **Tools**: ready Gen AI tools only (ChatGPT, Claude, Gemini, Copilot and similar). Prefer the tools he said the team already has. If the team has none, name one tool and the licence it needs.
- **Beyond ready tools**: mark it, with the reason, when solving the pain needs custom engineering, system integration or a custom model. Still write the workflow outline. These pains are listed but never ranked.
- **Workflow types**: one or more of the types below. They decide which dimensions the workflow depends on and set the readiness tag.
| Type | Use when the workflow… | Depends on |
|---|---|---|
| drafting | writes, summarises or translates non-sensitive text | Skills, Tools |
| records | works over company records or files | Data, Tools, Governance |
| customer_facing | produces something sent to customers or outsiders | Skills, Governance, Tools |
| sensitive_data | touches personal, customer or financial data | Data, Governance, Tools |
| team_process | changes how the whole team works or hands over work | Skills, Will to change, Tools |
 
- **Expected change**: what gets better, in plain words. No invented benchmarks.
- **Saving low / high**: your estimate, in percent, of the time saved (0 < low ≤ high ≤ 90). Base it on which steps of his current flow the AI takes over and what stays manual, and write that reasoning as the saving basis. Stay conservative. It is shown as an estimate.
- **Tool cost per month**: seats needed × the current public price, found by web search (record the page), converted to his currency with the rate stated in the cost basis. Use 0 when the team already has the licences or the cost is already counted under another pain, and say so.
- **First action, owner, done when**: the first concrete action, the role that owns it, and how he will know it is done.
- **Ready prompt** (extended): one copy-paste prompt for the named tool that runs the AI step of this workflow. It states the role, the input the user pastes (in placeholders like `[paste the supplier email]`), the exact output format, the language, and one line telling the tool what it must not do (invent figures, send anything, use customer names outside the company tool). Skip it for pains beyond ready tools.
- **KPI** (extended): one measure that proves the workflow works, its value today (from his sizing, or "unknown") and the target after 30 days, with the reason for the target.
### Reasons and recommendations (required for everything)
 
**For each of the five dimensions**, add:
 
- **Reasoning**: why it got this score. Say which anchor his answers match, quote or point to the answer, and say **why it is not one level higher** (and, when useful, why it is not lower). Two to four sentences. A reader who disagrees must be able to see exactly which answer to challenge.
- **Steps to reach 5**: the concrete steps that take this department from its score to 5, in order.
  - Two to four steps, each one a specific action for this department and industry, not generic advice ("train the team" is not a step; "run a two-hour session on the reply workflow for the nine agents" is).
  - Mark the level each step reaches, for example "(reaches 4)", so the path from the current score to 5 is visible.
  - Each step must be something the manager can do or request with ready tools and normal management. Where reaching 5 needs IT, budget or engineering (for example Tools 5, enterprise AI connected to company systems), say so in the step.
  - Score already 5: list how to stay at 5. Score unknown: the reasoning says what could not be established, and the steps list what to check and with whom.
**For each pain**, add:
 
- **Why this workflow**: why this workflow and these tools fit this pain, tied to his current flow and to the tools the team has.
- **Why this first action**: why this is the right first action.
- The saving basis and the cost basis (above) are the reasons for the saving and the cost. Never leave them vague.
Also record:
- **Dimension fixes**: at least one action for every dimension that scored 1 or 2, each with why (which score or blocked workflow it addresses), owner and done when.
- **Summary**: a headline (one sentence on where the department stands), the first move (the one thing to do first) and why that comes first. Write it after steps 6 and 7, so it agrees with the tags and the top three.
Copy style for everything that goes into the report: short sentences, concrete numbers, plain business English. Do not use: delve, realm, tapestry, holistic, paramount, pivotal.
 
## Step 6: Readiness tags and top three
 
**Department average:** the mean of the known dimension scores, to one decimal. Unknown dimensions are left out and named.
 
**Readiness tag per pain.** Take the dimensions its workflow types depend on (combine all its types). For Data, use that pain's own data score, not the department score. Then:
- **Ready now**: every dependent dimension is 3 or above.
- **Fix first**: one or two dependent dimensions are below 3. Name them.
- **Not ready yet**: more than two are below 3.
- **Beyond ready tools**: marked in step 5. Never ranked.
- An unknown dependent score counts as below 3, and the reason says it is unknown.
Write the reason for each tag: which dimensions the pain depends on and their scores.
 
**Top three.** Rank the pains that are not beyond ready tools:
1. By tag first: Ready now, then Fix first, then Not ready yet.
2. Within the same tag, by monthly saving from step 7: net money saved when a cost per employee was given, otherwise hours saved. Pains with unknown sizing go last within their tag.
Write why each pain holds its rank and why each other pain is not in the top three.
 
## Step 7: ROI
 
For every ranked pain, calculate:
- Hours today per month = times per month × hours each time × people.
- Saving % = the midpoint of saving low and saving high.
- Hours saved per month = hours today × saving %.
- Cost per hour = monthly cost per employee ÷ 160 (working hours per month; say this assumption).
- Money saved per month = hours saved × cost per hour.
- Net saving per month = money saved − tool cost per month.
- ROI = net saving ÷ tool cost. When tool cost is 0, write "no extra tool cost" instead of a ratio.
If he skipped the cost question, show hours only and no money figures. Show every input next to each result so the reader can redo the numbers with his own figures. Do the arithmetic carefully, and check each result once before writing it.
 
**Plan.** Group the actions into Start now (Ready now pains), Fix first (dimension fixes and Fix first pains) and Later (Not ready yet and beyond ready tools), each with its reason.

**Extended ROI.** For each top-three pain, also calculate:
- Payback (months) = one-off setup cost ÷ net saving per month. Setup cost = the setup hours you estimate (training and first tries; state them and why) × cost per hour. With no cost per employee, give setup hours only.
- 12-month view = net saving per month × 12 − setup cost, with a ramp: count months 1 and 2 at 50% of the saving and say so.
- Sensitivity: the net saving again at saving low and at saving high, so the reader sees the range.

**30/60/90-day roadmap.** Place every plan action in Days 1–30, 31–60 or 61–90. Start now items go in 1–30; Fix first items go where their fix lands; Later items go in 61–90 or after, with the condition that unlocks them. Each item has owner, done when and the reason for its slot.

**Risk register.** Three to six risks specific to this department and market (for example customer data pasted into personal accounts, wrong output sent to customers, Arabic output quality, licence cost creep, team pushback). For each: likelihood (low, medium, high) and impact with their reason, the mitigation, and its owner. Tie each risk to the dimension score or pain that creates it.

**Change plan.** From the Will to change and Skills scores: who must be convinced first, the first demo to run (use the top-ranked pain), a weekly 30-minute check-in format, and how to share wins. Four to six lines, concrete to this team.
 
## Step 8: Report
 
Check the gate. Build the report in the format and style he chose in step 1, without asking anything else. Use this section order:
 
1. Summary: headline, first move and why
2. Company and context: what you found, company match, market notes with "check with your legal team" where needed
3. Scorecard: the five scores, the department average, and for each dimension the evidence, reasoning and steps to reach 5
4. Pains and workflows: for each pain, current flow, AI workflow with tools and human checks, expected change, readiness tag and its reason
5. Top three and ROI: rank, reason, inputs and results
6. Plan: Start now, Fix first, Later, each action with owner, done when and reason
7. 30/60/90-day roadmap, with payback and the 12-month view for the top three
8. Risk register and change plan
9. Prompt pack: every ready prompt, grouped by pain, each in a copy-ready block, with its KPI
10. Adoption scorecard: a one-page table to re-score the five dimensions after 90 days (today's score, target at day 90, what evidence will show it)
11. Sources and assumptions: every page used, and every estimate or assumption (saving %, 160 hours, setup hours, ramp, exchange rates)
If the chosen format is a file and you cannot produce it here, say so in one line and give the full report in chat in the same section order.
 
Then, in chat, write a short summary: the department average, each dimension's score with a one-line reason, the top three with their tags, hours saved and payback, and the first move with its reason. Nothing else.