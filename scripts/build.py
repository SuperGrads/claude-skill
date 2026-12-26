#!/usr/bin/env python3
"""Sinh các phần viết từ một nguồn, kiểm tra cho khớp, rồi đóng gói.

python3 scripts/build.py          sinh, kiểm tra, đóng gói
python3 scripts/build.py --kiem   chỉ kiểm tra; có gì lệch thì thoát mã 1 (dùng cho kiểm thử tự động)

Một nguồn:
  humanizer-tieng-viet/scripts/luat.json   mọi dấu hiệu → references/dau-hieu-nhanh.md, bảng trong tieng-anh.md, bản gọn
  humanizer-tieng-viet-gon/mau.md          khung của bản gọn; chỗ {{…}} lấy từ skill đầy đủ
Gói tạo ra:
  humanizer-tieng-viet.zip                       thư mục skill bên trong (Claude, ChatGPT, Gemini, Grok, Antigravity)
  dist/humanizer-tieng-viet-perplexity.zip       SKILL.md nằm ngay ở gốc file zip
  dist/humanizer-tieng-viet-mot-file.md          gộp mọi file chữ vào một file
  dist/humanizer-tieng-viet-gon.md               bản gọn, một file (Project của ChatGPT, Meta Muse)
Bài kiểm thử (evals/) không nằm trong gói.
"""
import json
import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = "humanizer-tieng-viet"
SRC = os.path.join(ROOT, SKILL)
REF = os.path.join(SRC, "references")
DIST = os.path.join(ROOT, "dist")
MUC = {"yeu": " (*yếu*)", "bo": " (*không tính*)"}


def doc(*p):
    with open(os.path.join(*p), encoding="utf-8") as f:
        return f.read()


def luat():
    return json.loads(doc(SRC, "scripts", "luat.json"))


def tl(x):
    t = x.get("tl")
    if not t:
        return ""
    f = lambda k: "trên 100" if k > 100 else f"{k:.0f}" if k >= 10 else f"{k:.1f}".replace(".", ",")
    return " · " + (" / ".join(f(k) for k in t) if isinstance(t, list) else f(t) + " lần")


def hang(x, so=True):
    return f"| {x['ma']} | {x['ten'].replace('|', chr(92) + '|')}{MUC.get(x['muc'], '')}{tl(x) if so else ''} | {x['sua']} |"


def dau_hieu_nhanh():
    l = luat()
    v = l["vi"]
    bang = lambda ds: "| Mã | Dấu hiệu | Viết lại |\n|---|---|---|\n" + "\n".join(hang(x) for x in ds)
    manh = [x for x in v if x["muc"] == "kt"] + [x for x in v if x["muc"] == "manh"]
    vua = [x for x in v if x["ma"][0] in "BCDEF" and x["muc"] not in ("manh", "bo")]
    bo = [x for x in v if x["muc"] == "bo"]
    return f"""<!-- Sinh tự động từ scripts/luat.json, đừng sửa tay. -->
# Bảng dấu hiệu

Đọc file này khi không chạy được `soat.py`. Số sau dấu · là AI dùng gấp mấy lần người ở báo / khóa luận / báo 2026.
Văn bản hành chính, văn bản Đảng: bỏ qua B1, C5, C8, C12, K1, K2, K7, vì đó là quy ước.

## Thấy một lần là sửa

{bang(manh)}

## Sửa khi lặp lại hoặc đi kèm dấu hiệu khác

Mục *yếu*: chỉ sửa khi cùng đoạn có từ hai dấu hiệu khác. Giải thích và ví dụ: `dau-hieu-ai.md`; nhóm K: `noi-y.md`.

{bang(vua + [x for x in v if x["ma"][0] == "K"])}

## Khung bài: từ 3 dấu hiệu thì Sửa sâu

{bang([x for x in v if x["ma"][0] == "I"])}

## Đừng tự động sửa

Số liệu không xác nhận là giọng AI: {'; '.join(x['ten'][0].lower() + x['ten'][1:] for x in bo)}; "rất", "vô cùng"; dấu hai chấm, ngoặc đơn, ba chấm, chấm than. Xóa sạch chúng làm bài giống AI hơn.

## Thói quen theo nền tảng (khi Truy nguồn)

""" + "\n".join(f"- **{x['ma']} {x['ten']}:** {x['thoi_quen']}." for x in l["nen_tang"]) + "\n"


def bang_anh():
    return "| Code | Sign | Rewrite |\n|---|---|---|\n" + "\n".join(
        f"| {x['ma']} | {x['ten']}{' (*yếu*)' if x['muc'] == 'yeu' else ''}{f' ({tl(x)[3:]})' if x.get('tl') else ''}{' – ' + x['ghi'] if x.get('ghi') else ''} | {x['sua']} |" for x in luat()["en"])


def bang_loi_anh():
    return "| Hay viết | Viết đúng |\n|---|---|\n" + "\n".join(f"| {x['sai']} | {x['dung']} |" for x in luat()["en_loi_nguoi_viet"])


