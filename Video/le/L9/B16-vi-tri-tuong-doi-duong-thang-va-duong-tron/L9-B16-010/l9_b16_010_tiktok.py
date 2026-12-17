r"""L9-B16-010 — bản DỌC khung TikTok (như L9-B16-007). Đề: E ngoài (O; R), tiếp tuyến EA, EB, H = OE ∩ AB; đường kính AK,
EK cắt (O) tại C, OD ⊥ KC, tiếp tuyến tại K cắt OD tại F; OK² = OD·OF, A, B, F thẳng hàng; AB = R√3 → S(AEFK).
Mục lục (câu đọc → am-thanh\loi-doc.txt; kịch bản: kich-ban.md — NHÁP, Claude tự dựng theo lời thầy 2026-12-17):
  Canh1  đề + vẽ hình (OE = 2,5R)                                               01–04
  Canh2  câu a (trung trực; trung tuyến ứng cạnh huyền)                          05–12
  Canh3  câu b (△ODK ∽ △OKF; △OHA ∽ △OAE; △OHF ∽ △ODE c.g.c → HF ⊥ OE)          13–24
  Canh4  câu c (trượt về OE = 2R → thử làm → hướng làm → sơ đồ → giải)          25–39
Lệnh (trong thư mục này, R = ..\..\..\..\..\render.ps1):  R l9_b16_010_tiktok.py -ql -canh 1
"""
import sys
from pathlib import Path

_d = Path(__file__).absolute().parent
sys.path.insert(0, str(_d.parent / "L9-B16-001"))
sys.path.insert(0, str(_d.parent / "L9-B16-007"))
_p = _d
while not (_p / "thu-vien" / "manim").is_dir() and _p.parent != _p:
    _p = _p.parent
sys.path.insert(0, str(_p / "thu-vien" / "manim"))

from manim import *
from manim_ultils import *
from loi_doc import *
from bo_cuc_ngang import cau_hinh_ngang
from hinh_phang import *
from phong_cach_mau5 import hien, DAI6
from khung_tiktok import dung_khung_tiktok, vung_noi_dung, vung_giai, ten_xuong_day
from hinh_3d import vach_bang
from l9_b16_001_tiktok import doc_t, toi, dong, Trang, mui, VANG_DE, X0, X1, Y0, Y1, A_VUONG
from l9_b16_007_tiktok import (giao, chan, giao_tron, khoi_de, gach_duoi, dau_cau, pp, dung_trang, nut, khung_dk,
                               so_do_chuoi, tieu_so_do)

import l9_b16_001_tiktok as _b1
from khung_tiktok import RONG_TT, CAO_TT
cau_hinh_ngang(__file__)
config.frame_size = (1080, 1920) if _b1._cao_px >= 1080 else (270, 480)
config.frame_width, config.frame_height = RONG_TT, CAO_TT
_b1._MOC = None
MathTex.set_default(tex_template=tex_template)

VANG, NGOC = QUANG_MAU["vang"], QUANG_MAU["ngoc"]
_, _, YG0, YG1 = vung_giai()

# ---------------------------------------------------------------- hình (O trái, E phải; A trên, B dưới; K đối A)
R_ = 1.4
K_AB, K_C = 2.5, 2.0
TEN = "OEABHKCDFI"


def diem(pO, k=K_AB, r=R_):
    pO = np.asarray(pO, dtype=float)
    hx, hy = r / k, r * np.sqrt(1 - 1 / k ** 2)
    pE = pO + RIGHT * k * r
    pA, pB = pO + np.array([hx, hy, 0.0]), pO + np.array([hx, -hy, 0.0])
    pK = 2 * pO - pA
    pC = giao_tron(pE, pK, pO, r)
    pD = (pK + pC) / 2
    ok = pK - pO
    pF = giao(pO, pD - pO, pK, np.array([-ok[1], ok[0], 0.0]))
    return dict(O=pO, E=pE, A=pA, B=pB, H=pO + RIGHT * hx, K=pK, C=pC, D=pD, F=pF, I=(pO + pE) / 2)


_e25, _e2 = diem(ORIGIN, K_AB), diem(ORIGIN, K_C)
DUOI = max(R_, -_e25["F"][1], -_e2["F"][1])
O_X = X0 + 0.35 + R_
P_O = np.array([O_X, Y0 + 0.45 + DUOI, 0.0])
P_O2 = np.array([O_X, YG1 - 0.4 - K_AB * R_ / 2, 0.0])
Y_DAU = P_O2[1] - DUOI - 0.5


