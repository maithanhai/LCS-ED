from functools import partial

from algorithms.edit_distance import (
    ed_bottom_up,
    ed_brute_force,
    ed_edit_script,
    ed_space_optimized,
    ed_top_down,
)
from algorithms.lcs import (
    lcs_bottom_up,
    lcs_brute_force,
    lcs_hirschberg,
    lcs_sequence,
    lcs_space_optimized,
    lcs_top_down,
)

LCS_ALGORITHMS = {
    "brute_force": lcs_brute_force,
    "top_down": lcs_top_down,
    "bottom_up": lcs_bottom_up,
    "space_optimized": lcs_space_optimized,
    "hirschberg": lcs_hirschberg,
}

ALL_ALGORITHMS = {
    "lcs": {**LCS_ALGORITHMS, "hirschberg": partial(lcs_hirschberg, length_only=True)},
    "ed": {
        "brute_force": ed_brute_force,
        "top_down": ed_top_down,
        "bottom_up": ed_bottom_up,
        "space_optimized": ed_space_optimized,
    },
}


if __name__ == "__main__":
    x, y = "abcde", "ace"
    print(f"{x!r} -> {y!r}")
    for name, algorithm in LCS_ALGORITHMS.items():
        sequence = lcs_sequence(x, y, algorithm)
        print(f"lcs/{name}: {len(sequence)}, {sequence!r}")
    for name, algorithm in ALL_ALGORITHMS["ed"].items():
        print(f"ed/{name}: {algorithm(x, y)}, {ed_edit_script(x, y, algorithm)}")
