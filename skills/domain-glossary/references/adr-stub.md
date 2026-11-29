# ADR stub

Use this file with `domain-glossary` step 5, and only when `$write-adr` from robfold/architecture-decisions is not installed. A stub records that a decision was made and why, so it is not lost. It is not a full decision record.

## When to write one

All three must be true:

1. **Expensive to reverse:** changing it later costs real work.
2. **Surprising without context:** a later reader would ask "why this way?"
3. **A real trade-off:** there were genuine alternatives and one was picked for a reason.

If any is missing, do not write a stub. Mention the decision in the issue, the pull request, or the commit instead.

## Where

Follow the repository's existing decision records if they exist. If none exist, use `docs/adr/NNNN-short-slug.md`, numbered one above the highest existing file. Create the folder only when the first stub is written.

## Template

```md
# NNNN. <Short title of the decision>

Status: Proposed

<One to three sentences: the context, the decision, and the reason.>

Facts: <confirmed facts and where they came from>
Unknowns: <what is not known yet, or "none">
```

Rules:

- Status stays `Proposed` unless the user explicitly accepted the decision.
- Never invent metrics, costs, approvals, or alternatives.
- Tell the user it is a stub and that robfold/architecture-decisions writes the full record.
