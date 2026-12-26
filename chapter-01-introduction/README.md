# Chapter 1 · Introduction

[All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 2 →](../chapter-02-llms-and-evaluation-basics/)

> **In one sentence:** before you fix an LLM product, work out *which kind of gap* you are looking at, then go round the loop of Analyze, Measure, Improve.

## Before you read

Write down quick answers. You will come back to them at the end.

1. Think of an AI product that gave you a bad answer. Whose fault was it: the model, the instructions, or something else?
2. How would you prove to your manager that a chatbot is "good"?

## The big ideas

### 1. Agent and application are different things

- The **agent** is the part driven by the LLM: it reasons, calls tools and writes output.
- The **application** is everything around it: screens, database, API, hosting.

The book uses "agent" very broadly. Even one LLM call with no tools counts. The focus is on evaluating the agent, not the whole application.

### 2. Evaluation means different things at different stages

| Stage | Who does it | What gets evaluated |
| --- | --- | --- |
| Pretraining | Model labs | How well the model predicts the next token |
| Post-training | Model labs | Benchmarks for reasoning, coding, safety |
| **Application** | **You** | Whether it works for *your* users and *your* task |

A strong benchmark score does not tell you whether your own product works. That last row is what the whole book is about.

### 3. The Three Gulfs

```mermaid
flowchart LR
    D([You, the developer]) -- "Comprehension<br/>Do I know what my data looks like?" --> Data[(Real data)]
    D -- "Specification<br/>Did I say what I want?" --> A[LLM agent]
    Data -- "Generalization<br/>Does it hold on every input?" --> A
```

Here they are in a **clinic assistant** that books appointments. This is the example used throughout these notes, so you see each idea in a second setting beside the book's own.

| Gulf | What it looks like | First thing to do |
| --- | --- | --- |
| **Comprehension** | You never noticed that a third of patients write in two languages at once | Read more real conversations |
| **Specification** | The prompt says "offer a time soon" but never defines "soon" | Rewrite the instruction |
| **Generalization** | The prompt clearly says "never book Fridays", and it still sometimes does | Measure how often, then use a stronger fix |

### 4. The loop: Analyze, Measure, Improve

- **Analyze:** read traces and name the ways the system fails. No numbers yet.
- **Measure:** count how often each failure happens, using evaluators.
- **Improve:** choose a fix that matches the cause.

Then go round again, because each fix changes how the system behaves.

## Easy to get wrong

- **Treating evaluation as a launch checklist.** Real users bring inputs you did not imagine, so it continues in production.
- **Building an evaluator for something you never asked for.** If the prompt was silent, fix the prompt first.
- **Trusting a few good examples.** A handful of traces can make a bad system look good, and the other way round.

## Check yourself

<details>
<summary>1. The prompt says "be brief". Some answers are one line and some are three paragraphs. Which gulf?</summary>

Most likely **Specification**. "Brief" was never defined. Set a limit first. If the model still ignores a clear limit, it has become a Generalization problem.
</details>

<details>
<summary>2. Why is a public benchmark not enough to choose a model for your product?</summary>

It measures general ability on somebody else's tasks. Your data, your rules and your definition of a good answer are not in it. Prototype with your own data instead.
</details>

<details>
<summary>3. Which gulf can you never close completely?</summary>

**Generalization.** Even a well-instructed model will make mistakes on some inputs. The aim is to know the rate and decide whether it is acceptable.
</details>

## Practice (20 minutes)

Pick an AI product you use. Find or imagine **one failure for each gulf**, and write the first action you would take for each. Put them in [`my-notes.md`](my-notes.md).

---

[All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 2 →](../chapter-02-llms-and-evaluation-basics/)
