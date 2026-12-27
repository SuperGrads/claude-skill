"""Thêm dữ liệu không được làm mất dữ liệu cũ. Chạy: python3 -m unittest discover tests"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from unittest import mock

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GOC = os.path.join(REPO, "humanizer-tieng-viet")
CU = os.path.join(REPO, "tests", "mau-cu")
BOM = ("Hôm 12/3 băng tải số 3 dừng lúc nửa đêm, tôi ra xem thì thấy than ùn ở phễu, dọn mất gần một tiếng mới chạy lại được. "
       "Dòng lúc chạy không tải là 41 A, có tải lên 78 A, không khác hôm trước, nên tôi cho rằng động cơ không sao, chỉ do than ướt quá.")
QUAT = ("Sáng 15/4 quạt làm mát tủ điều khiển số 4 kêu to rồi dừng hẳn. Đo dòng thấy bằng không, tháo ra thì ổ bi kẹt cứng, "
        "cánh quạt bám bụi dày, thay quạt mới mất chừng hai mươi phút, nhiệt độ trong tủ trở lại 31 độ.")
THU = ("Em gửi anh bản nháp kế hoạch thay quạt. Em mới tính xong phần vật tư, còn nhân công thì chưa dám chốt vì tuần tới tổ mình thiếu hai người. "
       "Anh xem giúp em nên làm vào thứ Bảy hay chờ sang đợt dừng máy cuối tháng.")
GHI_CHU = "\n\n## Ghi chú của tôi\n\nSếp không thích chữ \"khắc phục\", dùng \"xử lý xong\".\n"


def doc(*p):
    with open(os.path.join(*p), encoding="utf-8") as f:
        return f.read()


def byte(p):
    with open(p, "rb") as f:
        return f.read()


class Co(unittest.TestCase):
    """Chạy script thật trong một thư mục tạm, như trợ lý vẫn chạy."""

    def setUp(self):
        self.tam = tempfile.TemporaryDirectory()
        self.addCleanup(self.tam.cleanup)
        self.d = self.tam.name

    def p(self, *ten):
        return os.path.join(self.d, *ten)

    def viet(self, ten, nd):
        os.makedirs(os.path.dirname(self.p(ten)), exist_ok=True)
        with open(self.p(ten), "w", encoding="utf-8", newline="") as f:
            f.write(nd)
        return self.p(ten)

    def chay(self, script, *a, ma=0, goc=GOC):
        r = subprocess.run([sys.executable, "-B", os.path.join(goc, "scripts", script), *a], cwd=self.d, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=300)
        ra = r.stdout.decode("utf-8")
        if ma is not None:
            self.assertEqual(r.returncode, ma, ra)
        return ra


class KhoRieng(Co):
    def test_them_lan_sau_khong_dung_toi_byte_nao_da_co(self):
        self.viet("bom.txt", BOM)
        self.viet("quat.txt", QUAT)
        self.chay("kho.py", "them", "bom.txt", "--loai", "bao-cao-su-co", "-o", "kho-rieng.md")
        with open(self.p("kho-rieng.md"), "a", encoding="utf-8") as f:
            f.write(GHI_CHU)
        truoc = byte(self.p("kho-rieng.md"))
        ra = self.chay("kho.py", "them", "quat.txt", "--loai", "bao-cao-su-co")  # đang đứng cạnh kho-rieng.md thì tự nối vào đó
        sau = byte(self.p("kho-rieng.md"))
        self.assertTrue(sau.startswith(truoc), "phần đã có bị viết lại")
        self.assertIn("trước 1, nay 2 đoạn", ra)
        mo = self.chay("kho.py", "bao-cao-su-co")
        self.assertIn("than ướt quá", mo)
        self.assertIn("ổ bi kẹt cứng", mo)

    def test_kho_viet_bang_notepad_van_giu_nguyen(self):
        """Notepad lưu kiểu Unicode (UTF-16), xuống dòng kiểu Windows."""
        self.viet("quat.txt", QUAT)
        cu = f"# Kho riêng\r\n\r\n## bao-cao-su-co\r\n\r\n### bom, đoạn 1\r\n\r\n{BOM}{GHI_CHU}".replace("\r\n", "\n").replace("\n", "\r\n")
        for ma in ("utf-16", "utf-8-sig", "utf-8"):
            with self.subTest(ma):
                with open(self.p("kho-rieng.md"), "wb") as f:
                    f.write(cu.encode(ma))
                truoc = byte(self.p("kho-rieng.md"))
                self.chay("kho.py", "them", "quat.txt", "--loai", "bao-cao-su-co")
                sau = byte(self.p("kho-rieng.md"))
                self.assertTrue(sau.startswith(truoc))
                mo = self.chay("kho.py", "bao-cao-su-co")
                for x in ("than ướt quá", "ổ bi kẹt cứng", "Sếp không thích"):
                    self.assertIn(x, mo)

    def test_kho_hong_thi_dung_lai_khong_ghi(self):
        self.viet("quat.txt", QUAT)
        with open(self.p("kho-rieng.md"), "wb") as f:
            f.write("Đoạn cũ".encode("cp1258", "replace") + b"\xff\xfe\x00")
        truoc = byte(self.p("kho-rieng.md"))
        self.chay("kho.py", "them", "quat.txt", "--loai", "bao-cao-su-co", ma=2)
        self.assertEqual(byte(self.p("kho-rieng.md")), truoc)

    def test_doan_nguoi_dung_tu_dan_vao_cung_doc_duoc(self):
        self.viet("kho-rieng.md", f"## Báo cáo sự cố\n\n{BOM}\n\n{QUAT}\n\n## email-noi-bo\n\n### thư gửi anh Tổ trưởng\n\n{THU}\n")
        self.assertIn("ổ bi kẹt cứng", self.chay("kho.py", "bao-cao-su-co"))
        mo = self.chay("kho.py", "email-noi-bo")
        self.assertIn("chưa dám chốt", mo)
        self.assertNotIn("ổ bi", mo)

    def test_muc_khong_ro_loai_khong_bi_bo_qua_trong_im_lang(self):
        self.viet("kho-rieng.md", f"## bao-cao-su-co\n\n{BOM}{GHI_CHU}\n## Chương 2 luận văn\n\n" + "\n\n".join([QUAT] * 6) + "\n")
        mo = self.chay("kho.py", "bao-cao-su-co")
        self.assertIn("Sếp không thích", mo)  # ghi chú ngắn: đưa cho AI đọc
        self.assertIn("Chương 2 luận văn", mo)  # mục dài: báo tên để đổi thành mã loại
        self.assertNotIn("ổ bi kẹt cứng", mo)

    def test_doan_da_sua_tay_khong_bi_them_lai_ban_chua_che(self):
        self.viet("bom.txt", BOM.replace("tôi ra xem", "tôi với Hạnh ca ba ra xem"))
        self.chay("kho.py", "them", "bom.txt", "--loai", "bao-cao-su-co", "-o", "kho-rieng.md")
        nd = doc(self.p("kho-rieng.md"))
        self.assertIn("Hạnh", nd)  # tên không kèm chức danh: máy không nhận ra, người dùng phải tự che
        self.viet("kho-rieng.md", nd.replace("Hạnh", "[tên]"))
        ra = self.chay("kho.py", "them", "bom.txt", "--loai", "bao-cao-su-co")
        self.assertNotIn("Hạnh", doc(self.p("kho-rieng.md")))
        self.assertIn("đã có", ra)

    def test_hai_bai_trung_ten_file_deu_duoc_giu(self):
        self.viet("a/bai.txt", BOM)
        self.viet("b/bai.txt", QUAT)
        self.chay("kho.py", "them", "a/bai.txt", "--loai", "bao-cao-su-co", "-o", "kho-rieng.md")
        self.chay("kho.py", "them", "b/bai.txt", "--loai", "bao-cao-su-co")
        nd = doc(self.p("kho-rieng.md"))
        self.assertIn("than ướt quá", nd)
        self.assertIn("ổ bi kẹt cứng", nd)

    def test_khong_co_kho_cu_thi_lap_file_ten_rieng(self):
        """Cuộc trò chuyện mới bắt đầu từ thư mục trống. Trả về một kho-rieng.md chỉ có bài mới thì người dùng lưu đè, mất cả kho cũ."""
        self.viet("bom.txt", BOM)
        ra = self.chay("kho.py", "them", "bom.txt", "--loai", "bao-cao-su-co")
        moi = [f for f in os.listdir(self.d) if f.startswith("kho-rieng")]
        self.assertEqual(len(moi), 1)
        self.assertRegex(moi[0], r"^kho-rieng-\d{8}-\d{4}\.md$")
        self.assertIn("KHO MỚI", ra)
        self.assertIn("gop", ra)
        self.assertNotIn("KHO MỚI", self.chay("kho.py", "them", "bom.txt", "--loai", "email-noi-bo"))

    def test_kho_nguoi_dung_gui_len_duoc_chep_nguyen_roi_noi_them(self):
        self.viet("gui-len/kho-rieng.md", f"Lời đầu file.\n\n## bao-cao-su-co\n\n### bom, đoạn 1\n\n{BOM}{GHI_CHU}")
        self.viet("quat.txt", QUAT)
        cu = byte(self.p("gui-len", "kho-rieng.md"))
        self.chay("kho.py", "them", "quat.txt", "--loai", "bao-cao-su-co", "--rieng", "gui-len/kho-rieng.md", "-o", "kho-rieng.md")
        self.assertEqual(byte(self.p("gui-len", "kho-rieng.md")), cu)
        self.assertTrue(byte(self.p("kho-rieng.md")).startswith(cu))
        self.assertIn("ổ bi kẹt cứng", doc(self.p("kho-rieng.md")))
        self.chay("kho.py", "them", "quat.txt", "--loai", "bao-cao-su-co", "--rieng", "khong-co.md", ma=2)

    def test_kho_gui_len_chi_doc_duoc_thi_lam_tren_ban_chep(self):
        sys.path.insert(0, os.path.join(GOC, "scripts"))
        import kho
        self.viet("gui-len/kho-rieng.md", f"## bao-cao-su-co\n\n{BOM}{GHI_CHU}")
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(self.d)
        with mock.patch.object(kho.os, "access", return_value=False):
            self.assertEqual(kho.noi_ghi("gui-len/kho-rieng.md", None), "kho-rieng.md")
        self.assertEqual(byte("kho-rieng.md"), byte("gui-len/kho-rieng.md"))

    def test_ghi_vao_file_da_co_van_keo_du_kho_gui_len(self):
        self.viet("gui-len/kho-rieng.md", f"## email-noi-bo\n\n### thu, đoạn 1\n\n{THU}{GHI_CHU}")
        self.viet("kho-rieng.md", f"## bao-cao-su-co\n\n### bom, đoạn 1\n\n{BOM}\n")
        self.viet("quat.txt", QUAT)
        self.chay("kho.py", "them", "quat.txt", "--loai", "bao-cao-su-co", "--rieng", "gui-len/kho-rieng.md", "-o", "kho-rieng.md")
        nd = doc(self.p("kho-rieng.md"))
        for x in ("than ướt quá", "ổ bi kẹt cứng", "chưa dám chốt", "Sếp không thích"):
            self.assertEqual(nd.count(x), 1, x)

    def test_nhieu_ban_kho_o_cung_mot_cho(self):
        self.viet("kho-rieng.md", f"## bao-cao-su-co\n\n### bom, đoạn 1\n\n{BOM}\n")
        self.viet("kho-rieng-20261227-2122.md", f"## bao-cao-su-co\n\n### bom, đoạn 1\n\n{BOM}\n\n### quat, đoạn 1\n\n{QUAT}\n")
        mo = self.chay("kho.py", "bao-cao-su-co")
        self.assertEqual((mo.count("than ướt quá"), mo.count("ổ bi kẹt cứng")), (1, 1))
        self.viet("thu.txt", THU)
        ra = self.chay("kho.py", "them", "thu.txt", "--loai", "email-noi-bo", ma=2)  # không đoán hộ nên ghi vào bản nào
        self.assertIn("gop", ra)

    def test_gop_hai_ban_tu_hai_may(self):
        self.viet("nha.md", f"## bao-cao-su-co\n\n### bom, đoạn 1\n\n{BOM}\n")
        self.viet("co-quan.md", f"## bao-cao-su-co\n\n### bom, đoạn 1\n\n{BOM}\n\n### quat, đoạn 1\n\n{QUAT}\n\n## email-noi-bo\n\n### thu, đoạn 1\n\n{THU}{GHI_CHU}")
        truoc = byte(self.p("nha.md")), byte(self.p("co-quan.md"))
        self.chay("kho.py", "gop", "nha.md", "co-quan.md", "-o", "chung.md")
        nd = doc(self.p("chung.md"))
        for x in ("than ướt quá", "ổ bi kẹt cứng", "chưa dám chốt", "Sếp không thích"):
            self.assertEqual(nd.count(x), 1, x)
        self.assertIn("; 0 đoạn đã có", self.chay("kho.py", "gop", "chung.md", "-o", "chung.md"))
        self.assertEqual((byte(self.p("nha.md")), byte(self.p("co-quan.md"))), truoc)
        ra = self.chay("kho.py", "gop", "nha.md", "co-quan.md", "-o", "chung.md")  # gộp lại lần nữa: không nhân đôi
        self.assertEqual(doc(self.p("chung.md")), nd)
        self.assertIn("không có gì mới", ra)
        self.assertIn("ổ bi kẹt cứng", self.chay("kho.py", "bao-cao-su-co", "--rieng", "chung.md"))
        self.chay("kho.py", "gop", "nha.md", "co-quan.md")  # không nói ghi vào đâu: ra file mới, không đụng hai bản đưa vào
        self.assertEqual((byte(self.p("nha.md")), byte(self.p("co-quan.md"))), truoc)
        self.assertEqual(len([f for f in os.listdir(self.d) if f.startswith("kho-rieng-")]), 1)

    def test_kho_la_thu_muc_thi_moi_lan_them_la_mot_file_moi(self):
        self.viet("bom.txt", BOM)
        self.viet("quat.txt", QUAT)
        self.chay("kho.py", "them", "bom.txt", "--loai", "bao-cao-su-co", "-o", "kho-rieng/")
        dau = {f: byte(self.p("kho-rieng", f)) for f in os.listdir(self.p("kho-rieng"))}
        self.assertEqual(len(dau), 1)
        self.chay("kho.py", "them", "quat.txt", "--loai", "bao-cao-su-co", "-o", "kho-rieng/")
        self.chay("kho.py", "them", "quat.txt", "--loai", "bao-cao-su-co", "-o", "kho-rieng/")
        self.assertEqual(len(os.listdir(self.p("kho-rieng"))), 2)
        for f, b in dau.items():
            self.assertEqual(byte(self.p("kho-rieng", f)), b)
        mo = self.chay("kho.py", "bao-cao-su-co", "--rieng", "kho-rieng")
        self.assertIn("than ướt quá", mo)
        self.assertIn("ổ bi kẹt cứng", mo)

    def test_khong_cat_kho_rieng_trong_thu_muc_skill(self):
        """Cập nhật skill là thay cả thư mục, để trong đó thì mất."""
        goc = self.p("skill")
        shutil.copytree(GOC, goc, ignore=shutil.ignore_patterns("evals", "__pycache__"))
        self.viet("bom.txt", BOM)
        ra = self.chay("kho.py", "them", "bom.txt", "--loai", "bao-cao-su-co", "-o", os.path.join(goc, "kho-rieng.md"), ma=2, goc=goc)
        self.assertIn("cập nhật skill", ra)
        self.assertFalse(os.path.exists(os.path.join(goc, "kho-rieng.md")))


class KhoLon(Co):
    def test_kho_to_ma_moi_lan_mo_van_gon(self):
        viec = ["trải lại đường bê tông", "kiểm kê thiết bị", "tập huấn phòng cháy", "sửa mái nhà kho", "thay bóng đèn cao áp", "nạo vét mương", "sơn lại hàng rào"]
        khoi = [f"### bai-{i // 5}, đoạn {i % 5 + 1}\n\nTuần {i} chúng tôi {viec[i % 7]} ở khu số {i % 13}, làm mất {i % 9 + 1} ngày công. "
                f"Lúc đầu tính xong sớm nhưng trời mưa nên phải lùi, tới hôm sau mới dọn được chỗ còn lại, thiếu {i % 4 + 1} bao xi măng thì mượn tạm bên kho." for i in range(3000)]
        khoi.insert(1500, f"### quat-tu, đoạn 1\n\n{QUAT}")
        self.viet("kho-rieng.md", "## bao-cao-su-co\n\n" + "\n\n".join(khoi) + "\n")
        self.viet("nhap.txt", "Quạt làm mát tủ điều khiển dừng, tháo ra thấy ổ bi kẹt, đã thay quạt mới.")
        mo = self.chay("kho.py", "bao-cao-su-co", "--ve", "nhap.txt")
        self.assertIn("ổ bi kẹt cứng", mo)
        self.assertLess(len(mo.encode()), 20000)
        self.assertRegex(mo, r"\b\d+ trong 3001 đoạn")
        self.assertIn("ổ bi kẹt cứng", self.chay("kho.py", "bao-cao-su-co", "--ve", "quat lam mat ket o bi"))  # gõ không dấu
        self.assertLess(len(self.chay("kho.py", "bao-cao-su-co").encode()), 20000)  # không nói đang viết về gì

    def test_kho_nho_thi_in_het(self):
        self.viet("kho-rieng.md", f"## bao-cao-su-co\n\n### a, đoạn 1\n\n{BOM}\n\n### b, đoạn 1\n\n{QUAT}\n")
        mo = self.chay("kho.py", "bao-cao-su-co")
        self.assertIn("than ướt quá", mo)
        self.assertIn("ổ bi kẹt cứng", mo)
        self.assertNotIn("--so", mo.split("=" * 40)[0])  # phần kho riêng, trước vạch

    def test_xem_them_doan(self):
        khoi = "\n\n".join(f"### bai-{i}, đoạn 1\n\nTuần {i} tôi đi kiểm tra kho số {i}, thấy thiếu {i} bao, hỏi ra thì hôm trước tổ khác mượn mà chưa ghi sổ, nên tôi ghi bù rồi báo lại cho người giữ kho biết." for i in range(1, 31))
        self.viet("kho-rieng.md", f"## bao-cao-su-co\n\n{khoi}\n")
        self.assertEqual(self.chay("kho.py", "bao-cao-su-co").count("tổ khác mượn"), 4)
        self.assertEqual(self.chay("kho.py", "bao-cao-su-co", "--so", "10").count("tổ khác mượn"), 10)


class HoSoGiong(Co):
    def test_lap_lai_giu_phan_nguoi_dung_dien_tay(self):
        self.viet("bom.txt", BOM)
        self.viet("quat.txt", QUAT)
        self.assertIn("HỒ SƠ MỚI", self.chay("ho_so.py", "bom.txt", "-o", "ho-so.md"))  # người dùng có bản cũ thì phải xin
        nd = doc(self.p("ho-so.md"))
        self.viet("ho-so.md", nd.replace("- Từ không bao giờ dùng:", "- Từ không bao giờ dùng: khắc phục") + "\nGhi thêm: hay kể theo giờ.\n")
        truoc = byte(self.p("ho-so.md"))
        ra = self.chay("ho_so.py", "bom.txt", "quat.txt", "-o", "ho-so.md")
        self.assertNotIn("HỒ SƠ MỚI", ra)
        nd = doc(self.p("ho-so.md"))
        self.assertIn("Lập từ 2 bài", nd)
        self.assertEqual(nd.count("- Từ không bao giờ dùng: khắc phục"), 1)
        self.assertEqual(nd.count("Từ không bao giờ dùng:"), 1)
        self.assertEqual(nd.count("hay kể theo giờ"), 1)
        self.assertIn("ho-so.cu-1.md", ra)
        self.assertEqual(byte(self.p("ho-so.cu-1.md")), truoc)
        self.chay("ho_so.py", "bom.txt", "quat.txt", "-o", "ho-so.md")  # chạy lại y nguyên: không đẻ thêm bản cũ
        self.assertEqual(sorted(x for x in os.listdir(self.d) if x.startswith("ho-so")), ["ho-so.cu-1.md", "ho-so.md"])

    def test_lap_lai_tu_it_bai_hon_thi_bao(self):
        self.viet("bom.txt", BOM)
        self.viet("quat.txt", QUAT)
        self.chay("ho_so.py", "bom.txt", "quat.txt", "-o", "ho-so.md")
        self.assertIn("đưa cả bài cũ", self.chay("ho_so.py", "quat.txt", "-o", "ho-so.md"))

    def test_file_khac_trung_ten_khong_bi_de(self):
        self.viet("bom.txt", BOM)
        self.viet("ghi-chep.md", "Danh sách việc của tôi")
        self.chay("ho_so.py", "bom.txt", "-o", "ghi-chep.md")
        self.assertEqual(doc(self.p("ghi-chep.cu-1.md")), "Danh sách việc của tôi")


class FileWord(Co):
    def docx(self, ten, *doan):
        w = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
        with zipfile.ZipFile(self.p(ten), "w") as z:
            z.writestr("[Content_Types].xml", '<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"/>')
            z.writestr("word/document.xml", f'<?xml version="1.0"?><w:document {w}><w:body>' + "".join(f"<w:p><w:r><w:t>{x}</w:t></w:r></w:p>" for x in doan) + "</w:body></w:document>")

    def test_ban_dang_sua_do_khong_bi_de(self):
        self.docx("goc.docx", "Câu thứ nhất.", "Câu thứ hai.")
        self.chay("word.py", "xuat", "goc.docx", "bai.txt")
        self.viet("bai.txt", doc(self.p("bai.txt")).replace("Câu thứ hai.", "Câu tôi vừa sửa."))
        ra = self.chay("word.py", "xuat", "goc.docx", "bai.txt")
        self.assertIn("bai.cu-1.txt", ra)
        self.assertIn("Câu tôi vừa sửa.", doc(self.p("bai.cu-1.txt")))
        self.viet("bai.txt", doc(self.p("bai.txt")).replace("Câu thứ hai.", "Bản một."))
        self.chay("word.py", "ghi", "goc.docx", "bai.txt", "moi.docx")
        mot = byte(self.p("moi.docx"))
        self.viet("bai.txt", doc(self.p("bai.txt")).replace("Bản một.", "Bản hai."))
        self.chay("word.py", "ghi", "goc.docx", "bai.txt", "moi.docx")
        self.assertEqual(byte(self.p("moi.cu-1.docx")), mot)
        self.assertNotEqual(byte(self.p("moi.docx")), mot)


class BoBaiThu(Co):
    def test_viet_loi_nhan_vao_thu_muc_da_co_bai_lam(self):
        """Lời nhắn và câu trả lời trùng tên file: gõ nhầm thư mục thì bài làm phải còn."""
        ten = json.loads(doc(GOC, "evals", "bo-bai.json"))["bai"][0]["ten"]
        self.viet(f"ban-moi/{ten}.txt", "Bài đã làm")
        subprocess.run([sys.executable, "-B", os.path.join(GOC, "evals", "chay.py"), "de", "ban-moi"], cwd=self.d, stdout=subprocess.DEVNULL, check=True)
        self.assertEqual(doc(self.p("ban-moi", f"{ten}.cu-1.txt")), "Bài đã làm")


class KhongDeFile(unittest.TestCase):
    def test_script_chi_ghi_file_qua_hai_ham_an_toan(self):
        """vanban.thay_file cất bản cũ, vanban.noi_file chỉ viết nối. Script nào tự mở file để ghi thì sớm muộn cũng đè mất thứ gì đó."""
        for f in sorted(os.listdir(os.path.join(GOC, "scripts"))):
            if f.endswith(".py") and f != "vanban.py":
                with self.subTest(f):
                    self.assertEqual(re.findall(r"open\([^)]*[\"'](?:[wxa]b?|r\+b?)[\"']|write_text|write_bytes|os\.remove|os\.unlink|shutil\.rmtree", doc(GOC, "scripts", f)), [])


class DocDuocBanCu(Co):
    """File người dùng đang cất phải đọc được mãi. Đổi cách lưu thì giữ cách đọc cũ và thêm mẫu mới vào tests/mau-cu, đừng sửa mẫu đang có."""

    def test_kho_rieng_4_1_0(self):
        shutil.copy(os.path.join(CU, "kho-rieng-4.1.0.md"), self.p("kho-rieng.md"))
        truoc = byte(self.p("kho-rieng.md"))
        self.assertIn("mặt chà đã xước", self.chay("kho.py", "báo cáo sự cố"))
        self.assertIn("chưa dám chốt", self.chay("kho.py", "email-noi-bo"))
        self.viet("quat.txt", QUAT)
        self.assertIn("trước 3, nay 4 đoạn", self.chay("kho.py", "them", "quat.txt", "--loai", "bao-cao-su-co"))
        self.assertTrue(byte(self.p("kho-rieng.md")).startswith(truoc))

    def test_ho_so_giong_4_0_0(self):
        shutil.copy(os.path.join(CU, "ho-so-giong-4.0.0.md"), self.p("ho-so-giong.md"))
        self.viet("quat.txt", QUAT.replace("Đo dòng", "Mình đo dòng").replace("tháo ra", "mình tháo ra"))
        self.assertIn('bài mẫu xưng "em"', self.chay("soat.py", "quat.txt", "--ho-so", "ho-so-giong.md", ma=None))
        self.chay("ho_so.py", "quat.txt", "-o", "ho-so-giong.md")
        nd = doc(self.p("ho-so-giong.md"))
        self.assertIn("khắc phục, đồng bộ", nd)
        self.assertIn('viết "nửa tiếng", không viết "30 phút"', nd)

    def test_ma_loai_nao_tung_co_cung_con_tim_duoc(self):
        sys.path.insert(0, os.path.join(GOC, "scripts"))
        import kho
        for ma in json.loads(doc(REPO, "tests", "so-cai.json"))["ma_loai"]:
            with self.subTest(ma):
                self.assertTrue(kho.ma_loai(ma), "đổi tên loại thì ghi mã cũ vào dòng Tìm theo của file mới")


class SoCai(Co):
    """scripts/build.py trên một bản chép của repo."""

    def setUp(self):
        super().setUp()
        self.r = self.p("repo")
        shutil.copytree(REPO, self.r, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.zip"))
        self.kho = os.path.join(self.r, "humanizer-tieng-viet", "references", "kho")

    def build(self, *a, ma=0):
        r = subprocess.run([sys.executable, "-B", os.path.join(self.r, "scripts", "build.py"), *a], cwd=self.d, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=300)
        ra = r.stdout.decode("utf-8")
        self.assertEqual(r.returncode, ma, ra)
        return ra

    def so(self):
        return json.loads(doc(self.r, "tests", "so-cai.json"))

    def sua(self, tep, cu, moi):
        nd = doc(self.r, tep)
        self.assertIn(cu, nd)
        with open(os.path.join(self.r, tep), "w", encoding="utf-8") as f:
            f.write(nd.replace(cu, moi, 1))

    def test_mat_mot_doan_thi_dung_lai_va_goi_ten(self):
        tep = "humanizer-tieng-viet/references/kho/bao-cao-su-co.md"
        ten, than = re.search(r"(?ms)^### (.+?)\n(.*?)(?=^### |^## )", doc(self.r, tep)).groups()
        self.sua(tep, f"### {ten}\n{than}", "")
        for co in ((), ("--kiem",)):
            ra = self.build(*co, ma=1)
            self.assertIn("MẤT", ra)
            self.assertIn(ten.split(" · ")[0], ra)
        self.build("--bo", "đoạn này trùng ý")
        self.assertIn("đoạn này trùng ý", [x["vi"] for x in self.so()["da_bo"]])
        self.build("--kiem")

    def test_mat_doan_ma_ban_gon_dang_dung_cung_goi_ten(self):
        """Bản gọn lấy đoạn mẫu từ kho. Mất hết đoạn của giọng nó cần thì vẫn phải nói mất đoạn nào, không được sập giữa chừng."""
        ma = re.findall(r"\{\{mau:([A-Z]{2}-\d\d)\}\}", doc(self.r, "humanizer-tieng-viet-gon", "mau.md"))[0]
        ten = []
        for g, _, fs in os.walk(self.kho):
            for f in fs:
                nd = doc(g, f)
                khoi = [m for m in re.finditer(r"(?ms)^### .+?\n.*?(?=^### |^## |\Z)", nd) if ma in m.group(0).split("\n")[0]] if f != "muc-luc.md" else []
                ten += [m.group(0).split("\n")[0][4:] for m in khoi]
                for m in reversed(khoi):
                    nd = nd[:m.start()] + nd[m.end():]
                self.viet(os.path.join(g, f), nd)
        self.assertTrue(ten)
        ra = self.build("--kiem", ma=1)
        self.assertNotIn("Traceback", ra)
        self.assertTrue([t for t in ten if t in ra], ra)

    def test_viet_de_len_mot_doan_cung_la_mat(self):
        tep = "humanizer-tieng-viet/references/kho/bao-cao-su-co.md"
        self.sua(tep, "02 giờ 14", "03 giờ 15")
        self.assertIn("MẤT", self.build(ma=1))

    @unittest.skipUnless(shutil.which("git"), "cần git")
    def test_lap_lai_so_tu_dau_cung_khong_giau_duoc(self):
        """Ai đó viết lại cả skill rồi lập sổ mới: lịch sử git vẫn nhớ từng có những gì."""
        git = lambda *a: subprocess.run(["git", "-C", self.r, "-c", "user.name=x", "-c", "user.email=x@x", *a], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        git("init"), git("add", "-A"), git("commit", "-m", "ban dau")
        for f in ("dich.md", "noi-y.md"):  # noi-y.md còn là nguồn của bản gọn: thiếu nó vẫn phải gọi tên, không được sập giữa chừng
            os.remove(os.path.join(self.r, "humanizer-tieng-viet", "references", f))
        os.remove(os.path.join(self.r, "tests", "so-cai.json"))
        ra = self.build(ma=1)
        self.assertIn("file references/dich.md", ra)
        self.assertIn("file references/noi-y.md", ra)
        self.assertNotIn("Traceback", ra)
        git("checkout", "--", "humanizer-tieng-viet/references")
        self.build()
        self.build("--kiem")

    def test_mat_dau_hieu_de_muc_bai_thu_deu_bao(self):
        l = json.loads(doc(self.r, "humanizer-tieng-viet/scripts/luat.json"))
        bo = l["vi"].pop(3)["ma"]
        with open(os.path.join(self.r, "humanizer-tieng-viet/scripts/luat.json"), "w", encoding="utf-8") as f:
            json.dump(l, f, ensure_ascii=False, indent=1)
        self.sua("humanizer-tieng-viet/references/che-do.md", "### 8. Đổi xưng hô\n", "")
        os.remove(os.path.join(self.r, "humanizer-tieng-viet", "references", "dich.md"))
        ra = self.build(ma=1)
        for x in (bo, "Đổi xưng hô", "dich.md"):
            self.assertIn(x, ra)

    def test_file_sinh_tu_dong_bi_sua_tay_thi_khong_de_len(self):
        tep = "humanizer-tieng-viet/references/dau-hieu-nhanh.md"
        self.sua(tep, "# Bảng dấu hiệu", "# Bảng dấu hiệu\n\nTôi sửa thẳng ở đây.")
        ra = self.build(ma=1)
        self.assertIn("dau-hieu-nhanh.md", ra)
        self.assertIn("luat.json", ra)
        self.assertIn("Tôi sửa thẳng ở đây.", doc(self.r, tep))
        self.build("--bo", "đã chép sang luat.json")
        self.assertNotIn("Tôi sửa thẳng ở đây.", doc(self.r, tep))

    def test_them_vao_kho_chung_chi_la_them_file(self):
        self.viet("bom.txt", BOM)
        cu = {os.path.join(g, f): byte(os.path.join(g, f)) for g, _, fs in os.walk(self.kho) for f in fs if f != "muc-luc.md"}
        dem = lambda: int(re.search(r"([\d.]+) đoạn mẫu", doc(self.r, "README.md")).group(1).replace(".", ""))
        n, goc = dem(), os.path.join(self.r, "humanizer-tieng-viet")
        ra = self.chay("kho.py", "them", "bom.txt", "--loai", "bao-cao-su-co", "-o", os.path.join(self.kho, "them") + os.sep, ma=2, goc=goc)
        self.assertIn("nhap_kho.py", ra)  # kho chung chỉ có một cửa vào: cửa ấy đòi nguồn, giấy phép, môi trường và kiểm từng đoạn
        for i, chu in enumerate((BOM, QUAT)):  # hai lần nhập, mỗi lần là file mới
            d = {"loai": "bao-cao-su-co", "ten": f"Ghi ca thứ {i + 1}", "giong": "KT-01", "moi_truong": "nhà máy, an toàn lao động", "nguon": "Báo cáo số 12/BC-X, 2015",
                 "dia_chi": "Báo cáo số 12/BC-X năm 2015", "giay_phep": "văn bản nhà nước", "nam": 2015, "chu": chu}
            subprocess.run([sys.executable, "-B", os.path.join(self.r, "scripts", "nhap_kho.py"), self.viet(f"me-{i}.jsonl", json.dumps(d, ensure_ascii=False))], check=True, stdout=subprocess.DEVNULL)
        for p, b in cu.items():
            self.assertEqual(byte(p), b, p)
        self.assertIn("than ướt quá", self.chay("kho.py", "bao-cao-su-co", "--ve", "than ùn ở phễu băng tải", goc=goc))
        self.build()
        self.assertEqual(dem(), n + 2)
        self.build("--kiem")
        with zipfile.ZipFile(os.path.join(self.r, "humanizer-tieng-viet.zip")) as z:  # trong gói cài: gộp mỗi loại một file, để không vượt số file cho phép
            goi = [x for x in z.namelist() if "/kho/them/" in x]
            self.assertEqual(len(goi), len(set(goi)))
            self.assertLessEqual(len(goi), len(self.so()["ma_loai"]))
            self.assertIn("ổ bi kẹt cứng", z.read("humanizer-tieng-viet/references/kho/them/bao-cao-su-co.md").decode("utf-8"))
            z.extractall(self.p("cai"))
        mo = self.chay("kho.py", "bao-cao-su-co", "--ve", "quạt tủ điều khiển kẹt ổ bi", goc=self.p("cai", "humanizer-tieng-viet"))
        self.assertIn("ổ bi kẹt cứng", mo)
        self.assertIn("Báo cáo số 12/BC-X, 2015. Môi trường: nhà máy, an toàn lao động", mo)

    def test_kho_rieng_lot_vao_goi_thi_chan(self):
        with open(os.path.join(self.r, "humanizer-tieng-viet", "kho-rieng.md"), "w", encoding="utf-8") as f:
            f.write("## bao-cao-su-co\n\n" + BOM + "\n")
        self.assertIn("kho-rieng.md", self.build(ma=1))


if __name__ == "__main__":
    unittest.main()
