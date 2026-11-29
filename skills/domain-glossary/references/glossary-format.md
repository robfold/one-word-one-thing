# Glossary format

Use this file with `domain-glossary` steps 1, 2, and 6. It defines the files, the entry format, and the rules for one or several contexts.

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

Move to several contexts only when one word must mean different things in different parts of the system. Two people using different words for the same thing is a naming problem, not a second context.

The glossary is shared. Whoever settles a term updates the file; it does not wait for one keeper.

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

- **One concept, one name.** List the other names under `_Avoid_`. Add an alias the moment you hear it, even when the wrong name was your own.
- **One name, one concept.** When one word covers two things ("policy" as a rule and as a contract), split it into two terms and retire the word.
- **Say what it is, not what it does.** "A Member's place in the queue" is a definition. "Used to notify members" is behaviour; put it in a scenario.
- **One or two sentences.** If it needs more, the term probably hides two concepts. Split it.
- **Relationships live inside definitions.** Bold the related term and let the sentence state the relation ("who may place a **Hold**").
- **Project terms only.** Leave out general programming words (cache, retry, timeout), even if the code uses them everywhere.
- **No implementation.** No table names, class names, file paths, or flags. The code already says those.
- **Group under subheadings** when clusters appear. A flat list is fine for a small glossary.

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

## Common failures

- A definition that describes a database table.
- An `_Avoid_` line left empty although the conversation used several names.
- A second context created to settle a naming argument.
- Entries batched at the end of the session, after the reasons are forgotten.
- A decision ("we keep holds for 7 days") written as a definition.
- An entry nobody has used since it was written, still read as current.
