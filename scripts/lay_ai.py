#!/usr/bin/env python3
"""Lấy văn chatbot đời mới để dạy bot chấm thử. Chỉ để đo: văn bản lấy về không đưa vào repo.

python3 scripts/lay_ai.py ai.jsonl      cần pyarrow và chừng 5 GB đường truyền; tải xong mảnh nào xóa mảnh ấy

Nguồn:
- lmarena-ai/arena-human-preference-140k: người dùng thật hỏi, hai mô hình trả lời (GPT-4.1, o3, Gemini 2.5, Grok 3 và 4, Claude 4…), 2025.
  Câu hỏi CC-BY-4.0, câu trả lời theo điều khoản của từng hãng, nên chỉ dùng để đo, không chép.
- allenai/WildChat-4.8M (ODC-BY): ChatGPT trả lời người Việt.
- hkab/open-vietnamese-sft: Gemma 4, mô hình mở của Google, trả lời tiếng Việt.
- ngocminhta/FAIDSet (MIT): luận văn, tóm tắt tiếng Việt do GPT, Gemini, DeepSeek, Llama đời 2024–2025 viết; thiếu phần này bot bỏ lọt văn nghiêm.
- wasitaigeneratedcom/ai-detector-benchmark-2026-09 (phần do AI viết: CC-BY-4.0): tiếng Anh của mô hình năm 2026 (GPT-6, Gemini 3.8, Grok 4.7, Claude Opus 5.5…).
- allenai/c4 tiếng Anh, gom năm 2019 (ODC-BY): văn người, để bot tiếng Anh bớt báo nhầm.
Mỗi dòng ra: {"anh", "nguoi", "ban": hãng hoặc đợt, "may": tên mô hình, "ma": nhóm để chấm chéo, "phan": "day" | "thu", "t"}.
"""
import gzip
import hashlib
import io
import json
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.request
from collections import Counter

sys.dont_write_bytecode = True
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "humanizer-tieng-viet", "scripts")]
import lay_c4  # noqa: E402
import vanban as v  # noqa: E402

GOC = "https://huggingface.co/datasets/"
HANG = (("GPT", r"gpt|^o\d"), ("Gemma", "gemma"), ("Gemini", "gemini"), ("Grok", "grok"), ("Claude", "claude"))
RAC_AI = re.compile(r"http|www\.|\||→")
RAC_ANH = re.compile(r"http|www\.|@|\.com\b|→|►|\||✅|☎|click here|subscribe|add to cart|free shipping|cookie|copyright|log ?in|sign up|javascript|casino|contact us|call us|lyrics|comments? below", re.I)
TOI_DA = {"GPT": 3000, "Gemma": 4500}


def mo(duong):
    """Máy chủ bảo chậm lại (429) thì đợi rồi mới gọi tiếp."""
    for doi in (60, 180, 300, 0):
        try:
            return urllib.request.urlopen(duong)
        except urllib.error.HTTPError as e:
            if e.code != 429 or not doi:
                raise
            time.sleep(int(e.headers.get("Retry-After") or doi))


def so(t):
    return int(hashlib.sha256(t.encode()).hexdigest()[:8], 16)


def hang(may):
    return next((h for h, mau in HANG if re.search(mau, may.lower())), "khác")


def sach(t):
    """Bỏ mã, dấu đề mục, dấu gạch đầu dòng, dấu in đậm; chữ để nguyên."""
    t = re.sub(r"(?s)```.*?```", " ", t)
    t = re.sub(r"(?m)^\s*(?:#{1,6}|[-*+•]|\d+[.)])\s+", "", t)
    return re.sub(r"\*\*|__|(?<!\w)\*(?=\S)|(?<=\S)\*(?!\w)|`", "", t)


def chu(c):
    return c if isinstance(c, str) else "\n".join(x.get("text") or "" for x in c or [] if isinstance(x, dict))


def bang(duong, cot=None):
    import pyarrow.parquet as pq
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "x.parquet")
        with mo(GOC + duong) as r, open(p, "wb") as f:
            while (khoi := r.read(1 << 20)):
                f.write(khoi)
        for b in pq.ParquetFile(p).iter_batches(200, columns=cot):
            yield from b.to_pylist()


