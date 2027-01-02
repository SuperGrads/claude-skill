"""Bài thử cho soat.py, so_sanh.py, ho_so.py, giong.py. Chạy: python3 -m unittest discover tests"""
import json, os, re, subprocess, sys, tempfile, unittest
GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "humanizer-tieng-viet")
S = os.path.join(GOC, "scripts")
sys.path.insert(0, S)
import soat, so_sanh, ho_so, giong, kho

AI = """Trong bối cảnh xã hội hiện đại ngày nay, việc đọc sách đóng vai trò vô cùng quan trọng. Đọc sách không chỉ giúp chúng ta mở mang kiến thức mà còn bồi dưỡng tâm hồn. Bên cạnh đó, đọc sách còn rèn luyện tư duy, khả năng tập trung và trí tưởng tượng. Tóm lại, mỗi chúng ta hãy hình thành thói quen đọc sách mỗi ngày."""
NGUOI = """Sáng nay xe hỏng giữa đường liên xã, dắt bộ gần cây số mới tới tiệm. Ông thợ bảo bugi đen sì, thay cái mới 50 nghìn. Đến trường muộn mất tiết một."""
CONG_VAN = """Giao Sở Nội vụ chủ trì, phối hợp với các sở, ngành, Ủy ban nhân dân các xã, phường và các cơ quan, đơn vị có liên quan tổ chức kiểm kê tài liệu lưu trữ giấy thuộc phạm vi quản lý (hoàn thành trong tháng 9/2027); theo dõi, đôn đốc, tổng hợp kết quả thực hiện, góp phần nâng cao hiệu quả công tác lưu trữ, báo cáo Ủy ban nhân dân tỉnh trước ngày 15/12 hằng năm./."""


def ma(t, **k):
    return {x["ma"] for x in soat.soat(t, **k)["dau_hieu"]}


def ghi_file(p, t):
    with open(p, "w", encoding="utf-8") as f:
        f.write(t)


class DauHieu(unittest.TestCase):
    def test_bai_ai(self):
        self.assertLessEqual({"A1", "A7", "A8", "C1"}, ma(AI))

    def test_bai_nguoi_sach(self):
        self.assertEqual(ma(NGUOI), set())

    def test_cong_van_that_khong_bi_bat(self):
        self.assertEqual(ma(CONG_VAN, giong="HC-01"), set())

    def test_dau_hieu_moi(self):
        self.assertIn("K7", ma("Hội thảo diễn ra vào ngày 12 tháng 3 tại Hà Nội."))
        self.assertIn("K2", ma("Nhà trường có vai trò lớn trong việc giảm rác thải."))
        self.assertIn("K8", ma("Phần mềm cho phép giáo viên chấm bài trên máy."))

    def test_trich_dan_so_trong_van_hoc_thuat(self):
        t = "Về thời gian đọc ở nhà, [4] và [9] cho cùng kết quả, riêng [7] thì khác."
        for g in ("CN-05", "GD-09", "EN-06"):
            self.assertEqual(soat.soat(t, giong=g)["chan"], [], g)
        self.assertTrue(soat.soat(t, giong="DS-01")["chan"])  # bài đăng mà còn [4] là chép sót từ công cụ
        self.assertTrue(soat.soat(t + " Kết quả này đã rõ【3†source】.", giong="CN-05")["chan"])

    def test_dau_vet_ky_thuat(self):
        t = "Chắc chắn rồi! Kính gửi [Tên người nhận], **trân trọng** cảm ơn. Nếu bạn muốn, mình có thể viết thêm bản ngắn."
        self.assertLessEqual({"H1", "H2", "H4", "E1"}, ma(t))
        self.assertNotIn("H2", ma("**Mục tiêu** của bài.", md=True))
        self.assertNotIn("H1", ma("Họp lúc [cần bổ sung: giờ]."))

    def test_cap_huyen_chi_bat_khi_van_ban_moi(self):
        self.assertIn("H7", ma("UBND huyện yêu cầu nộp báo cáo trước ngày 20/12/2026."))
        self.assertNotIn("H7", ma("Năm 2019, UBND huyện đã nghiệm thu công trình."))

    def test_khong_dem_trung(self):
        r = soat.soat("Đó là yếu tố then chốt đóng vai trò quan trọng.")
        o = sorted((n["dau"], n["cuoi"]) for x in r["dau_hieu"] for n in x["cho"])
        self.assertTrue(all(a[1] <= b[0] for a, b in zip(o, o[1:])), o)

    def test_tieng_anh(self):
        t = "In today's fast-paced world, AI is not just a tool, but a game-changer. It boosts output, highlighting the importance of teamwork. We need to discuss about it."
        r = soat.soat(t)
        self.assertEqual(r["ngon_ngu"], "en")
        self.assertLessEqual({"EN1", "EN4", "EN6"}, {x["ma"] for x in r["dau_hieu"]})
        self.assertEqual([x["sai"] for x in r["loi_nguoi_viet"]], ["discuss about"])

    def test_tieng_anh_doi_lap_qua_hai_cau(self):
        """Vế "không phải" ở câu này, vế "mà là" ở câu sau: một lần là chuyện thường, lặp lại mới là khuôn."""
        mot = "The plan is not a promise. It's a list of things we want to try before summer, and some of them will fail. "
        hai = "You're not lazy because you rest. You're lazy because you avoid the hard part. We sold it not because it was weak. Because we were tired of it. "
        ma = lambda t: [x["ma"] for x in soat.soat(t)["lech"]]
        self.assertNotIn("EN17", ma(mot + "We met on Monday and talked about the budget for two hours."))
        self.assertIn("EN17", ma(mot + hai))

    def test_file_rong(self):
        self.assertEqual(soat.soat("")["dau_hieu"], [])
        self.assertEqual(soat.soat("...\n!!!")["lech"], [])


