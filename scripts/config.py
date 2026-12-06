SMALL_SIZES=[1,2,3,4,5,6,7,8]
LARGE_SIZES=[16,32,64,128,192,256,384,512]

ALPHABET='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
KINDS=['random','identical','disjoint']
TESTS_PER_KIND=5
REPEATS=5
SEED=42

BENCHMARK_PROBLEMS = ["lcs", "ed"]
BENCHMARK_REGIMES = ["small", "large"]
SMALL_ALGORITHMS = ["brute_force", "top_down", "bottom_up",'space_optimized']
LARGE_ALGORITHMS = ["top_down", "bottom_up",'space_optimized']
RECURSION_LIMIT = 5000
MEASURE_MEMORY = True
