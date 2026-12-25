#!/usr/bin/env python3
"""readtm: minutes needed to finish a book."""
import sys
from math import ceil


def calc(a, b, c):
    """Arguments: pages, words_per_page, words_per_minute."""
    return round(a*b/c)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: readtm.py pages words_per_page words_per_minute")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "minutes")
