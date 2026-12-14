# Cài skill vào Google Antigravity (App, CLI, IDE)

**Gói dùng:** thư mục `humanizer-tieng-viet/` trong repo. Antigravity dùng cùng chuẩn SKILL.md nên chép nguyên thư mục là chạy.

## Cài cho mọi dự án
Thư mục `~/.gemini/config/skills/` dùng chung cho App, CLI và IDE.

Windows (PowerShell):
```powershell
git clone https://github.com/SuperGrads/claude-skill.git $env:TEMP\claude-skill
New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\skills" | Out-Null
Copy-Item -Recurse -Force "$env:TEMP\claude-skill\humanizer-tieng-viet" "$env:USERPROFILE\.gemini\config\skills\"
```
macOS/Linux:
```bash
git clone https://github.com/SuperGrads/claude-skill.git /tmp/claude-skill
mkdir -p ~/.gemini/config/skills
cp -r /tmp/claude-skill/humanizer-tieng-viet ~/.gemini/config/skills/
```

## Chỉ cho một dự án
Chép thư mục vào `<thư mục dự án>/.agents/skills/humanizer-tieng-viet/`.

## Cách gọi
- Agent tự dùng skill khi thấy phù hợp, hoặc nêu tên skill trong lời nhắn.
- App: gõ `/humanizer-tieng-viet`.
- CLI: gõ `/humanizer-tieng-viet`; nếu vừa cài giữa phiên thì chạy `/skills reload` hoặc mở cuộc trò chuyện mới.
- IDE: xem skill đang bật trong menu **Customizations** ở khung agent.

## Cập nhật
`git pull` trong thư mục đã clone rồi chép lại.

Tham khảo: [Agent skills – Antigravity](https://antigravity.google/docs/skills).
