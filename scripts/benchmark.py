import platform
import sys
import time
import tracemalloc
from pathlib import Path
import pandas as pd

from algorithms.lcs import lcs_brute_force, lcs_top_down, lcs_bottom_up, lcs_space_optimized
from algorithms.edit_distance import ed_brute_force, ed_top_down, ed_bottom_up, ed_space_optimized
from scripts.config import (
    BENCHMARK_PROBLEMS,
    BENCHMARK_REGIMES,
    LARGE_ALGORITHMS,
    LARGE_SIZES,
    MEASURE_MEMORY,
    RECURSION_LIMIT,
    REPEATS,
    SMALL_ALGORITHMS,
    SMALL_SIZES,
)

ALL_ALGORITHMS = {
    "lcs": {
        "brute_force": lcs_brute_force,
        "top_down": lcs_top_down,
        "bottom_up": lcs_bottom_up,
        "space_optimized": lcs_space_optimized,
    },
    "ed": {
        "brute_force": ed_brute_force,
        "top_down": ed_top_down,
        "bottom_up": ed_bottom_up,
        "space_optimized": ed_space_optimized,
    },
}


def measure_peak_mem_kb(func, x: str, y: str) -> float:
    tracemalloc.start()
    func(x, y)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak / 1024.0


def main():
    sys.setrecursionlimit(RECURSION_LIMIT)
    project_dir = Path(__file__).resolve().parent.parent
    results_dir = project_dir / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    (results_dir / "machine_info.txt").write_text(
        f"OS: {platform.system()} {platform.release()}\n"
        f"CPU: {platform.processor()}\n"
        f"Python: {sys.version.split()[0]}\n",
        encoding="utf-8",
    )

    allowed_sizes = set()
    if "small" in BENCHMARK_REGIMES:
        allowed_sizes.update(SMALL_SIZES)
    if "large" in BENCHMARK_REGIMES:
        allowed_sizes.update(LARGE_SIZES)

    manifest_df = pd.read_csv(project_dir / "tests" / "generated" / "manifest.csv")
    df = manifest_df[manifest_df["regime"].isin(BENCHMARK_REGIMES) & manifest_df["n"].isin(allowed_sizes)]

    raw_rows = []
    for row in df.itertuples(index=False):
        lines = (project_dir / row.path).read_text(encoding="utf-8").splitlines()
        x, y = (lines[0] if len(lines) > 0 else ""), (lines[1] if len(lines) > 1 else "")
        algo_names = SMALL_ALGORITHMS if row.regime == "small" else LARGE_ALGORITHMS

        for problem in BENCHMARK_PROBLEMS:
            for algo_name in algo_names:
                func = ALL_ALGORITHMS[problem][algo_name]
                peak_mem_kb = measure_peak_mem_kb(func, x, y) if MEASURE_MEMORY else 0.0
                counter = {}
                func(x, y, counter)
                comparisons = counter["comparisons"]

                for rep in range(1, REPEATS + 1):
                    t0 = time.perf_counter()
                    ans = func(x, y)
                    t1 = time.perf_counter()
                    raw_rows.append({
                        "problem": problem,
                        "algorithm": algo_name,
                        "regime": row.regime,
                        "kind": row.kind,
                        "test_id": row.id,
                        "m": row.m,
                        "n": row.n,
                        "repeat": rep,
                        "result": ans,
                        "time_ms": (t1 - t0) * 1000.0,
                        "peak_mem_kb": peak_mem_kb,
                        "comparisons": comparisons,
                    })

    raw_df = pd.DataFrame(raw_rows)
    summary_df = raw_df.groupby(["problem", "algorithm", "regime", "kind", "n"], as_index=False).agg(
        runs=("time_ms", "count"),
        mean_ms=("time_ms", "mean"),
        std_ms=("time_ms", "std"),
        mean_mem_kb=("peak_mem_kb", "mean"),
        mean_comparison=("comparisons", "mean"),
    )

    raw_df[["time_ms", "peak_mem_kb"]] = raw_df[["time_ms", "peak_mem_kb"]].round(4)
    summary_df[["mean_ms", "std_ms", "mean_mem_kb"]] = summary_df[["mean_ms", "std_ms", "mean_mem_kb"]].round(4)

    raw_df.to_csv(results_dir / "raw.csv", index=False, float_format="%.4f", encoding="utf-8")
    summary_df.to_csv(results_dir / "summary.csv", index=False, float_format="%.4f", encoding="utf-8")
    print(f"Xong: raw.csv ({len(raw_df)} dòng), summary.csv ({len(summary_df)} dòng).")


if __name__ == "__main__":
    main()
