"""Chapter 4 practice: why percent agreement is not enough.

Run:  python practice.py
"""


def kappa_from_table(both_pass, only_a_pass, only_b_pass, both_fail):
    """Return (observed agreement, chance agreement, Cohen's Kappa)."""
    n = both_pass + only_a_pass + only_b_pass + both_fail
    if n == 0:
        raise ValueError("the table is empty")
    observed = (both_pass + both_fail) / n
    a_pass = (both_pass + only_a_pass) / n
    b_pass = (both_pass + only_b_pass) / n
    chance = a_pass * b_pass + (1 - a_pass) * (1 - b_pass)
    if chance == 1:
        raise ValueError("Kappa is undefined: everyone used a single label")
    return observed, chance, (observed - chance) / (1 - chance)


if __name__ == "__main__":
    observed, chance, kappa = kappa_from_table(70, 8, 12, 10)
    print("The two nurses from the notes")
    print(f"  agreement {observed:.0%}, by chance {chance:.1%}, kappa {kappa:.2f}\n")

    print("Same 90% agreement, but passes become more common:")
    print("  both pass  both fail   kappa")
    for both_pass in (45, 60, 75, 85, 89):
        _, _, k = kappa_from_table(both_pass, 5, 5, 90 - both_pass)
        print(f"  {both_pass:>9}  {90 - both_pass:>9}  {k:6.2f}")

    # YOUR TURN
    # 1. Explain in one sentence why the last column falls.
    # 2. Find a table with 80% agreement and a NEGATIVE kappa.
    # 3. Label 20 real replies with a friend and put your counts in.
