#!/usr/bin/env python3
"""Nhập một mẻ văn thật vào kho chung, mỗi loại văn bản một file mới trong references/kho/them.

python3 scripts/nhap_kho.py me.jsonl

me.jsonl: mỗi dòng một đoạn, dạng JSON, đủ các ô:
  loai         mã loại văn bản (tên file trong references/kho)
  ten          đoạn nói chuyện gì, vài chữ
  giong        mã giọng, ví dụ KT-01
  moi_truong   nơi đoạn văn ra đời, lấy trong kho.MOI_TRUONG
  nguon        dòng nguồn ngắn, in cạnh đoạn văn: tên văn bản, nơi ban hành, năm; giấy phép
  dia_chi      địa chỉ hoặc tên đầy đủ để người khác tìm lại được, ghi vào docs/nguon-kho.tsv
  giay_phep    một tên trong GIAY_PHEP bên dưới
  nam          năm viết
  chu          đoạn văn, tên người đã thay bằng [tên]

Kiểm từng đoạn một. Có đoạn nào sai thì gọi tên từng đoạn, nói sai ở đâu và không ghi gì cả.
File cũ không bị đụng tới: kho chỉ có thêm file mới, bảng nguồn chỉ được viết nối vào cuối.
"""
import json
import os
import re
import sys

sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "humanizer-tieng-viet", "scripts"))
import giong  # noqa: E402
import kho  # noqa: E402
import vanban as v  # noqa: E402

BANG = os.path.join(ROOT, "docs", "nguon-kho.tsv")
COT = ["mã", "loại", "tên đoạn", "môi trường", "năm", "giấy phép", "nguồn đầy đủ"]
O = ("loai", "ten", "giong", "moi_truong", "nguon", "dia_chi", "giay_phep", "nam", "chu")
GIAY_PHEP = {"văn bản nhà nước", "tin thời sự và văn bản của cơ quan nhà nước", "hết hạn bảo hộ", "public domain", "Unlicense", "CC0 1.0", "CC BY 3.0", "CC BY 4.0",
             "CC BY-SA 3.0", "CC BY-SA 4.0", "MIT", "Apache-2.0", "BSD", "BSD-2-Clause", "BSD-3-Clause", "người viết cho phép"}
NAM_CUOI = 2022  # ChatGPT ra ngày 30/11/2022; văn viết sau đó không chắc là người viết
IT, NHIEU = 40, kho.DAI
GIONG_NHAU = .6  # hai đoạn chung nhau chừng ấy cụm năm chữ thì coi là một


def ma(chu):
    return kho.hashlib.sha256(" ".join(chu.split()).encode()).hexdigest()[:8]


def ten_nguoi(chu):
    """Tên người còn trong một dòng chữ, không tính phần đường dẫn."""
    chu = re.sub(r"https?://\S+", " ", chu)
    return [m.group(0) for mau, _ in kho.LUAT_CHE[-2:] for m in re.finditer(mau, chu)]


def cum(chu):
    w = [x.lower() for x in v.chu(chu)]
    return {tuple(w[i:i + 5]) for i in range(len(w) - 4)}


class SoTrung:
    """Tìm đoạn gần giống mà không phải so với từng đoạn: chỉ mở những đoạn có chung cụm năm chữ."""

    def __init__(self):
        self.o, self.cum, self.ten = {}, [], []

    def tim(self, chu):
        c, dem = cum(chu), kho.Counter()
        for x in c:
            for i in self.o.get(x, ()):
                dem[i] += 1
        for i, n in dem.most_common(3):
            if n >= GIONG_NHAU * min(len(c), len(self.cum[i])):
                return self.ten[i]
        return None

    def nho(self, chu, ten):
        c = cum(chu)
        for x in c:
            self.o.setdefault(x, []).append(len(self.cum))
        self.cum.append(c)
        self.ten.append(ten)


