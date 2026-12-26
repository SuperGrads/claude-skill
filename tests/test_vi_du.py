"""Ví dụ mẫu không được dạy AI bịa: bản sau không có số, tên, mã nào ngoài bản gốc và lời người dùng."""
import os, re, sys, unittest
GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "humanizer-tieng-viet")
sys.path.insert(0, os.path.join(GOC, "scripts"))
import so_sanh, soat

NHAN = r"\*\*((?:Trước|Sau|Bản gốc|Người dùng)[^*\n]*)\*\*[ ]?([^\n]*)\n((?:\n?(?:> ?[^\n]*)(?:\n|$))*)"


def vi_du(duong_dan):
    t = open_doc(duong_dan)
    for x in re.split(r"\n## Ví dụ ", t)[1:]:
        so = int(re.match(r"\d+", x).group())
        nguon, ra = "", []
        for nhan, cung_dong, khoi in re.findall(NHAN, x):
            chu = re.sub(r"(?m)^> ?", "", khoi).strip()
            if nhan.startswith(("Trước", "Bản gốc", "Người dùng")):
                nguon += "\n" + cung_dong + "\n" + chu
            elif chu:
                ra.append((nguon, chu))
        yield so, re.search(r"\(([A-Z]{2}-\d\d)", x), ra


def open_doc(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


class ViDu(unittest.TestCase):
    TEP = os.path.join(GOC, "references", "vi-du-mau.md")

    def test_du_so_luong(self):
        ds = list(vi_du(self.TEP))
        self.assertEqual([n for n, _, _ in ds], list(range(1, 18)))
        self.assertTrue(all(ra for _, _, ra in ds))

    def test_ban_sau_khong_bia(self):
        for so, _, ra in vi_du(self.TEP):
            if so == 16:  # dịch: ngày viết khác nhau ở hai ngôn ngữ
                continue
            for goc, sua in ra:
                xau = [x["mo_ta"] for x in so_sanh.khoa_nghia(goc, sua) if x["loai"] in ("số thêm", "tên thêm", "mã thêm")]
                self.assertEqual(xau, [], f"ví dụ {so}")

    def test_ban_sau_sach_dau_hieu(self):
        for so, ma, ra in vi_du(self.TEP):
            for _, sua in ra:
                r = soat.soat(sua, giong=ma.group(1) if ma else None)
                self.assertEqual([(x["ma"], x["cho"][0]["trich"]) for x in r["dau_hieu"] if x["muc"] != "yeu"], [], f"ví dụ {so}")


if __name__ == "__main__":
    unittest.main()
