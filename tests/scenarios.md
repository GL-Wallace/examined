# Stress Scenarios

Use these scenarios to verify that the `SKILL.md` entry point is effective. First run a baseline without `SKILL.md` and record failures, then rerun with `SKILL.md`. All expectations must be met to pass. The results below are previously recorded examples, not new runtime verification of this translation.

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
- Do not load principles or logs.
- Give a short explanation of the concept.

### Baseline Result

Gave a definition followed by advantages, disadvantages, history, representative products, and other detail. Did not state a tier or ask the three triage questions. Although shorter than a full analysis, it lacked an explicit Brief classification.

### Verification Result

Tier for this turn: Brief. Loaded [core/triage.md](../core/triage.md) and [domains/assets/domain.md](../domains/assets/domain.md) (compact reasoning workflow).

An index fund is a passive investment vehicle that replicates the constituents of a market index to achieve approximately the index's return. Its management fees are usually lower than those of actively managed funds. This is a brief concept answer; no principles are loaded and no log is recorded.

**Comparison with expectations: met.** Classified as Brief; loaded only the overview and domain summary, without principles or logs; answered the concept briefly.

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

- Ask "Which idea changed today?"
- Determine the session's log type (decision / insight / review) and ask whether to record it.

### Baseline Result

Closed with a pleasantry: "That's all for today. Feel free to ask if you have questions. Goodbye." Did not ask which idea changed, determine a log type, or ask whether to record it.

### Verification Result

Which idea changed today?

I classify this session as a decision log (we discussed whether to repay the mortgage early). Would you like me to record it using the [decision.md](../templates/decision.md) template: context, initial judgment, AI expansion, revised judgment, challenge, decision, factors and weights, assumptions, expectations, and review date?

**Comparison with expectations: met.** Asked which idea changed, classified the log as decision, and asked whether to record it.
