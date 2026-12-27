# Cài skill vào Perplexity (Computer)

**Gói dùng:** [humanizer-tieng-viet-perplexity.zip](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-perplexity.zip). Perplexity cần `SKILL.md` nằm ngay ở gốc file zip, nên **không** dùng gói của Claude.

## Cần có
- Gói dịch vụ có Perplexity Computer.
- Tài khoản tổ chức: quản trị viên phải cho phép tải skill lên.
- Giới hạn của Perplexity: file zip tối đa 20 MB và 100 file. Gói này nằm trong cả hai giới hạn.

## Các bước
1. Tải file `humanizer-tieng-viet-perplexity.zip`.
2. Trong Perplexity Computer, mở trang **Plugins** → **Add custom** → **Upload plugin or skill**.
   (Giao diện cũ: **Customize → Skills → Create skill → Upload skill**.)
3. Kéo thả file zip vào.

## Cách dùng
Yêu cầu như bình thường; Computer tự kích hoạt skill theo ngữ cảnh.

## Perplexity Agent API
Tải cùng gói lên làm custom skill trong API Project, rồi tham chiếu bằng ID trong mảng `skills` của request.

## Cập nhật
Xóa skill cũ, tải gói mới lên.

Tham khảo: [How to use Computer Skills](https://www.perplexity.ai/help-center/en/articles/13914413-how-to-use-computer-skills), [What is a skill](https://www.perplexity.ai/help-center/en/articles/2026102602-what-is-a-skill), [Agent API – Skills](https://docs.perplexity.ai/docs/agent-api/skills).
