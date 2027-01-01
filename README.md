# VietJobs · Nhóm 11

VietJobs giúp sinh viên đọc tin tuyển dụng CNTT. Ứng dụng giữ nguyên kinh nghiệm và lương đã công bố, chỉ dự đoán trường còn thiếu. Ví dụ dưới đây giữ yêu cầu **2 năm kinh nghiệm** và ước lượng nhóm lương cho tin Java Developer ghi “Thỏa thuận”.

[Hướng dẫn chạy](03_danh_gia_demo/HUONG_DAN_CHAY.txt) · [Báo cáo Word](03_danh_gia_demo/Bao_Cao_VietJobs_Nhom11.docx) · [Kết quả chi tiết](03_danh_gia_demo/ket_qua/README.md)

<img src="03_danh_gia_demo/demo/giao_dien.png" alt="VietJobs phân tích tin Java Developer thiếu mức lương" width="620">

## Chạy thử

Sau khi tải và giải nén kho, mở [VietJobs_IT.html](03_danh_gia_demo/demo/VietJobs_IT.html) trên máy. Trong mục **Kinh nghiệm và mức lương**, chọn một trong bốn tình huống rồi mở **Phiếu kết quả**. Tra cứu và phân tích văn bản chạy ngoại tuyến.

Để đọc ảnh bằng Gemini, chạy lệnh sau từ thư mục gốc với Python 3.10 trở lên.

```bash
python 03_danh_gia_demo/demo/doc_anh.py --gemini
```

Nhập khóa trong terminal và dùng trang tự mở. Che thông tin cá nhân trước khi bấm **Gửi ảnh tới Gemini**. Google có thể tính phí. Kiểm tra lại lương và kinh nghiệm trước khi phân tích.

## Thành viên và phân công

| Thành viên | Phần phụ trách | Ô sau khi ghép |
|---|---|---|
| Lâm Huy Bách | [Dữ liệu và tiền xử lý](01_du_lieu/) | 1–10 |
| Đặng Nhật Phúc | [Các thuật toán](02_thuat_toan/) | 11–14 |
| Trần Quyết Chiến | [Đánh giá, kiểm thử và demo](03_danh_gia_demo/) | 15–18 |

## Bài toán và dữ liệu

Hai nhiệm vụ phân loại lần lượt xác định tin có yêu cầu tối đa 12 tháng kinh nghiệm và có trung điểm khoảng lương từ 12 triệu đồng/tháng hay không. Khi tin thiếu lương, kết quả chỉ cho biết nhóm lương.

Nhóm lọc [dữ liệu VietJobs](https://huggingface.co/datasets/dinhieufam/VietJobs/resolve/ea140511b77935704e93d21c2973b72f46d48902/VietJobs.csv) thành [1.102 tin có đủ nhãn](01_du_lieu/VietJobs_IT.csv). Xem [phân bố dữ liệu](01_du_lieu/PhanBo.png) và [thống kê trường thiếu](01_du_lieu/ThieuDuLieu.csv).

## Mô hình

Python xử lý dữ liệu, huấn luyện và xuất mô hình. JavaScript dò thông tin trong tin đăng rồi chạy Random Forest ngay trên trình duyệt. Rừng chính kết hợp văn bản với địa điểm, hình thức làm việc, yêu cầu tiếng Anh và lịch làm thứ Bảy. Hai rừng bổ sung xử lý tin ngắn và tin đã ghi rõ kinh nghiệm từ 24 tháng. Gemini chỉ hỗ trợ trích xuất thông tin từ ảnh.

## Kết quả ngoài mẫu

Nhóm so sánh 6 thuật toán với 117 cấu hình. GroupKFold chia 1.058 nhóm tin thành 5 lượt đánh giá. Trong mỗi lượt, nhóm chọn tham số qua 3 lượt xác thực trên phần huấn luyện.

| Random Forest chính | Đúng / tổng | Tỷ lệ |
|---|---:|---:|
| Kinh nghiệm | 820 / 1.102 | 74,41% |
| Nhóm lương | 896 / 1.102 | 81,31% |
| Cả hai nhãn | 665 / 1.102 | 60,34% |

Rừng chỉ nhận ra 83/275 tin có trung điểm lương dưới 12 triệu. Các chỉ số trên đo kết quả khi che nhãn đã biết. Chưa có nhãn đối chứng cho tin thực sự để lương thỏa thuận.

## Tái lập và kiểm thử

Chạy `python ghep_notebook.py` từ thư mục gốc để tạo `DACKHM` với notebook 18 ô và các tệp cần thiết. Thư mục này được tạo lại khi ghép. Hãy sửa mã nguồn trong ba thư mục của nhóm.

Xem [hướng dẫn cài thư viện, chạy notebook và kiểm thử](03_danh_gia_demo/HUONG_DAN_CHAY.txt). Các bài kiểm thử ảnh dùng phản hồi giả lập và không cần khóa Gemini.
