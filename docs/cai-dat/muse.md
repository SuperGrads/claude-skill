# Dùng skill với Meta Muse

Ứng dụng Muse hiện chưa có nút cài skill hay hộp thoại tải skill lên. Cách dùng là đính kèm một file vào cuộc trò chuyện.

## Chọn bản

| Bản | Độ dài | Khi nào dùng |
|---|---|---|
| [humanizer-tieng-viet-gon.md](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-gon.md) (**nên dùng**) | khoảng 3.600 chữ | Quy trình, 10 chế độ chính, dấu hiệu mạnh, tóm tắt dấu hiệu vừa, bảng nền tảng AI, quy ước văn bản hành chính, các giọng hay dùng, chức vụ và xưng hô, thang điểm, ví dụ |
| [humanizer-tieng-viet-mot-file.md](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-mot-file.md) | khoảng 27.000 chữ | Toàn bộ skill (75 giọng, 14 chế độ); dùng khi bản gọn thiếu loại văn bản bạn cần |

## Các bước
1. Tải một trong hai file trên.
2. Mở cuộc trò chuyện với Muse, đính kèm file.
3. Nhắn: *"Hãy dùng skill này mỗi khi tôi nhờ sửa văn cho bớt giọng AI, chấm giọng AI hoặc đổi văn phong, và ghi nhớ nó cho các lần sau."*

Nếu Muse quên ở cuộc trò chuyện sau, đính kèm lại file.

## Muse Code (dành cho lập trình viên)
Muse Code đọc được SKILL.md chuẩn: chép cả thư mục `humanizer-tieng-viet` vào thư mục skill mà Muse Code quy định (xem tài liệu của Muse Code).

## Cập nhật
Tải file mới và đính kèm lại.
