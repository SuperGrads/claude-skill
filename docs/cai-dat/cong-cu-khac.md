# Công cụ khác đọc định dạng SKILL.md

Skill theo chuẩn mở Agent Skills (agentskills.io), nên nhiều công cụ khác cũng dùng được. Chọn gói theo cách công cụ nhận skill:

| Công cụ nhận | Dùng gói |
|---|---|
| File zip có **thư mục** skill bên trong | [humanizer-tieng-viet.zip](https://github.com/SuperGrads/claude-skill/raw/main/humanizer-tieng-viet.zip) |
| File zip có `SKILL.md` ở **gốc** | [humanizer-tieng-viet-perplexity.zip](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-perplexity.zip) |
| Chỉ **một file** `.md` | [humanizer-tieng-viet-mot-file.md](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-mot-file.md) hoặc [humanizer-tieng-viet-gon.md](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-gon.md) |
| Nhiều file `.md` rời | một trong hai file trên, kèm [humanizer-tieng-viet-kho.md](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-kho.md) để có kho đoạn mẫu |
| Chép **thư mục** vào ổ đĩa (công cụ lập trình, agent chạy trên máy) | thư mục `humanizer-tieng-viet/` trong repo, chép vào thư mục skill của công cụ |
| Chỉ có ô **hướng dẫn tùy chỉnh** giới hạn độ dài | dán nội dung [humanizer-tieng-viet-gon.md](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-gon.md); nếu vẫn quá dài, dán phần đầu tới hết mục 2 (Quy trình, Nối ý) và bảng đầu của mục 3 (Dấu hiệu) |

Mẹo: không biết công cụ cần gói nào thì thử file zip đầy đủ trước, báo lỗi cấu trúc thì thử gói SKILL.md ở gốc, cuối cùng mới dùng bản một file.
