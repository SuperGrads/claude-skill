# Số liệu đối chiếu: văn người và văn AI tiếng Việt

Đo tháng 12/2026. Dùng để biết dấu hiệu nào đáng tin, dấu hiệu nào chỉ là thành kiến.

- **Báo:** 6.000 bài người viết và 6.000 bài AI viết lại cùng nội dung (GPT-4o mini, Gemini 1.5 Flash, Llama, DeepSeek), lấy từ bộ ICCIES-2025-DetectAI/vietnamese_news_human_ai (CC BY 4.0).
- **Facebook:** khoảng 2.500 bài đăng năm 2020, trước khi có ChatGPT (bộ NICS20). Phần lớn là tin dịch bệnh, thời sự chép lại, ít giọng cá nhân.
- **Diễn đàn:** 12.000 bài Tinh tế trước 2022, người viết xưng mình, em, tôi (bộ another-symato/tinhte-raw).
- **Bài trade:** khoảng 20 bài tiếng Việt trên X, Binance Square, TradingView, phần lớn trước 2022 hoặc viết tắt đậm. Đọc bằng mắt, quá ít để tính tỷ lệ.

**Giới hạn:** bộ này không có văn Claude và các mô hình mới, không có giáo án hay công văn. Coi đây là mốc tham khảo, không phải luật.

## Dấu hiệu được số liệu xác nhận (AI dùng gấp mấy lần báo người viết)

| Dấu hiệu | Gấp |
|---|---|
| "không chỉ… mà còn" | 13,6 |
| "Việc…" đứng đầu câu | 6,4 |
| "bước ngoặt", "đánh dấu", "khẳng định vị thế" | 5,3 |
| "trong bối cảnh", "kỷ nguyên" | 4,7 |
| "đóng vai trò" | 4,3 |
| "Điều này…" đứng đầu câu | 4,2 |
| "góp phần" | 4,0 |
| "điều đáng nói", "đáng chú ý" | 3,4 |
| "nhằm" | 3,3 |
| "thể hiện", "phản ánh" | 3,1 |
| "hành trình", "bức tranh", "dấu ấn"… | 3,0 |
| "sâu sắc", "ý nghĩa" | 2,9 |
| "sự" + động từ, tính từ | 2,8 |
| "một cách" | 2,3 |

Cụm AI hay viết mà danh mục cũ chưa có: "minh chứng (rõ nét) cho", "nhấn mạnh rằng", "tầm quan trọng của", "không chỉ đơn thuần là", "thu hút sự chú ý", "tạo nên một", "đòi hỏi sự", "nỗ lực không ngừng", "nền tảng vững chắc", "sự phát triển bền vững".

## Dấu hiệu KHÔNG được xác nhận: đừng tự động sửa

| Thứ hay bị coi là giọng AI | Thực tế |
|---|---|
| "rất" | Người dùng gấp 2,3–2,7 lần AI |
| "vô cùng", "hết sức", "cực kỳ" | Báo người viết dùng nhiều hơn AI |
| "chứ không" | Người dùng gấp 4 lần AI |
| Dấu hai chấm, ngoặc đơn | Người dùng gấp 4–6 lần AI |
| Dấu "…", dấu chấm than | Người dùng nhiều hơn hẳn |
| "tiến hành", "thực hiện" | Người dùng nhiều hơn |
| "tóm lại", "nhìn chung", "có thể nói", "sở hữu", "được… bởi" | Ngang nhau |

Xóa sạch những thứ này làm bài **giống AI hơn**, vì văn AI vốn nhẵn.

## Nhịp câu

| | Báo người | Báo AI | Facebook người |
|---|---|---|---|
| Độ lệch độ dài câu (càng cao càng không đều) | 0,51 | **0,31** | 0,57 |
| Câu từ 35 chữ trở lên | 34% | 44% | khoảng 20–24% |
| Câu dưới 7 chữ | 7% | **1%** | 10% |

**Câu ngắn mở đoạn:** trong 13.000 bài diễn đàn có từ ba đoạn trở lên, từ một nửa trở lên không có đoạn nào mở bằng câu dưới 9 chữ; chỉ khoảng 1/10 số bài mở từ 80% đoạn theo kiểu đó. Người Việt vẫn viết câu ngắn, nhưng không đặt đều ở đầu mỗi đoạn.

Khác biệt nằm ở **độ lệch**, không ở độ ngắn. Người viết có câu rất dài lẫn câu rất ngắn. Chặt mọi câu xuống 10–20 chữ là đổi từ kiểu đều này sang kiểu đều khác.

## Công cụ `do_giong.py` phân biệt tới đâu

Tỷ lệ bài lệch từ 2 chỗ trở lên: báo AI 58%, báo người 9% (mốc báo); bài diễn đàn người viết 2% (mốc bài cá nhân, đo trên 6.000 bài chưa dùng để lấy mốc). Vẫn bỏ sót nhiều bài AI. Các bài nhận định coin do Claude viết mà người dùng chê nặng giọng AI đều **không bị báo lệch chỗ nào**. Đạt phép đo không có nghĩa là đã ổn.

## Từ khẩu ngữ

"thì, mà, còn, rồi, đấy, nhé, chứ…" trên 1.000 chữ:

| | Trung bình | 1/10 thấp nhất | 1/10 cao nhất |
|---|---|---|---|
| Bài diễn đàn tự viết | 34 | dưới 9 | trên 62 |
| Báo người viết | thấp hơn nhiều | | trên 20 |

**Đính chính:** bản 3.5.0 ghi quá 38 là "giả giọng nói chuyện". Mốc đó lấy từ bộ Facebook gồm nhiều tin chép lại nên sai: nó sẽ báo nhầm gần 4/10 bài người thật. Người Việt viết bài cá nhân dùng những từ này rất nhiều. Bài khô, gần như không có từ nào, mới đáng ngờ.

## Dân trade Việt viết khác bài AI ở đâu (quan sát, không phải thống kê)

| Người thật | Bài AI cùng loại |
|---|---|
| Nói thẳng hướng: sẽ hồi về 43k2 rồi giảm tiếp | Hai kịch bản cân nhau: vượt A thì lên, mất B thì xuống |
| Nhắc lệnh đang giữ, nhắc nhận định hôm trước đúng hay trật | Không có quá khứ, bài nào cũng như bài đầu tiên |
| Giá viết tắt: 51k7, 28kxx, vùng 7x | Giá đủ số lẻ, đủ "USD" |
| Than, tiếc, khen nến đẹp, bảo người khác đứng ngoài | Trung tính từ đầu tới cuối |
| Thiếu phần này phần kia | Đủ bộ: bối cảnh, chỉ báo, vào lệnh, dừng lỗ, tỷ lệ, câu hỏi |
| Ít khi hỏi người đọc ở cuối | Hay kết bằng "đây là A hay B?" |
