r"""L9-B18-001 — Đồ thị hàm số y = ax² (a ≠ 0): cách vẽ parabol, tìm tung độ, tìm hoành độ. Bản DỌC khung TikTok.
Ví dụ: y = ½x² có đồ thị (P). a) vẽ (P); b) tung độ điểm có hoành độ −4 (= 8); c) hoành độ điểm có tung độ 8 (= ±4).
Mục lục (câu đọc → am-thanh\loi-doc.txt; kịch bản: kich-ban.md — NHÁP):
  Canh1  lý thuyết: parabol, đỉnh O, trục đối xứng Oy, a > 0 / a < 0     01–05
  Canh2  đề ví dụ                                                     06–07
  Canh3  câu a: bảng giá trị → chấm điểm → (bẫy gấp khúc) → nối cong       08–15
  Canh4  câu b: biết hoành độ → tung độ                                16–20
  Canh5  câu c: biết tung độ → hoành độ (hai giá trị đối nhau, lưu ý)     21–27
  Canh6  ghi nhớ (chỉ chữ)                                            28–29
Lệnh (trong thư mục này, R = ..\..\..\..\..\render.ps1):  R l9_b18_001_tiktok.py -ql -canh 1
"""
import sys
from pathlib import Path

_d = Path(__file__).absolute().parent
_b16 = _d.parent.parent / "B16-vi-tri-tuong-doi-duong-thang-va-duong-tron"
sys.path.insert(0, str(_b16 / "L9-B16-001"))
sys.path.insert(0, str(_b16 / "L9-B16-007"))
_p = _d
while not (_p / "thu-vien" / "manim").is_dir() and _p.parent != _p:
    _p = _p.parent
sys.path.insert(0, str(_p / "thu-vien" / "manim"))

from manim import *
from manim_ultils import *
from loi_doc import *
from bo_cuc_ngang import cau_hinh_ngang
from phong_cach_mau5 import hien, DAI6
from hinh_phang import QUANG_MAU, Diem, MAU_CHAM2, sang, tat
from khung_tiktok import dung_khung_tiktok, vung_giai, ten_xuong_day
from l9_b16_001_tiktok import doc_t, toi, dong, Trang, VANG_DE, X0, X1, Y0, Y1
from l9_b16_007_tiktok import khoi_de, gach_duoi, dau_cau, pp

import l9_b16_001_tiktok as _b1
from khung_tiktok import RONG_TT, CAO_TT
cau_hinh_ngang(__file__)
config.frame_size = (1080, 1920) if _b1._cao_px >= 1080 else (270, 480)
config.frame_width, config.frame_height = RONG_TT, CAO_TT
_b1._MOC = None
MathTex.set_default(tex_template=tex_template)

VANG, NGOC = QUANG_MAU["vang"], QUANG_MAU["ngoc"]
DO = ManimColor("#F06A5A")
_, _, YG0, YG1 = vung_giai(CAO_TT)
print(f"[kiem] vùng giải y {YG0:.2f} … {YG1:.2f}")


