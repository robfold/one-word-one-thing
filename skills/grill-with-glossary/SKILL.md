---
name: grill-with-glossary
description: Use when the user explicitly asks to grill a clear plan and keep the project's GLOSSARY.md current in the same session. Runs grill-plan and domain-glossary together. Korean triggers "용어집 쓰면서 계획 검증해", "그릴 위드 글로서리".
disable-model-invocation: true
---

# Grill with Glossary

## Core principle

Settle a plan's open decisions and its language in one session. A decision that uses a fuzzy word is not settled, so sharpen the word first.

## Workflow

1. Load `grill-plan` and `domain-glossary` from this repository. Read both skills and their references completely.
2. Run the `grill-plan` workflow: **Read → Map → Ask → Update → Read back → Record**.
3. During **Read**, also locate the glossary with `domain-glossary`. Note every term in the plan that conflicts with it, is missing from it, or is used in two ways.
4. During **Map**, add a term decision for each such word. A plan decision that uses the word depends on the term decision.
5. During **Ask**, keep one question per round. A term question uses an edge-case scenario and a recommended term with its reason.
6. During **Update**, write each settled term to `GLOSSARY.md` in the same turn. Do not wait for the read-back.
7. During **Read back**, list three things: the decisions (by the user, by you inside a range, still open), the glossary entries added or changed, and the renames in the code the new language implies.
8. During **Record**, hand decisions that are expensive to reverse to `$write-adr` if installed, or to the stub in `domain-glossary`.

## Guardrails

- Follow every guardrail in both skills. When they conflict, the stricter one wins.
- Do not rename code during the session. List the renames and let the user decide.
- If an answer shows the intent itself is fuzzy, stop and switch to `$intent-interview` from robfold/intent-interview.
- The session settles decisions and language. It does not approve execution, commits, deploys, or messages to other people.
