#!/usr/bin/env python3
"""Kho đoạn mẫu: mỗi loại văn bản một file, để học cách người ta viết loại ấy.

python3 kho.py                                danh sách loại
python3 kho.py "báo cáo thực tập"             mở loại khớp nhất; gõ mã hay tên thường gọi, có dấu hay không đều được
python3 kho.py them bai1.docx bai2.txt --loai "báo cáo sự cố" [-o kho-rieng.md] [--che-so] [--giu-ca]
                                              thêm bài thật của người dùng vào kho riêng, tự che tên, số điện thoại, email…

Có kho-rieng.md ở thư mục đang đứng (hoặc --rieng đường-dẫn) thì đoạn trong đó được in trước đoạn của kho chung.
--che-so che luôn các con số; --giu-ca giữ cả đoạn trông giống AI viết.
"""
import glob
import os
import re
import sys
import unicodedata

import soat
import vanban as v

THU_MUC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "kho")
RIENG = "kho-rieng.md"
TOI_DA = 6  # số đoạn lấy từ mỗi bài: rải từ đầu tới cuối bài, đủ học cách viết mà mở ra vẫn gọn


# ---------- đọc kho ----------

def _doan(khoi):
    """Các đoạn '### Tên · MÃ' trong một khối chữ."""
    ra = []
    for x in re.split(r"(?m)^### ", khoi)[1:]:
        ten, _, than = x.partition("\n")
        cac = [b.strip() for b in than.strip().split("\n\n") if b.strip()]
        ghi = "\n".join(b for b in cac if b.startswith("*"))
        ra.append({"ten": ten.strip(), "giong": re.findall(r"\b[A-Z]{2}-\d\d\b", ten), "that": "(văn thật)" in ten,
                   "chu": "\n\n".join(b for b in cac if not b.startswith("*")), "ghi": ghi})
    return ra


def cac_loai():
    ra = []
    for p in sorted(glob.glob(os.path.join(THU_MUC, "*.md"))):
        if os.path.basename(p) == "muc-luc.md":
            continue
        t = v.doc(p)
        lay = lambda nhan: re.search(rf"{nhan}: ([^\n]+)", t).group(1)
        ra.append({"ma": re.search(r"Mã: `([\w-]+)`", t).group(1), "ten": t.split("\n", 1)[0].lstrip("# ").strip(), "tep": p, "chu": t.strip(),
                   "giong": re.findall(r"[A-Z]{2}-\d\d", lay("Giọng")), "tu_khoa": [x.strip() for x in lay("Tìm theo").split(",")],
                   "doan": _doan(re.search(r"(?ms)^## Đoạn mẫu\n(.*?)(?=^## |\Z)", t).group(1))})
    return ra


def theo_giong(ma):
    """(các loại dùng giọng này, các đoạn gắn đúng mã này)"""
    loai = cac_loai()
    return [x for x in loai if ma in x["giong"] or any(ma in d["giong"] for d in x["doan"])], [d for x in loai for d in x["doan"] if ma in d["giong"]]


# ---------- tìm ----------

def _kd(s):
    """bỏ dấu, chữ thường"""
    s = unicodedata.normalize("NFD", s.lower().replace("đ", "d"))
    return " ".join(re.findall(r"[a-z0-9]+", "".join(c for c in s if not unicodedata.combining(c))))


BO_QUA = set("viet mot bai cho cua ve va phan nhu the nao toi em minh giup mau doan lop de".split())


def _diem(hoi, x):
    q, tu = f" {hoi} ", set(hoi.split()) - BO_QUA
    ten, khoa = [_kd(k) for k in re.split(r"[,:]", x["ten"])], [_kd(k) for k in x["tu_khoa"]]
    tron = lambda k: 10 + 5 * len(k.split()) if f" {k} " in q else 0  # cả cụm có trong câu hỏi
    diem = sum(map(tron, set(ten))) + max(map(tron, khoa)) + (60 if hoi in ten + khoa else 0)
    w = [set(k.split()) - BO_QUA for k in ten + khoa]
    diem += max(10 * len(k & tu) ** 2 / (len(k) or 1) / (len(tu) or 1) for k in w)
    return diem + .5 * len(tu & set().union(*w))


def tim(hoi):
    """Các loại khớp, khớp nhất đứng đầu."""
    loai = cac_loai()
    dung = [x for x in loai if x["ma"] == hoi.strip().lower()]
    if dung:
        return dung
    h = _kd(hoi)
    ds = sorted(((_diem(h, x), x) for x in loai), key=lambda k: -k[0])
    return [dict(x, diem=d) for d, x in ds if d >= 3]