# ================================================================ HỆ TRỤC + PARABOL
class HeTruc:
    """Hệ trục Oxy vẽ tay: gốc `goc` (tọa độ màn), `u` đơn vị/1 đơn vị trục; xr, yr = (min, max) của trục."""

    def __init__(self, goc, u, xr, yr, so_x=(), so_y=(), co=20):
        self.goc, self.u, self.xr, self.yr = np.array(goc, dtype=float), u, xr, yr
        P = self.p
        self.luoi = VGroup(*[Line(P(x, yr[0] + 0.2), P(x, yr[1] - 0.2)) for x in range(int(np.ceil(xr[0] + 0.2)), int(xr[1] - 0.2) + 1) if x],
                           *[Line(P(xr[0] + 0.2, y), P(xr[1] - 0.2, y)) for y in range(int(np.ceil(yr[0] + 0.2)), int(yr[1] - 0.2) + 1) if y]
                           ).set_stroke(WHITE, 1, opacity=0.10)
        kw = dict(buff=0, stroke_width=2.0, tip_length=0.16, max_tip_length_to_length_ratio=1, color=WHITE)
        self.ox = Arrow(P(xr[0], 0), P(xr[1], 0), **kw)
        self.oy = Arrow(P(0, yr[0]), P(0, yr[1]), **kw)
        self.nx = MathTex("x", font_size=co + 6).next_to(P(xr[1], 0), DOWN, buff=0.12).shift(LEFT * 0.08)
        self.ny = MathTex("y", font_size=co + 6).next_to(P(0, yr[1]), RIGHT, buff=0.12).shift(DOWN * 0.08)
        vach = VGroup()
        so = VGroup()
        for x in so_x:
            vach.add(Line(P(x, 0) + DOWN * 0.05, P(x, 0) + UP * 0.05))
            so.add(MathTex(str(x).replace("-", "-"), font_size=co).next_to(P(x, 0), DOWN, buff=0.1))
        for y in so_y:
            vach.add(Line(P(0, y) + LEFT * 0.05, P(0, y) + RIGHT * 0.05))
            so.add(MathTex(str(y), font_size=co).next_to(P(0, y), LEFT, buff=0.1))
        self.vach = vach.set_stroke(WHITE, 1.6)
        self.so = so.set_opacity(0.85)
        self.O = Diem("O", P(0, 0), huong=DL)
        self.O.nhan.scale(0.85)

    def p(self, x, y):
        return self.goc + self.u * np.array([x, y, 0.0])

    def tat_ca(self):
        return VGroup(self.luoi, self.ox, self.oy, self.nx, self.ny, self.vach, self.so, self.O)

    def ve(self):
        return [FadeIn(self.luoi), GrowArrow(self.ox), GrowArrow(self.oy), FadeIn(self.nx), FadeIn(self.ny),
                FadeIn(self.vach), FadeIn(self.so), FadeIn(self.O)]

    def parabol(self, a, x0, x1, mau=WHITE, net=3.0):
        return ParametricFunction(lambda t: self.p(t, a * t * t), t_range=[x0, x1, 0.02],
                                  stroke_width=net, color=mau)

    def gion(self, x, y, mau=WHITE):
        """Hai đường gióng đứt nét từ trục tới điểm (x; y)."""
        return VGroup(DashedLine(self.p(x, 0), self.p(x, y), dash_length=0.07),
                      DashedLine(self.p(0, y), self.p(x, y), dash_length=0.07)).set_stroke(mau, 1.6, opacity=0.8)

    def cham(self, x, y, mau=MAU_CHAM2, r=0.06):
        return Dot(self.p(x, y), radius=r, color=mau)


def nhan_toa_do(tex, p, huong, co=24, mau=WHITE):
    return MathTex(tex, font_size=co, color=mau).next_to(p, huong, buff=0.1)


# ---------------------------------------------------------------- hình chính (Cảnh 3–5)
U = 0.55
XR, YR = (-4.7, 4.7), (-0.9, 8.75)
GOC = np.array([-0.5, YG1 - 0.1 - YR[1] * U, 0.0])
DIEM_BANG = [(-2, 2), (-1, 0.5), (0, 0), (1, 0.5), (2, 2)]
X_PAR = 4.08                                    # vẽ (P) tới y = ½·4,12² ≈ 8,5


def he_chinh():
    return HeTruc(GOC, U, XR, YR, so_x=[-4, -3, -2, -1, 1, 2, 3, 4], so_y=[1, 2, 3, 4, 5, 6, 7, 8])


Y_TREN_CHU = GOC[1] + YR[0] * U - 0.42           # mép trên cột chữ (dưới số trục x)
print(f"[kiem] gốc O = {GOC[1]:.2f}, chữ từ {Y_TREN_CHU:.2f} xuống {YG0:.2f}")