class KhongBaoNham(unittest.TestCase):
    """Chỗ người viết thật bị báo nhầm, tìm thấy khi chạy bộ soát trên cả kho văn thật. Mỗi mã có câu người viết phải được để yên và câu AI vẫn phải bị bắt."""
    NGUOI = [
        ("H3", None, "Người nộp thuế khai sai chỉ tiêu [22] thuế giá trị gia tăng còn được khấu trừ kỳ trước."),
        ("H3", "KT-07", "Tên file nằm ở sys.argv[0], còn c[1] = a ^ msg[1] thì tính sau."),
        ("H4", "KT-07", "Shift_JIS vẫn là một phần của cuộc sống. Hy vọng bài viết giúp ích cho các bạn trong công việc."),
        ("H4", "DN-05", "Nếu bạn cần tài liệu mình sẽ gửi cho bạn nhé."),
        ("H4", "DN-01", "Bạn có muốn mình ghi ra mấy chỗ hay lỗi không?"),
        ("H5", "GD-09", "Em hỏi là lúc anh tạo dữ liệu huấn luyện thì mình dùng thư viện nào ạ?"),
        ("H5", "GD-09", "BERT là một mô hình ngôn ngữ do Google đưa ra năm 2018."),
        ("H5", "HC-03", "Tỉnh đã số hóa xong dữ liệu đến năm 2020, phần còn lại làm tiếp trong quý 3."),
        ("H6", "DS-06", "Sau đó là màn giới thiệu bản thân （自己紹介）, nhiều người bảo đây là phần quan trọng."),
        ("H6", "CN-05", "Chữ 生 nghĩa là sinh sống, sinh đẻ."),
        ("A1", "CN-05", "Tỷ lệ thấp còi ở nhóm chứng không những không giảm mà còn tăng 0,9%."),
        ("A1", "DS-07", "Thất vọng không phải là nó không đẹp mà là do mình tưởng tượng quá mức."),
        ("A8", "GD-09", "Sóng không bao giờ đổi quá 6 cấp. Như vậy khi dự báo trước 12 giờ cần phải dùng biên độ 6 cấp."),
        ("A8", "KT-07", "Lời khuyên là đừng làm như vậy, hãy bỏ ngay ý tưởng ấy."),
        ("C4", "KT-08", "Khi phát hiện cháy thì ngọn lửa đã bùng lên dữ dội."),
        ("C4", "HC-03", "Xe khách phải lắp thiết bị giám sát hành trình trước ngày 01/7."),
        ("C4", "GD-02", "Học sinh quan sát bức tranh trong SGK rồi kể lại."),
        ("C4", "KT-07", "Loại switch này có hành trình phím ngắn, lực ấn nhẹ."),
        ("C4", "KT-04", "Đặt dây sát cạnh trên của các viên gạch rồi mới trát mạch vữa."),
        ("C4", "HC-03", "Vỏ cây không chịu nổi nhiệt độ cao từ ngọn lửa táp trực tiếp vào thân."),
        ("C8", "GD-08", "Giám khảo không được ghi, ký, đánh dấu hiệu trên bài thi."),
        ("C10", "CN-05", "Trái lại, Card và Krueger chỉ ra rằng tăng lương tối thiểu không làm mất việc."),
        ("E1", "KT-07", "Các bạn có câu hỏi hay thắc mắc thì để lại ở dưới."),
        ("EN13", "EN-01", "The fix is in the last commit. Please let me know if it still fails on your side. I hope this helps."),
        ("EN13", "EN-02", "I think a great question for us would be how long the old service has to stay up."),
    ]
    MAY = [
        ("H3", "HC-03", "Tỷ lệ này tăng 12% so với năm trước [3]."), ("H4", "HC-10", "Nếu bạn muốn, mình có thể viết lại ngắn hơn."), ("H4", "HC-10", "Bạn có muốn mình soạn thêm bản cho phụ huynh không?"),
        ("H4", None, "Hy vọng thông tin trên hữu ích cho bạn."), ("H5", None, "Là một mô hình ngôn ngữ, tôi không có ý kiến riêng."), ("H5", None, "Theo dữ liệu huấn luyện của tôi, giá là 5 triệu."),
        ("H5", None, "Kiến thức của tôi chỉ cập nhật đến tháng 6/2024."), ("H6", None, "Nhà trường cần 提高 hiệu quả dạy học trong năm nay."),
        ("A1", None, "Đọc sách không chỉ mở mang kiến thức mà còn nuôi dưỡng tâm hồn."), ("A1", None, "Thành công không phải là đích đến mà là hành trình."), ("A8", None, "Tóm lại, mỗi chúng ta cần phải giữ gìn môi trường."),
        ("A8", None, "Như vậy, mỗi học sinh cần phải đọc sách mỗi ngày."), ("C4", None, "Thầy cô là người thắp lên ngọn lửa đam mê trong mỗi học trò."), ("C4", None, "Hành trình chinh phục tri thức còn dài."),
        ("C4", None, "Kỷ luật là chìa khóa mở cánh cửa thành công."), ("C4", None, "Những viên gạch đầu tiên xây nên nền móng tri thức."), ("C5", None, "Hy vọng bài viết hữu ích với bạn."), ("C8", None, "Trường khánh thành thư viện, đánh dấu lần đầu tiên học sinh có chỗ đọc."), ("C10", None, "Nhiều nghiên cứu chỉ ra rằng ngủ sớm tốt cho sức khỏe."),
        ("E1", None, "Câu hỏi hay! Máy bơm cần thay bi."), ("EN13", None, "Great question! The pump needs a new bearing."), ("EN13", "EN-02", "The report covers the second quarter. Let me know if you'd like me to adjust the tone."),
    ]

    def test_cau_nguoi_viet_duoc_de_yen(self):
        for m, g, t in self.NGUOI:
            with self.subTest(m, cau=t):
                self.assertNotIn(m, ma(t, giong=g))

    def test_cau_ai_van_bi_bat(self):
        for m, g, t in self.MAY:
            with self.subTest(m, cau=t):
                self.assertIn(m, ma(t, giong=g))


