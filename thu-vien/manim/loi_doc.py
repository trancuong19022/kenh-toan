"""loi_doc.py — Cho lời đọc (file âm thanh từng câu) TỰ CANH THỜI GIAN cảnh Manim.

Không cần sang CapCut kéo từng đoạn: mỗi câu đọc gắn với hiệu ứng của nó,
hiệu ứng chạy vừa trong lúc đọc, câu dài thì hình tự đứng chờ cho tới khi đọc xong.

Cách dùng (đặt file này cạnh manim_ultils.py):

    from loi_doc import *
    LoiDoc.thu_muc = Path(__file__).resolve().parent / "AmThanh"   # thư mục chứa "1 (1).mp3", "1 (2).mp3"...

    class exp1(Scene):
        def construct(self):
            doc(self, 1, Write(tieu_de_bai))                          # câu 1: hiện tiêu đề trong lúc đọc
            doc(self, 2, Create(cir), FadeIn(dot_O))                   # câu 2
            doc(self, 3)                                               # câu 3: chỉ đọc, hình đứng yên
            doc(self, 4, FadeIn(dong_1, shift=LEFT * 0.3, lag_ratio=0.01), ti_le=0.9)

Tham số:
    ti_le      hiệu ứng chiếm bao nhiêu phần thời gian câu đọc (mặc định 0.7; phần còn lại hình đứng yên)
    toi_da     hiệu ứng không dài quá số giây này (mặc định 3) để không quá chậm khi câu rất dài
    nghi       khoảng lặng sau câu (mặc định tự động theo nghi_sau: 0,6 / 2,5 / 3,5 s)
"""
import re
import subprocess
from pathlib import Path
from manim import *


class LoiDoc:
    thu_muc = Path("AmThanh")
    mau_ten = "1 ({so}).mp3"                 # đổi nếu file đặt tên khác, ví dụ "cau_{so:02d}.mp3"
    thoi_luong_tam = {}                      # {so: giây} dựng thử khi CHƯA có giọng đọc (câm, theo ước lượng)
    _bo_nho = {}

    @classmethod
    def file(cls, so):
        f = Path(cls.thu_muc) / cls.mau_ten.format(so=so)
        if not f.exists():
            raise FileNotFoundError(f"Không thấy file lời đọc câu {so}: {f}")
        return f

    @classmethod
    def co_file(cls, so):
        return (Path(cls.thu_muc) / cls.mau_ten.format(so=so)).exists()

    @classmethod
    def do_dai(cls, so):
        """Độ dài (giây) của câu đọc số `so` (chưa có file thì lấy thoi_luong_tam)."""
        if so not in cls._bo_nho:
            if not cls.co_file(so) and so in cls.thoi_luong_tam:
                return cls.thoi_luong_tam[so]
            f = str(cls.file(so))
            try:                       # ffprobe (đi kèm FFmpeg)
                kq = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                     "-of", "csv=p=0", f], capture_output=True, text=True)
                cls._bo_nho[so] = float(kq.stdout.strip())
            except (FileNotFoundError, ValueError):   # máy không có ffprobe: dùng thư viện av của Manim
                import av
                with av.open(f) as c:
                    cls._bo_nho[so] = c.duration / 1_000_000
        return cls._bo_nho[so]

    _chu = None
    _nghi_tay = None

    @classmethod
    def _nap_chu(cls):
        if cls._chu is None:
            cls._chu, cls._nghi_tay = {}, {}
            f = Path(cls.thu_muc) / "loi-doc.txt"
            if f.exists():
                for dong in f.read_text(encoding="utf-8-sig").splitlines():
                    m = re.match(r"\s*(\d+)\s*\|\s*(.*)", dong)
                    if m:
                        chu, giay = tach_nghi(m.group(2))
                        cls._chu[int(m.group(1))] = chu
                        if giay is not None:
                            cls._nghi_tay[int(m.group(1))] = giay

    @classmethod
    def chu(cls, so):
        """Chữ của câu `so` (đã bỏ dấu [nghi:x]) đọc từ <thu_muc>\\loi-doc.txt (dòng 'NN | chữ'); không có → ''."""
        cls._nap_chu()
        return cls._chu.get(so, "")

    @classmethod
    def nghi_tay(cls, so):
        """Số giây ghi tay bằng dấu [nghi:x] cuối câu `so` trong loi-doc.txt; không có → None."""
        cls._nap_chu()
        return cls._nghi_tay.get(so)