# ---------- kho riêng ----------

CHUC = "Bí|Chủ|Phó|Hiệu|Giám|Trưởng|Tổ|Thường|Ủy|Bộ|Đảng|Thủ|Tổng|Quản|Cục|Sở|Phòng|Ban"
HOA, THUONG = "A-ZĐÀ-ỸƠƯ", "a-zà-ỹđơư"
TU = rf"[{HOA}][{THUONG}]+"
TINH = ("Hồ Chí Minh|Thái Bình|Thái Nguyên|Hà Nội|Hà Tĩnh|Hà Giang|Hà Nam|Cao Bằng|Lâm Đồng|Ninh Bình|Ninh Thuận|Lý Thường Kiệt|Trần Hưng Đạo|"
        "Lê Lợi|Đinh Tiên Hoàng|Hà Nội")


def _ho():
    ten = sorted({h.capitalize() for h in v.HO}, key=len, reverse=True)
    return "|".join(ten), "|".join(h.upper() for h in ten)


HO_THUONG, HO_HOA = _ho()
LUAT_CHE = [  # thứ tự có ý nghĩa: thứ cụ thể trước, tên người sau cùng
    (r"[\w.+-]+@[\w-]+\.[\w.-]*\w", "[email]"),
    (r"(?:https?://|www\.)\S+", "[đường dẫn]"),
    (r"(?<!\d)(?:\+?84|0)(?:[ .-]?\d){8,9}(?!\d)", "[số điện thoại]"),
    (r"\b\d{2}[A-Z]\d?[ -]?\d{3}\.?\d{2}\b", "[biển số]"),
    (r"(?<![\d.,])\d{7,}(?![\d.,]\d)", "[dãy số]"),
    (rf"((?:[Tt]rường|TRƯỜNG)\s+(?:PTDTNT |PTDT )?(?:THCS|THPT|TH&THCS|TH|MN|[Tt]iểu học|[Mm]ầm non|[Đđ]ại học|[Cc]ao đẳng)(?:\s+và THCS)?)\s+(?:{TU}|[{HOA}]+|\d+)(?:\s+(?:{TU}|\d+))*", r"\1 [tên]"),
    (rf"((?:[Cc]ông ty|CÔNG TY|[Nn]hà máy|[Tt]ập đoàn|[Nn]gân hàng|[Bb]ệnh viện|[Xx]í nghiệp|[Hh]ợp tác xã|[Dd]oanh nghiệp)(?:\s+(?:TNHH|MTV|CP|[Cc]ổ phần|[Mm]ột thành viên|[Tt]hương mại|[Đđ]a khoa))*)\s+(?:{TU}|[{HOA}]{{2,}})(?:\s+(?:{TU}|[{HOA}]{{2,}}|\d+))*", r"\1 [tên]"),
    (rf"\b((?:[Xx]ã|[Pp]hường|[Tt]hị trấn|[Tt]hị xã|[Hh]uyện|[Qq]uận|[Tt]hôn|[Xx]óm|[Ấấ]p|[Bb]ản))\s+(?:{TU}|\d+)(?:\s+{TU}){{0,2}}", r"\1 [địa danh]"),
    (rf"\b((?:[Đđ]ồng chí|đ/c|[Aa]nh|[Cc]hị|[Ôô]ng|[Bb]à|[Cc]ô|[Tt]hầy|[Bb]ác|[Cc]hú|[Ee]m|[Cc]háu|[Bb]ạn))\s+(?!(?:{CHUC})\b){TU}(?:\s+(?!(?:{CHUC})\b){TU}){{0,3}}", r"\1 [tên]"),
    (rf"\b(?!(?:{TINH})\b)(?:{HO_THUONG})(?:\s+{TU}){{1,3}}\b", "[tên]"),
    (rf"\b(?:{HO_HOA})(?:\s+[{HOA}]{{2,}}){{1,3}}\b", "[tên]"),
]


def che(t, che_so=False):
    """Che tên người, đơn vị, địa danh cấp xã, số liên lạc. Trả về (chữ đã che, những gì đã che)."""
    da = []
    for mau, thay in LUAT_CHE:
        def f(m, thay=thay):
            da.append(m.group(0))
            return m.expand(thay)
        t = re.sub(mau, f, t)
    if che_so:
        t = re.sub(r"\d", "x", t)
    return t, da


def doc_rieng(p):
    """mã loại -> khối chữ trong kho riêng"""
    if not p or not os.path.exists(p):
        return {}
    return {m.group(1): m.group(2).strip() for m in re.finditer(r"(?ms)^## ([\w-]+)\n(.*?)(?=^## |\Z)", v.doc(p))}


