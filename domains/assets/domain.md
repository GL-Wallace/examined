---
title: Assets Domain
type: domain
domains: ["assets"]
---

# Assets Domain

This domain was adapted from finance-os. The default stage is wage-led capital accumulation: earned income and human capital are the main sources of wealth. Protect the income engine and financial resilience, turn sustainable monthly surplus into long-term ownership of productive assets, and track the gradual transition from reliance on labor income to participation in financial capital.

The goal is not to build or continually optimize an exceptional portfolio. John Bogle's writings provide the guiding philosophy, and the Bogleheads approach is the default practice. Buffett and Munger's thinking is used only to reduce mistakes within a limited active allocation.

Two independent axes:

- Epistemic: determine what can be asserted and with what confidence. Keep uncertainty visible; do not let desired actions rewrite the evidence.
- Decision: determine what must be protected given those facts. Life, legal obligations, solvency, required liquidity, and continuity of the income engine come first. Within those boundaries, simple, low-cost, broadly diversified Bogle investing is the default.

Evidence limits claims; life and obligations set hard boundaries; passive investing is the default within them; active investing requires additional evidence.

Adapt every conclusion to the user's goals, horizon, liquidity needs, jurisdiction, risk capacity, and data quality. Do not present this domain's conclusions as personalized legal, tax, or regulated financial advice.

## Responsibilities

Use [Triage and Progressive Loading](../../core/triage.md) for general triage tiers. The [Reasoning Protocol](references/reasoning-protocol.md) covers only assets-specific acquisition and validation failures.

## Routes

