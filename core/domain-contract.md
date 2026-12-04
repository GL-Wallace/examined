---
title: Domain Contract
---

# Domain Contract

## Domain Definition

Domains are defined once in the private repository's `manifest.yaml`. The Skill, private repository, and Drive use the same domain ID. The Skill does not hard-code a domain list; it defines only the components every domain needs.

## Required Components

| Component | Location | Content |
|---|---|---|
| Domain entry point | Skill `domains/<id>/domain.md` | Routing and loading rules |
| Data contract | Skill `domains/<id>/contract.md` | Frontmatter `version`; table shapes, sources, corrections, granularity, and validation rules in the body |
| Manifest entry | Private repository `manifest.yaml` | Domain ID, title, status, contract version, Drive locations, records |
| Principles file | Private repository `principles/domains/<id>.md` | Domain principles |
| Summary file | Private repository `summaries/<id>.md` | Current state, trends, and anomalies |

A `planned` domain needs only an ID, title, and status in the manifest. Complete the remaining components when it becomes `active`.

For a new domain, copy the [domain entry template](../templates/domain/domain.md) and [data contract template](../templates/domain/contract.md). Use the [principles template](../templates/principles.md) and [domain summary template](../templates/summary.md) for personal files. See the [principle lifecycle](principle-lifecycle.md) for principles and [data model and Drive layout](data-model.md) for table shapes.

## Manifest: `manifest.yaml`

```yaml
version: 1
drive_root: examined-life          # Top-level Drive folder; paths below are relative to it
domains:
  - id: assets
    title: Assets
    status: active                 # active | planned
    contract_version: 1            # Matches version in Skill domains/assets/contract.md frontmatter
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

See the [manifest template](../templates/manifest.yaml).

## Validation

- `check_skill.py`: checks that relative links within the Skill resolve, every `domains/<id>/` contains `domain.md` and `contract.md`, and all templates exist under `templates/`.
- `check_me.py <personal-records-path>`: checks the manifest, active domains' principles and summaries, contract versions, and journal filenames and frontmatter. Validates internal `links` paths, `reviews` references to existing decisions, and `insight_state` values when present. Does not judge body truthfulness or sufficiency of evidence.
- `privacy_scan.py`: the Skill repository must contain no real amounts, account numbers, private links, or private-repository content.
- Asset ledger validation uses the existing finance-os scripts. Export the ledger from Drive as xlsx to validate locally; in ChatGPT's web interface, AI checks it manually against `contract.md`.
