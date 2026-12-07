import random
from itertools import product
from math import comb

from algorithms.edit_distance import ed_bottom_up, ed_edit_script
from algorithms.lcs import lcs_bottom_up, lcs_sequence
from algorithms.main import ALL_ALGORITHMS, LCS_ALGORITHMS
from apps.diff import diff_lines
from scripts.benchmark import count_comparisons


def check_case(x: str, y: str, expected_lcs: int, expected_ed: int):
    for name, fn in ALL_ALGORITHMS["lcs"].items():
        actual = fn(x, y)
        assert actual == expected_lcs, f"LCS/{name}: x={x!r}, y={y!r}, nhận {actual}, cần {expected_lcs}"
    for name, fn in ALL_ALGORITHMS["ed"].items():
        actual = fn(x, y)
        assert actual == expected_ed, f"ED/{name}: x={x!r}, y={y!r}, nhận {actual}, cần {expected_ed}"

    for name, fn in LCS_ALGORITHMS.items():
        sequence = lcs_sequence(x, y, fn)
        assert len(sequence) == expected_lcs, (name, x, y, sequence)
        for text in (x, y):
            remaining = iter(text)
            assert all(char in remaining for char in sequence), (name, text, sequence)

    for name, fn in ALL_ALGORITHMS["ed"].items():
        steps = ed_edit_script(x, y, fn)
        assert "".join(src for _, src, _ in steps) == x, (name, x, y, steps)
        assert "".join(dst for _, _, dst in steps) == y, (name, x, y, steps)
        assert sum(op != "keep" for op, _, _ in steps) == expected_ed, (name, x, y, steps)
        for op, src, dst in steps:
            assert op in {"keep", "replace", "delete", "insert"}, (name, op)
            assert len(src) == (op != "insert"), (name, op, src)
            assert len(dst) == (op != "delete"), (name, op, dst)
            if op in {"keep", "replace"}:
                assert (src == dst) == (op == "keep"), (name, op, src, dst)


def check_comparison_counter():
    for problem, algorithms in ALL_ALGORITHMS.items():
        for name, fn in algorithms.items():
            answer, count = count_comparisons(fn, "AAAA", "BBBB")
            assert answer == (0 if problem == "lcs" else 4), (problem, name)
            if name == "brute_force":
                expected = comb(8, 4) - 1 if problem == "lcs" else 160
                assert count == expected, (problem, name, count)
            else:
                assert count == 16, (problem, name, count)


def check_line_diff():
    before = ["same\n", "old\n", "tail"]
    after = ["same\n", "new\n", "tail"]
    assert list(diff_lines(before, after)) == [
        (" ", "same\n"), ("-", "old\n"), ("+", "new\n"), (" ", "tail"),
    ]
    assert list(diff_lines([], after)) == [("+", line) for line in after]
    assert list(diff_lines(before, [])) == [("-", line) for line in before]


def main():
    known_tests = [
        ("", "", 0, 0),
        ("", "ABC", 0, 3),
        ("ABC", "", 0, 3),
        ("ABC", "ABC", 3, 0),
        ("ABC", "AC", 2, 1),
        ("AAA", "BBB", 0, 3),
        ("AAAA", "AA", 2, 2),
        ("A", "AB", 1, 1),
        ("AB", "A", 1, 1),
        ("abcde", "ace", 3, 2),
        ("abcdef", "acef", 4, 2),
        ("kitten", "sitting", 4, 3),
        ("A", "B" * 64 + "A", 1, 64),
        ("B" * 64 + "A", "A", 1, 64),
    ]
    for case in known_tests:
        check_case(*case)
    print(f"PASS: {len(known_tests)} test biết đáp án.")

    rng = random.Random(42)
    for _ in range(100):
        x = "".join(rng.choice("ABCD") for _ in range(rng.randint(0, 6)))
        y = "".join(rng.choice("ABCD") for _ in range(rng.randint(0, 6)))
        check_case(x, y, lcs_bottom_up(x, y), ed_bottom_up(x, y))
    print("PASS: 100 test ngẫu nhiên.")

    strings = ["".join(chars) for length in range(5) for chars in product("AB", repeat=length)]
    for x, y in product(strings, repeat=2):
        check_case(x, y, lcs_bottom_up(x, y), ed_bottom_up(x, y))
    print(f"PASS: {len(strings) ** 2} binary string pairs.")

    check_comparison_counter()
    check_line_diff()
    print("PASS: comparison counter and line diff.")


if __name__ == "__main__":
    main()
