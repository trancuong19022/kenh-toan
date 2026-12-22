r"""L9-B16-013 — bản DỌC khung TikTok (như L9-B16-012). Đề (thầy gửi ảnh 2026-12-22: KT cuối HK1 TP.HCM 2026–2027, câu 6):
(O; R), A ngoài, tiếp tuyến AB, AC; H = OA ∩ BC. a) OA ⊥ BC tại H; b) BD đường kính: △AHB ∽ △BCD, AB = BC·BD/(2CD);
c) CD = R/2: tính AD theo R.
Mục lục (câu đọc → am-thanh\loi-doc.txt; kịch bản: kich-ban.md — NHÁP):
  Canh1  đề + vẽ hình (OA = 2,4R)                                                     01–04
  Canh2  câu a (OA trung trực BC)                                                     05–08
  Canh3  câu b (∠BCD = 90°, cùng phụ ∠CBD → △AHB ∽ △BCD g.g → AB = BC·BD/(2CD))       09–17
  Canh4  câu c (vẽ lại OA = 4R → thử làm → sơ đồ → AD = R√19)                        18–28
Lệnh (trong thư mục này, R = ..\..\..\..\..\render.ps1):  R l9_b16_013_tiktok.py -ql -canh 1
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
from l9_b16_007_tiktok import (khoi_de, gach_duoi, dau_cau, pp, dung_trang, nut, khung_dk, so_do_chuoi, tieu_so_do)

import l9_b16_001_tiktok as _b1
from khung_tiktok import RONG_TT, CAO_TT
cau_hinh_ngang(__file__)
config.frame_size = (1080, 1920) if _b1._cao_px >= 1080 else (270, 480)
config.frame_width, config.frame_height = RONG_TT, CAO_TT
_b1._MOC = None
MathTex.set_default(tex_template=tex_template)

VANG, NGOC = QUANG_MAU["vang"], QUANG_MAU["ngoc"]
_, _, YG0, YG1 = vung_giai()

# ================================================================ HÌNH (O trái, A phải, OA nằm ngang; B trên, C dưới)
R_ = 1.4
K_AB = 2.4                    # OA/R câu a, b (dễ nhìn)
R_C, K_C = 0.95, 4.0          # câu c: CD = R/2 ⇒ OH = R/4 ⇒ OA = 4R — vẽ đúng số đo, hình nhỏ lại cho vừa bề ngang
TEN = "OABCHD"


def diem(pO, k=K_AB, r=R_):
    pO = np.asarray(pO, dtype=float)
    hx, hy = r / k, r * np.sqrt(1 - 1 / k ** 2)
    pA = pO + RIGHT * k * r
    pB, pC = pO + np.array([hx, hy, 0.0]), pO + np.array([hx, -hy, 0.0])
    return dict(O=pO, A=pA, B=pB, C=pC, H=pO + RIGHT * hx, D=2 * pO - pB)


O_X = X0 + 0.35 + R_
P_O = np.array([O_X, Y0 + 0.45 + R_, 0.0])            # Cảnh 1: hình sát đáy vùng nội dung
P_O2 = np.array([O_X, YG1 - 0.45 - R_, 0.0])           # Cảnh 2–4: hình sát trên
P_OC = np.array([X0 + 0.32 + R_C, P_O2[1], 0.0])       # câu c: cùng tâm cao, dịch trái cho A vừa
Y_DAU = P_O2[1] - R_ - 0.68                   # nhãn C, D dưới đường tròn không sát đề mục


def hinh(pO=P_O, giai="de", k=K_AB, r=R_):
    P = diem(pO, k, r)
    h = {}
    for t in TEN:
        h[t] = Diem(t, P[t], UP)
    O, A, B, C, H, D = (h[t] for t in TEN)
    h["(O)"] = duong_tron(O, r)
    for t in ["AB", "AC", "OA", "OB", "OC", "BC", "BD", "CD", "AD", "AH", "HB", "HC", "OD"]:
        h[t] = doan(h[t[0]], h[t[1]])
    h["vuong_B"] = goc_vuong(B, A, O, a=A_VUONG)
    h["vuong_C"] = goc_vuong(C, A, O, a=A_VUONG)
    h["vuong_H"] = goc_vuong(H, A, B, a=A_VUONG)
    h["vuong_BCD"] = goc_vuong(C, B, D, a=A_VUONG)
    h["vach_OBOC"] = VGroup(vach_bang(P["O"], P["B"], OUT, 1), vach_bang(P["O"], P["C"], OUT, 1))
    h["vach_ABAC"] = VGroup(vach_bang(P["A"], P["B"], OUT, 2), vach_bang(P["A"], P["C"], OUT, 2))
    h["vach_H"] = VGroup(vach_bang(P["B"], P["H"], OUT, 1), vach_bang(P["H"], P["C"], OUT, 1))
    # góc
    h["gABH"] = GocSang(A, B, H, r=0.5)
    h["gBDC"] = GocSang(B, D, C, r=0.5)
    h["gCBD"] = GocSang(C, B, D, r=0.32)
    # tam giác
    h["tgAHB"] = HinhSang(A, H, B, canh=[h["AH"], h["HB"], h["AB"]], to=0.42)
    h["tgBCD"] = HinhSang(B, C, D, canh=[h["BC"], h["CD"], h["BD"]], to=0.42)
    h["tgABD"] = HinhSang(A, B, D, canh=[h["AB"], h["BD"], h["AD"]], to=0.35)
    # nhãn điểm: né MỌI nét có thể hiện ở giai đoạn đó
    if giai == "de":
        net_ = ["(O)", "AB", "AC", "OA", "OB", "OC", "BC", "BD", "CD", "vuong_B", "vuong_C"]
        ds = "OABCHD"
    elif giai == "a":
        net_ = ["(O)", "AB", "AC", "OA", "OB", "OC", "BC", "vuong_B", "vuong_C", "vuong_H",
                "vach_OBOC", "vach_ABAC", "vach_H"]
        ds = "OABCH"
    elif giai == "b":
        net_ = ["(O)", "AB", "AC", "OA", "BD", "BC", "CD", "vuong_B", "vuong_H", "vuong_BCD", "vach_H"]
        ds = "OABCHD"
    else:                                       # "c": OA = 4R, bỏ H (sát O) và AC (gần trùng AD), thêm AD
        net_ = ["(O)", "AB", "OA", "BD", "BC", "CD", "AD", "vuong_B", "vuong_BCD"]
        ds = "OABCD"
    h["_net_nhan"] = [h[x] for x in net_]
    h["_diem_nhan"] = [h[t] for t in ds]
    h["_bao_cao_nhan"] = dat_nhan_toi_uu(h["_diem_nhan"], h["_net_nhan"], khe=0.1)
    return h


Y_HINH_TREN = P_O[1] + R_ + 0.4
VE1 = ["(O)", "O", "A", "AB", "OB", "vuong_B", "B", "AC", "OC", "vuong_C", "C", "OA", "BC", "H"]
CAU_B = ["BD", "D", "CD"]
VE1_DU = VE1 + CAU_B


def khoi_chu():
    return khoi_de(
        [r" Cho đường tròn $(O;R)$ và điểm $A$ nằm ngoài đường tròn. Từ $A$ kẻ hai tiếp tuyến $AB$, $AC$ đến $(O)$"
         r" ($B$, $C$ là các tiếp điểm). Gọi $H$ là giao điểm của $OA$ và $BC$."],
        [("a)", r"Chứng minh $OA$ vuông góc với $BC$ tại $H$."),
         ("b)", r"Kẻ đường kính $BD$ của đường tròn $(O)$. Chứng minh tam giác $AHB$ đồng dạng với tam giác $BCD$"
                r" và $AB = \dfrac{BC\cdot BD}{2CD}$."),
         ("c)", r"Cho $CD = \dfrac{R}{2}$. Tính độ dài đoạn thẳng $AD$ theo $R$.")],
        Y_HINH_TREN + 0.3)


DAU_A = (r"\textbf{a)}", r" Chứng minh $OA\perp BC$ tại $H$.")
DAU_B = (r"\textbf{b)}", r" Chứng minh $\triangle AHB\backsim\triangle BCD$ và $AB = \dfrac{BC\cdot BD}{2CD}$.")
DAU_C = (r"\textbf{c)}", r" Cho $CD = \dfrac{R}{2}$. Tính $AD$ theo $R$.")


def dong_a():
    return [dong(r"Ta có: $OB = OC$ (cùng bằng bán kính)"),
            dong(r"$AB = AC$ (tính chất hai tiếp tuyến cắt nhau)"),
            dong(r"$\Rightarrow OA$ là đường trung trực của $BC$"),
            dong(r"Mà $H = OA\cap BC$ $\Rightarrow OA\perp BC$ tại $H$ và $H$ là trung điểm của $BC$.", khung=True)]


KQ_B = r"Vậy $AB = \dfrac{BC\cdot BD}{2CD}$."


# ================================================================ CẢNH 1 — Đề + vẽ hình (01–04)
class Canh1(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        de, ca, cb, cc = khoi_chu()
        h = hinh()
        O, A, B, C, H, D = (h[t] for t in TEN)
        tron, AB, AC, OA, OB, OC, BC, BD, CD = (h[k] for k in
                                               ["(O)", "AB", "AC", "OA", "OB", "OC", "BC", "BD", "CD"])
        # 01 "Đề bài như sau. Cho đường tròn tâm o, bán kính rờ, và điểm a nằm ngoài đường tròn. Từ a kẻ hai tiếp tuyến a bê, a xê đến đường tròn o. Với bê và xê là các tiếp điểm."
        doc_t(s, 1,
              (None, [hien(de)], 1.2),
              ("đường tròn tâm o", lambda: toi(s, tron, ve=[tron], ra=[O]), 0.9),
              ("điểm a", lambda: toi(s, A, ra=[A]), 0.4),
              ("tiếp tuyến a bê", lambda: toi(s, AB, ve=[AB], ra=[B]), 0.6),
              ("a xê", lambda: toi(s, AC, ve=[AC], ra=[C]), 0.6),
              ("tiếp điểm", lambda: toi(s, OB, OC, ve=[OB, OC, h["vuong_B"], h["vuong_C"]]), 0.7),
              (None, lambda: toi(s), 0.3))
        # 02 "Gọi hát là giao điểm của o a và bê xê. Câu a, chứng minh o a vuông góc với bê xê tại hát."
        doc_t(s, 2,
              ("gọi hát", lambda: toi(s, OA, BC, ve=[OA, BC]), 0.8),
              ("giao điểm", lambda: toi(s, H, ra=[H]), 0.4),
              ("câu a", lambda: [hien(ca)], 0.8),
              ("vuông góc", lambda: toi(s, (OA, "vang"), (BC, "vang")), 0.4),
              (None, lambda: toi(s), 0.3))
        # 03 "Câu bê. Kẻ đường kính bê đê của đường tròn o. Chứng minh tam giác a hát bê đồng dạng với tam giác bê xê đê. Và a bê bằng bê xê nhân bê đê, chia cho hai lần xê đê."
        doc_t(s, 3,
              (None, [hien(cb)], 0.8),
              ("đường kính bê đê", lambda: toi(s, BD, ve=[BD], ra=[D]), 0.7),
              ("tam giác a hát bê", lambda: toi(s, (h["tgAHB"], "vang")), 0.5),
              ("tam giác bê xê đê", lambda: toi(s, (h["tgAHB"], "vang"), (h["tgBCD"], "ngoc"), ve=[CD]), 0.6),
              ("và a bê", lambda: toi(s, (AB, "vang")), 0.4),
              ("bê xê nhân", lambda: toi(s, (AB, "vang"), (BC, "ngoc"), (BD, "ngoc")), 0.4),
              ("xê đê", lambda: toi(s, (AB, "vang"), (BC, "ngoc"), (BD, "ngoc"), (CD, "vang")), 0.4),
              (None, lambda: toi(s), 0.3))
        # 04 "Câu xê. Cho xê đê bằng rờ trên hai. Tính độ dài đoạn thẳng a đê theo rờ."
        doc_t(s, 4,
              (None, [hien(cc)], 0.8),
              ("cho xê đê", lambda: toi(s, (CD, "vang")), 0.4),
              ("đoạn thẳng a đê", lambda: toi(s, A, D), 0.5),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 2 — Câu a (05–08)
class Canh2(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        chu1 = khoi_chu()
        h1 = hinh()
        s.add(chu1, *[h1[k] for k in VE1_DU])
        h = hinh(P_O2, "a")
        DICH = P_O2 - P_O
        O, A, B, C, H = (h[t] for t in "OABCH")
        AB, AC, OA, OB, OC, BC = (h[k] for k in ["AB", "AC", "OA", "OB", "OC", "BC"])
        dau = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau)
        trang = Trang(gach.get_y() - 0.18, YG0)
        da = dong_a()

        def doi_canh():
            return [FadeOut(chu1, shift=UP * 0.3), *[FadeOut(h1[k]) for k in CAU_B],
                    *[h1[k].animate.shift(DICH) for k in VE1], ten_xuong_day(khung)]

        def thay_hinh():
            s.remove(*[h1[k] for k in VE1_DU])
            s.add(*[h[k] for k in VE1])
            return [hien(dau), Create(gach)]

        # 05 "Câu a. Để chứng minh o a vuông góc với bê xê, ta chứng minh o a là đường trung trực của bê xê."
        doc_t(s, 5,
              (None, doi_canh, 1.0),
              (None, thay_hinh, 0.7),
              ("vuông góc", lambda: toi(s, OA, BC), 0.4),
              ("đường trung trực", lambda: toi(s, (OA, "vang"), BC) + trang.them(
                  pp(r" chứng minh $OA$ là \textbf{đường trung trực} của $BC$.")), 0.8),
              (None, lambda: toi(s), 0.3))
        # 06 "Ta có o bê bằng o xê, cùng bằng bán kính."
        doc_t(s, 6,
              (None, lambda: trang.them(da[0]), 0.7),
              ("o bê bằng", lambda: toi(s, OB), 0.35),
              ("o xê", lambda: toi(s, OB, OC, ve=[h["vach_OBOC"]]), 0.4))
        # 07 "A bê bằng a xê, theo tính chất hai tiếp tuyến cắt nhau."
        doc_t(s, 7,
              (None, lambda: trang.them(da[1]) + toi(s, OB, OC, (AB, "vang")), 0.7),
              ("a xê", lambda: toi(s, OB, OC, (AB, "vang"), (AC, "vang"), ve=[h["vach_ABAC"]]), 0.4))
        # 08 "Suy ra o a là đường trung trực của bê xê. Mà hát là giao điểm của o a và bê xê. Nên o a vuông góc với bê xê tại hát, và hát là trung điểm của bê xê."
        doc_t(s, 8,
              (None, lambda: toi(s, (OA, "vang")) + trang.them(da[2]), 0.7),
              ("mà hát", lambda: toi(s, H, OA, BC), 0.4),
              ("nên o a", lambda: toi(s, (OA, "vang"), BC, ve=[h["vuong_H"]]) + trang.them(da[3]), 0.8),
              ("hát là trung điểm", lambda: toi(s, (h["HB"], "vang"), (h["HC"], "vang"), ve=[h["vach_H"]]), 0.6),
              (None, lambda: toi(s) + [FadeOut(h["vach_OBOC"]), FadeOut(h["vach_ABAC"])], 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 3 — Câu b (09–17)
VIS_A = VE1 + ["vuong_H", "vach_H"]


class Canh3(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h1 = hinh(P_O2, "a")
        s.add(*[h1[k] for k in VIS_A])
        h = hinh(P_O2, "b")
        O, A, B, C, H, D = (h[t] for t in TEN)
        AB, BC, BD, CD, AH, HB = (h[k] for k in ["AB", "BC", "BD", "CD", "AH", "HB"])
        dau_a = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau_a)
        cu = dung_trang(dong_a(), gach.get_y() - 0.18)
        s.add(dau_a, gach, *cu.dong)
        dau = dau_cau(Y_DAU, *DAU_B)
        gach_b = gach_duoi(dau)
        trang = Trang(gach_b.get_y() - 0.18, YG0)
        gB, gD, gX = (h["gABH"], "vang"), (h["gBDC"], "vang"), (h["gCBD"], "ngoc")
        vH, vC = (h["vuong_H"], "ngoc"), (h["vuong_BCD"], "ngoc")
        tAHB, tBCD = (h["tgAHB"], "vang"), (h["tgBCD"], "ngoc")
        GIU = [k for k in VIS_A if k not in ("OC", "vuong_C")]

        def mo_cau_b():
            return [FadeOut(VGroup(dau_a, *cu.dong), shift=UP * 0.2), Transform(gach, gach_b),
                    FadeOut(h1["OC"]), FadeOut(h1["vuong_C"])]

        def doi_hinh():
            s.remove(*[h1[k] for k in VIS_A])
            s.add(*[h[k] for k in GIU])
            return toi(s, BD, ve=[BD], ra=[D])

        # 09 "Câu bê. Ta kẻ đường kính bê đê, rồi nối xê với đê."
        doc_t(s, 9,
              (None, mo_cau_b, 0.8),
              (None, lambda: [hien(dau)], 0.7),
              ("đường kính bê đê", doi_hinh, 0.7),
              ("nối xê với đê", lambda: toi(s, CD, ve=[CD]), 0.6),
              (None, lambda: toi(s), 0.3))
        # 10 "Tam giác a hát bê vuông tại hát. Nếu tam giác bê xê đê cũng vuông, thì ta chỉ cần thêm một cặp góc bằng nhau."
        doc_t(s, 10,
              (None, lambda: toi(s, tAHB, vH), 0.6),
              ("nếu tam giác bê xê đê", lambda: toi(s, tAHB, tBCD), 0.6),
              ("chỉ cần thêm", lambda: toi(s) + trang.them(
                  pp(r" hai tam giác vuông $\Rightarrow$ chỉ cần thêm \textbf{một cặp góc bằng nhau}.")), 0.8))
        # 11 "Góc bê xê đê là góc nội tiếp chắn nửa đường tròn. Nên góc bê xê đê bằng chín mươi độ."
        doc_t(s, 11,
              (None, lambda: toi(s, BC, CD, BD), 0.5),
              ("nửa đường tròn", lambda: toi(s, BC, CD, (BD, "vang")), 0.5),
              ("nên góc bê xê đê", lambda: toi(s, vC, ve=[h["vuong_BCD"]]) + trang.them(dong(
                  r"$\widehat{BCD} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn)")), 0.8))
        # 12 "A bê là tiếp tuyến, nên a bê vuông góc với bê đê. Do đó góc a bê hát cộng góc xê bê đê bằng chín mươi độ."
        doc_t(s, 12,
              (None, lambda: toi(s, (AB, "vang"), (BD, "vang"), (h["vuong_B"], "ngoc")), 0.6),
              ("do đó", lambda: toi(s, gB, gX) + trang.them(dong(
                  r"$AB\perp BD$ (tiếp tuyến) $\Rightarrow \widehat{ABH} + \widehat{CBD} = 90^\circ$")), 0.8))
        # 13 "Tam giác bê xê đê vuông tại xê, nên góc bê đê xê cộng góc xê bê đê cũng bằng chín mươi độ. Suy ra góc a bê hát bằng góc bê đê xê, vì cùng phụ với góc xê bê đê."
        doc_t(s, 13,
              (None, lambda: toi(s, tBCD, vC) + trang.them(dong(
                  r"$\triangle BCD$ vuông tại $C$ $\Rightarrow \widehat{BDC} + \widehat{CBD} = 90^\circ$")), 0.8),
              ("góc bê đê xê", lambda: toi(s, gD), 0.35),
              ("góc xê bê đê", lambda: toi(s, gD, gX), 0.35),
              ("suy ra", lambda: toi(s, gB, gD) + trang.them(dong(
                  r"$\Rightarrow \widehat{ABH} = \widehat{BDC}$ (cùng phụ $\widehat{CBD}$)")), 0.8),
              ("cùng phụ", lambda: toi(s, gB, gD, gX), 0.4))
        # 14 "Xét tam giác a hát bê và tam giác bê xê đê. Có góc a hát bê bằng góc bê xê đê, cùng bằng chín mươi độ. Và góc a bê hát bằng góc bê đê xê."
        doc_t(s, 14,
              (None, lambda: toi(s) + trang.lat() + trang.them(dong(r"Xét $\triangle AHB$ và $\triangle BCD$ có:")), 0.8),
              ("góc a hát bê", lambda: toi(s, vH, vC) + trang.them(dong(
                  r"$\widehat{AHB} = \widehat{BCD} = 90^\circ$", r" (câu a; chứng minh trên)", mau={0: NGOC})), 0.7),
              ("và góc a bê hát", lambda: toi(s, gB, gD) + trang.them(dong(
                  r"$\widehat{ABH} = \widehat{BDC}$", r" (chứng minh trên)", mau={0: VANG})), 0.7))
        # 15 "Suy ra tam giác a hát bê đồng dạng với tam giác bê xê đê, theo trường hợp góc góc."
        doc_t(s, 15,
              (None, lambda: toi(s, tAHB, tBCD) + trang.them(dong(
                  r"$\Rightarrow \triangle AHB \backsim \triangle BCD$ (g.g)")), 0.8),
              (None, lambda: toi(s), 0.3))
        d_ti = dong(r"$\Rightarrow \dfrac{AB}{BD} = \dfrac{HB}{CD} \Rightarrow AB = \dfrac{HB\cdot BD}{CD}$")
        # 16 "Do đó a bê trên bê đê bằng hát bê trên xê đê. Nên a bê bằng hát bê nhân bê đê, chia cho xê đê."
        doc_t(s, 16,
              (None, lambda: trang.them(d_ti), 0.7),
              ("a bê trên", lambda: toi(s, (AB, "vang"), (BD, "vang")), 0.35),
              ("hát bê trên", lambda: toi(s, (AB, "vang"), (BD, "vang"), (HB, "ngoc"), (CD, "ngoc")), 0.35),
              ("nên a bê", lambda: toi(s, (AB, "vang")), 0.4))
        # 17 "Mà hát là trung điểm của bê xê, nên hát bê bằng bê xê chia hai. Vậy a bê bằng bê xê nhân bê đê, chia cho hai lần xê đê."
        doc_t(s, 17,
              (None, lambda: toi(s, (HB, "vang"), (h["HC"], "vang")) + trang.lat(giu=[d_ti]) + trang.them(dong(
                  r"Mà $HB = \dfrac{BC}{2}$ ($H$ là trung điểm của $BC$)")), 0.8),
              ("vậy", lambda: toi(s, (AB, "vang"), (BC, "ngoc"), (BD, "ngoc"), (CD, "vang")) + trang.them(
                  dong(KQ_B, khung=True)), 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 4 — Câu c (18–28)
VIS_B = [k for k in VIS_A if k not in ("OC", "vuong_C")] + CAU_B + ["vuong_BCD"]
GIU_C = [k for k in VIS_B if k not in ("H", "vuong_H", "vach_H", "AC")]


class Canh4(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h1 = hinh(P_O2, "b")
        s.add(*[h1[k] for k in VIS_B])
        h = hinh(P_OC, "c", K_C, R_C)
        O, A, B, C, D = (h[t] for t in "OABCD")
        AB, BC, BD, CD, AD = (h[k] for k in ["AB", "BC", "BD", "CD", "AD"])
        dau_b = dau_cau(Y_DAU, *DAU_B)
        gach = gach_duoi(dau_b)
        kqb = dong(KQ_B, khung=True)
        cu = dung_trang([kqb], gach.get_y() - 0.18)
        s.add(dau_b, gach, kqb)
        dau = dau_cau(Y_DAU, *DAU_C)
        gach_c = gach_duoi(dau)
        trang = Trang(gach_c.get_y() - 0.18, YG0)
        tBCD, tABD = (h["tgBCD"], "ngoc"), (h["tgABD"], "vang")
        vB, vC = (h["vuong_B"], "vang"), (h["vuong_BCD"], "ngoc")

        def mo_cau_c():
            return [FadeOut(VGroup(dau_b, kqb), shift=UP * 0.2), Transform(gach, gach_c),
                    *[FadeOut(h1[k]) for k in ["H", "vuong_H", "vach_H", "AC"]]]

        def truot():
            return [Transform(h1[k], h[k]) for k in GIU_C]

        def ve_ad():
            s.remove(*[h1[k] for k in GIU_C])
            s.add(*[h[k] for k in GIU_C])
            return toi(s, AD, ve=[AD])

        # 18 "Câu xê. Với xê đê bằng rờ trên hai, ta vẽ lại hình cho đúng số đo, và nối a với đê."
        doc_t(s, 18,
              (None, mo_cau_c, 0.8),
              (None, lambda: [hien(dau)], 0.7),
              ("vẽ lại hình", truot, 1.4),
              ("nối a với đê", ve_ad, 0.6),
              (None, lambda: toi(s), 0.3))
        thu = dong(r"\textbf{Thử làm trước khi xem sơ đồ nhé!}", nhan=True)
        thu.align_to([X0, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.25, 0], UP)
        # 19 "Thử làm trước khi xem sơ đồ nhé."
        doc_t(s, 19,
              (None, lambda: [hien(thu)], 0.8),
              (None, lambda: [Indicate(thu, color=VANG_DE, scale_factor=1.05)], 0.8))
        # ======== SƠ ĐỒ (đọc chậm 0.85)
        t1 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ}", r" — câu c: tính $AD$")
        n1 = [nut((r"AD^2", r"= AB^2 + BD^2"), ly=r"$\triangle ABD$ vuông tại $B$"),
              nut((r"BD", r"= 2R"), (r"AB", r"= \dfrac{BC\cdot BD}{2CD}"), ly=r"đường kính; công thức câu b"),
              nut((r"BC^2", r"= BD^2 - CD^2"), ly=r"$\triangle BCD$ vuông tại $C$"),
              khung_dk(r"BD = 2R,\ \ CD = \dfrac{R}{2}")]
        m1 = so_do_chuoi(n1, t1.get_bottom()[1] - 0.25, YG0 + 0.05)

        def hn(*ks, mui_=()):
            return [hien(n1[k]) for k in ks] + [GrowArrow(m1[x]) for x in mui_]

        # 20 "Muốn tính a đê, ta xét tam giác a bê đê, vuông tại bê. Khi đó cần biết a bê và bê đê."
        doc_t(s, 20,
              (None, lambda: [FadeOut(VGroup(dau, gach, thu), shift=UP * 0.2), hien(t1)], 0.8),
              ("tam giác a bê đê", lambda: hn(0) + toi(s, tABD, vB), 0.7),
              ("cần biết", lambda: hn(1, mui_=[0]) + toi(s, (AB, "vang"), (BD, "ngoc")), 0.7))
        # 21 "Bê đê là đường kính, bằng hai rờ. Còn a bê tính theo công thức ở câu bê, nên cần thêm bê xê."
        doc_t(s, 21,
              (None, lambda: toi(s, (BD, "ngoc")), 0.4),
              ("còn a bê", lambda: toi(s, (AB, "vang")), 0.4),
              ("cần thêm bê xê", lambda: hn(2, mui_=[1]) + toi(s, (BC, "vang")), 0.7))
        # 22 "Bê xê có được từ tam giác bê xê đê vuông tại xê, với xê đê bằng rờ trên hai."
        doc_t(s, 22,
              ("tam giác bê xê đê", lambda: toi(s, tBCD, vC), 0.6),
              ("với xê đê", lambda: hn(3, mui_=[2]) + toi(s, tBCD, (CD, "vang")), 0.7),
              (None, lambda: toi(s), 0.3))
        sd1 = VGroup(t1, *n1, *m1)
        # ======== GIẢI
        # 23 "Bây giờ ta trình bày từ dưới lên. Tam giác bê xê đê vuông tại xê, nên bê xê bình phương bằng bê đê bình phương trừ xê đê bình phương."
        doc_t(s, 23,
              (None, lambda: [FadeOut(sd1, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)], 0.9),
              ("tam giác bê xê đê", lambda: toi(s, tBCD, vC) + trang.them(dong(
                  r"$\triangle BCD$ vuông tại $C$: $BC^2 = BD^2 - CD^2$")), 0.8))
        # 24 "Tức là bốn rờ bình phương trừ rờ bình phương trên bốn, được mười lăm rờ bình phương trên bốn. Suy ra bê xê bằng rờ căn mười lăm trên hai."
        doc_t(s, 24,
              (None, lambda: trang.them(dong(r"$= 4R^2 - \dfrac{R^2}{4} = \dfrac{15R^2}{4}$")), 0.8),
              ("suy ra", lambda: toi(s, (BC, "vang")) + trang.them(dong(
                  r"$\Rightarrow BC = \dfrac{R\sqrt{15}}{2}$")), 0.8))
        # 25 "Theo câu bê, a bê bằng bê xê nhân bê đê, chia cho hai lần xê đê. Thay số vào, ta được a bê bằng rờ căn mười lăm."
        doc_t(s, 25,
              (None, lambda: toi(s, (AB, "vang"), (BC, "ngoc"), (BD, "ngoc"), (CD, "vang")) + trang.them(dong(
                  r"Theo câu b: $AB = \dfrac{BC\cdot BD}{2CD}$")), 0.8),
              ("thay số", lambda: trang.them(dong(
                  r"$= \dfrac{R\sqrt{15}}{2}\cdot 2R : \left(2\cdot\dfrac{R}{2}\right) = R\sqrt{15}$")), 0.8),
              (None, lambda: toi(s), 0.3))
        # 26 "Tam giác a bê đê vuông tại bê, vì a bê là tiếp tuyến. Nên a đê bình phương bằng a bê bình phương cộng bê đê bình phương."
        doc_t(s, 26,
              (None, lambda: toi(s, tABD, vB) + trang.lat() + trang.them(dong(
                  r"$\triangle ABD$ vuông tại $B$ ($AB$ là tiếp tuyến):")), 0.8),
              ("nên a đê", lambda: toi(s, (AD, "vang")) + trang.them(dong(r"$AD^2 = AB^2 + BD^2$")), 0.7))
        # 27 "Tức là mười lăm rờ bình phương cộng bốn rờ bình phương, bằng mười chín rờ bình phương."
        doc_t(s, 27,
              (None, lambda: trang.them(dong(r"$= 15R^2 + 4R^2 = 19R^2$")), 0.8))
        # 28 "Vậy a đê bằng rờ căn mười chín."
        doc_t(s, 28,
              (None, lambda: toi(s, (AD, "vang")) + trang.them(dong(r"Vậy $AD = R\sqrt{19}$.", khung=True)), 0.8),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)
