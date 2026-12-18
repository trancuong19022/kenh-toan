r"""L9-B16-004 — bản DỌC khung TikTok (như L9-B16-003, CÙNG HÌNH: ∠BAM = 60° ⇔ ∠AOM = 60°). Đề: nửa đường tròn (O; R)
đường kính AB, tiếp tuyến tại M cắt tiếp tuyến tại A, B ở C, D; I = OC ∩ AM, K = OD ∩ BM.
Mục lục (câu đọc → am-thanh\loi-doc.txt; kịch bản: kich-ban.md — NHÁP, Claude tự dựng theo lời thầy 2026-12-17):
  Canh1  đề + vẽ hình                                              01–05
  Canh2  câu a (như 003: CD = AC + BD; ∠COD = 90°)                  06–15
  Canh3  câu b (trung trực ⇒ ∠MIO = ∠MKO = 90°, ∠IOK = 90° ⇒ hình chữ nhật; △CMO ∽ △OMD ⇒ AC·BD = R²)   16–28
  Canh4  câu c (tô phần hình → thử làm → hướng làm → sơ đồ 2 trang, đọc chậm → giải: chu vi, diện tích)   29–48
Lệnh (trong thư mục này, R = ..\..\..\..\..\render.ps1):  R l9_b16_004_tiktok.py -ql -canh 1
"""
import sys
from pathlib import Path

_d = Path(__file__).absolute().parent
sys.path.insert(0, str(_d.parent / "L9-B16-001"))
_p = _d
while not (_p / "thu-vien" / "manim").is_dir() and _p.parent != _p:
    _p = _p.parent
sys.path.insert(0, str(_p / "thu-vien" / "manim"))

from manim import *
from manim_ultils import *                      # TexTemplate có gói vietnam
from loi_doc import *
from bo_cuc_ngang import cau_hinh_ngang
from hinh_phang import *
from phong_cach_mau5 import hien, DAI6
from khung_tiktok import dung_khung_tiktok, vung_noi_dung, vung_giai, ten_xuong_day
from hinh_3d import vach_bang
from l9_b16_001_tiktok import doc_t, toi, dong, Trang, mui, VANG_DE, X0, X1, Y0, Y1, A_VUONG

import l9_b16_001_tiktok as _b1
from khung_tiktok import RONG_TT, CAO_TT
cau_hinh_ngang(__file__)                         # LoiDoc → am-thanh của BÀI NÀY
config.frame_size = (1080, 1920) if _b1._cao_px >= 1080 else (270, 480)
config.frame_width, config.frame_height = RONG_TT, CAO_TT
_b1._MOC = None
MathTex.set_default(tex_template=tex_template)          # chữ Việt trong \text{} của công thức sơ đồ

VANG, NGOC, DO_ = QUANG_MAU["vang"], QUANG_MAU["ngoc"], MAU_SANG

# ---------------------------------------------------------------- hình
R_ = 1.6
S3 = np.sqrt(3)
XC = (X0 + X1) / 2
P_O = np.array([XC, Y0 + 0.5, 0.0])              # Cảnh 1: hình sát đáy vùng nội dung
_, _, YG0, YG1 = vung_giai()
Y_I_TREN = 2 * 2 * R_ / S3                       # đỉnh đường tròn đường kính CD (tính từ O)
DICH = np.array([0.0, YG1 - 0.05 - (P_O[1] + Y_I_TREN), 0.0])     # Cảnh 2–4: hình lên sát trên
P_O2 = P_O + DICH
Y_DAU = P_O2[1] - 0.55                           # mép trên đề mục câu (dưới nhãn A, O, B)


def diem(pO, r=R_):
    pO = np.asarray(pO, dtype=float)
    pA, pB = pO + LEFT * r, pO + RIGHT * r
    pM = pO + r * np.array([np.cos(2 * PI / 3), np.sin(2 * PI / 3), 0.0])   # ∠AOM = 60°
    pC = pA + UP * r / S3                         # AC = R√3/3
    pD = pB + UP * r * S3                         # BD = R²/AC = R√3
    return dict(O=pO, A=pA, B=pB, M=pM, C=pC, D=pD, I=(pC + pD) / 2,
                X=pA + UP * (r * S3 + 0.55), Y=pB + UP * (r * S3 + 0.55))


def hinh(pO=P_O, r=R_):
    P = diem(pO, r)
    P["I"] = (P["A"] + P["M"]) / 2                       # I = OC ∩ AM (OC trung trực AM)
    P["K"] = (P["B"] + P["M"]) / 2                       # K = OD ∩ BM
    h = {}
    for t in "OABMCDIK":
        h[t] = Diem(t, P[t], UP)
    O, A, B, M, C, D, I, K = (h[t] for t in "OABMCDIK")
    h["nua"] = Arc(radius=r, start_angle=0, angle=PI, arc_center=P["O"], stroke_width=NET2, color=TRANG)
    h["AB"] = doan(A, B)
    h["Ax"], h["By"] = doan(A, P["X"]), doan(B, P["Y"])        # tiếp tuyến tại A, B (không ghi x, y)
    for t in ["CD", "OC", "OD", "OM", "AM", "BM", "AC", "BD", "CM", "MD", "AO", "OB", "MI", "IO", "OK", "KM"]:
        h[t] = doan(h[t[0]], h[t[1]])
    h["nua"].set_z_index(h["AB"].z_index)
    h["cungAM"] = Arc(radius=r, start_angle=2 * PI / 3, angle=PI / 3, arc_center=P["O"], stroke_width=NET2,
                      color=TRANG).set_z_index(h["AB"].z_index)
    h["vuong_A"] = goc_vuong(A, B, C, a=A_VUONG)
    h["vuong_B"] = goc_vuong(B, A, D, a=A_VUONG)
    h["vuong_M"] = goc_vuong(M, O, D, a=A_VUONG)
    h["vuong_O"] = goc_vuong(O, C, D, a=A_VUONG)
    h["vuong_I"] = goc_vuong(I, M, O, a=A_VUONG)
    h["vuong_K"] = goc_vuong(K, M, O, a=A_VUONG)
    h["vach_C"] = VGroup(vach_bang(P["A"], P["C"], OUT, 1), vach_bang(P["C"], P["M"], OUT, 1))
    h["vach_D"] = VGroup(vach_bang(P["B"], P["D"], OUT, 2), vach_bang(P["M"], P["D"], OUT, 2))
    # góc (câu a dùng như 003)
    h["gocAOC"] = GocSang(A, O, C, r=0.42)
    h["gocCOM"] = GocSang(C, O, M, r=0.42)
    h["gocMOD"] = GocSang(M, O, D, r=0.34, so_cung=2)
    h["gocDOB"] = GocSang(D, O, B, r=0.34, so_cung=2)
    h["gocAOM"] = GocSang(A, O, M, r=0.55)
    h["gocBOM"] = GocSang(M, O, B, r=0.55)
    h["gocCOD"] = GocSang(C, O, D)
    h["gocOCM"] = GocSang(O, C, M, r=0.36, so_cung=2)
    h["gocCMO"] = GocSang(C, M, O)
    h["gocOMD"] = GocSang(O, M, D)
    h["gocBAM"] = GocSang(B, A, M, r=0.5)
    h["gocOAM"] = h["gocBAM"]
    # tam giác / tứ giác
    h["tgCMO"] = HinhSang(C, M, O, canh=[h["CM"], h["OM"], h["OC"]], to=0.42)
    h["tgOMD"] = HinhSang(O, M, D, canh=[h["OM"], h["MD"], h["OD"]], to=0.42)
    h["tgAOC"] = HinhSang(A, O, C, canh=[h["AO"], h["OC"], h["AC"]], to=0.42)
    h["tgMOC"] = HinhSang(M, O, C, canh=[h["OM"], h["OC"], h["CM"]], to=0.42)
    h["tgAOM"] = HinhSang(A, O, M, canh=[h["AO"], h["OM"], h["AM"]], to=0.42)
    h["hcn"] = HinhSang(M, I, O, K, canh=[h["MI"], h["IO"], h["OK"], h["KM"]], to=0.35)
    h["tgOACM"] = HinhSang(O, A, C, M, canh=[h["AO"], h["AC"], h["CM"], h["OM"]], to=0.3)
    # PHẦN HÌNH PHẲNG giới hạn bởi AC, CM, cung nhỏ AM (tô ngọc) và HÌNH QUẠT OAM (tô vàng)
    vung = VMobject(stroke_width=0, fill_color=QUANG_MAU["ngoc"], fill_opacity=0.38)
    vung.start_new_path(P["A"])
    vung.add_line_to(P["C"])
    vung.add_line_to(P["M"])
    vung.append_points(Arc(radius=r, start_angle=2 * PI / 3, angle=PI / 3, arc_center=P["O"]).points)
    h["vung"] = vung.set_z_index(-2)
    h["quat"] = Sector(radius=r, start_angle=2 * PI / 3, angle=PI / 3, arc_center=P["O"], stroke_width=0,
                       fill_color=QUANG_MAU["vang"], fill_opacity=0.35).set_z_index(-2)
    # nhãn điểm: né MỌI nét có thể hiện (một bộ cho cả bài)
    net_ = ["nua", "AB", "Ax", "By", "CD", "OC", "OD", "OM", "AM", "BM", "vuong_A", "vuong_B", "vuong_M", "vuong_O",
            "vuong_I", "vuong_K", "vach_C", "vach_D"]
    h["_net_nhan"] = [h[k] for k in net_]
    h["_diem_nhan"] = [h[t] for t in "OABMCDIK"]
    h["_bao_cao_nhan"] = dat_nhan_toi_uu(h["_diem_nhan"], h["_net_nhan"], khe=0.1)
    return h


