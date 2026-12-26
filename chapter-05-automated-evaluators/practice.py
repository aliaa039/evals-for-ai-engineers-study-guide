"""Chapter 5 practice: how far can you trust your judge's score?

Run:  python practice.py
Labels are booleans: True = Pass, False = Fail.
"""

import random


def judge_rates(pairs):
    """pairs = [(human, judge), ...]. Returns (TPR, TNR)."""
    on_pass = [judge for human, judge in pairs if human]
    on_fail = [judge for human, judge in pairs if not human]
    if not on_pass or not on_fail:
        raise ValueError("you need both Pass and Fail examples")
    return sum(on_pass) / len(on_pass), on_fail.count(False) / len(on_fail)


def corrected_rate(p_obs, tpr, tnr):
    """Rogan-Gladen correction, kept between 0 and 1."""
    power = tpr + tnr - 1
    if power < 0.05:
        raise ValueError("this judge is close to guessing")
    return min(1.0, max(0.0, (p_obs + tnr - 1) / power))


def interval(pairs, p_obs, batch_size=None, rounds=4000, seed=0):
    """95% bootstrap interval.

    Leave batch_size empty to treat p_obs as exact. Give the number of new
    traces to include the uncertainty in p_obs as well.
    """
    rng = random.Random(seed)
    results = []
    for _ in range(rounds):
        resample = rng.choices(pairs, k=len(pairs))
        p = p_obs
        if batch_size:
            p = sum(rng.random() < p_obs for _ in range(batch_size)) / batch_size
        try:
            results.append(corrected_rate(p, *judge_rates(resample)))
        except ValueError:
            continue  # this resample had one class only, or a useless judge
    if not results:
        raise ValueError("no usable resamples")
    results.sort()
    return results[int(0.025 * len(results))], results[int(0.975 * len(results)) - 1]


def make_test_set(n_pass, n_fail, tpr, tnr):
    """Build a test set on which the judge has exactly these rates."""
    hits, rejections = round(n_pass * tpr), round(n_fail * tnr)
    return (
        [(True, True)] * hits
        + [(True, False)] * (n_pass - hits)
        + [(False, False)] * rejections
        + [(False, True)] * (n_fail - rejections)
    )


if __name__ == "__main__":
    p_obs = 0.75
    test_set = make_test_set(50, 50, tpr=0.90, tnr=0.80)
    tpr, tnr = judge_rates(test_set)
    print(f"Judge: TPR {tpr:.0%}, TNR {tnr:.0%}")
    print(f"Raw pass rate:       {p_obs:.1%}")
    print(f"Corrected pass rate: {corrected_rate(p_obs, tpr, tnr):.1%}\n")

    low, high = interval(test_set, p_obs)
    print(f"95% interval, pass rate treated as exact: {low:.1%} to {high:.1%}")
    low, high = interval(test_set, p_obs, batch_size=100)
    print(f"95% interval, from only 100 new traces:   {low:.1%} to {high:.1%}\n")

    print("More labels give a narrower interval:")
    for n in (25, 50, 100, 200):
        low, high = interval(make_test_set(n, n, 0.90, 0.80), p_obs)
        print(f"  {n:>3} Pass + {n:>3} Fail -> {low:.1%} to {high:.1%}")

    # YOUR TURN
    # 1. Set tpr=0.55, tnr=0.50. What happens, and why is that the right answer?
    # 2. Which narrows the interval more here: TPR 0.90 -> 0.98 or TNR 0.80 -> 0.88?
    # 3. Replace make_test_set(...) with your own human and judge labels.
