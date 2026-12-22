#!/usr/bin/env python3
"""Đo bản sửa khác bản gốc bao nhiêu. Dùng: python3 do_thay_doi.py goc.txt sua.txt [--nguong 30] [--rut-gon]

--rut-gon: chỉ dùng khi người dùng nhờ rút ngắn; bỏ kiểm độ dài.

Chỉ dùng thư viện chuẩn. Mã thoát: 0 đạt, 1 chưa đạt, 2 lỗi đầu vào.
Đây là thước đo mức thay đổi, không phải máy dò AI.
"""
import re
import sys
import unicodedata
from difflib import SequenceMatcher

DAI_TU, DAI_DEN = 75, 120  # ngoài khoảng này là rút gọn hoặc viết thêm, không còn là sửa
NGUONG_KHUNG = 45  # tạm định từ vài cặp bài mẫu, chỉnh khi có thêm bài thật
GAN_NGUYEN = 0.75  # từ mức này trở lên coi là câu cũ thay vài từ


def doc(p):
    with open(p, encoding="utf-8-sig") as f:
        return unicodedata.normalize("NFC", f.read())


def tach_doan(t):
    return [d for d in re.split(r"\n\s*\n", t.strip()) if d.strip()]


def tach_cau(t):
    cau = []
    for dong in t.splitlines():
        for c in re.split(r"(?<=[.!?…])[\"”’)]*\s+", dong.strip()):
            if re.search(r"\w", c):
                cau.append(c.strip())
    return cau


def tu(c):
    return re.findall(r"\w+", c.lower())


def so(t):
    return set(re.findall(r"\d+(?:[.,:/]\d+)*", t))


def khung(goc, sua):
    """% chất liệu bản gốc (cụm 2 từ) xuất hiện lại ở bản sửa theo ĐÚNG thứ tự cũ.
    Bắt được kiểu chỉ tách câu, gộp câu, thay từ mà giữ nguyên mạch bài."""
    g, s = tu(goc), tu(sua)
    a, b = list(zip(g, g[1:])), list(zip(s, s[1:]))
    if not a or not b:
        return 0.0
    truoc = [0] * (len(b) + 1)
    for x in a:  # chuỗi con chung dài nhất
        nay = [0]
        for j, y in enumerate(b, 1):
            nay.append(truoc[j - 1] + 1 if x == y else max(truoc[j], nay[-1]))
        truoc = nay
    return 100 * truoc[-1] / len(b)


def main():
    a = sys.argv[1:]
    nguong = 30.0
    rut_gon = "--rut-gon" in a
    a = [x for x in a if x != "--rut-gon"]
    if "--nguong" in a:
        i = a.index("--nguong")
        try:
            nguong = float(a[i + 1])
        except (IndexError, ValueError):
            sys.exit(2)
        del a[i:i + 2]
    if len(a) != 2:
        print(__doc__)
        sys.exit(2)
    try:
        goc, sua = doc(a[0]), doc(a[1])
    except (OSError, UnicodeDecodeError) as e:
        print(f"Không đọc được file: {e}")
        sys.exit(2)
    cg, cs = tach_cau(goc), tach_cau(sua)
    if not cg or not cs:
        print("File trống.")
        sys.exit(2)

    tg = [tu(c) for c in cg]
    giu, vi_tri = [], []
    for c in cs:
        w = tu(c)
        r, i = max((SequenceMatcher(None, g, w, autojunk=False).ratio(), -k) for k, g in enumerate(tg))
        if r >= GAN_NGUYEN:
            giu.append((r, c))
        if r >= 0.4:
            vi_tri.append(-i)
    pt = 100 * len(giu) / len(cs)
    dao = sum(1 for x, y in zip(vi_tri, vi_tri[1:]) if y < x)

    print(f"Câu gần như y nguyên: {len(giu)}/{len(cs)} ({pt:.0f}%), ngưỡng sửa sâu {nguong:.0f}%")
    kh = khung(goc, sua)
    print(f"Chữ cũ giữ đúng thứ tự cũ: {kh:.0f}%, ngưỡng sửa sâu {NGUONG_KHUNG}%")
    dd = 100 * len(tu(sua)) / max(1, len(tu(goc)))
    print(f"Độ dài so với bản gốc: {dd:.0f}%, sửa bài thì giữ từ {DAI_TU} đến {DAI_DEN}%")
    print(f"Số câu: {len(cg)} -> {len(cs)}; số đoạn: {len(tach_doan(goc))} -> {len(tach_doan(sua))}")
    if len(vi_tri) * 2 >= len(cs) and len(vi_tri) >= 3:
        print(f"Chỗ đổi thứ tự ý (ước lượng): {dao}")
    else:
        print("Thứ tự ý: câu đã khác nhiều nên không đo được, tự đối chiếu bằng mắt")
    mat, them = sorted(so(goc) - so(sua)), sorted(so(sua) - so(goc))
    if mat:
        print("Số có trong bản gốc, mất ở bản sửa: " + ", ".join(mat))
    if them:
        print("CẢNH BÁO, số chỉ có ở bản sửa (kiểm tra có bịa không): " + ", ".join(them))
    for r, c in giu:
        print(f"  [{r:.0%}] {c}")
    dai_ok = rut_gon or DAI_TU <= dd <= DAI_DEN
    dat = pt <= nguong and kh <= NGUONG_KHUNG and dai_ok
    loi = []
    if pt > nguong or kh > NGUONG_KHUNG:
        loi.append("đổi quá ít, viết lại từ ý theo references/sua-sau.md")
    if not dai_ok:
        loi.append("mất nội dung, trả lại các ý đã bỏ" if dd < DAI_TU else "dài thêm nhiều, kiểm tra ý tự thêm")
    print("Kết quả: " + ("ĐẠT" if dat else "CHƯA ĐẠT: " + "; ".join(loi)))
    sys.exit(0 if dat else 1)


if __name__ == "__main__":
    main()
