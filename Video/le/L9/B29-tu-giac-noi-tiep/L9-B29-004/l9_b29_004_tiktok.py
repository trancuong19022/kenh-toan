r"""L9-B29-004 — Ôn thi vào 10 (file TS10 tổng hợp ôn tập), ĐỀ 4 BÀI 2 — bản DỌC TikTok, CÂM (thầy 2026-12-24: chưa cần tiếng).
△ABC nhọn (AB < AC) nội tiếp (O; R), đường cao AH; M, N hình chiếu của H trên AB, AC.
a) AMHN nội tiếp; b) AM·AB = AH² (△AMH ∽ △AHB) ⇒ AM·AB = AN·AC; c) ∠BAC = 60°, R = 3 cm: S quạt cung nhỏ BC = 3π cm².
  Canh1 intro + đề + vẽ hình 00–04 · Canh2 câu a 05–08 · Canh3 câu b 09–15 · Canh4 câu c (sơ đồ → giải) 16–24
Lệnh (trong thư mục này):  ..\..\..\..\..\render.ps1 l9_b29_004_tiktok.py -ql -cau 4,8,15,24
"""
import sys
from pathlib import Path

_d = Path(__file__).absolute().parent
_l9 = _d.parents[1]
for _x in [_d, _d.parent, _l9 / "B16-vi-tri-tuong-doi-duong-thang-va-duong-tron" / "L9-B16-001",
           _l9 / "B16-vi-tri-tuong-doi-duong-thang-va-duong-tron" / "L9-B16-007"]:
    sys.path.insert(0, str(_x))
_p = _d
while not (_p / "thu-vien" / "manim").is_dir() and _p.parent != _p:
    _p = _p.parent
sys.path.insert(0, str(_p / "thu-vien" / "manim"))

from ts10_chung import *
khoi_tao(__file__)
YG0, YG1 = yg()

# ================================================================ HÌNH: A trên (105°), B dưới trái (215°), C dưới phải (335°) → ∠BAC = 60°
R_ = 1.75
TEN = "OABCHMN"


def diem(pO, r=R_):
    O = np.asarray(pO, dtype=float)
    A, B, C = tren_tron(O, r, 105), tren_tron(O, r, 215), tren_tron(O, r, 335)
    H = chan(A, B, C)
    return dict(O=O, A=A, B=B, C=C, H=H, M=chan(H, A, B), N=chan(H, A, C))


R1 = 1.4                                    # Cảnh 1: hình nhỏ hơn, nhường chỗ cho đề
P_O = v3(CX, Y0 + 0.5 + R1)                 # Cảnh 1: hình sát đáy
P_O2 = v3(CX, YG1 - 0.4 - R_)               # Cảnh 2–4: hình sát trên
Y_DAU = P_O2[1] - R_ - 0.3