class NhipVaKhuon(unittest.TestCase):
    DEU = "\n\n".join("Nhà trường tổ chức buổi họp vào sáng thứ hai hằng tuần. Giáo viên trình bày kết quả giảng dạy của từng lớp học. "
                      "Tổ trưởng ghi lại ý kiến góp ý của các thành viên. Hiệu trưởng kết luận những nội dung cần thực hiện ngay." for _ in range(2))

    def test_nhip_deu(self):
        self.assertIn("B3", {x["ma"] for x in soat.soat(self.DEU)["lech"]})

    def test_cau_nhan_mo_doan(self):
        t = "\n".join(f"{a} Phần còn lại của đoạn này nói rõ hơn một chút về chuyện đã xảy ra ở tổ mình hôm qua, có cả lý do." for a in ("Tin thì tốt.", "Giá thì chưa.", "Nên mình chờ."))
        self.assertIn("I13", {x["ma"] for x in soat.soat(t)["lech"]})

    def test_khong_nhat_quan(self):
        r = soat.soat("Học sinh rèn kĩ năng đọc. Giáo viên chú ý kỹ năng viết. Bố mẹ mua muỗng cho con.")["nhat_quan"]
        self.assertTrue(any("kĩ" in x for x in r) and any("miền" in x for x in r), r)

    TRADE = ("Lúc 9 giờ tối qua, $ABC trượt về 3,182 USD, sau đó khép phiên H4 tại 3,274 USD, khối lượng đạt 4,9 triệu USD, cao hơn phiên liền trước 38 phần trăm. "
             "Đến đầu giờ chiều, mức giao dịch là 3,291 USD, giảm 1,7 phần trăm so với hôm kia, còn $XYZ neo ở 812 USD, giảm 0,9 phần trăm.\n\n"
             "Tin vĩ mô chưa ủng hộ bên mua. Lạm phát tháng trước ở mức 4,2 phần trăm, lãi suất đứng yên 5,5 phần trăm, riêng quỹ ETF bị rút 37 triệu USD trong hai ngày.\n\n"
             "Ở phái sinh, funding âm 0,012 phần trăm, hợp đồng mở tụt còn 58,3 triệu USD, số tài khoản long gấp 1,8 lần short. Đường MA50 nằm tại 3,245 USD.\n\n"
             "Kế hoạch là đợi H4 khép trên 3,310 USD rồi vào 3,315 USD, cắt lỗ 3,238 USD, mục tiêu 3,470 USD, mỗi lệnh chịu lỗ 1 phần trăm vốn. Thủng 3,180 USD thì bỏ kèo.\n\n"
             "Anh em thường để lệnh như vậy chịu lỗ tới đâu?")

    def test_bai_trade_don_so_va_du_khung(self):
        x = " | ".join(x["ma"] + " " + x["mo_ta"] for x in soat.soat(self.TRADE, giong="DS-10")["lech"])
        self.assertIn("I11 DỒN SỐ LIỆU", x)
        self.assertIn("I11 LẶP ĐƠN VỊ", x)
        self.assertIn("I12 ĐỦ BỘ KHUNG", x)
        self.assertEqual(len(soat.DON_VI.findall("hợp đồng mở 71 triệu usd, lãi 5 triệu đồng, cộng đồng")), 2)

    def test_ket_bang_cau_hoi_chon_a_hay_b(self):
        co = lambda t, g="DS-10": any("CHỌN A HAY B" in x["mo_ta"] for x in soat.soat(t, giong=g)["lech"])
        self.assertTrue(co("Thị trường còn yếu nên mình đứng yên. Theo bạn thì nên đợi giá hồi rồi vào hay mua rải từ bây giờ?\n\nDYOR"))
        self.assertFalse(co("Thị trường còn yếu nên mình đứng yên. Có ai mua ở vùng 3,05 không, giờ còn giữ hay không?"))
        self.assertFalse(co("Lớp mình nên học buổi sáng hay buổi chiều?", "DS-01"))

    def test_nem_khau_ngu_qua_day(self):
        co = lambda t, g="DS-01": [x["mo_ta"] for x in soat.soat(t, giong=g)["lech"] if "KHẨU NGỮ DÀY" in x["mo_ta"]]
        day = ("Hôm ấy mưa to mà mình quên áo mưa, thế rồi đứng mãi ở hiên rồi mới gọi cho vợ, mà vợ thì đang bận nấu cơm chứ có rảnh đâu. Mấy đứa nhỏ thì cứ hỏi bố đâu rồi, mà mẹ nó thì bảo đợi tí. "
               "Rồi tạnh thì mình chạy xe về luôn, về tới nhà thì cơm canh nguội hẳn rồi, mà cả nhà vẫn ngồi đợi đấy. Thế mà mình lại cáu, cáu xong rồi thì thấy mình dở hẳn, mà xin lỗi thì ngại, thôi thì rửa bát vậy.")
        self.assertTrue(co(day))
        self.assertIn("mà", co(day)[0])
        self.assertTrue(co(day + "\n\n" + day, "CN-04"))  # bài báo còn ít hơn nữa
        doan = kho.theo_giong("DS-01")[1][0]["chu"]
        self.assertEqual(co(doan), [])
        self.assertLess(soat.mat_do_khau_ngu(doan)[0], 45)  # đoạn mẫu phải ở mức thường gặp, người dùng sẽ viết theo nó

    def test_cau_dau_de_hieu_lam(self):
        co = lambda t, ma, g="DS-01": [x["mo_ta"] for x in soat.soat(t, giong=g)["lech"] if x["ma"] == ma]
        hong = 'Từ hôm qua Facebook chửi thầy Trần Văn B vì thầy bảo bắt học thuộc là "ngu", trong khi buổi nói chuyện dài bốn phút.'
        ro = "Từ hôm qua nhiều phụ huynh trên Facebook trách thầy Trần Văn B vì thầy không ủng hộ học thuộc, nhưng bản ghi được chia sẻ thiếu mất phần đầu."
        self.assertIn("chửi, ngu", co(hong, "E5")[0])
        self.assertIn("facebook chửi", co(hong, "I8")[0].lower())
        self.assertEqual(co(ro, "E5") + co(ro, "I8"), [])
        xa = ro + " " + NGUOI + " " + NGUOI + ' Còn nói "ngu" thì quá lời.'
        self.assertEqual(co(xa, "E5"), [])  # chữ nặng nằm xa hai dòng đầu
        for t in ("Hôm qua mình đăng Facebook khen quán phở đầu ngõ, sáng nay cô chủ cho thêm quả trứng.", "Trên mạng xã hội chê nhiều nhưng mình ăn thấy được."):
            self.assertEqual(co(t, "I8"), [], t)

    def test_luon_dua_rieng_hai_dong_dau_ra_doc(self):
        r = soat.soat(NGUOI, giong="DS-01")
        self.assertTrue(r["mo_dau"].startswith("Sáng nay xe hỏng giữa đường liên xã"))
        self.assertLessEqual(len(r["mo_dau"].split()), 35)
        self.assertTrue(soat.soat(CONG_VAN, giong="HC-01")["mo_dau"].startswith("Giao Sở Nội vụ chủ trì"))  # mọi loại bài

    def test_chan_truoc_khi_tra_bai_o_moi_loai_van_ban(self):
        chan = lambda t, g=None: soat.soat(t, giong=g)["chan"]
        hong = "Tổ kiểm tra ghi nhận bộ phận này làm việc ngu dốt, để Facebook chửi suốt tuần qua. Đề nghị chấn chỉnh trước ngày 15/3."
        for g in ("DS-01", "GD-02", "GD-07", "HC-02", "DG-02", "DN-06", "KT-09", "CN-04", "CN-05", None):
            self.assertEqual(len(chan(hong, g)), 2, (g, chan(hong, g)))
        for t in ("Hôm qua Facebook chê món bún của quán.", "Trong tuần qua TikTok ném đá quán này.", "Đúng là một lũ óc chó.", "Câm mồm đi cho người ta nhờ."):
            self.assertTrue(chan(t, "DN-06"), t)
        self.assertTrue(chan("Kính gửi **quý phụ huynh**, tuần sau lớp nghỉ thứ Năm.", "GD-07"))
        for t, g in ((NGUOI, "DS-01"), (CONG_VAN, "HC-01"), ("Truyện Ngu Công dời núi kể một ông già quyết đào núi, cả nhà theo ông.", "GD-01"),
                     ("Nhà Hồ đặt quốc hiệu là Đại Ngu, nghĩa là niềm vui lớn.", "GD-01"), ("Mở truyện, Chí Phèo vừa đi vừa chửi, chửi trời, chửi đời, chửi cả làng Vũ Đại.", "CN-05"),
                     ('Có em kể bị bạn gọi là "đồ ngu", tôi đã gặp riêng hai em trong giờ ra chơi.', "GD-07"), ("Dư luận phẫn nộ trước vụ việc, cơ quan chức năng đã vào cuộc.", "CN-04"),
                     ("Mặt dày 5 mm, bề mặt dày lên sau khi sơn; tặng mỗi khách một gói hạt óc chó.", "KT-09"), ("Hôm qua mình đăng Facebook khen quán phở.", "DS-01"),
                     ("Bà con gieo vãi xong trước rằm, mắt đứa nhỏ láo liên nhìn đàn cò.", "DS-07")):
            self.assertEqual(chan(t, g), [], t)
        self.assertTrue(any("chửi" in x for x in chan(NGUOI + " " + NGUOI + " Ai chửi thì chửi, chửi chán rồi thôi.", "DS-01")))  # lặp nhiều lần dù ở xa câu đầu

    def test_lap_tu_dem_trong_mot_doan(self):
        co = lambda t: [x["mo_ta"] for x in soat.soat(t, giong="DS-01")["lech"] if "LẶP TỪ ĐỆM" in x["mo_ta"]]
        ba = "Ông đem hẳn một cái thang ra sân, dựng hẳn vào tường rồi leo lên sửa. Bà đứng dưới giữ, bảo thôi thuê thợ cho lành, ông không nghe. Chiều ông mua hẳn hai cuộn dây mới về thay."
        self.assertIn("hẳn", co(ba)[0])
        self.assertEqual(co(ba.replace("dựng hẳn", "dựng")), [])
        self.assertEqual(co(ba.replace(". Bà", ".\n\nBà")), [])  # tính theo từng đoạn

    def test_bai_thuong_khong_bi_bao_don_so(self):
        t = "Hôm trước mình nói ABC về 22 mới có người mua, đúng là quét 21,8 rồi bật. Nhưng nhịp hồi này mình không tin, vol lẹt đẹt quá. " * 5
        self.assertFalse({"I11", "I12"} & {x["ma"] for x in soat.soat(t, giong="DS-10")["lech"]})

    def test_dau_bang_khong_phai_tieu_de_viet_hoa(self):
        d3 = lambda t: [x for x in soat.soat(t, giong="DS-01", md=True)["lech"] if x["ma"] == "D3"]
        self.assertEqual(d3("| Muốn | Nói |\n|---|---|\n| sửa bài | viết lại cho tự nhiên |\n"), [])
        self.assertTrue(d3("Lợi Ích Của Việc Đọc Sách\n\nĐọc sách thì biết thêm chuyện."))

    def test_quy_khong_phai_cach_bo_dau_cu(self):
        self.assertEqual(soat.nhat_quan("Các quỹ ETF hút ròng, quý này mình khóa rủi ro."), [])
        self.assertTrue(soat.nhat_quan("Họp ở nhà văn hoá thôn, cạnh trường văn hóa."))

    def test_bai_truoc_cung_khung(self):
        self.assertTrue(soat.so_bai_truoc(self.DEU, [self.DEU]))


