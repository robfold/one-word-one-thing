# Decision tree

Use this file with `poke-holes` steps 2 and 4. It defines the tree, the order of questions, and the stop rule.

## Terms

- **Decision**: one choice the plan leaves open. Write it as a question with a short ID: `D3: Which store holds the session?`
- **Prerequisite**: a decision that must be settled before another one makes sense. Test it with one question: if A changes, could B have to change? `D5: Session expiry` depends on `D3`, because expiry rules differ by store. If you cannot say why B depends on A, B does not depend on A.
- **Frontier**: every open decision whose prerequisites are all settled. Only frontier decisions can be asked now.
- **Hard to change later**: a decision whose reversal costs real work, such as a data shape, a public interface, a vendor, or a boundary between parts. These go first among equals and are candidates for a decision record.
- **Settled**: the user answered (**user**), or the user gave a range and you chose inside it (**range**).
- **Open**: the user does not know yet, or the answer waits for a fact.

## Building the tree

1. If the plan does not say what the result is for, that is the root decision. Every other decision depends on it.
2. List every decision the plan needs but does not state. Include the boring ones: names, defaults, error behaviour, ownership, rollout, removal.
3. For each decision, list its prerequisites with the test above.
4. Remove decisions that a confirmed fact already settles. Note the fact and where you found it.
5. Turn vague goals into measurable ones. "Fast" or "scalable" is not a decision yet. Ask for the number, or the check that would show it. A goal nobody can measure is defined too vaguely.
6. Mark the frontier.

Keep the tree in your notes. Show it to the user only if they ask, or if it is the clearest way to explain why a question waits.

## Order of questions

From the frontier, ask the decision that:

1. fixes the most later choices, because a fundamental choice narrows every choice after it, then
2. is the hardest to change later, then
3. has the least evidence for a recommendation.

After each answer, repeat the same choice on what the answer opened or forced. When no decision is left that is tangled with others, what remains is ordinary design work, not hole-poking.

## Context

Keep each decision inside the plan's own context. A trade-off table built from generic pros and cons can favour the wrong option, and the plan's real constraints usually remove most options. Before you recommend, model one or two likely cases from the plan's domain ("a customer pays with two cards in one order") and see which option still holds.

## Stop rule

Stop when the frontier is empty: every decision is settled or explicitly open. Then write the list (step 5):

```
user:  D1 Postgres for sessions ("yes"); D2 30-day expiry ("30 days is fine")
range: D4 cookie name "sid" (range given: "any short name")
open:  D6 rollout order, waits on the traffic numbers
```

Ask the user to confirm. Do not act on the plan before they do.

## Common failures

- **Asking for a fact.** "Which database do you use?" when the config file says it. Look it up.
- **Dependent questions in one round.** The second answer may be wasted when the first answer changes.
- **Silent assumptions.** A decision you settled without a range from the user is not settled. Ask it.
- **Generic trade-offs.** A pros-and-cons list that would fit any project, not this plan.
- **Poking holes in a fuzzy request.** Recommendations on an unclear intent only echo your guess back. Ask what outcome the user wants before offering options.
