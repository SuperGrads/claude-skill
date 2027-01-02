#!/usr/bin/env python3
"""Sinh các phần viết từ một nguồn, kiểm tra cho khớp, rồi đóng gói.

python3 scripts/build.py               sinh, kiểm tra, đóng gói
python3 scripts/build.py --kiem        chỉ kiểm tra; có gì lệch thì thoát mã 1 (dùng cho kiểm thử tự động)
python3 scripts/build.py --bo "lý do"  chấp nhận bỏ những mục đang báo MẤT, ghi lý do vào sổ

Không để mất dữ liệu:
  tests/so-cai.json ghi mọi đoạn mẫu, dấu hiệu, đề mục, bài kiểm thử, file đang có. Lần sau thiếu mục nào, hoặc một đoạn
  mẫu bị viết đè, thì dừng trước khi ghi bất cứ thứ gì. Xóa sổ rồi lập lại cũng không qua, vì sổ cũ còn trong lịch sử git.
  File do máy sinh mà bị sửa tay cũng dừng, không ghi đè lên.

Một nguồn:
  humanizer-tieng-viet/scripts/luat.json   mọi dấu hiệu → references/dau-hieu-nhanh.md, bảng trong tieng-anh.md, bản gọn
  humanizer-tieng-viet/references/kho/*.md mỗi loại văn bản một file → kho/muc-luc.md và file kho gộp
  humanizer-tieng-viet/references/kho/them đoạn thêm sau, mỗi lần một file mới → trong gói gộp lại mỗi loại một file
  humanizer-tieng-viet-gon/mau.md          khung của bản gọn; chỗ {{…}} lấy từ skill đầy đủ
Gói tạo ra:
  humanizer-tieng-viet.zip                       thư mục skill bên trong (Claude, ChatGPT, Gemini, Grok, Antigravity)
  dist/humanizer-tieng-viet-perplexity.zip       SKILL.md nằm ngay ở gốc file zip
  dist/humanizer-tieng-viet-mot-file.md          gộp mọi file chữ vào một file, trừ kho đoạn mẫu
  dist/humanizer-tieng-viet-gon.md               bản gọn, một file (Project của ChatGPT, Meta Muse)
  dist/humanizer-tieng-viet-kho.md               kho đoạn mẫu gộp một file, đặt cạnh bản gọn hoặc bản một file
Bài kiểm thử (evals/) không nằm trong gói. Số đếm trong README và hướng dẫn cài tự đổi theo dữ liệu.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import zipfile
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = "humanizer-tieng-viet"
SRC = os.path.join(ROOT, SKILL)
REF = os.path.join(SRC, "references")
DIST = os.path.join(ROOT, "dist")
MUC = {"yeu": " (*yếu*)", "bo": " (*không tính*)"}
KHO_GOP = f"{SKILL}-kho.md"
SO_CAI = os.path.join(ROOT, "tests", "so-cai.json")
SUA_O = {"dau-hieu-nhanh.md": "scripts/luat.json", "tieng-anh.md": "scripts/luat.json (bảng), ngoài bảng thì sửa thẳng", "muc-luc.md": "các file trong references/kho/",
         "SKILL.md": f"{SKILL}-gon/mau.md"}
TOI_DA_GOI = 450, 45, 24  # số file, MB cả gói, MB mỗi file; ChatGPT nhận tối đa 500 file, 50 MB, 25 MB
TOI_DA_PERPLEXITY = 90, 18, 18  # Perplexity nhận tối đa 100 file, 20 MB
THEM_MOT_FILE = 5  # bản một file phải vừa sức công cụ chỉ đọc được một file: mỗi loại lấy chừng ấy đoạn thêm, đúng giọng trước
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(SRC, "scripts"))
import kho  # noqa: E402 – đọc kho đúng như skill sẽ đọc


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
            ds = kho.theo_giong(gt)[1]
            d = next((x for x in ds if x["that"]), next(iter(ds), None))
            if not d:
                raise SystemExit(f"Bản gọn cần một đoạn mẫu giọng {gt} mà kho không còn đoạn nào; thêm đoạn mới, hoặc bỏ {{{{mau:{gt}}}}} trong {SKILL}-gon/mau.md")
            return f"**{gt} · {re.sub(r' · [A-Z].*', '', d['ten'])}.** *{d['chu']}*"
        if loai == "phien-ban":
            return phien_ban() + "-gon"
        raise SystemExit(f"Không hiểu {{{{{m.group(1)}}}}} trong mau.md")

    t = re.sub(r"\{\{([^}]+)\}\}", thay, doc(ROOT, f"{SKILL}-gon", "mau.md"))
    t = re.sub(r"\s*\(`?[\w-]+\.md`?\)", "", t)  # bản gọn không có file nào khác để mở
    con = [x for x in re.findall(r"`[^`\n]*\.(?:py|md)[^`\n]*`", t) if x != f"`{KHO_GOP}`"]
    if con:
        raise SystemExit(f"Bản gọn còn nhắc tới file không có: {con}")
    return t


VIEC = [
    ("Kể lại chuyện đã xảy ra cho người không có mặt", "bao-cao-su-co phap-ly bien-ban"),
    ("Báo con số và giải thích chỗ lệch", "bao-cao-cong-tac tai-chinh-ke-toan"),
    ("Xin người khác quyết một việc", "to-trinh-ke-hoach email-noi-bo"),
    ("Chứng minh vì sao phải làm, vì sao chọn cách này", "de-an-thuyet-minh do-an-ky-thuat"),
    ("Trình bày điều mình tìm ra", "luan-van-ket-qua bao-cao-khao-sat bai-bao-khoa-hoc"),
    ("Giải nghĩa điều khó cho người mới", "luan-van-tong-quan huong-dan-quy-trinh"),
    ("Dặn người khác làm đúng", "huong-dan-quy-trinh tuyen-truyen"),
    ("Từ chối, xin lỗi, nhắc nợ, báo tin không vui", "thu-khach tai-chinh-ke-toan tuyen-dung-nhan-su"),
    ("Nhận xét một người", "nhan-xet-phu-huynh tuyen-dung-nhan-su"),
    ("Nói về mình, nhận phần chưa tốt", "kiem-diem-chi-bo bao-cao-thuc-tap don-tu-cv"),
    ("Nói trước đám đông", "phat-bieu"),
    ("Kể chuyện, nêu ý kiến", "bai-dang tin-bai-bao bai-van-hoc-sinh"),
]


def doan_them():
    """mã loại -> các đoạn thêm sau, trong references/kho/them"""
    muc = kho.doc_kho(kho.THEM)
    return {x["ma"]: kho.cac_doan(muc, x["ma"], tach=False) for x in kho.cac_loai()}


def doan_kho():
    them = doan_them()
    return [d for x in kho.cac_loai() for d in x["doan"] + them[x["ma"]]]


def viet_so(n):
    return f"{n:,}".replace(",", ".")


def bang_moi_truong(them):
    """Mỗi môi trường có bao nhiêu đoạn văn thật, nằm nhiều ở loại nào."""
    noi = {}
    for ma, ds in them.items():
        for d in ds:
            noi.setdefault(d["mt"], Counter())[ma] += 1
    return "| Môi trường | Số đoạn | Nằm nhiều nhất ở |\n|---|---|---|\n" + "\n".join(
        f"| {m} | {sum(c.values())} | {', '.join(f'`{ma}` {n}' for ma, n in c.most_common(6))} |" for m, c in sorted(noi.items(), key=lambda x: (-sum(x[1].values()), x[0])) if m)


def muc_luc_kho():
    loai, doan, them = kho.cac_loai(), doan_kho(), doan_them()
    that, dem = sum(d["that"] for d in doan), len(doan)
    return f"""<!-- Sinh tự động từ các file trong thư mục này, đừng sửa tay. -->
