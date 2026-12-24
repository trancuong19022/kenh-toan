r"""L9-B29-001 — Ôn thi vào 10 (file TS10 tổng hợp ôn tập), ĐỀ 1 BÀI 7 — bản DỌC TikTok, CÂM (thầy 2026-12-24).
△ABC nhọn (AB < AC) nội tiếp (O; R); đường cao BE, CF cắt nhau tại H; M, I trung điểm BC, AH.
a) BCEF nội tiếp (E, F ∈ đường tròn đường kính BC, tâm M); AEHF nội tiếp (đường kính AH, tâm I); AF·AB = AE·AC (△AFC ∽ △AEB).
b) N = AH ∩ EF, K = BC ∩ EF: ME = MF, IE = IF ⇒ MI ⊥ EF; IN ⊥ KM ⇒ N trực tâm △KMI ⇒ MN ⊥ KI.
c) ∠BAC = 60°: ∠BOC = 120°, BC = R√3 (△OMB vuông, ∠BOM = 60°), S quạt OBC = πR²/3. Hình vẽ ∠BAC = 60° (A 120°, B 210°, C 330°).
  Canh1 intro + đề 00–04 · Canh2 câu a 05–12 · Canh3 câu b 13–19 · Canh4 câu c 20–31
Lệnh:  ..\..\..\..\..\render.ps1 l9_b29_001_tiktok.py -ql -cau 4,9,12,16,19,24,25,29,31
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

# ================================================================ HÌNH
R_, R1 = 1.7, 1.3
TEN = "OABCEFHMINK"


def diem(pO, r):
    O = np.asarray(pO, dtype=float)
    A, B, C = tren_tron(O, r, 120), tren_tron(O, r, 210), tren_tron(O, r, 330)
    E, F = chan(B, A, C), chan(C, A, B)
    H = giao_dt(B, E, C, F)
    I = (A + H) / 2
    return dict(O=O, A=A, B=B, C=C, E=E, F=F, H=H, M=(B + C) / 2, I=I,
                N=giao_dt(A, H, E, F), K=giao_dt(E, F, B, C), D=chan(A, B, C))


P_O = v3(CX + 0.315 * R1, Y0 + 0.45 + R1)
P_O2 = v3(CX + 0.315 * R_, YG1 - 0.35 - R_)
Y_DAU = P_O2[1] - R_ - 0.15


def hinh(pO=P_O, giai="de"):
    r = R1 if pO is P_O else R_
    P = diem(pO, r)
    h = {t: Diem(t, P[t], UP) for t in TEN}
    O, A, B, C, E, F, H, M, I, N, K = (h[t] for t in TEN)
    h["(O)"] = duong_tron(O, r)
    for t in ["AB", "AC", "BC", "BE", "CF", "AH", "EF", "KF", "KB", "KI", "MN", "MI", "ME", "MF", "IE", "IF",
              "OB", "OC", "OM", "BM", "AF", "AE", "FC", "EB"]:
        h[t] = doan(h[t[0]], h[t[1]])
    h["HD"] = doan(H, P["D"], khuat=True)
    h["(M)"] = DashedVMobject(Circle(radius=np.linalg.norm(P["B"] - P["M"]), arc_center=P["M"], stroke_width=1.5,
                                     color=WHITE), num_dashes=80).set_stroke(opacity=0.7)
    h["(I)"] = DashedVMobject(Circle(radius=np.linalg.norm(P["A"] - P["I"]), arc_center=P["I"], stroke_width=1.5,
                                     color=WHITE), num_dashes=50).set_stroke(opacity=0.7)
    h["vE"] = goc_vuong(E, B, C, a=A_VUONG)
    h["vF"] = goc_vuong(F, C, B, a=A_VUONG)
    h["vD"] = goc_vuong(P["D"], A, C, a=A_VUONG)
    h["vM"] = goc_vuong(M, O, C, a=A_VUONG)
    h["gBEC"] = GocSang(B, E, C, r=0.28)
    h["gBFC"] = GocSang(B, F, C, r=0.28)
    h["gAEH"] = GocSang(A, E, H, r=0.28)
    h["gAFH"] = GocSang(A, F, H, r=0.28)
    h["gA"] = GocSang(B, A, C, r=0.45)
    h["gBOC"] = GocSang(B, O, C, r=0.35)
    h["gBOM"] = GocSang(B, O, M, r=0.45)
    h["tgBEC"] = HinhSang(B, E, C, canh=[h["BE"], h["BC"]], to=0.3)
    h["tgBFC"] = HinhSang(B, F, C, canh=[h["CF"], h["BC"]], to=0.3)
    h["tgAEHF"] = HinhSang(A, E, H, F, canh=[h["AE"], h["AF"]], to=0.3)
    h["tgBCEF"] = HinhSang(B, C, E, F, canh=[h["BC"], h["EF"]], to=0.3)
    h["tgAFC"] = HinhSang(A, F, C, canh=[h["AF"], h["FC"], h["AC"]], to=0.35)
    h["tgAEB"] = HinhSang(A, E, B, canh=[h["AE"], h["EB"], h["AB"]], to=0.35)
    h["tgKMI"] = HinhSang(K, M, I, canh=[h["KB"], h["BM"], h["MI"], h["KI"]], to=0.3)
    h["tgOMB"] = HinhSang(O, M, B, canh=[h["OM"], h["BM"], h["OB"]], to=0.42)
    h["quat"] = quat(O, r, B, C)
    net_ = ["(O)", "AB", "AC", "BC", "BE", "CF", "AH", "vE", "vF"]
    ds = "OABCEFHMI"
    if giai == "a":
        net_ += ["(M)", "(I)", "EF"]
    elif giai == "b":
        net_ += ["EF", "KF", "KB", "KI", "MN", "MI", "ME", "MF", "IE", "IF", "HD", "vD"]
        ds = "OABCEFHMINK"
    elif giai == "c":
        net_ += ["OB", "OC", "OM", "vM"]
    h["_net_nhan"] = [h[x] for x in net_]
    h["_diem_nhan"] = [h[t] for t in ds]
    h["_bao_cao_nhan"] = dat_nhan_toi_uu(h["_diem_nhan"], h["_net_nhan"], khe=0.08)
    return h


VE = ["(O)", "O", "A", "B", "C", "AB", "AC", "BC", "BE", "vE", "E", "CF", "vF", "F", "H", "AH", "M", "I"]


def khoi_chu():
    return khoi_de(
        [r" Cho tam giác $ABC$ có ba góc nhọn ($AB<AC$) nội tiếp đường tròn $(O;R)$. Kẻ đường cao $BE$ và $CF$"
         r" cắt nhau tại $H$. Gọi $M$, $I$ lần lượt là trung điểm của $BC$ và $AH$."],
        [("a)", r"Chứng minh các tứ giác $BCEF$, $AEHF$ nội tiếp và $AF\cdot AB = AE\cdot AC$."),
         ("b)", r"Gọi $N$ là giao điểm của $AH$ và $EF$, $K$ là giao điểm của đường thẳng $BC$ và đường thẳng $EF$."
                r" Chứng minh $MN$ vuông góc $KI$."),
         ("c)", r"Cho $\widehat{BAC} = 60^\circ$. Tính độ dài $BC$ và diện tích hình quạt $OBC$ của $(O)$ theo $R$.")],
        P_O[1] + R1 + 0.5)


DAU_A = (r"\textbf{a)}", r" $BCEF$, $AEHF$ nội tiếp; $AF\cdot AB = AE\cdot AC$.")
DAU_B = (r"\textbf{b)}", r" Chứng minh $MN\perp KI$.")
DAU_C = (r"\textbf{c)}", r" $\widehat{BAC} = 60^\circ$. Tính $BC$ và $S_{\text{quạt }OBC}$.")
KQ_A = r"Vậy $AF\cdot AB = AE\cdot AC$."
KQ_B = r"Vậy $MN\perp KI$."


# ================================================================ CẢNH 1 (00–04)
class Canh1(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        intro_ts10(s, 1, 7)
        de, ca, cb, cc = khoi_chu()
        h = hinh()
        O, A, B, C, E, F, H, M, I = (h[t] for t in "OABCEFHMI")
        # 01
        doc_t(s, 1,
              (None, [hien(de)], 1.2),
              ("tam giác a bê xê", lambda: toi(s, h["AB"], h["AC"], h["BC"], ve=[h["AB"], h["AC"], h["BC"]],
                                               ra=[A, B, C]), 1.0),
              ("đường tròn tâm o", lambda: toi(s, h["(O)"], ve=[h["(O)"]], ra=[O]), 0.9),
              ("đường cao bê e", lambda: toi(s, h["BE"], ve=[h["BE"], h["vE"]], ra=[E]), 0.7),
              ("xê ép", lambda: toi(s, h["CF"], ve=[h["CF"], h["vF"]], ra=[F]), 0.7),
              ("tại hát", lambda: toi(s, H, ra=[H]), 0.5),
              (None, lambda: toi(s), 0.3))
        # 02
        doc_t(s, 2,
              ("gọi mờ", lambda: toi(s, M, ra=[M]), 0.5),
              ("và i", lambda: toi(s, I, ve=[h["AH"]], ra=[I]), 0.7),
              ("câu a", lambda: toi(s) + [hien(ca)], 0.8),
              (None, lambda: toi(s), 0.3))
        # 03
        doc_t(s, 3,
              (None, [hien(cb)], 0.8),
              (None, lambda: toi(s), 0.3))
        # 04
        doc_t(s, 4,
              (None, [hien(cc)], 0.8),
              ("góc bê a xê", lambda: toi(s, (h["gA"], "vang")), 0.5),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 2 — câu a (05–12)
class Canh2(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        chu1 = khoi_chu()
        h1 = hinh()
        s.add(chu1, *[h1[k] for k in VE])
        h = hinh(P_O2, "a")
        dau = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau)
        trang = Trang(gach.get_y() - 0.18, YG0)
        d07 = dong(r"$\Rightarrow BCEF$ nội tiếp (đường tròn tâm $M$)", khung=True)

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
              ("tứ giác bê xê e ép", lambda: toi(s, (h["tgBCEF"], "vang"), ve=[h["EF"]]), 0.6),
              ("tam giác bê e xê", lambda: toi(s, (h["tgBEC"], "vang"), (h["gBEC"], "ngoc")) + trang.them(dong(
                  r"$\widehat{BEC} = 90^\circ$ $\Rightarrow E$ thuộc đường tròn đường kính $BC$")), 0.8))
        # 06
        doc_t(s, 6,
              (None, lambda: toi(s, (h["tgBFC"], "vang"), (h["gBFC"], "ngoc")) + trang.them(dong(
                  r"$\widehat{BFC} = 90^\circ$ $\Rightarrow F$ thuộc đường tròn đường kính $BC$")), 0.8))
        # 07
        doc_t(s, 7,
              (None, lambda: toi(s, (h["(M)"], "vang"), h["M"], ve=[h["(M)"]]), 0.9),
              ("tứ giác bê xê e ép", lambda: trang.them(d07), 0.8),
              (None, lambda: toi(s), 0.3))
        # 08
        doc_t(s, 8,
              (None, lambda: toi(s, (h["tgAEHF"], "vang")) + trang.lat(giu=[d07]), 0.7),
              ("góc a e hát", lambda: toi(s, (h["gAEH"], "vang"), (h["gAFH"], "ngoc")) + trang.them(dong(
                  r"$\widehat{AEH} + \widehat{AFH} = 90^\circ + 90^\circ = 180^\circ$")), 0.8))
        # 09
        doc_t(s, 9,
              (None, lambda: toi(s, (h["(I)"], "vang"), h["I"], ve=[h["(I)"]]) + trang.them(dong(
                  r"$\Rightarrow AEHF$ nội tiếp (đường tròn tâm $I$)", khung=True)), 0.9),
              (None, lambda: toi(s), 0.3))
        # 10
        tAFC, tAEB = (h["tgAFC"], "vang"), (h["tgAEB"], "ngoc")
        doc_t(s, 10,
              (None, lambda: [FadeOut(h["(M)"]), FadeOut(h["(I)"])] + trang.lat(), 0.6),
              ("xét tam giác", lambda: toi(s, tAFC, tAEB) + trang.them(dong(
                  r"Xét $\triangle AFC$ và $\triangle AEB$ có:")), 0.8),
              ("có góc a ép xê", lambda: toi(s, (h["gBFC"], "ngoc"), (h["gBEC"], "ngoc")) + trang.them(dong(
                  r"$\widehat{AFC} = \widehat{AEB} = 90^\circ$", mau={0: NGOC})), 0.7))
        # 11
        doc_t(s, 11,
              (None, lambda: toi(s, (h["gA"], "vang")) + trang.them(dong(
                  r"$\widehat{BAC}$", r" là góc chung", mau={0: VANG})), 0.7),
              ("suy ra", lambda: toi(s, tAFC, tAEB) + trang.them(dong(
                  r"$\Rightarrow \triangle AFC \backsim \triangle AEB$ (g.g)")), 0.8))
        # 12
        doc_t(s, 12,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow \dfrac{AF}{AE} = \dfrac{AC}{AB}$")), 0.8),
              ("vậy", lambda: toi(s, (h["AF"], "vang"), (h["AB"], "vang"), (h["AE"], "ngoc"), (h["AC"], "ngoc"))
               + trang.them(dong(KQ_A, khung=True)), 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 3 — câu b (13–19)
VIS_A = VE + ["EF"]


class Canh3(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2, "b")
        s.add(*[h[k] for k in VIS_A])
        dau_a = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau_a)
        kq_a = dong(KQ_A, khung=True)
        dung_trang([kq_a], gach.get_y() - 0.18)
        s.add(dau_a, gach, kq_a)
        dau = dau_cau(Y_DAU, *DAU_B)
        gach_b = gach_duoi(dau)
        trang = Trang(gach_b.get_y() - 0.18, YG0)
        tKMI = (h["tgKMI"], "vang")
        # 13
        doc_t(s, 13,
              (None, lambda: [FadeOut(VGroup(dau_a, kq_a), shift=UP * 0.2), Transform(gach, gach_b)], 0.8),
              (None, lambda: [hien(dau)], 0.7),
              ("vẽ thêm nờ", lambda: toi(s, h["N"], ra=[h["N"]]), 0.5),
              ("ca", lambda: toi(s, h["K"], ve=[h["KF"], h["KB"]], ra=[h["K"]]), 0.8),
              ("nối ca với i", lambda: toi(s, h["KI"], ve=[h["KI"], h["MN"]]), 0.7),
              ("trực tâm", lambda: toi(s, tKMI) + trang.them(
                  pp(r" chứng minh $N$ là \textbf{trực tâm} của $\triangle KMI$.")), 0.8))
        # 14
        doc_t(s, 14,
              (None, lambda: toi(s, (h["ME"], "vang"), (h["MF"], "vang"), ve=[h["ME"], h["MF"]]) + trang.them(dong(
                  r"$ME = MF$ ($E$, $F$ thuộc đường tròn tâm $M$)")), 0.8))
        # 15
        doc_t(s, 15,
              (None, lambda: toi(s, (h["IE"], "ngoc"), (h["IF"], "ngoc"), ve=[h["IE"], h["IF"]]) + trang.them(dong(
                  r"$IE = IF$ ($E$, $F$ thuộc đường tròn tâm $I$)")), 0.8))
        d16 = dong(r"$\Rightarrow MI$ là trung trực của $EF$ $\Rightarrow KN\perp MI$")
        # 16
        doc_t(s, 16,
              (None, lambda: [FadeOut(VGroup(h["ME"], h["MF"], h["IE"], h["IF"]))]
               + toi(s, (h["MI"], "vang"), h["EF"], ve=[h["MI"]]) + trang.them(d16), 0.8),
              ("tức là", lambda: toi(s, (h["MI"], "vang"), (h["KF"], "vang"), (h["EF"], "vang")), 0.5))
        # 17
        doc_t(s, 17,
              (None, lambda: toi(s, (h["AH"], "ngoc"), (h["HD"], "ngoc"), h["BC"], ve=[h["HD"], h["vD"]])
               + trang.them(dong(r"$AH\perp BC$ $\Rightarrow IN\perp KM$")), 0.8),
              ("tức là", lambda: toi(s, (h["AH"], "ngoc"), (h["HD"], "ngoc"), (h["KB"], "ngoc"), (h["BC"], "ngoc")), 0.5))
        # 18
        doc_t(s, 18,
              (None, lambda: toi(s, tKMI) + trang.lat(giu=[d16]) + trang.them(dong(
                  r"$\triangle KMI$ có hai đường cao $KN$, $IN$ cắt nhau tại $N$")), 0.8),
              ("nên nờ", lambda: toi(s, tKMI, h["N"]) + trang.them(dong(
                  r"$\Rightarrow N$ là trực tâm của $\triangle KMI$")), 0.8))
        # 19
        doc_t(s, 19,
              (None, lambda: toi(s, (h["MN"], "vang"), (h["KI"], "vang")) + trang.them(dong(KQ_B, khung=True)), 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 4 — câu c (20–31)
class Canh4(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2, "c")
        s.add(*[h[k] for k in VIS_A])
        dau_b = dau_cau(Y_DAU, *DAU_B)
        gach = gach_duoi(dau_b)
        kq_b = dong(KQ_B, khung=True)
        dung_trang([kq_b], gach.get_y() - 0.18)
        s.add(dau_b, gach, kq_b)
        dau = dau_cau(Y_DAU, *DAU_C)
        gach_c = gach_duoi(dau)
        trang = Trang(gach_c.get_y() - 0.18, YG0)
        gA, gBOC, gBOM = (h["gA"], "vang"), (h["gBOC"], "ngoc"), (h["gBOM"], "vang")
        tOMB = (h["tgOMB"], "vang")
        BG = ["EF", "BE", "vE", "E", "CF", "vF", "F", "H", "AH", "I"]   # bớt hình câu a, b cho câu c
        # 20
        doc_t(s, 20,
              (None, lambda: [FadeOut(VGroup(dau_b, kq_b), shift=UP * 0.2), Transform(gach, gach_c)]
               + [FadeOut(h[k]) for k in BG], 0.8),
              (None, lambda: [hien(dau)], 0.7),
              ("góc bê a xê", lambda: toi(s, gA), 0.5),
              ("ta nối", lambda: toi(s, ve=[h["OB"], h["OC"], h["OM"], h["vM"]]), 0.8),
              ("dây bê xê", lambda: toi(s, (h["BC"], "vang")), 0.5),
              ("hình quạt", lambda: toi(s) + [FadeIn(h["quat"])], 0.6))
        thu = thu_lam(s, 21, gach_c.get_y() - 0.25)
        # ======== SƠ ĐỒ nhánh 1 (BC)
        t1 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ 1}", r" — tính $BC$")
        n1 = [nut((r"BC", r"= 2BM"), ly=r"$M$ là trung điểm $BC$"),
              nut((r"BM", r"= OB\cdot\sin\widehat{BOM}"), ly=r"$\triangle OMB$ vuông tại $M$"),
              nut((r"\widehat{BOM}", r"= \tfrac{1}{2}\widehat{BOC}"), ly=r"$\triangle OBC$ cân, $OM$ là phân giác"),
              nut((r"\widehat{BOC}", r"= 2\widehat{BAC}"), ly=r"góc ở tâm, góc nội tiếp cùng chắn cung $BC$"),
              khung_dk(r"\widehat{BAC} = 60^\circ,\ \ OB = R")]
        m1 = so_do_chuoi(n1, t1.get_bottom()[1] - 0.25, YG0 + 0.05)

        def hn(n, m, *ks, mui_=()):
            return [hien(n[k]) for k in ks] + [GrowArrow(m[x]) for x in mui_]

        # 22
        doc_t(s, 22,
              (None, lambda: [FadeOut(VGroup(dau, gach, thu), shift=UP * 0.2), hien(t1)], 0.8),
              ("bê xê bằng", lambda: hn(n1, m1, 0) + toi(s, (h["BC"], "vang")), 0.7),
              ("bê mờ tính", lambda: hn(n1, m1, 1, mui_=[0]) + toi(s, tOMB), 0.7))
        # 23
        doc_t(s, 23,
              (None, lambda: toi(s, h["OB"], h["OC"]), 0.5),
              ("góc bê o mờ", lambda: hn(n1, m1, 2, mui_=[1]) + toi(s, gBOM), 0.7))
        # 24
        doc_t(s, 24,
              (None, lambda: hn(n1, m1, 3, mui_=[2]) + toi(s, gBOC, gA), 0.7),
              ("hai lần", lambda: hn(n1, m1, 4, mui_=[3]), 0.7),
              (None, lambda: toi(s), 0.3))
        sd1 = VGroup(t1, *n1, *m1)
        # ======== SƠ ĐỒ nhánh 2 (S quạt)
        t2 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ 2}", r" — tính $S_{\text{quạt }OBC}$")
        n2 = [nut((r"S", r"= \dfrac{\pi R^2 n}{360}"), ly=r"công thức diện tích hình quạt"),
              nut((r"n", r"= \text{sđ}\,\overset{\frown}{BC} = \widehat{BOC}"), ly=r"góc ở tâm"),
              khung_dk(r"\widehat{BOC} = 120^\circ\ \text{(sơ đồ 1)}")]
        m2 = so_do_chuoi(n2, t2.get_bottom()[1] - 0.25, YG0 + 1.5)
        # 25
        doc_t(s, 25,
              (None, lambda: [FadeOut(sd1, shift=UP * 0.2), hien(t2)] + toi(s, (h["quat"], "vang")), 0.8),
              ("công thức", lambda: hn(n2, m2, 0), 0.7),
              ("với nờ", lambda: hn(n2, m2, 1, mui_=[0]) + toi(s, gBOC), 0.7),
              ("vừa tính", lambda: hn(n2, m2, 2, mui_=[1]), 0.7),
              (None, lambda: toi(s), 0.3))
        sd2 = VGroup(t2, *n2, *m2)
        # ======== GIẢI
        d26 = dong(r"$\widehat{BOC} = 2\widehat{BAC} = 120^\circ$")
        # 26
        doc_t(s, 26,
              (None, lambda: [FadeOut(sd2, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)], 0.9),
              ("góc bê o xê", lambda: toi(s, gBOC, gA) + trang.them(d26), 0.8))
        # 27
        doc_t(s, 27,
              (None, lambda: toi(s, (h["OB"], "ngoc"), (h["OC"], "ngoc")) + trang.them(dong(
                  r"$\triangle OBC$ cân tại $O$, $OM$ là trung tuyến")), 0.8),
              ("góc bê o mờ", lambda: toi(s, gBOM, (h["vM"], "ngoc")) + trang.them(dong(
                  r"$\Rightarrow \widehat{BOM} = 60^\circ$, $OM\perp BC$")), 0.8))
        # 28
        doc_t(s, 28,
              (None, lambda: toi(s, tOMB) + trang.them(dong(
                  r"$BM = OB\sin 60^\circ = \dfrac{R\sqrt{3}}{2}$")), 0.8))
        # 29
        doc_t(s, 29,
              (None, lambda: toi(s, (h["BC"], "vang")) + trang.them(dong(
                  r"$\Rightarrow BC = 2BM = R\sqrt{3}$", khung=True)), 0.8))
        # 30
        doc_t(s, 30,
              (None, lambda: toi(s, (h["quat"], "vang")) + trang.lat(giu=[d26]) + trang.them(dong(
                  r"$\text{sđ}\,\overset{\frown}{BC} = \widehat{BOC} = 120^\circ$")), 0.8),
              ("diện tích", lambda: trang.them(dong(
                  r"$S_{\text{quạt }OBC} = \dfrac{\pi R^2\cdot 120}{360}$")), 0.8))
        # 31
        doc_t(s, 31,
              (None, lambda: trang.them(dong(r"$= \dfrac{\pi R^2}{3}$.", khung=True)), 0.8),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)
