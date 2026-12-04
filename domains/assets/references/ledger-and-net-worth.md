# Native-Currency Asset Ledger Method

Use this reference as the financial fact layer for the Personal Finance OS v0.8 workbook. The workbook is a three-sheet, balance-sheet-first system: current holdings, economic-month saving, and actual investment/FX events are recorded separately. It is not a transaction-level bank ledger and it does not produce one consolidated net-worth number.

The Skill may interpret and validate the workbook, and may write only when the user explicitly authorizes the specific edit. Workbook access never implies authority to trade, move money, or synchronize an institution.

## Governing semantics

- **Native currencies stay separate.** CNY, USD, and HKD asset totals must not be added together. A consolidated value, total portfolio weight, or cross-currency return is `Unavailable` unless the user supplies an explicit, dated FX basis outside the current contract.
- **The Balance Sheet is the position snapshot.** It records quantity, average cost, current price, and local-currency value as of one date.
- **Monthly History is an economic-month close.** It records aggregated CNY income, living expense, external flow, net saving, and frozen native-currency asset totals. It is not a trade log.
- **Investment Flow is the event record.** Purchases, sales, FX conversions, dividends, interest, and fees use their actual event dates. A purchase or FX conversion is an internal asset conversion, not income, spending, saving, or return.
- **Policy lives outside the workbook.** Reserve floors, the monthly contribution target, and active-investment exceptions are user choices kept in the private repository `principles/domains/assets.md`; changes go through a decision log. A contribution target is an intended behavior; Investment Flow shows what actually happened. Report variance rather than backfilling an event.

## Three-sheet contract

| Sheet | Role | Write rule |
|---|---|---|
| `02 Balance Sheet` | Current asset facts in local currency | Update at a dated snapshot; value column stays formula-driven |
| `03 Monthly History` | Economic-month inputs, saving, frozen native-currency asset totals, close state | Preserve closed rows; update the current row until it is closed |
| `04 Investment Flow` | Actual investment and FX events | Append actual events; never invent dates or source matching |

Do not require exactly three sheets if harmless additional tabs exist, but all three named tabs are required and their source headers must match. Do not add a new sheet merely to complete an analysis.

## Policy inputs (outside the workbook)

Read reserve floors, the monthly passive-contribution target (asset, currency, amount), and the active-exception table (`ASSET`, `TICKER`, `CURRENCY`, `STRATEGY ROLE`, `HOLDING RATIONALE`, `MAXIMUM WEIGHT`, `EXIT CONDITION`, `REVIEW DATE`, `DECISION`) from the private repository `principles/domains/assets.md`. A target does not prove execution; use matching `Passive Buy` rows in `04 Investment Flow`. Report variance; do not alter history to match.

- Blank entries mean unset, not zero. An exception with a missing rationale, cap, exit condition, or review date remains `Pending Review` for additions.
- A percentage maximum cannot be tested as a total-portfolio weight without an explicit dated FX basis; report breach status `Unknown`.
- An exception ticker absent from `02 Balance Sheet` column C is stale; an active holding without an exception entry is a coverage gap.
- Target asset weights, an aggregate active ceiling, and a rebalance threshold are not defined; keep dependent signals `Unknown`.

## `02 Balance Sheet`

Cell `B2` is the snapshot date. Header row 4 is:

| Column | Field | Rule |
|---|---|---|
| A | Account | Entered; never expose unnecessary account details |
| B | Asset name | Entered |
| C | Ticker / code | Entered join key |
| D | Currency | Entered native currency |
| E | Quantity | Entered |
| F | Avg cost price | Entered historical record in currency D |
| G | Current price | Entered snapshot-date price in currency D |
| H | Current value local | Formula: quantity × current price |
| I | Notes | Entered |

For every populated position row, H must remain a formula equivalent to `=IF(OR(E5="",G5=""),"",E5*G5)`. Average cost is not evidence of prospective value and must not drive a hold, add, or sell decision. The workbook currently inventories assets, not liabilities. Do not interpret absence of a liability row as proof that the user has no debt.

## `03 Monthly History`

Header row 4 is:

`ECONOMIC MONTH-END`, `SALARY CNY`, `OTHER EARNED CNY`, `LIVING EXPENSE CNY`, `OTHER EXTERNAL FLOW CNY`, `NET SAVING CNY`, `CNY ASSETS`, `USD ASSETS`, `HKD ASSETS`, `CLOSE STATUS`, `NOTES`.

