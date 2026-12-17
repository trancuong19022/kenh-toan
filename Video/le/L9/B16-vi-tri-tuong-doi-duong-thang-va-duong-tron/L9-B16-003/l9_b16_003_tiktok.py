r"""L9-B16-003 — bản DỌC khung TikTok (như L9-B16-002). Đề: nửa đường tròn (O; R) đường kính AB, tiếp tuyến Ax, By;
tiếp tuyến tại M cắt Ax, By tại C, D.  AC = R√3/3 (câu c) → hình vẽ ĐÚNG số liệu câu c (∠AOM = 60°).
Mục lục (câu đọc → am-thanh\loi-doc.txt; kịch bản: kich-ban.md — NHÁP, Claude tự dựng theo lời thầy 2026-12-17):
  Canh1  đề + vẽ hình                                   01–05
  Canh2  câu a (CD = AC + BD; ∠COD = 90° bằng tia phân giác)   06–15
  Canh3  câu b (△CMO ∽ △OMD — KHÔNG hệ thức lượng; O ∈ (I), OI đường trung bình hình thang)   16–28
  Canh4  câu c (vẽ hình → thử làm → hướng ý tưởng → sơ đồ 2 trang, đọc chậm → giải)   29–47
Lệnh (trong thư mục này, R = ..\..\..\..\..\render.ps1):  R l9_b16_003_tiktok.py -ql -canh 1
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
    h = {}
    for t in "OABMCDI":
        h[t] = Diem(t, P[t], UP)
    O, A, B, M, C, D, I = (h[t] for t in "OABMCDI")
    h["nua"] = Arc(radius=r, start_angle=0, angle=PI, arc_center=P["O"], stroke_width=NET2,
                   color=TRANG).set_z_index(h["AB_tam"].z_index if "AB_tam" in h else 1)
    h["AB"] = doan(A, B)
    h["Ax"], h["By"] = doan(A, P["X"]), doan(B, P["Y"])
    h["nhan_x"] = MathTex("x", font_size=34, color=WHITE).next_to(P["X"], LEFT, buff=0.12).shift(DOWN * 0.1)
    h["nhan_y"] = MathTex("y", font_size=34, color=WHITE).next_to(P["Y"], RIGHT, buff=0.12).shift(DOWN * 0.1)
    for t in ["CD", "OC", "OD", "OM", "AM", "BM", "OI", "AC", "BD", "CM", "MD", "AO", "OB", "CI", "ID"]:
        h[t] = doan(h[t[0]], h[t[1]])
    h["nua"].set_z_index(h["AB"].z_index)
    rI = np.linalg.norm(P["C"] - P["D"]) / 2
    h["(I)"] = duong_tron(I, rI)
    h["(I)dut"] = DashedVMobject(duong_tron(I, rI), num_dashes=80).set_z_index(h["AB"].z_index)
    h["vuong_A"] = goc_vuong(A, B, C, a=A_VUONG)
    h["vuong_B"] = goc_vuong(B, A, D, a=A_VUONG)
    h["vuong_M"] = goc_vuong(M, O, D, a=A_VUONG)
    h["vuong_O"] = goc_vuong(O, C, D, a=A_VUONG)
    h["vuong_OI"] = goc_vuong(O, B, I, a=A_VUONG)
    h["vuong_AMB"] = goc_vuong(M, A, B, a=A_VUONG)
    h["vach_C"] = VGroup(vach_bang(P["A"], P["C"], OUT, 1), vach_bang(P["C"], P["M"], OUT, 1))
    h["vach_D"] = VGroup(vach_bang(P["B"], P["D"], OUT, 2), vach_bang(P["M"], P["D"], OUT, 2))
    h["vach_I"] = VGroup(vach_bang(P["C"], P["I"], OUT, 3), vach_bang(P["I"], P["D"], OUT, 3))
    # góc
    h["gocAOC"] = GocSang(A, O, C, r=0.42)
    h["gocIOD"] = GocSang(I, O, D, r=0.5)
    h["gocIDO"] = GocSang(I, D, O, r=0.5)
    h["gocODB"] = GocSang(O, D, B, r=0.42, so_cung=2)
    h["tgIOD"] = HinhSang(I, O, D, canh=[h["OI"], h["OD"], h["ID"]], to=0.35)
    h["tgOBD"] = HinhSang(O, B, D, canh=[h["OB"], h["BD"], h["OD"]], to=0.35)
    h["gocCOM"] = GocSang(C, O, M, r=0.42)
    h["gocMOD"] = GocSang(M, O, D, r=0.34, so_cung=2)
    h["gocDOB"] = GocSang(D, O, B, r=0.34, so_cung=2)
    h["gocAOM"] = GocSang(A, O, M, r=0.55)
    h["gocBOM"] = GocSang(M, O, B, r=0.55)
    h["gocCOD"] = GocSang(C, O, D)
    h["gocOCM"] = GocSang(O, C, M, r=0.36, so_cung=2)
    h["gocCMO"] = GocSang(C, M, O)
    h["gocOMD"] = GocSang(O, M, D)
    h["gocAMB"] = GocSang(A, M, B)
    # tam giác / tứ giác
    h["tgCMO"] = HinhSang(C, M, O, canh=[h["CM"], h["OM"], h["OC"]], to=0.42)
    h["tgOMD"] = HinhSang(O, M, D, canh=[h["OM"], h["MD"], h["OD"]], to=0.42)
    h["tgCOD"] = HinhSang(C, O, D, canh=[h["OC"], h["OD"], h["CD"]], to=0.3)
    h["tgAOC"] = HinhSang(A, O, C, canh=[h["AO"], h["OC"], h["AC"]], to=0.42)
    h["tgAOM"] = HinhSang(A, O, M, canh=[h["AO"], h["OM"], h["AM"]], to=0.42)
    h["tgAMB"] = HinhSang(A, M, B, canh=[h["AM"], h["BM"], h["AB"]], to=0.3)
    h["hthang"] = HinhSang(A, C, D, B, canh=[h["AC"], h["CD"], h["BD"], h["AB"]], to=0.25)
    # nhãn điểm: né MỌI nét có thể hiện (một bộ cho cả bài → nhãn không nhảy giữa các cảnh)
    net_ = ["nua", "AB", "Ax", "By", "CD", "OC", "OD", "OM", "AM", "BM", "OI", "(I)dut", "vuong_A", "vuong_B",
            "vuong_M", "vuong_O", "vuong_OI", "vuong_AMB", "vach_C", "vach_D", "vach_I", "nhan_x", "nhan_y"]
    h["_bao_cao_nhan"] = dat_nhan_toi_uu([h[t] for t in "OABMCDI"], [h[k] for k in net_], khe=0.1)
    return h


Y_HINH_TREN = diem(P_O)["X"][1] + 0.2
VE1 = ["nua", "AB", "Ax", "By", "nhan_x", "nhan_y", "vuong_A", "vuong_B", "CD", "OM", "vuong_M", "OC", "OD",
       "O", "A", "B", "M", "C", "D"]
CAU_BC = ["(I)dut", "I", "AM", "BM"]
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
             r" Cho nửa đường tròn $(O;R)$ đường kính $AB$.",
             r" Vẽ hai tiếp tuyến $Ax$, $By$ cùng phía với nửa đường tròn.",
             r" Lấy điểm $M$ thuộc nửa đường tròn ($M$ khác $A$, $B$), tiếp tuyến tại $M$ cắt $Ax$, $By$ lần lượt tại $C$ và $D$.",
             font_size=co, arg_separator="", tex_environment=mp, color=WHITE)
    de[0].set_color(VANG_DE)
    g = VGroup(de,
               cau("a)", [r"Chứng minh ", r"$CD = AC + BD$", r" và ", r"$\widehat{COD} = 90^\circ$", "."]),
               cau("b)", [r"Chứng minh ", r"$AC\cdot BD = R^2$", r" và $AB$ là tiếp tuyến của đường tròn đường kính $CD$."]),
               cau("c)", r"Biết $AC = \dfrac{R\sqrt3}{3}$. Tính theo $R$ chu vi tứ giác $ACDB$ và diện tích tam giác $AMB$."))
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
DAU_B = (r"\textbf{b)}", r" Chứng minh ", r"$AC\cdot BD = R^2$", r" và $AB$ là tiếp tuyến của đường tròn đường kính $CD$.")
DAU_C = (r"\textbf{c)}", r" Biết $AC = \dfrac{R\sqrt3}{3}$. Tính chu vi tứ giác $ACDB$ và diện tích $\triangle AMB$.")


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
    return [pp(r" chứng minh $O$ thuộc đường tròn đường kính $CD$ và $AB$ \textbf{vuông góc với bán kính} tại $O$."),
            dong(r"Gọi $I$ là trung điểm $CD$. $\triangle COD$ vuông tại $O$ có $OI$ là đường trung tuyến ứng với cạnh huyền"),
            dong(r"$\Rightarrow IO = IC = ID$"),
            dong(r"$\Rightarrow O$ thuộc đường tròn $(I)$ đường kính $CD$"),
            dong(r"$IO = ID \Rightarrow \triangle IOD$ cân tại $I \Rightarrow \widehat{IOD} = \widehat{IDO}$"),
            dong(r"Mà $\widehat{IDO} = \widehat{ODB}$ (tính chất hai tiếp tuyến cắt nhau)"),
            dong(r"$\Rightarrow \widehat{IOD} = \widehat{ODB}$"),
            dong(r"$\triangle OBD$ vuông tại $B$ $\Rightarrow \widehat{ODB} + \widehat{DOB} = 90^\circ$"),
            dong(r"$\Rightarrow \widehat{IOD} + \widehat{DOB} = 90^\circ$, hay $\widehat{IOB} = 90^\circ \Rightarrow OI\perp AB$"),
            dong(r"Vậy $AB\perp IO$ tại $O\in(I)$ $\Rightarrow AB$ là tiếp tuyến của đường tròn đường kính $CD$.", khung=True)]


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
        O, A, B, M, C, D, I = (h[k] for k in "OABMCDI")
        nua, AB, Ax, By, CD, OC, OD, OM, AC, BD = (h[k] for k in ["nua", "AB", "Ax", "By", "CD", "OC", "OD", "OM", "AC", "BD"])
        # 01
        doc_t(s, 1,
              (None, [hien(VGroup(de[0], de[1]))], 1.0),
              ("tâm o", lambda: toi(s, O, ra=[O]), 0.4),
              ("bán kính rờ", lambda: toi(s, nua, ve=[nua]), 1.0),
              ("đường kính a bê", lambda: toi(s, AB, ve=[AB], ra=[A, B]), 0.6),
              ("vẽ hai tiếp tuyến", lambda: [hien(de[2])] + toi(s), 0.6),
              ("a ích", lambda: toi(s, Ax, ve=[Ax, h["vuong_A"]]) + [FadeIn(h["nhan_x"])], 0.6),
              ("bê y", lambda: toi(s, By, ve=[By, h["vuong_B"]]) + [FadeIn(h["nhan_y"])], 0.6),
              (None, lambda: toi(s), 0.3))
        # 02
        doc_t(s, 2,
              (None, lambda: [hien(de[3])], 0.8),
              ("điểm mờ", lambda: toi(s, M, ra=[M]), 0.4),
              ("tiếp tuyến tại mờ", lambda: toi(s, CD, ve=[CD]), 0.8),
              ("tại xê", lambda: toi(s, CD, C, ra=[C]), 0.4),
              ("và đê", lambda: toi(s, CD, C, D, ra=[D]), 0.4),
              (None, lambda: toi(s, OM, ve=[OM, h["vuong_M"]]), 0.7),
              (None, lambda: toi(s), 0.3))
        # 03
        doc_t(s, 3,
              (None, [hien(ca)], 0.8),
              ("xê đê bằng", lambda: toi(s, (CD, "vang")) + [ca[2].animate.set_color(VANG)], 0.4),
              ("a xê cộng", lambda: toi(s, (CD, "vang"), (AC, "ngoc")), 0.35),
              ("bê đê", lambda: toi(s, (CD, "vang"), (AC, "ngoc"), (BD, "ngoc")), 0.35),
              ("góc xê o đê", lambda: toi(s, OC, OD, ve=[OC, OD]) + [ca[2].animate.set_color(WHITE)], 0.7),
              ("chín mươi độ", lambda: toi(s, h["gocCOD"]), 0.4),
              (None, lambda: toi(s), 0.3))
        # 04
        doc_t(s, 4,
              (None, [hien(cb)], 0.8),
              ("a xê nhân", lambda: toi(s, (AC, "vang"), (BD, "ngoc")) + [cb[2].animate.set_color(VANG)], 0.4),
              ("a bê là", lambda: toi(s, AB) + [cb[2].animate.set_color(WHITE)], 0.4),
              ("đường tròn đường kính", lambda: toi(s, h["(I)"], ve=[h["(I)dut"]], ra=[I]), 1.0),
              (None, lambda: toi(s), 0.3))
        # 05
        doc_t(s, 5,
              (None, lambda: [hien(cc)] + toi(s), 0.8),
              ("biết a xê", lambda: toi(s, (AC, "vang")), 0.4),
              ("tứ giác", lambda: toi(s, (h["hthang"], "vang")), 0.5),
              ("tam giác a mờ bê", lambda: toi(s, (h["tgAMB"], "ngoc"), ve=[h["AM"], h["BM"]]), 0.8),
              (None, lambda: toi(s), 0.5))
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
        O, A, B, M, C, D, I = (h[k] for k in "OABMCDI")
        CD, OC, OD, OM, AC, BD, CM, MD, AB, OI, CI, ID = (h[k] for k in
                                                         ["CD", "OC", "OD", "OM", "AC", "BD", "CM", "MD", "AB", "OI", "CI", "ID"])
        s.add(*[h[k] for k in VIS2])
        dau_a = dau_cau(*DAU_A)
        gach = gach_duoi(dau_a)
        cu = dung_trang(trang_cuoi_a(), gach.get_y() - 0.18)
        s.add(dau_a, gach, *cu.dong)
        dau = dau_cau(*DAU_B)
        gach_b = gach_duoi(dau)
        trang = Trang(gach_b.get_y() - 0.18, YG0)
        tb = trang_cuoi_b()

        def mo_cau_b():
            return [FadeOut(VGroup(dau_a, *cu.dong), shift=UP * 0.2), Transform(gach, gach_b)]

        cv, dn = (AC, "vang"), (BD, "ngoc")
        # 16
        doc_t(s, 16,
              (None, mo_cau_b, 0.8),
              (None, lambda: [hien(dau)], 0.8),
              ("a xê nhân", lambda: toi(s, cv, dn) + [dau[2].animate.set_color(VANG)], 0.4),
              ("ta thay", lambda: toi(s) + [dau[2].animate.set_color(WHITE)] + trang.them(
                  pp(r" thay $AC = CM$, $BD = DM$ rồi chứng minh hai tam giác \textbf{đồng dạng}.")), 0.8),
              ("a xê bằng xê mờ", lambda: toi(s, cv, (CM, "vang"), ve=[h["vach_C"]]), 0.5),
              ("bê đê bằng đê mờ", lambda: toi(s, cv, (CM, "vang"), dn, (MD, "ngoc"), ve=[h["vach_D"]]), 0.5),
              ("hai tam giác đồng dạng", lambda: toi(s), 0.3))
        # 17
        doc_t(s, 17,
              (None, lambda: trang.them(dong(r"Ta có $OM\perp CD$ ($CD$ là tiếp tuyến tại $M$)")), 0.7),
              ("o mờ vuông", lambda: toi(s, OM, CD, h["vuong_M"]), 0.4),
              (None, lambda: toi(s), 0.3))
        gC, gO = (h["gocOCM"], "vang"), (h["gocMOD"], "vang")
        # 18
        doc_t(s, 18,
              (None, lambda: trang.them(dong(r"$\widehat{OCM} = \widehat{MOD}$ (cùng phụ $\widehat{COM}$)", mau={0: VANG})), 0.8),
              ("góc o xê mờ", lambda: toi(s, gC), 0.35),
              ("góc mờ o đê", lambda: toi(s, gC, gO), 0.35),
              ("góc xê o mờ", lambda: toi(s, gC, gO, (h["gocCOM"], "ngoc")), 0.4),
              ("bằng nhau", lambda: toi(s, gC, gO), 0.35))
        gM1, gM2 = (h["gocCMO"], "ngoc"), (h["gocOMD"], "ngoc")
        d_x = dong(r"Xét $\triangle CMO$ và $\triangle OMD$ có:")
        # 19  (thầy: xét đồng dạng chỉ sáng CẶP GÓC, không tô hai tam giác; mỗi yếu tố một dòng)
        doc_t(s, 19,
              (None, lambda: toi(s) + trang.lat() + trang.them(d_x), 0.7),
              ("góc xê mờ o", lambda: toi(s, gM1) + trang.them(dong(r"$\widehat{CMO} = \widehat{OMD} = 90^\circ$", mau={0: NGOC})), 0.6),
              ("góc o mờ đê", lambda: toi(s, gM1, gM2), 0.35),
              ("góc o xê mờ", lambda: toi(s, gM1, gM2, gC) + trang.them(dong(r"$\widehat{OCM} = \widehat{MOD}$ (chứng minh trên)", mau={0: VANG})), 0.6),
              ("góc mờ o đê", lambda: toi(s, gM1, gM2, gC, gO), 0.35))
        # 20
        doc_t(s, 20,
              (None, lambda: trang.them(dong(r"$\Rightarrow \triangle CMO \backsim \triangle OMD$ (g.g)")), 0.7),
              ("nên xê mờ", lambda: toi(s, CM, OM) + trang.them(dong(r"$\Rightarrow \dfrac{CM}{OM} = \dfrac{OM}{MD}$")), 0.7),
              ("o mờ trên mờ đê", lambda: toi(s, OM, MD), 0.35))
        # 21
        doc_t(s, 21,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow CM\cdot MD = OM^2 = R^2$")), 0.7),
              ("xê mờ nhân", lambda: toi(s, (CM, "vang"), (MD, "ngoc")), 0.35),
              ("o mờ bình", lambda: toi(s, OM), 0.35))
        # 22
        doc_t(s, 22,
              (None, lambda: toi(s) + trang.them(dong(r"Mà $CM = AC$, $MD = BD$ $\Rightarrow$ ", r"$AC\cdot BD = R^2$", ".",
                                                      khung=True, mau={1: VANG})), 0.8),
              ("xê mờ bằng a xê", lambda: toi(s, (CM, "vang"), cv), 0.4),
              ("mờ đê bằng bê đê", lambda: toi(s, (MD, "ngoc"), dn), 0.4),
              ("vậy a xê", lambda: toi(s, cv, dn), 0.35),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        tI = h["(I)"]
        # 23
        doc_t(s, 23,
              (None, lambda: toi(s) + [FadeOut(h["vach_C"]), FadeOut(h["vach_D"])] + trang.lat() + trang.them(tb[0]), 0.9),
              ("a bê là", lambda: toi(s, AB), 0.35),
              ("o nằm", lambda: toi(s, O), 0.35),
              ("vuông góc với bán kính", lambda: toi(s, AB, O), 0.35),
              (None, lambda: toi(s), 0.3))
        tCOD = (h["tgCOD"], "vang")
        # 24
        doc_t(s, 24,
              (None, lambda: trang.them(tb[1]), 0.8),
              ("gọi i", lambda: toi(s, I, ra=[I], ve=[h["vach_I"]]), 0.5),
              ("tam giác xê o đê", lambda: toi(s, tCOD), 0.4),
              ("o i là", lambda: toi(s, tCOD, OI, ve=[OI]), 0.5),
              ("nên i o", lambda: toi(s, OI, CI, ID) + trang.them(tb[2]), 0.6))
        # 25
        doc_t(s, 25,
              (None, lambda: toi(s) + trang.them(tb[3]), 0.7),
              ("o thuộc", lambda: toi(s, O), 0.3),
              ("đường tròn tâm i", lambda: toi(s, O, tI, ve=[h["(I)dut"]]), 1.0),
              (None, lambda: toi(s), 0.3))
        gIOD, gIDO, gODB, gDOB = ((h["gocIOD"], "vang"), (h["gocIDO"], "vang"), (h["gocODB"], "vang"),
                                  (h["gocDOB"], "ngoc"))
        # 26 "Tam giác i o đê có i o bằng i đê nên cân tại i, suy ra góc i o đê bằng góc i đê o. Mà góc i đê o bằng góc o đê bê,
        #     theo tính chất hai tiếp tuyến cắt nhau. Do đó góc i o đê bằng góc o đê bê."
        doc_t(s, 26,
              (None, lambda: toi(s, (h["tgIOD"], "ngoc")) + trang.lat() + trang.them(tb[4]), 0.8),
              ("góc i o đê", lambda: toi(s, gIOD), 0.4),
              ("góc i đê o", lambda: toi(s, gIOD, gIDO), 0.4),
              ("mà góc i đê o", lambda: toi(s, gIDO) + trang.them(tb[5]), 0.6),
              ("góc o đê bê", lambda: toi(s, gIDO, gODB), 0.4),
              ("do đó", lambda: toi(s, gIOD, gODB) + trang.them(tb[6]), 0.6))
        # 27 "Tam giác o bê đê vuông tại bê, nên góc o đê bê cộng góc đê o bê bằng chín mươi độ. Suy ra góc i o đê cộng góc đê o bê
        #     bằng chín mươi độ, tức là góc i o bê bằng chín mươi độ, o i vuông góc với a bê."
        doc_t(s, 27,
              (None, lambda: toi(s, (h["tgOBD"], "ngoc")) + trang.lat() + trang.them(tb[7]), 0.8),
              ("góc o đê bê cộng", lambda: toi(s, gODB, gDOB), 0.4),
              ("suy ra", lambda: toi(s, gIOD, gDOB) + trang.them(tb[8]), 0.6),
              ("góc i o bê", lambda: toi(s, (OI, "vang"), AB), 0.4),
              ("vuông góc với a bê", lambda: toi(s, (OI, "vang"), AB, ve=[h["vuong_OI"]]), 0.5))
        # 28
        doc_t(s, 28,
              (None, lambda: toi(s) + trang.them(tb[9]), 0.8),
              ("a bê vuông", lambda: toi(s, AB, OI), 0.35),
              ("tiếp tuyến của", lambda: toi(s, AB, tI), 0.5),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        nghi_canh(s)


# ================================================================ CẢNH 4 — Câu c (29–47)
VIS3 = VIS2 + ["I", "OI", "(I)dut", "vuong_OI", "vach_I"]
BO_B = ["I", "OI", "(I)dut", "vuong_OI", "vach_I"]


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
    if loai == "chu_vi":
        n = {"P": nut(("P_{ACDB}", "= AC + CD + DB + BA")),
             "CD": nut(("CD", "= AC + BD"), ly="câu a"),
             "BD": nut(("BD", r"= \dfrac{R^2}{AC}"), ly=r"câu b: $AC\cdot BD = R^2$")}
        tang = ["P", "CD", "BD", "DK"]
        dk = r"AC = \dfrac{R\sqrt3}{3},\ AB = 2R"
    elif loai == "dt1":
        n = {"S": nut(("S_{AMB}", r"= \tfrac12 AM\cdot MB"), ly=r"$\widehat{AMB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn)"),
             "MB": nut(("MB^2", "= AB^2 - AM^2"), ly="Pi-ta-go"),
             "AM": nut(("AM", "= OA = R"), ly=r"$\triangle AOM$ đều (cân, có góc $60^\circ$)")}
        tang = ["S", "MB", "AM"]
        dk = None
    else:
        n = {"AM": nut(("AM", "= OA = R"), ly=r"$\triangle AOM$ đều (cân, có góc $60^\circ$)"),
             "AOM": nut((r"\widehat{AOM}", r"= 2\widehat{AOC}"), ly=r"$OC$ là tia phân giác"),
             "AOC": nut((r"\tan\widehat{AOC}", r"= \dfrac{AC}{OA}"), ly=r"$\triangle AOC$ vuông tại $A$")}
        tang = ["AM", "AOM", "AOC", "DK"]
        dk = r"AC = \dfrac{R\sqrt3}{3},\ OA = R"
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
        CD, OC, OD, OM, AC, BD, AB, AM, BM, AO = (h[k] for k in ["CD", "OC", "OD", "OM", "AC", "BD", "AB", "AM", "BM", "AO"])
        s.add(*[h[k] for k in VIS3])
        dau_b = dau_cau(*DAU_B)
        gach = gach_duoi(dau_b)
        cu = dung_trang(trang_cuoi_b(), gach.get_y() - 0.18)
        s.add(dau_b, gach, *cu.dong)
        dau = dau_cau(*DAU_C)
        gach_c = gach_duoi(dau)
        trang = Trang(gach_c.get_y() - 0.18, YG0)
        tAMB, tAOM, hth = (h["tgAMB"], "ngoc"), (h["tgAOM"], "vang"), (h["hthang"], "vang")
        # 29
        doc_t(s, 29,
              (None, lambda: [FadeOut(VGroup(dau_b, *cu.dong), shift=UP * 0.2), Transform(gach, gach_c)]
               + [FadeOut(h[k]) for k in BO_B], 1.0),
              (None, lambda: [hien(dau)], 0.8),
              ("nối mờ với a", lambda: toi(s, AM, ve=[AM]), 0.6),
              ("mờ với bê", lambda: toi(s, BM, ve=[BM]), 0.6),
              ("tam giác a mờ bê", lambda: toi(s, tAMB), 0.5),
              (None, lambda: toi(s), 0.3))
        thu = dong(r"\textbf{Thử làm trước khi xem sơ đồ nhé!}", nhan=True)
        thu.align_to([X0, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.25, 0], UP)
        huong = dong(r"\textbf{Hướng làm:}", nhan=True)
        y1 = dong(r"Chu vi: $AB = 2R$, $AC$ đề cho; ", r"$BD$ từ câu b", r"; ", r"$CD$ từ câu a", r".", mau={1: VANG, 3: NGOC})
        y2 = dong(r"Diện tích: ", r"$\widehat{AMB} = 90^\circ$", r"; mấu chốt là tính ", r"$\widehat{AOC}$",
                  r" $\Rightarrow \triangle AOM$ đều.", mau={1: NGOC, 3: VANG})
        hop = VGroup(huong, y1, y2).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        hop.align_to([X0 + 0.06, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.37, 0], UP)

        def vien(*m):
            return SurroundingRectangle(VGroup(*m), color=NGOC, buff=0.12, stroke_width=2.4, corner_radius=0.06
                                        ).stretch_to_fit_width(hop.width + 0.24).align_to(hop, LEFT).shift(LEFT * 0.12)

        khung_h = vien(huong, y1)
        # 30
        doc_t(s, 30,
              (None, lambda: [hien(thu)], 0.8),
              (None, lambda: [Indicate(thu, color=VANG_DE, scale_factor=1.05)], 0.8))
        # 31
        doc_t(s, 31,
              (None, lambda: [FadeOut(thu, shift=UP * 0.2), Create(khung_h), hien(huong)] + toi(s, hth), 0.8),
              ("a bê bằng", lambda: toi(s, AB) + [hien(y1)], 0.6),
              ("a xê đề", lambda: toi(s, AC), 0.35),
              ("bê đê tính", lambda: toi(s, BD), 0.35),
              ("xê đê thì", lambda: toi(s, CD), 0.35))
        # 32
        doc_t(s, 32,
              (None, lambda: toi(s, tAMB) + [hien(y2), khung_h.animate.become(vien(hop))], 0.8),
              ("góc a mờ bê vuông", lambda: toi(s, h["gocAMB"]), 0.4),
              ("góc a o xê", lambda: toi(s, (h["gocAOC"], "vang")), 0.4),
              ("tam giác a o mờ đều", lambda: toi(s, tAOM), 0.5))
        # ======== SƠ ĐỒ (2 trang, đọc chậm 0.85)
        y_sd = P_O2[1] - 0.55
        tieu1 = dong(r"\textbf{Sơ đồ phân tích}", r" — chu vi $ACDB$", nhan=True)
        tieu2 = dong(r"\textbf{Sơ đồ phân tích}", r" — diện tích $\triangle AMB$", nhan=True)
        tieu3 = dong(r"\textbf{Sơ đồ phân tích}", r" — tính $AM$", nhan=True)
        for t_ in (tieu1, tieu2, tieu3):
            t_.align_to([X0, 0, 0], LEFT).align_to([0, y_sd, 0], UP)
        n1, m1, th1 = so_do("chu_vi", tieu1.get_bottom()[1] - 0.25, YG0 + 0.05)
        n2, m2, th2 = so_do("dt1", tieu2.get_bottom()[1] - 0.25, YG0 + 0.05)
        n3, m3, th3 = so_do("dt2", tieu3.get_bottom()[1] - 0.25, YG0 + 0.05)
        trang2 = VGroup(tieu2, *n2.values(), *m2.values())

        def hn(n, m, *ks, mui_=()):
            return [hien(n[k]) for k in ks] + [GrowArrow(m[x]) for x in mui_]

        # 33
        doc_t(s, 33,
              (None, lambda: toi(s) + [FadeOut(VGroup(dau, gach, hop, khung_h), shift=UP * 0.2)], 0.8),
              (None, lambda: [hien(tieu1)], 0.5),
              ("chu vi", lambda: toi(s, hth) + hn(n1, m1, "P"), 0.6))
        # 34
        doc_t(s, 34,
              (None, lambda: toi(s, CD) + hn(n1, m1, "CD", mui_=["CD>P"]), 0.6),
              ("còn bê đê", lambda: toi(s, BD) + hn(n1, m1, "BD", mui_=["BD>CD"]), 0.6),
              ("chia a xê", lambda: toi(s, AC) + hn(n1, m1, "DK", mui_=["DK>BD"]), 0.6))
        trang1 = VGroup(tieu1, *n1.values(), *m1.values())
        # 35
        doc_t(s, 35,
              (None, lambda: toi(s) + [FadeOut(trang1, shift=UP * 0.3)], 0.6),
              (None, lambda: toi(s, tAMB) + [hien(tieu2)] + hn(n2, m2, "S"), 0.7),
              ("góc a mờ bê", lambda: toi(s, h["gocAMB"]), 0.4))
        # 36
        doc_t(s, 36,
              (None, lambda: toi(s, BM) + hn(n2, m2, "MB", mui_=["MB>S"]), 0.6),
              ("a mờ bằng rờ", lambda: toi(s, AM) + hn(n2, m2, "AM", mui_=["AM>MB"]), 0.6),
              ("tam giác a o mờ đều", lambda: toi(s, tAOM), 0.4),
              ("góc a o mờ", lambda: toi(s, (h["gocAOM"], "vang")), 0.4))
        # 37
        doc_t(s, 37,
              (None, lambda: toi(s, (h["gocAOM"], "vang")) + [FadeOut(trang2, shift=UP * 0.3)], 0.5),
              (None, lambda: [hien(tieu3)] + hn(n3, m3, "AM", "AOM", mui_=["AOM>AM"]), 0.7),
              ("tia phân giác", lambda: toi(s, (h["gocAOC"], "vang"), (h["gocCOM"], "vang")), 0.4),
              ("còn góc a o xê", lambda: toi(s, (h["gocAOC"], "vang")) + hn(n3, m3, "AOC", mui_=["AOC>AOM"]), 0.6),
              ("vuông tại a", lambda: toi(s, (h["tgAOC"], "vang")) + hn(n3, m3, "DK", mui_=["DK>AOC"]), 0.6))
        len2 = ["DK>AOC", "AOC>AOM", "AOM>AM"]
        # 38
        doc_t(s, 38,
              (None, lambda: toi(s), 0.3),
              ("từ trên xuống", lambda: [LaggedStart(*[Indicate(n3[k][0], color=VANG_DE, scale_factor=1.05)
                                                        for k in th3], lag_ratio=0.15)], 1.6),
              ("từ dưới lên", lambda: [LaggedStart(*[ShowPassingFlash(
                  m3[x].copy().set_color(VANG_DE).set_stroke(width=5), time_width=0.6) for x in len2], lag_ratio=0.25)], 1.6))
        sd = VGroup(tieu3, *n3.values(), *m3.values())
        # ======== GIẢI
        # 39
        doc_t(s, 39,
              (None, lambda: toi(s) + [FadeOut(sd, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)], 0.9),
              ("theo câu bê", lambda: trang.them(dong(r"$BD = \dfrac{R^2}{AC} = R\sqrt3$ (câu b)")), 0.7),
              ("bê đê bằng", lambda: toi(s, (BD, "vang")), 0.35))
        # 40
        doc_t(s, 40,
              (None, lambda: toi(s) + trang.them(dong(r"$CD = AC + BD = \dfrac{4\sqrt3R}{3}$ (câu a)")), 0.7),
              ("xê đê bằng", lambda: toi(s, (CD, "vang")), 0.35))
        # 41
        doc_t(s, 41,
              (None, lambda: toi(s, hth) + trang.them(dong(r"$P_{ACDB} = AC + CD + DB + BA$")) + trang.them(dong(
                  r"Vậy $P_{ACDB} = \dfrac{(6+8\sqrt3)R}{3}$.", khung=True)), 0.8),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.4))
        gAOC = (h["gocAOC"], "vang")
        # 42
        doc_t(s, 42,
              (None, lambda: trang.lat() + trang.them(dong(
                  r"$\triangle AOC$ vuông tại $A$: $\tan\widehat{AOC} = \dfrac{AC}{OA} = \dfrac{\sqrt3}{3}$")), 0.8),
              ("tam giác a o xê", lambda: toi(s, (h["tgAOC"], "vang")), 0.4),
              ("tang góc a o xê", lambda: toi(s, gAOC), 0.35),
              ("a xê trên o a", lambda: toi(s, gAOC, AC, AO), 0.35),
              ("nên góc a o xê", lambda: toi(s, gAOC) + trang.them(dong(r"$\Rightarrow \widehat{AOC} = 30^\circ$")), 0.6))
        # 43
        doc_t(s, 43,
              (None, lambda: toi(s) + trang.them(dong(
                  r"$OC$ là tia phân giác của $\widehat{AOM} \Rightarrow \widehat{AOM} = 2\widehat{AOC} = 60^\circ$")), 0.8),
              ("o xê là", lambda: toi(s, gAOC, (h["gocCOM"], "vang")), 0.4),
              ("nên góc a o mờ", lambda: toi(s, (h["gocAOM"], "vang")), 0.4))
        # 44
        doc_t(s, 44,
              (None, lambda: toi(s) + trang.them(dong(
                  r"$OA = OM = R$, $\widehat{AOM} = 60^\circ \Rightarrow \triangle AOM$ đều $\Rightarrow AM = R$")), 0.8),
              ("tam giác a o mờ", lambda: toi(s, tAOM), 0.35),
              ("o a bằng", lambda: toi(s, AO, OM), 0.35),
              ("góc sáu mươi", lambda: toi(s, (h["gocAOM"], "vang")), 0.35),
              ("tam giác đều", lambda: toi(s, tAOM), 0.35),
              ("a mờ bằng rờ", lambda: toi(s, (AM, "vang")), 0.35))
        # 45
        doc_t(s, 45,
              (None, lambda: toi(s) + trang.them(dong(r"$\widehat{AMB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn)")), 0.8),
              ("góc a mờ bê", lambda: toi(s, h["gocAMB"], ve=[h["vuong_AMB"]]), 0.5),
              ("nửa đường tròn", lambda: toi(s, h["gocAMB"], AB), 0.35))
        # 46
        doc_t(s, 46,
              (None, lambda: toi(s) + trang.them(dong(r"$MB^2 = AB^2 - AM^2 = 3R^2 \Rightarrow MB = R\sqrt3$")), 0.8),
              ("tam giác a mờ bê", lambda: toi(s, tAMB), 0.35),
              ("mờ bê bình", lambda: toi(s, BM), 0.3),
              ("a bê bình", lambda: toi(s, BM, AB), 0.3),
              ("a mờ bình", lambda: toi(s, BM, AB, AM), 0.3),
              ("nên mờ bê", lambda: toi(s, (BM, "vang")), 0.35))
        # 47
        doc_t(s, 47,
              (None, lambda: toi(s, (h["tgAMB"], "vang")) + trang.them(dong(
                  r"Vậy $S_{AMB} = \dfrac12 AM\cdot MB = \dfrac{\sqrt3R^2}{2}$.", khung=True)), 0.8),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)
