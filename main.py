"""First-to-Pass Even-Square Sum (make.fun program/v1, Python 3.13).

Reads the single input file in MAKEFUN_INPUT_DIR (fallback /input),
whose line holds space-separated decimal integers, and writes the
sum of the squares of the even integers to the matching .out file
in MAKEFUN_OUTPUT_DIR (fallback /output).

Parity is read from each token's last byte (ASCII digit codes have
the same parity as the digit), so odd integers -- even 1,000-digit
ones -- are never parsed. Even integers go through Python's exact
big integers, so squares and the sum stay exact far past 64 bits.
Splitting on any whitespace also accepts extra spaces, tabs, line
breaks, or a missing final newline; empty input sums to 0.
"""

import os
import sys

os.umask(0o22)
try:
    sys.set_int_max_str_digits(0)
except (AttributeError, ValueError):
    pass


def main():
    input_dir = os.getenv("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(os.listdir(input_dir))
    name = next((n for n in names if n.endswith(".in")), names[0])
    with open(os.path.join(input_dir, name), "rb") as fh:
        data = fh.read()
    total = 0
    parse = int  # local binding: up to 500k tokens on the large cases
    for token in data.split():
        if token[-1] & 1 == 0:  # last digit even -> integer even
            value = parse(token)
            total += value * value
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(output_dir, out_name), "w") as fh:
        fh.write(str(total) + "\n")


if __name__ == "__main__":
    main()
