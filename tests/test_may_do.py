"""Máy dò gắn trong skill: chấm mọi đoạn của kho, và mỗi bản mới không được lộ hơn bản cũ. Chạy: python3 -m unittest discover tests"""
import json
import os
import subprocess
import sys
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(REPO, "humanizer-tieng-viet", "scripts")
sys.dont_write_bytecode = True
sys.path[:0] = [os.path.join(REPO, "scripts"), S]
import day_bot
import may_do


class MayDo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.nguoi, cls.may = day_bot.du_lieu()
        cls.cheo = day_bot.cham_cheo(cls.nguoi, cls.may)

    def test_moi_doan_cua_kho(self):
        """Chấm chéo: đoạn nào cũng do con bot chưa thấy loại văn bản ấy chấm."""
        self.assertGreaterEqual(len(self.nguoi), 1700)
        nham = sum(d > self.cheo["nguong"] for d in self.cheo["nguoi"]) / len(self.nguoi)
        bat = [d > self.cheo["nguong"] for x, d in zip(self.may, self.cheo["may"]) if x["ban"] == "4.4.0"]
        self.assertLessEqual(nham, .051, f"báo nhầm {nham:.1%} trên {len(self.nguoi)} đoạn người viết")
        self.assertGreaterEqual(sum(bat) / len(bat), .75, f"chỉ bắt {sum(bat)}/{len(bat)} đoạn AI viết")

    def test_ban_moi_khong_lo_hon_ban_cu(self):
        ty_le = day_bot.theo_ban(self.may, self.cheo)
        ban = sorted(ty_le, key=lambda b: [int(x) for x in b.split(".")])
        self.assertGreaterEqual(len(ban), 2)
        self.assertLess(ty_le[ban[-1]][0] / ty_le[ban[-1]][1], ty_le[ban[-2]][0] / ty_le[ban[-2]][1], ty_le)

    def test_file_trong_so_khop_voi_kho(self):
        with open(os.path.join(S, "may_do.json"), encoding="utf-8") as f:
            self.assertEqual(json.load(f)["da_hoc"], day_bot.dau_van(self.nguoi, self.may), "kho hoặc van-skill.json đã đổi, chạy lại python3 scripts/day_bot.py")

    def test_khong_day_lai_ma_quen_van_ngoai_kho(self):
        r = subprocess.run([sys.executable, os.path.join(REPO, "scripts", "day_bot.py")], stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8", env=dict(os.environ, PYTHONIOENCODING="utf-8"))
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("lay_c4.py", r.stderr)

    def test_van_ngoai_kho_khong_nam_trong_repo(self):
        la = [f for g, _, fs in os.walk(REPO) if ".git" not in g.split(os.sep) for f in fs if f.endswith(".jsonl") and ("c4" in f or f.startswith("ai"))]
        self.assertEqual(la, [])

    def test_cham_mot_bai(self):
        ai, nguoi = max(self.may, key=lambda x: len(x["t"])), [x for x in self.nguoi if len(x["t"].split()) > 120]
        r = may_do.cham(ai["t"])
        self.assertTrue(r["bao"])
        self.assertTrue(1 <= len(r["cau"]) <= 5)
        self.assertTrue(all(c in " ".join(ai["t"].split()) for c in r["cau"]))
        self.assertLessEqual(sum(may_do.cham(x["t"])["bao"] for x in nguoi) / len(nguoi), .08)

    def test_tieng_anh(self):
        """Văn người viết tiếng Anh trong kho: bot tiếng Anh chưa học đoạn nào."""
        import kho
        x = next(x for x in kho.cac_loai() if x["ma"] == "tieng-anh-mau")
        r = [may_do.cham(d["chu"]) for d in x["doan"] + kho.cac_doan(kho.doc_kho(kho.THEM), x["ma"], tach=False) if d["that"]]
        r = [z for z in r if z]
        self.assertGreaterEqual(len(r), 50)
        self.assertTrue(all(z["anh"] for z in r))
        self.assertLessEqual(sum(z["bao"] for z in r) / len(r), .08)
        # Trả lời kiểu chatbot. Tóm tắt khoa học thì không đem thử ở đây: bot vẫn bỏ lọt phần lớn, ghi trong so-lieu-doi-chieu.md.
        ai = ("Regular maintenance isn't just about fixing what breaks; it's about preventing problems before they start. By checking your equipment on a consistent schedule, you can identify small issues early, "
              "reduce downtime, and extend the life of your system. It's also important to keep clear records, as this helps your team track patterns and make informed decisions. Whether you're managing a small "
              "workshop or a large facility, these habits can make a significant difference. Ultimately, the goal is to create a culture where safety, reliability, and efficiency go hand in hand. If you'd like, "
              "I can help you create a simple checklist that fits your specific needs.")
        self.assertTrue(may_do.cham(ai)["bao"])

    def test_van_ai_thuong(self):
        """Văn chatbot trả lời thẳng, chưa qua skill, là một giọng khác: bot thứ hai bắt."""
        ai = ("Việc ứng dụng công nghệ vào quản lý lớp học không chỉ giúp giáo viên tiết kiệm thời gian mà còn tạo ra môi trường học tập tích cực cho học sinh. Bằng cách sử dụng các công cụ số, "
              "giáo viên có thể theo dõi tiến độ của từng em, từ đó điều chỉnh phương pháp giảng dạy sao cho phù hợp. Ngoài ra, việc phản hồi kịp thời sẽ giúp học sinh nhận ra điểm mạnh và điểm yếu của mình, "
              "đồng thời khuyến khích các em chủ động hơn trong học tập. Tuy nhiên, để đạt được hiệu quả tối ưu, nhà trường cần có kế hoạch triển khai cụ thể và đào tạo đội ngũ giáo viên một cách bài bản.")
        r = may_do.cham(ai)
        self.assertEqual((r["bao"], r["kieu"]), (True, ["thường"]))
        self.assertTrue(r["cau"])

    def test_hai_bot_tieng_viet_cong_lai_van_it_bao_nham(self):
        r = [z for z in (may_do.cham(x["t"]) for x in self.nguoi) if z]
        self.assertGreaterEqual(len(r), 1400)
        self.assertLessEqual(sum(z["bao"] for z in r) / len(r), .05)
        self.assertTrue(all(bool(z["kieu"]) == z["bao"] and set(z["kieu"]) <= {"skill", "thường"} for z in r))

    def test_bai_ngan_thi_khong_cham(self):
        self.assertIsNone(may_do.cham("Mai các con mang áo mưa nhé."))
        self.assertIsNone(may_do.cham("See you on Monday."))

    def test_chay_lenh(self):
        p = os.path.join(REPO, "humanizer-tieng-viet", "references", "vi-du-mau.md")
        r = subprocess.run([sys.executable, os.path.join(S, "may_do.py"), p], stdout=subprocess.PIPE, encoding="utf-8", env=dict(os.environ, PYTHONIOENCODING="utf-8"))
        self.assertIn(r.returncode, (0, 1))
        self.assertIn("không phải GPTZero", r.stdout)


if __name__ == "__main__":
    unittest.main()
