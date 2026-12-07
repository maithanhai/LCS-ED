# Các script và thay đổi so với demo

| Tệp | Phần giữ và phần bổ sung |
| --- | --- |
| [config.py](config.py) | Giữ seed 42, 5 bộ mỗi họ và 5 lượt mỗi bộ. Mở rộng lên 8 mức nhỏ và 8 mức lớn. |
| [gen_data.py](gen_data.py) | Giữ định dạng hai dòng và cách ghi manifest bằng pandas. Sửa họ `disjoint` để dùng hai bảng chữ cái rời nhau. |
| [run_tests.py](run_tests.py) | Giữ luồng và các ca gốc. Kiểm tra thêm đủ 9 bản, đầu ra truy vết, bộ đếm và diff. |
| [benchmark.py](benchmark.py) | Giữ luồng đọc manifest, đo và tổng hợp. Chốt thời gian sát lời gọi, chạy phép đếm và đo bộ nhớ riêng, đối chiếu kết quả giữa các bản. |
| [plot_figures.py](plot_figures.py) | Giữ Matplotlib, đường lý thuyết và thang log. Dựng hình từ CSV thô, thêm số phép so sánh và hình riêng từng thuật toán. |

Từ gốc repo, `bash run.sh` chạy demo → sinh dữ liệu → test → benchmark → vẽ hình → diff. Dùng `python -m scripts.plot_figures` để vẽ lại riêng từ [raw.csv](../results/raw.csv). Xem [README gốc](../README.md#dữ-liệu-và-phép-đo) để đọc các cột số liệu.
