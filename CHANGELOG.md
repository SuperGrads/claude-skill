# Lịch sử thay đổi

## humanizer-tieng-viet

### 4.7.0 (2027-01-02)

- **Bot thứ hai cho tiếng Việt** (`may_do_ai.json`): học văn chatbot trả lời thẳng, chưa qua skill. Bot cũ chỉ quen văn của skill nên gần như bỏ lọt loại này. `may_do.py` chấm bằng cả hai và nói rõ bài giống văn qua skill hay giống văn chatbot.
- Trên bài để riêng, trước → sau: ChatGPT 11 → 660 trong 865, Gemini 0 → 18 trong 30, Grok 0 → 6 trong 12, Claude 0 → 8 trong 23, luận văn do AI viết 1 → 639 trong 800.
- Bot tiếng Anh học thêm GPT-4.1, o3, Gemini 2.5, Grok 3 và 4, Claude 4 và các mô hình năm 2026. Mô hình 2026 mà bot chưa thấy: bắt 319/746 (43%), bản trước khoảng 13%.
- Báo nhầm người viết: C4 tiếng Việt 90 → 55 trong 3.108; bốn bộ khác 173 → 175 trong 3.200; tiếng Anh 86 → 25 trong 900. Riêng đoạn khóa luận tăng 28 → 84 trong 800, hơn nửa là đoạn vỡ chữ hoặc bảng biểu.
- Đổi lại, ngưỡng của bot bắt văn skill chặt hơn nên văn bản 4.4 bị bắt 101 → 88 trong 119.
- `scripts/lay_ai.py` lấy lại đúng dữ liệu ấy, `day_bot.py --ai` dạy bot thứ hai. Văn bản lấy về không nằm trong repo.

### 4.6.0 (2027-01-02)

- Bot tiếng Việt học thêm 1.418 đoạn người viết ngoài kho: hành chính, chính luận, báo chí, khoa học và giáo dục, văn chương, và nhiều nhất là văn nói chuyện ở diễn đàn, blog. Nguồn là C4 tiếng Việt (ODC-BY), gom tới năm 2020. Bỏ quảng cáo, bài chép lại, trang truyện dịch máy; trang nào đã dạy thì không dùng để thử.
- Trên 3.108 đoạn để riêng: báo nhầm 159 → 90. Trên 2.400 bài người viết của bốn bộ khác: 174 → 111. Văn AI của bản 4.4: bắt 97 → 101 trong 119 đoạn.
- `scripts/lay_c4.py` lấy lại đúng dữ liệu ấy; `day_bot.py --nguoi` dạy và in kết quả trên phần để riêng. Quên phần dữ liệu này thì `day_bot.py` dừng, không ghi đè.
- Kho thêm 14 đoạn văn bản, tin của cơ quan nhà nước: tuyển dụng 5, sáng kiến 4, tuyên truyền 3, tin bài 2.
- Đã xét mà không dùng: OSCAR (phải xin quyền truy cập), bài văn mẫu đạt giải (có bản quyền, nhiều câu sáo), VTB/VLSP (để phân tích ngữ pháp).

### 4.5.0 (2027-01-02)

**Vì sao bài qua skill vẫn bị bot báo AI**

- Đo bằng bốn kiểu bot: bot đếm từ sáo, bot đo câu dễ đoán, bot nơ-ron học từ AI khác đều gần như không bắt được văn của bản 4.4; bot đã học văn của skill thì bắt hơn 8 phần 10. Skill xóa được giọng AI cũ nhưng để lại một giọng riêng: thiếu "và, các, những, thực hiện", thừa "chỗ, lúc, hôm, lần" và con số.

**Thêm**

- Chế độ 16, **Viết cùng**: người dùng nói thô, AI chỉ sắp lại. `so_sanh.py loi-tho.txt bai.txt --viet-cung` đo phần chữ của người dùng còn trong bài, cần từ 85%.
- `may_do.py`: con bot chấm thử, chỉ ra câu lộ nhất để người dùng nói lại. Dạy bằng `scripts/day_bot.py`, chấm chéo trên mọi đoạn tiếng Việt của kho. `evals/van-skill.json` giữ văn của từng bản; bản mới lộ hơn bản cũ thì bài thử trượt.
- Dấu hiệu K9 (thiếu chữ thường) và K10 (tật của chính skill).
- Tiếng Anh: `may_do.py` có bot riêng (`may_do_en.json`, dạy bằng `day_bot.py --anh` từ hai bộ dữ liệu RAID và FAIDSet, giấy phép MIT); dấu hiệu EN17 bắt khuôn "not X. It's Y" lặp lại mà hai vế nằm ở hai câu.

