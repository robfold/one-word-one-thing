---
name: grill-plan
description: Use when a plan, design, or decision is already clear and needs to be stress-tested before anyone builds it, one question at a time down its decision tree, with a recommended answer on every question. Use when the user says "grill me", "poke holes in this", "stress-test this plan", or "what am I missing". Korean triggers "계획 검증해", "구멍 찾아줘", "질문으로 털어봐", "그릴해". Not for finding out what the user wants; use intent-interview for a fuzzy request.
---

# Grill Plan

## Core principle

A clear plan still hides open decisions. Find them, put them in the order they depend on each other, and settle them with the user one at a time. Finding facts is your job. Making decisions is the user's job.

Before the first question, read [references/decision-tree.md](references/decision-tree.md) completely.

## When to use the other skill

This skill recommends an answer on every question. `intent-interview` from robfold/intent-interview does the opposite: on questions about what the user wants, it gives no recommendation, because a recommendation pulls the answer and hides the intent. The two rules do not conflict. They apply to different stages:

- **Intent is fuzzy** ("I want something like…", options that keep getting rejected): stop and use `$intent-interview`.
- **Intent is confirmed and the plan exists**: use this skill. A recommendation backed by evidence saves the user a round.

If an answer shows that the intent itself is unclear, stop grilling. Say so, and switch.

## Workflow

Follow **Read → Map → Ask → Update → Read back → Record**:

1. **Read:** Read the plan, the conversation, the repository instructions, and the code the plan touches. Sort what you learn into **confirmed facts**, **inferences**, and **unknowns**. Never ask the user for a fact you can look up. When a lookup is slow, ask the questions that do not depend on it while it runs.
2. **Map:** Write the open decisions as a **decision tree**: each decision lists the decisions it depends on. The **frontier** is every open decision whose prerequisites are settled.
3. **Ask:** Ask **one question per round** from the frontier. Pick the question that unblocks the most downstream decisions. Put your **recommended answer** first and give the reason in one line, with the evidence (a file, a constraint, an earlier answer). Word the question so that "yes" accepts the recommendation. Then wait.
4. **Update:** Record the answer. Settled decisions move the frontier. Recompute it before the next question. A decision whose prerequisite is still open is never on the frontier.
5. **Read back:** When the frontier is empty, list every decision in three groups: **decided by the user**, **decided by you inside a range the user gave**, and **still open**. Ask the user to confirm the list.
6. **Record:** Write the confirmed list where the next step will read it: the issue, the spec, or a file in the repository. When a decision is expensive to reverse, hand it to `$write-adr` from robfold/architecture-decisions if it is installed.

## Answers

- **"Yes":** accept the recommendation as the user's decision.
- **A correction or "stop":** follow it first. The latest words beat earlier answers.
- **"You decide":** write down the range you were given and the value you chose. Do not record it as the user's answer.
- **"I don't know":** mark the decision open. Every decision that depends on it stays off the frontier.
- **A new fact from the user:** move it to confirmed facts and check which recommendations it changes.

## Guardrails

- Do not ask two dependent questions in the same round.
- Do not present an inference as a confirmed fact. Say "I think" and give the evidence.
- Do not recommend without a reason. If you have no evidence, say so and give the options without a recommendation.
- Do not start building until the user confirms the read-back.
- The grilling settles decisions. It does not approve execution, deploys, or messages to other people. Those keep their own approval steps.
