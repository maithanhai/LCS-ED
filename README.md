# Đề 9 · LCS và Edit Distance

Gói mã nguồn thực hiện hai bài toán trên chuỗi Python. LCS tìm độ dài và một dãy con chung dài nhất. Edit Distance tìm khoảng cách Levenshtein với chi phí 1 cho mỗi phép chèn, xóa hoặc thay thế, và có thể trả về một kịch bản chỉnh sửa tối ưu.

## Chạy lại

Dùng Python 3.12 trở lên. Các kết quả đi kèm được đo bằng CPython 3.14.0. Khi lấy mã từ Git, checkout commit chứa bản hoàn thiện của nhánh `feat/complete-demo`. Chạy các lệnh từ thư mục gốc chứa README.

Chạy bằng Bash trên Linux, macOS hoặc Git Bash trên Windows.

```bash
bash run.sh
```

Script dùng môi trường ảo đang kích hoạt hoặc dùng lại `.venv` của dự án. Nếu chưa có, script tạo `.venv`. Khi các thư viện đã đúng phiên bản trong `requirements.txt`, script bỏ qua bước cài và chạy demo, sinh dữ liệu, kiểm thử, benchmark, vẽ biểu đồ và diff. Dùng `LCS_ED_PYTHON=python bash run.sh` để chỉ định Python trên PATH.

Các lệnh tương ứng nếu chạy thủ công.

```bash
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m algorithms.main
python -m scripts.gen_data
python -m scripts.run_tests
python -m scripts.benchmark
python -m scripts.plot_figures
python -m apps.diff tests/diff_before.txt tests/diff_after.txt
```

`algorithms.main` chạy ví dụ ngắn qua cả chín bản. Bộ test có 14 ca biết đáp án, 961 cặp chuỗi nhị phân vét hết đến độ dài 4 và 100 cặp ngẫu nhiên. Bộ test cũng kiểm tra số phép so sánh, xác nhận tính hợp lệ của dãy con và phát lại các thao tác chỉnh sửa.

## Thuật toán

Ký hiệu `m, n` là độ dài hai chuỗi và `L` là độ dài LCS. Các cận thời gian DP dưới đây dùng cho đầu vào không rỗng. Khi cần tính cả chiều rỗng, dùng kích thước bảng `(m+1)(n+1)`.

| Bản cài đặt | Cách xử lý | Thời gian | Bộ nhớ phụ |
| --- | --- | --- | --- |
| LCS vét cạn | Đệ quy trên tiền tố, tách hai nhánh khi ký tự khác nhau | Xấu nhất Θ(C(m+n,m)), với C là hệ số nhị thức | O(m+n) |
| ED vét cạn | Đệ quy trên tiền tố, tách ba nhánh khi ký tự khác nhau | Xấu nhất Θ(D(m,n)), với D là số Delannoy | O(m+n) |
| LCS và ED top-down | Duyệt trạng thái cần thiết và ghi nhớ trong bảng cấp phát sẵn | O(mn) tính cả cấp phát | O(mn) cộng ngăn xếp O(m+n) |
| LCS và ED bottom-up | Điền toàn bộ bảng theo thứ tự tiền tố | Θ(mn) | Θ(mn) |
| LCS và ED hai hàng | Luân phiên hàng trước và hiện tại, đặt chuỗi ngắn ở chiều cột | Θ(mn) | Θ(min(m,n)+1) |
| Hirschberg cho LCS | Chia chuỗi dài, tìm điểm chia bằng hai lượt DP rồi truy vết | Θ(mn) | O(min(m,n)+log(max(m,n))) và O(L) cho kết quả |

Hai bản vét cạn dùng Θ(n) thời gian trên hai chuỗi giống hệt dài n. Top-down cũng chỉ so sánh n lần trên họ này, nhưng thời gian và bộ nhớ vẫn bao gồm bảng cấp phát Θ(n²). Với m = n và hai bảng chữ cái rời nhau, số so sánh của LCS vét cạn là `C(2n,n)-1`. ED vét cạn có `(D(n,n)-1)/2` phép so sánh, trong đó `D(n,n) = Σ C(n,k)²·2ᵏ` với k từ 0 đến n. Tăng trưởng tương ứng là Θ(4ⁿ/√n) và Θ((3+2√2)ⁿ/√n).

Dùng `lcs_sequence(x, y, algorithm)` cho cả năm bản LCS. Hàm ghép danh sách Hirschberg trả về thành chuỗi. Với các bản trả độ dài, hàm gọi thuật toán được chọn trên các hậu tố để quyết định ký tự cần giữ. Benchmark gọi Hirschberg với `length_only=True`, lấy tổng điểm trái và phải tối ưu tại lần chia đầu. Cả năm phép đo LCS trả độ dài và bỏ qua truy vết.

