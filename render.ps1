# render.ps1 — Một lệnh mỗi vòng kiểm: render Manim → lọc log (chỉ [kiem_chong], lỗi, đường dẫn) → ảnh ghép khung lúc cảnh ĐỨNG YÊN của các câu (mốc thật do doc() ghi).
# Chạy TRONG thư mục video (vd video\04-hoan-vi; video lẻ: ..\..\..\..\..\render.ps1).
#
# Video thường:
#   ..\..\render.ps1 xs04_hoan_vi.py -ql -cau 5,9,13     nháp 15 fps (CÓ cache: cảnh không đổi thì Manim dùng lại phần đã quay)
#   ..\..\render.ps1 xs04_hoan_vi.py -qh -cau 23         thành phẩm 60 fps (KHÔNG cache, quay sạch)
#   ..\..\render.ps1 xs04_hoan_vi.py -cau 2,7 -khongrender   chỉ trích lại khung từ video đã có
#
# File chia cảnh (mẫu mới: class Canh1…CanhN, mỗi đoạn khung một cảnh):
#   ..\..\render.ps1 xs04_hoan_vi.py -ql -canh 3 -cau 9,10   chỉ render Canh3; khung lấy trên Canh3.mp4 (câu ngoài cảnh 3 bị bỏ)
#   ..\..\render.ps1 xs04_hoan_vi.py -ql -cau 2,9            không -canh: render MỌI cảnh (1 lệnh manim) rồi tự ghép
#   ..\..\render.ps1 xs04_hoan_vi.py -ql -ghep -cau 2,9      KHÔNG render: ghép các CanhK.mp4 đã có (kèm giọng, cùng chất lượng)
#   ..\..\render.ps1 xs04_hoan_vi.py -qh -ghep               ghép bản 60 fps → C:\video-tam\manim\videos\<file>\1920p60\<file>-ghep.mp4
#                                                            (chép bản ghép sang xuat\tapNN-ten-bai.mp4)
#   Bản ghép cũ đang mở trong trình phát (Windows khóa file) → tự ghi sang <file>-ghep-2.mp4, không báo lỗi.
#
# CHỐT TỪNG CẢNH (quy trình trong kenh-toan\CLAUDE.md, mục "Một tập"):
#   B2  ..\..\render.ps1 l11_b24_003.py -ql -canh 1 -cau 2,5,9     dựng câm cảnh 1 → ảnh ghép duyệt
#   B3  py -3.11 ..\..\tao_giong.py --canh 1 --thu                   xem trước câu + ký tự của cảnh 1 (không tốn credit)
#       py -3.11 ..\..\tao_giong.py --canh 1                         tạo giọng CHỈ các câu cảnh 1 (câu đã có file: bỏ qua)
#       ..\..\render.ps1 l11_b24_003.py -ql -canh 1                  dựng lại cảnh 1: doc() tự gắn mp3 → clip CÓ TIẾNG;
#                                                                    dòng "Clip cảnh CÓ TIẾNG: <đường dẫn>.mp4" → mở xem nhịp
#       (in "Clip cảnh CÂM" = cảnh chưa có mp3.) Mở clip rồi nhớ đóng trình phát trước lần dựng sau (Windows khóa file).
#   Hết cảnh: -qh (không -canh) — lệnh này đã TỰ GHÉP (không cần -qh -ghep nữa) → chép bản ghép sang xuat\.
#       ..\..\render.ps1 l11_b24_003.py -qh -chuong     KHÔNG render: in mốc giờ:phút từng câu trên bản ghép → mốc chương youtube.txt
#
# Khung GIỮA hoạt cảnh (câu xoay/phóng): thêm -giua 6,22 (cùng ảnh ghép với -cau). Câu có chữ xoay / nhìn từ / phóng to
# được tự kiểm: hình đứng yên → dòng [kiem_hoat_canh] LỖI.
#
# Ảnh tĩnh (không quay video, nhanh nhất để soát bố cục):
#   ..\..\render.ps1 xs04_hoan_vi.py -anh -cau 9             cảnh lúc câu 9 vừa hiện xong (số hoạt cảnh lấy từ mốc lần render trước)
#   ..\..\render.ps1 xs04_hoan_vi.py -anh -n 0,14 -canh 3    manim -s -n 0,14: chạy tới hoạt cảnh 14 của Canh3, chụp khung cuối
#   (mỗi doc() = 1 play + 1 wait = 2 hoạt cảnh; đếm từ 0 trong từng cảnh) → C:\video-tam\kiem-<file>\anh.png
#
# Cỡ khung (mẫu mới): nháp -ql 270×480, -qm 404×720, -qh 1080×1920 (bố cục theo đơn vị, không đổi). Ảnh trích / ảnh tĩnh rộng tối đa 432 px.
# Màn chữ dày, chữ nhỏ (cỡ ≤ 26, \tfrac, bảng nhiều cột) khó đọc ở 270 px → soát bằng -anh -qh -cau K (1 ảnh 432 px, vẫn không quay).
#
# Tên cảnh tự dò (Canh1…N / scene_name / class tapNN), hoặc -canh tap03. Mốc giây tự tính từ LoiDoc (mp3 nếu có, không thì thoi_luong_tam).
# Ảnh ghép: C:\video-tam\kiem-<tên file>\ghep.png. Lõi: thu-vien\manim\kiem_render.py.
param(
    [Parameter(Mandatory = $true, Position = 0)][string]$File,
    [switch]$ql,
    [switch]$qh,
    [int[]]$cau = @(),
    [int[]]$giua = @(),
    [string]$canh = "",
    [switch]$khongrender,
    [switch]$ghep,
    [switch]$anh,
    [int[]]$n = @(),
    [switch]$chuong
)
$env:PYTHONIOENCODING = "utf-8"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$q = "l"
if ($qh) { $q = "h" }
if ($chuong) {   # KHÔNG render: in mốc giờ:phút từng câu trên bản ghép (chọn mốc chương youtube.txt)
    & py -3.11 -X utf8 (Join-Path $PSScriptRoot "thu-vien\manim\moc_chuong.py") $File $q
    exit $LASTEXITCODE
}
$ds = @($File, "-q", $q)
if ($canh) { $ds += @("--canh", $canh) }
if ($cau.Count -gt 0) { $ds += "--cau"; $ds += ($cau | ForEach-Object { "$_" }) }
if ($giua.Count -gt 0) { $ds += "--giua"; $ds += ($giua | ForEach-Object { "$_" }) }
if ($khongrender) { $ds += "--khong-render" }
if ($ghep) { $ds += "--ghep" }
if ($anh) { $ds += "--anh" }
if ($n.Count -gt 0) { $ds += @("-n", ($n -join ",")) }
& py -3.11 (Join-Path $PSScriptRoot "thu-vien\manim\kiem_render.py") @ds
exit $LASTEXITCODE
