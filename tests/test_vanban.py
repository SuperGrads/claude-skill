"""Bài thử cho scripts/vanban.py: đọc file, tách câu, đếm chữ. Chạy: python3 -m unittest discover tests"""
import os, sys, tempfile, unittest, zipfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "humanizer-tieng-viet", "scripts"))
import vanban as v


class TachCau(unittest.TestCase):
    def dem(self, t, n):
        self.assertEqual(len(v.cau(t)), n, v.cau(t))

    def test_chu_viet_tat(self):
        self.dem("ThS. Nguyễn Văn A ở TP. Thanh Hóa dạy Văn.", 1)
        self.dem("GS. TS. Trần B, Tr. 12, có ghi.", 1)
        self.dem("Mang sách, vở, bút v.v. và nộp trước 7 giờ.", 1)
        self.dem("Họp lúc 7h30. Nguyễn V. A. phát biểu.", 2)

    def test_so_thu_tu_dau_dong(self):
        self.dem("1. Rà soát danh sách.\n2. Gửi kết quả.", 2)
        self.dem("a) Mục tiêu.\nb) Nội dung.", 2)
        self.dem("- Quạt hỏng.\n- Lưới lọc bẩn.", 2)

    def test_so_thap_phan_va_duong_dan(self):
        self.dem("Giá 24,30 USD. Dừng lỗ 23.6.", 2)
        self.dem("Xem tại https://a.vn/b.c?x=1. Cảm ơn.", 2)
        self.dem("Căn cứ Nghị định số 30/2020/NĐ-CP ngày 05/3/2020.", 1)

    def test_khau_ngu_viet_thuong(self):
        self.dem("mình mua rồi. thấy ổn.", 2)
        self.dem("Nó nghĩ... rồi thôi. Đi về.", 2)

    def test_dau_ngoac_kep(self):
        self.dem("Cô hỏi: \"Em đi đâu?\" Rồi cô cười.", 2)
        self.dem("Anh hỏi \"Đi đâu?\" rồi quay đi.", 1)

    def test_rong(self):
        self.assertEqual(v.cau(""), [])
        self.assertEqual(v.cau("...\n!!!"), [])

    def test_dem_chu(self):
        self.assertEqual(len(v.chu("Quạt B rung 4,8 mm/s, 24.30.")), 7)


class VanXuoi(unittest.TestCase):
    def test_bo_bang_va_ma(self):
        t = "# Tiêu đề\n\nCâu một. Câu hai.\n\n| a | b |\n|---|---|\n| 1 | 2 |\n\n```\nx = 1\n```\n"
        self.assertEqual([len(d) for d in v.doan_xuoi(t)], [2])


class DocFile(unittest.TestCase):
    def test_docx(self):
        ns = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "a.docx")
            with zipfile.ZipFile(p, "w") as z:
                z.writestr("word/document.xml", f'<w:document {ns}><w:body><w:p><w:r><w:t>Giáo </w:t></w:r>'
                           '<w:r><w:rPr><w:b/></w:rPr><w:t>án &amp; đề</w:t></w:r></w:p><w:p><w:r><w:t>Dòng hai</w:t></w:r></w:p></w:body></w:document>')
            self.assertEqual(v.doc(p), "Giáo án & đề\nDòng hai")

    def test_loi_ro_rang(self):
        with self.assertRaises(v.LoiDoc):
            v.doc("/khong/co/file.txt")


if __name__ == "__main__":
    unittest.main()
