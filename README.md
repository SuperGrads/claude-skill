# claude-skills

Các skill cho Claude, ChatGPT, Gemini, Grok, Google Antigravity, Perplexity, Meta Muse và các AI khác đọc được định dạng SKILL.md.

## humanizer-tieng-viet · v4.7.0

Skill này sửa những bài tiếng Việt (và tiếng Anh) nghe như máy viết, để đọc lên giống chính người ký tên viết ra: đúng vai, đúng nơi dùng, giữ nguyên nội dung. Dùng được cho văn bản trường học, chính quyền tỉnh/xã, Đảng, đoàn thể, doanh nghiệp, nhà máy, các ngành chuyên môn và đời sống cá nhân.

### Kho để AI học cách viết như người

Kho có 33 loại văn bản, 1.929 đoạn mẫu, trong đó 1.805 đoạn văn thật lấy từ 25 môi trường: trường học, đại học, bệnh viện, điện lực, nhà máy, công trường, ruộng vườn, hải quan, ngân hàng, tòa án, công an, xã phường, chi bộ, tòa soạn, nhóm lập trình, diễn đàn, gia đình… Trước khi viết loại nào, AI mở phần của loại ấy để xem người ta đi bài thế nào, cần hỏi bạn những gì, chỗ nào AI hay lộ, rồi đọc vài đoạn người ta viết thật ở nơi giống nơi của bạn.

- **Văn thật là văn người viết trước khi có ChatGPT** (30/11/2022). Đoạn nào cũng ghi nguồn, giấy phép; tên người và tên đơn vị nhỏ đã che. Kho chỉ chép thứ được phép chép: văn bản và tin của cơ quan nhà nước, đoàn thể, thảo luận và báo cáo mà chính người viết để mở trên GitHub, học liệu VOER, Wikibooks, trang thảo luận Wikipedia, tác phẩm hết hạn bảo hộ. Địa chỉ từng đoạn: [nguon-kho.tsv](docs/nguon-kho.tsv). Số đoạn từng nơi: [mục lục kho](humanizer-tieng-viet/references/kho/muc-luc.md).
- **Chỗ còn mỏng.** Có mấy loại chưa tìm được nguồn nào được phép chép, nên kho chỉ có đoạn tự soạn hoặc văn gần loại ấy: bài văn do học sinh viết (đang mượn văn Thạch Lam), lời nhận xét của giáo viên phổ thông, email và văn bản nội bộ công ty, tin tuyển dụng, bài bán hàng, biên bản sinh hoạt chi bộ, đơn xin vào Đảng, lời cảm tạ tang lễ. Bạn viết những loại này thì thêm bài của mình vào kho riêng, AI học từ đó tốt hơn.
- **Kho riêng của bạn.** Đưa vài bài tự viết, nói "thêm bài này vào kho của tôi": tên người, đơn vị, số điện thoại được che, lần sau AI đọc phần này trước. File do bạn giữ, không lên GitHub.

### Mới ở bản 4.7

- **Bot nhận ra văn chatbot chưa qua tay ai.** Bot cũ chỉ quen văn của skill, đưa bài ChatGPT viết thẳng vào thì gần như bỏ lọt. Nay có thêm bot thứ hai, bắt được khoảng 3 trong 4 đoạn ChatGPT tiếng Việt nó chưa thấy. Báo nhầm người viết trên trang web thường giảm, riêng khóa luận thì tăng.
- **Bot tiếng Anh học tới mô hình năm 2026.** Gặp mô hình nó chưa thấy thì bắt được khoảng 4 trong 10 bài, bản trước chỉ hơn 1.

### Mới ở bản 4.6

- **Bot tiếng Việt bớt báo nhầm.** Dạy thêm 1.418 đoạn người viết ngoài kho, lấy từ bộ dữ liệu mở C4, gom trước khi có ChatGPT. Trên 3.108 đoạn để riêng, báo nhầm từ 159 xuống 90, mà vẫn bắt thêm được vài bài AI. Văn bản gốc không nằm trong skill, chỉ có trọng số và ngưỡng.
- **Kho có thêm văn cơ quan nhà nước** về tuyển dụng, sáng kiến, tuyên truyền, tin bài.

### Mới ở bản 4.5

