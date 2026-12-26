"""Chapter 12 practice: when can the cheap model answer alone?

Run:  python practice.py
"""

import random

CHEAP, EXPENSIVE = 1.0, 20.0  # cost per question, in any unit


def make_examples(n, seed):
    """Fake results: (cheap model's confidence, does it match the big model?)"""
    rng = random.Random(seed)
    examples = []
    for _ in range(n):
        confidence = rng.randint(50, 100) / 100
        # Overconfident on purpose: it is right less often than it claims.
        examples.append((confidence, rng.random() < confidence ** 1.5))
    return examples


def agreement(examples, threshold):
    """(agreement, share kept) for answers at or above the threshold."""
    kept = [match for confidence, match in examples if confidence >= threshold]
    if not kept:
        return None, 0.0
    return sum(kept) / len(kept), len(kept) / len(examples)


def find_threshold(examples, target):
    """Lowest confidence where kept answers still agree often enough."""
    for threshold in sorted({confidence for confidence, _ in examples}):
        if agreement(examples, threshold)[0] >= target:
            return threshold
    return None  # no safe threshold: send everything to the big model


def cost_per_question(share_kept):
    # Every question pays for the cheap model. The rest pay for both.
    return CHEAP + (1 - share_kept) * EXPENSIVE


if __name__ == "__main__":
    tuning, fresh = make_examples(1000, seed=1), make_examples(1000, seed=2)
    print(f"Always using the big model costs {EXPENSIVE:.2f} per question\n")
    print("target  threshold  agreement (tuning)  agreement (fresh)  kept   cost")
    for target in (0.80, 0.85, 0.90, 0.999):
        threshold = find_threshold(tuning, target)
        if threshold is None:
            print(f"{target:6.1%}  none found, so send everything to the big model")
            continue
        tuned, _ = agreement(tuning, threshold)
        actual, kept = agreement(fresh, threshold)
        shown = "n/a" if actual is None else f"{actual:.1%}"
        print(f"{target:6.1%}  {threshold:9.2f}  {tuned:18.1%}  {shown:>17}  {kept:4.0%}  {cost_per_question(kept):5.2f}")

    # YOUR TURN
    # 1. Set CHEAP = 10. For which targets is the cascade still worth it?
    # 2. Compare the two agreement columns. Which one would you report, and why?
    # 3. Replace make_examples with results from two real models.
