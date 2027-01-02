"""Kiểm từng đoạn trong kho, từng file, từng mục trong sổ. Không lấy một đoạn làm đại diện cho cả kho.

Thêm đoạn mới thì các bài thử dưới đây tự chạy luôn trên đoạn ấy, không phải viết thêm gì.
Chạy: python3 -m unittest discover tests
"""
import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from collections import Counter

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
sys.path[:0] = [os.path.join(REPO, "scripts"), os.path.join(REPO, "humanizer-tieng-viet", "scripts")]
import build
import giong
import kho
import nhap_kho
import soat

LOAI, THEM = kho.cac_loai(), build.doan_them()
MOI_DOAN = [(x["ma"], d) for x in LOAI for d in x["doan"] + THEM[x["ma"]]]  # cả kho chung
DOAN_THEM = [(ma, d) for ma, ds in THEM.items() for d in ds]                # phần nhập thêm vào references/kho/them
VAN_THAT = [(ma, d) for ma, d in MOI_DOAN if d["that"]]
khoa = lambda d: (d["ten"], d["chu"], d["ghi"])


class TungDoan(unittest.TestCase):
    def moi(self, ds, viec):
        """Chạy viec trên từng đoạn, gom hết đoạn sai rồi mới báo, để biết sai bao nhiêu chứ không dừng ở đoạn đầu."""
        sai = [f"{ma}: {d['ten']}: {x}" for ma, d in ds for x in viec(ma, d)]
        self.assertEqual(sai, [], f"{len(sai)} chỗ sai trên {len(ds)} đoạn")

    def test_kho_du_lon_va_trai_rong(self):
        self.assertGreaterEqual(len(VAN_THAT), 1805)  # bản 4.6.0; kho chỉ dày thêm, mỗi lần thêm thì nâng số này lên
        self.assertEqual([ma for ma, ds in THEM.items() if not ds], [], "loại nào cũng phải có văn thật")
        noi = Counter(d["mt"] for _, d in DOAN_THEM)
        self.assertEqual([m for m in kho.MOI_TRUONG if noi[m] < 15], [], "môi trường nào cũng phải có từ 15 đoạn")

    def test_dung_dang(self):
        def viec(ma, d):
            if not re.fullmatch(r"[^·\n]+ · [A-Z]{2}-\d\d \(văn thật\)", d["ten"]):
                yield "tên đoạn sai dạng"
            if set(d["giong"]) - set(giong.danh_sach()):
                yield "giọng lạ"
            if d["mt"] not in kho.MOI_TRUONG or not re.fullmatch(r"\*Nguồn: \S.+\. Môi trường: [^.*]+\.\*", d["ghi"]):
                yield "dòng nguồn hoặc môi trường sai dạng"
            if not 40 <= len(d["chu"].split()) <= kho.DAI:
                yield f"dài {len(d['chu'].split())} chữ"
            rac = re.search(r"\*\*|(?m:^)(?:#|\|)|</?[a-z]+>|\ufffd|[\u200b-\u200f]|  | [,;](?: |$)", d["chu"])
            if rac:
                yield f"còn rác {rac.group(0)!r}"
        self.moi(DOAN_THEM, viec)

    def test_da_che_ten_va_so_lien_lac(self):
        self.moi([x for x in DOAN_THEM if x[1]["mt"] != "văn học"], lambda ma, d: kho.che(d["ten"] + "\n\n" + d["chu"])[1])

    def test_khong_hai_doan_nao_giong_nhau(self):
        da, sai = nhap_kho.SoTrung(), []
        for ma, d in MOI_DOAN:
            trung = da.tim(d["chu"])
            if trung:
                sai.append(f"{ma}: {d['ten']} trùng với {trung}")
            da.nho(d["chu"], f"{ma}: {d['ten']}")
        self.assertEqual(sai, [])

    def test_bo_soat_khong_bat_oan_nguoi_viet(self):
        """Văn người viết thì không được chặn, và không được tới mức bị coi là AI viết (từ 3 dấu hiệu)."""
        def viec(ma, d):
            r = soat.soat(re.sub(r"\[[^\]\n]+\]", "X", d["chu"]), giong=(d["giong"] or [None])[0])  # chỗ [tên] là do mình che, không phải chỗ bỏ trống
            yield from r["chan"]
            nang = [h["ma"] for h in r["dau_hieu"] if h["muc"] in ("kt", "manh", "vua")]
            if len(nang) >= 3:
                yield f"bị coi là AI: {nang}"
        self.moi(VAN_THAT, viec)

    def test_dang_viet_ve_gi_thi_ra_dung_doan_ay(self):
        """Lấy 25 chữ đầu của chính đoạn đó làm bài đang viết: nó phải đứng đầu trong loại của mình."""
        ds = {x["ma"]: x["doan"] + THEM[x["ma"]] for x in LOAI}
        self.moi(MOI_DOAN, lambda ma, d: () if kho.gan_nhat(ds[ma], " ".join(d["chu"].split()[:25]), 1)[0] is d else ["gõ chữ của nó mà không ra nó"])

    def test_go_ten_moi_truong_thi_ra_dung_noi(self):
        sai = []
        for ma, ds in THEM.items():
            for m, n in Counter(d["mt"] for d in ds).items():
                ra = kho.gan_nhat(ds, m, min(n, kho.IN_CHUNG))
                if len(ds) > kho.IN_CHUNG and {d["mt"] for d in ra} != {m}:
                    sai.append(f"{ma}, gõ \"{m}\" ra {sorted({d['mt'] for d in ra})}")
        self.assertEqual(sai, [])

    def test_bang_nguon_du_tung_doan(self):
        with open(nhap_kho.BANG, encoding="utf-8") as f:
            cot, *dong = [x.split("\t") for x in f.read().splitlines()]
        self.assertEqual(cot, nhap_kho.COT)
        self.assertEqual({len(x) for x in dong}, {len(cot)})
        self.assertEqual(sorted(x[0] for x in dong), sorted(nhap_kho.ma(d["chu"]) for _, d in DOAN_THEM))
        bang = {x[0]: dict(zip(cot, x)) for x in dong}

        def viec(ma, d):
            b = bang[nhap_kho.ma(d["chu"])]
            if (b["loại"], b["tên đoạn"], b["môi trường"]) != (ma, d["ten"].split(" · ")[0], d["mt"]):
                yield "bảng nguồn ghi khác kho"
            if b["giấy phép"] not in nhap_kho.GIAY_PHEP or not b["nguồn đầy đủ"].strip() or not 1900 < int(b["năm"]) <= nhap_kho.NAM_CUOI:
                yield f"nguồn không dùng được: {b}"
            yield from (f"bảng nguồn còn tên người: {x}" for x in nhap_kho.ten_nguoi(b["nguồn đầy đủ"]))
            yield from (f"không được chép từ {noi}: {vi}" for noi, vi in nhap_kho.KHONG_CHEP.items() if noi in b["nguồn đầy đủ"])
        self.moi(DOAN_THEM, viec)


