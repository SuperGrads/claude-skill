# Cài skill vào Claude (claude.ai, ứng dụng máy tính, điện thoại)

**Gói dùng:** [humanizer-tieng-viet.zip](https://github.com/SuperGrads/claude-skill/raw/main/humanizer-tieng-viet.zip) (bản đầy đủ, không cần giải nén).

## Cần có
- Tài khoản Claude có tính năng Skills. Với tài khoản tổ chức, quản trị viên phải cho phép skill tự tải lên.

## Các bước
1. Tải file `humanizer-tieng-viet.zip`.
2. Mở **Customize → Skills** trên claude.ai hoặc ứng dụng máy tính (đường dẫn: claude.ai/customize/skills).
3. Chọn thêm skill, tải file zip lên.
4. Bật skill.

File zip phải chứa **thư mục** `humanizer-tieng-viet/` ở cấp trên cùng, bên trong có `SKILL.md`. Gói trên đã đóng đúng như vậy; đừng giải nén rồi nén lại các file bên trong.

## Cách dùng
- Dán văn bản và nói "bớt giọng AI cho bài này", "bài này có giống AI viết không?", "chuyển thành công văn"… Claude tự gọi skill khi yêu cầu khớp mô tả.
- Hoặc gõ `/humanizer-tieng-viet` rồi dán văn bản.

## Cập nhật bản mới
Tải file zip mới, xóa skill cũ trong **Customize → Skills**, tải bản mới lên. Skill không tự cập nhật từ GitHub.

## Lỗi thường gặp
- *Không nhận skill:* kiểm tra file zip có thư mục `humanizer-tieng-viet/` ở ngoài cùng (không phải `SKILL.md` nằm trơ ở gốc).
- *Claude không tự dùng skill:* kiểm tra skill đã bật; gọi thẳng bằng `/humanizer-tieng-viet`.

Tham khảo: [Create custom skills – Claude](https://claude.com/docs/skills/how-to).
