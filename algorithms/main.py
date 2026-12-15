from algorithms.lcs import lcs_brute_force, lcs_top_down, lcs_bottom_up, lcs_space_optimized
from algorithms.edit_distance import ed_brute_force, ed_top_down, ed_bottom_up, ed_space_optimized

if __name__ == "__main__":
    text1, text2 = "ab", "ac"
    print(
        "LCS:",
        lcs_brute_force(text1, text2),
        lcs_top_down(text1, text2),
        lcs_bottom_up(text1, text2),
        lcs_space_optimized(text1, text2),
    )
    print(
        "ED :",
        ed_brute_force(text1, text2),
        ed_top_down(text1, text2),
        ed_bottom_up(text1, text2),
        ed_space_optimized(text1, text2),
    )

