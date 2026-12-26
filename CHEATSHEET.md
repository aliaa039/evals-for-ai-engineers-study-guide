# 📋 Cheat sheet

For quick review after you have read the chapters. The numbers are the book's rules of thumb, not laws.

## What should I do now?

| Your situation | Do this | Chapter |
| --- | --- | :-: |
| "It feels wrong, but I can't say why" | Read traces and write open codes | [3](chapter-03-error-analysis/) |
| "We argue about what is good" | Write a rubric, label alone, measure agreement | [4](chapter-04-collaborative-evaluation/) |
| "The prompt never mentioned it" | Edit the prompt, no evaluator yet | [1](chapter-01-introduction/), [5](chapter-05-automated-evaluators/) |
| "The prompt is clear, and it still fails" | Build an evaluator | [5](chapter-05-automated-evaluators/) |
| "Long chats go wrong" | Retry it as a single message first | [6](chapter-06-multi-turn-conversations/) |
| "RAG answers are wrong" | Check Recall@k before the prompt | [7](chapter-07-evaluating-rag/) |
| "The agent fails somewhere in the middle" | Build a transition heatmap | [8](chapter-08-tools-and-agents/) |
| "Old bugs keep coming back" | Golden dataset in CI | [9](chapter-09-ci-cd/) |
| "It got worse and we changed nothing" | Check that model versions are pinned | [9](chapter-09-ci-cd/) |
| "Nobody reads the traces" | Make a better review page | [10](chapter-10-human-review-interfaces/) |
| "It costs too much" | Smaller models, fewer tokens, caching | [12](chapter-12-improving-llm-agents/) |

## Formulas

| Name | Formula | Reads as |
| --- | --- | --- |
| Cohen's Kappa | (P₀ − Pₑ) / (1 − Pₑ) | Agreement beyond luck |
| TPR | passes judged Pass / all real passes | Does it recognise good? |
| TNR | fails judged Fail / all real fails | Does it catch bad? |
| Corrected pass rate | (p + TNR − 1) / (TPR + TNR − 1) | The likely true rate |
| Recall@k | relevant in top k / all relevant | Did I find it? |
| Precision@k | relevant in top k / k | Is it clean? |
| MRR | average of 1 / rank of first relevant | Is it near the top? |
| NDCG@k | DCG / best possible DCG | Is the order good? |

P₀ is observed agreement, Pₑ is agreement expected by chance, and p is the raw pass rate from the judge.

## Useful numbers

| What | Starting point |
| --- | --- |
| Traces for a first error analysis | About 100, or until nothing new appears |
| Shared set for several annotators | 20 to 50 traces |
| Kappa before you trust labels to check a judge | 0.6 or more |
| Label split: train / dev / test | 10–20% / 40–45% / 40–45% |
| Examples in dev and in test | 30 to 50 Pass and 30 to 50 Fail in each |
| Judge quality | TPR and TNR above 90%, depending on risk |
| Golden dataset | 20 to 50 at first, 100 to 200 when mature |
| Production traffic to judge | 1 to 5% |
| Guardrail false alarms | Under 1% |
| Review mix: failures / uncertain / random | 50 / 30 / 20 |
| Confirming a cluster | The problem appears in 70 to 80% of about 20 traces |

## Ten rules worth keeping

1. Read traces before you choose metrics.
2. Fix the prompt before you build the evaluator.
3. Pass or Fail beats 1 to 5.
4. Look for the **first** thing that went wrong.
5. One judge, one question.
6. Never test on examples that are in the prompt.
7. Report a range, not just a number.
8. Pin the model version, for the agent and the judge.
9. Always read some random traces.
10. Try the cheapest fix first, and prove it worked.