Y_HINH_TREN = diem(P_O)["X"][1] + 0.2
VE1 = ["nua", "AB", "Ax", "By", "vuong_A", "vuong_B", "CD", "OM", "vuong_M", "OC", "OD",
       "O", "A", "B", "M", "C", "D"]
CAU_BC = ["I", "K", "AM", "BM"]
VE1_DU = VE1 + CAU_BC


# ---------------------------------------------------------------- chữ đề
def _khoi_chu(co):
    em = f"{(X1 - X0) / (co / 28 * 0.2906):.1f}em"
    mp = "minipage}{" + em

    def cau(nhan, nd):
        nd = [nd] if isinstance(nd, str) else nd
        t = Tex(r"\raggedright\textbf{" + nhan + "}", " " + nd[0], *nd[1:], font_size=co, arg_separator="",
                tex_environment=mp, color=WHITE)
        t[0].set_color_by_gradient(*DAI6)
        return t

    de = Tex(r"\raggedright\textbf{Đề bài.}",
             r" Cho nửa đường tròn $(O;R)$ đường kính $AB$. Điểm $M$ thuộc nửa đường tròn sao cho $AM < BM$ ($M\ne A$).",
             r" Tiếp tuyến tại $M$ cắt tiếp tuyến tại $A$ và tiếp tuyến tại $B$ của nửa đường tròn $(O)$",
             r" lần lượt tại $C$ và $D$.",
             font_size=co, arg_separator="", tex_environment=mp, color=WHITE)
    de[0].set_color(VANG_DE)
    g = VGroup(de,
               cau("a)", [r"Chứng minh ", r"$CD = AC + BD$", r" và ", r"$\widehat{COD} = 90^\circ$", "."]),
               cau("b)", [r"Gọi $I$ là giao điểm của $OC$ và $AM$, $K$ là giao điểm của $OD$ và $BM$. Chứng minh tứ giác $MIOK$"
                          r" là hình chữ nhật và ", r"$AC\cdot BD = R^2$", "."]),
               cau("c)", r"Cho biết $\widehat{BAM} = 60^\circ$. Tính theo $R$ chu vi và diện tích phần hình phẳng giới hạn bởi"
                         r" các đoạn thẳng $AC$, $CM$ và cung nhỏ $AM$."))
    g.arrange(DOWN, buff=0.22, aligned_edge=LEFT).align_to([X0, 0, 0], LEFT).align_to([0, Y1, 0], UP)
    return g


def khoi_chu():
    for co in range(42, 19, -1):
        g = _khoi_chu(co)
        if g.get_bottom()[1] >= Y_HINH_TREN + 0.3 and g.get_right()[0] <= X1 + 0.02:
            print(f"[kiem] cỡ chữ đề = {co}")
            return g
    print("[kiem] chữ không vừa cả ở cỡ 20")
    return g


def gach_duoi(m):
    return Line([X0, 0, 0], [X1, 0, 0], stroke_width=1.6, color=WHITE, stroke_opacity=0.5).next_to(
        m, DOWN, buff=0.06).align_to([X0, 0, 0], LEFT)


def dau_cau(*phan):
    d = dong(*phan, nhan=True)
    d.align_to([X0, 0, 0], LEFT).align_to([0, Y_DAU, 0], UP)
    return d


DAU_A = (r"\textbf{a)}", r" Chứng minh $CD = AC + BD$ và $\widehat{COD} = 90^\circ$.")
DAU_B = (r"\textbf{b)}", r" Chứng minh $MIOK$ là hình chữ nhật và ", r"$AC\cdot BD = R^2$", ".")
DAU_C = (r"\textbf{c)}", r" $\widehat{BAM} = 60^\circ$. Tính chu vi, diện tích phần hình giới hạn bởi $AC$, $CM$, cung nhỏ $AM$.")


def pp(nd):
    return dong(r"\textbf{Phương pháp:}", nd, nhan=True, khung="ngoc")


# trang cuối của từng cảnh (dựng lại ở đầu cảnh sau cho liền hình)
def trang_cuoi_a():
    return [pp(r" dùng \textbf{tia phân giác} (tính chất hai tiếp tuyến cắt nhau)."),
            dong(r"$OC$ là tia phân giác của $\widehat{AOM}$"),
            dong(r"$OD$ là tia phân giác của $\widehat{BOM}$"),
            dong(r"Mà $\widehat{AOM} + \widehat{BOM} = 180^\circ$ (kề bù)"),
            dong(r"$\Rightarrow \widehat{COD} = \widehat{COM} + \widehat{MOD} = \dfrac12\left(\widehat{AOM} + \widehat{BOM}\right)$"),
            dong(r"$= \dfrac12\cdot 180^\circ = 90^\circ$. Vậy $\widehat{COD} = 90^\circ$.", khung=True)]


