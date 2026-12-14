# claude-skills

Các skill cho Claude, Grok, Google Antigravity, Perplexity, Meta Muse và các AI khác đọc được định dạng SKILL.md.

## humanizer-tieng-viet · v3.1.0

Sửa văn tiếng Việt (và tiếng Anh) do AI viết cho tự nhiên như người viết, đúng vai, đúng môi trường, giữ nguyên nội dung. Dùng được cho văn bản trường học, chính quyền tỉnh/xã, Đảng, đoàn thể, doanh nghiệp, nhà máy, các ngành chuyên môn và đời sống cá nhân.

### Có gì trong bản 3.0

- **59 dấu hiệu** nhận biết văn AI:
  - 42 dấu hiệu chung (nhóm A–F), xếp từ mạnh đến yếu, có ví dụ trước/sau.
  - 7 dấu vết kỹ thuật (nhóm H): chỗ trống chưa điền, `**` còn sót, ký hiệu trích nguồn của công cụ, lời trợ lý lọt vào văn bản, thẻ `<think>`, chữ Hán lẫn, tên đơn vị hành chính và căn cứ đã cũ.
  - Thói quen của 10 loại nền tảng (nhóm G): ChatGPT, Gemini và Google AI Overview, Grok, Claude, Copilot, DeepSeek/Qwen, Meta AI, Perplexity, dịch máy, công cụ viết content SEO.
- **75 giọng văn** theo mã, chia 8 môi trường: giáo dục (GD), hành chính nhà nước (HC), Đảng (DG), đoàn thể (DT), doanh nghiệp (DN), kỹ thuật – sản xuất (KT), ngành chuyên môn (CN), đời sống – cá nhân (DS), cộng tiếng Anh (EN). Ví dụ: công văn, tờ trình, công điện, loa truyền thanh xã, biên bản chi bộ, bản kiểm điểm đảng viên, email gửi sếp, thư xin lỗi khách hàng, phiếu thao tác, điếu văn, kịch bản video.
- **Đổi văn phong theo chức vụ và đại từ nhân xưng:** 5 hướng quan hệ (trên → dưới, dưới → trên, ngang cấp, ra ngoài, phục vụ người dân), giọng theo chức vụ (lãnh đạo, cấp phó, chuyên viên, tổ trưởng, công nhân, giáo viên, học sinh, người dân), hệ xưng hô theo từng môi trường, quy tắc đổi xưng hô nhất quán cả bài.
- **14 chế độ:** Sửa, Chấm, Truy nguồn (đoán AI nào viết), Soát thể thức, Học viết, Chuyển giọng, Đổi vai, Đổi xưng hô, Nhiều phương án, Soạn theo giọng, Rút gọn/Mở rộng, Hồ sơ giọng, Sửa file, Nhúng.
- Cập nhật căn cứ: Nghị định 30/2020/NĐ-CP; Quy định 399-QĐ/TW và Hướng dẫn 05-HD/VPTW (27/5/2026) về văn bản Đảng; chính quyền địa phương hai cấp từ 01/7/2025.
- **12 ví dụ** trọn vẹn, **18 bài kiểm thử**.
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

