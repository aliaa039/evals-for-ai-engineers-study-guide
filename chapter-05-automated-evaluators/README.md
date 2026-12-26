# Chapter 5 · Implementing Automated Evaluators

[← Chapter 4](../chapter-04-collaborative-evaluation/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 6 →](../chapter-06-multi-turn-conversations/)

> **In one sentence:** use code when a rule is clear, use an LLM judge when it needs judgement, and never trust a judge you have not checked against human labels.

This is the most technical chapter. Take it in two sittings: ideas 1 to 4 first, then 5 and 6.

## Before you read

1. Who checks the checker?
2. If a judge says 75% of outputs pass, is the real number 75%?

## The big ideas

### 1. Fix the prompt before you measure

If the prompt never asked for something, a failure is a specification problem and an edit may solve it. Save evaluators for failures that **survive clear instructions**.

### 2. Code or LLM judge?

```mermaid
flowchart TD
    A[A failure mode] --> B{Did the prompt<br/>clearly ask for it?}
    B -- No --> C[Fix the prompt first]
    B -- Yes --> D{Can a rule decide it?}
    D -- Yes --> E["Code check<br/>fast, cheap, repeatable"]
    D -- No --> F["LLM judge<br/>one failure, Pass or Fail"]
    F --> G[Check it against human labels]
```

| Clinic assistant failure | Evaluator |
| --- | --- |
| Booked outside opening hours | Code: compare the times |
| Called a tool that does not exist | Code: look the name up in the tool list |
| Sounded cold to a worried patient | LLM judge |
| Left out something the patient asked | LLM judge |

### 3. Four parts of a judge prompt

1. **One** narrow question
2. Exact meanings of **Pass** and **Fail**
3. A few labelled **examples**
4. A fixed **output format**: short reasoning, then the answer

A short original example:

```text
You check replies written by a clinic assistant.

Question: does the reply answer EVERY question the patient asked?
Pass: each question gets an answer, or a clear "I can't help with that".
Fail: at least one question is ignored.

Example
Patient: "Are you open Friday, and can I park there?"
Reply: "Yes, we're open 9 to 1 on Friday."
{"reasoning": "The parking question was not answered.", "answer": "Fail"}

Now check this one.
Patient: {{message}}
Reply: {{reply}}
Return JSON with "reasoning" and "answer".
```

Judges have known habits: preferring an answer because of its **position**, preferring **longer** answers, and preferring text from **their own model**.

### 4. Split your labels three ways

| Set | Share | Use |
| --- | --- | --- |
| Train | 10–20% | Examples you may put *in the prompt* |
| Dev | 40–45% | Checked after each prompt edit |
| Test | 40–45% | Used **once**, at the end |

The same trace must never be in the prompt and in the scoring. That is **leakage**, and it makes a weak judge look excellent. Aim for 30 to 50 Pass and 30 to 50 Fail examples in both dev and test.

### 5. Two numbers describe a judge

Here "positive" means **Pass**:

- **TPR:** of the outputs humans passed, how many did the judge pass?
- **TNR:** of the outputs humans failed, how many did the judge fail?

A judge that always says Pass has TPR 100% and TNR 0%. You need both.

### 6. Correct the raw score, then show the uncertainty

An imperfect judge gives a biased pass rate. If you know its TPR and TNR you can correct it (the Rogan–Gladen formula):

$$\hat\theta = \frac{p_{obs} + TNR - 1}{TPR + TNR - 1}$$

**Worked example.** TPR = 0.90, TNR = 0.80, and the judge passed 75% of new traces:

(0.75 + 0.80 − 1) / (0.90 + 0.80 − 1) = 0.55 / 0.70 ≈ **0.79**

Then **bootstrap**: resample the test set thousands of times, recompute, and take the middle 95% of results as your confidence interval. When you decide whether to ship, look at the **low end** of the interval, not only the middle.

If TPR + TNR is close to 1, the judge is no better than guessing. No formula can rescue it.

> 🔎 **Worth noticing.** The book's procedure resamples the *test set* and keeps the observed pass rate fixed. If your batch of new traces is small, that rate is uncertain too, so the true interval is wider. `practice.py` has an option that shows the difference.

## Easy to get wrong

- One judge asked about tone, accuracy and completeness together.
- Reporting the **dev** score as if it were the test score.
- Checking the judge once and never again. Models, data and standards all move.

## Check yourself

<details>
<summary>1. TPR is 95% and TNR is 55%. Which mistake does the judge make?</summary>

It is **too lenient**. It passes nearly half of the outputs that humans failed, so the raw pass rate looks too good.
</details>

<details>
<summary>2. Why not simply report the judge's accuracy?</summary>

If 95% of outputs pass, a judge that always says Pass is 95% accurate and catches nothing. TPR and TNR show both kinds of mistake.
</details>

<details>
<summary>3. Your corrected rate is 88%, interval 79% to 95%, and you need 85%. Ship?</summary>

It depends on the cost of being wrong. The true rate could be 79%. For low-risk features you might ship and monitor. For a clinic, label more data or improve the judge first.
</details>

## Practice

- **Code:** [`practice.py`](practice.py) corrects a pass rate and builds a confidence interval using only the standard library.
- **Real work:** choose one failure mode from Chapter 3, write a judge prompt for it, and compare it with 40 labels of your own.

---

[← Chapter 4](../chapter-04-collaborative-evaluation/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 6 →](../chapter-06-multi-turn-conversations/)