**Đổi**

- `kho.py`, `giong.py` và các bản một file chỉ đưa văn người thật cho AI bắt chước. Đoạn AI soạn vẫn còn đủ trong kho, xem bằng `--mau-ai`.
- Chỉ sửa sâu một vòng; câu còn nghe như máy thì nhờ người dùng nói lại.
- Tên nơi làm ví dụ trong bài thử và trong file này đổi sang tên đặt ra.

### 4.4.0 (2026-12-28)

**Thêm văn thật ở những chỗ mỏng**

- Nhập thêm 320 đoạn người viết thật, viết trước ngày 30/11/2022, dồn vào các loại và các nơi còn ít. Báo cáo thực tập 3 → 24 đoạn, phát biểu 10 → 29, bài thu hoạch 7 → 21, nhận xét học sinh và sinh viên 9 → 22, sáng kiến 9 → 18, bài báo khoa học 11 → 26, đồ án kỹ thuật 16 → 31. Điện lực 22 → 89, nhà máy 27 → 56, xã phường 27 → 55, công đoàn và đoàn thể 15 → 33, báo chí 19 → 34, chi bộ 16 → 31.
- Lần đầu có văn thật cho chín giọng: nghị quyết chi bộ (DG-01), kiểm điểm (DG-04), bài thu hoạch nghị quyết (DG-07), quảng cáo, vận động (CN-06), quy định nội bộ (DN-06), phát biểu cộng đồng (DS-04), kịch bản video (DS-08), biên bản kiểm tra (HC-07), học sinh lớp 8–9 (GD-05).
- Nhận thêm văn bản của Đảng, Mặt trận, công đoàn, đoàn thể, hội: theo Điều 8 Nghị định 17/2023/NĐ-CP, văn bản hành chính của các tổ chức này không thuộc đối tượng bảo hộ, như văn bản nhà nước.

**Gỡ 23 đoạn không có quyền chép**

- Soát lại từng nơi lấy văn trên GitHub và blog: ai đứng tên trong giấy phép, có phải người viết không. Gỡ 16 đoạn ở năm dự án sinh viên mà file LICENSE là của mẫu giao diện hoặc thư viện, 4 đoạn ở một blog ghi cấm sửa và cấm dùng kiếm tiền, 3 đoạn ở trang giới thiệu một câu lạc bộ chỉ cho phép chép các bài đăng. Các nơi này ghi trong `KHONG_CHEP`, `nhap_kho.py` sẽ từ chối nếu ai nhập lại.
- Một đoạn còn sót tên nhà máy: che rồi nhập lại.
- `nhap_kho.py --go <mã>`: gỡ một đoạn khi người viết đòi lại, các đoạn khác giữ nguyên từng chữ.

**Mở kho ra thấy đúng thứ cần**

- `kho.py` đưa đoạn đúng giọng của loại ra trước, mỗi giọng một đoạn, rồi mới tới đoạn khác. Bản cũ chỉ rải theo nơi: mở "bản kiểm điểm" ra chuyện thẻ bảo hiểm, mở "nhận xét học bạ" ra kế hoạch tuyển sinh. Bản một file cho AI không chạy được mã cũng chọn theo cách này.
- `--ve` và `--moi-truong` hiểu tên nơi gọi như ngoài đời: "nhà máy nhiệt điện Sông Đá", "trạm y tế xã", "trường cấp 2", "tòa soạn". Bản cũ chỉ nhận đúng tên môi trường trong bảng. Gõ cả nơi lẫn việc thì xếp theo việc, đoạn ở nơi ấy được ưu tiên.

**Che tên**

- Chữ chỉ ngành không còn bị cắt đôi: "Tổng công ty Công nghiệp…" từng ra "Tổng công ty [tên] nghiệp…"; tương tự với Dầu khí, Phát điện, Công nghệ, Tự động hóa, Đa khoa và gần 100 chữ khác, phần lớn lấy từ tên đơn vị trong gần 32.000 văn bản thật.
- Tên đứng sau hai chữ ngành nối bằng "và" ("Công ty Cổ phần Thương mại và Dịch vụ …") trước đây để lọt, nay che.
- "Bác Hồ", "trẻ em Việt Nam", "sông Hoàng Hà", "Ngân hàng CSXH" không bị che nhầm nữa.

