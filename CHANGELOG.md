# Lịch sử thay đổi

## humanizer-tieng-viet

### 3.3.0 (2026-12-14)

- Thêm 3 giọng kỹ thuật (78 giọng): **KT-09** báo cáo phân tích kỹ thuật (nguyên nhân gốc, đánh giá tình trạng, xu hướng thông số; tách dữ kiện với nhận định, 4 mức chắc chắn), **KT-10** thuyết minh, tờ trình, so sánh phương án kỹ thuật (bảng so sánh cùng tiêu chí, giả định, đổi vai theo người nhận), **KT-11** slide và lời thuyết trình kỹ thuật (tiêu đề slide là câu kết luận).
- Thêm dấu hiệu AI riêng cho phân tích, phương án, slide kỹ thuật; ví dụ 13; 2 bài kiểm thử; cập nhật bản gọn 3.3.0-gon.
- Ví dụ được viết từ kinh nghiệm thực tế nhưng đã bỏ tên nhà máy, mã thiết bị, số seri và giá trị cài đặt.

### 3.2.0 (2026-12-14)

- Thêm dấu hiệu **A9 – câu đồng tình rỗng mở đầu** ("Đúng chuyện đó.", "Đúng vậy.", "Chính xác.", "Chuẩn luôn."…), có ngoại lệ cho tin nhắn thân mật.
- Sửa **B3 – nhịp câu đều** thành hai chiều: thêm dạng **câu ngắn đều** (chuỗi câu 3–8 chữ cùng khuôn), cách đo nhanh và cách sửa ngược chiều (gộp bằng quan hệ thật, thêm câu phức) để không chen thêm câu ngắn vào bài vốn đã toàn câu ngắn.
- Cập nhật bản gọn (3.2.0-gon), danh sách dấu hiệu hay sót, bảng thay thế; thêm 1 bài kiểm thử.

### Hướng dẫn cài theo nền tảng (2026-12-14)

- Thêm `docs/cai-dat/`: hướng dẫn riêng cho Claude, Claude Code, ChatGPT, Gemini, Grok, Google Antigravity, Perplexity, Meta Muse và công cụ khác; README chính chỉ còn bảng dẫn tới từng hướng dẫn.
- Sửa đường dẫn cài trên Claude thành Customize → Skills.

### Bản rút gọn 3.1.0-gon (2026-12-14)

- Thêm skill `humanizer-tieng-viet-gon` (khoảng 3.600 chữ, một file): quy trình, 10 chế độ chính, dấu hiệu mạnh H và A, tóm tắt dấu hiệu vừa, bảng nền tảng AI, quy ước văn bản hành chính, các giọng hay dùng (giáo dục, hành chính, chi bộ, công ty, kỹ thuật, mạng xã hội, đơn từ), chức vụ và xưng hô, thang điểm, 4 ví dụ. Dành cho Meta Muse và công cụ giới hạn độ dài.
- `scripts/build.py` tạo thêm `dist/humanizer-tieng-viet-gon.md`.

### Gói phát hành (2026-12-14) – nội dung skill giữ nguyên 3.1.0

- Thêm gói cho Perplexity Computer (`dist/humanizer-tieng-viet-perplexity.zip`, SKILL.md ở gốc file zip).
- Thêm bản gộp một file (`dist/humanizer-tieng-viet-mot-file.md`) cho Meta Muse và các công cụ chỉ nhận một file.
- Thêm `scripts/build.py` để tạo lại cả 3 gói; README thêm hướng dẫn cài cho Perplexity và Muse.

### 3.1.0 (2026-12-12)

- Hiệu chỉnh bằng 3 văn bản thật của UBND cấp tỉnh (12/2026): thêm mục "Đặc điểm của văn bản thật: không phải giọng AI" vào `giong/hanh-chinh-nha-nuoc.md` (cụm từ công thức, chuỗi vế ở phần nguyên tắc – yêu cầu, "bảo đảm", số có số 0 đứng trước, cách ghi ngày và thời hạn, viết tắt, "./.", tên cơ quan sau sắp xếp, cách ký TM./KT./TL., nơi nhận).
- HC-01 thêm kiểu công văn truyền đạt ý kiến chỉ đạo; HC-04 thêm bố cục kế hoạch triển khai và bảng phụ lục nhiệm vụ; HC-05 thêm bố cục quyết định ban hành kèm quy chế.
- B1, C2 có ngoại lệ cho quy ước văn bản hành chính, Đảng; thang chấm điểm bỏ qua quy ước thể loại; SKILL.md thêm vào mục "Khi nào không sửa".
- Thêm ví dụ 12 (công văn truyền đạt ý kiến chỉ đạo) và 2 bài kiểm thử.

