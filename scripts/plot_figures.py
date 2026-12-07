from math import comb

import matplotlib
import pandas as pd

from scripts.benchmark import summarize
from scripts.config import RESULTS_DIR

matplotlib.use("Agg")
import matplotlib.pyplot as plt

METRICS = (
    ("mean_ms", "Mean time (ms)"),
    ("mean_comparisons", "Mean character comparisons"),
)
COLORS = {"random": "#1875a4", "identical": "#2e7d54", "disjoint": "#b94d24"}


def theory(problem, algorithm, sizes):
    if algorithm != "brute_force":
        return [n * n for n in sizes], "n²"
    if problem == "lcs":
        return [comb(2 * n, n) - 1 for n in sizes], "C(2n,n) − 1"
    return [
        (sum(comb(n, k) ** 2 * 2 ** k for k in range(n + 1)) - 1) / 2
        for n in sizes
    ], "(D(n,n) − 1)/2"


def save(fig, path):
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def style(ax, ylabel, logarithmic=False):
    ax.set_xlabel("Input size n (m = n)")
    ax.set_ylabel(ylabel)
    if logarithmic:
        ax.set_yscale("log")
    ax.grid(alpha=0.25, which="both")
    ax.legend()


def plot_algorithm(problem, algorithm, data, output):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    worst = data[data["kind"] == "disjoint"].sort_values("n")
    baseline, label = theory(problem, algorithm, worst["n"])
    for ax, (metric, ylabel) in zip(axes, METRICS):
        for kind, group in data.groupby("kind"):
            group = group.sort_values("n")
            ax.plot(group["n"], group[metric], "o-", color=COLORS[kind], label=kind)
        scale = worst[metric].iloc[-1] / baseline[-1]
        ax.plot(worst["n"], [scale * value for value in baseline], "k--", label=f"Scaled {label}")
        style(ax, ylabel, logarithmic=algorithm == "brute_force")
    fig.suptitle(f"{problem.upper()} | {algorithm}")
    save(fig, output / f"{problem}_{algorithm}.png")


def plot_comparison(worst, output):
    fig, axes = plt.subplots(2, 2, figsize=(11, 8.5))
    for (problem, data), panels in zip(worst.groupby("problem"), axes):
        for ax, (metric, ylabel) in zip(panels, METRICS):
            for name, group in data.groupby("algorithm"):
                group = group.sort_values("n")
                ax.plot(group["n"], group[metric], "o-", label=name)
            ax.set_xscale("log")
            ax.set_title(problem.upper())
            style(ax, ylabel, logarithmic=True)
    fig.suptitle("Algorithm comparison | disjoint inputs")
    save(fig, output / "all_algorithms.png")


def plot_memory(summary, output):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    sample = summary[(summary["kind"] == "random") & (summary["regime"] == "large")]
    sample = sample.dropna(subset=["mean_mem_kb"])
    for (problem, data), ax in zip(sample.groupby("problem"), axes):
        for name, group in data.groupby("algorithm"):
            group = group.sort_values("n")
            ax.plot(group["n"], group["mean_mem_kb"], "o-", label=name)
        ax.set_title(problem.upper())
        style(ax, "Mean traced peak (KiB)", logarithmic=True)
    fig.suptitle("Full table vs two rows | random inputs")
    save(fig, output / "memory_comparison.png")


def main():
    output = RESULTS_DIR / "figures"
    summary = summarize(pd.read_csv(RESULTS_DIR / "raw.csv"))
    output.mkdir(parents=True, exist_ok=True)
    for (problem, algorithm), data in summary.groupby(["problem", "algorithm"]):
        plot_algorithm(problem, algorithm, data, output)
    plot_comparison(summary[summary["kind"] == "disjoint"], output)
    plot_memory(summary, output)
    print(f"Saved figures to {output}")


if __name__ == "__main__":
    main()
