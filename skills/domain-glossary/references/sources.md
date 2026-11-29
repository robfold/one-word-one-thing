# Sources

## Practice

The rules were set while one owner used coding agents to rebuild and publish a set of skills in a single working session (2026-11-29).

One rule came from something that happened:

| Rule | What happened |
|---|---|
| Check every name before you use it; record a wrong name under `_Avoid_` | An agent called one machine by another machine's name. The owner's notes already said that name belonged to a different server. The report had to be corrected. |

The others were set in advance, for a stated reason:

| Rule | Reason |
|---|---|
| One concept, one name | Two names for one thing look harmless until the code models them as two things, or one name models two. |
| Your inference is a question, not an entry | A guessed definition, once written down, becomes a fact for the next reader. |
| Write it in the same turn | By the end of a session the reasons behind a term are forgotten. |
| Code renames are listed, never done here | A rename touches code the user did not ask to change. |
| The glossary holds language, not decisions | A decision inside a definition is easy to miss and has no reason or alternatives next to it. |

## Reading

These sections were read on O'Reilly Learning for this skill. The books are about teams of people building software with domain experts. Applying them to a coding agent that keeps a glossary is this skill's own reading; the authors do not make that claim.

| Source | Sections read | Where it shows up here |
|---|---|---|
| Eric Evans, *Domain-Driven Design: Tackling Complexity in the Heart of Software* (Addison-Wesley, 2003) | Ch. Two "Communication and the Use of Language": "Ubiquitous Language", "Modeling Out Loud", "One Team, One Language", "Documents Should Complement Code and Speech", "Documents Should Work for a Living and Stay Current". | The three failures: translation, split meanings, and drift (SKILL.md). Saying a scenario out loud in the glossary's terms ([scenarios.md](scenarios.md), "Say it out loud"). One language for the user and the code, with no second vocabulary for the same thing (rule "One concept, one name"). No implementation in a definition, because the code already says that ([glossary-format.md](glossary-format.md)). "A term nobody uses is a warning" (rules). A change in the language is a change in the model, so the implied renames are listed (step 6). |
| Vlad Khononov, *Learning Domain-Driven Design* (O'Reilly, 2021) | Ch. 2 "Discovering Domain Knowledge": "Language of the Business", "Consistency" (ambiguous terms, synonymous terms), "Continuous Effort", "Tools", "Challenges". | Definitions in the project's own words, without technical jargon (rules). Splitting an ambiguous term and separating synonyms ([glossary-format.md](glossary-format.md), "One name, one concept"). Anyone who settles a term updates the file ([glossary-format.md](glossary-format.md), "Files"). Nouns in the glossary, behaviour in scenarios and tests ([scenarios.md](scenarios.md), "Where behaviour goes"). Asking past the happy path ([scenarios.md](scenarios.md), "Past the happy path"). |

## Upstream

`domain-glossary` is a redesign of `domain-modeling` from [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, `bbadaa6`).

- Kept: `GLOSSARY.md` and `GLOSSARY-MAP.md`, the entry format with `_Avoid_`, relationships inside definitions, challenging terms against the glossary, edge-case scenarios, and decisions kept out of the glossary.
- Changed: an inference is a question, not an entry; the check of the user against the code; source labels in the read-back; renames listed, not made; a short stub instead of a full ADR format, which lives in robfold/architecture-decisions; the rule that nouns go in the glossary and behaviour in scenarios; the warning for unused terms.
- The text is new.

## Related skills

- [grill-plan](../../grill-plan/SKILL.md) in this repository: settles the decisions that use these words.
- [grill-with-glossary](../../grill-with-glossary/SKILL.md) in this repository: runs both in one session.
- [architecture-decisions](https://github.com/robfold/architecture-decisions): `$write-adr` writes the full record for a decision that is expensive to reverse.