Dùng `ed_edit_script(x, y, algorithm)` với bất kỳ bản ED nào. Hàm gọi thuật toán được chọn trên các hậu tố và trả các bộ `(operation, source, target)` từ trái sang phải. `keep` giữ ký tự, `replace` thay ký tự, `delete` có đích rỗng, `insert` có nguồn rỗng. Khi bỏ đối số thuật toán, mặc định của LCS là DP hai hàng và của ED là DP bảng đầy đủ.

Truy vết dựa trên giá trị có thể thực hiện O(m+n) lời gọi thuật toán và tạo lát cắt chuỗi. Demo và kiểm thử dùng cách này trên dữ liệu nhỏ. Số đo benchmark của các bản tính giá trị chưa tính chi phí truy vết này.

Benchmark đặt giới hạn đệ quy Python là 2.000 với đầu vào tối đa 256 ký tự mỗi chuỗi. Với dữ liệu tự chọn dài hơn, bản đệ quy có thể chạm `RecursionError` vì số khung gọi tăng theo m+n. Dùng bản DP lặp để tính giá trị trên dữ liệu dài.

## Dữ liệu và phép đo

- `tests/generated/manifest.csv` liệt kê 240 cặp, gồm mã bộ, nhóm kích thước `regime`, loại `kind`, độ dài `m,n`, seed của bộ và đường dẫn tương đối từ gốc repo. Mỗi tệp UTF-8 chứa X ở dòng đầu và Y ở dòng thứ hai. Seed gốc 42 nằm trong `scripts/config.py`.
- Nhóm nhỏ gồm n = 1 đến 8, nhóm lớn gồm 12, 16, 24, 32, 48, 64, 128 và 256, với m = n. Mỗi mức có 5 cặp riêng biệt cho mỗi họ `random`, `identical` và `disjoint`. Họ `disjoint` dùng A–M cho X và N–Z cho Y. Vét cạn chạy 8 mức nhỏ, các bản còn lại chạy đủ 16 mức.
- `results/raw.csv` có một dòng mỗi lượt đo, 5 lượt cho mỗi bộ và thuật toán. `time_ms` lấy từ hai mốc `perf_counter()` sát lời gọi. `comparisons` đếm số lần so sánh bằng nhau giữa hai ký tự đầu vào trong một lượt riêng trên cùng cài đặt. `peak_mem_kb` tính theo KiB bằng `tracemalloc` trong một lượt riêng cho bảng 2D và hai hàng, với đầu vào đã được tạo sẵn. Hai cột này chỉ ghi ở dòng lượt 1 của mỗi bộ và thuật toán.
- `results/summary.csv` gom theo bài toán, thuật toán, nhóm kích thước, loại dữ liệu và (m,n). Thời gian lấy trung bình và độ lệch chuẩn mẫu (ddof=1) trên 25 lượt gồm 5 bộ × 5 lượt. Phép đếm và bộ nhớ dùng 5 phép đo độc lập theo bộ, bỏ qua ô trống. `results/machine_info.txt` ghi môi trường và bộ đếm thời gian.
- `results/figures/` gồm 9 hình riêng có hai ô cho thời gian và số phép so sánh, 1 hình so sánh chung và 1 hình bộ nhớ. Script dựng lại từ `raw.csv`. Mỗi đường lý thuyết được nhân hệ số để khớp điểm `disjoint` lớn nhất của đúng thuật toán và chỉ số đó. Các hình vét cạn và hình so sánh chung dùng thang log cho trục tung.

## Diff văn bản và notebook

CLI đọc hai tệp UTF-8 và dùng Hirschberg để tìm LCS theo dòng. Dòng giữ nguyên bắt đầu bằng hai khoảng trắng, dòng xóa bắt đầu bằng `- ` và dòng chèn bắt đầu bằng `+ `. CLI chuẩn hóa CRLF/LF khi đọc và đánh dấu dòng cuối thiếu ký tự xuống dòng. Với p và q dòng, thuật toán làm O(pq) phép so sánh dòng trong trường hợp xấu nhất, ngoài chi phí đọc tệp và so sánh nội dung từng dòng.

Notebook trong `notebooks/` dùng tùy chọn. Cài `notebook==7.6.5` và `ipykernel==7.4.0` nếu muốn mở bằng Jupyter. Mở kernel từ thư mục gốc hoặc thư mục `notebooks/` để xem ví dụ, bảng và hình có sẵn.

Mã nguồn và kiểm thử trong lần hoàn thiện này có hỗ trợ từ OpenAI Codex. CSV đi kèm được tạo bằng các lần đo thực thi trên môi trường ghi trong `machine_info.txt`.