# Kho đoạn mẫu: {len(loai)} loại văn bản, {viet_so(dem)} đoạn

Mỗi loại một file: người viết đi bài thế nào, cần hỏi những gì, khung câu, đoạn mẫu, chỗ AI hay lộ. Mở nhanh: `python3 scripts/kho.py "báo cáo thực tập"`.

## Cách dùng

1. Mở đúng một loại. Bài nhiều phần (luận văn, đồ án, báo cáo dài) thì viết phần nào mở loại của phần ấy.
2. Xem **Cần có trong tay** trước. Người dùng chưa cho thì hỏi gộp một lần, và vẫn viết luôn phần viết được; chỗ thiếu để `[cần bổ sung: …]`.
3. Đọc đoạn mẫu để học cách nối câu, chỗ nói kỹ, chỗ dừng. Không chép tên, số, tình tiết, câu mở bài. Khung câu là cách đi, mỗi trang dùng một hai khung là vừa.
   Mẫu có nhiều con số vì người viết có sẵn. Bài của người dùng không có số thì kể bằng việc nhìn thấy được, **đừng thêm số cho giống mẫu**. Câu "chưa kết luận được", "có thể cao hơn thực tế" cũng chỉ viết khi đúng là vậy.
4. **Câu chữ chỉ học từ đoạn ghi *(văn thật)*.** Đoạn không ghi là do AI soạn, chỉ để xem bố cục; bắt chước nó thì bài ra mang tật của AI. `kho.py` đã cất sẵn các đoạn này, cần xem thì thêm `--mau-ai`.
   Văn thật có câu dài, có chỗ chưa gọn. Học cách nghĩ, không bắt chước chỗ lủng củng. Quy định trong đó có thể đã hết hiệu lực.
