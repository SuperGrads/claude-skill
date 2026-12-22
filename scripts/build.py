#!/usr/bin/env python3
"""Đóng gói skill humanizer-tieng-viet thành 3 dạng.

1. humanizer-tieng-viet.zip              thư mục skill bên trong (Claude, Grok, Antigravity, Claude Code)
2. dist/humanizer-tieng-viet-perplexity.zip   SKILL.md nằm ngay ở gốc file zip (Perplexity Computer)
3. dist/humanizer-tieng-viet-mot-file.md      gộp mọi file vào một file .md (bản đầy đủ, công cụ chỉ nhận một file)
4. dist/humanizer-tieng-viet-gon.md           bản rút gọn viết tay (humanizer-tieng-viet-gon/SKILL.md), cho Meta Muse

Chạy từ thư mục gốc repo:  python3 scripts/build.py
"""
import os
import re
import shutil
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = "humanizer-tieng-viet"
SRC = os.path.join(ROOT, SKILL)
DIST = os.path.join(ROOT, "dist")


def skill_files():
    out = []
    for d, _, fs in os.walk(SRC):
        if "__pycache__" in d:
            continue
        for f in sorted(fs):
            p = os.path.join(d, f)
            out.append((p, os.path.relpath(p, SRC)))
    return sorted(out, key=lambda x: (x[1] != "SKILL.md", x[1]))


def build_zip(path, prefix):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for p, rel in skill_files():
            z.write(p, os.path.join(prefix, rel) if prefix else rel)


def build_single_md(path):
    files = [(p, rel) for p, rel in skill_files() if rel.endswith(".md")]
    skill_md = open(os.path.join(SRC, "SKILL.md"), encoding="utf-8").read()
    fm = re.match(r"^---\n.*?\n---\n", skill_md, re.S).group(0)
    parts = [fm]
    parts.append(
        "> **Bản một file.** Đây là toàn bộ skill gộp lại trong một file, cho các công cụ chỉ nhận "
        "một file (Meta Muse, công cụ không đọc được thư mục `references/`). Khi phần hướng dẫn nhắc "
        "tới một file như `references/dau-hieu-ai.md`, hãy tìm phần có tiêu đề **FILE: "
        "references/dau-hieu-ai.md** ở bên dưới.\n"
    )
    for p, rel in files:
        text = open(p, encoding="utf-8").read()
        if rel == "SKILL.md":
            text = text[len(fm):]
        parts.append(f"\n\n---\n\n# FILE: {rel if rel == 'SKILL.md' else rel}\n\n{text.strip()}\n")
    open(path, "w", encoding="utf-8").write("".join(parts))


def main():
    os.makedirs(DIST, exist_ok=True)
    build_zip(os.path.join(ROOT, f"{SKILL}.zip"), SKILL)
    build_zip(os.path.join(DIST, f"{SKILL}-perplexity.zip"), "")
    build_single_md(os.path.join(DIST, f"{SKILL}-mot-file.md"))
    shutil.copyfile(os.path.join(ROOT, f"{SKILL}-gon", "SKILL.md"), os.path.join(DIST, f"{SKILL}-gon.md"))
    for f in [f"{SKILL}.zip", f"dist/{SKILL}-perplexity.zip", f"dist/{SKILL}-mot-file.md", f"dist/{SKILL}-gon.md"]:
        print(f"{f}: {os.path.getsize(os.path.join(ROOT, f)) / 1024:.0f} KB")


if __name__ == "__main__":
    main()
