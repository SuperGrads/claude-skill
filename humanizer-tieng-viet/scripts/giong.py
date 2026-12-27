#!/usr/bin/env python3
"""Mở đúng một giọng thay vì đọc cả file.

python3 giong.py                 danh sách mã
python3 giong.py HC-01 [GD-07]   quy tắc của giọng, dấu hiệu AI riêng của nhóm, đoạn mẫu trong kho, một ví dụ trước và sau
"""
import glob
import os
import re
import sys

import kho
import vanban  # noqa: F401 – để in được chữ Việt trên Windows

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references")
DOC_THEM = {
    "van-su-pham.md": ("GD-01 GD-02 GD-03 GD-04 GD-05 GD-06 GD-07 GD-08", "giáo án, bài văn mẫu, nhận xét, sáng kiến"),
    "bai-dang-mxh.md": ("DS-01 DS-09 DS-10 KT-07 HC-11 EN-01", "quy ước từng nơi đăng"),
}


def _doc(p):
    with open(os.path.join(R, p), encoding="utf-8") as f:
        return f.read()


def _khoi():
    """mã -> (file, khối chữ của giọng đó)"""
    ra = {}
    for p in sorted(glob.glob(os.path.join(R, "giong", "*.md"))) + [os.path.join(R, "tieng-anh.md")]:
        ten = os.path.relpath(p, R)
        for m in re.finditer(r"(?ms)^### ([A-Z]{2}-\d\d)\. .*?(?=^#{2,3} |^---|\Z)", _doc(ten)):
            ra[m.group(1)] = (ten, m.group(0).strip())
    return ra


def danh_sach():
    return list(_khoi())


def lay(ma):
    ma = ma.upper()
    ten, khoi = _khoi()[ma]
    t = _doc(ten)
    ra = [khoi]
    for m in re.finditer(r"(?ms)^## (?:Dấu hiệu AI|Quy ước không phải giọng AI|Đặc điểm của văn bản thật|Quy tắc an toàn).*?(?=^## |^---|\Z)", t):
        ra.append(m.group(0).strip())
    loai, doan = kho.theo_giong(ma)
    if doan:
        chon = doan[:2] + [d for d in reversed(doan[2:]) if d["that"]][:2]  # hai đoạn trong file loại, hai đoạn văn thật cùng giọng
        ra.append("ĐOẠN MẪU (học cách nối câu, không chép chi tiết)\n" + "\n\n".join(f"### {d['ten']}\n\n{d['chu']}" for d in chon))
    if loai:
        ra.append("Kho cho giọng này, có thêm đoạn mẫu và cách đi bài: " + "; ".join(f"python3 scripts/kho.py {x['ma']}" for x in loai))
    m = re.search(rf"(?ms)^## [^\n]*\b{ma}\b[^\n]*\n.*?(?=^## |^---|\Z)", _doc("vi-du-mau.md"))
    if m:
        ra.append("VÍ DỤ SỬA\n" + m.group(0).strip())
    ra += [f"Đọc thêm khi cần: references/{tep} ({y})" for tep, (ds, y) in DOC_THEM.items() if ma in ds.split()]
    return f"[references/{ten}]\n" + "\n\n".join(ra)


def main():
    if len(sys.argv) < 2:
        for ma, (_, k) in _khoi().items():
            print(k.split("\n")[0].lstrip("# "))
        return
    for ma in sys.argv[1:]:
        try:
            print(lay(ma) + "\n")
        except KeyError:
            print(f"Không có mã {ma}. Chạy không kèm mã để xem danh sách.")
            sys.exit(2)


if __name__ == "__main__":
    main()