5. **Kho riêng của người dùng đứng trên kho này** (`kho-rieng.md`, cách thêm: `ho-so-giong.md`).

## Theo loại văn bản

| Loại | Mã, cũng là tên file |
|---|---|
""" + "\n".join(f"| {x['ten']} | `{x['ma']}` |" for x in loai) + (f"""

## Văn thật theo môi trường

Ngoài đoạn mẫu trong file của từng loại, thư mục `them/` có {viet_so(sum(map(len, them.values())))} đoạn người ta viết thật, đoạn nào cũng ghi nơi nó ra đời.

- Chạy được mã: `python3 scripts/kho.py "báo cáo sự cố" --ve "nhà máy nhiệt điện"`. Sau `--ve` là tên nơi, gọi như ngoài đời cũng được, hoặc vài chữ về việc đang viết, hoặc file bài đang viết. Không ghi `--ve` thì mỗi giọng của loại ấy một đoạn.
- Không chạy được mã: trong `them/`, mở file mang mã loại ở tên, tìm dòng `Môi trường: nhà máy`, đọc chừng năm đoạn gần việc nhất, đoạn mang mã giọng của loại ấy (dòng **Giọng** đầu file loại) đọc trước. Đừng đọc cả file.
- Đúng loại mà không có đúng nơi thì lấy đoạn cùng loại ở nơi gần nhất, rồi đổi từ ngữ theo nơi của người dùng.

{bang_moi_truong(them)}""" if any(them.values()) else "") + """

## Không thấy loại của mình: chọn theo việc văn bản phải làm

| Văn bản phải làm việc gì | Mở |
|---|---|
""" + "\n".join(f"| {v} | {', '.join(f'`{m}`' for m in ds.split())} |" for v, ds in VIEC) + f"""

## Nguồn

