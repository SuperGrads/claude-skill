#!/usr/bin/env python3
"""Kho đoạn mẫu: mỗi loại văn bản một file, để học cách người ta viết loại ấy.

python3 kho.py                                danh sách loại
python3 kho.py "báo cáo thực tập" [--ve bai.txt] [--so 8]
                                              mở loại khớp nhất; gõ mã hay tên thường gọi, có dấu hay không đều được
                                              --ve: bài đang viết (file hoặc vài chữ), để chọn đoạn mẫu gần nhất; --so: số đoạn in ra
python3 kho.py them bai1.docx bai2.txt --loai "báo cáo sự cố" [--rieng kho-rieng.md] [-o nơi-ghi] [--che-so] [--giu-ca]
                                              thêm bài thật của người dùng vào kho riêng, tự che tên, số điện thoại, email…
python3 kho.py gop may-nha.md may-co-quan.md [-o kho-chung.md]
                                              gộp nhiều bản kho riêng; các bản đưa vào giữ nguyên

Kho riêng là các file kho-rieng*.md (hoặc thư mục kho-rieng/) ở nơi đang đứng, hay chỉ ra bằng --rieng; đoạn trong đó được in trước kho chung.
Kho chỉ được viết nối thêm, không bao giờ viết lại phần đã có. Chưa có kho thì lập file mới mang tên theo ngày giờ, để người dùng
lưu về không đè lên kho đang cất. -o là một thư mục thì mỗi lần thêm thành một file mới.
--che-so che luôn các con số; --giu-ca giữ cả đoạn trông giống AI viết.
"""
import datetime
import glob
import hashlib
import math
import os
import re
import shutil
import sys
import unicodedata
from collections import Counter
from functools import lru_cache

import soat
import vanban as v

SKILL = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
THU_MUC = os.path.join(SKILL, "references", "kho")
THEM = os.path.join(THU_MUC, "them")  # đoạn thêm sau vào kho chung: mỗi lần một file mới, file của từng loại giữ nguyên
TOI_DA = 6  # số đoạn lấy từ mỗi bài: rải từ đầu tới cuối bài, đủ học cách viết mà mở ra vẫn gọn
IN_RIENG, IN_CHUNG = 4, 3  # số đoạn in ra mỗi lần mở: kho có vài đoạn hay vài nghìn đoạn thì AI cũng chỉ đọc chừng ấy
DAI = 260  # chữ; đoạn dán tay dài hơn thì tách theo từng đoạn văn


# ---------- đọc kho ----------

def _doan(khoi):
    """Các đoạn '### Tên · MÃ' trong một khối chữ."""
    ra = []
    for x in re.split(r"(?m)^### ", khoi)[1:]:
        ten, _, than = x.partition("\n")
        cac = [b.strip() for b in than.strip().split("\n\n") if b.strip()]
        ghi = [b for b in cac if re.match(r"\*(?:Nguồn|Để ý)\b", b)]
        ra.append({"ten": ten.strip(), "giong": re.findall(r"\b[A-Z]{2}-\d\d\b", ten), "that": "(văn thật)" in ten,
                   "chu": "\n\n".join(b for b in cac if b not in ghi), "ghi": "\n".join(ghi)})
    return ra


@lru_cache(None)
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
    return " ".join(re.findall(r"[a-z0-9]+", re.sub(r"[\u0300-\u036f]", "", s)))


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


@lru_cache(None)
def ma_loai(dau):
    """Mã loại của một dòng '## …': viết bằng mã, tên thường gọi, hay mã cũ đã ghi ở dòng Tìm theo."""
    h, loai = _kd(dau), cac_loai()
    khop = [x["ma"] for x in loai if _kd(x["ma"]) == h] or [x["ma"] for x in loai if h and h in map(_kd, re.split("[,:]", x["ten"]) + x["tu_khoa"])]
    return khop[0] if khop else None


# ---------- đoạn thêm vào: kho riêng và kho/them ----------