**Claude (claude.ai, app):**
1. Tải [humanizer-tieng-viet.zip](https://github.com/SuperGrads/claude-skill/raw/main/humanizer-tieng-viet.zip) (không cần giải nén).
2. Mở claude.ai, vào Settings (Cài đặt) → Capabilities → Skills, bấm Upload skill và chọn file vừa tải.
3. Bật skill. Nếu đã cài bản cũ, xóa bản cũ rồi tải bản mới lên.

**Grok:** tải cùng file zip, vào trang Skills của Grok và tải file lên.

**Perplexity (Computer):**

Cần gói có `SKILL.md` nằm ngay ở gốc file zip, nên dùng gói riêng:
1. Tải [humanizer-tieng-viet-perplexity.zip](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-perplexity.zip).
2. Trong Perplexity Computer, mở trang **Plugins** → **Add custom** → **Upload plugin or skill** (giao diện cũ: **Customize → Skills → Create skill → Upload skill**).
3. Kéo thả file zip vào. Giới hạn của Perplexity: file zip tối đa 20 MB và 100 file; gói này khoảng 75 KB, 19 file.

Cần gói dịch vụ có Perplexity Computer; nếu dùng tài khoản tổ chức, quản trị viên phải cho phép tải skill lên. Skill dùng được cả với Perplexity Agent API (tải lên làm custom skill).

**Meta Muse:**

Ứng dụng Muse hiện chưa có nút cài skill, nên dùng bản một file đính kèm vào cuộc trò chuyện. Có hai bản:

| Bản | Độ dài | Khi nào dùng |
|---|---|---|
| [humanizer-tieng-viet-gon.md](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-gon.md) (**nên dùng**) | khoảng 3.600 chữ | Giữ quy trình, 10 chế độ chính, dấu hiệu mạnh, tóm tắt dấu hiệu vừa, bảng nền tảng AI, quy ước văn bản hành chính, các giọng hay dùng (giáo án, văn mẫu, phụ huynh, công văn, báo cáo, kế hoạch, chi bộ, email gửi sếp, sự cố kỹ thuật, bài đăng, đơn từ), chức vụ và xưng hô, thang điểm, ví dụ |
| [humanizer-tieng-viet-mot-file.md](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-mot-file.md) | khoảng 27.000 chữ | Toàn bộ skill (75 giọng, 14 chế độ); dùng khi bản gọn thiếu loại văn bản bạn cần |

1. Tải một trong hai file trên.
2. Đính kèm file vào cuộc trò chuyện với Muse.
3. Nhắn: *"Hãy dùng skill này mỗi khi tôi nhờ sửa văn cho bớt giọng AI, chấm giọng AI hoặc đổi văn phong, và ghi nhớ nó cho các lần sau."*

Muse Code (công cụ dành cho lập trình viên của Meta) đọc được SKILL.md chuẩn: chép cả thư mục `humanizer-tieng-viet` vào thư mục skill mà Muse Code quy định (xem tài liệu của Muse Code).

Hai bản một file cũng dùng được cho mọi công cụ chỉ nhận một file `.md` (ví dụ Grok khi không nhận file zip, hoặc dán vào ChatGPT, Gemini làm hướng dẫn tùy chỉnh). Bản gọn cũng là một skill hợp lệ (thư mục `humanizer-tieng-viet-gon/`), có thể cài thay bản đầy đủ khi công cụ giới hạn độ dài.

**Claude Code:**
```bash
git clone https://github.com/SuperGrads/claude-skill.git
cp -r claude-skill/humanizer-tieng-viet ~/.claude/skills/
```

**Google Antigravity (App, CLI, IDE):**

Antigravity dùng cùng chuẩn SKILL.md nên chép nguyên thư mục là chạy.

Cài cho mọi dự án, trên Windows (PowerShell):
```powershell
git clone https://github.com/SuperGrads/claude-skill.git $env:TEMP\claude-skill
New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\skills" | Out-Null
Copy-Item -Recurse -Force "$env:TEMP\claude-skill\humanizer-tieng-viet" "$env:USERPROFILE\.gemini\config\skills\"
```

Trên macOS/Linux:
```bash
git clone https://github.com/SuperGrads/claude-skill.git /tmp/claude-skill
mkdir -p ~/.gemini/config/skills
cp -r /tmp/claude-skill/humanizer-tieng-viet ~/.gemini/config/skills/
```

Chỉ cho một dự án: chép thư mục vào `<thư mục dự án>/.agents/skills/humanizer-tieng-viet/`.

Cách gọi:
- Agent tự dùng skill khi thấy phù hợp, hoặc nêu tên skill trong lời nhắn.
- App: gõ `/humanizer-tieng-viet`.
- CLI: gõ `/humanizer-tieng-viet`; nếu vừa cài giữa phiên thì chạy `/skills reload` hoặc mở cuộc trò chuyện mới.
- IDE: xem skill đang bật trong menu Customizations ở khung agent.

Cập nhật bản mới: `git pull` trong thư mục đã clone rồi chép lại như trên.

Tham khảo: [tài liệu Agent skills của Antigravity](https://antigravity.google/docs/skills).

### Cấu trúc

```
humanizer-tieng-viet/
├── SKILL.md                 quy trình, chế độ, khi nào không sửa
├── references/
│   ├── dau-hieu-ai.md          42 dấu hiệu chung (A–F) + bảng thay thế
│   ├── dau-hieu-nen-tang.md    dấu vết kỹ thuật (H) + 10 loại nền tảng AI (G)
│   ├── che-do.md               14 chế độ
│   ├── giong-viet.md           danh mục 75 giọng theo mã
│   ├── giong/
│   │   ├── giao-duc.md             GD – trường học
│   │   ├── hanh-chinh-nha-nuoc.md  HC – chính quyền tỉnh, xã, sở ngành
│   │   ├── dang-doan-the.md        DG, DT – Đảng, đoàn thể
│   │   ├── doanh-nghiep.md         DN – công ty, văn phòng
│   │   ├── ky-thuat-san-xuat.md    KT – nhà máy, vận hành
│   │   ├── chuyen-nganh.md         CN – y tế, pháp lý, báo chí…
│   │   └── doi-song-ca-nhan.md     DS – cá nhân, đơn từ, MXH
│   ├── chuc-vu-xung-ho.md      chức vụ, quan hệ, đại từ nhân xưng
│   ├── van-su-pham.md          giáo án, văn mẫu, nhận xét, SKKN
│   ├── bai-dang-mxh.md         Facebook, X, Zalo
│   ├── tieng-anh.md            văn bản tiếng Anh
│   ├── cham-diem.md            thang điểm 0–100, mẫu truy nguồn
│   └── vi-du-mau.md            12 ví dụ trước/sau
└── evals/evals.json            18 bài kiểm thử

dist/                                gói đóng sẵn cho từng nền tảng
├── humanizer-tieng-viet-perplexity.zip   SKILL.md ở gốc (Perplexity)
├── humanizer-tieng-viet-mot-file.md      gộp mọi file (bản đầy đủ, công cụ một file)
└── humanizer-tieng-viet-gon.md           bản rút gọn (Meta Muse)

humanizer-tieng-viet-gon/SKILL.md    nguồn của bản rút gọn

scripts/build.py                     tạo lại các gói: python3 scripts/build.py
```

### Ghi công

Tham khảo hướng dẫn "Signs of AI writing" của WikiProject AI Cleanup (Wikipedia), skill [blader/humanizer](https://github.com/blader/humanizer) của Siqi Chen và [Aboudjem/humanizer-skill](https://github.com/Aboudjem/humanizer-skill) (đều giấy phép MIT).

Giấy phép: MIT. Lịch sử thay đổi: [CHANGELOG.md](CHANGELOG.md).
