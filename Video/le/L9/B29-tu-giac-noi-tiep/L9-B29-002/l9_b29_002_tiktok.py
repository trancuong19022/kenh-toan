r"""L9-B29-002 — Ôn thi vào 10 (file TS10 tổng hợp ôn tập), ĐỀ 2 BÀI 7 — bản DỌC TikTok, CÂM (thầy 2026-12-24).
(O; R), OA = 2R, tiếp tuyến AB, AC; H = OA ∩ BC. a) ABOC nội tiếp, OA ⊥ BC.
b) BD đường kính, E = AD ∩ (O), F = AD ∩ BC: AB² = AH·AO (△ABH ∽ △AOB); AB² = AE·AD (△ABE ∽ △ADB)
   ⇒ AH/AD = AE/AO ⇒ △AHE ∽ △ADO (c.g.c) ⇒ ∠AHE = ∠ADB.
c) I = BE ∩ CD: F trực tâm △BDI ⇒ IF ⊥ BD, AB ⊥ BD ⇒ IF ∥ AB; △ABC đều, CD = R ∥ HA = 3R/2 ⇒ CF = R√3/5,
   ∠CFI = 60° ⇒ IF = 2CF = 2R√3/5.  (Hình vẽ đúng OA = 2R.)
  Canh1 intro + đề 00–04 · Canh2 a 05–08 · Canh3 b 09–16 · Canh4 c ý 1 17–23 · Canh5 c ý 2 24–33
Lệnh:  ..\..\..\..\..\render.ps1 l9_b29_002_tiktok.py -ql -cau 4,8,13,16,20,23,28,31,33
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

# ================================================================ HÌNH (O trái, A phải, OA ngang; B trên, C dưới)
R_, R1 = 1.55, 1.2
TEN = "OABCHDEFI"


def diem(pO, r):
    O = np.asarray(pO, dtype=float)
    A = O + v3(2 * r)
    B, C = tren_tron(O, r, 60), tren_tron(O, r, -60)
    D = 2 * O - B
    E = giao_tron(A, D, O, r, khac=D)
    F = giao_dt(A, D, B, C)
    return dict(O=O, A=A, B=B, C=C, H=giao_dt(O, A, B, C), D=D, E=E, F=F, I=giao_dt(B, E, C, D))


P_O = v3(CX - 0.5 * R1, Y0 + 0.45 + R1)
P_O2 = v3(CX - 0.5 * R_, YG1 - 0.4 - R_)
Y_DAU = P_O2[1] - R_ - 0.3


def hinh(pO=P_O, giai="de"):
    r = R1 if pO is P_O else R_
    P = diem(pO, r)
    h = {t: Diem(t, P[t], UP) for t in TEN}
    O, A, B, C, H, D, E, F, I = (h[t] for t in TEN)
    h["(O)"] = duong_tron(O, r)
    for t in ["AB", "AC", "OA", "OB", "OC", "BC", "BD", "AD", "BE", "EI", "CD", "CI", "IF", "HB", "HC", "HA",
              "OH", "DE", "CF", "HE", "AE", "DO", "FH", "BI", "DI"]:
        h[t] = doan(h[t[0]], h[t[1]])
    h["vB"] = goc_vuong(B, A, O, a=A_VUONG)
    h["vC"] = goc_vuong(C, A, O, a=A_VUONG)
    h["vH"] = goc_vuong(H, A, B, a=A_VUONG)
    h["vE"] = goc_vuong(E, B, D, a=A_VUONG)
    h["vCD"] = goc_vuong(C, B, D, a=A_VUONG)
    h["gOBA"] = GocSang(O, B, A, r=0.3)
    h["gOCA"] = GocSang(O, C, A, r=0.3)
    h["gAHB"] = GocSang(A, H, B, r=0.28)
    h["gABO"] = GocSang(A, B, O, r=0.28)
    h["gBAO"] = GocSang(B, A, O, r=0.6)
    h["gBAC"] = GocSang(B, A, C, r=0.6)
    h["gAEB"] = GocSang(A, E, B, r=0.28)
    h["gABD"] = GocSang(A, B, D, r=0.28)
    h["gDAO"] = GocSang(D, A, O, r=0.8)
    h["gAHE"] = GocSang(A, H, E, r=0.3)
    h["gADO"] = GocSang(A, D, O, r=0.45)
    h["gBED"] = GocSang(B, E, D, r=0.25)
    h["gBCD"] = GocSang(B, C, D, r=0.25)
    h["gCFI"] = GocSang(C, F, I, r=0.3)
    h["gABC"] = GocSang(A, B, C, r=0.4)
    h["gBOH"] = GocSang(B, O, H, r=0.35)
    h["tgABH"] = HinhSang(A, B, H, canh=[h["AB"], h["HB"], h["HA"]], to=0.42)
    h["tgAOB"] = HinhSang(A, O, B, canh=[h["OA"], h["OB"], h["AB"]], to=0.3)
    h["tgABE"] = HinhSang(A, B, E, canh=[h["AB"], h["BE"], h["AE"]], to=0.42)
    h["tgADB"] = HinhSang(A, D, B, canh=[h["AD"], h["BD"], h["AB"]], to=0.3)
    h["tgAHE"] = HinhSang(A, H, E, canh=[h["HA"], h["HE"], h["AE"]], to=0.42)
    h["tgADO"] = HinhSang(A, D, O, canh=[h["AD"], h["DO"], h["OA"]], to=0.3)
    h["tgBDI"] = HinhSang(B, D, I, canh=[h["BD"], h["DI"], h["BI"]], to=0.3)
    h["tgFCI"] = HinhSang(F, C, I, canh=[h["CF"], h["CI"], h["IF"]], to=0.42)
    h["tgOHB"] = HinhSang(O, H, B, canh=[h["OH"], h["HB"], h["OB"]], to=0.42)
    h["tgABC"] = HinhSang(A, B, C, canh=[h["AB"], h["AC"], h["BC"]], to=0.3)
    h["tgABOC"] = HinhSang(A, B, O, C, canh=[h["AB"], h["OB"], h["OC"], h["AC"]], to=0.3)
    net_ = ["(O)", "AB", "AC", "OA", "BC", "vB", "vC"]
    ds = "OABCH"
    if giai == "de":
        net_ += ["BD", "AD", "BE", "EI", "CD", "CI", "IF"]
        ds = TEN
    elif giai == "a":
        net_ += ["OB", "OC", "vH"]
    elif giai == "b":
        net_ += ["BD", "AD", "BE", "HE", "vH", "vE"]
        ds = "OABCHDEF"
    elif giai == "c":
        net_ += ["BD", "AD", "BE", "EI", "CD", "CI", "IF", "vE", "vCD", "vH"]
        ds = TEN
    h["_net_nhan"] = [h[x] for x in net_]
    h["_diem_nhan"] = [h[t] for t in ds]
    h["_bao_cao_nhan"] = dat_nhan_toi_uu(h["_diem_nhan"], h["_net_nhan"], khe=0.08)
    return h


VE = ["(O)", "O", "A", "AB", "vB", "B", "AC", "vC", "C", "OA", "BC", "H"]


def khoi_chu():
    return khoi_de(
        [r" Cho đường tròn $(O;R)$ và điểm $A$ sao cho $OA = 2R$. Từ điểm $A$, vẽ hai tiếp tuyến $AB$, $AC$"
         r" của $(O)$ ($B$, $C$ là các tiếp điểm). Đoạn thẳng $OA$ cắt $BC$ tại $H$."],
        [("a)", r"Chứng minh tứ giác $ABOC$ nội tiếp và $OA$ vuông góc với $BC$."),
         ("b)", r"Vẽ đường kính $BD$ của đường tròn $(O)$. Gọi $E$ và $F$ lần lượt là giao điểm của $AD$ với $(O)$"
                r" và $BC$ ($E\ne D$). Chứng minh $AB^2 = AH\cdot AO$ và $\widehat{AHE} = \widehat{ADB}$."),
         ("c)", r"Gọi $I$ là giao điểm của $BE$ và $CD$. Chứng minh $IF$ song song với $AB$ và tính độ dài $IF$ theo $R$.")],
        P_O[1] + R1 + 0.5)


DAU_A = (r"\textbf{a)}", r" $ABOC$ nội tiếp và $OA\perp BC$.")
DAU_B = (r"\textbf{b)}", r" $AB^2 = AH\cdot AO$ và $\widehat{AHE} = \widehat{ADB}$.")
DAU_C1 = (r"\textbf{c)}", r" Chứng minh $IF\parallel AB$.")
DAU_C2 = (r"\textbf{c)}", r" Tính $IF$ theo $R$.")
KQ_A = r"Vậy $OA\perp BC$."
KQ_B = r"Vậy $\widehat{AHE} = \widehat{ADO} = \widehat{ADB}$."
KQ_C1 = r"Vậy $IF\parallel AB$."


# ================================================================ CẢNH 1 (00–04)
class Canh1(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        intro_ts10(s, 2, 7)
        de, ca, cb, cc = khoi_chu()
        h = hinh()
        O, A, B, C, H, D, E, F, I = (h[t] for t in TEN)
        # 01
        doc_t(s, 1,
              (None, [hien(de)], 1.2),
              ("đường tròn tâm o", lambda: toi(s, h["(O)"], ve=[h["(O)"]], ra=[O]), 0.9),
              ("điểm a", lambda: toi(s, A, ra=[A]), 0.5),
              ("tiếp tuyến a bê", lambda: toi(s, h["AB"], ve=[h["AB"], h["vB"]], ra=[B]), 0.7),
              ("a xê", lambda: toi(s, h["AC"], ve=[h["AC"], h["vC"]], ra=[C]), 0.7),
              (None, lambda: toi(s), 0.3))
        # 02
        doc_t(s, 2,
              (None, lambda: toi(s, h["OA"], h["BC"], ve=[h["OA"], h["BC"]]), 0.8),
              ("tại hát", lambda: toi(s, H, ra=[H]), 0.4),
              ("câu a", lambda: toi(s) + [hien(ca)], 0.8))
        # 03
        doc_t(s, 3,
              (None, [hien(cb)], 0.8),
              ("đường kính bê đê", lambda: toi(s, h["BD"], ve=[h["BD"]], ra=[D]), 0.7),
              ("gọi e", lambda: toi(s, h["AD"], ve=[h["AD"]], ra=[E, F]), 0.8),
              (None, lambda: toi(s), 0.3))
        # 04
        doc_t(s, 4,
              (None, [hien(cc)], 0.8),
              ("gọi i", lambda: toi(s, I, ve=[h["BE"], h["EI"], h["CD"], h["CI"]], ra=[I]), 0.9),
              ("song song", lambda: toi(s, (h["IF"], "vang"), (h["AB"], "vang"), ve=[h["IF"]]), 0.6),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 2 — câu a (05–08)
class Canh2(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        chu1 = khoi_chu()
        h1 = hinh()
        CAU_SAU = ["BD", "D", "AD", "E", "F", "BE", "EI", "CD", "CI", "I", "IF"]
        s.add(chu1, *[h1[k] for k in VE + CAU_SAU])
        h = hinh(P_O2, "a")
        dau = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau)
        trang = Trang(gach.get_y() - 0.18, YG0)
        gB, gC = (h["gOBA"], "vang"), (h["gOCA"], "ngoc")

        def doi_canh():
            return ([FadeOut(chu1, shift=UP * 0.3), *[FadeOut(h1[k]) for k in CAU_SAU],
                     *[Transform(h1[k], h[k]) for k in VE], ten_xuong_day(khung)])

        def thay_hinh():
            s.remove(*[h1[k] for k in VE + CAU_SAU])
            s.add(*[h[k] for k in VE])
            return [hien(dau), Create(gach)]

        # 05
        doc_t(s, 5,
              (None, doi_canh, 1.0),
              (None, thay_hinh, 0.7),
              ("hai tiếp tuyến", lambda: toi(s, h["AB"], h["AC"], ve=[h["OB"], h["OC"]]), 0.7),
              ("góc o bê a", lambda: toi(s, gB, gC) + trang.them(dong(
                  r"$\widehat{OBA} = \widehat{OCA} = 90^\circ$ (tiếp tuyến)")), 0.8))
        # 06
        doc_t(s, 6,
              (None, lambda: trang.them(dong(r"$\Rightarrow \widehat{OBA} + \widehat{OCA} = 180^\circ$")), 0.8),
              ("vậy", lambda: toi(s, (h["tgABOC"], "vang")) + trang.them(dong(
                  r"$\Rightarrow ABOC$ nội tiếp", khung=True)), 0.8))
        # 07
        doc_t(s, 7,
              (None, lambda: toi(s, h["OB"], h["OC"]) + trang.them(dong(r"$OB = OC$ (bán kính)")), 0.8),
              ("a bê bằng", lambda: toi(s, (h["AB"], "vang"), (h["AC"], "vang")) + trang.them(dong(
                  r"$AB = AC$ (tính chất hai tiếp tuyến)")), 0.8))
        # 08
        doc_t(s, 8,
              (None, lambda: toi(s, (h["OA"], "vang"), h["BC"]) + trang.them(dong(
                  r"$\Rightarrow OA$ là trung trực của $BC$")), 0.8),
              ("vậy", lambda: toi(s, (h["OA"], "vang"), (h["BC"], "vang"), ve=[h["vH"]]) + trang.them(dong(
                  KQ_A, khung=True)), 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 3 — câu b (09–16)
VIS_A = VE + ["vH"]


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
        tABH, tAOB = (h["tgABH"], "vang"), (h["tgAOB"], "ngoc")
        tABE, tADB = (h["tgABE"], "vang"), (h["tgADB"], "ngoc")
        tAHE, tADO = (h["tgAHE"], "vang"), (h["tgADO"], "ngoc")
        # 09
        doc_t(s, 9,
              (None, lambda: [FadeOut(VGroup(dau_a, kq_a), shift=UP * 0.2), Transform(gach, gach_b)], 0.8),
              (None, lambda: [hien(dau)], 0.7),
              ("đường kính bê đê", lambda: toi(s, h["BD"], ve=[h["BD"]], ra=[h["D"]]), 0.7),
              ("nối a với đê", lambda: toi(s, h["AD"], ve=[h["AD"]], ra=[h["E"], h["F"]]), 0.8),
              (None, lambda: toi(s), 0.3))
        # 10
        doc_t(s, 10,
              ("xét tam giác", lambda: toi(s, tABH, tAOB) + trang.them(dong(
                  r"Xét $\triangle ABH$ và $\triangle AOB$ có:")), 0.8),
              ("có góc a hát bê", lambda: toi(s, (h["gAHB"], "ngoc"), (h["gABO"], "ngoc")) + trang.them(dong(
                  r"$\widehat{AHB} = \widehat{ABO} = 90^\circ$", mau={0: NGOC})), 0.7),
              ("góc bê a o", lambda: toi(s, (h["gBAO"], "vang")) + trang.them(dong(
                  r"$\widehat{BAO}$", r" chung", mau={0: VANG})), 0.7))
        d11 = dong(r"$\Rightarrow AB^2 = AH\cdot AO$ \;(1)", khung=True)
        # 11
        doc_t(s, 11,
              (None, lambda: toi(s, tABH, tAOB) + trang.them(dong(
                  r"$\Rightarrow \triangle ABH\backsim\triangle AOB$ (g.g) $\Rightarrow \dfrac{AB}{AO} = \dfrac{AH}{AB}$")), 0.8),
              ("nên a bê", lambda: toi(s) + trang.them(d11), 0.8))
        # 12
        doc_t(s, 12,
              (None, lambda: toi(s, (h["gBED"], "ngoc"), (h["BD"], "vang"), ve=[h["BE"], h["vE"]])
               + trang.lat(giu=[d11]) + trang.them(dong(
                  r"$\widehat{BED} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn)")), 0.8))
        # 13
        d13 = dong(r"$\Rightarrow AB^2 = AE\cdot AD$ \;(2)")
        doc_t(s, 13,
              (None, lambda: toi(s, tABE, tADB) + trang.them(dong(
                  r"$\triangle ABE \backsim \triangle ADB$ (g.g: $\widehat{AEB} = \widehat{ABD} = 90^\circ$, $\widehat{A}$ chung)")), 0.8),
              ("nên a bê", lambda: toi(s) + trang.them(d13), 0.8))
        # 14
        d14 = dong(r"Từ (1), (2): $AH\cdot AO = AE\cdot AD \Rightarrow \dfrac{AH}{AD} = \dfrac{AE}{AO}$")
        doc_t(s, 14,
              (None, lambda: trang.lat() + trang.them(d14), 0.8))
        # 15
        doc_t(s, 15,
              ("xét tam giác", lambda: toi(s, tAHE, tADO, ve=[h["HE"]]) + trang.them(dong(
                  r"Xét $\triangle AHE$ và $\triangle ADO$ có:")), 0.8),
              ("góc hát a e", lambda: toi(s, (h["gDAO"], "vang")) + trang.them(dong(
                  r"$\widehat{HAE}$", r" chung; $\dfrac{AH}{AD} = \dfrac{AE}{AO}$", mau={0: VANG})), 0.7),
              ("suy ra", lambda: toi(s, tAHE, tADO) + trang.them(dong(
                  r"$\Rightarrow \triangle AHE\backsim\triangle ADO$ (c.g.c)")), 0.8))
        # 16
        doc_t(s, 16,
              (None, lambda: toi(s, (h["gAHE"], "vang"), (h["gADO"], "vang")) + trang.them(dong(KQ_B, khung=True)), 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 4 — câu c ý 1 (17–23)
VIS_B = VIS_A + ["BD", "D", "AD", "E", "F", "BE", "vE"]


def mo_c(s, h, dau_cu, kq_cu, dau_moi):
    gach = gach_duoi(dau_cu)
    kq = dong(kq_cu, khung=True)
    dung_trang([kq], gach.get_y() - 0.18)
    s.add(dau_cu, gach, kq)
    gach2 = gach_duoi(dau_moi)
    return gach, kq, gach2, Trang(gach2.get_y() - 0.18, YG0)


class Canh4(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2, "c")
        s.add(*[h[k] for k in VIS_B])
        dau_b = dau_cau(Y_DAU, *DAU_B)
        dau = dau_cau(Y_DAU, *DAU_C1)
        gach, kq_b, gach_c, trang = mo_c(s, h, dau_b, KQ_B, dau)
        tBDI = (h["tgBDI"], "vang")
        # 17
        doc_t(s, 17,
              (None, lambda: [FadeOut(VGroup(dau_b, kq_b), shift=UP * 0.2), Transform(gach, gach_c)], 0.8),
              (None, lambda: [hien(dau)], 0.7),
              ("nối xê với đê", lambda: toi(s, h["CD"], ve=[h["CD"], h["CI"], h["EI"]], ra=[h["I"]]), 1.0),
              ("nối i với ép", lambda: toi(s, h["IF"], ve=[h["IF"]]), 0.6),
              ("song song", lambda: toi(s, (h["IF"], "vang"), (h["AB"], "vang")), 0.5))
        thu = thu_lam(s, 18, gach_c.get_y() - 0.25)
        t1 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ}", r" — chứng minh $IF\parallel AB$")
        n1 = [nut((r"IF\parallel AB",), ly=r"cùng vuông góc với $BD$"),
              nut((r"IF\perp BD",), (r"AB\perp BD", r"\ \text{(tiếp tuyến)}"), ly=r"$F$ là trực tâm $\triangle BDI$"),
              nut((r"DE\perp BI,\ BC\perp DI",), ly=r"góc nội tiếp chắn nửa đường tròn"),
              khung_dk(r"BD\ \text{là đường kính}")]
        m1 = so_do_chuoi(n1, t1.get_bottom()[1] - 0.25, YG0 + 0.6)

        def hn(*ks, mui_=()):
            return [hien(n1[k]) for k in ks] + [GrowArrow(m1[x]) for x in mui_]

        # 19
        doc_t(s, 19,
              (None, lambda: [FadeOut(VGroup(dau, gach, thu), shift=UP * 0.2), hien(t1)] + hn(0), 0.8),
              ("a bê vuông góc", lambda: hn(1, mui_=[0]) + toi(s, (h["AB"], "vang"), (h["BD"], "vang"), (h["vB"], "ngoc")), 0.7),
              ("trực tâm", lambda: toi(s, tBDI), 0.6))
        # 20
        doc_t(s, 20,
              (None, lambda: toi(s, h["DE"], h["BC"], h["F"]), 0.6),
              ("đê e vuông góc", lambda: hn(2, mui_=[1]) + toi(s, (h["DE"], "vang"), (h["BI"], "vang"), (h["vE"], "ngoc")), 0.7),
              ("bê xê vuông góc", lambda: toi(s, (h["BC"], "ngoc"), (h["DI"], "ngoc"), (h["vCD"], "ngoc"), ve=[h["vCD"]]), 0.7),
              ("nửa đường tròn", lambda: hn(3, mui_=[2]), 0.7),
              (None, lambda: toi(s), 0.3))
        sd = VGroup(t1, *n1, *m1)
        # 21
        doc_t(s, 21,
              (None, lambda: [FadeOut(sd, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)], 0.9),
              ("góc bê e đê", lambda: toi(s, (h["gBED"], "ngoc"), (h["gBCD"], "ngoc")) + trang.them(dong(
                  r"$\widehat{BED} = \widehat{BCD} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn)")), 0.8),
              ("nên đê e", lambda: toi(s, (h["DE"], "vang"), (h["BI"], "vang"), (h["BC"], "ngoc"), (h["DI"], "ngoc"))
               + trang.them(dong(r"$\Rightarrow DE\perp BI$, $BC\perp DI$")), 0.8))
        # 22
        doc_t(s, 22,
              (None, lambda: toi(s, tBDI, h["F"]) + trang.them(dong(
                  r"$\triangle BDI$ có hai đường cao $DE$, $BC$ cắt nhau tại $F$")), 0.8),
              ("nên ép", lambda: trang.them(dong(r"$\Rightarrow F$ là trực tâm $\Rightarrow IF\perp BD$")) + toi(
                  s, (h["IF"], "vang"), (h["BD"], "vang")), 0.8))
        # 23
        doc_t(s, 23,
              (None, lambda: toi(s, (h["AB"], "vang"), (h["BD"], "vang"), (h["vB"], "ngoc")) + trang.them(dong(
                  r"Mà $AB\perp BD$ (tiếp tuyến)")), 0.8),
              ("vậy", lambda: toi(s, (h["IF"], "vang"), (h["AB"], "vang")) + trang.them(dong(KQ_C1, khung=True)), 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 5 — câu c ý 2 (24–33)
VIS_C = VIS_B + ["CD", "CI", "EI", "I", "IF"]


class Canh5(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2, "c")
        s.add(*[h[k] for k in VIS_C])
        dau_c1 = dau_cau(Y_DAU, *DAU_C1)
        dau = dau_cau(Y_DAU, *DAU_C2)
        gach, kq, gach_c, trang = mo_c(s, h, dau_c1, KQ_C1, dau)
        tFCI, tOHB, tABC = (h["tgFCI"], "vang"), (h["tgOHB"], "ngoc"), (h["tgABC"], "vang")
        gF = (h["gCFI"], "vang")
        # 24
        doc_t(s, 24,
              (None, lambda: [FadeOut(VGroup(dau_c1, kq), shift=UP * 0.2), Transform(gach, gach_c)], 0.8),
              (None, lambda: [hien(dau)] + toi(s, (h["IF"], "vang")), 0.7))
        thu = thu_lam(s, 25, gach_c.get_y() - 0.25)
        t1 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ}", r" — tính $IF$")
        n1 = [nut((r"IF", r"= \dfrac{CF}{\cos\widehat{CFI}}"), ly=r"$\triangle FCI$ vuông tại $C$"),
              nut((r"\widehat{CFI}", r"= \widehat{ABC} = 60^\circ"), (r"\dfrac{CF}{HF}", r"= \dfrac{CD}{HA}"),
                  ly=r"$IF\parallel AB$, $\triangle ABC$ đều; $CD\parallel HA$"),
              nut((r"CD,\ HA,\ HC", r"\ \text{theo } R"), ly=r"$\triangle OHB$ vuông tại $H$, $OH$ là đường trung bình"),
              khung_dk(r"OA = 2R,\ \ OB = R")]
        m1 = so_do_chuoi(n1, t1.get_bottom()[1] - 0.25, YG0 + 0.05)

        def hn(*ks, mui_=()):
            return [hien(n1[k]) for k in ks] + [GrowArrow(m1[x]) for x in mui_]

        # 26
        doc_t(s, 26,
              (None, lambda: [FadeOut(VGroup(dau, gach, thu), shift=UP * 0.2), hien(t1)] + toi(s, tFCI), 0.8),
              ("nếu biết", lambda: hn(0) + toi(s, tFCI, gF), 0.7))
        # 27
        doc_t(s, 27,
              (None, lambda: toi(s, gF, (h["gABC"], "vang")), 0.6),
              ("tam giác a bê xê", lambda: toi(s, tABC), 0.6))
        # 28
        doc_t(s, 28,
              (None, lambda: hn(1, mui_=[0]) + toi(s, (h["CD"], "ngoc"), (h["HA"], "ngoc")), 0.7),
              ("khi đó", lambda: hn(2, mui_=[1]), 0.7),
              (None, lambda: hn(3, mui_=[2]), 0.6),
              (None, lambda: toi(s), 0.3))
        sd = VGroup(t1, *n1, *m1)
        # 29
        doc_t(s, 29,
              (None, lambda: [FadeOut(sd, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)], 0.9),
              ("tam giác o bê a", lambda: toi(s, (h["gBAO"], "vang")) + trang.them(dong(
                  r"$\sin\widehat{BAO} = \dfrac{OB}{OA} = \dfrac{1}{2}$")), 0.8),
              ("nên góc", lambda: trang.them(dong(r"$\Rightarrow \widehat{BAO} = 30^\circ$, $\widehat{BAC} = 60^\circ$")), 0.8),
              ("tam giác a bê xê cân", lambda: toi(s, tABC) + trang.them(dong(r"$\Rightarrow \triangle ABC$ đều")), 0.7))
        # 30
        doc_t(s, 30,
              (None, lambda: toi(s, tOHB, (h["gBOH"], "ngoc")) + trang.them(dong(
                  r"$\triangle OHB$ vuông, $\widehat{BOH} = 60^\circ$:")), 0.8),
              ("nên o hát", lambda: trang.them(dong(r"$OH = \dfrac{R}{2}$, $HB = \dfrac{R\sqrt{3}}{2}$")), 0.8),
              ("suy ra", lambda: toi(s, (h["HA"], "vang"), (h["HC"], "ngoc")) + trang.them(dong(
                  r"$\Rightarrow HA = \dfrac{3R}{2}$, $HC = \dfrac{R\sqrt{3}}{2}$")), 0.8))
        d31 = dong(r"$CD = 2OH = R$ (đường trung bình $\triangle BCD$)")
        # 31
        doc_t(s, 31,
              (None, lambda: toi(s, (h["OH"], "vang"), (h["CD"], "vang")) + trang.lat() + trang.them(d31), 0.8))
        # 32
        doc_t(s, 32,
              (None, lambda: toi(s, (h["CD"], "ngoc"), (h["HA"], "ngoc")) + trang.them(dong(
                  r"$CD\parallel HA \Rightarrow \dfrac{CF}{HF} = \dfrac{CD}{HA} = \dfrac{2}{3}$")), 0.8),
              ("suy ra", lambda: toi(s, (h["CF"], "vang")) + trang.them(dong(
                  r"$\Rightarrow CF = \dfrac{2}{5}HC = \dfrac{R\sqrt{3}}{5}$")), 0.8))
        # 33
        doc_t(s, 33,
              (None, lambda: toi(s, tFCI, gF) + trang.them(dong(
                  r"$\triangle FCI$ vuông tại $C$, $\widehat{CFI} = \widehat{ABC} = 60^\circ$")), 0.8),
              ("nên i ép", lambda: toi(s, (h["IF"], "vang")) + trang.them(dong(
                  r"$\Rightarrow IF = \dfrac{CF}{\cos 60^\circ} = \dfrac{2R\sqrt{3}}{5}$", khung=True)), 0.8),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)
