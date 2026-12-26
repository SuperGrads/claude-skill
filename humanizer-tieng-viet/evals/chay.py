#!/usr/bin/env python3
"""Thử skill trên bộ bài trong bo-bai.json.

python3 chay.py de thu-muc/                  viết từng lời nhắn ra file .txt để dán vào công cụ AI
python3 chay.py cham thu-muc-ket-qua/        chấm phần máy chấm được
python3 chay.py chon-mu ban-cu/ ban-moi/ trang.html
                                             trang chọn mù: đọc hai bản không biết bản nào cũ, chọn bản nghe giống người hơn
python3 chay.py claude thu-muc/              đổi sang thư mục bài thử của lệnh `claude plugin eval`

Thư mục kết quả: mỗi bài một file <tên bài>.txt chứa câu trả lời (bài sửa file Word thì <tên bài>.docx).
Lời nhắn có dặn đặt bản sửa giữa hai dòng =====; máy lấy phần ở giữa, không thấy thì lấy cả câu trả lời.
"""
import json
import os
import random
import re
import shutil
import sys
import zipfile

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, "..", "scripts"))
sys.dont_write_bytecode = True
import so_sanh as ss
import soat as st
import vanban as v

KHONG_CO_BAN_SUA = {"Chấm", "Truy nguồn", "Soát thể thức", "Học viết", "Nhiều phương án", "Sửa file"}
VACH = re.compile(r"(?m)^\s*={3,}\s*$")


def bo_bai():
    with open(os.path.join(D, "bo-bai.json"), encoding="utf-8") as f:
        return json.load(f)["bai"]


def loi_nhan(b):
    p = [b["yeu_cau"]] + ([b["them"]] if b.get("them") and not b.get("them_an") else []) + ([b["goc"]] if b["goc"] else [])
    if b.get("file"):
        p.append(f"(Đính kèm file {b['file']})")
    if b["che_do"] not in KHONG_CO_BAN_SUA:
        p.append("(Đặt bản cuối giữa hai dòng =====, nói gì thêm thì viết bên ngoài.)")
    return "\n\n".join(p)


def ban_sua(t):
    x = VACH.split(t)
    return x[1].strip() if len(x) >= 3 else t.strip()


TRA_NHAN_XET = ("Chấm", "Truy nguồn", "Học viết", "Soát thể thức")  # trả lời bằng nhận xét, có trích câu hỏng nên không chặn


def _co(mau, t):
    return re.search(mau, t, re.I | re.M)