class TungLoai(unittest.TestCase):
    def test_doan_dung_giong_cua_loai_dua_ra_truoc(self):
        """Mở "bản kiểm điểm" từng ra chuyện thẻ bảo hiểm, giám định tư pháp: đúng kho mà sai giọng. Còn đoạn đúng giọng thì phải đưa ra trước, mở chung hay mở theo nơi cũng vậy."""
        for x in LOAI:
            hop = lambda ds: sum(bool(set(d["giong"]) & set(x["giong"])) for d in ds)
            for ve in ("", *{d["mt"] for d in THEM[x["ma"]]}):
                ds = [d for d in THEM[x["ma"]] if not ve or d["mt"] == ve]
                ra = io.StringIO()
                with self.subTest(x["ma"], ve=ve), contextlib.redirect_stdout(ra):
                    kho.mo(x, [], ve, 0)
                    in_ra = [d for d in ds if f"### {d['ten']}\n\n{d['chu']}" in ra.getvalue().split("ĐOẠN THÊM CỦA KHO CHUNG")[1]]
                    self.assertEqual(hop(in_ra), min(len(in_ra), hop(ds)), [d["ten"] for d in in_ra])
                    if not ve:  # loại gom nhiều giọng (công văn, thông báo, giấy mời…) thì mỗi giọng một đoạn, không để một giọng chiếm hết
                        co = [g for g in x["giong"] if any(g in d["giong"] for d in ds)]
                        self.assertGreaterEqual(len({g for d in in_ra for g in d["giong"]} & set(co)), min(len(in_ra), len(co)), [d["ten"] for d in in_ra])

    def test_mo_loai_nao_cung_thay_du_doan(self):
        for x in LOAI:
            with self.subTest(x["ma"]):
                ra = io.StringIO()
                with contextlib.redirect_stdout(ra):
                    kho.mo(x, [], "", 10 ** 6, mau_ai=True)
                self.assertEqual([d["ten"] for d in x["doan"] + THEM[x["ma"]] if any(c not in ra.getvalue() for c in [d["chu"], *d["ghi"].split("\n")])], [])

    def test_loai_chua_co_noi_ay_thi_noi_that(self):
        """Gõ một nơi mà loại này chưa có đoạn nào: nói rõ là chưa có và chỉ sang loại có, không lặng lẽ đưa đoạn ở nơi khác."""
        noi = {m: {ma for ma, ds in THEM.items() if any(d["mt"] == m for d in ds)} for m in kho.MOI_TRUONG}
        for x in LOAI:
            for m in kho.MOI_TRUONG:
                with self.subTest(x["ma"], moi_truong=m):
                    ra = io.StringIO()
                    with contextlib.redirect_stdout(ra):
                        kho.mo(x, [], m, 0)
                    ra = ra.getvalue()
                    self.assertEqual(f"chưa có đoạn nào ở \"{m}\"" in ra, x["ma"] not in noi[m])
                    if x["ma"] not in noi[m]:
                        self.assertTrue([ma for ma in noi[m] if ma in ra.split("chưa có đoạn nào ở")[1].split("\n")[0]])

    def test_mo_thuong_van_gon(self):
        for x in LOAI:
            for ve in ("", *{d["mt"] for d in THEM[x["ma"]]}):
                with self.subTest(x["ma"], ve=ve):
                    ra = io.StringIO()
                    with contextlib.redirect_stdout(ra):
                        kho.mo(x, [], ve, 0)
                    self.assertLess(len(ra.getvalue().encode()), 20000)

    def test_cat_tung_doan_vao_kho_rieng_roi_gop(self):
        """Mỗi đoạn thành một bài người dùng gửi: thêm vào kho riêng, gửi lại lần nữa, rồi gộp hai kho. Không đoạn nào được mất hay nhân đôi."""
        for x in LOAI:
            ds = [d for d in x["doan"] + THEM[x["ma"]] if "\n" not in d["chu"] and 35 <= len(d["chu"].split()) <= kho.DAI]
            can = sorted(kho.che(d["chu"])[0] for d in ds)
            with self.subTest(x["ma"], so_doan=len(ds)), tempfile.TemporaryDirectory() as g, contextlib.redirect_stdout(io.StringIO()):
                p = []
                for i, d in enumerate(ds):
                    p.append(os.path.join(g, f"bai-{i}.txt"))
                    with open(p[-1], "w", encoding="utf-8") as f:
                        f.write(d["chu"])
                co = lambda f: sorted(d["chu"] for d in kho.cac_doan(kho.doc_kho(os.path.join(g, f)), x["ma"], tach=False))
                kho.them(p, x, os.path.join(g, "mot.md"), giu_ca=True)
                self.assertEqual(co("mot.md"), can)
                kho.them(p, x, os.path.join(g, "mot.md"), giu_ca=True)
                self.assertEqual(co("mot.md"), can)
                kho.them(p[::2], x, os.path.join(g, "hai.md"), giu_ca=True)
                kho.gop([os.path.join(g, "hai.md"), os.path.join(g, "mot.md")], os.path.join(g, "chung.md"))
                self.assertEqual(co("chung.md"), can)


