---
name: domain-glossary
description: Use when a project's terms are being created, challenged, or changed, when writing or editing a GLOSSARY.md or GLOSSARY-MAP.md, when the same thing has several names, or when one word means different things in the code and in conversation. Korean triggers "용어 정리해", "용어집 만들어", "GLOSSARY 갱신", "이 단어 뜻 맞춰". Not for only reading the glossary to pick words; any skill can do that.
---

# Domain Glossary

## Core principle

Keep one shared language for the project in `GLOSSARY.md`, and change it the moment a term is settled. The glossary defines what things **are** in this project. It is not a spec, a design note, or a scratch pad.

Before writing an entry, read [references/glossary-format.md](references/glossary-format.md) completely.

## Workflow

Follow **Locate → Challenge → Probe → Check → Write → Hand off**:

1. **Locate:** Find the glossary. If `GLOSSARY-MAP.md` exists at the root, the repository has several contexts; read the map and pick the context the topic belongs to. If only `GLOSSARY.md` exists, there is one context. If neither exists, create a root `GLOSSARY.md` only when the first term is settled. If the context is unclear, ask.
2. **Challenge:** When the user uses a term that conflicts with the glossary, say so at once and quote the entry: "The glossary defines **Hold** as X. You seem to mean Y. Which one?"
3. **Probe:** When a word is vague or overloaded, propose one precise term. Then test the boundary with a concrete edge-case scenario: "A **Member** returns a book on the day the **Hold** expires. Does the hold pass to the next member?" Invent scenarios that force a choice between two meanings.
4. **Check:** When the user says how something works, compare it with the code. If they disagree, show both and ask which is right. Do not silently trust either one.
5. **Write:** When a term is settled, update the glossary in the same turn. Do not batch entries for later.
6. **Hand off:** When a settled term carries a decision that is expensive to reverse, surprising without context, and the result of a real trade-off, record it as a decision, not as a definition (see Decisions).

## What a term needs

- A definition of one or two sentences that says what the thing **is**.
- Other glossary terms in **bold** inside the definition, with the sentence saying how they relate.
- An `_Avoid_:` line for the other names people use.
- Only terms specific to this project. General programming words (cache, retry, timeout) do not belong, even if the code uses them everywhere.

## Evidence

- Write only definitions the user confirmed or the code clearly shows. Note which one when it is not obvious.
- Your own inference is a question, not an entry. Ask it.
- When the user and the code disagree and the user picks one, record the answer. Mention the side that now needs to change.
- Mark a term `_Unsettled_:` only if the user wants it written down before it is decided. Keep the open question next to it.

## Decisions

The glossary holds language, not decisions. When a decision appears:

- If `$write-adr` from robfold/architecture-decisions is installed, hand the decision to it. Pass the facts, the inferences, and the unknowns you collected.
- If it is not installed, write a short stub with [references/adr-stub.md](references/adr-stub.md) and tell the user it is a stub.
- Do not define the ADR format here, and do not write an ADR for a decision that is easy to reverse.

## Guardrails

- Do not put implementation details, schemas, or file paths in a definition.
- Do not rename terms in the code as part of this skill. List the renames the new language implies and let the user decide.
- Do not keep two names for one concept. Pick one and move the other to `_Avoid_`.
- Do not create `GLOSSARY-MAP.md` for a single context.
- Changing the glossary is a file edit. Commit or publish only when the user's request and the active permission rules allow it.
