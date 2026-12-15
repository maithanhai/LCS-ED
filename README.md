# LCS-ED

Tìm **dãy con chung dài nhất (LCS)** và **khoảng cách chỉnh sửa Levenshtein (Edit Distance)** cho hai chuỗi $X$ (độ dài $m$) và $Y$ (độ dài $n$).

## Giải thuật

| Giải thuật | Mã hàm | Thời gian (LCS / ED) | Bộ nhớ phụ |
| :--- | :--- | :---: | :---: |
| Vét cạn | `brute_force` | $O(2^{m+n})$ / $O(3^{m+n})$ | $O(m + n)$ |
| Đệ quy có ghi nhớ | `top_down` | $O(m \cdot n)$ | $O(m \cdot n)$ |
| Quy hoạch động bảng 2D | `bottom_up` | $O(m \cdot n)$ | $O(m \cdot n)$ |
| Quy hoạch động tiết kiệm bộ nhớ | `space_optimized` | $O(m \cdot n)$ | $O(\min(m, n))$ |

## Bảng thuật ngữ

| Thuật ngữ | Tiếng Việt | Giải thích ngắn |
| :--- | :--- | :--- |
| `LCS` | Dãy con chung dài nhất | Chuỗi dài nhất cùng xuất hiện trong $X$ và $Y$ theo đúng thứ tự (không cần liên tiếp). |
| `Edit Distance (ED)` | Khoảng cách chỉnh sửa | Số phép chèn, xóa, thay thế ít nhất để biến $X$ thành $Y$. |
| `brute_force` | Vét cạn (Đệ quy thuần túy) | Thử mọi nhánh đệ quy trực tiếp, không lưu kết quả trung gian. |
| `top_down` | Từ trên xuống (Đệ quy có nhớ) | Gọi đệ quy từ $(m, n)$ xuống và lưu kết quả đã tính vào bảng `memo`. |
| `bottom_up` | Từ dưới lên (Lập bảng 2D) | Điền bảng từ $(0, 0)$ lên $(m, n)$ bằng vòng lặp, hỗ trợ truy vết. |
| `space_optimized` | Tiết kiệm bộ nhớ | Chỉ giữ 2 hàng luân phiên, giảm RAM từ $O(m \cdot n)$ xuống $O(\min(m, n))$. |
| `regime` | Nhóm kích thước | `small` (chuỗi nhỏ chạy cả vét cạn) và `large` (chuỗi lớn chỉ chạy QHĐ). |
| `kind` | Kiểu dữ liệu test | `random` (ngẫu nhiên), `identical` (giống hệt – tốt nhất), `disjoint` (rời nhau – xấu nhất). |
| `seed` | Hạt giống ngẫu nhiên | Số cố định giúp sinh lại đúng cùng một bộ dữ liệu ngẫu nhiên. |
| `manifest.csv` | Bảng danh mục dữ liệu | File liệt kê toàn bộ các bộ test đã sinh kèm thông tin kích thước và đường dẫn. |
| `benchmark` | Đo hiệu năng thực nghiệm | Chạy lặp nhiều lần để đo thời gian (`mean_ms`, `std_ms`); đếm số phép so sánh ký tự trong lượt riêng. |

## Cấu trúc thư mục

```text
LCS-ED/
├── README.md
├── requirements.txt
├── .gitignore
├── algorithms/
│   ├── lcs.py
│   ├── edit_distance.py
│   └── main.py
├── scripts/
│   ├── config.py
│   ├── gen_data.py
│   ├── run_tests.py
│   ├── benchmark.py
│   ├── plot_figures.py
│   └── main.py
├── notebooks/
│   ├── 01_lcs.ipynb
│   └── 02_ed.ipynb
├── tests/
│   └── generated/
│       ├── manifest.csv
│       └── n*_*.txt
└── results/
    ├── machine_info.txt
    ├── raw.csv
    ├── summary.csv
    └── figures/
```

## Cài đặt

```bat
git clone https://github.com/maithanhai/LCS-ED.git
cd LCS-ED
pip install -r requirements.txt
```

## Cấu hình (`scripts/config.py`)

| Tham số | Giá trị | Mô tả |
| :--- | :--- | :--- |
| `SMALL_SIZES` | `[1, 2, 3, 4, 5, 6, 7, 8]` | Kích thước nhóm nhỏ (8 kích thước) |
| `LARGE_SIZES` | `[16, 32, 64, 128, 192, 256, 384, 512]` | Kích thước nhóm lớn (8 kích thước) |
| `ALPHABET` | `'ABCDEFGHIJKLMNOPQRSTUVWXYZ'` | Bảng chữ cái sinh chuỗi |
| `KINDS` | `['random', 'identical', 'disjoint']` | 3 kiểu dữ liệu |
| `TESTS_PER_KIND` | `5` | Số bộ test mỗi `(n, kind)` |
| `REPEATS` | `5` | Số lần đo lặp lại |
| `SEED` | `42` | Hạt giống ngẫu nhiên |
| `BENCHMARK_PROBLEMS` | `["lcs", "ed"]` | Bài toán thực nghiệm |
| `BENCHMARK_REGIMES` | `["small", "large"]` | Nhóm kích thước thực nghiệm |
| `SMALL_ALGORITHMS` | `["brute_force", "top_down", "bottom_up", "space_optimized"]` | Thuật toán nhóm nhỏ |
| `LARGE_ALGORITHMS` | `["top_down", "bottom_up", "space_optimized"]` | Thuật toán nhóm lớn |
| `RECURSION_LIMIT` | `5000` | Giới hạn đệ quy cho `top_down` |

## Cách chạy

Đứng tại thư mục gốc `LCS-ED/` trên `cmd`, chọn một trong hai cách:

- **Chạy ví dụ nhanh:**
```bat
python -m algorithms.main
```

- **Chạy toàn bộ quy trình trong 1 lệnh:**
```bat
python -m scripts.main
```

- **Hoặc chạy từng bước riêng** (`gen_data` tự xóa dữ liệu cũ trong `tests/generated/` trước khi sinh mới):
```bat
python -m scripts.gen_data
python -m scripts.run_tests
python -m scripts.benchmark
python -m scripts.plot_figures
```

- **Mở Notebook:**
```bat
jupyter notebook
```

## Kết quả (`results/`)

- `machine_info.txt`: cấu hình máy và phiên bản Python.
- `raw.csv`: số liệu từng lần đo (`problem, algorithm, regime, kind, test_id, m, n, repeat, result, time_ms, comparisons`).
- `summary.csv`: tổng hợp trung bình thời gian, độ lệch chuẩn và số phép so sánh (`mean_ms, std_ms, mean_comparison`).
- `figures/`: mỗi bài có một ảnh so sánh chung (`*_comparison.png`), một ảnh thời gian từng thuật toán (`*_algorithms.png`) và một ảnh số phép so sánh (`*_algorithms_operations.png`).
