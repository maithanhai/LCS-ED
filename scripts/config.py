SMALL_SIZES=[2,4,6,8]
LARGE_SIZES=[16,32,64,128]

ALPHABET='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
KINDS=['random','identical','disjoint']
TESTS_PER_KIND=5
REPEATS=5
SEED=42

BENCHMARK_PROBLEMS = ["lcs", "ed"]
BENCHMARK_REGIMES = ["small", "large"]
SMALL_ALGORITHMS = ["brute_force", "top_down", "bottom_up"]
LARGE_ALGORITHMS = ["top_down", "bottom_up"]
RECURSION_LIMIT = 5000
MEASURE_MEMORY = True
