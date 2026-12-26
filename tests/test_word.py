"""Bài thử cho word.py: sửa chữ trong file Word mà giữ định dạng. Cần python-docx để tạo file thử."""
import os, sys, tempfile, unittest, zipfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "humanizer-tieng-viet", "scripts"))
import word, vanban
try:
    import docx
except ImportError:
    docx = None


def ghi_file(p, t):
    with open(p, "w", encoding="utf-8") as f:
        f.write(t)


@unittest.skipUnless(docx, "cần python-docx")
class SuaWord(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.goc, self.moi, self.txt = (os.path.join(self.d.name, x) for x in ("goc.docx", "moi.docx", "sua.txt"))
        w = docx.Document()
        w.add_heading("Kế hoạch bài dạy", 1)
        p = w.add_paragraph("Bài thơ của ")
        p.add_run("Xuân Quỳnh").bold = True
        p.add_run(" đóng vai trò vô cùng quan trọng & sâu sắc.")
        t = w.add_table(1, 2)
        t.cell(0, 0).text = "Sản phẩm"
        t.cell(0, 1).text = "Học sinh trình bày một cách rõ ràng."
        w.add_paragraph("Đoạn không sửa.")
        w.save(self.goc)

    def tearDown(self):
        self.d.cleanup()

    def ghi(self, doi):
        s = word.xuat(self.goc)
        for a, b in doi.items():
            self.assertIn(a, s)
            s = s.replace(a, b)
        ghi_file(self.txt, s)
        return word.ghi(self.goc, self.txt, self.moi)

    def test_giu_dam_giu_bang(self):
        r = self.ghi({"đóng vai trò vô cùng quan trọng & sâu sắc.": "là bài em nhớ nhất <3.", "một cách rõ ràng": "rõ ràng"})
        self.assertEqual(r["da_sua"], 2)
        w = docx.Document(self.moi)
        p = w.paragraphs[1]
        self.assertEqual(p.text, "Bài thơ của Xuân Quỳnh là bài em nhớ nhất <3.")
        self.assertEqual([x.text.strip() for x in p.runs if x.bold], ["Xuân Quỳnh"])
        self.assertEqual(w.tables[0].cell(0, 1).text, "Học sinh trình bày rõ ràng.")
        self.assertEqual(w.paragraphs[0].style.name, "Heading 1")

    def test_phan_con_lai_giu_nguyen_tung_byte(self):
        self.ghi({"một cách rõ ràng": "rõ ràng"})
        with zipfile.ZipFile(self.goc) as a, zipfile.ZipFile(self.moi) as b:
            self.assertEqual(a.namelist(), b.namelist())
            for n in a.namelist():
                if n != "word/document.xml":
                    self.assertEqual(a.read(n), b.read(n), n)
        self.assertEqual(vanban.doc(self.goc).replace("một cách rõ ràng", "rõ ràng"), vanban.doc(self.moi))

    def test_doan_co_hinh_hay_chu_thich_bi_khoa(self):
        with zipfile.ZipFile(self.goc) as z:
            ds = {n: z.read(n) for n in z.namelist()}
        x = ds["word/document.xml"].decode()
        x = x.replace("Đoạn không sửa.</w:t></w:r>", 'Đoạn không sửa.</w:t></w:r><w:r><w:footnoteReference w:id="2"/></w:r>')
        ds["word/document.xml"] = x.encode()
        with zipfile.ZipFile(self.goc, "w") as z:
            for n, b in ds.items():
                z.writestr(n, b)
        r = self.ghi({"Đoạn không sửa.": "Đoạn đã sửa."})
        self.assertEqual(r["da_sua"], 0)
        self.assertEqual(len(r["khoa"]), 1)
        self.assertIn("Đoạn không sửa.", vanban.doc(self.moi))

    def test_run_rong_khong_khoa_doan_khong_nuot_chu(self):
        with zipfile.ZipFile(self.goc) as z:
            ds = {n: z.read(n) for n in z.namelist()}
        x = ds["word/document.xml"].decode()
        a, b = x.index("Đoạn không sửa."), None
        i = x.rindex("<w:r>", 0, a)
        x = x[:i] + '<w:r w:rsidR="00AB12CD"/><w:r/>' + x[i:]
        ds["word/document.xml"] = x.encode()
        with zipfile.ZipFile(self.goc, "w") as z:
            for n, b in ds.items():
                z.writestr(n, b)
        self.assertNotIn("=]]", word.xuat(self.goc))
        self.ghi({"Đoạn không sửa.": "Đoạn đã sửa."})
        self.assertIn("Đoạn đã sửa.", vanban.doc(self.moi))

    def test_khong_ghi_de_ban_goc(self):
        ghi_file(self.txt, word.xuat(self.goc))
        with self.assertRaises(vanban.LoiDoc):
            word.ghi(self.goc, self.txt, self.goc)


if __name__ == "__main__":
    unittest.main()
