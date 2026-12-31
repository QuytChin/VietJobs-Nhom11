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

Nếu chỉ nhập văn bản, mở trực tiếp VietJobs_IT.html, không cần Internet hay khóa. Khi mở trực tiếp, bạn có thể xem trước ảnh. Để đọc chữ, mở terminal tại thư mục chứa HTML và chạy một trong hai cách sau. Trên Windows có thể thay python bằng py.

1. Đọc trên máy. Cài Python 3.10 trở lên và Tesseract OCR, thêm thư mục chứa tesseract.exe vào PATH trên Windows. Kiểm tra bằng tesseract --list-langs. Nên có vie và eng cho tin tiếng Việt. Chạy `python doc_anh.py`. Chọn Tesseract trên máy rồi bấm Đọc trên máy. Chữ được đưa vào ô mô tả. Kiểm tra lại nội dung, bổ sung chức danh, địa điểm và hình thức trước khi phân tích.
2. Đọc qua Gemini. Chạy `python doc_anh.py --gemini` rồi nhập khóa khi terminal hỏi. Có thể đặt GEMINI_API_KEY trước khi chạy. Không ghi khóa vào mã nguồn, ảnh hay README. Mặc định dùng gemini-3.1-flash-lite, có thể đổi bằng biến GEMINI_MODEL nếu tài khoản dùng mô hình khác hỗ trợ ảnh. Trang tự mở chọn sẵn Gemini qua Internet. Bấm Gửi ảnh tới Gemini để gửi ảnh đã nén đến Google. Che thông tin cá nhân trước. Có thể phát sinh phí hoặc giới hạn lượt. Kiểm tra các trường được điền, đặc biệt khi ảnh chứa nhiều vị trí.

Trước khi gửi, trang thu cạnh dài của ảnh xuống tối đa 780 px, không phóng to ảnh nhỏ, rồi nén JPEG ở mức chất lượng 0,70. Máy chủ chờ Gemini 35 giây và mỗi lần gọi từ trang có giới hạn 45 giây. Nếu hết giờ, trang tự thử lại đúng một lần. Lần gửi lại có thể phát sinh phí. Những lỗi khác như sai khóa không kích hoạt gửi lại tự động.

Nếu Gemini vẫn lỗi, chọn OK để đọc lại ảnh gốc bằng Tesseract trên máy (cạnh dài tối đa 1.800 px, chất lượng 0,92) hoặc Hủy để giữ nguyên biểu mẫu. Bấm Bỏ ảnh để dừng chờ, thao tác này không thu hồi yêu cầu đã gửi tới Google. Tesseract cần cài đặt riêng. Nếu ảnh chứa nhiều chữ nhỏ, hãy cắt riêng từng tin để đọc rõ hơn.

Dùng trang 127.0.0.1 tự mở hoặc đường dẫn in trong terminal. Giữ cửa sổ lệnh mở và nhấn Ctrl+C để dừng. Nếu có khóa đã lưu bằng bản thử trước đây, hãy mở lại HTML cập nhật ở đúng vị trí cũ để xóa mục vj_gemini_key hoặc xóa dữ liệu trang trong trình duyệt.

Chọn ảnh PNG, JPEG hoặc WebP tối đa 10 MB, kéo thả hoặc nhấp vào khung rồi dán bằng Ctrl+V. Xem trước chưa gửi ảnh. Sau khi đọc thành công, nội dung mới thay biểu mẫu cũ. Bấm Phân tích tin để giữ thông tin có sẵn và chỉ ước lượng trường còn thiếu. Kiểm tra trường trích từ ảnh trước khi tin vào nhãn “Tin gốc”. Random Forest vẫn dùng văn bản và bảng, không nhận điểm ảnh trực tiếp.

### Tự kiểm tra

Dùng mau_ocr.jpg, ảnh minh họa dựng từ tin 17395, với Tesseract có eng. Kỳ vọng đọc được NodeJS, 2 năm và 15–25 triệu. Chạy `python kiem_thu_anh.py` để kiểm tra 9 ca, gồm OCR thật trên ảnh mẫu và phản hồi Gemini giả lập. Không cần khóa khi chạy kiểm thử. Các ca này không đo độ chính xác OCR trên tập tin thực tế. Chạy node kiem_thu_luong_anh.js để kiểm tra thêm 8 tình huống giao diện với mạng mô phỏng, gồm thử lại, đồng ý, từ chối và hủy. Bài kiểm tra riêng dùng Gemini thật qua máy chủ cục bộ đã nhận HTTP 200 ngay lượt đầu. Với ảnh mẫu 780 × 241 px, ứng dụng điền đúng NodeJS Developer, 2 năm và 15–25 triệu. Thử nghiệm này dùng mã JavaScript của trang với các phần tử biểu mẫu mô phỏng. Kết quả trên một ảnh không đại diện cho mọi tin.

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
