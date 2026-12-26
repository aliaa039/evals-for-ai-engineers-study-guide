# Chapter 9 · Continuous Integration and Deployment

[← Chapter 8](../chapter-08-tools-and-agents/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 10 →](../chapter-10-human-review-interfaces/)

> **In one sentence:** CI protects you from problems you already know, monitoring shows you the ones you do not, and each new problem you find becomes a test.

## Before you read

1. You changed one line in a prompt. How do you know nothing else broke?
2. Can your product get worse on a day when nobody touched the code?

## The big ideas

### 1. Two jobs

| | CI | Online monitoring |
| --- | --- | --- |
| Runs | Before release | After release |
| Input | A small golden dataset | A sample of real traffic |
| Finds | Old problems coming back | New problems |
| Does **not** tell you | How good production is | What to block before release |

### 2. The flywheel

```mermaid
flowchart LR
    A[Deploy] --> B[Monitor] --> C[Error analysis] --> D[Fix]
    D --> E[Add the case<br/>to the golden set] --> F{CI passes?}
    F -- Yes --> A
    F -- No --> D
```

Each trip round leaves you with a better test suite.

### 3. The golden dataset

A small, hand-picked set of inputs with known good results. Start with **20 to 50** and grow to **100 to 200**. Include core features, past bugs, edge cases and every important path.

- Add a case when you **confirm a new failure**, not because you happen to have more data.
- Retire cases that no longer match the product.
- Never copy a golden case into a prompt. That is leakage, and CI stops meaning anything.

### 4. Pin the model version

An alias such as `some-model` can point to a different model tomorrow. Use the exact dated version for **the agent and the judge**. If both change at once, you cannot tell which one moved.

Treat a model upgrade like a code change: run CI, look at what broke, **try removing old workaround instructions**, and do some error analysis on the new outputs.

### 5. Monitoring in production

Log everything: inputs, model calls, tool calls, documents, final output and user feedback. Then run judges on a small sample, such as 1 to 5%, after the reply has been sent. Use the corrected rate and interval from Chapter 5.

### 6. Guardrails are different

A guardrail runs **before** the user sees the answer, so it must be fast and almost never wrong about good outputs.

| | Guardrail | Evaluator |
| --- | --- | --- |
| When | While the user waits | Usually afterwards |
| Made of | Regex, schema, parser | Code or an LLM judge |
| When it fires | Block, retry or fall back | Record and report |

Aim to block fewer than 1% of good outputs. To a user, a wrong block looks like a broken product.

### 7. Judges drift too

The model behind the judge can change, and so can your team's idea of "good". Every few weeks, label fresh traces and compute TPR and TNR again.

## Easy to get wrong

- Reading "CI is green" as "quality is high". It means that nothing *known* is broken.
- Reviewing only flagged traces. Look at random ones too.
- Watching AI metrics and product metrics separately. If engagement falls and your evaluators look fine, they are missing something.

## Check yourself

<details>
<summary>1. 98% of golden cases pass. Is production at 98%?</summary>

You cannot say. The golden set is chosen on purpose to be small and difficult. It is not a random sample of real traffic.
</details>

<details>
<summary>2. Quality fell overnight and nobody deployed anything. Name two suspects.</summary>

The provider changed the model behind an unpinned name, or users started sending a new kind of request. If only the *score* fell, the judge may have changed.
</details>

<details>
<summary>3. Should an LLM judge be a guardrail?</summary>

Usually not. It adds seconds while the user waits, and it makes mistakes. Prefer simple checks, and run the judge afterwards.
</details>

## Practice

- **Code:** [`practice.py`](practice.py) runs a tiny CI gate, looks for leaked golden cases, and measures a guardrail's false alarms.
- **Real work:** write 10 golden cases for a product you know. For each one, note which behaviour it protects.

---

[← Chapter 8](../chapter-08-tools-and-agents/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 10 →](../chapter-10-human-review-interfaces/)
