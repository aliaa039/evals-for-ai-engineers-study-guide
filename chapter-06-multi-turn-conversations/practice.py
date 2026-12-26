"""Chapter 6 practice: success by length, and how easily chats break.

Run:  python practice.py
"""

from statistics import median

# (number of turns, did the user reach their goal?)
SESSIONS = [
    (2, True), (3, True), (3, True), (4, True), (4, False),
    (5, True), (6, True), (7, False), (8, True), (9, False),
    (10, False), (11, True), (12, False), (14, False), (15, False),
]

# For each passing chat: did it survive change 1, change 2, change 3, ...?
PERTURBATIONS = {
    "book a check-up": [True, True, False],
    "cancel a visit": [True, True, True, True],
    "change the doctor": [False],
    "ask about parking": [True, False],
}

BUCKETS = [("2-4 turns", 2, 4), ("5-9 turns", 5, 9), ("10+ turns", 10, float("inf"))]


def success_by_length(sessions):
    rows = []
    for name, low, high in BUCKETS:
        outcomes = [ok for turns, ok in sessions if low <= turns <= high]
        rate = sum(outcomes) / len(outcomes) if outcomes else None
        rows.append((name, len(outcomes), rate))
    return rows


def changes_to_break(survived):
    """Which change broke it? If none did, count one past the last tried."""
    for number, ok in enumerate(survived, start=1):
        if not ok:
            return number
    return len(survived) + 1


if __name__ == "__main__":
    overall = sum(ok for _, ok in SESSIONS) / len(SESSIONS)
    print(f"Overall success: {overall:.0%}  <- hides the pattern below\n")
    for name, count, rate in success_by_length(SESSIONS):
        shown = "no data" if rate is None else f"{rate:.0%}"
        print(f"  {name:<10} {count:>2} chats  {shown}")

    print("\nChanges needed to break each chat:")
    scores = {name: changes_to_break(s) for name, s in PERTURBATIONS.items()}
    for name, score in scores.items():
        print(f"  {name:<20} {score}")
    print(f"Brittleness score (median, higher is better): {median(scores.values())}")

    # YOUR TURN
    # 1. "cancel a visit" never broke. Why is its score only a lower limit?
    # 2. Each bucket has only 5 chats. How sure can you be of these rates?
    # 3. Write three perturbations for a chat from your own product.