def luan_van():
    for h in ("gpt", "gemini", "deepseek", "llama"):
        for file, phan, toi_da in (("train", "day", 800), ("test", "thu", 200)):
            with mo(f"{GOC}ngocminhta/FAIDSet/resolve/main/FAIDSet-original-format/{h}-text/{file}.jsonl") as r:
                ds = sorted((json.loads(d)["text"] for d in r), key=so)
            ds = [t for t in ds if 60 <= len(t.split()) < 900 and v.la_tieng_viet(t)][:toi_da]
            yield from ({"anh": False, "nguoi": False, "ban": "luận văn", "may": h, "ma": f"ai-{so(t) // 10 % 6}", "phan": phan, "t": v.chuan(t)} for t in ds)


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    ra, da_co, dem = [], set(), Counter()

    def them(may, hoi, t, viet, toi_da=10 ** 6):
        k, h = ("vi" if viet else "en", hang(may)), so(hoi)
        if dem[k] >= toi_da:
            return
        lay_c4.RAC = RAC_AI
        q = lay_c4.khuc(sach(t), so(t))
        if q and v.la_tieng_viet(q) == viet and q[:80] not in da_co:
            da_co.add(q[:80])
            dem[k] += 1
            ra.append({"anh": not viet, "nguoi": False, "ban": k[1], "may": may, "ma": f"ai-{h // 10 % 6}", "phan": "thu" if h % 10 < 3 else "day", "t": q})

    for i in range(7):
        for r in bang(f"lmarena-ai/arena-human-preference-140k/resolve/main/data/train-{i:05d}-of-00007.parquet", ["model_a", "model_b", "conversation_a", "conversation_b", "language", "is_code"]):
            if r["language"] in ("vi", "en") and not r["is_code"]:
                for s in "ab":
                    hoi, dap = ([chu(c["content"]) for c in r["conversation_" + s] if c["role"] == vai] for vai in ("user", "assistant"))
                    if hoi and dap:
                        them(r["model_" + s], hoi[0], dap[0], r["language"] == "vi", 10 ** 6 if r["language"] == "vi" else 800)
    print("arena:", dict(dem), flush=True)
    for i in range(0, 86, 2):
        for r in bang(f"allenai/WildChat-4.8M/resolve/main/data/train-{i:05d}-of-00086.parquet", ["model", "language", "conversation"]):
            if r["language"] == "Vietnamese" and "3.5" not in r["model"] and len(r["conversation"]) > 1:
                them(r["model"], r["conversation"][0]["content"] or "", r["conversation"][1]["content"] or "", True, TOI_DA["GPT"])
    for r in bang("hkab/open-vietnamese-sft/resolve/main/data/wildchat/train-00003.parquet", ["messages"]):
        hoi, dap = ([c["content"] for c in r["messages"] if c["role"] == vai] for vai in ("user", "assistant"))
        if hoi and dap:
            them("gemma-4-31b", hoi[0], dap[0], True, TOI_DA["Gemma"])
    print("thêm tiếng Việt:", dict(dem), flush=True)
    ra += luan_van()
    for r in bang("wasitaigeneratedcom/ai-detector-benchmark-2026-09/resolve/main/data/benchmark.parquet"):
        if r["lang"] == "en" and r["text"] and r["label"] in ("ai", "human"):
            # cả mô hình nằm một nhóm: chấm chéo là chấm mô hình bot chưa thấy. Văn người của bộ này chỉ để thử.
            ai = r["label"] == "ai"
            ra.append({"anh": True, "nguoi": not ai, "ban": "2026" if ai else "bộ thử 2026", "may": r["generator"] or "", "ma": f"mh-{so(r['generator']) % 6}" if ai else "", "phan": "day" if ai else "thu", "t": r["text"]})
    lay_c4.RAC, mien_dem, n = RAC_ANH, Counter(), 0
    with mo(GOC + "allenai/c4/resolve/main/en/c4-train.00100-of-01024.json.gz") as r, gzip.open(io.BufferedReader(r, 1 << 20), "rt", encoding="utf-8") as f:
        for dong in f:
            x = json.loads(dong)
            mien = re.sub(r"^www\.", "", re.match(r"https?://([^/:]+)", x["url"]).group(1).lower())
            t = lay_c4.khuc(x["text"], so(x["url"])) if mien_dem[mien] < 3 else None
            if t:
                mien_dem[mien] += 1
                n += 1
                ra.append({"anh": True, "nguoi": True, "ban": "C4", "may": "", "ma": f"ai-{so(mien) // 10 % 6}", "phan": "thu" if so(mien) % 10 < 3 else "day", "t": t})
            if n >= 6500:
                break
    with open(sys.argv[1], "w", encoding="utf-8") as f:
        f.writelines(json.dumps(x, ensure_ascii=False) + "\n" for x in ra)
    for k, n in sorted(Counter((("tiếng Anh" if x["anh"] else "tiếng Việt"), "người" if x["nguoi"] else "AI", x["ban"], x["phan"]) for x in ra).items()):
        print(*k, n)


if __name__ == "__main__":
    main()
