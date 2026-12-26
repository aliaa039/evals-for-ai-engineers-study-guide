# Chapter 2 · LLMs and Evaluation Basics

[← Chapter 1](../chapter-01-introduction/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 3 →](../chapter-03-error-analysis/)

> **In one sentence:** every agent is built from the same few parts, and each part you add brings a new way to fail.

## Before you read

1. What is the difference between a chatbot and an agent?
2. If you had to test an email summarizer tomorrow, what would you check first?

## The big ideas

### 1. The building blocks

```mermaid
flowchart LR
    S[Single call] --> C[+ Conversation] --> R[+ Retrieval] --> T[+ Tools] --> L[+ Agent loop]
```

| Part | What it adds | A new way to fail |
| --- | --- | --- |
| Single call | One prompt, one answer | Vague instructions |
| Conversation | Earlier messages are sent back each time | Forgetting something said earlier |
| Retrieval | Outside documents are added to the prompt | Fetching the wrong document |
| Tools | The model asks your code to run a function | Wrong tool or wrong arguments |
| Agent loop | The model decides the next step until done | Endless loops, errors that pile up |

A conversation is not magic memory. Your code sends the history again on each call.

An agent loop is also simpler than it sounds: **decide, act, look at the result, repeat**. Always set a maximum number of steps.

### 2. Autonomy is a design choice

More freedom makes an agent more flexible and harder to evaluate, because there are more possible behaviours to check. Decide this early and write it into the prompt: *when something is unclear, ask* or *when something is unclear, make the best guess*.

### 3. What goes into a good first prompt

Use this as a checklist:

- [ ] **Role:** who the model should act as
- [ ] **Objective:** the task, and what success looks like
- [ ] **Instructions:** clear dos and don'ts
- [ ] **Context:** the data to work on
- [ ] **Reasoning:** only where it helps; reasoning models already do this internally
- [ ] **Output format:** the exact shape you need
- [ ] **Examples:** one or two short ones
- [ ] **Delimiters:** headings or tags that keep the parts separate

Keep prompts in files under version control, and log the prompt version with every trace. Otherwise you cannot tell whether a change came from the prompt, the model or the data.

### 4. Start retrieval simple

Begin with keyword search such as BM25. It is quick to set up and you can see why each result matched. Move to embeddings, or to a hybrid of both, when you can show that keyword search is missing things.

### 5. Two questions, two kinds of evaluation

| | Absolute | Comparative |
| --- | --- | --- |
| Question | Is it good enough? | Which one is better? |
| Example | "Does the summary name the patient?" | "Is prompt A better than prompt B?" |
| When | First | Once you have something that works |

Absolute checks can be **reference-based** (compare with a known correct answer) or **reference-free** (check against rules you define). The book leans on reference-free because most teams start without labelled answers.

## Easy to get wrong

- Adding an agent loop when one call would do the job.
- Comparing with a single "correct" answer when many answers are valid.
- Running a test once. The same input can give different outputs, so run it several times.

## Check yourself

<details>
<summary>1. You are extracting an invoice number. Reference-based or reference-free?</summary>

**Reference-based** fits well. There is one correct value, so compare with it.
</details>

<details>
<summary>2. You are checking that a reply has a greeting and is under 100 words. Which one?</summary>

**Reference-free.** You are checking rules, and no ideal answer is needed.
</details>

<details>
<summary>3. Why does the message list get longer on every turn?</summary>

The model does not remember previous calls. The application sends the history again, which is also why cost and context length become problems in long chats.
</details>

## Practice (30 minutes)

Write a prompt for the clinic assistant using the checklist above. Then write **five reference-free checks** for its replies. Mark which ones plain code could do and which need judgement.

---

[← Chapter 1](../chapter-01-introduction/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 3 →](../chapter-03-error-analysis/)