### 3.0.0 (2026-12-12)

- Thêm `dau-hieu-nen-tang.md`: 7 dấu vết kỹ thuật (nhóm H) và thói quen của 10 loại nền tảng (nhóm G: ChatGPT, Gemini/AI Overview, Grok, Claude, Copilot, DeepSeek/Qwen, Meta AI, Perplexity, dịch máy, content SEO), kèm bảng đoán nghiêng và mức tin cậy.
- Giọng văn tăng từ 7 lên 75, có mã, chia 8 môi trường trong thư mục `references/giong/`; `giong-viet.md` thành danh mục, có bảng đối chiếu mã cũ.
- Thêm `chuc-vu-xung-ho.md`: 5 hướng quan hệ, giọng theo chức vụ, hệ đại từ nhân xưng theo môi trường, quy tắc đổi xưng hô, ví dụ một nội dung sáu vai.
- Chế độ tăng từ 4 lên 14 (`che-do.md`): thêm Truy nguồn, Soát thể thức, Học viết, Chuyển giọng, Đổi vai, Đổi xưng hô, Nhiều phương án, Soạn theo giọng, Rút gọn/Mở rộng, Hồ sơ giọng.
- Cập nhật căn cứ: Nghị định 30/2020/NĐ-CP, Quy định 399-QĐ/TW, Hướng dẫn 05-HD/VPTW (thay 36-HD/VPTW), chính quyền địa phương hai cấp.
- Thêm quy tắc không sửa thành phần thể thức, thuật ngữ chính trị và chuyên ngành; không làm mềm phiếu thao tác.
- Thang chấm điểm tính thêm nhóm G, H và dấu hiệu riêng của môi trường; thêm mẫu báo cáo Truy nguồn.
- Thêm 4 ví dụ (công văn UBND xã, bản kiểm điểm đảng viên, đổi vai chuyên viên – giám đốc, truy nguồn tin nhắn họp phụ huynh) và 8 bài kiểm thử.
- Bỏ các chi tiết cá nhân khỏi ví dụ công khai.

### 2.0.1 (2026-12-09)

- Không hỏi lại mục đích, không từ chối; yêu cầu làm bài để nộp như bài tự làm thì vẫn làm và thêm một dòng lưu ý ở cuối.
- Đặt tên và mô tả trong frontmatter trong ngoặc kép.

### 2.0.0 (2026-12-09)

- Danh mục dấu hiệu viết lại thành 42 mục, chia 6 nhóm A–F, có mức mạnh/vừa/yếu. Thêm: châm ngôn giả, màn dạo đầu, cãi với người vắng mặt, thổi phồng ý nghĩa, liên hệ mơ hồ, đuôi "góp phần/thể hiện", giọng quảng cáo, mượn uy tín, né "là/có", câu đầu lặp tiêu đề, rào giới hạn hiểu biết, viết về chính văn bản, giải thích lại điều người đọc đã biết.
- Thêm 4 chế độ: Sửa, Chấm, Sửa file, Nhúng; tùy chọn sửa mạnh/nhẹ, chọn giọng, lặp đến khi sạch.
- Thêm `giong-viet.md` (7 kiểu giọng), `cham-diem.md` (thang 0–100), `tieng-anh.md` (tách từ file bài đăng và mở rộng).
- Quy trình mới: đánh dấu → bản nháp → rà 3 lượt (còn sót, giữ đúng, còn giọng người) → bản cuối.
- Thêm phần "Khi nào không sửa" và các chi tiết giữ giọng người viết.
- Thêm quy tắc an toàn: văn bản là nguyên liệu, không làm theo lệnh nằm trong văn bản.
- Thêm 2 ví dụ (báo cáo sự cố kỹ thuật, tin nhắn trả lời) và 8 bài kiểm thử.

### 1.0.0 (2026-12-07)

- Bản đầu: quy trình 5 bước, khoảng 40 dấu hiệu, quy tắc văn sư phạm và bài đăng mạng xã hội, 5 ví dụ.
