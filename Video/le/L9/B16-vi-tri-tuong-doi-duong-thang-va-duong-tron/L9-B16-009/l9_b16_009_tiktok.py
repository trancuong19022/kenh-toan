r"""L9-B16-009 — bản DỌC khung TikTok (như L9-B16-007). Đề: S ngoài (O; R), tiếp tuyến SA, dây AB ⊥ OS tại H, đường kính AD,
SD cắt (O) tại C; SB tiếp tuyến, A, H, C, S cùng thuộc một đường tròn; HB phân giác ∠DHC; OS = 2R → viên phân AB.
Mục lục (câu đọc → am-thanh\loi-doc.txt; kịch bản: kich-ban.md — NHÁP, Claude tự dựng theo lời thầy 2026-12-17):
  Canh1  đề + vẽ hình                                                                  01–05
  Canh2  câu a (trung trực, c.c.c → tiếp tuyến; trung tuyến ứng cạnh huyền → 4 điểm)    06–14
  Canh3  câu b (g.g, g.g, c.g.c → ∠SHC = ∠SDO; tương tự ∠OHD = ∠ODS; trừ góc)            15–27
  Canh4  câu c (tô viên phân → thử làm → hướng làm → sơ đồ 2 trang → giải)              28–41
Lệnh (trong thư mục này, R = ..\..\..\..\..\render.ps1):  R l9_b16_009_tiktok.py -ql -canh 1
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
cau_hinh_ngang(__file__)                         # LoiDoc → am-thanh của BÀI NÀY (sau import 007)
config.frame_size = (1080, 1920) if _b1._cao_px >= 1080 else (270, 480)
config.frame_width, config.frame_height = RONG_TT, CAO_TT
_b1._MOC = None
MathTex.set_default(tex_template=tex_template)

VANG, NGOC = QUANG_MAU["vang"], QUANG_MAU["ngoc"]
S3 = np.sqrt(3)
_, _, YG0, YG1 = vung_giai()

# ---------------------------------------------------------------- hình (O trái, S phải, OS nằm ngang, OS = 2R đúng số đo)
R_ = 1.5
TEN = "OSABHDCIK"


def diem(pO, r=R_):
    pO = np.asarray(pO, dtype=float)
    pS = pO + RIGHT * 2 * r
    pA, pB = pO + r * np.array([0.5, S3 / 2, 0.0]), pO + r * np.array([0.5, -S3 / 2, 0.0])
    pH = pO + RIGHT * r / 2
    pD = 2 * pO - pA
    pC = giao_tron(pS, pD, pO, r)
    return dict(O=pO, S=pS, A=pA, B=pB, H=pH, D=pD, C=pC, I=(pA + pS) / 2, K=pO + RIGHT * r)


_e = diem(ORIGIN)
R_I = np.linalg.norm(_e["A"] - _e["S"]) / 2
TREN_I = _e["I"][1] + R_I                       # đỉnh đường tròn (I) trên O
O_X = X0 + 0.35 + R_
P_O = np.array([O_X, Y0 + 0.45 + R_, 0.0])
P_O2 = np.array([O_X, YG1 - 0.4 - TREN_I, 0.0])
Y_DAU = P_O2[1] - R_ - 0.5


def hinh(pO=P_O, r=R_):
    P = diem(pO, r)
    h = {}
    for t in TEN:
        h[t] = Diem(t, P[t], UP)
    O, S, A, B, H, D, C, I, K = (h[t] for t in TEN)
    h["(O)"] = duong_tron(O, r)
    h["(I)"] = DashedVMobject(duong_tron(I, R_I * r / R_), num_dashes=80).set_z_index(h["(O)"].z_index)
    for t in ["SA", "SB", "OS", "AB", "OA", "OB", "AD", "SD", "AC", "HC", "HD", "OD", "AH", "HB", "SH", "OH", "SC",
              "IA", "IS", "IH", "IC", "AK", "OK", "CD"]:
        h[t] = doan(h[t[0]], h[t[1]])
    h["vuong_A"] = goc_vuong(A, S, O, a=A_VUONG)
    h["vuong_B"] = goc_vuong(B, S, O, a=A_VUONG)
    h["vuong_H"] = goc_vuong(H, S, A, a=A_VUONG)
    h["vuong_C"] = goc_vuong(C, A, S, a=A_VUONG)
    h["vach_AB"] = VGroup(vach_bang(P["H"], P["A"], OUT, 1), vach_bang(P["H"], P["B"], OUT, 1))
    h["vach_SA"] = VGroup(vach_bang(P["S"], P["A"], OUT, 2), vach_bang(P["S"], P["B"], OUT, 2))
    h["vach_I"] = VGroup(vach_bang(P["I"], P["A"], OUT, 3), vach_bang(P["I"], P["S"], OUT, 3))
    # góc
    h["gS1"] = GocSang(A, S, O, r=0.6)
    h["gSHA"] = GocSang(S, H, A)
    h["gSAO"] = GocSang(S, A, O)
    h["gS2"] = GocSang(A, S, D, r=0.75)
    h["gSCA"] = GocSang(S, C, A)
    h["gSAD"] = GocSang(S, A, D)
    h["gS3"] = GocSang(O, S, D, r=0.9)
    h["gSHC"] = GocSang(S, H, C, r=0.32)
    h["gSDO"] = GocSang(S, D, O, r=0.4)
    h["gO4"] = GocSang(A, O, S, r=0.4)
    h["gOHA"] = GocSang(O, H, A)
    h["gOAS"] = GocSang(O, A, S)
    h["gO5"] = GocSang(D, O, S, r=0.4)
    h["gOHD"] = GocSang(O, H, D, r=0.32, so_cung=2)
    h["gODS"] = GocSang(O, D, S, r=0.55, so_cung=2)
    h["gBHC"] = GocSang(B, H, C, r=0.36)
    h["gBHD"] = GocSang(D, H, B, r=0.36)
    h["gACD"] = GocSang(A, C, D)
    h["gAOS"] = GocSang(A, O, S, r=0.4)
    h["gAOB"] = GocSang(A, O, B, r=0.32)
    # tam giác
    h["tgOAB"] = HinhSang(O, A, B, canh=[h["OA"], h["AB"], h["OB"]], to=0.42)
    h["tgOAS"] = HinhSang(O, A, S, canh=[h["OA"], h["SA"], h["OS"]], to=0.42)
    h["tgOBS"] = HinhSang(O, B, S, canh=[h["OB"], h["SB"], h["OS"]], to=0.42)
    h["tgACS"] = HinhSang(A, C, S, canh=[h["AC"], h["SC"], h["SA"]], to=0.42)
    h["tgAHS"] = HinhSang(A, H, S, canh=[h["AH"], h["SH"], h["SA"]], to=0.42)
    h["tgOAK"] = HinhSang(O, A, K, canh=[h["OA"], h["AK"], h["OK"]], to=0.42)
    # viên phân, quạt (câu c)
    cung = Arc(radius=r, start_angle=-PI / 3, angle=2 * PI / 3, arc_center=P["O"])
    vp = VMobject(stroke_width=0, fill_color=NGOC, fill_opacity=0.42)
    vp.start_new_path(P["B"])
    vp.append_points(cung.points)
    vp.add_line_to(P["B"])
    h["vienphan"] = vp.set_z_index(-2)
    h["quat"] = Sector(radius=r, start_angle=-PI / 3, angle=2 * PI / 3, arc_center=P["O"], stroke_width=0,
                       fill_color=VANG, fill_opacity=0.36).set_z_index(-2)
    h["cungAB"] = cung.copy().set_stroke(TRANG, NET2).set_z_index(h["AB"].z_index)
    net_ = ["(O)", "(I)", "SA", "SB", "OS", "AB", "AD", "SD", "AC", "HC", "HD", "IH", "IC", "AK", "OB", "vuong_A",
            "vuong_B", "vuong_H", "vuong_C", "vach_AB", "vach_SA", "vach_I"]
    h["_net_nhan"] = [h[x] for x in net_]
    h["_diem_nhan"] = [h[t] for t in TEN]
    h["_bao_cao_nhan"] = dat_nhan_toi_uu(h["_diem_nhan"], h["_net_nhan"], khe=0.1)
    return h


Y_HINH_TREN = P_O[1] + R_ + 0.4
VE1 = ["(O)", "O", "S", "SA", "OA", "vuong_A", "A", "AB", "B", "OS", "H", "vuong_H", "AD", "D", "SD", "C", "SB"]


def khoi_chu():
    return khoi_de(
        [r" Cho điểm $S$ nằm ngoài $(O; R)$, kẻ $SA$ là tiếp tuyến ($A$ là tiếp điểm), kẻ dây $AB$ vuông góc với đoạn"
         r" thẳng $OS$ tại $H$.",
         r" Kẻ $AD$ là đường kính của $(O)$, $SD$ cắt $(O)$ tại $C$."],
        [("a)", r"Chứng minh: $SB$ là tiếp tuyến của $(O)$ và $A, H, C, S$ cùng thuộc một đường tròn."),
         ("b)", r"Chứng minh $HB$ là tia phân giác của $\widehat{DHC}$."),
         ("c)", r"Giả sử $OS = 2R$. Tính diện tích hình viên phân giới hạn bởi dây $AB$ và cung nhỏ $AB$.")],
        Y_HINH_TREN + 0.3)


DAU_A = (r"\textbf{a)}", r" Chứng minh $SB$ là tiếp tuyến và $A, H, C, S$ cùng thuộc một đường tròn.")
DAU_B = (r"\textbf{b)}", r" Chứng minh $HB$ là tia phân giác của $\widehat{DHC}$.")
DAU_C = (r"\textbf{c)}", r" $OS = 2R$. Tính diện tích hình viên phân giới hạn bởi dây $AB$ và cung nhỏ $AB$.")


def dong_a2():
    return [pp(r" tạo hai tam giác vuông chung cạnh huyền $AS$."),
            dong(r"$\widehat{ACD} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) $\Rightarrow \widehat{ACS} = 90^\circ$"),
            dong(r"$AH\perp OS \Rightarrow \widehat{AHS} = 90^\circ$"),
            dong(r"Gọi $I$ là trung điểm $AS$ $\Rightarrow IC = IH = IA = IS$ (trung tuyến ứng với cạnh huyền)"),
            dong(r"Vậy $A, H, C, S$ cùng thuộc đường tròn tâm $I$, đường kính $AS$.", khung=True)]


def dong_b_cuoi():
    return [dong(r"$\Rightarrow \widehat{SHC} = \widehat{SDO}$ \hfill (3)"),
            dong(r"$\Rightarrow \widehat{OHD} = \widehat{ODS}$ \hfill (4)"),
            dong(r"$\Rightarrow \widehat{SHC} = \widehat{OHD}$ (cùng bằng $\widehat{ODS}$)"),
            dong(r"$\Rightarrow \widehat{BHC} = 90^\circ - \widehat{SHC} = 90^\circ - \widehat{OHD} = \widehat{BHD}$"),
            dong(r"Vậy $HB$ là tia phân giác của $\widehat{DHC}$.", khung=True)]


# ================================================================ CẢNH 1 — Đề + vẽ hình (01–05)
class Canh1(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        de, ca, cb, cc = khoi_chu()
        h = hinh()
        O, S, A, B, H, D, C, I, K = (h[t] for t in TEN)
        tron, SA, SB, OS, AB, OA, AD, SD, HB, HC, HD = (h[k] for k in
                                                       ["(O)", "SA", "SB", "OS", "AB", "OA", "AD", "SD", "HB", "HC", "HD"])
        # 01 "Đề bài như sau. Cho điểm ét nằm ngoài đường tròn tâm o, bán kính rờ. Kẻ ét a là tiếp tuyến, a là tiếp điểm. Kẻ dây a bê vuông góc với đoạn thẳng o ét tại hát."
        doc_t(s, 1,
              (None, [hien(VGroup(de[0], de[1]))], 1.0),
              ("điểm ét", lambda: toi(s, S, ra=[S]), 0.4),
              ("tâm o", lambda: toi(s, O, ra=[O]), 0.4),
              ("bán kính rờ", lambda: toi(s, tron, ve=[tron]), 0.9),
              ("ét a là", lambda: toi(s, SA, ve=[SA], ra=[A]), 0.6),
              ("tiếp điểm", lambda: toi(s, SA, OA, ve=[OA, h["vuong_A"]]), 0.6),
              ("dây a bê", lambda: toi(s, AB, ve=[AB], ra=[B]), 0.6),
              ("đoạn thẳng o ét", lambda: toi(s, AB, OS, ve=[OS]), 0.6),
              ("tại hát", lambda: toi(s, H, ra=[H], ve=[h["vuong_H"]]), 0.4),
              (None, lambda: toi(s), 0.3))
        # 02 "Kẻ a đê là đường kính của đường tròn o, ét đê cắt đường tròn o tại xê."
        doc_t(s, 2,
              (None, lambda: [hien(de[2])], 0.7),
              ("a đê", lambda: toi(s, AD, ve=[AD], ra=[D]), 0.6),
              ("ét đê", lambda: toi(s, SD, ve=[SD]), 0.6),
              ("tại xê", lambda: toi(s, C, ra=[C]), 0.4),
              (None, lambda: toi(s), 0.3))
        # 03 "Câu a, chứng minh ét bê là tiếp tuyến của đường tròn o, và bốn điểm a, hát, xê, ét cùng thuộc một đường tròn."
        doc_t(s, 3,
              (None, [hien(ca)], 0.8),
              ("ét bê", lambda: toi(s, (SB, "vang"), ve=[SB]), 0.6),
              ("bốn điểm", lambda: toi(s, A, H, C, S), 0.5),
              (None, lambda: toi(s), 0.3))
        # 04 "Câu bê, chứng minh hát bê là tia phân giác của góc đê hát xê."
        doc_t(s, 4,
              (None, [hien(cb)], 0.8),
              ("hát bê", lambda: toi(s, (HB, "vang")), 0.4),
              ("góc đê hát xê", lambda: toi(s, (HB, "vang"), (h["gBHC"], "ngoc"), (h["gBHD"], "ngoc"), ve=[HC, HD]), 0.7),
              (None, lambda: toi(s) + [FadeOut(HC), FadeOut(HD)], 0.4))
        # 05 "Câu xê, giả sử o ét bằng hai rờ. Tính diện tích hình viên phân giới hạn bởi dây a bê và cung nhỏ a bê."
        doc_t(s, 5,
              (None, [hien(cc)], 0.8),
              ("o ét bằng", lambda: toi(s, (OS, "vang")), 0.4),
              ("hình viên phân", lambda: toi(s) + [FadeIn(h["vienphan"])], 0.6),
              ("dây a bê", lambda: toi(s, (AB, "vang")), 0.35),
              ("cung nhỏ a bê", lambda: toi(s, (AB, "vang"), (h["cungAB"], "vang")), 0.5),
              (None, lambda: toi(s) + [FadeOut(h["vienphan"])], 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 2 — Câu a (06–14)
class Canh2(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        chu1 = khoi_chu()
        h1 = hinh()
        s.add(chu1, *[h1[k] for k in VE1])
        h = hinh(P_O2)
        DICH = P_O2 - P_O
        O, S, A, B, H, D, C, I = (h[t] for t in "OSABHDCI")
        SA, SB, OS, AB, OA, OB, AH, HB, AC, SC, IA, IS, IH, IC = (h[k] for k in
            ["SA", "SB", "OS", "AB", "OA", "OB", "AH", "HB", "AC", "SC", "IA", "IS", "IH", "IC"])
        dau = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau)
        trang = Trang(gach.get_y() - 0.18, YG0)
        a2 = dong_a2()

        def doi_canh():
            return [FadeOut(chu1, shift=UP * 0.3), *[h1[k].animate.shift(DICH) for k in VE1], ten_xuong_day(khung)]

        def thay_hinh():
            s.remove(*[h1[k] for k in VE1])
            s.add(*[h[k] for k in VE1])
            return [hien(dau), Create(gach)]

        tOAB, tOAS, tOBS = (h["tgOAB"], "vang"), (h["tgOAS"], "vang"), (h["tgOBS"], "ngoc")
        # 06 "Câu a. Ý thứ nhất, tam giác o a bê cân tại o, vì o a bằng o bê. Đường cao o hát cũng là đường trung tuyến, nên hát là trung điểm của a bê."
        doc_t(s, 6,
              (None, doi_canh, 1.0),
              (None, thay_hinh, 0.7),
              ("tam giác o a bê", lambda: toi(s, tOAB, ve=[OB]) + trang.them(dong(
                  r"$OA = OB$ $\Rightarrow \triangle OAB$ cân tại $O$; đường cao $OH$ cũng là trung tuyến")), 0.8),
              ("đường cao o hát", lambda: toi(s, tOAB, (h["OH"], "ngoc")), 0.4),
              ("trung điểm", lambda: toi(s, H, ve=[h["vach_AB"]]) + trang.them(dong(r"$\Rightarrow H$ là trung điểm của $AB$")), 0.7))
        # 07 "Suy ra o ét là đường trung trực của a bê, nên ét a bằng ét bê."
        doc_t(s, 7,
              (None, lambda: toi(s, (OS, "vang"), AB) + trang.them(dong(
                  r"$\Rightarrow OS$ là đường trung trực của $AB$ $\Rightarrow SA = SB$")), 0.8),
              ("ét a bằng", lambda: toi(s, (SA, "ngoc"), (SB, "ngoc"), ve=[h["vach_SA"]]), 0.5))
        # 08 "Xét tam giác o a ét và tam giác o bê ét, có o a bằng o bê, ét a bằng ét bê, cạnh o ét chung. Nên hai tam giác bằng nhau, theo trường hợp cạnh, cạnh, cạnh."
        doc_t(s, 8,
              (None, lambda: toi(s, tOAS, tOBS) + trang.them(dong(
                  r"$\triangle OAS = \triangle OBS$ (c.c.c: $OA = OB$, $SA = SB$, $OS$ chung)")), 0.8),
              ("o a bằng o bê", lambda: toi(s, OA, OB), 0.35),
              ("ét a bằng ét bê", lambda: toi(s, OA, OB, SA, SB), 0.35),
              ("cạnh o ét chung", lambda: toi(s, OA, OB, SA, SB, (OS, "vang")), 0.35),
              ("bằng nhau", lambda: toi(s, tOAS, tOBS), 0.4))
        # 09 "Suy ra góc o bê ét bằng góc o a ét, bằng chín mươi độ. Vậy ét bê vuông góc với o bê tại bê, nên ét bê là tiếp tuyến của đường tròn o."
        doc_t(s, 9,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow \widehat{OBS} = \widehat{OAS} = 90^\circ$")), 0.7),
              ("góc o bê ét", lambda: toi(s, (h["gOAS"], "ngoc"), ve=[h["vuong_B"]]), 0.5),
              ("vậy ét bê", lambda: toi(s, (SB, "vang"), OB) + trang.them(dong(
                  r"Vậy $SB\perp OB$ tại $B$ nên $SB$ là tiếp tuyến của $(O)$.", khung=True)), 0.8),
              (None, lambda: toi(s), 0.4))
        tACS, tAHS = (h["tgACS"], "vang"), (h["tgAHS"], "ngoc")
        # 10 "Ý thứ hai, ta tạo hai tam giác vuông có chung cạnh huyền a ét."
        doc_t(s, 10,
              (None, lambda: [FadeOut(h["vach_AB"]), FadeOut(h["vach_SA"])] + trang.lat() + trang.them(a2[0]), 0.9),
              ("cạnh huyền a ét", lambda: toi(s, (SA, "vang")), 0.4))
        # 11 "Góc a xê đê bằng chín mươi độ, vì là góc nội tiếp chắn nửa đường tròn, nên góc a xê ét cũng bằng chín mươi độ. Tam giác a xê ét vuông tại xê."
        doc_t(s, 11,
              (None, lambda: toi(s, (h["gACD"], "vang"), ve=[AC]) + trang.them(a2[1]), 0.8),
              ("nửa đường tròn", lambda: toi(s, (h["gACD"], "vang"), h["AD"]), 0.4),
              ("góc a xê ét", lambda: toi(s, ve=[h["vuong_C"]]), 0.4),
              ("tam giác a xê ét", lambda: toi(s, tACS), 0.4))
        # 12 "Lại có a hát vuông góc với o ét, nên tam giác a hát ét vuông tại hát."
        doc_t(s, 12,
              (None, lambda: trang.them(a2[2]), 0.7),
              ("a hát vuông góc", lambda: toi(s, AH, OS), 0.4),
              ("tam giác a hát ét", lambda: toi(s, tAHS), 0.4))
        # 13 "Gọi i là trung điểm của a ét. Theo tính chất đường trung tuyến ứng với cạnh huyền, i xê bằng i hát bằng i a bằng i ét."
        doc_t(s, 13,
              (None, lambda: toi(s) + trang.them(a2[3]), 0.8),
              ("gọi i", lambda: toi(s, I, ra=[I], ve=[h["vach_I"]]), 0.5),
              ("i xê bằng", lambda: toi(s, (IC, "vang"), ve=[IC]), 0.5),
              ("i hát bằng", lambda: toi(s, (IC, "vang"), (IH, "vang"), ve=[IH]), 0.5),
              ("i a bằng", lambda: toi(s, (IC, "vang"), (IH, "vang"), (IA, "vang")), 0.3),
              ("i ét", lambda: toi(s, (IC, "vang"), (IH, "vang"), (IA, "vang"), (IS, "vang")), 0.3))
        # 14 "Vậy bốn điểm a, hát, xê, ét cùng thuộc đường tròn tâm i, đường kính a ét."
        doc_t(s, 14,
              (None, lambda: toi(s) + trang.them(a2[4]), 0.8),
              ("bốn điểm", lambda: toi(s, A, H, C, S), 0.4),
              ("đường tròn tâm i", lambda: toi(s, I, h["(I)"], ve=[h["(I)"]]), 1.0),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 3 — Câu b (15–27)
VIS_A = VE1 + ["OB", "vuong_B", "AC", "vuong_C", "I", "IC", "IH", "vach_I", "(I)"]


class Canh3(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2)
        O, S, A, B, H, D, C = (h[t] for t in "OSABHDC")
        SA, SH, SO, SC, SD, OH, OD, HC, HD, HB, OS = (h[k] for k in
            ["SA", "SH", "OS", "SC", "SD", "OH", "OD", "HC", "HD", "HB", "OS"])
        SO = h["OS"]
        s.add(*[h[k] for k in VIS_A])
        dau_a = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau_a)
        cu = dung_trang(dong_a2(), gach.get_y() - 0.18)
        s.add(dau_a, gach, *cu.dong)
        dau = dau_cau(Y_DAU, *DAU_B)
        gach_b = gach_duoi(dau)
        trang = Trang(gach_b.get_y() - 0.18, YG0)
        g = {k: h[k] for k in h if k.startswith("g")}
        V = lambda k: (g[k], "vang")
        N = lambda k: (g[k], "ngoc")

        def mo_cau_b():
            return [FadeOut(VGroup(dau_a, *cu.dong), shift=UP * 0.2), Transform(gach, gach_b),
                    *[FadeOut(h[k]) for k in ["I", "IC", "IH", "vach_I", "(I)", "vuong_C"]]]

        # 15 "Câu bê. Vì hát bê vuông góc với o ét, để có góc bê hát xê bằng góc bê hát đê, ta chỉ cần chứng minh góc ét hát xê bằng góc o hát đê."
        doc_t(s, 15,
              (None, mo_cau_b, 0.8),
              (None, lambda: [hien(dau)] + toi(s, HC, HD, ve=[HC, HD]), 0.8),
              ("hát bê vuông góc", lambda: toi(s, (HB, "vang"), OS), 0.4),
              ("góc bê hát xê", lambda: toi(s, N("gBHC")), 0.4),
              ("góc bê hát đê", lambda: toi(s, N("gBHC"), N("gBHD")), 0.4),
              ("chỉ cần", lambda: toi(s) + trang.them(pp(
                  r" $HB\perp OS$ nên chỉ cần chứng minh $\widehat{SHC} = \widehat{OHD}$ (nhờ các cặp tam giác đồng dạng).")), 0.8),
              ("góc ét hát xê", lambda: toi(s, V("gSHC")), 0.4),
              ("góc o hát đê", lambda: toi(s, V("gSHC"), V("gOHD")), 0.4),
              (None, lambda: toi(s), 0.3))
        d1 = dong(r"$\Rightarrow \triangle SHA \backsim \triangle SAO$ (g.g) $\Rightarrow SA^2 = SH\cdot SO$ \hfill (1)")
        # 16 "Trước hết, xét tam giác ét hát a và tam giác ét a o, có góc ét chung, và góc ét hát a bằng góc ét a o bằng chín mươi độ. Nên hai tam giác đồng dạng, ét a bình phương bằng ét hát nhân ét o."
        doc_t(s, 16,
              (None, lambda: trang.lat() + trang.them(dong(r"Xét $\triangle SHA$ và $\triangle SAO$ có:")), 0.7),
              ("góc ét chung", lambda: toi(s, V("gS1")) + trang.them(dong(r"$\widehat{S}$ chung", mau={0: VANG})), 0.6),
              ("góc ét hát a", lambda: toi(s, V("gS1"), N("gSHA")) + trang.them(dong(
                  r"$\widehat{SHA} = \widehat{SAO} = 90^\circ$", mau={0: NGOC})), 0.6),
              ("góc ét a o", lambda: toi(s, V("gS1"), N("gSHA"), N("gSAO")), 0.4),
              ("đồng dạng", lambda: toi(s) + trang.them(d1), 0.7),
              ("ét a bình phương", lambda: toi(s, (SA, "vang")), 0.3),
              ("ét hát nhân ét o", lambda: toi(s, (SA, "vang"), (SO, "ngoc")), 0.3),
              (None, lambda: toi(s), 0.3))
        d2 = dong(r"$\Rightarrow \triangle SCA \backsim \triangle SAD$ (g.g) $\Rightarrow SA^2 = SC\cdot SD$ \hfill (2)")
        # 17 "Xét tam giác ét xê a và tam giác ét a đê, có góc ét chung, và góc ét xê a bằng góc ét a đê bằng chín mươi độ. Nên hai tam giác đồng dạng, ét a bình phương bằng ét xê nhân ét đê."
        doc_t(s, 17,
              (None, lambda: trang.them(dong(r"Xét $\triangle SCA$ và $\triangle SAD$ có:")), 0.7),
              ("góc ét chung", lambda: toi(s, V("gS2")) + trang.them(dong(r"$\widehat{S}$ chung", mau={0: VANG})), 0.6),
              ("góc ét xê a", lambda: toi(s, V("gS2"), N("gSCA")) + trang.them(dong(
                  r"$\widehat{SCA} = \widehat{SAD} = 90^\circ$ (câu a; $SA\perp AD$)", mau={0: NGOC})), 0.6),
              ("góc ét a đê", lambda: toi(s, V("gS2"), N("gSCA"), N("gSAD")), 0.4),
              ("đồng dạng", lambda: toi(s) + trang.them(d2), 0.7),
              ("ét a bình phương", lambda: toi(s, (SA, "vang")), 0.3),
              ("ét xê nhân ét đê", lambda: toi(s, (SA, "vang"), (SD, "ngoc")), 0.3),
              (None, lambda: toi(s), 0.3))
        # 18 "Suy ra ét hát nhân ét o bằng ét xê nhân ét đê, hay ét hát trên ét đê bằng ét xê trên ét o."
        d3 = dong(r"Từ (1), (2): $SH\cdot SO = SC\cdot SD \Rightarrow \dfrac{SH}{SD} = \dfrac{SC}{SO}$")
        doc_t(s, 18,
              (None, lambda: trang.lat() + trang.them(d3), 0.8),
              ("ét hát trên ét đê", lambda: toi(s, (SH, "vang"), (SD, "vang")), 0.35),
              ("ét xê trên ét o", lambda: toi(s, (SH, "vang"), (SD, "vang"), (SC, "ngoc"), (SO, "ngoc")), 0.35),
              (None, lambda: toi(s), 0.3))
        # 19 "Xét tam giác ét hát xê và tam giác ét đê o, có góc ét chung, và ét hát trên ét đê bằng ét xê trên ét o. Nên hai tam giác đồng dạng, theo trường hợp cạnh, góc, cạnh."
        doc_t(s, 19,
              (None, lambda: trang.them(dong(r"Xét $\triangle SHC$ và $\triangle SDO$ có:")), 0.7),
              ("góc ét chung", lambda: toi(s, V("gS3"), OD) + trang.them(dong(r"$\widehat{S}$ chung", mau={0: VANG})), 0.6),
              ("ét hát trên ét đê", lambda: toi(s, V("gS3"), (SH, "vang"), (SD, "vang")) + trang.them(dong(
                  r"$\dfrac{SH}{SD} = \dfrac{SC}{SO}$ (chứng minh trên)")), 0.6),
              ("đồng dạng", lambda: toi(s, V("gS3")) + trang.them(dong(r"$\Rightarrow \triangle SHC \backsim \triangle SDO$ (c.g.c)")), 0.6))
        c3 = dong_b_cuoi()
        d5, d9 = c3[0], c3[1]
        # 20 "Suy ra góc ét hát xê bằng góc ét đê o."
        doc_t(s, 20,
              (None, lambda: toi(s, V("gSHC")) + trang.them(d5), 0.7),
              ("góc ét đê o", lambda: toi(s, V("gSHC"), V("gSDO")), 0.4),
              (None, lambda: [], 0.5),
              (None, lambda: toi(s), 0.3))
        d6 = dong(r"$\Rightarrow \triangle OHA \backsim \triangle OAS$ (g.g) $\Rightarrow OA^2 = OH\cdot OS$")
        # 21 "Tương tự, xét tam giác o hát a và tam giác o a ét, có góc o chung, và góc o hát a bằng góc o a ét bằng chín mươi độ. Nên hai tam giác đồng dạng, o a bình phương bằng o hát nhân o ét."
        doc_t(s, 21,
              (None, lambda: trang.lat(giu=[d5]) + trang.them(dong(r"Xét $\triangle OHA$ và $\triangle OAS$ có:")), 0.7),
              ("góc o chung", lambda: toi(s, V("gO4")) + trang.them(dong(r"$\widehat{O}$ chung", mau={0: VANG})), 0.6),
              ("góc o hát a", lambda: toi(s, V("gO4"), N("gOHA")) + trang.them(dong(
                  r"$\widehat{OHA} = \widehat{OAS} = 90^\circ$", mau={0: NGOC})), 0.6),
              ("góc o a ét", lambda: toi(s, V("gO4"), N("gOHA"), N("gOAS")), 0.4),
              ("đồng dạng", lambda: toi(s) + trang.them(d6), 0.7),
              ("o a bình phương", lambda: toi(s, (h["OA"], "vang")), 0.3),
              ("o hát nhân o ét", lambda: toi(s, (h["OA"], "vang"), (OS, "ngoc")), 0.3),
              (None, lambda: toi(s), 0.3))
        # 22 "Mà o đê bằng o a, nên o đê bình phương bằng o hát nhân o ét, hay o hát trên o đê bằng o đê trên o ét."
        doc_t(s, 22,
              (None, lambda: trang.them(dong(
                  r"Mà $OD = OA$ $\Rightarrow OD^2 = OH\cdot OS \Rightarrow \dfrac{OH}{OD} = \dfrac{OD}{OS}$")), 0.8),
              ("o đê bằng o a", lambda: toi(s, OD, h["OA"]), 0.35),
              ("o hát trên o đê", lambda: toi(s, (OH, "vang"), (OD, "vang")), 0.35),
              ("o đê trên o ét", lambda: toi(s, (OH, "vang"), (OD, "ngoc"), (OS, "ngoc")), 0.35),
              (None, lambda: toi(s), 0.3))
        # 23 "Xét tam giác o hát đê và tam giác o đê ét, có góc o chung, và o hát trên o đê bằng o đê trên o ét. Nên hai tam giác đồng dạng, theo trường hợp cạnh, góc, cạnh."
        doc_t(s, 23,
              (None, lambda: trang.lat(giu=[d5]) + trang.them(dong(r"Xét $\triangle OHD$ và $\triangle ODS$ có:")), 0.7),
              ("góc o chung", lambda: toi(s, V("gO5")) + trang.them(dong(r"$\widehat{O}$ chung", mau={0: VANG})), 0.6),
              ("o hát trên o đê", lambda: toi(s, V("gO5"), (OH, "vang"), (OD, "vang")) + trang.them(dong(
                  r"$\dfrac{OH}{OD} = \dfrac{OD}{OS}$ (chứng minh trên)")), 0.6),
              ("đồng dạng", lambda: toi(s, V("gO5")) + trang.them(dong(r"$\Rightarrow \triangle OHD \backsim \triangle ODS$ (c.g.c)")), 0.6))
        # 24 "Suy ra góc o hát đê bằng góc o đê ét."
        doc_t(s, 24,
              (None, lambda: toi(s, N("gOHD")) + trang.them(d9), 0.7),
              ("góc o đê ét", lambda: toi(s, N("gOHD"), N("gODS")), 0.4),
              (None, lambda: [], 0.5),
              (None, lambda: toi(s), 0.3))
        # 25 "Từ đó, góc ét hát xê bằng góc o hát đê, vì cùng bằng góc o đê ét."
        doc_t(s, 25,
              (None, lambda: trang.lat(giu=[d5, d9]) + trang.them(c3[2]), 0.8),
              ("góc ét hát xê", lambda: toi(s, V("gSHC")), 0.35),
              ("góc o hát đê", lambda: toi(s, V("gSHC"), V("gOHD")), 0.35),
              ("góc o đê ét", lambda: toi(s, V("gSHC"), V("gOHD"), V("gODS")), 0.35))
        # 26 "Nên góc bê hát xê bằng chín mươi độ trừ góc ét hát xê, bằng chín mươi độ trừ góc o hát đê, bằng góc bê hát đê."
        doc_t(s, 26,
              (None, lambda: toi(s) + trang.them(c3[3]), 0.8),
              ("góc bê hát xê", lambda: toi(s, N("gBHC")), 0.35),
              ("góc ét hát xê", lambda: toi(s, N("gBHC"), V("gSHC")), 0.35),
              ("góc o hát đê", lambda: toi(s, N("gBHC"), V("gOHD")), 0.35),
              ("góc bê hát đê", lambda: toi(s, N("gBHC"), N("gBHD")), 0.35))
        # 27 "Vậy hát bê là tia phân giác của góc đê hát xê."
        doc_t(s, 27,
              (None, lambda: toi(s, (HB, "vang"), N("gBHC"), N("gBHD")) + trang.them(c3[4]), 0.8),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        nghi_canh(s)


# ================================================================ CẢNH 4 — Câu c (28–41)
VIS_B = VE1 + ["OB", "vuong_B", "AC", "HC", "HD"]


class Canh4(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2)
        O, S, A, B, H, K = (h[t] for t in "OSABHK")
        AB, OA, OB, OS, OH, AH, AK, OK = (h[k] for k in ["AB", "OA", "OB", "OS", "OH", "AH", "AK", "OK"])
        vp, quat, cung = h["vienphan"], h["quat"], h["cungAB"]
        s.add(*[h[k] for k in VIS_B])
        dau_b = dau_cau(Y_DAU, *DAU_B)
        gach = gach_duoi(dau_b)
        c3 = dong_b_cuoi()
        cu = dung_trang(c3, gach.get_y() - 0.18)
        s.add(dau_b, gach, *c3)
        dau = dau_cau(Y_DAU, *DAU_C)
        gach_c = gach_duoi(dau)
        trang = Trang(gach_c.get_y() - 0.18, YG0)
        tOAB, tOAK, tOAS = (h["tgOAB"], "ngoc"), (h["tgOAK"], "vang"), (h["tgOAS"], "vang")
        gAOB, gAOS = (h["gAOB"], "vang"), (h["gAOS"], "vang")
        # 28 "Câu xê. Với o ét bằng hai rờ, ta tô hình viên phân giới hạn bởi dây a bê và cung nhỏ a bê."
        doc_t(s, 28,
              (None, lambda: [FadeOut(VGroup(dau_b, *c3), shift=UP * 0.2), Transform(gach, gach_c),
                              *[FadeOut(h[k]) for k in ["AC", "HC", "HD", "SD", "C", "D", "AD"]]], 1.0),
              (None, lambda: [hien(dau)], 0.8),
              ("o ét bằng", lambda: toi(s, (OS, "vang")), 0.4),
              ("ta tô", lambda: toi(s) + [FadeIn(vp)], 0.6),
              ("dây a bê", lambda: toi(s, (AB, "vang")), 0.35),
              ("cung nhỏ a bê", lambda: toi(s, (AB, "vang"), (cung, "vang")), 0.5),
              (None, lambda: toi(s), 0.3))
        thu = dong(r"\textbf{Thử làm trước khi xem sơ đồ nhé!}", nhan=True)
        thu.align_to([X0, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.25, 0], UP)
        huong = dong(r"\textbf{Hướng làm:}", nhan=True)
        y1 = dong(r"Viên phân = ", r"quạt $OAB$", r" bỏ đi ", r"$\triangle OAB$", r"; cần $\widehat{AOB}$, $OH$, $AB$.",
                  mau={1: VANG, 3: NGOC})
        y2 = dong(r"Gọi $K$ là trung điểm của $OS$.")
        hop = VGroup(huong, y1, y2).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        hop.align_to([X0 + 0.06, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.37, 0], UP)
        khung_h = SurroundingRectangle(hop, color=NGOC, buff=0.12, stroke_width=2.4, corner_radius=0.06)
        # 29 "Thử làm trước khi xem sơ đồ nhé."
        doc_t(s, 29,
              (None, lambda: [hien(thu)], 0.8),
              (None, lambda: [Indicate(thu, color=VANG_DE, scale_factor=1.05)], 0.8))
        # 30 "Hình viên phân bằng hình quạt o a bê bỏ đi tam giác o a bê. Ta cần góc a o bê, đường cao o hát và cạnh đáy a bê. Gọi ca là trung điểm của o ét."
        doc_t(s, 30,
              (None, lambda: [FadeOut(thu, shift=UP * 0.2), Create(khung_h), hien(huong)], 0.7),
              ("hình quạt", lambda: [FadeOut(vp), FadeIn(quat), hien(y1)], 0.6),
              ("bỏ đi tam giác", lambda: [FadeOut(quat)] + toi(s, tOAB), 0.5),
              ("góc a o bê", lambda: toi(s, gAOB), 0.4),
              ("đường cao o hát", lambda: toi(s, (OH, "vang")), 0.35),
              ("cạnh đáy a bê", lambda: toi(s, (OH, "vang"), (AB, "ngoc")), 0.35),
              ("gọi ca", lambda: [hien(y2)] + toi(s, K, ra=[K]), 0.6),
              (None, lambda: toi(s) + [FadeIn(vp)], 0.4))
        nGoc = lambda: nut((r"\widehat{AOB} = 2\widehat{AOS}", r",\ \ OH,\ AH"),
                           ly=r"$OS$ là tia phân giác; $AH$ là đường cao cũng là trung tuyến")
        # ======== SƠ ĐỒ trang 1 (thầy 2026-12-16: chữ nút ~30, nhiều tầng thì tách trang)
        t1 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ}", r" — trang 1: diện tích viên phân")
        n1 = [nut((r"S_{\text{viên phân}}", r"= S_{\text{quạt } OAB} - S_{OAB}")),
              nut((r"S_{\text{quạt}}", r"= \dfrac{\pi R^2\cdot n^\circ}{360}"), (r"S_{OAB}", r"= \tfrac12 AB\cdot OH")),
              nGoc()]
        m1 = so_do_chuoi(n1, t1.get_bottom()[1] - 0.25, YG0 + 0.05)
        # ======== SƠ ĐỒ trang 2
        t2 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ}", r" — trang 2: tam giác đều $OAK$")
        n2 = [nGoc(),
              nut((r"\triangle OAK", r"\ \text{đều}"), ly=r"$AK = OK = \tfrac12 OS = R = OA$ ($K$ trung điểm cạnh huyền)"),
              khung_dk(r"OS = 2R,\ \ OA = R")]
        m2 = so_do_chuoi(n2, t2.get_bottom()[1] - 0.25, YG0 + 0.05)

        def hn(ns, ms, *ks, mui_=()):
            return [hien(ns[k]) for k in ks] + [GrowArrow(ms[x]) for x in mui_]

        # 31 "Diện tích viên phân bằng diện tích hình quạt o a bê trừ diện tích tam giác o a bê."
        doc_t(s, 31,
              (None, lambda: toi(s) + [FadeOut(VGroup(dau, gach, hop, khung_h), shift=UP * 0.2)], 0.8),
              (None, lambda: [hien(t1)] + hn(n1, m1, 0), 0.7),
              ("hình quạt", lambda: [FadeOut(vp), FadeIn(quat)], 0.4),
              ("tam giác o a bê", lambda: [FadeOut(quat)] + toi(s, tOAB), 0.4))
        # 32 "Hình quạt cần góc a o bê, bằng hai lần góc a o ét. Tam giác o a bê cần cạnh đáy a bê và đường cao o hát."
        doc_t(s, 32,
              (None, lambda: toi(s, gAOB) + hn(n1, m1, 1, mui_=[0]), 0.7),
              ("góc a o ét", lambda: toi(s, gAOS) + hn(n1, m1, 2, mui_=[1]), 0.6),
              ("cạnh đáy a bê", lambda: toi(s, (AB, "ngoc")), 0.35),
              ("đường cao o hát", lambda: toi(s, (AB, "ngoc"), (OH, "vang")), 0.35))
        sd1 = VGroup(t1, *n1, *m1)
        # 33 "Cả hai đều có từ tam giác o a ca đều, vì a ca bằng một phần hai o ét, bằng rờ."
        doc_t(s, 33,
              (None, lambda: [FadeOut(sd1, shift=UP * 0.2), hien(t2)] + hn(n2, m2, 0), 0.6),
              ("tam giác o a ca", lambda: toi(s, tOAK, ve=[AK]) + hn(n2, m2, 1, mui_=[0]), 0.6),
              ("a ca bằng", lambda: toi(s, (AK, "vang")), 0.35),
              ("o ét", lambda: toi(s, (AK, "vang"), (OS, "ngoc")) + hn(n2, m2, 2, mui_=[1]), 0.6),
              (None, lambda: toi(s), 0.3))
        len_ = [1, 0]
        # 34 "Nhìn vào sơ đồ, đi từ trên xuống giúp ta tìm ra hướng giải, còn đi từ dưới lên là cách ta trình bày."
        doc_t(s, 34,
              ("từ trên xuống", lambda: [LaggedStart(*[Indicate(x[0], color=VANG_DE, scale_factor=1.05)
                                                        for x in n2[:-1]], lag_ratio=0.2)], 1.4),
              ("từ dưới lên", lambda: [LaggedStart(*[ShowPassingFlash(
                  m2[x].copy().set_color(VANG_DE).set_stroke(width=5), time_width=0.6) for x in len_], lag_ratio=0.25)], 1.5))
        sd = VGroup(t2, *n2, *m2)
        d_quat = dong(r"$S_{\text{quạt } OAB} = \dfrac{\pi R^2\cdot 120}{360} = \dfrac{\pi R^2}{3}$")
        # 35 "Bây giờ ta trình bày từ dưới lên. Tam giác o a ét vuông tại a, ca là trung điểm của cạnh huyền o ét, nên a ca bằng o ca bằng rờ, bằng o a."
        doc_t(s, 35,
              (None, lambda: toi(s) + [FadeOut(sd, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)], 0.9),
              ("tam giác o a ét", lambda: toi(s, tOAS) + trang.them(dong(
                  r"$\triangle OAS$ vuông tại $A$, $K$ trung điểm $OS$ $\Rightarrow AK = OK = \tfrac12 OS = R = OA$")), 0.8),
              ("nên a ca", lambda: toi(s, (AK, "vang")), 0.3),
              ("o ca bằng", lambda: toi(s, (AK, "vang"), (OK, "vang")), 0.3),
              ("bằng o a", lambda: toi(s, (AK, "vang"), (OK, "vang"), (OA, "vang")), 0.3))
        # 36 "Suy ra tam giác o a ca đều, góc a o ét bằng sáu mươi độ, nên góc a o bê bằng một trăm hai mươi độ."
        doc_t(s, 36,
              (None, lambda: toi(s, tOAK) + trang.them(dong(
                  r"$\Rightarrow \triangle OAK$ đều $\Rightarrow \widehat{AOS} = 60^\circ \Rightarrow \widehat{AOB} = 120^\circ$")), 0.8),
              ("góc a o ét", lambda: toi(s, gAOS), 0.4),
              ("góc a o bê", lambda: toi(s, gAOB), 0.4))
        # 37 "Diện tích hình quạt o a bê bằng pi rờ bình phương nhân một trăm hai mươi, chia ba trăm sáu mươi, bằng pi rờ bình phương trên ba."
        doc_t(s, 37,
              (None, lambda: toi(s) + [FadeOut(vp), FadeIn(quat)] + trang.them(d_quat), 0.8),
              (None, lambda: [], 0.6))
        d_ah = dong(r"$AH^2 = OA^2 - OH^2 = \dfrac{3R^2}{4} \Rightarrow AH = \dfrac{R\sqrt3}{2}$, $AB = R\sqrt3$")
        # 38 "Trong tam giác đều o a ca, đường cao a hát cũng là đường trung tuyến, nên o hát bằng rờ trên hai."
        doc_t(s, 38,
              (None, lambda: [FadeOut(quat)] + toi(s, tOAK, (AH, "vang")) + trang.lat(giu=[d_quat]) + trang.them(dong(
                  r"$\triangle OAK$ đều, đường cao $AH$ cũng là trung tuyến $\Rightarrow OH = \dfrac R2$")), 0.8),
              ("o hát bằng", lambda: toi(s, (OH, "vang")), 0.35))
        # 39 "Theo định lí Pi-ta-go, a hát bình phương bằng o a bình phương trừ o hát bình phương, bằng ba rờ bình phương trên bốn. Nên a hát bằng rờ căn ba trên hai, và a bê bằng rờ căn ba."
        doc_t(s, 39,
              (None, lambda: toi(s, AH, OA, OH) + trang.them(d_ah), 0.8),
              ("a bê bằng", lambda: toi(s, (AB, "vang")), 0.4))
        # 40 "Diện tích tam giác o a bê bằng một phần hai a bê nhân o hát, bằng rờ bình phương căn ba trên bốn."
        doc_t(s, 40,
              (None, lambda: toi(s, tOAB) + trang.them(dong(
                  r"$S_{OAB} = \tfrac12 AB\cdot OH = \dfrac{R^2\sqrt3}{4}$")), 0.8),
              ("a bê nhân o hát", lambda: toi(s, tOAB, (AB, "vang"), (OH, "vang")), 0.4))
        # 41 "Vậy diện tích hình viên phân bằng pi rờ bình phương trên ba trừ rờ bình phương căn ba trên bốn, bằng bốn pi trừ ba căn ba, tất cả nhân rờ bình phương, trên mười hai."
        doc_t(s, 41,
              (None, lambda: toi(s) + [FadeIn(vp)] + trang.them(dong(
                  r"$S_{\text{viên phân}} = S_{\text{quạt}} - S_{OAB} = \dfrac{\pi R^2}{3} - \dfrac{R^2\sqrt3}{4}$")), 0.8),
              ("bằng bốn pi", lambda: trang.them(dong(
                  r"Vậy $S_{\text{viên phân}} = \dfrac{(4\pi - 3\sqrt3)R^2}{12}$.", khung=True)), 0.8),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)