def bang_gia_tri():
    """Bảng 2 hàng: x | −2 −1 0 1 2 ; y = ½x² | 2 ½ 0 ½ 2. Trả (VGroup tổng, ô x, ô y, kẻ, đầu hàng)."""
    rong0, rong = 1.45, (X1 - X0 - 1.45) / 5
    cao = 0.62
    xs = [X0, X0 + rong0] + [X0 + rong0 + rong * (i + 1) for i in range(5)]
    ys = [0, -cao, -2 * cao]
    ke = VGroup(*[Line([xs[0], y, 0], [xs[-1], y, 0]) for y in ys],
                *[Line([x, ys[0], 0], [x, ys[-1], 0]) for x in xs]).set_stroke(WHITE, 1.4, opacity=0.6)
    tam = lambda c, r: np.array([(xs[c] + xs[c + 1]) / 2, (ys[r] + ys[r + 1]) / 2, 0.0])
    dau = VGroup(MathTex("x", font_size=30).move_to(tam(0, 0)),
                 MathTex(r"y=\dfrac12x^2", font_size=26).move_to(tam(0, 1)))
    ox = VGroup(*[MathTex(str(x), font_size=30).move_to(tam(i + 1, 0)) for i, (x, _) in enumerate(DIEM_BANG)])
    oy = VGroup(*[MathTex(t, font_size=30, color=VANG_DE).move_to(tam(i + 1, 1))
                  for i, t in enumerate(["2", r"\dfrac12", "0", r"\dfrac12", "2"])])
    return VGroup(ke, dau, ox, oy), ox, oy, ke, dau


class HinhChinh:
    """Hình dùng chung Cảnh 3–5: hệ trục + 5 điểm bảng + (P)."""

    def __init__(self):
        self.h = he_chinh()
        h = self.h
        self.cham = [h.cham(x, y) for x, y in DIEM_BANG]
        self.gion = [h.gion(x, y) for x, y in DIEM_BANG]
        self.P = h.parabol(0.5, -X_PAR, X_PAR, net=3.2)
        self.ten_P = MathTex("(P)", font_size=28).next_to(h.p(3.3, 0.5 * 3.3 ** 2), RIGHT, buff=0.12)

    def xong_a(self):
        """Trạng thái cuối câu a (để vào Cảnh 4, 5)."""
        return VGroup(self.h.tat_ca(), self.P, self.ten_P, *self.cham)


