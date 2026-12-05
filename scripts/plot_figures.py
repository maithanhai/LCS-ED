from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

LABELS = {
    "brute_force": "Vét cạn",
    "top_down": "Đệ quy có nhớ",
    "bottom_up": "QHĐ bảng 2D",
    "space_optimized": "QHĐ 2 hàng",
}
MARKERS = {"brute_force": "o", "top_down": "s", "bottom_up": "^", "space_optimized": "D"}


def plot_small_log(df: pd.DataFrame, problem: str, out_path: Path):
    sub = df[(df["problem"] == problem) & (df["regime"] == "small") & (df["kind"] == "disjoint")]
    if sub.empty:
        return
    plt.figure(figsize=(7, 4.5))
    for algo, grp in sub.groupby("algorithm"):
        grp = grp.sort_values("n")
        plt.plot(grp["n"], grp["mean_ms"], marker=MARKERS.get(algo, "o"), linewidth=2, label=LABELS.get(algo, algo))
    bf = sub[sub["algorithm"] == "brute_force"].sort_values("n")
    if not bf.empty:
        n_vals = bf["n"].to_numpy(dtype=float)
        f_vals = (2.0 ** (2.0 * n_vals)) if problem == "lcs" else ((3.0 + 2.0 * (2.0 ** 0.5)) ** n_vals)
        lbl = r"Lý thuyết $c \cdot 2^{2n}$" if problem == "lcs" else r"Lý thuyết $c \cdot (3+2\sqrt{2})^n$"
        plt.plot(n_vals, (bf["mean_ms"].iloc[-1] / f_vals[-1]) * f_vals, "--", color="gray", label=lbl)
    plt.yscale("log")
    plt.title(f"{'LCS' if problem == 'lcs' else 'Edit Distance'} – Nhóm nhỏ (disjoint, thang log)")
    plt.xlabel("n (m = n)")
    plt.ylabel("Thời gian TB (ms, log)")
    plt.grid(True, which="both", linestyle=":", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()


def plot_large_time(df: pd.DataFrame, problem: str, out_path: Path):
    sub = df[(df["problem"] == problem) & (df["regime"] == "large") & (df["kind"] == "random")]
    if sub.empty:
        return
    plt.figure(figsize=(7, 4.5))
    for algo, grp in sub.groupby("algorithm"):
        grp = grp.sort_values("n")
        plt.errorbar(grp["n"], grp["mean_ms"], yerr=grp["std_ms"], marker=MARKERS.get(algo, "o"), capsize=3, linewidth=2, label=LABELS.get(algo, algo))
    bu = sub[sub["algorithm"] == "bottom_up"].sort_values("n")
    if not bu.empty:
        n_vals = bu["n"].to_numpy(dtype=float)
        plt.plot(n_vals, (bu["mean_ms"].iloc[-1] / n_vals[-1] ** 2) * (n_vals ** 2), "--", color="gray", label=r"Lý thuyết $c \cdot n^2$")
    plt.title(f"{'LCS' if problem == 'lcs' else 'Edit Distance'} – Nhóm lớn (random): Thời gian")
    plt.xlabel("n (m = n)")
    plt.ylabel("Thời gian TB (ms)")
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()


def plot_large_memory(df: pd.DataFrame, problem: str, out_path: Path):
    sub = df[(df["problem"] == problem) & (df["regime"] == "large") & (df["kind"] == "random")]
    if sub.empty:
        return
    plt.figure(figsize=(7, 4.5))
    for algo, grp in sub.groupby("algorithm"):
        grp = grp.sort_values("n")
        plt.plot(grp["n"], grp["mean_mem_kb"], marker=MARKERS.get(algo, "o"), linewidth=2, label=LABELS.get(algo, algo))
    plt.title(f"{'LCS' if problem == 'lcs' else 'Edit Distance'} – Nhóm lớn (random): Bộ nhớ đỉnh")
    plt.xlabel("n (m = n)")
    plt.ylabel("Bộ nhớ đỉnh TB (KB)")
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()


def main():
    project_dir = Path(__file__).resolve().parent.parent
    fig_dir = project_dir / "results" / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(project_dir / "results" / "summary.csv")
    for problem in ["lcs", "ed"]:
        plot_small_log(df, problem, fig_dir / f"{problem}_small_log.png")
        plot_large_time(df, problem, fig_dir / f"{problem}_large_time.png")
        plot_large_memory(df, problem, fig_dir / f"{problem}_large_memory.png")
    print(f"Đã xuất biểu đồ -> {fig_dir}")


if __name__ == "__main__":
    main()
