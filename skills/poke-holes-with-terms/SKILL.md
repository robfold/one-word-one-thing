---
name: poke-holes-with-terms
description: Poke holes in a clear plan with poke-holes and keep the project's GLOSSARY.md current with term-keeper in the same session, so every settled decision uses a settled word. Use only when the user explicitly asks for both at once. Korean triggers "용어집 쓰면서 계획 검증해", "구멍 찾으면서 용어집도 고쳐". For only one of the two, use poke-holes or term-keeper.
disable-model-invocation: true
---

# Poke Holes with Terms

Settle a plan's open decisions and its language in one session. A decision that uses a fuzzy word is not settled, so sharpen the word first.

Running the two skills apart fails in three ways:

- **Decisions are settled in words that change later.** The decision stays, the meaning moves, and the two no longer match.
- **The glossary lags the plan.** Terms are fixed after the decisions that use them, and the reasons are gone.
- **The user answers twice.** The same question comes back once as a decision and once as a term.

## Steps

### 1. Load both skills

Read `poke-holes` and `term-keeper` from this repository, with their references.

### 2. Read and locate

Run `poke-holes` step 1. Also locate the glossary with `term-keeper` step 1. Note every term in the plan that conflicts with the glossary, is missing from it, or is used in two ways.

### 3. Put the terms into the tree

Add a term decision for each such word. A plan decision that uses the word depends on the term decision.

### 4. Ask one question per round

A term question uses an edge-case scenario and a recommended term with its reason. Write each settled term to `GLOSSARY.md` in the same turn. Do not wait for the read-back.

### 5. Write both lists and read them back

Read back three things: the decision list (**user**, **range**, **open**), the glossary entries added or changed with their source, and the code renames the new language implies. Hand a decision that is hard to reverse to `$write-adr` if it is installed, or to the stub in `term-keeper`.

## Rules that hold at every size

- **Every rule of both skills holds.** When they conflict, the stricter one wins.
- **No code renames during the session.** List them and let the user decide.
- **A fuzzy intent stops the session.** Ask what outcome the user wants before recommending an answer.
- **The session settles decisions and language. It approves nothing else.** Building, commits, deploys, and messages keep their own approvals.

## Sources

This skill adds no rule of its own; [poke-holes sources](../poke-holes/references/sources.md) and [term-keeper sources](../term-keeper/references/sources.md) cover it.
