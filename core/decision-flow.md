---
title: Decision Flow and Journals
---

# Decision Flow and Journals

## Flow

Initial judgment -> AI expansion -> reassessment -> challenge -> my decision -> journal -> review when due.

1. Initial judgment: I first state my judgment and reasons.
2. AI expansion: AI adds options, factors, and established frameworks according to the [AI roles](ai-roles.md).
3. Reassessment: I reconsider with the expanded information.
4. Challenge: AI identifies blind spots and conflicts with existing principles or earlier judgments.
5. My decision: I make the decision.
6. Journal: when an important discussion ends or pauses, AI proposes a record and follows the [writing rules](../SKILL.md#writing).
7. Review when due: offer to revisit the decision. Propose a linked review when actual outcomes are available; the review date does not authorize writing.

This flow guides discussion; it is not a mandatory checklist for every session. Journals record judgments that actually occurred and reasons for change. Do not reconstruct an unstated initial judgment, a turning point that never happened, or a decision not yet made.

## Three Journal Types

When an important discussion ends or pauses, AI proposes a short draft based on its main purpose and follows the [writing rules](../SKILL.md#writing). If a discussion includes both a significant change in understanding and an actual decision, propose two linked records containing only their distinct content:

| Type | When to use | Content | Template |
|---|---|---|---|
| `decision` Decision | A choice made, including changes to my parameters such as recurring investment amounts | Background, thinking, decision, follow-up with expectations and review date | [decision.md](../templates/decision.md) |
| `insight` Insight | A confirmed change in understanding, reflection worth retaining, or an unresolved question | Earlier and current judgments, triggers and evidence, current state, follow-up | [insight.md](../templates/insight.md) |
| `review` Review | Actual results checked against the original decision | Background, results and analysis, learning, follow-up | [review.md](../templates/review.md) |

Do not record casual chat. Journals are not grouped into domain folders; put domains in the frontmatter's `domains` field.

## Recording and Summarizing

- Journals preserve judgments at the time, summaries describe the present, and principles preserve adopted practices. Do not duplicate entire records across them.
- Use brief bullet points in each section. Do not retain verbatim remarks by default. Distinguish my judgments, AI opinions, and factual sources. Preserve what I accepted or rejected and reasons for change; silence is not agreement.
- Use `insight_state` for new insights: `open` (unresolved), `reflection` (interim reflection without a confirmed change of position), or `confirmed_change` (a change I explicitly confirm). `status: final` means only that saving was approved. Older records need no migration. Without `insight_state`, interpret only their wording; neither `final` nor AI inference establishes a confirmed change.
- For important changes, state the earlier and new positions, when the change occurred, triggering information, reasons for acceptance or rejection, and confidence at the time, including unknown confidence. Link related decisions and reviews. Distinguish factual judgments, values or standards, circumstances, and actions; several may change together. A changed action does not itself mean a changed view or principle.
- Record later developments and factual corrections as separate dated, linked records. Do not rewrite the original decision's historical judgment. Its review status may be updated only if that update was included in the user's write approval. Frontmatter `links` is a list of paths from the personal records root. A review's `reviews` points to at least one decision, also from that root. Cite external evidence in the body, rather than filling relationship fields with external URLs.
- After a journal is confirmed and saved, propose relevant changes to summaries, source links, and dates only when the current state changes. Apply them only if the user explicitly authorizes those changes; journal approval alone is not sufficient. Existing domain summaries hold domain questions. The overview holds only navigation and cross-domain questions or questions without an active domain; do not create another entry point.
- Update principles only when I explicitly adopt or revise them, following the [principle lifecycle](principle-lifecycle.md). Saving a journal does not require simultaneous changes to summaries or principles.
