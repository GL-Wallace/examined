# Examined v0.1.0 Release Notes

## First Release

- Independent reasoning: distinguish facts, inferences, the user's values and trade-offs, and AI recommendations. Explain consequential conflicts in the evidence.
- Traceability: use linked insight, decision, and review records to retain prior and revised judgments, supporting evidence, confidence at the time, and later outcomes.
- Personal records are local by default. The public repository includes a wholly fictional demo that works without Drive.
- Assets is the first documented domain. Other domains, background monitoring, automatic sync, and scoring of models or users were outside the first release.

Existing journal entries do not need to be rewritten to add `insight_state`. Any `links` or `reviews` must point to existing files relative to the personal records root.

## Demo Verification

A fresh, read-only review session followed the [demo](../examples/demo-me/README.md) from the overview back to the simulated evidence. It distinguished the January change in budget criteria, the unchanged personal priority, the decision to set aside funds, and the July outcome. It did not use the later receipt as evidence available in January or treat the outcome as proof that the approach was optimal. This was a smoke test for one synthetic case, not a guarantee across other cases or hosts.

## Release Checklist

- Run the [verification commands](../README.md) against the publication candidate. Check the demo in a fresh conversation and record the test environment. Structure checks do not establish model behavior.
- Inspect the commits and metadata to be pushed, including authors, committers, messages, and paths. If development history contains personal details, publish a separate audited snapshot and keep that history local.
- Review the workbook template, references, screenshots, and attachments by hand. Confirm that these materials can be distributed and retain required license notices.
- Confirm the target GitHub repository, its visibility, and the exact public commit. Verify the remote before tagging; do not publish the personal repository or change Drive permissions.
