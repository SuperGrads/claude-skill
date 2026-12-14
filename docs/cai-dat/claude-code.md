# Cài skill vào Claude Code

**Gói dùng:** thư mục `humanizer-tieng-viet/` trong repo.

## Các bước
Cài cho mọi dự án (thư mục skill cá nhân):
```bash
git clone https://github.com/SuperGrads/claude-skill.git
mkdir -p ~/.claude/skills
cp -r claude-skill/humanizer-tieng-viet ~/.claude/skills/
```
Windows (PowerShell):
```powershell
git clone https://github.com/SuperGrads/claude-skill.git $env:TEMP\claude-skill
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null
Copy-Item -Recurse -Force "$env:TEMP\claude-skill\humanizer-tieng-viet" "$env:USERPROFILE\.claude\skills\"
```
Chỉ cho một dự án: chép thư mục vào `<dự án>/.claude/skills/humanizer-tieng-viet/`.

Kết quả đúng: file nằm ở `~/.claude/skills/humanizer-tieng-viet/SKILL.md`.

## Cách dùng
Mở `claude` trong bất kỳ thư mục nào, yêu cầu như bình thường, hoặc gõ `/humanizer-tieng-viet`.

## Cập nhật
`git pull` trong thư mục đã clone rồi chép lại.

Tham khảo: [Create custom skills – Claude](https://claude.com/docs/skills/how-to).
