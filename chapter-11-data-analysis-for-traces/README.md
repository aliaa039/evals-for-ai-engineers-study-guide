# Chapter 11 · Data Analysis for Traces

[← Chapter 10](../chapter-10-human-review-interfaces/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 12 →](../chapter-12-improving-llm-agents/)

> **In one sentence:** charts and clusters tell you *where to read*; only reading tells you *what is wrong*.

## Before you read

1. Chats with many tool calls fail more often. Do tool calls cause failure?
2. Would you trust an AI that explains why your AI is failing?

## The big ideas

### 1. Explore first, confirm later

Exploratory data analysis means looking around until you have a guess sharp enough to test. Most first guesses are wrong, and that is normal.

```mermaid
flowchart LR
    A[Plot, group, filter] --> B[Something looks odd] --> C[Read about 20 traces]
    C --> D{Same problem in<br/>70-80% of them?}
    D -- Yes --> E[A real failure mode]
    D -- No --> F[Split the group,<br/>or drop the idea]
```

### 2. Five simple moves

| Move | What to look for |
| --- | --- |
| **Plot one number** (turns, seconds, tokens) | Two humps often mean two kinds of user or problem |
| **Break results down** by version, user type, length | One group that is clearly worse |
| **Compare two numbers** | Do they rise together? |
| **Read 20 from one slice in a row** | Patterns you miss one at a time |
| **Look at outliers** | Very slow, very long, very expensive |

A common outlier rule flags values more than 1.5 × IQR outside the middle half of the data. A few extreme traces do not upset it.

### 3. Clusters are clues

A cluster is a group of *similar* traces, not a failure mode. If clustering on the questions shows nothing useful, try clustering on the **answers**.

### 4. Found one bad trace? Find its family

Use semantic search in one of two ways: start from the bad trace, or describe the problem in a sentence.

"Similar" to an embedding often means "same topic", not "same mistake". It can help to extract specific features first, such as *did it book something?* or *did it apologise?*, and search on those.

### 5. AI assistants: hands, not judgement

| Good requests | Risky requests |
| --- | --- |
| "Plot turns per chat by user type" | "Why is my agent failing?" |
| "Find replies that open with an apology" | "What should I conclude?" |

An explanation from an AI is a **guess that sounds confident**. Test it: change one thing, run the golden set before and after, and see whether that failure really drops.

## Easy to get wrong

- **Forgetting what else could explain it.** Hard questions need more tools *and* fail more often. Compare easy with easy and hard with hard.
- **Trusting features extracted by an LLM** without checking a small sample. The book suggests at least 90% accuracy.
- **Reading only strange traces.** Add a random sample so that you remember what normal looks like.

## Check yourself

<details>
<summary>1. You read 20 traces from a cluster called "date confusion" and 9 really are. What now?</summary>

45% is far below the 70 to 80% guide. The cluster mixes several things. Split it, or define the problem more narrowly.
</details>

<details>
<summary>2. Version 2 fails more than version 1. What do you check before blaming it?</summary>

Whether both had the same kind of traffic. If version 2 received harder questions, compare within each difficulty level.
</details>

<details>
<summary>3. A chart of reply times has two humps. What is your next step?</summary>

Split the data at the dip and read some traces from each side. They are probably different situations, and the average describes neither.
</details>

## Practice

- **Code:** [`practice.py`](practice.py) finds outliers and shows a result that disappears once you compare like with like.
- **Real work:** take any set of traces, make three charts, and turn the strangest one into a sentence you could prove wrong.

---

[← Chapter 10](../chapter-10-human-review-interfaces/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 12 →](../chapter-12-improving-llm-agents/)
