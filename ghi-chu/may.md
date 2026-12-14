# Máy và phần mềm (đọc khi lỗi cài đặt / đổi máy / phiên bản)

Máy cần có: Python 3.11, Manim, av, ffmpeg, LaTeX.

## PC ADMIN
- Manim 0.22 cài cho Python 3.11 (bản này render bằng av). Chưa ghi số bản vá: laptop là 0.22.1 → kiểm PC, nếu 0.22.0 thì nâng lên 0.22.1.
- Chạy `py -3.11 -m manim -ql file.py tapNN` TRONG thư mục video. `py` trơn = Python 3.14, chưa có Manim.
- FFmpeg cài qua winget (cần cho mp3 + ffprobe).
- Font Chaniago CHƯA cài → watermark dùng font thay thế.
- Bản Manim trên PC chưa có resampling "box" → `RESAMPLING_ALGORITHMS.get("box", RESAMPLING_ALGORITHMS["bilinear"])`.
- PowerShell: tham số ffmpeg có dấu phẩy/hai chấm (vd -vf crop) phải đặt trong nháy đơn: `-vf 'crop=760:620:1140:280'`.
- PowerShell 5.1: `py -3.11 -c @'…'@` làm mất dấu nháy kép trong code → viết script ra file tạm rồi chạy `py -3.11 file.py`.
- PowerShell 5.1: `py -3.11 -m pip install …` có thể báo NativeCommandError (chữ đỏ) dù cài xong → kiểm bằng import, không cài lại.
- faster-whisper (nghe video mẫu ra chữ) cài 2026-12-08 cho py -3.11; mô hình "medium" (~1,5 GB) nằm trong cache
  HuggingFace của user, không trong OneDrive. Cách dùng: ffmpeg tách tiếng mono 16 kHz → WhisperModel("medium",
  device="cpu", compute_type="int8").transcribe(wav, language="vi", vad_filter=True). Video 2 phút ≈ vài phút CPU.

## Laptop (Hung)
- Manim 0.22.1 cho Python 3.11 (nâng từ 0.18.1 ngày 2026-12-07), numpy 2.4.6, av 18.1.1, scipy 1.17.1, Pillow 13.
  Chạy `py -3.11 -m manim ...`; render.ps1 chạy đủ (dựng, -canh, -anh, -ghep), tập 3 dựng lại -ql OK.
- Cài/nâng gói pip: PHẢI mở PowerShell bằng quyền Administrator (C:\Python311\Scripts chỉ cho Users quyền đọc).
- Bản cài cũ C:\tools\Manim (manimce 2023) vẫn được nạp qua C:\Python311\Lib\site-packages\manimce.pth, đứng SAU
  site-packages nên không che bản mới; hiện chỉ còn cấp pycairo, moderngl 5.8.2, mapbox_earcut. Chưa gỡ.
  Muốn gỡ: (admin) `py -3.11 -m pip install pycairo moderngl mapbox_earcut` → đổi tên manimce.pth thành .pth.bak → chạy thử.
- LaTeX: MiKTeX, dvisvgm 3.6. Manim báo "does not support converting .dvi files to SVG" = dvisvgm SẬP (mã −4,
  "Windows API error 87") vì thư mục hiện hành nằm trong D:\OneDrive (chạy tay từ ổ C thì được; "tự hết" trước đây
  chỉ vì .svg đã có trong cache). Đã vá 08/12/2026 trong manim_ultils._va_loi_dvisvgm (dvisvgm chạy với cwd = thư mục
  Tex trên ổ C). File cảnh không nạp manim_ultils mà gặp lỗi này → import manim_ultils.

## Máy D:\Xây Kênh\Tiktok (Windows 10 Home, cài 2026-12-10)
- Gốc dự án D:\Xây Kênh\Tiktok (= kenh-toan\), không nằm trong OneDrive. `py` chỉ có Python 3.11.
- Manim 0.22.1, numpy 2.4.6, av 18.1.1, scipy 1.17.1, Pillow 13, manim-slides 5.7.1 (pip, không cần Administrator).
- MiKTeX (cài cho user) + gói vntex (cài tay bằng mpm; thiếu thì Tex tiếng Việt báo "Unicode character ệ").
- FFmpeg 9.0.2 essentials qua winget (Gyan.FFmpeg.Essentials, có ffprobe). C:\ffmpeg\bin còn bản ffmpeg.exe (không ffprobe)
  lấy từ imageio-ffmpeg, cùng bản 9.0.2, đứng trước trong PATH — vô hại, muốn gỡ thì xóa C:\ffmpeg và bỏ khỏi PATH user.
- faster-whisper 1.2.1 (pip) + mô hình "medium" trong cache HuggingFace của user (~1,5 GB) — dùng cho tach_cau.py.
- PowerShell: ExecutionPolicy CurrentUser = RemoteSigned; file chép từ máy khác đã Unblock-File.
- Font Chaniago chưa cài (watermark dùng font thay thế); Consolas, Courier New có sẵn.
- Tên thư mục phải KHÔNG dấu: thu-vien, ghi-chu, nhan-dien (code ghi cứng đường dẫn); khóa ở file `.env` (có dấu chấm).

## Cách gọi thư viện trong file Manim (đã có sẵn trong xs_mau.py / xs_chua_bai_mau.py)
    import sys; sys.path.insert(0, r"..\..\thu-vien\manim")
    config.media_dir = r"C:\video-tam\manim"