def hinh(pO=P_O, k=K_AB, r=R_, giai="ab"):
    P = diem(pO, k, r)
    h = {}
    for t in TEN:
        h[t] = Diem(t, P[t], UP)
    O, E, A, B, H, K, C, D, F, I = (h[t] for t in TEN)
    h["(O)"] = duong_tron(O, r)
    h["(I)"] = DashedVMobject(duong_tron(I, k * r / 2), num_dashes=90).set_z_index(h["(O)"].z_index)
    for t in ["EA", "EB", "OE", "AB", "OA", "OB", "AK", "EK", "OF", "OD", "OK", "KF", "OH", "IA", "IB", "IO", "IE",
              "DK", "EF", "BF", "AH", "HF", "DE", "AF", "KC"]:
        h[t] = doan(h[t[0]], h[t[1]])
    u = (P["F"] - P["K"]) / np.linalg.norm(P["F"] - P["K"])
    h["tt"] = Line(P["K"] - u * 0.35, P["F"] + u * 0.3, stroke_width=NET2, color=TRANG).set_z_index(h["EA"].z_index)
    h["HFdut"] = DashedVMobject(Line(P["H"], P["F"] + (P["F"] - P["H"]) * 0.12, stroke_width=NET2, color=VANG),
                                num_dashes=16).set_z_index(h["EA"].z_index + 0.1)
    h["vuong_A"] = goc_vuong(A, E, O, a=A_VUONG)
    h["vuong_B"] = goc_vuong(B, E, O, a=A_VUONG)
    h["vuong_H"] = goc_vuong(H, E, A, a=A_VUONG)
    h["vuong_D"] = goc_vuong(D, O, K, a=A_VUONG)
    h["vuong_K"] = goc_vuong(K, O, F, a=A_VUONG)
    h["vach_OAOB"] = VGroup(vach_bang(P["O"], P["A"], OUT, 1), vach_bang(P["O"], P["B"], OUT, 1))
    h["vach_EAEB"] = VGroup(vach_bang(P["E"], P["A"], OUT, 2), vach_bang(P["E"], P["B"], OUT, 2))
    h["vach_I"] = VGroup(vach_bang(P["O"], P["I"], OUT, 3), vach_bang(P["I"], P["E"], OUT, 3))
    h["vach_H"] = VGroup(vach_bang(P["H"], P["A"], OUT, 1), vach_bang(P["H"], P["B"], OUT, 1))
    # góc
    h["gO1"] = GocSang(D, O, K, r=0.45)
    h["gODK"] = GocSang(O, D, K)
    h["gOKF"] = GocSang(O, K, F)
    h["gO2"] = GocSang(A, O, E, r=0.4)
    h["gOHA"] = GocSang(O, H, A)
    h["gOAE"] = GocSang(O, A, E)
    h["gO3"] = GocSang(E, O, F, r=0.5)
    h["gOHF"] = GocSang(O, H, F)
    h["gODE"] = GocSang(O, D, E)
    h["gA"] = GocSang(K, A, F, r=0.6)
    h["gAKF"] = GocSang(A, K, F)
    h["gAHO"] = GocSang(A, H, O)
    # tam giác / tứ giác
    h["tgOAE"] = HinhSang(O, A, E, canh=[h["OA"], h["EA"], h["OE"]], to=0.42)
    h["tgOBE"] = HinhSang(O, B, E, canh=[h["OB"], h["EB"], h["OE"]], to=0.42)
    h["tgOHA"] = HinhSang(O, H, A, canh=[h["OH"], h["AH"], h["OA"]], to=0.42)
    h["tgAKF"] = HinhSang(A, K, F, canh=[h["AK"], h["KF"], h["AF"]], to=0.35)
    h["tgAHO"] = HinhSang(A, H, O, canh=[h["AH"], h["OH"], h["OA"]], to=0.42)
    h["tgAEFK"] = HinhSang(A, E, F, K, canh=[h["EA"], h["EF"], h["KF"], h["AK"]], to=0.3)
    h["to_AEFK"] = Polygon(P["A"], P["E"], P["F"], P["K"], stroke_width=0, fill_color=NGOC,
                           fill_opacity=0.36).set_z_index(-2)
    if giai == "ab":
        net_ = ["(O)", "(I)", "EA", "EB", "OE", "AB", "AK", "EK", "OF", "tt", "IA", "IB", "vuong_A", "vuong_B",
                "vuong_H", "vuong_D", "vuong_K", "vach_OAOB", "vach_EAEB", "vach_I", "HFdut"]
        ds = TEN
    else:
        net_ = ["(O)", "EA", "EB", "OE", "AB", "BF", "AK", "EF", "tt", "vuong_A", "vuong_B", "vuong_H", "vuong_K",
                "vach_H"]
        ds = "OEABHKF"
    h["_net_nhan"] = [h[x] for x in net_]
    h["_diem_nhan"] = [h[t] for t in ds]
    h["_bao_cao_nhan"] = dat_nhan_toi_uu(h["_diem_nhan"], h["_net_nhan"], khe=0.1)
    return h


Y_HINH_TREN = P_O[1] + R_ + 0.4
VE1 = ["(O)", "O", "E", "EA", "OA", "vuong_A", "A", "EB", "OB", "vuong_B", "B", "OE", "AB", "H"]
CAU_B = ["AK", "K", "EK", "C", "OF", "D", "vuong_D", "tt", "vuong_K", "F"]
VE1_DU = VE1 + CAU_B


def khoi_chu():
    return khoi_de(
        [r" Điểm $E$ nằm ngoài đường tròn $(O; R)$, từ $E$ vẽ hai tiếp tuyến $EA$, $EB$ đến $(O)$ ($A$, $B$ là các tiếp"
         r" điểm), đường thẳng $OE$ cắt đường thẳng $AB$ tại $H$."],
        [("a)", r"Chứng minh: $EO\perp AB$ và 4 điểm $E, A, O, B$ cùng thuộc một đường tròn."),
         ("b)", r"Vẽ đường kính $AK$; đường thẳng $EK$ cắt $(O)$ tại điểm thứ hai là $C$. Kẻ $OD$ vuông góc với $KC$ tại $D$,"
                r" tiếp tuyến với $(O)$ tại $K$ cắt đường thẳng $OD$ tại $F$. Chứng minh: $OK^2 = OD\cdot OF$ và ba điểm"
                r" $A, B, F$ thẳng hàng."),
         ("c)", r"Cho $AB = R\sqrt3$. Tính diện tích tứ giác $AEFK$ theo $R$.")],
        Y_HINH_TREN + 0.3)


DAU_A = (r"\textbf{a)}", r" Chứng minh $EO\perp AB$ và $E, A, O, B$ cùng thuộc một đường tròn.")
DAU_B = (r"\textbf{b)}", r" Chứng minh $OK^2 = OD\cdot OF$ và ba điểm $A, B, F$ thẳng hàng.")
DAU_C = (r"\textbf{c)}", r" Cho $AB = R\sqrt3$. Tính diện tích tứ giác $AEFK$ theo $R$.")


