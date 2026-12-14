---
title: Data Model and Drive Layout
---

# Data Model and Drive Layout

## Drive Folder: `examined-life/`

```text
examined-life/
  _inbox/                      Staging: unprocessed originals, original filenames retained
  _raw/                        Read-only originals archive; large files may be online-only
    assets/
      2026-10-31-cmb-statement.pdf
  _archive/                    Read-only snapshots frozen after closing
    assets/2026-10-assets-ledger.xlsx
  assets/                      Domain records
    assets-ledger              Google Sheets: three finance-os sheets
                               (02 Balance Sheet, 03 Monthly History, 04 Investment Flow)
  health/                      Reserved
  career/                      Reserved
```

Rules:

- Keep the top level flat. Names prefixed with `_` are system folders; other folders use domain IDs. Subdivide growing domains internally without changing the top level.
- Name originals `YYYY-MM-DD-description.extension`, with lowercase English words and hyphens in the description. Add originals without renaming or overwriting archived originals.
- Choose formats based on the data: Google Sheets for fixed, repeated structures requiring calculations; ordinary `.md` files in Drive for narrative or variable structures. Keep external material in its original format under `_raw/`.

## Storage Boundaries

The public Skill repository contains only general methods, templates, validation tools, and independently generated synthetic examples. Personal summaries, confirmed principles, journals, and nonpublic source references belong in a separate personal records directory, used locally by default. Private Drive holds originals and domain-contract records or archives, with permissions managed separately from the personal repository. Never move shared links, originals, or personal summaries into the public repository.

Personal records and source evidence may be English, Chinese, or mixed. Preserve source wording and the user's language preference. Public English guidance does not require migration or automatic translation of existing personal material.

## Three Data Layers

| Layer | Location | Content | Author | Change rules |
|---|---|---|---|---|
| Originals | Drive `_raw/` | Evidence: statements, exports, reports | External sources | Never modify |
| Records | Drive `<domain>/` | Facts: structured entries | Me, with optional AI assistance | Append-only; append corrections for errors |
| Summaries | Private repository `summaries/` | State, trends, anomalies, and current discussion conclusions | AI prepares; I confirm | Update from sources, retaining valid content; changes in understanding stay in journals |

When private context is needed and authorized, read the narrowest source that can answer the question. Use summaries to locate relevant records when necessary; open originals only when necessary and authorized. Every record must be traceable: use a filename in `_raw/`, a reference retrievable in private storage, or "manual". Summary figures and identifiers must come from records; do not add information absent from those records or let AI fill it in. Public demos do not read Drive; they use independently invented text as evidence. Domain contracts define source fields.

## Data Shapes

Each table declares its shape in its contract. The shape governs updates and validation:

| Shape | Meaning | Asset-domain example | Change rules |
|---|---|---|---|
| Rule `rule` | Plans and strategies | Private repository `principles/` | Editable; log changes |
| Snapshot `snapshot` | State at a point in time | `02 Balance Sheet` | Current values may change; monthly closing freezes point-in-time state into `_archive/` |
| Event `event` | Something that happened | `04 Investment Flow` | Append-only; append correction rows |
| Period `period` | A period's summary and closing | `03 Monthly History` | Freeze the row after closing |
| View `view` | Calculated from other tables | Private repository `summaries/` | Read-only; rebuildable |

Reserved for future domains: time series `series` (such as Apple Watch data) and document `document` (such as medical examination reports).

## Corrections

Never edit event records. When an error is found, append a correction row identifying the original row, replacement value, reason, and date. Domain contracts specify which columns hold corrections. Keep plans separate from facts; report deviations without backfilling them.

## Monthly Closing

A review is read-only unless the user approves specific changes. Before closing,
show the proposed ledger changes, file moves, exports, record destinations, and
any Git commit. Follow the [writing rules](../SKILL.md#writing) and perform only
the operations the user explicitly approves.

Closing completes a period in this order:

1. Process `_inbox/` (see "Data Flow" below).
2. Validate records, fill the current month's `03 Monthly History` row, and set `CLOSE STATUS` to `Closed`.
3. Export the ledger as xlsx into `_archive/<domain>/YYYY-MM-<filename>.xlsx` as a frozen snapshot.
4. Generate `periods/<domain>/YYYY-MM.md` with `status: closed`.
5. Regenerate the domain summary and `overview.md`, and commit to the private repository.

Use [period.md](../templates/period.md) for closing conclusions and [summary.md](../templates/summary.md) for summaries.

## Granularity

Each domain contract determines extraction granularity. Originals are retained permanently, so records can start coarse and be re-extracted in finer detail later.

## Data Flow

```text
Creation -> _inbox/ -> Process: identify domain, rename, move to _raw/<domain>/
         -> Extract records with sources -> Validate
         -> AI generates summaries; commit to private repository
         -> Decision session -> Journal -> Review when due -> Derive principles
```

Processing, from `_inbox` through summary generation, happens during monthly closing. With little data, it can also be triggered manually at any time. Files remaining in `_inbox` mean work remains. At the start of processing, AI reports the file count and each file's domain.

See [decision flow and journals](decision-flow.md) for decision sessions and journals.
