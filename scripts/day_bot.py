#!/usr/bin/env python3
"""Dạy con bot trong skill (may_do.py) và đo xem văn của từng bản skill lộ tới đâu.

python3 scripts/day_bot.py          chấm chéo, in bảng, ghi scripts/may_do.json của skill
python3 scripts/day_bot.py --do     chỉ đo
python3 scripts/day_bot.py --nguoi c4.jsonl    dạy thêm văn người ngoài kho (file do scripts/lay_c4.py lấy về), in tỉ lệ báo nhầm trên phần để riêng
python3 scripts/day_bot.py --ai ai.jsonl --nguoi c4.jsonl   bot thứ hai, bắt văn chatbot chưa qua skill (file do scripts/lay_ai.py lấy về), ghi may_do_ai.json
python3 scripts/day_bot.py --anh bai.jsonl ai.jsonl   bot tiếng Anh, ghi may_do_en.json; mỗi dòng {"nguoi": true/false, "nhom" hoặc "ma": nơi lấy, "t": chữ}

Học từ: văn thật trong kho; đoạn AI soạn trong kho (bản 4.4.0); evals/van-skill.json (văn của từng bản sau đó).
Ra bản mới: viết ít nhất 12 bài theo đúng luật của bản ấy, nối vào van-skill.json, chạy lại file này. Bot phải học văn của
chính bản mới rồi mới chấm, vì các hãng dò thật cũng làm vậy. Văn bản mới lộ hơn bản cũ thì chưa phát hành.
Chấm chéo: mỗi loại văn bản do con bot chưa thấy loại ấy chấm. Chỉ dùng thư viện có sẵn của Python.
"""
import hashlib
import json
import math
import os
import random
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(ROOT, "humanizer-tieng-viet", "scripts")
sys.dont_write_bytecode = True
sys.path.insert(0, S)
import kho  # noqa: E402
import may_do  # noqa: E402

VONG, TOC_DO, PHAT, IT_NHAT_BAI, GIU_CUM, NHOM = 12, .6, 2e-6, 3, 4000, 6
MUC_SO = .05  # mức chung để so các bản skill với nhau
BAO_NHAM = .02, .01, .01, .01  # bài 1, 2, 3, 4 khúc trở lên; bài dài ngoài đời lệch nhau hơn bài ghép nên đặt chặt hơn
BAO_NHAM_ANH = .03, .015, .015, .015
BAO_NHAM_AI = .005, .002, .002, .002  # bot thứ hai: hai bot cộng lại không được báo nhầm nhiều hơn một bot ở bản 4.6.0
BO_LOAI = {"tieng-anh-mau"}


def du_lieu():
    """(văn người, văn AI), mỗi bài {'ma': loại văn bản, 't': chữ, 'ban': bản skill}"""
    them, nguoi, may = kho.doc_kho(kho.THEM), [], []
    for x in kho.cac_loai():
        if x["ma"] not in BO_LOAI:
            for d in x["doan"] + kho.cac_doan(them, x["ma"], tach=False):
                (nguoi if d["that"] else may).append({"ma": x["ma"], "t": d["chu"], "ban": "" if d["that"] else "4.4.0"})
    with open(os.path.join(ROOT, "humanizer-tieng-viet", "evals", "van-skill.json"), encoding="utf-8") as f:
        may += [{"ma": b["loai"], "t": b["chu"], "ban": ban["phien_ban"]} for ban in json.load(f)["ban"] for b in ban["bai"]]
    return nguoi, may


CO_XUNG_HO = re.compile(r"(?<!\w)(?:mình|em|tôi|tui|tớ|bác|các bạn|anh em|ạ|nhé|nha)(?!\w)")


def them_nguoi(p):
    """(để dạy, để thử {phong cách: [bài]}). Văn nói chuyện lấy hết vì bot hay báo nhầm loại này nhất; phong cách khác lấy ít cho đều."""
    with open(p, encoding="utf-8") as f:
        ds = sorted((json.loads(d) for d in f), key=lambda x: hashlib.sha256(x["t"].encode()).hexdigest())
    noi = lambda x: x["phong_cach"] == "sinh hoạt" and len(CO_XUNG_HO.findall(x["t"].lower())) >= 3
    day_, thu, dem = [], {}, Counter()
    for x in ds:
        if x["phan"] == "thu":
            thu.setdefault(x["phong_cach"], []).append(x["t"])
            continue
        k = "nói chuyện" if noi(x) else x["phong_cach"]
        if dem[k] < {"nói chuyện": 1200, "sinh hoạt": 100}.get(k, 200):
            dem[k] += 1
            day_.append({"ma": f"c4-{int(hashlib.sha256(x['mien'].encode()).hexdigest(), 16) % NHOM}", "t": x["t"], "ban": ""})
    return day_, {k: ds[:600] for k, ds in thu.items()}


