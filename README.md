# VietJobs • Nhóm 11

VietJobs giúp sinh viên đọc nhanh tin tuyển dụng CNTT. Chẳng hạn, nếu tin đã ghi “2 năm kinh nghiệm” nhưng để lương thỏa thuận, ứng dụng giữ nguyên 2 năm và chỉ ước lượng nhóm lương.

| Thư mục | Thành viên phụ trách | Ô trong notebook hoàn chỉnh |
|---|---|---|
| 01_du_lieu | Lâm Huy Bách | 1–10 |
| 02_thuat_toan | Đặng Nhật Phúc | 11–14 |
| 03_danh_gia_demo | Trần Quyết Chiến | 15–18 |

## Kiểm tra tin tuyển dụng

Mở tệp HTML trong thư mục `03_danh_gia_demo`, chọn **Thử mô hình** rồi bấm **Điền ví dụ Java**. Thử thay đổi hai ô cuối và bấm **Phân tích tin**.

- Nếu tin đã ghi đủ kinh nghiệm và lương, ứng dụng hiển thị cả hai và bỏ qua bước dự đoán.
- Nếu bỏ trống một ô, ứng dụng tìm thông tin trong nội dung tin trước. Để thử dự đoán, bạn cần xóa thông tin đó ở cả phần mô tả và yêu cầu.
- “Không yêu cầu kinh nghiệm” là câu trả lời rõ ràng. “Lương thỏa thuận” vẫn chưa cho biết mức lương.

Mô hình phân nhóm theo hai mốc là 12 tháng kinh nghiệm và trung điểm lương 12 triệu đồng/tháng. Nếu tin có nhiều mức lương, hãy kiểm tra đoạn trích và nhập lại khoảng lương phù hợp vào ô riêng.

[Báo cáo Word của nhóm](03_danh_gia_demo/Bao_Cao_VietJobs_Nhom11.docx)

## Chạy dự án

Mở trực tiếp `03_danh_gia_demo/VietJobs_IT.html` để demo ngoại tuyến. Để chạy Python, tại thư mục gốc của kho dùng Python 3.12 trong môi trường riêng.

```bash
python ghep_notebook.py
python -m pip install -r DACKHM/requirements.txt jupyterlab
python -m jupyterlab
```

Chọn DACKHM/VietJobs_IT.ipynb và Run All. Bản ghép chứa 18 ô theo đúng thứ tự. Mỗi phần phụ thuộc vào các ô trước. Các ô 13, 15 và 17 lần lượt xây rừng, đánh giá và triển khai. Thư mục DACKHM là bản tạo lại, có thể bị ghi đè khi ghép. Sửa các notebook nguồn trong ba thư mục trước khi ghép lại.

CSV đã lọc đi kèm có 1.102 tin. Nếu muốn chạy lại từ nguồn, đặt VietJobs.csv trong DACKHM trước khi Run All. Có thể lấy tệp từ gói ngoại tuyến của nhóm hoặc [bản nguồn cố định](https://huggingface.co/datasets/dinhieufam/VietJobs/resolve/ea140511b77935704e93d21c2973b72f46d48902/VietJobs.csv). Xem DACKHM/README.txt sau khi ghép.

## Kết quả thử nghiệm

Nhóm chia 1.102 tin thành năm lượt đánh giá, giữ các tin gần giống nhau trong cùng một nhóm. Khi che thông tin cần dự đoán, Random Forest phân loại đúng 74,23% về kinh nghiệm và 80,76% về lương. Mô hình dự đoán đúng cả hai ở 656 tin (59,53%). Softmax đúng cả hai ở 661 tin (59,98%).

Nhóm chọn Random Forest cho giao diện vì hai nhiệm vụ cùng quyết định cách chia nhánh. Các tỷ lệ trên chỉ tính phần dự đoán. Nhóm chưa kiểm chứng độ chính xác trên những tin thực sự để lương thỏa thuận.

Sau khi chạy lại notebook, bạn có thể xem kết quả từng tin trong `DACKHM/IT_DanhGia.csv`.
