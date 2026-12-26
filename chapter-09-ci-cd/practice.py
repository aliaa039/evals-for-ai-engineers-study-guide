"""Chapter 9 practice: a tiny CI gate, a leak check and a guardrail.

Run:  python practice.py
"""

import re

PROMPT = """You are a clinic assistant.
Example: "Do you open on Friday?" -> "Yes, from 9 to 1."
Always ask before you cancel a visit."""


def fake_agent(message):
    """Stands in for a real LLM call, so this runs free and offline."""
    if "cancel" in message.lower():
        return "Done, your visit is cancelled."  # a bug on purpose
    return "Yes, we are open from 9 to 1 on Friday."


# Each golden case protects one behaviour.
GOLDEN = [
    {
        "protects": "gives Friday hours",
        "input": "Do you open on Friday?",
        "check": lambda reply: "9 to 1" in reply,
    },
    {
        "protects": "asks before cancelling",
        "input": "Please cancel my visit tomorrow",
        "check": lambda reply: "?" in reply,
    },
]


def run_ci(agent, golden):
    """Return the behaviours that broke. An empty list means safe to merge."""
    return [case["protects"] for case in golden if not case["check"](agent(case["input"]))]


def leaked(golden, prompt):
    """Golden inputs that also appear in the prompt."""
    return [case["input"] for case in golden if case["input"].lower() in prompt.lower()]


LONG_NUMBER = re.compile(r"\b\d{9,}\b")


def blocks(text):
    """Guardrail: stop replies that seem to contain an ID or card number."""
    return bool(LONG_NUMBER.search(text))


if __name__ == "__main__":
    broken = run_ci(fake_agent, GOLDEN)
    print("CI:", "PASS" if not broken else f"FAIL, broken: {broken}")
    print("Leaked golden cases:", leaked(GOLDEN, PROMPT) or "none")

    good_replies = [
        "We open at 9.",
        "Your visit is on 9 May at 10:00.",
        "Call us on 0123456789.",
        "Parking is free.",
    ]
    false_alarms = [reply for reply in good_replies if blocks(reply)]
    rate = len(false_alarms) / len(good_replies)
    print(f"Guardrail blocked {rate:.0%} of good replies: {false_alarms}")

    # YOUR TURN
    # 1. Fix fake_agent so that CI passes.
    # 2. One golden case is leaked. Fix it without deleting the case.
    # 3. The guardrail blocks the clinic's own phone number. Improve it, then
    #    check that it still stops "Patient ID 29805121234567".
