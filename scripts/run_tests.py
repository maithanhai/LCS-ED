import random

from algorithms.lcs import *
from algorithms.edit_distance import *

LCS_ALGORITHMS = {
    "brute_force": lcs_brute_force,
    "top_down": lcs_top_down,
    "bottom_up": lcs_bottom_up,
}

ED_ALGORITHMS = {
    "brute_force": ed_brute_force,
    "top_down": ed_top_down,
    "bottom_up": ed_bottom_up,
}

def check_case(x, y, expected_lcs, expected_ed):
    for name, function in LCS_ALGORITHMS.items():
        actual = function(x, y)

        if actual != expected_lcs:
            raise AssertionError(
                f"LCS/{name}: "
                f"x={x!r}, y={y!r}, "
                f"nhận {actual}, cần {expected_lcs}"
            )

    for name, function in ED_ALGORITHMS.items():
        actual = function(x, y)

        if actual != expected_ed:
            raise AssertionError(
                f"ED/{name}: "
                f"x={x!r}, y={y!r}, "
                f"nhận {actual}, cần {expected_ed}"
            )

def main():
    # Mỗi phần tử: X, Y, đáp án LCS, đáp án ED.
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
    ]

    for x, y, expected_lcs, expected_ed in known_tests:
        check_case(x, y, expected_lcs, expected_ed)

    print(f"PASS: {len(known_tests)} test biết đáp án.")
    rng = random.Random(42)
    number_of_tests = 100

    for i in range(number_of_tests):
        m = rng.randint(0, 6)
        n = rng.randint(0, 6)

        x_characters = []
        for j in range(m):
            x_characters.append(rng.choice("ABCD"))
        x = "".join(x_characters)

        y_characters = []
        for j in range(n):
            y_characters.append(rng.choice("ABCD"))
        y = "".join(y_characters)

        # Dùng bản bảng làm mốc đối chiếu sau khi qua test biết đáp án.
        expected_lcs = lcs_bottom_up(x, y)
        expected_ed = ed_bottom_up(x, y)

        check_case(x, y, expected_lcs, expected_ed)

    print(f"PASS: {number_of_tests} test ngẫu nhiên.")
if __name__ == "__main__":
    main()