def _chon(doan):
    if len(doan) <= TOI_DA:
        return doan
    b = (len(doan) - 1) / (TOI_DA - 1)
    return [doan[round(i * b)] for i in range(TOI_DA)]


def them(cac_file, x, ra, che_so=False, giu_ca=False):
    kho = doc_rieng(ra)
    co, moi, bo, da = kho.get(x["ma"], ""), [], 0, []
    for p in cac_file:
        doan = [d for d in (" ".join(c) for c in v.doan_xuoi(v.doc(p))) if 35 <= len(v.chu(d)) <= 260]
        nguoi = []
        for d in doan:
            r = soat.soat(d, giong=x["giong"][0])
            if giu_ca or sum(h["muc"] in ("kt", "manh", "vua") for h in r["dau_hieu"]) < 4:
                nguoi.append(d)
            else:
                bo += 1
        for i, d in enumerate(_chon(nguoi), 1):
            d, c = che(d, che_so)
            da += c
            if d not in co and all(d not in m for m in moi):
                moi.append(f"### {che(os.path.splitext(os.path.basename(p))[0])[0]}, đoạn {i}\n\n{d}")
    if moi:
        kho[x["ma"]] = (co + "\n\n" + "\n\n".join(moi)).strip()
        with open(ra, "w", encoding="utf-8") as f:
            f.write("# Kho riêng\n\nĐoạn văn thật của người dùng, AI đọc trước kho chung. Giữ cho mình, đừng đưa lên nơi công khai.\n\n"
                    + "\n\n".join(f"## {ma}\n\n{nd}" for ma, nd in kho.items()) + "\n")
    print(f"Đã thêm {len(moi)} đoạn vào {ra}, loại {x['ma']} ({x['ten']})." if moi else "Không thêm được đoạn nào.")
    if bo:
        print(f"Bỏ {bo} đoạn trông giống AI viết. Đúng là người viết thì chạy lại với --giu-ca.")
    if not moi and not bo:
        print("Bài cần có đoạn văn xuôi từ 35 đến 260 chữ, và chưa có trong kho.")
    if moi:
        print("Đã che: " + ("; ".join(dict.fromkeys(da)) if da else "không thấy tên hay số liên lạc nào") + ".")
        print("Máy che theo khuôn nên còn sót được. Mở file đọc lại một lượt, nhất là tên viết liền không có chức danh và chuyện nội bộ.")
    return moi


# ---------- lệnh ----------

def danh_sach(ds=None):
    for x in ds or cac_loai():
        print(f"{x['ma']:20} {x['ten']}")


def main():
    a, o = sys.argv[1:], {"--loai": None, "-o": RIENG, "--rieng": RIENG}
    for k in o:
        if k in a:
            i = a.index(k)
            o[k] = a[i + 1] if i + 1 < len(a) else None
            del a[i:i + 2]
    co = {k for k in ("--che-so", "--giu-ca") if k in a}
    a = [x for x in a if x not in co]
    try:
        if a[:1] == ["them"]:
            loai = tim(o["--loai"] or "")
            if not a[1:] or not loai:
                print("Cần ít nhất một file và --loai. Các loại đang có:\n")
                danh_sach()
                sys.exit(2)
            them(a[1:], loai[0], o["-o"] or RIENG, "--che-so" in co, "--giu-ca" in co)
            return
        if not a or a[0].startswith("-"):
            print(__doc__)
            danh_sach()
            return
        ds = tim(" ".join(a))
        ro = ds and (len(ds) == 1 or ds[0]["diem"] > 1.15 * ds[1]["diem"])
        if not ro:
            print("Có mấy loại gần khớp, chọn một rồi mở bằng mã:\n" if ds else "Không có loại nào khớp. Mở loại gần nhất theo việc văn bản phải làm (bảng trong references/kho/muc-luc.md):\n")
            danh_sach(ds[:8] or None)
            return
        x = ds[0]
        rieng = doc_rieng(o["--rieng"]).get(x["ma"])
        if rieng:
            print(f"KHO RIÊNG CỦA NGƯỜI DÙNG (theo giọng này trước)\n\n{rieng}\n\n{'=' * 40}\n")
        print(x["chu"])
        gan = [y["ma"] for y in ds[1:3] if y["diem"] > .7 * x["diem"]] if "diem" in x else []
        if gan:
            print(f"\nGần khớp nữa: {', '.join(gan)}.")
    except v.LoiDoc as e:
        print(e)
        sys.exit(2)


if __name__ == "__main__":
    main()