### 4.3.0 (2026-12-28)

**Kho văn thật rộng gấp 10**

- Nhập thêm 1.469 đoạn người viết thật, tất cả viết trước ngày 30/11/2022. Kho có 1.618 đoạn, trong đó 1.494 đoạn văn thật, đủ 33 loại văn bản, 25 môi trường. File cũ trong kho giữ nguyên, phần thêm nằm ở `references/kho/them/`.
- Đoạn nào cũng ghi nguồn, giấy phép và nơi ra đời; địa chỉ đầy đủ ở `docs/nguon-kho.tsv`. Tên người đã che, lỗi gõ thấy rõ đã sửa, còn lại chép nguyên văn.
- `kho.py --ve "bệnh viện"` lấy đúng đoạn của môi trường ấy; không nói gì thì mỗi nơi một đoạn. `giong.py` in thêm hai đoạn văn thật cùng giọng. Mục lục có bảng môi trường cho AI không chạy được mã.
- `scripts/nhap_kho.py`: nhập một mẻ văn thật. Kiểm từng đoạn về nguồn, giấy phép, năm, tên riêng, độ dài, trùng lặp; sai một đoạn thì gọi tên đoạn đó và không ghi gì. Đây là cửa duy nhất vào kho chung.
- Bài thêm vào kho riêng ghi được nơi nó ra đời (`--moi-truong "điện lực"`), để sau tìm theo nơi.

**Kiểm trên mọi mẫu**

- `tests/test_toan_kho.py` chạy qua từng đoạn trong kho, từng loại, từng file, từng mục trong sổ cái, thay cho cách thử trên một đoạn đại diện. Thêm đoạn mới thì đoạn đó tự được kiểm.
- 59 bài kiểm thử: nay bài nào cũng phải có bản làm thử, và bản làm thử nào cũng phải đạt.

**Sửa, nhờ chạy trên mọi mẫu mới thấy**

- `soat.py` chặn nhầm người viết: "dữ liệu huấn luyện", "là một mô hình ngôn ngữ" trong đồ án; chữ Nhật, chữ Hán trong ngoặc; "hy vọng bài viết giúp ích" của người viết blog; "nếu bạn cần tài liệu mình sẽ gửi" trong thư; "câu hỏi hay thắc mắc"; "chỉ tiêu [22]". Luật có thêm ô `khong`: từ dùng đúng nghĩa đen ("ngọn lửa" trong báo cáo cháy, "thiết bị giám sát hành trình") thì bỏ qua. Đo lại trên sáu bộ bài AI viết (báo và khóa luận), mức bắt được gần như giữ nguyên (lệch nhiều nhất nửa điểm phần trăm).
- Che tên trong kho riêng: chữ thường bị che nhầm thành tên ("em đã gửi" thành "em [tên] gửi"), chữ cuối đoạn trước nối với chữ đầu đoạn sau, tên ngành sau "Công ty" bị cắt đôi ("Công ty Xi măng…").
- `kho.py them` làm rơi dấu "[…]" đứng riêng trong bài người dùng.
- `build.py` sập khi mất đoạn mẫu mà bản gọn đang dùng; nay gọi tên đoạn bị mất.
- Gói cho Perplexity giữ dưới 100 file, là mức Perplexity cho phép.

### 4.2.0 (2026-12-27)

**Sửa lỗi làm mất dữ liệu**

- `kho.py them` viết lại cả file kho riêng mỗi lần thêm, nên ghi chú và mục người dùng tự gõ bị mất (bản 4.1.0). Nay chỉ viết nối vào cuối, theo đúng bảng mã và kiểu xuống dòng của file.
- `ho_so.py -o` đè lên hồ sơ cũ, mất phần điền tay (có từ 4.0.0). Nay chép phần đó sang, bản cũ cất thành `.cu-1`; lập lại từ ít bài hơn lần trước thì báo.
- `word.py` và bộ kiểm thử không đè bản đang sửa dở, bài đã làm.

**Mới**

