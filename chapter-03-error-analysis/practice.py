"""Chapter 3 practice: dimensions -> tuples, then labels -> counts.

Run:  python practice.py
"""

import random
from collections import Counter
from itertools import product

DIMENSIONS = {
    "task": ["book", "cancel", "insurance question"],
    "patient": ["new patient", "parent of a child", "elderly patient"],
    "situation": ["clear", "unclear", "out of scope"],
}

# One row per trace: the open code, plus the failure modes it was given.
LABELLED_TRACES = [
    ("t01", "ignored 'morning', offered 5pm", {"ignored constraint"}),
    ("t02", "said booked, no booking call made", {"false confirmation"}),
    ("t03", "fine", set()),
    ("t04", "offered a day the patient ruled out", {"ignored constraint"}),
    ("t05", "wrong doctor and confirmed anyway", {"ignored constraint", "false confirmation"}),
    ("t06", "fine", set()),
    ("t07", "full schedule for a yes/no question", {"answer buried"}),
    ("t08", "fine", set()),
]


def sample_tuples(dimensions, n, seed=0):
    """Pick n different combinations, so no two test queries start the same."""
    combos = list(product(*dimensions.values()))
    if n > len(combos):
        raise ValueError(f"only {len(combos)} combinations exist")
    return random.Random(seed).sample(combos, n)


def prevalence(traces):
    """Share of traces showing each failure mode, most common first."""
    counts = Counter(mode for _, _, modes in traces for mode in modes)
    return [(mode, count / len(traces)) for mode, count in counts.most_common()]


if __name__ == "__main__":
    print("Write one realistic question for each combination:\n")
    for combo in sample_tuples(DIMENSIONS, 6):
        print("  -", " | ".join(combo))

    print("\nHow common is each failure mode?\n")
    for mode, share in prevalence(LABELLED_TRACES):
        print(f"  {mode:<20} {share:6.1%}  {'#' * round(share * 40)}")

    # YOUR TURN
    # 1. Add a fourth dimension. How many combinations exist now?
    # 2. Replace LABELLED_TRACES with traces you read yourself.
    # 3. The percentages can add up to more than the share of failing traces. Why?
