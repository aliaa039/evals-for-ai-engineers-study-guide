# Chapter 7 · Evaluating Retrieval-Augmented Generation

[← Chapter 6](../chapter-06-multi-turn-conversations/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 8 →](../chapter-08-tools-and-agents/)

> **In one sentence:** test the search and the answer separately, or you will never know which one to fix.

## Before you read

1. A RAG chatbot gives a wrong answer. Name two very different reasons.
2. Is it worse to retrieve too much or too little?

## The big ideas

### 1. The pipeline

```mermaid
flowchart LR
    Q[Question] --> R["Stage 1: retrieve<br/>wide net, aim for recall"]
    R --> K["Stage 2: rerank<br/>best ones on top"]
    K --> G[LLM writes the answer]
    R -. "Recall@k" .-> M1((check))
    K -. "NDCG@k, MRR" .-> M2((check))
    G -. "faithful? relevant?" .-> M3((check))
```

If the right document never arrives, no prompt can save the answer. **Check retrieval first.**

### 2. Build a test set

You need questions paired with the chunk that answers them. Writing them by hand is best. To scale up, give an LLM a chunk, ask for one fact in it, and then ask for a question that the fact answers.

These questions are often too easy because they copy the chunk's words. Make harder ones by borrowing vocabulary from a *similar* chunk that does **not** hold the answer. Then add 20 to 30 real user questions.

### 3. Four retrieval metrics

| Metric | The question it answers | Good when |
| --- | --- | --- |
| **Recall@k** | How much of what I need did I find? | First stage |
| **Precision@k** | How much of what I found is useful? | Context is small or expensive |
| **MRR** | How high is the *first* useful result? | One fact is enough |
| **NDCG@k** | Are the *most* useful results at the top? | Some documents are more useful than others |

**Worked example.** Graded results in ranked order: `1, 3, 0, 2` (0 is useless, 3 is excellent).

- DCG = 1/log₂2 + 3/log₂3 + 0 + 2/log₂5 ≈ 1 + 1.89 + 0 + 0.86 = **3.75**
- Best possible order `3, 2, 1, 0` gives ≈ **4.76**
- NDCG = 3.75 / 4.76 ≈ **0.79**

> 🔎 **Worth noticing.** The book builds the ideal order from the documents you *retrieved*. Many libraries build it from *all* the relevant documents that exist. The first version cannot see a great document you missed. Check which one your tool uses, and always read NDCG next to recall.

### 4. Position matters

Models use the beginning and end of a long context better than the middle. This is the **lost in the middle** effect, and it is why ranking matters even when the right document was found.

### 5. Chunk size is a setting to tune

- Too small: one idea is split in two.
- Too big: the useful sentence is buried in noise.
- Overlap protects ideas that sit on a boundary.

Try several sizes and overlaps on the same questions and compare. You can also split at headings, or add the document title to each chunk.

### 6. Two questions about the answer

- **Faithful:** does it say only what the documents support? It can fail by inventing, leaving out or distorting.
- **Relevant:** does it answer what was asked?

They are independent. An answer can be faithful and still miss the question.

**Context swap test:** replace the retrieved documents with unrelated ones. If the answer barely changes, the model is not using your documents.

## Easy to get wrong

- Reporting one end-to-end score and nothing else.
- Celebrating high recall on synthetic questions that copy the source text.
- Forgetting the lucky case: retrieval failed, yet the answer was right.

## Check yourself

<details>
<summary>1. Recall@5 is 95%, but many answers are wrong. Where do you look?</summary>

At generation. The documents are arriving, so check faithfulness, relevance, and whether the good chunk is stuck in the middle of the context.
</details>

<details>
<summary>2. "Which of our doctors speaks Arabic and works on Saturdays?" MRR or Recall@k?</summary>

**Recall@k.** The answer needs facts from more than one place, so finding only the first useful chunk is not enough.
</details>

<details>
<summary>3. The answer is right, but the retrieved documents were wrong. Good news?</summary>

No. The model answered from its own memory. It will do the same when its memory is wrong.
</details>

## Practice

- **Code:** [`practice.py`](practice.py) has all the metrics, both versions of NDCG, and a small table that tells you whether search or generation is to blame.
- **Real work:** write 15 questions about documents you know well and record which passage answers each one.

---

[← Chapter 6](../chapter-06-multi-turn-conversations/) · [All chapters](../README.md#-the-chapters) · [My notes](my-notes.md) · [Chapter 8 →](../chapter-08-tools-and-agents/)