- **Kho lớn vẫn đọc gọn:** `--ve` chọn đoạn gần bài đang viết nhất, `--so` để xem thêm. Kho 10.000 đoạn (5 MB) mở dưới một giây, in ra khoảng 1.500 chữ, bằng kho 100 đoạn.
- **`kho.py gop`:** gộp nhiều bản kho riêng, đoạn trùng chỉ giữ một, ghi chú giữ đủ. Cuộc trò chuyện mới mà chưa có kho cũ thì `them` lập file mang tên theo ngày giờ, để người dùng lưu về không đè lên kho đang cất.
- Kho riêng có thể là một thư mục, mỗi lần thêm một file. Đoạn tự dán không có đề mục cũng đọc được; mục không rõ loại thì báo tên, không im lặng bỏ qua. Không cho cất kho riêng trong thư mục skill.
- **Kho chung thêm bằng file mới** (`references/kho/them/`), file của từng loại giữ nguyên; trong gói cài gộp lại mỗi loại một file để không vượt số file công cụ cho phép.
- **Sổ cái** (`tests/so-cai.json`): `build.py` dừng và gọi tên khi một đoạn mẫu, dấu hiệu, đề mục, bài kiểm thử hay file biến mất hoặc bị viết đè, và khi file do máy sinh bị sửa tay. Lập lại sổ từ đầu cũng bị báo, vì so với cả lịch sử git. GitHub tự chạy phần kiểm này mỗi lần có thay đổi được đẩy lên. Số đếm trong README và hướng dẫn cài tự đổi theo dữ liệu.
- Thêm bài kiểm thử về việc người dùng quên gửi kho cũ (59 bài).
- `AGENTS.md`: quy tắc cho người và AI sửa repo. `tests/mau-cu/`: mẫu file của từng đời, bản sau phải đọc được.

### 4.1.0 (2026-12-27)

**Mới**

- **Kho đoạn mẫu** (`references/kho/`): 33 loại văn bản, 149 đoạn, từ luận văn, đồ án, báo cáo tới công văn, email, bài đăng. Mỗi loại một file gồm cách người viết đi bài, điều cần hỏi trước khi viết, khung câu, đoạn mẫu, chỗ AI hay lộ. Loại không có trong kho thì chọn theo việc văn bản phải làm (`kho/muc-luc.md`). Thay `doan-mau.md`; 14 đoạn cũ nằm trong kho.
- 25 đoạn là văn thật: 23 đoạn từ văn bản hành chính ban hành 2004–2016, 2 đoạn tiếng Anh từ báo cáo GAO, đều ghi nguồn. 124 đoạn do AI soạn, trong đó email, giáo án, biên bản, nhận xét học sinh chưa có bộ văn người viết để đối chiếu số đo; đã kiểm không trùng câu với các bộ khóa luận, báo, diễn đàn dùng để đo.
- **Kho riêng** (`scripts/kho.py them`): thêm bài thật của người dùng, tự che tên người, đơn vị, địa danh cấp xã, số liên lạc; đoạn trông giống AI viết thì bỏ qua và báo.
- `dist/humanizer-tieng-viet-kho.md`: kho gộp một file, đặt cạnh bản gọn hoặc bản một file.
- Chế độ Soạn theo giọng nhận cả "viết giúp báo cáo, luận văn…": hỏi gộp điều còn thiếu một lần, viết từng phần, không thêm kết quả hay nguồn trích.
- Thêm 6 bài kiểm thử về viết mới (58 bài), bài thử tự động cho kho.
- Số liệu mới: văn học thuật của người và AI khác nhau ở cách đi bài (`so-lieu-doi-chieu.md`).

**Sửa**

- `soat.py` coi trích dẫn số như [4] trong luận văn, bài báo là vết của công cụ AI và chặn trả bài. Nay chỉ tính ở các loại văn bản khác.

### 4.0.0 (2026-12-26)

**Mới**