def loi_cua(d, cac_ma, cac_giong):
    """Những chỗ sai của một đoạn, chưa tính chuyện trùng."""
    thieu = [x for x in O if d.get(x) in ("", None)]
    if thieu:
        yield "thiếu " + ", ".join({"nguon": "nguồn", "dia_chi": "địa chỉ nguồn", "chu": "chữ"}.get(x, x) for x in thieu)
        return
    if d["loai"] not in cac_ma:
        yield f"không có loại văn bản {d['loai']}"
    if d["giong"] not in cac_giong:
        yield f"không có giọng {d['giong']}"
    if d["moi_truong"] not in kho.MOI_TRUONG:
        yield f"không có môi trường {d['moi_truong']}"
    if d["giay_phep"] not in GIAY_PHEP:
        yield f"giấy phép {d['giay_phep']} không nằm trong nhóm được phép chép"
    if not str(d["nam"]).isdigit() or int(d["nam"]) > NAM_CUOI:
        yield f"viết năm {d['nam']}; kho chỉ nhận văn viết tới năm {NAM_CUOI}, trước khi có ChatGPT"
    n = len(d["chu"].split())
    if not IT <= n <= NHIEU:
        yield f"dài {n} chữ, cần từ {IT} tới {NHIEU}"
    if d["moi_truong"] != "văn học":  # tên nhân vật trong truyện thì để nguyên
        for x in dict.fromkeys(kho.che(d["ten"] + "\n\n" + d["chu"])[1]):
            yield f"còn tên hay số liên lạc chưa che: {x}"
    for x in ten_nguoi(d["dia_chi"]):  # bảng nguồn nằm công khai: số văn bản là đủ để tìm lại, không cần tên người
        yield f"còn tên người trong địa chỉ nguồn: {x}"
    if re.search(r"(?m)^#|^\*(?:Nguồn|Để ý|Môi trường)", d["chu"]) or "\n" in d["ten"] or re.search(r"[*\n\t]", d["nguon"]) or re.search(r"[\n\t]", d["dia_chi"]):
        yield "có dấu # hoặc * đầu dòng, kho đọc sẽ nhầm"


def kiem(ds):
    """[(số thứ tự, tên, lỗi)] của cả mẻ, so với nhau và với kho đang có."""
    loai, da = kho.cac_loai(), SoTrung()
    cac_ma, cac_giong = {x["ma"] for x in loai}, set(giong.danh_sach())
    for d in [d for x in loai for d in x["doan"]] + [d for m in kho.doc_kho(kho.THEM) for d in kho._doan(m["chu"])]:
        da.nho(d["chu"], f"{d['ten']} đã có trong kho")
    sai = []
    for i, d in enumerate(ds, 1):
        loi = list(loi_cua(d, cac_ma, cac_giong))
        trung = da.tim(str(d.get("chu") or ""))
        if trung:
            loi.append(f"trùng với {trung}")
        da.nho(str(d.get("chu") or ""), f"đoạn {i} trong mẻ này")
        sai += [(i, d.get("ten"), x) for x in loi]
    return sai


def nhap(ds):
    nhom = {}
    for d in ds:
        nhom.setdefault(d["loai"], []).append(d)
    for loai, cac in sorted(nhom.items()):
        kho._noi(kho.THEM + os.sep, [], [(loai, "\n\n".join(kho.viet_doan(
            {"ten": f"{d['ten']} · {d['giong']} (văn thật)", "chu": d["chu"], "ghi": kho.ghi_nguon(d["nguon"], d["moi_truong"])}) for d in cac))])
    dong = ["\t".join(map(str, (ma(d["chu"]), d["loai"], d["ten"], d["moi_truong"], d["nam"], d["giay_phep"], d["dia_chi"]))) for d in ds]
    dau = [] if os.path.exists(BANG) else ["\t".join(COT)]
    with open(BANG, "a", encoding="utf-8", newline="\n") as f:  # viết nối: GitHub chỉ hiện thành bảng khi không có dòng trống xen giữa
        f.write("\n".join(dau + dong) + "\n")
    return len(nhom)


def main():
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        raise SystemExit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        ds = [json.loads(x) for x in f if x.strip()]
    sai = kiem(ds)
    if sai:
        print("\n".join(f"đoạn {i} ({ten}): {x}" for i, ten, x in sai))
        raise SystemExit(f"\nSai {len({i for i, _, _ in sai})} trong {len(ds)} đoạn, chưa ghi gì.")
    n = nhap(ds)
    print(f"Đã thêm {len(ds)} đoạn, {n} loại, {n} file mới trong references/kho/them. Địa chỉ nguồn nối vào docs/nguon-kho.tsv.\nChạy tiếp: python3 scripts/build.py")


if __name__ == "__main__":
    main()
