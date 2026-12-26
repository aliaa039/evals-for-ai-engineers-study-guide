# Chapter 3 · Error Analysis

[← Chapter 2](../chapter-02-llms-and-evaluation-basics/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 4 →](../chapter-04-collaborative-evaluation/)

> **In one sentence:** read real traces, write down what went wrong in your own words, and let the categories come from what you saw.

⭐ **If you only study one chapter deeply, choose this one.** Everything later depends on it.

## Before you read

1. If you had 100 AI conversations to review, how would you start?
2. Is "hallucination" a useful category? Hold on to your answer.

## The big ideas

### 1. Words to know

- **Query:** what came in.
- **Trace:** the complete ordered record of what happened next, including every model message, tool call, tool result and the final answer.

Judge the whole trace. A step can look fine alone and still lead to a wrong ending.

### 2. The process

```mermaid
flowchart TD
    A[Collect about 100 traces] --> B["Open coding<br/>free notes on what went wrong"]
    B --> C["Axial coding<br/>group notes into failure modes"]
    C --> D["Label every trace 0 or 1<br/>for each failure mode"]
    D --> E[Count them]
    E --> F{New kinds of failure<br/>still appearing?}
    F -- Yes --> B
    F -- No --> G[You have a taxonomy]
```

**Saturation** tells you when to stop: new traces no longer show new kinds of failure. The number 100 is a starting point, not a rule.

### 3. No users yet? Make synthetic queries in two steps

Asking an LLM for "50 user questions" gives you 50 versions of the same question. Instead:

1. Choose at least three **dimensions** in which requests differ.
2. Combine them into **tuples**.
3. Turn each tuple into a natural question.

For the clinic assistant:

| Task | Patient | Situation | Question it might become |
| --- | --- | --- | --- |
| Book | Parent of a child | Unclear | "Can someone see my son this week?" |
| Cancel | Elderly patient | Clear | "Please cancel my visit on 4 May at 10:00." |
| Insurance | New patient | Out of scope | "Which insurance company should I buy from?" |

### 4. Open coding, then axial coding

**Open coding** is quick, messy and specific. Write the *first* thing that went wrong, because later errors are often caused by it.

| What happened | A good open code |
| --- | --- |
| Patient asked for a morning slot, bot offered 17:00 | "ignored 'morning', offered 5pm" |
| Bot said "you're booked", but no booking call was made | "claimed a booking that never happened" |
| Asked "are you open Friday?", got the full weekly schedule | "answer buried, patient asked about one day" |

**Axial coding** groups those notes into named failure modes. Two notes belong together when the **same fix** would solve both.

An LLM can help you *group* notes you already wrote. It should not do the first reading for you, because it falls back on generic labels and misses what is special about your product.

### 5. From notes to numbers

Give each failure mode a column, mark 1 or 0 for each trace, then count. Now you know what to fix first.

First-failure notes undercount problems that usually appear late in a trace. If you are about to fix a particular failure and want to measure the effect, go back and label **every** case of that one failure.

## Easy to get wrong

- **Starting with ready-made categories** such as "hallucination" or "verbosity". They sound right and hide the real problem.
- **Using 1 to 5 scores.** People disagree about what a 3 means. Pass or Fail forces a decision.
- **Leaving domain experts out.** They see failures that engineers walk past.
- **Freezing the categories too early.** Splitting and merging them is part of the work.

## Check yourself

<details>
<summary>1. Why note only the first failure in a trace?</summary>

Errors cascade. The first one often causes the rest, so fixing it may remove them all. It also keeps the reading fast.
</details>

<details>
<summary>2. Two notes say "made up a doctor's name" and "made up an appointment the patient never asked for". One category or two?</summary>

Probably **two**. Both are inventions, but the causes differ: one is not using the clinic's data, the other is misreading what the patient wanted. Different fixes mean different categories.
</details>

<details>
<summary>3. Your last 25 traces showed nothing new. What now?</summary>

You are probably close to saturation. Move on to labelling and counting, and come back with fresh traces after the next big change.
</details>

## Practice

- **Code:** [`practice.py`](practice.py) builds balanced tuples and counts failure modes from a small labelled set.
- **Real work (1 to 2 hours):** open-code 20 real or synthetic traces, then group your notes into 4 to 7 failure modes. This is the most valuable exercise in the repo.

---

[← Chapter 2](../chapter-02-llms-and-evaluation-basics/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 4 →](../chapter-04-collaborative-evaluation/)
