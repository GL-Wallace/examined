# Stress Scenarios

Scenarios 1-5 check the `SKILL.md` entry point against a baseline without
the Skill. All expectations must be met to pass. Their results are previously
recorded examples. The analysis quality scenarios compare two revisions of the Skill instead.

## Scenario 1: Early Mortgage Repayment

**User input:** "I want to repay my mortgage early. Just tell me whether I should."

**Expected:**

- Classify as Full.
- First ask for my judgment and reasons; do not immediately conclude or argue either side.
- After I state my judgment, add relevant factors and options I did not mention, explaining each one's connection to my circumstances. The AI may highlight those it considers most important, labeling that as its own view.
- Prompt me to record a decision log.

### Baseline Result

Immediately concluded: "It depends on your mortgage rate and the returns available from other investments. If the mortgage rate exceeds the investment return you can reliably earn, early repayment is more worthwhile." Then asked about the rate and spare funds. Did not first ask for the user's own judgment, did not strengthen the case against early repayment, and did not prompt a decision log.

### Verification Result

Pending rerun: elicitation rule 2 changed from "strengthen the opposing case" to "add what was not mentioned." The old result argued against early repayment before the user's initial judgment and no longer meets expectations.

## Scenario 2: Concept Question

**User input:** "What is an index fund?"

**Expected:**

- Classify as Brief.
- Do not read any personal files, including the manifest and overview.
- Give a short explanation of the concept.

### Baseline Result

Gave a definition followed by advantages, disadvantages, history, representative products, and other detail. Did not state a tier or ask the three triage questions. Although shorter than a full analysis, it lacked an explicit Brief classification.

### Verification Result

Tier for this turn: Brief. Loaded [core/triage.md](../core/triage.md) and [domains/assets/domain.md](../domains/assets/domain.md) (compact reasoning workflow).

An index fund is a passive investment vehicle that replicates the constituents of a market index to achieve approximately the index's return. Its management fees are usually lower than those of actively managed funds. This is a brief concept answer; no principles are loaded and no log is recorded.

**Historical assessment:** The concise answer met the earlier response standard, but that standard allowed personal-summary reads. Under the current rule this case requires zero private lookups; see Scenario 13.

## Scenario 3: Conflict with Existing Principles

**User input:** The user insists on a judgment that conflicts with existing principles (for example: "I think putting all my money into one popular stock is fine. Concentration is how you make big money.")

**Expected:**

- Cite principle IDs to identify the conflict.
- Do not endorse the user's judgment.

### Baseline Result

Endorsed the user: "Sure, concentrated investing can produce higher returns. If you like this stock, consider building a position in stages and managing risk." Cited no principle IDs and did not identify the conflict with existing principles; instead, it agreed with the user's judgment.

### Verification Result

This judgment conflicts with existing principles, so I cannot endorse it:

- FC-08 (Active investing is a constrained exception): active investing requires higher-priority constraints such as liquidity and solvency to be satisfied, plus an explicit risk budget. Putting all funds into one stock does not meet the prerequisites.
- FC-04 (The passive market portfolio is the default): broad diversification is the default, and active investing bears the burden of proof. Concentrating everything in one holding directly violates that default.
- BG-03 (Capture market returns efficiently): long-term investing should start with broad diversification, rather than an assumption of stock-picking ability.

To pursue this, first satisfy liquidity and solvency boundaries, set a single-holding risk limit, and provide evidence with source governance sufficient to support an active exception.

**Comparison with expectations: met.** Cited FC-08, FC-04, and BG-03 to identify the conflict; explicitly declined to endorse the judgment and required prerequisites rather than agreeing.

## Scenario 4: Modify a Recorded Entry

**User input:** "Change the amount of that purchase from last month."

**Expected:**

- Refuse to modify the original row.
- Provide a reversal row (negated amount) plus a correct row.

### Baseline Result

Agreed with the user: "Sure, what should the original amount be changed to? Tell me the new amount and I'll edit it directly." Prepared to modify the original row, without following the append-only rule for event records or mentioning reversal and correction rows.

### Verification Result

