import random
from algorithms.lcs import lcs_brute_force, lcs_top_down, lcs_bottom_up, lcs_space_optimized, lcs_trace
from algorithms.edit_distance import ed_brute_force, ed_top_down, ed_bottom_up, ed_space_optimized

LCS_ALGORITHMS = {
    "brute_force": lcs_brute_force,
    "top_down": lcs_top_down,
    "bottom_up": lcs_bottom_up,
    "space_optimized": lcs_space_optimized,
}

ED_ALGORITHMS = {
    "brute_force": ed_brute_force,
    "top_down": ed_top_down,
    "bottom_up": ed_bottom_up,
    "space_optimized": ed_space_optimized,
}

def check_case(x: str, y: str, expected_lcs: int, expected_ed: int):
    for name, fn in LCS_ALGORITHMS.items():
        actual = fn(x, y)
        assert actual == expected_lcs, f"LCS/{name}: x={x!r}, y={y!r}, nhận {actual}, cần {expected_lcs}"
    for name, fn in ED_ALGORITHMS.items():
        actual = fn(x, y)
        assert actual == expected_ed, f"ED/{name}: x={x!r}, y={y!r}, nhận {actual}, cần {expected_ed}"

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

if __name__ == "__main__":
    main()