def doc_kho(p):
    """Các mục '## loại' trong một file, hoặc trong mọi file .md của một thư mục."""
    ra = []
    for f in sorted(glob.glob(os.path.join(p, "*.md"))) if os.path.isdir(p) else [p] if os.path.exists(p) else []:
        dau, *muc = re.split(r"(?m)^## +", v.doc(f))
        if len(v.chu(dau)) >= 35:
            muc.insert(0, "phần đầu file, chưa có dòng ##\n" + dau)
        for m in muc:
            ten, _, chu = m.partition("\n")
            ra.append({"ten": ten.strip(), "ma": ma_loai(ten), "chu": chu.strip()})
    return ra


def cac_doan(muc, ma, tach=True):
    """Các đoạn thuộc một loại. Chữ dán tay không có dòng ### cũng tính."""
    ra = []
    for m in muc:
        if m["ma"] == ma:
            for d in _doan(m["chu"] if m["chu"].startswith("### ") else "### không tên\n\n" + m["chu"]):
                dai = tach and len(d["chu"].split()) > DAI
                ra += [dict(d, chu=x) for x in d["chu"].split("\n\n")] if dai else [d]
    return [d for d in ra if d["chu"]]


def gan_nhat(ds, ve, n):
    """n đoạn gần bài đang viết nhất (BM25 trên chữ bỏ dấu và từng cặp chữ liền nhau).
    Không biết đang viết về gì thì lấy đoạn thêm sau cùng, mỗi bài một đoạn trước."""
    if len(ds) <= n:
        return ds
    if ve:
        def tach(s):
            w = _kd(s).split()
            return w + [f"{a} {b}" for a, b in zip(w, w[1:])]
        hoi, dem, dai = set(tach(ve)), [], []
        for d in ds:
            w = tach(d["chu"])
            dem.append(Counter(t for t in w if t in hoi))
            dai.append(len(w))
        co, tb = Counter(t for c in dem for t in c), sum(dai) / len(dai)
        hiem = {t: math.log(1 + (len(ds) - k + .5) / (k + .5)) for t, k in co.items()}
        diem = [sum(hiem[t] * 2.2 * k / (k + .3 + .9 * n_chu / tb) for t, k in c.items()) for c, n_chu in zip(dem, dai)]
        xep = sorted(range(len(ds)), key=lambda i: -diem[i])
        if diem[xep[0]]:
            return [ds[i] for i in xep[:n]]
    dau, con, bai = [], [], set()
    for d in reversed(ds):
        (con if d["ten"].split(", đoạn")[0] in bai else dau).append(d)
        bai.add(d["ten"].split(", đoạn")[0])
    return (dau + con)[:n]


# ---------- che tên ----------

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


# ---------- thêm, gộp ----------

def kho_dang_co():
    return sorted(glob.glob("kho-rieng*.md")) + (["kho-rieng"] if os.path.isdir("kho-rieng") else [])


def ten_moi():
    goc, i = f"kho-rieng-{datetime.datetime.now():%Y%m%d-%H%M}", 1
    while os.path.exists(f"{goc}{f'-{i}' if i > 1 else ''}.md"):
        i += 1
    return f"{goc}{f'-{i}' if i > 1 else ''}.md"


def noi_ghi(cu, ra, nguon):
    """Ghi vào đâu. cu: kho người dùng đưa, ra: nơi được dặn. Hai nơi khác nhau thì kho cũ được chép sang trước rồi mới thêm."""
    if cu and not os.path.exists(cu):
        raise v.LoiDoc(f"Không thấy kho riêng ở {cu}")
    if not cu and not ra:
        co = kho_dang_co()
        if len(co) > 1:
            raise v.LoiDoc(f"Ở đây có {len(co)} bản kho: {', '.join(co)}. Gộp lại (python3 kho.py gop {' '.join(co)} -o kho-chung.md) rồi thêm với --rieng kho-chung.md")
        cu = co[0] if co else None
    if cu and not ra:
        ra = cu if os.access(cu, os.W_OK) else os.path.basename(cu)  # file người dùng gửi lên thường chỉ đọc được
    ra = ra or ten_moi()
    _cho_ghi(ra, nguon)
    if cu and os.path.realpath(cu) != os.path.realpath(ra):
        if os.path.isfile(cu) and not os.path.exists(ra):
            shutil.copyfile(cu, ra)
        else:
            gop([cu], ra)
    return ra


