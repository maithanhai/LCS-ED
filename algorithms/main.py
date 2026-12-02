from algorithms.lcs import lcs_bottom_up,lcs_top_down,lcs_brute_force
from algorithms.edit_distance import ed_bottom_up,ed_brute_force,ed_space_optimized,ed_top_down
if __name__ == "__main__":
    text1 = "abcde"
    text2 = "ace"

    print("lcs_bottom_up:",lcs_bottom_up(text1, text2))
    print("lcs_top_down:",lcs_top_down(text1, text2))
    print("lcs_brute_force:",lcs_brute_force(text1, text2))

    print("ed_brute_force(text1,text2): ",ed_brute_force(text1,text2))
    print("ed_top_down(text1,text2): ",ed_top_down(text1,text2))
    print("Edit Distance (bottom-up):", ed_bottom_up(text1, text2))