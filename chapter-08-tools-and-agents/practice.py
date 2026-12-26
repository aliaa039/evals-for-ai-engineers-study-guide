"""Chapter 8 practice: check a tool call, then find the hot spot.

Run:  python practice.py
"""

from collections import Counter
from datetime import date

TODAY = date(2030, 5, 6)  # fixed, so the results never change

# Every tool: its required arguments, and whether it changes the world.
TOOLS = {
    "opening_hours": {"args": {"day": date}, "writes": False},
    "book_visit": {"args": {"patient_id": str, "day": date}, "writes": True},
}


def check_call(name, args, confirmed=False):
    """Return a list of problems. An empty list means the call looks safe."""
    tool = TOOLS.get(name)
    if tool is None:
        return [f"select: there is no tool called '{name}'"]
    problems = []
    for field, kind in tool["args"].items():
        value = args.get(field)
        if value is None:
            problems.append(f"arguments: '{field}' is missing")
            continue
        if kind is date:
            try:
                value = date.fromisoformat(value)
            except (TypeError, ValueError):
                problems.append(f"arguments: '{field}' is not YYYY-MM-DD")
                continue
            if value < TODAY:  # valid format, wrong value
                problems.append(f"arguments: '{field}' is in the past")
        elif not isinstance(value, kind):
            problems.append(f"arguments: '{field}' should be {kind.__name__}")
    if tool["writes"] and not confirmed:
        problems.append("permission: this tool needs the user to confirm")
    return problems


STEPS = ["understand", "arguments", "execute", "use output"]

# For each failed run: (last step that worked, first step that failed)
FAILED_RUNS = (
    [("understand", "arguments")] * 4
    + [("arguments", "execute")] * 11
    + [("execute", "use output")] * 5
    + [("use output", "arguments")] * 3
)


def print_heatmap(runs):
    counts = Counter(runs)
    print(f"{'last good / failed':<20}" + "".join(f"{s:>12}" for s in STEPS[1:]))
    for start in STEPS:
        cells = "".join(f"{counts[(start, end)] or '.':>12}" for end in STEPS[1:])
        print(f"{start:<20}{cells}")
    (start, end), n = counts.most_common(1)[0]
    print(f"\nHot spot: {start} -> {end} ({n} of {len(runs)}). Read those traces first.")


if __name__ == "__main__":
    calls = [
        ("find_parking", {}, False),
        ("opening_hours", {"day": "next Monday"}, False),
        ("book_visit", {"patient_id": "p7", "day": "2030-05-01"}, True),
        ("book_visit", {"patient_id": "p7", "day": "2030-05-09"}, False),
        ("book_visit", {"patient_id": "p7", "day": "2030-05-09"}, True),
    ]
    for name, args, confirmed in calls:
        print(name, args, "confirmed" if confirmed else "")
        for problem in check_call(name, args, confirmed) or ["ok"]:
            print("   ", problem)

    print()
    print_heatmap(FAILED_RUNS)

    # YOUR TURN
    # 1. Arguments the tool does not know are ignored today. Report them.
    # 2. Which stage can this checker never test, and what would you use instead?
    # 3. Suppose the 11 is fixed. Which cell do you investigate next?
