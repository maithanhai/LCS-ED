# Duyệt mã nguồn Đề 9

Đối chiếu *De_tai_9_LCS_ED.pdf*, tr. 1–3. Liên kết dưới đây dẫn tới phần đã thực hiện trong repo.

- [x] **Hiện thực bằng Python.** Bốn bản bắt buộc cho mỗi bài toán, thêm Hirschberg tùy chọn để đủ ba chiến lược. [LCS](algorithms/lcs.py) · [ED](algorithms/edit_distance.py) · [Danh sách 9 bản](algorithms/main.py#L25)
- [x] **Đầu ra và kiểm thử.** Có chuỗi LCS, khoảng cách ED và edit script bổ sung. Test gồm ca biết đáp án, ngẫu nhiên và vét hết trên tập nhỏ. [Demo](algorithms/main.py#L33) · [Bộ test](scripts/run_tests.py)
- [x] **Ứng dụng minh họa.** Diff hai tệp văn bản theo dòng. [CLI](apps/diff.py)
- [x] **Dữ liệu sinh sẵn và tái tạo được.** 240 cặp, seed cố định, 5 cặp mỗi họ và kích thước. Có họ ngẫu nhiên, giống nhau và rời nhau. [Script sinh](scripts/gen_data.py) · [Manifest](tests/generated/manifest.csv) · [Định dạng](README.md#dữ-liệu-và-phép-đo)
- [x] **Đủ mức kích thước.** Vét cạn đo ở 8 mức nhỏ để giới hạn chi phí hàm mũ. Các bản còn lại chạy cả 8 mức đó và 8 mức lớn. Đề yêu cầu tối thiểu 8 mức và đưa ví dụ dải kích thước, còn các mốc cụ thể do nhóm chọn. [Cấu hình](scripts/config.py#L7)
- [x] **Thực nghiệm.** Có 5 lượt thời gian mỗi cặp và thuật toán, phép đếm chạy riêng, trung bình và độ lệch chuẩn mẫu. [9.600 dòng thô](results/raw.csv) · [384 dòng tổng hợp](results/summary.csv) · [Môi trường đo](results/machine_info.txt)
- [x] **Đồ thị.** Có 9 hình riêng với đường lý thuyết, hình so sánh chung, hình bộ nhớ và script vẽ lại từ CSV thô. [Biểu đồ](results/figures/) · [Script vẽ](scripts/plot_figures.py)
- [x] **Hướng dẫn chạy và ghi nhận AI.** [README](README.md) · [run.sh](run.sh)
- [ ] **Chú thích trong mã.** Đề yêu cầu ở tr. 1. Comment và docstring giải thích đã được lược bỏ theo lựa chọn trước đó. Ý tưởng và độ phức tạp hiện được ghi trong [README](README.md#thuật-toán).
- [x] **Nhóm tự đo lại bản cuối.** Nhóm đã chạy lại pipeline sau khi chuyển benchmark Hirschberg sang chế độ chỉ tính độ dài. [Lệnh chạy](run.sh) · [Số liệu thô](results/raw.csv)

Benchmark đo độ dài cho cả 5 bản LCS. Hirschberg dùng chế độ chỉ tính độ dài từ điểm chia đầu. Phần chứng minh, biện luận, báo cáo, slide và các bài luyện tập được theo dõi riêng.
