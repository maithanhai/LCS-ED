# LCS-ED
Cho hai chuỗi X (độ dài m) và Y (độ dài n). Tìm dãy con chung dài nhất (LCS) và khoảng cách chỉnh sửa Levenshtein (số phép chèn, xóa, thay thế ít nhất để biến X thành Y).  - Giải thuật tối thiểu: vét cạn O(2^m·n), đệ quy có ghi nhớ (top-down), quy hoạch động O(mn), quy hoạch động tiết kiệm bộ nhớ O(min(m,n)). 

## Cấu trúc thư mục

```text
LCS-ED/
├── README.md
├── requirements.txt
├── .gitignore
│
├── algorithms/                 # Mã thuật toán dùng chung
│   ├── lcs.py                  # 4 thuật toán LCS
│   ├── edit_distance.py        # 4 thuật toán Edit Distance
│   └── main.py                 # Chạy thử ví dụ nhỏ
│
├── scripts/
│   ├── config.py               # Seed, kích thước, số bộ, số lần đo
│   ├── gen_data.py             # Sinh và lưu dữ liệu
│   ├── run_tests.py            # Kiểm thử tính đúng
│   ├── benchmark.py            # Đo, lưu và tổng hợp số liệu
│   └── plot_figures.py         # Đọc CSV và vẽ đồ thị
│
├── notebooks/                  # Trình bày, import thuật toán
│   ├── 01_lcs.ipynb
│   └── 02_ed.ipynb
│
├── tests/
│   └── generated/
│       ├── manifest.csv        # Danh sách và thông tin các bộ test
│       └── n*_*.txt            # Mỗi file chứa một cặp chuỗi X, Y
│
└── results/
    ├── raw.csv                 # Số liệu từng lần đo
    ├── summary.csv             # Trung bình và độ lệch chuẩn
    └── figures/                # Đồ thị
```
