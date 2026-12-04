# Examined Design Document

> Historical design record. Names, sample versions, and decisions describe the design on 2026-10-30, including choices later superseded. Use [SKILL.md](../../../SKILL.md) and [core/](../../../core/) for current operating guidance. Legacy localized annotation examples are represented with Unicode escapes to preserve their original text.

> The unexamined life is not worth living. — Socrates

## 1. Intent

Represent personal values, principles, current circumstances, and decision processes as data so any AI can understand "who I am, what I believe, and how things stand" and participate in decisions. The ultimate purpose is not to let AI decide for me, but to improve my own understanding and decision-making through ongoing deliberation with AI.

Two fundamental views:

- Data is objective and does not change with personal beliefs.
- Journals record changes in understanding and are as important as data.

## 2. Goals, Non-Goals, and Anti-Goals

Goals:

- A portable method (skill) that works across AIs and computers.
- A private record of understanding that shows how thinking evolves.
- Data-storage rules with Google Drive as the sole authority.
- Adapt finance-os into the first domain, "assets," and make it work; then add "health" and "career" using the same template.

Non-goals:

- Do not design health or career data details in this phase; reserve their places only.
- Do not build a database. Only when large time-series datasets arise (such as Apple Watch data), generate a temporary query cache during analysis and discard it afterward.
- Do not automate trading, bookkeeping, or any action performed on my behalf.

Anti-goals (technically usable outcomes that would still mean failure):

- The AI agrees with me without challenging my judgment.
- Principles become slogans without applicability conditions or counterexamples and cannot be revised.
- The same data has two authoritative versions.
- Adding a domain requires changes in many places and multiple naming schemes.

## 3. Constraints

- Primary use: ChatGPT on the web, reading through Google Drive and GitHub connectors. This was tested successfully. Local AI tools (such as Trae) are optional.
- Linux operating system, with no official Drive desktop client.
- AI may read original data directly, without redaction.
- Never store real personal data in public locations.

## 4. Naming Rules

All identifiers (repository names, folder names, filenames, domain IDs, and field names) use lowercase English with hyphens between words and no Chinese characters. Under this historical design, all document bodies are written in Chinese; identifiers appearing in prose use code formatting. Each document's Chinese title goes in the frontmatter `title` field.

Two exceptions: Python scripts use underscores by language convention (for example `check_life.py`); the assets ledger retains finance-os sheet and column names (for example `02 Balance Sheet`) because 16 method documents reference them.

Design meaning behind the names:

| Name | What It Is | Why This Name |
|---|---|---|
| `examined` | Skill repository: methods | The method of examination itself, belonging to no individual |
| `examined-life` | Private GitHub repository: understanding | "The examined life": my principles and thinking |
| `examined-life` | Google Drive folder: facts | Same name as the private repository: one person, two locations; written understanding in the repository, factual data in Drive |
| `assets` / `health` / `career` | Domain IDs | Assets, health, education and career |

## 5. Key Decisions

1. Two independent repositories. For local use, clone the private repository into `examined/life/` and ignore it in the skill repository's `.gitignore`. Alternatively, point `EXAMINED_LIFE` to another location. ChatGPT on the web reads the two repositories separately through the GitHub connector.
2. Drive is the sole authority for data; no database. ChatGPT reads it directly, and Sheets provides version history.
3. Use native Sheets for structured data, appending rows only. When the connector can write, the AI appends directly; otherwise it provides rows I can paste.
4. Organize folders by domain. Data shapes (snapshot, event, etc.) belong in each sheet's contract, not in the folder structure.

## 6. Overall Structure

| Container | Location | Content | Nature |
|---|---|---|---|
| `examined` | GitHub repository (may be public) | Methods: triage, decision process, data rules, domain methods, validation scripts | Reusable, without personal information |
| `examined-life` | Private GitHub repository | Understanding: principles, journals, summaries, closing conclusions, manifest | Text only; git records the evolution of thinking |
| `examined-life/` | Google Drive folder | Facts: originals, structured records, frozen snapshots | Sole data authority |

