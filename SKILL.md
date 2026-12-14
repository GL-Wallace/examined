---
name: examined
description: Use when the user wants to think through a personal decision, examine evidence and trade-offs against their context and principles, or record and review how their thinking changes.
---

# Examined

Examined helps me think better while keeping decisions mine. It organizes personal values, principles, current circumstances, and decision processes so AI can understand "who I am, what I believe, how those views developed, and how things stand" and participate in discussion. Evidence-based challenges, relevant frameworks, cross-domain reasoning, and linked records help me examine choices and learn from changes in my understanding. Domain-specific records and operations depend on enabled domains and their contracts; the broader vision does not imply every domain is implemented.

## Reading Order

1. Read this `SKILL.md` to understand the method.
2. Read `manifest.yaml` at the root of the private repository for enabled domains and their Drive locations.
3. Read `summaries/overview.md` for triage, then read further as needed.

Domains are defined once, in `manifest.yaml`. The Skill does not hard-code a domain list. See the [domain contract](core/domain-contract.md) for required domain components.

## Triage

At the start of each session, assess how many domains are involved, whether the choice is reversible, and how large its impact is. Choose a loading level: Brief, Standard, or Full. Use the higher level in borderline cases. See [triage and staged loading](core/triage.md).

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

When an important discussion ends or pauses, AI proposes a short draft and records it only after my confirmation: `decision` (a choice made), `insight` (a change in understanding or interim reflection), or `review` (results checked against the original decision). Mark new insights as unresolved, reflective, or a confirmed change. Record before-and-after judgments and reasons for change, separating understanding, values or standards, circumstances, and actions; never invent a process. Journals preserve history, summaries describe the present, and principles preserve explicitly adopted practices. In new sessions, follow summary links into history. Record nothing when there is nothing worth retaining.

## Domain Routing

Read enabled domains from the private repository's `manifest.yaml`; do not hard-code the list. Each domain has an entry point and contract under `domains/<id>/` in the Skill. See [data model and Drive layout](core/data-model.md) for data shapes, corrections, and storage, and [principle lifecycle](core/principle-lifecycle.md) for deriving, adopting, revising, and retiring principles.

## Private Repository Location

Use local storage first: set `EXAMINED_ME` to a separate personal records directory. Local scripts also support the ignored `me/` directory. The public repository contains only methods and synthetic examples. Personal records stay private; sensitive originals stay in private Drive. Without private-repository or Drive access, state the gap and provide general analysis or request only the minimum necessary material. Internet access, connector reads, and disclosure of originals to other tools depend on actual permissions and this session's authorization; do not assume integrations are connected.

## Language

The public Skill is written in English. Personal records and source evidence may be English, Chinese, or a mixture. Preserve source wording and the user's language preference when discussing or recording personal information. English public guidance does not require migrating or automatically translating existing personal records or evidence.

## Writing

Label unconfirmed drafts "Pending confirmation; not saved". After approval, report "Saved" and give the location only when writing is supported and the target file or record was actually written. Without access or after failure, report "Not saved" and provide a usable draft. Event records are append-only; append corrections rather than overwrite originals. Public demos are for read-only testing and must never be used as destinations for real personal records.
