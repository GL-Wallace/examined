---
title: "{{domain_title}} Data Contract"
domains: ["{{domain_id}}"]
version: 1                  # Must match contract_version in the private repository's manifest.yaml
---

# {{domain_title}} Data Contract

## Records

| Record | Format | Shape | Change rules |
|---|---|---|---|
| (Record name) | (sheets / markdown) | (rule / snapshot / event / period / view) | (Specify according to shape) |

Shape meanings:

- Rule `rule`: plans and strategies; editable, with changes logged.
- Snapshot `snapshot`: state at a point in time; current values may change, with point-in-time state frozen at monthly closing.
- Event `event`: something that happened; append-only, with appended corrections for errors.
- Period `period`: a period's summary and closing; frozen after closing.
- View `view`: calculated from other tables; read-only and rebuildable.
- Reserved: time series `series` and document `document`.

## Sources

Every record must be traceable: enter a filename in `_raw/` or "manual". A dedicated "Source" column is recommended. Personal records and source evidence may be English, Chinese, or mixed; preserve source wording and the user's language preference without requiring migration or automatic translation.

## Corrections

Never edit event records. Append a correction row identifying the original row, replacement value, reason, and date. (Specify which columns hold correction information.)

## Granularity

(How much detail to extract. Originals are retained permanently, so records may start coarse and become more detailed later.)

## Validation Rules

1. (Validation rules for this domain's records.)
