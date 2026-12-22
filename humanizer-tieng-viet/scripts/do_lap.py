#!/usr/bin/env python3
"""Dò khuôn lặp trong chính bài vừa viết. Dùng: python3 do_lap.py bai.txt [bai_truoc.txt ...]

Đưa thêm các bài đã viết trước để xem bài mới có dùng lại khung cũ không.
Chỉ dùng thư viện chuẩn. Mốc lấy từ 13.000 bài diễn đàn người Việt viết trước 2022.
"""
import re
import sys
import unicodedata
from collections import Counter


def cau_cua(doan):
    d = re.sub(r"(\d)[.,](\d)", r"\1_\2", doan.strip())
    return [c.replace("_", ",") for c in re.split(r"(?<=[.!?…])[\"”’)]*\s+", d) if re.search(r"\w", c)]


def tu(c):
    return re.findall(r"[^\W_]+(?:[.,]\d+)*", c.lower())


def doc(p):
    t = unicodedata.normalize("NFC", open(p, encoding="utf-8-sig").read())
    return [cau_cua(d) for d in re.split(r"\n+", t) if re.search(r"\w", d)]


def kieu_mo(c):
    """Kiểu mở bài, để so giữa nhiều bài."""
    dau = " ".join(c.lower().split()[:7])
    if re.search(r"\d{1,2}(h|:| giờ)|sáng nay|hôm nay|đêm qua|tối qua|chiều nay|tuần này", dau):
        return "mốc thời gian"
    if c.strip().endswith("?"):
        return "câu hỏi"
    w = (tu(c) or [""])[0]
    if w in ("mình", "tôi", "em"):
        return "tự xưng"
    if w in ("nếu", "khi"):
        return "điều kiện"
    if w in ("theo",):
        return "dẫn nguồn"
    if re.match(r"[$#\d]", c.strip()):
        return "tên mã hoặc con số"
    return ""


def soi(doan):
    loi = []
    van = [d for d in doan if len(d) >= 2]
    cau = [c for d in doan for c in d]
    k = len(van)
    ngan = [d[0] for d in van if len(tu(d[0])) <= 8]
    if len(ngan) >= 3 and len(ngan) / k >= 0.6:
        loi.append(f"MỞ ĐOẠN BẰNG CÂU NHÃN: {len(ngan)}/{k} đoạn mở bằng câu dưới 9 chữ. Nhập câu đó vào câu sau hoặc vào thẳng chuyện:\n    " + "\n    ".join(ngan))
    ket = [d[-1] for d in van if len(tu(d[-1])) <= 8]
    if len(ket) >= 3 and len(ket) / k >= 0.6:
        loi.append(f"ĐÓNG ĐOẠN BẰNG CÂU CHỐT NGẮN: {len(ket)}/{k} đoạn:\n    " + "\n    ".join(ket))
    mo = Counter(tu(d[0])[0] for d in doan if tu(d[0]) and len(d) >= 1 and not tu(d[0])[0].isdigit())
    for w, n in mo.items():
        if n >= 3 and n / len(doan) >= 0.5:
            loi.append(f"MỞ ĐOẠN CÙNG MỘT TỪ: \"{w}\" ở {n} đoạn")
    dau = Counter(" ".join(tu(c)[:2]) for c in cau if len(tu(c)) >= 5)
    for w, n in dau.items():
        if n >= 3 and n / max(1, len(cau)) >= 0.25:
            loi.append(f"MỞ CÂU GIỐNG NHAU: \"{w}…\" {n} lần")
    chuoi = 1
    dai = [len(tu(c)) for d in van for c in d]
    for a, b in zip(dai, dai[1:]):
        chuoi = chuoi + 1 if min(a, b) >= 6 and abs(a - b) <= 0.15 * max(a, b) else 1
        if chuoi == 4:
            loi.append("BỐN CÂU LIỀN DÀI GẦN BẰNG NHAU")
    lk = sum(any(c.count(",") - len(re.findall(r"\d,\d", c)) >= 4 for c in d) for d in van)
    if k >= 3 and lk >= 3 and lk / k >= 0.6:
        loi.append(f"ĐOẠN NÀO CŨNG LÀ MỘT CHUỖI LIỆT KÊ DÀI: {lk}/{k} đoạn. Tách một phần thành quan hệ vì, nên, khi, trong lúc")
    cum = Counter()
    for c in cau:
        w = [x for x in tu(c) if not x[0].isdigit()]
        cum.update({" ".join(w[i:i + 3]) for i in range(len(w) - 2)})
    lap = [f"{g} ({n})" for g, n in cum.most_common(6) if n >= 4]
    if lap:
        loi.append("CỤM LẶP TỪ 4 LẦN: " + "; ".join(lap))
    return loi


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        sys.exit(2)
    try:
        bai = [doc(p) for p in a]
    except (OSError, UnicodeDecodeError) as e:
        print(f"Không đọc được file: {e}")
        sys.exit(2)
    d = bai[0]
    print("Đọc riêng câu đầu các đoạn (xếp lại mà giống mục lục thì phải sửa):")
    for x in d:
        print(f"  [{len(tu(x[0]))} chữ] {x[0][:90]}")
    cut = [c for x in d if len(x) >= 2 for c in x if len(tu(c)) <= 4]
    if cut:
        print("Câu từ 4 chữ trở xuống, tự hỏi bỏ đi có mất gì không: " + " | ".join(cut))
    loi = soi(d)
    for i, b in enumerate(bai[1:], 1):
        gi = []
        if len(b) == len(d) and len(d) >= 4:
            gi.append(f"cùng {len(d)} đoạn")
        if tu(b[0][0])[:2] == tu(d[0][0])[:2]:
            gi.append("câu mở bài giống nhau")
        hoi = lambda z: any(c.strip().endswith("?") for x in z[-2:] for c in x)
        if hoi(b) and hoi(d):
            gi.append("cùng kết bằng câu hỏi")
        if len(gi) >= 2:
            loi.append(f"DÙNG LẠI KHUNG CỦA BÀI TRƯỚC ({a[i]}): " + ", ".join(gi))
    km = kieu_mo(d[0][0])
    trung = [p for p, b in zip(a[1:], bai[1:]) if km and kieu_mo(b[0][0]) == km]
    if trung and (len(trung) >= 2 or len(bai) == 2):
        loi.append(f"MỞ BÀI CÙNG KIỂU VỚI BÀI TRƯỚC: đều mở bằng {km} ({len(trung)} bài). Mở bằng thứ khác trong bài: nhận định, việc mình làm, điều người khác hay nghĩ")
    for x in loi:
        print("- " + x)
    print("Không thấy khuôn lặp nào đo được." if not loi else "Sửa từng chỗ theo nội dung của nó, đừng thay tất cả bằng cùng một kiểu mới.")
    sys.exit(1 if loi else 0)


if __name__ == "__main__":
    main()