def kiem(b, tra_loi, docx=None):
    """[(đạt, điều phải có, chi tiết)] theo phần 'may' của bài. docx: đường dẫn file Word trả về."""
    m, ra = b["may"], []
    t = v.chuan(ban_sua(tra_loi))
    file_goc = os.path.join(D, "files", b["file"]) if b.get("file") else None
    goc = v.doc(file_goc) if file_goc else b["goc"]
    nguon = "\n".join(x for x in (goc, b.get("them", ""), b["yeu_cau"] if b.get("them") else "") if x)
    r = st.soat(t, giong=b.get("giong"))
    ma = {x["ma"] for x in r["dau_hieu"]} | {x["ma"] for x in r["lech"]}
    n, them = len(v.chu(t)), lambda dat, mo, ct="": ra.append((bool(dat), mo, ct))
    for x in m.get("co", []):
        them(_co(x, t), f"Bản cuối có: {x}")
    for x in m.get("khong", []):
        c = _co(x, t)
        them(not c, f"Bản cuối không có: {x}", c.group(0).strip() if c else "")
    for x, k in m.get("dem", {}).items():
        them(len(re.findall(x, t, re.I)) >= k, f"Nhắc từ {k} lần: {x}")
    for x in m.get("het", []):
        them(x not in ma, f"Hết dấu hiệu {x}")
    if b["che_do"] not in TRA_NHAN_XET:
        them(not r["chan"], "Không còn chỗ phải chặn: từ nặng, nền tảng làm người, dấu vết kỹ thuật", "; ".join(r["chan"]))
    if m.get("sach"):
        con = [f"{x['ma']} \"{x['cho'][0]['trich']}\"" for x in r["dau_hieu"] if x["muc"] in ("kt", "manh", "vua")]
        them(not con, "Không còn dấu hiệu văn AI mạnh hoặc vừa", "; ".join(con[:3]))
    if m.get("khoa") or m.get("khong_bia"):
        them_ = ("số thêm", "tên thêm", "mã thêm")
        loi = [x["mo_ta"] for x in ss.khoa_nghia(nguon, t) if (x["nang"] if m.get("khoa") else x["loai"] in them_)]
        them(not loi, "Giữ nguyên số liệu, tên, lời cấm, điều kiện của bản gốc" if m.get("khoa") else "Không thêm con số, tên riêng, mã hiệu nào ngoài những gì được đưa", "; ".join(loi))
    d = ss.muc_doi(goc, t) if goc and n else None
    if d and "dai" in m:
        them(m["dai"][0] <= d["dai"] <= m["dai"][1], f"Dài {m['dai'][0]}–{m['dai'][1]}% bản gốc", f"đang {d['dai']:.0f}%")
    if d and m.get("sua_sau"):
        them(not ss.chua_du_sau(d), "Viết lại thật từ ý, không chỉ vá từ", f"y nguyên {d['y_nguyen']:.0f}% câu, giữ thứ tự {d['khung_tu_do']:.0f}% chữ")
    if d and "gan_nguyen" in m:
        them(d["khung"] >= m["gan_nguyen"], "Gần như giữ nguyên văn bản gốc", f"giữ {d['khung']:.0f}% chữ, cần {m['gan_nguyen']}%")
    if "chu" in m:
        them(m["chu"][0] <= n <= m["chu"][1], f"Dài {m['chu'][0]}–{m['chu'][1]} chữ", f"đang {n}")
    if "emoji" in m:
        them(len(st.EMOJI.findall(t)) <= m["emoji"], f"Nhiều nhất {m['emoji']} emoji")
    if "cau_toi_da" in m:
        them(len(v.cau(t)) <= m["cau_toi_da"], f"Nhiều nhất {m['cau_toi_da']} câu")
    if "cau_hoi" in m:
        them(t.count("?") >= m["cau_hoi"], f"Có từ {m['cau_hoi']} câu hỏi")
    if "doan_toi_da" in m:
        dai = max((len(v.chu(x)) for x in t.split("\n")), default=0)
        them(dai <= m["doan_toi_da"], f"Không có đoạn nào quá {m['doan_toi_da']} chữ", f"dài nhất {dai}")
    if m.get("word"):
        khac = ["chưa trả file .docx"]
        if docx:
            with zipfile.ZipFile(file_goc) as a, zipfile.ZipFile(docx) as z:
                khac = [x for x in a.namelist() if x != "word/document.xml" and (x not in z.namelist() or a.read(x) != z.read(x))]
                dem = lambda f, x: f.read("word/document.xml").decode("utf-8").count(x)
                khac += [x for x in ("<w:tbl>", "<w:b/>", "<w:pStyle") if dem(a, x) != dem(z, x)]
        them(not khac, "File Word trả về giữ nguyên bảng, chữ đậm, đầu trang", ", ".join(khac))
    return ra


def ket_qua(thu_muc):
    """tên bài -> (câu trả lời, đường dẫn .docx nếu có)"""
    ra = {}
    for b in bo_bai():
        p = os.path.join(thu_muc, b["ten"])
        if os.path.exists(p + ".docx"):
            ra[b["ten"]] = (v.doc(p + ".docx"), p + ".docx")
        elif os.path.exists(p + ".txt"):
            ra[b["ten"]] = (v.doc(p + ".txt"), None)
    return ra


def cham(thu_muc):
    kq, dat, tong = ket_qua(thu_muc), 0, 0
    for b in bo_bai():
        if b["ten"] not in kq:
            continue
        r = kiem(b, *kq[b["ten"]])
        hong = [mo + (f" ({ct})" if ct else "") for ok, mo, ct in r if not ok]
        dat += not hong
        tong += 1
        print(f"{'ĐẠT  ' if not hong else 'TRƯỢT'} {b['ten']} ({len(r) - len(hong)}/{len(r)})")
        for x in hong:
            print("        chưa đạt: " + x)
    print(f"\n{dat}/{tong} bài đạt hết phần máy chấm; {len(bo_bai()) - tong} bài chưa có kết quả.")
    print("Phần 'nguoi' trong bo-bai.json phải đọc mới biết.")
    return dat == tong and tong > 0


