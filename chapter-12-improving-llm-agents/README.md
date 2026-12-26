# Chapter 12 · Improving LLM Agents

[← Chapter 11](../chapter-11-data-analysis-for-traces/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md)

> **In one sentence:** start with the cheapest fix, prove that it helped, and only then try something heavier.

## Before you read

1. Your agent is wrong 20% of the time. What is the first thing you would change?
2. Does every question need your most expensive model?

## The big ideas

### 1. The accuracy ladder

```mermaid
flowchart TD
    A["LOW EFFORT<br/>clearer prompt, a few examples"] --> B["MEDIUM EFFORT<br/>split the task, better retrieval,<br/>better tool descriptions, a second check"]
    B --> C["HIGH EFFORT<br/>automatic prompt search, fine-tuning"]
```

Climb only when the step below has stopped helping, and run your evaluators after every change.

**Start here:** take the ten traces that went worst and look for a missing or vague instruction behind each one. In the authors' experience, about half of early failures are fixed by a clearer instruction.

| What you see | Try first |
| --- | --- |
| The instruction was never written | Add it to the prompt |
| Clear instruction, inconsistent result | 2 or 3 examples aimed at that failure |
| One huge prompt doing five jobs | Split it into steps |
| The right facts never reach the model | Improve retrieval (Chapter 7) |
| Wrong tool or arguments | Rewrite the tool description (Chapter 8) |
| Rare but dangerous mistakes | A guardrail or a second checking call |
| Correct answers in the wrong style, everywhere | Fine-tuning on preferences |

Be careful with "think step by step": reasoning models already do it, and telling them to may make them worse.

### 2. Lower the cost, in this order

1. **Use smaller models** for simple steps.
2. **Send fewer tokens:** shorter prompts, fewer documents.
3. **Make prompts cache-friendly:** fixed text first, changing text last. One different character near the top makes everything after it uncached.
4. **Batch** work that can wait.
5. **Distill:** train a small model to copy a large one. It copies the mistakes too.
6. **Cascade or route** between models.

```text
❌  Hello {name}! + [long fixed instructions]      new start each time, no reuse
✅  [long fixed instructions] + Hello {name}!      same start, cache is reused
```

### 3. Cascade or router?

| | Cascade | Router |
| --- | --- | --- |
| How | Try the cheap model, move up if it is unsure | Pick one model at the start |
| Strength | Gets a second chance | No double waiting |
| Weakness | Hard questions wait twice | A wrong choice stays wrong |

A cascade needs a **confidence** score. Models are often too sure of themselves, so do not take the number literally. Compare the cheap model with the expensive one on held-out data, and find the lowest confidence at which they still agree often enough.

> 🔎 **Worth noticing.** If you choose the threshold and measure its agreement on the *same* examples, the result will look a little too good. Keep a second set to confirm it, for the same reason you split data in Chapter 5.

### 4. The loop goes on

Each fix changes which failures remain. Go back to Chapter 3 with fresh traces.

## Easy to get wrong

- Fine-tuning before the prompt is clear.
- Using golden cases as prompt examples. The score rises and the product does not.
- Cutting cost without checking quality afterwards.
- Changing three things at once, so you never learn which one helped.

## Check yourself

<details>
<summary>1. The prompt starts with today's date and time, followed by 3,000 fixed words. What is wrong?</summary>

The opening changes all the time, so the cache can never be reused. Move the date to the end.
</details>

<details>
<summary>2. Your cheap model reports high confidence on everything. What does the cascade do?</summary>

If its confidence does not match real agreement, calibration finds no safe threshold and every question goes to the expensive model. You save nothing, but nothing breaks.
</details>

<details>
<summary>3. When is fine-tuning a sensible choice?</summary>

When the task is narrow, you have good labelled examples, prompts and structure no longer help, and the savings or quality gain are worth the cost of training and hosting.
</details>

## Practice

- **Code:** [`practice.py`](practice.py) finds a cascade threshold, confirms it on separate data and estimates the savings.
- **Real work:** take the most common failure from your Chapter 3 analysis, apply the cheapest fix in the table, and measure before and after.

---

🎉 **You finished the book.** Now do the loop once on a real project. That is where it becomes a skill.

---

[← Chapter 11](../chapter-11-data-analysis-for-traces/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md)