class KhoaNghia(unittest.TestCase):
    def loai(self, a, b):
        return {x["loai"] for x in so_sanh.khoa_nghia(a, b) if x["nang"]}

    def test_mat_loi_cam_ten_bat_buoc(self):
        a = "Không được đóng điện khi chưa tháo tiếp địa. Chỉ trưởng ca mới có quyền cho phép ông Lê Văn C vào tủ. Mọi trường hợp phải báo trước 30 phút."
        b = "Trưởng ca có quyền cho phép ông Lê Văn D vào tủ, còn đóng điện thì được làm khi đã báo trước 30 phút. Nên tháo tiếp địa trước."
        self.assertLessEqual({"lời cấm", "bắt buộc", "giới hạn", "tên", "tên thêm"}, self.loai(a, b))

    def test_so_viet_khac_ma_bang_nhau(self):
        for a, b in (("Giá 24,30, dừng lỗ 23,60.", "Giá 24,3, SL 23,6."), ("Họp lúc 7h30.", "Họp lúc 7 giờ 30."), ("Có 2 quạt hỏng.", "Có hai quạt hỏng."),
                     ("Có 02 quạt hỏng, ngày 05/3.", "Có 2 quạt hỏng, ngày 5/3."), ("Cấp 1.248 giấy.", "Cấp 1248 giấy."),
                     ("Tiền xăng 480.000 đồng, xe 1.200.000 đồng.", "Tiền xăng 480 nghìn, xe 1,2 triệu."), ("Giá 51.700 USD.", "Giá quanh 51k7."), ("Lãi 480 nghìn.", "Lãi 480k."),
                     ("Thu 0,8 triệu USD.", "Thu 800.000 đô."), ("Tăng 3 tỷ đồng.", "Tăng 3 tỉ đồng."), ("Độ ẩm 70-80% là hợp.", "Độ ẩm từ 70 đến 80% là hợp."),
                     ("Mất 2 giờ, nặng 30 g.", "Mất 2 tiếng, nặng 30 gam."), ("Trên khung 4 giờ giá hồi.", "Trên H4 giá hồi."), ("Từ ngày 1 tháng 1.", "Từ 1/1.")):
            self.assertEqual(self.loai(a, b), set(), (a, b))

    def test_so_tieng_anh(self):
        self.assertEqual(self.loai("It grouped 4,000 alarms into 12 causes.", "It boiled 4000 alarms down to 12 causes."), set())

    def test_so_thu_tu_va_cho_trong_khong_tinh(self):
        self.assertEqual(self.loai("Rà soát hồ sơ rồi gửi kết quả.", "1. Rà soát hồ sơ.\n2. Gửi kết quả trước [cần bổ sung: ngày 20/12]."), set())

    def test_bao_dung_cach_viet_cua_nguoi_dung(self):
        x = [x["mo_ta"] for x in so_sanh.khoa_nghia("Lương 480 nghìn, thưởng 1.500.000 đồng.", "Lương đã trả.")]
        self.assertTrue(any("480 nghìn" in m and "1.500.000" in m for m in x), x)

    def test_so_tu_them(self):
        self.assertIn("số thêm", self.loai("Hợp đồng hết hạn ngày 31/12.", "Hợp đồng hết hạn ngày 31/12, trình ký trước 25/12."))

    def test_ma_thiet_bi(self):
        self.assertIn("mã", self.loai("Cắt máy cắt 471-76 rồi kiểm tra cell A3.", "Cắt máy cắt 471-67 rồi kiểm tra cell A3."))

    def test_khong_chi_khong_phai_loi_cam(self):
        self.assertEqual(self.loai("Đọc sách không chỉ mở mang kiến thức mà còn bồi dưỡng tâm hồn.", "Đọc sách mở mang kiến thức và bồi dưỡng tâm hồn."), set())

    def test_khong_phai_va_ten_ngay_khong_tinh(self):
        self.assertEqual(self.loai("Xe điện không phải thay dầu.", "Xe điện khỏi thay dầu."), set())
        self.assertEqual(self.loai("thứ 4 máy nén nhảy quá tải", "Thứ Tư máy nén nhảy quá tải. Chủ Nhật nghỉ."), set())
        self.assertIn("bắt buộc", self.loai("Người vào tủ phải đeo găng.", "Người vào tủ nên đeo găng."))
        self.assertEqual(self.loai("Chỉ báo MA50 đang ở 3,245.", "MA50 đang ở 3,245."), set())
        self.assertEqual(self.loai("Quạt hỏng có phải lần đầu đâu.", "Quạt hỏng mấy lần rồi."), set())
        self.assertIn("bắt buộc", self.loai("Phòng này có quạt phải bảo dưỡng hằng tháng.", "Phòng này có quạt, bảo dưỡng hằng tháng."))
        self.assertIn("giới hạn", self.loai("Có sự cố thì chỉ báo cho trưởng ca.", "Có sự cố thì báo cho trưởng ca."))

    def test_muc_doi(self):
        a = "Quạt làm mát hỏng nên biến tần quá nhiệt. Tổ đã thay quạt mới trong ca chiều."
        self.assertGreater(so_sanh.muc_doi(a, a)["y_nguyen"], 99)
        self.assertLess(so_sanh.muc_doi(a, "Ca chiều qua anh em thay quạt cho biến tần, vì quạt cũ hỏng làm máy nóng quá.")["khung"], 45)


    def test_cau_co_loi_cam_giu_nguyen_khong_bi_tinh_la_chua_sua(self):
        a = "Đọc sách rất có ích. Mỗi lớp phải chuẩn bị một gian sách, không được dùng sách photocopy. Nhà trường kêu gọi các em tích cực tham gia."
        b = "Lớp nào cũng tham gia Ngày hội đọc sách. Mỗi lớp phải chuẩn bị một gian sách, không được dùng sách photocopy."
        self.assertEqual(so_sanh.muc_doi(a, b)["giu"], [])
        self.assertEqual(so_sanh.muc_doi(a, b)["y_nguyen"], 0)
        self.assertLess(so_sanh.muc_doi(a, b)["khung_tu_do"], 30)
        self.assertFalse(so_sanh.chua_du_sau(so_sanh.muc_doi(a, b)))

    def test_bai_dai_chi_thay_tu_thi_chua_du_sau(self):
        a = ("Phần mềm mới giúp giáo viên chấm bài nhanh hơn trước. Các tổ chuyên môn đã dùng thử trong học kỳ này. Kết quả bước đầu khá tốt và ổn định. "
             "Một số thầy cô lớn tuổi còn lúng túng khi đăng nhập. Nhà trường sẽ mở lớp hướng dẫn vào cuối tuần sau. ") * 2
        self.assertTrue(so_sanh.chua_du_sau(so_sanh.muc_doi(a, a.replace("khá tốt", "tương đối tốt").replace("lúng túng", "bỡ ngỡ"))))


