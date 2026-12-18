r"""L9-B16-012 — bản DỌC khung TikTok (như L9-B16-007). Đề (thầy gửi ảnh 2026-12-18, Bài IV): M ngoài (O), tiếp tuyến MA, MB;
1) M, A, O, B cùng thuộc một đường tròn; 2) H = OM ∩ AB là trung điểm AB; 3) N trung điểm AM, K chân đường vuông góc từ H
xuống OA: AH·AM = AK·MO và ON ⊥ BK.
Mục lục (câu đọc → am-thanh\loi-doc.txt; kịch bản: kich-ban.md — NHÁP):
  Canh1  đề + vẽ hình (OM = 1,55R)                                                      01–04
  Canh2  câu 1 (trung tuyến ứng cạnh huyền → 4 điểm thuộc đường tròn tâm I)            05–10
  Canh3  câu 2 (OM trung trực của AB → H trung điểm, OM ⊥ AB)                          11–14
  Canh4  câu 3 ý 1 (thử làm → sơ đồ → △AKH ∽ △MAO g.g)                                 15–24
  Canh5  câu 3 ý 2 (E = ON ∩ BK; sơ đồ 2 trang → △AKB ∽ △MNO c.g.c → cộng góc = 90°)   25–39
Lệnh (trong thư mục này, R = ..\..\..\..\..\render.ps1):  R l9_b16_012_tiktok.py -ql -canh 1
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
from l9_b16_007_tiktok import (giao, chan, khoi_de, gach_duoi, dau_cau, pp, dung_trang, nut, khung_dk,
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

# ================================================================ HÌNH (O trái, M phải, OM nằm ngang; A trên, B dưới)
R_ = 1.85
K_ = 1.55                     # OM/R: K (chân vuông góc từ H xuống OA) không quá sát O, E còn tách khỏi O, K
TEN = "OMABHINKE"


def diem(pO, k=K_, r=R_):
    pO = np.asarray(pO, dtype=float)
    hx, hy = r / k, r * np.sqrt(1 - 1 / k ** 2)
    pM = pO + RIGHT * k * r
    pA, pB = pO + np.array([hx, hy, 0.0]), pO + np.array([hx, -hy, 0.0])
    pH = pO + RIGHT * hx
    pN = (pA + pM) / 2
    pK = chan(pH, pO, pA)
    pE = giao(pO, pN - pO, pB, pK - pB)
    return dict(O=pO, M=pM, A=pA, B=pB, H=pH, I=(pO + pM) / 2, N=pN, K=pK, E=pE)


O_X = X0 + 0.35 + R_
P_O = np.array([O_X, Y0 + 0.45 + R_, 0.0])            # Cảnh 1: hình sát đáy vùng nội dung
P_O2 = np.array([O_X, YG1 - 0.45 - R_, 0.0])           # Cảnh 2–5: hình sát trên
Y_DAU = P_O2[1] - R_ - 0.5


def hinh(pO=P_O, giai="de", k=K_, r=R_):
    P = diem(pO, k, r)
    h = {}
    for t in TEN:
        h[t] = Diem(t, P[t], UP)
    O, M, A, B, H, I, N, K, E = (h[t] for t in TEN)
    h["(O)"] = duong_tron(O, r)
    h["(I)"] = DashedVMobject(duong_tron(I, k * r / 2), num_dashes=80).set_z_index(h["(O)"].z_index)
    for t in ["MA", "MB", "MO", "AB", "OA", "OB", "AI", "BI", "OI", "IM", "HK", "ON", "BK", "AH", "HB", "HO", "AK",
              "AN", "NM", "OE", "EK", "OK"]:
        h[t] = doan(h[t[0]], h[t[1]])
    h["vuong_A"] = goc_vuong(A, M, O, a=A_VUONG)
    h["vuong_B"] = goc_vuong(B, M, O, a=A_VUONG)
    h["vuong_H"] = goc_vuong(H, M, A, a=A_VUONG)
    h["vuong_K"] = goc_vuong(K, H, A, a=A_VUONG * 0.8)
    h["vuong_E"] = goc_vuong(E, K, O, a=A_VUONG * 0.7)
    h["vach_I"] = VGroup(vach_bang(P["O"], P["I"], OUT, 1), vach_bang(P["I"], P["M"], OUT, 1))
    h["vach_OAOB"] = VGroup(vach_bang(P["O"], P["A"], OUT, 1), vach_bang(P["O"], P["B"], OUT, 1))
    h["vach_MAMB"] = VGroup(vach_bang(P["M"], P["A"], OUT, 2), vach_bang(P["M"], P["B"], OUT, 2))
    h["vach_H"] = VGroup(vach_bang(P["A"], P["H"], OUT, 1), vach_bang(P["H"], P["B"], OUT, 1))
    h["vach_N"] = VGroup(vach_bang(P["A"], P["N"], OUT, 2), vach_bang(P["N"], P["M"], OUT, 2))
    # góc
    h["gKAH"] = GocSang(K, A, H, r=0.42)         # = ∠OAH = ∠KAB
    h["gAMO"] = GocSang(A, M, O, r=0.62)         # = ∠NMO
    h["gAKH"] = GocSang(A, K, H)
    h["gMAO"] = GocSang(M, A, O)
    h["gAOM"] = GocSang(A, O, M, r=0.62)
    h["gABK"] = GocSang(A, B, K, r=0.55)
    h["gMON"] = GocSang(M, O, N, r=0.95)
    h["gEOK"] = GocSang(E, O, K, r=0.3)
    h["gOKE"] = GocSang(O, K, E, r=0.24)
    h["gOEK"] = GocSang(O, E, K)
    # tam giác
    h["tgOAM"] = HinhSang(O, A, M, canh=[h["OA"], h["MA"], h["MO"]], to=0.42)
    h["tgOBM"] = HinhSang(O, B, M, canh=[h["OB"], h["MB"], h["MO"]], to=0.42)
    h["tgAHO"] = HinhSang(A, H, O, canh=[h["AH"], h["HO"], h["OA"]], to=0.42)
    h["tgOEK"] = HinhSang(O, E, K, canh=[h["OE"], h["EK"], h["OK"]], to=0.45)
    h["tgAKB"] = HinhSang(A, K, B, canh=[h["AK"], h["BK"], h["AB"]], to=0.35)
    # nhãn điểm: né MỌI nét có thể hiện ở giai đoạn đó
    if giai == "de":
        net_ = ["(O)", "MA", "MB", "MO", "AB", "OA", "OB", "HK", "ON", "BK", "vuong_A", "vuong_B", "vuong_K", "vach_N"]
        ds = "OMABHNK"
    elif giai == "ab":
        net_ = ["(O)", "(I)", "MA", "MB", "MO", "AB", "OA", "OB", "AI", "BI", "vuong_A", "vuong_B", "vuong_H",
                "vach_I", "vach_OAOB", "vach_MAMB", "vach_H"]
        ds = "OMABHI"
    elif giai == "c":                           # câu 3 ý 1 (Canh4): có HK; ON, BK chưa vẽ nhưng nhãn vẫn né sẵn
        net_ = ["(O)", "MA", "MB", "MO", "AB", "OA", "OB", "HK", "ON", "BK", "vuong_A", "vuong_B", "vuong_H",
                "vuong_K", "vach_N", "vach_H"]
        ds = "OMABHNK"
    else:                                       # "c2" — câu 3 ý 2 (Canh5): bỏ HK (không dùng), thêm E
        net_ = ["(O)", "MA", "MB", "MO", "AB", "OA", "OB", "ON", "BK", "vuong_A", "vuong_B", "vuong_H",
                "vach_N", "vach_H"]          # vuong_E: ô vuông nằm góc EOK–EK, nhãn E không chạm (kiểm khe 0,02)
        ds = "OMABHNKE"
    h["_net_nhan"] = [h[x] for x in net_]
    h["_diem_nhan"] = [h[t] for t in ds]
    h["_bao_cao_nhan"] = dat_nhan_toi_uu(h["_diem_nhan"], h["_net_nhan"], khe=0.1)
    return h


Y_HINH_TREN = P_O[1] + R_ + 0.4
VE1 = ["(O)", "O", "M", "MA", "OA", "vuong_A", "A", "MB", "OB", "vuong_B", "B", "MO", "AB", "H"]
CAU_3 = ["N", "vach_N", "HK", "K", "vuong_K", "ON", "BK"]
VE1_DU = VE1 + CAU_3


def khoi_chu():
    return khoi_de(
        [r" Từ điểm $M$ nằm ngoài đường tròn $(O)$, kẻ hai tiếp tuyến $MA$, $MB$ với đường tròn $(O)$"
         r" ($A$, $B$ là hai tiếp điểm)."],
        [("1)", r"Chứng minh bốn điểm $M, A, O, B$ cùng thuộc một đường tròn."),
         ("2)", r"Đường thẳng $OM$ cắt đường thẳng $AB$ tại điểm $H$. Chứng minh $H$ là trung điểm của đoạn thẳng $AB$."),
         ("3)", r"Gọi $N$ là trung điểm của đoạn thẳng $AM$. Gọi $K$ là chân đường vuông góc kẻ từ điểm $H$ đến"
                r" đường thẳng $OA$. Chứng minh $AH\cdot AM = AK\cdot MO$ và đường thẳng $ON$ vuông góc với đường thẳng $BK$.")],
        Y_HINH_TREN + 0.3)


DAU_1 = (r"\textbf{1)}", r" Chứng minh $M, A, O, B$ cùng thuộc một đường tròn.")
DAU_2 = (r"\textbf{2)}", r" Chứng minh $H$ là trung điểm của $AB$.")
DAU_3 = (r"\textbf{3)}", r" Chứng minh $AH\cdot AM = AK\cdot MO$ và $ON\perp BK$.")


def dong_1():
    return [dong(r"Gọi $I$ là trung điểm của $OM$."),
            dong(r"$\triangle OAM$ vuông tại $A$ (tiếp tuyến), $AI$ là trung tuyến ứng với cạnh huyền"),
            dong(r"$\Rightarrow AI = IO = IM$ \hfill (1)"),
            dong(r"Tương tự, $\triangle OBM$ vuông tại $B$ $\Rightarrow BI = IO = IM$ \hfill (2)"),
            dong(r"Từ (1), (2) $\Rightarrow IA = IB = IO = IM$"),
            dong(r"Vậy $M, A, O, B$ cùng thuộc đường tròn tâm $I$, bán kính $\dfrac12 OM$.", khung=True)]


def dong_2():
    return [dong(r"Ta có: $OA = OB$ (cùng bằng bán kính)"),
            dong(r"$MA = MB$ (tính chất hai tiếp tuyến cắt nhau)"),
            dong(r"$\Rightarrow OM$ là đường trung trực của $AB$"),
            dong(r"Mà $H = OM\cap AB$ $\Rightarrow H$ là trung điểm của $AB$ và $OM\perp AB$ tại $H$.", khung=True)]


KQ1 = r"Vậy $AH\cdot AM = AK\cdot MO$."


# ================================================================ CẢNH 1 — Đề + vẽ hình (01–04)
class Canh1(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        de, c1, c2, c3 = khoi_chu()
        h = hinh()
        O, M, A, B, H, I, N, K, E = (h[t] for t in TEN)
        tron, MA, MB, MO, AB, OA, OB, HK, ON, BK = (h[k] for k in
                                                   ["(O)", "MA", "MB", "MO", "AB", "OA", "OB", "HK", "ON", "BK"])
        # 01 "Đề bài như sau. Từ điểm mờ nằm ngoài đường tròn o, kẻ hai tiếp tuyến mờ a, mờ bê với đường tròn o. Với a và bê là hai tiếp điểm."
        doc_t(s, 1,
              (None, [hien(de)], 1.2),
              ("điểm mờ", lambda: toi(s, M, ra=[M]), 0.4),
              ("đường tròn o", lambda: toi(s, tron, ve=[tron], ra=[O]), 0.9),
              ("tiếp tuyến mờ a", lambda: toi(s, MA, ve=[MA], ra=[A]), 0.6),
              ("mờ bê", lambda: toi(s, MB, ve=[MB], ra=[B]), 0.6),
              ("tiếp điểm", lambda: toi(s, OA, OB, ve=[OA, OB, h["vuong_A"], h["vuong_B"]]), 0.7),
              (None, lambda: toi(s), 0.3))
        # 02 "Câu một, chứng minh bốn điểm mờ, a, o, bê cùng thuộc một đường tròn."
        doc_t(s, 2,
              (None, [hien(c1)], 0.8),
              ("bốn điểm", lambda: toi(s, M, A, O, B), 0.5),
              (None, lambda: toi(s), 0.3))
        # 03 "Câu hai. Đường thẳng o mờ cắt đường thẳng a bê tại điểm hát. Chứng minh hát là trung điểm của đoạn thẳng a bê."
        doc_t(s, 3,
              (None, [hien(c2)], 0.8),
              ("đường thẳng o mờ", lambda: toi(s, MO, ve=[MO]), 0.6),
              ("đường thẳng a bê", lambda: toi(s, AB, ve=[AB]), 0.6),
              ("tại điểm hát", lambda: toi(s, H, ra=[H]), 0.4),
              ("trung điểm", lambda: toi(s, (AB, "vang")), 0.4),
              (None, lambda: toi(s), 0.3))
        # 04 "Câu ba. Gọi nờ là trung điểm của a mờ. Gọi ca là chân đường vuông góc kẻ từ hát đến o a. Chứng minh a hát nhân a mờ bằng a ca nhân mờ o. Và o nờ vuông góc với bê ca."
        doc_t(s, 4,
              (None, [hien(c3)], 0.8),
              ("gọi nờ", lambda: toi(s, N, ra=[N], ve=[h["vach_N"]]), 0.6),
              ("gọi ca", lambda: toi(s, HK, ve=[HK, h["vuong_K"]], ra=[K]), 0.7),
              ("a hát nhân a mờ", lambda: toi(s, (h["AH"], "vang"), (MA, "vang")), 0.4),
              ("a ca nhân mờ o", lambda: toi(s, (h["AH"], "vang"), (MA, "vang"), (h["AK"], "ngoc"), (MO, "ngoc")), 0.4),
              ("o nờ vuông góc", lambda: toi(s, (ON, "vang"), ve=[ON]), 0.6),
              ("bê ca", lambda: toi(s, (ON, "vang"), (BK, "vang"), ve=[BK]), 0.6),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 2 — Câu 1 (05–10)
class Canh2(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        chu1 = khoi_chu()
        h1 = hinh()
        s.add(chu1, *[h1[k] for k in VE1_DU])
        h = hinh(P_O2, "ab")
        DICH = P_O2 - P_O
        O, M, A, B, I = (h[t] for t in "OMABI")
        MO, AI, BI, OI, IM = (h[k] for k in ["MO", "AI", "BI", "OI", "IM"])
        dau = dau_cau(Y_DAU, *DAU_1)
        gach = gach_duoi(dau)
        trang = Trang(gach.get_y() - 0.18, YG0)
        d1 = dong_1()

        def doi_canh():
            return [FadeOut(chu1, shift=UP * 0.3), *[FadeOut(h1[k]) for k in CAU_3],
                    *[h1[k].animate.shift(DICH) for k in VE1], ten_xuong_day(khung)]

        def thay_hinh():
            s.remove(*[h1[k] for k in VE1_DU])
            s.add(*[h[k] for k in VE1])
            return [hien(dau), Create(gach)]

        tA, tB = (h["tgOAM"], "vang"), (h["tgOBM"], "ngoc")
        pp1 = pp(r" tạo hai tam giác vuông chung cạnh huyền $\Rightarrow$ tâm là \textbf{trung điểm cạnh huyền}.")
        # 05 "Câu một. Ta tạo hai tam giác vuông có chung cạnh huyền. Đó là tam giác o a mờ và tam giác o bê mờ, cạnh huyền chung là o mờ."
        doc_t(s, 5,
              (None, doi_canh, 1.0),
              (None, thay_hinh, 0.7),
              ("hai tam giác vuông", lambda: trang.them(pp1), 0.8),
              ("tam giác o a mờ", lambda: toi(s, tA) + trang.them(dong(
                  "Đó là ", r"$\triangle OAM$", " và ", r"$\triangle OBM$", r", cạnh huyền chung $OM$.",
                  mau={1: VANG, 3: NGOC})), 0.6),
              ("tam giác o bê mờ", lambda: toi(s, tA, tB), 0.5),
              ("chung là o mờ", lambda: toi(s, (MO, "vang")), 0.4),
              (None, lambda: toi(s), 0.3))
        # 06 "Gọi i là trung điểm của o mờ."
        doc_t(s, 6,
              (None, lambda: trang.them(d1[0]), 0.8),
              ("gọi i", lambda: toi(s, I, ra=[I]), 0.4),
              ("trung điểm", lambda: toi(s, I, OI, IM, ve=[h["vach_I"]]), 0.5))
        # 07 "Tam giác o a mờ vuông tại a, vì mờ a là tiếp tuyến. Nên a i là đường trung tuyến ứng với cạnh huyền, a i bằng i o bằng i mờ."
        doc_t(s, 7,
              (None, lambda: toi(s, tA) + trang.them(d1[1]), 0.8),
              ("a i là", lambda: toi(s, tA, (AI, "vang"), ve=[AI]), 0.6),
              ("a i bằng", lambda: toi(s, AI) + trang.them(d1[2]), 0.6),
              ("i o bằng", lambda: toi(s, AI, OI), 0.3),
              ("i mờ", lambda: toi(s, AI, OI, IM), 0.3))
        # 08 "Tương tự, tam giác o bê mờ cũng vuông, tại đỉnh bê. Do đó bê i bằng i o bằng i mờ."
        doc_t(s, 8,
              (None, lambda: toi(s, tB) + trang.them(d1[3]), 0.8),
              ("bê i bằng", lambda: toi(s, BI, ve=[BI]), 0.5),
              ("i o bằng", lambda: toi(s, BI, OI), 0.3),
              ("i mờ", lambda: toi(s, BI, OI, IM), 0.3))
        # 09 "Suy ra i a bằng i bê bằng i o bằng i mờ."
        doc_t(s, 9,
              (None, lambda: toi(s) + trang.them(d1[4]), 0.7),
              ("i a bằng", lambda: toi(s, AI), 0.3),
              ("i bê bằng", lambda: toi(s, AI, BI), 0.3),
              ("i o bằng", lambda: toi(s, AI, BI, OI), 0.3),
              ("i mờ", lambda: toi(s, AI, BI, OI, IM), 0.3))
        # 10 "Vậy bốn điểm mờ, a, o, bê cùng thuộc đường tròn tâm i, bán kính bằng một nửa o mờ."
        doc_t(s, 10,
              (None, lambda: toi(s) + trang.them(d1[5]), 0.8),
              ("bốn điểm", lambda: toi(s, M, A, O, B), 0.4),
              ("đường tròn tâm i", lambda: toi(s, I, h["(I)"], ve=[h["(I)"]]), 1.0),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 3 — Câu 2 (11–14)
VIS_1 = VE1 + ["(I)", "AI", "BI", "I", "vach_I"]


class Canh3(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2, "ab")
        O, M, A, B, H = (h[t] for t in "OMABH")
        MA, MB, MO, AB, OA, OB, AH, HB = (h[k] for k in ["MA", "MB", "MO", "AB", "OA", "OB", "AH", "HB"])
        s.add(*[h[k] for k in VIS_1])
        dau_1 = dau_cau(Y_DAU, *DAU_1)
        gach = gach_duoi(dau_1)
        cu = dung_trang(dong_1(), gach.get_y() - 0.18)
        s.add(dau_1, gach, *cu.dong)
        dau = dau_cau(Y_DAU, *DAU_2)
        gach_2 = gach_duoi(dau)
        trang = Trang(gach_2.get_y() - 0.18, YG0)
        d2 = dong_2()

        def mo_cau_2():
            return [FadeOut(VGroup(dau_1, *cu.dong), shift=UP * 0.2), Transform(gach, gach_2),
                    *[FadeOut(h[k]) for k in ["(I)", "AI", "BI", "I", "vach_I"]]]

        # 11 "Câu hai. Để chứng minh hát là trung điểm của a bê, ta chứng minh o mờ là đường trung trực của a bê."
        doc_t(s, 11,
              (None, mo_cau_2, 0.8),
              (None, lambda: [hien(dau)], 0.7),
              ("hát là trung điểm", lambda: toi(s, H, AB), 0.4),
              ("đường trung trực", lambda: toi(s, (MO, "vang"), AB) + trang.them(
                  pp(r" chứng minh $OM$ là \textbf{đường trung trực} của $AB$.")), 0.8),
              (None, lambda: toi(s), 0.3))
        # 12 "Ta có o a bằng o bê, cùng bằng bán kính."
        doc_t(s, 12,
              (None, lambda: trang.them(d2[0]), 0.7),
              ("o a bằng", lambda: toi(s, OA), 0.35),
              ("o bê", lambda: toi(s, OA, OB, ve=[h["vach_OAOB"]]), 0.4))
        # 13 "Mờ a bằng mờ bê, theo tính chất hai tiếp tuyến cắt nhau."
        doc_t(s, 13,
              (None, lambda: trang.them(d2[1]), 0.7),
              ("mờ a bằng", lambda: toi(s, OA, OB, (MA, "vang")), 0.35),
              ("mờ bê", lambda: toi(s, OA, OB, (MA, "vang"), (MB, "vang"), ve=[h["vach_MAMB"]]), 0.4))
        # 14 "Suy ra o mờ là đường trung trực của a bê. Mà hát là giao điểm của o mờ và a bê. Nên hát là trung điểm của a bê, và o mờ vuông góc với a bê tại hát."
        doc_t(s, 14,
              (None, lambda: toi(s, (MO, "vang")) + trang.them(d2[2]), 0.7),
              ("mà hát", lambda: toi(s, H, MO, AB), 0.4),
              ("nên hát", lambda: toi(s, (AH, "vang"), (HB, "vang"), ve=[h["vach_H"]]) + trang.them(d2[3]), 0.8),
              ("o mờ vuông góc", lambda: toi(s, (MO, "vang"), AB, ve=[h["vuong_H"]]), 0.6),
              (None, lambda: toi(s) + [FadeOut(h["vach_OAOB"]), FadeOut(h["vach_MAMB"])], 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 4 — Câu 3 ý 1 (15–24)
VIS_2 = VE1 + ["vuong_H", "vach_H"]
GIU_3 = VIS_2


class Canh4(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h1 = hinh(P_O2, "ab")
        s.add(*[h1[k] for k in VIS_2])
        h = hinh(P_O2, "c")
        O, M, A, B, H, N, K = (h[t] for t in "OMABHNK")
        MA, MO, OA, AH, AK, HK, HO = (h[k] for k in ["MA", "MO", "OA", "AH", "AK", "HK", "HO"])
        dau_2 = dau_cau(Y_DAU, *DAU_2)
        gach = gach_duoi(dau_2)
        cu = dung_trang(dong_2(), gach.get_y() - 0.18)
        s.add(dau_2, gach, *cu.dong)
        dau = dau_cau(Y_DAU, *DAU_3)
        gach_3 = gach_duoi(dau)
        trang = Trang(gach_3.get_y() - 0.18, YG0)
        gA, gM = (h["gKAH"], "vang"), (h["gAMO"], "vang")
        gK, gA9 = (h["gAKH"], "ngoc"), (h["gMAO"], "ngoc")
        gO = (h["gAOM"], "ngoc")

        def mo_cau_3():
            return [FadeOut(VGroup(dau_2, *cu.dong), shift=UP * 0.2), Transform(gach, gach_3)]

        def truot():
            return [Transform(h1[k], h[k]) for k in GIU_3]

        def ve_n():
            s.remove(*[h1[k] for k in GIU_3])
            s.add(*[h[k] for k in GIU_3])
            return toi(s, N, ra=[N], ve=[h["vach_N"]])

        # 15 "Câu ba. Ta lấy trung điểm nờ của a mờ, và kẻ hát ca vuông góc với o a."
        doc_t(s, 15,
              (None, mo_cau_3, 0.8),
              (None, lambda: [hien(dau)] + truot(), 0.9),
              ("trung điểm nờ", ve_n, 0.6),
              ("kẻ hát ca", lambda: toi(s, HK, ve=[HK, h["vuong_K"]], ra=[K]), 0.7),
              (None, lambda: toi(s), 0.3))
        thu = dong(r"\textbf{Thử làm trước khi xem sơ đồ nhé!}", nhan=True)
        thu.align_to([X0, 0, 0], LEFT).align_to([0, gach_3.get_y() - 0.25, 0], UP)
        # 16 "Thử làm trước khi xem sơ đồ nhé."
        doc_t(s, 16,
              (None, lambda: [hien(thu)], 0.8),
              (None, lambda: [Indicate(thu, color=VANG_DE, scale_factor=1.05)], 0.8))
        # ======== SƠ ĐỒ ý 1 (đọc chậm 0.85)
        t1 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ}", r" — ý 1: $AH\cdot AM = AK\cdot MO$")
        n1 = [nut((r"AH\cdot AM", r"= AK\cdot MO")),
              nut((r"\dfrac{AK}{MA}", r"= \dfrac{AH}{MO}")),
              nut((r"\triangle AKH", r"\backsim \triangle MAO"), ly=r"g.g"),
              nut((r"\widehat{AKH}", r"= \widehat{MAO} = 90^\circ"), (r"\widehat{KAH}", r"= \widehat{AMO}"),
                  ly=r"cùng phụ $\widehat{AOM}$"),
              khung_dk(r"HK\perp OA,\ \ MA\perp OA,\ \ MO\perp AB\ \text{(câu 2)}")]
        m1 = so_do_chuoi(n1, t1.get_bottom()[1] - 0.25, YG0 + 0.05)

        def hn(ns, ms, *ks, mui_=()):
            return [hien(ns[k]) for k in ks] + [GrowArrow(ms[x]) for x in mui_]

        # 17 "Ý thứ nhất. Muốn có a hát nhân a mờ bằng a ca nhân mờ o, ta cần tỉ số a ca trên mờ a bằng a hát trên mờ o."
        doc_t(s, 17,
              (None, lambda: [FadeOut(VGroup(dau, gach, thu), shift=UP * 0.2), hien(t1)], 0.8),
              ("muốn có", lambda: hn(n1, m1, 0) + toi(s, (AH, "vang"), (MA, "vang"), (AK, "ngoc"), (MO, "ngoc")), 0.7),
              ("tỉ số", lambda: hn(n1, m1, 1, mui_=[0]), 0.7),
              (None, lambda: toi(s), 0.3))
        # 18 "Tỉ số này có được khi tam giác a ca hát đồng dạng với tam giác mờ a o."
        doc_t(s, 18,
              ("tam giác a ca hát", lambda: hn(n1, m1, 2, mui_=[1]), 0.7))
        # 19 "Hai góc vuông là góc ca và góc a. Còn góc ca a hát bằng góc a mờ o, vì cùng phụ với góc a o mờ."
        doc_t(s, 19,
              ("hai góc vuông", lambda: toi(s, gK, gA9) + hn(n1, m1, 3, mui_=[2]), 0.7),
              ("góc ca a hát", lambda: toi(s, gA), 0.4),
              ("góc a mờ o", lambda: toi(s, gA, gM), 0.4),
              ("cùng phụ", lambda: toi(s, gA, gM, gO) + hn(n1, m1, 4, mui_=[3]), 0.7),
              (None, lambda: toi(s), 0.3))
        sd1 = VGroup(t1, *n1, *m1)
        # ======== GIẢI ý 1
        d_phu = dong(r"$\Rightarrow \widehat{KAH} = \widehat{AMO}$ (cùng phụ $\widehat{AOM}$)")
        # 20 "Bây giờ ta trình bày từ dưới lên. Tam giác a hát o vuông tại hát, nên góc o a hát cộng góc a o mờ bằng chín mươi độ."
        doc_t(s, 20,
              (None, lambda: [FadeOut(sd1, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)], 0.9),
              ("tam giác a hát o", lambda: toi(s, (h["tgAHO"], "ngoc")) + trang.them(dong(
                  r"$\triangle AHO$ vuông tại $H$ (câu 2) $\Rightarrow \widehat{OAH} + \widehat{AOM} = 90^\circ$")), 0.7),
              ("góc o a hát", lambda: toi(s, gA), 0.35),
              ("góc a o mờ", lambda: toi(s, gA, gO), 0.35))
        # 21 "Tam giác a mờ o vuông tại a, nên góc a mờ o cộng góc a o mờ bằng chín mươi độ. Suy ra góc ca a hát bằng góc a mờ o."
        doc_t(s, 21,
              (None, lambda: toi(s, (h["tgOAM"], "ngoc")) + trang.them(dong(
                  r"$\triangle AMO$ vuông tại $A$ $\Rightarrow \widehat{AMO} + \widehat{AOM} = 90^\circ$")), 0.7),
              ("góc a mờ o", lambda: toi(s, gM), 0.35),
              ("góc a o mờ", lambda: toi(s, gM, gO), 0.35),
              ("suy ra", lambda: toi(s, gA, gM) + trang.them(d_phu), 0.7))
        # 22 "Xét tam giác a ca hát và tam giác mờ a o. Có góc a ca hát bằng góc mờ a o, cùng bằng chín mươi độ. Và góc ca a hát bằng góc a mờ o."
        doc_t(s, 22,
              (None, lambda: toi(s) + trang.lat() + trang.them(dong(r"Xét $\triangle AKH$ và $\triangle MAO$ có:")), 0.8),
              ("góc a ca hát", lambda: toi(s, gK, gA9) + trang.them(dong(
                  r"$\widehat{AKH} = \widehat{MAO} = 90^\circ$", r" ($HK\perp OA$, $MA\perp OA$)", mau={0: NGOC})), 0.7),
              ("và góc ca a hát", lambda: toi(s, gA, gM) + trang.them(dong(
                  r"$\widehat{KAH} = \widehat{AMO}$", r" (chứng minh trên)", mau={0: VANG})), 0.7))
        # 23 "Suy ra tam giác a ca hát đồng dạng với tam giác mờ a o, theo trường hợp góc góc."
        doc_t(s, 23,
              (None, lambda: trang.them(dong(r"$\Rightarrow \triangle AKH \backsim \triangle MAO$ (g.g)")), 0.7))
        # 24 "Nên a ca trên mờ a bằng a hát trên mờ o. Vậy a hát nhân a mờ bằng a ca nhân mờ o."
        doc_t(s, 24,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow \dfrac{AK}{MA} = \dfrac{AH}{MO}$")), 0.7),
              ("a ca trên", lambda: toi(s, (AK, "vang"), (MA, "vang")), 0.35),
              ("a hát trên", lambda: toi(s, (AK, "vang"), (MA, "vang"), (AH, "ngoc"), (MO, "ngoc")), 0.35),
              ("vậy", lambda: toi(s, (AH, "vang"), (MA, "vang"), (AK, "ngoc"), (MO, "ngoc")) + trang.them(
                  dong(KQ1, khung=True)), 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 5 — Câu 3 ý 2 (25–39)
VIS_3 = VE1 + ["vuong_H", "vach_H", "N", "vach_N", "HK", "K", "vuong_K"]
GIU_5 = [k for k in VIS_3 if k not in ("HK", "vuong_K")]


class Canh5(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h1 = hinh(P_O2, "c")
        h = hinh(P_O2, "c2")
        O, M, A, B, H, N, K, E = (h[t] for t in "OMABHNKE")
        MA, MO, AB, OA, AH, AK, HK, ON, BK, NM = (h[k] for k in
                                                ["MA", "MO", "AB", "OA", "AH", "AK", "HK", "ON", "BK", "NM"])
        s.add(*[h1[k] for k in VIS_3])
        dau = dau_cau(Y_DAU, *DAU_3)
        gach = gach_duoi(dau)
        kq1 = dong(KQ1, khung=True)
        trang = dung_trang([kq1], gach.get_y() - 0.18)
        trang.ghim.append(kq1)
        s.add(dau, gach, kq1)
        gKAB, gNMO = (h["gKAH"], "vang"), (h["gAMO"], "vang")
        gABK, gMON = (h["gABK"], "ngoc"), (h["gMON"], "ngoc")
        gEOK, gOKE, gOEK = (h["gEOK"], "vang"), (h["gOKE"], "ngoc"), (h["gOEK"], "vang")
        gAOM = (h["gAOM"], "vang")
        tOEK = (h["tgOEK"], "vang")

        def bo_hk():
            return [FadeOut(h1["HK"]), FadeOut(h1["vuong_K"])] + [Transform(h1[k], h[k]) for k in GIU_5]

        def doi_hinh():
            s.remove(*[h1[k] for k in GIU_5])
            s.add(*[h[k] for k in GIU_5])
            return toi(s, ON, ve=[ON])

        # 25 "Ý thứ hai, chứng minh o nờ vuông góc với bê ca. Gọi e là giao điểm của o nờ và bê ca. Ta sẽ chứng minh góc o e ca bằng chín mươi độ."
        doc_t(s, 25,
              (None, bo_hk, 0.7),
              ("o nờ vuông góc", doi_hinh, 0.6),
              ("bê ca", lambda: toi(s, ON, BK, ve=[BK]), 0.6),
              ("gọi e", lambda: toi(s, E, ra=[E]) + trang.them(dong(
                  r"Gọi $E$ là giao điểm của $ON$ và $BK$; cần chứng minh $\widehat{OEK} = 90^\circ$.")), 0.7),
              ("góc o e ca", lambda: toi(s, gOEK), 0.5),
              (None, lambda: toi(s), 0.3))
        # ======== SƠ ĐỒ trang 1 (đọc chậm 0.85)
        t1 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ}", r" — ý 2, trang 1")
        n1 = [nut((r"ON\perp BK", r"\Leftarrow \widehat{OEK} = 90^\circ")),
              nut((r"\widehat{EOK} + \widehat{OKE}", r"= 90^\circ"), ly=r"tổng ba góc của $\triangle OEK$"),
              nut((r"\widehat{EOK}", r"= \widehat{AOM} - \widehat{MON}"), (r"\widehat{OKE}", r"= \widehat{KAB} + \widehat{ABK}"),
                  ly=r"$\widehat{OKE}$ là góc ngoài của $\triangle AKB$"),
              khung_dk(r"\widehat{AOM} + \widehat{KAB} = 90^\circ;\ \ \text{cần } \widehat{ABK} = \widehat{MON}")]
        m1 = so_do_chuoi(n1, t1.get_bottom()[1] - 0.25, YG0 + 0.05)
        t2 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ}", r" — ý 2, trang 2")
        n2 = [nut((r"\widehat{ABK}", r"= \widehat{MON}")),
              nut((r"\triangle AKB", r"\backsim \triangle MNO"), ly=r"c.g.c"),
              nut((r"\dfrac{AK}{AB}", r"= \dfrac{MN}{MO}"), (r"\widehat{KAB}", r"= \widehat{NMO}"),
                  ly=r"$AB = 2AH$, $AM = 2MN$"),
              khung_dk(r"AH\cdot AM = AK\cdot MO,\ \ \widehat{KAH} = \widehat{AMO}\ \text{(ý 1)}")]
        m2 = so_do_chuoi(n2, t2.get_bottom()[1] - 0.25, YG0 + 0.05)

        def hn(ns, ms, *ks, mui_=()):
            return [hien(ns[k]) for k in ks] + [GrowArrow(ms[x]) for x in mui_]

        # 26 "Trong tam giác o e ca, góc o e ca bằng chín mươi độ khi tổng hai góc còn lại bằng chín mươi độ."
        doc_t(s, 26,
              (None, lambda: [FadeOut(VGroup(dau, gach, *trang.dong), shift=UP * 0.2), hien(t1)] + hn(n1, m1, 0), 0.9),
              ("tam giác o e ca", lambda: toi(s, tOEK), 0.5),
              ("tổng hai góc", lambda: toi(s, gEOK, gOKE) + hn(n1, m1, 1, mui_=[0]), 0.7),
              (None, lambda: toi(s), 0.3))
        # 27 "Góc e o ca bằng góc a o mờ trừ góc mờ o nờ. Góc o ca e là góc ngoài của tam giác a ca bê. Nó bằng góc ca a bê cộng góc a bê ca."
        doc_t(s, 27,
              ("góc e o ca", lambda: toi(s, gEOK) + hn(n1, m1, 2, mui_=[1]), 0.6),
              ("góc a o mờ", lambda: toi(s, gAOM), 0.4),
              ("góc mờ o nờ", lambda: toi(s, gAOM, gMON), 0.4),
              ("góc o ca e", lambda: toi(s, gOKE), 0.4),
              ("tam giác a ca bê", lambda: toi(s, gOKE, (h["tgAKB"], "ngoc")), 0.5),
              ("góc ca a bê", lambda: toi(s, gOKE, gKAB), 0.4),
              ("góc a bê ca", lambda: toi(s, gOKE, gKAB, gABK), 0.4))
        # 28 "Mà góc a o mờ cộng góc ca a bê bằng chín mươi độ. Nên chỉ cần góc a bê ca bằng góc mờ o nờ."
        doc_t(s, 28,
              ("góc a o mờ", lambda: toi(s, gAOM, gKAB, (h["tgAHO"], "ngoc")) + hn(n1, m1, 3, mui_=[2]), 0.7),
              ("chỉ cần", lambda: toi(s, gABK, gMON), 0.5),
              (None, lambda: toi(s), 0.3))
        sd1 = VGroup(t1, *n1, *m1)
        # 29 "Điều đó có được khi tam giác a ca bê đồng dạng với tam giác mờ nờ o, theo trường hợp cạnh góc cạnh."
        doc_t(s, 29,
              (None, lambda: [FadeOut(sd1, shift=UP * 0.2), hien(t2)] + hn(n2, m2, 0), 0.9),
              ("tam giác a ca bê", lambda: hn(n2, m2, 1, mui_=[0]), 0.7))
        # 30 "Ta cần tỉ số a ca trên a bê bằng mờ nờ trên mờ o, và góc ca a bê bằng góc nờ mờ o. Hai điều này có từ ý thứ nhất, vì a bê bằng hai a hát, a mờ bằng hai mờ nờ."
        doc_t(s, 30,
              ("tỉ số", lambda: toi(s, (AK, "vang"), (AB, "vang"), (NM, "ngoc"), (MO, "ngoc")) + hn(n2, m2, 2, mui_=[1]), 0.7),
              ("và góc ca a bê", lambda: toi(s, gKAB, gNMO), 0.5),
              ("hai điều này", lambda: toi(s) + hn(n2, m2, 3, mui_=[2]), 0.7),
              ("a bê bằng hai a hát", lambda: toi(s, (AH, "vang"), (h["HB"], "vang")), 0.4),
              ("a mờ bằng hai mờ nờ", lambda: toi(s, (h["AN"], "ngoc"), (NM, "ngoc")), 0.4),
              (None, lambda: toi(s), 0.3))
        len_ = [2, 1, 0]
        # 31 "Nhìn vào sơ đồ, đi từ trên xuống giúp ta tìm ra hướng giải, còn đi từ dưới lên là cách ta trình bày."
        doc_t(s, 31,
              ("từ trên xuống", lambda: [LaggedStart(*[Indicate(n[0], color=VANG_DE, scale_factor=1.05)
                                                        for n in n2[:-1]], lag_ratio=0.2)], 1.4),
              ("từ dưới lên", lambda: [LaggedStart(*[ShowPassingFlash(
                  m2[x].copy().set_color(VANG_DE).set_stroke(width=5), time_width=0.6) for x in len_], lag_ratio=0.25)], 1.5))
        sd2 = VGroup(t2, *n2, *m2)
        # ======== GIẢI ý 2
        d_ti = dong(r"$\Rightarrow AB\cdot MN = AK\cdot MO \Rightarrow \dfrac{AK}{AB} = \dfrac{MN}{MO}$")
        d_gb = dong(r"$\Rightarrow \triangle AKB \backsim \triangle MNO$ (c.g.c) $\Rightarrow \widehat{ABK} = \widehat{MON}$")

        def ve_lai():
            a = [FadeOut(sd2, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)]
            trang.dong = [kq1]
            trang._y = None
            a += [FadeIn(kq1)]
            return a

        # 32 "Bây giờ ta trình bày từ dưới lên. Hát là trung điểm của a bê, nên a bê bằng hai a hát. Nờ là trung điểm của a mờ, nên a mờ bằng hai mờ nờ."
        doc_t(s, 32,
              (None, ve_lai, 0.9),
              ("hát là trung điểm", lambda: toi(s, (AH, "vang"), (h["HB"], "vang")) + trang.them(dong(
                  r"$AB = 2AH$ ($H$ trung điểm $AB$), $AM = 2MN$ ($N$ trung điểm $AM$)")), 0.7),
              ("nờ là trung điểm", lambda: toi(s, (h["AN"], "ngoc"), (NM, "ngoc")), 0.4),
              (None, lambda: toi(s), 0.3))
        # 33 "Từ ý thứ nhất, a hát nhân a mờ bằng a ca nhân mờ o. Suy ra a bê nhân mờ nờ bằng a ca nhân mờ o. Nên a ca trên a bê bằng mờ nờ trên mờ o."
        doc_t(s, 33,
              ("từ ý thứ nhất", lambda: [Indicate(kq1, color=VANG_DE, scale_factor=1.04)], 0.7),
              ("suy ra", lambda: toi(s, (AB, "vang"), (NM, "vang"), (AK, "ngoc"), (MO, "ngoc")) + trang.them(d_ti), 0.7),
              ("nên a ca trên", lambda: toi(s, (AK, "vang"), (AB, "vang"), (NM, "ngoc"), (MO, "ngoc")), 0.4),
              (None, lambda: toi(s), 0.3))
        # 34 "Xét tam giác a ca bê và tam giác mờ nờ o. Có góc ca a bê bằng góc nờ mờ o, chứng minh ở ý thứ nhất. Và a ca trên a bê bằng mờ nờ trên mờ o."
        doc_t(s, 34,
              (None, lambda: trang.lat(giu=[d_ti]) + trang.them(dong(r"Xét $\triangle AKB$ và $\triangle MNO$ có:")), 0.8),
              ("góc ca a bê", lambda: toi(s, gKAB, gNMO) + trang.them(dong(
                  r"$\widehat{KAB} = \widehat{NMO}$", r" (vì $\widehat{KAH} = \widehat{AMO}$, ý 1)", mau={0: VANG})), 0.7),
              ("và a ca trên", lambda: toi(s, gKAB, gNMO) + trang.them(dong(
                  r"$\dfrac{AK}{AB} = \dfrac{MN}{MO}$ (chứng minh trên)")), 0.7))
        # 35 "Suy ra tam giác a ca bê đồng dạng với tam giác mờ nờ o, theo trường hợp cạnh góc cạnh. Nên góc a bê ca bằng góc mờ o nờ."
        doc_t(s, 35,
              (None, lambda: toi(s) + trang.them(d_gb), 0.8),
              ("nên góc a bê ca", lambda: toi(s, gABK), 0.4),
              ("góc mờ o nờ", lambda: toi(s, gABK, gMON), 0.4),
              (None, lambda: toi(s), 0.3))
        # 36 "Góc o ca e là góc ngoài của tam giác a ca bê. Nên góc o ca e bằng góc ca a bê cộng góc a bê ca."
        doc_t(s, 36,
              (None, lambda: trang.lat(giu=[d_gb]) + trang.them(dong(
                  r"$\widehat{OKE} = \widehat{KAB} + \widehat{ABK}$ (góc ngoài của $\triangle AKB$)")), 0.8),
              ("góc o ca e", lambda: toi(s, gOKE, (h["tgAKB"], "ngoc")), 0.5),
              ("nên góc o ca e", lambda: toi(s, gOKE), 0.3),
              ("góc ca a bê", lambda: toi(s, gOKE, gKAB), 0.35),
              ("góc a bê ca", lambda: toi(s, gOKE, gKAB, gABK), 0.35))
        # 37 "Góc e o ca bằng góc a o mờ trừ góc mờ o nờ."
        doc_t(s, 37,
              (None, lambda: toi(s, gEOK) + trang.them(dong(r"$\widehat{EOK} = \widehat{AOM} - \widehat{MON}$")), 0.7),
              ("góc a o mờ", lambda: toi(s, gEOK, gAOM), 0.35),
              ("góc mờ o nờ", lambda: toi(s, gEOK, gAOM, gMON), 0.35))
        d_tong = dong(r"$\Rightarrow \widehat{EOK} + \widehat{OKE} = \widehat{AOM} + \widehat{KAB} = \widehat{AOH} + \widehat{OAH}$")
        d_90 = dong(r"$= 90^\circ$ ($\triangle AHO$ vuông tại $H$)")
        # 38 "Cộng lại, tổng hai góc e o ca và o ca e, bằng tổng của góc a o mờ và góc ca a bê. Tức là bằng góc a o hát cộng góc o a hát. Bằng chín mươi độ."
        doc_t(s, 38,
              (None, lambda: toi(s, gEOK, gOKE) + trang.them(d_tong), 0.8),
              ("góc a o mờ và", lambda: toi(s, gAOM, gKAB), 0.4),
              ("góc a o hát", lambda: toi(s, (h["tgAHO"], "ngoc"), gAOM, gKAB), 0.5),
              ("bằng chín mươi", lambda: trang.them(d_90), 0.6))
        # 39 "Do đó góc o e ca bằng chín mươi độ. Vậy o nờ vuông góc với bê ca."
        doc_t(s, 39,
              (None, lambda: toi(s, tOEK, gOEK) + trang.lat(giu=[d_tong, d_90]) + trang.them(
                  dong(r"$\Rightarrow \widehat{OEK} = 90^\circ$ (tổng ba góc của $\triangle OEK$)")), 0.8),
              ("vậy", lambda: toi(s, (ON, "vang"), (BK, "vang"), ve=[h["vuong_E"]]) + trang.them(
                  dong(r"Vậy $ON\perp BK$.", khung=True)), 0.8),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)
