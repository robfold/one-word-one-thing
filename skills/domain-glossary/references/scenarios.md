# Edge-case scenarios

Use this file with `domain-glossary` step 3. It shows how to test a term out loud, how to build a scenario that forces a choice, and where behaviour goes.

## Say it out loud

Say the sentence in the glossary's terms. If it needs technical words (tables, flags, endpoints) or a long detour, the term is not there yet.

- Vague and technical: "When the book comes back we update the hold rows and maybe notify somebody."
- Complete but long: "The returned book, its title, the queue, and so on all go into the hold logic, and the next person gets told."
- Precise: "A returned **Copy** goes to the first **Hold** on its title."

The short sentence is the test. When it reads easily to the user, the term works.

## Build a scenario

A good scenario is concrete, short, and forces a choice between two meanings. Build it from:

- **Boundaries in time**: the same day, an expired state, a retry after a failure.
- **Counts**: zero, one, many, the same thing twice.
- **Ownership**: two people act on the same thing; a thing moves between contexts.
- **Reversal**: cancel, undo, refund, return.

Example: "A **Member** has two **Holds** on the same title and one **Copy** comes back. Do both holds advance, or only one?"

## Past the happy path

The user usually knows the happy path best. The edge cases are where a term breaks, so ask them anyway. When the user is not sure, that is a finding: write the term with `_Unsettled_` and the question.

## Where behaviour goes

The glossary holds nouns: things, roles, events. A rule such as "a **Hold** lapses after three days" is behaviour. Write it as a scenario the user can read, and suggest it as an acceptance test:

```gherkin
Scenario: A returned copy goes to the first hold
  Given a Member has a Hold on a title
  When another Member returns a Copy of that title
  Then the Member with the Hold is offered the Copy
```

The scenario uses only glossary terms. If it cannot, a term is missing.