class HoSo(unittest.TestCase):
    MAU = ["Mình dạy kĩ năng đọc cho lớp 6, mà lớp này thì hay nói chuyện riêng lắm. Hôm qua mình cho tụi nhỏ đọc to, đứa nào cũng thích, chỉ có hai bạn ngồi cuối là không chịu mở sách. Thôi thì mai tính tiếp...",
           "Tuần rồi mình chấm bài, thấy nhiều em viết được mà không dám viết dài. Mình hỏi thì mấy em bảo sợ sai chính tả... Vậy là mình cho viết nháp trước, sai thì sửa, viết xong mới chép vào vở, nên bài dài hơn hẳn."]

    def test_lap_va_doc_lai(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "ho-so-giong.md")
            ghi_file(p, ho_so.viet(ho_so.lap(self.MAU)))
            h = ho_so.doc_ho_so(p)
            self.assertEqual(h["xung"], "mình")
            self.assertEqual(h["chinh_ta"].get("kĩ/kỹ"), "kĩ")

    def test_so_voi_ho_so(self):
        h = ho_so.lap(self.MAU)
        x = " ".join(ho_so.so(h, "Tôi rèn kỹ năng đọc cho học sinh! Học sinh rất hứng thú! Giáo viên cần quan tâm hơn! Kết quả sẽ tốt hơn! Phụ huynh cũng vui mừng!"))
        self.assertIn("kĩ", x)
        self.assertIn("chấm than", x)
        self.assertIn("tôi", x)