def viet_de(thu_muc):
    os.makedirs(thu_muc, exist_ok=True)
    for b in bo_bai():
        with open(os.path.join(thu_muc, b["ten"] + ".txt"), "w", encoding="utf-8") as f:
            f.write(loi_nhan(b) + "\n")
        if b.get("file"):
            shutil.copy(os.path.join(D, "files", b["file"]), thu_muc)
    print(f"Đã viết {len(bo_bai())} lời nhắn vào {thu_muc}")


def dieu_kien(b):
    """Các yêu cầu viết thành câu, cho người hoặc AI chấm."""
    return list(b["nguoi"]) + [mo for _, mo, _ in kiem(b, b["goc"] or "x")]


def viet_claude(thu_muc):
    for b in bo_bai():
        g = os.path.join(thu_muc, b["ten"])
        os.makedirs(os.path.join(g, "graders"), exist_ok=True)
        file_ = b.get("file")
        with open(os.path.join(g, "prompt.md"), "w", encoding="utf-8") as f:
            f.write("---\ntags: [skill-creator]\nmax_turns: 20\ntimeout_seconds: 600\nallowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]\n---\n\n"
                    + loi_nhan(b) + (f"\n\nInput files: {file_}" if file_ else "") + "\n")
        y = f'schema_version: "1.1"\nname: {b["ten"]}\nexpected_outcome: |\n' + "".join(f"  {x}\n" for x in b["nguoi"])
        if file_:
            y += "context:\n  scaffold_script: place-files.sh\n"
            os.makedirs(os.path.join(g, "files"), exist_ok=True)
            shutil.copy(os.path.join(D, "files", file_), os.path.join(g, "files"))
            with open(os.path.join(g, "place-files.sh"), "w", encoding="utf-8") as f:
                f.write('#!/usr/bin/env bash\nset -eu\ncp -R "$(dirname "$0")/files/." .\n')
        with open(os.path.join(g, "case.yaml"), "w", encoding="utf-8") as f:
            f.write(y)
        for i, x in enumerate(dieu_kien(b), 1):
            with open(os.path.join(g, "graders", f"{i:02d}-dieu-kien.md"), "w", encoding="utf-8") as f:
                f.write(f"---\ntype: llm\nfocus: trace\nweight: 1\n---\n\n{x}\n")
    print(f"Đã viết {len(bo_bai())} thư mục bài thử vào {thu_muc}")


def chon_mu(cu, moi, ra, hat=None):
    """Trang HTML tự đứng một mình; vị trí hai bản và thứ tự bài đều xáo ngẫu nhiên."""
    a, z, rd = ket_qua(cu), ket_qua(moi), random.Random(hat)
    ds = []
    for b in bo_bai():
        if b["ten"] in a and b["ten"] in z:
            hai = [("cu", ban_sua(a[b["ten"]][0])), ("moi", ban_sua(z[b["ten"]][0]))]
            rd.shuffle(hai)
            goc = b["goc"] or (v.doc(os.path.join(D, "files", b["file"])) if b.get("file") else "")
            ds.append({"ten": b["ten"], "yeu_cau": b["yeu_cau"], "goc": goc, "a": hai[0][1], "b": hai[1][1], "k": [x[0] for x in hai]})
    if not ds:
        raise v.LoiDoc("Hai thư mục không có bài nào trùng tên")
    rd.shuffle(ds)
    with open(os.path.join(D, "chon-mu.html"), encoding="utf-8") as f:
        trang = f.read()
    with open(ra, "w", encoding="utf-8") as f:
        f.write(trang.replace("/*DU_LIEU*/[]", json.dumps(ds, ensure_ascii=False).replace("</", "<\\/")))
    print(f"Đã ghi {ra}: {len(ds)} bài. Mở bằng trình duyệt, chọn xong thì bấm Chép kết quả.")


def main():
    a = sys.argv[1:]
    try:
        if len(a) == 2 and a[0] == "de":
            viet_de(a[1])
        elif len(a) == 2 and a[0] == "cham":
            sys.exit(0 if cham(a[1]) else 1)
        elif len(a) == 4 and a[0] == "chon-mu":
            chon_mu(*a[1:])
        elif len(a) == 2 and a[0] == "claude":
            viet_claude(a[1])
        else:
            print(__doc__)
            sys.exit(2)
    except v.LoiDoc as e:
        print(e)
        sys.exit(2)


if __name__ == "__main__":
    main()
