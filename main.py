"""One honest line from a wallet, the morning after payday.

The joke is in the accounting: yesterday this wallet was a savings
account with plans, and by nine the next morning three named tenants
had moved out — the rent, a brother's loan that was only ever meant
to last "until Friday", and forty-two dollars of game skin. What
stays behind is the real punchline: loyalty points nobody can spend
and a coupon that expired months ago. Rich, technically.
"""

import os

# The line is built in three beats so each part of the joke stays
# readable on its own: the proud yesterday, the three tenants who
# moved out by nine, and the technically-rich remainder.
YESTERDAY = "Yesterday I was his savings account"
MOVED_OUT = (
    "by 9 a.m. rent, his brother's 'until Friday' loan "
    "and a $42 game skin had moved out"
)
REMAINDER = (
    "now I'm rich in loyalty points "
    "and a coupon that expired in June."
)

LINE = f"{YESTERDAY}; {MOVED_OUT} — {REMAINDER}"


GATE_LIMIT = 200


def validate(line: str) -> None:
    """Fail loudly instead of shipping a line the gate would reject."""
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > GATE_LIMIT:
        raise ValueError(
            f"entry is {len(line)} characters, gate limit is {GATE_LIMIT}"
        )


def main() -> None:
    validate(LINE)
    # The gate reads exactly one file, so write exactly one line to it.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, gate limit is {GATE_LIMIT})")


if __name__ == "__main__":
    main()