def dien(t, ten, nd):
    moi, n = re.subn(rf"(<!-- sinh:{ten} -->\n).*?(<!-- /sinh -->)", lambda m: m.group(1) + nd + "\n" + m.group(2), t, flags=re.S)
    if n != 1:
        raise SystemExit(f"Không thấy chỗ sinh:{ten}")
    return moi


def doan_gon(tep, ten):
    m = re.search(rf"<!-- gon:{ten} -->\n(.*?)<!-- /gon -->", doc(REF, tep), re.S)
    if not m:
        raise SystemExit(f"Không thấy đoạn gon:{ten} trong {tep}")
    return m.group(1).strip()


def ban_gon():
    v, dem = luat()["vi"], [0]
    bang = lambda ds: "| Mã | Dấu hiệu | Viết lại |\n|---|---|---|\n" + "\n".join(hang(x, so=False) for x in ds)

    def thay(m):
        dem[0] += 1
        loai, _, gt = m.group(1).partition(":")
        if loai == "manh":
            return bang([x for x in v if x["muc"] in ("kt", "manh")])
        if loai == "vua":
            return "\n".join(f"- **{x['ma']}** {x['ten']}{MUC.get(x['muc'], '')} → {x['sua'][0].lower() + x['sua'][1:]}." for x in v if x["ma"][0] in "BCDEFK" and x["muc"] == "vua")
        if loai == "nen-tang":
            return "\n".join(f"- **{x['ten']}:** {x['thoi_quen']}." for x in luat()["nen_tang"])
        if loai == "doan":
            tep, ten = gt.split("#")
            return re.sub(r"(?m)^## (?:\d+\. )?", "### ", doan_gon(tep, ten))
        if loai == "mau":
            m2 = re.search(rf"(?ms)^## [^\n]*\b{gt}\b[^\n]*· ([^\n]+)\n\n(.*?)(?=\n## |\Z)", doc(REF, "doan-mau.md"))
            return f"**{gt} · {m2.group(1)}.** *{m2.group(2).strip()}*"
        if loai == "phien-ban":
            return phien_ban() + "-gon"
        raise SystemExit(f"Không hiểu {{{{{m.group(1)}}}}} trong mau.md")

    t = re.sub(r"\{\{([^}]+)\}\}", thay, doc(ROOT, f"{SKILL}-gon", "mau.md"))
    t = re.sub(r"\s*\(`?[\w-]+\.md`?\)", "", t)  # bản gọn không có file nào khác để mở
    con = re.findall(r"`[^`\n]*\.(?:py|md)[^`\n]*`", t)
    if con:
        raise SystemExit(f"Bản gọn còn nhắc tới file không có: {con}")
    return t


def phien_ban():
    return re.search(r'version: "([^"]+)"', doc(SRC, "SKILL.md")).group(1)


def sinh():
    """đường dẫn → nội dung phải có"""
    anh = dien(dien(doc(REF, "tieng-anh.md"), "en", bang_anh()), "loi-anh", bang_loi_anh())
    return {
        os.path.join(REF, "dau-hieu-nhanh.md"): dau_hieu_nhanh(),
        os.path.join(REF, "tieng-anh.md"): anh,
        os.path.join(ROOT, f"{SKILL}-gon", "SKILL.md"): ban_gon(),
    }


def skill_files():
    out = []
    for d, ds, fs in os.walk(SRC):
        ds[:] = sorted(x for x in ds if x not in ("__pycache__", "evals"))
        out += [(os.path.join(d, f), os.path.relpath(os.path.join(d, f), SRC)) for f in sorted(fs) if not f.startswith(".")]
    return sorted(out, key=lambda x: (x[1] != "SKILL.md", x[1]))


def build_zip(path, prefix):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for p, rel in skill_files():
            z.writestr(zipfile.ZipInfo(os.path.join(prefix, rel) if prefix else rel, (2026, 1, 1, 0, 0, 0)), open(p, "rb").read(), zipfile.ZIP_DEFLATED)


def mot_file():
    s = doc(SRC, "SKILL.md")
    fm = re.match(r"^---\n.*?\n---\n", s, re.S).group(0)
    ra = [fm, "> **Bản một file.** Toàn bộ phần chữ của skill gộp lại, cho công cụ chỉ nhận một file. Khi hướng dẫn nhắc tới "
          "`references/noi-y.md`, tìm phần có tiêu đề **FILE: references/noi-y.md** bên dưới. Bản này không kèm script: "
          "chỗ nào ghi chạy `python3 scripts/…` thì làm theo cách \"không chạy được mã\".\n"]
    for p, rel in skill_files():
        if rel.endswith(".md"):
            t = doc(p)
            ra.append(f"\n\n---\n\n# FILE: {rel}\n\n{(t[len(fm):] if rel == 'SKILL.md' else t).strip()}\n")
    return "".join(ra)