The monthly cash-flow contract is CNY-based. When a material near-term obligation is payable in another currency, assess that obligation and the liquid resources available for it in the obligation currency. Do not silently translate it into CNY or treat unrelated CNY liquidity as proof of coverage. If the amount, due date, or matching-currency resources are unavailable, the affected liquidity conclusion is `Insufficient Data`.

Economic-month convention:

- Day 1 can finalize the prior month's living-expense total.
- Salary received around day 10 is attributed to that economic month according to the workbook convention.
- Investment and FX events always remain on their actual dates in `04 Investment Flow`; do not shift them into the economic month to manufacture matching.

Net saving is `salary + other earned income - living expense + other external flow`. Column F must be formula-driven for current-contract rows. Columns G:I are native-currency month-end asset snapshots. While a month is open, formulas may preview these values only when `02 Balance Sheet!B2` equals the economic month-end. At close, freeze all three values and set status to `Closed`. Valid workflow states are `Awaiting Month-End Snapshot`, `Awaiting Monthly Inputs`, `Ready to Close`, and `Closed`.

The earliest imported legacy row may be incomplete. Treat it as historical coverage with limited confidence, not as proof of a contract failure. Closed v0.7 rows must have a month-end date, salary, living expense, formula-consistent net saving, and a valid close status; missing frozen asset totals must be disclosed as a historical data gap.

## `04 Investment Flow`

Header row 4 is:

`EVENT DATE`, `ACTION`, `ASSET / PURPOSE`, `TICKER`, `CURRENCY`, `AMOUNT LOCAL`, `QUANTITY`, `CNY PAID / RECEIVED (FX ONLY)`, `NOTES`.

Allowed actions are `Passive Buy`, `Passive Sell`, `Active Buy`, `Active Sell`, `FX Buy`, `FX Sell`, `Dividend`, `Interest`, and `Fee`. Allowed currencies are `CNY`, `USD`, and `HKD`.

- Event date is an actual date. If a legacy distribution has no exact date, preserve the uncertainty in Notes rather than inventing a day.
- Amount is a positive magnitude; action supplies the economic direction.
- Buy/sell events require a ticker, currency, amount, and normally quantity.
- FX rows require the acquired/disposed currency amount and the actual CNY paid or received when known.
- A passive-policy check uses `Passive Buy` plus the asset key and currency parsed from the active monthly rule, grouped by actual calendar month. Do not treat an FX Buy as purchase evidence.
- Dividends and interest are investment cash events, not earned income or external saving. Fees are costs, not living expense unless the user explicitly defines otherwise.

## Supported calculations

- Native-currency assets = sum H grouped by currency D.
- Immediate CNY cash = sum H for ticker `CASH-CNY`.
- CNY defensive reserve = `CASH-CNY` plus the designated low-risk reserve asset(s) defined by the current rules/workbook.
- Reserve/floor = CNY defensive reserve divided by `CNY Defensive Reserve Floor`.
- Immediate cash runway = immediate CNY cash divided by average of the latest up to three populated living-expense totals; state the number of months used.
- Net saving = B + C - D + E in Monthly History.
- Saving rate = net saving divided by salary plus other earned income; state the denominator and suppress when it is zero.
- Contribution adherence for a period = actual qualifying passive buys versus the configured monthly rule. Show asset, currency, target, actual, variance, evidence dates, and explanation status.
- Native-currency asset change = current closed G:I value minus the prior comparable closed value for the same currency. Do not label this investment return because it also includes purchases, sales, distributions, and valuation movement.

Unsupported without additional evidence: consolidated net worth across currencies; total-portfolio or active-position weights; a market/FX return plug or capital bridge; performance attribution separating contributions from market return; verified liabilities or off-ledger assets.

## Reconciliation sequence

1. Confirm the three required tabs and row-4 headers.
2. Read policy inputs from the private repository `principles/domains/assets.md`.
3. Validate the Balance Sheet snapshot date, numeric inputs, formula-driven local values, and native-currency totals.
4. Validate economic-month dates, chronology, saving formulas, and close states. For a same-date Balance Sheet/month-end pair, compare each currency total independently with G:I.
5. Validate Investment Flow dates, actions, currencies, and action-specific required fields.
6. Reconcile the configured passive target with actual qualifying buys by event month; keep policy, FX acquisition, and execution separate.
7. Match exception tickers to the Balance Sheet. Do not calculate cross-currency weights without a dated FX basis.

State coverage before conclusions. A missing account, stale price, open month, absent event, or unrecorded liability limits only the conclusions it affects. Pending transactions may differ from statements; snapshot prices are dated; distributions and FX can cause cash/position timing differences; cost basis and market value are different concepts; closed historical rows may predate the full v0.8 contract.
