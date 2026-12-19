#!/usr/bin/env python3
"""Print a one-line excuse for missing a meeting."""


def excuse() -> str:
    # Eighteen words, inside the twenty-word limit.
    line = (
        "Sorry I missed it: my calendar and I are in a "
        "trial separation, and it kept the meeting."
    )
    return line


if __name__ == "__main__":
    print(excuse())
