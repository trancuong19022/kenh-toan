r"""bo_cuc_ngang.py — Bố cục video NGANG 16:9 (khong-gian-ngang): chữ cột trái, hình 3D bên phải, đề trải ngang trên cùng.
Chuyển từ L11-B24-001 (08/12/2026) khi làm video 3D thứ hai (L11-B24-002).

    from bo_cuc_ngang import *
    cau_hinh_ngang(__file__)                       # đặt khung theo -ql/-qh, cache, LoiDoc + thời lượng tạm
    chu(r"[d:SO] $\perp$ [c:(ABCD)]")              # tô màu theo đánh dấu: [d:..] đường · [c:..] mặt · [v:..] VANG · [n:..] NGOC
    de, gach, tren = dat_de(de0, de_a, de_b)       # đề trên cùng + gạch ngang, `tren` = mép trên cột lời giải
    la = cot(buoc("dòng 1", "dòng 2"), buoc(...), tren=tren)

Màu CHỮ (CLAUDE.md mục 3D): lời giải trắng hết (buoc() tự bỏ đánh dấu màu); màu chỉ ở đề mục, "Ví dụ k." VANG,
a) b) NGOC, khung VANG cho định nghĩa/kết quả, viên thuốc dạng/bước.
"""
import re
from pathlib import Path

from manim import *
from phong_cach_navy import NEN, VANG, NGOC, DO, TRANG, XAM, vua_rong
from bo_cuc_doc import watermark
from loi_doc import LoiDoc
from hinh_3d import MAU_DUONG_NOI, MAU_MAT_NOI, xoay_camera

W, H_ = 8 * 16 / 9, 8.0                         # khung 16:9, cạnh ngắn = 8
Y_DAY = -H_ / 2 + 0.1 * H_                      # chừa 10 % đáy (thanh điều khiển YouTube)
X_COT = -6.0                                    # mép trái cột chữ (watermark chiếm x < −6,2)
X_CHIA = -0.3                                   # ranh cột chữ | hình
RONG_COT = X_CHIA - 0.2 - X_COT
VUNG_HINH = (X_CHIA + 0.2, W / 2 - 0.2, Y_DAY, 2.3)
CO = 30                                         # cỡ chữ lời giải
FOCAL = 80                                      # tiêu cự camera 3D (lớn ≈ chiếu song song)
KY_TU_MOI_GIAY = 14.3                           # ước thời lượng câu chưa có giọng (đo L11-B13-001; tập 3 là 13,4)
MA_MAU = {"d": MAU_DUONG_NOI, "c": MAU_MAT_NOI, "v": VANG, "n": NGOC}


def cau_hinh_ngang(file_code):
    """Gọi đầu file video ngang: khung 1920×1080 khi -qh (nháp -ql 480×270, có cache), media ở C:\video-tam\manim,
    LoiDoc đọc am-thanh\cau_NN.mp3 cạnh file code; câu chưa có mp3 → thời lượng ước từ loi-doc.txt."""
    cao = config.pixel_height                   # đọc TRƯỚC khi đặt frame_size (-ql 480 · -qm 720 · -qh 1080)
    config.media_dir = r"C:\video-tam\manim"
    config.disable_caching = cao >= 1080
    config.max_files_cached = 2000
    config.frame_size = (1920, 1080) if cao >= 1080 else (cao, 2 * round(cao * 9 / 32))
    config.frame_height = H_
    config.frame_width = W
    LoiDoc.thu_muc = Path(file_code).resolve().parent / "am-thanh"
    LoiDoc.mau_ten = "cau_{so:02d}.mp3"
    LoiDoc.thoi_luong_tam = {}
    f = LoiDoc.thu_muc / "loi-doc.txt"
    if f.exists():
        for d in f.read_text(encoding="utf-8-sig").splitlines():
            if d.strip() and not d.lstrip().startswith("#") and "|" in d:
                so, c = d.split("|", 1)
                c = re.sub(r"\[nghi:[\d.]+\]", "", c).strip()
                LoiDoc.thoi_luong_tam[int(so)] = round(max(1.5, len(c) / KY_TU_MOI_GIAY), 2)


# ----------------------------------------------------------------------------------------------- chữ
def chu(s, co=CO, dam=False, mau=TRANG):
    """Tex có tô màu theo đánh dấu [d:..] [c:..] [v:..] [n:..]. Phần còn lại màu `mau`."""
    p = re.split(r"\[([dcvn]):(.*?)\]", s)
    phan, mau_p = [], []
    for i in range(0, len(p), 3):
        phan.append(p[i]); mau_p.append(mau)
        if i + 1 < len(p):
            phan.append(p[i + 2]); mau_p.append(MA_MAU[p[i + 1]])
    gon, mau_g, dem_trang = [], [], ""
    for s_, m_ in zip(phan, mau_p):            # bỏ phần rỗng / chỉ có dấu cách (dồn dấu cách sang phần sau)
        if not s_.strip():
            dem_trang += s_
            continue
        gon.append(dem_trang + s_); mau_g.append(m_); dem_trang = ""
    if dam:
        gon = [r"\textbf{" + g + "}" for g in gon]
    t = Tex(*gon, font_size=co)
    for k, m_ in enumerate(mau_g):
        t[k].set_color(m_)
    return t


def trang(s):
    """Bỏ đánh dấu màu [d:..] [c:..] [v:..] [n:..] → chữ trắng."""
    return re.sub(r"\[[dcvn]:(.*?)\]", r"\1", s)


def de_muc(s, co=40):
    """Đề mục phần (A., B.): đậm, chuyển màu DO → VANG như video mẫu."""
    return Tex(r"\textbf{" + s + "}", font_size=co).set_color_by_gradient(DO, VANG)


