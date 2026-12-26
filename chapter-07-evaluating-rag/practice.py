"""Chapter 7 practice: retrieval metrics, and who is to blame.

Run:  python practice.py
"""

from collections import Counter
from math import log2


def recall_at_k(ranked, relevant, k):
    return len(set(ranked[:k]) & set(relevant)) / len(relevant)


def precision_at_k(ranked, relevant, k):
    return len(set(ranked[:k]) & set(relevant)) / k


def reciprocal_rank(ranked, relevant, k):
    """MRR is the average of this value over all your questions."""
    for position, doc in enumerate(ranked[:k], start=1):
        if doc in relevant:
            return 1 / position
    return 0.0


def dcg(grades):
    return sum(g / log2(rank + 1) for rank, g in enumerate(grades, start=1))


def ndcg_at_k(ranked, grades, k, ideal_from="retrieved"):
    """grades = {doc: usefulness}. Documents that are missing count as 0.

    ideal_from="retrieved": best order of the documents we returned.
    ideal_from="all":       best order of every graded document that exists.
    """
    got = [grades.get(doc, 0) for doc in ranked[:k]]
    pool = got if ideal_from == "retrieved" else list(grades.values())
    ideal = dcg(sorted(pool, reverse=True)[:k])
    return dcg(got) / ideal if ideal else 0.0


def blame(found_document, answer_correct):
    if found_document:
        return "working" if answer_correct else "fix generation"
    return "lucky, do not trust" if answer_correct else "fix retrieval"


if __name__ == "__main__":
    ranked = ["hours", "parking", "menu", "holidays"]
    grades = {"hours": 1, "parking": 3, "holidays": 2, "access map": 3}
    relevant = {doc for doc, grade in grades.items() if grade >= 2}

    print("Ranked results:", ranked)
    print("Relevant documents:", sorted(relevant), "\n")
    print(f"Recall@4:     {recall_at_k(ranked, relevant, 4):.2f}")
    print(f"Precision@4:  {precision_at_k(ranked, relevant, 4):.2f}")
    print(f"First hit:    {reciprocal_rank(ranked, relevant, 4):.2f}")
    print(f"NDCG@4, ideal from retrieved documents: {ndcg_at_k(ranked, grades, 4):.2f}")
    print(f"NDCG@4, ideal from all documents:       {ndcg_at_k(ranked, grades, 4, 'all'):.2f}")
    print("The second one is lower because 'access map' was never found.\n")

    # (was the right document found?, was the answer correct?)
    results = [(True, True)] * 11 + [(True, False)] * 5 + [(False, False)] * 3 + [(False, True)]
    print("Who is to blame, over 20 questions?")
    for verdict, count in Counter(blame(*r) for r in results).most_common():
        print(f"  {verdict:<20} {count}")

    # YOUR TURN
    # 1. Move "parking" to first place. Which metrics change and which do not?
    # 2. In the 20 questions above, what would you work on first?
    # 3. Use your own 15 questions and compute the average reciprocal rank.
