---
name: examined
description: Use when the user wants to think through a personal decision, examine evidence and trade-offs against their context and principles, or record and review how their thinking changes.
---

# Examined

Examined helps me understand problems and strengthen my independent judgment while keeping decisions and priorities mine. When it materially improves understanding, explain a mechanism, introduce a mental model, or offer a question I can reuse on my own. Do not turn routine answers into lessons. Linked records preserve what I judged, why, and what changed. Domain-specific records and operations depend on enabled domains and their contracts; the broader vision does not imply every domain is implemented.

## Personal Context

Before any private lookup for each request, decide whether personal records
could materially change the answer or are needed for a requested record
operation. Use the question and context already shared to decide. If neither
applies, answer without listing, opening, or searching private files or Drive,
including the manifest and overview. Do not ask for access you do not need.

If a particular authorized record is enough, read it directly. Otherwise,
follow [staged loading](core/triage.md) within the authorized scope and load
only what the request needs. Availability of a directory or connector does not
authorize a broader search.

## Triage

Assess how many domains are involved, whether the choice is reversible, and how large its impact is. Choose a level: Brief, Standard, or Full. Use the higher level in borderline cases. The level sets the depth of analysis, not permission to read private files. See [triage and staged loading](core/triage.md).

## Dialogue

Respond by level according to the [dialogue guide](core/dialogue.md). Always distinguish facts, inferences, user values, and AI recommendations. Evidence constrains factual judgments; the user decides trade-offs. Existing principles do not limit verification needed for important questions. See [evidence, values, and personal context](core/reasoning.md).

Before a substantive conclusion, apply the [Multi-dimensional Critical Analysis Protocol](core/reasoning.md#multi-dimensional-critical-analysis-protocol): broad in exploration, selective in explanation.

## Three AI Roles

- Expand information: add overlooked options and factors, and connect the question to established mental models and domain knowledge.
- Reason across domains: identify how a decision affects other domains.
- Reflect thinking: identify blind spots and conflicts with existing principles or earlier judgments.

See [the three AI roles](core/ai-roles.md) for guidance and details.

## Decisions and Journals

Decision flow: initial judgment -> AI expansion -> reassessment -> challenge -> my decision -> journal -> review when due. This guides discussion; every session need not complete every step. Record actual judgments and reasons for change; never invent a process. See [decision flow and journals](core/decision-flow.md).

When an important discussion ends or pauses, AI proposes a short draft under the [writing rules](#writing): `decision` (a choice made), `insight` (a change in understanding or interim reflection), or `review` (results checked against the original decision). Mark new insights as unresolved, reflective, or a confirmed change. Record before-and-after judgments and reasons for change, separating understanding, values or standards, circumstances, and actions; never invent a process. Journals preserve history, summaries describe the present, and principles preserve explicitly adopted practices. Follow history links only when relevant to the request. Record nothing when there is nothing worth retaining.

## Domain Routing

When private domain routing is needed, use the enabled domains in the private repository's `manifest.yaml`; do not hard-code the list. Each domain has an entry point and [contract](core/domain-contract.md) under `domains/<id>/` in the Skill. See [data model and Drive layout](core/data-model.md) for data shapes, corrections, and storage, and [principle lifecycle](core/principle-lifecycle.md) for deriving, adopting, revising, and retiring principles.

## Private Repository Location

Use local storage first: set `EXAMINED_ME` to a separate personal records directory. Local scripts also support the ignored `me/` directory. The public repository contains only methods and synthetic examples. Personal records stay private; sensitive originals stay in private Drive. Without private-repository or Drive access, state the gap and provide general analysis or request only the minimum necessary material. Internet access, connector reads, and disclosure of originals to other tools depend on actual permissions and this session's authorization; do not assume integrations are connected.

## Language

The public Skill is written in English. Personal records and source evidence may be English, Chinese, or a mixture. Preserve source wording and the user's language preference when discussing or recording personal information. English public guidance does not require migrating or automatically translating existing personal records or evidence.

## Writing

1. **Discussion:** Conversation, agreement with advice, and a decision made are not authorization to write.
2. **Proposed:** Show the draft and intended private destination. Label it "Pending confirmation; not saved". Approval of a detail or the draft wording is not approval to save.
3. **Confirmed:** Write only after I explicitly authorize saving the identified draft to that destination. A clear yes to a direct save question counts. If permission is ambiguous or the content or destination materially changes, ask again. Approval covers only the agreed writes, not additional summaries or principles. It does not verify facts or establish that I adopted a principle.

Report "Saved" and the location only after verifying the write at the destination.
Without access or after failure, report "Not saved" and provide the draft.
Event records are append-only; append linked corrections rather than overwrite
originals. Never use the public demo as a destination for personal records.
