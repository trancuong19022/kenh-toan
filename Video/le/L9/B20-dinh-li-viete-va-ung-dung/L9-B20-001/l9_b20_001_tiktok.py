r"""L9-B20-001 — Định lí Vi-ét và ba ứng dụng. Bản DỌC khung TikTok, chỉ chữ (trang tự lật).
Màu: tổng S = x₁ + x₂ VANG, tích P = x₁x₂ NGOC; chỗ sai DO.
Mục lục (câu đọc → am-thanh\loi-doc.txt; kịch bản: kich-ban.md — NHÁP):
  Canh1  định lí + vì sao (từ công thức nghiệm)                          01–06
  Canh2  ứng dụng 1: tính tổng, tích; ví dụ 1 x² − 5x + 3 = 0; bẫy Δ < 0     07–13
  Canh3  ứng dụng 2: nhẩm nghiệm a + b + c = 0, a − b + c = 0; ví dụ 2, 3   14–18
  Canh4  ứng dụng 3: tìm hai số biết tổng, tích; ví dụ 4 (7 và 12)          19–24
  Canh5  ghi nhớ (chỉ chữ)                                               25–27
Lệnh (trong thư mục này, R = ..\..\..\..\..\render.ps1):  R l9_b20_001_tiktok.py -ql -canh 1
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
from hinh_phang import QUANG_MAU
from khung_tiktok import dung_khung_tiktok, vung_giai, ten_xuong_day
from l9_b16_001_tiktok import doc_t, dong, Trang, VANG_DE, X0, X1
from l9_b16_007_tiktok import gach_duoi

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
CO = 35                                          # chữ to hơn bài có hình (cả màn cho chữ)
Y_TIEU = 4.72                              # tiêu đề (chỉ chiếm bên trái, né viên "LỚP 9")


def d(*phan, **kw):
    kw.setdefault("co", CO)
    return dong(*phan, **kw)


def nhan(chu, *phan, **kw):
    """Dòng mở bằng nhãn đậm chuyển sắc (mẫu 6), vd "Ứng dụng 1:"."""
    return d(r"\textbf{" + chu + "}", *phan, nhan=True, **kw)


def vi_du(so, *phan, **kw):
    t = d(r"\textbf{Ví dụ " + str(so) + ".}", *phan, **kw)
    (t[0] if isinstance(t, VGroup) and not isinstance(t, Tex) else t)[0].set_color(VANG_DE)
    return t


def cong_thuc(*dong_tex, co=44, khung=VANG_DE):
    """Khối công thức căn trái (mỗi phần tử = (tex, màu)), có khung."""
    g = VGroup(*[MathTex(t, font_size=co, color=m) for t, m in dong_tex]).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
    if khung:
        return VGroup(g, SurroundingRectangle(g, color=khung, buff=0.15, stroke_width=2.4, corner_radius=0.06))
    return g


def khoi(*ms, buff=0.15):
    """Ghép nhiều dòng (Tex/khối) thành một khối căn trái, có khung VANG bao ngoài."""
    g = VGroup(*ms).arrange(DOWN, buff=buff, aligned_edge=LEFT)
    return VGroup(g, SurroundingRectangle(g, color=VANG_DE, buff=0.15, stroke_width=2.4, corner_radius=0.06))


def mo_canh(s, tieu_chu=None):
    """Khung + tên kênh đã xuống đáy; tiêu đề (nếu có). Trả (tiêu đề + gạch, Trang)."""
    khung = dung_khung_tiktok(s, lop=9)
    khung[2].become(ten_xuong_day(khung).target_mobject)
    if tieu_chu is None:
        return None, Trang(Y_TIEU, YG0, khe=0.22)
    t = Tex(r"\textbf{" + tieu_chu + "}", font_size=46).set_color_by_gradient(*DAI6)
    t.align_to([X0, 0, 0], LEFT).align_to([0, Y_TIEU, 0], UP)
    g = gach_duoi(t)
    return VGroup(t, g), Trang(g.get_bottom()[1] - 0.3, YG0, khe=0.22)


# ================================================================ CẢNH 1 — Định lí (01–06)
class Canh1(Scene):
    def construct(self):
        s = self
        tieu, trang = mo_canh(s, "Định lí Vi-ét")
        dl = khoi(d(r"Nếu $x_1,\,x_2$ là hai nghiệm thì:"),
                  cong_thuc((r"x_1+x_2=-\dfrac{b}{a}", VANG_DE), (r"x_1\cdot x_2=\dfrac{c}{a}", NGOC), khung=None))
        # 01 "Hôm nay ta học định lí Vi-ét, và ba ứng dụng hay gặp của nó."
        doc_t(s, 1, (None, [hien(tieu)], 1.2))
        # 02 "Cho phương trình bậc hai: a ích bình phương, cộng bê ích, cộng xê, bằng không, với a khác không."
        doc_t(s, 2, (None, lambda: trang.them(d(r"Cho phương trình $ax^2+bx+c=0$ $(a\ne 0)$.")), 1.2))
        # 03 "Nếu phương trình có hai nghiệm …, thì tổng … bằng trừ bê phần a, và tích … bằng xê phần a."
        doc_t(s, 3,
              (None, lambda: trang.them(dl, hien_m=[dl[0][0], dl[1]]), 1.0),
              ("tổng hai nghiệm", lambda: [hien(dl[0][1][0])], 1.0),
              ("tích hai nghiệm", lambda: [hien(dl[0][1][1])], 1.0))
        # 04 "Vì sao? Theo công thức nghiệm, ích một bằng … Ích hai bằng …"
        x12 = cong_thuc((r"x_1=\dfrac{-b+\sqrt{\Delta}}{2a}", WHITE), (r"x_2=\dfrac{-b-\sqrt{\Delta}}{2a}", WHITE),
                        co=40, khung=None)
        doc_t(s, 4,
              (None, lambda: trang.lat(giu=[]) + trang.them(nhan("Vì sao?", r" Theo công thức nghiệm:")), 1.0),
              ("ích một bằng", lambda: trang.them(x12, hien_m=[x12[0]]), 1.0),
              ("ích hai bằng", lambda: [hien(x12[1])], 1.0))
        # 05 "Cộng lại, hai căn đen-ta triệt tiêu, còn trừ hai bê phần hai a, tức là trừ bê phần a."
        tong = MathTex(r"x_1+x_2=\dfrac{-2b}{2a}=-\dfrac{b}{a}", font_size=40, color=VANG_DE)
        doc_t(s, 5,
              (None, lambda: [Circumscribe(x12, color=DO, buff=0.08)], 1.0),
              ("trừ hai bê", lambda: trang.them(tong), 1.0))
        # 06 "Nhân lại, ta được bê bình phương trừ đen-ta, phần bốn a bình phương. Mà đen-ta bằng …, nên tích bằng xê phần a."
        tich = MathTex(r"x_1x_2=\dfrac{b^2-\Delta}{4a^2}", font_size=40, color=NGOC)
        tich2 = MathTex(r"=\dfrac{b^2-(b^2-4ac)}{4a^2}=\dfrac{c}{a}", font_size=40, color=NGOC)
        doc_t(s, 6,
              (None, lambda: trang.them(tich), 1.0),
              ("mà đen ta", lambda: trang.them(tich2), 1.2),
              ("xê phần a", lambda: [Indicate(VGroup(tong, tich2), color=VANG_DE, scale_factor=1.03)], 0.8))
        nghi_canh(s)


# ================================================================ CẢNH 2 — Ứng dụng 1 (07–13)
class Canh2(Scene):
    def construct(self):
        s = self
        _, trang = mo_canh(s)
        vi = d(r"Theo Vi-ét: ", r"$x_1+x_2=5$", r"; \ ", r"$x_1x_2=3$", ".", mau={1: VANG_DE, 3: NGOC})
        b1 = MathTex(r"x_1^2+x_2^2", r"=", r"(x_1+x_2)^2", r"-", r"2x_1x_2", font_size=42)
        b1[2].set_color(VANG_DE)
        b1[4].set_color(NGOC)
        b2 = MathTex(r"=5^2-2\cdot 3=25-6=19", font_size=42)
        kq = d(r"Vậy $x_1^2+x_2^2=19$.", khung=True)
        bay = d(r"\textbf{Chú ý:} ", r"bỏ qua bước kiểm tra $\Delta$ là sai", r". Ví dụ $x^2+x+3=0$ có $\Delta=-11<0$, "
                r"vô nghiệm $\Rightarrow$ không có tổng, tích.", mau={1: DO})
        # 07 "Ứng dụng một: tính tổng và tích hai nghiệm, mà không cần giải phương trình."
        doc_t(s, 7, (None, lambda: trang.them(ghim=True, m=nhan("Ứng dụng 1:", r" tính tổng, tích hai nghiệm mà không cần giải phương trình.")), 1.4))
        # 08 Ví dụ 1
        s.vd = vi_du(1, r" Cho phương trình $x^2-5x+3=0$. Không giải phương trình, hãy tính $x_1^2+x_2^2$.")
        doc_t(s, 8, (None, lambda: trang.them(s.vd), 1.6))
        # 09 "Trước hết, kiểm tra phương trình có nghiệm. Đen-ta bằng … bằng mười ba, lớn hơn không. …"
        doc_t(s, 9,
              (None, lambda: trang.them(d(r"Kiểm tra: $\Delta=(-5)^2-4\cdot 1\cdot 3=13>0$")), 1.2),
              ("nên phương trình", lambda: trang.them(d(r"$\Rightarrow$ phương trình có hai nghiệm phân biệt $x_1,\,x_2$.")), 1.0))
        # 10 "Theo định lí Vi-ét: ích một cộng ích hai bằng năm, ích một nhân ích hai bằng ba."
        doc_t(s, 10, (None, lambda: trang.lat(giu=[s.vd]) + trang.them(vi), 1.2))
        # 11 "Ta biến đổi: … bằng bình phương của tổng, trừ hai lần tích."
        doc_t(s, 11,
              (None, lambda: trang.them(b1, hien_m=[b1[0], b1[1]]), 0.8),
              ("bình phương của tổng", lambda: [hien(b1[2])], 0.6),
              ("hai lần tích", lambda: [hien(VGroup(b1[3], b1[4]))], 0.6))
        # 12 "Thay số: năm bình phương, trừ hai nhân ba, bằng hai mươi lăm trừ sáu, bằng mười chín."
        doc_t(s, 12,
              (None, lambda: trang.them(b2), 1.2),
              ("mười chín", lambda: trang.them(kq), 0.8))
        # 13 bẫy
        doc_t(s, 13,
              (None, lambda: trang.them(bay), 1.4),
              ("là sai", lambda: [Indicate(bay[1], color=DO, scale_factor=1.03)], 0.6))
        nghi_canh(s)


# ================================================================ CẢNH 3 — Ứng dụng 2: nhẩm nghiệm (14–18)
class Canh3(Scene):
    def construct(self):
        s = self
        _, trang = mo_canh(s)
        k1 = d(r"Nếu $a+b+c=0$ thì $x_1=1$, \ $x_2=\dfrac{c}{a}$.", khung=True)
        k2 = d(r"Nếu $a-b+c=0$ thì $x_1=-1$, \ $x_2=-\dfrac{c}{a}$.", khung=True)
        # 14 "Ứng dụng hai: nhẩm nghiệm."
        doc_t(s, 14, (None, lambda: trang.them(ghim=True, m=nhan("Ứng dụng 2:", r" nhẩm nghiệm.")), 1.0))
        # 15
        doc_t(s, 15, (None, lambda: trang.them(k1), 1.2))
        # 16 "Ví dụ hai. … Ta có hai trừ bảy cộng năm bằng không. Nên ích một bằng một, ích hai bằng năm phần hai."
        doc_t(s, 16,
              (None, lambda: trang.them(vi_du(2, r" $2x^2-7x+5=0$")), 0.9),
              ("ta có", lambda: trang.them(d(r"Có $a+b+c=2+(-7)+5=0$")), 1.0),
              ("nên ích một", lambda: trang.them(d(r"$\Rightarrow x_1=1$, \ $x_2=\dfrac{5}{2}$.")), 1.0))
        # 17
        doc_t(s, 17, (None, lambda: trang.them(k2), 1.2))
        # 18 Ví dụ 3
        doc_t(s, 18,
              (None, lambda: trang.them(vi_du(3, r" $x^2+6x+5=0$")), 0.9),
              ("ta có", lambda: trang.them(d(r"Có $a-b+c=1-6+5=0$")), 1.0),
              ("nên ích một", lambda: trang.them(d(r"$\Rightarrow x_1=-1$, \ $x_2=-\dfrac{5}{1}=-5$.")), 1.0))
        nghi_canh(s)


# ================================================================ CẢNH 4 — Ứng dụng 3: tìm hai số (19–24)
class Canh4(Scene):
    def construct(self):
        s = self
        _, trang = mo_canh(s)
        k = d(r"Hai số có tổng $S$, tích $P$ là nghiệm của phương trình $x^2-Sx+P=0$ "
              r"\ (điều kiện $S^2-4P\ge 0$).", khung=True)
        # 19
        doc_t(s, 19, (None, lambda: trang.them(ghim=True, m=nhan("Ứng dụng 3:", r" tìm hai số khi biết tổng và tích.")), 1.2))
        # 20
        doc_t(s, 20,
              (None, lambda: trang.them(k), 1.4),
              ("điều kiện", lambda: [Indicate(k[0], color=NGOC, scale_factor=1.02)], 0.8))
        # 21
        doc_t(s, 21, (None, lambda: trang.them(vi_du(4, r" Tìm hai số có tổng bằng $7$ và tích bằng $12$.")), 1.2))
        # 22
        doc_t(s, 22, (None, lambda: trang.them(d(r"Hai số đó là nghiệm của $x^2-7x+12=0$.")), 1.2))
        # 23
        doc_t(s, 23,
              (None, lambda: trang.them(d(r"$\Delta=49-48=1$")), 0.9),
              ("nên ích một", lambda: trang.them(MathTex(r"x_1=\dfrac{7+1}{2}=4;\quad x_2=\dfrac{7-1}{2}=3", font_size=42)), 1.2))
        # 24
        doc_t(s, 24,
              (None, lambda: trang.them(d(r"Vậy hai số cần tìm là $4$ và $3$.", khung=True)), 1.0),
              ("thử lại", lambda: trang.them(d(r"Thử lại: $4+3=7$, \ $4\cdot 3=12$.")), 1.0))
        nghi_canh(s)


# ================================================================ CẢNH 5 — Ghi nhớ (25–27)
class Canh5(Scene):
    def construct(self):
        s = self
        tieu, _ = mo_canh(s, "Ghi nhớ")
        co = 33
        d1 = dong(r"\textbf{Có nghiệm} ($\Delta\ge 0$) mới dùng Vi-ét: ", r"$x_1+x_2=-\dfrac{b}{a}$", ", ",
                  r"$x_1x_2=\dfrac{c}{a}$", ".", co=co, mau={1: VANG_DE, 3: NGOC})
        d2 = dong(r"$a+b+c=0$ $\Rightarrow$ $1$ và $\dfrac{c}{a}$; \quad $a-b+c=0$ $\Rightarrow$ $-1$ và $-\dfrac{c}{a}$.", co=co)
        d3 = dong(r"Biết tổng $S$, tích $P$ $\Rightarrow$ giải $x^2-Sx+P=0$.", co=co)
        VGroup(d1, d2, d3).arrange(DOWN, buff=0.5, aligned_edge=LEFT).next_to(tieu, DOWN, buff=0.6).align_to([X0, 0, 0], LEFT)
        doc_t(s, 25, (None, [hien(tieu)], 0.8), ("có nghiệm", lambda: [hien(d1)], 1.4))
        doc_t(s, 26, (None, lambda: [hien(d2)], 1.4))
        doc_t(s, 27, (None, lambda: [hien(d3)], 1.2))
        nghi_canh(s)
