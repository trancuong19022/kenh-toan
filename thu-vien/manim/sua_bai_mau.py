r"""MẪU video lẻ SỬA BÀI (NAVY), 3 cảnh: Canh1 Đề → Canh2 Lời giải → Canh3 Bài tương tự. Dùng: chép sang video\le\L11\B07-ten-bai\L11-B07-001\l11_b07_001.py.

Video <MÃ> — <tên bài SGK>. Nguồn: ban-giao.tex (khối bàn giao; chỉ đọc nội dung, không biên dịch).
Mỗi dòng trong loigiai = 1 bước = 1 câu đọc = 1 nhịp hiện. Dòng "Vì sao?" = cảnh minh họa theo % canh-goi-y.
KHÔNG Nhận dạng, KHÔNG Bẫy, không tự thêm đoạn. Không tên HS / lớp / trường (cần thì "một bạn").
Chưa có giọng: dựng câm theo LoiDoc.thoi_luong_tam (tự ước từ số ký tự loi-doc.txt). Có am-thanh\cau_NN.mp3 → doc() tự lấy độ dài thật.
Mỗi đoạn là MỘT CẢNH riêng (sang đoạn = cắt cảnh, mỗi cảnh bắt đầu ở khung x=0; trong cảnh vẫn lia được, vd x=10).
Chỗ cắt không lộ: cảnh mới MỞ BẰNG đúng trạng thái cuối của cảnh trước (cùng vật đang hiện, cùng vị trí, cùng khung camera)
— dựng trạng thái đó bằng hàm chung rồi self.add(...) đầu cảnh, sau đó mới đổi.
Vật dùng ở nhiều cảnh: viết hàm dựng chung ở đầu file rồi gọi lại trong từng cảnh. Lệnh (trong thư mục video, R = ..\..\..\..\..\render.ps1):
  R l11_b07_001.py -ql -canh 2 -cau 6,9    chỉ dựng Canh2 (nháp có cache)
  R l11_b07_001.py -anh -cau 9             ảnh tĩnh lúc câu 9 vừa hiện xong
  R l11_b07_001.py -ql -cau 2,9            dựng mọi cảnh + ghép · thành phẩm: R ... -qh, rồi chép <file>-ghep.mp4 sang xuat\
Giọng: py -3.11 ..\..\..\..\..\tao_giong.py --thu
"""
import sys
from pathlib import Path

_p = Path(__file__).resolve().parent            # dò ngược lên tới kenh-toan\thu-vien\manim (video ở độ sâu nào cũng chạy)
while not (_p / "thu-vien" / "manim").is_dir() and _p.parent != _p:
    _p = _p.parent
THU_VIEN = _p / "thu-vien" / "manim"
sys.path.insert(0, str(THU_VIEN))

from manim import *
from manim_ultils import *
from bo_cuc_doc import *
from loi_doc import *
from phong_cach_navy import *
from do_vat import *

config.media_dir = r"C:\video-tam\manim"         # cache (partial_movie_files) cũng nằm ở đây
_CAO = config.pixel_height            # đọc TRƯỚC khi đặt frame_size: theo cờ -q (-ql 480 · -qm 720 · -qh 1080)
config.disable_caching = _CAO >= 1080  # bản chất lượng cao (-qh): tắt cache, quay sạch · nháp -ql/-qm: BẬT
config.max_files_cached = 2000
# Nháp nhỏ cho nhanh, giữ 9:16 (-ql 270×480, -qm 404×720; cạnh chẵn cho bộ mã hóa); -qh 1080×1920.
# frame_width / frame_height (đơn vị) không đổi → bố cục, kiem_chong như nhau ở mọi chất lượng.
config.frame_size = (1080, 1920) if _CAO >= 1080 else (2 * round(_CAO * 9 / 32), _CAO)
config.frame_width = 8
config.frame_height = 8 * 16 / 9

render_option = "-ql"                # -ql = nháp 15 fps để kiểm; thành phẩm LUÔN "-qh" (60 fps)
if __name__ == "__main__":
    import subprocess   # không dùng os.system: cmd.exe làm hỏng dấu ngoặc kép khi đường dẫn có dấu cách
    subprocess.run([sys.executable, "-m", "manim", str(Path(__file__).resolve()), *render_option.split(), "-a"],
                   cwd=Path(__file__).resolve().parent)

LoiDoc.thu_muc = Path(__file__).resolve().parent / "am-thanh"
LoiDoc.mau_ten = "cau_{so:02d}.mp3"
KY_TU_MOI_GIAY = 13.4                # giọng Đất (đo tập 3: 1.482 ký tự → 110,5 s); ước câm từ am-thanh\loi-doc.txt
LoiDoc.thoi_luong_tam = {}
for _d in (LoiDoc.thu_muc / "loi-doc.txt").read_text(encoding="utf-8-sig").splitlines():
    if _d.strip() and not _d.lstrip().startswith("#") and "|" in _d:
        _so, _chu = _d.split("|", 1)
        LoiDoc.thoi_luong_tam[int(_so)] = round(max(1.5, len(_chu.strip()) / KY_TU_MOI_GIAY), 2)

THU = False                          # True: hiện vùng bị che (TikTok) để canh bố cục
CX = TAM_X                           # tâm ngang vùng an toàn


class Canh1(MovingCameraScene):
    """1. ĐỀ — chép lại đề (môi trường de). Có % hinh: → dựng lại hình đó, hình lên ngay từ câu 1.
    Tô màu các số/dữ kiện (màu dùng lại ở lời giải)."""
    def construct(self):
        mo_canh_navy(self, thu=THU)
        tieu = tieu_de_navy("<Chữ>", "<nhấn>", "<chữ>", x=0)
        doc(self, 1, FadeIn(tieu, shift=LEFT * 0.3, lag_ratio=0.01), toi_da=2.4)


class Canh2(MovingCameraScene):
    """2. LỜI GIẢI — mỗi dòng loigiai = 1 doc(): hiện đúng một bước. Số cùng màu với dữ kiện trong đề; kết quả hiện thẳng.
    Dòng "Vì sao?" = điểm nhấn: cảnh minh họa theo % canh-goi-y (lia sang khung x=10 rồi lia về: mo_canh_navy(self, khung=(0, 10))).
    Dài quá vùng an toàn → dời camera xuống / thu bước cũ, không ép chữ nhỏ."""
    def construct(self):
        mo_canh_navy(self, thu=THU)
        # doc(self, k, ...)


class Canh3(MovingCameraScene):
    """3. BÀI TƯƠNG TỰ — đề (tuluyen) + đáp số (viên thuốc VANG), KHÔNG giải."""
    def construct(self):
        mo_canh_navy(self, thu=THU)
        # Trước mỗi doc() có nhãn/vòng/khung bao gần nhau: kiem_chong(ten1=..., ten2=...) (truyền từng vật riêng)
        # doc(self, k, ...)
        self.wait(1.5)