# ================================================================ CẢNH 1 — Lý thuyết (01–05)
class Canh1(Scene):
    def construct(self):
        s = self
        khung1 = dung_khung_tiktok(s, lop=9)
        khung1[2].become(ten_xuong_day(khung1).target_mobject)
        tieu = Tex(r"\textbf{Đồ thị hàm số} $\boldsymbol{y = ax^2}$ \textbf{(}$\boldsymbol{a \ne 0}$\textbf{)}",
                   font_size=40).align_to([X0, 0, 0], LEFT).align_to([0, Y1, 0], UP)
        tieu[0][:10].set_color_by_gradient(*DAI6)
        gach = gach_duoi(tieu)
        u1 = 0.92
        h = HeTruc([-0.25, tieu.get_bottom()[1] - 0.55 - 3.3 * u1, 0], u1, (-2.95, 2.95), (-3.3, 3.3),
                   so_x=[-2, -1, 1, 2], so_y=[-2, -1, 1, 2])
        X1P = 2.5
        par = h.parabol(0.5, -X1P, X1P, net=3.2)
        par_am = h.parabol(-0.5, -X1P, X1P, net=3.2)
        ct = MathTex(r"y=\dfrac12x^2", font_size=30, color=VANG_DE).next_to(h.p(X1P, 3.1), LEFT, buff=0.2)
        ct_am = MathTex(r"y=-\dfrac12x^2", font_size=30, color=NGOC).next_to(h.p(X1P, -3.1), LEFT, buff=0.2)
        ten = Tex(r"\textit{parabol}", font_size=28).next_to(h.p(-X1P, 3.1), RIGHT, buff=0.25)
        y_chu = h.p(0, -3.3)[1] - 0.4
        d1 = dong(r"$a>0$: parabol nằm \textbf{phía trên} trục hoành, $O$ là điểm \textbf{thấp nhất}.", co=32)
        d2 = dong(r"$a<0$: parabol nằm \textbf{phía dưới} trục hoành, $O$ là điểm \textbf{cao nhất}.", co=32)
        d1[0][:4].set_color(VANG_DE)
        d2[0][:4].set_color(NGOC)
        VGroup(d1, d2).arrange(DOWN, buff=0.2, aligned_edge=LEFT).align_to([X0, 0, 0], LEFT).align_to([0, y_chu, 0], UP)
        print(f"[kiem] Cảnh 1: chữ đáy {d2.get_bottom()[1]:.2f} (vùng đáy {YG0:.2f})")
        tren = Rectangle(width=h.u * 5.8, height=h.u * 3.3, stroke_width=0, fill_color=VANG_DE, fill_opacity=0.10
                         ).move_to(h.p(0, 1.65))
        duoi = tren.copy().set_fill(NGOC, 0.10).move_to(h.p(0, -1.65))
        trai = h.parabol(0.5, -X1P, 0, mau=VANG_DE, net=4)

        # 01 mở bài
        doc_t(s, 1,
              (None, [hien(tieu), Create(gach)], 1.4),
              ("tìm tung độ", lambda: [LaggedStart(*h.ve(), lag_ratio=0.08)], 1.4))
        # 02 "… gọi là đường pa-ra-bôn, có đỉnh là gốc tọa độ o."
        doc_t(s, 2,
              ("một đường cong", lambda: [Create(par), FadeIn(ct)], 1.6),
              ("pa ra bôn", lambda: [FadeIn(ten, shift=UP * 0.1)], 0.5),
              ("gốc tọa độ o", lambda: toi(s, (h.O, "vang")), 0.6))
        # 03 "Pa-ra-bôn nhận trục tung làm trục đối xứng."
        doc_t(s, 3,
              ("trục tung", lambda: toi(s, (h.oy, "ngoc")), 0.6),
              ("trục đối xứng", lambda: [Create(trai)], 0.7),
              (None, lambda: [Rotate(trai, PI, axis=UP, about_point=h.p(0, 0))], 1.2),
              (None, lambda: [FadeOut(trai)] + toi(s), 0.5))
        # 04 "Nếu a lớn hơn không, … phía trên trục hoành, và o là điểm thấp nhất."
        doc_t(s, 4,
              (None, [hien(d1)], 1.0),
              ("phía trên trục hoành", lambda: [FadeIn(tren)] + toi(s, (h.ox, "vang")), 0.6),
              ("điểm thấp nhất", lambda: toi(s, (h.O, "vang")), 0.6))
        # 05 "Nếu a bé hơn không, … phía dưới trục hoành, và o là điểm cao nhất."
        doc_t(s, 5,
              (None, [hien(d2), FadeOut(tren)] + toi(s), 1.0),
              ("phía dưới", lambda: [ReplacementTransform(par, par_am), ReplacementTransform(ct, ct_am),
                                    ten.animate.next_to(h.p(-X1P, -3.1), RIGHT, buff=0.25), FadeIn(duoi)], 1.4),
              ("điểm cao nhất", lambda: toi(s, (h.O, "ngoc")), 0.6))
        nghi_canh(s)


# ================================================================ CẢNH 2 — Đề ví dụ (06–07)
DE_PHAN = [r" Cho hàm số $y=\dfrac12x^2$ có đồ thị là parabol $(P)$."]
CAU = [("a)", r"Vẽ parabol $(P)$."),
       ("b)", [r"Tìm tung độ của điểm thuộc $(P)$ có ", r"hoành độ $x=-4$", "."]),
       ("c)", [r"Tìm hoành độ của các điểm thuộc $(P)$ có ", r"tung độ $y=8$", "."])]


