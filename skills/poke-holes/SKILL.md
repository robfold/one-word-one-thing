---
name: poke-holes
description: Stress-test a plan that is already clear. Find the decisions it leaves open, order them by what depends on what, and settle them with the user one question at a time, each with a recommended answer, its evidence, and what it gives up. Use when the user says "grill me", "poke holes in this", "stress-test this plan", or "what am I missing", or before building from a plan that still has open choices. Korean triggers "계획 검증해", "구멍 찾아줘", "질문으로 털어봐", "그릴해". For a fuzzy request whose intent is not yet clear, ask what outcome the user wants.
---

# Poke Holes

A clear plan still hides open decisions. Find them, settle them with the user one at a time in the order they depend on each other, and build nothing until the user confirms the list.

A plan that goes straight to building fails in three ways:

- **The agent decides for the user.** Every open choice gets settled somewhere. If nobody asks, the agent settles it while building, and the user finds the choice in the result.
- **Questions come in the wrong order.** An answer to a later question is wasted when the decision it rested on changes.
- **Recommendations hide their cost.** "Use X" reads like a best practice. Without what X gives up, the user agrees to a trade-off they never saw.

## Steps

### 1. Read and sort

Read the plan, the conversation, the repository instructions, and the code the plan touches. Sort what you learn into **confirmed facts**, **inferences**, and **unknowns**. Never ask the user for a fact you can look up. When a lookup is slow, keep asking the questions that do not depend on it.

Check the stage before the first question. This skill recommends an answer on every question, which is right only after the intent is confirmed. On a question about what the user wants, a recommendation pulls the answer and hides the intent. **If the intent is fuzzy** (no stated purpose, "something like…", options that keep getting rejected), pause and ask what outcome the user wants without suggesting an answer.

### 2. Map the decision tree

Read [decision-tree.md](references/decision-tree.md). List every **decision** the plan needs but does not state. For each one, list its **prerequisites**: B depends on A when changing A could force B to change. The **frontier** is every open decision whose prerequisites are settled. Mark the decisions that are **hard to change later**.

### 3. Ask one frontier question

Read [questions.md](references/questions.md). Ask **one question per round**. Pick the frontier decision that fixes the most later choices, then the one that is hardest to change later. Put the **recommended answer** first, with one line each for the reason, the evidence, and what it gives up. Ask the bottom-line choice, not the whole analysis. Word it so "yes" accepts the recommendation, and so it makes sense without the surrounding chat. Then wait.

### 4. Update the tree

Record the answer the way [questions.md](references/questions.md) says. "Yes", a correction, "you decide", "I don't know", and a new fact each land differently. Settled decisions move the frontier, so recompute it before the next question. A decision whose prerequisite is still open never reaches the frontier.

### 5. Write the decision list and read it back

When the frontier is empty, write every decision with one label:

- **user**: the user decided it. Quote the answer.
- **range**: you chose inside a range the user gave. Write the range and the choice.
- **open**: not decided yet. Say what it waits for.

Read the list back and ask the user to confirm it. Then write it where the next step will read it: the issue, the spec, or a file in the repository. Hand a decision that is hard to reverse to `$write-adr` from robfold/architecture-decisions when it is installed. Build nothing before the user confirms.

## Rules that hold at every size

- **Facts are yours; decisions are the user's.** Look facts up. Ask decisions.
- **One question per round.** Two questions at once invite the easy answer and skip the one that matters.
- **No recommendation without evidence and a cost.** With no evidence, write "No recommendation" and give the options.
- **Options cover the space and do not overlap.** A missing option, or two that overlap, make the choice meaningless.
- **"You decide" is not the user's answer.** Record the range and your choice under **range**.
- **The latest words win.** A correction or "stop" beats every earlier answer.
- **Poking holes settles decisions. It approves nothing else.** Building, deploying, and messaging other people keep their own approvals.

## Sources

[sources.md](references/sources.md) says where each rule came from and what this skill borrows from published work.
