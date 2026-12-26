# Chapter 4 · Collaborative Evaluation Practices

[← Chapter 3](../chapter-03-error-analysis/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 5 →](../chapter-05-automated-evaluators/)

> **In one sentence:** if two careful people disagree about what "good" means, repair the rubric before you build anything on top of the labels.

## Before you read

1. Two reviewers agree on 90% of their labels. Is that good?
2. Who in your team should have the last word on quality?

## The big ideas

### 1. Often one expert is enough

The book calls this the **benevolent dictator**: one trusted domain expert whose judgement is the standard. It works when people trust them, the topic is within their expertise, and there is not too much to label.

Use several annotators when the domain is too wide for one person, when stakeholders disagree about the criteria, or when you must show that the process is fair.

### 2. The workflow for several people

```mermaid
flowchart LR
    A[Pick annotators] --> B[Draft rubric] --> C[Choose 20-50 traces]
    C --> D[Label alone] --> E[Measure agreement]
    E --> F{Good enough?}
    F -- No --> G[Discuss and revise the rubric] --> C
    F -- Yes --> H[Final rubric<br/>+ gold labels]
```

**Label alone** is the step people skip. If annotators talk first, you measure how well they talked, not how clear the rubric is.

Label several criteria in one pass if you like, but **measure agreement for each criterion separately**.

### 3. Why percent agreement misleads

When most traces pass, two people who press "Pass" without reading will still agree most of the time. **Cohen's Kappa** removes the agreement you would expect from luck:

$$\kappa = \frac{P_o - P_e}{1 - P_e}$$

**Worked example.** Two nurses label 100 clinic replies as "clear to a patient":

| | B: Pass | B: Fail | Total |
| --- | ---: | ---: | ---: |
| **A: Pass** | 70 | 8 | 78 |
| **A: Fail** | 12 | 10 | 22 |
| **Total** | 82 | 18 | 100 |

1. Observed agreement: (70 + 10) / 100 = **0.80**
2. Agreement expected by chance: (0.78 × 0.82) + (0.22 × 0.18) = **0.679**
3. Kappa: (0.80 − 0.679) / (1 − 0.679) ≈ **0.38**

80% agreement sounds fine. A Kappa of 0.38 says the rubric needs work.

**Rough targets from the book:** about 0.5 while you are still shaping a rubric, 0.6 before trusting the labels to check a judge, 0.7 or more for training data or regulated reporting. Subjective criteria are hard, so 0.4 can already be real progress.

### 4. Which agreement measure?

| Your situation | Use |
| --- | --- |
| Two people, same items, categories | Cohen's Kappa |
| Three or more people | Fleiss' Kappa |
| Ordered scale such as 1 to 5 | Weighted Kappa |
| Missing labels or a mixed setup | Krippendorff's Alpha |
| **Comparing an LLM judge with gold labels** | **None of these.** Use TPR and TNR (Chapter 5) |

The last row matters. Kappa treats both sides as equals. Once you have gold labels, one side is the truth, and you want to know in *which direction* the judge is wrong.

### 5. A good alignment session

The aim is not to decide who was right. Ask: **which words in the rubric let us read it two ways?** Useful moves:

- replace a vague word with a precise one
- add the disputed trace as an example
- add an "if this, then that" rule
- split one criterion into two
- accept that a case is borderline and write a tiebreaker

About five minutes a case is enough. Have someone neutral run it.

## Easy to get wrong

- **Fixing disagreement by voting.** You get a label and learn nothing about the rubric.
- **Forgetting drift.** Standards move after hundreds of labels. Relabel 10 to 15 early traces from time to time.
- **Everyone using the same LLM to help them label.** Agreement goes up because the LLM agrees with itself.

## Check yourself

<details>
<summary>1. 95% of traces pass and two annotators agree on 91%. Impressed?</summary>

No. If both use Pass 95% of the time, chance alone gives 0.95² + 0.05² ≈ 90.5%. Kappa would be about 0.05.
</details>

<details>
<summary>2. "Polite and accurate" keeps scoring low on agreement. What should you try?</summary>

Split it. Politeness and accuracy are different questions, and people may agree on one and not the other. Measuring them separately shows where the problem is.
</details>

<details>
<summary>3. You work alone. Does this chapter matter?</summary>

Yes. You are the domain expert by default. Still write the rubric, and relabel early traces later to see whether your own standards moved.
</details>

## Practice

- **Code:** [`practice.py`](practice.py) computes Kappa and shows what happens as passes become more common.
- **With a friend (45 minutes):** both label the same 20 replies without talking, compute Kappa, then improve the rubric using only the disagreements.

---

[← Chapter 3](../chapter-03-error-analysis/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 5 →](../chapter-05-automated-evaluators/)
