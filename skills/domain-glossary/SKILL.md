---
name: domain-glossary
description: Keep one shared language for a project in GLOSSARY.md, with one name per concept, definitions in the project's own words, edge-case scenarios that test each term, and every settled term written down in the same turn. Use when a project's terms are being created, challenged, or changed, when writing or editing GLOSSARY.md or GLOSSARY-MAP.md, when one thing has several names, or when one word means different things in the code and in conversation. Korean triggers "용어 정리해", "용어집 만들어", "GLOSSARY 갱신", "이 단어 뜻 맞춰". For a decision that is expensive to reverse, use write-adr from architecture-decisions.
---

# Domain Glossary

One concept, one name, one meaning, in the conversation, the code, and `GLOSSARY.md`. The glossary says what things are in this project, and it changes the moment a term is settled.

A project without a shared language fails in three ways:

- **Every conversation needs a translation.** The user says one word, the code says another, and someone translates between them. Each translation loses a little meaning, and nobody notices where.
- **One name hides two things, or two names hide one.** "Policy" means a rule in one meeting and a contract in the next. "User", "account", and "visitor" are used as if they were the same thing, and they are not.
- **The glossary drifts away from the work.** Terms are written once and never used again. The conversation moves on, the file stays, and it starts to mislead.

## Steps

### 1. Locate the glossary

Read [glossary-format.md](references/glossary-format.md). If `GLOSSARY-MAP.md` exists at the root, the repository has several contexts: read the map and pick the context the topic belongs to. If only `GLOSSARY.md` exists, there is one context. If neither exists, create a root `GLOSSARY.md` only when the first term is settled. If the context is unclear, ask.

### 2. Challenge terms against it

When the user or the code uses a term that conflicts with the glossary, say so at once and quote the entry: "The glossary defines **Hold** as X. You seem to mean Y. Which one?" Check every name before you use it yourself. A name you have not checked is a guess.

### 3. Probe with an edge-case scenario

Read [scenarios.md](references/scenarios.md). When a word is vague or overloaded, propose one precise term. Then say a short scenario out loud in the glossary's terms, built so it forces a choice between two meanings: "A **Member** returns a **Copy** on the day the **Hold** expires. Does the hold pass to the next member?"

### 4. Check against the code and the user

When the user says how something works, compare it with the code. If they disagree, show both and ask which is right. Do not silently trust either one. **Your own inference is a question, not an entry.**

### 5. Hand off decisions

The glossary holds language, not decisions. A settled term may carry a decision that is expensive to reverse, surprising without context, and the result of a real trade-off. Hand that decision to `$write-adr` from robfold/architecture-decisions if it is installed. If it is not, write the short stub in [adr-stub.md](references/adr-stub.md) and tell the user it is a stub. Do not define the ADR format here.

### 6. Write the entry and read it back

Update the glossary in the same turn the term is settled. Do not batch entries for later. Then read back what changed, each entry with its source:

- **user**: the user confirmed it.
- **code**: the code clearly shows it.
- **unsettled**: the user wants it written before it is decided. The open question stays next to it.

List the renames in the code that the new language implies. Do not make them.

## Rules that hold at every size

- **One concept, one name.** The other names go under `_Avoid_`, including a name someone used by mistake.
- **Say what it is, in the project's words.** No table names, class names, file paths, or technical jargon in a definition.
- **Nouns go in the glossary; rules go in scenarios and tests.** A definition says what a thing is. What it does belongs in a scenario or an acceptance test.
- **Your inference is a question, not an entry.**
- **Write it in the same turn.**
- **Code renames are listed, never done here.**
- **A term nobody uses is a warning.** If an entry never shows up in conversation or code, ask whether it is still true.
- **Changing the glossary is a file edit.** Commit or publish only when the request and the permission rules allow it.

## Sources

[sources.md](references/sources.md) says where each rule came from and what this skill borrows from published work.
