# Chapter 10 · Interfaces for Human Review

[← Chapter 9](../chapter-09-ci-cd/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 11 →](../chapter-11-data-analysis-for-traces/)

> **In one sentence:** people read more traces, and judge them better, when the tool makes reading easy.

## Before you read

1. How long would it take you to judge one AI conversation in a spreadsheet?
2. If you can read only 50 traces this week out of 50,000, which 50?

## The big ideas

### 1. Why spreadsheets hurt

One trace can hold a question, several tool calls, documents, reasoning and a final message. In a spreadsheet that becomes cut-off text and raw JSON. You spend your effort rebuilding the story and have little left for judging it.

A custom page does not need to be fancy. Streamlit, Gradio or a simple HTML page is enough. If you already use a trace platform, start there, keep a list of every annoyance for a week, and build only what fixes those.

### 2. What to build, in order

| Step | Feature | Why |
| --- | --- | --- |
| 1 | Clear layout: question on top, answer readable, details folded | Less effort per trace |
| 2 | **Keyboard shortcuts:** Pass, Fail, Defer, Next | The biggest gain in speed |
| 3 | **Defer** button | Stops guesses from polluting your labels |
| 4 | Failure tags that appear only after Fail | Keeps the screen simple |
| 5 | Free notes | New failure types show up here first |
| 6 | **Editing old labels** | Your standards change as you read |
| 7 | Filters, search, clusters | Patterns across many traces |
| 8 | "Add to golden set" button | Review turns into protection |

For agents, also show the number of tool calls, cost and time per step. A correct answer that cost ten times too much is still a problem.

### 3. Which traces should people read?

```mermaid
pie showData
    title A starting mix from the book
    "Failure-driven" : 50
    "Uncertain" : 30
    "Random" : 20
```

| Type | How it picks | What it misses |
| --- | --- | --- |
| **Failure-driven** | Thumbs-down, guardrail hits | Problems nobody flagged |
| **Uncertainty** | Evaluators disagree | Cases where all of them are wrong together |
| **Random** | Pure chance | Rare failures |

If failures are rare, use more random and uncertain traces. If they are common, use more failure-driven ones.

**Never drop the random part.** It is the only group that gives you an honest estimate of overall quality.

### 4. Review must lead somewhere

```mermaid
flowchart LR
    R[Human review] --> G[Golden set] --> CI[CI tests]
    R --> J[Judge calibration]
    R --> P[Prompt fixes]
```

Put it into the team's routine: a daily or weekly batch, a reminder, and an instant alert for serious cases. If nobody opens the tool, it is probably still too much work to use.

### 5. Two tools to learn from

- **EvalGen** shows people the cases where automatic judges disagree. Its studies also found that reviewers' standards change as they read.
- **DocWrangler** collects quick notes on outputs and uses them to suggest a better prompt.

## Easy to get wrong

- Reading five traces after a change and calling it done.
- Sampling only by disagreement when all your judges are near copies of each other. Add a rule-based check to the mix.
- Not letting people change old labels.

## Check yourself

<details>
<summary>1. You review only thumbs-down traces and find that 70% are bad. Is your product 70% bad?</summary>

No. You looked where failures were already expected. Only a random sample can estimate the overall rate.
</details>

<details>
<summary>2. Why is a Defer button better than forcing a choice?</summary>

A forced guess looks the same as a confident label. Deferring keeps the labels clean and marks cases where the rubric may be unclear.
</details>

<details>
<summary>3. You have one hour to improve your review page. What do you add?</summary>

Keyboard shortcuts. The book names them as the feature with the biggest effect on review speed.
</details>

## Practice

- **Try it:** open [`review-tool.html`](review-tool.html) in your browser. It is a small review page with shortcuts, Defer, failure tags, notes, editable labels and export. It works offline, and your data stays on your computer.
- **Then (30 minutes):** load your own traces, review 20, and write down everything that slowed you down. Fix the worst one.

---

[← Chapter 9](../chapter-09-ci-cd/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 11 →](../chapter-11-data-analysis-for-traces/)