AI reading path:

1. Read the skill's `SKILL.md` to understand the method.
2. Read `manifest.yaml` at the private repository root to discover enabled domains and each domain's Drive location.
3. Read `summaries/overview.md` for triage, then read further as needed.

Define domains once, in `manifest.yaml`. Use the same domain ID across the skill, private repository, and Drive. The skill does not hardcode a domain list; it defines only the components each domain must provide.

## 7. Skill Repository: `examined`

```text
examined/
  SKILL.md                     Entry: triage, progressive loading, routing, AI-role summary
  core/
    triage.md                  Three triage questions and loading-tier rules
    decision-flow.md           Decision workflow and journal structure
    ai-roles.md                Three AI roles and elicitation rules
    data-model.md              Data shapes, three layers, flow, correction rules
    principle-lifecycle.md     Principle extraction, activation, amendment, retirement
    domain-contract.md         Required components of a domain
  templates/
    manifest.yaml              Private-repository manifest template
    decision.md                Decision-journal template
    insight.md                 Insight template
    review.md                  Review template
    principles.md              Principles-file template, including individual entries
    amendment.md               Amendment-proposal template
    summary.md                 Domain-summary template
    period.md                  Closing-conclusion template
    domain/                    Scaffold copied when creating a domain
  domains/
    assets/                    First domain, adapted from finance-os
      domain.md                Domain entry: routing and loading rules
      contract.md              Data contract: five sheets, shapes, validation rules
      references/              finance-os method documents
      ledger-template.xlsx     Blank ledger template
  scripts/
    check_life.py              Validate private-repository structure, manifest, frontmatter
    check_skill.py             Validate the skill's own links and structure
    privacy_scan.py            Prevent personal data entering the skill repository
    assets/validate_ledger.py  Assets-ledger validation, from finance-os
  tests/                       Script tests and synthetic sample data
  agents/openai.yaml           Integration instructions for ChatGPT and other platforms
```

### 7.1 Triage and Progressive Loading

At the beginning of every session, the AI answers three questions:

1. How many domains are involved?
2. Is the decision reversible?
3. Is the impact large?

| Tier | Trigger | Load |
|---|---|---|
| Brief | One domain, reversible, low impact, or just a concept question | Overview summary and one domain summary |
| Standard | Diagnosis or a reversible decision within one domain | Also that domain's principles and records |
| Full | Cross-domain, irreversible, or high impact | Also the constitution, cross-domain trade-offs, and relevant historical journals |

When borderline, use the higher tier. Begin the answer with one line stating the tier and loaded files. Change the tier when the user requests "in depth" or "brief."

After reading all domain summaries, the AI determines which domains are involved. The system maintains no domain relationship graph. Recurring cross-domain relationships accumulate in `trade-offs.md` through journals.

### 7.2 Three AI Roles

- Information expansion: broaden the options and factors I have not considered, and deepen the discussion by relating the problem to established mental models and domain knowledge.
- Cross-domain reasoning: identify a decision's effects on other domains.
- Cognitive mirror: identify blind spots and conflicts with existing principles or past judgments.

Elicitation rules (written into `core/ai-roles.md`):

1. Ask before answering: let me state my judgment and reasons before adding to them.
2. Strengthen the opposing case: make the strongest argument for the options I did not choose.
3. Compare with the past: cite my past journals and principles.
4. Provide a framework: explain how established knowledge approaches this kind of problem.
5. Closing question: at session end, ask "Which idea changed today?"
6. Revisit after an interval: bring up old insights when appropriate and ask "Do you still think so?"

### 7.3 Decision Workflow

Initial judgment -> AI expansion -> revised judgment -> challenge -> my decision -> journal entry -> scheduled review.

The journal records differences among the three judgments (initial, revised, and final decision). Those differences are themselves evidence of changes in understanding.

## 8. Private Repository: `examined-life`

