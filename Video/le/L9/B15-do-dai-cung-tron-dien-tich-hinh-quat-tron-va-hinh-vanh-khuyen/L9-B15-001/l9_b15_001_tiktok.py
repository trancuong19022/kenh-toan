r"""L9-B15-001 — bản DỌC khung TikTok (khung như L9-B16-012). Đề (thầy gửi ảnh 2026-12-22: KT cuối HK1 TP.HCM 2026–2027,
câu 4): vườn chữ nhật rộng x, dài x + 5; bốn bồn hoa quạt tròn 90° bán kính x/3 ở bốn góc; phần còn lại lát gạch.
a) Tổng diện tích bốn bồn hoa theo x; b) bán kính = 1/5 chiều dài: diện tích lát gạch (làm tròn phần chục).
Mục lục (câu đọc → am-thanh\loi-doc.txt; kịch bản: kich-ban.md — NHÁP):
  Canh1  đề + vẽ hình (tỉ lệ đúng câu b: 12,5 × 7,5, bán kính 2,5)          01–04
  Canh2  câu a (công thức quạt → πx²/36 → ×4 = πx²/9; bốn quạt ghép thành hình tròn)   05–09
  Canh3  câu b (x/3 = (x+5)/5 → x = 7,5 → 93,75 − 6,25π ≈ 74,1 m²)          10–15
Lệnh (trong thư mục này, R = ..\..\..\..\..\render.ps1):  R l9_b15_001_tiktok.py -ql -canh 1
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
sys.path.insert(0, str(_b16 / "L9-B16-013"))
from intro_de_hcm import intro_de

VANG, NGOC = QUANG_MAU["vang"], QUANG_MAU["ngoc"]
_, _, YG0, YG1 = vung_giai()

# ================================================================ HÌNH: vườn nằm ngang, dài 5,0 × rộng 3,0, bán kính 1,0
DAI, RONG, BK = 5.0, 3.0, 1.0
XT = X0 + 0.42                                  # mép trái vườn (chừa chỗ nhãn x)
Y_DAY1 = Y0 + 0.75                              # Cảnh 1: đáy vườn
Y_DAY2 = YG1 - 0.62 - RONG                      # Cảnh 2–3: vườn sát trên (chừa nhãn x/3)
Y_DAU = Y_DAY2 - 0.85                           # đề mục câu (chừa nhãn x + 5 dưới vườn)
MAU_HOA = ManimColor("#3FBF7F")
MAU_GACH = ManimColor("#C9A27E")


def hinh(y_day=Y_DAY1):
    BL = np.array([XT, y_day, 0.0])
    BR, TR, TL = BL + RIGHT * DAI, BL + RIGHT * DAI + UP * RONG, BL + UP * RONG
    h = {}
    h["day"], h["phai"], h["tren"], h["trai"] = Line(BL, BR), Line(BR, TR), Line(TR, TL), Line(TL, BL)
    for k in ["day", "phai", "tren", "trai"]:
        h[k].set_stroke(WHITE, 2.4)
    goc = [(BL, 0), (BR, PI / 2), (TR, PI), (TL, 3 * PI / 2)]
    h["hoa"] = [Sector(radius=BK, angle=PI / 2, start_angle=a, arc_center=p, fill_color=MAU_HOA, fill_opacity=0.55,
                       stroke_color=WHITE, stroke_width=1.6) for p, a in goc]
    vuon = Rectangle(width=DAI, height=RONG).move_to((BL + TR) / 2)
    h["gach"] = Difference(vuon, Union(*[s.copy() for s in h["hoa"]]), fill_color=MAU_GACH, fill_opacity=0.32,
                           stroke_width=0)
    h["tam"] = (BL + TR) / 2
    h["goc"] = [p for p, _ in goc]
    # mũi tên kích thước + nhãn
    h["mt_x"] = DoubleArrow(BL + LEFT * 0.22, TL + LEFT * 0.22, buff=0, stroke_width=2.2, tip_length=0.14,
                            color=WHITE)
    h["mt_r"] = DoubleArrow(TL + UP * 0.2, TL + UP * 0.2 + RIGHT * BK, buff=0, stroke_width=2.2, tip_length=0.14,
                            color=WHITE)
    h["mt_d"] = DoubleArrow(BL + DOWN * 0.2, BR + DOWN * 0.2, buff=0, stroke_width=2.2, tip_length=0.14, color=WHITE)
    h["nx"] = MathTex("x", font_size=30).next_to(h["mt_x"], LEFT, buff=0.06)
    h["nr"] = MathTex(r"\dfrac{x}{3}", font_size=26).next_to(h["mt_r"], UP, buff=0.04)
    h["nd"] = MathTex("x+5", font_size=28).next_to(h["mt_d"], DOWN, buff=0.06)
    h["nx2"] = MathTex(r"7{,}5", font_size=26).next_to(h["mt_x"], LEFT, buff=0.04)
    h["nr2"] = MathTex(r"2{,}5", font_size=26).next_to(h["mt_r"], UP, buff=0.04)
    h["nd2"] = MathTex(r"12{,}5", font_size=28).next_to(h["mt_d"], DOWN, buff=0.06)
    h["vien"] = VGroup(h["day"], h["phai"], h["tren"], h["trai"])
    return h


def tat_ca(h):
    return [h["gach"], *h["hoa"], h["vien"], h["mt_x"], h["nx"], h["mt_r"], h["nr"]]


Y_HINH_TREN = Y_DAY1 + RONG + 0.62


def khoi_chu():
    return khoi_de(
        [r" Một khu vườn hình chữ nhật có chiều rộng $x$ mét ($x>0$) và chiều dài hơn chiều rộng $5$ mét."
         r" Ở bốn góc của khu vườn, người ta làm các bồn hoa hình quạt tròn có tâm là đỉnh của khu vườn, bán kính"
         r" $\dfrac{x}{3}$ mét, ứng với góc $90^\circ$ như hình vẽ. Phần còn lại được lát gạch."],
        [("a)", r"Viết biểu thức thu gọn theo $x$ biểu thị tổng diện tích của bốn bồn hoa."),
         ("b)", r"Tính diện tích phần được lát gạch (làm tròn kết quả đến hàng phần chục của mét vuông), biết rằng"
                r" bán kính bồn hoa bằng $\dfrac15$ chiều dài của khu vườn.")],
        Y_HINH_TREN + 0.2)


DAU_A = (r"\textbf{a)}", r" Tổng diện tích bốn bồn hoa theo $x$.")
DAU_B = (r"\textbf{b)}", r" Diện tích phần lát gạch, biết bán kính $= \dfrac15$ chiều dài.")
KQ_A = r"Tổng diện tích bốn bồn hoa: $S = 4\cdot\dfrac{\pi x^2}{36} = \dfrac{\pi x^2}{9}$ (m$^2$)."


# ================================================================ CẢNH 1 — Đề + vẽ hình (01–04)
class Canh1(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        intro_de(s, 4, "câu bốn")
        de, ca, cb = khoi_chu()
        h = hinh()
        hoa = h["hoa"]
        # 01 "Đề bài như sau. Một khu vườn hình chữ nhật có chiều rộng ích mét, với ích lớn hơn không. Chiều dài hơn chiều rộng năm mét."
        doc_t(s, 1,
              (None, [hien(de)], 1.2),
              ("hình chữ nhật", lambda: [Create(h["vien"])], 1.0),
              ("chiều rộng ích", lambda: toi(s, h["trai"]) + [GrowFromCenter(h["mt_x"]), FadeIn(h["nx"])], 0.7),
              ("chiều dài hơn", lambda: toi(s, (h["tren"], "vang"), (h["day"], "vang")), 0.6),
              (None, lambda: toi(s), 0.3))
        # 02 "Ở bốn góc của khu vườn, người ta làm các bồn hoa hình quạt tròn. Tâm là đỉnh của khu vườn, bán kính ích trên ba mét, ứng với góc chín mươi độ. Phần còn lại được lát gạch."
        doc_t(s, 2,
              ("bồn hoa", lambda: [LaggedStart(*[DrawBorderThenFill(x) for x in hoa], lag_ratio=0.25)], 1.4),
              ("tâm là đỉnh", lambda: [LaggedStart(*[Flash(p, color=VANG_DE, line_length=0.15, flash_radius=0.15)
                                                     for p in h["goc"]], lag_ratio=0.2)], 0.8),
              ("bán kính", lambda: [GrowFromCenter(h["mt_r"]), FadeIn(h["nr"])], 0.6),
              ("chín mươi độ", lambda: toi(s, (hoa[3], "vang")), 0.5),
              ("lát gạch", lambda: toi(s) + [FadeIn(h["gach"])], 0.8))
        # 03 "Câu a. Viết biểu thức thu gọn theo ích, biểu thị tổng diện tích của bốn bồn hoa."
        doc_t(s, 3,
              (None, [hien(ca)], 0.8),
              ("bốn bồn hoa", lambda: toi(s, *[(x, "vang") for x in hoa]), 0.6),
              (None, lambda: toi(s), 0.3))
        # 04 "Câu bê. Tính diện tích phần được lát gạch, làm tròn đến hàng phần chục của mét vuông. Biết rằng bán kính bồn hoa bằng một phần năm chiều dài của khu vườn."
        doc_t(s, 4,
              (None, [hien(cb)], 0.8),
              ("lát gạch", lambda: [Indicate(h["gach"], color=MAU_GACH, scale_factor=1.0)], 0.8),
              ("bán kính bồn hoa", lambda: toi(s, (h["mt_r"], "vang")), 0.5),
              ("chiều dài", lambda: toi(s, (h["mt_r"], "vang"), (h["tren"], "ngoc")), 0.5),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 2 — Câu a (05–09)
class Canh2(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        chu1 = khoi_chu()
        h1 = hinh()
        s.add(chu1, *tat_ca(h1))
        h = hinh(Y_DAY2)
        hoa = h["hoa"]
        dau = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau)
        trang = Trang(gach.get_y() - 0.18, YG0)

        def doi_canh():
            return [FadeOut(chu1, shift=UP * 0.3), ten_xuong_day(khung),
                    *[a.animate.move_to(b) for a, b in zip(tat_ca(h1), tat_ca(h))]]

        def thay_hinh():
            s.remove(*tat_ca(h1))
            s.add(*tat_ca(h))
            return [hien(dau), Create(gach)]

        q = hoa[0]
        # 05 "Câu a. Mỗi bồn hoa là một hình quạt tròn, bán kính ích trên ba, ứng với góc chín mươi độ."
        doc_t(s, 5,
              (None, doi_canh, 1.0),
              (None, thay_hinh, 0.7),
              ("mỗi bồn hoa", lambda: toi(s, (q, "vang")), 0.5),
              ("bán kính", lambda: toi(s, (q, "vang"), (h["mt_r"], "vang")), 0.5),
              (None, lambda: trang.them(dong(
                  r"Mỗi bồn hoa là hình quạt tròn bán kính $\dfrac{x}{3}$ (m), ứng với góc $90^\circ$.")), 0.8))
        # 06 "Nhắc lại, hình quạt tròn bán kính rờ, ứng với cung nờ độ, có diện tích bằng pi rờ bình phương nhân nờ, chia ba trăm sáu mươi."
        doc_t(s, 6,
              (None, lambda: toi(s), 0.3),
              ("có diện tích", lambda: trang.them(pp(r" $S_{\text{quạt}} = \dfrac{\pi R^2 n}{360}$"
                                                     r" ($R$: bán kính, $n^\circ$: số đo cung).")), 0.9))
        # 07 "Nên diện tích một bồn hoa bằng pi nhân bình phương của ích trên ba, nhân chín mươi, chia ba trăm sáu mươi. Kết quả là pi ích bình phương trên ba mươi sáu."
        doc_t(s, 7,
              (None, lambda: toi(s, (q, "vang")) + trang.them(dong(
                  r"Diện tích một bồn hoa: $S_1 = \dfrac{\pi\left(\frac{x}{3}\right)^2\cdot 90}{360}$")), 0.9),
              ("kết quả", lambda: trang.them(dong(r"$= \dfrac{\pi x^2}{9}\cdot\dfrac{1}{4} = \dfrac{\pi x^2}{36}$ (m$^2$)")),
               0.8))
        # 08 "Có bốn bồn hoa như nhau. Nên tổng diện tích là bốn nhân pi ích bình phương trên ba mươi sáu, bằng pi ích bình phương trên chín, mét vuông."
        doc_t(s, 8,
              (None, lambda: toi(s, *[(x, "vang") for x in hoa]), 0.6),
              ("nên tổng", lambda: trang.them(dong(KQ_A, khung=True)), 0.9))
        # 09 "Để ý, bốn hình quạt ghép lại vừa đủ một hình tròn, bán kính ích trên ba. Nên kết quả cũng chính là diện tích hình tròn đó."
        ban = [x.copy().set_z_index(5) for x in hoa]
        tam = h["tam"]
        doc_t(s, 9,
              (None, lambda: toi(s), 0.3),
              ("ghép lại", lambda: [x.animate.shift(tam - p) for x, p in zip(ban, h["goc"])], 1.4),
              ("hình tròn", lambda: [Indicate(VGroup(*ban), color=VANG_DE, scale_factor=1.06)] + trang.them(dong(
                  r"(Bốn quạt $90^\circ$ ghép lại thành hình tròn bán kính $\dfrac{x}{3}$: $S = \pi\left(\frac{x}{3}\right)^2"
                  r" = \dfrac{\pi x^2}{9}$.)")), 0.9),
              ("chính là", lambda: [], 0.6),
              (None, lambda: [x.animate.shift(p - tam) for x, p in zip(ban, h["goc"])], 1.0))
        s.remove(*ban)
        nghi_canh(s)


# ================================================================ CẢNH 3 — Câu b (10–15)
class Canh3(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(Y_DAY2)
        hoa = h["hoa"]
        s.add(*tat_ca(h))
        dau_a = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau_a)
        kqa = dong(KQ_A, khung=True)
        kqa.align_to([X0, 0, 0], LEFT).align_to([0, gach.get_y() - 0.18, 0], UP)
        s.add(dau_a, gach, kqa)
        dau = dau_cau(Y_DAU, *DAU_B)
        gach_b = gach_duoi(dau)
        trang = Trang(gach_b.get_y() - 0.18, YG0)
        tat_hoa = [(x, "vang") for x in hoa]

        def mo_cau_b():
            return [FadeOut(VGroup(dau_a, kqa), shift=UP * 0.2), Transform(gach, gach_b),
                    GrowFromCenter(h["mt_d"]), FadeIn(h["nd"])]

        # 10 "Câu bê. Diện tích lát gạch bằng diện tích khu vườn, trừ tổng diện tích bốn bồn hoa. Vậy trước hết, ta cần tìm ích."
        doc_t(s, 10,
              (None, mo_cau_b, 0.8),
              (None, lambda: [hien(dau)], 0.7),
              ("diện tích khu vườn", lambda: toi(s, (h["vien"], "vang")), 0.5),
              ("trừ tổng", lambda: toi(s, *tat_hoa), 0.5),
              ("cần tìm ích", lambda: toi(s) + trang.them(dong(      # thầy 2026-12-22: câu b không cần khung Phương pháp
                  r"$S_{\text{gạch}} = S_{\text{vườn}} - S_{\text{hoa}}$")), 0.8))
        # 11 "Bán kính bồn hoa là ích trên ba. Chiều dài khu vườn là ích cộng năm. Theo đề, ích trên ba bằng một phần năm của ích cộng năm."
        doc_t(s, 11,
              (None, lambda: toi(s, (h["mt_r"], "vang")), 0.5),
              ("chiều dài", lambda: toi(s, (h["mt_r"], "vang"), (h["mt_d"], "ngoc")), 0.5),
              ("theo đề", lambda: trang.them(dong(
                  r"Bán kính $= \dfrac15$ chiều dài: ", r"$\dfrac{x}{3}$", r" $=$ ", r"$\dfrac{x+5}{5}$",
                  mau={1: VANG, 3: NGOC})), 0.8))
        # 12 "Nhân chéo, ta được năm ích bằng ba ích cộng mười lăm. Suy ra hai ích bằng mười lăm, nên ích bằng bảy phẩy năm. Giá trị này thỏa mãn điều kiện ích lớn hơn không."
        doc_t(s, 12,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow 5x = 3x + 15 \Rightarrow 2x = 15$")), 0.8),
              ("nên ích", lambda: trang.them(dong(r"$\Rightarrow x = 7{,}5$ (thỏa mãn $x > 0$)")), 0.7),
              ("thỏa mãn", lambda: [Transform(h["nx"], h["nx2"]), Transform(h["nr"], h["nr2"]),
                                    Transform(h["nd"], h["nd2"])], 0.8))
        # 13 "Khi đó chiều rộng là bảy phẩy năm mét, chiều dài là mười hai phẩy năm mét. Diện tích khu vườn là bảy phẩy năm nhân mười hai phẩy năm, bằng chín mươi ba phẩy bảy mươi lăm mét vuông."
        doc_t(s, 13,
              (None, lambda: toi(s, (h["mt_x"], "vang")) + trang.lat() + trang.them(dong(
                  r"Chiều rộng $7{,}5$ m; chiều dài $12{,}5$ m.")), 0.8),
              ("chiều dài là", lambda: toi(s, (h["mt_x"], "vang"), (h["mt_d"], "vang")), 0.5),
              ("diện tích khu vườn", lambda: toi(s, (h["vien"], "vang")) + trang.them(dong(
                  r"$S_{\text{vườn}} = 7{,}5\cdot 12{,}5 = 93{,}75$ (m$^2$)")), 0.8))
        # 14 "Tổng diện tích bốn bồn hoa là pi nhân bảy phẩy năm bình phương, chia chín. Kết quả là sáu phẩy hai mươi lăm pi mét vuông."
        doc_t(s, 14,
              (None, lambda: toi(s, *tat_hoa) + trang.them(dong(
                  r"$S_{\text{hoa}} = \dfrac{\pi\cdot 7{,}5^2}{9} = 6{,}25\pi$ (m$^2$) \ (câu a)")), 0.9))
        # 15 "Vậy diện tích phần lát gạch là chín mươi ba phẩy bảy mươi lăm, trừ sáu phẩy hai mươi lăm pi. Xấp xỉ bảy mươi tư phẩy một mét vuông."
        doc_t(s, 15,
              (None, lambda: toi(s) + [Indicate(h["gach"], color=MAU_GACH, scale_factor=1.0)] + trang.them(dong(
                  r"$S_{\text{gạch}} = 93{,}75 - 6{,}25\pi$")), 0.9),
              ("xấp xỉ", lambda: trang.them(dong(r"Vậy $S_{\text{gạch}} \approx 74{,}1$ (m$^2$).", khung=True)), 0.8),
              (None, lambda: [], 0.6))
        nghi_canh(s)
