# one-word-one-thing

English · [한국어](README.ko.md)

Formerly `shared-language`.

Stress-test a clear plan one decision at a time, and keep the project's shared language in `GLOSSARY.md` while you do it. Three skills: `poke-holes` settles a plan's open decisions in the order they depend on each other, `term-keeper` keeps one name per concept, and `poke-holes-with-terms` runs both in one session.

- **The user makes the decisions.** The agent looks facts up in the code and asks only what the user must decide, one question per round, in the order the decisions depend on each other.
- **Every recommendation shows its cost.** Each question carries a recommended answer, its evidence, and what it gives up. With no evidence, the question says "No recommendation".
- **Nothing is built before the read-back.** Every decision is read back as **user**, **range**, or **open**, and the user confirms the list.
- **One concept, one name.** Each term gets a definition in the project's words, an `_Avoid_` line for its other names, and an edge-case scenario that tests it.
- **A guess is a question, not an entry.** Definitions come from the user or the code, and the read-back says which.
- **Decisions leave the glossary.** A decision that is expensive to reverse goes to `$write-adr` from [architecture-decisions](https://github.com/robfold/architecture-decisions), or to a short stub.

Each skill folder holds `SKILL.md`, the text the agent loads, and `SKILL.ko.md`, the same text in Korean for people.

## Shape

```
fuzzy request ──── intent-interview (another repository)
clear plan ─────── poke-holes ────────── decision list: user / range / open
words in play ──── term-keeper ───── GLOSSARY.md + code renames, listed not made
both at once ───── poke-holes-with-terms (you start it)
hard to reverse ── write-adr from architecture-decisions, or a short stub
```

| Reference | Settles |
|---|---|
| [decision-tree.md](skills/poke-holes/references/decision-tree.md) | Decisions, prerequisites, the frontier, the order of questions, the stop rule |
| [questions.md](skills/poke-holes/references/questions.md) | The question format, facts versus decisions, how each answer is recorded |
| [glossary-format.md](skills/term-keeper/references/glossary-format.md) | `GLOSSARY.md`, `GLOSSARY-MAP.md`, the entry format, `_Avoid_` |
| [scenarios.md](skills/term-keeper/references/scenarios.md) | Saying a term out loud, edge-case scenarios, where behaviour goes |
| [adr-stub.md](skills/term-keeper/references/adr-stub.md) | The short decision stub when architecture-decisions is not installed |

To find what the user wants before there is a plan, use [intent-interview](https://github.com/robfold/intent-interview).

## Install

Claude Code:

```
/plugin marketplace add robfold/one-word-one-thing
/plugin install one-word-one-thing@one-word-one-thing
```

Other agents, with the [skills CLI](https://skills.sh):

```
npx skills add robfold/one-word-one-thing
```

Or clone the repository and copy the three skill folders into your agent's skills folder (for Claude Code, `~/.claude/skills/`):

```sh
git clone https://github.com/robfold/one-word-one-thing.git
cp -R one-word-one-thing/skills/poke-holes one-word-one-thing/skills/term-keeper one-word-one-thing/skills/poke-holes-with-terms ~/.claude/skills/
```

## Use

Tell your agent "grill me on this plan", "poke holes in this", or "we keep saying account for two different things". Or call a skill by name:

```text
$poke-holes Here is the plan for moving sessions out of cookies. Find the open decisions and settle them with me one at a time.
$term-keeper We keep saying "account" for both the person and the login. Sort it out in GLOSSARY.md.
$poke-holes-with-terms Poke holes in the refund plan in docs/refunds.md and keep GLOSSARY.md current as we go.
```

The skills:

1. Read the plan and the code, and sort what they learn into confirmed facts, inferences, and unknowns.
2. Map the open decisions and the terms in play, and ask one question per round.
3. Write each settled term to `GLOSSARY.md` in the same turn.
4. Read back the decisions as user, range, or open, and the glossary changes with their sources, before anything is built.

## Testing

```sh
python3 -m unittest discover -s tests
```

## Sources

The skills are a redesign of three skills from Matt Pocock's MIT-licensed [`mattpocock/skills`](https://github.com/mattpocock/skills) (`grilling`, `domain-modeling`, `grill-with-docs`), checked against three books:

- Neal Ford, Mark Richards, Pramod Sadalage, Zhamak Dehghani, *Software Architecture: The Hard Parts*
- Eric Evans, *Domain-Driven Design: Tackling Complexity in the Heart of Software*
- Vlad Khononov, *Learning Domain-Driven Design*

The wording is new. The sources files for [poke-holes](skills/poke-holes/references/sources.md) and [term-keeper](skills/term-keeper/references/sources.md) list the sections read, which rules came from something that happened, and which were set in advance.

## License

[MIT](LICENSE). Copyright (c) 2026 Matt Pocock. Copyright (c) 2026 Rob.
