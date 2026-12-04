---
title: "{{domain_title}} Domain Entry"
domains: ["{{domain_id}}"]
---

# {{domain_title}} Domain Entry

To create a domain, copy this directory into the Skill's `domains/{{domain_id}}/` and register the same domain ID in the private repository's `manifest.yaml`.

## Routing

(Which questions belong to this domain, and which files to read for each.)

## Loading Rules

Use the Skill's general triage levels. This section lists only this domain's additional content at each level:

| Level | Load |
|---|---|
| Brief | Domain summary |
| Standard | Also load domain principles and records |
| Full | Also load relevant historical journals; read originals when verification is needed |

## Operating Rules

1. (Domain-specific operating rules.)

## Required Components

- This file: domain entry point.
- `contract.md`: data contract with frontmatter `version`.
- Manifest entry in the private repository's `manifest.yaml`.
- Principles file `principles/domains/{{domain_id}}.md` and summary `summaries/{{domain_id}}.md` in the private repository.
