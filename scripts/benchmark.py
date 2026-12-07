import os
import platform
import sys
import time
import tracemalloc
from importlib.metadata import version

import pandas as pd

from algorithms.main import ALL_ALGORITHMS
from scripts.config import DATA_DIR, RECURSION_LIMIT, REPEATS, RESULTS_DIR, ROOT


def count_comparisons(func, x, y):
    comparisons = 0

    class CountedCharacter(str):
        def __eq__(self, other):
            nonlocal comparisons
            comparisons += 1
            return super().__eq__(other)

    answer = func(tuple(map(CountedCharacter, x)), tuple(map(CountedCharacter, y)))
    return answer, comparisons


def measure_peak_mem_kb(func, x: str, y: str) -> float:
    tracemalloc.start()
    try:
        func(x, y)
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    return peak / 1024.0


def summarize(raw):
    keys = ["problem", "algorithm", "regime", "kind", "m", "n"]
    return raw.groupby(keys, as_index=False).agg(
        runs=("time_ms", "count"),
        cases=("test_id", "nunique"),
        mean_ms=("time_ms", "mean"),
        std_ms=("time_ms", "std"),
        mean_comparisons=("comparisons", "mean"),
        std_comparisons=("comparisons", "std"),
        mean_mem_kb=("peak_mem_kb", "mean"),
        std_mem_kb=("peak_mem_kb", "std"),
    )


def main():
    sys.setrecursionlimit(RECURSION_LIMIT)
    manifest = pd.read_csv(DATA_DIR / "manifest.csv")
    records = []
    for row in manifest.itertuples(index=False):
        x, y = (ROOT / row.path).read_text(encoding="utf-8").splitlines()
        if (len(x), len(y)) != (row.m, row.n):
            raise ValueError(f"Incorrect input lengths for {row.id}")

        for problem, algorithms in ALL_ALGORITHMS.items():
            expected = None
            for name, func in algorithms.items():
                if name == "brute_force" and row.regime != "small":
                    continue

                first_record = len(records)
                for repeat in range(1, REPEATS + 1):
                    start = time.perf_counter()
                    answer = func(x, y)
                    stop = time.perf_counter()

                    if expected is None:
                        expected = answer
                    if answer != expected:
                        raise ValueError(f"Inconsistent result for {row.id}: {problem}/{name}")

                    records.append({
                        "problem": problem,
                        "algorithm": name,
                        "regime": row.regime,
                        "kind": row.kind,
                        "test_id": row.id,
                        "m": row.m,
                        "n": row.n,
                        "repeat": repeat,
                        "result": answer,
                        "time_ms": (stop - start) * 1000.0,
                    })

                counted_answer, comparisons = count_comparisons(func, x, y)
                if counted_answer != expected:
                    raise ValueError(f"Inconsistent counted result for {row.id}: {problem}/{name}")
                records[first_record]["comparisons"] = comparisons

                if name in {"bottom_up", "space_optimized"}:
                    records[first_record]["peak_mem_kb"] = measure_peak_mem_kb(func, x, y)

    raw = pd.DataFrame(records).astype({"comparisons": "Int64"})
    summary = summarize(raw)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    raw.to_csv(RESULTS_DIR / "raw.csv", index=False)
    summary.to_csv(RESULTS_DIR / "summary.csv", index=False)

    cpu = os.environ.get("PROCESSOR_IDENTIFIER") or platform.processor() or platform.machine()
    packages = ("numpy", "pandas", "matplotlib")
    (RESULTS_DIR / "machine_info.txt").write_text(
        f"OS: {platform.platform()}\n"
        f"CPU: {cpu}\n"
        f"Logical CPUs: {os.cpu_count()}\n"
        f"Python: {platform.python_implementation()} {platform.python_version()}\n"
        f"Python build compiler: {platform.python_compiler()}\n"
        f"Clock: {time.get_clock_info('perf_counter')}\n"
        f"Recursion limit: {RECURSION_LIMIT}\n"
        + "".join(f"{package}: {version(package)}\n" for package in packages),
        encoding="utf-8",
    )
    print(f"Xong: raw.csv ({len(raw)} dòng), summary.csv ({len(summary)} dòng).")


if __name__ == "__main__":
    main()
