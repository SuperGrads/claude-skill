"""Kho đoạn mẫu: đủ mục, tìm đúng loại, che tên khi thêm bài riêng. Chạy: python3 -m unittest discover tests"""
import contextlib
import io
import os
import re
import sys
import tempfile
import unicodedata
import unittest
from unittest import mock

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
        self.assertIn("ĐOẠN MẪU, văn người viết", giong.lay("KT-01"))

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

    def test_che_ten_khong_dung_vao_chu_thuong(self):
        """Chữ thường bắt đầu bằng đ, ă, ơ… không phải tên riêng. Bản 4.2.0 đổi 'em đã' thành 'em [tên]'."""
        for cau in ("Em đã gửi rồi, bạn đọc giúp em ạ, anh ấy đang chờ, ông ơi.", "Chị đi trước, cô đợi ở cổng, thầy ở lại, cháu ăn cơm chưa?",
                    "Xem bản đồ, rồi so bản đầu với bản để trên bàn.", "Công ty đang tuyển người, bệnh viện đã đông, nhà máy ở xa.", "Huyện để xã tự làm, phường đã họp."):
            self.assertEqual(kho.che(cau)[0], cau)

    def test_che_ten_bo_qua_ten_chung(self):
        """Tên nước, tên châu, cơ quan chung và tên file không phải thứ cần che."""
        for cau in ("Hàng đi Thái Lan, Hà Lan và Châu Phi, còn Châu Âu thì chưa.", "Ngân hàng Nhà nước và Ngân hàng Thế giới cùng dự.",
                    "Đoàn Thanh niên phối hợp với Đoàn Kiểm tra.", "Mở bản Word hay bản PDF đều được, phiên bản Windows cũ cũng chạy.",
                    "Thủ tục lập công ty TNHH mất mấy ngày?", "Các doanh nghiệp Việt Nam đều gặp khó.", "Chào anh Em có câu hỏi về bản 2 ạ."):
            self.assertEqual(kho.che(cau)[0], cau)

    def test_che_ten_co_dau_o_chu_dau(self):
        t = kho.che("Chị Ánh và anh Ấn ở bản Ổn. Ông Đinh Văn Đông làm ở Công ty Trách nhiệm hữu hạn Ưu Đàm, học Trường Đại học Khoa học Ánh Dương.")[0]
        self.assertEqual(t, "Chị [tên] và anh [tên] ở bản [địa danh]. Ông [tên] làm ở Công ty Trách nhiệm hữu hạn [tên], học Trường Đại học [tên].")

    def test_che_ten_giu_nganh_nghe(self):
        """Che tên riêng của công ty, giữ chữ chỉ ngành: 'Công ty Xi măng X' từng ra 'Công ty [tên] măng X'."""
        for cau, ra in {"Tại Công ty Xi măng Chinfon có sự cố.": "Tại Công ty Xi măng [tên] có sự cố.", "Công ty Cao su Đồng Nai họp.": "Công ty Cao su [tên] họp.",
                        "Nhà máy Nhiệt điện Phả Lại 2 dừng máy.": "Nhà máy Nhiệt điện [tên] dừng máy.", "Công ty Điện lực Nam Định cắt điện.": "Công ty Điện lực [tên] cắt điện.",
                        "Công ty Cổ phần Cơ khí Hải Long báo giá.": "Công ty Cổ phần Cơ khí [tên] báo giá.", "Nhà máy Thủy điện đang xả lũ.": "Nhà máy Thủy điện đang xả lũ.",
                        "Tổng công ty Xi măng họp sáng nay.": "Tổng công ty Xi măng họp sáng nay.", "Mới có HTX nông nghiệp Thành Đạt trồng mía.": "Mới có HTX nông nghiệp [tên] trồng mía.",
                        "Hợp tác xã dịch vụ Hoa Mai họp, DNTN Minh Long vắng.": "Hợp tác xã dịch vụ [tên] họp, DNTN [tên] vắng.", "Các HTX nông nghiệp trong huyện đều thiếu vốn.": "Các HTX nông nghiệp trong huyện đều thiếu vốn.",
                        "Thu nhập của HTX NN và HTX Muối gắn với mùa vụ.": "Thu nhập của HTX NN và HTX Muối gắn với mùa vụ.", "Công ty CP TM DV Hoa Mai báo giá.": "Công ty CP TM DV [tên] báo giá."}.items():
            self.assertEqual(kho.che(cau)[0], ra)

    def test_che_ten_khong_cat_doi_chu_chi_nganh(self):
        """'Tổng công ty Công nghiệp…' từng ra 'Tổng công ty [tên] nghiệp…'. Các chữ dưới đây lấy từ tên đơn vị hay gặp nhất trong văn bản thật."""
        for w in ("Dầu khí", "Xăng dầu", "Công nghiệp", "Công nghệ", "Thương mại", "Sản xuất", "Xuất nhập khẩu", "Khai thác", "Khoáng sản", "Tuyển than", "Tư vấn", "Thực phẩm", "Truyền tải điện",
                  "Lọc hóa dầu", "Lọc dầu", "Thiết bị", "Vật tư", "Quản lý", "Giao thông", "Đường sắt", "Hàng không", "Đóng tàu", "Kho vận", "Cấp thoát nước", "Đô thị", "Bao bì", "Phân đạm", "Mía đường",
                  "Kinh doanh", "Bưu điện", "Bưu chính", "Truyền thông", "Kỹ thuật", "Phần mềm", "Tài chính", "Chứng khoán", "Kiểm toán", "Bất động sản", "Nông sản", "Chăn nuôi", "Giống cây trồng", "Thuốc lá",
                  "Chế tạo", "Bánh kẹo", "Nước giải khát", "May mặc", "May", "Phát điện", "Sửa chữa", "Thí nghiệm điện", "Mua bán điện", "Xử lý chất thải", "Cho thuê", "Tự động hóa", "Vật liệu xây dựng", "Cổ phần", "Trách nhiệm hữu hạn", "Liên doanh", "Quốc tế"):
            for a, b in ((w, w), (w.lower(), w.lower()), (f"Cổ phần {w}", f"Cổ phần {w}")):
                with self.subTest(a):
                    self.assertEqual(kho.che(f"Hôm qua Công ty {a} Sao Mai báo giá.")[0], f"Hôm qua Công ty {b} [tên] báo giá.")
                    self.assertEqual(kho.che(f"Tổng công ty {a} họp sáng nay.")[0], f"Tổng công ty {a} họp sáng nay.")
        for w in ("Đa khoa", "Phụ sản", "Ung bướu", "Tâm thần", "Nội tiết", "Nhi đồng", "Quân y", "Y học cổ truyền", "Phục hồi chức năng"):
            with self.subTest(w):
                self.assertEqual(kho.che(f"Bệnh viện {w} Hoa Mai thiếu máy, Bệnh viện {w} tỉnh thì đủ.")[0], f"Bệnh viện {w} [tên] thiếu máy, Bệnh viện {w} tỉnh thì đủ.")

    def test_che_ten_dung_sau_hai_nganh(self):
        """'Công ty Cổ phần Thương mại và Dịch vụ X' từng để lọt X vì vướng chữ 'và'."""
        for dau in ("Công ty Cổ phần Đầu tư và Phát triển", "Công ty TNHH Thương mại và Dịch vụ", "Công ty CP Xây dựng - Thương mại", "Công ty Đầu tư", "Công ty Tư vấn, Xây dựng & Môi trường", "HTX Dịch vụ và Thủy lợi",
                    "Công ty Phân đạm và Hóa chất", "Công ty TNHH Giáo dục và Đào tạo", "công ty đầu tư và xây dựng"):
            with self.subTest(dau):
                self.assertEqual(kho.che(f"Hồ sơ của {dau} Sao Mai còn thiếu.")[0], f"Hồ sơ của {dau} [tên] còn thiếu.")
                self.assertEqual(kho.che(f"{dau} chưa nộp hồ sơ.")[0], f"{dau} chưa nộp hồ sơ.")
        for giu in ("Ngân hàng Nông nghiệp và Phát triển Nông thôn Việt Nam cho vay.", "Ngân hàng Đầu tư và Phát triển Việt Nam lãi cao.", "Ngân hàng Nông nghiệp và Phát triển nông thôn huyện cho vay.",
                    "Các doanh nghiệp Nhà nước và Tập đoàn, Tổng công ty phải báo cáo.", "Bệnh viện Trung ương và Bệnh viện Đại học đều quá tải.", "Doanh nghiệp Tư nhân cũng được vay.", "Bệnh viện Nhi Trung ương nhận thêm ca nặng.", "Ngân hàng TMCP Công thương Việt Nam cho vay."):
            with self.subTest(giu):
                self.assertEqual(kho.che(giu), (giu, []))
        self.assertEqual(kho.che("Nhà máy điện EVNGENCO3 và Công ty ABC2 báo giá.")[0], "Nhà máy điện [tên] và Công ty [tên] báo giá.")
        self.assertEqual(kho.che("Công ty Sao Mai Chi nhánh Hà Nội và Bệnh viện Hoa Mai Trung ương cùng ký.")[0], "Công ty [tên] Chi nhánh Hà Nội và Bệnh viện [tên] Trung ương cùng ký.")

    def test_che_ten_bo_qua_ten_ai_cung_biet(self):
        for cau in ("Tổng công ty Công nghiệp Xi măng Việt Nam báo cáo.", "Tổng công ty Xây dựng Công nghiệp Việt Nam có 8 vụ.", "Vay ở Ngân hàng CSXH huyện thì lâu hơn.", "Học tập tư tưởng của Bác Hồ.",
                    "Thay mặt trẻ em Việt Nam, chúng em xin hứa.", "Lưu vực sông Hoàng Hà có người ở từ rất sớm."):
            with self.subTest(cau):
                self.assertEqual(kho.che(cau), (cau, []))
        self.assertEqual(kho.che("Bác Hồng gọi em Nam, bạn Việt, chị Hoàng Hà.")[0], "Bác [tên] gọi em [tên], bạn [tên], chị [tên].")

    def test_che_ten_khong_noi_hai_doan_van(self):
        """Đoạn trước dừng ở chữ "xã", đoạn sau mở bằng "Toàn huyện": đó không phải tên xã."""
        for t in ("Tổ thu gom rác tự quản ở xã\n\nToàn huyện có 12 tổ.", "Chuyến đi chia tay một người anh\n\nĐêm qua trời mưa.", "Nước sạch chưa đủ cho nhà máy\n\nHệ thống cũ quá."):
            self.assertEqual(kho.che(t), (t, []))
        self.assertEqual(kho.che("Chị Hoa ghi sổ.\n\nAnh Toàn ký.")[0], "Chị [tên] ghi sổ.\n\nAnh [tên] ký.")

    def test_them_giu_nguyen_tung_chu(self):
        """Mặt cười, dấu […], biểu tượng đứng riêng cũng là cách viết của người ta: cất vào kho không được rơi mất."""
        t = ("Hôm qua cả nhóm kéo nhau ra biển, trời nắng mà ai cũng quên mũ. :))) Đi được nửa đường thì xe bạn mình xịt lốp, đứng chờ vá gần một tiếng. 😂 "
             "Tới nơi thì chiều rồi. […] Thôi kệ, vẫn vui, tuần sau chắc phải đi lại cho đáng.")
        with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(io.StringIO()):
            with open(os.path.join(d, "bien.txt"), "w", encoding="utf-8") as f:
                f.write(t)
            kho.them([os.path.join(d, "bien.txt")], kho.tim("bai-dang")[0], os.path.join(d, "k.md"), giu_ca=True)
            self.assertEqual([x["chu"] for x in kho.cac_doan(kho.doc_kho(os.path.join(d, "k.md")), "bai-dang")], [t])
            y = ("1. Em nghĩ nên xem loại dữ liệu của từng cột trước khi xử lý, vì có cột nhìn là số mà thật ra là mã. 2. Phần chọn đặc trưng thì mình không được dùng thư viện, "
                 "thầy dặn trong thư rồi. 3. Câu nào làm dở thì cứ ghi là chưa xong, đừng để trống.")
            with open(os.path.join(d, "gop-y.txt"), "w", encoding="utf-8") as f:
                f.write("- " + y)  # dấu đầu dòng thì bỏ, còn số thứ tự là chữ của người viết
            kho.them([os.path.join(d, "gop-y.txt")], kho.tim("bai-dang")[0], os.path.join(d, "k2.md"), giu_ca=True)
            self.assertEqual([x["chu"] for x in kho.cac_doan(kho.doc_kho(os.path.join(d, "k2.md")), "bai-dang")], [y])

    def test_moi_truong(self):
        """Đoạn trong kho chung ghi môi trường của nó. Gõ tên môi trường thì ra đúng nơi; không nói gì thì rải đều các nơi."""
        d = kho._doan("### Ghi ca · KT-01 (văn thật)\n\nChữ ở đây.\n\n*Nguồn: Công văn 1/CV, tỉnh X, 2010. Môi trường: điện lực, năng lượng.*")[0]
        self.assertEqual((d["mt"], d["chu"]), ("điện lực, năng lượng", "Chữ ở đây."))
        self.assertEqual(kho._doan("### Của tôi, đoạn 1\n\nChữ của tôi.")[0]["mt"], "")
        noi = ["trường học", "bệnh viện, y tế", "điện lực, năng lượng", "tòa án, tư pháp"]
        ds = [{"ten": f"Đoạn {i} của {m}", "giong": [], "that": True, "chu": f"Hôm ấy chúng tôi làm xong việc thứ {i} rồi mới về.", "ghi": "", "mt": m} for m in noi for i in range(6)]
        for m in noi:
            self.assertEqual({d["mt"] for d in kho.gan_nhat(ds, m, 5)}, {m})
        self.assertEqual({d["mt"] for d in kho.gan_nhat(ds, "", 4)}, set(noi))

    def test_moi_giong_mot_doan(self):
        """Loại có nhiều giọng thì lần mở đầu cho thấy đủ các giọng; đoạn mang hai giọng không bị đưa ra hai lần."""
        ds = [{"ten": f"Đoạn {i}", "giong": g, "that": True, "chu": f"Chữ của đoạn {i}.", "ghi": "", "mt": m} for i, (g, m) in enumerate(
            [(["HC-01"], "xã, phường, thôn")] * 6 + [(["HC-06"], "trường học"), (["HC-01", "HC-09"], "trường học"), (["KT-01"], "điện lực, năng lượng")])]
        ra = kho.gan_nhat(ds, "", 4, ["HC-01", "HC-06", "HC-09"])
        self.assertEqual(len({d["ten"] for d in ra}), 4)
        self.assertEqual({g for d in ra for g in d["giong"]}, {"HC-01", "HC-06", "HC-09"})
        self.assertEqual([d["ten"] for d in kho.gan_nhat(ds, "", 9, ["HC-01"])], [d["ten"] for d in ds] if len(ds) <= 9 else [])
        self.assertIn("KT-01", {g for d in kho.gan_nhat(ds, "", 8, []) for g in d["giong"]})

    def test_ten_goi_thuong_ngay_cua_tung_noi(self):
        """Người dùng gõ "nhà máy nhiệt điện", "trạm y tế xã" chứ không gõ "điện lực, năng lượng"."""
        goi = {
            "trường học": "trường tiểu học, trường cấp 2, trường THCS, trường THPT, trường mầm non, phòng giáo dục, sở giáo dục",
            "đại học, nghiên cứu": "trường đại học, trường cao đẳng, viện nghiên cứu, phòng thí nghiệm, giảng đường",
            "bệnh viện, y tế": "trạm y tế, trạm y tế xã, phòng khám, trung tâm y tế, nhà thuốc, sở y tế",
            "điện lực, năng lượng": "nhà máy điện, nhà máy nhiệt điện, nhiệt điện, nhà máy thủy điện, trạm biến áp, công ty điện lực, EVN, điện gió",
            "nhà máy, an toàn lao động": "xưởng cơ khí, phân xưởng, xí nghiệp, khu công nghiệp, nhà máy xi măng, mỏ than, nhà xưởng",
            "xây dựng, nhà đất": "công trường, công trường xây dựng, chung cư, bất động sản, ban quản lý dự án",
            "giao thông, vận tải": "bến xe, sân bay, cảng biển, đường sắt, hãng tàu",
            "nông nghiệp, nông thôn": "hợp tác xã, trang trại, trại chăn nuôi, khuyến nông, HTX",
            "môi trường, thiên tai": "bãi rác, trạm xử lý nước thải, phòng chống thiên tai, đài khí tượng",
            "thuế, hải quan": "cục thuế, chi cục thuế, cửa khẩu, cơ quan thuế",
            "ngân hàng, tài chính": "quỹ tín dụng, phòng kế toán, công ty chứng khoán, kho bạc",
            "doanh nghiệp, thương mại": "công ty, văn phòng công ty, cửa hàng, siêu thị, doanh nghiệp",
            "lao động, bảo hiểm": "bảo hiểm xã hội, BHXH, trung tâm việc làm, xuất khẩu lao động",
            "tòa án, tư pháp": "viện kiểm sát, văn phòng luật sư, phòng công chứng, thi hành án",
            "công an, quân đội, chữa cháy": "đồn công an, công an phường, đơn vị bộ đội, doanh trại, đội cứu hỏa, PCCC",
            "chi bộ, Đảng": "đảng ủy, cấp ủy, huyện ủy, tỉnh ủy",
            "công đoàn, đoàn thể": "đoàn thanh niên, hội phụ nữ, hội nông dân, hội cựu chiến binh, mặt trận tổ quốc",
            "xã, phường, thôn": "ủy ban xã, UBND xã, UBND phường, tổ dân phố, khu phố, xã Bình An, phường 5",
            "cơ quan nhà nước": "UBND tỉnh, UBND huyện, ủy ban tỉnh, cơ quan hành chính",
            "báo chí, xuất bản": "tòa soạn, nhà xuất bản, đài phát thanh, đài truyền hình, tòa báo",
            "văn hóa, du lịch, thể thao": "khách sạn, khu du lịch, bảo tàng, nhà văn hóa, sân vận động",
            "công nghệ thông tin": "công ty phần mềm, dự án phần mềm, GitHub, phòng IT, nhóm lập trình",
            "cộng đồng mạng": "Facebook, diễn đàn, nhóm Facebook, mạng xã hội",
            "gia đình, đời sống": "ở nhà, đám cưới, đám tang, họ hàng",
            "văn học": "truyện ngắn, tiểu thuyết, tản văn",
        }
        self.assertEqual(list(goi), kho.MOI_TRUONG)
        for noi, cac in goi.items():
            for ten in cac.split(", "):
                with self.subTest(ten):
                    self.assertEqual(kho.moi_truong(ten), noi)
        for viec in ("xây dựng kế hoạch năm học", "môi trường làm việc độc hại", "xã hội hóa giáo dục", "văn hóa doanh nghiệp", "bơm nước ngưng rung mạnh", "nợ lương công nhân ba tháng"):
            with self.subTest(viec):
                self.assertIsNone(kho.moi_truong(viec))

    def test_ten_rieng_di_kem_van_la_ten_noi(self):
        """"nhà máy nhiệt điện Sông Đá" vẫn chỉ là tên một nơi; thêm chuyện đã xảy ra thì mới tính là kể việc."""
        for hoi, noi, cho in (("nhà máy nhiệt điện Sông Đá", "điện lực, năng lượng", "đúng"), ("trường THCS Hoa Mai", "trường học", "đúng"), ("Ủy ban nhân dân xã Bình An", "xã, phường, thôn", "đúng"),
                              ("bệnh viện huyện Bình An", "bệnh viện, y tế", "đúng"), ("công ty cổ phần Sao Mai", "doanh nghiệp, thương mại", "đúng"), ("trạm biến áp 110kV Bình An 2", "điện lực, năng lượng", "đúng"),
                              ("nhà máy điện, rò nước ống áp lực", "điện lực, năng lượng", "đầu"), ("công ty nợ lương công nhân", "doanh nghiệp, thương mại", "đầu"),
                              ("máy biến áp ở trạm điện bị sét đánh", "điện lực, năng lượng", "giữa"), ("cháy tủ điện ở nhà máy", "nhà máy, an toàn lao động", "giữa"), ("quạt kêu to rồi dừng", None, ""),
                              (unicodedata.normalize("NFD", "nhà máy nhiệt điện Sông Đá"), "điện lực, năng lượng", "đúng"), ("THCS Hoa Mai", "trường học", "đúng")):
            with self.subTest(hoi):
                self.assertEqual(kho.tim_noi(hoi), (noi, cho))

    def test_go_ca_noi_ca_viec(self):
        """Gõ "nhà máy nhiệt điện Sông Đá" thì đoạn của ngành điện phải đứng đầu, gõ thêm việc thì đoạn đúng việc ấy đứng đầu."""
        ds = [d for m in kho.doc_kho(kho.THEM) if m["ma"] == "bao-cao-su-co" for d in kho._doan(m["chu"])]
        ra = kho.gan_nhat(ds, "nhà máy nhiệt điện Sông Đá", 5)
        self.assertEqual([d["mt"] for d in ra], ["điện lực, năng lượng"] * 5)
        self.assertIn("ống áp lực", kho.gan_nhat([d for m in kho.doc_kho(kho.THEM) if m["ma"] == "bien-ban" for d in kho._doan(m["chu"])], "nhà máy điện, rò nước ống áp lực", 1)[0]["chu"])
        chu = chay("báo cáo thực tập", "--ve", "nhà máy nhiệt điện")[1]
        self.assertIn('chưa có đoạn nào ở "điện lực, năng lượng"', chu)

    def test_kho_rieng_cung_ghi_duoc_moi_truong(self):
        """Bài của người dùng ghi được nơi nó ra đời, để sau tìm theo nơi."""
        with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(io.StringIO()):
            for ten, mt in (("tram.txt", "điện lực, năng lượng"), ("lop.txt", "trường học")):
                with open(os.path.join(d, ten), "w", encoding="utf-8") as f:
                    f.write(f"Sáng nay tôi ghi lại việc ở {ten}: máy chạy được chừng nửa tiếng thì dừng, hỏi ra mới biết ca trước đã báo mà quên ghi vào sổ, nên tôi ghi bù rồi gọi người sang xem lại cho chắc.")
                kho.them([os.path.join(d, ten)], kho.tim("bao-cao-su-co")[0], os.path.join(d, "k.md"), giu_ca=True, mt=mt)
            ds = kho.cac_doan(kho.doc_kho(os.path.join(d, "k.md")), "bao-cao-su-co")
            self.assertEqual([x["mt"] for x in ds], ["điện lực, năng lượng", "trường học"])
            self.assertIn("tram.txt", kho.gan_nhat(ds, "điện lực", 1)[0]["chu"])

    def test_moi_truong_khong_duoc_go_tuy_y(self):
        self.assertEqual(kho.moi_truong("điện lực"), "điện lực, năng lượng")
        self.assertEqual(kho.moi_truong("benh vien"), "bệnh viện, y tế")
        self.assertEqual(kho.moi_truong("chi bộ, Đảng"), "chi bộ, Đảng")
        self.assertIsNone(kho.moi_truong("sao Hỏa"))

    def test_giong_cho_xem_van_that(self):
        """Mở một giọng thì thấy cả đoạn văn thật cùng giọng trong references/kho/them."""
        muc = [{"ten": "bao-cao-su-co", "ma": "bao-cao-su-co", "chu": "### Quạt gió số 9 · KT-01 (văn thật)\n\nTôi ra xem thì quạt gió số 9 kêu lạch cạch.\n\n*Nguồn: Báo cáo 1/BC, 2010. Môi trường: điện lực, năng lượng.*"}]
        with mock.patch.object(kho, "doc_kho", lambda p: muc if p == kho.THEM else []):
            ra = giong.lay("KT-01")
        self.assertIn("quạt gió số 9 kêu lạch cạch", ra)
        self.assertIn("ĐOẠN MẪU", ra)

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


