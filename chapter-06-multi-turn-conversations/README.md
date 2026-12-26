# Chapter 6 · Evaluating Multi-Turn Conversations

[← Chapter 5](../chapter-05-automated-evaluators/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 7 →](../chapter-07-evaluating-rag/)

> **In one sentence:** judge the whole conversation first, then look inside only the ones that failed.

## Before you read

1. Have you ever had to repeat yourself to a chatbot? What had it forgotten?
2. If every reply in a chat is fine, is the chat fine?

## The big ideas

### 1. Three levels

```mermaid
flowchart TD
    S["Session: did the user get what they came for?"] -- failed --> T["Turn: where did it go wrong?"]
    S -- failed --> C["Coherence: did it forget or contradict something?"]
    S -- passed --> P[Try small changes and see whether it still passes]
```

Start with one Pass or Fail for the **session**. Turn-level scoring is for diagnosis, not a daily metric.

### 2. Models can get stuck on an early guess

The book describes a large study (Laban et al., 2025) in which accuracy fell by 39% on average when the same information arrived over several messages instead of all at once. The main reason was not a weaker model. It guessed early and did not go back when new facts arrived.

### 3. Three causes, three fixes

| Cause | Clinic example | Fix |
| --- | --- | --- |
| **Anchoring** | Patient says "actually, for my daughter", bot keeps booking an adult visit | Ask it to re-read all the user's requirements before answering |
| **Context truncation** | The allergy mentioned in message 2 was cut to save space | Summarize earlier turns, or add memory |
| **Instruction drift** | Polite for ten turns, then stops asking for confirmation | Repeat the key rules during the chat |

### 4. Is it really a multi-turn problem?

Take the failing turn and write it as **one message with all the context**.

- Still fails: it was a single-turn problem. Use Chapters 3 and 5.
- Now works: the conversation itself is the cause.

This quick test can save days of work.

### 5. Memory across sessions

Four things to test: is the fact **stored**, is it **retrieved** when relevant, is it **updated** when the user changes it, and does it **expire** when it is old?

### 6. Ways to get test conversations

- **People:** each team member plays 10 to 15 tasks.
- **User simulators:** a second LLM plays the user. Good for volume, but simulated users are too polite and too focused, so check against real chats.
- **Perturbation:** take a passing chat and change one thing. Change the goal, make a message vague, or say "no, that's wrong". Count how many changes it takes to break it. The median is your **brittleness score**, and higher is better.

### 7. Report by length

An average hides the pattern. Show the success rate for short, medium and long chats separately.

## Easy to get wrong

- Testing only short chats.
- Building an evaluator for every turn. It costs a lot and adds noise.
- Leaving "success" undefined. Write it as a rubric, and use Chapter 4 to check that people agree on it.

## Check yourself

<details>
<summary>1. The bot gives a wrong price on turn 6. What do you do first?</summary>

Ask for that price in a single fresh message. If it is still wrong, the conversation is not the cause.
</details>

<details>
<summary>2. The success rate is 92% for short chats and 58% beyond ten turns. What might cause that?</summary>

Truncated context or instruction drift are the first suspects. Check whether the needed information was still in the prompt at the turn that failed.
</details>

<details>
<summary>3. Why are LLM-simulated users not enough?</summary>

Real people make typos, change the subject, ignore questions and get annoyed. Simulated users do much less of that, so rare failures stay hidden.
</details>

## Practice

- **Code:** [`practice.py`](practice.py) reports success by conversation length and computes a brittleness score.
- **Hands-on (30 minutes):** have a 10-message chat with any assistant. State a preference in message 1 and test it in message 10. Then change your mind and see whether it follows.

---

[← Chapter 5](../chapter-05-automated-evaluators/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 7 →](../chapter-07-evaluating-rag/)