class Giong(unittest.TestCase):
    def test_moi_ma_deu_mo_duoc(self):
        ds = giong.danh_sach()
        self.assertGreaterEqual(len(ds), 79)
        for m in ds:
            self.assertIn(m, giong.lay(m), m)

    def test_kem_vi_du_va_file_doc_them(self):
        x = giong.lay("GD-01")
        self.assertIn("Ai cũng có lúc làm sai", x)
        self.assertIn("van-su-pham.md", x)
        self.assertIn("bai-dang-mxh.md", giong.lay("DS-10"))
        self.assertNotIn("VÍ DỤ SỬA", giong.lay("HC-07"))

    def test_ma_sai(self):
        with self.assertRaises(KeyError):
            giong.lay("XX-99")


class DongLenh(unittest.TestCase):
    def chay(self, *a, **k):
        return subprocess.run([sys.executable, "-B", *a], capture_output=True, encoding="utf-8", **k)

    def test_cua_so_lenh_windows_khong_in_duoc_chu_viet(self):
        moi = dict(os.environ, PYTHONIOENCODING="cp1252")
        for a in (["giong.py"], ["soat.py"], ["ho_so.py"], ["word.py"], ["so_sanh.py"]):
            r = self.chay(os.path.join(S, a[0]), env=moi)
            self.assertNotIn("Traceback", r.stderr, a)

    def test_chay_duoc_va_bao_loi_ro(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "a.txt")
            ghi_file(p, AI)
            r = self.chay(os.path.join(S, "soat.py"), p)
            self.assertIn("A1", r.stdout)
            self.assertEqual(r.returncode, 1)
            j = json.loads(self.chay(os.path.join(S, "soat.py"), p, "--json").stdout)
            self.assertIn("dau_hieu", j)
            r = self.chay(os.path.join(S, "soat.py"), os.path.join(d, "khong-co.txt"))
            self.assertEqual(r.returncode, 2)
            self.assertNotIn("Traceback", r.stderr + r.stdout)


