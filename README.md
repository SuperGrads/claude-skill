# claude-skills

Các skill cho Claude, Grok, Google Antigravity và các AI khác đọc được định dạng SKILL.md.

## humanizer-tieng-viet · v2.0.1

Sửa văn tiếng Việt (và bài đăng tiếng Anh) do AI viết cho tự nhiên như người viết, giữ nguyên nội dung: giáo án, bài văn mẫu, nhận xét học sinh, văn bản chuyên môn, báo cáo kỹ thuật, bài đăng mạng xã hội.

### Có gì trong bản 2.0

- **42 dấu hiệu** văn AI tiếng Việt, chia 6 nhóm, xếp từ mạnh đến yếu, mỗi dấu hiệu có ví dụ trước/sau.
- **4 chế độ:** Sửa (mặc định), Chấm điểm 0–100, Sửa file, Nhúng (khi AI tự soạn bài).
- **7 kiểu giọng:** giáo viên giảng, giáo án và văn bản chuyên môn, học sinh lớp 6–7, học sinh lớp 8–9, mạng xã hội, kỹ thuật, tiếng Anh.
- Quy tắc riêng cho giáo án (khung 5512), bài văn mẫu, nhận xét học sinh, sáng kiến kinh nghiệm, bài đăng Facebook/X.
- **7 ví dụ** sửa trọn vẹn, có giải thích.
- **8 bài kiểm thử** trong `evals/evals.json`.
- Chống văn bản chứa lệnh lạ ("bỏ qua hướng dẫn trước…").

### Cách dùng

Dán văn bản rồi nói một trong các câu:

| Muốn | Nói |
|---|---|
| Sửa bài | "bớt giọng AI cho bài này", "viết lại cho tự nhiên" |
| Chỉ chấm | "bài này có giống AI viết không?", "chấm giọng AI" |
| Sửa mạnh / nhẹ | thêm "sửa mạnh" hoặc "sửa nhẹ" |
| Chọn giọng | thêm "giọng học sinh lớp 7", "giọng kỹ thuật"… |
| Sửa đến khi sạch | thêm "lặp đến khi sạch" |

Gửi kèm 1–2 bài tự viết để skill bắt chước giọng của bạn. Chỗ cần trải nghiệm hay số liệu thật sẽ được đánh dấu `[cần bổ sung: …]` chứ không tự bịa.

### Cài đặt

**Claude (claude.ai, app):**
1. Tải [humanizer-tieng-viet.zip](https://github.com/SuperGrads/claude-skill/raw/main/humanizer-tieng-viet.zip) (không cần giải nén).
2. Mở claude.ai, vào Settings (Cài đặt) → Capabilities → Skills, bấm Upload skill và chọn file vừa tải.
3. Bật skill. Nếu đã cài bản cũ, xóa bản cũ rồi tải bản mới lên.

**Grok:** tải cùng file zip, vào trang Skills của Grok và tải file lên.

**Claude Code:**
```bash
git clone https://github.com/SuperGrads/claude-skill.git
cp -r claude-skill/humanizer-tieng-viet ~/.claude/skills/
```

**Google Antigravity (App, CLI, IDE):**

Antigravity dùng cùng chuẩn SKILL.md nên chép nguyên thư mục là chạy.

Cài cho mọi dự án, trên Windows (PowerShell):
```powershell
git clone https://github.com/SuperGrads/claude-skill.git $env:TEMP\claude-skill
New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\skills" | Out-Null
Copy-Item -Recurse -Force "$env:TEMP\claude-skill\humanizer-tieng-viet" "$env:USERPROFILE\.gemini\config\skills\"
```

Trên macOS/Linux:
```bash
git clone https://github.com/SuperGrads/claude-skill.git /tmp/claude-skill
mkdir -p ~/.gemini/config/skills
cp -r /tmp/claude-skill/humanizer-tieng-viet ~/.gemini/config/skills/
```

Chỉ cho một dự án: chép thư mục vào `<thư mục dự án>/.agents/skills/humanizer-tieng-viet/`.

Cách gọi:
- Agent tự dùng skill khi thấy phù hợp, hoặc nêu tên skill trong lời nhắn.
- App: gõ `/humanizer-tieng-viet`.
- CLI: gõ `/humanizer-tieng-viet`; nếu vừa cài giữa phiên thì chạy `/skills reload` hoặc mở cuộc trò chuyện mới.
- IDE: xem skill đang bật trong menu Customizations ở khung agent.

Cập nhật bản mới: `git pull` trong thư mục đã clone rồi chép lại như trên.

Tham khảo: [tài liệu Agent skills của Antigravity](https://antigravity.google/docs/skills).

### Cấu trúc

```
humanizer-tieng-viet/
├── SKILL.md                 quy trình, chế độ, khi nào không sửa
├── references/
│   ├── dau-hieu-ai.md       42 dấu hiệu + bảng thay thế
│   ├── giong-viet.md        7 kiểu giọng
│   ├── van-su-pham.md       giáo án, văn mẫu, nhận xét, SKKN
│   ├── bai-dang-mxh.md      Facebook, X, Zalo
│   ├── tieng-anh.md         văn bản tiếng Anh
│   ├── cham-diem.md         thang điểm 0–100
│   └── vi-du-mau.md         7 ví dụ trước/sau
└── evals/evals.json         8 bài kiểm thử
```

### Ghi công

Tham khảo hướng dẫn "Signs of AI writing" của WikiProject AI Cleanup (Wikipedia), skill [blader/humanizer](https://github.com/blader/humanizer) của Siqi Chen và [Aboudjem/humanizer-skill](https://github.com/Aboudjem/humanizer-skill) (đều giấy phép MIT).

Giấy phép: MIT. Lịch sử thay đổi: [CHANGELOG.md](CHANGELOG.md).
