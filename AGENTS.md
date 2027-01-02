# Quy tắc khi sửa repo này

Cho cả người lẫn AI. Skill lớn lên bằng cách thêm, không bằng cách viết lại.

## Thêm cái gì thì thêm ở đâu

| Muốn thêm | Ở đâu (trong `humanizer-tieng-viet/`) | Cách |
|---|---|---|
| Đoạn mẫu có thật | `references/kho/them/` | `python3 scripts/nhap_kho.py me.jsonl`, một hay nhiều đoạn đều được; các ô cần điền ghi ở đầu file ấy. Mỗi lần là file mới, file cũ không đụng tới |
| Môi trường | `MOI_TRUONG` trong `scripts/kho.py` | viết nối tên mới vào cuối, kèm ít nhất 15 đoạn văn thật và những tên người ta hay gọi nơi ấy (`GOI_KHAC`) |
| Loại văn bản | `references/kho/<mã>.md` | một file mới, đủ năm mục như các file đang có, thêm mục khác thì được |
| Giọng | `references/giong/<nhóm>.md` | một mục `### MÃ. Tên` |
| Dấu hiệu AI | `scripts/luat.json` | một mục có mã mới; các bảng tự sinh |
| Bài kiểm thử | `evals/bo-bai.json` | một bài mới |
| Văn của bản mới, cho bot chấm | `evals/van-skill.json` | nối một bản mới vào cuối, ít nhất 12 bài viết theo đúng luật của bản ấy, rồi `python3 scripts/day_bot.py --nguoi c4.jsonl` |
| Tính năng cho script | `scripts/*.py` | viết bài thử trong `tests/` trước |

Gỡ một đoạn khỏi kho chung (người viết đòi lại, hoặc hóa ra không có quyền chép): `python3 scripts/nhap_kho.py --go <mã>`, mã là cột đầu `docs/nguon-kho.tsv`; rồi `python3 scripts/build.py --bo "lý do"`. Gỡ vì giấy phép thì ghi nơi ấy vào `KHONG_CHEP` trong `scripts/nhap_kho.py`.

Kho riêng và hồ sơ giọng của người dùng không bao giờ nằm trong repo này.

## Luật

1. **Không viết lại từ đầu.** Cần sửa lớn thì hỏi chủ repo trước, rồi làm từng phần, mỗi phần chạy được.
2. **Mã đã đặt thì giữ mãi**, không đổi, không dùng lại cho thứ khác. Bỏ một loại văn bản thì ghi mã cũ vào dòng "Tìm theo" của loại thay nó, để kho riêng của người dùng vẫn khớp.
3. **File người dùng đang cất phải đọc được mãi.** `tests/mau-cu/` giữ mẫu của từng đời; chỉ thêm mẫu mới, không sửa mẫu cũ.
4. **Không sửa tay file do máy sinh:** `dau-hieu-nhanh.md`, `scripts/may_do*.json`, `kho/muc-luc.md`, bảng trong `tieng-anh.md`, `humanizer-tieng-viet-gon/SKILL.md`, `dist/`, file zip. Sửa ở nguồn rồi chạy `build.py`.
5. **Script không được đè file của người dùng.** Ghi qua `vanban.thay_file` (cất bản cũ sang tên khác) hoặc `vanban.noi_file` (viết nối vào cuối).
6. **Dữ liệu nhiều thì vào kho,** đừng dồn vào `SKILL.md` (dưới 20.000 byte) hay file loại văn bản (dưới 9.000 byte). Script chỉ mở vài đoạn gần bài nhất.
7. **Chỉ chép văn bản được phép chép,** bỏ tên người thật, số điện thoại, chuyện nội bộ. Văn thật phải viết trước ngày 30/11/2022 (ChatGPT ra mắt), có giấy phép nằm trong `GIAY_PHEP` của `scripts/nhap_kho.py`, và phải đọc hết đoạn trước khi nhập. Giấy phép phải do chính người viết đặt: file LICENSE đứng tên họ, hoặc ghi ngay dưới bài. LICENSE đi kèm mẫu giao diện, thư viện (Creative Tim, Truffle, Minimal Mistakes…) không cho phép chép chữ của người viết. Bài báo ký tên, bài phát biểu, thư của người dân đăng trên cổng thông tin nhà nước thì không chép.
8. **Kiểm thử trên mọi mẫu, không lấy một mẫu làm đại diện.** Bài thử nào nói về đoạn mẫu, dấu hiệu, đề mục, file, bài kiểm thử thì phải chạy qua tất cả và nêu số đã chạy. Báo kết quả cho người dùng cũng nói rõ đã thử bao nhiêu trên bao nhiêu.
9. **Dấu hiệu báo nhầm người viết thì sửa luật, đừng bỏ đoạn văn.** Thêm câu bị báo nhầm và một câu AI cùng loại vào `KhongBaoNham` trong `tests/test_soat.py`, rồi mới sửa `luat.json`.

10. **Thêm đoạn vào kho hay đổi luật viết thì dạy lại bot** (`python3 scripts/lay_c4.py c4.jsonl`, rồi `python3 scripts/day_bot.py --nguoi c4.jsonl`). Bot bắt văn chatbot và bot tiếng Anh dạy bằng `python3 scripts/lay_ai.py ai.jsonl`, rồi `day_bot.py --ai ai.jsonl --nguoi c4.jsonl` và `day_bot.py --anh …`; có đời mô hình mới thì thêm nguồn vào `lay_ai.py`. File c4.jsonl, ai.jsonl để ngoài repo: chưa ai cho phép chép. Văn của bản mới lộ hơn bản cũ thì chưa phát hành. Đừng sửa bot cho dễ qua, sửa luật viết.

## Trước khi đẩy lên

```bash
python3 scripts/build.py               # sinh bảng, đổi số đếm trong README, đóng gói, ghi sổ
python3 -m unittest discover tests    # chạy qua từng đoạn, từng file, từng mục trong sổ, mất vài phút
```

- `build.py` báo **MẤT** nghĩa là một đoạn mẫu, dấu hiệu, đề mục, bài kiểm thử hoặc file từng có nay không còn, hoặc bị viết đè. Không cố ý thì lấy lại bằng git. Cố ý bỏ thì `python3 scripts/build.py --bo "lý do"`, lý do nằm lại trong `tests/so-cai.json`. Đừng xóa hay sửa tay file sổ đó; lập lại sổ từ đầu cũng bị báo, vì sổ cũ còn trong lịch sử git.
- Mỗi lần đẩy lên, GitHub tự chạy hai việc này (`.github/workflows/kiem-tra.yml`). Hiện dấu đỏ thì xem báo gì rồi sửa, đừng tắt.
- Tăng số phiên bản ở `SKILL.md`, `luat.json`, README, ghi vào `CHANGELOG.md`, gắn tag cho bản mới (`v4.3.0`).
- Không `git push --force`, không xóa nhánh `main`, không xóa tag cũ.
