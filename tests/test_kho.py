"""Kho đoạn mẫu: đủ mục, tìm đúng loại, che tên khi thêm bài riêng. Chạy: python3 -m unittest discover tests"""
import contextlib
import io
import os
import re
import sys
import tempfile
import unittest

GOC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "humanizer-tieng-viet")
sys.path.insert(0, os.path.join(GOC, "scripts"))
sys.dont_write_bytecode = True
import giong  # noqa: E402
import kho  # noqa: E402
import soat  # noqa: E402

MUC = ["Người viết đi thế nào", "Cần có trong tay", "Khung câu", "Đoạn mẫu", "AI hay lộ ở đây"]


def doc(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def chay(*a):
    ra = io.StringIO()
    cu, sys.argv = sys.argv, ["kho.py", *a]
    try:
        with contextlib.redirect_stdout(ra):
            try:
                kho.main()
                ma = 0
            except SystemExit as e:
                ma = e.code or 0
    finally:
        sys.argv = cu
    return ma, ra.getvalue()


class Kho(unittest.TestCase):
    def test_moi_file_du_muc_va_gon(self):
        giong_co, loai = set(giong.danh_sach()), kho.cac_loai()
        self.assertGreaterEqual(len(loai), 29)
        for x in loai:
            with self.subTest(x["ma"]):
                self.assertEqual(x["ma"] + ".md", os.path.basename(x["tep"]))
                self.assertEqual([m for m in re.findall(r"(?m)^## (.+)$", x["chu"]) if m in MUC], MUC)  # đủ năm mục, đúng thứ tự; sau này thêm mục khác thì khỏi phải viết lại mọi file
                self.assertTrue(set(x["giong"]) <= giong_co, x["giong"])
                self.assertLess(len(x["chu"].encode()), 9000)  # mở một loại không được tốn chỗ
                self.assertGreaterEqual(len(x["doan"]), 3)

    def test_doan_mau_sach_va_noi_ro_nguon(self):
        them = kho.doc_kho(kho.THEM)
        self.assertEqual([m["ten"] for m in them if not m["ma"]], [])
        for x in kho.cac_loai():
            for d in x["doan"] + kho.cac_doan(them, x["ma"], tach=False):
                with self.subTest(f"{x['ma']}: {d['ten']}"):
                    self.assertEqual(d["that"], "Nguồn:" in d["ghi"], "văn thật phải có nguồn, đoạn tự soạn thì không")
                    self.assertTrue(set(d["giong"]) <= set(giong.danh_sach()))
                    n = len(d["chu"].split())
                    self.assertTrue(40 <= n <= 260, n)
                    if "[tên]" not in d["chu"]:
                        self.assertEqual(soat.soat(d["chu"], giong=(d["giong"] or x["giong"])[0])["chan"], [])

    def test_doan_tu_soan_khong_giong_ai(self):
        """AI sẽ viết theo các đoạn này, nên chính chúng không được mang dấu hiệu mạnh hay nêm khẩu ngữ quá tay."""
        for x in kho.cac_loai():
            for d in x["doan"]:
                if d["that"] or x["ma"] == "tieng-anh-mau" or "[tên]" in d["chu"]:
                    continue
                with self.subTest(f"{x['ma']}: {d['ten']}"):
                    r = soat.soat(d["chu"], giong=(d["giong"] or x["giong"])[0])
                    self.assertEqual([h["ma"] for h in r["dau_hieu"] if h["muc"] == "manh"], [])
                    self.assertFalse([l for l in r["lech"] if "KHẨU NGỮ" in l["mo_ta"] or "NHỊP ĐỀU" in l["mo_ta"]])

    def test_giong_nao_cung_co_cho_trong_kho(self):
        thieu = [g for g in giong.danh_sach() if not kho.theo_giong(g)[0]]
        self.assertEqual(thieu, ["KT-03"])  # phiếu thao tác: không được viết lại, nên không có đoạn mẫu
        self.assertIn("ĐOẠN MẪU", giong.lay("KT-01"))
        self.assertIn("02 giờ 14", giong.lay("KT-01"))

    def test_tim_dung_loai(self):
        for hoi, ma in {
            "luận văn phần mở đầu": "luan-van-mo-dau", "lý do chọn đề tài": "luan-van-mo-dau", "ly do chon de tai": "luan-van-mo-dau",
            "tổng quan tài liệu": "luan-van-tong-quan", "bàn luận kết quả khảo sát luận văn": "luan-van-ket-qua", "lời cảm ơn khóa luận": "luan-van-ket-luan",
            "đồ án điện": "do-an-ky-thuat", "đồ án tốt nghiệp xây dựng": "do-an-ky-thuat", "đồ án CNTT": "do-an-cntt", "đồ án website bán hàng": "do-an-cntt",
            "bài báo khoa học": "bai-bao-khoa-hoc", "bài thu hoạch nghị quyết": "tieu-luan-thu-hoach", "tiểu luận": "tieu-luan-thu-hoach",
            "báo cáo tháng": "bao-cao-cong-tac", "báo cáo tổng kết năm học": "bao-cao-cong-tac", "báo cáo thực tập": "bao-cao-thuc-tap",
            "báo cáo sự cố máy": "bao-cao-su-co", "báo cáo thí nghiệm": "bao-cao-khao-sat", "đề án": "de-an-thuyet-minh", "kế hoạch kinh doanh": "de-an-thuyet-minh",
            "công văn trả lời": "cong-van-thong-bao", "tờ trình xin kinh phí": "to-trinh-ke-hoach", "kế hoạch tổ chuyên môn": "to-trinh-ke-hoach",
            "biên bản họp": "bien-ban", "bản kiểm điểm đảng viên": "kiem-diem-chi-bo", "bài phát biểu khai giảng": "phat-bieu", "giáo án": "giao-an",
            "sáng kiến kinh nghiệm": "sang-kien", "nhận xét học bạ": "nhan-xet-phu-huynh", "văn mẫu lớp 8": "bai-van-hoc-sinh", "email gửi sếp": "email-noi-bo",
            "xin lỗi khách hàng": "thu-khach", "bài đăng facebook": "bai-dang", "thư xin việc": "don-tu-cv", "viết tin cho cổng thông tin xã": "tin-bai-bao",
            "hướng dẫn sử dụng phần mềm": "huong-dan-quy-trinh", "abstract tiếng anh": "tieng-anh-mau", "bao-cao-su-co": "bao-cao-su-co",
        }.items():
            with self.subTest(hoi):
                self.assertEqual(kho.tim(hoi)[0]["ma"], ma)

    def test_goi_chung_chung_thi_dua_danh_sach(self):
        for hoi in ("báo cáo", "luận văn", "qwerty"):
            ma, ra = chay(hoi)
            self.assertNotIn("## Đoạn mẫu", ra, hoi)
            self.assertIn("luan-van-mo-dau" if hoi != "báo cáo" else "bao-cao-su-co", ra)
        self.assertIn("## Đoạn mẫu", chay("báo cáo thực tập")[1])
        self.assertIn("bao-cao-su-co", chay()[1])

    def test_che_ten(self):
        t, che = kho.che("Sáng 12/3, anh Nguyễn Văn Toàn ở xã Hòa An gọi 0912 345 678 báo máy hỏng. Đồng chí Bí thư giao cô Lan, giáo viên trường THCS Phú Lâm, "
                         "làm việc với Công ty TNHH Hải Long, thư gửi lan.nt@vidu.vn, căn cước 001085001234, xe 29A-123.45. LÊ THỊ HOA ký nhận 14,2 triệu đồng.")
        for x in ("Toàn", "Hòa An", "0912", "Lan,", "Phú Lâm", "Hải Long", "vidu", "001085001234", "123.45", "HOA"):
            self.assertNotIn(x, t)
        for x in ("12/3", "Đồng chí Bí thư", "14,2 triệu", "trường THCS", "báo máy hỏng"):
            self.assertIn(x, t)
        self.assertGreaterEqual(len(che), 9)
        giu = "Tỉnh Thái Bình và Hà Nội cách nhau hơn 100 km. Em cảm ơn các thầy cô. Cô giáo hỏi, thầy Hiệu trưởng trả lời. Anh em trong tổ đo lại lần hai."
        self.assertEqual(kho.che(giu)[0], giu)
        self.assertNotIn("4", kho.che("Doanh thu 14,2 tỷ đồng, tăng 40%.", che_so=True)[0])

    def test_them_bai_rieng(self):
        bai = ("Hôm 12/3 băng tải số 3 dừng lúc nửa đêm, tôi và anh Trần Văn Bình ra xem thì thấy than ùn ở phễu, dọn mất gần một tiếng mới chạy lại được. "
               "Dòng lúc chạy không tải là 41 A, có tải lên 78 A, không khác hôm trước, nên tôi cho rằng động cơ không sao, chỉ do than ướt quá.")
        with tempfile.TemporaryDirectory() as d:
            p, r = os.path.join(d, "bai.txt"), os.path.join(d, "kho-rieng.md")
            with open(p, "w", encoding="utf-8") as f:
                f.write("BÁO CÁO\n\n" + bai + "\n\nNgắn quá.\n")
            ma, ra = chay("them", p, "--loai", "báo cáo sự cố", "-o", r)
            self.assertEqual(ma, 0, ra)
            self.assertIn("đọc lại", ra)
            nd = doc(r)
            self.assertIn("## bao-cao-su-co", nd)
            self.assertNotIn("Bình", nd)
            chay("them", p, "--loai", "bao-cao-su-co", "-o", r)  # thêm lần hai không nhân đôi
            self.assertEqual(doc(r).count("than ướt quá"), 1)
            mo = chay("bao-cao-su-co", "--rieng", r)[1]
            self.assertLess(mo.index("than ướt quá"), mo.index("## Đoạn mẫu"))
            self.assertIn("KHO RIÊNG", mo)
            self.assertNotIn("than ướt quá", chay("email-noi-bo", "--rieng", r)[1])

    def test_bai_rieng_co_ve_do_ai_viet_thi_bo_qua(self):
        ai = ("Trong bối cảnh hiện nay, việc ứng dụng công nghệ không chỉ góp phần nâng cao hiệu quả mà còn đóng vai trò then chốt trong sự phát triển bền vững. "
              "Bên cạnh đó, điều này cho thấy sự quan tâm sâu sắc, từ đó mở ra hướng đi mới, góp phần khẳng định tầm quan trọng của việc đổi mới một cách toàn diện.")
        with tempfile.TemporaryDirectory() as d:
            p, r = os.path.join(d, "bai.txt"), os.path.join(d, "kho-rieng.md")
            with open(p, "w", encoding="utf-8") as f:
                f.write(ai)
            ma, ra = chay("them", p, "--loai", "bao-cao-cong-tac", "-o", r)
            self.assertIn("giống AI", ra)
            self.assertFalse(os.path.exists(r))


if __name__ == "__main__":
    unittest.main()