class MucSan(unittest.TestCase):
    """Thiếu chữ thường cũng là dấu hiệu, như thừa từ sáo."""
    TRON = "Giá mở cửa giảm nhẹ rồi hồi, mình ngồi xem thêm một phiên nữa. Bên bán còn mạnh nên mình chưa vào lệnh, chờ giá quay lại vùng cũ. "
    DU = "Giá mở cửa giảm nhẹ và hồi lại, mình ngồi xem thêm các phiên sau. Bên bán còn mạnh nên mình chưa vào những lệnh mới, chờ giá của tuần trước. "

    def ma(self, t, giong="DS-10"):
        return [x["ma"] for x in soat.soat(t, giong)["lech"]]

    def test_bao_khi_thieu(self):
        self.assertIn("K9", self.ma(self.TRON * 10))
        self.assertNotIn("K9", self.ma(self.DU * 10))

    def test_bai_ngan_khong_bao(self):
        self.assertNotIn("K9", self.ma(self.TRON * 3))

    def test_tat_rieng_cua_skill(self):
        t = self.DU * 10
        self.assertNotIn("K10", self.ma(t))
        self.assertIn("K10", self.ma(t + "Lúc 4 giờ 23 phút có tin. Đến 6 giờ 15 phút giá thủng. Từ 0 giờ 40 phút đã có lệnh chuyển. "))
        self.assertIn("K10", self.ma(t.replace("mình", "lúc này mình")))


if __name__ == "__main__":
    unittest.main()
