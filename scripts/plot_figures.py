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

# Tính số so sánh lý thuyết
def theoretical_comparisons(n, problem, algorithm):
     if algorithm != "brute_force":
         return n * n
     prev = [0] * (n + 1)
     for i in range(1, n + 1):
         curr = [0] * (n + 1)
         for j in range(1, n + 1):
             curr[j] = 1 + prev[j] + curr[j - 1]
             if problem == "ed":
                 curr[j] += prev[j - 1]
         prev = curr
     return prev[n]

def plot_result(df, problem, out_path, algorithm=None):
    sub = df[(df["problem"] == problem) & (df["kind"] == "disjoint")]
    if algorithm is None:
        # Hình chung: các thuật toán cùng chạy nhóm nhỏ.
        sub = sub[sub["regime"] == "small"]
    else:
        sub = sub[sub["algorithm"] == algorithm]
    if sub.empty:
        return

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    for algo, group in sub.groupby("algorithm"):
        group = group.sort_values("n")
        n_vals = group["n"]
        axes[0].plot(n_vals, group["mean_ms"], marker=MARKERS[algo],linewidth=2,label=LABELS[algo])
        axes[1].plot(n_vals, group["mean_comparison"], marker=MARKERS[algo], linewidth=2, label=LABELS[algo])

        # Chỉ thêm lý thuyết ở hình riêng.
        if algorithm is not None:
            comparison_reference = []
            time_reference = []
            for n in n_vals:
                count = theoretical_comparisons(
                    int(n), problem, algo
                )
                comparison_reference.append(count)
                if algo == "brute_force":
                    # Số lời gọi của cây đệ quy disjoint.
                    branches = 2 if problem == "lcs" else 3
                    time_reference.append(branches * count + 1)
                else:
                    time_reference.append(int(n) ** 2)
            c = group["mean_ms"].iloc[-1] / time_reference[-1]
            scaled_time = []
            for value in time_reference:
                scaled_time.append(c * value)
            axes[0].plot(n_vals, scaled_time,"--", color="gray", label="Lý thuyết")
            axes[1].plot(n_vals, comparison_reference, "--", color="gray", label="Lý thuyết")

    axes[0].set_title("Thời gian")
    axes[0].set_ylabel("Thời gian TB (ms)")
    axes[1].set_title("Phép toán cơ bản")
    axes[1].set_ylabel("Số phép so sánh ký tự")

    for ax in axes:
        ax.set_xlabel("n (m = n)")
        ax.grid(False, which="both")
        ax.grid(True, which="major", linestyle=":", alpha=0.4)
        ax.legend()

    # Hình chung và vét cạn dùng log để thấy các đường chênh lệch.
    if algorithm is None or algorithm == "brute_force":
        axes[0].set_yscale("log")
        axes[1].set_yscale("log")

    if algorithm is None:
        title = f"{problem.upper()} – So sánh các thuật toán"
    else:
        title = f"{problem.upper()} – {LABELS[algorithm]}"

    fig.suptitle(title + " (disjoint)")
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)

def main():
    project_dir = Path(__file__).resolve().parent.parent
    fig_dir = project_dir / "results" / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)

    # Đọc dữ liệu summary.csv
    df = pd.read_csv(project_dir / "results" / "summary.csv")
    for problem in ["lcs", "ed"]:
        # Một ảnh so sánh chung, gồm hai biểu đồ.
        plot_result(df, problem, fig_dir / f"{problem}_comparison.png")
        algorithms = df[df["problem"] == problem]["algorithm"].unique()
        # Mỗi thuật toán có một ảnh gồm hai biểu đồ.
        for algorithm in algorithms:
            plot_result(df,problem,fig_dir / f"{problem}_{algorithm}.png",algorithm=algorithm)
        print(f"Đã xuất biểu đồ {problem} -> {fig_dir}")

if __name__ == "__main__":
    main()