# Nhịp nghỉ sau câu (góp ý B24, 12/2026): không dồn nhịp, hỏi xong phải chờ người xem nghĩ.
NGHI_CAU = 0.6        # giữa hai câu thường
NGHI_MUC = 2.5        # trước câu mở đề mục (Phần, Mục, Câu a, Ví dụ, Tóm lại)
NGHI_HOI = 3.5        # sau câu hỏi: kết thúc '?', BẮT ĐẦU bằng 'Tìm', hoặc câu đề 'Câu a…/Ví dụ…' có 'Tìm'
NGHI_CANH = 3.0       # khoảng lặng khi sang cảnh (tính từ lúc hết tiếng câu cuối), xem nghi_canh()
_DE_MUC = re.compile(r"^(Phần|Mục|Câu [a-zđ]\b|Ví dụ|Tóm lại)", re.IGNORECASE)
_DAU_NGHI = re.compile(r"\s*\[nghi:\s*([\d.,]+)\s*\]\s*$")


def tach_nghi(chu):
    """'… chữ [nghi:2.5]' → ('… chữ', 2.5); không có dấu → (chữ, None). tao_giong.py dùng hàm này
    để BỎ dấu trước khi gửi ElevenLabs (dấu không bao giờ được đọc thành tiếng)."""
    m = _DAU_NGHI.search(chu)
    if not m:
        return chu.strip(), None
    return chu[:m.start()].strip(), float(m.group(1).replace(",", "."))


def nghi_sau(so):
    """Khoảng lặng sau câu `so`, theo loi-doc.txt (thứ tự ưu tiên):
      1. dấu [nghi:x] cuối câu → x giây. Dùng cho câu dẫn hình mới cần quan sát, vd
             05 | Nhìn từ phía này, nhiều bạn sẽ chọn điểm hát phẩy. [nghi:2.5]
      2. câu kết thúc '?', BẮT ĐẦU bằng 'Tìm', hoặc câu đề (bắt đầu 'Câu a/b/c…' / 'Ví dụ') có chữ 'Tìm'
         → NGHI_HOI (chữ 'tìm' thường giữa câu giảng không tính);
      3. câu SAU mở đề mục (Phần, Mục, Câu a, Ví dụ, Tóm lại) → NGHI_MUC;
      4. còn lại NGHI_CAU. Không có loi-doc.txt → NGHI_CAU.
    Sửa dấu [nghi:x] KHÔNG cần tạo lại giọng (file mp3 giữ nguyên)."""
    tay = LoiDoc.nghi_tay(so)
    if tay is not None:
        return tay
    c, sau = LoiDoc.chu(so), LoiDoc.chu(so + 1)
    cau_de = bool(re.match(r"(Câu [a-zđ]\b|Ví dụ)", c, re.IGNORECASE)) and re.search(r"\bTìm\b", c)
    if c.endswith("?") or re.match(r"Tìm\b", c) or cau_de:
        return NGHI_HOI
    if sau and _DE_MUC.match(sau):
        return NGHI_MUC
    return NGHI_CAU


def nghi_canh(scene, giay=NGHI_CANH):
    """Cuối cảnh: chờ sao cho từ lúc hết tiếng câu cuối tới hết cảnh đủ `giay` (không cộng dồn với nghỉ sau câu)."""
    het = getattr(scene, "_het_tieng", None)
    bay_gio = _gio(scene)
    da = (bay_gio - het) if None not in (het, bay_gio) else 0.0
    if giay - da > 0.01:
        scene.wait(giay - da)


def _ghi_moc(so, bat_dau, dung_yen, het, canh=None, anim=None):
    """Biến môi trường KIEM_MOC (kiem_render.py đặt) → ghi 1 dòng JSON mốc thật của câu: bắt đầu, hết hoạt cảnh, hết câu,
    tên cảnh (Canh1…) và số thứ tự hoạt cảnh của câu (cho render.ps1 -anh -cau N → manim -s -n 0,anim)."""
    import json
    import os
    duong = os.environ.get("KIEM_MOC")
    if duong and None not in (bat_dau, dung_yen, het):
        with open(duong, "a", encoding="utf-8") as f:
            f.write(json.dumps({"cau": so, "bat_dau": bat_dau, "dung_yen": dung_yen, "het": het,
                                "canh": canh, "anim": anim}) + "\n")


def _so_play(scene):
    try:
        return int(scene.renderer.num_plays)
    except (AttributeError, TypeError, ValueError):
        return None


def _gio(scene):
    try:
        return float(scene.renderer.time)
    except (AttributeError, TypeError, ValueError):
        return None


