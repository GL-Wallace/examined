---
title: Assets Domain Contract
type: contract
domains: ["assets"]
version: 2                  # Must match contract_version in the private repository's manifest.yaml.
---

# Assets Domain Contract

## Record

The assets domain has one record: Drive `assets/assets-ledger`, in Google Sheets format, structured from the [Ledger Template](ledger-template.xlsx). The ledger records facts only, using a three-sheet structure. Sheet and column names are retained from finance-os; do not add columns. Investment parameters (reserve floor and monthly passive contribution amount) and active-investing exceptions are personal choices stored in the private repository's `principles/domains/assets.md`; changes go through the decision log. The private repository's `summaries/assets.md` provides the summary view.

| Sheet | Shape | Mutation Rule |
|---|---|---|
| `02 Balance Sheet` | `snapshot` | Current values may be updated; monthly closing freezes the point-in-time state in `_archive/` |
| `03 Monthly History` | `period` | The current month's row may be updated; closing freezes that row |
| `04 Investment Flow` | `event` | Append only; append corrections for errors |

Common conventions:

- Row 1 is the title, row 2 the instructions, row 4 the header, and data starts at row 5 on every sheet.
- Calculate CNY, USD, and HKD separately, preserving native-currency boundaries. Do not add them or infer consolidated net worth without an explicit dated conversion basis.
- Keep formula columns as formulas; do not enter values manually.

## `02 Balance Sheet`

Shape: `snapshot`. `B2` is the snapshot date.

Headers: `ACCOUNT`, `ASSET NAME`, `TICKER / CODE`, `CURRENCY`, `QUANTITY`, `AVG COST PRICE`, `CURRENT PRICE`, `CURRENT VALUE LOCAL`, `NOTES`.

Mutation rule: update current values together for one snapshot date; keep `CURRENT VALUE LOCAL` as a formula. Do not retain historical states in this sheet; freeze them in monthly closing archives.

## `03 Monthly History`

Shape: `period`. Each row represents one economic month.

Headers: `ECONOMIC MONTH-END`, `SALARY CNY`, `OTHER EARNED CNY`, `LIVING EXPENSE CNY`, `OTHER EXTERNAL FLOW CNY`, `NET SAVING CNY`, `CNY ASSETS`, `USD ASSETS`, `HKD ASSETS`, `CLOSE STATUS`, `NOTES`.

`CLOSE STATUS` values: `Awaiting Month-End Snapshot`, `Awaiting Monthly Inputs`, `Ready to Close`, `Closed`.

Mutation rule: the current month's row may be updated before closing. At closing, freeze `CNY ASSETS`, `USD ASSETS`, and `HKD ASSETS`, and set `CLOSE STATUS` to `Closed`. Do not modify that row afterward. Keep `NET SAVING CNY` as a formula.

## `04 Investment Flow`

Shape: `event`. Each row represents an actual investment or currency-exchange event, recorded on its actual date.

Headers: `EVENT DATE`, `ACTION`, `ASSET / PURPOSE`, `TICKER`, `CURRENCY`, `AMOUNT LOCAL`, `QUANTITY`, `CNY PAID / RECEIVED (FX ONLY)`, `NOTES`.

`ACTION` values: `Passive Buy`, `Passive Sell`, `Active Buy`, `Active Sell`, `FX Buy`, `FX Sell`, `Dividend`, `Interest`, `Fee`.

Mutation rule: append only. Do not invent dates or backfill events. `Passive Buy` rows establish executed contributions; planned amounts live in the private repository's `principles/domains/assets.md`. Report differences between plan and execution only.

## Provenance

Record provenance in the existing `NOTES` column; do not add a source column. Use either English default:

- `Source: <_raw filename>`, for example `Source: 2026-10-31-cmb-statement.pdf`.
- `Source: Manual`.

Every row in `02 Balance Sheet`, `03 Monthly History`, and `04 Investment Flow` requires provenance. Existing localized source and manual-entry annotations remain valid; do not rewrite private historical records merely to translate them.

## Corrections

Never modify rows in `04 Investment Flow`. When an error is found:

1. Append a reversal row: copy every column from the original row, negate `AMOUNT LOCAL`, and set `NOTES` to `Correction: row N, reason`.
2. Append the correct record, with provenance as usual.

Existing localized correction annotations remain valid. Normally `AMOUNT LOCAL` is positive and `ACTION` indicates direction. `validate_ledger.py` flags reversal rows as nonpositive amounts; recognize them as corrections under this convention during reconciliation rather than treating them as errors.

## Granularity

The ledger is not a transaction-by-transaction bank statement. `02 Balance Sheet` records holdings; `03 Monthly History` records monthly income and expense totals; `04 Investment Flow` records each investment, currency exchange, dividend, interest payment, and fee. Finer detail remains in original documents under `_raw/assets/` and is extracted only when needed.

## Monthly Closing

Follow the [monthly closing approval rules](../../core/data-model.md#monthly-closing) before changing the ledger or any private files.

Close the assets domain in this order:

1. Sort `_inbox/`; rename assets-domain originals and move them to `_raw/assets/`.
2. Update `02 Balance Sheet` to the month-end snapshot, complete that month's events in `04 Investment Flow`, and validate the records. Fill the month's row in `03 Monthly History`, freeze asset values in all three currencies, and set `CLOSE STATUS` to `Closed`.
3. Export the ledger as xlsx to `_archive/assets/YYYY-MM-assets-ledger.xlsx` as a frozen snapshot.
4. Generate `periods/assets/YYYY-MM.md` in the private repository with status `closed`.
5. Regenerate `summaries/assets.md` and `summaries/overview.md`, and commit to the private repository.

## Validation Rules

1. All three sheets must exist with exact names and row-4 headers matching this contract.
2. `ACTION` and `CURRENCY` in `04 Investment Flow` must use only the values listed in this contract; `CURRENCY` is restricted to CNY, USD, and HKD.
3. A `Closed` monthly row must include a month-end date, salary, and living expenses, and `NET SAVING CNY` must match its formula.
4. When an xlsx export is available, run `scripts/assets/validate_ledger.py <ledger-file>`; otherwise, have the AI check each rule manually against this contract. See [Ledger and Net Worth](references/ledger-and-net-worth.md) for detailed rules.
