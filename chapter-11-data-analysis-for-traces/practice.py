"""Chapter 11 practice: outliers, and a cause that is not a cause.

Run:  python practice.py
"""

from statistics import quantiles

SECONDS = [3, 4, 4, 5, 5, 5, 6, 6, 7, 7, 8, 41]

# (difficulty, many tool calls?, number of traces, number that failed)
GROUPS = [
    ("easy", False, 80, 8),
    ("easy", True, 20, 2),
    ("hard", False, 20, 10),
    ("hard", True, 80, 40),
]


def outliers(values):
    """Values more than 1.5 x IQR outside the middle half."""
    q1, _, q3 = quantiles(values, n=4)
    margin = 1.5 * (q3 - q1)
    return [v for v in values if v < q1 - margin or v > q3 + margin]


def failure_rate(groups, many_tools, difficulty=None):
    rows = [g for g in groups if g[1] == many_tools and difficulty in (None, g[0])]
    return sum(g[3] for g in rows) / sum(g[2] for g in rows)


if __name__ == "__main__":
    print("Slow replies worth reading:", outliers(SECONDS), "seconds\n")

    print("Failure rate        few tools   many tools")
    for name, difficulty in [("all traces", None), ("only easy", "easy"), ("only hard", "hard")]:
        few = failure_rate(GROUPS, False, difficulty)
        many = failure_rate(GROUPS, True, difficulty)
        print(f"  {name:<16}{few:>10.0%}{many:>13.0%}")

    print("\nOverall, many tool calls look harmful. Within each difficulty the")
    print("difference is gone: hard questions fail more AND need more tools.")

    # YOUR TURN
    # 1. Change the numbers so that tool calls really do matter.
    # 2. Add a second slow value (39) to SECONDS. Are both still found?
    # 3. Name one hidden factor that could mislead you in your own data.