def dau_van(nguoi, may):
    return hashlib.sha256("\n".join(sorted(x["ban"] + x["t"] for x in nguoi + may)).encode()).hexdigest()[:12]


def day(nguoi, may, anh=False):
    """Hồi quy logistic trên cụm chữ. Văn người và văn AI nặng bằng nhau; trong văn AI, bản nào cũng nặng bằng nhau để bản mới ít bài không bị lấn."""
    giu = may_do.GIU_ANH if anh else may_do.GIU
    ban = Counter(x["ban"] for x in may)
    bai = [(may_do.dac_trung(x["t"], giu), 0, .5 / len(nguoi)) for x in nguoi] + [(may_do.dac_trung(x["t"], giu), 1, .5 / len(ban) / ban[x["ban"]]) for x in may]
    co = Counter(k for f, _, _ in bai for k in f)
    hiem = {k: 1 + math.log((1 + len(bai)) / (1 + n)) for k, n in co.items() if n >= IT_NHAT_BAI}
    vec = []
    for f, y, nang in bai:
        z = {k: (1 + math.log(n)) * hiem[k] for k, n in f.items() if k in hiem}
        dai = math.sqrt(sum(x * x for x in z.values())) or 1
        vec += [([(k, x / dai) for k, x in z.items()], y)] * max(1, round(nang * 2 * len(nguoi)))  # nặng hơn thì học lại nhiều lần hơn
    w, nen, rd = dict.fromkeys(hiem, 0.0), 0.0, random.Random(0)
    for lan in range(VONG):
        rd.shuffle(vec)
        toc = TOC_DO / (1 + lan / 3)
        for z, y in vec:
            s = nen + sum(w[k] * x for k, x in z)
            sai = (1 / (1 + math.exp(-max(-30, min(30, s)))) - y)
            nen -= toc * sai * .1
            for k, x in z:
                w[k] -= toc * (sai * x + PHAT * w[k])
    manh = sorted(w, key=lambda k: -abs(w[k]) * hiem[k])[:GIU_CUM]
    return {**({"anh": True} if anh else {}), "nen": round(nen, 4), "nang": {k: (round(hiem[k], 2), round(w[k], 3)) for k in sorted(manh)}}


def cham_cheo(nguoi, may, anh=False, bao_nham=BAO_NHAM):
    loai = sorted({x["ma"] for x in nguoi + may})
    random.Random(1).shuffle(loai)
    dn, dm = [0.0] * len(nguoi), [0.0] * len(may)
    for i in range(min(NHOM, len(loai))):
        giau = set(loai[i::min(NHOM, len(loai))])
        h = day([x for x in nguoi if x["ma"] not in giau], [x for x in may if x["ma"] not in giau], anh)
        for ds, ra in ((nguoi, dn), (may, dm)):
            for j, x in enumerate(ds):
                if x["ma"] in giau:
                    ra[j] = may_do.diem_bai(x["t"], h)
    return {"nguoi": dn, "may": dm, "nguong": muc(dn, 1 - MUC_SO), "nguong_dai": [round(muc(x, 1 - b), 3) for x, b in zip(ghep(nguoi, dn), bao_nham)]}


def muc(ds, p):
    return sorted(ds)[min(len(ds) - 1, int(len(ds) * p))]


def ghep(nguoi, dn):
    """Điểm của bài dài 1, 2, 3, 4 khúc: ghép các đoạn người viết cùng loại văn bản."""
    nhom, rd = {}, random.Random(2)
    for x, d in zip(nguoi, dn):
        nhom.setdefault(x["ma"], []).append(d)
    return [list(dn)] + [[sum(rd.sample(ds, k)) / k for ds in nhom.values() for _ in range(3 * len(ds)) if len(ds) >= k] for k in (2, 3, 4)]


def theo_ban(may, cheo):
    ra = {}
    for x, d in zip(may, cheo["may"]):
        a, b = ra.get(x["ban"], (0, 0))
        ra[x["ban"]] = a + (d > cheo["nguong_dai"][min(len(may_do.khuc(x["t"])), 4) - 1]), b + 1
    return ra


def bi_bao(ds, h, nguong):
    """Số bài bị báo trên số bài, viết kiểu 3/600."""
    return f"{sum(may_do.diem_bai(t, h) > nguong[min(len(may_do.khuc(t)), 4) - 1] for t in ds)}/{len(ds)}"


def in_thu(thu, h, nguong):
    """Phần để riêng, bot chưa học. thu: {(văn người?, nơi lấy): [bài]}"""
    for (la_nguoi, noi), ds in sorted(thu.items()):
        print(f"  phần để riêng, {noi}: {'báo nhầm' if la_nguoi else 'bắt văn AI'} {bi_bao(ds, h, nguong)}")