def dong_a2():
    return [pp(r" tạo hai tam giác vuông chung cạnh huyền $OE$; $I$ là trung điểm của $OE$."),
            dong(r"$\triangle OAE$ vuông tại $A$: $AI$ là trung tuyến ứng với cạnh huyền $\Rightarrow AI = IO = IE$ \hfill (1)"),
            dong(r"Tương tự, $\triangle OBE$ vuông tại $B$ $\Rightarrow BI = IO = IE$ \hfill (2)"),
            dong(r"Từ (1), (2) $\Rightarrow IA = IB = IO = IE$"),
            dong(r"Vậy $E, A, O, B$ cùng thuộc đường tròn tâm $I$, bán kính $\dfrac12 OE$.", khung=True)]


def dong_b_cuoi():
    return [dong(r"$\Rightarrow \widehat{OHF} = \widehat{ODE} = 90^\circ \Rightarrow HF\perp OE$"),
            dong(r"Mà $AB\perp OE$ tại $H$ $\Rightarrow$ đường thẳng $HF$ trùng đường thẳng $AB$"),
            dong(r"Vậy $A, B, F$ thẳng hàng.", khung=True)]


# ================================================================ CẢNH 1 — Đề + vẽ hình (01–04)
class Canh1(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        de, ca, cb, cc = khoi_chu()
        h = hinh()
        O, E, A, B, H, K, C, D, F, I = (h[t] for t in TEN)
        tron, EA, EB, OE, AB, OA, OB, AK, EK, OF, tt = (h[k] for k in
                                                       ["(O)", "EA", "EB", "OE", "AB", "OA", "OB", "AK", "EK", "OF", "tt"])
        # 01 "Đề bài như sau. Điểm e nằm ngoài đường tròn tâm o, bán kính rờ. Từ e vẽ hai tiếp tuyến e a, e bê đến đường tròn o, với a, bê là các tiếp điểm. Đường thẳng o e cắt đường thẳng a bê tại hát."
        doc_t(s, 1,
              (None, [hien(VGroup(de[0], de[1]))], 1.0),
              ("điểm e", lambda: toi(s, E, ra=[E]), 0.4),
              ("tâm o", lambda: toi(s, O, ra=[O]), 0.4),
              ("bán kính rờ", lambda: toi(s, tron, ve=[tron]), 0.9),
              ("tiếp tuyến e a", lambda: toi(s, EA, ve=[EA], ra=[A]), 0.6),
              ("e bê", lambda: toi(s, EB, ve=[EB], ra=[B]), 0.6),
              ("tiếp điểm", lambda: toi(s, OA, OB, ve=[OA, OB, h["vuong_A"], h["vuong_B"]]), 0.7),
              ("đường thẳng o e", lambda: toi(s, OE, ve=[OE]), 0.6),
              ("đường thẳng a bê", lambda: toi(s, OE, AB, ve=[AB]), 0.6),
              ("tại hát", lambda: toi(s, H, ra=[H]), 0.4),
              (None, lambda: toi(s), 0.3))
        # 02 "Câu a, chứng minh e o vuông góc với a bê, và bốn điểm e, a, o, bê cùng thuộc một đường tròn."
        doc_t(s, 2,
              (None, [hien(ca)], 0.8),
              ("e o vuông góc", lambda: toi(s, (OE, "vang"), AB), 0.4),
              ("bốn điểm", lambda: toi(s, E, A, O, B), 0.5),
              (None, lambda: toi(s), 0.3))
        # 03 "Câu bê, vẽ đường kính a ca, đường thẳng e ca cắt đường tròn o tại điểm thứ hai là xê. Kẻ o đê vuông góc với ca xê tại đê, tiếp tuyến với đường tròn o tại ca cắt đường thẳng o đê tại ép. Chứng minh o ca bình phương bằng o đê nhân o ép, và ba điểm a, bê, ép thẳng hàng."
        doc_t(s, 3,
              (None, [hien(cb)], 0.8),
              ("đường kính a ca", lambda: toi(s, AK, ve=[AK], ra=[K]), 0.6),
              ("đường thẳng e ca", lambda: toi(s, EK, ve=[EK]), 0.6),
              ("là xê", lambda: toi(s, C, ra=[C]), 0.4),
              ("kẻ o đê", lambda: toi(s, h["OD"], ve=[h["OD"], h["vuong_D"]], ra=[D]), 0.6),
              ("tiếp tuyến với", lambda: toi(s, tt, ve=[tt, h["vuong_K"]]), 0.6),
              ("tại ép", lambda: toi(s, OF, F, ve=[OF], ra=[F]), 0.6),
              ("o ca bình phương", lambda: toi(s, (h["OK"], "vang")), 0.35),
              ("o đê nhân o ép", lambda: toi(s, (h["OK"], "vang"), (OF, "ngoc")), 0.35),
              ("ba điểm", lambda: toi(s, A, B, F), 0.5),
              (None, lambda: toi(s), 0.3))
        # 04 "Câu xê, cho a bê bằng rờ căn ba. Tính diện tích tứ giác a e ép ca theo rờ."
        doc_t(s, 4,
              (None, [hien(cc)], 0.8),
              ("a bê bằng", lambda: toi(s, (AB, "vang")), 0.4),
              ("tứ giác a e ép ca", lambda: toi(s, (h["tgAEFK"], "ngoc")), 0.6),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 2 — Câu a (05–12)
class Canh2(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        chu1 = khoi_chu()
        h1 = hinh()
        s.add(chu1, *[h1[k] for k in VE1_DU])
        h = hinh(P_O2)
        DICH = P_O2 - P_O
        O, E, A, B, H, I = (h[t] for t in "OEABHI")
        EA, EB, OE, AB, OA, OB, IA, IB, IO, IE = (h[k] for k in ["EA", "EB", "OE", "AB", "OA", "OB", "IA", "IB", "IO", "IE"])
        dau = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau)
        trang = Trang(gach.get_y() - 0.18, YG0)
        a2 = dong_a2()

        def doi_canh():
            return [FadeOut(chu1, shift=UP * 0.3), *[FadeOut(h1[k]) for k in CAU_B],
                    *[h1[k].animate.shift(DICH) for k in VE1], ten_xuong_day(khung)]

        def thay_hinh():
            s.remove(*[h1[k] for k in VE1_DU])
            s.add(*[h[k] for k in VE1])
            return [hien(dau), Create(gach)]

        tA, tB = (h["tgOAE"], "vang"), (h["tgOBE"], "ngoc")
        # 05 "Câu a. Ý thứ nhất, để chứng minh e o vuông góc với a bê, ta chứng minh e o là đường trung trực của a bê."
        doc_t(s, 5,
              (None, doi_canh, 1.0),
              (None, thay_hinh, 0.7),
              ("e o vuông góc", lambda: toi(s, OE, AB), 0.4),
              ("đường trung trực", lambda: toi(s, (OE, "vang"), AB) + trang.them(
                  pp(r" chứng minh $EO$ là \textbf{đường trung trực} của $AB$.")), 0.8),
              (None, lambda: toi(s), 0.3))
        # 06 "Ta có o a bằng o bê, cùng bằng bán kính, và e a bằng e bê, tính chất hai tiếp tuyến cắt nhau."
        doc_t(s, 6,
              (None, lambda: trang.them(dong(r"$OA = OB$ (bán kính), $EA = EB$ (tính chất hai tiếp tuyến cắt nhau)")), 0.8),
              ("o a bằng", lambda: toi(s, OA), 0.35),
              ("o bê", lambda: toi(s, OA, OB, ve=[h["vach_OAOB"]]), 0.4),
              ("e a bằng", lambda: toi(s, OA, OB, (EA, "vang")), 0.35),
              ("e bê", lambda: toi(s, OA, OB, (EA, "vang"), (EB, "vang"), ve=[h["vach_EAEB"]]), 0.4))
        # 07 "Suy ra e o là đường trung trực của a bê, nên e o vuông góc với a bê tại hát."
        doc_t(s, 7,
              (None, lambda: toi(s, (OE, "vang")) + trang.them(dong(r"$\Rightarrow EO$ là đường trung trực của $AB$")), 0.7),
              ("nên e o", lambda: toi(s, (OE, "vang"), AB, ve=[h["vuong_H"]]) + trang.them(
                  dong(r"$\Rightarrow EO\perp AB$ tại $H$.", khung=True)), 0.8),
              (None, lambda: toi(s), 0.4))
        # 08 "Ý thứ hai, ta tạo hai tam giác vuông có chung cạnh huyền. Đó là tam giác o a e và tam giác o bê e, cạnh huyền chung là o e. Gọi i là trung điểm của o e."
        doc_t(s, 8,
              (None, lambda: [FadeOut(h["vach_OAOB"]), FadeOut(h["vach_EAEB"])] + trang.lat() + trang.them(a2[0]), 0.9),
              ("tam giác o a e", lambda: toi(s, tA), 0.5),
              ("tam giác o bê e", lambda: toi(s, tA, tB), 0.5),
              ("chung là o e", lambda: toi(s, (OE, "vang")), 0.4),
              ("gọi i", lambda: toi(s, I, ra=[I], ve=[h["vach_I"]]), 0.6))
        # 09 "Tam giác o a e vuông tại a, nên a i là đường trung tuyến ứng với cạnh huyền, a i bằng i o bằng i e."
        doc_t(s, 9,
              (None, lambda: toi(s, tA) + trang.them(a2[1]), 0.8),
              ("a i là", lambda: toi(s, tA, (IA, "vang"), ve=[IA]), 0.6),
              ("a i bằng", lambda: toi(s, IA), 0.3),
              ("i o bằng", lambda: toi(s, IA, IO), 0.3),
              ("i e", lambda: toi(s, IA, IO, IE), 0.3))
        # 10 "Tương tự, tam giác o bê e vuông tại bê, nên bê i bằng i o bằng i e."
        doc_t(s, 10,
              (None, lambda: toi(s, tB) + trang.them(a2[2]), 0.8),
              ("bê i bằng", lambda: toi(s, IB, ve=[IB]), 0.5),
              ("i o bằng", lambda: toi(s, IB, IO), 0.3),
              ("i e", lambda: toi(s, IB, IO, IE), 0.3))
        # 11 "Suy ra i a bằng i bê bằng i o bằng i e."
        doc_t(s, 11,
              (None, lambda: toi(s) + trang.them(a2[3]), 0.7),
              ("i a bằng", lambda: toi(s, IA), 0.3),
              ("i bê bằng", lambda: toi(s, IA, IB), 0.3),
              ("i o bằng", lambda: toi(s, IA, IB, IO), 0.3),
              ("i e", lambda: toi(s, IA, IB, IO, IE), 0.3))
        # 12 "Vậy bốn điểm e, a, o, bê cùng thuộc đường tròn tâm i, bán kính một phần hai o e."
        doc_t(s, 12,
              (None, lambda: toi(s) + trang.them(a2[4]), 0.8),
              ("bốn điểm", lambda: toi(s, E, A, O, B), 0.4),
              ("đường tròn tâm i", lambda: toi(s, I, h["(I)"], ve=[h["(I)"]]), 1.0),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 3 — Câu b (13–24)
VIS_A = VE1 + ["vuong_H", "(I)", "IA", "IB", "I", "vach_I"]


class Canh3(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2)
        O, E, A, B, H, K, C, D, F = (h[t] for t in "OEABHKCDF")
        OK, OD, OF, OH, OE, OA, AB, HF, AK, EK, tt = (h[k] for k in
            ["OK", "OD", "OF", "OH", "OE", "OA", "AB", "HF", "AK", "EK", "tt"])
        s.add(*[h[k] for k in VIS_A])
        dau_a = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau_a)
        cu = dung_trang(dong_a2(), gach.get_y() - 0.18)
        s.add(dau_a, gach, *cu.dong)
        dau = dau_cau(Y_DAU, *DAU_B)
        gach_b = gach_duoi(dau)
        trang = Trang(gach_b.get_y() - 0.18, YG0)
        c3 = dong_b_cuoi()
        V = lambda k: (h[k], "vang")
        N = lambda k: (h[k], "ngoc")

        def mo_cau_b():
            return [FadeOut(VGroup(dau_a, *cu.dong), shift=UP * 0.2), Transform(gach, gach_b),
                    *[FadeOut(h[k]) for k in ["(I)", "IA", "IB", "I", "vach_I"]]]

        def ve_hinh_b():
            return [Create(AK), FadeIn(K, scale=0.5), Create(EK), FadeIn(C, scale=0.5), Create(OF),
                    FadeIn(D, scale=0.5), Create(h["vuong_D"]), Create(tt), Create(h["vuong_K"]), FadeIn(F, scale=0.5)]

        d1 = dong(r"$\Rightarrow \dfrac{OD}{OK} = \dfrac{OK}{OF} \Rightarrow OK^2 = OD\cdot OF$.", khung=True)
        # 13 "Câu bê. Ý thứ nhất, xét tam giác o đê ca và tam giác o ca ép, có góc o chung, và góc o đê ca bằng góc o ca ép bằng chín mươi độ."
        doc_t(s, 13,
              (None, mo_cau_b, 0.8),
              (None, lambda: [hien(dau)] + ve_hinh_b(), 1.2),
              ("xét tam giác", lambda: trang.them(dong(r"Xét $\triangle ODK$ và $\triangle OKF$ có:")), 0.6),
              ("góc o chung", lambda: toi(s, V("gO1")) + trang.them(dong(r"$\widehat{O}$ chung", mau={0: VANG})), 0.6),
              ("góc o đê ca", lambda: toi(s, V("gO1"), N("gODK")) + trang.them(dong(
                  r"$\widehat{ODK} = \widehat{OKF} = 90^\circ$", r" ($OD\perp KC$, $KF$ là tiếp tuyến)", mau={0: NGOC})), 0.6),
              ("góc o ca ép", lambda: toi(s, V("gO1"), N("gODK"), N("gOKF")), 0.4))
        # 14 "Suy ra hai tam giác đồng dạng, nên o đê trên o ca bằng o ca trên o ép, hay o ca bình phương bằng o đê nhân o ép."
        doc_t(s, 14,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow \triangle ODK \backsim \triangle OKF$ (g.g)")), 0.7),
              ("o đê trên o ca", lambda: toi(s, OD, OK) + trang.them(d1), 0.7),
              ("o ca trên o ép", lambda: toi(s, OK, OF), 0.3),
              ("hay o ca", lambda: toi(s, (OK, "vang")), 0.3),
              ("o đê nhân o ép", lambda: toi(s, (OK, "vang"), (OF, "ngoc")), 0.3),
              (None, lambda: toi(s), 0.4))
        # 15 "Ý thứ hai, để chứng minh ba điểm a, bê, ép thẳng hàng, ta chứng minh hát ép vuông góc với o e. Khi đó hát ép và a bê cùng vuông góc với o e tại hát, nên trùng nhau."
        doc_t(s, 15,
              (None, lambda: trang.lat() + trang.them(pp(
                  r" chứng minh $HF\perp OE$; khi đó $HF$ và $AB$ cùng vuông góc với $OE$ tại $H$ nên trùng nhau.")), 0.9),
              ("ba điểm", lambda: toi(s, A, B, F), 0.4),
              ("hát ép vuông góc", lambda: toi(s, (HF, "vang"), OE), 0.5),
              ("hát ép và a bê", lambda: toi(s, (HF, "vang"), (AB, "ngoc"), OE), 0.5),
              (None, lambda: toi(s), 0.3))
        d2 = dong(r"$\Rightarrow \triangle OHA \backsim \triangle OAE$ (g.g) $\Rightarrow OA^2 = OH\cdot OE$")
        # 16 "Xét tam giác o hát a và tam giác o a e, có góc o chung, và góc o hát a bằng góc o a e bằng chín mươi độ."
        doc_t(s, 16,
              (None, lambda: trang.them(dong(r"Xét $\triangle OHA$ và $\triangle OAE$ có:")), 0.7),
              ("góc o chung", lambda: toi(s, V("gO2")) + trang.them(dong(r"$\widehat{O}$ chung", mau={0: VANG})), 0.6),
              ("góc o hát a", lambda: toi(s, V("gO2"), N("gOHA")) + trang.them(dong(
                  r"$\widehat{OHA} = \widehat{OAE} = 90^\circ$", mau={0: NGOC})), 0.6),
              ("góc o a e", lambda: toi(s, V("gO2"), N("gOHA"), N("gOAE")), 0.4))
        # 17 "Suy ra hai tam giác đồng dạng, nên o a bình phương bằng o hát nhân o e."
        doc_t(s, 17,
              (None, lambda: toi(s) + trang.them(d2), 0.7),
              ("o a bình phương", lambda: toi(s, (OA, "vang")), 0.3),
              ("o hát nhân o e", lambda: toi(s, (OA, "vang"), (OE, "ngoc")), 0.3),
              (None, lambda: toi(s), 0.3))
        d3 = dong(r"Mà $OA = OK$ $\Rightarrow OH\cdot OE = OD\cdot OF \Rightarrow \dfrac{OH}{OF} = \dfrac{OD}{OE}$")
        # 18 "Mà o a bằng o ca, nên o hát nhân o e bằng o đê nhân o ép, hay o hát trên o ép bằng o đê trên o e."
        doc_t(s, 18,
              (None, lambda: trang.lat(giu=[d2]) + trang.them(d3), 0.8),
              ("o a bằng o ca", lambda: toi(s, OA, OK), 0.35),
              ("o hát trên o ép", lambda: toi(s, (OH, "vang"), (OF, "vang")), 0.35),
              ("o đê trên o e", lambda: toi(s, (OH, "vang"), (OF, "vang"), (OD, "ngoc"), (OE, "ngoc")), 0.35),
              (None, lambda: toi(s), 0.3))
        # 19 "Xét tam giác o hát ép và tam giác o đê e, có góc o chung, và o hát trên o ép bằng o đê trên o e."
        doc_t(s, 19,
              (None, lambda: toi(s, ve=[h["DE"]]) + trang.them(dong(r"Xét $\triangle OHF$ và $\triangle ODE$ có:")), 0.7),
              ("góc o chung", lambda: toi(s, V("gO3")) + trang.them(dong(r"$\widehat{O}$ chung", mau={0: VANG})), 0.6),
              ("o hát trên o ép", lambda: toi(s, V("gO3"), (OH, "vang"), (OF, "vang")) + trang.them(dong(
                  r"$\dfrac{OH}{OF} = \dfrac{OD}{OE}$ (chứng minh trên)")), 0.6),
              ("o đê trên o e", lambda: toi(s, V("gO3"), (OH, "vang"), (OF, "vang"), (OD, "ngoc"), (OE, "ngoc")), 0.35))
        # 20 "Suy ra hai tam giác đồng dạng, theo trường hợp cạnh, góc, cạnh."
        doc_t(s, 20,
              (None, lambda: toi(s, V("gO3")) + trang.them(dong(r"$\Rightarrow \triangle OHF \backsim \triangle ODE$ (c.g.c)")), 0.7))
        # 21 "Nên góc o hát ép bằng góc o đê e, bằng chín mươi độ. Vậy hát ép vuông góc với o e."
        doc_t(s, 21,
              (None, lambda: trang.lat() + trang.them(c3[0]), 0.8),
              ("góc o hát ép", lambda: toi(s, N("gOHF"), ve=[h["HFdut"]]), 0.6),
              ("góc o đê e", lambda: toi(s, N("gOHF"), N("gODE")), 0.4),
              ("vậy hát ép", lambda: toi(s, (HF, "vang"), OE), 0.4))
        # 22 "Mà a bê cũng vuông góc với o e tại hát. Qua điểm hát chỉ có một đường thẳng vuông góc với o e."
        doc_t(s, 22,
              (None, lambda: toi(s, (AB, "ngoc"), OE) + trang.them(c3[1]), 0.8),
              ("qua điểm hát", lambda: toi(s, H, (AB, "ngoc"), (HF, "vang")), 0.4))
        # 23 "Do đó đường thẳng hát ép trùng với đường thẳng a bê."
        doc_t(s, 23,
              ("trùng", lambda: toi(s, (h["AF"], "vang")), 0.6))
        # 24 "Vậy ba điểm a, bê, ép thẳng hàng."
        doc_t(s, 24,
              (None, lambda: toi(s, A, B, F, (h["AF"], "vang")) + trang.them(c3[2]), 0.8),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        nghi_canh(s)


# ================================================================ CẢNH 4 — Câu c (25–39)
VIS_B = VE1 + ["vuong_H", "DE", "HFdut"] + CAU_B
GIU_C = ["(O)", "O", "E", "A", "B", "H", "K", "F", "EA", "EB", "OE", "AB", "OA", "OB", "AK", "tt", "vuong_A",
         "vuong_B", "vuong_H", "vuong_K"]


class Canh4(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h1 = hinh(P_O2)
        s.add(*[h1[k] for k in VIS_B])
        h = hinh(P_O2, K_C, giai="c")
        O, E, A, B, H, K, F = (h[t] for t in "OEABHKF")
        EA, OE, AB, OA, OH, AH, AK, KF, EF, BF, AF = (h[k] for k in
            ["EA", "OE", "AB", "OA", "OH", "AH", "AK", "KF", "EF", "BF", "AF"])
        to = h["to_AEFK"]
        dau_b = dau_cau(Y_DAU, *DAU_B)
        gach = gach_duoi(dau_b)
        cu = dung_trang(dong_b_cuoi(), gach.get_y() - 0.18)
        s.add(dau_b, gach, *cu.dong)
        dau = dau_cau(Y_DAU, *DAU_C)
        gach_c = gach_duoi(dau)
        trang = Trang(gach_c.get_y() - 0.18, YG0)
        tOHA, tOAE = (h["tgOHA"], "vang"), (h["tgOAE"], "vang")
        tAEFK = (h["tgAEFK"], "ngoc")

        def mo_cau_c():
            return [FadeOut(VGroup(dau_b, *cu.dong), shift=UP * 0.2), Transform(gach, gach_c),
                    *[FadeOut(h1[k]) for k in ["EK", "C", "OF", "D", "vuong_D", "DE", "HFdut"]]]

        def truot():
            return [Transform(h1[k], h[k]) for k in GIU_C]

        def sau_truot():
            s.remove(*[h1[k] for k in GIU_C])
            s.add(*[h[k] for k in GIU_C])
            return toi(s, (AB, "vang"), ve=[BF])

        # 25 "Câu xê. Với a bê bằng rờ căn ba, ta vẽ lại hình cho đúng số đo, rồi tô tứ giác a e ép ca."
        doc_t(s, 25,
              (None, mo_cau_c, 0.9),
              (None, lambda: [hien(dau)], 0.8),
              ("vẽ lại hình", truot, 1.4),
              (None, sau_truot, 0.5),
              ("tô tứ giác", lambda: toi(s, EF, ve=[EF]) + [FadeIn(to)], 0.7),
              (None, lambda: toi(s), 0.3))
        thu = dong(r"\textbf{Thử làm trước khi xem sơ đồ nhé!}", nhan=True)
        thu.align_to([X0, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.25, 0], UP)
        huong = dong(r"\textbf{Hướng làm:}", nhan=True)
        y1 = dong(r"$EA\parallel FK$ (cùng $\perp AK$) $\Rightarrow AEFK$ là ", r"hình thang vuông", r", đường cao $AK = 2R$;"
                  r" cần hai đáy $EA$, $FK$.", mau={1: VANG})
        hop = VGroup(huong, y1).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        hop.align_to([X0 + 0.06, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.37, 0], UP)
        khung_h = SurroundingRectangle(hop, color=NGOC, buff=0.12, stroke_width=2.4, corner_radius=0.06)
        # 26 "Thử làm trước khi xem sơ đồ nhé."
        doc_t(s, 26,
              (None, lambda: [hien(thu)], 0.8),
              (None, lambda: [Indicate(thu, color=VANG_DE, scale_factor=1.05)], 0.8))
        # 27 "Tứ giác a e ép ca có e a và ép ca cùng vuông góc với a ca, nên là hình thang vuông, đường cao a ca bằng hai rờ. Ta cần hai đáy e a và ép ca."
        doc_t(s, 27,
              (None, lambda: [FadeOut(thu, shift=UP * 0.2), Create(khung_h), hien(huong)], 0.7),
              ("e a và ép ca", lambda: toi(s, (EA, "vang"), (KF, "vang")), 0.4),
              ("vuông góc với a ca", lambda: toi(s, (EA, "vang"), (KF, "vang"), AK) + [hien(y1)], 0.7),
              ("hình thang vuông", lambda: toi(s, tAEFK), 0.4),
              ("đường cao a ca", lambda: toi(s, (AK, "ngoc")), 0.35),
              ("hai đáy", lambda: toi(s, (EA, "vang"), (KF, "vang")), 0.35),
              (None, lambda: toi(s), 0.3))
        nEF = lambda: nut((r"EA^2", r"= OE^2 - OA^2"), (r"FK", r"= \dfrac{OH\cdot AK}{AH}"),
                          ly=r"Pi-ta-go; $\triangle AKF \backsim \triangle AHO$")
        # ======== SƠ ĐỒ trang 1 (thầy 2026-12-16: mỗi nhánh/tầng nhiều thì tách trang, chữ nút ~30)
        t1 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ}", r" — trang 1: diện tích hình thang $AEFK$")
        n1 = [nut((r"S_{AEFK}", r"= \dfrac12(EA + FK)\cdot AK"), ly=r"hình thang vuông, $AK = 2R$"), nEF()]
        m1 = so_do_chuoi(n1, t1.get_bottom()[1] - 0.25, YG0 + 0.05)
        # ======== SƠ ĐỒ trang 2
        t2 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ}", r" — trang 2: tìm $OE$, $OH$, $AH$")
        n2 = [nEF(),
              nut((r"OE", r"= \dfrac{OA^2}{OH}"), ly=r"$\triangle OHA \backsim \triangle OAE$ (câu b)"),
              nut((r"AH = \dfrac{R\sqrt3}{2}", r",\ \ OH"), ly=r"$H$ trung điểm $AB$; Pi-ta-go trong $\triangle OHA$"),
              khung_dk(r"AB = R\sqrt3,\ \ OA = R,\ \ AK = 2R")]
        m2 = so_do_chuoi(n2, t2.get_bottom()[1] - 0.25, YG0 + 0.05)

        def hn(ns, ms, *ks, mui_=()):
            return [hien(ns[k]) for k in ks] + [GrowArrow(ms[x]) for x in mui_]

        # 28 "Diện tích hình thang vuông bằng một phần hai, tổng hai đáy e a và ép ca, nhân với đường cao a ca."
        doc_t(s, 28,
              (None, lambda: toi(s) + [FadeOut(VGroup(dau, gach, hop, khung_h), shift=UP * 0.2)], 0.8),
              (None, lambda: [hien(t1)] + hn(n1, m1, 0), 0.7),
              ("hai đáy", lambda: toi(s, (EA, "vang"), (KF, "vang")), 0.4),
              ("đường cao a ca", lambda: toi(s, (AK, "ngoc")), 0.35))
        # 29 "Đáy e a tính bằng định lí Pi-ta-go, khi biết o e. Đáy ép ca tính nhờ hai tam giác đồng dạng a ca ép và a hát o."
        doc_t(s, 29,
              (None, lambda: toi(s, tOAE) + hn(n1, m1, 1, mui_=[0]), 0.7),
              ("đáy ép ca", lambda: toi(s, (h["tgAKF"], "vang"), (h["tgAHO"], "ngoc")), 0.6))
        sd1 = VGroup(t1, *n1, *m1)
        # 30 "O e tính từ tam giác o hát a đồng dạng với tam giác o a e ở câu bê, khi biết o hát."
        doc_t(s, 30,
              (None, lambda: toi(s) + [FadeOut(sd1, shift=UP * 0.2), hien(t2)] + hn(n2, m2, 0), 0.7),
              ("tam giác o hát a", lambda: toi(s, (OE, "vang")) + hn(n2, m2, 1, mui_=[0]), 0.6),
              ("khi biết o hát", lambda: toi(s, (OH, "vang")), 0.35))
        # 31 "Còn o hát và a hát có ngay, vì hát là trung điểm của a bê."
        doc_t(s, 31,
              (None, lambda: toi(s, tOHA) + hn(n2, m2, 2, mui_=[1]), 0.7),
              ("trung điểm", lambda: toi(s, H, ve=[h["vach_H"]]) + hn(n2, m2, 3, mui_=[2]), 0.6),
              (None, lambda: toi(s), 0.3))
        sd = VGroup(t2, *n2, *m2)
        d_ah = dong(r"$H$ là trung điểm $AB$ $\Rightarrow AH = \dfrac{R\sqrt3}{2}$")
        # 32 "Bây giờ ta trình bày từ dưới lên. Hát là trung điểm của a bê, nên a hát bằng rờ căn ba trên hai."
        doc_t(s, 32,
              (None, lambda: [FadeOut(sd, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)], 0.9),
              ("hát là trung điểm", lambda: toi(s, (AH, "vang")) + trang.them(d_ah), 0.7))
        # 33 "Theo định lí Pi-ta-go trong tam giác o hát a, o hát bình phương bằng o a bình phương trừ a hát bình phương, bằng rờ bình phương trên bốn, nên o hát bằng rờ trên hai."
        doc_t(s, 33,
              (None, lambda: toi(s, tOHA) + trang.them(dong(
                  r"$OH^2 = OA^2 - AH^2 = \dfrac{R^2}{4} \Rightarrow OH = \dfrac R2$")), 0.8),
              ("nên o hát", lambda: toi(s, (OH, "vang")), 0.35))
        # 34 "Từ câu bê, o a bình phương bằng o hát nhân o e, nên o e bằng hai rờ. Suy ra e a bình phương bằng o e bình phương trừ o a bình phương, bằng ba rờ bình phương, e a bằng rờ căn ba."
        d_ea = dong(r"$EA^2 = OE^2 - OA^2 = 3R^2 \Rightarrow EA = R\sqrt3$")
        doc_t(s, 34,
              (None, lambda: toi(s, (OE, "vang")) + trang.them(dong(
                  r"$OA^2 = OH\cdot OE$ (câu b) $\Rightarrow OE = 2R$")), 0.8),
              ("suy ra e a", lambda: toi(s, tOAE) + trang.them(d_ea), 0.7),
              ("e a bằng", lambda: toi(s, (EA, "vang")), 0.35))
        g = lambda k: (h[k], "vang")
        # 35 "Xét tam giác a ca ép và tam giác a hát o, có góc a chung, và góc a ca ép bằng góc a hát o bằng chín mươi độ."
        doc_t(s, 35,
              (None, lambda: toi(s) + trang.lat(giu=[d_ea]) + trang.them(dong(r"Xét $\triangle AKF$ và $\triangle AHO$ có:")), 0.8),
              ("góc a chung", lambda: toi(s, g("gA")) + trang.them(dong(r"$\widehat{A}$ chung", mau={0: VANG})), 0.6),
              ("góc a ca ép", lambda: toi(s, g("gA"), (h["gAKF"], "ngoc")) + trang.them(dong(
                  r"$\widehat{AKF} = \widehat{AHO} = 90^\circ$", mau={0: NGOC})), 0.6),
              ("góc a hát o", lambda: toi(s, g("gA"), (h["gAKF"], "ngoc"), (h["gAHO"], "ngoc")), 0.4))
        # 36 "Suy ra hai tam giác đồng dạng, nên ca ép trên hát o bằng a ca trên a hát."
        doc_t(s, 36,
              (None, lambda: toi(s) + trang.them(dong(
                  r"$\Rightarrow \triangle AKF \backsim \triangle AHO$ (g.g) $\Rightarrow \dfrac{KF}{HO} = \dfrac{AK}{AH}$")), 0.8),
              ("ca ép trên", lambda: toi(s, (KF, "vang"), (OH, "vang")), 0.35),
              ("a ca trên a hát", lambda: toi(s, (KF, "vang"), (OH, "vang"), (AK, "ngoc"), (AH, "ngoc")), 0.35))
        d_kf = dong(r"$\Rightarrow KF = \dfrac{OH\cdot AK}{AH} = \dfrac{2R\sqrt3}{3}$")
        # 37 "Do đó ca ép bằng o hát nhân a ca chia a hát, bằng hai rờ căn ba trên ba."
        doc_t(s, 37,
              (None, lambda: toi(s, (KF, "vang")) + trang.them(d_kf), 0.8),
              (None, lambda: [], 0.5),
              (None, lambda: toi(s), 0.3))
        # 38 "E a và ép ca cùng vuông góc với a ca, nên tứ giác a e ép ca là hình thang vuông, đường cao a ca bằng hai rờ."
        doc_t(s, 38,
              (None, lambda: toi(s, (EA, "vang"), (KF, "vang"), AK) + trang.lat(giu=[d_ea, d_kf]) + trang.them(dong(
                  r"$EA\parallel FK$ (cùng $\perp AK$) $\Rightarrow AEFK$ là hình thang vuông, đường cao $AK = 2R$")), 0.8),
              ("hình thang vuông", lambda: toi(s, tAEFK), 0.4))
        # 39 "Vậy diện tích tứ giác a e ép ca bằng một phần hai, tổng rờ căn ba và hai rờ căn ba trên ba, nhân hai rờ, bằng năm rờ bình phương căn ba trên ba."
        d_s = dong(r"$S_{AEFK} = \tfrac12(EA + FK)\cdot AK = \tfrac12\left(R\sqrt3 + \dfrac{2R\sqrt3}{3}\right)\cdot 2R$")
        doc_t(s, 39,
              (None, lambda: toi(s) + [FadeIn(to)] + trang.lat(giu=[d_ea, d_kf]) + trang.them(d_s), 0.8),
              ("bằng năm", lambda: trang.them(dong(r"Vậy $S_{AEFK} = \dfrac{5\sqrt3R^2}{3}$.", khung=True)), 0.8),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)
