"""Nhập một mẻ văn thật vào kho chung: đoạn nào cũng phải qua đủ cửa, sai một đoạn thì không ghi gì. Chạy: python3 -m unittest discover tests"""
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOAN = {"loai": "bao-cao-su-co", "ten": "Quạt tủ điện kẹt ổ bi", "giong": "KT-01", "moi_truong": "nhà máy, an toàn lao động", "nguon": "Báo cáo 12/BC-X, tỉnh Y, 2015",
        "dia_chi": "Báo cáo 12/BC-X năm 2015 về an toàn thiết bị", "giay_phep": "văn bản nhà nước", "nam": 2015,
        "chu": "Sáng 15/4 quạt làm mát tủ điều khiển số 4 kêu to rồi dừng hẳn. Đo dòng thấy bằng không, tháo ra thì ổ bi kẹt cứng, cánh quạt bám bụi dày, "
               "thay quạt mới mất chừng hai mươi phút, nhiệt độ trong tủ trở lại 31 độ."}
THU = dict(DOAN, loai="email-noi-bo", ten="Nháp kế hoạch thay quạt", giong="DN-01", moi_truong="công nghệ thông tin", nguon="Trao đổi ở dự án Z trên GitHub, 2020; MIT", dia_chi="https://github.com/a/z/issues/1",
           giay_phep="MIT", nam=2020, chu="Mình gửi bản nháp kế hoạch thay quạt. Mình mới tính xong phần vật tư, còn nhân công thì chưa dám chốt vì tuần tới nhóm thiếu hai người. "
                                          "Bạn xem giúp nên làm vào thứ Bảy hay chờ sang đợt dừng máy cuối tháng.")


