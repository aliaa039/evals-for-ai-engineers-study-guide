# 📖 Glossary

Plain-language meanings, with the chapter where each word matters most.

| Term | Meaning | Ch. |
| --- | --- | :-: |
| **Agent** | The LLM-driven part of a product. In this book, even one LLM call counts | 1 |
| **Agent loop** | Decide, act, look at the result, repeat | 2 |
| **Alignment session** | A meeting where annotators improve the rubric by studying their disagreements | 4 |
| **Anchoring failure** | The model sticks to an early guess after new information arrives | 6 |
| **Axial coding** | Grouping raw notes into named failure modes | 3 |
| **Benevolent dictator** | One trusted expert whose judgement is the standard | 4 |
| **BM25** | A classic keyword search method | 2 |
| **Bootstrap** | Resampling your data many times to see how much a result could vary | 5 |
| **Brittleness score** | How many small changes it takes to break a passing chat | 6 |
| **Cascade** | Try a cheap model first, and move up if it is unsure | 12 |
| **Chunk** | A piece of a document that search can return | 7 |
| **CI** | Automatic checks that run before a change is released | 9 |
| **Cohen's Kappa** | Agreement between two people, with luck removed | 4 |
| **Confidence interval** | A range that shows how uncertain an estimate is | 5 |
| **Criteria drift** | Your idea of "good" changes as you see more examples | 4 |
| **Distillation** | Training a small model on a large model's answers | 12 |
| **Embedding** | Text turned into numbers, so that similar meanings are close together | 2 |
| **Faithfulness** | The answer says only what the documents support | 7 |
| **Few-shot examples** | Sample inputs and outputs placed in the prompt | 5 |
| **Golden dataset** | A small, hand-picked test set with known good results | 9 |
| **Guardrail** | A fast check that runs before the user sees the output | 9 |
| **Gulf of Comprehension** | You do not yet know your data or your system's behaviour | 1 |
| **Gulf of Generalization** | Instructions are clear, but the model still fails sometimes | 1 |
| **Gulf of Specification** | Your instructions do not say what you really want | 1 |
| **Hallucination** | Made-up information presented as fact | 3 |
| **Indirect injection** | An attack hidden in data the agent reads | 8 |
| **Judge drift** | A judge slowly becomes less accurate, and nobody notices | 9 |
| **Leakage** | Test examples end up in the prompt, so scores look too good | 5 |
| **LLM-as-judge** | One LLM that grades another's output | 5 |
| **MCP** | A standard way for models to discover and call tools | 2 |
| **NDCG@k** | A score for how well the most useful results are ranked first | 7 |
| **Open coding** | Writing free notes about what went wrong while reading | 3 |
| **Oracle and proxy** | The expensive model you trust, and the cheap one that copies it | 12 |
| **Perturbation testing** | Changing a passing chat slightly to see if it still passes | 6 |
| **RAG** | Fetching documents and giving them to the model with the question | 7 |
| **Recall@k** | The share of relevant documents found in the top k | 7 |
| **Reference-based** | Compared with a known correct answer | 2 |
| **Reference-free** | Checked against rules, with no correct answer needed | 2 |
| **Reranking** | A slower, more careful second sort of search results | 7 |
| **Router** | Chooses which model to use before trying any | 12 |
| **Rubric** | Written rules for what passes and what fails | 4 |
| **Saturation** | New traces stop showing new kinds of failure | 3 |
| **Session** | A whole conversation, from start to finish | 6 |
| **Taxonomy** | Your organised list of failure modes | 3 |
| **TPR and TNR** | How often a judge is right about good outputs, and about bad ones | 5 |
| **Trace** | The full record of everything the agent did for one request | 3 |
| **Transition failure heatmap** | A table of which step failed after which step | 8 |
| **Turn** | One user message and the reply | 6 |
