"""Dùng chung cho chuỗi BÀI HÌNH ôn thi vào 10 (file "TS10 TỔNG HỢP ÔN TẬP", thầy giao 2026-12-24): L9-B29-001…006.
Bản DỌC khung TikTok (như L9-B16-013). Mỗi file video:
    sys.path thêm thư mục này + L9-B16-001 + L9-B16-007 + thu-vien\\manim → from ts10_chung import * → khoi_tao(__file__)
Gồm: intro_ts10 (câu đọc 00), hàm hình học số (chân đường vuông góc, giao hai đường, điểm trên đường tròn), quạt tô."""
from manim import *
from manim_ultils import *
from loi_doc import *
from bo_cuc_ngang import cau_hinh_ngang
from hinh_phang import *
from phong_cach_mau5 import hien, DAI6
from khung_tiktok import dung_khung_tiktok, vung_noi_dung, vung_giai, ten_xuong_day, RONG_TT, CAO_TT
from hinh_3d import vach_bang
from l9_b16_001_tiktok import doc_t, toi, dong, Trang, mui, VANG_DE, X0, X1, Y0, Y1, A_VUONG
from l9_b16_007_tiktok import (khoi_de, gach_duoi, dau_cau, pp, dung_trang, nut, khung_dk, so_do_chuoi, tieu_so_do)
import l9_b16_001_tiktok as _b1

VANG, NGOC = QUANG_MAU["vang"], QUANG_MAU["ngoc"]
CX = (X0 + X1) / 2                    # tâm ngang vùng an toàn


def khoi_tao(file_code):
    cau_hinh_ngang(file_code)
    config.frame_size = (1080, 1920) if _b1._cao_px >= 1080 else (270, 480)
    config.frame_width, config.frame_height = RONG_TT, CAO_TT
    _b1._MOC = None
    MathTex.set_default(tex_template=tex_template)


def yg():
    """(YG0, YG1) vùng giải (tên kênh đã xuống đáy)."""
    _, _, a, b = vung_giai()
    return a, b


# ================================================================ HÌNH HỌC SỐ (mảng 3 tọa độ)
def v3(x, y=0.0):
    return np.array([x, y, 0.0], dtype=float)


def tren_tron(O, r, do):
    O = np.asarray(O, dtype=float)
    return O + r * v3(np.cos(np.radians(do)), np.sin(np.radians(do)))


def chan(P, A, B):
    """Hình chiếu vuông góc của P lên đường thẳng AB."""
    P, A, B = (np.asarray(x, dtype=float) for x in (P, A, B))
    u = (B - A) / np.linalg.norm(B - A)
    return A + np.dot(P - A, u) * u


def giao_dt(P1, P2, Q1, Q2):
    """Giao điểm đường thẳng P1P2 với đường thẳng Q1Q2."""
    P1, P2, Q1, Q2 = (np.asarray(x, dtype=float) for x in (P1, P2, Q1, Q2))
    M = np.array([[P2[0] - P1[0], Q1[0] - Q2[0]], [P2[1] - P1[1], Q1[1] - Q2[1]]])
    t = np.linalg.solve(M, (Q1 - P1)[:2])
    return P1 + t[0] * (P2 - P1)


def giao_tron(P, Q, O, r, khac=None):
    """Giao của đường thẳng PQ với đường tròn (O; r): điểm khác `khac` (nếu cho), không thì điểm xa P hơn."""
    P, Q, O = (np.asarray(x, dtype=float) for x in (P, Q, O))
    d = Q - P
    a, b, c = d @ d, 2 * d @ (P - O), (P - O) @ (P - O) - r * r
    s = np.sqrt(max(b * b - 4 * a * c, 0))
    ds = [P + t * d for t in ((-b - s) / (2 * a), (-b + s) / (2 * a))]
    if khac is not None:
        return max(ds, key=lambda x: np.linalg.norm(x - np.asarray(khac, dtype=float)))
    return max(ds, key=lambda x: np.linalg.norm(x - P))


