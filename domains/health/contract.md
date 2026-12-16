---
title: Health data contract
domains: [health]
version: 1
---

# Health data contract

## Ownership and activation

Use the existing [domain contract](../../core/domain-contract.md) and [data model](../../core/data-model.md). Public files contain methods and references only. Personal principles and one current summary belong in the private repository; original evidence belongs in private Drive storage.

Health remains `planned` until separately authorized. At activation use `contract_version: 1`, `drive.records: health`, `drive.raw: _raw/health`; declare only actual readable records in manifest `records`. An empty list can represent no records yet. These are future locations, not folders or data sources created by this contract.

## Layout and granularity

Paths below are relative to the existing Drive root:

- `_raw/health/`: originals; suggested source groups `medical`, `wearables`, `workouts`, `nutrition`.
- `health/`: readable derived records only when needed, optionally using the same source groups.
- Private `summaries/health.md`: the single rebuildable current view.
- Private `principles/domains/health.md`: personal rules and candidates, with explicit item states.

Preserve original content, language and export metadata. Follow the core archive naming convention on initial authorized filing, retaining the original filename in provenance; never rename or overwrite an archived original. Chinese evidence is not replaced by an English translation. Exclude unnecessary identifiers from derived material. Reading authorization is not upload or sharing authorization.

No new table, database, importer or series/document framework is introduced. Select the smallest useful extraction after inspecting the first authorized real sample. Recurring completed sessions/observations can be append-only events; an extracted report is source-linked evidence, not a new diagnosis. The summary is a view, not an event log.

## Required provenance and extraction

Every derived item identifies its original path/file and source location (page, row or export identifier where available), provider/device/app, source date, reporting period, extraction date and verification state. User-supplied history uses `manual` plus reporting date/context. Unknown fields are explicitly unknown, not fabricated. Preserve timestamps/time zones; if absent, mark unknown rather than assume a zone.

For medical results retain original test name, value, unit, laboratory reference range, flags, date and source when supplied. Keep reference ranges distinct from diagnostic thresholds. Preserve original medication name, dose, route/frequency where supplied; uncertain translations, unreadable text and ambiguous units require confirmation. Check materially consequential extraction against the original before using it for advice. Unverified OCR is not a validated clinical record.

Label claims separately:

- **Reported finding:** what the report says at its date.
- **Clinician-confirmed diagnosis/instruction:** attributed clinician/source, date and scope.
- **Self-report:** user-reported history, symptoms, intake or activity.
- **AI interpretation:** hypothesis, limitations and supporting sources; never silently promoted to fact.

Use `unknown`, `not provided` or `not assessed` for missing information. Use `none reported` only after explicit reporting with date/context. A missing allergy field does not mean no allergies. Follow-up completion is unknown unless supported, not inferred from elapsed time.

## Workouts, nutrition and wearables

Keep proposed plans, confirmed plans with effective date, completed activity/intake and outcomes separate. Record exercises, sets, repetitions, load, effort and discomfort only where available/useful. Food quantities may be estimates; identify their basis. Label device estimates, self-report and directly recorded measurements.

Before aggregating, compare source IDs, timestamps, activity type and duration for duplicates/overlapping exports. Retain provenance; count a confirmed duplicate workout once. If matching is uncertain, flag it and withhold a misleading aggregate rather than arbitrarily merge. An updated export is not automatically a second session.

Missing observations are not zero, inactivity or non-adherence. Compare compatible periods and methods; disclose gaps and device changes. Watch energy, food calories, sleep stages and inferred recovery are not exact. Parallel trends alone do not establish causation. Metric accuracy remains unverified unless relevant independent validation has been reviewed.

## Corrections and current views

Never edit originals or existing event facts. Append a correction identifying the affected record, corrected value/interpretation, reason, date and source. Resolve corrected/superseded items when building the current view so obsolete facts do not remain current. Correct derived non-event extracts with a source-linked correction note and clear supersession; do not retain two apparently current extracts. No separate audit subsystem is required.

Rebuild/update the summary only from authorized records, using their correction chains. Include coverage/freshness, medical context, outstanding care, confirmed goals/constraints, current confirmed plan/effective date, actual training/nutrition/recovery, outcomes and interpretations with sources. Keep it concise and distinguish unknown from none, stale from current, and hypotheses from confirmed decisions. No personal facts or targets are supplied by this contract.

## Review before use

Manually verify consequential values/units/translations, provenance, claim labels, compatible periods, duplicate handling, plan/actual separation and correction resolution. Check restrictions and safety boundaries in the [domain entry](domain.md) before advice. The [synthetic review cases](../../tests/health/prompts.md) assess policy coverage only; neither those cases nor structural repository checks establish clinical correctness or importer behavior.