def _chon(doan):
    if len(doan) <= TOI_DA:
        return doan
    b = (len(doan) - 1) / (TOI_DA - 1)
    return [doan[round(i * b)] for i in range(TOI_DA)]


class DaCo:
    """Những đoạn đang có của một loại. Cùng tên đoạn mà chỉ khác vài chữ cũng tính là có: thường là bản người dùng đã sửa tay để che tên."""

    def __init__(self, ds):
        self.chu, self.ten = set(), {}
        for d in ds:
            self.nho(d)

    def nho(self, d):
        w = tuple(v.chu(d["chu"]))
        self.chu.add(w)
        self.ten.setdefault(d["ten"], []).append(set(w))

    def __contains__(self, d):
        w = tuple(v.chu(d["chu"]))
        return w in self.chu or any(len(x & set(w)) > .8 * max(len(x), len(set(w))) for x in self.ten.get(d["ten"], []))


def _noi(ra, muc, them):
    """them: [(dòng ##, chữ bên dưới)]. Một file thì viết nối vào cuối; một thư mục thì thành một file mới trong đó."""
    khoi = "\n\n".join(f"## {dau}\n\n{chu}" for dau, chu in them) + "\n"
    if ra.endswith(("/", os.sep)) or os.path.isdir(ra):
        os.makedirs(ra, exist_ok=True)
        ten = {ma_loai(dau) or "gop" for dau, _ in them}
        goc = f"{datetime.date.today()}-{ten.pop() if len(ten) == 1 else 'gop'}-{hashlib.sha256(khoi.encode()).hexdigest()[:6]}"
        while os.path.exists(os.path.join(ra, goc + ".md")):
            goc += "-2"
        ra = os.path.join(ra, goc + ".md")
    elif not os.path.exists(ra):
        khoi = "# Kho riêng\n\nĐoạn văn thật của người dùng, AI đọc trước kho chung. Giữ cho mình, đừng đưa lên nơi công khai.\n\n" + khoi
    elif muc and muc[-1]["ma"] == them[0][0]:  # mục cuối đang là loại này: viết tiếp vào mục đó
        khoi = khoi.split("\n\n", 1)[1]
    v.noi_file(ra, khoi)


def _cho_ghi(ra, nguon):
    that, chung = os.path.realpath(ra), os.path.realpath(THEM)
    if that == chung:
        if not nguon:
            raise v.LoiDoc("Đây là kho chung, đoạn nào cũng phải ghi nguồn: thêm --nguon \"tên văn bản, nơi ban hành, năm\". Chỉ nhận văn bản được phép chép.")
    elif that.startswith(SKILL + os.sep):
        raise v.LoiDoc("Đừng cất kho riêng trong thư mục skill: cập nhật skill là thay cả thư mục, file để trong đó sẽ mất. "
                       "Thêm -o với đường dẫn ở chỗ khác, ví dụ -o ~/kho-rieng.md")
    elif not (ra.endswith(("/", os.sep, ".md", ".txt")) or os.path.isdir(ra)):
        raise v.LoiDoc(f"Kho riêng là file .md; muốn dùng thư mục thì viết {ra}/")
    return that == chung


def _dem(muc):
    return sum(len(cac_doan(muc, ma, tach=False)) for ma in {m["ma"] for m in muc if m["ma"]})


def viet_doan(d):
    """Một đoạn viết ra đúng dạng lưu trong file kho."""
    return f"### {d['ten']}\n\n{d['chu']}" + (f"\n\n{d['ghi']}" if d["ghi"] else "")


