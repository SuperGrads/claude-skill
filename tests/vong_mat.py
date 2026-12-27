"""Làm mất từng thứ một trong một bản chép của repo rồi xem build.py có gọi đúng tên không. tests/test_toan_kho.py gọi file này.

python3 tests/vong_mat.py <bản chép> bo|sua

Mỗi vòng k động vào mục thứ k của mọi file cùng lúc (đoạn mẫu, dấu hiệu, bài kiểm thử, đề mục), chạy hết các vòng là không sót mục nào.
Mỗi vòng in một dòng JSON: những mục vừa bị động vào, những mục build.py báo mất.
"""
import json
import os
import re
import sys

R, KIEU = os.path.abspath(sys.argv[1]), sys.argv[2]
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(R, "scripts"))
import build  # noqa: E402
import kho  # noqa: E402

KHO = os.path.join(R, "humanizer-tieng-viet", "references", "kho")
DOAN = re.compile(r"(?ms)^### .+?\n.*?(?=^### |^## |\Z)")
DE_MUC = re.compile(r"(?m)^#{2,3} .+$\n?")
goc = {}


def doc(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def ghi(p, nd):
    goc.setdefault(p, doc(p))
    with open(p, "w", encoding="utf-8") as f:
        f.write(nd)


def moi_file():
    """(đường dẫn, kiểu, số mục) của mọi file có thứ ghi trong sổ cái."""
    may_viet = {p for p, nd in build.sinh().items() if build.phan_sinh(nd) == nd}
    for g, _, fs in os.walk(os.path.join(R, "humanizer-tieng-viet")):
        for f in sorted(fs):
            p = os.path.join(g, f)
            if f.endswith(".md") and p not in may_viet and "evals" not in p.split(os.sep):
                trong_kho = os.path.dirname(p) in (KHO, os.path.join(KHO, "them"))
                yield p, "doan" if trong_kho else "de_muc", len((DOAN if trong_kho else DE_MUC).findall(doc(p)))
    yield os.path.join(R, "humanizer-tieng-viet", "scripts", "luat.json"), "luat", max(len(json.loads(doc(os.path.join(R, "humanizer-tieng-viet", "scripts", "luat.json")))[k]) for k in ("vi", "en", "nen_tang"))
    yield os.path.join(R, "humanizer-tieng-viet", "evals", "bo-bai.json"), "bai", len(json.loads(doc(os.path.join(R, "humanizer-tieng-viet", "evals", "bo-bai.json")))["bai"])


def dong_vao(p, kieu, k):
    """Bỏ hoặc viết đè mục thứ k của một file. Trả về tên mục như ghi trong sổ."""
    nd = doc(p)
    if kieu in ("doan", "de_muc"):
        m = list((DOAN if kieu == "doan" else DE_MUC).finditer(nd))[k]
        if kieu == "doan":
            d = kho._doan(m.group(0))[0]
            ten = [f"đoạn mẫu {d['ten']} [{build.bam(d['chu'])}]"]
            dau, than = m.group(0).split("\n", 1)
            moi = "" if KIEU == "bo" else f"{dau}\n" + re.sub(r"(\S+)(\s+\S+)", r"\1 xyz\2", than, count=1)
        else:
            ten = [f"đề mục {os.path.relpath(p, os.path.join(R, 'humanizer-tieng-viet'))} › " + m.group(0).lstrip("# ").strip()]
            moi = "" if KIEU == "bo" else m.group(0).replace(" ", " xyz ", 1)
        ghi(p, nd[:m.start()] + moi + nd[m.end():])
        return ten
    x, ten = json.loads(nd), []
    for nhom in ("vi", "en", "nen_tang") if kieu == "luat" else ("bai",):
        if k < len(x[nhom]):
            c = x[nhom][k]
            ten.append(f"dấu hiệu {c['ma']}" if kieu == "luat" else f"bài kiểm thử {c['ten']}")
            if KIEU == "bo":
                del x[nhom][k]
            else:
                c["ma" if kieu == "luat" else "ten"] += "x"
    ghi(p, json.dumps(x, ensure_ascii=False))
    return ten


so = build.doc_so()
file = list(moi_file())
for k in range(max(n for _, _, n in file)):
    dong = [t for p, kieu, n in file if k < n for t in dong_vao(p, kieu, k)]
    kho.cac_loai.cache_clear()
    kho.doc_kho.cache_clear() if hasattr(kho.doc_kho, "cache_clear") else None
    co = set(build.hien_co())
    print(json.dumps({"dong": sorted(dong), "bao": sorted(set(so["con"]) - co)}, ensure_ascii=False))
    for p, nd in goc.items():
        with open(p, "w", encoding="utf-8") as f:
            f.write(nd)
    goc.clear()
