# Ledger Simplification: Remove Without Adding

> Historical design record. Names and decisions describe this design at the time. Use [SKILL.md](../../../SKILL.md) and [core/](../../../core/) for current operating guidance.

## Intent

The same information is stored in three places, leaving readers to guess which copy is authoritative. Give each kind of information one authoritative location without introducing new concepts.

## Authority Across the Three Containers

| Container | Authoritative Content |
|---|---|
| `examined` (public skill) | Methods and references. References do not represent the user's position |
| `examined-me` (private repository) | The user's choices: `principles/`, `journal/`, `summaries/` |
| Drive `examined-life/` (folder) | Facts: the ledger's three sheets, `02`, `03`, and `04` |

## Changes

- Remove `00 Dashboard` (a view, replaced by `summaries/assets.md`) and `01 Rules` (parameters and active-investing exceptions, moved to `principles/domains/assets.md`) from the ledger. Contract version 1 -> 2.
- Record parameter-value changes (such as the recurring contribution amount) in a `decision` log and link to it after the value. Amendment proposals are only for changes to the rules themselves.
- `validate_ledger.py` no longer parses rules; it aggregates `Passive Buy` by month and currency only. The AI reads principles to compare plan with execution.
- Standardize names: the private repository is `examined-me`, and the Drive folder is `examined-life`.

## Alternatives

1. Remove without adding (adopted): remove two sheets and move parameters into principles.
2. Keep `01 Rules` and reference it from principles: still leaves two sources.
3. Introduce concepts such as a school-of-thought table or parameter IDs: adds complexity; rejected by the user.