- **Hồ sơ giọng đứng ở bước 1** (`ho-so-giong.md`, `scripts/ho_so.py`): đo thói quen từ bài tự viết, bản sửa so với chính người đó.
- **Nối ý** (`noi-y.md`): câu đề – thuyết, năm cách nối câu, hư từ, viết nhất quán; thêm 8 dấu hiệu cú pháp (nhóm K).
- **14 đoạn văn mẫu dài** (`doan-mau.md`) thay cho các câu mẫu quá ngắn.
- **Khóa nghĩa** (`scripts/so_sanh.py`): báo khi rơi hoặc thêm số liệu, tên, mã hiệu, lời cấm, "phải", giới hạn, điều kiện.
- **Tiếng Anh viết lại** (6 giọng, 16 dấu hiệu, 18 lỗi người Việt hay mắc) và chế độ **Dịch** (`dich.md`).
- **Sửa file Word** giữ định dạng (`scripts/word.py`); mọi script đọc được .docx.
- `giong.py` mở đúng một giọng kèm đoạn mẫu và ví dụ, khỏi đọc cả file.
- **Câu mở bài tự kiểm** (E5): dưới mỗi bài có một dòng "Người lạ đọc câu đầu sẽ hiểu: ai, làm gì, với ai, vì sao". `soat.py` in riêng hai dòng đầu, và báo "PHẢI SỬA TRƯỚC KHI TRẢ BÀI" khi còn từ xúc phạm trong lời người viết, nền tảng làm người ("Facebook chửi") hoặc dấu vết kỹ thuật. Danh sách từ chỉ bắt được một phần: thử 19 câu hỏng mới viết, máy bắt 5.
- **Chặn nêm khẩu ngữ quá tay** (I9): mức trần cho *mà, rồi, thì, hẳn…* và từ đệm lặp ba lần trong một đoạn, đo từ bài người viết.
- **Bài nhận định thị trường** (DS-10): báo dồn số liệu, lặp đơn vị (I11), đủ bộ khung quen (I12), kết bằng câu hỏi chọn A hay B.
- **Bài về người thật, chuyện đang nóng** (`bai-dang-mxh.md`): dò diễn biến mới, thuật lại đúng mức, không biến điều đoán thành sự thật, chê việc chứ không chê người đọc.
- **52 bài kiểm thử** có văn bản thật, máy chấm được một phần, kèm trang chọn mù; thêm bài thử tự động cho script và ví dụ mẫu (`tests/`).

**Sửa sai của bản cũ**

- Ví dụ 5, 9, 10, 11, 13 có chi tiết bản gốc không đưa (số lần, nguyên nhân, hạn, tên phòng…). Viết lại cả 17 ví dụ, có bài thử chặn việc này.
- Bản gọn ghi 0–20 điểm là "đọc như người viết". Đã bỏ: điểm thấp không kết luận được ai viết.
- Tách câu sai ở "ThS.", "TP.", "v.v."; coi 24,30 và 24,3 là hai số khác nhau.
- Gạch ngang dài bị coi là dấu hiệu AI trong tiếng Việt: đo lại thì báo người viết dùng nhiều hơn.
- Bản cũ dặn AI làm hộ cả bài phải nộp rồi chỉ thêm một dòng nhắc. Nay bài học sinh, sinh viên phải nộp lấy điểm chuyển sang chế độ Học viết.

**Gọn lại**

- `SKILL.md` từ 20,9 KB còn khoảng 11 KB. Mọi dấu hiệu nằm ở một nguồn `scripts/luat.json`; bảng tra nhanh, bảng tiếng Anh, bản gọn đều sinh từ đó.
- `soat.py` thay `do_giong.py` và `do_lap.py`; `so_sanh.py` thay `do_thay_doi.py`. Bộ bài thử cũ `evals.json` nhập vào `bo-bai.json`.
- Số liệu đo lại trên năm bộ văn bản (`so-lieu-doi-chieu.md`), có thêm khóa luận và nhóm bài người viết rồi AI sửa.

### Hướng dẫn cho ChatGPT Go (2026-12-26) – nội dung skill giữ nguyên 3.7.1

- Thêm `docs/cai-dat/chatgpt-go.md`: cách kiểm tra tài khoản Go có Skills chưa, và cách dùng bản gọn trong Project khi chưa có. Trang ChatGPT chung dẫn sang trang này.

### 3.7.1 (2026-12-22)

- `do_lap.py` so thêm kiểu mở bài giữa nhiều bài; sổ lỗi thêm khuôn "mở bài nào cũng bằng mốc giờ", phát hiện khi sửa thử ba bài liền.

### 3.7.0 (2026-12-22)

- **Bỏ các quy tắc ép khung nhịp** ("chen câu ngắn 4–8 chữ", "chỗ khác để cụt"). Hình dạng câu do nội dung quyết định; mỗi thủ pháp dùng một lần trong bài.
- Thêm **sổ lỗi lặp** (`references/so-loi.md`): thấy một lỗi thì gọi tên khuôn, tìm mọi chỗ cùng khuôn, sửa mỗi chỗ một cách, tránh ở các bài sau.
- Thêm `scripts/do_lap.py` dò khuôn lặp trong bài vừa viết và so với bài trước, mốc lấy từ bài người thật.
- Thêm dấu hiệu I13: câu nhãn mở đoạn, câu chuyển ý cụt.

