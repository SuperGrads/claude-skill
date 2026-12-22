#!/usr/bin/env python3
"""So một bài tiếng Việt với văn người thật, chỉ ra chỗ lệch. Dùng: python3 do_giong.py bai.txt [--loai mxh|bao]

Mốc so sánh đo từ (12/2026):
  mxh: bài cá nhân, gồm 6.000 bài diễn đàn Tinh tế trước 2022 (người viết xưng mình/em/tôi)
       và 1.675 bài Facebook năm 2020 (bộ NICS20); lấy mốc rộng hơn trong hai bộ
  bao: 4.000 bài báo người viết, đối chiếu 4.000 bài AI viết lại (bộ ICCIES-2025-DetectAI)
Đây là thước để SỬA, không phải máy dò AI: bài không lệch chỗ nào vẫn có thể do AI viết.
Chỉ dùng thư viện chuẩn.
"""
import re
import sys
import unicodedata
from statistics import mean, pstdev

KHAU_NGU = "thì mà còn rồi đấy nhé nhỉ chứ cứ thôi luôn đâu à nha".split()
# p10, p90 của văn người
MOC = {
    "mxh": {"cv": 0.29, "khau_ngu": 62, "khau_ngu_thap": 9, "viec_su": 11.5, "nhung": 13},
    "bao": {"cv": 0.25, "khau_ngu": 20, "khau_ngu_thap": 0, "viec_su": 15, "nhung": 19},
}
# cụm đã kiểm: AI dùng nhiều gấp 3 lần người trở lên
CUM = [
    r"không chỉ[^.!?]{3,120}mà còn", r"không chỉ (đơn thuần )?là", r"minh chứng (rõ nét |rõ ràng )?cho",
    r"nhấn mạnh (rằng|tầm quan trọng)", r"tầm quan trọng của", r"đóng vai trò", r"góp phần", r"mang lại|mang đến",
    r"thể hiện (sự|rõ)", r"phản ánh", r"trong bối cảnh", r"đánh dấu (một|bước)", r"bước ngoặt", r"khẳng định vị thế",
    r"sâu sắc", r"bức tranh|hành trình|dấu ấn|chìa khóa|hành trang", r"thu hút sự chú ý", r"nỗ lực không ngừng|không ngừng",
    r"(nền tảng|bước đi) vững chắc", r"đòi hỏi sự", r"một cách \w+", r"tạo nên một", r"điều này (không chỉ|cho thấy|giúp)",
]


def do(t):
    t = unicodedata.normalize("NFC", t)
    t = re.sub(r"(\d)[.,](\d)", r"\1\2", t)
    cau = [c for c in re.split(r"(?<=[.!?…])[\"”’)]*\s+|\n+", t) if re.search(r"\w", c)]
    tu_cau = [w for w in (re.findall(r"[^\W_]+", c.lower()) for c in cau) if w]
    tu = [x for w in tu_cau for x in w]
    n = max(1, len(tu))
    dai = [len(w) for w in tu_cau] or [0]
    k = 1000 / n
    return {
        "n": n, "so_cau": len(dai), "cv": pstdev(dai) / mean(dai) if mean(dai) else 0, "tb": mean(dai), "max": max(dai),
        "khau_ngu": sum(tu.count(x) for x in KHAU_NGU) * k,
        "viec_su": sum(tu.count(x) for x in ("việc", "sự")) * k, "nhung": tu.count("những") * k,
        "mo": [c.strip()[:50] for c in cau if re.match(r"(việc|sự|điều (này|đó))\b", c.strip().lower())],
        "cum": [m.group(0) for p in CUM for m in re.finditer(p, t.lower())],
    }


def soi(t, loai="mxh"):
    f, m, lech = do(t), MOC[loai], []
    if f["so_cau"] >= 5 and f["cv"] < m["cv"]:
        lech.append(f"NHỊP ĐỀU: các câu dài gần bằng nhau (độ lệch {f['cv']:.2f}, 9/10 bài người viết trên {m['cv']:.2f})")
    if f["n"] >= 150 and f["max"] < 30:
        lech.append(f"KHÔNG CÓ CÂU DÀI: câu dài nhất {f['max']} chữ. Gộp vài ý liền mạch thành một câu, đừng chặt nhỏ thêm")
    if f["khau_ngu"] > m["khau_ngu"] and f["khau_ngu"] * f["n"] / 1000 >= 4:
        lech.append(f"QUÁ NHIỀU TỪ KHẨU NGỮ: {f['khau_ngu']:.0f} từ thì/mà/còn/rồi… trên 1.000 chữ, 9/10 bài người viết dưới {m['khau_ngu']}")
    if f["n"] >= 100 and f["khau_ngu"] < m["khau_ngu_thap"]:
        lech.append(f"KHÔ: {f['khau_ngu']:.0f} từ thì/mà/còn/rồi… trên 1.000 chữ, 9/10 bài cá nhân dùng nhiều hơn {m['khau_ngu_thap']}. Chỉ tính với bài viết với tư cách cá nhân")
    if f["viec_su"] > m["viec_su"] and f["viec_su"] * f["n"] / 1000 >= 3:
        lech.append(f"DANH TỪ HÓA: {f['viec_su']:.0f} lần việc/sự trên 1.000 chữ (mốc {m['viec_su']})")
    if f["nhung"] > m["nhung"] and f["nhung"] * f["n"] / 1000 >= 3:
        lech.append(f"THỪA \"những\": {f['nhung']:.0f} trên 1.000 chữ (mốc {m['nhung']})")
    if len(f["mo"]) >= 2:
        lech.append("MỞ CÂU BẰNG Việc/Sự/Điều này: " + " | ".join(f["mo"][:4]))
    if len(f["cum"]) >= 2 or (f["cum"] and f["n"] < 120):
        lech.append(f"CỤM HAY GẶP Ở AI ({len(f['cum'])}): " + "; ".join(x[:45] for x in f["cum"][:8]))
    return f, lech


def main():
    a, loai = sys.argv[1:], "mxh"
    if "--loai" in a:
        i = a.index("--loai")
        loai = a[i + 1] if i + 1 < len(a) else ""
        del a[i:i + 2]
    if len(a) != 1 or loai not in MOC:
        print(__doc__)
        sys.exit(2)
    try:
        t = open(a[0], encoding="utf-8-sig").read()
    except (OSError, UnicodeDecodeError) as e:
        print(f"Không đọc được file: {e}")
        sys.exit(2)
    f, lech = soi(t, loai)
    print(f"{f['n']} chữ, {f['so_cau']} câu, trung bình {f['tb']:.0f} chữ/câu, câu dài nhất {f['max']}")
    if f["n"] < 80:
        print("Bài dưới 80 chữ: số liệu không đáng tin, đọc bằng mắt.")
    for x in lech:
        print("- " + x)
    if not lech:
        print("Không lệch chỗ nào đo được. Vẫn phải tự soi khung bài và quy ước nơi đăng (nhóm I).")
    sys.exit(1 if lech else 0)


if __name__ == "__main__":
    main()
