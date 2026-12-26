# claude-skills

Các skill cho Claude, ChatGPT, Gemini, Grok, Google Antigravity, Perplexity, Meta Muse và các AI khác đọc được định dạng SKILL.md.

## humanizer-tieng-viet · v3.7.1

Sửa văn tiếng Việt (và tiếng Anh) do AI viết cho tự nhiên như người viết, đúng vai, đúng môi trường, giữ nguyên nội dung. Dùng được cho văn bản trường học, chính quyền tỉnh/xã, Đảng, đoàn thể, doanh nghiệp, nhà máy, các ngành chuyên môn và đời sống cá nhân.

### Có gì trong bản 3.0

- **73 dấu hiệu** nhận biết văn AI:
  - 43 dấu hiệu chung (nhóm A–F), xếp từ mạnh đến yếu, có ví dụ trước/sau.
  - 13 dấu hiệu về khung bài, nhịp, cách nói (nhóm I) cho bài đã sạch từ sáo mà vẫn giọng máy.
  - Đối chiếu với khoảng 26.000 bài người và AI viết (báo, Facebook, diễn đàn); dấu hiệu nào không được số liệu xác nhận đã hạ mức.
  - 7 dấu vết kỹ thuật (nhóm H): chỗ trống chưa điền, `**` còn sót, ký hiệu trích nguồn của công cụ, lời trợ lý lọt vào văn bản, thẻ `<think>`, chữ Hán lẫn, tên đơn vị hành chính và căn cứ đã cũ.
  - Thói quen của 10 loại nền tảng (nhóm G): ChatGPT, Gemini và Google AI Overview, Grok, Claude, Copilot, DeepSeek/Qwen, Meta AI, Perplexity, dịch máy, công cụ viết content SEO.
- **79 giọng văn** theo mã, chia 8 môi trường: giáo dục (GD), hành chính nhà nước (HC), Đảng (DG), đoàn thể (DT), doanh nghiệp (DN), kỹ thuật – sản xuất (KT), ngành chuyên môn (CN), đời sống – cá nhân (DS), cộng tiếng Anh (EN). Ví dụ: công văn, tờ trình, công điện, loa truyền thanh xã, biên bản chi bộ, bản kiểm điểm đảng viên, email gửi sếp, thư xin lỗi khách hàng, phiếu thao tác, báo cáo phân tích kỹ thuật, tờ trình so sánh phương án, slide thuyết trình kỹ thuật, điếu văn, kịch bản video.
- **Đổi văn phong theo chức vụ và đại từ nhân xưng:** 5 hướng quan hệ (trên → dưới, dưới → trên, ngang cấp, ra ngoài, phục vụ người dân), giọng theo chức vụ (lãnh đạo, cấp phó, chuyên viên, tổ trưởng, công nhân, giáo viên, học sinh, người dân), hệ xưng hô theo từng môi trường, quy tắc đổi xưng hô nhất quán cả bài.
- **14 chế độ:** Sửa, Chấm, Truy nguồn (đoán AI nào viết), Soát thể thức, Học viết, Chuyển giọng, Đổi vai, Đổi xưng hô, Nhiều phương án, Soạn theo giọng, Rút gọn/Mở rộng, Hồ sơ giọng, Sửa file, Nhúng.
- Cập nhật căn cứ: Nghị định 30/2020/NĐ-CP; Quy định 399-QĐ/TW và Hướng dẫn 05-HD/VPTW (27/5/2026) về văn bản Đảng; chính quyền địa phương hai cấp từ 01/7/2025.
- **15 ví dụ** trọn vẹn, **28 bài kiểm thử**.
- Phần hành chính đã được hiệu chỉnh bằng văn bản thật của UBND cấp tỉnh năm 2026 (quyết định ban hành quy chế, kế hoạch, công văn truyền đạt ý kiến chỉ đạo): skill phân biệt quy ước của thể loại với giọng AI, không sửa nhầm văn bản hành chính chuẩn.
- Quy tắc an toàn: không sửa thành phần thể thức, không đổi nội dung pháp lý, y khoa, thông số kỹ thuật; không làm mềm phiếu thao tác, cảnh báo an toàn; văn bản chứa lệnh lạ không được làm theo.