### 3.6.1 (2026-12-22)

- **Sửa lỗi cắt cụt bài:** khi sửa phải giữ đủ ý và 75–120% độ dài bản gốc. Chỉ rút ngắn khi người dùng nhờ; muốn bỏ ý nào thì đề xuất.
- `do_thay_doi.py` kiểm thêm độ dài, bài mất nội dung thì không đạt (thêm `--rut-gon` khi được nhờ rút ngắn).
- Viết lại ví dụ 14, 15 cho đủ ý; thêm 1 bài kiểm thử.

### 3.6.0 (2026-12-22)

- **Đính chính 3.5.0:** mốc "quá 38 từ khẩu ngữ là giả giọng" sai, vì lấy từ bộ bài nhiều tin chép lại. Đo lại trên bài diễn đàn tự viết: người thật trung bình 34, tới 62 vẫn thường. Sửa I9, `do_giong.py`, ví dụ 14, bản gọn. Thêm cảnh báo ngược: bài cá nhân quá khô.
- Thêm `references/nghien-cuu.md`: các nghiên cứu về giọng văn AI và điều rút ra.
- **Xin chất liệu bằng ba câu hỏi nhanh** (nghiêng về đâu, đang làm gì hoặc đã nói gì, câu mở đầu tự gõ) và giữ nguyên câu mở đầu của người dùng.
- DS-10 viết lại theo bài trade thật của người Việt: tách kèo với nhận định, cách ghi giá, điều gì làm bài giống người thật.
- Ví dụ 15 thêm bản có chất liệu của người viết; thêm 1 bài kiểm thử.

### 3.5.0 (2026-12-22)

- **Hiệu chỉnh bằng số liệu thật** (`references/so-lieu-doi-chieu.md`): báo người viết, báo AI viết lại, bài Facebook trước thời ChatGPT.
- **Hạ mức các dấu hiệu không được xác nhận:** "rất", "vô cùng", "tiến hành", "tóm lại", "sở hữu", "được… bởi", dấu hai chấm, "chứ không". Thêm các cụm AI hay viết mà bản cũ bỏ sót.
- **Sửa hướng dẫn sai về nhịp:** không chặt mọi câu cho ngắn; người viết có câu trên 35 chữ.
- Nhóm I thêm 4 dấu hiệu: **I9 khẩu ngữ diễn**, I10 câu nào cũng vừa vặn, I11 sai quy ước nơi đăng, I12 cùng khung qua nhiều bài.
- Thêm `scripts/do_giong.py` so bài với văn người thật.
- Thêm giọng **DS-10** nhận định coin, chứng khoán, forex (79 giọng).
- Chấm điểm báo hai điểm riêng (từ ngữ; khung và nhịp); bỏ kết luận "đọc như người viết" khi bài chỉ sạch từ sáo; số liệu cụ thể không còn được coi là bằng chứng người viết.
- Ưu tiên chữ thật của người dùng: bài mẫu, nháp thô, hồ sơ giọng.
- Thay ví dụ 14 (bản cũ mắc lỗi I9), thêm ví dụ 15, 2 bài kiểm thử; cập nhật bản gọn 3.5.0-gon.

### 3.4.1 (2026-12-22)

- `do_thay_doi.py` đo thêm mạch bài (chữ cũ giữ đúng thứ tự cũ), bắt kiểu sửa chỉ tách câu mà 3.4.0 cho lọt.
- Chế độ Chấm luôn soi nhóm I, không kết luận "đọc như người viết" chỉ vì bài sạch từ sáo.
- Bài đăng: thêm dấu hiệu dồn số liệu.

### 3.4.0 (2026-12-22)

- Sửa lỗi "sửa xong gần như không đổi" với bài do Claude và các mô hình mới viết.
- Thêm `references/sua-sau.md`: 8 dấu hiệu cấu trúc (**nhóm I**), quy trình viết lại từ ý, ngưỡng thay đổi, cách xin chất liệu thật.
- **Sửa sâu tự bật** khi bản gốc do AI viết, kể cả bài trợ lý vừa viết trong cùng cuộc trò chuyện. Lối thoát "ít dấu hiệu thì trả nguyên văn" chỉ còn cho bài người viết hoặc không rõ nguồn.
- Bước rà soát thêm Lượt 0 đo mức thay đổi, có công cụ `scripts/do_thay_doi.py`. Cho phép đổi thứ tự trình bày ý (trước đây bị cấm).
- Thêm ví dụ 14, 2 bài kiểm thử; cập nhật bản gọn 3.4.0-gon.