def doc(scene, so, *hieu_ung, ti_le=0.7, toi_da=3.0, nghi=None, **kwargs):
    """Phát câu đọc số `so` và chạy các hiệu ứng vừa trong thời gian câu đó.
    nghi=None: lặng sau câu tự động theo nghi_sau(so) ([nghi:x] trong loi-doc.txt · hỏi 3,5 s · trước đề mục 2,5 s
    · thường 0,6 s); truyền số để ép riêng. Cuối cảnh gọi nghi_canh(scene) thay cho scene.wait(...).
    Có KIEM_MOC: ghi mốc thật (lúc hết hoạt cảnh = cảnh đứng yên) để kiem_render lấy khung đúng lúc."""
    if nghi is None:
        nghi = nghi_sau(so)
    t = LoiDoc.do_dai(so)
    bat_dau = _gio(scene)
    anim = _so_play(scene)               # số thứ tự hoạt cảnh của câu (play nếu có, không thì wait)
    if LoiDoc.co_file(so):
        # Lỗi cache Manim (-ql): hoạt cảnh trước lấy từ cache thì renderer.skip_animations còn True tới lần play sau
        # → add_sound bị BỎ (clip nháp mất tiếng ở câu ngay sau phần không sửa). Trả cờ về trạng thái gốc trước khi thêm tiếng.
        r = scene.renderer
        if getattr(r, "skip_animations", False) and not getattr(r, "_original_skipping_status", True):
            r.skip_animations = False
        scene.add_sound(str(LoiDoc.file(so)))
    da_chay = 0.0
    if hieu_ung:
        da_chay = max(0.3, min(t * ti_le, toi_da))
        scene.play(*hieu_ung, run_time=da_chay, **kwargs)
    dung_yen = _gio(scene)
    con_lai = t - da_chay + nghi
    if con_lai > 0:
        scene.wait(con_lai)
    if bat_dau is not None:
        scene._het_tieng = bat_dau + t           # cho nghi_canh(): lặng cuối cảnh tính từ lúc hết tiếng
    _ghi_moc(so, bat_dau, dung_yen, _gio(scene), type(scene).__name__, anim)


def ghep_nghe_thu(ra=None, nghi=0.4, tu=1, den=None):
    """Ghép các câu đọc (theo LoiDoc.thu_muc / mau_ten) thành 1 file nghe thử, mỗi câu cách nhau `nghi` giây.
    Mặc định ra <thu_muc>\\nghe-thu-ca-tap.mp3. Cần ffmpeg. Trả về (đường dẫn, độ dài giây).
        py -3.11 -c "import sys; sys.path.insert(0, r'..\\..\\thu-vien\\manim'); from loi_doc import *;
                     LoiDoc.thu_muc='am-thanh'; LoiDoc.mau_ten='cau_{so:02d}.mp3'; print(ghep_nghe_thu())" """
    ds, so = [], tu
    while den is None or so <= den:
        if not LoiDoc.co_file(so):
            break
        ds.append(str(LoiDoc.file(so)))
        so += 1
    if not ds:
        raise FileNotFoundError(f"Không có câu đọc nào trong {LoiDoc.thu_muc}")
    ra = str(ra or Path(LoiDoc.thu_muc) / "nghe-thu-ca-tap.mp3")
    vao = [x for f in ds for x in ("-i", f)]
    loc = "".join(f"[{k}:a]apad=pad_dur={nghi}[a{k}];" for k in range(len(ds)))
    loc += "".join(f"[a{k}]" for k in range(len(ds))) + f"concat=n={len(ds)}:v=0:a=1[out]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", *vao, "-filter_complex", loc, "-map", "[out]", "-b:a", "128k", ra],
                   check=True)
    kq = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", ra],
                        capture_output=True, text=True)
    print(f"Ghép {len(ds)} câu → {ra}")
    return ra, float(kq.stdout.strip())


def bang_do_dai(tu=1, den=None):
    """In bảng độ dài từng câu (để lên kịch bản). Chạy: python -c "from loi_doc import *; bang_do_dai()" """
    so, tong = tu, 0.0
    while den is None or so <= den:
        try:
            t = LoiDoc.do_dai(so)
        except FileNotFoundError:
            break
        tong += t
        print(f"Câu {so:3d}: {t:5.2f} s   (cộng dồn {tong:6.1f} s)")
        so += 1
    print(f"Tổng: {tong:.1f} s ({tong / 60:.1f} phút)")
