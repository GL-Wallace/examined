---
type: period
title: "{{domain_title}} {{date}} Closing Conclusions"
date: "{{date}}"
domains: ["{{domain_id}}"]
status: closed
links: []
---

# {{domain_title}} {{date}} Closing Conclusions

Generate this file once when closing is complete. Do not modify it afterward.

## Closing Steps

- [ ] 1. Process `_inbox/`: identify domains, rename files, and move to `_raw/<domain>/`.
- [ ] 2. Validate records, fill the current period's row, and set the closing status to closed.
- [ ] 3. Export records as xlsx into `_archive/<domain>/YYYY-MM-<filename>.xlsx` as a frozen snapshot.
- [ ] 4. Generate this file with `status: closed`.
- [ ] 5. Regenerate the domain summary and `overview.md`, and commit to the private repository.

## Inbox Processing

(Number of originals processed and the domains they were assigned to.)

## Validation Results

(Whether records passed validation; failures and how they were handled.)

## Period Conclusions

(Summary results and main changes for this period.)

## Frozen Snapshot

(Filename of the corresponding snapshot in `_archive/`.)
