# Questions and answers

Use this file with `poke-holes` steps 3 and 4. It defines the question format, who settles what, and how each kind of answer is recorded.

## Question format

```
D3. Which store holds the session?

Recommended: the existing Postgres database.
Why: the app already runs migrations there (db/migrate/), and the plan says "no new infrastructure".
Gives up: some read latency compared with an in-memory store.

Use Postgres for sessions? (yes / other)
```

Rules:

- **It stands on its own.** Name the thing, where it lives, and what was already decided. A reader who skipped the chat can answer it. A question that leaves out the what or the where comes back as another question.
- **Bottom line first.** Reduce the analysis to the one choice the user has to make, such as "Which matters more here, a guaranteed start or staying up when the payment service is down?" Keep the supporting detail ready, not in the question.
- **Recommendation, reason, evidence, cost.** One line each. The evidence is a file, a constraint, a measurement, or an earlier answer.
- **Options are mutually exclusive and collectively exhaustive.** Compare things of the same kind, and do not leave out an obvious option. For each option, say what changes if the user picks it.
- **"Yes" accepts the recommendation.**
- **No evidence, no recommendation.** Write "No recommendation: I have no evidence either way" and list the options with what each one changes.
- **No selling.** If an option has no downside in your text, you have not looked hard enough yet.

Use your runtime's blocking question tool when it has one (for Claude Code, `AskUserQuestion`), so the session shows that it waits on the user.

## Facts versus decisions

| Kind | Who settles it | How |
|---|---|---|
| Fact about the code, data, or tools | You | Read, run, or search. Report the source. |
| Fact only the user knows (a deadline, a contract term) | The user | Ask it as a fact, not as a decision. |
| Decision | The user | Ask it with a recommendation. |
| Decision inside a range the user gave | You | Choose, and record the range and the choice. |

If a fact lookup takes long, mark the decisions that depend on it as waiting and keep asking the rest of the frontier.

## Answers

| Answer | What you record |
|---|---|
| "Yes" | The recommendation, as the user's decision (**user**). |
| A correction or "stop" | Follow it first. The latest words beat earlier answers. |
| "You decide" | The range you were given and the value you chose (**range**). Do not record it as the user's answer. |
| "I don't know" | The decision stays **open**. Every decision that depends on it stays off the frontier. |
| A new fact | Move it to confirmed facts, and check which recommendations it changes. |
| An answer that shows the intent is unclear | Stop poking holes, say so, and ask what outcome the user wants. |
