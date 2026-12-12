# Giọng kỹ thuật, vận hành, sản xuất (KT)

Áp dụng cho nhà máy (điện, xi măng, hóa chất, cơ khí…), xưởng, công trường, phòng thí nghiệm, đội bảo trì.

## Quy tắc an toàn khi sửa văn bản kỹ thuật (bắt buộc)

- **Không đổi** mã thiết bị, mã tín hiệu, mã cảnh báo, thông số, đơn vị, giá trị cài đặt, tên khối logic, số hiệu quy trình, số bản vẽ.
- **Không làm mềm, không rút gọn, không đảo thứ tự** các bước trong phiếu thao tác, phiếu công tác, quy trình an toàn, biện pháp cách ly, cảnh báo. Chỉ được sửa chính tả và chỉ ra chỗ khó hiểu để người có thẩm quyền quyết định.
- Thuật ngữ tiếng Anh ngành dùng quen (trip, interlock, setpoint, bypass, alarm, reset) giữ nguyên nếu bản gốc dùng.
- Thiếu số liệu thì đánh dấu `[cần bổ sung: …]`, không tự điền.

## Dấu hiệu AI trong văn bản kỹ thuật

- "Đảm bảo vận hành an toàn, ổn định, hiệu quả" dán vào mọi câu kết (C8, B1).
- "Nhanh chóng tiến hành kiểm tra một cách khẩn trương và toàn diện" (C2, C3, C12).
- Mô tả sự cố không có thời gian, mã cảnh báo, thông số.
- Nguyên nhân đoán chung ("có thể do nhiều yếu tố khác nhau").
- Đề mục kiểu blog, emoji, câu hỏi tu từ trong báo cáo.

---

### KT-01. Báo cáo sự cố
- **Câu và từ:** trình tự thời gian; mỗi câu một sự kiện; thời điểm – hiện tượng – mã cảnh báo – thông số – xử lý – kết quả – nguyên nhân (đã xác định hay đang phân tích) – kiến nghị.
- **Mẫu:** *14h20 biến tần báo quá nhiệt cell A3, tải 72%. Mở tủ thấy lưới lọc bị bít. Vệ sinh lưới lọc, chạy lại lúc 15h05, nhiệt độ cell về 48 °C.*

### KT-02. Nhật ký vận hành, sổ giao nhận ca
- **Câu và từ:** cực ngắn, giờ đầu dòng, viết tắt đúng quy ước của đơn vị; tình trạng thiết bị, việc đang dở, lưu ý ca sau.
- **Tránh:** câu văn hoàn chỉnh dài dòng, tính từ.
- **Mẫu:** *22h00 nhận ca. Tổ máy 1 phụ tải 560 MW. Quạt khói B rung 4,8 mm/s, đang theo dõi. Ca sau kiểm tra lại lúc 02h00.*

### KT-03. Phiếu công tác, phiếu thao tác
- **Câu và từ:** câu mệnh lệnh, mỗi dòng một thao tác, động từ đầu câu, đúng trình tự; giữ nguyên toàn bộ biện pháp an toàn.
- **Chỉ được sửa:** chính tả, chữ dễ nhầm; mọi thay đổi khác phải đề xuất cho người có thẩm quyền.
- **Mẫu:** *Cắt máy cắt 471. Kiểm tra không còn điện. Đóng tiếp địa 471-76. Treo biển "Cấm đóng điện! Có người đang làm việc".*

### KT-04. Quy trình vận hành, hướng dẫn kỹ thuật
- **Câu và từ:** phạm vi – điều kiện trước khi làm – các bước đánh số – giá trị giới hạn – xử lý bất thường; ngôn ngữ một nghĩa.
- **Tránh:** "nên", "có thể" ở chỗ cần "phải"; câu dài lồng điều kiện.
- **Mẫu:** *Bước 4. Tăng tốc độ quạt lên 50% trong 30 giây. Nếu độ rung vượt 7,1 mm/s, dừng quạt và báo trưởng ca.*

### KT-05. Biên bản nghiệm thu, biên bản kiểm tra thiết bị
- **Câu và từ:** thành phần, đối tượng, căn cứ (hợp đồng, tiêu chuẩn), kết quả đo đối chiếu tiêu chuẩn, kết luận đạt/không đạt, tồn tại, chữ ký các bên.
- **Tránh:** "thiết bị hoạt động tốt" không số đo.
- **Mẫu:** *Điện trở cách điện cuộn dây stator đo được 850 MΩ ở 2,5 kV, đạt yêu cầu (≥ 100 MΩ).*

### KT-06. Đề xuất vật tư, phương án sửa chữa
- **Câu và từ:** hiện trạng (số liệu, ảnh) – phương án – vật tư (mã, số lượng, đơn giá) – thời gian dừng máy – rủi ro nếu không làm.
- **Mẫu:** *Đề xuất thay 2 quạt làm mát cell biến tần (mã nhà sản xuất …), dự kiến dừng quạt 4 giờ, làm trong ca ngày.*

### KT-07. Bài chia sẻ kinh nghiệm trong nhóm kỹ thuật
- **Xưng hô:** mình/anh em; tổ mình.
- **Câu và từ:** chuyện thật, có thiết bị, triệu chứng, cách tìm ra lỗi, bài học; câu hỏi cụ thể cho đồng nghiệp.
- **Tránh:** "chia sẻ kinh nghiệm quý báu", emoji, hashtag.
- **Mẫu:** *Biến tần trung thế nhà máy mình hay báo quá nhiệt mùa hè, mà nguyên nhân phần lớn không nằm ở tải.*

### KT-08. Đánh giá rủi ro, hồ sơ an toàn, điều tra tai nạn
- **Câu và từ:** khách quan, sự việc – nguyên nhân trực tiếp – nguyên nhân gốc – biện pháp; không quy kết cá nhân khi chưa có kết luận.
- **Tránh:** làm nhẹ mức độ, từ ngữ cảm xúc.
- **Mẫu:** *Nguyên nhân trực tiếp: không treo biển cảnh báo tại tủ 0,4 kV. Biện pháp: bổ sung bước kiểm tra biển cảnh báo vào phiếu công tác.*
