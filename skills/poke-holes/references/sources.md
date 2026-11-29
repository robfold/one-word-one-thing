# Sources

## Practice

The rules were set while one owner used coding agents to rebuild and publish a set of skills in a single working session (2026-11-29).

Some rules came from something that happened:

| Rule | What happened |
|---|---|
| The first open decision is what the result is for | The owner pasted only a link to another author's skills. The agent installed nine of them. The owner had meant to rebuild them as their own versions. One question about what the result was for would have caught it before anything was installed. |
| Every question stands on its own | A question asked "Open the PR and merge?" without saying what had been installed where. The owner answered with another question: "Installed where?" |

The others were set in advance, for a stated reason:

| Rule | Reason |
|---|---|
| Facts are yours; decisions are the user's | A question about a fact the repository already states spends the user's attention and shows the agent did not look. |
| One question per round | Several questions at once invite the easy answers and skip the one that matters. |
| No recommendation without evidence and a cost | A bare recommendation reads as confidence. The user accepts a trade-off they never saw. |
| "You decide" is not the user's answer | A later reader must know which choices the user made and which the agent made inside a range. |
| Recommend only after the intent is confirmed | On a question about what the user wants, a recommendation pulls the answer. That is intent-interview's rule, and this skill runs after it. |

## Reading

These sections were read on O'Reilly Learning for this skill. The book is about architecture decisions made by people. Applying it to an agent that pokes holes in a plan is this skill's own reading; the authors do not make that claim.

| Source | Sections read | Where it shows up here |
|---|---|---|
| Neal Ford, Mark Richards, Pramod Sadalage, Zhamak Dehghani, *Software Architecture: The Hard Parts* (O'Reilly, 2021) | Ch. 1 "What Happens When There Are No “Best Practices”?": the opening tip to strive for the least worst combination of trade-offs; "Why “The Hard Parts”?" (architecture as the stuff that's hard to change later); "Architectural Decision Records"; "Using Fitness Functions" (objective integrity assessment, composite architecture characteristics). | Every recommendation names what it gives up (SKILL.md step 3, [questions.md](questions.md)). Decisions that are hard to change later go first and are handed to a decision record (SKILL.md step 5, [decision-tree.md](decision-tree.md)). Vague goals become measurable before they are decided ([decision-tree.md](decision-tree.md), "Building the tree"). |
| The same book, Ch. 15 "Build Your Own Trade-Off Analysis" | The three-step process; "Coupling"; "Assess Trade-Offs"; "MECE Lists"; "The “Out-of-Context” Trap"; "Model Relevant Domain Cases"; "Prefer Bottom Line over Overwhelming Evidence"; "Avoiding Snake Oil and Evangelism". | The prerequisite test "if A changes, could B have to change?" ([decision-tree.md](decision-tree.md), "Terms"). Asking first the choice that fixes the most later choices ([decision-tree.md](decision-tree.md), "Order of questions"). Options that are mutually exclusive and collectively exhaustive, the bottom-line question, and "no selling" ([questions.md](questions.md)). Keeping the decision in the plan's context and modelling likely cases ([decision-tree.md](decision-tree.md), "Context"). |

## Upstream

`poke-holes` is a redesign of `grilling` from [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, `bbadaa6`).

- Kept: the decision tree, the frontier of settled prerequisites, a recommended answer on every question, and looking facts up instead of asking.
- Changed: one question per round instead of the whole frontier; the split between facts and decisions; a cost line on every recommendation; the stage check that hands a fuzzy intent to intent-interview; the three-label read-back; the trade-off rules from the reading above.
- The text is new.

## Related skills

- [intent-interview](https://github.com/robfold/intent-interview): finds what the user wants when the request is still fuzzy. It gives no recommendation on questions about intent. Run it before this skill.
- [term-keeper](../../term-keeper/SKILL.md) in this repository: settles the words a decision uses.
- [poke-holes-with-terms](../../poke-holes-with-terms/SKILL.md) in this repository: runs both in one session.
- [architecture-decisions](https://github.com/robfold/architecture-decisions): writes the full record for a decision that is hard to reverse.