```text
examined-life/
  manifest.yaml                Manifest: sole configuration entry
  README.md                    Repository rules
  principles/
    constitution.md            Constitution, highest level
    trade-offs.md              Cross-domain trade-offs, separate from the constitution
    domains/
      assets.md                Domain principles
    amendments/
      2026-11-02-xxx.md        Amendment proposal
  journal/
    decisions/2026/2026-10-30-xxx.md
    insights/2026/2026-10-30-xxx.md
    reviews/2026/2026-12-30-xxx.md
  summaries/
    overview.md                Cross-domain overview, read first during triage
    assets.md
  periods/
    assets/2026-10.md          Closing conclusion, frozen after closing
```

| Location | Author | When | Mutation Rule |
|---|---|---|---|
| `manifest.yaml` | Me; AI may propose | Adding a domain or changing a Drive location | May be modified |
| `principles/` | AI proposes; I approve | Patterns emerge during reviews | Modify only through `amendments/` |
| `journal/` | AI drafts; I review | At session end | Append only; reviews get new files |
| `summaries/` | AI | After each data-organization pass | Replace entirely; git retains the change history |
| `periods/` | AI drafts; I confirm | At closing | Frozen after closing |

### 8.1 Frontmatter

Every file begins with YAML frontmatter for search and validation:

```yaml
---
type: decision          # decision | insight | review | principles | amendment | summary | period
title: Whether to repay the mortgage early
date: 2026-10-30
domains: [assets, career]
status: open            # Allowed values below
links: []               # Related files, using relative paths
---
```

| type | Allowed status |
|---|---|
| `decision` | `open` (awaiting review), `reviewed` (review completed) |
| `insight` | `final` |
| `review` | `final` |
| `principles` | `current` |
| `amendment` | `proposed`, `approved`, `rejected` |
| `summary` | `current` |
| `period` | `closed` |

Field meanings and requirements:

- `date`: creation date for journals, amendment proposals, and closing conclusions; last-updated date for `summary` and `principles`.
- `decision` requires `review_on` (review date). `review` requires `reviews` (pointing to the decision file being reviewed).
- After a decision is reviewed, only `status` may change from `open` to `reviewed`. This is the sole permitted modification to an already-recorded journal entry.
- Insight status does not change. When a new insight overturns an old one, link to the old file in the new file's `links`.
- Generate a `period` once when closing is complete, directly with status `closed`; do not modify it afterward.

### 8.2 Three Journal Types

No minimum threshold. At session end, the AI classifies the session and asks whether I want to record it:

| Type | When | Content |
|---|---|---|
| `decision` | A choice was made or is being considered | Context, initial judgment, AI expansion, revised judgment, challenge, decision, factors and weights, assumptions, expectations, review date |
| `insight` | Discussion or learning produces new understanding or a changed view | Previous view, current view, why it changed |
| `review` | A decision reaches its review date | Results, assumption-by-assumption checks, attribution (judgment / luck / external factors), lessons |

Do not record casual chat. Do not organize journal folders by domain; domains belong in frontmatter's `domains` field.

### 8.3 Extracting Principles

An outcome can have multiple causes, so a principle cannot be drawn directly from a single result:

1. Record factors and assumptions separately at decision time.
2. Attribute causes during review, rather than judging only right or wrong.
3. Only after the same factor matters in at least three reviews or insights may the AI list it as a candidate principle.

Organize principles into files containing multiple entries: `constitution.md`, `trade-offs.md`, and `domains/<id>.md`. Frontmatter uses `type: principles` and fixed `status: current`. Each principle is a subsection in the body with this structure:

- ID: unique within the file, for example `assets-003`, for journals and amendment proposals to reference.
- Rule, applicability conditions, and situations where it does not apply.
- Evidence links and counterexample links.
- Origin: existing view / borrowed baseline / extracted from journals.
- Confidence: low / medium / high.
- State: candidate / active / retired. Retired principles stay in place and are not deleted.

Feedback paths for principles:

- Single-domain patterns enter `principles/domains/<id>.md`.
- Cross-domain trade-offs enter `trade-offs.md`.
- For stable trade-off rules, the AI proposes promotion to a constitutional amendment, merged after my approval.