class ChiBatChuocVanThat(unittest.TestCase):
    """Đoạn mẫu do AI soạn vẫn nằm trong kho, nhưng không đưa ra cho AI học giọng nữa."""
    def test_mo_loai_nao_cung_chi_thay_van_that(self):
        for x in kho.cac_loai():
            with self.subTest(x["ma"]):
                ra = chay(x["ma"])[1]
                self.assertEqual([d["ten"] for d in x["doan"] if not d["that"] and d["chu"][:60] in ra], [])
                self.assertIn("(văn thật)", ra)

    def test_can_xem_bo_cuc_thi_van_mo_duoc(self):
        x = next(x for x in kho.cac_loai() if x["ma"] == "bao-cao-su-co")
        ra = chay("bao-cao-su-co", "--mau-ai")[1]
        self.assertTrue(all(d["chu"][:60] in ra for d in x["doan"]))

    def test_mo_giong(self):
        import giong
        for ma in giong.danh_sach():
            that = [d for d in kho.theo_giong(ma)[1] if d["that"]]
            ra = giong.lay(ma)
            with self.subTest(ma):
                if that:
                    self.assertEqual([d["ten"] for d in kho.theo_giong(ma)[1] if not d["that"] and d["chu"][:60] in ra], [])


if __name__ == "__main__":
    unittest.main()
