r"""Thumbnail L9-B16-002 (theo CLAUDE.md mục "Short giới thiệu + thumbnail"):
CHỈ tên bài toán to, đậm, chuyển sắc DO → CAM → VANG; khung VANG "S_EBCD = ?"; hình phóng to, bớt nhãn điểm phụ (bỏ H),
đối tượng chính tứ giác EBCD tô CAM → VANG, đường chéo ED (chia hai tam giác) TEAL.
  NGANG 1920×1080 (video chính):  py -3.11 -m manim -qh -s thumbnail_l9_b16_002.py ThumbNgang
  DỌC  1080×1920 (Short):         py -3.11 -m manim -qh -s thumbnail_l9_b16_002.py ThumbDoc
Ảnh → xuat\thumbnail-L9-B16-002.png / xuat\thumbnail-L9-B16-002-short.png (chép từ media_dir).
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
    """Hình câu c (OA = 3R): đường tròn, hai tiếp tuyến, OA, BC, BD, AD, BE, CD; tứ giác EBCD tô CAM → VANG."""
    O = np.array([O[0], O[1], 0.0])
    A = O + RIGHT * 3 * R
    B = O + R * np.array([1 / 3, 2 * np.sqrt(2) / 3, 0])
    C = O + R * np.array([1 / 3, -2 * np.sqrt(2) / 3, 0])
    D = 2 * O - B
    u = normalize(A - D)
    E = D + np.dot(B - D, u) * u                 # ∠BED = 90° ⇒ E là chân đường vuông góc từ B xuống AD
    W = 3.2 * R / 2
    g = VGroup()
    tu_giac = Polygon(B, E, C, D, stroke_width=0, fill_opacity=0.55)     # tứ giác lồi B, E, C, D
    tu_giac.set_fill([CAM, VANG], opacity=0.55)
    g.add(tu_giac)
    g.add(duong_tron(O, R, net=W))
    for P, Q in [(A, B), (A, C), (O, A), (B, C), (B, D), (A, D), (B, E), (C, D)]:
        g.add(doan(P, Q, net=W))
    for P, Q in [(B, E), (E, C), (C, D), (D, B)]:                          # viền tứ giác
        ln = Line(P, Q, stroke_width=W * 2.2)
        ln.set_color([CAM, VANG])
        g.add(ln)
    g.add(Line(E, D, stroke_width=W * 1.8, color=TEAL))
    g.add(goc_vuong(E, B, D, a=0.12 * R, net=W * 0.7, mau=TEAL))
    for t, P, h in [("O", O, UL), ("A", A, RIGHT), ("B", B, UP), ("C", C, DOWN), ("D", D, DL), ("E", E, DR)]:
        d = Diem(t, P, h, xa=0.22 * R)
        d.scale(R / 1.4, about_point=P)
        g.add(d)
    return g


def ten_bai(co):
    t = VGroup(Tex(r"\textbf{Hai tiếp tuyến}", font_size=co), Tex(r"\textbf{và tứ giác EBCD}", font_size=co))
    t.arrange(DOWN, buff=0.2, aligned_edge=LEFT)
    for x in t:
        x.set_color_by_gradient(*DAI6)
    return t


def khung_hoi(co):
    q = MathTex(r"S_{EBCD} = \,?", font_size=co, color=WHITE)
    q[0][:5].set_color(VANG)
    k = SurroundingRectangle(q, color=VANG, buff=0.28, stroke_width=6, corner_radius=0.12)
    return VGroup(k, q)


class ThumbNgang(Scene):
    def construct(self):
        self.camera.background_color = NEN2
        R = 1.75
        self.add(hinh((5.6 - 3 * R, -0.1), R))
        t = ten_bai(84).to_edge(LEFT, buff=0.6).shift(UP * 1.4)
        self.add(t, khung_hoi(110).next_to(t, DOWN, buff=0.9).align_to(t, LEFT))


class ThumbDoc(Scene):
    def construct(self):
        self.camera.background_color = NEN2
        R = 1.45
        self.add(hinh((-2.2, 0.2), R))
        t = ten_bai(76)
        t.move_to(UP * 5.0)
        for x in t:
            x.set_x(0)
        self.add(t, khung_hoi(120).move_to(DOWN * 4.4))