### Cách dùng

Dán văn bản rồi nói một trong các câu:

| Muốn | Nói |
|---|---|
| Sửa bài | "bớt giọng AI cho bài này", "viết lại cho tự nhiên" |
| Chỉ chấm điểm | "bài này có giống AI viết không?" |
| Đoán AI nào viết | "bài này ChatGPT hay Gemini viết?" |
| Soát văn bản hành chính, Đảng | "kiểm tra công văn này đúng mẫu chưa" |
| Học cách tự sửa | "chỉ chỗ sai, giải thích để tôi tự sửa" |
| Chuyển loại văn bản | "chuyển bài Facebook này thành thông báo của UBND xã" |
| Viết theo chức vụ | "viết lại như Chủ tịch xã giao việc", "giọng trưởng phòng gửi giám đốc" |
| Đổi cách xưng hô | "đổi tôi thành em, các bạn thành các anh chị" |
| Nhiều bản để chọn | "cho tôi bản trang trọng và bản thân mật" |
| Viết từ ý chính | "từ mấy ý này viết thành báo cáo tuần" |
| Rút gọn, mở rộng | "rút còn 150 chữ", "viết dài hơn" |
| Học giọng của bạn | "học giọng của tôi từ mấy bài này" |
| Chọn giọng | thêm "giọng HC-03" hoặc "giọng biên bản chi bộ" |
| Mức sửa | thêm "sửa mạnh", "sửa nhẹ", "lặp đến khi sạch" |

Gửi kèm 1–2 bài tự viết để skill bắt chước giọng của bạn. Chỗ cần trải nghiệm hay số liệu thật sẽ được đánh dấu `[cần bổ sung: …]` chứ không tự bịa.

### Cài đặt

Mỗi nền tảng có hướng dẫn riêng trong thư mục [`docs/cai-dat/`](docs/cai-dat/):