def quat(O, r, A, B, mau=VANG_DE, opa=0.32):
    """Hình quạt tô (cung nhỏ AB của đường tròn tâm O), nằm dưới các nét."""
    O, A, B = (np.asarray(getattr(x, "p", x), dtype=float) for x in (O, A, B))
    a0 = np.arctan2(*(A - O)[1::-1])
    a1 = np.arctan2(*(B - O)[1::-1])
    g = (a1 - a0 + PI) % TAU - PI
    q = Sector(radius=r, angle=g, start_angle=a0, arc_center=O, fill_color=mau, fill_opacity=opa, stroke_width=0)
    q.set_z_index(-2)
    return q


# ================================================================ INTRO (câu 00)
def intro_ts10(s, so_de, so_bai, cum="bài hình"):
    """Màn "ÔN THI VÀO LỚP 10 — Bài hình học — Đề n · Bài k". Câu 00 phải có cụm `cum` và "đề …"."""
    t1 = Tex(r"\textbf{ÔN THI VÀO LỚP 10}", font_size=58)
    t1.set_color_by_gradient(*DAI6)
    t2 = Tex(r"\textbf{Bài hình học}", font_size=42, color=WHITE)
    t3 = Tex(r"(câu 3 điểm)", font_size=30, color=WHITE).set_opacity(0.8)
    t5 = Tex(rf"\textbf{{Đề {so_de} \;·\; Bài {so_bai}}}", font_size=52, color=VANG_DE)
    g = VGroup(t1, VGroup(t2, t3).arrange(DOWN, buff=0.14), t5).arrange(DOWN, buff=0.5)
    if g.width > X1 - X0:
        g.scale_to_fit_width(X1 - X0)
    g.move_to([CX, (Y0 + Y1) / 2 + 0.3, 0])
    vach = Line([X0 + 0.6, 0, 0], [X1 - 0.6, 0, 0], stroke_width=2, color=VANG_DE).next_to(t1, DOWN, buff=0.2)
    khung = SurroundingRectangle(t5, color=VANG_DE, buff=0.16, stroke_width=2.4, corner_radius=0.08)
    doc_t(s, 0,
          (None, [FadeIn(t1, shift=DOWN * 0.3), GrowFromCenter(vach)], 0.9),
          (cum, [FadeIn(g[1], shift=UP * 0.2)], 0.7),
          ("đề", [FadeIn(t5, scale=1.3), Create(khung)], 0.7))
    s.play(FadeOut(VGroup(g, vach, khung), shift=UP * 0.3), run_time=0.6)


def thu_lam(s, so, y_tren):
    """Dòng "Thử làm trước khi xem sơ đồ nhé!" (câu đọc `so`); trả về dòng để FadeOut sau."""
    thu = dong(r"\textbf{Thử làm trước khi xem sơ đồ nhé!}", nhan=True)
    thu.align_to([X0, 0, 0], LEFT).align_to([0, y_tren, 0], UP)
    doc_t(s, so,
          (None, lambda: [hien(thu)], 0.8),
          (None, lambda: [Indicate(thu, color=VANG_DE, scale_factor=1.05)], 0.8))
    return thu


# ================================================================ CỠ CHỮ LỚN (chuỗi TS10: 34 thay 28 — vùng dưới hình còn trống nhiều)
CO = 34


def dong(*phan, co=CO, **kw):
    return _b1.dong(*phan, co=co, **kw)


def pp(nd):
    return dong(r"\textbf{Phương pháp:}", nd, nhan=True, khung="ngoc")


def dau_cau(y_dau, *phan):
    d = dong(*phan, nhan=True)
    d.align_to([X0, 0, 0], LEFT).align_to([0, y_dau, 0], UP)
    return d


def tieu_so_do(y, *phan):
    return dau_cau(y, *phan)
