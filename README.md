# VietJobs • Nhóm 11

VietJobs giúp sinh viên đọc nhanh tin tuyển dụng CNTT. Chẳng hạn, nếu tin đã ghi “2 năm kinh nghiệm” nhưng để lương thỏa thuận, ứng dụng giữ nguyên 2 năm và chỉ ước lượng nhóm lương.

| Thư mục | Thành viên phụ trách | Ô trong notebook hoàn chỉnh |
|---|---|---|
| 01_du_lieu | Lâm Huy Bách | 1–10 |
| 02_thuat_toan | Đặng Nhật Phúc | 11–14 |
| 03_danh_gia_demo | Trần Quyết Chiến | 15–18 |

## Kiểm tra tin tuyển dụng

Mở tệp HTML trong thư mục `03_danh_gia_demo`, chọn **Thử mô hình** rồi bấm **Điền ví dụ Java**. Chọn một trong bốn tình huống, mở **Phiếu kết quả** hoặc tự nhập rồi bấm **Phân tích tin**.

- Nếu tin đã ghi đủ kinh nghiệm và lương, ứng dụng hiển thị cả hai và bỏ qua bước dự đoán.
- Nếu bỏ trống một ô, ứng dụng tìm thông tin trong nội dung tin trước. Để thử dự đoán, bạn cần xóa thông tin đó ở cả phần mô tả và yêu cầu.
- “Không yêu cầu kinh nghiệm” là câu trả lời rõ ràng. “Lương thỏa thuận” vẫn chưa cho biết mức lương.

Mô hình phân nhóm theo hai mốc là 12 tháng kinh nghiệm và trung điểm lương 12 triệu đồng/tháng. Nếu tin có nhiều mức lương, hãy kiểm tra đoạn trích và nhập lại khoảng lương phù hợp vào ô riêng.

[Báo cáo Word của nhóm](03_danh_gia_demo/Bao_Cao_VietJobs_Nhom11.docx)

## Đọc ảnh tin tuyển dụng

Nếu chỉ nhập văn bản, mở VietJobs_IT.html trực tiếp. Để đọc ảnh, dùng Python 3.10 trở lên và chạy lệnh sau trong thư mục `03_danh_gia_demo` hoặc `DACKHM` sau khi ghép.

`python doc_anh.py --gemini`

Nhập khóa Gemini API khi được hỏi hoặc đặt biến môi trường GEMINI_API_KEY. Không lưu khóa vào mã nguồn. Giữ terminal mở, nhấn Ctrl+C để dừng. Mô hình mặc định là gemini-3.1-flash-lite, có thể đổi bằng biến GEMINI_MODEL.

Trên trang tự mở, chọn, kéo thả hoặc dán ảnh PNG, JPEG, WebP tối đa 10 MB. Che thông tin cá nhân trước khi bấm Gửi ảnh tới Gemini. Khi gửi, trình duyệt nén ảnh JPEG chất lượng 0,90, cạnh dài tối đa 1.600 px. Ảnh được gửi tới Google và có thể phát sinh phí. Máy chủ chờ 35 giây, trình duyệt chờ 45 giây mỗi lần. Khi quá hạn, ứng dụng thử lại một lần và có thể phát sinh thêm phí. Bỏ ảnh dừng chờ nhưng không thu hồi yêu cầu đã gửi.

Nếu đọc thất bại, biểu mẫu giữ nguyên. Hãy thử ảnh rõ chữ của một tin hoặc nhập tay. Kiểm tra lương, đơn vị và kinh nghiệm trước khi bấm Phân tích tin.

### Tự kiểm tra

Chạy `python kiem_thu_anh.py` và `node kiem_thu_luong_anh.js` để kiểm tra máy chủ và giao diện bằng phản hồi giả lập. Không cần khóa thật. Có thể thử thủ công với mau_ocr.jpg, kỳ vọng NodeJS Developer, 2 năm và 15–25 triệu.

## Chạy dự án

Mở trực tiếp `03_danh_gia_demo/VietJobs_IT.html` để demo nhập tay ngoại tuyến. Để chạy Python, tại thư mục gốc của kho dùng Python 3.12 trong môi trường riêng.

```bash
python ghep_notebook.py
python -m pip install -r DACKHM/requirements.txt jupyterlab
python -m jupyterlab
```

Chọn DACKHM/VietJobs_IT.ipynb và Run All. Bản ghép chứa 18 ô theo đúng thứ tự. Mỗi phần phụ thuộc vào các ô trước. Các ô 13, 15 và 17 lần lượt xây rừng, đánh giá và triển khai. Thư mục DACKHM là bản tạo lại, có thể bị ghi đè khi ghép. Sửa các notebook nguồn trong ba thư mục trước khi ghép lại.

CSV đã lọc đi kèm có 1.102 tin. Nếu muốn chạy lại từ nguồn, đặt VietJobs.csv trong DACKHM trước khi Run All. Có thể lấy tệp từ gói ngoại tuyến của nhóm hoặc [bản nguồn cố định](https://huggingface.co/datasets/dinhieufam/VietJobs/resolve/ea140511b77935704e93d21c2973b72f46d48902/VietJobs.csv). Xem DACKHM/README.txt sau khi ghép.

## Thực nghiệm và kiểm thử

Nhóm kiểm tra 117 cấu hình của sáu thuật toán. Mỗi lượt ngoài giữ riêng một tập kiểm tra và dùng ba lượt bên trong để chọn tham số. Quá trình chạy lại toàn bộ có thể mất nhiều phút trên CPU. Với 1.102 tin, Random Forest đạt 74,41% cho kinh nghiệm, 81,31% cho lương và 60,34% đúng cả hai. Rừng dùng chung hai nhãn được chọn cho giao diện gồm 21 cây, độ sâu tối đa 18, tối thiểu 2 mẫu mỗi lá. Đánh giá ngoài mẫu áp dụng cho quy trình chọn mô hình. Chưa xác nhận hiệu quả trên tin thực sự để lương thỏa thuận.

| Tệp sau khi ghép | Mục đích |
|---|---|
| PhanBo.png, ThieuDuLieu.csv | Phân bố, ngoại lệ và số trường trống, gồm cả thống kê trước khi lọc |
| TimThamSo.csv | 702 dòng kết quả. outer 1–5 là năm lượt ngoài, 0 là chọn cấu hình triển khai |
| DanhGia5Luot.csv | Điểm đúng cặp train, validation, test và thời gian học theo giây |
| ChiSoTungLop.csv | Precision, recall, F1 và số mẫu từng lớp |
| IT_DanhGia.csv | Dự đoán ngoài mẫu theo mã tin |
| KiemThu.csv, KiemThuJS.json | Kết quả của 20 ca kiểm thử trong Python và JavaScript |

Để kiểm tra lại giao diện, mở terminal trong DACKHM rồi chạy `node kiem_thu.js` bằng Node.js 20 trở lên. Chỉ cần Node.js khi chạy bộ kiểm thử tự động. Chương trình chạy mã của trang HTML với trường nhập mô phỏng, đối chiếu với KiemThu.csv và ghi bốn phiếu SVG. Mở trực tiếp VietJobs_IT.html để thử trên trình duyệt. Ký hiệu G là gốc, D là dự đoán, T là thiếu ngữ cảnh, theo thứ tự kinh nghiệm rồi lương.

Nếu thư mục DACKHM đã có báo cáo cũ mang tên khác, hãy dùng **Bao_Cao_VietJobs_Nhom11.docx**. Khi chạy lại với tệp gốc, sử dụng đúng phiên bản dữ liệu nêu trên để giữ nguyên mã tin.
