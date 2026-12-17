r"""L9-B16-011 — bản DỌC khung TikTok (như L9-B16-007). Đề: OA = R√2, tiếp tuyến AB, AC, H = OA ∩ BC, đường kính BE;
A, B, O, C cùng thuộc một đường tròn, CE ∥ OA; AE cắt (O) tại M: AM·AE = AH·AO; tính CE, cung nhỏ BC, quạt OBC.
Mục lục (câu đọc → am-thanh\loi-doc.txt; kịch bản: kich-ban.md — NHÁP, Claude tự dựng theo lời thầy 2026-12-17):
  Canh1  đề + vẽ hình (OA = 2,3R)                                                01–05
  Canh2  câu a (trung tuyến ứng cạnh huyền; trung trực + góc nội tiếp ⇒ CE ∥ OA)  06–12
  Canh3  câu b (△AMB ∽ △ABE, △AHB ∽ △ABO)                                        13–19
  Canh4  câu c (trượt về OA = R√2 → thử làm → hướng làm → sơ đồ → giải)          20–32
Lệnh (trong thư mục này, R = ..\..\..\..\..\render.ps1):  R l9_b16_011_tiktok.py -ql -canh 1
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

# ---------------------------------------------------------------- hình (O trái, A phải; B trên, C dưới; E đối B)
R_ = 1.5
K_AB, K_C = 2.3, np.sqrt(2)
TEN = "OABCHIEM"


def diem(pO, k=K_AB, r=R_):
    pO = np.asarray(pO, dtype=float)
    hx, hy = r / k, r * np.sqrt(1 - 1 / k ** 2)
    pA = pO + RIGHT * k * r
    pB, pC = pO + np.array([hx, hy, 0.0]), pO + np.array([hx, -hy, 0.0])
    pE = 2 * pO - pB
    pM = giao_tron(pA, pE, pO, r)
    return dict(O=pO, A=pA, B=pB, C=pC, H=pO + RIGHT * hx, I=(pO + pA) / 2, E=pE, M=pM)


O_X = X0 + 0.35 + R_
P_O = np.array([O_X, Y0 + 0.45 + R_, 0.0])
P_O2 = np.array([O_X, YG1 - 0.4 - K_AB * R_ / 2, 0.0])
Y_DAU = P_O2[1] - R_ - 0.5


def hinh(pO=P_O, k=K_AB, r=R_, giai="ab"):
    P = diem(pO, k, r)
    h = {}
    for t in TEN:
        h[t] = Diem(t, P[t], UP)
    O, A, B, C, H, I, E, M = (h[t] for t in TEN)
    h["(O)"] = duong_tron(O, r)
    h["(I)"] = DashedVMobject(duong_tron(I, k * r / 2), num_dashes=90).set_z_index(h["(O)"].z_index)
    for t in ["AB", "AC", "OA", "BC", "OB", "OC", "BE", "CE", "AE", "BM", "IB", "IC", "IO", "IA", "AH", "AM", "HB",
              "OE", "ME"]:
        h[t] = doan(h[t[0]], h[t[1]])
    h["vuong_B"] = goc_vuong(B, A, O, a=A_VUONG)
    h["vuong_C"] = goc_vuong(C, A, O, a=A_VUONG)
    h["vuong_H"] = goc_vuong(H, A, B, a=A_VUONG)
    h["vuong_CE"] = goc_vuong(C, B, E, a=A_VUONG)
    h["vuong_M"] = goc_vuong(M, B, A, a=A_VUONG)
    h["vuong_O"] = goc_vuong(O, B, C, a=A_VUONG)
    h["vach_OBOC"] = VGroup(vach_bang(P["O"], P["B"], OUT, 1), vach_bang(P["O"], P["C"], OUT, 1))
    h["vach_ABAC"] = VGroup(vach_bang(P["A"], P["B"], OUT, 2), vach_bang(P["A"], P["C"], OUT, 2))
    h["vach_I"] = VGroup(vach_bang(P["O"], P["I"], OUT, 3), vach_bang(P["I"], P["A"], OUT, 3))
    # góc
    h["gBCE"] = GocSang(B, C, E)
    h["gBME"] = GocSang(B, M, E)
    h["gA1"] = GocSang(B, A, E, r=0.6)
    h["gAMB"] = GocSang(A, M, B)
    h["gABE"] = GocSang(A, B, E)
    h["gA2"] = GocSang(B, A, O, r=0.6)
    h["gAHB"] = GocSang(A, H, B)
    h["gABO"] = GocSang(A, B, O)
    h["gBOA"] = GocSang(B, O, A, r=0.4)
    h["gBOC"] = GocSang(B, O, C, r=0.32)
    # tam giác
    h["tgOBA"] = HinhSang(O, B, A, canh=[h["OB"], h["AB"], h["OA"]], to=0.42)
    h["tgOCA"] = HinhSang(O, C, A, canh=[h["OC"], h["AC"], h["OA"]], to=0.42)
    h["tgBOC"] = HinhSang(B, O, C, canh=[h["OB"], h["OC"], h["BC"]], to=0.42)
    h["tgBCE"] = HinhSang(B, C, E, canh=[h["BC"], h["CE"], h["BE"]], to=0.42)
    # quạt OBC (cung nhỏ BC: từ C lên B, qua phía A)
    gB = np.arctan2(*(P["B"] - P["O"])[1::-1])
    h["quat"] = Sector(radius=r, start_angle=-gB, angle=2 * gB, arc_center=P["O"], stroke_width=0,
                       fill_color=NGOC, fill_opacity=0.4).set_z_index(-2)
    h["cungBC"] = Arc(radius=r, start_angle=-gB, angle=2 * gB, arc_center=P["O"]).set_stroke(TRANG, NET2).set_z_index(
        h["AB"].z_index)
    if giai == "ab":
        net_ = ["(O)", "(I)", "AB", "AC", "OA", "BC", "BE", "CE", "AE", "BM", "IB", "IC", "vuong_B", "vuong_C",
                "vuong_H", "vuong_CE", "vuong_M", "vach_OBOC", "vach_ABAC", "vach_I", "OB", "OC"]
        ds = TEN
    else:
        net_ = ["(O)", "AB", "AC", "OA", "BC", "BE", "CE", "OB", "OC", "vuong_B", "vuong_C", "vuong_CE", "vuong_O"]
        ds = "OABCHE"
    h["_net_nhan"] = [h[x] for x in net_]
    h["_diem_nhan"] = [h[t] for t in ds]
    h["_bao_cao_nhan"] = dat_nhan_toi_uu(h["_diem_nhan"], h["_net_nhan"], khe=0.1)
    return h


Y_HINH_TREN = P_O[1] + R_ + 0.4
VE1 = ["(O)", "O", "A", "AB", "OB", "vuong_B", "B", "AC", "OC", "vuong_C", "C", "OA", "BC", "H", "BE", "E"]
CAU_B = ["AE", "M"]
VE1_DU = VE1 + CAU_B


def khoi_chu():
    return khoi_de(
        [r" Cho đường tròn $(O; R)$ và điểm $A$ nằm ngoài $(O)$ sao cho $OA = R\sqrt2$. Từ $A$ kẻ hai tiếp tuyến $AB$, $AC$"
         r" đến $(O)$ ($B$, $C$ là hai tiếp điểm).",
         r" Gọi $H$ là giao điểm của $OA$ và $BC$. Kẻ đường kính $BE$ của $(O)$."],
        [("a)", r"Chứng minh bốn điểm $A, B, O, C$ cùng thuộc một đường tròn và $CE\parallel OA$."),
         ("b)", r"Đường thẳng $AE$ cắt $(O)$ tại điểm thứ hai là $M$. Chứng minh $AM\cdot AE = AH\cdot AO$."),
         ("c)", r"Tính theo $R$ độ dài đoạn thẳng $CE$, độ dài cung nhỏ $BC$ và diện tích hình quạt tròn giới hạn bởi"
                r" hai bán kính $OB$, $OC$ và cung nhỏ $BC$.")],
        Y_HINH_TREN + 0.3)


DAU_A = (r"\textbf{a)}", r" Chứng minh $A, B, O, C$ cùng thuộc một đường tròn và $CE\parallel OA$.")
DAU_B = (r"\textbf{b)}", r" Chứng minh $AM\cdot AE = AH\cdot AO$.")
DAU_C = (r"\textbf{c)}", r" $OA = R\sqrt2$. Tính $CE$, độ dài cung nhỏ $BC$ và diện tích hình quạt $OBC$.")


def dong_a2():
    return [dong(r"$OB = OC$, $AB = AC$ $\Rightarrow OA$ là đường trung trực của $BC$ $\Rightarrow OA\perp BC$"),
            dong(r"$\widehat{BCE} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) $\Rightarrow CE\perp BC$"),
            dong(r"Vậy $CE\parallel OA$ (cùng vuông góc với $BC$).", khung=True)]


def dong_b2():
    return [dong(r"Xét $\triangle AHB$ và $\triangle ABO$ có:"),
            dong(r"$\widehat{A}$ chung", mau={0: VANG}),
            dong(r"$\widehat{AHB} = \widehat{ABO} = 90^\circ$", mau={0: NGOC}),
            dong(r"$\Rightarrow \triangle AHB \backsim \triangle ABO$ (g.g) $\Rightarrow AB^2 = AH\cdot AO$ \hfill (2)"),
            dong(r"Từ (1), (2): $AM\cdot AE = AH\cdot AO$.", khung=True)]


# ================================================================ CẢNH 1 — Đề + vẽ hình (01–05)
class Canh1(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        de, ca, cb, cc = khoi_chu()
        h = hinh()
        O, A, B, C, H, I, E, M = (h[t] for t in TEN)
        tron, AB, AC, OA, BC, OB, OC, BE, CE, AE = (h[k] for k in
                                                   ["(O)", "AB", "AC", "OA", "BC", "OB", "OC", "BE", "CE", "AE"])
        # 01 "Đề bài như sau. Cho đường tròn tâm o, bán kính rờ, và điểm a nằm ngoài đường tròn sao cho o a bằng rờ căn hai. Từ a kẻ hai tiếp tuyến a bê, a xê đến đường tròn, bê và xê là hai tiếp điểm."
        doc_t(s, 1,
              (None, [hien(VGroup(de[0], de[1]))], 1.0),
              ("tâm o", lambda: toi(s, O, ra=[O]), 0.4),
              ("bán kính rờ", lambda: toi(s, tron, ve=[tron]), 0.9),
              ("điểm a", lambda: toi(s, A, ra=[A]), 0.4),
              ("o a bằng", lambda: toi(s, (OA, "vang"), ve=[OA]), 0.6),
              ("tiếp tuyến a bê", lambda: toi(s, AB, ve=[AB], ra=[B]), 0.6),
              ("a xê", lambda: toi(s, AC, ve=[AC], ra=[C]), 0.6),
              ("hai tiếp điểm", lambda: toi(s, OB, OC, ve=[OB, OC, h["vuong_B"], h["vuong_C"]]), 0.7),
              (None, lambda: toi(s), 0.3))
        # 02 "Gọi hát là giao điểm của o a và bê xê. Kẻ đường kính bê e của đường tròn o."
        doc_t(s, 2,
              (None, lambda: [hien(de[2])], 0.7),
              ("gọi hát", lambda: toi(s, BC, ve=[BC]), 0.6),
              ("o a và bê xê", lambda: toi(s, H, ra=[H]), 0.4),
              ("đường kính bê e", lambda: toi(s, BE, ve=[BE], ra=[E]), 0.7),
              (None, lambda: toi(s), 0.3))
        # 03 "Câu a, chứng minh bốn điểm a, bê, o, xê cùng thuộc một đường tròn, và xê e song song với o a."
        doc_t(s, 3,
              (None, [hien(ca)], 0.8),
              ("bốn điểm", lambda: toi(s, A, B, O, C), 0.5),
              ("xê e song song", lambda: toi(s, (CE, "vang"), ve=[CE]), 0.6),
              ("với o a", lambda: toi(s, (CE, "vang"), (OA, "vang")), 0.4),
              (None, lambda: toi(s), 0.3))
        # 04 "Câu bê, đường thẳng a e cắt đường tròn o tại điểm thứ hai là mờ. Chứng minh a mờ nhân a e bằng a hát nhân a o."
        doc_t(s, 4,
              (None, [hien(cb)], 0.8),
              ("đường thẳng a e", lambda: toi(s, AE, ve=[AE]), 0.6),
              ("là mờ", lambda: toi(s, M, ra=[M]), 0.4),
              ("a mờ nhân a e", lambda: toi(s, (AE, "vang")), 0.35),
              ("a hát nhân a o", lambda: toi(s, (AE, "vang"), (OA, "ngoc")), 0.35),
              (None, lambda: toi(s), 0.3))
        # 05 "Câu xê, tính theo rờ độ dài đoạn thẳng xê e, độ dài cung nhỏ bê xê, và diện tích hình quạt tròn giới hạn bởi hai bán kính o bê, o xê và cung nhỏ bê xê."
        doc_t(s, 5,
              (None, [hien(cc)], 0.8),
              ("đoạn thẳng xê e", lambda: toi(s, (CE, "vang")), 0.35),
              ("cung nhỏ bê xê", lambda: toi(s, (h["cungBC"], "vang")), 0.5),
              ("hình quạt tròn", lambda: toi(s) + [FadeIn(h["quat"])], 0.6),
              ("o bê, o xê", lambda: toi(s, (OB, "vang"), (OC, "vang")), 0.35),
              (None, lambda: toi(s) + [FadeOut(h["quat"])], 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 2 — Câu a (06–12)
class Canh2(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        chu1 = khoi_chu()
        h1 = hinh()
        s.add(chu1, *[h1[k] for k in VE1_DU + ["CE"]])
        h = hinh(P_O2)
        DICH = P_O2 - P_O
        O, A, B, C, H, I, E = (h[t] for t in "OABCHIE")
        AB, AC, OA, BC, OB, OC, CE, IB, IC, IO, IA = (h[k] for k in
            ["AB", "AC", "OA", "BC", "OB", "OC", "CE", "IB", "IC", "IO", "IA"])
        dau = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau)
        trang = Trang(gach.get_y() - 0.18, YG0)
        a2 = dong_a2()

        def doi_canh():
            return [FadeOut(chu1, shift=UP * 0.3), *[FadeOut(h1[k]) for k in CAU_B + ["CE"]],
                    *[h1[k].animate.shift(DICH) for k in VE1], ten_xuong_day(khung)]

        def thay_hinh():
            s.remove(*[h1[k] for k in VE1_DU + ["CE"]])
            s.add(*[h[k] for k in VE1])
            return [hien(dau), Create(gach)]

        tB, tC = (h["tgOBA"], "vang"), (h["tgOCA"], "ngoc")
        pp1 = pp(r" tạo hai tam giác vuông chung cạnh huyền $OA$ $\Rightarrow$ tâm là \textbf{trung điểm cạnh huyền}.")
        # 06 "Câu a. Ý thứ nhất, ta tạo hai tam giác vuông có chung cạnh huyền. Đó là tam giác o bê a và tam giác o xê a, cạnh huyền chung là o a. Gọi i là trung điểm của o a."
        doc_t(s, 6,
              (None, doi_canh, 1.0),
              (None, thay_hinh, 0.7),
              ("hai tam giác vuông", lambda: trang.them(pp1), 0.8),
              ("tam giác o bê a", lambda: toi(s, tB), 0.5),
              ("tam giác o xê a", lambda: toi(s, tB, tC), 0.5),
              ("chung là o a", lambda: toi(s, (OA, "vang")), 0.4),
              ("gọi i", lambda: toi(s, I, ra=[I], ve=[h["vach_I"]]) + trang.them(dong(r"Gọi $I$ là trung điểm của $OA$.")), 0.7))
        # 07 "Tam giác o bê a vuông tại bê, vì a bê là tiếp tuyến, nên bê i là đường trung tuyến ứng với cạnh huyền, bê i bằng i o bằng i a."
        doc_t(s, 7,
              (None, lambda: toi(s, tB) + trang.them(dong(
                  r"$\triangle OBA$ vuông tại $B$: $BI$ là trung tuyến ứng với cạnh huyền $\Rightarrow BI = IO = IA$ \hfill (1)")), 0.8),
              ("bê i là", lambda: toi(s, tB, (IB, "vang"), ve=[IB]), 0.6),
              ("bê i bằng", lambda: toi(s, IB), 0.3),
              ("i o bằng", lambda: toi(s, IB, IO), 0.3),
              ("i a", lambda: toi(s, IB, IO, IA), 0.3))
        # 08 "Tương tự, tam giác o xê a vuông tại xê, nên xê i bằng i o bằng i a."
        doc_t(s, 8,
              (None, lambda: toi(s, tC) + trang.them(dong(r"Tương tự, $\triangle OCA$ vuông tại $C$ $\Rightarrow CI = IO = IA$ \hfill (2)")), 0.8),
              ("xê i bằng", lambda: toi(s, IC, ve=[IC]), 0.5),
              ("i o bằng", lambda: toi(s, IC, IO), 0.3),
              ("i a", lambda: toi(s, IC, IO, IA), 0.3))
        # 09 "Suy ra i a bằng i bê bằng i o bằng i xê. Vậy bốn điểm a, bê, o, xê cùng thuộc đường tròn tâm i, bán kính một phần hai o a."
        doc_t(s, 9,
              (None, lambda: toi(s) + trang.them(dong(r"Từ (1), (2) $\Rightarrow IA = IB = IO = IC$")), 0.7),
              ("i bê bằng", lambda: toi(s, IA, IB), 0.3),
              ("i o bằng", lambda: toi(s, IA, IB, IO), 0.3),
              ("i xê", lambda: toi(s, IA, IB, IO, IC), 0.3),
              ("vậy bốn điểm", lambda: toi(s, A, B, O, C) + trang.them(dong(
                  r"Vậy $A, B, O, C$ cùng thuộc đường tròn tâm $I$, bán kính $\dfrac12 OA$.", khung=True)), 0.8),
              ("đường tròn tâm i", lambda: toi(s, I, h["(I)"], ve=[h["(I)"]]), 1.0),
              (None, lambda: toi(s), 0.5))
        y2 = [h["(I)"], IB, IC, I, h["vach_I"]]
        # 10 "Ý thứ hai, ta có o bê bằng o xê, cùng bằng bán kính, và a bê bằng a xê, tính chất hai tiếp tuyến cắt nhau. Nên o a là đường trung trực của bê xê, o a vuông góc với bê xê."
        doc_t(s, 10,
              (None, lambda: [FadeOut(v) for v in y2] + trang.lat() + trang.them(a2[0]), 0.9),
              ("o bê bằng o xê", lambda: toi(s, OB, OC, ve=[h["vach_OBOC"]]), 0.5),
              ("a bê bằng a xê", lambda: toi(s, OB, OC, (AB, "vang"), (AC, "vang"), ve=[h["vach_ABAC"]]), 0.5),
              ("đường trung trực", lambda: toi(s, (OA, "vang"), BC), 0.4),
              ("o a vuông góc", lambda: toi(s, (OA, "vang"), BC, ve=[h["vuong_H"]]), 0.5))
        # 11 "Mặt khác, góc bê xê e bằng chín mươi độ, vì là góc nội tiếp chắn nửa đường tròn, nên xê e vuông góc với bê xê."
        doc_t(s, 11,
              (None, lambda: [FadeOut(h["vach_OBOC"]), FadeOut(h["vach_ABAC"])] + toi(s, (h["gBCE"], "vang"), ve=[CE])
               + trang.them(a2[1]), 0.8),
              ("nửa đường tròn", lambda: toi(s, (h["gBCE"], "vang"), h["BE"]), 0.4),
              ("xê e vuông góc", lambda: toi(s, (CE, "vang"), BC, ve=[h["vuong_CE"]]), 0.5))
        # 12 "Hai đường thẳng xê e và o a cùng vuông góc với bê xê, nên xê e song song với o a."
        doc_t(s, 12,
              (None, lambda: toi(s, (CE, "vang"), (OA, "vang"), BC) + trang.them(a2[2]), 0.8),
              ("song song", lambda: toi(s, (CE, "vang"), (OA, "vang")), 0.4),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        nghi_canh(s)


# ================================================================ CẢNH 3 — Câu b (13–19)
VIS_A = VE1 + ["CE", "vuong_H", "vuong_CE"]


class Canh3(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2)
        O, A, B, C, H, E, M = (h[t] for t in "OABCHEM")
        AB, AE, AM, AH, OA, BM = (h[k] for k in ["AB", "AE", "AM", "AH", "OA", "BM"])
        s.add(*[h[k] for k in VIS_A])
        dau_a = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau_a)
        cu = dung_trang(dong_a2(), gach.get_y() - 0.18)
        s.add(dau_a, gach, *cu.dong)
        dau = dau_cau(Y_DAU, *DAU_B)
        gach_b = gach_duoi(dau)
        trang = Trang(gach_b.get_y() - 0.18, YG0)
        b2 = dong_b2()
        V = lambda k: (h[k], "vang")
        N = lambda k: (h[k], "ngoc")
        d1 = dong(r"$\Rightarrow \dfrac{AM}{AB} = \dfrac{AB}{AE} \Rightarrow AB^2 = AM\cdot AE$ \hfill (1)")

        # 13 "Câu bê. Để chứng minh a mờ nhân a e bằng a hát nhân a o, ta chứng minh cả hai tích cùng bằng a bê bình phương."
        doc_t(s, 13,
              (None, lambda: [FadeOut(VGroup(dau_a, *cu.dong), shift=UP * 0.2), Transform(gach, gach_b),
                              FadeOut(h["CE"]), FadeOut(h["vuong_CE"])], 0.8),
              (None, lambda: [hien(dau)] + toi(s, AE, ve=[AE], ra=[M]), 0.9),
              ("a mờ nhân a e", lambda: toi(s, (AE, "vang")), 0.35),
              ("a hát nhân a o", lambda: toi(s, (AE, "vang"), (OA, "ngoc")), 0.35),
              ("a bê bình phương", lambda: toi(s, (AB, "vang")) + trang.them(pp(
                  r" chứng minh cả hai tích cùng bằng $AB^2$ (tam giác đồng dạng).")), 0.8),
              (None, lambda: toi(s), 0.3))
        # 14 "Góc bê mờ e bằng chín mươi độ, vì là góc nội tiếp chắn nửa đường tròn, nên bê mờ vuông góc với a e."
        doc_t(s, 14,
              (None, lambda: toi(s, V("gBME"), ve=[BM]) + trang.them(dong(
                  r"$\widehat{BME} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) $\Rightarrow BM\perp AE$")), 0.8),
              ("nửa đường tròn", lambda: toi(s, V("gBME"), h["BE"]), 0.4),
              ("bê mờ vuông góc", lambda: toi(s, BM, AE, ve=[h["vuong_M"]]), 0.5))
        # 15 "Xét tam giác a mờ bê và tam giác a bê e, có góc a chung, và góc a mờ bê bằng góc a bê e bằng chín mươi độ."
        doc_t(s, 15,
              (None, lambda: toi(s) + trang.them(dong(r"Xét $\triangle AMB$ và $\triangle ABE$ có:")), 0.7),
              ("góc a chung", lambda: toi(s, V("gA1")) + trang.them(dong(r"$\widehat{A}$ chung", mau={0: VANG})), 0.6),
              ("góc a mờ bê", lambda: toi(s, V("gA1"), N("gAMB")) + trang.them(dong(
                  r"$\widehat{AMB} = \widehat{ABE} = 90^\circ$", r" ($BM\perp AE$, $AB\perp BE$)", mau={0: NGOC})), 0.6),
              ("góc a bê e", lambda: toi(s, V("gA1"), N("gAMB"), N("gABE")), 0.4))
        # 16 "Suy ra hai tam giác đồng dạng, nên a mờ trên a bê bằng a bê trên a e, hay a bê bình phương bằng a mờ nhân a e."
        doc_t(s, 16,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow \triangle AMB \backsim \triangle ABE$ (g.g)")), 0.7),
              ("a mờ trên a bê", lambda: toi(s, AM, AB) + trang.them(d1), 0.7),
              ("a bê trên a e", lambda: toi(s, AB, AE), 0.3),
              ("hay a bê", lambda: toi(s, (AB, "vang")), 0.3),
              ("a mờ nhân a e", lambda: toi(s, (AB, "vang"), (AE, "ngoc")), 0.3),
              (None, lambda: toi(s), 0.3))
        # 17 "Xét tam giác a hát bê và tam giác a bê o, có góc a chung, và góc a hát bê bằng góc a bê o bằng chín mươi độ."
        doc_t(s, 17,
              (None, lambda: trang.lat(giu=[d1]) + trang.them(b2[0]), 0.7),
              ("góc a chung", lambda: toi(s, V("gA2")) + trang.them(b2[1]), 0.6),
              ("góc a hát bê", lambda: toi(s, V("gA2"), N("gAHB")) + trang.them(b2[2]), 0.6),
              ("góc a bê o", lambda: toi(s, V("gA2"), N("gAHB"), N("gABO")), 0.4))
        # 18 "Suy ra hai tam giác đồng dạng, nên a hát trên a bê bằng a bê trên a o, hay a bê bình phương bằng a hát nhân a o."
        doc_t(s, 18,
              (None, lambda: toi(s) + trang.them(b2[3]), 0.7),
              ("a hát trên a bê", lambda: toi(s, AH, AB), 0.3),
              ("a bê trên a o", lambda: toi(s, AB, OA), 0.3),
              ("hay a bê", lambda: toi(s, (AB, "vang")), 0.3),
              ("a hát nhân a o", lambda: toi(s, (AB, "vang"), (OA, "ngoc")), 0.3),
              (None, lambda: toi(s), 0.3))
        # 19 "Vậy a mờ nhân a e bằng a hát nhân a o."
        doc_t(s, 19,
              (None, lambda: toi(s, (AE, "vang"), (OA, "ngoc")) + trang.them(b2[4]), 0.8),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        nghi_canh(s)


# ================================================================ CẢNH 4 — Câu c (20–32)
VIS_B = VE1 + ["vuong_H", "AE", "M", "BM", "vuong_M"]
GIU_C = ["(O)", "O", "A", "B", "C", "H", "E", "AB", "OB", "vuong_B", "AC", "OC", "vuong_C", "OA", "BC", "BE"]


class Canh4(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h1 = hinh(P_O2)
        s.add(*[h1[k] for k in VIS_B])
        h = hinh(P_O2, K_C, giai="c")
        O, A, B, C, H, E = (h[t] for t in "OABCHE")
        AB, OA, OB, OC, BC, BE, CE = (h[k] for k in ["AB", "OA", "OB", "OC", "BC", "BE", "CE"])
        quat, cung = h["quat"], h["cungBC"]
        dau_b = dau_cau(Y_DAU, *DAU_B)
        gach = gach_duoi(dau_b)
        d1 = dong(r"$\Rightarrow \dfrac{AM}{AB} = \dfrac{AB}{AE} \Rightarrow AB^2 = AM\cdot AE$ \hfill (1)")
        cu = dung_trang([d1] + dong_b2(), gach.get_y() - 0.18)
        s.add(dau_b, gach, *cu.dong)
        dau = dau_cau(Y_DAU, *DAU_C)
        gach_c = gach_duoi(dau)
        trang = Trang(gach_c.get_y() - 0.18, YG0)
        tOBA, tBOC, tBCE = (h["tgOBA"], "vang"), (h["tgBOC"], "ngoc"), (h["tgBCE"], "vang")
        gBOA, gBOC = (h["gBOA"], "vang"), (h["gBOC"], "vang")

        def mo_cau_c():
            return [FadeOut(VGroup(dau_b, *cu.dong), shift=UP * 0.2), Transform(gach, gach_c),
                    *[FadeOut(h1[k]) for k in ["AE", "M", "BM", "vuong_M", "vuong_H"]]]

        def truot():
            return [Transform(h1[k], h[k]) for k in GIU_C]

        def sau_truot():
            s.remove(*[h1[k] for k in GIU_C])
            s.add(*[h[k] for k in GIU_C])
            return toi(s, (CE, "vang"), ve=[CE, h["vuong_CE"]])

        # 20 "Câu xê. Với o a bằng rờ căn hai, ta vẽ lại hình cho đúng số đo, rồi tô hình quạt o bê xê."
        doc_t(s, 20,
              (None, mo_cau_c, 0.9),
              (None, lambda: [hien(dau)], 0.8),
              ("vẽ lại hình", truot, 1.4),
              (None, sau_truot, 0.6),
              ("tô hình quạt", lambda: toi(s) + [FadeIn(quat)], 0.6),
              (None, lambda: toi(s, (cung, "vang")), 0.5),
              (None, lambda: toi(s), 0.3))
        thu = dong(r"\textbf{Thử làm trước khi xem sơ đồ nhé!}", nhan=True)
        thu.align_to([X0, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.25, 0], UP)
        huong = dong(r"\textbf{Hướng làm:}", nhan=True)
        y1 = dong(r"Cả ba đều cần ", r"$\widehat{BOC}$", r"; $CE$: Pi-ta-go trong ", r"$\triangle BCE$", r" vuông tại $C$.",
                  mau={1: VANG, 3: NGOC})
        hop = VGroup(huong, y1).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        hop.align_to([X0 + 0.06, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.37, 0], UP)
        khung_h = SurroundingRectangle(hop, color=NGOC, buff=0.12, stroke_width=2.4, corner_radius=0.06)
        # 21 "Thử làm trước khi xem sơ đồ nhé."
        doc_t(s, 21,
              (None, lambda: [hien(thu)], 0.8),
              (None, lambda: [Indicate(thu, color=VANG_DE, scale_factor=1.05)], 0.8))
        # 22 "Cả ba đại lượng đều cần số đo góc bê o xê. Còn xê e tính bằng định lí Pi-ta-go trong tam giác bê xê e vuông tại xê."
        doc_t(s, 22,
              (None, lambda: [FadeOut(thu, shift=UP * 0.2), Create(khung_h), hien(huong)], 0.7),
              ("góc bê o xê", lambda: toi(s, gBOC) + [hien(y1)], 0.7),
              ("tam giác bê xê e", lambda: toi(s, tBCE), 0.5),
              (None, lambda: toi(s), 0.3))
        # ======== SƠ ĐỒ trang 1 (thầy 2026-12-16: chữ nút ~30, nhiều tầng thì tách trang)
        t1 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ}", r" — trang 1: $CE$, cung $BC$, quạt $OBC$")
        n1 = [nut((r"CE^2", r"= BE^2 - BC^2"), (r"\ell_{BC}", r"= \dfrac{\pi R n}{180}"),
                  (r"S_{\text{quạt}}", r"= \dfrac{\pi R^2 n}{360}"), ly=r"$\triangle BCE$ vuông tại $C$; $n = \widehat{BOC}$"),
              nut((r"BC^2", r"= OB^2 + OC^2"), ly=r"$\triangle BOC$ vuông tại $O$ (cần $\widehat{BOC} = 90^\circ$)")]
        m1 = so_do_chuoi(n1, t1.get_bottom()[1] - 0.25, YG0 + 0.05)
        # ======== SƠ ĐỒ trang 2
        t2 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ}", r" — trang 2: số đo $\widehat{BOC}$")
        n2 = [nut((r"\widehat{BOC}", r"= 2\,\widehat{BOA}"), ly=r"$OA$ là tia phân giác của $\widehat{BOC}$"),
              nut((r"\widehat{BOA}", r"= 45^\circ"), ly=r"$\triangle OBA$ vuông cân ($AB = OB = R$)"),
              khung_dk(r"AB^2 = OA^2 - OB^2 = R^2\ \ (OA = R\sqrt2)")]
        m2 = so_do_chuoi(n2, t2.get_bottom()[1] - 0.25, YG0 + 0.05)

        def hn(ns, ms, *ks, mui_=()):
            return [hien(ns[k]) for k in ks] + [GrowArrow(ms[x]) for x in mui_]

        # 23 "Xê e bình phương bằng bê e bình phương trừ bê xê bình phương. Độ dài cung và diện tích quạt tính theo công thức, với nờ là số đo góc bê o xê."
        doc_t(s, 23,
              (None, lambda: toi(s) + [FadeOut(VGroup(dau, gach, hop, khung_h), shift=UP * 0.2)], 0.8),
              (None, lambda: [hien(t1)] + hn(n1, m1, 0) + toi(s, tBCE), 0.8),
              ("độ dài cung", lambda: toi(s, (cung, "vang")), 0.4),
              ("diện tích quạt", lambda: toi(s), 0.3),
              ("số đo góc", lambda: toi(s, gBOC), 0.4))
        # 24 "Bê xê tính bằng định lí Pi-ta-go trong tam giác bê o xê, vuông tại o."
        doc_t(s, 24,
              (None, lambda: toi(s, tBOC) + hn(n1, m1, 1, mui_=[0]), 0.7))
        sd1 = VGroup(t1, *n1, *m1)
        # 25 "Góc bê o xê bằng hai lần góc bê o a. Góc bê o a bằng bốn mươi lăm độ, vì tam giác o bê a vuông cân, khi a bê bằng rờ."
        doc_t(s, 25,
              (None, lambda: toi(s, gBOC) + [FadeOut(sd1, shift=UP * 0.2), hien(t2)] + hn(n2, m2, 0), 0.7),
              ("góc bê o a bằng", lambda: toi(s, gBOA) + hn(n2, m2, 1, mui_=[0]), 0.6),
              ("tam giác o bê a", lambda: toi(s, tOBA), 0.4),
              ("khi a bê", lambda: toi(s, (AB, "vang")) + hn(n2, m2, 2, mui_=[1]), 0.6),
              (None, lambda: toi(s), 0.3))
        len_ = [1, 0]
        # 26 "Nhìn vào sơ đồ, đi từ trên xuống giúp ta tìm ra hướng giải, còn đi từ dưới lên là cách ta trình bày."
        doc_t(s, 26,
              ("từ trên xuống", lambda: [LaggedStart(*[Indicate(x[0], color=VANG_DE, scale_factor=1.05)
                                                        for x in n2[:-1]], lag_ratio=0.2)], 1.4),
              ("từ dưới lên", lambda: [LaggedStart(*[ShowPassingFlash(
                  m2[x].copy().set_color(VANG_DE).set_stroke(width=5), time_width=0.6) for x in len_], lag_ratio=0.25)], 1.5))
        sd = VGroup(t2, *n2, *m2)
        d_boc = dong(r"$OA$ là tia phân giác của $\widehat{BOC}$ $\Rightarrow \widehat{BOC} = 90^\circ$")
        # 27 "Bây giờ ta trình bày từ dưới lên. Tam giác o bê a vuông tại bê, a bê bình phương bằng o a bình phương trừ o bê bình phương, bằng rờ bình phương, nên a bê bằng rờ."
        doc_t(s, 27,
              (None, lambda: [FadeOut(sd, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)], 0.9),
              ("tam giác o bê a", lambda: toi(s, tOBA) + trang.them(dong(
                  r"$\triangle OBA$ vuông tại $B$: $AB^2 = OA^2 - OB^2 = R^2 \Rightarrow AB = R$")), 0.8),
              ("nên a bê", lambda: toi(s, (AB, "vang")), 0.35))
        # 28 "Suy ra tam giác o bê a vuông cân tại bê, góc bê o a bằng bốn mươi lăm độ. O a là tia phân giác của góc bê o xê, nên góc bê o xê bằng chín mươi độ."
        doc_t(s, 28,
              (None, lambda: toi(s, tOBA) + trang.them(dong(
                  r"$\Rightarrow \triangle OBA$ vuông cân tại $B$ $\Rightarrow \widehat{BOA} = 45^\circ$")), 0.8),
              ("góc bê o a", lambda: toi(s, gBOA), 0.4),
              ("o a là tia", lambda: toi(s, (OA, "vang")) + trang.them(d_boc), 0.7),
              ("góc bê o xê bằng", lambda: toi(s, gBOC, ve=[h["vuong_O"]]), 0.5))
        d_ce = dong(r"$CE^2 = BE^2 - BC^2 = 4R^2 - 2R^2 = 2R^2 \Rightarrow CE = R\sqrt2$.", khung=True)
        # 29 "Tam giác bê o xê vuông tại o, bê xê bình phương bằng o bê bình phương cộng o xê bình phương, bằng hai rờ bình phương, nên bê xê bằng rờ căn hai."
        doc_t(s, 29,
              (None, lambda: toi(s, tBOC) + trang.them(dong(
                  r"$\triangle BOC$ vuông tại $O$: $BC^2 = OB^2 + OC^2 = 2R^2 \Rightarrow BC = R\sqrt2$")), 0.8),
              ("nên bê xê", lambda: toi(s, (BC, "vang")), 0.35))
        # 30 "Tam giác bê xê e vuông tại xê, xê e bình phương bằng bê e bình phương trừ bê xê bình phương, bằng bốn rờ bình phương trừ hai rờ bình phương, bằng hai rờ bình phương. Vậy xê e bằng rờ căn hai."
        doc_t(s, 30,
              (None, lambda: toi(s, tBCE) + trang.lat(giu=[d_boc]) + trang.them(dong(
                  r"$\triangle BCE$ vuông tại $C$ (góc nội tiếp chắn nửa đường tròn):")), 0.8),
              ("xê e bình phương", lambda: trang.them(d_ce), 0.8),
              ("vậy xê e", lambda: toi(s, (CE, "vang")), 0.4))
        # 31 "Độ dài cung nhỏ bê xê bằng pi rờ nhân chín mươi, chia một trăm tám mươi, bằng pi rờ trên hai."
        doc_t(s, 31,
              (None, lambda: toi(s, (cung, "vang")) + trang.them(dong(
                  r"$\ell_{BC} = \dfrac{\pi R\cdot 90}{180} = \dfrac{\pi R}{2}$.", khung=True)), 0.8),
              (None, lambda: [], 0.5))
        # 32 "Diện tích hình quạt o bê xê bằng pi rờ bình phương nhân chín mươi, chia ba trăm sáu mươi, bằng pi rờ bình phương trên bốn."
        doc_t(s, 32,
              (None, lambda: toi(s) + [FadeIn(quat)] + trang.them(dong(
                  r"$S_{\text{quạt } OBC} = \dfrac{\pi R^2\cdot 90}{360} = \dfrac{\pi R^2}{4}$.", khung=True)), 0.8),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)
