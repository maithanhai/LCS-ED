from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "tests" / "generated"
RESULTS_DIR = ROOT / "results"

SMALL_SIZES=[1,2,3,4,5,6,7,8]
LARGE_SIZES=[12,16,24,32,48,64,128,256]

ALPHABET='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
KINDS=['random','identical','disjoint']
TESTS_PER_KIND = 5
REPEATS = 5
SEED = 42
RECURSION_LIMIT = 2000
