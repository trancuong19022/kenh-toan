r"""L9-B29-006 — Ôn thi vào 10 (file TS10 tổng hợp ôn tập), ĐỀ 4 BÀI 9 — bản DỌC TikTok, CÂM (thầy 2026-12-24).
Nửa đường tròn (O; R) đường kính AB (nằm ngang); E trên nửa đường tròn; phân giác ∠EBA cắt nửa đường tròn tại D;
H = AE ∩ BD; F chân đường vuông góc từ H lên AB.
a) ∠BDA = 90°; AFHD nội tiếp ⇒ ∠HFD = ∠HAD.
b) C = BE ∩ AD: H trực tâm △ABC ⇒ C, H, F thẳng hàng; △ABC cân tại B ⇒ D trung điểm AC; DF = AC/2 (trung tuyến △AFC);
   △DAH ∽ △DBA ⇒ DH·DB = DA² = DF² = AC²/4.
c) ∠ABC = 30° (giữ hình cũ): ∠DEF = ∠DFE = 30°, ∠EDF = 120°; chu vi = R√(2 + √3) ≈ 1,93R.
Hình ∠ABE = 50° cả bài (câu c giữ hình cũ: hình đúng 30° chật, nhãn chồng nhau).
  Canh1 intro + đề 00–04 · Canh2 a 05–08 · Canh3 b 09–18 · Canh4 c 19–32
Lệnh:  ..\..\..\..\..\render.ps1 l9_b29_006_tiktok.py -ql -cau 4,8,12,14,18,22,23,28,32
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

# ================================================================ HÌNH (AB ngang, A trái, B phải)
R_, R1 = 2.05, 1.5
TEN = "OABEDHFC"
G0 = 50                                     # ∠ABE hình câu a, b


def diem(pO, r, g=G0):
    O = np.asarray(pO, dtype=float)
    A, B = O + v3(-r), O + v3(r)
    E = tren_tron(O, r, 180 - 2 * g)
    D = tren_tron(O, r, 180 - g)
    H = giao_dt(A, E, B, D)
    C = giao_dt(B, E, A, D)
    return dict(O=O, A=A, B=B, E=E, D=D, H=H, F=chan(H, A, B), C=C)


P_O = v3(CX, Y0 + 0.5)
P_O2 = v3(CX, YG1 - 0.45 - 1.53 * R_)
Y_DAU = P_O2[1] - 0.55


def hinh(pO=P_O, giai="de", g=G0):
    r = R1 if pO is P_O else R_
    P = diem(pO, r, g)
    h = {t: Diem(t, P[t], UP) for t in TEN}
    O, A, B, E, D, H, F, C = (h[t] for t in TEN)
    h["nua"] = Arc(radius=r, start_angle=0, angle=PI, arc_center=P["O"], stroke_width=NET2, color=WHITE)
    for t in ["AB", "AE", "BD", "BE", "AD", "HF", "BC", "AC", "CF", "DE", "DF", "EF", "AH", "DH", "DA", "AF",
              "FH", "EC", "DC", "BF", "CE"]:
        h[t] = doan(h[t[0]], h[t[1]])
    h["vD"] = goc_vuong(D, A, B, a=A_VUONG)
    h["vF"] = goc_vuong(F, H, B, a=A_VUONG)
    h["vE"] = goc_vuong(E, A, B, a=A_VUONG)
    h["gBDA"] = GocSang(B, D, A, r=0.3)
    h["gADH"] = GocSang(A, D, H, r=0.3)
    h["gAFH"] = GocSang(A, F, H, r=0.28)
    h["gHFD"] = GocSang(H, F, D, r=0.45)
    h["gHAD"] = GocSang(H, A, D, r=0.6)
    h["gAEB"] = GocSang(A, E, B, r=0.28)
    h["gDBE"] = GocSang(D, B, E, r=0.9, so_cung=1)
    h["gDBA"] = GocSang(D, B, A, r=0.9, so_cung=1)
    h["gDAH"] = GocSang(D, A, H, r=0.6)
    h["gABC"] = GocSang(A, B, C, r=0.7)
    h["gDEC"] = GocSang(D, E, C, r=0.3)
    h["gBEF"] = GocSang(B, E, F, r=0.3)
    h["gDEF"] = GocSang(D, E, F, r=0.42)
    h["gDFE"] = GocSang(D, F, E, r=0.42)
    h["gEDF"] = GocSang(E, D, F, r=0.3)
    h["tgAFHD"] = HinhSang(A, F, H, D, canh=[h["AF"], h["FH"], h["DH"], h["DA"]], to=0.3)
    h["tgABC"] = HinhSang(A, B, C, canh=[h["AB"], h["BC"], h["AC"]], to=0.25)
    h["tgAFC"] = HinhSang(A, F, C, canh=[h["AF"], h["CF"], h["AC"]], to=0.35)
    h["tgDAH"] = HinhSang(D, A, H, canh=[h["DA"], h["AH"], h["DH"]], to=0.42)
    h["tgDBA"] = HinhSang(D, B, A, canh=[h["BD"], h["AB"], h["DA"]], to=0.25)
    h["tgDEF"] = HinhSang(D, E, F, canh=[h["DE"], h["DF"], h["EF"]], to=0.42)
    h["tgDEC"] = HinhSang(D, E, C, canh=[h["DE"], h["EC"], h["DC"]], to=0.35)
    h["tgBEF"] = HinhSang(B, E, F, canh=[h["BE"], h["EF"], h["BF"]], to=0.3)
    h["tgAEC"] = HinhSang(A, E, C, canh=[h["AE"], h["EC"], h["AC"]], to=0.35)
    net_ = ["nua", "AB", "AE", "BD", "HF", "vF"]
    ds = "OABEDHF"
    if giai == "a":
        net_ += ["vD"]
    elif giai in ("de", "b"):
        net_ += ["BC", "AC", "CF", "vD", "vE"]
        ds = TEN
    elif giai == "c":
        net_ = ["nua", "AB", "AE", "BD", "BC", "AC", "CF", "DE", "DF", "EF", "vF", "vE"]
        ds = "OABEDFC"
    h["_net_nhan"] = [h[x] for x in net_]
    h["_diem_nhan"] = [h[t] for t in ds]
    h["_bao_cao_nhan"] = dat_nhan_toi_uu(h["_diem_nhan"], h["_net_nhan"], khe=0.07)
    return h


VE = ["nua", "AB", "O", "A", "B", "E", "BE", "BD", "D", "AE", "H", "HF", "vF", "F"]


def khoi_chu():
    return khoi_de(
        [r" Cho nửa đường tròn $(O;R)$ có đường kính $AB$. Trên nửa đường tròn $(O;R)$ lấy điểm $E$ tùy ý, tia phân giác"
         r" của góc $EBA$ cắt nửa đường tròn $(O;R)$ tại $D$, $AE$ cắt $BD$ tại $H$. Gọi $F$ là chân đường vuông góc"
         r" kẻ từ $H$ lên $AB$."],
        [("a)", r"Chứng minh: $\widehat{BDA} = 90^\circ$ và $\widehat{HFD} = \widehat{HAD}$."),
         ("b)", r"Gọi $C$ là giao điểm của $BE$ và $AD$. Chứng minh $C$, $H$, $F$ thẳng hàng và"
                r" $DH\cdot DB = DF^2 = \dfrac{AC^2}{4}$."),
         ("c)", r"Tính các góc của tam giác $DEF$ và chu vi tam giác này theo $R$ trong trường hợp $\widehat{ABC} = 30^\circ$.")],
        P_O[1] + 1.53 * R1 + 0.45)


DAU_A = (r"\textbf{a)}", r" $\widehat{BDA} = 90^\circ$ và $\widehat{HFD} = \widehat{HAD}$.")
DAU_B = (r"\textbf{b)}", r" $C, H, F$ thẳng hàng; $DH\cdot DB = DF^2 = \dfrac{AC^2}{4}$.")
DAU_C = (r"\textbf{c)}", r" $\widehat{ABC} = 30^\circ$: góc và chu vi $\triangle DEF$.")
KQ_A = r"Vậy $\widehat{HFD} = \widehat{HAD}$."
KQ_B = r"Vậy $DH\cdot DB = DF^2 = \dfrac{AC^2}{4}$."


# ================================================================ CẢNH 1 (00–04)
class Canh1(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        intro_ts10(s, 4, 9)
        de, ca, cb, cc = khoi_chu()
        h = hinh()
        O, A, B, E, D, H, F, C = (h[t] for t in TEN)
        # 01
        doc_t(s, 1,
              (None, [hien(de)], 1.2),
              ("nửa đường tròn tâm o", lambda: toi(s, h["nua"], ve=[h["nua"], h["AB"]], ra=[O, A, B]), 1.0),
              ("điểm e", lambda: toi(s, E, ra=[E]), 0.5),
              ("tia phân giác", lambda: toi(s, h["BD"], ve=[h["BE"], h["BD"]], ra=[D]), 0.9),
              (None, lambda: toi(s), 0.3))
        # 02
        doc_t(s, 2,
              (None, lambda: toi(s, h["AE"], ve=[h["AE"]], ra=[H]), 0.8),
              ("gọi ép", lambda: toi(s, h["HF"], ve=[h["HF"], h["vF"]], ra=[F]), 0.7),
              ("câu a", lambda: toi(s) + [hien(ca)], 0.8))
        # 03
        doc_t(s, 3,
              (None, [hien(cb)], 0.8),
              ("gọi xê", lambda: toi(s, C, ve=[h["EC"], h["DC"]], ra=[C]), 0.8),
              (None, lambda: toi(s), 0.3))
        # 04
        doc_t(s, 4,
              (None, [hien(cc)], 0.8),
              ("tam giác đê e ép", lambda: toi(s, D, E, F), 0.5),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 2 — câu a (05–08)
class Canh2(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        chu1 = khoi_chu()
        h1 = hinh()
        SAU = ["EC", "DC", "C"]
        s.add(chu1, *[h1[k] for k in VE + SAU])
        h = hinh(P_O2, "a")
        dau = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau)
        trang = Trang(gach.get_y() - 0.18, YG0)

        def doi_canh():
            return ([FadeOut(chu1, shift=UP * 0.3), *[FadeOut(h1[k]) for k in SAU],
                     *[Transform(h1[k], h[k]) for k in VE], ten_xuong_day(khung)])

        def thay_hinh():
            s.remove(*[h1[k] for k in VE + SAU])
            s.add(*[h[k] for k in VE])
            return [hien(dau), Create(gach)]

        # 05
        doc_t(s, 5,
              (None, doi_canh, 1.0),
              (None, thay_hinh, 0.7),
              ("góc bê đê a", lambda: toi(s, (h["gBDA"], "ngoc"), (h["AB"], "vang"), ve=[h["AD"]]), 0.7),
              ("nên góc", lambda: toi(s, (h["gBDA"], "ngoc")) + trang.them(dong(
                  r"$\widehat{BDA} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn)", khung=True)), 0.8))
        # 06
        doc_t(s, 6,
              (None, lambda: toi(s, (h["tgAFHD"], "vang")), 0.6),
              ("góc a đê hát", lambda: toi(s, (h["gADH"], "vang"), ve=[h["vD"]]), 0.5),
              ("góc a ép hát", lambda: toi(s, (h["gADH"], "vang"), (h["gAFH"], "ngoc")) + trang.them(dong(
                  r"$\widehat{ADH} = \widehat{AFH} = 90^\circ$")), 0.8))
        # 07
        doc_t(s, 7,
              (None, lambda: trang.them(dong(r"$\Rightarrow \widehat{ADH} + \widehat{AFH} = 180^\circ$")), 0.8),
              ("nên tứ giác", lambda: toi(s, (h["tgAFHD"], "vang")) + trang.them(dong(
                  r"$\Rightarrow AFHD$ nội tiếp")), 0.8))
        # 08
        doc_t(s, 8,
              (None, lambda: toi(s, (h["gHFD"], "vang"), (h["gHAD"], "vang"), ve=[h["DF"]]), 0.7),
              ("cung hát đê", lambda: toi(s, (h["gHFD"], "vang"), (h["gHAD"], "vang"), h["H"], h["D"]) + trang.them(
                  dong(r"$\Rightarrow \widehat{HFD} = \widehat{HAD}$ (cùng chắn cung $HD$)")), 0.8),
              ("vậy", lambda: trang.them(dong(KQ_A, khung=True)), 0.7),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 3 — câu b (09–18)
VIS_A = VE + ["AD", "vD", "DF"]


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
        tABC = (h["tgABC"], "vang")
        tDAH, tDBA = (h["tgDAH"], "vang"), (h["tgDBA"], "ngoc")
        # 09
        doc_t(s, 9,
              (None, lambda: [FadeOut(VGroup(dau_a, kq_a), shift=UP * 0.2), Transform(gach, gach_b), FadeOut(h["DF"])], 0.8),
              (None, lambda: [hien(dau)], 0.7),
              ("kéo dài", lambda: toi(s, ve=[h["EC"], h["DC"]], ra=[h["C"]]), 0.9),
              (None, lambda: toi(s), 0.3))
        # 10
        doc_t(s, 10,
              (None, lambda: toi(s, (h["gAEB"], "ngoc"), ve=[h["vE"]]), 0.6),
              ("nên a e", lambda: toi(s, (h["AE"], "vang"), (h["BC"], "vang")) + trang.them(dong(
                  r"$\widehat{AEB} = 90^\circ \Rightarrow AE\perp BC$")), 0.8),
              ("lại có", lambda: toi(s, (h["BD"], "ngoc"), (h["AC"], "ngoc")) + trang.them(dong(
                  r"$BD\perp AC$ (câu a)")), 0.7))
        # 11
        doc_t(s, 11,
              (None, lambda: toi(s, tABC, h["H"]) + trang.them(dong(
                  r"$\Rightarrow H$ là trực tâm $\triangle ABC$ $\Rightarrow CH\perp AB$")), 0.8),
              ("xê hát vuông góc", lambda: toi(s, (h["CF"], "vang"), (h["AB"], "vang"), ve=[h["CF"]]), 0.6))
        # 12
        doc_t(s, 12,
              (None, lambda: toi(s, (h["HF"], "vang"), (h["AB"], "vang")) + trang.them(dong(
                  r"Mà $HF\perp AB$ $\Rightarrow C, H, F$ thẳng hàng", khung=True)), 0.8),
              (None, lambda: toi(s), 0.3))
        d13 = dong(r"$\Rightarrow DA = DC = \dfrac{AC}{2}$")
        # 13
        doc_t(s, 13,
              (None, lambda: toi(s, tABC, (h["BD"], "vang")) + trang.lat() + trang.them(dong(
                  r"$\triangle ABC$ có $BD$ vừa là phân giác vừa là đường cao")), 0.8),
              ("nên tam giác", lambda: toi(s, (h["DA"], "vang"), (h["DC"], "vang")) + trang.them(dong(
                  r"$\Rightarrow \triangle ABC$ cân tại $B$, $D$ là trung điểm $AC$")), 0.8),
              (None, lambda: trang.them(d13), 0.6))
        d14 = dong(r"$\triangle AFC$ vuông tại $F$ $\Rightarrow DF = \dfrac{AC}{2}$")
        # 14
        doc_t(s, 14,
              (None, lambda: toi(s, (h["tgAFC"], "ngoc"), (h["DF"], "vang"), ve=[h["DF"]]) + trang.them(d14), 0.8))
        # 15
        doc_t(s, 15,
              (None, lambda: toi(s, tDAH, tDBA) + trang.lat(giu=[d13, d14]) + trang.them(dong(
                  r"Xét $\triangle DAH$ và $\triangle DBA$ có:")), 0.8),
              ("có góc a đê hát", lambda: toi(s, (h["gADH"], "ngoc"), (h["gBDA"], "ngoc")) + trang.them(dong(
                  r"$\widehat{ADH} = \widehat{BDA} = 90^\circ$", mau={0: NGOC})), 0.7))
        # 16
        doc_t(s, 16,
              (None, lambda: toi(s, (h["gDAH"], "vang"), (h["gDBE"], "vang"), h["D"], h["E"]), 0.7),
              ("mà góc", lambda: toi(s, (h["gDBE"], "vang"), (h["gDBA"], "vang")), 0.6),
              ("nên góc", lambda: toi(s, (h["gDAH"], "vang"), (h["gDBA"], "vang")) + trang.them(dong(
                  r"$\widehat{DAH} = \widehat{DBE} = \widehat{DBA}$", mau={0: VANG})), 0.8))
        # 17
        doc_t(s, 17,
              (None, lambda: toi(s, tDAH, tDBA) + trang.them(dong(
                  r"$\Rightarrow \triangle DAH\backsim\triangle DBA$ (g.g) $\Rightarrow \dfrac{DA}{DB} = \dfrac{DH}{DA}$")), 0.8),
              ("nên đê hát", lambda: toi(s) + trang.them(dong(r"$\Rightarrow DH\cdot DB = DA^2$")), 0.8))
        # 18
        doc_t(s, 18,
              (None, lambda: toi(s, (h["DA"], "vang"), (h["DF"], "vang")) + trang.lat() + trang.them(dong(
                  r"Mà $DA = DF = \dfrac{AC}{2}$")), 0.8),
              ("vậy", lambda: trang.them(dong(KQ_B, khung=True)), 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 4 — câu c (19–32)
VIS_B = VE + ["AD", "vD", "EC", "DC", "C", "CF", "vE", "DF"]


class Canh4(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h0 = hinh(P_O2, "b")
        s.add(*[h0[k] for k in VIS_B])
        h = h0                                   # giữ hình cũ (như thầy chốt L9-B16-013: hình 30° quá chật)
        dau_b = dau_cau(Y_DAU, *DAU_B)
        gach = gach_duoi(dau_b)
        kq_b = dong(KQ_B, khung=True)
        dung_trang([kq_b], gach.get_y() - 0.18)
        s.add(dau_b, gach, kq_b)
        dau = dau_cau(Y_DAU, *DAU_C)
        gach_c = gach_duoi(dau)
        trang = Trang(gach_c.get_y() - 0.18, YG0)
        GIU = [k for k in VIS_B if k not in ("H", "vD")]
        tDEF, tDEC, tBEF, tAEC = (h["tgDEF"], "vang"), (h["tgDEC"], "ngoc"), (h["tgBEF"], "ngoc"), (h["tgAEC"], "ngoc")

        def bot_hinh():
            return [FadeOut(h0["H"]), FadeOut(h0["vD"])] + toi(s, (h["gABC"], "vang"))

        # 19
        doc_t(s, 19,
              (None, lambda: [FadeOut(VGroup(dau_b, kq_b), shift=UP * 0.2), Transform(gach, gach_c)], 0.8),
              (None, lambda: [hien(dau)], 0.7),
              ("ba mươi độ", bot_hinh, 0.8),
              ("nối đê e", lambda: toi(s, ve=[h["DE"], h["EF"]]), 0.9),
              (None, lambda: toi(s, tDEF), 0.5))
        thu = thu_lam(s, 20, gach_c.get_y() - 0.25)
        # SƠ ĐỒ 1 (góc)
        t1 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ 1}", r" — các góc của $\triangle DEF$")
        n1 = [nut((r"\widehat{DEF}", r"= 180^\circ - \widehat{BEF} - \widehat{DEC}"), ly=r"ba góc kề bù tại $E$"),
              nut((r"\widehat{DEC}",), (r"\widehat{BEF}",), ly=r"$\triangle DEC$ cân tại $D$; $\triangle BEF$ cân tại $B$"),
              khung_dk(r"\widehat{ABC} = 30^\circ")]
        m1 = so_do_chuoi(n1, t1.get_bottom()[1] - 0.25, YG0 + 1.5)

        def hn(n, m, *ks, mui_=()):
            return [hien(n[k]) for k in ks] + [GrowArrow(m[x]) for x in mui_]

        # 21
        doc_t(s, 21,
              (None, lambda: [FadeOut(VGroup(dau, gach, thu), shift=UP * 0.2), hien(t1)], 0.8),
              ("góc đê e ép", lambda: hn(n1, m1, 0) + toi(s, (h["gDEF"], "vang")), 0.7),
              ("tam giác cân", lambda: toi(s, (h["gBEF"], "ngoc"), (h["gDEC"], "ngoc")), 0.6))
        # 22
        doc_t(s, 22,
              (None, lambda: hn(n1, m1, 1, mui_=[0]) + toi(s, tDEC), 0.7),
              ("bê e bằng", lambda: toi(s, tBEF, ve=[h["BF"]]), 0.6),
              ("cả hai", lambda: hn(n1, m1, 2, mui_=[1]) + toi(s, (h["gABC"], "vang")), 0.7))
        sd1 = VGroup(t1, *n1, *m1)
        # SƠ ĐỒ 2 (chu vi)
        t2 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ 2}", r" — chu vi $\triangle DEF$")
        n2 = [nut((r"P", r"= DE + DF + EF"),),
              nut((r"DE = DF", r"= \dfrac{AC}{2}"), (r"EF", r"= DE\sqrt{3}"), ly=r"trung tuyến ứng cạnh huyền; $\widehat{EDF} = 120^\circ$"),
              nut((r"AC^2", r"= AE^2 + EC^2"), ly=r"$\triangle AEC$ vuông tại $E$"),
              khung_dk(r"AB = 2R,\ \ \widehat{ABC} = 30^\circ")]
        m2 = so_do_chuoi(n2, t2.get_bottom()[1] - 0.25, YG0 + 0.3)
        # 23
        doc_t(s, 23,
              (None, lambda: [FadeOut(sd1, shift=UP * 0.2), hien(t2)] + hn(n2, m2, 0) + toi(s, tDEF), 0.8),
              ("đê e bằng", lambda: hn(n2, m2, 1, mui_=[0]) + toi(s, (h["DE"], "vang"), (h["DF"], "vang")), 0.7),
              ("vậy cần", lambda: hn(n2, m2, 2, mui_=[1]) + toi(s, tAEC), 0.7),
              (None, lambda: hn(n2, m2, 3, mui_=[2]), 0.6),
              (None, lambda: toi(s), 0.3))
        sd2 = VGroup(t2, *n2, *m2)
        # ======== GIẢI
        d24 = dong(r"$\widehat{BAC} = \widehat{BCA} = 75^\circ$")
        # 24
        doc_t(s, 24,
              (None, lambda: [FadeOut(sd2, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)], 0.9),
              ("tam giác a bê xê", lambda: toi(s, (h["tgABC"], "vang")) + trang.them(dong(
                  r"$\triangle ABC$ cân tại $B$, $\widehat{B} = 30^\circ$ $\Rightarrow$")) + trang.them(d24), 0.9))
        # 25
        doc_t(s, 25,
              (None, lambda: toi(s, (h["DE"], "vang"), (h["DF"], "vang")) + trang.them(dong(
                  r"$DE = DF = DA = DC = \dfrac{AC}{2}$")), 0.8))
        # 26
        doc_t(s, 26,
              (None, lambda: toi(s, tDEC, (h["gDEC"], "ngoc")) + trang.them(dong(
                  r"$\triangle DEC$ cân tại $D$ $\Rightarrow \widehat{DEC} = 75^\circ$")), 0.8))
        # 27
        doc_t(s, 27,
              (None, lambda: toi(s, tBEF) + trang.lat(giu=[d24]) + trang.them(dong(
                  r"$\triangle ABE = \triangle CBF$ (cạnh huyền – góc nhọn) $\Rightarrow BE = BF$")), 0.8),
              ("tam giác bê e ép", lambda: toi(s, tBEF, (h["gBEF"], "ngoc")) + trang.them(dong(
                  r"$\Rightarrow \widehat{BEF} = 75^\circ$")), 0.8))
        # 28
        doc_t(s, 28,
              (None, lambda: toi(s, tDEF, (h["gDEF"], "vang")) + trang.them(dong(
                  r"$\widehat{DEF} = 180^\circ - 75^\circ - 75^\circ = 30^\circ$")), 0.8),
              ("tương tự", lambda: toi(s, tDEF, (h["gDEF"], "vang"), (h["gDFE"], "vang"), (h["gEDF"], "ngoc"))
               + trang.them(dong(r"$\widehat{DFE} = 30^\circ$, $\widehat{EDF} = 120^\circ$", khung=True)), 0.8))
        # 29
        d29 = dong(r"$\Rightarrow EC = 2R - R\sqrt{3}$")
        doc_t(s, 29,
              (None, lambda: toi(s, (h["AE"], "vang"), (h["BE"], "ngoc")) + trang.lat() + trang.them(dong(
                  r"$AE = AB\sin 30^\circ = R$, $BE = AB\cos 30^\circ = R\sqrt{3}$")), 0.8),
              ("suy ra", lambda: toi(s, (h["EC"], "vang")) + trang.them(d29), 0.8))
        # 30
        doc_t(s, 30,
              (None, lambda: toi(s, tAEC) + trang.them(dong(
                  r"$AC^2 = AE^2 + EC^2 = (8 - 4\sqrt{3})R^2$")), 0.8))
        # 31
        doc_t(s, 31,
              (None, lambda: toi(s, (h["DE"], "vang"), (h["DF"], "vang")) + trang.them(dong(
                  r"$\Rightarrow DE = DF = \dfrac{AC}{2} = R\sqrt{2 - \sqrt{3}}$")), 0.8),
              ("e ép bằng", lambda: toi(s, (h["EF"], "vang")) + trang.them(dong(r"$EF = DE\sqrt{3}$")), 0.8))
        # 32
        doc_t(s, 32,
              (None, lambda: toi(s, tDEF) + trang.lat() + trang.them(dong(
                  r"$P_{DEF} = DE\,(2 + \sqrt{3}) = R\,(2+\sqrt{3})\sqrt{2 - \sqrt{3}}$")), 0.8),
              ("bằng rờ nhân căn", lambda: trang.them(dong(
                  r"$= R\sqrt{2 + \sqrt{3}} \approx 1{,}93R$.", khung=True)), 0.8),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)
