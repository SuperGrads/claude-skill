#!/usr/bin/env python3
"""Lấy văn người viết từ C4 tiếng Việt để dạy bot chấm thử. Chỉ để đo: văn bản lấy về không đưa vào repo.

python3 scripts/lay_c4.py ra.jsonl [số mảnh]     mặc định 6 mảnh, mỗi mảnh chừng 110 MB

C4 (allenai/c4, giấy phép ODC-BY cho bộ sưu tập) là web gom tới năm 2020, tức là trước ChatGPT. Quyền với từng bài vẫn của
người viết, nên kho đoạn mẫu không chép bài nào ở đây; trong skill chỉ có trọng số và ngưỡng tính từ chúng.
Mỗi dòng ra: {"phong_cach", "mien", "nam", "phan": "day" | "thu", "t"}. Chia dạy, thử theo tên miền, một trang không nằm ở cả hai bên.
"""
import gzip
import hashlib
import io
import json
import os
import re
import sys
import urllib.request
from collections import Counter

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "humanizer-tieng-viet", "scripts"))
import vanban as v  # noqa: E402

GOC = "https://huggingface.co/datasets/allenai/c4/resolve/main/multilingual/c4-vi.tfrecord-{:05d}-of-01024.json.gz"
PHONG_CACH = (  # khớp trước thì lấy trước. Trang truyện mạng bỏ hẳn: phần lớn là truyện Trung Quốc dịch máy
    ("hành chính", r"\.gov\.vn$"),
    ("chính luận", r"tapchicongsan|dangcongsan|nhandan|qdnd|tuyengiao|xaydungdang|tapchiqptd|lyluanchinhtri|\.org\.vn$"),
    ("khoa học, giáo dục", r"\.edu\.vn$|\.ac\.vn$|tailieu|luanvan|giaoan|violet|hoc247|loigiaihay|vietjack|wikipedia"),
    ("báo chí", r"vnexpress|dantri|tuoitre|thanhnien|vietnamnet|vtv|vov|laodong|tienphong|baomoi|24h\.com|kenh14|nld\.com|zing|soha|cafef|vietnamplus|plo\.vn|^(?:www\.)?bao[a-z]+\.(?:vn|com|com\.vn)$"),
    ("văn chương", r"vanhoc|vnthuquan|thivien|vietmessenger|gacsach|nhavan|vanchuong|vanvn"),
    ("sinh hoạt", r"forum|diendan|webtretho|otofun|voz|tinhte|lamchame|blogspot|wordpress|spiderum|5giay|vn-zoom|ttvnol"),
)
TOI_DA = {"mien": 6, "loai": 3000}
RAC = re.compile(r"liên hệ ngay|hotline|giá rẻ|khuyến mãi|đặt hàng|mua ngay|giao hàng|cam kết|uy tín|chất lượng cao|click|đăng ký ngay|copyright|bản quyền|casino|cá cược|nhà cái|xổ số|soi kèo|sex|phim hd|tải về|download|"
                 r"javascript|cookie|đăng nhập|lượt xem|trả lời với trích dẫn|http|www\.|@|\.(?:com|vn)\b|→|►|\||✅|☎|0\d{9}")
CAU = re.compile(r"[.!?…][\"”)]*$")


def khuc(t, hat):
    """Một khúc 60–220 chữ gồm các đoạn văn xuôi liền nhau, chọn ổn định theo địa chỉ bài."""
    doan = [" ".join(d.split()) for d in t.split("\n")]
    tot = [d if 12 <= len(d.split()) <= 220 and CAU.search(d) and not RAC.search(d.lower()) and d.count(",") < len(d.split()) / 5 and not d.isupper() else "" for d in doan]
    nhom, dang = [], []
    for d in tot + [""]:
        if d:
            dang.append(d)
        elif dang:
            nhom.append(dang)
            dang = []
    ung = []
    for g in nhom:
        for i in range(len(g)):
            ra, n = [], 0
            for d in g[i:]:
                if n + len(d.split()) > 220:
                    break
                ra.append(d)
                n += len(d.split())
                if n >= 60 + hat % 90:
                    break
            if n >= 60:
                ung.append("\n".join(ra))
    return ung[hat % len(ung)] if ung else None


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    so_manh, dem, mien_dem, da_co = int(sys.argv[2]) if len(sys.argv) > 2 else 6, Counter(), Counter(), set()
    with open(sys.argv[1], "w", encoding="utf-8") as ra:
        for i in range(so_manh):
            with urllib.request.urlopen(GOC.format(i * 1024 // so_manh)) as r, gzip.open(io.BufferedReader(r, 1 << 20), "rt", encoding="utf-8") as f:
                for dong in f:
                    x = json.loads(dong)
                    m = re.match(r"https?://([^/:]+)", x["url"])
                    mien = re.sub(r"^www\.", "", m.group(1).lower()) if m else ""
                    pc = next((p for p, mau in PHONG_CACH if re.search(mau, mien)), None)
                    if not pc or x["timestamp"][:4] > "2021" or dem[pc] >= TOI_DA["loai"] or mien_dem[mien] >= TOI_DA["mien"] * (20 if pc in ("báo chí", "chính luận") else 5 if pc != "sinh hoạt" else 1):
                        continue
                    t = khuc(x["text"], int(hashlib.sha256(x["url"].encode()).hexdigest()[:8], 16))
                    if not t or not v.la_tieng_viet(t):
                        continue
                    w = t.lower().split()
                    cum = {hash(tuple(w[j:j + 8])) for j in range(0, len(w) - 8, 4)}
                    if len(cum & da_co) > len(cum) * .2:
                        continue  # bài chép lại
                    da_co |= cum
                    dem[pc] += 1
                    mien_dem[mien] += 1
                    goc = ".".join(mien.split(".")[-3:]) if pc != "sinh hoạt" else mien
                    phan = "thu" if int(hashlib.sha256(goc.encode()).hexdigest()[:4], 16) % 10 < 3 else "day"
                    ra.write(json.dumps({"phong_cach": pc, "mien": mien, "nam": x["timestamp"][:4], "phan": phan, "t": t}, ensure_ascii=False) + "\n")
            print(f"mảnh {i + 1}/{so_manh}: {dict(dem)}", flush=True)


if __name__ == "__main__":
    main()