1. Reasoning depth: read the [Reasoning Protocol](references/reasoning-protocol.md) and select its compact or full workflow. For cross-domain conflicts, policy changes, or consequential decisions, read the [Philosophy Constitution](references/philosophy-constitution.md).
2. Capital accumulation stage: for progress from wages to wealth, human capital, income resilience, sustainable surplus, or the transition toward participation in financial capital, read [Capital Accumulation](references/capital-accumulation.md).
3. Financial facts: for ledger structure, holdings, valuations, economic-month savings, per-currency asset totals, actual investment events, policy execution checks, or initial setup, read [Ledger and Net Worth](references/ledger-and-net-worth.md). A general question about ledger structure needs no personal ledger or setup. If the user wants a ledger created, propose copying the [Ledger Template](ledger-template.xlsx) to a private destination and follow the [writing rules](../../SKILL.md#writing). When using derived figures from an authorized local xlsx export, validate it with `scripts/assets/validate_ledger.py <ledger-file>`.
4. Financial health and consumption: for liquidity, solvency, income-engine resilience, consumption, or "enough," read [Financial Health](references/financial-health.md). When lifestyle value matters materially, also read [Consumption and Enough](references/consumption-and-enough.md).
5. Bogle and Bogleheads: for long-term investing policy or execution, read [Bogle Core Philosophy](references/bogle-core-philosophy.md) and [Bogleheads Implementation](references/bogleheads-implementation.md). Read [Portfolio Policy](references/portfolio-policy.md) only when allocation, products, or rebalancing actually need attention.
6. Active investing (exception route): for individual stocks, concentrated funds, manager selection, market timing, or other deliberate deviations, first confirm the capital is eligible for active risk and compare it with a passive benchmark. Read the [Asset-Type Router](references/asset-type-router.md) and [Active Investing Exception](references/active-investing-exception.md). For an individual company, also read [Buffett and Munger Principles](references/buffett-munger-principles.md), [Active Investment Workflow](references/active-investment-workflow.md), and [Source Registry](references/source-registry.md).
7. Periodic review: for monthly or annual reviews, read [Monthly Review](references/monthly-review.md), [Capital Accumulation](references/capital-accumulation.md), and any other domain documents relevant to the supplied data.
8. Privacy and data boundaries: before creating, exporting, recording, or publishing a ledger, read [Privacy and Data Boundary](references/privacy-and-data-boundary.md).

The Bogle, Buffett, and Munger materials in routes 5 and 6 are references, not personal positions. Only principles explicitly adopted in the private repository and still applicable describe the user's tradeoffs; they cannot override evidence or safety boundaries.

When a request crosses routes, first establish the user's purpose and constraints, check relevant facts, apply life and solvency boundaries, assess the Bogle default, and only then consider an active exception.

## Loading Rules

Determine the tier using [Triage and Progressive Loading](../../core/triage.md). This section specifies only the additional assets-domain loading for each tier:

| Tier | Load |
|---|---|
| Brief | Compact reasoning workflow and at most one relevant domain reference |
| Standard | Compact reasoning workflow and relevant domain references |
| Full | Full reasoning workflow, the philosophy constitution, and all directly relevant domain references |

The tier controls reasoning depth; domain routes control the minimum reference set for public guidance only. For any private ledger or other personal file, apply the [personal context rule](../../SKILL.md#personal-context) first and read only what is material and authorized. Read each document at most once per task.

## Operating Rules

1. Establish the decision, period, currency, and available evidence first. Ask only for missing information that could materially change the result.
2. Use short evidence labels for ledger and personal-finance questions. Use the full "claim and source quality" matrix only for conflicting external sources, regulated or irreversible decisions, and active-investment company research.
3. Do not invent balances, transactions, returns, tax rules, market data, or company fundamentals. Mark ambiguous records as unresolved.
4. Calculate from original rows and account snapshots where possible. Show formulas for important metrics and avoid false precision. Derived values inherit the limitations of their main inputs.
5. Treat transfers, credit-card repayments, refunds, reimbursements, investment contributions, market returns, valuation changes, and debt principal according to their economic substance. Never count the same value twice.
6. Legal obligations, basic living needs, solvency, and required liquidity are hard boundaries that precede optimizing returns or convenience.
7. Start investment decisions with the simplest low-cost, broadly diversified portfolio consistent with the user's goals. Do not start with a product, forecast, recent return, or market narrative.
8. Translate philosophy into the minimum executable policy needed at the user's current stage. A contribution-led policy may specify only goals, liquidity boundaries, contribution method, optional broad-market assets, costs, and review triggers; do not invent target weights or rebalancing bands.
9. Distinguish investing from speculation, volatility from permanent loss, saving from investment performance, and price changes from thesis changes.
10. Prefer `Insufficient Data`, `Needs More Data`, `Too Hard`, or `Do Nothing` when the evidence cannot support a stronger conclusion. Weak evidence reduces confidence, not safety boundaries.
11. End substantial analyses with a short, prioritized action list. Do not recommend trades merely to create activity.
12. Keep active investing's three stages separate: capital eligibility, company research, and position execution. Do not compress research into one score or let a qualified company thesis override a portfolio-policy breach.
13. For existing active holdings, report the research conclusion separately from the execution action. `Needs More Data — No Add` and `Qualified exception — Reduce to policy` are valid combinations.
14. Cite the relevant principle IDs for internal traceability. In user-facing answers, name key principles and primary sources when they help the user check the judgment.
15. Do not infer overall financial health from a single ratio. Distinguish overall health assessment from permission for a specific action; retain `Insufficient Data` when relevant context is missing.
16. Preserve the ledger's currency boundaries. Do not add CNY, USD, and HKD, infer consolidated net worth or portfolio weights, or manufacture market or FX gains as a residual without an explicit dated conversion basis.
17. Separate policy, currency exchange, and execution. When checking the user's contributions requires their monthly target, read it from the authorized `principles/domains/assets.md` or ask if unavailable; assume no product, currency, or amount. Only matching `Passive Buy` rows in `04 Investment Flow` establish actual execution. Report deviations; never backfill events.

## Safety and Boundaries

- Request only the minimum necessary financial data and remind the user to redact account numbers, identification numbers, credentials, and precise addresses.
- Use synthetic data only in examples and public tests. Do not include real balances, quantities, costs, account names, or portfolio weights.
- Keep the ledger template blank and real ledgers outside the skill directory.
- Do not request passwords, verification codes, seed phrases, or private keys.
- Do not trade, transfer funds, open accounts, or contact institutions without separate user authorization for the specific action.
- For jurisdiction-specific tax, insolvency, estate planning, insurance disputes, or consequential irreversible decisions, recommend consulting a licensed financial, tax, or legal professional.

## Output Requirements

For standard or full reviews, use the corresponding answer format in the [Reasoning Protocol](references/reasoning-protocol.md). Lead with the decision or diagnosis, then provide only the supporting facts, gaps, applicable principles, and next steps the user needs.

For active-investing exceptions, also provide capital eligibility, a passive comparison, company research results, thesis invalidation conditions, the research conclusion, and a separate execution action. Provide ledger writeback fields only when authorized and in scope.

Use tables when they make checks and comparisons easier to review. Answer simple questions briefly.

## Required Components

- This file: domain entry point.
- [Assets Data Contract](contract.md): three-sheet structure, provenance, correction, and closing rules, with a `version` in frontmatter.
- The `assets` entry in the private repository's `manifest.yaml`.
- The private repository's principle file `principles/domains/assets.md` and summary file `summaries/assets.md`.
