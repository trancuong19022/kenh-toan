r"""Thumbnail L9-B16-001 (theo CLAUDE.md mục "Short giới thiệu + thumbnail"):
CHỈ tên bài toán to, đậm, chuyển sắc DO → CAM → VANG; khung VANG "AM = ?"; hình phóng to, bớt nhãn điểm phụ (bỏ H),
đối tượng chính AM tô CAM → VANG, mặt liên quan △AKM tô TEAL.
  NGANG 1920×1080 (video chính):  py -3.11 -m manim -qh -s thumbnail_l9_b16_001.py ThumbNgang
  DỌC  1080×1920 (Short):         py -3.11 -m manim -qh -s thumbnail_l9_b16_001.py ThumbDoc
Ảnh → xuat\thumbnail-L9-B16-001.png / xuat\thumbnail-L9-B16-001-short.png (chép từ media_dir).
"""
import sys
from pathlib import Path

_p = Path(__file__).absolute().parent
while not (_p / "thu-vien" / "manim").is_dir() and _p.parent != _p:
    _p = _p.parent
sys.path.insert(0, str(_p / "thu-vien" / "manim"))

from manim import *
from manim_ultils import *                      # TexTemplate có gói vietnam
from hinh_phang import Diem, doan, duong_tron, goc_vuong, NEN2
from phong_cach_mau5 import DAI6

config.media_dir = r"C:\video-tam\manim"
DOC = "ThumbDoc" in " ".join(sys.argv)
if DOC:                                          # khung dọc: đặt TRƯỚC khi Scene khởi tạo camera
    config.frame_size = (1080, 1920)
    config.frame_width, config.frame_height = 8.0, 8.0 * 1920 / 1080

VANG = ManimColor("#F0D838")
CAM = ManimColor("#D89848")
TEAL = ManimColor("#68D0B8")


def hinh(O, R):
    """Hình câu c (OA = 2R): đường tròn, hai tiếp tuyến, BD, CD, CE, MK; AM nổi bật; △AKM tô teal."""
    O = np.array([O[0], O[1], 0.0])
    A = O + RIGHT * 2 * R
    B = O + np.array([R / 2, R * np.sqrt(3) / 2, 0])
    C = O + np.array([R / 2, -R * np.sqrt(3) / 2, 0])
    D = 2 * O - B
    u = normalize(D - B)
    E = B + np.dot(C - B, u) * u
    M = (C + E) / 2
    v = normalize(A - B)
    K = B + np.dot(M - B, v) * v
    W = 3.2 * R / 2                              # nét dày theo cỡ hình
    g = VGroup()
    g.add(Polygon(A, K, M, stroke_width=0, fill_color=TEAL, fill_opacity=0.35))
    g.add(duong_tron(O, R, net=W))
    for P, Q in [(A, B), (A, C), (O, A), (B, C), (B, D), (C, D), (C, E)]:
        g.add(doan(P, Q, net=W))
    g.add(doan(M, K, net=W, mau=TEAL))
    g.add(goc_vuong(K, M, B, a=0.12 * R, net=W * 0.7, mau=TEAL))
    am = Line(A, M, stroke_width=W * 2.6)
    am.set_color([CAM, VANG])
    g.add(am)
    for t, P, h in [("O", O, UL), ("A", A, RIGHT), ("B", B, UP), ("C", C, DOWN), ("D", D, DL), ("E", E, LEFT),
                    ("M", M, UP), ("K", K, UR)]:
        d = Diem(t, P, h, xa=0.22 * R, an_nhan=t in "EK")      # bớt nhãn điểm phụ (E, K)
        d.scale(R / 1.4, about_point=P)
        g.add(d)
    return g


def ten_bai(co):
    t = VGroup(Tex(r"\textbf{Hai tiếp tuyến}", font_size=co), Tex(r"\textbf{cắt nhau}", font_size=co))
    t.arrange(DOWN, buff=0.2, aligned_edge=LEFT)
    for x in t:
        x.set_color_by_gradient(*DAI6)
    return t


def khung_hoi(co):
    q = MathTex(r"AM = \,?", font_size=co, color=WHITE)
    q[0][:2].set_color(VANG)
    k = SurroundingRectangle(q, color=VANG, buff=0.28, stroke_width=6, corner_radius=0.12)
    return VGroup(k, q)


class ThumbNgang(Scene):
    def construct(self):
        self.camera.background_color = NEN2
        R = 1.95
        self.add(hinh((3.2 - R / 2, -0.15), R))
        t = ten_bai(92).to_edge(LEFT, buff=0.6).shift(UP * 1.3)
        self.add(t, khung_hoi(120).next_to(t, DOWN, buff=0.9).align_to(t, LEFT))


class ThumbDoc(Scene):
    def construct(self):
        self.camera.background_color = NEN2
        R = 2.0
        self.add(hinh((-R / 2 - 0.3, 0.2), R))
        t = ten_bai(86)
        t.move_to(UP * 5.0)
        for x in t:
            x.set_x(0)
        self.add(t, khung_hoi(130).move_to(DOWN * 4.4))
