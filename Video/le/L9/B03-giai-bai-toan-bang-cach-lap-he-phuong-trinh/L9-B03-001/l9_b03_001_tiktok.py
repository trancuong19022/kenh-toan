r"""L9-B03-001 — bản DỌC khung TikTok (khung như L9-B16-012). Đề (thầy gửi ảnh 2026-12-22: KT cuối HK1 TP.HCM 2026–2027,
câu 5): lớp 9A chia nhóm 6 em; vắng 2 em nên chia lại nhóm 5 em, số nhóm tăng 1. Hỏi lớp có bao nhiêu học sinh?
Cách giải theo nháp của thầy trên đề: x = số nhóm kế hoạch, y = số nhóm lúc sau: 6x − 5y = 2, y − x = 1 ⇒ x = 7, y = 8 ⇒ 42.
Mục lục (câu đọc → am-thanh\loi-doc.txt; kịch bản: kich-ban.md — NHÁP):
  Canh1  đề (gạch chân dữ kiện) + "thử tự làm"                     01–04
  Canh2  bảng tóm tắt → đặt ẩn → lập hệ                            05–10
  Canh3  giải hệ (thế) → 42 học sinh → thử lại bằng chấm tròn       11–15
Lệnh (trong thư mục này, R = ..\..\..\..\..\render.ps1):  R l9_b03_001_tiktok.py -ql -canh 1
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
_, _, YG0, YG1 = vung_giai()

# ================================================================ ĐỀ
PHAN = [r" Theo kế hoạch, các học sinh lớp 9A được chia đều thành các nhóm,", r" mỗi nhóm $6$ học sinh",
        r" để thực hành dự án. Đến ngày thực hành, do lớp", r" vắng $2$ học sinh",
        r" nên giáo viên phải chia lại các nhóm,", r" mỗi nhóm $5$ học sinh", r". Khi đó",
        r" số nhóm tăng thêm $1$", r" so với kế hoạch ban đầu.", r" Hỏi lớp 9A có bao nhiêu học sinh?"]


def khoi_chu():
    return khoi_de(PHAN, [], 0.6)[0]


# ================================================================ BẢNG TÓM TẮT
C0, C1, C2 = X0 + 1.0, X0 + 3.0, X0 + 4.6       # tâm 3 cột
RONG_COT = [2.0, 1.75, 1.45]
CAO_DONG = 0.56
Y_BANG = YG1 - 0.8                              # mép trên bảng (dưới nhãn "LỚP 9")


def bang(y_tren=Y_BANG):
    xs = [X0, X0 + 1.95, X0 + 3.7, X0 + 5.45]
    ys = [y_tren - i * CAO_DONG for i in range(5)]
    ke = VGroup(*[Line([xs[0], y, 0], [xs[-1], y, 0]) for y in ys],
                *[Line([x, ys[0], 0], [x, ys[-1], 0]) for x in xs]).set_stroke(WHITE, 1.4, opacity=0.6)
    tam = lambda c, r: np.array([(xs[c] + xs[c + 1]) / 2, (ys[r] + ys[r + 1]) / 2, 0.0])

    def o(tex, c, r, toan=True, co=26):
        t = (MathTex(tex, font_size=co + 4) if toan else Tex(tex, font_size=co)).move_to(tam(c, r))
        return t

    b = {"ke": ke}
    b["h1"] = o(r"Kế hoạch", 1, 0, False).set_color(VANG)
    b["h2"] = o(r"Thực hành", 2, 0, False).set_color(NGOC)
    b["r1"] = o(r"Số nhóm", 0, 1, False)
    b["r2"] = o(r"HS mỗi nhóm", 0, 2, False)
    b["r3"] = o(r"Số học sinh", 0, 3, False)
    b["x"], b["y"] = o("x", 1, 1), o("y", 2, 1)
    b["6"], b["5"] = o("6", 1, 2), o("5", 2, 2)
    b["6x"], b["5y"] = o("6x", 1, 3), o("5y", 2, 3)
    b["_day"] = ys[-1]
    return b


def bang_du(b):
    return [b[k] for k in ["ke", "h1", "h2", "r1", "r2", "r3", "x", "y", "6", "5", "6x", "5y"]]


HE = r"Ta có hệ phương trình: $\begin{cases} 6x - 5y = 2\\ -x + y = 1\end{cases}$"


def dong_c2():
    return [dong(r"Gọi $x$ là số nhóm theo kế hoạch, $y$ là số nhóm ngày thực hành (điều kiện: $x, y$ nguyên dương)."),
            dong(r"Số học sinh cả lớp: $6x$; số học sinh có mặt ngày thực hành: $5y$."),
            dong(r"Lớp vắng $2$ học sinh: $6x - 5y = 2$ \hfill (1)"),
            dong(r"Số nhóm tăng thêm $1$: $y - x = 1$ \hfill (2)"),
            dong(HE, khung=True)]


def de_cuoi():
    """Đề như cuối Cảnh 1 (đã tô dữ kiện) + dòng "thử tự làm"."""
    de = khoi_chu()
    for i, m in [(2, VANG), (4, NGOC), (6, VANG), (8, NGOC), (10, VANG_DE)]:
        de[i].set_color(m)
    thu = dong(r"\textbf{Thử tự làm trước khi xem lời giải nhé!}", nhan=True)
    thu.align_to([X0, 0, 0], LEFT).align_to([0, de.get_bottom()[1] - 0.6, 0], UP)
    return de, thu


# ================================================================ CẢNH 1 — Đề (01–04)
class Canh1(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        de = khoi_chu()

        def gach(i, mau=VANG):
            return [de[i].animate.set_color(mau)]

        # 01 "Đề bài như sau. Theo kế hoạch, các học sinh lớp chín a được chia đều thành các nhóm, mỗi nhóm sáu học sinh, để thực hành dự án."
        doc_t(s, 1,
              (None, [hien(de)], 1.4),
              ("mỗi nhóm sáu", lambda: gach(2), 0.5))
        # 02 "Đến ngày thực hành, do lớp vắng hai học sinh, nên giáo viên phải chia lại các nhóm, mỗi nhóm năm học sinh. Khi đó số nhóm tăng thêm một, so với kế hoạch ban đầu."
        doc_t(s, 2,
              ("vắng hai", lambda: gach(4, NGOC), 0.5),
              ("mỗi nhóm năm", lambda: gach(6), 0.5),
              ("số nhóm tăng", lambda: gach(8, NGOC), 0.5))
        # 03 "Hỏi lớp chín a có bao nhiêu học sinh?"
        doc_t(s, 3,
              (None, lambda: [de[10].animate.set_color(VANG_DE)], 0.6),
              (None, lambda: [Indicate(de[10], color=VANG_DE, scale_factor=1.04)], 0.8))
        thu = dong(r"\textbf{Thử tự làm trước khi xem lời giải nhé!}", nhan=True)
        thu.align_to([X0, 0, 0], LEFT).align_to([0, de.get_bottom()[1] - 0.6, 0], UP)
        # 04 "Thử tự làm trước khi xem lời giải nhé."
        doc_t(s, 4,
              (None, lambda: [hien(thu)], 0.8),
              (None, lambda: [Indicate(thu, color=VANG_DE, scale_factor=1.05)], 0.8))
        nghi_canh(s)


# ================================================================ CẢNH 2 — Tóm tắt + lập hệ (05–10)
class Canh2(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        b = bang()
        trang = Trang(b["_day"] - 0.35, YG0)
        de, thu = de_cuoi()
        s.add(de, thu)

        def hb(*ks):
            return [hien(b[k]) for k in ks]

        # 05 "Ta lập bảng tóm tắt. Có hai thời điểm: theo kế hoạch, và ngày thực hành. Mỗi thời điểm có số nhóm, số học sinh mỗi nhóm, và số học sinh."
        doc_t(s, 5,
              (None, lambda: [FadeOut(VGroup(de, thu), shift=UP * 0.3), ten_xuong_day(khung)], 0.8),
              ("bảng tóm tắt", lambda: [Create(b["ke"])], 1.0),
              ("theo kế hoạch", lambda: hb("h1"), 0.5),
              ("ngày thực hành", lambda: hb("h2"), 0.5),
              ("số nhóm", lambda: hb("r1"), 0.4),
              ("số học sinh mỗi nhóm", lambda: hb("r2"), 0.4),
              ("và số học sinh", lambda: hb("r3"), 0.4))
        # 06 "Gọi ích là số nhóm theo kế hoạch, i là số nhóm ngày thực hành. Điều kiện: ích và i là các số nguyên dương."
        d = dong_c2()
        doc_t(s, 6,
              ("gọi ích", lambda: hb("x") + toi(s, (b["x"], "vang")), 0.5),
              ("i là", lambda: hb("y") + toi(s, (b["x"], "vang"), (b["y"], "ngoc")), 0.5),
              ("điều kiện", lambda: toi(s) + trang.them(d[0]), 0.9))
        # 07 "Theo kế hoạch, mỗi nhóm sáu học sinh, nên lớp có sáu ích học sinh. Ngày thực hành, mỗi nhóm năm học sinh, nên có năm i học sinh có mặt."
        doc_t(s, 7,
              ("mỗi nhóm sáu", lambda: hb("6"), 0.5),
              ("sáu ích học sinh", lambda: hb("6x") + toi(s, (b["6x"], "vang")), 0.5),
              ("mỗi nhóm năm", lambda: hb("5") + toi(s), 0.5),
              ("năm i học sinh", lambda: hb("5y") + toi(s, (b["5y"], "ngoc")) + trang.them(d[1]), 0.8))
        # 08 "Lớp vắng hai học sinh, nên sáu ích trừ năm i bằng hai."
        doc_t(s, 8,
              (None, lambda: toi(s, (b["6x"], "vang"), (b["5y"], "ngoc")), 0.5),
              ("sáu ích trừ", lambda: trang.them(d[2]), 0.8))
        # 09 "Số nhóm tăng thêm một, nên i trừ ích bằng một."
        doc_t(s, 9,
              (None, lambda: toi(s, (b["x"], "vang"), (b["y"], "ngoc")), 0.5),
              ("i trừ ích", lambda: trang.them(d[3]), 0.8))
        # 10 "Ta có hệ phương trình: sáu ích trừ năm i bằng hai, và trừ ích cộng i bằng một."
        doc_t(s, 10,
              (None, lambda: toi(s) + trang.them(d[4]), 0.9))
        nghi_canh(s)


# ================================================================ CẢNH 3 — Giải hệ + thử lại (11–15)
def cham(n_nhom, moi, tam_y, mau=WHITE):
    """n_nhom nhóm, mỗi nhóm `moi` chấm (xếp 2 cột), các nhóm dàn ngang giữa X0..X1; trả (các nhóm chấm, các khung)."""
    rong = (X1 - X0 - 0.1) / n_nhom
    nhom, khung = [], []
    for i in range(n_nhom):
        cx = X0 + 0.05 + rong * (i + 0.5)
        g = VGroup(*[Dot(radius=0.075, color=mau) for _ in range(moi)])
        g.arrange_in_grid(cols=2, buff=0.12).move_to([cx, tam_y, 0])
        nhom.append(g)
        khung.append(SurroundingRectangle(g, buff=0.09, corner_radius=0.08, stroke_width=1.6, color=VANG))
    return nhom, khung


class Canh3(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        b = bang()
        s.add(*bang_du(b))
        trang = Trang(b["_day"] - 0.35, YG0)
        cu = dong_c2()                              # trang cuối Cảnh 2 (giữ nguyên chỗ), rồi lật chỉ giữ hệ
        for d in cu:
            trang.them(d)
        s.add(*cu)
        he = cu[-1]
        trang.ghim.append(he)
        # 11 "Từ phương trình thứ hai, ta có i bằng ích cộng một."
        doc_t(s, 11,
              (None, lambda: trang.lat(giu=[he]) + trang.them(dong(r"Từ (2) $\Rightarrow y = x + 1$")), 0.8))
        # 12 "Thế vào phương trình thứ nhất: sáu ích trừ năm nhân ích cộng một, bằng hai. Tức là sáu ích trừ năm ích, trừ năm, bằng hai. Nên ích bằng bảy."
        doc_t(s, 12,
              (None, lambda: trang.them(dong(r"Thế vào (1): $6x - 5(x + 1) = 2$")), 0.8),
              ("tức là", lambda: trang.them(dong(r"$\Leftrightarrow 6x - 5x - 5 = 2$")), 0.7),
              ("nên ích", lambda: trang.them(dong(r"$\Leftrightarrow x = 7$")), 0.6))
        # 13 "Suy ra i bằng bảy cộng một, bằng tám. Cả hai giá trị đều thỏa mãn điều kiện."
        doc_t(s, 13,
              (None, lambda: trang.them(dong(r"$\Rightarrow y = 7 + 1 = 8$ (thỏa mãn điều kiện)")), 0.8),
              ("thỏa mãn", lambda: [Transform(b["x"], MathTex("7", font_size=30, color=VANG).move_to(b["x"])),
                                    Transform(b["y"], MathTex("8", font_size=30, color=NGOC).move_to(b["y"]))], 0.7))
        kq = dong(r"Vậy lớp 9A có $42$ học sinh.", khung=True)
        # 14 "Vậy số học sinh lớp chín a là sáu nhân bảy, bằng bốn mươi hai học sinh."
        doc_t(s, 14,
              (None, lambda: toi(s, (b["6x"], "vang")) + trang.them(dong(
                  r"Số học sinh lớp 9A: $6x = 6\cdot 7 = 42$.")), 0.8),
              ("bốn mươi hai", lambda: toi(s) + trang.them(kq), 0.8))
        # 15 thử lại bằng chấm tròn (thay chỗ bảng)
        y_c = Y_BANG - 2 * CAO_DONG
        n7, k7 = cham(7, 6, y_c)
        n8, k8 = cham(8, 5, y_c)
        hai = VGroup(n7[-1][-1], n7[-2][-1])
        con = [d for g in n7 for d in g if d not in (n7[-1][-1], n7[-2][-1])]
        dich = [d for g in n8 for d in g]
        nhan7 = Tex(r"$7$ nhóm $\times$ $6$ = $42$", font_size=28, color=VANG).next_to(VGroup(*k7), UP, buff=0.15)
        nhan8 = Tex(r"$8$ nhóm $\times$ $5$ = $40$", font_size=28, color=NGOC).next_to(VGroup(*k8), UP, buff=0.15)
        # 15 "Thử lại. Bốn mươi hai học sinh chia thành bảy nhóm sáu người. Vắng hai em, còn bốn mươi học sinh, chia thành tám nhóm năm người. Tám nhóm, đúng là nhiều hơn bảy nhóm một nhóm."
        doc_t(s, 15,
              (None, lambda: [FadeOut(VGroup(*bang_du(b)))], 0.6),
              ("bảy nhóm", lambda: [LaggedStart(*[FadeIn(g, scale=0.6) for g in n7], lag_ratio=0.12),
                                    *[Create(k) for k in k7], FadeIn(nhan7)], 1.2),
              ("vắng hai em", lambda: [hai.animate.set_color(RED).shift(DOWN * 0.6).set_opacity(0.2)], 0.8),
              ("chia thành tám", lambda: [FadeOut(hai), *[Uncreate(k) for k in k7], FadeOut(nhan7),
                                          *[a.animate.move_to(d) for a, d in zip(con, dich)]], 1.3),
              ("năm người", lambda: [*[Create(k.set_color(NGOC)) for k in k8], FadeIn(nhan8)], 0.8),
              ("nhiều hơn", lambda: [Indicate(k8[-1], color=VANG_DE, scale_factor=1.2)], 0.8),
              (None, lambda: [], 0.6))
        nghi_canh(s)
