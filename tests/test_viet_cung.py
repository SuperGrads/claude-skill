"""Chế độ Viết cùng: bài ra phải còn là chữ của người dùng. Chạy: python3 -m unittest discover tests"""
import os
import subprocess
import sys
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(REPO, "humanizer-tieng-viet", "scripts")
sys.dont_write_bytecode = True
sys.path[:0] = [os.path.join(REPO, "scripts"), S]
import kho
import so_sanh

THO = ("sáng nay dậy nhìn chart thấy nó thủng đáy cũ rồi, mà ngại short vì bật lại nhanh quá. mình nghĩ cứ chờ nó hồi lên vùng cũ xem có đóng dưới không. "
       "hôm qua mình cũng đuổi một lệnh xong dính, nên nay thôi. ai đang giữ long thì nhớ để ý vùng đó nhé")
XEP = ("Sáng nay dậy nhìn chart thấy nó thủng đáy cũ rồi, mà ngại short vì bật lại nhanh quá. Hôm qua mình cũng đuổi một lệnh xong dính, nên nay thôi. "
       "Mình nghĩ cứ chờ nó hồi lên vùng cũ xem có đóng dưới không. Ai đang giữ long thì nhớ để ý vùng đó nhé.")
VIET_LAI = ("Giá vừa phá vỡ hỗ trợ trong phiên sáng, tuy nhiên lực hồi phục khá mạnh khiến vị thế bán trở nên rủi ro. Chiến lược hợp lý là kiên nhẫn đợi nhịp hồi về kháng cự. "
            "Nhà đầu tư nắm giữ vị thế mua cần theo dõi sát khu vực này để quản trị rủi ro.")


class VietCung(unittest.TestCase):
    def test_dao_thu_tu_va_sua_chinh_ta_van_la_chu_nguoi_dung(self):
        self.assertGreaterEqual(so_sanh.chu_nguoi_dung(THO, XEP)["giu"], 95)
        self.assertGreaterEqual(so_sanh.chu_nguoi_dung("toi qua may bom ngung, minh ra xem thi dut day dai", "Tối qua máy bơm ngừng, mình ra xem thì đứt dây đai.")["giu"], 95)

    def test_viet_lai_thi_lo(self):
        r = so_sanh.chu_nguoi_dung(THO, VIET_LAI)
        self.assertLess(r["giu"], 40)
        self.assertEqual(len(r["cau"]), 3)

    def test_moi_doan_van_that_giu_nguyen_thi_du_100(self):
        ds = [d for m in kho.doc_kho(kho.THEM) for d in kho._doan(m["chu"])]
        self.assertGreater(len(ds), 1500)
        self.assertEqual([d["ten"] for d in ds if so_sanh.chu_nguoi_dung(d["chu"], d["chu"])["giu"] < 100], [])

    def test_lenh(self):
        with tempfile.TemporaryDirectory() as d:
            p = [os.path.join(d, x) for x in ("tho.txt", "xep.txt", "lai.txt")]
            for q, t in zip(p, (THO, XEP, VIET_LAI)):
                with open(q, "w", encoding="utf-8") as f:
                    f.write(t)
            chay = lambda b: subprocess.run([sys.executable, os.path.join(S, "so_sanh.py"), p[0], b, "--viet-cung"], stdout=subprocess.PIPE, encoding="utf-8", env=dict(os.environ, PYTHONIOENCODING="utf-8"))
            tot, hong = chay(p[1]), chay(p[2])
            self.assertEqual(tot.returncode, 0, tot.stdout)
            self.assertEqual(hong.returncode, 1)
            self.assertIn("CHỮ CỦA NGƯỜI DÙNG", hong.stdout)


if __name__ == "__main__":
    unittest.main()