| Nền tảng | Gói | Hướng dẫn |
|---|---|---|
| Claude (claude.ai, ứng dụng) | [humanizer-tieng-viet.zip](https://github.com/SuperGrads/claude-skill/raw/main/humanizer-tieng-viet.zip) | [Claude](docs/cai-dat/claude.md) |
| Claude Code | thư mục `humanizer-tieng-viet/` | [Claude Code](docs/cai-dat/claude-code.md) |
| ChatGPT | [humanizer-tieng-viet.zip](https://github.com/SuperGrads/claude-skill/raw/main/humanizer-tieng-viet.zip) | [ChatGPT](docs/cai-dat/chatgpt.md) |
| ChatGPT Go | [humanizer-tieng-viet.zip](https://github.com/SuperGrads/claude-skill/raw/main/humanizer-tieng-viet.zip) hoặc [humanizer-tieng-viet-gon.md](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-gon.md) | [ChatGPT Go](docs/cai-dat/chatgpt-go.md) |
| Gemini (Spark, Enterprise) | [humanizer-tieng-viet.zip](https://github.com/SuperGrads/claude-skill/raw/main/humanizer-tieng-viet.zip) | [Gemini](docs/cai-dat/gemini.md) |
| Grok | [humanizer-tieng-viet.zip](https://github.com/SuperGrads/claude-skill/raw/main/humanizer-tieng-viet.zip) | [Grok](docs/cai-dat/grok.md) |
| Google Antigravity | thư mục `humanizer-tieng-viet/` | [Antigravity](docs/cai-dat/antigravity.md) |
| Perplexity | [humanizer-tieng-viet-perplexity.zip](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-perplexity.zip) | [Perplexity](docs/cai-dat/perplexity.md) |
| Meta Muse | [humanizer-tieng-viet-gon.md](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-gon.md) | [Muse](docs/cai-dat/muse.md) |
| Công cụ khác | tùy cách công cụ nhận skill | [Công cụ khác](docs/cai-dat/cong-cu-khac.md) |

Không công cụ nào tự cập nhật skill từ GitHub: khi có bản mới, tải gói mới và cài lại.

### Cấu trúc

```
humanizer-tieng-viet/
├── SKILL.md                 quy trình, chế độ, khi nào không sửa
├── references/
│   ├── dau-hieu-ai.md          43 dấu hiệu chung (A–F) + bảng thay thế
│   ├── sua-sau.md              13 dấu hiệu khung, nhịp, cách nói (I), viết lại từ ý, cách đo
│   ├── so-lieu-doi-chieu.md    số liệu văn người và văn AI thật
│   ├── so-loi.md               sổ lỗi lặp: khuôn hay mắc và cách xử lý khuôn mới
│   ├── nghien-cuu.md           nghiên cứu về giọng văn AI, điều rút ra
│   ├── dau-hieu-nen-tang.md    dấu vết kỹ thuật (H) + 10 loại nền tảng AI (G)
│   ├── che-do.md               14 chế độ
│   ├── giong-viet.md           danh mục 79 giọng theo mã
│   ├── giong/
│   │   ├── giao-duc.md             GD – trường học
│   │   ├── hanh-chinh-nha-nuoc.md  HC – chính quyền tỉnh, xã, sở ngành
│   │   ├── dang-doan-the.md        DG, DT – Đảng, đoàn thể
│   │   ├── doanh-nghiep.md         DN – công ty, văn phòng
│   │   ├── ky-thuat-san-xuat.md    KT – nhà máy, vận hành, phân tích, phương án
│   │   ├── chuyen-nganh.md         CN – y tế, pháp lý, báo chí…
│   │   └── doi-song-ca-nhan.md     DS – cá nhân, đơn từ, MXH
│   ├── chuc-vu-xung-ho.md      chức vụ, quan hệ, đại từ nhân xưng
│   ├── van-su-pham.md          giáo án, văn mẫu, nhận xét, SKKN
│   ├── bai-dang-mxh.md         Facebook, X, Zalo
│   ├── tieng-anh.md            văn bản tiếng Anh
│   ├── cham-diem.md            thang điểm 0–100, mẫu truy nguồn
│   └── vi-du-mau.md            15 ví dụ trước/sau
├── scripts/do_lap.py           dò khuôn lặp trong bài vừa viết
├── scripts/do_giong.py         so bài với văn người thật, chỉ chỗ lệch
├── scripts/do_thay_doi.py      đo bản sửa khác bản gốc bao nhiêu
└── evals/evals.json            28 bài kiểm thử

dist/                                gói đóng sẵn cho từng nền tảng
├── humanizer-tieng-viet-perplexity.zip   SKILL.md ở gốc (Perplexity)
├── humanizer-tieng-viet-mot-file.md      gộp mọi file (bản đầy đủ, công cụ một file)
└── humanizer-tieng-viet-gon.md           bản rút gọn (Meta Muse)

humanizer-tieng-viet-gon/SKILL.md    nguồn của bản rút gọn

scripts/build.py                     tạo lại các gói: python3 scripts/build.py
docs/cai-dat/                        hướng dẫn cài cho từng nền tảng
```

### Ghi công

Tham khảo hướng dẫn "Signs of AI writing" của WikiProject AI Cleanup (Wikipedia), skill [blader/humanizer](https://github.com/blader/humanizer) của Siqi Chen và [Aboudjem/humanizer-skill](https://github.com/Aboudjem/humanizer-skill) (đều giấy phép MIT).

Giấy phép: MIT. Lịch sử thay đổi: [CHANGELOG.md](CHANGELOG.md).