- **Viết cùng.** Bài cần đọc như chính bạn viết, hoặc đang bị bot báo AI: bạn nói thô vài câu, AI chỉ xếp lại, cắt lặp, sửa chính tả. Có công cụ đo xem trong bài còn bao nhiêu phần là chữ của bạn, dưới 85% thì phải làm lại.
- **Có con bot chấm thử.** Bot học từ văn người trong kho và văn của chính skill này, chỉ ra vài câu lộ nhất để bạn nói lại. Nó không phải GPTZero hay Turnitin, qua được nó không có nghĩa là qua các bot ấy.
- **Cả tiếng Việt lẫn tiếng Anh.** Mỗi thứ tiếng một con bot. Bot tiếng Anh yếu hơn: nó học văn AI đời 2023–2025, chấm chỗ lạ thì bắt được khoảng một nửa.
- **Bớt có chừng mực.** Bản cũ dặn AI bỏ từ thừa mà không nói dừng ở đâu, nên bài ra gần như không còn "và, các, những". Nay thiếu cũng bị nhắc như thừa.
- **Chỉ bắt chước văn người thật.** Đoạn mẫu do AI soạn vẫn nằm trong kho nhưng không đưa ra cho AI học câu chữ nữa.

### Kho được giữ thế nào

- **Kiểm trên mọi đoạn, không kiểm trên một đoạn mẫu.** Từng đoạn, từng file, từng dấu hiệu, từng đề mục đều được thử: tìm lại có ra không, cất vào kho riêng có rơi chữ nào không, bỏ đi hay viết đè lên thì sổ cái có gọi đúng tên không. Thêm đoạn mới thì đoạn ấy cũng tự bị kiểm.
- **Bớt báo nhầm người viết.** Chạy bộ soát trên cả kho và hơn 23.000 đoạn người viết chưa qua chọn lọc, chỗ nào bắt oan thì sửa luật: "ngọn lửa" trong báo cáo cháy, "dữ liệu huấn luyện" trong đồ án, chữ Nhật trong ngoặc, câu "hy vọng bài viết giúp ích" của người viết blog.

### Thêm bao nhiêu cũng không đè lên cái cũ

- **Chỉ viết nối thêm.** Thêm bài vào kho riêng thì phần đã có, kể cả ghi chú bạn tự gõ, giữ nguyên từng chữ. Lập lại hồ sơ giọng thì phần điền tay được chép sang, bản cũ cất riêng.
- **Kho lớn vẫn đọc gọn.** Mỗi lần viết, AI chỉ mở vài đoạn gần bài nhất. Thử với 10.000 đoạn thì mở chưa tới một giây, lượng chữ AI phải đọc vẫn như kho 100 đoạn.
- **Gộp nhiều bản.** Thêm bài thì gửi kèm file kho đang có. Quên gửi thì AI lập file mới tên khác, không đè lên file cũ; lần sau gửi cả hai và nói "gộp hai bản kho này", đoạn trùng chỉ giữ một.
- **Phát triển tiếp mà không đập đi làm lại.** Dữ liệu tách khỏi phần máy, thêm dữ liệu là thêm file. Sổ cái ghi mọi thứ đang có, mỗi lần đẩy lên GitHub tự soát, thiếu một đoạn là báo và gọi tên. Quy tắc cho người và AI sửa repo: [AGENTS.md](AGENTS.md).

