# Dùng skill với ChatGPT Go

Bảng giá của ChatGPT ghi gói Go có Skills, nhưng có tài khoản Go vẫn chưa hiện mục này. Bạn kiểm tra tài khoản trước rồi chọn một trong hai cách dưới đây.

## Kiểm tra tài khoản
1. Mở **ứng dụng ChatGPT trên máy tính**. Skill tự tải lên chạy trong ứng dụng này, nên mở bằng trình duyệt hay điện thoại có thể không thấy.
2. Ở thanh bên chọn **Plugins**, rồi tìm thẻ **Skills**.

| | Có thẻ Skills: Cách 1 | Không có: Cách 2 (Project) |
|---|---|---|
| Bản dùng | Bản đầy đủ: 15 chế độ, 84 giọng | Bản gọn: các chế độ chính, các giọng hay dùng (trường học, hành chính, Đảng, công ty, kỹ thuật, mạng xã hội) |
| Dùng ở đâu | Ứng dụng ChatGPT trên máy tính | Web và điện thoại, trong Project bạn tạo |

## Cách 1: tải lên thẻ Skills
1. Tải [humanizer-tieng-viet.zip](https://github.com/SuperGrads/claude-skill/raw/main/humanizer-tieng-viet.zip), không cần giải nén.
2. Trong thẻ **Skills**, chọn **Add** (hoặc **Create**) → **Upload from your computer**, chọn file zip.
3. Đợi ChatGPT quét xong, mở cuộc trò chuyện mới rồi nhắn như bình thường, ví dụ "bớt giọng AI cho bài này". Nếu ChatGPT không tự dùng skill, gõ `@` và chọn `humanizer-tieng-viet`.

Nếu ChatGPT không nhận file zip, chuyển sang Cách 2.

## Cách 2: dùng Project
Giao diện tiếng Việt có thể gọi Project là "Dự án".

1. Tải [humanizer-tieng-viet-gon.md](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-gon.md). Bấm thẳng vào link chỉ mở ra trang chữ, nên trên máy tính hãy bấm chuột phải rồi chọn lưu liên kết (**Save link as…**), còn trên điện thoại thì nhấn giữ link rồi chọn tải xuống.
2. Ở thanh bên của ChatGPT, rê chuột vào **Projects** rồi bấm dấu **+** (trên điện thoại chỉ cần bấm **+**), đặt tên, ví dụ "Sửa văn", và chọn **Create project**.
3. Thêm file vừa tải vào Project. Hay viết báo cáo, luận văn, công văn thì thêm cả [humanizer-tieng-viet-kho.md](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-kho.md), kho đoạn mẫu của 33 loại văn bản.
4. Mở menu **•••** ở góc trên bên phải → **Project settings**, dán đoạn sau vào ô **Instructions**:

   ```text
   Khi tôi nhờ sửa văn cho bớt giọng AI, chấm giọng AI, chuyển loại văn bản, đổi vai hoặc đổi xưng hô, hãy đọc hết file humanizer-tieng-viet-gon.md trong Project này rồi làm theo. Có file humanizer-tieng-viet-kho.md thì trước khi viết, tìm đúng phần LOẠI của văn bản đó mà đọc. Giữ đúng sự việc, số liệu và tên riêng trong bài của tôi. Chỗ nào thiếu thông tin thì ghi [cần bổ sung: …], không tự bịa.
   ```

5. Khi cần sửa văn, mở cuộc trò chuyện mới trong Project này rồi dán bài vào. Cuộc trò chuyện nằm ngoài Project sẽ không dùng file.

## Cho bài giống bạn hơn
Thêm vào Project (hoặc dán ngay trong cuộc trò chuyện) 2–3 bài bạn tự viết, chưa qua AI, cùng loại với bài hay nhờ sửa, rồi nhắn "học giọng của tôi từ mấy bài này". Lưu phần hồ sơ giọng ChatGPT trả về thành một file trong Project để lần sau khỏi làm lại.

## Cập nhật
- Cách 1: xóa skill cũ trong thẻ Skills, tải file zip mới lên.
- Cách 2: xóa file cũ trong Project, thêm file mới. Phần Instructions giữ nguyên.

## Lỗi thường gặp
- *Đã làm theo Cách 2 mà ChatGPT vẫn sửa như trước:* xem lại cuộc trò chuyện có nằm trong Project không, rồi nhắc thẳng "đọc hết file humanizer-tieng-viet-gon.md và sửa lại bài này theo file".
- *Bản gọn thiếu loại văn bản bạn cần:* thay bằng [humanizer-tieng-viet-mot-file.md](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-mot-file.md) và sửa tên file trong phần Instructions. File này dài khoảng 40.000 chữ nên ChatGPT có thể đọc sót; khi nhờ, hãy nói rõ loại văn bản cần viết.

Tham khảo: [Build skills – OpenAI](https://learn.chatgpt.com/docs/build-skills), [Bảng giá ChatGPT](https://chatgpt.com/pricing) (xem tháng 12/2026).
