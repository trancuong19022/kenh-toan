# Đề xuất sửa skill (khu kenh-toan)
Nơi DUY NHẤT chờ sửa skill. "Gộp đề xuất sửa skill" → gói .skill trong cap-nhat-skill\.

(2026-12-08 đã gộp và tải lên skill manim-toan-tqh: Loại video, xoay camera không dùng Succession, 6 ý tập L11-B24-001.)

## manim-toan-tqh — đề xuất 2026-12-09 (thầy chốt; L11-B24-003 Cảnh 1)

1. Mục lỗi thường gặp / hoạt cảnh — THÊM:
   "Hoạt cảnh không 'giới thiệu' (`.animate`, `Wiggle`, `Indicate`, hàm trả `.animate` như doi_mau) đặt trong `Succession`:
   Manim thêm vật vào cảnh NGAY đầu chuỗi → vật hiện sớm (vd đường cao SO hiện trước điểm S). Cách tránh: đổi màu qua
   `ValueTracker` + updater (gỡ updater sau play), hoặc đặt lệnh đó ở bước đầu chuỗi."

2. Mục hiệu ứng chữ — THÊM:
   "Chữ hiện mượt (thay `Write`): `FadeIn(m, shift=LEFT*0.3, lag_ratio=0.01, run_time=1.2–1.5)` — trượt nhẹ + mờ dần
   từng ký tự. Ngả màu dần từng ký tự sang dải chuyển sắc: ValueTracker chạy 0→1, ký tự i đổi màu khi t vượt i
   (vệt mềm ~6 ký tự), rate_func linear."

3. Mục hỏi người xem — THÊM mẫu:
   "Câu hỏi đóng khung: khung bo góc viền vàng nền tối, huy hiệu tròn vàng có '?' lắc quanh trục đứng
   (xoay ±0,9 rad, chu kỳ 1,6 s, không lật gương), chữ hỏi giữa, vòng đếm ngược 5 s bên phải.
   Chữ hỏi hiện ngay lúc đọc, đọc xong vào đếm luôn (không để lặng dài)."

## manim-toan-tqh — đề xuất 2026-12-09 (tổng kết L11-B24-003, thầy duyệt làm)

4. Mục lỗi thường gặp (3D) — THÊM:
   "Trong construct, camera.get_rotation_matrix() còn là ma trận cũ; cần ma trận theo góc vừa đặt thì gọi
   camera.generate_rotation_matrix()."
5. Mục lỗi thường gặp (3D) — THÊM:
   "Vật có updater tự đặt độ mờ/nét (vd đường tự đổi nét khuất) thì FadeOut không làm mờ được: gỡ updater
   (clear_updaters) rồi remove cả vật lẫn submobjects."
6. Mục hình 3D — THÊM:
   "Hình kiểu SGK: góc nhìn chính dùng chiếu SONG SONG (đáy bình hành ra đúng hình bình hành; phối cảnh làm thành
   hình thang). Phối cảnh chỉ cho cảnh minh họa không gian. Có ảnh mẫu thì khớp camera theo tọa độ đo trên ảnh
   (bình phương nhỏ nhất ma trận chiếu 2×3)."
7. Mục cách giảng — THÊM:
   "Chân đường vuông góc rơi vào điểm đặc biệt (trung điểm, tâm, đỉnh) → luôn có hoạt cảnh giải thích vì sao
   (nhìn từ trên, vạch đánh dấu cạnh bằng nhau, nêu tính chất: đường cao tam giác cân cũng là trung tuyến…)."
8. Mục cách giảng — THÊM:
   "Bài nhiều ví dụ cùng phương pháp: mỗi ví dụ mở bằng nhận dạng dạng bài; sơ đồ phân tích dựng lại từ đầu từng tầng
   cho mỗi phần, không 'chỉ đổi tên'. Cảnh ghi nhớ ngắn, chỉ chữ, nhắc lại cách làm."
9. Mục màu chữ — THÊM (bản dọc NAVY không đổi):
   "Khung ngang 3D: thân chữ trắng; nhãn ý đậm chuyển sắc từng chữ #F06050 → #F0B040 → #F0E030; chữ trọng tâm đậm vàng.
   Không dùng teal cho chữ (teal chỉ cho đường trên hình)."
