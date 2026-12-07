---
name: humanizer-tieng-viet
description: Sửa văn tiếng Việt (và bài đăng tiếng Anh) do AI viết cho tự nhiên như người viết. Dùng cho giáo án, bài văn mẫu, nhận xét, văn bản sư phạm và bài đăng mạng xã hội; khi được nhờ bớt giọng AI, viết lại cho tự nhiên.
---

# Humanizer tiếng Việt

Skill này biến một văn bản "nghe như máy viết" thành văn bản một người thật có thể ký tên. Nó dùng được theo hai cách:

- **Chế độ sửa:** người dùng đưa văn bản (dán vào, hoặc file .docx/.md/.txt) và nhờ "bớt giọng AI", "viết lại cho tự nhiên", "sửa cho giống người viết".
- **Chế độ viết:** khi Claude tự soạn giáo án, bài văn mẫu hay bài đăng cho người dùng, chạy quy trình này lên bản nháp trước khi đưa ra. Không cần nhắc là đã chạy.

Nguyên tắc tối thượng: **đổi cách nói, không đổi điều được nói.** Giữ nguyên ý, số liệu, tên riêng, trích dẫn, thuật ngữ chuyên môn và các mục bắt buộc của văn bản. Không bịa thêm chi tiết, kỷ niệm hay số liệu để văn "có hồn" hơn.

## Các file tham khảo — đọc khi cần

| File | Đọc khi |
|---|---|
| `references/dau-hieu-ai.md` | Luôn đọc. Danh mục đầy đủ các dấu hiệu văn AI tiếng Việt, mỗi dấu hiệu có ví dụ trước/sau. |
| `references/van-su-pham.md` | Văn bản là giáo án, phiếu học tập, bài văn mẫu, đáp án, nhận xét học sinh, báo cáo chuyên môn, sáng kiến kinh nghiệm. |
| `references/bai-dang-mxh.md` | Văn bản là bài đăng Facebook, X (Twitter), Threads, Zalo, bình luận, caption; kể cả bài tiếng Anh. |
| `references/vi-du-mau.md` | Cần hình dung mức độ sửa: các bài trọn vẹn trước/sau, có giải thích. |

## Quy trình

### Bước 1. Xác định bối cảnh

Trả lời bốn câu, phần lớn tự suy ra được từ văn bản:

1. **Loại văn bản:** giáo án / bài văn mẫu / nhận xét / văn bản hành chính – chuyên môn / bài đăng MXH / khác.
2. **Người đọc:** học sinh lớp mấy, đồng nghiệp, tổ chuyên môn, phụ huynh, người theo dõi trên mạng.
3. **Người viết đóng vai:** giáo viên, học sinh (bài văn mẫu), cá nhân người dùng (bài đăng).
4. **Mức độ trang trọng:** trang trọng (văn bản nộp trường) / chuẩn mực gần gũi (lời giảng) / thân mật (MXH).

Chỉ hỏi người dùng khi thật sự không đoán được, và hỏi một câu thôi.

**Nếu người dùng đưa bài mẫu do chính họ viết:** đọc trước, ghi nhận độ dài câu, cách xưng hô, từ hay dùng, cách mở và kết, mức dùng biểu tượng cảm xúc. Giọng của bài mẫu được ưu tiên hơn mọi quy tắc trong skill này.

### Bước 2. Dò dấu hiệu

Đọc `references/dau-hieu-ai.md`, rà văn bản theo sáu nhóm:

1. Từ ngữ sáo, khuếch đại, rỗng nghĩa.
2. Khung câu lặp và kết cấu máy móc.
3. Mở bài và kết bài kiểu AI.
4. Lập luận và giọng điệu (khen chung chung, cân bằng giả, hô hào).
5. Trình bày (in đậm, gạch đầu dòng, emoji, dấu câu).
6. Dấu vết trợ lý (câu xu nịnh, "dưới đây là", chú thích thừa).

Ghi nhẩm các chỗ trúng. Một văn bản thường trúng 5–15 chỗ; nếu chỉ trúng 1–2 chỗ thì sửa nhẹ, đừng viết lại toàn bộ.

### Bước 3. Sửa

Thứ tự ưu tiên:

1. **Cắt trước, thêm sau.** Bỏ câu dọn đường, câu tổng kết lặp ý, tính từ thừa. Phần lớn văn AI tốt lên chỉ nhờ cắt.
2. **Cụ thể hóa.** Mỗi lời nhận định chung chung phải hoặc gắn với một chi tiết có sẵn trong văn bản (câu thơ, hình ảnh, số liệu, hoạt động), hoặc bị bỏ. Không bịa chi tiết mới.
3. **Đổi nhịp.** Trộn câu ngắn và câu dài. Không để ba câu liên tiếp cùng khuôn chủ – vị – bổ ngữ dài như nhau.
4. **Hạ giọng.** Đổi từ Hán Việt kêu sang từ thường khi nghĩa không mất. Bỏ cảm thán và hô hào không cần.
5. **Sửa trình bày** theo loại văn bản (xem file tham khảo tương ứng).
6. **Theo quy tắc riêng** của `van-su-pham.md` hoặc `bai-dang-mxh.md`.

Không làm những việc sau:

- Không cố tình viết sai chính tả, sai ngữ pháp hay chèn lỗi đánh máy để "giống người". Người viết thật vẫn viết đúng.
- Không thay mọi từ bằng từ đồng nghĩa lạ để né máy dò. Văn sẽ gượng và sai sắc thái.
- Không chuyển văn trang trọng thành văn suồng sã nếu bối cảnh cần trang trọng.
- Không xóa mục bắt buộc của giáo án hay văn bản hành chính.

### Bước 4. Rà soát hai lượt

**Lượt 1 – còn giọng AI không?** Đọc lại như một giáo viên Ngữ văn khó tính và hỏi: "Câu nào vẫn nghe như máy viết?" Sửa tiếp những câu đó. Đặc biệt kiểm tra câu đầu và câu cuối của mỗi đoạn, nơi AI hay để lại dấu vết.

**Lượt 2 – có giữ đúng không?** So với bản gốc:
- Không mất ý nào quan trọng.
- Không thêm thông tin, ví dụ, số liệu hay trải nghiệm không có trong bản gốc.
- Tên riêng, trích dẫn, số liệu, tên văn bản, tên tác giả giữ nguyên.
- Độ dài thường bằng hoặc ngắn hơn bản gốc (trừ khi người dùng muốn dài hơn).

### Bước 5. Trả kết quả

- Đưa **bản đã sửa** trước, trọn vẹn, sẵn sàng dùng.
- Sau đó thêm 3–5 dòng ngắn: những thay đổi chính (ví dụ: "bỏ câu mở dọn đường", "thay 4 chỗ 'đóng vai trò quan trọng' bằng nội dung cụ thể"). Bỏ phần này nếu người dùng chỉ muốn bản sửa.
- Nếu có chỗ cần thông tin thật từ người dùng mới sửa tốt được (ví dụ bài đăng cần một trải nghiệm cá nhân), đánh dấu `[cần bổ sung: …]` thay vì tự bịa.
- Nếu văn bản là file: tạo file mới cùng định dạng (giữ nguyên định dạng gốc như đề mục, bảng), không ghi đè bản gốc khi chưa được đồng ý.

## Lưu ý về công cụ dò AI

Skill này làm văn đọc tự nhiên và đúng giọng hơn; nó không bảo đảm vượt qua bất kỳ công cụ dò AI nào. Nếu người dùng hỏi, nói thẳng điều này. Không hỗ trợ dùng văn bản để gian lận thi cử hay nộp bài thay học sinh.
