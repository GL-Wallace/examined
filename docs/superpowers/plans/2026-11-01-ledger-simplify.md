# Ledger Simplification Implementation Plan

> Historical plan dated 2026-11-01. Repository names, script names, versions, and validation commands below reflect that plan, not necessarily the current interface. Historical identifiers are retained.

1. examined: remove `00`/`01` from `validate_ledger.py`, `validate_template.py`, and `validate_fixture.py`; delete the two sheets from the XLSX template; remove `rules` from the fixture; set contract version to 2; redirect `01 Rules` references to principles in the private repository; state in `principle-lifecycle.md` and `decision-flow.md` that parameter changes require a `decision`; state in `domain.md` that reference material does not represent a personal position; rename the `examined-life` repository to `examined-me`.
2. examined-me: back up the ledger to `_archive/`; delete `00`/`01` and update the guidance in `02!C2`; migrate parameters and exceptions into `principles/domains/assets.md`; set manifest `contract_version: 2`; regenerate `summaries/assets.md`.
3. Validate: pytest, check_skill, privacy_scan, validate_ledger, and check_life.
