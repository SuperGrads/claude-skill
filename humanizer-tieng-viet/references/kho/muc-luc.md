<!-- Sinh tự động từ các file trong thư mục này, đừng sửa tay. -->
# Kho đoạn mẫu: 33 loại văn bản, 149 đoạn

Mỗi loại một file: người viết đi bài thế nào, cần hỏi những gì, khung câu, đoạn mẫu, chỗ AI hay lộ. Mở nhanh: `python3 scripts/kho.py "báo cáo thực tập"`.

## Cách dùng

1. Mở đúng một loại. Bài nhiều phần (luận văn, đồ án, báo cáo dài) thì viết phần nào mở loại của phần ấy.
2. Xem **Cần có trong tay** trước. Người dùng chưa cho thì hỏi gộp một lần, và vẫn viết luôn phần viết được; chỗ thiếu để `[cần bổ sung: …]`.
3. Đọc đoạn mẫu để học cách nối câu, chỗ nói kỹ, chỗ dừng. Không chép tên, số, tình tiết, câu mở bài. Khung câu là cách đi, mỗi trang dùng một hai khung là vừa.
   Mẫu có nhiều con số vì người viết có sẵn. Bài của người dùng không có số thì kể bằng việc nhìn thấy được, **đừng thêm số cho giống mẫu**. Câu "chưa kết luận được", "có thể cao hơn thực tế" cũng chỉ viết khi đúng là vậy.
4. Đoạn ghi *(văn thật)* có câu dài, có chỗ chưa gọn. Học cách nghĩ, không bắt chước chỗ lủng củng. Quy định trong đó có thể đã hết hiệu lực.
5. **Kho riêng của người dùng đứng trên kho này** (`kho-rieng.md`, cách thêm: `ho-so-giong.md`).

## Theo loại văn bản

| Loại | Mã, cũng là tên file |
|---|---|
| Bài báo khoa học, tóm tắt hội nghị, báo cáo đề tài | `bai-bao-khoa-hoc` |
| Bài đăng mạng xã hội, tự sự, chia sẻ | `bai-dang` |
| Bài văn học sinh, văn mẫu cho giáo viên | `bai-van-hoc-sinh` |
| Báo cáo công tác: tháng, quý, năm, sơ kết, tổng kết | `bao-cao-cong-tac` |
| Báo cáo khảo sát, điều tra, thí nghiệm | `bao-cao-khao-sat` |
| Báo cáo sự cố, kiểm tra kỹ thuật, nhật ký ca | `bao-cao-su-co` |
| Báo cáo thực tập, báo cáo thử việc | `bao-cao-thuc-tap` |
| Biên bản: họp, kiểm tra, nghiệm thu | `bien-ban` |
| Công văn, thông báo, trả lời công dân | `cong-van-thong-bao` |
| Đề án, phương án, thuyết minh dự án, kế hoạch kinh doanh | `de-an-thuyet-minh` |
| Đồ án công nghệ thông tin, phần mềm | `do-an-cntt` |
| Đồ án kỹ thuật: điện, tự động hóa, cơ khí, xây dựng | `do-an-ky-thuat` |
| Đơn từ, thư xin việc, CV | `don-tu-cv` |
| Email, tin nhắn, báo cáo nội bộ, đề xuất | `email-noi-bo` |
| Giáo án, kế hoạch bài dạy, lời giảng | `giao-an` |
| Hướng dẫn sử dụng, quy trình, tài liệu đào tạo | `huong-dan-quy-trinh` |
| Bản kiểm điểm, nghị quyết chi bộ, tự nhận xét đánh giá | `kiem-diem-chi-bo` |
| Luận văn, luận án, khóa luận: kết luận, hạn chế, lời cảm ơn, tóm tắt | `luan-van-ket-luan` |
| Luận văn, luận án, khóa luận: phương pháp, kết quả, bàn luận | `luan-van-ket-qua` |
| Luận văn, luận án, khóa luận: phần mở đầu | `luan-van-mo-dau` |
| Luận văn, luận án, khóa luận: tổng quan và cơ sở lý thuyết | `luan-van-tong-quan` |
| Nhận xét học sinh, nhắn phụ huynh, họp phụ huynh | `nhan-xet-phu-huynh` |
| Bản tường trình, thư tư vấn luật, văn bản trình bày ý kiến | `phap-ly` |
| Phát biểu, tham luận, lời chào mừng | `phat-bieu` |
| Sáng kiến kinh nghiệm, báo cáo chuyên đề | `sang-kien` |
| Phân tích tài chính, thuyết minh số liệu, thư đòi nợ | `tai-chinh-ke-toan` |
| Thư khách hàng, chào hàng, xin lỗi, giới thiệu sản phẩm | `thu-khach` |
| Văn tiếng Anh các loại | `tieng-anh-mau` |
| Tiểu luận, bài thu hoạch | `tieu-luan-thu-hoach` |
| Tin, bài phản ánh, phóng sự, bình luận | `tin-bai-bao` |
| Tờ trình, kế hoạch, chỉ thị | `to-trinh-ke-hoach` |
| Tin tuyển dụng, thư từ chối ứng viên, đánh giá nhân viên | `tuyen-dung-nhan-su` |
| Tuyên truyền, cảnh báo, vận động, loa truyền thanh | `tuyen-truyen` |