def trang_cuoi_b():
    return [pp(r" thay $AC = CM$, $BD = DM$ rồi chứng minh hai tam giác \textbf{đồng dạng}."),
            dong(r"Xét $\triangle CMO$ và $\triangle OMD$ có:"),
            dong(r"$\widehat{CMO} = \widehat{OMD} = 90^\circ$", mau={0: NGOC}),
            dong(r"$\widehat{OCM} = \widehat{MOD}$ (cùng phụ $\widehat{COM}$)", mau={0: VANG}),
            dong(r"$\Rightarrow \triangle CMO \backsim \triangle OMD$ (g.g) $\Rightarrow \dfrac{CM}{OM} = \dfrac{OM}{MD}$"),
            dong(r"$\Rightarrow CM\cdot MD = OM^2 = R^2$"),
            dong(r"Mà $CM = AC$, $MD = BD$ $\Rightarrow$ ", r"$AC\cdot BD = R^2$", ".", khung=True, mau={1: VANG})]


def dung_trang(cu_dong, tren):
    t = Trang(tren, YG0)
    for m in cu_dong:
        t.them(m)
    return t


# ================================================================ CẢNH 1 — Đề + vẽ hình (01–05)
class Canh1(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        de, ca, cb, cc = khoi_chu()
        h = hinh()
        O, A, B, M, C, D, I, K = (h[k] for k in "OABMCDIK")
        nua, AB, Ax, By, CD, OC, OD, OM, AC, BD, AM, BM = (h[k] for k in
                                                          ["nua", "AB", "Ax", "By", "CD", "OC", "OD", "OM", "AC", "BD", "AM", "BM"])
        # 01 "Đề bài như sau. Cho nửa đường tròn tâm o, bán kính rờ, đường kính a bê. Điểm mờ thuộc nửa đường tròn sao cho a mờ nhỏ hơn bê mờ."
        doc_t(s, 1,
              (None, [hien(VGroup(de[0], de[1]))], 1.0),
              ("tâm o", lambda: toi(s, O, ra=[O]), 0.4),
              ("bán kính rờ", lambda: toi(s, nua, ve=[nua]), 1.0),
              ("đường kính a bê", lambda: toi(s, AB, ve=[AB], ra=[A, B]), 0.6),
              ("điểm mờ", lambda: toi(s, M, ra=[M]), 0.4),
              ("a mờ nhỏ hơn", lambda: toi(s, (AM, "vang"), ve=[AM]), 0.5),
              ("bê mờ", lambda: toi(s, (AM, "vang"), (BM, "ngoc"), ve=[BM]), 0.5),
              (None, lambda: toi(s), 0.3))
        # 02 "Tiếp tuyến tại mờ cắt tiếp tuyến tại a và tiếp tuyến tại bê lần lượt tại xê và đê."
        doc_t(s, 2,
              (None, lambda: [hien(VGroup(de[2], de[3]))], 0.8),
              ("tiếp tuyến tại mờ", lambda: toi(s, CD, ve=[CD, OM, h["vuong_M"]]), 0.8),
              ("tiếp tuyến tại a", lambda: toi(s, Ax, ve=[Ax, h["vuong_A"]]), 0.6),
              ("tiếp tuyến tại bê", lambda: toi(s, By, ve=[By, h["vuong_B"]]), 0.6),
              ("tại xê", lambda: toi(s, CD, C, ra=[C]), 0.4),
              ("và đê", lambda: toi(s, CD, C, D, ra=[D]), 0.4),
              (None, lambda: toi(s), 0.3))
        # 03 "Câu a, chứng minh xê đê bằng a xê cộng bê đê, và góc xê o đê bằng chín mươi độ."
        doc_t(s, 3,
              (None, [hien(ca)], 0.8),
              ("xê đê bằng", lambda: toi(s, (CD, "vang")) + [ca[2].animate.set_color(VANG)], 0.4),
              ("a xê cộng", lambda: toi(s, (CD, "vang"), (AC, "ngoc")), 0.35),
              ("bê đê", lambda: toi(s, (CD, "vang"), (AC, "ngoc"), (BD, "ngoc")), 0.35),
              ("góc xê o đê", lambda: toi(s, OC, OD, ve=[OC, OD]) + [ca[2].animate.set_color(WHITE)], 0.7),
              ("chín mươi độ", lambda: toi(s, h["gocCOD"]), 0.4),
              (None, lambda: toi(s), 0.3))
        # 04 "Câu bê, gọi i là giao điểm của o xê và a mờ, ca là giao điểm của o đê và bê mờ. Chứng minh tứ giác mờ i o ca là hình chữ nhật, và a xê nhân bê đê bằng rờ bình phương."
        doc_t(s, 4,
              (None, [hien(cb)], 0.8),
              ("gọi i", lambda: toi(s, OC, AM, I, ra=[I]), 0.5),
              ("ca là", lambda: toi(s, OD, BM, K, ra=[K]), 0.5),
              ("tứ giác", lambda: toi(s, (h["hcn"], "ngoc")), 0.5),
              ("a xê nhân", lambda: toi(s, (AC, "vang"), (BD, "ngoc")) + [cb[2].animate.set_color(VANG)], 0.4),
              (None, lambda: toi(s) + [cb[2].animate.set_color(WHITE)], 0.4))
        # 05 "Câu xê, cho biết góc bê a mờ bằng sáu mươi độ. Tính theo rờ chu vi và diện tích phần hình phẳng giới hạn bởi a xê, xê mờ và cung nhỏ a mờ."
        doc_t(s, 5,
              (None, lambda: [hien(cc)] + toi(s), 0.8),
              ("góc bê a mờ", lambda: toi(s, h["gocBAM"]), 0.5),
              ("phần hình phẳng", lambda: toi(s) + [FadeIn(h["vung"])], 0.6),
              ("a xê", lambda: toi(s, (AC, "vang")), 0.3),
              ("xê mờ", lambda: toi(s, (AC, "vang"), (h["CM"], "vang")), 0.3),
              ("cung nhỏ a mờ", lambda: toi(s, (AC, "vang"), (h["CM"], "vang"), (h["cungAM"], "vang")), 0.5),
              (None, lambda: toi(s) + [FadeOut(h["vung"])], 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 2 — Câu a (06–15)
class Canh2(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        chu1 = khoi_chu()
        h1 = hinh()
        s.add(chu1, *[h1[k] for k in VE1_DU])
        h = hinh(P_O2)
        O, A, B, M, C, D = (h[k] for k in "OABMCD")
        CD, OC, OD, OM, AC, BD, CM, MD, AB = (h[k] for k in ["CD", "OC", "OD", "OM", "AC", "BD", "CM", "MD", "AB"])
        dau = dau_cau(*DAU_A)
        gach = gach_duoi(dau)
        trang = Trang(gach.get_y() - 0.18, YG0)

        def doi_canh():
            con = [h1[k] for k in VE1]
            return [FadeOut(chu1, shift=UP * 0.3), *[FadeOut(h1[k]) for k in CAU_BC],
                    *[m.animate.shift(DICH) for m in con], ten_xuong_day(khung)]

        def thay_hinh():
            s.remove(*[h1[k] for k in VE1_DU])
            s.add(*[h[k] for k in VE1])
            return [hien(dau), Create(gach)]

        p1 = pp(r" tách $CD = CM + MD$, dùng \textbf{tính chất hai tiếp tuyến cắt nhau}.")
        # 06
        doc_t(s, 6,
              (None, doi_canh, 1.0),
              (None, thay_hinh, 0.7),
              ("xê đê bằng", lambda: toi(s, (CD, "vang")), 0.35),
              ("a xê cộng", lambda: toi(s, (CD, "vang"), (AC, "ngoc"), (BD, "ngoc")), 0.35),
              ("ta tách", lambda: toi(s) + trang.them(p1), 0.8),
              ("xê mờ và", lambda: toi(s, (CM, "vang")), 0.35),
              ("mờ đê", lambda: toi(s, (CM, "vang"), (MD, "ngoc")), 0.35))
        cv, dn = (AC, "vang"), (BD, "ngoc")
        # 07
        doc_t(s, 7,
              (None, lambda: toi(s) + trang.them(dong(r"Ta có $CA = CM$ (tính chất hai tiếp tuyến cắt nhau)")), 0.7),
              ("xê a và", lambda: toi(s, cv), 0.3),
              ("xê mờ là", lambda: toi(s, cv, (CM, "vang")), 0.3),
              ("tại xê", lambda: toi(s, cv, (CM, "vang"), C), 0.3),
              ("nên xê a", lambda: toi(s, cv, (CM, "vang"), ve=[h["vach_C"]]), 0.5))
        # 08
        doc_t(s, 8,
              (None, lambda: toi(s) + trang.them(dong(r"$DB = DM$ (tính chất hai tiếp tuyến cắt nhau)")), 0.7),
              ("đê bê và", lambda: toi(s, dn), 0.3),
              ("đê mờ là", lambda: toi(s, dn, (MD, "ngoc")), 0.3),
              ("tại đê", lambda: toi(s, dn, (MD, "ngoc"), D), 0.3),
              ("nên đê bê", lambda: toi(s, dn, (MD, "ngoc"), ve=[h["vach_D"]]), 0.5))
        # 09
        doc_t(s, 9,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow CD = CM + MD = AC + BD$.", khung=True)), 0.8),
              ("xê đê bằng", lambda: toi(s, CD), 0.3),
              ("xê mờ cộng", lambda: toi(s, (CM, "vang"), (MD, "ngoc")), 0.35),
              ("a xê cộng", lambda: toi(s, cv, dn), 0.35),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        t = trang_cuoi_a()
        gCOD = h["gocCOD"]
        g1, g2 = (h["gocAOC"], "vang"), (h["gocCOM"], "vang")
        g3, g4 = (h["gocMOD"], "ngoc"), (h["gocDOB"], "ngoc")
        # 10
        doc_t(s, 10,
              (None, lambda: toi(s) + [FadeOut(h["vach_C"]), FadeOut(h["vach_D"])] + trang.lat() + trang.them(t[0]), 0.9),
              ("góc xê o đê", lambda: toi(s, gCOD), 0.4),
              ("tia phân giác", lambda: toi(s), 0.3))
        # 11
        doc_t(s, 11,
              (None, lambda: trang.them(t[1]), 0.7),
              ("tại xê", lambda: toi(s, AC, CM, C), 0.35),
              ("o xê là", lambda: toi(s, (OC, "vang")), 0.35),
              ("góc a o mờ", lambda: toi(s, (OC, "vang"), g1, g2), 0.5))
        # 12
        doc_t(s, 12,
              (None, lambda: trang.them(t[2]), 0.7),
              ("o đê là", lambda: toi(s, g1, g2, (OD, "ngoc")), 0.35),
              ("góc bê o mờ", lambda: toi(s, g1, g2, (OD, "ngoc"), g3, g4), 0.5))
        gAOM, gBOM = (h["gocAOM"], "vang"), (h["gocBOM"], "ngoc")
        # 13
        doc_t(s, 13,
              (None, lambda: toi(s) + trang.them(t[3]), 0.7),
              ("góc a o mờ", lambda: toi(s, gAOM), 0.35),
              ("góc bê o mờ", lambda: toi(s, gAOM, gBOM), 0.35),
              ("tổng bằng", lambda: toi(s, gAOM, gBOM, AB), 0.35))
        # 14
        doc_t(s, 14,
              (None, lambda: toi(s) + trang.them(t[4]), 0.8),
              ("góc xê o đê", lambda: toi(s, gCOD), 0.35),
              ("góc xê o mờ", lambda: toi(s, g2), 0.35),
              ("góc mờ o đê", lambda: toi(s, g2, g3), 0.35),
              ("một phần hai", lambda: toi(s, g1, g2, g3, g4), 0.4))
        # 15
        doc_t(s, 15,
              (None, lambda: toi(s) + trang.them(t[5]), 0.8),
              ("tức là", lambda: toi(s, gCOD, ve=[h["vuong_O"]]), 0.5),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 3 — Câu b (16–28)
VIS2 = VE1 + ["vuong_O"]


class Canh3(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2)
        O, A, B, M, C, D, I, K = (h[k] for k in "OABMCDIK")
        CD, OC, OD, OM, AC, BD, CM, MD, AB, AM, BM, AO = (h[k] for k in
                                                          ["CD", "OC", "OD", "OM", "AC", "BD", "CM", "MD", "AB", "AM", "BM", "AO"])
        s.add(*[h[k] for k in VIS2])
        dau_a = dau_cau(*DAU_A)
        gach = gach_duoi(dau_a)
        cu = dung_trang(trang_cuoi_a(), gach.get_y() - 0.18)
        s.add(dau_a, gach, *cu.dong)
        dau = dau_cau(*DAU_B)
        gach_b = gach_duoi(dau)
        trang = Trang(gach_b.get_y() - 0.18, YG0)
        hcn = (h["hcn"], "ngoc")

        def mo_cau_b():
            return [FadeOut(VGroup(dau_a, *cu.dong), shift=UP * 0.2), Transform(gach, gach_b)]

        # 16 "Câu bê. Ý thứ nhất, để chứng minh tứ giác mờ i o ca là hình chữ nhật, ta chứng minh tứ giác này có ba góc vuông."
        doc_t(s, 16,
              (None, mo_cau_b, 0.8),
              (None, lambda: [hien(dau), Create(AM), Create(BM), FadeIn(I, scale=0.5), FadeIn(K, scale=0.5)], 0.9),
              ("tứ giác mờ i o ca", lambda: toi(s, hcn), 0.5),
              ("ba góc vuông", lambda: toi(s) + trang.them(pp(r" chứng minh tứ giác có \textbf{ba góc vuông}.")), 0.8))
        # 17 "Ta có o a bằng o mờ, cùng bằng bán kính, và xê a bằng xê mờ, tính chất hai tiếp tuyến cắt nhau."
        doc_t(s, 17,
              (None, lambda: trang.them(dong(r"Ta có $OA = OM$ (bán kính), $CA = CM$ (tính chất hai tiếp tuyến cắt nhau)")), 0.8),
              ("o a bằng o mờ", lambda: toi(s, AO, OM), 0.4),
              ("xê a bằng xê mờ", lambda: toi(s, (AC, "vang"), (CM, "vang"), ve=[h["vach_C"]]), 0.5))
        # 18 "Suy ra o xê là đường trung trực của a mờ, nên o xê vuông góc với a mờ tại i, tức là góc mờ i o bằng chín mươi độ."
        doc_t(s, 18,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow OC$ là đường trung trực của $AM$ $\Rightarrow OC\perp AM$ tại $I$")), 0.8),
              ("o xê là", lambda: toi(s, (OC, "vang")), 0.35),
              ("của a mờ", lambda: toi(s, (OC, "vang"), AM), 0.35),
              ("tại i", lambda: toi(s, (OC, "vang"), AM, I), 0.35),
              ("tức là", lambda: toi(s, I, ve=[h["vuong_I"]]) + trang.them(dong(r"$\Rightarrow \widehat{MIO} = 90^\circ$")), 0.6))
        # 19 "Tương tự, o đê là đường trung trực của bê mờ, nên góc mờ ca o bằng chín mươi độ."
        doc_t(s, 19,
              (None, lambda: toi(s) + trang.them(dong(r"Tương tự, $OD$ là trung trực của $BM$ $\Rightarrow \widehat{MKO} = 90^\circ$")), 0.8),
              ("o đê là", lambda: toi(s, (OD, "ngoc")), 0.35),
              ("bê mờ", lambda: toi(s, (OD, "ngoc"), BM), 0.35),
              ("góc mờ ca o", lambda: toi(s, K, ve=[h["vuong_K"]]), 0.5))
        # 20 "Lại có góc i o ca chính là góc xê o đê, bằng chín mươi độ theo câu a."
        doc_t(s, 20,
              (None, lambda: toi(s) + trang.them(dong(r"$\widehat{IOK} = \widehat{COD} = 90^\circ$ (câu a)")), 0.7),
              ("góc i o ca", lambda: toi(s, h["gocCOD"]), 0.4),
              ("theo câu a", lambda: toi(s, h["gocCOD"], h["vuong_O"]), 0.3))
        # 21 "Tứ giác mờ i o ca có ba góc vuông, nên là hình chữ nhật."
        doc_t(s, 21,
              (None, lambda: toi(s) + trang.them(dong(r"Tứ giác $MIOK$ có ba góc vuông $\Rightarrow MIOK$ là hình chữ nhật.", khung=True)), 0.8),
              ("tứ giác", lambda: toi(s, (h["hcn"], "vang")), 0.4),
              ("ba góc vuông", lambda: toi(s, (h["hcn"], "vang"), h["vuong_I"], h["vuong_K"], h["vuong_O"]), 0.5),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        cv, dn = (AC, "vang"), (BD, "ngoc")
        # 22 "Ý thứ hai, để chứng minh a xê nhân bê đê bằng rờ bình phương, ta thay a xê bằng xê mờ, bê đê bằng đê mờ, rồi chứng minh hai tam giác đồng dạng."
        doc_t(s, 22,
              (None, lambda: toi(s) + [FadeOut(h["vach_C"])] + trang.lat(), 0.6),
              ("a xê nhân", lambda: toi(s, cv, dn) + [dau[2].animate.set_color(VANG)], 0.4),
              ("ta thay", lambda: toi(s) + [dau[2].animate.set_color(WHITE)] + trang.them(
                  pp(r" thay $AC = CM$, $BD = DM$ rồi chứng minh hai tam giác \textbf{đồng dạng}.")), 0.8),
              ("a xê bằng xê mờ", lambda: toi(s, cv, (CM, "vang"), ve=[h["vach_C"]]), 0.5),
              ("bê đê bằng đê mờ", lambda: toi(s, cv, (CM, "vang"), dn, (MD, "ngoc"), ve=[h["vach_D"]]), 0.5),
              ("hai tam giác đồng dạng", lambda: toi(s), 0.3))
        # 23 "Ta có o mờ vuông góc với xê đê, vì xê đê là tiếp tuyến tại mờ."
        doc_t(s, 23,
              (None, lambda: trang.them(dong(r"Ta có $OM\perp CD$ ($CD$ là tiếp tuyến tại $M$)")), 0.7),
              ("o mờ vuông", lambda: toi(s, OM, CD, h["vuong_M"]), 0.4),
              (None, lambda: toi(s), 0.3))
        gC, gO = (h["gocOCM"], "vang"), (h["gocMOD"], "vang")
        # 24 "Góc o xê mờ và góc mờ o đê cùng phụ với góc xê o mờ, nên hai góc này bằng nhau."
        doc_t(s, 24,
              (None, lambda: trang.them(dong(r"$\widehat{OCM} = \widehat{MOD}$ (cùng phụ $\widehat{COM}$)", mau={0: VANG})), 0.8),
              ("góc o xê mờ", lambda: toi(s, gC), 0.35),
              ("góc mờ o đê", lambda: toi(s, gC, gO), 0.35),
              ("góc xê o mờ", lambda: toi(s, gC, gO, (h["gocCOM"], "ngoc")), 0.4),
              ("bằng nhau", lambda: toi(s, gC, gO), 0.35))
        gM1, gM2 = (h["gocCMO"], "ngoc"), (h["gocOMD"], "ngoc")
        # 25 "Xét tam giác xê mờ o và tam giác o mờ đê có góc xê mờ o bằng góc o mờ đê bằng chín mươi độ, và góc o xê mờ bằng góc mờ o đê."
        #    (thầy: đồng dạng chỉ sáng CẶP GÓC; MỖI YẾU TỐ MỘT DÒNG)
        doc_t(s, 25,
              (None, lambda: toi(s) + trang.lat() + trang.them(dong(r"Xét $\triangle CMO$ và $\triangle OMD$ có:")), 0.7),
              ("góc xê mờ o", lambda: toi(s, gM1) + trang.them(dong(r"$\widehat{CMO} = \widehat{OMD} = 90^\circ$", mau={0: NGOC})), 0.6),
              ("góc o mờ đê", lambda: toi(s, gM1, gM2), 0.35),
              ("góc o xê mờ", lambda: toi(s, gM1, gM2, gC) + trang.them(dong(r"$\widehat{OCM} = \widehat{MOD}$ (chứng minh trên)", mau={0: VANG})), 0.6),
              ("góc mờ o đê", lambda: toi(s, gM1, gM2, gC, gO), 0.35))
        # 26 "Suy ra tam giác xê mờ o đồng dạng với tam giác o mờ đê, nên xê mờ trên o mờ bằng o mờ trên mờ đê."
        doc_t(s, 26,
              (None, lambda: trang.them(dong(r"$\Rightarrow \triangle CMO \backsim \triangle OMD$ (g.g)")), 0.7),
              ("nên xê mờ", lambda: toi(s, CM, OM) + trang.them(dong(r"$\Rightarrow \dfrac{CM}{OM} = \dfrac{OM}{MD}$")), 0.7),
              ("o mờ trên mờ đê", lambda: toi(s, OM, MD), 0.35))
        # 27 "Do đó xê mờ nhân mờ đê bằng o mờ bình phương, bằng rờ bình phương."
        doc_t(s, 27,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow CM\cdot MD = OM^2 = R^2$")), 0.7),
              ("xê mờ nhân", lambda: toi(s, (CM, "vang"), (MD, "ngoc")), 0.35),
              ("o mờ bình", lambda: toi(s, OM), 0.35))
        # 28 "Mà xê mờ bằng a xê, mờ đê bằng bê đê, vậy a xê nhân bê đê bằng rờ bình phương."
        doc_t(s, 28,
              (None, lambda: toi(s) + trang.them(dong(r"Mà $CM = AC$, $MD = BD$ $\Rightarrow$ ", r"$AC\cdot BD = R^2$", ".",
                                                      khung=True, mau={1: VANG})), 0.8),
              ("xê mờ bằng a xê", lambda: toi(s, (CM, "vang"), cv), 0.4),
              ("mờ đê bằng bê đê", lambda: toi(s, (MD, "ngoc"), dn), 0.4),
              ("vậy a xê", lambda: toi(s, cv, dn), 0.35),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        nghi_canh(s)


# ================================================================ CẢNH 4 — Câu c (29–48)
VIS3 = VIS2 + CAU_BC + ["vuong_I", "vuong_K", "vach_C", "vach_D"]
BO_C = ["I", "K", "vuong_I", "vuong_K", "vach_D"]


def nut(*d, ly=None, co=30):
    """Nút sơ đồ: các dòng công thức (phần đầu = đại lượng cần tìm, vàng) + dòng lý do nhỏ nghiêng."""
    ds = VGroup()
    for x in d:
        f = MathTex(*x, font_size=co, color=WHITE)
        f[0].set_color(VANG_DE)
        ds.add(f)
    ds.arrange(DOWN, buff=0.08)
    g = VGroup(ds)
    if ly:
        g.add(Tex(r"\textit{" + ly + "}", font_size=co * 0.7, color=WHITE).set_opacity(0.78).next_to(ds, DOWN, buff=0.06))
    return g


def so_do(loai, tren, day, co=30):
    """Sơ đồ MỘT NHÁNH / một trang, chuỗi dọc, mũi tên ĐỨNG từ nút dưới lên nút trên."""
    if loai == "chu_vi":
        n = {"P": nut(("P", r"= AC + CM + l_{AM}")),
             "L2": nut(("CM", "= AC"), ("l_{AM}", r"= \dfrac{\pi R\cdot n^\circ}{180}"), ly=r"câu a; $n^\circ = \widehat{AOM}$"),
             "AC": nut(("AC", r"= OA\cdot\tan\widehat{AOC}"), (r"\widehat{AOC}", r"= \tfrac12\widehat{AOM}"),
                       ly=r"$\triangle AOC$ vuông tại $A$; $OC$ là tia phân giác"),
             "AOM": nut((r"\widehat{AOM}", r"= 60^\circ"), ly=r"$\triangle AOM$ đều ($OA = OM$, $\widehat{BAM} = 60^\circ$)")}
        tang = ["P", "L2", "AC", "AOM"]
        dk = None
    else:
        n = {"S": nut(("S", r"= S_{OACM} - S_{\text{quạt } OAM}")),
             "L2": nut(("S_{OACM}", r"= \tfrac12 OC\cdot AM"), (r"S_{\text{quạt}}", r"= \dfrac{\pi R^2\cdot n^\circ}{360}"),
                       ly=r"$OC\perp AM$ (câu b); $n^\circ = \widehat{AOM}$"),
             "OC": nut(("OC^2", "= OA^2 + AC^2"), ("AM", "= R"), ly=r"$\triangle AOC$ vuông tại $A$; $\triangle AOM$ đều")}
        tang = ["S", "L2", "OC", "DK"]
        dk = r"AC,\ \widehat{AOM}\ \text{(nhánh chu vi)}"
    if dk:
        d = MathTex(dk, font_size=co * 0.9, color=WHITE)
        n["DK"] = VGroup(d, SurroundingRectangle(d, color=VANG_DE, buff=0.1, stroke_width=1.8, corner_radius=0.05))
    rong = X1 - X0
    cao = [n[a].height for a in tang]
    k = min([1.0] + [rong / n[a].width for a in tang] + [(tren - day - 0.4 * (len(tang) - 1)) / sum(cao)])
    if k < 1:
        for v in n.values():
            v.scale(k)
        cao = [c * k for c in cao]
        print(f"[kiem] sơ đồ {loai} thu {k:.2f}")
    khe = min(0.75, (tren - day - sum(cao)) / (len(tang) - 1))
    y = tren
    for a, c in zip(tang, cao):
        n[a].move_to([(X0 + X1) / 2, y - c / 2, 0])
        y -= c + khe
    m = {tang[i + 1] + ">" + tang[i]: mui(n[tang[i + 1]], n[tang[i]]) for i in range(len(tang) - 1)}
    return n, m, tang


class Canh4(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2)
        O, A, B, M, C, D = (h[k] for k in "OABMCD")
        CD, OC, OD, OM, AC, BD, AB, AM, BM, AO, CM = (h[k] for k in
                                                     ["CD", "OC", "OD", "OM", "AC", "BD", "AB", "AM", "BM", "AO", "CM"])
        cung, vung, quat = h["cungAM"], h["vung"], h["quat"]
        s.add(*[h[k] for k in VIS3])
        dau_b = dau_cau(*DAU_B)
        gach = gach_duoi(dau_b)
        cu = dung_trang(trang_cuoi_b(), gach.get_y() - 0.18)
        s.add(dau_b, gach, *cu.dong)
        dau = dau_cau(*DAU_C)
        gach_c = gach_duoi(dau)
        trang = Trang(gach_c.get_y() - 0.18, YG0)
        tAOM, tAOC, tMOC, tOACM = (h["tgAOM"], "vang"), (h["tgAOC"], "vang"), (h["tgMOC"], "ngoc"), (h["tgOACM"], "ngoc")
        gAOM, gAOC, gCOM = (h["gocAOM"], "vang"), (h["gocAOC"], "vang"), (h["gocCOM"], "vang")
        # 29 "Câu xê. Trước hết, ta tô phần hình phẳng giới hạn bởi a xê, xê mờ và cung nhỏ a mờ."
        doc_t(s, 29,
              (None, lambda: [FadeOut(VGroup(dau_b, *cu.dong), shift=UP * 0.2), Transform(gach, gach_c)]
               + [FadeOut(h[k]) for k in BO_C], 1.0),
              (None, lambda: [hien(dau)], 0.8),
              ("ta tô", lambda: [FadeIn(vung)], 0.6),
              ("a xê", lambda: toi(s, (AC, "vang")), 0.35),
              ("xê mờ", lambda: toi(s, (AC, "vang"), (CM, "vang")), 0.35),
              ("cung nhỏ a mờ", lambda: toi(s, (AC, "vang"), (CM, "vang"), (cung, "vang")), 0.5),
              (None, lambda: toi(s), 0.3))
        thu = dong(r"\textbf{Thử làm trước khi xem sơ đồ nhé!}", nhan=True)
        thu.align_to([X0, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.25, 0], UP)
        huong = dong(r"\textbf{Hướng làm:}", nhan=True)
        y1 = dong(r"Chu vi: ", r"$AC = CM$", r" (câu a); cung $AM$ cần ", r"$\widehat{AOM}$", r".", mau={1: VANG, 3: NGOC})
        y2 = dong(r"Diện tích: $S = S_{OACM} - S_{\text{quạt } OAM}$.")
        hop = VGroup(huong, y1, y2).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        hop.align_to([X0 + 0.06, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.37, 0], UP)

        def vien(*m):
            return SurroundingRectangle(VGroup(*m), color=NGOC, buff=0.12, stroke_width=2.4, corner_radius=0.06
                                        ).stretch_to_fit_width(hop.width + 0.24).align_to(hop, LEFT).shift(LEFT * 0.12)

        khung_h = vien(huong, y1)
        # 30 "Thử làm trước khi xem sơ đồ nhé."
        doc_t(s, 30,
              (None, lambda: [hien(thu)], 0.8),
              (None, lambda: [Indicate(thu, color=VANG_DE, scale_factor=1.05)], 0.8))
        # 31 "Chu vi phần hình gồm a xê, xê mờ và độ dài cung nhỏ a mờ. Hai đoạn thẳng bằng nhau theo câu a, còn cung a mờ cần số đo góc a o mờ."
        doc_t(s, 31,
              (None, lambda: [FadeOut(thu, shift=UP * 0.2), Create(khung_h), hien(huong)], 0.8),
              ("gồm a xê", lambda: toi(s, AC, CM, cung) + [hien(y1)], 0.6),
              ("bằng nhau", lambda: toi(s, (AC, "vang"), (CM, "vang")), 0.4),
              ("góc a o mờ", lambda: toi(s, gAOM), 0.4))
        # 32 "Diện tích phần hình bằng diện tích tứ giác o a xê mờ trừ đi diện tích hình quạt o a mờ."
        doc_t(s, 32,
              (None, lambda: toi(s) + [hien(y2), khung_h.animate.become(vien(hop))], 0.8),
              ("tứ giác o a xê mờ", lambda: toi(s, tOACM), 0.5),
              ("hình quạt", lambda: toi(s) + [FadeIn(quat)], 0.5),
              (None, lambda: [FadeOut(quat)], 0.4))
        # ======== SƠ ĐỒ (2 trang, đọc chậm 0.85)
        y_sd = P_O2[1] - 0.55
        tieu1 = dong(r"\textbf{Sơ đồ phân tích}", r" — chu vi", nhan=True)
        tieu2 = dong(r"\textbf{Sơ đồ phân tích}", r" — diện tích", nhan=True)
        for t_ in (tieu1, tieu2):
            t_.align_to([X0, 0, 0], LEFT).align_to([0, y_sd, 0], UP)
        n1, m1, th1 = so_do("chu_vi", tieu1.get_bottom()[1] - 0.25, YG0 + 0.05)
        n2, m2, th2 = so_do("dien_tich", tieu2.get_bottom()[1] - 0.25, YG0 + 0.05)

        def hn(n, m, *ks, mui_=()):
            return [hien(n[k]) for k in ks] + [GrowArrow(m[x]) for x in mui_]

        # 33 "Nhánh thứ nhất, chu vi bằng a xê cộng xê mờ cộng độ dài cung a mờ, mà xê mờ bằng a xê."
        doc_t(s, 33,
              (None, lambda: toi(s) + [FadeOut(VGroup(dau, gach, hop, khung_h), shift=UP * 0.2)], 0.8),
              (None, lambda: [hien(tieu1)], 0.5),
              ("chu vi", lambda: toi(s, AC, CM, cung) + hn(n1, m1, "P"), 0.6),
              ("mà xê mờ", lambda: toi(s, (AC, "vang"), (CM, "vang")) + hn(n1, m1, "L2", mui_=["L2>P"]), 0.6))
        # 34 "Độ dài cung a mờ tính theo góc a o mờ. Góc a o mờ bằng sáu mươi độ vì tam giác a o mờ đều, do o a bằng o mờ và góc bê a mờ bằng sáu mươi độ."
        doc_t(s, 34,
              (None, lambda: toi(s, (cung, "vang"), gAOM), 0.4),
              ("tam giác a o mờ đều", lambda: toi(s, tAOM) + hn(n1, m1, "AOM"), 0.6),
              ("o a bằng o mờ", lambda: toi(s, tAOM, AO, OM), 0.35),
              ("góc bê a mờ", lambda: toi(s, tAOM, h["gocBAM"]), 0.6))
        # 35 "A xê tính trong tam giác a o xê vuông tại a, với góc a o xê bằng ba mươi độ, vì o xê là tia phân giác của góc a o mờ."
        doc_t(s, 35,
              (None, lambda: toi(s, tAOC) + hn(n1, m1, "AC", mui_=["AC>L2"]), 0.6),
              ("góc a o xê bằng", lambda: toi(s, gAOC) + [GrowArrow(m1["AOM>AC"])], 0.7),
              ("tia phân giác", lambda: toi(s, gAOC, gCOM), 0.4))
        trang1 = VGroup(tieu1, *n1.values(), *m1.values())
        # 36 "Nhánh thứ hai, diện tích phần hình bằng diện tích tứ giác o a xê mờ trừ diện tích hình quạt o a mờ. Tứ giác gồm hai tam giác bằng nhau o a xê và o mờ xê."
        doc_t(s, 36,
              (None, lambda: toi(s) + [FadeOut(trang1, shift=UP * 0.3)], 0.6),
              (None, lambda: [hien(tieu2)] + hn(n2, m2, "S"), 0.7),
              ("tứ giác o a xê mờ", lambda: toi(s, tOACM) + hn(n2, m2, "L2", mui_=["L2>S"]), 0.6),
              ("hình quạt", lambda: toi(s) + [FadeIn(quat)], 0.5),
              ("hai đường chéo", lambda: [FadeOut(quat)] + toi(s, (OC, "vang"), (AM, "vang"), ve=[h["vuong_I"]]), 0.6),
              ("pi-ta-go", lambda: toi(s, tAOC) + hn(n2, m2, "OC", "DK", mui_=["OC>L2", "DK>OC"]), 0.6))
        len2 = ["DK>OC", "OC>L2", "L2>S"]
        # 37 "Nhìn vào sơ đồ, đi từ trên xuống giúp ta tìm ra hướng giải, còn đi từ dưới lên là cách ta trình bày."
        doc_t(s, 37,
              (None, lambda: toi(s), 0.3),
              ("từ trên xuống", lambda: [LaggedStart(*[Indicate(n2[k][0], color=VANG_DE, scale_factor=1.05)
                                                        for k in th2], lag_ratio=0.2)], 1.4),
              ("từ dưới lên", lambda: [LaggedStart(*[ShowPassingFlash(
                  m2[x].copy().set_color(VANG_DE).set_stroke(width=5), time_width=0.6) for x in len2], lag_ratio=0.3)], 1.4))
        sd = VGroup(tieu2, *n2.values(), *m2.values())
        # ======== GIẢI
        # 38 "Bây giờ ta trình bày từ dưới lên. Tam giác a o mờ có o a bằng o mờ nên cân tại o, lại có góc o a mờ bằng sáu mươi độ, nên là tam giác đều."
        doc_t(s, 38,
              (None, lambda: toi(s) + [FadeOut(sd, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)], 0.9),
              ("tam giác a o mờ", lambda: toi(s, tAOM) + trang.them(dong(
                  r"$OA = OM$, $\widehat{OAM} = 60^\circ \Rightarrow \triangle AOM$ đều")), 0.7),
              ("o a bằng o mờ", lambda: toi(s, tAOM, AO, OM), 0.35),
              ("góc o a mờ", lambda: toi(s, tAOM, h["gocOAM"]), 0.35))
        # 39 "Suy ra góc a o mờ bằng sáu mươi độ."
        doc_t(s, 39,
              (None, lambda: toi(s, gAOM) + trang.them(dong(r"$\Rightarrow \widehat{AOM} = 60^\circ$")), 0.7))
        # 40 "O xê là tia phân giác của góc a o mờ, nên góc a o xê bằng ba mươi độ."
        doc_t(s, 40,
              (None, lambda: toi(s, gAOC, gCOM) + trang.them(dong(
                  r"$OC$ là tia phân giác của $\widehat{AOM} \Rightarrow \widehat{AOC} = 30^\circ$")), 0.8),
              ("góc a o xê", lambda: toi(s, gAOC), 0.35))
        # 41 "Xét tam giác a o xê vuông tại a, a xê bằng o a nhân tang ba mươi độ, bằng rờ căn ba trên ba."
        doc_t(s, 41,
              (None, lambda: toi(s, tAOC) + trang.them(dong(
                  r"$\triangle AOC$ vuông tại $A$: $AC = OA\cdot\tan 30^\circ = \dfrac{R\sqrt3}{3}$")), 0.8),
              ("a xê bằng", lambda: toi(s, (AC, "vang"), AO), 0.35))
        # 42 "Theo câu a, xê mờ bằng a xê, bằng rờ căn ba trên ba."
        doc_t(s, 42,
              (None, lambda: toi(s) + trang.them(dong(r"$CM = AC = \dfrac{R\sqrt3}{3}$ (câu a)")), 0.7),
              ("xê mờ bằng a xê", lambda: toi(s, (CM, "vang"), (AC, "vang")), 0.4))
        # 43 "Độ dài cung nhỏ a mờ bằng pi rờ nhân sáu mươi, chia một trăm tám mươi, bằng pi rờ trên ba."
        doc_t(s, 43,
              (None, lambda: toi(s, (cung, "vang"), gAOM) + trang.them(dong(
                  r"$l_{AM} = \dfrac{\pi R\cdot 60}{180} = \dfrac{\pi R}{3}$")), 0.8))
        # 44 "Vậy chu vi phần hình bằng a xê cộng xê mờ cộng độ dài cung a mờ, bằng hai rờ căn ba trên ba cộng pi rờ trên ba."
        doc_t(s, 44,
              (None, lambda: toi(s, (AC, "vang"), (CM, "vang"), (cung, "vang")) + [FadeIn(vung)] + trang.them(
                  dong(r"Vậy chu vi $= AC + CM + l_{AM} = \dfrac{2\sqrt3R}{3} + \dfrac{\pi R}{3}$.", khung=True)), 0.8),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.4))
        # 45 "Tứ giác o a xê mờ có hai đường chéo o xê và a mờ vuông góc với nhau, theo câu bê, nên diện tích bằng một phần hai o xê nhân a mờ."
        doc_t(s, 45,
              (None, lambda: toi(s, tOACM) + trang.lat() + trang.them(dong(
                  r"$OC\perp AM$ (câu b) $\Rightarrow S_{OACM} = \tfrac12 OC\cdot AM$")), 0.8),
              ("hai đường chéo", lambda: toi(s, (OC, "vang"), (AM, "vang"), ve=[h["vuong_I"]]), 0.5),
              ("một phần hai", lambda: toi(s, tOACM), 0.4))
        # 46 "Trong tam giác a o xê vuông tại a, o xê bình phương bằng o a bình phương cộng a xê bình phương, bằng bốn rờ bình phương trên ba,
        #     nên o xê bằng hai rờ căn ba trên ba. Lại có a mờ bằng rờ vì tam giác a o mờ đều. Do đó diện tích tứ giác bằng rờ bình phương căn ba trên ba."
        doc_t(s, 46,
              (None, lambda: toi(s, tAOC) + trang.them(dong(
                  r"$OC^2 = OA^2 + AC^2 = \dfrac{4R^2}{3} \Rightarrow OC = \dfrac{2\sqrt3R}{3}$")), 0.8),
              ("nên o xê", lambda: toi(s, (OC, "vang")), 0.4),
              ("lại có a mờ", lambda: toi(s, tAOM, (AM, "vang")) + trang.them(dong(r"$AM = R$ ($\triangle AOM$ đều)")), 0.6),
              ("do đó", lambda: toi(s, tOACM) + trang.them(dong(
                  r"$\Rightarrow S_{OACM} = \tfrac12\cdot\dfrac{2\sqrt3R}{3}\cdot R = \dfrac{\sqrt3R^2}{3}$")), 0.6))
        # 47 "Diện tích hình quạt o a mờ bằng pi rờ bình phương nhân sáu mươi, chia ba trăm sáu mươi, bằng pi rờ bình phương trên sáu."
        doc_t(s, 47,
              (None, lambda: toi(s) + [FadeOut(vung), FadeIn(quat)] + trang.lat()
               + trang.them(dong(r"$S_{OACM} = \dfrac{\sqrt3R^2}{3}$")) + trang.them(dong(
                  r"$S_{\text{quạt } OAM} = \dfrac{\pi R^2\cdot 60}{360} = \dfrac{\pi R^2}{6}$")), 0.8))
        # 48 "Vậy diện tích phần hình bằng rờ bình phương căn ba trên ba trừ pi rờ bình phương trên sáu, bằng hai căn ba trừ pi, tất cả nhân rờ bình phương, trên sáu."
        doc_t(s, 48,
              (None, lambda: [FadeOut(quat), FadeIn(vung)] + trang.them(dong(
                  r"Vậy $S = \dfrac{\sqrt3R^2}{3} - \dfrac{\pi R^2}{6} = \dfrac{(2\sqrt3 - \pi)R^2}{6}$.", khung=True)), 0.8),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)
