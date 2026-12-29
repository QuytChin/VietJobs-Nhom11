# VietJobs • Nhóm 11

Phân loại yêu cầu kinh nghiệm và trung điểm khoảng lương của tin tuyển dụng CNTT bằng văn bản và dữ liệu bảng.

| Thư mục | Thành viên phụ trách | Ô trong notebook hoàn chỉnh |
|---|---|---|
| 01_du_lieu | Lâm Huy Bách | 1–10 |
| 02_thuat_toan | Đặng Nhật Phúc | 11–14 |
| 03_danh_gia_demo | Trần Quyết Chiến | 15–18 |

## Chạy dự án

Mở trực tiếp `03_danh_gia_demo/VietJobs_IT.html` để demo ngoại tuyến. Để chạy Python, sau khi ghép đủ ba nhánh, tại thư mục gốc của kho dùng Python 3.12 trong môi trường riêng.

```bash
python ghep_notebook.py
python -m pip install -r DACKHM/requirements.txt jupyterlab
python -m jupyterlab
```

Chọn DACKHM/VietJobs_IT.ipynb và Run All. Bản ghép chứa 18 ô theo đúng thứ tự. Mỗi phần phụ thuộc vào các ô trước. Các ô 13, 15 và 17 lần lượt xây rừng, đánh giá và triển khai. Thư mục DACKHM là bản tạo lại, có thể bị ghi đè khi ghép. Sửa các notebook nguồn trong ba thư mục trước khi ghép lại.

CSV đã lọc đi kèm có 1.102 tin. Nếu muốn chạy lại từ nguồn, đặt VietJobs.csv trong DACKHM trước khi Run All. Có thể lấy tệp từ gói ngoại tuyến của nhóm hoặc [bản nguồn cố định](https://huggingface.co/datasets/dinhieufam/VietJobs/resolve/ea140511b77935704e93d21c2973b72f46d48902/VietJobs.csv). Xem DACKHM/README.txt sau khi ghép.

Random Forest dự đoán đúng đồng thời 822/1.102 tin (74,59%). Softmax đạt 833/1.102 (75,59%). Nhóm triển khai Random Forest để hai nhiệm vụ cùng tham gia chọn nhánh.

Sau khi huấn luyện lại, kết quả mới nằm trong DACKHM. Nếu kết quả thay đổi, người phụ trách từng phần cập nhật bản CSV đã lọc ở phần 1, HTML, JSON, CSV đánh giá và báo cáo ở phần 3 tương ứng. Giữ thứ tự ô và lưu kết quả notebook tương ứng khi cập nhật.