- **{viet_so(that)} đoạn văn thật**, viết trước khi có ChatGPT (30/11/2022), đoạn nào cũng ghi nguồn. Chép nguyên văn, chỉ che tên riêng và sửa lỗi gõ thấy rõ. Hơn nửa là văn bản và tin thời sự của cơ quan nhà nước, tổ chức Đảng, đoàn thể, loại không thuộc đối tượng bảo hộ quyền tác giả (Điều 15 Luật Sở hữu trí tuệ, Điều 8 Nghị định 17/2023/NĐ-CP). Phần còn lại lấy từ nguồn mở: thảo luận, báo cáo, blog trên GitHub, học liệu VOER, Wikibooks, trang thảo luận Wikipedia, Stack Exchange, arXiv, báo cáo của cơ quan liên bang Hoa Kỳ, tác phẩm hết hạn bảo hộ. Giấy phép của từng đoạn ghi ở dòng nguồn; dùng lại đoạn CC BY-SA thì giữ nguyên giấy phép ấy.
- **{viet_so(dem - that)} đoạn còn lại do AI soạn** theo cách đi bài thấy được khi đọc văn người viết, rồi đối chiếu số đo (`so-lieu-doi-chieu.md`). Phần luận văn, đồ án, báo cáo có văn người viết để đối chiếu; email, giáo án, biên bản, nhận xét học sinh thì chưa có bộ nào để đo, soạn theo hiểu biết chung. Tên người, địa danh, con số trong đó đều giả.
- Văn có bản quyền mà tác giả chưa cho phép thì kho không chép: đa số luận văn, bài báo, bài đăng cá nhân, văn bản nội bộ công ty. Muốn AI học từ những bài ấy thì thêm bài của chính mình vào kho riêng.
"""


def file_kho():
    ra = [f"# Kho đoạn mẫu của humanizer-tieng-viet {phien_ban()}\n\n> Đặt file này cạnh `{SKILL}-gon.md` hoặc `{SKILL}-mot-file.md`. "
          "Trước khi viết hay sửa sâu một văn bản, tìm đúng phần **LOẠI: mã** rồi đọc phần đó. Bản này không kèm script.\n",
          re.sub(r"<!--.*?-->\n", "", muc_luc_kho()).replace("# Kho đoạn mẫu", "# Mục lục", 1).replace(" Mở nhanh: `python3 scripts/kho.py \"báo cáo thực tập\"`.", "")]
    them = doan_them()
    for x in kho.cac_loai():
        ds = them[x["ma"]]
        ra.append(f"\n---\n\n# LOẠI: {x['ma']}\n\n{kho.chu_loai(x)}\n")
        if ds:
            chon = kho.gan_nhat(ds, "", THEM_MOT_FILE, x["giong"])
            ra.append("\n## Văn thật thêm" + (f" ({len(chon)} trong {len(ds)} đoạn, đủ thì xem gói zip)" if len(ds) > len(chon) else "") + "\n\n" + "\n\n".join(map(kho.viet_doan, chon)) + "\n")
    return "\n".join(ra)


def phien_ban():
    return re.search(r'version: "([^"]+)"', doc(SRC, "SKILL.md")).group(1)


def sinh():
    """đường dẫn → nội dung phải có"""
    anh = dien(dien(doc(REF, "tieng-anh.md"), "en", bang_anh()), "loi-anh", bang_loi_anh())
    return {
        os.path.join(REF, "dau-hieu-nhanh.md"): dau_hieu_nhanh(),
        os.path.join(REF, "tieng-anh.md"): anh,
        os.path.join(REF, "kho", "muc-luc.md"): muc_luc_kho(),
        os.path.join(ROOT, f"{SKILL}-gon", "SKILL.md"): ban_gon(),
    }


def skill_files():
    out = []
    for d, ds, fs in os.walk(SRC):
        ds[:] = sorted(x for x in ds if x not in ("__pycache__", "evals"))
        out += [(os.path.join(d, f), os.path.relpath(os.path.join(d, f), SRC).replace(os.sep, "/")) for f in sorted(fs) if not f.startswith(".") and d != kho.THEM]
    return sorted(out, key=lambda x: (x[1] != "SKILL.md", x[1]))


def goi_them(moi_file):
    """Đoạn thêm trong gói cài: gộp moi_file loại vào một file, mã các loại nằm trong tên file."""
    co = [(ma, ds) for ma, ds in doan_them().items() if ds]
    for i in range(0, len(co), moi_file):
        nhom = co[i:i + moi_file]
        yield f"references/kho/them/{'+'.join(ma for ma, _ in nhom)}.md", "\n\n".join(f"## {ma}\n\n" + "\n\n".join(map(kho.viet_doan, ds)) for ma, ds in nhom) + "\n"


def build_zip(path, prefix, moi_file=1, toi_da=TOI_DA_GOI):
    goi = []
    for p, rel in skill_files():
        with open(p, "rb") as f:
            goi.append((rel, f.read()))
    goi += [(ten, nd.encode()) for ten, nd in goi_them(moi_file)]
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for rel, b in goi:
            z.writestr(zipfile.ZipInfo(f"{prefix}/{rel}" if prefix else rel, (2026, 1, 1, 0, 0, 0)), b, zipfile.ZIP_DEFLATED)
    do = len(goi), os.path.getsize(path) / 2 ** 20, max(len(b) for _, b in goi) / 2 ** 20
    if any(a > b for a, b in zip(do, toi_da)):
        raise SystemExit(f"{os.path.basename(path)}: {do[0]} file, {do[1]:.0f} MB, file nặng nhất {do[2]:.0f} MB; quá mức {toi_da} thì có công cụ không nhận gói")


def mot_file():
    s = doc(SRC, "SKILL.md")
    fm = re.match(r"^---\n.*?\n---\n", s, re.S).group(0)
    ra = [fm, "> **Bản một file.** Toàn bộ phần chữ của skill gộp lại, cho công cụ chỉ nhận một file. Khi hướng dẫn nhắc tới "
          "`references/noi-y.md`, tìm phần có tiêu đề **FILE: references/noi-y.md** bên dưới. Bản này không kèm script: "
          f"chỗ nào ghi chạy `python3 scripts/…` thì làm theo cách \"không chạy được mã\". Kho đoạn mẫu nằm ở file riêng `{KHO_GOP}`.\n"]
    for p, rel in skill_files():
        if rel.endswith(".md") and (os.path.dirname(rel) != "references/kho" or rel.endswith("muc-luc.md")):
            t = doc(p)
            ra.append(f"\n\n---\n\n# FILE: {rel}\n\n{(t[len(fm):] if rel == 'SKILL.md' else t).strip()}\n")
    return "".join(ra)


# ---------- sổ cái: thêm thì được, mất thì phải nói lý do ----------

def bam(t):
    return hashlib.sha256(" ".join(t.split()).encode()).hexdigest()[:8]


def phan_sinh(t):
    """Phần máy viết trong một file: cả file, hoặc chỉ giữa các dấu sinh:…"""
    return "\n".join(re.findall(r"(?s)<!-- sinh:.*?<!-- /sinh -->", t)) or t


def hien_co():
    """Mọi thứ đang có, mỗi thứ một dòng."""
    l, ra = luat(), []
    ra += [f"dấu hiệu {x['ma']}" for nhom in ("vi", "en", "nen_tang") for x in l[nhom]]
    ra += [f"bài kiểm thử {b['ten']}" for b in json.loads(doc(SRC, "evals", "bo-bai.json"))["bai"]]
    ra += [f"đoạn mẫu {d['ten']} [{bam(d['chu'])}]" for d in doan_kho()]
    for p, rel in skill_files():
        ra.append(f"file {rel}")
        if rel.endswith(".md") and not re.match(r"<!-- Sinh tự động", doc(p)) and os.path.dirname(rel) != "references/kho":
            ra += [f"đề mục {rel} › {h}" for h in re.findall(r"(?m)^#{2,3} (.+?)\s*$", doc(p))]
    dem, kq = Counter(), []
    for x in ra:  # hai đề mục trùng tên trong một file thì đánh số, mất một cái vẫn biết
        dem[x] += 1
        kq.append(x if dem[x] == 1 else f"{x} ({dem[x]})")
    return sorted(kq)


def doc_so():
    try:
        return json.loads(doc(SO_CAI)) if os.path.exists(SO_CAI) else {"so_dem": {}, "ma_loai": [], "sinh": {}, "da_bo": [], "con": []}
    except ValueError:
        raise SystemExit("tests/so-cai.json hỏng. Lấy lại bản cũ (git checkout -- tests/so-cai.json) rồi chạy lại.")


def so_dem():
    import giong
    v = luat()
    return {
        "loại văn bản": len(kho.cac_loai()), "đoạn mẫu": len(doan_kho()), "đoạn văn thật": sum(d["that"] for d in doan_kho()), "môi trường": len({d["mt"] for d in doan_kho()} - {""}),
        "dấu hiệu tiếng Việt": len(v["vi"]) + len(v["nen_tang"]), "dấu hiệu tiếng Anh": len(v["en"]), "giọng": len(giong.danh_sach()),
        "chế độ": len(re.findall(r"(?m)^### \d+\. ", doc(REF, "che-do.md"))), "ví dụ": len(re.findall(r"(?m)^## Ví dụ \d+", doc(REF, "vi-du-mau.md"))),
        "bài kiểm thử": len(json.loads(doc(SRC, "evals", "bo-bai.json"))["bai"]),
    }


def doi_so(cu, moi):
    """Số đếm trong README, hướng dẫn cài, skill đổi theo dữ liệu. CHANGELOG giữ nguyên vì đó là chuyện của bản cũ."""
    tep = [os.path.join(ROOT, "README.md"), os.path.join(ROOT, f"{SKILL}-gon", "mau.md")] + [p for p, rel in skill_files() if rel.endswith(".md") and not rel.startswith("references/kho/")]
    tep += [os.path.join(ROOT, "docs", "cai-dat", f) for f in os.listdir(os.path.join(ROOT, "docs", "cai-dat"))]
    for p in tep:
        t = nd = doc(p)
        for ten, n in moi.items():
            nd = re.sub(rf"(?<![\d.]){re.escape(viet_so(cu.get(ten, n)))} {ten}\b", f"{viet_so(n)} {ten}", nd)
        if nd != t:
            with open(p, "w", encoding="utf-8") as f:
                f.write(nd)


def tung_co():
    """Mọi mục từng ghi vào sổ trong lịch sử git: xóa sổ hay lập lại sổ từ đầu cũng không giấu được thứ đã mất."""
    def git(*a):
        return subprocess.run(["git", "-C", ROOT, *a], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout.decode("utf-8", "replace")
    ra = set()
    try:
        for c in git("log", "--format=%H", "--", "tests/so-cai.json").split():
            try:
                ra.update(json.loads(git("show", f"{c}:./tests/so-cai.json"))["con"])
            except (ValueError, KeyError):
                pass  # lần ghi đó xóa sổ hoặc sổ hỏng
    except OSError:
        pass  # máy không có git
    return ra


def da_ghi(so):
    """Mọi mục phải còn: đang có trong sổ, hoặc từng ghi trong lịch sử git mà chưa ai nêu lý do bỏ."""
    return set(so["con"]) | (tung_co() - {m for x in so["da_bo"] for m in x["muc"]})


def bi_mat(so):
    """Những mục từng có mà nay không thấy."""
    return sorted(da_ghi(so) - set(hien_co()))


def sua_tay(so, s):
    """Những file máy sinh đã bị sửa tay."""
    ten = lambda p: os.path.relpath(p, ROOT).replace(os.sep, "/")
    return [ten(p) for p, nd in s.items() if os.path.exists(p) and phan_sinh(doc(p)) != phan_sinh(nd) and so["sinh"].get(ten(p), "") not in ("", bam(phan_sinh(doc(p))))]


def bao_mat(mat, tay):
    if mat:
        print(f"MẤT {len(mat)} mục so với tests/so-cai.json, chưa ghi gì cả:\n- " + "\n- ".join(mat[:30]) + (f"\n… và {len(mat) - 30} mục nữa" if len(mat) > 30 else ""))
        print("Không cố ý: lấy lại bằng git (git diff để xem, git checkout -- <file>). Cố ý: python3 scripts/build.py --bo \"lý do\"")
    for t in tay:
        print(f"{t} do máy sinh nhưng đã bị sửa tay. Chép phần sửa sang {SUA_O[os.path.basename(t)]}, rồi chạy python3 scripts/build.py --bo \"đã chép sang nguồn\"")


def so_moi(so, s, bo, ly_do):
    return {
        "so_dem": so_dem(),
        "ma_loai": sorted(set(so["ma_loai"]) | {x["ma"] for x in kho.cac_loai()}),
        "sinh": {os.path.relpath(p, ROOT).replace(os.sep, "/"): bam(phan_sinh(nd)) for p, nd in s.items()},
        "da_bo": so["da_bo"] + ([{"ban": phien_ban(), "vi": ly_do, "muc": bo}] if bo else []),
        "con": hien_co(),
    }


def kiem(s, so_cai):
    """Những thứ hay lệch giữa các file."""
    loi = []
    for p, nd in s.items():
        if not os.path.exists(p) or doc(p) != nd:
            loi.append(f"{os.path.relpath(p, ROOT)} chưa sinh lại từ nguồn")
    moi = set(hien_co()) - set(so_cai["con"])
    if moi:
        loi.append(f"{len(moi)} mục mới chưa ghi vào tests/so-cai.json, chạy python3 scripts/build.py")
    loi += [f"loại {m} từng có mà nay không tìm ra; ghi mã cũ vào dòng Tìm theo của loại thay nó" for m in so_cai["ma_loai"] if not kho.ma_loai(m)]
    loi += [f"references/kho/them: mục \"{m['ten']}\" không khớp loại nào" for m in kho.doc_kho(kho.THEM) if not m["ma"]]
    loi += [f"{rel}: file riêng của người dùng, không được nằm trong gói công khai" for _, rel in skill_files()
            if re.match(r"kho-rieng|ho-so-giong", os.path.basename(rel)) and rel != "references/ho-so-giong.md"]
    v, r, so = luat(), doc(ROOT, "README.md"), so_dem()
    for ten, n in so.items():
        if not re.search(rf"(?<![\d.]){re.escape(viet_so(n))} {ten}\b", r):
            loi.append(f"README.md chưa ghi \"{viet_so(n)} {ten}\"")
    for f in sorted(os.listdir(os.path.join(ROOT, "docs", "cai-dat"))):
        for ten in ("giọng", "chế độ"):
            sai = [x for x in re.findall(rf"\b(\d+) {ten}\b", doc(ROOT, "docs", "cai-dat", f)) if int(x) != so[ten]]
            if sai:
                loi.append(f"docs/cai-dat/{f}: ghi {sai[0]} {ten}, thực tế {so[ten]}")
    for tep, mau, n in (("giong-viet.md", r"\((\d+) giọng\)", so["giọng"]), ("che-do.md", r"# (\d+) chế độ", so["chế độ"]), ("vi-du-mau.md", r"(\d+) ví dụ", so["ví dụ"])):
        if int(re.search(mau, doc(REF, tep)).group(1)) != n:
            loi.append(f"{tep}: số đếm khác thực tế ({n})")
    la = {m for _, ds in VIEC for m in ds.split()} - {x["ma"] for x in kho.cac_loai()}
    if la:
        loi.append(f"build.py, bảng VIEC: không có loại {', '.join(sorted(la))}")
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
                for x in set(re.findall(r"`((?:\.\./)?(?:references/|scripts/|giong/|kho/)?[\w-]+\.(?:md|py|json))`", t)) - {"ho-so-giong.md", "kho-rieng.md"}:
                    cho = [os.path.join(b, x) for b in (g, SRC, REF, os.path.join(SRC, "scripts"))]
                    if not any(os.path.exists(c) for c in cho):
                        loi.append(f"{os.path.relpath(os.path.join(g, f), ROOT)}: nhắc tới file không có {x}")
    if len(doc(SRC, "SKILL.md").encode()) > 20000:
        loi.append("SKILL.md quá 20.000 byte")
    return loi


def main():
    chi_kiem, ly_do = "--kiem" in sys.argv, ""
    if "--bo" in sys.argv:
        ly_do = " ".join(sys.argv[sys.argv.index("--bo") + 1:]).strip()
        if not ly_do:
            raise SystemExit("Ghi lý do: python3 scripts/build.py --bo \"vì sao bỏ\"")
    so, mat = doc_so(), []
    try:
        mat = bi_mat(so)  # xem mất gì trước đã: thứ bị mất có thể là thứ mà việc dựng gói cần tới
        s = sinh()
        tay = sua_tay(so, s)
    except SystemExit:
        if mat and not ly_do:
            bao_mat(mat, [])
            sys.exit(1)
        raise
    except FileNotFoundError as e:  # thiếu đúng file mà việc dựng gói cần tới: gọi tên được file nào thì gọi
        bao_mat(sorted(m for m in da_ghi(so) if m.startswith("file ") and not os.path.exists(os.path.join(SRC, m[5:]))) or [str(e)], [])
        sys.exit(1)
    if (mat or tay) and (chi_kiem or not ly_do):
        bao_mat(mat, tay)
        sys.exit(1)
    if not chi_kiem:
        doi_so(so["so_dem"], so_dem())
        s = sinh()
        for p, nd in s.items():
            with open(p, "w", encoding="utf-8") as f:
                f.write(nd)
        s, cu = sinh(), so
        so = so_moi(cu, s, mat + [f"phần sửa tay trong {t}" for t in tay], ly_do)
    loi = kiem(s, so)
    if not chi_kiem:
        with open(SO_CAI, "w", encoding="utf-8") as f:  # còn lỗi thì chưa nhận mục mới, chỉ nhớ phần máy vừa viết
            f.write(json.dumps(dict(cu, sinh=so["sinh"], so_dem=so["so_dem"]) if loi else so, ensure_ascii=False, indent=1) + "\n")
    if loi:
        print("CHƯA KHỚP:\n- " + "\n- ".join(loi))
        sys.exit(1)
    if chi_kiem:
        print("Khớp hết.")
        return
    os.makedirs(DIST, exist_ok=True)
    build_zip(os.path.join(ROOT, f"{SKILL}.zip"), SKILL)
    build_zip(os.path.join(DIST, f"{SKILL}-perplexity.zip"), "", moi_file=3, toi_da=TOI_DA_PERPLEXITY)
    for ten, nd in ((f"{SKILL}-mot-file.md", mot_file()), (KHO_GOP, file_kho()), (f"{SKILL}-gon.md", s[os.path.join(ROOT, f"{SKILL}-gon", "SKILL.md")])):
        with open(os.path.join(DIST, ten), "w", encoding="utf-8") as f:
            f.write(nd)
    for f in (f"{SKILL}.zip", f"dist/{SKILL}-perplexity.zip", f"dist/{SKILL}-mot-file.md", f"dist/{SKILL}-gon.md", f"dist/{KHO_GOP}"):
        print(f"{f}: {os.path.getsize(os.path.join(ROOT, f)) / 1024:.0f} KB")


if __name__ == "__main__":
    main()
