<p align="center">
  <img src="assets/banner.svg" alt="Evals for AI Engineers: a chapter-by-chapter study guide" width="100%">
</p>

<p align="center">
  <b>Your AI demo works. How do you know it works for everyone else?</b><br>
  This repo helps you study the book that answers that question, one chapter at a time.
</p>

<p align="center">
  <a href="#-the-chapters">Chapters</a> ·
  <a href="#-start-in-5-minutes">Start here</a> ·
  <a href="STUDY-PLAN.md">Study plan</a> ·
  <a href="CHEATSHEET.md">Cheat sheet</a> ·
  <a href="GLOSSARY.md">Glossary</a>
</p>

---

## 👋 What is this?

<a href="https://oreil.ly/evals-for-ai-eng">
  <img src="assets/book-cover.jpg" alt="Cover of the book Evals for AI Engineers by Shreya Shankar and Hamel Husain" width="190" align="right">
</a>

A free study companion for **[Evals for AI Engineers](https://oreil.ly/evals-for-ai-eng)** by **Shreya Shankar** and **Hamel Husain** (O'Reilly).

Reading a technical book is easy. Remembering it a month later is hard. So each chapter here has its own folder that helps you **understand it, test yourself and try it**.

> 📕 **You still need the book.** These notes are a companion, not a replacement. The book has the full explanations, case studies and examples.

## 💡 The book in 60 seconds

Testing normal software is simple: the same input gives the same output. AI products are different. An answer can be fluent, polite and completely wrong.

The book's answer is a loop:

```mermaid
flowchart LR
    A["🔍 <b>Analyze</b><br/>Read real conversations.<br/>Name what goes wrong."]
    M["📏 <b>Measure</b><br/>Count how often<br/>it happens."]
    I["🔧 <b>Improve</b><br/>Fix the cause,<br/>cheapest way first."]
    A --> M --> I --> A
```

If you remember only three things:

1. **Look at your data before you choose a metric.** The best failure categories come from reading, not from a list on the internet.
2. **Fix unclear instructions before you build tests for them.** Many "model problems" are really prompt problems.
3. **Check your checker.** An LLM that grades another LLM needs to be tested against human labels first.

## 🎯 Who is it for?

| You are... | Focus on |
| --- | --- |
| 🧑‍💻 **An engineer** building with LLMs | Every chapter, and run the code |
| 📋 **A product manager** | Chapters 1, 3, 4 and 10 |
| 🎓 **A student** new to AI evaluation | Go in order and keep the [glossary](GLOSSARY.md) open |
| ⏱️ **Short on time** | Chapters 1, 3 and 5, then the [cheat sheet](CHEATSHEET.md) |

You need basic knowledge of what an LLM is. For the exercises, a little Python helps. The statistics are explained step by step.

## 📚 The chapters

| | Chapter | The question it answers | Hands-on |
| :-: | --- | --- | :-: |
| | **Part I: Foundations** | | |
| 1 | [Introduction](chapter-01-introduction/) | Why do AI products fail, and where? | ✍️ |
| 2 | [LLMs and Evaluation Basics](chapter-02-llms-and-evaluation-basics/) | What is an agent made of? | ✍️ |
| | **Part II: Analyze** | | |
| 3 | [Error Analysis](chapter-03-error-analysis/) ⭐ | What exactly is going wrong? | 🐍 |
| 4 | [Collaborative Evaluation](chapter-04-collaborative-evaluation/) | Do we agree on what "good" means? | 🐍 |
| | **Part III: Measure** | | |
| 5 | [Automated Evaluators](chapter-05-automated-evaluators/) ⭐ | How do I measure it at scale, and trust the result? | 🐍 |
| 6 | [Multi-Turn Conversations](chapter-06-multi-turn-conversations/) | Why do long chats fall apart? | 🐍 |
| 7 | [Evaluating RAG](chapter-07-evaluating-rag/) | Is it the search or the answer? | 🐍 |
| 8 | [Tools and Complex Agents](chapter-08-tools-and-agents/) | Which step broke first? | 🐍 |
| | **Part IV: Production and Improvement** | | |
| 9 | [CI/CD for LLM Agents](chapter-09-ci-cd/) | How do I stop old bugs coming back? | 🐍 |
| 10 | [Interfaces for Human Review](chapter-10-human-review-interfaces/) | How do I make reading traces bearable? | 🖥️ |
| 11 | [Data Analysis for Traces](chapter-11-data-analysis-for-traces/) | Where should I look next? | 🐍 |
| 12 | [Improving LLM Agents](chapter-12-improving-llm-agents/) | What is the cheapest fix that works? | 🐍 |

⭐ the two chapters to study most deeply &nbsp;·&nbsp; ✍️ written exercise &nbsp;·&nbsp; 🐍 Python exercise &nbsp;·&nbsp; 🖥️ interactive page

## 🗂️ Inside each folder

```text
chapter-05-automated-evaluators/
├── README.md      the main ideas, a worked example, common mistakes and a quiz
├── practice.py    a small program to run, change and break (most chapters)
└── my-notes.md    an empty page for your own words
```

The notes use their own running example, a **clinic assistant** that books appointments. The book uses a real estate assistant. Seeing the same idea in two settings makes it easier to apply it to a third: yours.

Boxes marked 🔎 **Worth noticing** add a detail that goes a little beyond the chapter.

## 🚀 Start in 5 minutes

**1. Get your own copy.** Click **Fork** at the top of this page to keep your notes in your own account, then clone your fork:

```bash
git clone https://github.com/YOUR-USERNAME/evals-for-ai-engineers-study-guide.git
cd evals-for-ai-engineers-study-guide
```

**2. Run your first exercise.** You need Python 3.9 or newer. There is nothing to install, no API key and no cost.

```bash
python chapter-04-collaborative-evaluation/practice.py
```

You will see two people agree 90% of the time while their *real* agreement drops from good to almost nothing. Chapter 4 explains why.

**3. Open [Chapter 1](chapter-01-introduction/)** and begin.

## 🔁 How to study a chapter

```mermaid
flowchart LR
    A["Answer the<br/><b>Before you read</b><br/>questions"] --> B["Read the chapter<br/>in the <b>book</b>"]
    B --> C["Close it and write<br/><b>my-notes.md</b><br/>from memory"]
    C --> D["Compare with<br/>the <b>README</b>"]
    D --> E["Take the <b>quiz</b><br/>and do the <b>practice</b>"]
```

The third step feels uncomfortable, and it is the one that works. Pulling an idea out of your memory teaches you more than reading it twice.

Want a schedule? The [study plan](STUDY-PLAN.md) has a 6-week path, a weekend path and a group version.

## ✅ Track your progress

Tick these in your fork by changing `[ ]` to `[x]`.

- [ ] 1 · Introduction
- [ ] 2 · LLMs and Evaluation Basics
- [ ] 3 · Error Analysis
- [ ] 4 · Collaborative Evaluation
- [ ] 5 · Automated Evaluators
- [ ] 6 · Multi-Turn Conversations
- [ ] 7 · Evaluating RAG
- [ ] 8 · Tools and Complex Agents
- [ ] 9 · CI/CD for LLM Agents
- [ ] 10 · Interfaces for Human Review
- [ ] 11 · Data Analysis for Traces
- [ ] 12 · Improving LLM Agents
- [ ] 🏁 I did the whole loop once on a real project

## 🤝 Make it better

Found a mistake, or a clearer way to explain something? Open an issue or a pull request. Good contributions include:

- a correction, with the chapter and section name
- a new quiz question or exercise
- an example from a different kind of product

Please write in your own words, and do not add pages, figures or long passages from the book.

## 📄 About the book

- **Title:** Evals for AI Engineers: Systematically Measuring and Improving AI Applications
- **Authors:** Shreya Shankar and Hamel Husain
- **Publisher:** O'Reilly Media, first edition, October 2026
- **Book page:** [oreil.ly/evals-for-ai-eng](https://oreil.ly/evals-for-ai-eng)

This is an unofficial study guide. It is not affiliated with or endorsed by the authors or O'Reilly Media. The ideas belong to the authors; the explanations, examples and code here were written for this guide. The book itself is not included, so please support the authors by getting a legal copy. The cover image belongs to O'Reilly Media and is shown only to identify the book.

---

<p align="center">
  <b>Ready?</b> <a href="chapter-01-introduction/">Open Chapter 1 →</a><br>
  <sub>If this helps you, a ⭐ helps other readers find it.</sub>
</p>