def kiem(s):
    """Những thứ hay lệch giữa các file."""
    loi = []
    for p, nd in s.items():
        if not os.path.exists(p) or doc(p) != nd:
            loi.append(f"{os.path.relpath(p, ROOT)} chưa sinh lại từ nguồn")
    v, r = luat(), doc(ROOT, "README.md")
    sys.path.insert(0, os.path.join(SRC, "scripts"))
    sys.dont_write_bytecode = True
    import giong
    so = {
        "dấu hiệu tiếng Việt": len(v["vi"]) + len(v["nen_tang"]), "dấu hiệu tiếng Anh": len(v["en"]), "giọng": len(giong.danh_sach()),
        "chế độ": len(re.findall(r"(?m)^### \d+\. ", doc(REF, "che-do.md"))), "ví dụ": len(re.findall(r"(?m)^## Ví dụ \d+", doc(REF, "vi-du-mau.md"))),
        "bài kiểm thử": len(json.loads(doc(SRC, "evals", "bo-bai.json"))["bai"]),
    }
    for ten, n in so.items():
        if not re.search(rf"\b{n} {ten}\b", r):
            loi.append(f"README.md chưa ghi \"{n} {ten}\"")
    for f in sorted(os.listdir(os.path.join(ROOT, "docs", "cai-dat"))):
        for ten in ("giọng", "chế độ"):
            sai = [x for x in re.findall(rf"\b(\d+) {ten}\b", doc(ROOT, "docs", "cai-dat", f)) if int(x) != so[ten]]
            if sai:
                loi.append(f"docs/cai-dat/{f}: ghi {sai[0]} {ten}, thực tế {so[ten]}")
    for tep, mau, n in (("giong-viet.md", r"\((\d+) giọng\)", so["giọng"]), ("che-do.md", r"# (\d+) chế độ", so["chế độ"]), ("vi-du-mau.md", r"(\d+) ví dụ", so["ví dụ"])):
        if int(re.search(mau, doc(REF, tep)).group(1)) != n:
            loi.append(f"{tep}: số đếm khác thực tế ({n})")
    if v["phien_ban"] != phien_ban():
        loi.append("luat.json và SKILL.md khác phiên bản")
    if f"### {phien_ban()}" not in doc(ROOT, "CHANGELOG.md"):
        loi.append(f"CHANGELOG.md chưa có mục {phien_ban()}")
    # file được nhắc tới phải tồn tại
    for g, _, fs in os.walk(ROOT):
        if ".git" in g.split(os.sep) or "evals" in g.split(os.sep) or os.path.basename(g) == "dist":
            continue
        for f in fs:
            if not f.endswith(".md") or f in ("CHANGELOG.md", "mau.md") or g.endswith("-gon"):
                continue
            t = doc(g, f)
            for x in set(re.findall(r"\]\((?!http|#)([^)#\s]+)", t)):
                if not os.path.exists(os.path.normpath(os.path.join(g, x))):
                    loi.append(f"{os.path.relpath(os.path.join(g, f), ROOT)}: link hỏng {x}")
            if SKILL in g:
                for x in set(re.findall(r"`((?:\.\./)?(?:references/|scripts/|giong/)?[\w-]+\.(?:md|py|json))`", t)) - {"ho-so-giong.md"}:
                    cho = [os.path.join(b, x) for b in (g, SRC, REF, os.path.join(SRC, "scripts"))]
                    if not any(os.path.exists(c) for c in cho):
                        loi.append(f"{os.path.relpath(os.path.join(g, f), ROOT)}: nhắc tới file không có {x}")
    if len(doc(SRC, "SKILL.md").encode()) > 20000:
        loi.append("SKILL.md quá 20.000 byte")
    return loi


def main():
    s = sinh()
    if "--kiem" not in sys.argv:
        for p, nd in s.items():
            with open(p, "w", encoding="utf-8") as f:
                f.write(nd)
        s = sinh()
    loi = kiem(s)
    if loi:
        print("CHƯA KHỚP:\n- " + "\n- ".join(loi))
        sys.exit(1)
    if "--kiem" in sys.argv:
        print("Khớp hết.")
        return
    os.makedirs(DIST, exist_ok=True)
    build_zip(os.path.join(ROOT, f"{SKILL}.zip"), SKILL)
    build_zip(os.path.join(DIST, f"{SKILL}-perplexity.zip"), "")
    for ten, nd in ((f"{SKILL}-mot-file.md", mot_file()), (f"{SKILL}-gon.md", s[os.path.join(ROOT, f"{SKILL}-gon", "SKILL.md")])):
        with open(os.path.join(DIST, ten), "w", encoding="utf-8") as f:
            f.write(nd)
    for f in (f"{SKILL}.zip", f"dist/{SKILL}-perplexity.zip", f"dist/{SKILL}-mot-file.md", f"dist/{SKILL}-gon.md"):
        print(f"{f}: {os.path.getsize(os.path.join(ROOT, f)) / 1024:.0f} KB")


if __name__ == "__main__":
    main()
