# Giọng đọc (đọc khi tạo giọng gặp lỗi, hoặc đổi giọng/gói)

## CÔNG CỤ GIỌNG (thầy chốt 2026-12-14): SaydiVoice THAY Vbee
- Trang: https://voice.saydi.ai/vi/studio/tts/ — thầy tự đăng nhập (Claude không nhập mật khẩu); Claude dán lời đọc,
  chọn giọng, bấm "Tạo giọng nói", tải mp3 (hỏi thầy trước mỗi lần tải) → am-thanh\ → tach_cau.py như dưới.
- Mỗi lần tạo tối đa 2.000 ký tự → cảnh dài chia vài đoạn, mỗi đoạn trọn câu, ghi rõ câu đầu–cuối (--cau).
- Chưa đăng nhập: không tải được audio. Đăng nhập bằng tài khoản của thầy trong trình duyệt tích hợp (phiên được lưu).
- GIỌNG KÊNH (thầy chốt 2026-12-14): **HN - Minh Quân** (nam, miền Bắc) — cùng tên giọng Vbee đã dùng cho Cảnh 2, 3.
  Cài đặt: tốc độ 1.00×, MP3, ngắt nghỉ mặc định (dấu chấm 0,25 s · xuống dòng 0,35 s). Không đổi giữa chừng một video.
- Saydi có MCP ("Dùng SaydiVoice trong agent", voice.saydi.ai/vi/mcp/) — chưa cài; nếu cài thì Claude tạo giọng không cần trình duyệt.
- Vbee (canh2.mp3, canh3.mp3) chèn câu quảng cáo "…Vbee.vn" → tach_cau.bo_quang_cao; với Saydi chưa biết có chèn không: lần đầu chạy --thu kiểm.

## HIỆN DÙNG (từ 2026-12-10): audio thầy gửi + tach_cau.py
- Thầy bỏ ElevenLabs, chuyển sang giọng AI khác nhưng CHƯA có API → thầy tạo giọng ở công cụ đó, gửi MỘT file cả bài
  (hoặc cả cảnh), đọc đúng thứ tự loi-doc.txt. Claude tách bằng kenh-toan\tach_cau.py (chạy trong thư mục video):
  - `py -3.11 ..\..\tach_cau.py bai.mp3 --thu`  in bảng câu ↔ giây + % khớp, chưa ghi file → xem trước
  - `py -3.11 ..\..\tach_cau.py bai.mp3`        ghi am-thanh\cau_NN.mp3 (tên theo LoiDoc trong file code)
  - `--canh N` / `--cau 15-22`: audio chỉ chứa các câu đó · `--ghi-de`: bản cũ đổi tên cau_NN-cu.mp3 rồi ghi mới
- Cách làm: faster-whisper (offline, "medium", CPU int8) nghe ra chữ + mốc từng từ → căn với loi-doc.txt (đọc lệch vài chữ,
  thêm lời chào… vẫn khớp) → cắt ở chỗ lặng nhất giữa câu và từ kề → bỏ lặng đầu/cuối. Bản chữ cache <file>.whisper.json.
- Câu ⚠ (khớp < 70 %): báo thầy nghe lại đúng câu đó. Thử 2026-12-10 (audio tiếng Anh, nghỉ 0,15 s, có từ thừa): 6/6 câu sạch.
- Chưa thử với giọng tiếng Việt thật — lần đầu: chạy --thu, xem bảng, nghe vài câu ngắn trước khi dựng.
- Tốc độ đọc giọng mới chưa đo: KY_TU_MOI_GIAY (14,3, đo giọng Đất) chỉ dùng ước thời lượng dựng câm; có audio thật thì đo lại.
- Có API giọng mới → viết lại tao_giong.py cho dịch vụ đó (cấu trúc cũ giữ được: đọc loi-doc, mỗi câu 1 bản).

## CŨ — ElevenLabs (không dùng nữa, giữ để tra)

- Gói Starter (có giấy phép thương mại). Giọng cũ tập 1–2 làm lúc gói free → cần tạo lại (xem VIEC-CAN-LAM.md).
- Giọng Đất, voice_id aEQHb3has84MZ9Noo4vP, model eleven_v4. Mỗi câu chỉ tạo 1 bản.
- Chỉ dùng kenh-toan\tao_giong.py (gọi API). KHÔNG dùng connector ElevenLabs.
- Khóa ELEVENLABS_API_KEY trong kenh-toan\.env. Máy nào thiếu → báo thầy, không tự tạo. Không in khóa.
- Cờ (chạy trong thư mục video, `py -3.11 ..\..\tao_giong.py ...`; chi tiết ở đầu file tao_giong.py):
  - `--kiem`: kiểm khóa + giọng (1 câu ngắn → C:\video-tam\thu-giong\kiem.mp3, in credit còn lại)
  - `--thu`: xem trước câu + số ký tự, KHÔNG gọi API
  - `--cau 1`: tạo thử riêng câu 1
  - không cờ: tạo mọi câu chưa có file (câu đã có file thì bỏ qua)
  - `--ghep`: như trên, xong ghép am-thanh\nghe-thu-ca-tap.mp3
- Tối đa 4 câu song song; bị chặn (HTTP 429) tự chờ rồi thử lại.
- 1 credit/ký tự (tập 100 s ≈ 1.300 credit). Đo thực tế 08/12/2026: câu 131 ký tự trừ 52 credit (API cập nhật trễ).
- Credit đã dùng: tao_giong.py tự đọc credit trước/sau khi tạo (hàm doc_credit, API /v1/user/subscription, không tốn
  credit), in ở dòng cuối "| credit dùng …, còn …"; số có thể cập nhật trễ → cần chắc thì gọi lại doc_credit sau ít phút.
- Sửa 1 câu: sửa loi-doc.txt, xóa cau_NN.mp3 đó, chạy lại (chỉ tạo câu đó).
- Tốc độ đọc đo được: 13,4 ký tự/giây (tập 3); L11-B13-001 (08/12/2026): 4.051 ký tự / 284 s ≈ 14,3 ký tự/giây
  → thư viện dùng 14,3 để ước thời lượng khi dựng câm (KY_TU_MOI_GIAY).
- Credit thực tế L11-B13-001: 41 câu, 4.051 ký tự, tool báo trừ 756 credit (còn 29.868) — số API báo thấp hơn số ký tự.
- Lời đọc cho máy: viết theo cách đọc — m → mờ, n → nờ, A → a, B → bê, × → nhân; không viết HOA để nhấn.

## Lịch sử lỗi
- 2026-12-07 gói free: giọng Đất bị chặn HTTP 402 → nâng Starter, `--kiem` chạy được.
