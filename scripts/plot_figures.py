from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

TEN_THUAT_TOAN = {
    "brute_force": "Vét cạn",
    "top_down": "Đệ quy có nhớ",
    "bottom_up": "QHĐ bảng 2D",
    "space_optimized": "QHĐ 2 hàng",
}
MARKERS = {"brute_force": "o", "top_down": "s", "bottom_up": "^", "space_optimized": "D"}
COT_DU_LIEU = {"mean_ms": "Thời gian TB (ms)", "mean_comparison": "Số phép so sánh ký tự"}

# Hàm tăng trưởng khi m = n, hai chuỗi không có ký tự chung.
def ham_tang_truong(n, bai_toan, thuat_toan):
    if thuat_toan != "brute_force":
        return n * n
    if bai_toan == "lcs":
        return 4.0 ** n
    return 9.0 ** n

def ve_so_sanh_chung(df, bai_toan, duong_dan_anh):
    # So sánh cả bốn thuật toán trên cùng nhóm nhỏ.
    du_lieu = df[(df["problem"] == bai_toan) & (df["kind"] == "disjoint") & (df["regime"] == "small")]
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    for thuat_toan, du_lieu_thuat_toan in du_lieu.groupby("algorithm"):
        du_lieu_thuat_toan = du_lieu_thuat_toan.sort_values("n")
        axes[0].plot(du_lieu_thuat_toan["n"], du_lieu_thuat_toan["mean_ms"], marker=MARKERS[thuat_toan], label=TEN_THUAT_TOAN[thuat_toan], linewidth=1)
        axes[1].plot(du_lieu_thuat_toan["n"], du_lieu_thuat_toan["mean_comparison"], marker=MARKERS[thuat_toan], label=TEN_THUAT_TOAN[thuat_toan], linewidth=1)

    for i, cot_so_lieu in enumerate(COT_DU_LIEU):
        ax = axes[i]
        ax.set_title(COT_DU_LIEU[cot_so_lieu])
        ax.set_xlabel("n (m = n)")
        ax.set_ylabel(COT_DU_LIEU[cot_so_lieu])
        ax.set_yscale("log")
        ax.grid(True, which="major", linestyle=":", alpha=0.4)
        ax.legend()
    fig.suptitle(f"{bai_toan.upper()} – So sánh các thuật toán (disjoint)")
    fig.tight_layout()
    fig.savefig(duong_dan_anh, dpi=150)
    plt.close(fig)


def ve_tung_thuat_toan(df, bai_toan, duong_dan_anh, cot_so_lieu):
    du_lieu = df[(df["problem"] == bai_toan) & (df["kind"] == "disjoint")]
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    axes = axes.flatten()
    for i, thuat_toan in enumerate(TEN_THUAT_TOAN):
        nhom = "small" if thuat_toan == "brute_force" else "large"
        du_lieu_thuat_toan = du_lieu[(du_lieu["algorithm"] == thuat_toan) & (du_lieu["regime"] == nhom)].sort_values("n")
        if du_lieu_thuat_toan.empty:
            continue
        ax = axes[i]
        kich_thuoc = du_lieu_thuat_toan["n"]
        so_lieu_do = du_lieu_thuat_toan[cot_so_lieu].to_numpy(dtype=float)

        # Tính giá trị lý thuyết tại từng kích thước.
        ly_thuyet = []
        for n in kich_thuoc:
            ly_thuyet.append(ham_tang_truong(int(n), bai_toan, thuat_toan))

        # c = tổng(lý thuyết × số đo) / tổng(lý thuyết²).
        ly_thuyet = np.asarray(ly_thuyet, dtype=float)
        c = np.dot(ly_thuyet, so_lieu_do) / np.dot(ly_thuyet, ly_thuyet)

        ly_thuyet *= c
        ax.plot(kich_thuoc, so_lieu_do, marker=MARKERS[thuat_toan], label=TEN_THUAT_TOAN[thuat_toan], linewidth=2)
        ax.plot(kich_thuoc, ly_thuyet, "--", color="gray", label="c·f(N)")

        ax.set_title(f"{bai_toan.upper()} – {TEN_THUAT_TOAN[thuat_toan]} (disjoint)")
        ax.set_xlabel("n (m = n)")
        ax.set_ylabel(COT_DU_LIEU[cot_so_lieu])
        if thuat_toan == "brute_force":
            ax.set_yscale("log")
        ax.grid(True, which="major", linestyle=":", alpha=0.4)
        ax.legend()
    fig.tight_layout()
    fig.savefig(duong_dan_anh, dpi=150)
    plt.close(fig)


def main():
    thu_muc_goc = Path(__file__).resolve().parent.parent
    thu_muc_anh = thu_muc_goc / "results" / "figures"
    thu_muc_anh.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(thu_muc_goc / "results" / "summary.csv")
    for bai_toan in ["lcs", "ed"]:
        ve_so_sanh_chung(df, bai_toan, thu_muc_anh / f"{bai_toan}_comparison.png")
        ve_tung_thuat_toan(df, bai_toan, thu_muc_anh / f"{bai_toan}_algorithms.png", "mean_ms")
        ve_tung_thuat_toan(df, bai_toan, thu_muc_anh / f"{bai_toan}_algorithms_operations.png", "mean_comparison")
        print(f"Đã xuất biểu đồ {bai_toan} -> {thu_muc_anh}")

if __name__ == "__main__":
    main()