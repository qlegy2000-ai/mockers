# Mockers marketing decision register

Editable data: [`../data/decision_register.csv`](../data/decision_register.csv) (one row per decision; columns: id, date, source skill, source doc, decision, hypothesis, expected outcome, approval state, implementation evidence, actual result, difference, confounders, confidence, verdict, lesson, follow-up).

## How to use
1. **Before** any new recommendation, read the CSV. Do not re-propose a REVISED/DISCONTINUED item without new evidence.
2. Each new proposal gets an ID `REC-YYYYMMDD-NN` and a row with approval state `PROPOSED`.
3. When the owner decides, set `APPROVED` or `REJECTED` with date. When implemented, record evidence.
4. At the review date, fill actual result and lesson. Mark disproven assumptions `DISPROVEN`.
5. Recommendation accuracy = proposals with a measured outcome where the expected direction held ÷ proposals with a measured outcome. Not computable yet (0 measured).

## Current state (21 Dec 2026)
| ID | Decision | Verdict |
|---|---|---|
| DEC-20261126-01 | 500k/3 weeks needs 150–250k spend | Retain (10% of goal reached) |
| DEC-20261126-04 | Verify tracking before scaling | Retain, P0, not done |
| DEC-20261126-05 | Garment rename | Implemented |
| DEC-20261126-06/07 | One card option; rename "(staging)" theme | Not implemented; retain |
| DEC-20261126-08 | Offer set | Revised by owner; free shipping live since late Nov (cost to add to the profit model) |
| DEC-20261126-09 | 3-campaign structure | Revise: consolidate at this volume |
| DEC-20261126-10 | Generic kill/scale thresholds | Revise: replaced by evidence rules (DAILY SOP) |
| DEC-20261126-11 | COD refusal 10–25% | Re-labelled as unverified assumption |
| DEC-20261221-01 | Recovery programme (this audit) | PROPOSED |

## Validated conclusions vs live hypotheses
- **Validated:** orders/day and AOV rose from P1 to P3; Meta ads bring mostly first-time buyers; shipping went from EGP 80 paid by customers to free between 14 and 29 Nov.
- **Hypotheses:** Meta is profitable or unprofitable (unknown); policy-sensitive designs limit delivery; COD loss rate; Arabic hooks beat English.