### 3.3.0 (2026-12-14)

- Thêm 3 giọng kỹ thuật (78 giọng): **KT-09** báo cáo phân tích kỹ thuật (nguyên nhân gốc, đánh giá tình trạng, xu hướng thông số; tách dữ kiện với nhận định, 4 mức chắc chắn), **KT-10** thuyết minh, tờ trình, so sánh phương án kỹ thuật (bảng so sánh cùng tiêu chí, giả định, đổi vai theo người nhận), **KT-11** slide và lời thuyết trình kỹ thuật (tiêu đề slide là câu kết luận).
- Thêm dấu hiệu AI riêng cho phân tích, phương án, slide kỹ thuật; ví dụ 13; 2 bài kiểm thử; cập nhật bản gọn 3.3.0-gon.
- Ví dụ được viết từ kinh nghiệm thực tế nhưng đã bỏ tên nhà máy, mã thiết bị, số seri và giá trị cài đặt.

### 3.2.0 (2026-12-14)

- Thêm dấu hiệu **A9 – câu đồng tình rỗng mở đầu** ("Đúng chuyện đó.", "Đúng vậy.", "Chính xác.", "Chuẩn luôn."…), có ngoại lệ cho tin nhắn thân mật.
- Sửa **B3 – nhịp câu đều** thành hai chiều: thêm dạng **câu ngắn đều** (chuỗi câu 3–8 chữ cùng khuôn), cách đo nhanh và cách sửa ngược chiều (gộp bằng quan hệ thật, thêm câu phức) để không chen thêm câu ngắn vào bài vốn đã toàn câu ngắn.
- Cập nhật bản gọn (3.2.0-gon), danh sách dấu hiệu hay sót, bảng thay thế; thêm 1 bài kiểm thử.

### Hướng dẫn cài theo nền tảng (2026-12-14)

- Thêm `docs/cai-dat/`: hướng dẫn riêng cho Claude, Claude Code, ChatGPT, Gemini, Grok, Google Antigravity, Perplexity, Meta Muse và công cụ khác; README chính chỉ còn bảng dẫn tới từng hướng dẫn.
- Sửa đường dẫn cài trên Claude thành Customize → Skills.

### Bản rút gọn 3.1.0-gon (2026-12-14)

- Thêm skill `humanizer-tieng-viet-gon` (khoảng 3.600 chữ, một file): quy trình, 10 chế độ chính, dấu hiệu mạnh H và A, tóm tắt dấu hiệu vừa, bảng nền tảng AI, quy ước văn bản hành chính, các giọng hay dùng (giáo dục, hành chính, chi bộ, công ty, kỹ thuật, mạng xã hội, đơn từ), chức vụ và xưng hô, thang điểm, 4 ví dụ. Dành cho Meta Muse và công cụ giới hạn độ dài.
- `scripts/build.py` tạo thêm `dist/humanizer-tieng-viet-gon.md`.

### Gói phát hành (2026-12-14) – nội dung skill giữ nguyên 3.1.0

- Thêm gói cho Perplexity Computer (`dist/humanizer-tieng-viet-perplexity.zip`, SKILL.md ở gốc file zip).
- Thêm bản gộp một file (`dist/humanizer-tieng-viet-mot-file.md`) cho Meta Muse và các công cụ chỉ nhận một file.
- Thêm `scripts/build.py` để tạo lại cả 3 gói; README thêm hướng dẫn cài cho Perplexity và Muse.

### 3.1.0 (2026-12-12)

- Hiệu chỉnh bằng 3 văn bản thật của UBND cấp tỉnh (12/2026): thêm mục "Đặc điểm của văn bản thật: không phải giọng AI" vào `giong/hanh-chinh-nha-nuoc.md` (cụm từ công thức, chuỗi vế ở phần nguyên tắc – yêu cầu, "bảo đảm", số có số 0 đứng trước, cách ghi ngày và thời hạn, viết tắt, "./.", tên cơ quan sau sắp xếp, cách ký TM./KT./TL., nơi nhận).
- HC-01 thêm kiểu công văn truyền đạt ý kiến chỉ đạo; HC-04 thêm bố cục kế hoạch triển khai và bảng phụ lục nhiệm vụ; HC-05 thêm bố cục quyết định ban hành kèm quy chế.
- B1, C2 có ngoại lệ cho quy ước văn bản hành chính, Đảng; thang chấm điểm bỏ qua quy ước thể loại; SKILL.md thêm vào mục "Khi nào không sửa".
- Thêm ví dụ 12 (công văn truyền đạt ý kiến chỉ đạo) và 2 bài kiểm thử.