class NhapKho(unittest.TestCase):
    def setUp(self):
        self.tam = tempfile.TemporaryDirectory()
        self.addCleanup(self.tam.cleanup)
        self.r = os.path.join(self.tam.name, "repo")
        shutil.copytree(REPO, self.r, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.zip", "dist", "them", "nguon-kho.tsv"))
        self.them, self.tsv = os.path.join(self.r, "humanizer-tieng-viet", "references", "kho", "them"), os.path.join(self.r, "docs", "nguon-kho.tsv")

    def chay(self, *thams, ma=0):
        r = subprocess.run([sys.executable, "-B", os.path.join(self.r, "scripts", "nhap_kho.py"), *thams], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        ra = r.stdout.decode("utf-8")
        self.assertEqual(r.returncode, ma, ra)
        return ra

    def nhap(self, *ds, ma=0):
        p = os.path.join(self.tam.name, "me.jsonl")
        with open(p, "w", encoding="utf-8") as f:
            f.write("".join(json.dumps(d, ensure_ascii=False) + "\n" for d in ds))
        return self.chay(p, ma=ma)

    def ca_kho(self):
        """Từng byte của mọi file kho và của bảng nguồn."""
        return dict({f: pathlib.Path(self.them, f).read_bytes() for f in self.file()}, tsv=pathlib.Path(self.tsv).read_bytes())

    def file(self):
        return sorted(os.listdir(self.them)) if os.path.isdir(self.them) else []

    def test_moi_loai_mot_file_moi_va_ghi_dia_chi_nguon(self):
        self.assertIn("2 đoạn", self.nhap(DOAN, THU))
        self.assertEqual(len(self.file()), 2)
        with open(os.path.join(self.them, [x for x in self.file() if "bao-cao-su-co" in x][0]), encoding="utf-8") as f:
            nd = f.read()
        self.assertIn("### Quạt tủ điện kẹt ổ bi · KT-01 (văn thật)\n\nSáng 15/4", nd)
        self.assertIn("*Nguồn: Báo cáo 12/BC-X, tỉnh Y, 2015. Môi trường: nhà máy, an toàn lao động.*", nd)
        with open(self.tsv, encoding="utf-8") as f:
            dong = [x.split("\t") for x in f.read().splitlines()]
        self.assertEqual(len(dong), 3)
        self.assertEqual({len(x) for x in dong}, {len(dong[0])})
        self.assertIn("https://github.com/a/z/issues/1", dong[2])

    def test_nhap_lan_hai_khong_dung_file_cu(self):
        self.nhap(DOAN)
        cu = self.ca_kho()
        self.nhap(THU)
        moi = self.ca_kho()
        sau = moi["tsv"]
        self.assertEqual({f: moi[f] for f in cu if f != "tsv"}, {f: b for f, b in cu.items() if f != "tsv"})
        self.assertTrue(sau.startswith(cu["tsv"]))
        self.assertEqual([len(x.split(b"\t")) for x in sau.splitlines()], [7, 7, 7])
        self.assertIn("đã có", self.nhap(DOAN, ma=1))

    def test_sai_mot_doan_thi_khong_ghi_gi_va_noi_ro(self):
        for ten, sua, noi in (("loại lạ", {"loai": "bao-cao-la"}, "loại"), ("giọng lạ", {"giong": "KT-99"}, "giọng"), ("môi trường lạ", {"moi_truong": "sao Hỏa"}, "môi trường"),
                              ("thiếu nguồn", {"nguon": ""}, "nguồn"), ("thiếu địa chỉ", {"dia_chi": ""}, "nguồn"), ("giấy phép lạ", {"giay_phep": "CC BY-NC 4.0"}, "giấy phép"),
                              ("sau khi có ChatGPT", {"nam": 2024}, "2022"), ("tên người trong bảng nguồn", {"dia_chi": "Thông báo 1/TB về kết luận của Thứ trưởng Nguyễn Văn Toàn"}, "tên"), ("còn tên người", {"chu": DOAN["chu"] + " Anh Nguyễn Văn Toàn ký nhận."}, "tên"),
                              ("ngắn quá", {"chu": "Quạt dừng."}, "chữ"), ("trùng gần hết", {"ten": "Bản chép", "chu": DOAN["chu"].replace("31 độ", "32 độ")}, "trùng")):
            with self.subTest(ten):
                ra = self.nhap(DOAN, dict(THU, **sua) if "chu" not in sua or ten == "ngắn quá" else dict(DOAN, **dict({"ten": "Tên khác"}, **sua)), ma=1)
                self.assertIn(noi, ra)
                self.assertIn("đoạn 2", ra)
                self.assertEqual((self.file(), os.path.exists(self.tsv)), ([], False))

    def test_nhan_van_ban_cua_to_chuc_chinh_tri_xa_hoi(self):
        """Nghị định 17/2023, Điều 8: văn bản của Đảng, Mặt trận, công đoàn, đoàn thể cũng không thuộc diện bảo hộ, như văn bản nhà nước."""
        self.nhap(dict(DOAN, giay_phep="tin thời sự và văn bản của tổ chức chính trị, chính trị - xã hội, xã hội"))

    def test_tu_choi_noi_khong_co_quyen_chep(self):
        """Có nơi treo file LICENSE nhưng là của mẫu giao diện, hoặc trang ghi cấm sửa, cấm bán. Gỡ một lần rồi thì không để ai nhập lại."""
        sys.path.insert(0, os.path.join(REPO, "scripts"))
        import nhap_kho
        self.assertGreaterEqual(len(nhap_kho.KHONG_CHEP), 7)
        for noi, vi in nhap_kho.KHONG_CHEP.items():
            with self.subTest(noi):
                ra = self.nhap(dict(THU, dia_chi=f"https://{noi}/bai-viet.md"), ma=1)
                self.assertIn(noi, ra)
                self.assertIn(vi, ra)

    def test_go_doan_theo_ma(self):
        """Người viết đòi lại, hoặc hóa ra không có quyền chép: gỡ đúng đoạn ấy, mọi đoạn khác giữ nguyên từng chữ."""
        ba = dict(DOAN, ten="Bơm nước ngưng rung mạnh", chu="Ca chiều bơm nước ngưng số 2 rung mạnh, đo được 9 mm/s trong khi mọi hôm chỉ 3. Dừng bơm, mở khớp nối ra thấy đệm cao su vỡ một góc. "
                                                               "Thay đệm rồi căn lại tâm, chạy lại rung còn 2,6, theo dõi thêm hai ca chưa thấy tăng.")
        self.nhap(DOAN, ba, THU)
        truoc = self.ca_kho()
        dong = truoc["tsv"].decode("utf-8").splitlines()
        ma = {x.split("\t")[2]: x.split("\t")[0] for x in dong[1:]}
        self.assertIn("deadbeef", self.chay("--go", ma[DOAN["ten"]], "deadbeef", ma=1))
        self.assertEqual(self.ca_kho(), truoc)
        self.assertIn("build.py --bo", self.chay("--go", ma[DOAN["ten"]]))
        sau = self.ca_kho()
        self.assertEqual(sau["tsv"].decode("utf-8").splitlines(), [x for x in dong if not x.startswith(ma[DOAN["ten"]])])
        for f in self.file():
            nd = sau[f].decode("utf-8")
            if "bao-cao-su-co" in f:
                self.assertEqual(nd, truoc[f].decode("utf-8").replace("### Quạt tủ điện" + truoc[f].decode("utf-8").split("### Quạt tủ điện")[1].split("### ")[0], ""))
                self.assertIn("đệm cao su vỡ", nd)
            else:
                self.assertEqual(sau[f], truoc[f])
        self.nhap(dict(DOAN, ten="Nhập lại bản đã sửa"))
        self.chay("--go", ma[THU["ten"]])
        self.assertEqual([f for f in self.file() if "email" in f], [], "file hết đoạn thì bỏ luôn file")


if __name__ == "__main__":
    unittest.main()
