"""Bộ bài thử phải phân biệt được: trả nguyên bản AI thì trượt, trả nguyên bài người viết thì đạt, bản làm thử thì đạt."""
import json, os, re, sys, tempfile, unittest
E = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "humanizer-tieng-viet", "evals")
sys.path.insert(0, E)
import chay

NHAN = {"co", "khong", "sach", "het", "dai", "chu", "khoa", "khong_bia", "sua_sau", "gan_nguyen", "emoji", "cau_toi_da", "cau_hoi", "doan_toi_da", "dem", "word"}


class BoBai(unittest.TestCase):
    def test_du_truong_va_mau_hop_le(self):
        ds = chay.bo_bai()
        self.assertGreaterEqual(len(ds), 40)
        self.assertEqual(len({b["ten"] for b in ds}), len(ds))
        for b in ds:
            self.assertRegex(b["ten"], r"^[a-z][a-z0-9-]+$")
            self.assertTrue(b["goc"] or b.get("file") or b["che_do"].startswith("Soạn"), b["ten"])
            self.assertTrue(b["nguoi"] and b["may"], b["ten"])
            self.assertLessEqual(set(b["may"]), NHAN, b["ten"])
            for x in b["may"].get("co", []) + b["may"].get("khong", []) + list(b["may"].get("dem", {})):
                re.compile(x)

    def test_tra_nguyen_ban_goc(self):
        for b in chay.bo_bai():
            if b["goc"] and b["che_do"] not in ("Chấm", "Truy nguồn", "Soát thể thức"):
                dat = all(ok for ok, _, _ in chay.kiem(b, b["goc"]))
                self.assertEqual(dat, "gan_nguyen" in b["may"], b["ten"])

    def test_ban_lam_thu_dat(self):
        kq = chay.ket_qua(os.path.join(E, "ban-lam-thu"))
        self.assertEqual(set(kq), {b["ten"] for b in chay.bo_bai()}, "bài nào cũng phải có bản làm thử để kiểm")
        for b in chay.bo_bai():
            if b["ten"] in kq:
                self.assertEqual([(mo, ct) for ok, mo, ct in chay.kiem(b, *kq[b["ten"]]) if not ok], [], b["ten"])


class CongCu(unittest.TestCase):
    def test_lay_ban_sua_giua_hai_vach(self):
        self.assertEqual(chay.ban_sua("Đây ạ.\n=====\nBản sửa.\nHai dòng.\n=====\nĐã đổi A1."), "Bản sửa.\nHai dòng.")
        self.assertEqual(chay.ban_sua("Chỉ có bản sửa."), "Chỉ có bản sửa.")

    def test_xuat_va_chon_mu(self):
        with tempfile.TemporaryDirectory() as d:
            for n in ("de", "claude", "cu", "moi"):
                os.makedirs(os.path.join(d, n))
            chay.viet_de(os.path.join(d, "de"))
            chay.viet_claude(os.path.join(d, "claude"))
            b = chay.bo_bai()[0]
            g = os.path.join(d, "claude", b["ten"])
            with open(os.path.join(g, "case.yaml"), encoding="utf-8") as f:
                self.assertIn('schema_version: "1.1"', f.read())
            self.assertEqual(len(os.listdir(os.path.join(g, "graders"))), len(b["nguoi"]) + (b["che_do"] not in chay.TRA_NHAN_XET) + sum(len(x) if isinstance(x, (list, dict)) and k in ("co", "khong", "dem", "het") else 1 for k, x in b["may"].items()))
            for n, t in (("cu", "Bản cũ </script> đây"), ("moi", "Bản mới đây")):
                with open(os.path.join(d, n, b["ten"] + ".txt"), "w", encoding="utf-8") as f:
                    f.write(t)
            ra = os.path.join(d, "trang.html")
            chay.chon_mu(os.path.join(d, "cu"), os.path.join(d, "moi"), ra, hat=1)
            with open(ra, encoding="utf-8") as f:
                t = f.read()
            self.assertIn("Bản mới đây", t)
            self.assertNotIn("Bản cũ </script>", t)
            self.assertNotIn("/*DU_LIEU*/", t)


if __name__ == "__main__":
    unittest.main()
