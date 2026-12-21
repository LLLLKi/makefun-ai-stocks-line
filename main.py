"""One line, one call: AI stocks vs Bitcoin over the next 12 months.

Entry for the make.fun bounty "AI Stocks or Bitcoin: One Line, One Year Out".
The program prints a single sentence (at most 180 characters) that commits
to a side and says why.
"""


def verdict() -> str:
    """Return the one-line call, with the reasoning baked in."""
    # The call: cash flows that compound beat an asset whose only
    # exit strategy is finding the next buyer at a higher price.
    return (
        "AI stocks win the next year: their earnings compound every "
        "quarter, while Bitcoin still needs a greater fool to make payroll."
    )


if __name__ == "__main__":
    print(verdict())