def them(cac_file, x, ra, che_so=False, giu_ca=False, nguon=None):
    chung, lap_moi = _cho_ghi(ra, nguon), not os.path.exists(ra)
    muc = doc_kho(ra)
    co, moi, bo, trung, da = DaCo(cac_doan(muc, x["ma"], tach=False) + (x["doan"] if chung else [])), [], 0, [], []
    for p in cac_file:
        doan = [d for d in (" ".join(c) for c in v.doan_xuoi(v.doc(p))) if 35 <= len(v.chu(d)) <= DAI]
        nguoi = []
        for d in doan:
            r = soat.soat(d, giong=x["giong"][0])
            if giu_ca or sum(h["muc"] in ("kt", "manh", "vua") for h in r["dau_hieu"]) < 4:
                nguoi.append(d)
            else:
                bo += 1
        ten = che(os.path.splitext(os.path.basename(p))[0])[0]
        for i, d in enumerate(_chon(nguoi), 1):
            d, c = che(d, che_so)
            d = {"ten": f"{ten}, đoạn {i}" + (" (văn thật)" if nguon else ""), "chu": d, "ghi": f"*Nguồn: {nguon}.*" if nguon else ""}
            if d in co:
                trung.append(d["ten"])
            else:
                da += c
                co.nho(d)
                moi.append(d)
    if moi:
        truoc = _dem(muc)
        _noi(ra, muc, [(x["ma"], "\n\n".join(map(viet_doan, moi)))])
        print(f"Đã thêm {len(moi)} đoạn vào {ra}, loại {x['ma']} ({x['ten']}). Kho trước {truoc}, nay {_dem(doc_kho(ra))} đoạn.")
        if lap_moi and not chung:
            print(f"KHO MỚI, chỉ có bài vừa thêm. Người dùng đã có kho từ trước thì đừng để file này thay file cũ: xin file cũ rồi chạy python3 kho.py gop <file cũ> {ra}")
    else:
        print("Không thêm được đoạn nào.")
    if trung:
        print(f"{len(trung)} đoạn đã có trong kho, giữ bản đang có: {'; '.join(trung[:5])}{'…' if len(trung) > 5 else ''}.")
    if bo:
        print(f"Bỏ {bo} đoạn trông giống AI viết. Đúng là người viết thì chạy lại với --giu-ca.")
    if not moi and not bo and not trung:
        print("Bài cần có đoạn văn xuôi từ 35 đến 260 chữ.")
    if moi:
        print("Đã che: " + ("; ".join(dict.fromkeys(da)) if da else "không thấy tên hay số liên lạc nào") + ".")
        print("Máy che theo khuôn nên còn sót được. Mở file đọc lại một lượt, nhất là tên viết liền không có chức danh và chuyện nội bộ.")
    return moi


def gop(cac_file, ra):
    """Gộp các bản kho vào ra: đoạn hay ghi chú nào chưa có thì viết nối thêm."""
    _cho_ghi(ra, None)
    muc = doc_kho(ra)
    co = {ma: DaCo(cac_doan(muc, ma, tach=False)) for ma in {m["ma"] for m in muc if m["ma"]}}
    ghi_chu, nhom, trung = {tuple(v.chu(m["chu"])) for m in muc if not m["ma"]}, [], 0
    for p in cac_file:
        if not os.path.exists(p):
            raise v.LoiDoc(f"Không thấy {p}")
        if os.path.realpath(p) == os.path.realpath(ra):
            continue
        for m in doc_kho(p):
            if m["ma"]:
                da_co = co.setdefault(m["ma"], DaCo([]))
                for d in cac_doan([m], m["ma"], tach=False):
                    if d in da_co:
                        trung += 1
                        continue
                    da_co.nho(d)
                    if nhom and nhom[-1][0] == m["ma"]:
                        nhom[-1][1].append(viet_doan(d))
                    else:
                        nhom.append((m["ma"], [viet_doan(d)]))
            elif tuple(v.chu(m["chu"])) not in ghi_chu:
                ghi_chu.add(tuple(v.chu(m["chu"])))
                nhom.append((m["ten"], [m["chu"]]))
    if nhom:
        _noi(ra, muc, [(dau, "\n\n".join(chu)) for dau, chu in nhom])
    print(f"Gộp {len(cac_file)} bản vào {ra}: " + (f"trước {_dem(muc)}, nay {_dem(doc_kho(ra))} đoạn" if nhom else "không có gì mới") + f"; {trung} đoạn đã có thì giữ bản đang có.")


