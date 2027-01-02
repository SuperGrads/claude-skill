# Dùng skill với Meta Muse

Ứng dụng Muse hiện chưa có nút cài skill hay hộp thoại tải skill lên. Cách dùng là đính kèm một file vào cuộc trò chuyện.

## Chọn bản

| Bản | Độ dài | Khi nào dùng |
|---|---|---|
| [humanizer-tieng-viet-gon.md](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-gon.md) (**nên dùng**) | khoảng 4.200 chữ | Quy trình, các chế độ chính, cách nối ý, dấu hiệu, khung bài, 7 đoạn văn mẫu, quy ước từng loại văn bản, thang điểm, ví dụ |
| [humanizer-tieng-viet-mot-file.md](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-mot-file.md) | khoảng 45.000 chữ | Toàn bộ phần chữ của skill (84 giọng, 16 chế độ); dùng khi bản gọn thiếu loại văn bản bạn cần |
| [humanizer-tieng-viet-kho.md](https://github.com/SuperGrads/claude-skill/raw/main/dist/humanizer-tieng-viet-kho.md) | khoảng 36.000 chữ | Kho đoạn mẫu của 33 loại văn bản, mỗi loại kèm mấy đoạn văn thật; đính kèm thêm khi nhờ viết mới báo cáo, luận văn, công văn |

## Các bước
1. Tải bản gọn (hoặc bản một file), thêm file kho nếu cần.
2. Mở cuộc trò chuyện với Muse, đính kèm file.
3. Nhắn: *"Hãy dùng skill này mỗi khi tôi nhờ sửa văn cho bớt giọng AI, chấm giọng AI hoặc đổi văn phong, và ghi nhớ nó cho các lần sau."*

Nếu Muse quên ở cuộc trò chuyện sau, đính kèm lại file.

## Muse Code (dành cho lập trình viên)
Muse Code đọc được SKILL.md chuẩn: chép cả thư mục `humanizer-tieng-viet` vào thư mục skill mà Muse Code quy định (xem tài liệu của Muse Code).

## Cập nhật
Tải file mới và đính kèm lại.
