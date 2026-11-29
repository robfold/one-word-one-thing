# Shared Language

Stress-test a clear plan one decision at a time, and keep the project's shared language in `GLOSSARY.md` while you do it.

Shared Language is three small agent skills. `grill-plan` finds the decisions a plan leaves open and settles them with you in dependency order, with a recommended answer and its evidence on every question. `domain-glossary` keeps one name per concept, tests each term with edge-case scenarios, and writes it down the moment it is settled. `grill-with-glossary` runs both in one session.

English | [한국어](README.ko.md)

## What it prevents

- An agent building from a plan that still hides open decisions.
- Questions asked in the wrong order, so a later answer wastes an earlier one.
- The agent asking you for facts it could read in the code.
- One concept with three names, or one word with two meanings, spreading through code and conversation.
- Glossary entries written from the agent's guess instead of your answer or the code.
- Decisions that are expensive to reverse buried in a glossary instead of a decision record.

## What you get

| Feature | Advantage | Benefit |
|---|---|---|
| Decision tree and frontier | Asks only decisions whose prerequisites are settled, one per round | No answer is wasted by a later one |
| Recommended answer with evidence | Every question names a file, a constraint, or an earlier answer | You can say "yes" fast, and see why |
| Facts versus decisions | The agent looks up facts; you make decisions | You are never asked what the repository already says |
| Three-group read-back | Separates decided by you, decided inside your range, and still open | Nothing is silently assumed |
| One name per concept | Opinionated definitions with an `_Avoid_` line | Shorter, consistent wording in code and chat |
| Edge-case scenarios | Concrete boundary cases force a choice between meanings | Terms hold up when the rules get hard |
| Decision hand-off | Expensive decisions go to `$write-adr`, or to a short stub | The glossary stays a glossary |

## Skills

| Skill | Invoked by | Use when |
|---|---|---|
| `skills/grill-plan` | You or the agent | A plan is clear and needs stress-testing |
| `skills/domain-glossary` | You or the agent | Terms are created, challenged, or changed |
| `skills/grill-with-glossary` | You only | You want both in one session |

`grill-plan` recommends an answer on every question. That is deliberate. It runs **after** the intent is clear. When the request is still fuzzy, use [intent-interview](https://github.com/robfold/intent-interview) first: it gives no recommendation on questions about what you want, because a recommendation pulls the answer. For full decision records, `domain-glossary` hands off to [architecture-decisions](https://github.com/robfold/architecture-decisions) when it is installed.

## Workflow

`grill-plan` follows **Read → Map → Ask → Update → Read back → Record**:

1. Read the plan and the code it touches. Sort what you learn into confirmed facts, inferences, and unknowns.
2. Map the open decisions as a tree and mark the frontier.
3. Ask one frontier question, with a recommended answer and its evidence.
4. Record the answer and recompute the frontier.
5. Read back every decision in three groups and wait for confirmation.
6. Record the confirmed list where the next step will read it.

`domain-glossary` follows **Locate → Challenge → Probe → Check → Write → Hand off**.

## Install

With the skills CLI:

```sh
npx skills add robfold/shared-language
```

Or clone the repository and copy the skills into your user skills directory:

```sh
git clone https://github.com/robfold/shared-language.git
cd shared-language
mkdir -p ~/.agents/skills
cp -R skills/grill-plan skills/domain-glossary skills/grill-with-glossary ~/.agents/skills/
```

For Codex-specific discovery, copy the same directories to `~/.codex/skills/` instead.

## Use

```text
$grill-plan Here is the plan for moving sessions out of cookies. Find the open decisions and settle them with me one at a time.
```

```text
$domain-glossary We keep saying "account" for both the person and the login. Sort it out in GLOSSARY.md.
```

```text
$grill-with-glossary Grill the refund plan in docs/refunds.md and keep GLOSSARY.md current as we go.
```

## Boundaries

- No CLI, web application, or runtime dependency.
- No code renames. The skills list the renames the new language implies; you decide.
- No full ADR convention. That lives in architecture-decisions.
- No automatic commit, publication, or external-system write.
- The grilling settles decisions. It does not approve execution or deploys.

## Sources

Redesigned from Matt Pocock's MIT-licensed [`mattpocock/skills`](https://github.com/mattpocock/skills): [`grilling`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling), [`domain-modeling`](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling), and [`grill-with-docs`](https://github.com/mattpocock/skills/tree/main/skills/engineering/grill-with-docs). The ideas of a decision tree, a frontier of settled prerequisites, recommended answers, and an opinionated glossary with names to avoid come from there. The text, the one-question rounds, the fact and decision split, the three-group read-back, the edge-case scenario guide, and the hand-off to robfold skills are new.

- Eric Evans, *Domain-Driven Design: Tackling Complexity in the Heart of Software* (2003): ubiquitous language and bounded contexts.
- Martin Fowler, [Ubiquitous Language](https://martinfowler.com/bliki/UbiquitousLanguage.html) and [Bounded Context](https://martinfowler.com/bliki/BoundedContext.html)
- Michael Nygard, [Documenting Architecture Decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions)

## License

MIT. Copyright (c) 2026 Matt Pocock. Copyright (c) 2026 Rob.