class MucLuc(unittest.TestCase):
    def test_bang_moi_truong_dem_dung_tung_noi(self):
        """Mục lục nói nơi nào có bao nhiêu đoạn văn thật, nằm ở loại nào: AI không chạy được mã thì tra ở đây."""
        with open(os.path.join(build.REF, "kho", "muc-luc.md"), encoding="utf-8") as f:
            nd = f.read()
        noi = {}
        for ma, d in DOAN_THEM:
            noi.setdefault(d["mt"], Counter())[ma] += 1
        for m, c in noi.items():
            with self.subTest(m):
                dong = re.search(rf"(?m)^\| {re.escape(m)} \| (\d+) \| (.+) \|$", nd)
                self.assertTrue(dong, "chưa có trong bảng")
                self.assertEqual(int(dong.group(1)), sum(c.values()))
                self.assertEqual(dict(re.findall(r"`([\w-]+)` (\d+)", dong.group(2))), {ma: str(n) for ma, n in c.most_common(6)})

    def test_so_dem_viet_theo_loi_viet(self):
        self.assertEqual((build.viet_so(149), build.viet_so(1619)), ("149", "1.619"))
        with open(os.path.join(REPO, "README.md"), encoding="utf-8") as f:
            nd = f.read()
        for x in (f"{build.viet_so(len(MOI_DOAN))} đoạn mẫu", f"{build.viet_so(len(VAN_THAT))} đoạn văn thật"):
            self.assertIn(x, nd)