Cần bản cũ thì tải [gói 3.7.1](https://github.com/SuperGrads/claude-skill/raw/550c8f3a9697676eae8928fd7f2f119744bdbb9d/humanizer-tieng-viet.zip).

### Bản 4.0 khác gì

- **Theo giọng của chính bạn.** Đưa 2–5 bài tự viết, skill lập hồ sơ giọng (độ dài câu, từ nối, cách xưng, chính tả, dấu câu) rồi so bản sửa với hồ sơ đó.
- **Dạy nối ý, không chỉ dạy xóa.** Có phần riêng về câu đề – thuyết, phép thế, hư từ, văn dịch.
- **Khóa nghĩa.** Công cụ so bản gốc với bản sửa: số liệu, tên, mã hiệu, lời cấm, chữ "phải", giới hạn, điều kiện. Rơi hoặc thêm cái nào đều báo.
- **Dấu hiệu có số đo.** 84 dấu hiệu tiếng Việt và 17 dấu hiệu tiếng Anh, đối chiếu với hơn 50.000 văn bản người và AI viết; dấu hiệu nào số liệu không xác nhận thì ghi rõ là đừng tự động sửa.
- **Tiếng Anh và dịch.** 6 giọng tiếng Anh (mạng xã hội, email, README, báo cáo kỹ thuật, CV, học thuật), các lỗi người Việt hay mắc, chế độ dịch Việt – Anh hai chiều.
- **Câu mở bài tự kiểm.** Dưới mỗi bài có một dòng "Người lạ đọc câu đầu sẽ hiểu: ai, làm gì, với ai". Còn từ xúc phạm trong lời người viết thì phải sửa xong mới trả bài.
- **Sửa thẳng file Word** mà giữ nguyên chữ đậm, bảng, hình, đầu trang.
- **Nhẹ hơn.** Việc dò dấu hiệu giao cho script, mỗi lần chỉ mở đúng giọng cần dùng.
- 84 giọng, 16 chế độ, 17 ví dụ trước – sau, 60 bài kiểm thử.

**Không làm:** không bịa chi tiết cho bài nghe thật hơn (chỗ thiếu ghi `[cần bổ sung: …]`), không bảo đảm qua được máy dò AI, không viết hộ bài học sinh phải nộp lấy điểm (skill chỉ ra chỗ nghe như máy rồi hỏi gợi ý để em tự viết lại).

### Cách dùng

Dán văn bản rồi nói một trong các câu:

| Muốn | Nói |
|---|---|
| Sửa bài | "bớt giọng AI cho bài này", "viết lại cho tự nhiên" |
| Học giọng của bạn | "học giọng của tôi từ mấy bài này" |
| Chỉ chấm điểm | "bài này có giống AI viết không?" |
| Đoán AI nào viết | "bài này ChatGPT hay Gemini viết?" |
| Soát văn bản hành chính, Đảng | "kiểm tra công văn này đúng mẫu chưa" |
| Viết từ lời của bạn, để bớt bị bot báo | "tôi nói, bạn sắp lại", "bài này bị bot báo AI" |
| Học cách tự sửa | "chỉ chỗ sai, giải thích để tôi tự sửa" |
| Chuyển loại văn bản | "chuyển bài Facebook này thành thông báo của UBND xã" |
| Viết theo chức vụ | "viết lại như Chủ tịch xã giao việc" |
| Đổi cách xưng hô | "đổi tôi thành em, các bạn thành các anh chị" |
| Dịch | "dịch sang tiếng Anh gửi nhà cung cấp", "bản dịch này cứng quá, sửa lại" |
| Nhiều bản để chọn | "cho tôi bản trang trọng và bản thân mật" |
| Viết mới từ ý của bạn | "từ mấy ý này viết thành phần mở đầu luận văn", "viết giúp báo cáo thực tập, đây là nhật ký của em" |
| Thêm bài của bạn vào kho | "thêm hai báo cáo này vào kho của tôi", "gộp hai bản kho này" |
| Rút gọn, mở rộng | "rút còn 150 chữ", "viết dài hơn" |
| Sửa file Word | đính kèm file .docx, nói "sửa giọng AI, giữ nguyên định dạng" |
| Chọn giọng, mức sửa | thêm "giọng HC-03", "sửa mạnh", "sửa nhẹ" |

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

Dùng bản gọn hoặc bản một file thì tải thêm [humanizer-tieng-viet-kho.md](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-kho.md) để có kho đoạn mẫu. File zip và thư mục đã có sẵn kho.

Không công cụ nào tự cập nhật skill từ GitHub: khi có bản mới, tải gói mới và cài lại. Kho riêng và hồ sơ giọng là file bạn giữ, để ngoài thư mục skill, nên cài lại không mất.

### Cấu trúc

```
humanizer-tieng-viet/
├── SKILL.md                    quy trình 5 bước, chế độ, khi nào để nguyên
├── references/
│   ├── dau-hieu-nhanh.md       bảng dấu hiệu (sinh từ scripts/luat.json)
│   ├── dau-hieu-ai.md          giải thích và ví dụ nhóm A–F
│   ├── noi-y.md                nối ý, đề – thuyết, hư từ, nhóm K, viết nhất quán
│   ├── sua-sau.md              sửa sâu, nhóm I (khung bài, nhịp)
│   ├── kho/                    kho đoạn mẫu, mỗi loại văn bản một file; muc-luc.md chọn loại
│   │   └── them/               văn thật thêm sau, mỗi lần nhập là những file mới
│   ├── ho-so-giong.md          lập và dùng hồ sơ giọng, kho riêng
│   ├── giong-viet.md, giong/   danh mục 84 giọng, chi tiết từng môi trường
│   ├── tieng-anh.md, dich.md   tiếng Anh; dịch Việt – Anh
│   ├── chuc-vu-xung-ho.md      chức vụ, quan hệ, đại từ nhân xưng
│   ├── van-su-pham.md          giáo án, văn mẫu, nhận xét, sáng kiến
│   ├── bai-dang-mxh.md         Facebook, X, Zalo
│   ├── che-do.md               16 chế độ
│   ├── cham-diem.md, dau-hieu-nen-tang.md   chấm, truy nguồn, nhóm G, H
│   ├── vi-du-mau.md, so-loi.md 17 ví dụ; sổ lỗi trợ lý hay lặp
│   └── so-lieu-doi-chieu.md, nghien-cuu.md  số liệu và căn cứ
├── scripts/                    Python 3.8 trở lên, không cần cài thêm gì
│   ├── soat.py                 soát dấu hiệu, nhịp, khuôn lặp, chỗ viết lệch nhau
│   ├── so_sanh.py              khóa nghĩa, mức đổi, độ dài
│   ├── giong.py                mở đúng một giọng: quy tắc, đoạn mẫu, ví dụ
│   ├── kho.py                  mở kho theo loại văn bản; thêm, gộp kho riêng (tự che tên, chỉ viết nối)
│   ├── ho_so.py                lập hồ sơ giọng
│   ├── word.py                 xuất, ghi file Word giữ định dạng
│   ├── vanban.py               đọc file, tách câu (dùng chung)
│   └── luat.json               nguồn duy nhất của mọi dấu hiệu
└── evals/                      60 bài kiểm thử, không nằm trong gói cài

humanizer-tieng-viet-gon/       bản gọn một file: mau.md là khung, SKILL.md do build.py sinh
dist/                           gói đóng sẵn cho từng nền tảng
docs/cai-dat/                   hướng dẫn cài cho từng nền tảng
docs/nguon-kho.tsv              địa chỉ, giấy phép, năm của từng đoạn văn thật
scripts/                        build.py đóng gói; nhap_kho.py nhập một mẻ văn thật vào kho
tests/                          bài thử chạy trên mọi đoạn, mọi file; so-cai.json ghi mọi thứ đang có, mau-cu/ giữ file dạng cũ
AGENTS.md                       quy tắc khi sửa repo, cho người và AI
```

### Sửa skill rồi đóng gói lại

```bash
python3 scripts/build.py               # sinh lại bảng, bản gọn, số đếm trong README, đóng gói; mất mục nào thì dừng và báo
python3 -m unittest discover tests     # thử script, ví dụ mẫu và từng đoạn trong kho, mất vài phút
```

Thêm gì ở đâu, điều gì không được làm: xem [AGENTS.md](AGENTS.md). Báo **MẤT** mà không cố ý thì lấy lại bằng git; cố ý bỏ thì chạy `python3 scripts/build.py --bo "lý do"`.

Muốn biết bản mới có hơn bản cũ không thì chạy cả bộ lời nhắn với từng bản, lưu câu trả lời vào hai thư mục, rồi:

```bash
cd humanizer-tieng-viet/evals
python3 chay.py de loi-nhan/                          # viết ra từng lời nhắn
python3 chay.py cham ban-moi/                         # chấm phần máy chấm được
python3 chay.py chon-mu ban-cu/ ban-moi/ trang.html   # đọc hai bản, không biết bản nào cũ
```

Các bài trong `evals/ban-lam-thu/` do chính trợ lý viết skill làm, chỉ để kiểm công cụ, không phải bằng chứng skill tốt.

### Ghi công

Tham khảo hướng dẫn "Signs of AI writing" của WikiProject AI Cleanup (Wikipedia), skill [blader/humanizer](https://github.com/blader/humanizer) của Siqi Chen và [Aboudjem/humanizer-skill](https://github.com/Aboudjem/humanizer-skill) (đều giấy phép MIT).

Văn thật trong kho lấy thẳng từ nơi ghi trong [nguon-kho.tsv](docs/nguon-kho.tsv), hoặc qua các bộ dữ liệu mở [vietnamese-legal-documents](https://huggingface.co/datasets/th1nhng0/vietnamese-legal-documents) (CC BY 4.0), [FineWeb-2](https://huggingface.co/datasets/HuggingFaceFW/fineweb-2) (ODC-BY 1.0), [Common Pile](https://huggingface.co/common-pile) và [TyDiP](https://github.com/Genius1237/TyDiP).

Giấy phép: MIT cho mã, hướng dẫn và các đoạn tự soạn. Từng đoạn văn thật giữ giấy phép riêng ghi ở dòng nguồn của nó. Lịch sử thay đổi: [CHANGELOG.md](CHANGELOG.md).