def hinh(pO=P_O, giai="de", r=None):
    r = r or (R1 if pO is P_O else R_)
    P = diem(pO, r)
    h = {t: Diem(t, P[t], UP) for t in TEN}
    O, A, B, C, H, M, N = (h[t] for t in TEN)
    h["(O)"] = duong_tron(O, r)
    for t in ["AB", "AC", "BC", "AH", "HM", "HN", "HB", "HC", "OB", "OC", "MN"]:
        h[t] = doan(h[t[0]], h[t[1]])
    h["vH"] = goc_vuong(H, A, C, a=A_VUONG)
    h["vM"] = goc_vuong(M, A, H, a=A_VUONG)
    h["vN"] = goc_vuong(N, A, H, a=A_VUONG)
    h["gAMH"] = GocSang(A, M, H, r=0.3)
    h["gANH"] = GocSang(A, N, H, r=0.3)
    h["gAHB"] = GocSang(A, H, B, r=0.3)
    h["gAHC"] = GocSang(A, H, C, r=0.3)
    h["gA_B"] = GocSang(H, A, B, r=0.55)          # góc HAB (chung)
    h["gA_C"] = GocSang(H, A, C, r=0.55)
    h["gBAC"] = GocSang(B, A, C, r=0.5)
    h["tgAMH"] = HinhSang(A, M, H, canh=[h["AB"], h["HM"], h["AH"]], to=0.42)
    h["tgAHB"] = HinhSang(A, H, B, canh=[h["AH"], h["HB"], h["AB"]], to=0.3)
    h["tgANH"] = HinhSang(A, N, H, canh=[h["AC"], h["HN"], h["AH"]], to=0.42)
    h["tgAHC"] = HinhSang(A, H, C, canh=[h["AH"], h["HC"], h["AC"]], to=0.3)
    h["tgAMHN"] = HinhSang(A, M, H, N, canh=[h["HM"], h["HN"]], to=0.3)
    h["quat"] = quat(O, r, B, C)
    net_ = ["(O)", "AB", "AC", "BC", "AH", "HM", "HN", "vH", "vM", "vN"]
    if giai == "c":
        net_ += ["OB", "OC"]
    h["_net_nhan"] = [h[x] for x in net_]
    h["_diem_nhan"] = [h[t] for t in TEN]
    h["_bao_cao_nhan"] = dat_nhan_toi_uu(h["_diem_nhan"], h["_net_nhan"], khe=0.1)
    return h


VE = ["(O)", "O", "A", "B", "C", "AB", "AC", "BC", "AH", "vH", "H", "HM", "vM", "M", "HN", "vN", "N"]


def khoi_chu():
    return khoi_de(
        [r" Cho $\triangle ABC$ có ba góc nhọn ($AB<AC$) nội tiếp đường tròn $(O;R)$, đường cao $AH$."
         r" Gọi $M$, $N$ lần lượt là hình chiếu của $H$ trên cạnh $AB$ và $AC$."],
        [("a)", r"Chứng minh tứ giác $AMHN$ nội tiếp."),
         ("b)", r"Chứng minh $AM\cdot AB = AH^2$. Từ đó chứng minh $AM\cdot AB = AN\cdot AC$."),
         ("c)", r"Cho $\widehat{BAC} = 60^\circ$ và $R = 3$ cm. Tính diện tích hình quạt tròn ứng với cung nhỏ $BC$.")],
        P_O[1] + R1 + 0.75)


DAU_A = (r"\textbf{a)}", r" Chứng minh tứ giác $AMHN$ nội tiếp.")
DAU_B = (r"\textbf{b)}", r" Chứng minh $AM\cdot AB = AH^2$ và $AM\cdot AB = AN\cdot AC$.")
DAU_C = (r"\textbf{c)}", r" $\widehat{BAC} = 60^\circ$, $R = 3$ cm. Tính $S_{\text{quạt}}$ cung nhỏ $BC$.")


