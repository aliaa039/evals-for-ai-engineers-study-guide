# My notes: Chapter 1 · Introduction

**Date:** 27 December 2026

## The chapter in three sentences

1. AI products go wrong in three kinds of gap: I don't know my data (**Comprehension**), I didn't say clearly what I want (**Specification**), or I said it clearly and the model still fails sometimes (**Generalization**).
2. **Analyze** tells me *what* goes wrong, **Measure** tells me *how often*, and **Improve** fixes the cause. Then the loop starts again.
3. The more serious a mistake is, or the harder it is for the user to notice, the stricter the evaluation has to be.

## The idea I want to remember most

Three questions, in this order, tell me which gap I am looking at:

1. Do I understand the data and how the system behaves? If not: **Comprehension**
2. Did I ask for this clearly? If not: **Specification**
3. I asked clearly and it still fails? **Generalization**

The third gap never closes completely, so I need to know the failure rate.

## Practice: my answers and results

**Which gap is it?**

| Situation in a clinic chatbot | Gap | Why |
| --- | --- | --- |
| The prompt says "be brief", but replies are sometimes one line and sometimes three paragraphs | Specification | "Brief" was never defined |
| The prompt says "never book on Friday", but it did in 3 of 100 chats | Generalization | The rule is clear and it still fails sometimes |
| After a month we find out that many patients send photos of prescriptions | Comprehension | We did not know what the real data looked like |

**A harder one:** the bot sometimes tells a patient "you're booked" when no booking was made. The prompt clearly says to confirm only after the booking succeeds.

- **Gap:** Generalization
- **First step:** measure how often it happens. Then we know how big the problem is, and can prove later that a fix worked.
- **How strict?** Very. The patient will arrive with no appointment, and nothing in the reply warns them.
- **Extra idea:** plain code can check this by comparing "you're booked" with the real booking record. No LLM is needed.

## An example from my own work or life

*To add later.*

## What I still don't understand

*To add later.*

## One thing I will do differently

Before I blame the model, I will check whether the prompt really asked for what I wanted.

---

[← Back to Chapter 1](README.md)
