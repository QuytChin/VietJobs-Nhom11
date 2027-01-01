# Kết quả thực nghiệm

| Tệp | Nội dung |
|---|---|
| [IT_DanhGia.csv](IT_DanhGia.csv) | Nhãn thật và dự đoán ngoài mẫu của 1.102 tin |
| [DanhGia5Luot.csv](DanhGia5Luot.csv) | Kết quả huấn luyện, xác thực và kiểm tra theo lượt |
| [ChiSoTungLop.csv](ChiSoTungLop.csv) | Precision, recall, F1 và số mẫu từng lớp |
| [TimThamSo.csv](TimThamSo.csv) | 117 cấu hình × 6 lần chọn tham số. Giá trị outer từ 1 đến 5 ứng với năm lượt đánh giá, 0 ứng với mô hình triển khai. |

## Đối chiếu bốn ảnh tuyển dụng thật

Máy chủ nhận phản hồi HTTP 200 từ Gemini cho cả bốn ảnh ngay lần đầu. Nhóm chạy mã JavaScript của trang với biểu mẫu mô phỏng và ảnh JPEG thật, sau đó đối chiếu với ô 17 của notebook. Kết quả trước khi sửa tay như sau.

| Ảnh | Thông tin đọc từ ảnh | Kết quả phân tích |
|---|---|---|
| 01 · VTC | Tối thiểu 1 năm, 15–30 triệu + thưởng | Giữ cả hai, không gọi Random Forest |
| 02 · transcosmos Java | 5+ năm Java, không nêu mức lương | Ước lượng trung điểm lương từ 12 triệu đồng/tháng |
| 03 · Ominext .NET | UP TO $1500, không nêu số năm | Giữ mức trần, ước lượng trên 1 năm kinh nghiệm (tham khảo) |
| 04 · transcosmos Fresher | Thiếu cả hai | Ước lượng tối đa 1 năm và trung điểm lương dưới 12 triệu đồng/tháng |

Ảnh 03 ghi All Level. Sinh viên vẫn có thể ứng tuyển. Ảnh 04 ghi hai tháng đào tạo, không tính là kinh nghiệm. Cả bốn ảnh được phân luồng đúng, nhưng chưa có nhãn thật để chấm các trường bị thiếu. Kiểm tra lại hình thức làm việc và địa điểm vì Gemini có thể tự điền.

## Cách chọn nhánh Random Forest ở ô 17

Nhóm giữ sáu thuật toán so sánh và huấn luyện thêm hai rừng bằng hàm hoc_rung ở ô 13. Mỗi rừng bổ sung có 41 cây, độ sâu tối đa 8, ít nhất 5 mẫu mỗi lá. Ô 17 dùng lại năm lượt chia theo nhóm trên 1.102 tin. Mỗi lượt chỉ huấn luyện trên bốn phần và đánh giá phần còn lại, sau đó học lại trên toàn bộ dữ liệu để xuất mô hình.

**Tin đã ghi kinh nghiệm**

Khi thiếu lương và có yêu cầu rõ ràng từ 24 tháng, hệ thống dùng chức danh, cấp bậc, dữ liệu bảng và sáu mốc kinh nghiệm 6, 12, 18, 24, 36, 60 tháng. Nhánh này chỉ dự đoán lương. Hệ thống không lấy kinh nghiệm vừa dự đoán làm đầu vào và không dùng thời gian đào tạo.
Trên 544 tin có ít nhất 24 tháng kinh nghiệm theo cột dữ liệu gốc, rừng mới đúng 523 tin (96,14%), rừng chung đúng 522 tin. Rừng mới xếp cả 544 tin vào nhóm từ 12 triệu nên sai cả 21 tin có lương thấp hơn. Kết quả ngang cách luôn chọn nhóm đông nhất. Thử nghiệm này giả định số tháng đã được đọc đúng.

**Tin ngắn hoặc thiếu từ khóa trong từ điển chính**

Nhóm chuẩn hóa dạng số nhiều của chức danh rồi kiểm tra ít nhất một vai trò và hai từ khóa công nghệ khác nhau. Rừng này nhận các cờ chức danh, cấp bậc, công nghệ và dữ liệu bảng. Nếu thiếu bằng chứng, hệ thống vẫn yêu cầu bổ sung nội dung.
Trong 148 tin đủ điều kiện khi chỉ giữ các đặc trưng trên, rừng dự đoán đúng kinh nghiệm ở 115 tin (77,70%) và lương ở 144 tin (97,30%). Với nhóm tối đa một năm, rừng chỉ nhận ra 2 trong 31 tin. Luôn chọn trên một năm sẽ đúng 117 tin. Đây là phép thử rút gọn tin dài, chưa đại diện cho ảnh tuyển dụng ngắn ngoài thực tế.

**Đọc kết quả trên giao diện**

Điểm lớp 1 của ảnh 02 là 0,972 cho trung điểm lương từ 12 triệu. Ở ảnh 03, điểm 0,397 cho nhóm tối đa một năm thấp hơn ngưỡng 0,5 nên kết quả là trên một năm. Điểm của rừng không phải xác suất dự đoán đúng. Không dùng ước lượng này để loại ứng viên.

Lương bằng 0 được coi là thiếu ở ô nhập, trong văn bản và khi nhận dữ liệu từ Gemini. Nếu còn mức hợp lệ trong tin, ứng dụng lấy mức đó trước khi dự đoán. Khoảng 0–15 triệu và kinh nghiệm 0 tháng vẫn được giữ. Trong `DACKHM`, chạy `node kiem_thu.js` để đối chiếu 20 ca và kiểm tra thêm 7 trường hợp biên về lương cùng 7 kiểm tra hai nhánh mới.

Nguồn ảnh theo thứ tự 01–04

- [VTC](https://vtc.org.vn/tin-tuc/tin-tuc/vtc-tuyen-lap-trinh-vien-front-end-back-end--20755)
- [transcosmos Java](https://trans-tech.vn/careers/java-developer/)
- [Ominext](https://vn.linkedin.com/posts/h%C3%A0-nguy%E1%BB%85n-b25828153_%F0%9D%91%89%F0%9D%91%96%F0%9D%91%92%F0%9D%91%90-%F0%9D%91%9B%F0%9D%91%94%F0%9D%91%9C%F0%9D%91%9B-%C4%91%F0%9D%91%9C%F0%9D%91%9B%F0%9D%91%94-%F0%9D%91%9B%F0%9D%91%94%E2%84%8E%F0%9D%91%96%F0%9D%91%92-activity-6557523871883460608-nys1)
- [transcosmos Fresher](https://trans-tech.vn/careers/)