The initial constitution borrows finance-os's `philosophy-constitution.md`, labeled "borrowed baseline."

### 8.4 Manifest: `manifest.yaml`

```yaml
version: 1
drive_root: examined-life          # Top-level Drive folder; paths below are relative to it
domains:
  - id: assets
    title: Assets
    status: active                 # active | planned
    contract_version: 1            # Matches version in the skill's domains/assets/contract.md frontmatter
    drive:
      records: assets
      raw: _raw/assets
    records:
      - name: ledger
        kind: sheets               # sheets | markdown
        file: assets-ledger
  - id: health
    title: Health
    status: planned
  - id: career
    title: Education and Career
    status: planned
```

## 9. Drive Folder: `examined-life/`

```text
examined-life/
  _inbox/                      Staging: unprocessed originals, retaining original filenames
  _raw/                        Original archive, read-only; large files may be online-only
    assets/
      2026-10-31-cmb-statement.pdf
  _archive/                    Frozen snapshots after closing, read-only
    assets/2026-10-assets-ledger.xlsx
  assets/                      Domain records
    assets-ledger              Google Sheets: five finance-os sheets
  health/                      Reserved
  career/                      Reserved
```

Rules:

- Keep the first level flat. Folders prefixed with `_` are system folders; the others are domain folders named after their domain IDs. Subdivide within a growing domain without changing the first level.
- Standardize original filenames as `YYYY-MM-DD-description.extension`, with lowercase English and hyphens in the description. Originals are append only; never rename or overwrite them.
- Choose record formats according to the data: use Google Sheets for fixed, recurring structures requiring calculations; use ordinary `.md` files in Drive for narrative or variable structures. Preserve external material's original format in `_raw/`.

## 10. Data Model

### 10.1 Three Data Layers

| Layer | Location | Content | Author | Mutation Rule |
|---|---|---|---|---|
| Originals | Drive `_raw/` | Evidence: statements, export packages, reports | External sources | Never modify |
| Records | Drive `<domain>/` | Facts: structured entries | Me, optionally assisted by AI | Append only; append corrections for errors |
| Summaries | Private repository `summaries/` | State: current circumstances, trends, anomalies | AI-generated | Replace entirely |

When answering, the AI reads summaries -> records -> originals, opening originals only when verification is needed. Every record must have traceable provenance: a filename in `_raw/` or "Manual." The domain contract defines the provenance column. For new domains, a separate source column is recommended; assets uses the existing `NOTES` column (see section 11).

### 10.2 Data Shapes

Each sheet declares its shape in the contract. The shape determines mutation and validation rules:

| Shape | Meaning | Assets Example | Mutation Rule |
|---|---|---|---|
| `rule` | Plans and policy | `01 Rules` | May be modified; log changes |
| `snapshot` | State at a point in time | `02 Balance Sheet` | Current values may be updated; monthly closing freezes point-in-time state in `_archive/` |
| `event` | Something that happened | `04 Investment Flow` | Append only; append correction rows for errors |
| `period` | Summary and closing for a period | `03 Monthly History` | Freeze the row after closing |
| `view` | Computed from other sheets | `00 Dashboard` | Read-only, rebuildable |

Shapes reserved for later domains: `series` (such as Apple Watch data) and `document` (such as a medical examination report).

### 10.3 Correction Rules

Never modify event records. When an error is found, append a correction row specifying the affected row, new value, reason, and date; the domain contract defines where correction information goes. Record plans and facts separately. Report deviations without backfilling facts.

### 10.3.1 Monthly Closing

Closing completes the period shape, in this order:

1. Organize `_inbox/` (see 10.5).
2. Validate records, fill the current month's row in `03 Monthly History`, and set `CLOSE STATUS` to closed.
3. Export the ledger as xlsx to `_archive/<domain>/YYYY-MM-<filename>.xlsx` as a frozen snapshot.
4. Generate `periods/<domain>/YYYY-MM.md` with status `closed`.
5. Regenerate the domain summary and `overview.md`, and commit to the private repository.

### 10.4 Granularity

