# Chế độ chấm điểm

Dùng cho chế độ **Chấm** ("bài này có giống AI viết không", "chấm xem", "kiểm tra giọng AI") và **Truy nguồn** ("AI nào viết bài này"). Không viết lại bài, trừ khi được yêu cầu.

## Cách tính điểm (0–100, càng cao càng giống AI)

1. Đếm dấu hiệu theo `dau-hieu-ai.md` (A–F), `dau-hieu-nen-tang.md` (G, H), `sua-sau.md` (I) và mục "Dấu hiệu AI trong …" của file giọng tương ứng; bỏ qua chỗ nằm trong trích dẫn, tên riêng, thành phần thể thức, thuật ngữ chuyên ngành và quy ước của thể loại (văn bản hành chính, Đảng: xem mục "Đặc điểm của văn bản thật" trong `giong/hanh-chinh-nha-nuoc.md`). Văn bản hành chính thật thường chấm dưới 20 điểm dù câu dài, nhiều cụm công thức.
2. Cộng điểm thô:
   - Mỗi lần dấu hiệu **nhóm H** (dấu vết kỹ thuật): 10 điểm.
   - Mỗi lần xuất hiện dấu hiệu **nhóm A** hoặc **E1**: 6 điểm.
   - Mỗi lần dấu hiệu **nhóm B, C, D, E2–E4, F, G** hoặc dấu hiệu riêng của môi trường: 3 điểm.
   - Mỗi dấu hiệu cấu trúc **nhóm I** có mặt: 6 điểm, tính một lần cho cả bài, không tính với văn bản có khung bắt buộc.
   - Mỗi lần dấu hiệu **yếu**: 1 điểm (chỉ tính khi cùng đoạn có từ hai dấu hiệu khác).
   - **Luôn soi nhóm I** và chạy `scripts/do_giong.py` nếu được, kể cả khi bài sạch từ sáo.
   - Mục ghi *không xác nhận* trong `dau-hieu-ai.md` không tính điểm.
3. Quy về mật độ: `điểm = điểm thô × 300 / số chữ của bài`, làm tròn, tối đa 100.
   (Bài 300 chữ có điểm thô 30 → 30 điểm; bài 600 chữ cùng điểm thô → 15 điểm.)
4. Cộng thêm 10 điểm nếu có **nhịp đều** rõ (B3) trên toàn bài; trừ 10 điểm nếu bài có trải nghiệm riêng mà chỉ người viết mới biết (số liệu thị trường, thông số tra được thì không tính). Giữ trong khoảng 0–100.

Đây là ước lượng để định hướng sửa, không phải máy dò AI và không chứng minh ai đã viết bài.

## Báo hai điểm, không gộp một

Điểm ở trên chỉ đo **từ ngữ**. Báo thêm **khung và nhịp**: số dấu hiệu nhóm I tìm thấy trên 13, kèm mã.

- 0–2: chưa thấy khung máy.
- 3–5: khung còn giọng máy, dù từ ngữ sạch. Nên Sửa sâu.
- Từ 6: gần như nguyên khung AI.

**Điểm từ ngữ thấp không có nghĩa là người viết.** Văn của các mô hình mới thường được 3–20 điểm từ ngữ mà người đọc vẫn nhận ra. Vì vậy:

- Không viết "đọc như người viết, không cần sửa" khi chưa soi đủ 13 dấu hiệu nhóm I.
- Không thấy gì ở cả hai điểm thì viết "không thấy dấu hiệu, không kết luận được ai viết".
- Chi tiết, số liệu cụ thể **không phải** bằng chứng người viết: AI được cấp dữ liệu cũng viết ra số cụ thể.

## Thang đọc điểm từ ngữ

| Điểm | Đọc là | Gợi ý |
|---|---|---|
| 0–20 | Sạch từ sáo | Xem điểm khung và nhịp rồi mới kết luận |
| 21–45 | Có vài dấu vết AI | Sửa nhẹ |
| 46–70 | Giọng AI rõ | Sửa bình thường |
| 71–100 | Gần như nguyên văn AI | Sửa mạnh, viết lại theo ý chính |

## Mẫu báo cáo

```
Từ ngữ: 58/100 (giọng AI rõ)
Khung và nhịp: 4/13 (I1, I2, I3, I10)

Dấu hiệu tìm thấy (mạnh trước):
- A1 "không chỉ… mà còn": 3 lần (đoạn 1, 2, 4)
- A7 mở bài thời đại hóa: "Trong bối cảnh xã hội hiện đại ngày nay…"
- C1 "đóng vai trò quan trọng": 2 lần
- B4 từ nối đầu câu: "Bên cạnh đó", "Ngoài ra", "Hơn thế nữa"
- A8 kết bài hô hào: "Mỗi chúng ta hãy…"

Điểm cộng giọng người: có chi tiết riêng (tên xóm, giờ giấc cụ thể).

Nên sửa trước: mở bài và kết bài, rồi 3 chỗ "không chỉ… mà còn".
```

Sau báo cáo, hỏi một câu: có muốn sửa luôn không.

## Mẫu báo cáo Truy nguồn

```
Điểm giọng AI: 74/100 (gần như nguyên văn AI)

Nghiêng về: kiểu văn ChatGPT — độ tin cậy vừa
Căn cứ:
- G1 mở bằng "Chắc chắn rồi! Dưới đây là…"
- G1 bốn đề mục gắn emoji (📌 ✅ 💡 👉)
- A1 "không chỉ… mà còn": 3 lần
- H4 kết bằng "Nếu bạn muốn, mình có thể viết thêm…"
Khả năng khác: Copilot (cũng có lời mở "Chắc chắn rồi") — thấp hơn vì không có dấu trích nguồn.

Lưu ý: đây là suy đoán theo thói quen viết, không chứng minh ai đã viết
hay dùng công cụ nào; không dùng để buộc tội người viết.
```

Nếu dấu hiệu của nhiều nền tảng trộn lẫn hoặc quá ít: kết luận "không đủ căn cứ để đoán nền tảng" và chỉ báo điểm.

## Chế độ "lặp đến khi sạch"

Chấm → sửa → chấm lại bản sửa. Dừng khi điểm ≤ 20 **và** đạt mức thay đổi trong `sua-sau.md` (nếu bản gốc do AI viết), hoặc sau 3 vòng. Báo điểm từng vòng trên một dòng, rồi đưa bản cuối.