def vien_thuoc(s, nen=VANG, co=32):
    """Viên thuốc: nền màu `nen`, chữ NEN đậm (dạng toán, bước)."""
    t = Tex(r"\textbf{" + s + "}", font_size=co, color=NEN)
    v = RoundedRectangle(width=t.width + 0.7, height=t.height + 0.36, corner_radius=(t.height + 0.36) / 2,
                         fill_color=nen, fill_opacity=1, stroke_width=0)
    return VGroup(v, t.move_to(v))


def buoc(*hang, co=CO):
    """Một bước lời giải = 1–2 hàng ngắn (≤ ~40 ký tự ở cỡ 30, cột 5,5 đơn vị). Chữ TRẮNG hết (bỏ đánh dấu màu)."""
    return VGroup(*[chu(trang(h), co=co) for h in hang]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)


def cot(*dong, tren, buff=0.3, x=X_COT, rong=RONG_COT):
    """Xếp các dòng thành cột trái, mép trên tại y = tren. Quá rộng → in cảnh báo và thu nhỏ."""
    g = VGroup(*dong).arrange(DOWN, buff=buff, aligned_edge=LEFT)
    if g.width > rong:
        k = max(range(len(g)), key=lambda i: g[i].width)
        print(f"[kiem_3d] cột chữ rộng {g.width:.2f} > {rong:.2f} (dòng {k}) → bị thu nhỏ, nên tách hàng")
    vua_rong(g, rong)
    g.move_to(ORIGIN).align_to([x, 0, 0], LEFT).align_to([0, tren, 0], UP)
    if g.get_bottom()[1] < Y_DAY:
        print(f"[kiem_3d] cột chữ thấp hơn đáy an toàn: {g.get_bottom()[1]:.2f} < {Y_DAY:.2f}")
    return g


def khung_kq(m):
    """Khung VANG quanh định nghĩa / kết quả."""
    return SurroundingRectangle(m, color=VANG, buff=0.12, corner_radius=0.08, stroke_width=2)


def dat_de(*dong, co=28):
    """Khối đề trên cùng + gạch ngang. Trả về (de, gach, y_tren_cot)."""
    de = VGroup(*dong).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    vua_rong(de, W / 2 - 0.3 - X_COT)
    de.align_to([X_COT, 0, 0], LEFT).align_to([0, 3.78, 0], UP)
    gach = Line([X_COT, de.get_bottom()[1] - 0.16, 0], [W / 2 - 0.4, de.get_bottom()[1] - 0.16, 0],
                color=XAM, stroke_width=1.5, stroke_opacity=0.5)
    return de, gach, gach.get_y() - 0.35


def khoi_de(phan, nhan=r"\textbf{Đề bài.}", co=28, rong="44em"):
    """Đề 3D ngang (thầy chốt L11-B13-001): MỘT Tex minipage căn đều hai bên, chỉ nhãn "Đề bài." VANG, còn lại TRẮNG.
    phan = các câu đề (mỗi phần = 1 câu đọc). Trả (de, gach, tren); de.cau[k] = câu đọc k (câu 0 kèm nhãn) → Write(de.cau[k]).
    44em ≈ 12,8 đơn vị ở cỡ 28 = hết bề ngang khối đề."""
    de = Tex(nhan, *phan, font_size=co, arg_separator=" ", tex_environment="minipage}{" + rong, color=TRANG)
    de[0].set_color(VANG)
    _, gach, tren = dat_de(de)                  # dat_de dời cả nhóm → dùng lại chính Tex (còn đánh chỉ số de[k])
    de.cau = VGroup(VGroup(de[0], de[1]), *de[2:])
    return de, gach, tren


def hoi_dem(sc, hoi, giay=6):
    """Câu hỏi `hoi` (đã hiện ở cột trái) + vòng đếm ngược ngay dưới; hết giờ cả hai biến mất."""
    from hinh_3d import dem_nguoc, ghim_truoc
    vat, chay = dem_nguoc(giay)
    vat.next_to(hoi, DOWN, buff=0.35).align_to(hoi, LEFT).shift(RIGHT * 0.2)
    ghim_truoc(sc, vat)
    sc.play(FadeIn(vat), run_time=0.3)
    sc.play(chay, run_time=giay, rate_func=linear)
    sc.play(FadeOut(vat), FadeOut(hoi), run_time=0.4)


# ----------------------------------------------------------------------------------------------- cảnh 3D
def mo_canh_3d(sc, phi, theta, lech):
    """Mở cảnh 3D ngang (scene dùng camera_class=CameraLech): nền NEN, góc camera, dời ảnh hình `lech`, watermark trái."""
    sc.camera.background_color = NEN
    sc.camera.lech_man = np.array(lech, dtype=float)
    sc.set_camera_orientation(phi=phi, theta=theta, focal_distance=FOCAL)
    sc.camera.should_apply_shading = False
    sc.wm = watermark()
    sc.add_fixed_in_frame_mobjects(sc.wm)


def xoa_het(sc, run_time=0.6):
    """Hết đoạn: mờ hết mọi thứ trừ watermark (cảnh sau mở từ màn trống)."""
    vat = [m for m in sc.mobjects if m is not getattr(sc, "wm", None) and not isinstance(m, ValueTracker)]
    sc.play(*[FadeOut(m) for m in vat], run_time=run_time)


def xoay_qua_lai(sc, theta=None, phi=None):
    """Camera tới (phi, theta) rồi về góc cũ (hinh_3d.xoay_camera, ve=True)."""
    return xoay_camera(sc, theta=theta, phi=phi, ve=True)
