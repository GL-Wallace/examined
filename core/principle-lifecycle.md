---
title: Deriving, Adopting, Revising, and Retiring Principles
---

# Deriving, Adopting, Revising, and Retiring Principles

## Derivation

Outcomes have multiple causes; a principle cannot be inferred directly from a single result:

1. Record factors and assumptions separately when making a decision.
2. Attribute causes during review, rather than only judging right or wrong.
3. When generalizing from personal experience, AI proposes a candidate principle only after the same factor played a role in at least three reviews or confirmed-change insights (`insight_state: confirmed_change`) about different experiences. Duplicate records of the same experience do not count again. Older records count only when they explicitly document the user's confirmation of change.

Correcting factual errors does not require three records. When reliable new evidence affects applicability, or I explicitly change a value trade-off, AI may directly propose a revision, explaining its basis and limits. My approval is still required.

See [decision flow and journals](decision-flow.md) for recording decisions and reviews.

## Principle Files

Organize principles into files containing multiple entries: `constitution.md`, `trade-offs.md`, and `domains/<id>.md`, all under the private repository's `principles/`. Frontmatter uses `type: principles` and fixed `status: current`. See the [principles template](../templates/principles.md).

## Entry Structure

Each principle is a section in the body containing:

- ID: unique within its file, such as `assets-003`, for journals and amendment proposals to reference.
- Rule, level, reason for adoption, conditions of applicability, and exclusions.
- Evidence links and counterexample links.
- Origin: existing view / borrowed baseline / derived from journals. "Borrowed baseline" identifies a reference source, independently of adoption. Candidates or entries without explicit grounds for adoption do not represent my position.
- Confidence: low / medium / high.
- State: candidate / adopted / retired. Retired principles stay in place; do not delete them.

## Three Levels

| Level | Example | Likelihood of error |
|---|---|---|
| Core consensus | Low costs, diversification, long-term holding; less processed food, regular exercise | Very low; multiple sources of evidence have pointed in the same direction over time |
| Specific practice | "Bond allocation equals age"; specific dietary guideline limits | Moderate; may change with new evidence |
| My parameters | Reserve floor, allocation ratios, weekly exercise frequency | Highest; I derive them from principles myself |

## When to Revise

| Situation | Response |
|---|---|
| Applicability conditions no longer fit my circumstances | The principle itself may remain valid; propose a revision tailored to my circumstances |
| Assumptions behind the principle failed across multiple reviews | Propose a revision |
| A temporary feeling, such as doubt after a market decline | Do not change the principle; an `insight` may be recorded |

Revisions normally target specific practices and my parameters. Revising core consensus needs more review evidence and an explanation of why long-standing evidence from multiple sources does not apply to me.

## Changes

AI proposes principles; I approve them. Except for the parameter exception below, change principle files through amendment proposals in `principles/amendments/`. See the [amendment template](../templates/amendment.md).

Suggestions under discussion and provisional judgments stay in journals; they do not directly become principles. Amendment proposals link related journals and explain why to change. Saving a journal alone does not require a principle change.

Exception: when changing only a numeric value in "My parameters", such as recurring investment amounts or a reserve floor, no amendment proposal is needed. Propose a `decision` journal explaining why and a linked update to the principles file. Include both in the requested write approval if the user wants both saved; approval of the journal alone does not authorize changing the principles file. Amendment proposals are for changes to the rule itself.

## Feedback Paths

- Single-domain patterns go into `principles/domains/<id>.md`.
- Cross-domain trade-offs go into `trade-offs.md`.
- AI may propose elevating stable trade-off rules to a constitutional amendment; incorporate them after my approval.

## Borrowed Baseline

The initial constitution borrows from finance-os's `philosophy-constitution.md`, labeled "borrowed baseline".