def van_ai_thuong(p_ai, p_nguoi):
    """Bot thứ hai: văn chatbot trả lời thẳng. Hãng nào ít bài thì dồn chung, kẻo vài chục bài bị học đi học lại."""
    ds = [x for x in (json.loads(d) for d in open(p_ai, encoding="utf-8")) if not x["anh"]]
    dem = Counter(x["ban"] for x in ds if x["phan"] == "day")
    may = [{"ma": x["ma"], "t": x["t"], "ban": x["ban"] if dem[x["ban"]] >= 300 else "các hãng khác"} for x in ds if x["phan"] == "day"]
    c4 = [json.loads(d) for d in open(p_nguoi, encoding="utf-8")]
    nguoi = du_lieu()[0] + [{"ma": f"ai-{int(hashlib.sha256(x['mien'].encode()).hexdigest(), 16) % NHOM}", "t": x["t"], "ban": ""} for x in c4 if x["phan"] == "day"]
    c, h, thu = cham_cheo(nguoi, may, bao_nham=BAO_NHAM_AI), day(nguoi, may), {}
    print(f"Văn người: {len(nguoi)} đoạn, văn AI: {len(may)} đoạn. Chấm chéo, bắt được: {theo_ban(may, c)}")
    for x in c4 + ds:
        if x["phan"] == "thu":
            thu.setdefault(("mien" in x, x.get("phong_cach") or x["ban"]), []).append(x["t"])
    in_thu({k: v[:600] for k, v in thu.items()}, h, c["nguong_dai"])
    ghi(dict(h, so_bai=[len(nguoi), len(may)]), nguoi, c, "may_do_ai.json")


def tieng_anh(cac_file):
    """Dạy bằng bài của mọi nơi, chấm chéo theo nơi: bài ở diễn đàn do con bot chưa thấy diễn đàn chấm."""
    ds = [x for p in cac_file for x in (json.loads(d) for d in open(p, encoding="utf-8")) if x.get("anh", True)]
    nguoi, may = ([{"ma": x.get("ma") or x["nhom"], "t": x["t"], "ban": x.get("ban", "AI đời cũ")} for x in ds if x["nguoi"] == y and x.get("phan") != "thu"] for y in (True, False))
    c, h, thu = cham_cheo(nguoi, may, True, BAO_NHAM_ANH), day(nguoi, may, True), {}
    print(f"Tiếng Anh, văn người: {len(nguoi)} bài, văn AI: {len(may)} bài. Chấm chéo, bắt được: {theo_ban(may, c)}")
    for x in ds:
        if x.get("phan") == "thu":
            thu.setdefault((x["nguoi"], x["ban"]), []).append(x["t"])
    in_thu(thu, h, c["nguong_dai"])
    ghi(dict(h, so_bai=[len(nguoi), len(may)]), nguoi, c, "may_do_en.json")


def ghi(h, nguoi, c, ten):
    moc = [[round(muc(x, i / 200), 3) for i in range(201)] for x in ghep(nguoi, c["nguoi"])]
    h.update(nguong=c["nguong_dai"], moc_nguoi=moc)
    with open(os.path.join(S, ten), "w", encoding="utf-8") as f:
        json.dump(h, f, ensure_ascii=False, separators=(",", ":"))
    print(f"{ten}: {os.path.getsize(os.path.join(S, ten)) / 1024:.0f} KB")


def main():
    if "--anh" in sys.argv:
        return tieng_anh(sys.argv[sys.argv.index("--anh") + 1:])
    if "--ai" in sys.argv:
        return van_ai_thuong(sys.argv[sys.argv.index("--ai") + 1], sys.argv[sys.argv.index("--nguoi") + 1])
    nguoi, may = du_lieu()
    dau, them, thu = dau_van(nguoi, may), [], {}
    if "--nguoi" in sys.argv:
        them, thu = them_nguoi(sys.argv[sys.argv.index("--nguoi") + 1])
        nguoi = nguoi + them
    elif "--do" not in sys.argv and may_do._hoc().get("them_nguoi"):
        sys.exit("Bot đang dùng có học thêm văn người ngoài kho. Lấy lại bằng python3 scripts/lay_c4.py c4.jsonl rồi chạy với --nguoi c4.jsonl, kẻo bot báo nhầm nhiều gấp đôi.")
    c = cham_cheo(nguoi, may)
    print(f"Văn người: {len(nguoi)} đoạn ({len(them)} đoạn ngoài kho), báo nhầm {sum(d > c['nguong'] for d in c['nguoi']) / len(nguoi):.1%}")
    for ban, (a, b) in sorted(theo_ban(may, c).items()):
        print(f"Văn AI viết theo bản {ban}: bị báo {a}/{b} ({a / b:.0%})")
    if "--do" not in sys.argv:
        h = dict(day(nguoi, may), da_hoc=dau, them_nguoi=len(them))
        in_thu({(True, k): ds for k, ds in thu.items()}, h, c["nguong_dai"])
        ghi(h, nguoi, c, "may_do.json")


if __name__ == "__main__":
    main()