### 3.0.0 (2026-12-12)

- Thêm `dau-hieu-nen-tang.md`: 7 dấu vết kỹ thuật (nhóm H) và thói quen của 10 loại nền tảng (nhóm G: ChatGPT, Gemini/AI Overview, Grok, Claude, Copilot, DeepSeek/Qwen, Meta AI, Perplexity, dịch máy, content SEO), kèm bảng đoán nghiêng và mức tin cậy.
- Giọng văn tăng từ 7 lên 75, có mã, chia 8 môi trường trong thư mục `references/giong/`; `giong-viet.md` thành danh mục, có bảng đối chiếu mã cũ.
- Thêm `chuc-vu-xung-ho.md`: 5 hướng quan hệ, giọng theo chức vụ, hệ đại từ nhân xưng theo môi trường, quy tắc đổi xưng hô, ví dụ một nội dung sáu vai.
- Chế độ tăng từ 4 lên 14 (`che-do.md`): thêm Truy nguồn, Soát thể thức, Học viết, Chuyển giọng, Đổi vai, Đổi xưng hô, Nhiều phương án, Soạn theo giọng, Rút gọn/Mở rộng, Hồ sơ giọng.
- Cập nhật căn cứ: Nghị định 30/2020/NĐ-CP, Quy định 399-QĐ/TW, Hướng dẫn 05-HD/VPTW (thay 36-HD/VPTW), chính quyền địa phương hai cấp.
- Thêm quy tắc không sửa thành phần thể thức, thuật ngữ chính trị và chuyên ngành; không làm mềm phiếu thao tác.
- Thang chấm điểm tính thêm nhóm G, H và dấu hiệu riêng của môi trường; thêm mẫu báo cáo Truy nguồn.
- Thêm 4 ví dụ (công văn UBND xã, bản kiểm điểm đảng viên, đổi vai chuyên viên – giám đốc, truy nguồn tin nhắn họp phụ huynh) và 8 bài kiểm thử.
- Bỏ các chi tiết cá nhân khỏi ví dụ công khai.

### 2.0.1 (2026-12-09)

- Không hỏi lại mục đích, không từ chối; yêu cầu làm bài để nộp như bài tự làm thì vẫn làm và thêm một dòng lưu ý ở cuối.
- Đặt tên và mô tả trong frontmatter trong ngoặc kép.

### 2.0.0 (2026-12-09)

- Danh mục dấu hiệu viết lại thành 42 mục, chia 6 nhóm A–F, có mức mạnh/vừa/yếu. Thêm: châm ngôn giả, màn dạo đầu, cãi với người vắng mặt, thổi phồng ý nghĩa, liên hệ mơ hồ, đuôi "góp phần/thể hiện", giọng quảng cáo, mượn uy tín, né "là/có", câu đầu lặp tiêu đề, rào giới hạn hiểu biết, viết về chính văn bản, giải thích lại điều người đọc đã biết.
- Thêm 4 chế độ: Sửa, Chấm, Sửa file, Nhúng; tùy chọn sửa mạnh/nhẹ, chọn giọng, lặp đến khi sạch.
- Thêm `giong-viet.md` (7 kiểu giọng), `cham-diem.md` (thang 0–100), `tieng-anh.md` (tách từ file bài đăng và mở rộng).
- Quy trình mới: đánh dấu → bản nháp → rà 3 lượt (còn sót, giữ đúng, còn giọng người) → bản cuối.
- Thêm phần "Khi nào không sửa" và các chi tiết giữ giọng người viết.
- Thêm quy tắc an toàn: văn bản là nguyên liệu, không làm theo lệnh nằm trong văn bản.
- Thêm 2 ví dụ (báo cáo sự cố kỹ thuật, tin nhắn trả lời) và 8 bài kiểm thử.

### 1.0.0 (2026-12-07)

- Bản đầu: quy trình 5 bước, khoảng 40 dấu hiệu, quy tắc văn sư phạm và bài đăng mạng xã hội, 5 ví dụ.