Each domain's contract determines how much detail to extract into records. Originals are retained permanently, so records can begin coarse and become finer later by re-extracting from originals when needed.

### 10.5 Data Flow

```text
Created -> _inbox/ -> organize: identify domain, rename, move into _raw/<domain>/
        -> extract into records, fill provenance -> validate
        -> AI generates summaries, commit to the private repository
        -> decision session -> journal -> scheduled review -> extract principles
```

Organization (from `_inbox` through summary generation) happens at monthly closing. With little data, it may also be triggered manually at any time. Files remaining in `_inbox` indicate pending work. At the start of organization, the AI reports the inbox file count and each file's domain.

## 11. Assets Domain (First Module)

Adapted from finance-os (`personal-finance-os` v0.7):

- Retain the 16 method documents under `references/` and the five-sheet ledger structure unchanged; adjust only paths and entry points. Headers are in row 4. Do not consolidate CNY / USD / HKD. Do not add ledger columns.
- Provenance and corrections: record provenance in `NOTES`, using the historical localized formats `\u6765\u6e90\uff1a<_raw filename>` or `\u6765\u6e90\uff1a\u624b\u52a8` ("Source: <_raw filename>" or "Source: Manual"). Correct `04 Investment Flow` by appending a reversal row (negated amount), with `NOTES` containing `\u66f4\u6b63\uff1a\u7b2c N \u884c\uff0c\u539f\u56e0` ("Correction: row N, reason"), then append the correct record. Write both conventions into `contract.md`.
- Move the former `SKILL.md` routing and 17 operating rules to `domains/assets/domain.md`. General triage tiers follow `core/triage.md`; retain `references/reasoning-protocol.md` only for assets-specific acquisition and validation failures. State this division in `domain.md`.
- Copy general values from the former `philosophy-constitution.md` into the private repository's `principles/constitution.md`, labeled "borrowed baseline." Copy assets-specific parts into `principles/domains/assets.md`. Keep the original file in the skill as a method reference.
- Scripts: move `validate_ledger.py`, `validate_template.py`, and `validate_fixture.py` into `scripts/assets/`, preserving behavior and changing only paths. Promote `privacy_scan.py` to a skill-level script. Merge structural checks from `validate_skill.py` into `check_skill.py`; move assets-specific keyword checks to `scripts/assets/validate_references.py`.
- Other files: rename `assets/finance-os-template.xlsx` to `domains/assets/ledger-template.xlsx`; move the three files under `examples/` into `tests/assets/`; merge the former `agents/openai.yaml` into the new `agents/openai.yaml`. Do not migrate `README.md`, `CHANGELOG.md`, or `LICENSE`; write the skill repository's own versions. Discard duplicate `assets_*.xlsx` and `references_*.md` files at the source root.
- Include `version: 1` in `contract.md` frontmatter and describe the five sheets using the shape vocabulary in 10.2.

## 12. Validation

- `check_skill.py`: ensure all relative links within the skill resolve; every `domains/<id>/` contains `domain.md` and `contract.md`; all templates under `templates/` exist.
- `check_life.py <private-repository-path>`: validate `manifest.yaml` structure; each `active` domain has matching principles and summary files, and `contract_version` matches the skill contract's `version`; all journal and principle frontmatter fields are complete and valid; filenames match `YYYY-MM-DD-english-description.md`; every decision referenced by a `review` exists.
- `privacy_scan.py`: the skill repository must contain no real amounts, account numbers, private links, or private-repository content.
- Retain finance-os scripts for assets-ledger validation. Export an xlsx from Drive and validate locally; in ChatGPT on the web, the AI manually checks the rules in `contract.md`.

## 13. Left to the Implementer

- Exact template wording.
- `check_life.py` report output format.
- Exact text in `agents/openai.yaml`.
- The private repository's `README.md` wording.

## 14. Pending Practical Testing

- Whether the GitHub and Drive connectors in ChatGPT on the web can write. If they can, the AI writes directly; otherwise, it outputs complete files or pasteable rows for me to submit. Neither case changes this design's structure.
