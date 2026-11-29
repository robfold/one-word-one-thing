# Glossary Format

Use this file with `domain-glossary`. It defines the files, the entry format, and the rules for one or several contexts.

## Files

| Repository shape | Files |
|---|---|
| One context (most repositories) | `GLOSSARY.md` at the root |
| Several contexts | `GLOSSARY-MAP.md` at the root, plus one `GLOSSARY.md` inside each context's folder |

Create files only when there is something to write. Do not create an empty glossary to "start the habit".

How to tell which shape applies:

1. `GLOSSARY-MAP.md` exists: several contexts. Read the map.
2. Only a root `GLOSSARY.md` exists: one context.
3. Neither exists: create a root `GLOSSARY.md` when the first term is settled.

Move to several contexts only when one word must mean different things in different parts of the system. Two teams using different words for the same thing is a naming problem, not a second context.

## Entry format

```md
# Lending

The part of the library system that lets members borrow, reserve, and return books.

## Language

**Member**:
A person registered with the library who may place a **Hold** or take a **Loan**.
_Avoid_: user, patron, account

**Loan**:
The period during which a **Member** has a **Copy** out of the library.
_Avoid_: checkout, borrowing

**Hold**:
A **Member**'s place in the queue for the next available **Copy** of a title.
_Avoid_: reservation, request

**Copy**:
One physical item of a title that can be on **Loan**.
_Avoid_: book, item
```

Rules:

- **One concept, one name.** List the other names under `_Avoid_`.
- **Say what it is, not what it does.** "A Member's place in the queue" is a definition. "Used to notify members" is behavior.
- **One or two sentences.** If it needs more, the term probably hides two concepts. Split it.
- **Relationships live inside definitions.** Bold the related term and let the sentence state the relation ("who may place a **Hold**").
- **Project terms only.** Leave out general programming words.
- **Group under subheadings** when clusters appear. A flat list is fine for a small glossary.
- **No implementation.** No table names, class names, file paths, or flags.

Optional markers, used only when needed:

- `_Unsettled_: <the open question>` for a term the user wants written before it is decided.
- `_Source_: code` or `_Source_: user` when the origin of a definition matters for a later dispute.

## Map format

```md
# Glossary Map

## Contexts

- [Lending](./lending/GLOSSARY.md): borrowing, holds, and returns
- [Catalog](./catalog/GLOSSARY.md): titles, editions, and subjects
- [Fines](./fines/GLOSSARY.md): late fees and payments

## Relationships

- **Lending → Fines**: a **Loan** returned late creates a **Fine** in Fines.
- **Catalog ↔ Lending**: both refer to a title by its catalog ID; only Catalog edits titles.
```

When several contexts exist, decide which one the current topic belongs to. If it could be two, ask before writing.

## Edge-case scenarios

A good scenario is concrete, short, and forces a choice between two meanings. Build it from:

- **Boundaries in time:** the same day, an expired state, a retry after a failure.
- **Counts:** zero, one, many, the same thing twice.
- **Ownership:** two people act on the same thing; a thing moves between contexts.
- **Reversal:** cancel, undo, refund, return.

Example: "A **Member** has two **Holds** on the same title and one **Copy** comes back. Do both holds advance, or only one?"

## Common failures

- A definition that describes a database table.
- `_Avoid_` lists left empty when the conversation used several names.
- A second context created to solve a naming argument.
- Entries batched at the end of the session, after the reasons are forgotten.
- A decision ("we store holds for 7 days") written as a definition.
