"""One honest line from a wallet, the morning after payday.

The joke is in the accounting: yesterday this wallet was a savings
account with plans, and by nine the next morning three named tenants
had moved out — the rent, a brother's loan that was only ever meant
to last "until Friday", and forty-two dollars of game skin. What
stays behind is the real punchline: loyalty points nobody can spend
and a coupon that expired months ago. Rich, technically.
"""

import os

LINE = (
    "Yesterday I was his savings account; by 9 a.m. rent, his brother's "
    "'until Friday' loan and a $42 game skin had moved out — now I'm rich "
    "in loyalty points and a coupon that expired in June."
)


def main() -> None:
    # The gate reads exactly one file, so write exactly one line to it.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, gate limit is 200)")


if __name__ == "__main__":
    main()