## Không thấy loại của mình: chọn theo việc văn bản phải làm

| Văn bản phải làm việc gì | Mở |
|---|---|
| Kể lại chuyện đã xảy ra cho người không có mặt | `bao-cao-su-co`, `phap-ly`, `bien-ban` |
| Báo con số và giải thích chỗ lệch | `bao-cao-cong-tac`, `tai-chinh-ke-toan` |
| Xin người khác quyết một việc | `to-trinh-ke-hoach`, `email-noi-bo` |
| Chứng minh vì sao phải làm, vì sao chọn cách này | `de-an-thuyet-minh`, `do-an-ky-thuat` |
| Trình bày điều mình tìm ra | `luan-van-ket-qua`, `bao-cao-khao-sat`, `bai-bao-khoa-hoc` |
| Giải nghĩa điều khó cho người mới | `luan-van-tong-quan`, `huong-dan-quy-trinh` |
| Dặn người khác làm đúng | `huong-dan-quy-trinh`, `tuyen-truyen` |
| Từ chối, xin lỗi, nhắc nợ, báo tin không vui | `thu-khach`, `tai-chinh-ke-toan`, `tuyen-dung-nhan-su` |
| Nhận xét một người | `nhan-xet-phu-huynh`, `tuyen-dung-nhan-su` |
| Nói về mình, nhận phần chưa tốt | `kiem-diem-chi-bo`, `bao-cao-thuc-tap`, `don-tu-cv` |
| Nói trước đám đông | `phat-bieu` |
| Kể chuyện, nêu ý kiến | `bai-dang`, `tin-bai-bao`, `bai-van-hoc-sinh` |

## Nguồn

- **25 đoạn văn thật**, chép nguyên văn, có ghi nguồn. Phần tiếng Việt là văn bản hành chính của cơ quan nhà nước ban hành từ 2004 đến 2016, loại này không thuộc đối tượng bảo hộ quyền tác giả (Điều 15 Luật Sở hữu trí tuệ), lấy qua bộ th1nhng0/vietnamese-legal-documents (CC BY 4.0). Phần tiếng Anh là báo cáo của GAO, cơ quan chính phủ Hoa Kỳ.
- **124 đoạn còn lại do AI soạn** theo cách đi bài thấy được khi đọc văn người viết, rồi đối chiếu số đo (`so-lieu-doi-chieu.md`). Phần luận văn, đồ án, báo cáo có văn người viết để đối chiếu; email, giáo án, biên bản, nhận xét học sinh thì chưa có bộ nào để đo, soạn theo hiểu biết chung. Tên người, địa danh, con số trong đó đều giả.
- Luận văn, đồ án, bài báo của người khác có bản quyền nên kho không chép. Muốn AI học từ bài thật thì thêm bài của chính mình vào kho riêng.