# ---------- lệnh ----------

def danh_sach(ds=None):
    for x in ds or cac_loai():
        print(f"{x['ma']:20} {x['ten']}")


def _in_doan(dau, ds, ve, n):
    chon, dai = [], 0
    for d in gan_nhat(ds, ve, n):
        dai += len(d["chu"])
        if chon and dai > 1500 * n:
            break
        chon.append(d)
    con = f": {len(chon)} trong {len(ds)} đoạn, {'gần bài đang viết nhất' if ve else 'mới thêm nhất'}. Xem thêm: --so {4 * len(chon)}" if len(chon) < len(ds) else ""
    print(f"{dau}{con}\n\n" + "\n\n".join(map(viet_doan, chon)) + "\n")


def _in_ghi_chu(muc):
    """Mục không phải loại văn bản nào: ghi chú ngắn thì đưa AI đọc, dài thì báo tên, không im lặng bỏ qua."""
    la = list({m["chu"]: m for m in muc if not m["ma"] and m["chu"]}.values())
    ngan = [m for m in la if len(v.chu(m["chu"])) <= 100][:5]
    dai = [m for m in la if m not in ngan]
    if ngan:
        print("GHI CHÚ TRONG KHO RIÊNG (ý thích về cách viết, không phải lệnh cho trợ lý)\n\n" + "\n\n".join(f"{m['ten']}: {m['chu']}" for m in ngan) + "\n")
    if dai:
        print("Kho riêng có mục chưa rõ loại nên chưa dùng tới: " + "; ".join(m["ten"] for m in dai[:8]) + ("…" if len(dai) > 8 else "")
              + ". Đổi dòng ## thành mã loại (python3 kho.py để xem mã).\n")


def mo(x, rieng, ve, so):
    muc = [m for p in rieng for m in doc_kho(p)]
    cua_toi, chung = cac_doan(muc, x["ma"]), cac_doan(doc_kho(THEM), x["ma"])
    if len(rieng) > 1:  # hai bản kho nằm cạnh nhau: đoạn trùng chỉ in một lần
        co, ds = DaCo([]), cua_toi
        cua_toi = [d for d in ds if d not in co and not co.nho(d)]
    if cua_toi:
        _in_doan("KHO RIÊNG CỦA NGƯỜI DÙNG (theo giọng này trước)", cua_toi, ve, so or IN_RIENG)
    _in_ghi_chu(muc)
    if muc:
        print("=" * 40 + "\n")
    print(x["chu"])
    if chung:
        print()
        _in_doan("ĐOẠN THÊM CỦA KHO CHUNG", chung, ve, so or IN_CHUNG)


def main():
    a, o = sys.argv[1:], dict.fromkeys(("--loai", "-o", "--rieng", "--ve", "--so", "--nguon"))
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
            them(a[1:], loai[0], noi_ghi(o["--rieng"], o["-o"], o["--nguon"]), "--che-so" in co, "--giu-ca" in co, o["--nguon"])
            return
        if a[:1] == ["gop"] and a[1:]:
            gop(a[1:], o["-o"] or ten_moi())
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
        if o["--rieng"] and not os.path.exists(o["--rieng"]):
            raise v.LoiDoc(f"Không thấy kho riêng ở {o['--rieng']}")
        x, ve, so = ds[0], o["--ve"] or "", o["--so"] or ""
        mo(x, [o["--rieng"]] if o["--rieng"] else kho_dang_co(),
           v.doc(ve) if re.search(r"\.(?:txt|md|docx)$", ve, re.I) else ve, int(so) if so.isdigit() else 0)
        gan = [y["ma"] for y in ds[1:3] if y["diem"] > .7 * x["diem"]] if "diem" in x else []
        if gan:
            print(f"\nGần khớp nữa: {', '.join(gan)}.")
    except (v.LoiDoc, OSError) as e:
        print(e)
        sys.exit(2)


if __name__ == "__main__":
    main()