class HuongDanCai(unittest.TestCase):
    def test_do_dai_ghi_trong_huong_dan_dung_voi_file(self):
        """Hướng dẫn ghi "khoảng 29.000 chữ" mà file đã dài gấp rưỡi thì người dùng chọn nhầm bản."""
        for f in sorted(os.listdir(os.path.join(REPO, "docs", "cai-dat"))):
            with open(os.path.join(REPO, "docs", "cai-dat", f), encoding="utf-8") as g:
                for ten, n in re.findall(r"dist/([\w.-]+\.md)\)[^|\n]*\| khoảng ([\d.]+) chữ", g.read()):
                    with self.subTest(f, file=ten):
                        with open(os.path.join(REPO, "dist", ten), encoding="utf-8") as h:
                            that = len(h.read().split())
                        self.assertLess(abs(int(n.replace(".", "")) - that), .12 * that, f"thực tế {that}")


class BanChep(unittest.TestCase):
    """Những bài thử phải động vào file: làm trên một bản chép của repo."""

    def setUp(self):
        self.tam = tempfile.TemporaryDirectory()
        self.addCleanup(self.tam.cleanup)
        self.r = os.path.join(self.tam.name, "repo")
        shutil.copytree(REPO, self.r, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.zip"))

    def chay(self, *a):
        r = subprocess.run([sys.executable, "-B", *a], cwd=self.tam.name, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        return r.returncode, r.stdout.decode("utf-8")


class GoiCai(BanChep):
    def test_goi_nao_cung_du_tung_doan(self):
        ma, ra = self.chay(os.path.join(self.r, "scripts", "build.py"))
        self.assertEqual(ma, 0, ra)
        can = Counter(khoa(d) for _, d in MOI_DOAN)
        for goi, goc in (("humanizer-tieng-viet.zip", "humanizer-tieng-viet"), ("dist/humanizer-tieng-viet-perplexity.zip", "")):
            with self.subTest(goi), zipfile.ZipFile(os.path.join(self.r, goi)) as z:
                ten = z.namelist()
                self.assertEqual(len(ten), len(set(ten)))
                if "perplexity" in goi:  # Perplexity chỉ nhận gói tới 100 file, 20 MB
                    self.assertLessEqual(len(ten), 90)
                    self.assertLess(os.path.getsize(os.path.join(self.r, goi)), 15 * 2 ** 20)
                for x in LOAI:  # không chạy được mã thì tìm theo tên file: mã loại phải nằm trong tên
                    self.assertEqual(len([t for t in ten if "/them/" in t and x["ma"] in t]), 1, x["ma"])
                chu = [z.read(x).decode("utf-8") for x in ten if "references/kho/" in x and x.endswith(".md") and not x.endswith("muc-luc.md")]
                muc = [m for t in chu for m in re.split(r"(?m)^## ", t)[1:] if m.startswith("Đoạn mẫu") or "## Đoạn mẫu" not in t]
                co = Counter(khoa(d) for m in muc for d in kho._doan(m))
                self.assertEqual((can - co, co - can), (Counter(), Counter()))
                noi = os.path.join(self.tam.name, "cai-" + (goc or "goc"))
                z.extractall(noi)
                for x in LOAI:  # chính script trong gói mở ra được từng đoạn
                    ma, ra = self.chay(os.path.join(noi, goc, "scripts", "kho.py"), x["ma"], "--so", "1000000", "--mau-ai")
                    self.assertEqual((ma, [d["ten"] for d in x["doan"] + THEM[x["ma"]] if d["chu"] not in ra]), (0, []), x["ma"])
        with open(os.path.join(self.r, "dist", "humanizer-tieng-viet-kho.md"), encoding="utf-8") as f:
            mot = f.read()
        for x in LOAI:  # bản một file: đủ đoạn trong file loại, thêm vài đoạn, đoạn đúng giọng của loại được chọn trước
            co = [d for d in THEM[x["ma"]] if kho.viet_doan(d) in mot]
            self.assertEqual([d["ten"] for d in x["doan"] if d["that"] != (d["chu"] in mot)], [], x["ma"])  # văn thật thì đủ, đoạn AI soạn thì không
            self.assertEqual(len(co), min(build.THEM_MOT_FILE, len(THEM[x["ma"]])), x["ma"])
            hop = lambda ds: sum(bool(set(d["giong"]) & set(x["giong"])) for d in ds)
            self.assertEqual(hop(co), min(len(co), hop(THEM[x["ma"]])), x["ma"])


class MatThiBao(BanChep):
    def vong(self, kieu):
        ma, ra = self.chay(os.path.join(REPO, "tests", "vong_mat.py"), self.r, kieu)
        self.assertEqual(ma, 0, ra[-2000:])
        with open(os.path.join(REPO, "tests", "so-cai.json"), encoding="utf-8") as f:
            so = set(json.load(f)["con"])
        da = set()
        for i, d in enumerate(map(json.loads, ra.splitlines()), 1):
            bo_so = lambda ds: sorted(re.sub(r" \(\d+\)$", "", x) for x in ds)  # hai mục trùng tên thì sổ đánh số (2)
            with self.subTest(vong=i):
                self.assertEqual(bo_so(set(d["dong"]) | set()), bo_so(d["bao"]))
            da |= set(d["bao"])
        con_lai = {x for x in so - da if not x.startswith("file ")}
        self.assertEqual(sorted(con_lai), [], "mục chưa có vòng nào thử tới")

    def test_bo_tung_muc(self):
        """Bỏ lần lượt từng đoạn mẫu, dấu hiệu, bài kiểm thử, đề mục: mục nào cũng phải bị gọi đúng tên, và không báo nhầm mục khác."""
        self.vong("bo")

    def test_viet_de_tung_muc(self):
        """Đổi một chữ trong lần lượt từng mục cũng là mất."""
        self.vong("sua")

    @unittest.skipUnless(shutil.which("git"), "cần git")
    def test_bo_tung_file(self):
        """Bỏ lần lượt từng file của skill, có sổ cái và cả khi sổ cái cũng bị xóa."""
        git = lambda *a: subprocess.run(["git", "-C", self.r, "-c", "user.name=x", "-c", "user.email=x@x", *a], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        git("init"), git("add", "-A"), git("commit", "-m", "ban dau")
        so, goc = os.path.join(self.r, "tests", "so-cai.json"), os.path.join(self.r, "humanizer-tieng-viet")
        moi = [os.path.relpath(os.path.join(g, f), goc) for g, _, fs in os.walk(goc) for f in sorted(fs) if "evals" not in os.path.relpath(g, goc).split(os.sep)]
        self.assertGreater(len(moi), 60)
        for f in moi:
            for xoa_so in (False, True):
                with self.subTest(f, xoa_so=xoa_so):
                    p, s = os.path.join(goc, f), None
                    with open(p, "rb") as x:
                        b = x.read()
                    with open(so, "rb") as x:
                        s = x.read()
                    os.remove(p)
                    if xoa_so:
                        os.remove(so)
                    ma, ra = self.chay(os.path.join(self.r, "scripts", "build.py"), "--kiem")
                    with open(p, "wb") as x:
                        x.write(b)
                    with open(so, "wb") as x:
                        x.write(s)
                    self.assertNotEqual(ma, 0, ra)
                    ten = f.replace(os.sep, "/")
                    if ten.startswith("references/kho/them/"):  # file gom nhiều đoạn: gọi tên từng đoạn
                        self.assertIn("đoạn mẫu", ra)
                    elif not (ten.startswith("scripts/") and ten.endswith(".py")):
                        self.assertIn(os.path.basename(ten), ra)
                    else:  # thiếu script thì build.py không chạy nổi, thông báo lỗi của Python đã nêu tên nó
                        self.assertIn(os.path.splitext(os.path.basename(ten))[0], ra)


if __name__ == "__main__":
    unittest.main()
