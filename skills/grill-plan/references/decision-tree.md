# Decision Tree Reference

Use this file with `grill-plan`. It defines the tree, the frontier, the question format, and the stop rule.

## Terms

- **Decision:** one choice the plan leaves open. Write it as a question with a short ID: `D3: Which store holds the session?`
- **Prerequisite:** a decision that must be settled before another one makes sense. `D5: Session expiry` depends on `D3`, because expiry rules differ by store.
- **Frontier:** every open decision whose prerequisites are all settled. Only frontier decisions can be asked now.
- **Settled:** the user answered, or the user gave a range and you chose inside it. Record which one.
- **Open:** the user does not know yet, or the answer waits for a fact.

## Building the tree

1. List every decision the plan needs but does not state. Include the boring ones: names, defaults, error behavior, ownership, rollout, removal.
2. For each decision, list its prerequisites. If you cannot say why B depends on A, B does not depend on A.
3. Remove decisions that a confirmed fact already settles. Note the fact and where you found it.
4. Mark the frontier.

Keep the tree in your working notes. Show it to the user only if they ask, or if the tree is the clearest way to explain why a question waits.

## Choosing the question

From the frontier, ask the decision that:

1. blocks the most other decisions, then
2. is the most expensive to change later, then
3. has the least evidence for a recommendation.

One question per round. Asking several at once invites the user to answer the easy ones and skip the one that matters.

## Question format

```
D3 — Which store holds the session?

Recommended: the existing Postgres database. The app already runs migrations there (db/migrate/), and the plan says "no new infrastructure".

Use Postgres for sessions? (yes / other)
```

Rules:

- The question makes sense without the surrounding chat.
- The recommendation comes first, with one line of reason and the evidence.
- "Yes" accepts the recommendation.
- When there are real alternatives, list them with what changes if the user picks each one.
- When you have no evidence, write "No recommendation: I have no evidence either way" and list the options.

## Facts versus decisions

| Kind | Who settles it | How |
|---|---|---|
| Fact about the code, data, or tools | You | Read, run, or search. Report the source. |
| Fact only the user knows (a deadline, a contract term) | The user | Ask as a fact, not as a decision. |
| Decision | The user | Ask with a recommendation. |
| Decision inside a range the user gave | You | Choose, and record the range and the choice. |

If a fact lookup takes long, mark the decisions that depend on it as waiting and keep asking the rest of the frontier.

## Stop rule

Stop when the frontier is empty: every decision is settled or explicitly open. Then read back:

```
Decided by you: D1 Postgres for sessions; D2 30-day expiry
Decided by me inside your range: D4 cookie name "sid" (you said "any short name")
Still open: D6 rollout order — waits on the traffic numbers
```

Ask the user to confirm. Do not act on the plan before they do.

## Common failures

- **Asking for a fact.** "Which database do you use?" when the config file says it. Look it up.
- **Recommendation without evidence.** It reads as confidence and pulls the answer. Give the reason or give no recommendation.
- **Dependent questions in one round.** The second answer may be wasted when the first answer changes.
- **Silent assumptions.** A decision you settled yourself without a range from the user is not settled. Ask it.
- **Grilling a fuzzy request.** Recommendations on an unclear intent only echo your guess back. Switch to intent-interview.
