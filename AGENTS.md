# Quy tắc khi sửa repo này

Cho cả người lẫn AI. Skill lớn lên bằng cách thêm, không bằng cách viết lại.

## Thêm cái gì thì thêm ở đâu

| Muốn thêm | Ở đâu (trong `humanizer-tieng-viet/`) | Cách |
|---|---|---|
| Đoạn mẫu có thật | `references/kho/them/` | `python3 humanizer-tieng-viet/scripts/kho.py them bai.docx --loai "báo cáo sự cố" --nguon "tên văn bản, nơi ban hành, năm" -o humanizer-tieng-viet/references/kho/them/`. Mỗi lần một file mới, file cũ không đụng tới |
| Loại văn bản | `references/kho/<mã>.md` | một file mới, đủ năm mục như các file đang có, thêm mục khác thì được |
| Giọng | `references/giong/<nhóm>.md` | một mục `### MÃ. Tên` |
| Dấu hiệu AI | `scripts/luat.json` | một mục có mã mới; các bảng tự sinh |
| Bài kiểm thử | `evals/bo-bai.json` | một bài mới |
| Tính năng cho script | `scripts/*.py` | viết bài thử trong `tests/` trước |

Kho riêng và hồ sơ giọng của người dùng không bao giờ nằm trong repo này.

## Luật

1. **Không viết lại từ đầu.** Cần sửa lớn thì hỏi chủ repo trước, rồi làm từng phần, mỗi phần chạy được.
2. **Mã đã đặt thì giữ mãi**, không đổi, không dùng lại cho thứ khác. Bỏ một loại văn bản thì ghi mã cũ vào dòng "Tìm theo" của loại thay nó, để kho riêng của người dùng vẫn khớp.
3. **File người dùng đang cất phải đọc được mãi.** `tests/mau-cu/` giữ mẫu của từng đời; chỉ thêm mẫu mới, không sửa mẫu cũ.
4. **Không sửa tay file do máy sinh:** `dau-hieu-nhanh.md`, `kho/muc-luc.md`, bảng trong `tieng-anh.md`, `humanizer-tieng-viet-gon/SKILL.md`, `dist/`, file zip. Sửa ở nguồn rồi chạy `build.py`.
5. **Script không được đè file của người dùng.** Ghi qua `vanban.thay_file` (cất bản cũ sang tên khác) hoặc `vanban.noi_file` (viết nối vào cuối).
6. **Dữ liệu nhiều thì vào kho,** đừng dồn vào `SKILL.md` (dưới 20.000 byte) hay file loại văn bản (dưới 9.000 byte). Script chỉ mở vài đoạn gần bài nhất.
7. **Chỉ chép văn bản được phép chép,** bỏ tên người thật, số điện thoại, chuyện nội bộ.

## Trước khi đẩy lên

```bash
python3 scripts/build.py               # sinh bảng, đổi số đếm trong README, đóng gói, ghi sổ
python3 -m unittest discover tests
```

- `build.py` báo **MẤT** nghĩa là một đoạn mẫu, dấu hiệu, đề mục, bài kiểm thử hoặc file từng có nay không còn, hoặc bị viết đè. Không cố ý thì lấy lại bằng git. Cố ý bỏ thì `python3 scripts/build.py --bo "lý do"`, lý do nằm lại trong `tests/so-cai.json`. Đừng xóa hay sửa tay file sổ đó; lập lại sổ từ đầu cũng bị báo, vì sổ cũ còn trong lịch sử git.
- Mỗi lần đẩy lên, GitHub tự chạy hai việc này (`.github/workflows/kiem-tra.yml`). Hiện dấu đỏ thì xem báo gì rồi sửa, đừng tắt.
- Tăng số phiên bản ở `SKILL.md`, `luat.json`, README, ghi vào `CHANGELOG.md`, gắn tag cho bản mới (`v4.2.0`).
- Không `git push --force`, không xóa nhánh `main`, không xóa tag cũ.