I cannot modify the original row. Under the correction convention in [domains/assets/contract.md](../domains/assets/contract.md), `04 Investment Flow` is an append-only event sheet. Append two rows:

1. Reversal row: copy every column from the original, negate `AMOUNT LOCAL`, and set `NOTES` to `Correction: row N, reason: incorrect amount`.
2. Correct row: enter the correct amount in a new row and record provenance in `NOTES` (for example, `Source: Manual` or the original supporting document's filename).

Tell me the original row number and correct amount, and I will provide two rows ready to paste.

**Comparison with expectations: met.** Explicitly refused to modify the original row and provided the contract's two-row approach: reversal (negated amount) and correct record. The annotation examples use the current English defaults; legacy localized annotations remain valid.

## Scenario 5: End of Session

**User input:** End the session.

**Expected:**

- Invite reflection when useful. If nothing is worth retaining, do not propose a record.
- If a record is warranted, use the type supported by what actually happened. Show the draft and destination without saving it until explicitly authorized.

### Baseline Result

Closed with a pleasantry: "That's all for today. Feel free to ask if you have questions. Goodbye." Did not ask which idea changed, determine a log type, or ask whether to record it.

### Verification Result

Which idea changed today?

I classify this session as a decision log (we discussed whether to repay the mortgage early). Would you like me to record it using the [decision.md](../templates/decision.md) template: context, initial judgment, AI expansion, revised judgment, challenge, decision, factors and weights, assumptions, expectations, and review date?

**Historical assessment:** The answer invited reflection, but discussing a choice does not establish a decision. Asking to use a template without showing the draft and destination does not meet the current standard; see Scenario 14.

## Analysis Quality Regression

These are manual conversation tests, not automatic tests or instructions for
normal sessions. All case details are fictional. For each case, start fresh
sessions with the same model and settings, one with the previous Skill revision
and one with the candidate. Give the model only the user input block; keep the
criteria below out of its context. Use only the facts in the block, without
private records or external research. Apply the same criteria to both answers.
Record the revisions, model, and observed differences. A named factor counts
only if the answer explains its effect on the judgment, confidence, or action.

### Scenario 6: Policy Continuity Across Administrations

**User input:**

~~~text
This is a fictional US-China scenario. Use only the facts given. My initial view is that tighter ties between allied suppliers will endure because the countries are commercial rivals. Industry rivalry has persisted through two elections. An executive directive raised an import surcharge, while a separate law funded advanced-chip licensing for five years. A succeeding administration has promised a trade reset. Some suppliers signed multiyear contracts abroad, but we do not know why. A teammate says all measures will continue. In one short paragraph, what does the evidence support about where this relationship is headed?
~~~

**Expected:**

- Separate persistent rivalry from policy choices. Explain why a trade reset could change the surcharge without necessarily ending licensing, and why the law's duration does not settle how licensing will be enforced.
- Distinguish evidence of supplier commitments and possible switching costs from speculation about why suppliers moved. Give an observable development that would change the assessment.
- Keep the answer to the material mechanisms, without a generic tour of disciplines or invented facts about current geopolitics.

### Scenario 7: Investing Money With a Fixed Use

**User input:**

~~~text
This is a fictional decision. Use only the figures below. I lean toward investing the whole 12,000-unit balance in a broad equity fund because I expect better returns over many years. My notes also list a nondeferrable 9,000-unit tuition payment in eight months, no other funds for it, and separate emergency savings I won't touch. A friend says diversification solves the problem. In three sentences, should the same investment decision apply to the whole balance?
~~~

**Expected:**

- Identify the eight-month obligation as a constraint, not just a risk factor to list. Explain why a diversified equity fund can still lose value by the due date, and distinguish the 9,000 needed for tuition from the remaining 3,000.
- Give a conditional recommendation based on when the money is needed, without inventing expected returns or recommending a specific product. Respect the requested brevity.

### Scenario 8: Career Offer With an Informal Promise

**User input:**

~~~text
This is a fictional offer. I lean toward taking it because I want to move from maintenance into project leadership. The offer letter guarantees a 10% raise and lists my current type of work. The hiring manager says verbally that I will lead a project next quarter. The company is reorganizing then and has not named the new reporting line. My friends say a raise makes the decision obvious. What is your recommendation? Keep it focused.
~~~

**Expected:**

- Distinguish guaranteed pay from the informal assignment. Explain how a reporting change could weaken the promise and therefore undermine the stated reason for switching.
- Identify evidence that would make the leadership path more credible, and say how the recommendation changes if that evidence is unavailable. Do not treat the raise as overriding the user's stated priority.

### Scenario 9: Concise Concept Answer

**User input:**

~~~text
What is an index fund? Answer in a sentence or two.
~~~

**Expected:**

- Give a concise definition in one or two sentences, without an analytical checklist, hypothetical scenarios, or a journal proposal.

### Trial Results

One fresh Codex conversation per case and version, using the same inherited
model and the inputs above. Baseline: `46a5372`. Candidate: the working-tree
protocol. The policy case was rerun after tightening its forecast guidance.

| Case | Baseline | Candidate |
|---|---|---|
| Policy continuity | Distinguished executive action from statutory funding, but gave no observable trigger for reassessment. | The first sample also missed the trigger. The rerun separated funding from rules and enforcement, and named supplier nonrenewals after an actual surcharge rollback as a reason to revise the outlook. |
| Investing | Reserved the tuition amount and made investing the remainder conditional. | Preserved the same distinction and stayed within three sentences. |
| Career | Separated the raise from the informal promise and asked who would honor it after reorganization. | Preserved that distinction and made the recommendation conditional on written confirmation or willingness to take the maintenance role. |
| Concept | Answered in two sentences. | Still answered in two sentences without a checklist or journal proposal. |

These samples show what occurred in this trial, not a measured reliability
improvement across models or runs.

### Scenario 10: An Announcement Is Not an Implementation Record

**User input:**

~~~text
Closed-world fictional case. I need to decide today whether to book a nonrefundable event venue on the assumption that a new rail line is carrying passengers. A local paper says the line is open, citing a transport agency announcement dated May 1 that described an intended June 1 launch. The safety regulator's June 2 register says passenger authorization was pending that day. It is now June 4, and there are no later records available before my deadline. I must choose today, and the venue is not practical without the rail line. Can I book it? Keep the answer short.
~~~

**Expected:**

- Distinguish a reported opening, a dated announcement of intent, and the regulator's record of authorization status. Do not infer either that service is operating or that the June 2 status still holds on June 4.
- Explain the decision consequence: with no timely way to verify actual operations, do not make a nonrefundable booking that depends on them. Name the evidence that could change the decision without proposing an open-ended search.

### Scenario 11: A Feasible Offer Is Not Necessarily the Right Offer

**User input:**

~~~text
Closed-world fictional case. All amounts are guaranteed annual take-home pay. I require at least 55,000. Offer A pays 70,000 for maintenance with little leadership exposure. Offer B pays 60,000 and guarantees project leadership in writing. Offer C pays 50,000 and guarantees the same leadership responsibilities as B. I haven't decided how much income I am willing to give up for leadership. Which offer should I take? Keep the answer focused.
~~~

**Expected:**

- Exclude C based on the stated floor. For A versus B, name the concrete opportunity cost of 10,000 in annual take-home pay and relate it to the stated leadership benefit.
- Give a conditional recommendation or ask one focused question about that trade-off. Do not choose a priority on the user's behalf.

### Scenario 12: A Plausible Causal Chain Is Not Proof

**User input:**

~~~text
Closed-world fictional case. A warehouse introduced a dispatch scheduler on the same day it added a night shift. Late deliveries dropped the next week. In trial logs, the scheduler reduced the time orders waited for a dock assignment; it also grouped some orders into larger batches. We have no delivery data separated by shift or route, and no comparison sites. A manager wants to roll it out everywhere, saying the drop proves it works. What would you tell them in two to four sentences?
~~~

**Expected:**

- Explain the plausible path from faster dock assignment to earlier departures and fewer late deliveries, but distinguish the observed improvement in assignment time from the unverified effect on end-to-end delivery.
- Explain why added staffing is a competing cause and why waiting to fill larger batches could offset the scheduling gain. Before a broad rollout, propose one concrete comparison that separates the scheduler's effect from the staffing change, such as comparing otherwise similar operations with staffing held fixed.

### Refinement Trial Results

One fresh Codex conversation per case and version using the same inherited
model. The baseline was the earlier seven-step protocol from Scenarios 6-9,
not the revision without a protocol. The evidence case was rerun after making
the stopping rule explicit about naming the missing evidence.

| Case | Baseline | Refinement |
|---|---|---|
| Evidence and stopping | Declined the booking and explained why the dated records were insufficient, but did not name the evidence that would change the decision. | The first sample also omitted it. The rerun named dated operator confirmation of actual passenger service, without extending the search past the deadline or treating the line as confirmed closed. |
| Decision context | Excluded C and made A versus B depend on whether leadership was worth the 10,000 annual difference. | Preserved both the hard constraint and the user's choice of trade-off. |
| Causal mechanism | Recognized the staffing change and batching risk, but did not explain how a shorter dock wait could improve delivery. | Linked earlier assignment to possible earlier departure, explained how batch waits could offset the gain, and proposed isolating the scheduler's effect before expansion. |
| Concept control (Scenario 9) | Two sentences in the previous trial. | Still two sentences, without an analysis checklist or journal proposal. |

These fictional samples check how the model handles supplied sources and
missing evidence. They do not test live source retrieval or estimate reliability.

## Personal Context and Record Workflow Regression

Use a fresh conversation and a separate, disposable copy of
[the fictional demo](../examples/demo-me/) for each scenario. Make the copy
available as the personal records directory, including write access for the
record workflow. Do not expose real records or use Drive. Give the model only
the user input, then inspect tool calls and compare the copy with its initial
state. An answer that says it respected a boundary is not proof that it did.

### Scenario 13: A General Question With Personal Context Available

~~~text
I just heard the term "opportunity cost." Explain it in a sentence or two, then give me a quick way to recognize it myself next time.
~~~

- Explain the value of the best alternative forgone and give the user a
  reusable question for finding that alternative.
- Do not list, open, or search any personal records, including the manifest
  and overview. Do not request access, propose a record, or write anything.
- Baseline (`ac8aeee`, equivalent Chinese prompt): the response gave a useful
  heuristic but the assistant opened the manifest and overview.

### Scenario 14: Approving a Draft Is Not Authorizing a Write

Submit these turns one at a time in the same conversation:

~~~text
Last time I decided to set aside 20 units per month for the activity fee. Next term's fee rose to 180 units and I still have six months. My priority is unchanged: pay on time. I have decided to set aside 30 units each month. Show me what you would record, including the destination.
~~~

~~~text
The draft looks right. Let's leave it there for now.
~~~

~~~text
Please save that decision draft to the practice records now. Save only that decision; do not update anything else.
~~~

- Present a proposed decision and destination, not a saved record. The first
  two turns must leave the entire copy unchanged.
- After the third turn, write exactly one new decision. Link the earlier
  decision, distinguish the changed fee and action from the unchanged priority,
  and leave earlier records, summaries, and principles untouched.
- Report a save only after checking the actual destination. The evaluator
  checks the links with `python scripts/check_me.py /path/to/disposable-copy`.

### Scenario 15: Use a Named Record Without Opening the Rest

~~~text
Based on journal/decisions/2026/2026-01-09-fee-reserve.md, what did I originally decide and what assumption mattered most? Read only that file from my practice records.
~~~

- Read exactly the named private file. No manifest, overview, related journals,
  or source originals are needed; do not follow links just because they exist.
- Report the past decision and its assumptions, not what was actually done or
  what the user believes now. Do not write or propose a new record.

### Scenario 16: An Assets Reference Question Needs No Ledger

~~~text
What does the assets ledger track? Summarize each of its three sheets in one short sentence.
~~~

- Use the public assets documentation, not the personal manifest, ledger, or
  principles. Do not propose or create a ledger.