# ================================================================ CẢNH 1 — intro + đề + vẽ hình (00–04)
class Canh1(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        intro_ts10(s, 4, 2)
        de, ca, cb, cc = khoi_chu()
        h = hinh()
        O, A, B, C, H, M, N = (h[t] for t in TEN)
        tron, AB, AC, BC, AH, HM, HN = (h[k] for k in ["(O)", "AB", "AC", "BC", "AH", "HM", "HN"])
        # 01
        doc_t(s, 1,
              (None, [hien(de)], 1.2),
              ("tam giác a bê xê", lambda: toi(s, AB, AC, BC, ve=[AB, AC, BC], ra=[A, B, C]), 1.0),
              ("đường tròn tâm o", lambda: toi(s, tron, ve=[tron], ra=[O]), 1.0),
              ("đường cao a hát", lambda: toi(s, AH, ve=[AH, h["vH"]], ra=[H]), 0.8),
              (None, lambda: toi(s), 0.3))
        # 02
        doc_t(s, 2,
              ("gọi mờ", lambda: toi(s, HM, ve=[HM, h["vM"]], ra=[M]), 0.7),
              ("và nờ", lambda: toi(s, HN, ve=[HN, h["vN"]], ra=[N]), 0.7),
              ("câu a", lambda: toi(s, (h["tgAMHN"], "vang")) + [hien(ca)], 0.8),
              (None, lambda: toi(s), 0.3))
        # 03
        doc_t(s, 3,
              (None, [hien(cb)], 0.8),
              ("chứng minh a mờ", lambda: toi(s, (AB, "vang"), (AH, "ngoc")), 0.5),
              ("từ đó", lambda: toi(s, (AB, "vang"), (AC, "ngoc")), 0.5),
              (None, lambda: toi(s), 0.3))
        # 04
        doc_t(s, 4,
              (None, [hien(cc)], 0.8),
              ("góc bê a xê", lambda: toi(s, (h["gBAC"], "vang")), 0.5),
              ("cung nhỏ bê xê", lambda: toi(s, B, C), 0.5),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 2 — Câu a (05–08)
class Canh2(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        chu1 = khoi_chu()
        h1 = hinh()
        s.add(chu1, *[h1[k] for k in VE])
        h = hinh(P_O2)
        DICH = P_O2 - P_O
        dau = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau)
        trang = Trang(gach.get_y() - 0.18, YG0)
        gM, gN = (h["gAMH"], "vang"), (h["gANH"], "ngoc")

        def doi_canh():
            return [FadeOut(chu1, shift=UP * 0.3), *[Transform(h1[k], h[k]) for k in VE], ten_xuong_day(khung)]

        def thay_hinh():
            s.remove(*[h1[k] for k in VE])
            s.add(*[h[k] for k in VE])
            return [hien(dau), Create(gach)]

        # 05
        doc_t(s, 5,
              (None, doi_canh, 1.0),
              (None, thay_hinh, 0.7),
              ("tứ giác a mờ hát nờ", lambda: toi(s, (h["tgAMHN"], "vang")), 0.6),
              ("tổng hai góc đối", lambda: toi(s, gM, gN) + trang.them(
                  pp(r" chứng minh \textbf{tổng hai góc đối} bằng $180^\circ$.")), 0.8),
              (None, lambda: toi(s), 0.3))
        # 06
        doc_t(s, 6,
              (None, lambda: toi(s, h["HM"], h["AB"]) + trang.them(dong(
                  r"$HM\perp AB$ $\Rightarrow \widehat{AMH} = 90^\circ$")), 0.8),
              ("nên góc", lambda: toi(s, gM), 0.4))
        # 07
        doc_t(s, 7,
              (None, lambda: toi(s, h["HN"], h["AC"]) + trang.them(dong(
                  r"$HN\perp AC$ $\Rightarrow \widehat{ANH} = 90^\circ$")), 0.8),
              ("nên góc", lambda: toi(s, gN), 0.4))
        # 08
        doc_t(s, 8,
              (None, lambda: toi(s, gM, gN) + trang.them(dong(
                  r"$\Rightarrow \widehat{AMH} + \widehat{ANH} = 180^\circ$")), 0.8),
              ("vị trí đối nhau", lambda: toi(s, gM, gN, (h["tgAMHN"], "vang")), 0.5),
              ("vậy", lambda: trang.them(dong(r"Vậy tứ giác $AMHN$ nội tiếp.", khung=True)), 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 3 — Câu b (09–15)
class Canh3(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2)
        s.add(*[h[k] for k in VE])
        AB, AC, AH, HM, HN = (h[k] for k in ["AB", "AC", "AH", "HM", "HN"])
        dau_a = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau_a)
        kq_a = dong(r"Vậy tứ giác $AMHN$ nội tiếp.", khung=True)
        dung_trang([kq_a], gach.get_y() - 0.18)
        s.add(dau_a, gach, kq_a)
        dau = dau_cau(Y_DAU, *DAU_B)
        gach_b = gach_duoi(dau)
        trang = Trang(gach_b.get_y() - 0.18, YG0)
        tAMH, tAHB = (h["tgAMH"], "vang"), (h["tgAHB"], "ngoc")
        tANH, tAHC = (h["tgANH"], "vang"), (h["tgAHC"], "ngoc")
        AM = Line(h["A"].p, h["M"].p)
        AN = Line(h["A"].p, h["N"].p)

        # 09
        doc_t(s, 9,
              (None, lambda: [FadeOut(VGroup(dau_a, kq_a), shift=UP * 0.2), Transform(gach, gach_b)], 0.8),
              (None, lambda: [hien(dau)], 0.7),
              ("tức là", lambda: toi(s, (AB, "vang"), (AH, "ngoc")) + trang.them(dong(
                  r"$AM\cdot AB = AH^2 \;\Leftrightarrow\; \dfrac{AM}{AH} = \dfrac{AH}{AB}$")), 0.8),
              ("hai tam giác đồng dạng", lambda: toi(s, tAMH, tAHB), 0.6))
        # 10
        doc_t(s, 10,
              (None, lambda: trang.them(dong(r"Xét $\triangle AMH$ và $\triangle AHB$ có:")), 0.8),
              ("góc a mờ hát", lambda: toi(s, (h["gAMH"], "ngoc"), (h["gAHB"], "ngoc")) + trang.them(dong(
                  r"$\widehat{AMH} = \widehat{AHB} = 90^\circ$", mau={0: NGOC})), 0.7))
        # 11
        doc_t(s, 11,
              (None, lambda: toi(s, (h["gA_B"], "vang")) + trang.them(dong(
                  r"$\widehat{HAB}$", r" là góc chung", mau={0: VANG})), 0.7))
        # 12
        doc_t(s, 12,
              (None, lambda: toi(s, tAMH, tAHB) + trang.them(dong(
                  r"$\Rightarrow \triangle AMH \backsim \triangle AHB$ (g.g)")), 0.8),
              (None, lambda: toi(s), 0.3))
        # 13
        d13a = dong(r"$\Rightarrow \dfrac{AM}{AH} = \dfrac{AH}{AB}$")
        d13 = dong(r"$\Rightarrow AM\cdot AB = AH^2$ \;(1)")
        doc_t(s, 13,
              (None, lambda: trang.them(d13a), 0.8),
              ("nên a mờ", lambda: trang.them(d13) + toi(s, (AB, "vang"), (AH, "ngoc")), 0.7))
        # 14
        d14 = dong(r"Tương tự: $\triangle ANH \backsim \triangle AHC$ (g.g)")
        d14b = dong(r"$\Rightarrow AN\cdot AC = AH^2$ \;(2)")
        doc_t(s, 14,
              (None, lambda: toi(s, tANH, tAHC) + trang.lat(giu=[d13]) + trang.them(d14), 0.8),
              ("ta được", lambda: trang.them(d14b) + toi(s, (AC, "vang"), (AH, "ngoc")), 0.7))
        # 15
        doc_t(s, 15,
              (None, lambda: toi(s, (AB, "vang"), (AC, "ngoc")) + trang.them(dong(
                  r"Từ (1), (2): $AM\cdot AB = AN\cdot AC$.", khung=True)), 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 4 — Câu c (16–24)
class Canh4(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2, "c")
        s.add(*[h[k] for k in VE])
        O, B, C = h["O"], h["B"], h["C"]
        dau_b = dau_cau(Y_DAU, *DAU_B)
        gach = gach_duoi(dau_b)
        kq_b = dong(r"Từ (1), (2): $AM\cdot AB = AN\cdot AC$.", khung=True)
        dung_trang([kq_b], gach.get_y() - 0.18)
        s.add(dau_b, gach, kq_b)
        dau = dau_cau(Y_DAU, *DAU_C)
        gach_c = gach_duoi(dau)
        trang = Trang(gach_c.get_y() - 0.18, YG0)
        cung_BC = cung(O, B, C)
        gBAC = (h["gBAC"], "vang")
        # 16
        doc_t(s, 16,
              (None, lambda: [FadeOut(VGroup(dau_b, kq_b), shift=UP * 0.2), Transform(gach, gach_c)], 0.8),
              (None, lambda: [hien(dau)], 0.7),
              ("góc bê a xê", lambda: toi(s, gBAC), 0.5),
              ("hình quạt tròn", lambda: toi(s, (cung_BC, "vang"), ve=[h["OB"], h["OC"]]) + [FadeIn(h["quat"])], 0.8),
              (None, lambda: toi(s), 0.3))
        thu = thu_lam(s, 17, gach_c.get_y() - 0.25)
        # ======== SƠ ĐỒ
        t1 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ}", r" — câu c: tính $S_{\text{quạt}}$")
        n1 = [nut((r"S", r"= \dfrac{\pi R^2 n}{360}"), ly=r"công thức diện tích hình quạt"),
              nut((r"n", r"= \text{sđ}\,\overset{\frown}{BC}"), ly=r"số đo cung nhỏ $BC$"),
              nut((r"\text{sđ}\,\overset{\frown}{BC}", r"= 2\,\widehat{BAC}"),
                  ly=r"góc nội tiếp bằng nửa số đo cung bị chắn"),
              khung_dk(r"\widehat{BAC} = 60^\circ,\ \ R = 3\text{ cm}")]
        m1 = so_do_chuoi(n1, t1.get_bottom()[1] - 0.25, YG0 + 0.05)

        def hn(*ks, mui_=()):
            return [hien(n1[k]) for k in ks] + [GrowArrow(m1[x]) for x in mui_]

        # 18
        doc_t(s, 18,
              (None, lambda: [FadeOut(VGroup(dau, gach, thu), shift=UP * 0.2), hien(t1)], 0.8),
              ("công thức", lambda: hn(0), 0.7),
              ("số đo nờ", lambda: hn(1, mui_=[0]) + toi(s, (cung_BC, "vang")), 0.7))
        # 19
        doc_t(s, 19,
              ("góc nội tiếp", lambda: toi(s, (cung_BC, "vang"), gBAC), 0.6))
        # 20
        doc_t(s, 20,
              ("nên số đo", lambda: hn(2, mui_=[1]), 0.7),
              (None, lambda: hn(3, mui_=[2]), 0.7),
              (None, lambda: toi(s), 0.3))
        sd1 = VGroup(t1, *n1, *m1)
        # ======== GIẢI
        d21 = dong(r"$\Rightarrow \text{sđ}\,\overset{\frown}{BC} = 2\,\widehat{BAC} = 120^\circ$")
        # 21
        doc_t(s, 21,
              (None, lambda: [FadeOut(sd1, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)], 0.9),
              ("góc bê a xê", lambda: toi(s, gBAC, (cung_BC, "vang")) + trang.them(dong(
                  r"$\widehat{BAC}$ là góc nội tiếp chắn cung nhỏ $BC$")), 0.8),
              ("nên số đo", lambda: trang.them(d21), 0.8))
        # 22
        doc_t(s, 22,
              (None, lambda: toi(s) + trang.lat(giu=[d21]) + trang.them(dong(
                  r"Diện tích hình quạt tròn ứng với cung nhỏ $BC$:")), 0.8),
              ("ét bằng", lambda: trang.them(dong(r"$S = \dfrac{\pi R^2 n}{360}$")), 0.7))
        # 23
        doc_t(s, 23,
              (None, lambda: trang.them(dong(r"$= \dfrac{\pi\cdot 3^2\cdot 120}{360}$")), 0.8))
        # 24
        doc_t(s, 24,
              (None, lambda: [Indicate(h["quat"], color=VANG_DE, scale_factor=1.0)] + trang.them(dong(
                  r"$= 3\pi \approx 9{,}42$ (cm$^2$).", khung=True)), 0.8),
              (None, lambda: [], 0.6))
        nghi_canh(s)
