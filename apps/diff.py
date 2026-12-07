import argparse
from pathlib import Path

from algorithms.lcs import lcs_hirschberg


def diff_lines(before: list[str], after: list[str]):
    common = lcs_hirschberg(before, after)
    i = j = 0
    for line in common:
        while before[i] != line:
            yield "-", before[i]
            i += 1
        while after[j] != line:
            yield "+", after[j]
            j += 1
        yield " ", line
        i += 1
        j += 1

    for index in range(i, len(before)):
        yield "-", before[index]
    for index in range(j, len(after)):
        yield "+", after[index]


def main():
    parser = argparse.ArgumentParser(description="Compare two UTF-8 text files line by line using LCS.")
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        with args.before.open(encoding="utf-8") as stream:
            before = stream.readlines()
        with args.after.open(encoding="utf-8") as stream:
            after = stream.readlines()
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))

    for marker, line in diff_lines(before, after):
        print(marker + " " + line.rstrip("\n"))
        if not line.endswith("\n"):
            print(r"\ No newline at end of file")


if __name__ == "__main__":
    main()
