r"""L9-B16-008 — bản DỌC khung TikTok (như L9-B16-007). Đề (đã sửa chỗ in sai, xem kich-ban.md): tiếp tuyến SA, SB,
H = OS ∩ AB; a) S, A, O, B cùng thuộc một đường tròn; b) OS ⊥ AB, 4OH·HS = AB²; c) đường kính AC, đường thẳng ⊥ AC tại O
cắt BC, SB tại K, N; SK ∩ OB = Q: QN ⊥ SO; d) SO = 3R: SA, S(SACB).
Mục lục (câu đọc → am-thanh\loi-doc.txt; kịch bản: kich-ban.md — NHÁP, Claude tự dựng theo lời thầy 2026-12-17):
  Canh1  đề + vẽ hình (OS = 2,2R, hình nhỏ)                                       01–04
  Canh2  câu a (trung tuyến ứng cạnh huyền)                                       05–07
  Canh3  câu b (trung trực; △HAO ∽ △HSA)                                          08–13
  Canh4  câu c (thử làm → hướng làm → sơ đồ 2 trang → giải: AOKS hcn, N trực tâm)  14–28
  Canh5  câu d (trượt về OS = 3R → SA, OH, SH, BC, AB → diện tích)                29–36
Lệnh (trong thư mục này, R = ..\..\..\..\..\render.ps1):  R l9_b16_008_tiktok.py -ql -canh 1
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

# ---------------------------------------------------------------- hình (O trái, S phải, OS nằm ngang; A trên, B dưới)
R_ = 1.3
K_AB, K_D = 2.2, 3.0
TEN = "OSABHCKNQI"
GIUA = (X0 + X1) / 2


def diem(pO, k=K_AB, r=R_):
    pO = np.asarray(pO, dtype=float)
    hx, hy = r / k, r * np.sqrt(1 - 1 / k ** 2)
    pS = pO + RIGHT * k * r
    pA, pB = pO + np.array([hx, hy, 0.0]), pO + np.array([hx, -hy, 0.0])
    pC = 2 * pO - pA
    u = np.array([hy, -hx, 0.0])                       # phương ⊥ AC tại O
    pK = giao(pO, u, pC, pB - pC)
    pN = giao(pO, u, pS, pB - pS)
    pQ = giao(pS, pK - pS, pO, pB - pO)
    pF = giao(pQ, pN - pQ, pO, pS - pO)                # chân QN trên SO (không đặt tên)
    return dict(O=pO, S=pS, A=pA, B=pB, H=pO + RIGHT * hx, C=pC, K=pK, N=pN, Q=pQ, I=(pO + pS) / 2, F=pF)


R1 = 1.0                                                # hình nhỏ ở Cảnh 1 (dưới đề)
P_O = np.array([GIUA - 0.6 * R1, Y0 + 0.3 + 2.16 * R1, 0.0])
P_O2 = np.array([GIUA - 0.6 * R_, YG1 - 0.4 - R_, 0.0])
Y_DAU_AB = P_O2[1] - R_ - 0.45
Y_DAU_C = diem(P_O2)["Q"][1] - 0.4
R3 = 1.2
P_O3 = np.array([GIUA - R3, YG1 - 0.4 - R3, 0.0])
Y_DAU_D = P_O3[1] - R3 - 0.45

NET_AB = ["(O)", "(I)", "SA", "SB", "OS", "AB", "OA", "OB", "IA", "IB", "vuong_A", "vuong_B", "vuong_H", "vach_OAOB",
          "vach_SASB", "vach_I", "vach_H"]
NET_C = ["(O)", "SA", "SB", "OS", "AB", "OA", "OB", "AC", "CK", "OK", "SQ", "BQ", "QF", "vuong_A", "vuong_B",
         "vuong_H", "vuong_O", "vuong_K", "vuong_F", "vuong_ABC"]
NET_C1 = [x if x != "QF" else "QN" for x in NET_C]       # Cảnh 1: chỉ đoạn QN (QF làm chật nhãn N ở hình nhỏ)
NET_D = ["(O)", "SA", "SB", "OS", "AB", "OA", "OB", "AC", "BC", "vuong_A", "vuong_B", "vuong_H", "vuong_ABC"]


def hinh(pO=P_O2, k=K_AB, r=R_, giai="ab"):
    P = diem(pO, k, r)
    h = {}
    for t in TEN:
        h[t] = Diem(t, P[t], UP)
    O, S, A, B, H, C, K, N, Q, I = (h[t] for t in TEN)
    h["(O)"] = duong_tron(O, r)
    h["(I)"] = DashedVMobject(duong_tron(I, k * r / 2), num_dashes=100).set_z_index(h["(O)"].z_index)
    for t in ["SA", "SB", "OS", "AB", "OA", "OB", "AC", "OC", "OK", "SK", "SQ", "BQ", "OQ", "BC", "CK", "IA", "IB",
              "IO", "IS", "AH", "HB", "OH", "SH", "ON", "QN"]:
        h[t] = doan(h[t[0]], h[t[1]])
    h["QF"] = doan(Q, P["F"])
    h["vuong_A"] = goc_vuong(A, O, S, a=A_VUONG)
    h["vuong_B"] = goc_vuong(B, O, S, a=A_VUONG)
    h["vuong_H"] = goc_vuong(H, S, A, a=A_VUONG)
    h["vuong_O"] = goc_vuong(O, C, K, a=A_VUONG)
    h["vuong_K"] = goc_vuong(K, O, S, a=A_VUONG)
    h["vuong_F"] = goc_vuong(P["F"], S, Q, a=A_VUONG)
    h["vuong_ABC"] = goc_vuong(B, A, C, a=A_VUONG)
    h["vach_OAOB"] = VGroup(vach_bang(P["O"], P["A"], OUT, 1), vach_bang(P["O"], P["B"], OUT, 1))
    h["vach_SASB"] = VGroup(vach_bang(P["S"], P["A"], OUT, 2), vach_bang(P["S"], P["B"], OUT, 2))
    h["vach_I"] = VGroup(vach_bang(P["O"], P["I"], OUT, 3), vach_bang(P["I"], P["S"], OUT, 3))
    h["vach_H"] = VGroup(vach_bang(P["A"], P["H"], OUT, 1), vach_bang(P["H"], P["B"], OUT, 1))
    # góc
    h["gHAO"] = GocSang(H, A, O, r=0.32)
    h["gHAS"] = GocSang(H, A, S, r=0.5)
    h["gHSA"] = GocSang(H, S, A, r=0.6)
    h["gAHO"] = GocSang(A, H, O)
    h["gSHA"] = GocSang(S, H, A)
    h["gABC"] = GocSang(A, B, C)
    h["gOAS"] = GocSang(O, A, S)
    h["gOBS"] = GocSang(O, B, S)
    h["gCOK"] = GocSang(C, O, K)
    h["gAOS"] = GocSang(A, O, S, r=0.42)
    h["gOCK"] = GocSang(O, C, K, r=0.42)
    h["gO"] = GocSang(H, O, A, r=0.42)
    h["gOHA"] = GocSang(O, H, A)
    # tam giác / tứ giác
    h["tgOAS"] = HinhSang(O, A, S, canh=[h["OA"], h["SA"], h["OS"]], to=0.42)
    h["tgOBS"] = HinhSang(O, B, S, canh=[h["OB"], h["SB"], h["OS"]], to=0.42)
    h["tgOCK"] = HinhSang(O, C, K, canh=[h["OC"], h["CK"], h["OK"]], to=0.42)
    h["tgSOQ"] = HinhSang(S, O, Q, canh=[h["OS"], h["OQ"], h["SQ"]], to=0.3)
    h["tgAOKS"] = HinhSang(A, O, K, S, canh=[h["OA"], h["OK"], h["SK"], h["SA"]], to=0.35)
    h["tgOHA"] = HinhSang(O, H, A, canh=[h["OH"], h["AH"], h["OA"]], to=0.42)
    h["tgSAB"] = HinhSang(S, A, B, canh=[h["SA"], h["AB"], h["SB"]], to=0.42)
    h["tgABC"] = HinhSang(A, B, C, canh=[h["AB"], h["BC"], h["AC"]], to=0.42)
    h["tugiac"] = Polygon(P["S"], P["A"], P["C"], P["B"], stroke_width=0, fill_color=NGOC,
                          fill_opacity=0.35).set_z_index(-2)
    net_, ds = {"ab": (NET_AB, "OSABHI"), "c": (NET_C, "OSABHCKNQ"), "c1": (NET_C1, "OSABHCKNQ"), "d": (NET_D, "OSABHC")}[giai]
    h["_net_nhan"] = [h[x] for x in net_]
    h["_diem_nhan"] = [h[t] for t in ds]
    h["_bao_cao_nhan"] = dat_nhan_toi_uu(h["_diem_nhan"], h["_net_nhan"], khe=0.1)
    return h


Y_HINH_TREN = P_O[1] + R1 + 0.4
VE_AB = ["(O)", "O", "S", "SA", "A", "SB", "B", "OA", "OB", "vuong_A", "vuong_B", "OS", "AB", "H"]
VE_C = ["AC", "C", "OK", "vuong_O", "CK", "K", "N", "SQ", "BQ", "Q"]


def khoi_chu():
    return khoi_de(
        [r" Cho đường tròn $(O; R)$ và điểm $S$ với $OS > R$. Vẽ hai tiếp tuyến $SA$, $SB$ với $(O)$ ($A$, $B$ là các"
         r" tiếp điểm).",
         r" Nối $OS$ cắt đoạn thẳng $AB$ tại điểm $H$."],
        [("a)", r"Chứng minh bốn điểm $S, A, O, B$ cùng thuộc một đường tròn."),
         ("b)", r"Chứng minh $OS\perp AB$ và $4\,OH\cdot HS = AB^2$."),
         ("c)", r"Vẽ đường kính $AC$ của $(O)$. Đường thẳng vuông góc với $AC$ tại $O$ lần lượt cắt các đường thẳng"
                r" $BC$ và $SB$ tại $K$ và $N$. Hai đường thẳng $SK$ và $OB$ cắt nhau tại $Q$. Chứng minh $QN\perp SO$."),
         ("d)", r"Giả sử $SO = 3R$. Tính độ dài $SA$ và diện tích tứ giác $SACB$ theo $R$.")],
        Y_HINH_TREN + 0.3)


DAU_A = (r"\textbf{a)}", r" Chứng minh $S, A, O, B$ cùng thuộc một đường tròn.")
DAU_B = (r"\textbf{b)}", r" Chứng minh $OS\perp AB$ và $4\,OH\cdot HS = AB^2$.")
DAU_C = (r"\textbf{c)}", r" Chứng minh $QN\perp SO$.")
DAU_D = (r"\textbf{d)}", r" $SO = 3R$. Tính $SA$ và diện tích tứ giác $SACB$.")


def dong_a():
    return [dong(r"Gọi $I$ là trung điểm của $OS$."),
            dong(r"$\triangle OAS$ vuông tại $A$, $AI$ là trung tuyến ứng với cạnh huyền $\Rightarrow IA = IO = IS$ \hfill (1)"),
            dong(r"$\triangle OBS$ vuông tại $B$, $BI$ là trung tuyến ứng với cạnh huyền $\Rightarrow IB = IO = IS$ \hfill (2)"),
            dong(r"Từ (1), (2) $\Rightarrow IA = IB = IO = IS$"),
            dong(r"Vậy $S, A, O, B$ cùng thuộc đường tròn tâm $I$, bán kính $\dfrac12 OS$.", khung=True)]


def dong_b1():
    return [dong(r"$OA = OB\ (= R)$, $SA = SB$ (tính chất hai tiếp tuyến cắt nhau)"),
            dong(r"$\Rightarrow OS$ là đường trung trực của $AB$ $\Rightarrow OS\perp AB$ tại $H$, $H$ là trung điểm $AB$.",
                 khung=True)]


def dong_b2():
    return [dong(r"$\widehat{HAO} = \widehat{HSA}$ (cùng phụ với $\widehat{HAS}$)"),
            dong(r"Xét $\triangle HAO$ và $\triangle HSA$ có:"),
            dong(r"$\widehat{AHO} = \widehat{SHA} = 90^\circ$", mau={0: NGOC}),
            dong(r"$\widehat{HAO} = \widehat{HSA}$ (chứng minh trên)", mau={0: VANG}),
            dong(r"$\Rightarrow \triangle HAO \backsim \triangle HSA$ (g.g) $\Rightarrow \dfrac{AH}{SH} = \dfrac{OH}{AH}"
                 r" \Rightarrow AH^2 = OH\cdot HS$"),
            dong(r"Mà $AB = 2AH \Rightarrow AB^2 = 4AH^2 = 4\,OH\cdot HS$.", khung=True)]


def dong_c2():
    return [dong(r"$\Rightarrow \triangle AOS = \triangle OCK$ (g.c.g) $\Rightarrow OK = AS$"),
            dong(r"$OK\parallel AS$ (cùng vuông góc với $AC$) $\Rightarrow AOKS$ là hình bình hành"),
            dong(r"Mà $\widehat{OAS} = 90^\circ \Rightarrow AOKS$ là hình chữ nhật"),
            dong(r"$\Rightarrow SK\perp OK$, tức $ON\perp SQ$"),
            dong(r"$\triangle SOQ$ có hai đường cao $SB$, $ON$ cắt nhau tại $N$ $\Rightarrow N$ là trực tâm"),
            dong(r"Vậy $QN\perp SO$.", khung=True)]


# ================================================================ CẢNH 1 — Đề + vẽ hình (01–04)
class Canh1(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        de, ca, cb, cc, cd = khoi_chu()
        h = hinh(P_O, K_AB, R1, giai="c1")
        O, S, A, B, H, C, K, N, Q = (h[t] for t in "OSABHCKNQ")
        tron, SA, SB, OS, AB, OA, OB, AC, OK, CK, SQ, BQ, QN = (h[k] for k in
            ["(O)", "SA", "SB", "OS", "AB", "OA", "OB", "AC", "OK", "CK", "SQ", "BQ", "QN"])
        # 01 "Đề bài như sau. Cho đường tròn tâm o, bán kính rờ, và điểm ét với o ét lớn hơn rờ. Vẽ hai tiếp tuyến ét a, ét bê với đường tròn o, a và bê là các tiếp điểm. Nối o ét cắt đoạn thẳng a bê tại điểm hát."
        doc_t(s, 1,
              (None, [hien(VGroup(de[0], de[1]))], 1.0),
              ("tâm o", lambda: toi(s, O, ra=[O]), 0.4),
              ("bán kính rờ", lambda: toi(s, tron, ve=[tron]), 0.9),
              ("điểm ét", lambda: toi(s, S, ra=[S]), 0.4),
              ("tiếp tuyến ét a", lambda: toi(s, SA, ve=[SA], ra=[A]), 0.6),
              ("ét bê", lambda: toi(s, SB, ve=[SB], ra=[B]), 0.6),
              ("các tiếp điểm", lambda: toi(s, OA, OB, ve=[OA, OB, h["vuong_A"], h["vuong_B"]]), 0.7),
              ("nối o ét", lambda: toi(s, OS, ve=[OS]) + [hien(de[2])], 0.6),
              ("đoạn thẳng a bê", lambda: toi(s, AB, ve=[AB]), 0.5),
              ("điểm hát", lambda: toi(s, H, ra=[H]), 0.4),
              (None, lambda: toi(s), 0.3))
        # 02 "Câu a, chứng minh bốn điểm ét, a, o, bê cùng thuộc một đường tròn. Câu bê, chứng minh o ét vuông góc với a bê, và bốn lần o hát nhân hát ét bằng a bê bình phương."
        doc_t(s, 2,
              (None, [hien(ca)], 0.8),
              ("bốn điểm", lambda: toi(s, S, A, O, B), 0.5),
              ("câu bê", lambda: [hien(cb)] + toi(s), 0.8),
              ("o ét vuông góc", lambda: toi(s, (OS, "vang"), AB), 0.5),
              ("bốn lần", lambda: toi(s, (OS, "vang")), 0.4),
              ("a bê bình phương", lambda: toi(s, (AB, "ngoc")), 0.4),
              (None, lambda: toi(s), 0.3))
        # 03 "Câu xê, vẽ đường kính a xê của đường tròn o. Đường thẳng vuông góc với a xê tại o lần lượt cắt các đường thẳng bê xê và ét bê tại ca và nờ. Hai đường thẳng ét ca và o bê cắt nhau tại quy. Chứng minh quy nờ vuông góc với ét o."
        doc_t(s, 3,
              (None, [hien(cc)], 0.8),
              ("đường kính a xê", lambda: toi(s, AC, ve=[AC], ra=[C]), 0.6),
              ("đường thẳng vuông góc", lambda: toi(s, (OK, "vang"), ve=[OK, h["vuong_O"]]), 0.6),
              ("đường thẳng bê xê", lambda: toi(s, CK, ve=[CK]), 0.5),
              ("tại ca", lambda: toi(s, K, ra=[K]), 0.4),
              ("và nờ", lambda: toi(s, N, ra=[N]), 0.4),
              ("ét ca và o bê", lambda: toi(s, SQ, OB, ve=[SQ, BQ]), 0.6),
              ("tại quy", lambda: toi(s, Q, ra=[Q]), 0.4),
              ("chứng minh quy nờ", lambda: toi(s, (QN, "vang"), (OS, "ngoc"), ve=[QN]), 0.6),
              (None, lambda: toi(s), 0.3))
        # 04 "Câu đê, giả sử ét o bằng ba rờ. Tính độ dài ét a và diện tích tứ giác ét a xê bê theo rờ."
        doc_t(s, 4,
              (None, [hien(cd)], 0.8),
              ("ét o bằng", lambda: toi(s, (OS, "vang")), 0.4),
              ("độ dài ét a", lambda: toi(s, (SA, "vang")), 0.4),
              ("tứ giác", lambda: toi(s) + [FadeIn(h["tugiac"])], 0.6),
              (None, lambda: [FadeOut(h["tugiac"])], 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 2 — Câu a (05–07)
class Canh2(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        chu1 = khoi_chu()
        h1 = hinh(P_O, K_AB, R1, giai="c1")
        s.add(chu1, *[h1[k] for k in VE_AB + VE_C + ["QN"]])
        h = hinh(P_O2)
        O, S, A, B, I = (h[t] for t in "OSABI")
        OS, IA, IB = h["OS"], h["IA"], h["IB"]
        dau = dau_cau(Y_DAU_AB, *DAU_A)
        gach = gach_duoi(dau)
        trang = Trang(gach.get_y() - 0.18, YG0)
        a = dong_a()

        def doi_canh():
            return [FadeOut(chu1, shift=UP * 0.3), *[FadeOut(h1[k]) for k in VE_C + ["QN"]],
                    *[Transform(h1[k], h[k]) for k in VE_AB], ten_xuong_day(khung)]

        def thay_hinh():
            s.remove(*[h1[k] for k in VE_AB])
            s.add(*[h[k] for k in VE_AB])
            return [hien(dau), Create(gach)]

        tA, tB = (h["tgOAS"], "vang"), (h["tgOBS"], "ngoc")
        pp1 = pp(r" tạo hai tam giác vuông chung cạnh huyền $OS$ $\Rightarrow$ tâm là \textbf{trung điểm cạnh huyền}.")
        # 05 "Câu a. Ta tạo hai tam giác vuông có chung cạnh huyền. Đó là tam giác o a ét và tam giác o bê ét, vuông tại a và bê vì ét a, ét bê là tiếp tuyến, cạnh huyền chung là o ét."
        doc_t(s, 5,
              (None, doi_canh, 1.0),
              (None, thay_hinh, 0.7),
              ("hai tam giác vuông", lambda: trang.them(pp1), 0.8),
              ("tam giác o a ét", lambda: toi(s, tA), 0.5),
              ("tam giác o bê ét", lambda: toi(s, tA, tB), 0.5),
              ("vuông tại a", lambda: toi(s, (h["gOAS"], "ngoc"), (h["gOBS"], "ngoc")), 0.5),
              ("chung là o ét", lambda: toi(s, (OS, "vang")), 0.4))
        # 06 "Gọi i là trung điểm của o ét. Theo tính chất đường trung tuyến ứng với cạnh huyền, i a bằng i o bằng i ét, và i bê bằng i o bằng i ét."
        doc_t(s, 6,
              (None, lambda: toi(s, I, ra=[I], ve=[h["vach_I"]]) + trang.them(a[0]), 0.7),
              ("theo tính chất", lambda: toi(s, tA, (IA, "vang"), ve=[IA]) + trang.them(a[1]), 0.8),
              ("i o bằng", lambda: toi(s, IA, h["IO"]), 0.3),
              ("i ét", lambda: toi(s, IA, h["IO"], h["IS"]), 0.3),
              ("và i bê", lambda: toi(s, tB, (IB, "vang"), ve=[IB]) + trang.them(a[2]), 0.8))
        # 07 "Suy ra i a bằng i bê bằng i o bằng i ét. Vậy bốn điểm ét, a, o, bê cùng thuộc đường tròn tâm i, bán kính một phần hai o ét."
        doc_t(s, 7,
              (None, lambda: toi(s, IA, IB, h["IO"], h["IS"]) + trang.them(a[3]), 0.7),
              ("vậy bốn điểm", lambda: toi(s, S, A, O, B) + trang.them(a[4]), 0.8),
              ("đường tròn tâm i", lambda: toi(s, I, h["(I)"], ve=[h["(I)"]]), 1.0),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 3 — Câu b (08–13)
VIS_A = VE_AB + ["I", "IA", "IB", "(I)", "vach_I"]


class Canh3(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2)
        O, S, A, B, H = (h[t] for t in "OSABH")
        SA, SB, OS, AB, OA, OB, AH, SH, OH = (h[k] for k in ["SA", "SB", "OS", "AB", "OA", "OB", "AH", "SH", "OH"])
        s.add(*[h[k] for k in VIS_A])
        dau_a = dau_cau(Y_DAU_AB, *DAU_A)
        gach = gach_duoi(dau_a)
        cu = dung_trang([pp(r" tạo hai tam giác vuông chung cạnh huyền $OS$ $\Rightarrow$ tâm là"
                            r" \textbf{trung điểm cạnh huyền}.")] + dong_a(), gach.get_y() - 0.18)
        s.add(dau_a, gach, *cu.dong)
        dau = dau_cau(Y_DAU_AB, *DAU_B)
        gach_b = gach_duoi(dau)
        trang = Trang(gach_b.get_y() - 0.18, YG0)
        b1, b2 = dong_b1(), dong_b2()
        V = lambda k: (h[k], "vang")
        N_ = lambda k: (h[k], "ngoc")
        bo_a = [h[k] for k in ["I", "IA", "IB", "(I)", "vach_I"]]

        # 08 "Câu bê. Ý thứ nhất, o a bằng o bê, cùng bằng bán kính, và ét a bằng ét bê, tính chất hai tiếp tuyến cắt nhau."
        doc_t(s, 8,
              (None, lambda: [FadeOut(VGroup(dau_a, *cu.dong), shift=UP * 0.2), Transform(gach, gach_b),
                              *[FadeOut(v) for v in bo_a]], 0.8),
              (None, lambda: [hien(dau)], 0.8),
              ("o a bằng o bê", lambda: toi(s, OA, OB, ve=[h["vach_OAOB"]]) + trang.them(b1[0]), 0.7),
              ("ét a bằng ét bê", lambda: toi(s, OA, OB, (SA, "vang"), (SB, "vang"), ve=[h["vach_SASB"]]), 0.5))
        # 09 "Suy ra o ét là đường trung trực của a bê, nên o ét vuông góc với a bê tại hát, và hát là trung điểm của a bê."
        doc_t(s, 9,
              (None, lambda: toi(s, (OS, "vang"), AB) + trang.them(b1[1]), 0.8),
              ("vuông góc với a bê", lambda: toi(s, (OS, "vang"), AB, ve=[h["vuong_H"]]), 0.5),
              ("trung điểm", lambda: toi(s, H, ve=[h["vach_H"]]), 0.5),
              (None, lambda: toi(s), 0.4))
        # 10 "Ý thứ hai, góc hát a o và góc hát ét a cùng phụ với góc hát a ét, nên bằng nhau."
        doc_t(s, 10,
              (None, lambda: [FadeOut(h["vach_OAOB"]), FadeOut(h["vach_SASB"]), FadeOut(h["vach_H"])]
               + toi(s, V("gHAO")) + trang.them(b2[0]), 0.8),
              ("góc hát ét a", lambda: toi(s, V("gHAO"), V("gHSA")), 0.5),
              ("góc hát a ét", lambda: toi(s, V("gHAO"), V("gHSA"), h["gHAS"]), 0.5),
              ("bằng nhau", lambda: toi(s, V("gHAO"), V("gHSA")), 0.4))
        # 11 "Xét tam giác hát a o và tam giác hát ét a, có góc a hát o bằng góc ét hát a bằng chín mươi độ, và góc hát a o bằng góc hát ét a."
        doc_t(s, 11,
              (None, lambda: toi(s) + trang.lat(giu=[b2[0]]) + trang.them(b2[1]), 0.7),
              ("góc a hát o", lambda: toi(s, N_("gAHO"), N_("gSHA")) + trang.them(b2[2]), 0.6),
              ("góc hát a o bằng", lambda: toi(s, N_("gAHO"), N_("gSHA"), V("gHAO"), V("gHSA")) + trang.them(b2[3]), 0.6))
        # 12 "Suy ra hai tam giác đồng dạng, nên a hát trên ét hát bằng o hát trên a hát, hay a hát bình phương bằng o hát nhân hát ét."
        doc_t(s, 12,
              (None, lambda: toi(s) + trang.them(b2[4]), 0.7),
              ("a hát trên ét hát", lambda: toi(s, AH, SH), 0.4),
              ("o hát trên a hát", lambda: toi(s, OH, AH), 0.4),
              ("hay a hát", lambda: toi(s, (AH, "vang")), 0.3),
              ("o hát nhân", lambda: toi(s, (AH, "vang"), (OH, "ngoc"), (SH, "ngoc")), 0.4),
              (None, lambda: toi(s), 0.3))
        # 13 "Mà a bê bằng hai a hát, nên a bê bình phương bằng bốn a hát bình phương, bằng bốn o hát nhân hát ét."
        doc_t(s, 13,
              (None, lambda: toi(s, (AB, "vang"), ve=[h["vach_H"]]) + trang.them(b2[5]), 0.8),
              ("bốn o hát", lambda: toi(s, (OS, "ngoc")), 0.4),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        nghi_canh(s)


# ================================================================ CẢNH 4 — Câu c (14–28)
VIS_B = VE_AB + ["vuong_H", "vach_H"]
GIU_C = VE_AB + ["vuong_H"]


class Canh4(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h1 = hinh(P_O2)
        s.add(*[h1[k] for k in VIS_B])
        h = hinh(P_O2, giai="c")
        O, S, A, B, C, K, N, Q = (h[t] for t in "OSABCKNQ")
        SA, SB, OS, AB, OA, OB, AC, OK, CK, SQ, BQ, QF, OC, SK, ON, OQ = (h[k] for k in
            ["SA", "SB", "OS", "AB", "OA", "OB", "AC", "OK", "CK", "SQ", "BQ", "QF", "OC", "SK", "ON", "OQ"])
        dau_b = dau_cau(Y_DAU_AB, *DAU_B)
        gach = gach_duoi(dau_b)
        cu = dung_trang(dong_b2(), gach.get_y() - 0.18)
        s.add(dau_b, gach, *cu.dong)
        dau = dau_cau(Y_DAU_C, *DAU_C)
        gach_c = gach_duoi(dau)
        trang = Trang(gach_c.get_y() - 0.18, YG0)
        tSOQ, tAOS, tOCK, tR = (h["tgSOQ"], "vang"), (h["tgOAS"], "vang"), (h["tgOCK"], "ngoc"), (h["tgAOKS"], "ngoc")
        V = lambda k: (h[k], "vang")
        N_ = lambda k: (h[k], "ngoc")

        def mo_cau_c():
            return [FadeOut(VGroup(dau_b, *cu.dong), shift=UP * 0.3), FadeOut(gach), FadeOut(h1["vach_H"]),
                    *[Transform(h1[k], h[k]) for k in GIU_C]]

        def sau_truot():
            s.remove(*[h1[k] for k in GIU_C])
            s.add(*[h[k] for k in GIU_C])
            return [hien(dau), Create(gach_c)]

        # 14 "Câu xê. Ta vẽ đường kính a xê, đường thẳng vuông góc với a xê tại o, cắt bê xê tại ca và cắt ét bê tại nờ, rồi nối ét ca cắt o bê tại quy."
        doc_t(s, 14,
              (None, mo_cau_c, 0.9),
              (None, sau_truot, 0.7),
              ("đường kính a xê", lambda: toi(s, AC, ve=[AC], ra=[C]), 0.6),
              ("đường thẳng vuông góc", lambda: toi(s, (OK, "vang"), ve=[OK, h["vuong_O"]]), 0.6),
              ("cắt bê xê", lambda: toi(s, CK, ve=[CK], ra=[K]), 0.6),
              ("cắt ét bê", lambda: toi(s, SB, ra=[N]), 0.5),
              ("nối ét ca", lambda: toi(s, SQ, ve=[SQ]), 0.6),
              ("o bê tại quy", lambda: toi(s, OB, ve=[BQ], ra=[Q]), 0.6),
              (None, lambda: toi(s), 0.3))
        thu = dong(r"\textbf{Thử làm trước khi xem sơ đồ nhé!}", nhan=True)
        thu.align_to([X0, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.25, 0], UP)
        huong = dong(r"\textbf{Hướng làm:}", nhan=True)
        y1 = dong(r"Trong ", r"$\triangle SOQ$", r": $SB$ là một đường cao. Nếu $OK$ cũng là đường cao thì $N$ là"
                  r" \textbf{trực tâm}.", mau={1: VANG})
        hop = VGroup(huong, y1).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        hop.align_to([X0 + 0.06, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.37, 0], UP)
        khung_h = SurroundingRectangle(hop, color=NGOC, buff=0.12, stroke_width=2.4, corner_radius=0.06)
        # 15 "Thử làm trước khi xem sơ đồ nhé."
        doc_t(s, 15,
              (None, lambda: [hien(thu)], 0.8),
              (None, lambda: [Indicate(thu, color=VANG_DE, scale_factor=1.05)], 0.8))
        # 16 "Trong tam giác ét o quy, ét bê đã là một đường cao, vì ét bê vuông góc với o bê. Nếu o ca cũng là đường cao, thì nờ là trực tâm."
        doc_t(s, 16,
              (None, lambda: [FadeOut(thu, shift=UP * 0.2), Create(khung_h), hien(huong)], 0.7),
              ("tam giác ét o quy", lambda: toi(s, tSOQ) + [hien(y1)], 0.6),
              ("ét bê đã là", lambda: toi(s, (SB, "vang"), N_("gOBS")), 0.5),
              ("nếu o ca", lambda: toi(s, (SB, "vang"), (OK, "vang")), 0.5),
              ("trực tâm", lambda: toi(s, N), 0.4),
              (None, lambda: toi(s), 0.3))
        # ======== SƠ ĐỒ trang 1 (đọc chậm 0.85)
        t1 = tieu_so_do(Y_DAU_C, r"\textbf{Sơ đồ}", r" — trang 1: trực tâm")
        n1 = [nut((r"QN\perp SO",), ly=r"đường cao thứ ba của $\triangle SOQ$"),
              nut((r"N", r"\text{ là trực tâm của } \triangle SOQ"), ly=r"giao của hai đường cao"),
              nut((r"SB\perp OQ", r"\text{ (có sẵn)},\ \ ON\perp SQ"), ly=r"$ON\perp SQ$ tức là $SK\perp OK$"),
              nut((r"SK\perp OK",), ly=r"xem trang 2")]
        m1 = so_do_chuoi(n1, t1.get_bottom()[1] - 0.25, YG0 + 0.05)
        # ======== SƠ ĐỒ trang 2
        t2 = tieu_so_do(Y_DAU_C, r"\textbf{Sơ đồ}", r" — trang 2: hình chữ nhật")
        n2 = [nut((r"SK\perp OK",)),
              nut((r"AOKS", r"\text{ là hình chữ nhật}"), ly=r"hình bình hành có $\widehat{A} = 90^\circ$"),
              nut((r"OK\parallel AS", r",\ \ OK = AS"), ly=r"cùng vuông góc với $AC$; hai tam giác bằng nhau"),
              nut((r"\triangle AOS = \triangle OCK", r"\text{ (g.c.g)}"), ly=r"$OA = OC$; $\widehat{AOS} = \widehat{OCK}$"
                                                                          r" (đồng vị)"),
              khung_dk(r"BC\parallel OS\ \text{(cùng vuông góc với } AB)")]
        m2 = so_do_chuoi(n2, t2.get_bottom()[1] - 0.25, YG0 + 0.05)

        def hn(ns, ms, *ks, mui_=()):
            return [hien(ns[k]) for k in ks] + [GrowArrow(ms[x]) for x in mui_]

        # 17 "Muốn có quy nờ vuông góc với ét o, ta chứng minh nờ là trực tâm của tam giác ét o quy."
        doc_t(s, 17,
              (None, lambda: toi(s) + [FadeOut(VGroup(dau, gach_c, hop, khung_h), shift=UP * 0.2)], 0.8),
              (None, lambda: [hien(t1)] + hn(n1, m1, 0) + toi(s, (QF, "vang"), (OS, "ngoc"), ve=[QF]), 0.8),
              ("nờ là trực tâm", lambda: toi(s, N, tSOQ) + hn(n1, m1, 1, mui_=[0]), 0.6))
        # 18 "Muốn vậy, cần hai đường cao. Ét bê vuông góc với o quy thì có sẵn. Còn o ca vuông góc với ét quy, tức là ét ca vuông góc với o ca."
        doc_t(s, 18,
              ("hai đường cao", lambda: toi(s, tSOQ) + hn(n1, m1, 2, mui_=[1]), 0.6),
              ("ét bê vuông góc", lambda: toi(s, (SB, "vang"), OQ), 0.5),
              ("còn o ca", lambda: toi(s, (ON, "vang"), SQ), 0.5),
              ("tức là ét ca", lambda: toi(s, (SK, "vang"), (OK, "ngoc")) + hn(n1, m1, 3, mui_=[2]), 0.6),
              (None, lambda: toi(s), 0.3))
        sd1 = VGroup(t1, *n1, *m1)
        # 19 "Ét ca vuông góc với o ca khi tứ giác a o ca ét là hình chữ nhật."
        doc_t(s, 19,
              (None, lambda: [FadeOut(sd1, shift=UP * 0.2)], 0.6),
              (None, lambda: [hien(t2)] + hn(n2, m2, 0) + toi(s, (SK, "vang"), (OK, "ngoc")), 0.6),
              ("tứ giác a o ca ét", lambda: toi(s, tR) + hn(n2, m2, 1, mui_=[0]), 0.6))
        # 20 "Muốn vậy, cần o ca song song và bằng a ét. Hai đoạn này bằng nhau nhờ hai tam giác bằng nhau a o ét và o xê ca, vì bê xê song song với o ét."
        doc_t(s, 20,
              ("cần o ca", lambda: toi(s, (OK, "vang"), (SA, "vang")) + hn(n2, m2, 2, mui_=[1]), 0.6),
              ("hai tam giác bằng nhau", lambda: toi(s, tAOS, tOCK) + hn(n2, m2, 3, mui_=[2]), 0.6),
              ("vì bê xê", lambda: toi(s, (CK, "vang"), (OS, "vang")) + hn(n2, m2, 4, mui_=[3]), 0.6),
              (None, lambda: toi(s), 0.3))
        len_ = [3, 2, 1, 0]
        # 21 "Nhìn vào sơ đồ, đi từ trên xuống giúp ta tìm ra hướng giải, còn đi từ dưới lên là cách ta trình bày."
        doc_t(s, 21,
              ("từ trên xuống", lambda: [LaggedStart(*[Indicate(x[0], color=VANG_DE, scale_factor=1.05)
                                                        for x in n2[:-1]], lag_ratio=0.2)], 1.4),
              ("từ dưới lên", lambda: [LaggedStart(*[ShowPassingFlash(
                  m2[x].copy().set_color(VANG_DE).set_stroke(width=5), time_width=0.6) for x in len_], lag_ratio=0.25)], 1.5))
        sd2 = VGroup(t2, *n2, *m2)
        c2 = dong_c2()
        # 22 "Bây giờ ta trình bày từ dưới lên. Góc a bê xê bằng chín mươi độ, vì là góc nội tiếp chắn nửa đường tròn, nên bê xê vuông góc với a bê. Mà o ét vuông góc với a bê, nên bê xê song song với o ét."
        doc_t(s, 22,
              (None, lambda: [FadeOut(sd2, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach_c), shift=DOWN * 0.2)], 0.9),
              ("góc a bê xê", lambda: toi(s, V("gABC")) + trang.them(dong(
                  r"$\widehat{ABC} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) $\Rightarrow BC\perp AB$")), 0.8),
              ("bê xê vuông góc", lambda: toi(s, (CK, "vang"), AB, ve=[h["vuong_ABC"]]), 0.5),
              ("mà o ét", lambda: toi(s, (OS, "vang"), AB) + trang.them(dong(
                  r"Mà $OS\perp AB$ (câu b) $\Rightarrow BC\parallel OS$")), 0.7),
              ("bê xê song song", lambda: [FadeOut(h["vuong_ABC"])] + toi(s, (CK, "vang"), (OS, "vang")), 0.5))
        # 23 "Xét tam giác a o ét và tam giác o xê ca, có góc o a ét bằng góc xê o ca bằng chín mươi độ, o a bằng o xê, và góc a o ét bằng góc o xê ca, vì là hai góc đồng vị."
        doc_t(s, 23,
              (None, lambda: toi(s) + trang.them(dong(r"Xét $\triangle AOS$ và $\triangle OCK$ có:")), 0.7),
              ("góc o a ét", lambda: toi(s, N_("gOAS"), N_("gCOK")) + trang.them(dong(
                  r"$\widehat{OAS} = \widehat{COK} = 90^\circ$", mau={0: NGOC})), 0.6),
              ("o a bằng o xê", lambda: toi(s, (OA, "vang"), (OC, "vang")) + trang.them(dong(r"$OA = OC\ (= R)$")), 0.6),
              ("góc a o ét bằng", lambda: toi(s, V("gAOS"), V("gOCK")) + trang.them(dong(
                  r"$\widehat{AOS} = \widehat{OCK}$ (đồng vị, $BC\parallel OS$)", mau={0: VANG})), 0.6),
              ("đồng vị", lambda: toi(s, V("gAOS"), V("gOCK"), OS, CK), 0.4))
        # 24 "Suy ra hai tam giác bằng nhau, theo trường hợp góc, cạnh, góc. Nên o ca bằng a ét."
        doc_t(s, 24,
              (None, lambda: toi(s) + trang.them(c2[0]), 0.7),
              ("nên o ca", lambda: toi(s, (OK, "vang"), (SA, "vang")), 0.4),
              (None, lambda: toi(s), 0.3))
        # 25 "Lại có o ca và a ét cùng vuông góc với a xê, nên song song. Tứ giác a o ca ét có hai cạnh đối song song và bằng nhau, nên là hình bình hành. Lại có góc a vuông, nên là hình chữ nhật."
        doc_t(s, 25,
              (None, lambda: trang.lat(giu=[c2[0]]) + trang.them(c2[1])
               + toi(s, (OK, "vang"), (SA, "vang"), AC), 0.8),
              ("tứ giác a o ca ét", lambda: toi(s, tR), 0.5),
              ("lại có góc a", lambda: toi(s, tR, N_("gOAS")) + trang.them(c2[2]), 0.7),
              ("hình chữ nhật", lambda: toi(s, tR, ve=[h["vuong_K"]]), 0.5))
        # 26 "Suy ra ét ca vuông góc với o ca, tức là o nờ vuông góc với ét quy."
        doc_t(s, 26,
              (None, lambda: toi(s, (SK, "vang"), (OK, "ngoc")) + trang.them(c2[3]), 0.7),
              ("o nờ vuông góc", lambda: toi(s, (ON, "vang"), SQ), 0.5))
        # 27 "Trong tam giác ét o quy, ét bê vuông góc với o quy, và o nờ vuông góc với ét quy. Hai đường cao này cắt nhau tại nờ, nên nờ là trực tâm."
        doc_t(s, 27,
              (None, lambda: toi(s, tSOQ) + trang.them(c2[4]), 0.7),
              ("ét bê vuông góc", lambda: toi(s, (SB, "vang"), OQ), 0.5),
              ("o nờ vuông góc", lambda: toi(s, (SB, "vang"), (ON, "vang"), SQ), 0.5),
              ("cắt nhau tại nờ", lambda: toi(s, N), 0.5))
        # 28 "Vậy quy nờ vuông góc với ét o."
        doc_t(s, 28,
              (None, lambda: toi(s, (QF, "vang"), (OS, "ngoc"), ve=[h["vuong_F"]]) + trang.them(c2[5]), 0.8),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        nghi_canh(s)


# ================================================================ CẢNH 5 — Câu d (29–36)
VIS_C = VE_AB + VE_C + ["vuong_H", "QF", "vuong_K", "vuong_F"]
BO_C = ["K", "N", "Q", "OK", "SQ", "BQ", "QF", "vuong_O", "vuong_K", "vuong_F"]
GIU_D = VE_AB + ["vuong_H", "AC", "C"]


class Canh5(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h1 = hinh(P_O2, giai="c")
        s.add(*[h1[k] for k in VIS_C])
        h = hinh(P_O3, K_D, R3, giai="d")
        O, S, A, B, H, C = (h[t] for t in "OSABHC")
        SA, SB, OS, AB, OA, OB, AC, BC, OH, SH, AH = (h[k] for k in
            ["SA", "SB", "OS", "AB", "OA", "OB", "AC", "BC", "OH", "SH", "AH"])
        dau_c = dau_cau(Y_DAU_C, *DAU_C)
        gach = gach_duoi(dau_c)
        cu = dung_trang(dong_c2(), gach.get_y() - 0.18)
        s.add(dau_c, gach, *cu.dong)
        dau = dau_cau(Y_DAU_D, *DAU_D)
        gach_d = gach_duoi(dau)
        trang = Trang(gach_d.get_y() - 0.18, YG0)
        tug = h["tugiac"]
        V = lambda k: (h[k], "vang")
        N_ = lambda k: (h[k], "ngoc")

        def mo_cau_d():
            return [FadeOut(VGroup(dau_c, *cu.dong), shift=UP * 0.3), FadeOut(gach),
                    *[FadeOut(h1[k]) for k in BO_C]]

        def truot():
            return [Transform(h1[k], h[k]) for k in GIU_D] + [Transform(h1["CK"], h["BC"])]

        def sau_truot():
            s.remove(*[h1[k] for k in GIU_D + ["CK"]])
            s.add(*[h[k] for k in GIU_D + ["BC"]])
            return [hien(dau), Create(gach_d)]

        # 29 "Câu đê. Với ét o bằng ba rờ, ta vẽ lại hình cho đúng số đo, và tô tứ giác ét a xê bê."
        doc_t(s, 29,
              (None, mo_cau_d, 0.9),
              ("vẽ lại hình", truot, 1.4),
              (None, sau_truot, 0.7),
              ("tô tứ giác", lambda: toi(s) + [FadeIn(tug)], 0.6))
        # 30 "Tam giác o a ét vuông tại a, ét a bình phương bằng ét o bình phương trừ o a bình phương, bằng tám rờ bình phương, nên ét a bằng hai rờ căn hai."
        doc_t(s, 30,
              (None, lambda: [FadeOut(tug)] + toi(s, (h["tgOAS"], "vang")) + trang.them(dong(
                  r"$\triangle OAS$ vuông tại $A$: $SA^2 = SO^2 - OA^2 = 9R^2 - R^2 = 8R^2$")), 0.8),
              ("nên ét a", lambda: toi(s, (SA, "vang")) + trang.them(dong(
                  r"$\Rightarrow SA = 2R\sqrt2$.", khung=True)), 0.6))
        # 31 "Đường chéo a bê chia tứ giác thành hai tam giác ét a bê và a bê xê, có chung đáy a bê. Ta cần a bê, ét hát và bê xê."
        doc_t(s, 31,
              ("đường chéo a bê", lambda: toi(s, (AB, "vang")), 0.4),
              ("tam giác ét a bê", lambda: toi(s, (h["tgSAB"], "vang")), 0.5),
              ("a bê xê", lambda: toi(s, (h["tgSAB"], "vang"), (h["tgABC"], "ngoc"), ve=[h["vuong_ABC"]]) + trang.them(dong(
                  r"$S_{SACB} = S_{SAB} + S_{ABC}$, cần $AB$, $SH$, $BC$ ($SH\perp AB$, $BC\perp AB$)")), 0.6),
              ("ta cần", lambda: toi(s, (AB, "vang"), (SH, "vang"), (BC, "vang")), 0.6))
        # 32 "Xét tam giác o hát a và tam giác o a ét, có góc o chung, góc o hát a bằng góc o a ét bằng chín mươi độ, nên hai tam giác đồng dạng. Suy ra o hát bằng o a bình phương chia o ét, bằng rờ trên ba."
        doc_t(s, 32,
              (None, lambda: toi(s) + trang.them(dong(r"Xét $\triangle OHA$ và $\triangle OAS$ có:")), 0.7),
              ("góc o chung", lambda: toi(s, V("gO")) + trang.them(dong(r"$\widehat{O}$ chung", mau={0: VANG})), 0.5),
              ("góc o hát a", lambda: toi(s, V("gO"), N_("gOHA"), N_("gOAS")) + trang.them(dong(
                  r"$\widehat{OHA} = \widehat{OAS} = 90^\circ$", mau={0: NGOC})), 0.6),
              ("đồng dạng", lambda: toi(s) + trang.them(dong(
                  r"$\Rightarrow \triangle OHA \backsim \triangle OAS$ (g.g) $\Rightarrow \dfrac{OH}{OA} = \dfrac{OA}{OS}"
                  r" \Rightarrow OH = \dfrac{OA^2}{OS} = \dfrac{R}{3}$")), 0.7),
              ("o hát bằng", lambda: toi(s, (OH, "vang")), 0.4))
        d_sh = dong(r"$SH = SO - OH = 3R - \dfrac{R}{3} = \dfrac{8R}{3}$")
        d_bc = dong(r"$OH$ là đường trung bình của $\triangle ABC$ $\Rightarrow BC = 2\,OH = \dfrac{2R}{3}$")
        # 33 "Suy ra ét hát bằng ét o trừ o hát, bằng tám rờ trên ba. Và o hát là đường trung bình của tam giác a bê xê, nên bê xê bằng hai lần o hát, bằng hai rờ trên ba."
        doc_t(s, 33,
              (None, lambda: toi(s, (SH, "vang")) + trang.lat() + trang.them(d_sh), 0.7),
              ("đường trung bình", lambda: toi(s, (OH, "vang"), (h["tgABC"], "ngoc")) + trang.them(d_bc), 0.7),
              ("bê xê bằng", lambda: toi(s, (BC, "vang"), (OH, "vang")), 0.5))
        d_ab = dong(r"$\Rightarrow AB = 2AH = \dfrac{4R\sqrt2}{3}$")
        # 34 "Theo định lí Pi-ta-go, a hát bình phương bằng o a bình phương trừ o hát bình phương, bằng tám rờ bình phương trên chín. Nên a hát bằng hai rờ căn hai trên ba, và a bê bằng bốn rờ căn hai trên ba."
        doc_t(s, 34,
              (None, lambda: toi(s, (h["tgOHA"], "vang")) + trang.them(dong(
                  r"$AH^2 = OA^2 - OH^2 = R^2 - \dfrac{R^2}{9} = \dfrac{8R^2}{9} \Rightarrow AH = \dfrac{2R\sqrt2}{3}$")), 0.8),
              ("và a bê", lambda: toi(s, (AB, "vang")) + trang.them(d_ab), 0.6))
        # 35 "Diện tích tứ giác bằng một phần hai a bê nhân ét hát, cộng một phần hai a bê nhân bê xê, tức là một phần hai a bê nhân tổng ét hát và bê xê."
        doc_t(s, 35,
              (None, lambda: toi(s) + [FadeIn(tug)] + trang.lat(giu=[d_sh, d_bc, d_ab]) + trang.them(dong(
                  r"$S_{SACB} = \dfrac12 AB\cdot SH + \dfrac12 AB\cdot BC = \dfrac12 AB\,(SH + BC)$")), 0.8),
              ("nhân ét hát", lambda: toi(s, (AB, "vang"), (SH, "ngoc")), 0.4),
              ("nhân bê xê", lambda: toi(s, (AB, "vang"), (BC, "ngoc")), 0.4),
              (None, lambda: toi(s), 0.3))
        # 36 "Thay số, ta được một phần hai, nhân bốn rờ căn hai trên ba, nhân mười rờ trên ba, bằng hai mươi rờ bình phương căn hai trên chín."
        doc_t(s, 36,
              (None, lambda: trang.them(dong(
                  r"$= \dfrac12\cdot\dfrac{4R\sqrt2}{3}\cdot\dfrac{10R}{3} = \dfrac{20\sqrt2\,R^2}{9}$.", khung=True)), 0.9),
              (None, lambda: [], 0.8),
              (None, lambda: [FadeOut(tug)], 0.5))
        nghi_canh(s)