class Canh2(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        de = khoi_de(DE_PHAN, CAU, -2.0)
        nhan = Tex(r"\textbf{Ví dụ}", font_size=40).set_color_by_gradient(*DAI6)
        nhan.align_to([X0, 0, 0], LEFT).align_to([0, Y1, 0], UP)
        de.next_to(nhan, DOWN, buff=0.3).align_to([X0, 0, 0], LEFT)
        # 06 "Ví dụ. Cho hàm số i bằng một phần hai ích bình phương, có đồ thị là pa-ra-bôn pê."
        doc_t(s, 6,
              (None, [hien(nhan)], 0.6),
              ("cho hàm số", lambda: [hien(de[0])], 1.4))
        # 07 câu a, b, c
        doc_t(s, 7,
              ("câu a", lambda: [hien(de[1])], 0.8),
              ("câu b", lambda: [hien(de[2])], 1.2),
              ("hoành độ bằng", lambda: [de[2][2].animate.set_color(VANG_DE)], 0.5),
              ("câu c", lambda: [hien(de[3])], 1.2),
              ("tung độ bằng", lambda: [de[3][2].animate.set_color(NGOC)], 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 3 — Câu a: vẽ (08–15)
class Canh3(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        H = HinhChinh()
        h = H.h
        trang = Trang(Y_TREN_CHU, YG0)
        bang, ox, oy, ke, dau = bang_gia_tri()
        gap = VMobject().set_points_as_corners([h.p(x, y) for x, y in DIEM_BANG]).set_stroke(DO, 3)
        sai = Tex(r"\textbf{Sai!}", font_size=30, color=DO).next_to(h.p(-2.6, 3.2), UP, buff=0.05)
        # 08 "Câu a. Vẽ pa-ra-bôn gồm ba bước: …"
        d_pp = pp(r"(1) lập bảng giá trị; (2) biểu diễn các điểm; (3) nối bằng đường cong trơn.")
        doc_t(s, 8,
              (None, lambda: [ten_xuong_day(khung), LaggedStart(*h.ve(), lag_ratio=0.06)], 1.2),
              ("ba bước", lambda: trang.them(d_pp), 1.2))
        # 09 "Bước một, lập bảng giá trị. Ta chọn năm giá trị của ích: …"
        doc_t(s, 9,
              (None, lambda: trang.lat() + trang.them(bang, ghim=True, hien_m=[ke, dau]), 1.0),
              ("trừ hai", lambda: [FadeIn(ox[0], scale=0.6)], 0.3),
              ("trừ một", lambda: [FadeIn(ox[1], scale=0.6)], 0.3),
              ("không", lambda: [FadeIn(ox[2], scale=0.6)], 0.3),
              ("một", lambda: [FadeIn(ox[3], scale=0.6)], 0.3),
              ("hai", lambda: [FadeIn(ox[4], scale=0.6)], 0.3))
        # 10 "Thay từng giá trị … Ích bằng trừ hai thì i bằng … bằng hai. Ích bằng trừ một thì i bằng một phần hai."
        doc_t(s, 10,
              ("ích bằng trừ hai", lambda: [ox[0].animate.set_color(VANG_DE)], 0.4),
              ("bằng hai", lambda: [FadeIn(oy[0], scale=0.6), ox[0].animate.set_color(WHITE)], 0.4),
              ("ích bằng trừ một", lambda: [ox[1].animate.set_color(VANG_DE)], 0.4),
              ("một phần hai", lambda: [FadeIn(oy[1], scale=0.6), ox[1].animate.set_color(WHITE)], 0.4))
        # 11 "Ích bằng không thì i bằng không. Ích bằng một và ích bằng hai cho … giống hai giá trị đối của chúng."
        doc_t(s, 11,
              ("i bằng không", lambda: [FadeIn(oy[2], scale=0.6)], 0.4),
              ("cho i bằng", lambda: [FadeIn(oy[3], scale=0.6), FadeIn(oy[4], scale=0.6)], 0.5),
              ("giá trị đối", lambda: [Indicate(VGroup(oy[0], oy[4]), color=NGOC), Indicate(VGroup(oy[1], oy[3]), color=NGOC)], 0.9))
        # 12 "Bước hai, biểu diễn các điểm. Từ hoành độ … ta gióng hai đường, gặp nhau tại điểm cần tìm."
        g0 = H.gion[0]
        doc_t(s, 12,
              (None, lambda: trang.them(dong(r"Bước 2: biểu diễn các điểm $(x;\,y)$ của bảng lên mặt phẳng tọa độ.")), 1.0),
              ("trục ích", lambda: [Indicate(ox[0], color=VANG_DE), Create(g0[0])], 0.7),
              ("trục i", lambda: [Indicate(oy[0], color=VANG_DE), Create(g0[1])], 0.7),
              ("gặp nhau", lambda: [FadeIn(H.cham[0], scale=0.4)], 0.5))
        # 13 "Được năm điểm: trừ hai, hai. Trừ một, … Và hai, hai."
        nhan = [nhan_toa_do(r"(-2;\,2)", h.p(-2, 2), LEFT), nhan_toa_do(r"(2;\,2)", h.p(2, 2), RIGHT)]

        def diem(i):
            return lambda: [Create(H.gion[i]), FadeIn(H.cham[i], scale=0.4)]

        doc_t(s, 13,
              ("trừ hai hai", lambda: [FadeIn(nhan[0])], 0.4),
              ("trừ một", diem(1), 0.5),
              ("điểm o", lambda: [FadeIn(H.cham[2], scale=0.4)], 0.4),
              ("một một phần hai", diem(3), 0.5),
              ("và hai", lambda: diem(4)() + [FadeIn(nhan[1])], 0.5))
        # 14 "Bước ba, nối các điểm. Không nối bằng các đoạn thẳng gấp khúc."
        d3 = dong(r"Bước 3: nối các điểm bằng \textbf{đường cong trơn}, ", r"không nối gấp khúc", ".")
        doc_t(s, 14,
              (None, lambda: [FadeOut(VGroup(*H.gion, *nhan))] + trang.them(d3), 1.0),
              ("không nối", lambda: [Create(gap), d3[1].animate.set_color(DO)], 1.0),
              ("gấp khúc", lambda: [FadeIn(sai, scale=0.6)], 0.4))
        # 15 "Ta nối bằng một đường cong trơn, đi qua đỉnh o, đối xứng qua trục tung. Vì a bằng một phần hai … quay lên trên."
        kl = dong(r"$a=\dfrac12>0$ nên parabol quay lên trên, đỉnh $O$.", khung=True)
        doc_t(s, 15,
              (None, lambda: [FadeOut(gap), FadeOut(sai)], 0.4),
              ("đường cong trơn", lambda: [Create(H.P), FadeIn(H.ten_P)], 2.0),
              ("đỉnh o", lambda: toi(s, (h.O, "vang")), 0.5),
              ("trục tung", lambda: toi(s, (h.oy, "ngoc")), 0.5),
              ("vì a bằng", lambda: toi(s) + trang.them(kl), 1.0),
              ("quay lên trên", lambda: [Indicate(H.P, color=VANG_DE, scale_factor=1.02)], 0.8))
        nghi_canh(s)


def dau_hinh(s):
    """Vào Cảnh 4, 5: khung (tên kênh đã xuống), hình xong câu a."""
    khung = dung_khung_tiktok(s, lop=9)
    khung[2].become(ten_xuong_day(khung).target_mobject)
    H = HinhChinh()
    s.add(H.xong_a())
    return H


# ================================================================ CẢNH 4 — Câu b: tìm tung độ (16–20)
class Canh4(Scene):
    def construct(self):
        s = self
        H = dau_hinh(s)
        h = H.h
        dau = dau_cau(Y_TREN_CHU, r"\textbf{b)}", r" Tìm tung độ của điểm thuộc $(P)$ có hoành độ $x=-4$.")
        trang = Trang(dau.get_bottom()[1] - 0.18, YG0)
        A = h.cham(-4, 8, r=0.065)
        gx = DashedLine(h.p(-4, 0), h.p(-4, 8), dash_length=0.07).set_stroke(VANG_DE, 2)
        gy = DashedLine(h.p(-4, 8), h.p(0, 8), dash_length=0.07).set_stroke(VANG_DE, 2)
        nA = nhan_toa_do(r"(-4;\,8)", h.p(-4, 8), RIGHT + DOWN * 0.3, mau=VANG_DE).shift(RIGHT * 0.05)
        # 16 "Câu b. Biết hoành độ, tìm tung độ: ta thay hoành độ vào công thức hàm số."
        doc_t(s, 16,
              (None, [hien(dau)], 1.0),
              ("biết hoành độ", lambda: trang.them(pp(r"biết $x$ $\Rightarrow$ thay vào $y=\dfrac12x^2$ để tính $y$.")), 1.0))
        # 17 "Thay ích bằng trừ bốn, ta có i bằng một phần hai nhân trừ bốn, tất cả bình phương."
        doc_t(s, 17,
              (None, lambda: trang.them(dong(r"Thay $x=-4$: $y=\dfrac12\cdot(-4)^2$")), 1.0),
              ("trừ bốn", lambda: [Indicate(h.so[0], color=VANG_DE, scale_factor=1.5)], 0.6),
              (None, lambda: [Create(gx)], 1.0))
        # 18 "Trừ bốn, tất cả bình phương, bằng mười sáu. Nên i bằng tám."
        doc_t(s, 18,
              (None, lambda: trang.them(dong(r"$\Rightarrow y=\dfrac12\cdot16=8$")), 1.0),
              ("i bằng tám", lambda: [FadeIn(A, scale=0.4), Create(gy)], 0.8))
        # 19 "Vậy tung độ cần tìm bằng tám. Đó là điểm trừ bốn, tám, trên pa-ra-bôn."
        doc_t(s, 19,
              (None, lambda: trang.them(dong(r"Vậy tung độ cần tìm là $y=8$, điểm $(-4;\,8)$.", khung=True)), 1.0),
              ("trừ bốn tám", lambda: [FadeIn(nA), Indicate(h.so[-1], color=VANG_DE, scale_factor=1.5)], 0.6))
        # 20 "Chú ý: thay số âm thì phải đặt trong ngoặc. …, không phải trừ mười sáu."
        cy = dong(r"Chú ý: thay số âm phải có ngoặc: $(-4)^2=16$, ", r"không phải $-16$", ".")
        doc_t(s, 20,
              (None, lambda: trang.them(cy), 1.0),
              ("không phải", lambda: [cy[1].animate.set_color(DO)], 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 5 — Câu c: tìm hoành độ (21–27)
class Canh5(Scene):
    def construct(self):
        s = self
        H = dau_hinh(s)
        h = H.h
        dau = dau_cau(Y_TREN_CHU, r"\textbf{c)}", r" Tìm hoành độ của các điểm thuộc $(P)$ có tung độ $y=8$.")
        trang = Trang(dau.get_bottom()[1] - 0.18, YG0)
        ngang = DashedLine(h.p(-4.5, 8), h.p(4.5, 8), dash_length=0.08).set_stroke(NGOC, 2)
        A, B = h.cham(-4, 8, r=0.065), h.cham(4, 8, r=0.065)
        gA = DashedLine(h.p(-4, 8), h.p(-4, 0), dash_length=0.07).set_stroke(NGOC, 1.8)
        gB = DashedLine(h.p(4, 8), h.p(4, 0), dash_length=0.07).set_stroke(NGOC, 1.8)
        nA = nhan_toa_do(r"(-4;\,8)", h.p(-4, 8), RIGHT + DOWN * 0.3, mau=NGOC).shift(RIGHT * 0.05)
        nB = nhan_toa_do(r"(4;\,8)", h.p(4, 8), LEFT + DOWN * 0.3, mau=NGOC).shift(LEFT * 0.05)
        am = DashedLine(h.p(-4.5, -0.75), h.p(4.5, -0.75), dash_length=0.08).set_stroke(DO, 2)
        n_am = MathTex(r"y<0", font_size=22, color=DO).next_to(h.p(4.5, -0.75), DOWN, buff=0.04).shift(LEFT * 0.3)
        # 21 "Câu c. Biết tung độ, tìm hoành độ: ta thay tung độ vào, rồi giải phương trình tìm ích."
        doc_t(s, 21,
              (None, [hien(dau)], 1.0),
              ("biết tung độ", lambda: trang.them(pp(r"biết $y$ $\Rightarrow$ thay vào $y=\dfrac12x^2$, giải phương trình tìm $x$.")), 1.0))
        # 22 "Thay i bằng tám, ta có tám bằng một phần hai ích bình phương."
        doc_t(s, 22,
              (None, lambda: trang.them(dong(r"Thay $y=8$: $8=\dfrac12x^2$")), 1.0),
              ("tám bằng", lambda: [Create(ngang)], 1.0))
        # 23 "Suy ra ích bình phương bằng mười sáu."
        doc_t(s, 23,
              (None, lambda: trang.them(dong(r"$\Leftrightarrow x^2=16$")), 0.8))
        # 24 "Nên ích bằng bốn, hoặc ích bằng trừ bốn."
        doc_t(s, 24,
              (None, lambda: trang.them(dong(r"$\Leftrightarrow x=4$ hoặc $x=-4$", khung=True)), 0.9),
              ("bằng bốn", lambda: [FadeIn(B, scale=0.4), Create(gB)], 0.6),
              ("trừ bốn", lambda: [FadeIn(A, scale=0.4), Create(gA)], 0.6))
        # 25 "Vậy có hai điểm: bốn, tám, và trừ bốn, tám. Hai điểm này đối xứng nhau qua trục tung."
        doc_t(s, 25,
              (None, lambda: trang.them(dong(r"Vậy có hai điểm $(4;\,8)$ và $(-4;\,8)$, đối xứng qua $Oy$.")), 1.0),
              ("bốn tám", lambda: [FadeIn(nB)], 0.4),
              ("trừ bốn tám", lambda: [FadeIn(nA)], 0.4),
              ("trục tung", lambda: toi(s, (h.oy, "ngoc")), 0.6))
        # 26 "Lưu ý. Với a lớn hơn không, tung độ dương cho hai hoành độ đối nhau. Tung độ bằng không thì ích bằng không, đó là điểm o."
        l1 = dong(r"\textbf{Lưu ý} ($a>0$): $y>0$ $\Rightarrow$ hai giá trị $x$ đối nhau; $y=0$ $\Rightarrow$ $x=0$ (điểm $O$).")
        doc_t(s, 26,
              (None, lambda: toi(s) + trang.lat() + trang.them(l1), 1.0),
              ("tung độ bằng không", lambda: toi(s, (h.O, "vang")), 0.6))
        # 27 "Còn tung độ âm, ví dụ trừ hai, thì ích bình phương bằng trừ bốn, vô nghiệm. Không có điểm nào thuộc pa-ra-bôn."
        l2 = dong(r"$y<0$, ví dụ $y=-2$: $x^2=-4$ ", r"vô nghiệm", r" $\Rightarrow$ không có điểm nào.")
        doc_t(s, 27,
              (None, lambda: toi(s) + trang.them(l2), 1.0),
              ("tung độ âm", lambda: [Create(am), FadeIn(n_am)], 0.8),
              ("vô nghiệm", lambda: [l2[1].animate.set_color(DO)], 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 6 — Ghi nhớ (28–29)
class Canh6(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        tieu = Tex(r"\textbf{Ghi nhớ}", font_size=44).set_color_by_gradient(*DAI6)
        tieu.align_to([X0, 0, 0], LEFT).align_to([0, Y1 - 0.6, 0], UP)
        g = gach_duoi(tieu)
        co = 32
        d1 = dong(r"\textbf{Vẽ parabol:} bảng 5 giá trị đối xứng $\to$ biểu diễn điểm $\to$ nối đường cong trơn.", co=co)
        d2 = dong(r"\textbf{Biết $x$:} thay vào $y=ax^2$, tính $y$.", co=co)
        d3 = dong(r"\textbf{Biết $y$:} thay vào, giải $ax^2=y$ $\Rightarrow$ thường được hai giá trị $x$ đối nhau.", co=co)
        VGroup(d1, d2, d3).arrange(DOWN, buff=0.45, aligned_edge=LEFT).align_to([X0, 0, 0], LEFT).next_to(g, DOWN, buff=0.5)
        for d in (d1, d2, d3):
            d.align_to([X0, 0, 0], LEFT)
        # 28
        doc_t(s, 28,
              (None, [hien(tieu), Create(g)], 0.8),
              ("vẽ pa ra bôn", lambda: [hien(d1)], 1.4))
        # 29
        doc_t(s, 29,
              (None, lambda: [hien(d2)], 1.0),
              ("biết tung độ", lambda: [hien(d3)], 1.4))
        nghi_canh(s)
