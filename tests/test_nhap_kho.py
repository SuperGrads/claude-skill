"""Nhập một mẻ văn thật vào kho chung: đoạn nào cũng phải qua đủ cửa, sai một đoạn thì không ghi gì. Chạy: python3 -m unittest discover tests"""
import json
import os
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

    def nhap(self, *ds, ma=0):
        p = os.path.join(self.tam.name, "me.jsonl")
        with open(p, "w", encoding="utf-8") as f:
            f.write("".join(json.dumps(d, ensure_ascii=False) + "\n" for d in ds))
        r = subprocess.run([sys.executable, "-B", os.path.join(self.r, "scripts", "nhap_kho.py"), p], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        ra = r.stdout.decode("utf-8")
        self.assertEqual(r.returncode, ma, ra)
        return ra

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
        cu = {f: open(os.path.join(self.them, f), "rb").read() for f in self.file()}
        with open(self.tsv, "rb") as f:
            tsv = f.read()
        self.nhap(THU)
        for f, b in cu.items():
            with open(os.path.join(self.them, f), "rb") as g:
                self.assertEqual(g.read(), b)
        with open(self.tsv, "rb") as f:
            sau = f.read()
        self.assertTrue(sau.startswith(tsv))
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


if __name__ == "__main__":
    unittest.main()
