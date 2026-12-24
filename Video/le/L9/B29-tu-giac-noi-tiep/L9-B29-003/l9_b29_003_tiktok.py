r"""L9-B29-003 — Ôn thi vào 10 (file TS10 tổng hợp ôn tập), ĐỀ 3 BÀI 6 — bản DỌC TikTok, CÂM (thầy 2026-12-24).
△ABC nhọn (AB < AC) nội tiếp (O; R), đường cao BE, AF cắt nhau tại H; AD đường kính; d qua H, d ⊥ AD tại K;
d cắt AB, AC, BC tại M, N, S.
a) A, E, H, K ∈ đường tròn đường kính AH, tâm I trung điểm AH.
b) △AKM ∽ △ABD (g.g); ∠SMB = ∠AMK = ∠ADB = ∠ACB ⇒ △SMB ∽ △SCN ⇒ SM·SN = SB·SC.
c) P trung điểm BC: BHCD hình bình hành ⇒ P trung điểm HD; IP ∥ AD ⊥ d; IH ⊥ SP ⇒ H trực tâm △SIP ⇒ PH ⊥ SI; OI ∥ HD ⇒ SI ⊥ OI.
Hình: A 110°, B 210°, C −25° (S gần, vừa khung).
  Canh1 intro + đề 00–04 · Canh2 a 05–07 · Canh3 b 08–14 · Canh4 c 15–25
Lệnh:  ..\..\..\..\..\render.ps1 l9_b29_003_tiktok.py -ql -cau 4,7,10,14,19,22,25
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
R_, R1 = 1.72, 1.3
TEN = "OABCEFHDKMNSIP"


def diem(pO, r):
    O = np.asarray(pO, dtype=float)
    A, B, C = tren_tron(O, r, 110), tren_tron(O, r, 210), tren_tron(O, r, -25)
    E, F = chan(B, A, C), chan(A, B, C)
    H = giao_dt(B, E, A, F)
    D = 2 * O - A
    K = chan(H, A, D)
    u = np.array([-(D - A)[1], (D - A)[0], 0.0])
    M, N, S = giao_dt(H, H + u, A, B), giao_dt(H, H + u, A, C), giao_dt(H, H + u, B, C)
    return dict(O=O, A=A, B=B, C=C, E=E, F=F, H=H, D=D, K=K, M=M, N=N, S=S, I=(A + H) / 2, P=(B + C) / 2)


P_O = v3(CX + 0.42 * R1, Y0 + 0.45 + R1)
P_O2 = v3(CX + 0.42 * R_, YG1 - 0.35 - R_)
Y_DAU = P_O2[1] - R_ - 0.3


def hinh(pO=P_O, giai="de"):
    r = R1 if pO is P_O else R_
    P = diem(pO, r)
    h = {t: Diem(t, P[t], UP) for t in TEN}
    for t in ["AB", "AC", "SC", "BC", "BE", "AF", "AD", "SN", "HK", "AK", "KM", "AM", "BD", "CD", "HD", "IP", "OI",
              "SI", "CH", "SM", "MB", "SB", "CN", "HE", "AE", "SH", "IH", "SP", "PH", "AH"]:
        h[t] = doan(h[t[0]], h[t[1]])
    h["(O)"] = duong_tron(h["O"], r)
    h["(I)"] = DashedVMobject(Circle(radius=np.linalg.norm(P["A"] - P["I"]), arc_center=P["I"], stroke_width=1.5,
                                     color=WHITE), num_dashes=50).set_stroke(opacity=0.7)
    h["ten_d"] = MathTex("d", font_size=32, color=WHITE).move_to(P["N"] + (P["N"] - P["S"]) / np.linalg.norm(
        P["N"] - P["S"]) * 0.25 + v3(0.05, 0.22))
    A, B, C, E, F, H, D, K, M, N, S, I, Pp = (h[t] for t in "ABCEFHDKMNSIP")
    h["vE"] = goc_vuong(E, B, C, a=A_VUONG)
    h["vF"] = goc_vuong(F, A, C, a=A_VUONG)
    h["vK"] = goc_vuong(K, A, N, a=A_VUONG)
    h["vB"] = goc_vuong(B, A, D, a=A_VUONG)
    h["gAEH"] = GocSang(A, E, H, r=0.28)
    h["gAKH"] = GocSang(A, K, H, r=0.28)
    h["gABD"] = GocSang(A, B, D, r=0.28)
    h["gBAD"] = GocSang(B, A, D, r=0.55)
    h["gAMK"] = GocSang(A, M, K, r=0.3)
    h["gADB"] = GocSang(A, D, B, r=0.4)
    h["gACB"] = GocSang(A, C, B, r=0.4)
    h["gSMB"] = GocSang(S, M, B, r=0.3)
    h["gS"] = GocSang(M, S, B, r=0.6)
    h["tgAKM"] = HinhSang(A, K, M, canh=[h["AK"], h["KM"], h["AM"]], to=0.42)
    h["tgABD"] = HinhSang(A, B, D, canh=[h["AB"], h["BD"], h["AD"]], to=0.3)
    h["tgSMB"] = HinhSang(S, M, B, canh=[h["SM"], h["MB"], h["SB"]], to=0.42)
    h["tgSCN"] = HinhSang(S, C, N, canh=[h["SC"], h["CN"], h["SN"]], to=0.25)
    h["tgSIP"] = HinhSang(S, I, Pp, canh=[h["SI"], h["IP"], h["SP"]], to=0.3)
    h["tgBHCD"] = HinhSang(B, H, C, D, canh=[h["BE"], h["CH"], h["CD"], h["BD"]], to=0.25)
    net_ = ["(O)", "AB", "AC", "SC", "BE", "AF", "AD", "SN", "vE", "vF", "vK", "ten_d"]
    ds = "OABCEFHDKMNS"
    if giai == "a":
        net_ += ["(I)"]
        ds += "I"
    elif giai == "b":
        net_ += ["BD", "vB"]
    elif giai == "c":
        net_ += ["BD", "CD", "HD", "IP", "OI", "SI", "CH"]
        ds += "IP"
    h["_net_nhan"] = [h[x] for x in net_]
    h["_diem_nhan"] = [h[t] for t in ds]
    h["_bao_cao_nhan"] = dat_nhan_toi_uu(h["_diem_nhan"], h["_net_nhan"], khe=0.07)
    return h


VE = ["(O)", "O", "A", "B", "C", "AB", "AC", "SC", "BE", "vE", "E", "AF", "vF", "F", "H", "AD", "D",
      "SN", "ten_d", "vK", "K", "M", "N", "S"]


def khoi_chu():
    return khoi_de(
        [r" Cho $\triangle ABC$ nhọn ($AB<AC$) nội tiếp $(O;R)$ có hai đường cao $BE$ và $AF$ cắt nhau tại $H$."
         r" Vẽ đường kính $AD$ của đường tròn $(O)$. Qua $H$ vẽ đường thẳng $d$ vuông góc $AD$ tại $K$."
         r" $d$ cắt $AB$, $AC$ và đường thẳng $BC$ lần lượt tại $M$, $N$ và $S$."],
        [("a)", r"Chứng minh: 4 điểm $A$, $E$, $H$, $K$ cùng thuộc một đường tròn. Xác định tâm $I$ của đường tròn này."),
         ("b)", r"Chứng minh: $\triangle AKM$ đồng dạng với $\triangle ABD$ và $SM\cdot SN = SB\cdot SC$."),
         ("c)", r"Chứng minh: $SI\perp OI$.")],
        P_O[1] + R1 + 0.5)


DAU_A = (r"\textbf{a)}", r" $A, E, H, K$ cùng thuộc một đường tròn, tâm $I$.")
DAU_B = (r"\textbf{b)}", r" $\triangle AKM\backsim\triangle ABD$; $SM\cdot SN = SB\cdot SC$.")
DAU_C = (r"\textbf{c)}", r" Chứng minh $SI\perp OI$.")
KQ_A = r"Vậy $A, E, H, K$ thuộc đường tròn đường kính $AH$, tâm $I$ là trung điểm $AH$."
KQ_B = r"Vậy $SM\cdot SN = SB\cdot SC$."


# ================================================================ CẢNH 1 (00–04)
class Canh1(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        intro_ts10(s, 3, 6)
        de, ca, cb, cc = khoi_chu()
        h = hinh()
        O, A, B, C, E, F, H, D, K, M, N, S = (h[t] for t in "OABCEFHDKMNS")
        # 01
        doc_t(s, 1,
              (None, [hien(de)], 1.2),
              ("tam giác a bê xê", lambda: toi(s, h["AB"], h["AC"], h["BC"], ve=[h["AB"], h["AC"], h["BC"]],
                                               ra=[A, B, C]), 1.0),
              ("đường tròn tâm o", lambda: toi(s, h["(O)"], ve=[h["(O)"]], ra=[O]), 0.9),
              ("đường cao bê e", lambda: toi(s, h["BE"], ve=[h["BE"], h["vE"]], ra=[E]), 0.7),
              ("a ép", lambda: toi(s, h["AF"], ve=[h["AF"], h["vF"]], ra=[F]), 0.7),
              ("tại hát", lambda: toi(s, H, ra=[H]), 0.5),
              (None, lambda: toi(s), 0.3))
        # 02
        doc_t(s, 2,
              ("đường kính a đê", lambda: toi(s, h["AD"], ve=[h["AD"]], ra=[D]), 0.7),
              ("qua hát", lambda: toi(s, h["SN"], ve=[h["SN"], h["vK"]], ra=[K]) + [FadeIn(h["ten_d"])], 0.9),
              ("đường thẳng bê xê", lambda: toi(s, ve=[h["SC"]], ra=[M, N]), 0.7),
              ("và ét", lambda: toi(s, S, ra=[S]), 0.5),
              (None, lambda: toi(s), 0.3))
        # 03
        doc_t(s, 3,
              ("câu a", lambda: [hien(ca)] + toi(s, A, E, H, K), 0.8),
              ("câu bê", lambda: toi(s) + [hien(cb)], 0.8),
              (None, lambda: toi(s), 0.3))
        # 04
        doc_t(s, 4,
              (None, [hien(cc)], 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 2 — câu a (05–07)
class Canh2(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        chu1 = khoi_chu()
        h1 = hinh()
        VE1 = [k for k in VE if k != "SC"] + ["BC"]
        s.add(chu1, *[h1[k] for k in VE1 + ["SC"]])
        h = hinh(P_O2, "a")

        def doi_canh():
            return ([FadeOut(chu1, shift=UP * 0.3), Transform(h1["SC"], h["SC"]),
                     *[Transform(h1[k], h[k]) for k in VE1], ten_xuong_day(khung)])

        dau = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau)
        trang = Trang(gach.get_y() - 0.18, YG0)

        def thay_hinh():
            s.remove(*[h1[k] for k in VE1 + ["SC"]])
            s.add(*[h[k] for k in VE])
            return [hien(dau), Create(gach)]

        # 05
        doc_t(s, 5,
              (None, doi_canh, 1.0),
              (None, thay_hinh, 0.7),
              ("bê e vuông góc", lambda: toi(s, h["BE"], h["AC"]), 0.5),
              ("nên góc", lambda: toi(s, (h["gAEH"], "vang")) + trang.them(dong(
                  r"$\widehat{AEH} = 90^\circ$ $\Rightarrow E$ thuộc đường tròn đường kính $AH$")), 0.8))
        # 06
        doc_t(s, 6,
              (None, lambda: toi(s, h["SN"], h["AD"]), 0.5),
              ("nên góc", lambda: toi(s, (h["gAKH"], "ngoc")) + trang.them(dong(
                  r"$\widehat{AKH} = 90^\circ$ $\Rightarrow K$ thuộc đường tròn đường kính $AH$")), 0.8))
        # 07
        doc_t(s, 7,
              (None, lambda: toi(s, (h["(I)"], "vang"), h["A"], h["E"], h["H"], h["K"], ve=[h["(I)"]]), 1.0),
              ("tâm i", lambda: toi(s, h["I"], ra=[h["I"]]) + trang.them(dong(KQ_A, khung=True)), 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 3 — câu b (08–14)
class Canh3(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2, "b")
        s.add(*[h[k] for k in VE + ["I"]])
        dau_a = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau_a)
        kq_a = dong(KQ_A, khung=True)
        dung_trang([kq_a], gach.get_y() - 0.18)
        s.add(dau_a, gach, kq_a)
        dau = dau_cau(Y_DAU, *DAU_B)
        gach_b = gach_duoi(dau)
        trang = Trang(gach_b.get_y() - 0.18, YG0)
        tAKM, tABD = (h["tgAKM"], "vang"), (h["tgABD"], "ngoc")
        tSMB, tSCN = (h["tgSMB"], "vang"), (h["tgSCN"], "ngoc")
        gM, gD, gC, gSMB = (h["gAMK"], "vang"), (h["gADB"], "vang"), (h["gACB"], "vang"), (h["gSMB"], "vang")
        # 08
        doc_t(s, 8,
              (None, lambda: [FadeOut(VGroup(dau_a, kq_a), shift=UP * 0.2), Transform(gach, gach_b),
                              FadeOut(h["I"])], 0.8),
              (None, lambda: [hien(dau)], 0.7),
              ("xét tam giác", lambda: toi(s, tAKM, tABD, ve=[h["BD"]]) + trang.them(dong(
                  r"Xét $\triangle AKM$ và $\triangle ABD$ có:")), 0.8),
              ("góc a ca mờ", lambda: toi(s, (h["gAKH"], "ngoc")) + trang.them(dong(
                  r"$\widehat{AKM} = 90^\circ$ ($d\perp AD$)", mau={0: NGOC})), 0.7))
        # 09
        doc_t(s, 9,
              (None, lambda: toi(s, (h["gABD"], "ngoc"), ve=[h["vB"]]) + trang.them(dong(
                  r"$\widehat{ABD} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn)", mau={0: NGOC})), 0.8),
              ("góc bê a đê", lambda: toi(s, (h["gBAD"], "vang")) + trang.them(dong(
                  r"$\widehat{BAD}$", r" chung", mau={0: VANG})), 0.7))
        d10 = dong(r"$\Rightarrow \triangle AKM\backsim\triangle ABD$ (g.g)", khung=True)
        # 10
        doc_t(s, 10,
              (None, lambda: toi(s, tAKM, tABD) + trang.them(d10), 0.8),
              (None, lambda: toi(s), 0.3))
        # 11
        doc_t(s, 11,
              (None, lambda: toi(s, gM, gD) + trang.lat(giu=[d10]) + trang.them(dong(
                  r"$\Rightarrow \widehat{AMK} = \widehat{ADB}$")), 0.8),
              ("mà góc", lambda: toi(s, gD, gC) + trang.them(dong(
                  r"Mà $\widehat{ADB} = \widehat{ACB}$ (cùng chắn cung $AB$)")), 0.8),
              ("nên góc", lambda: toi(s, gM, gC), 0.5))
        # 12
        doc_t(s, 12,
              (None, lambda: toi(s, gSMB, gM), 0.6),
              ("do đó", lambda: toi(s, gSMB, gC) + trang.them(dong(
                  r"$\Rightarrow \widehat{SMB} = \widehat{AMK} = \widehat{SCN}$")), 0.8))
        # 13
        doc_t(s, 13,
              (None, lambda: toi(s, tSMB, tSCN) + trang.lat() + trang.them(dong(
                  r"$\triangle SMB$ và $\triangle SCN$: $\widehat{S}$ chung, $\widehat{SMB} = \widehat{SCN}$")), 0.8),
              ("suy ra", lambda: trang.them(dong(r"$\Rightarrow \triangle SMB\backsim\triangle SCN$ (g.g)")), 0.8))
        # 14
        doc_t(s, 14,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow \dfrac{SM}{SC} = \dfrac{SB}{SN}$")), 0.8),
              ("vậy", lambda: toi(s, (h["SM"], "vang"), (h["SN"], "vang"), (h["SB"], "ngoc"), (h["SC"], "ngoc"))
               + trang.them(dong(KQ_B, khung=True)), 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 4 — câu c (15–25)
class Canh4(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2, "c")
        s.add(*[h[k] for k in VE + ["BD"]])
        dau_b = dau_cau(Y_DAU, *DAU_B)
        gach = gach_duoi(dau_b)
        kq_b = dong(KQ_B, khung=True)
        dung_trang([kq_b], gach.get_y() - 0.18)
        s.add(dau_b, gach, kq_b)
        dau = dau_cau(Y_DAU, *DAU_C)
        gach_c = gach_duoi(dau)
        trang = Trang(gach_c.get_y() - 0.18, YG0)
        tSIP = (h["tgSIP"], "vang")
        BOT = ["M", "N"]
        # 15
        doc_t(s, 15,
              (None, lambda: [FadeOut(VGroup(dau_b, kq_b), shift=UP * 0.2), Transform(gach, gach_c)]
               + [FadeOut(h[k]) for k in BOT], 0.8),
              (None, lambda: [hien(dau)], 0.7),
              ("gọi pê", lambda: toi(s, h["P"], ra=[h["P"], h["I"]]), 0.6),
              ("ta nối", lambda: toi(s, ve=[h["CD"]]), 0.7),
              ("nối i với ét", lambda: toi(s, (h["SI"], "vang"), ve=[h["SI"], h["OI"]]), 0.7),
              (None, lambda: toi(s), 0.3))
        thu = thu_lam(s, 16, gach_c.get_y() - 0.25)
        t1 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ}", r" — chứng minh $SI\perp OI$")
        n1 = [nut((r"SI\perp OI",), ly=r"$OI\parallel HD$ (đường trung bình $\triangle AHD$)"),
              nut((r"PH\perp SI",), ly=r"$H$ là trực tâm $\triangle SIP$ ($P\in HD$)"),
              nut((r"SH\perp IP,\ IH\perp SP",), ly=r"$IP\parallel AD$; $AH\perp BC$"),
              khung_dk(r"P\ \text{là trung điểm}\ HD", co=32)]
        m1 = so_do_chuoi(n1, t1.get_bottom()[1] - 0.25, YG0 + 0.3)

        def hn(*ks, mui_=()):
            return [hien(n1[k]) for k in ks] + [GrowArrow(m1[x]) for x in mui_]

        # 17
        doc_t(s, 17,
              (None, lambda: [FadeOut(VGroup(dau, gach, thu), shift=UP * 0.2), hien(t1)] + hn(0), 0.8),
              ("o i song song", lambda: toi(s, (h["OI"], "vang"), (h["HD"], "vang"), ve=[h["HD"]]), 0.7),
              ("vuông góc với ét i", lambda: toi(s, (h["HD"], "vang"), (h["SI"], "vang")), 0.5))
        # 18
        doc_t(s, 18,
              (None, lambda: toi(s, h["P"], h["HD"]), 0.5),
              ("trực tâm", lambda: hn(1, mui_=[0]) + toi(s, tSIP, ve=[h["IP"]]), 0.7))
        # 19
        doc_t(s, 19,
              (None, lambda: hn(2, mui_=[1]) + toi(s, (h["SH"], "vang"), (h["IP"], "vang")), 0.7),
              ("i hát vuông góc", lambda: hn(3, mui_=[2]) + toi(s, (h["IH"], "ngoc"), (h["SP"], "ngoc")), 0.7),
              (None, lambda: toi(s), 0.3))
        sd = VGroup(t1, *n1, *m1)
        # 20
        doc_t(s, 20,
              (None, lambda: [FadeOut(sd, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)], 0.9),
              ("bê hát và xê đê", lambda: toi(s, (h["BE"], "vang"), (h["CD"], "vang")) + trang.them(dong(
                  r"$BH\parallel CD$ (cùng $\perp AC$)")), 0.8),
              ("xê hát và bê đê", lambda: toi(s, (h["CH"], "ngoc"), (h["BD"], "ngoc"), ve=[h["CH"]]) + trang.them(dong(
                  r"$CH\parallel BD$ (cùng $\perp AB$)")), 0.8),
              ("vậy", lambda: toi(s, (h["tgBHCD"], "vang")) + trang.them(dong(
                  r"$\Rightarrow BHCD$ là hình bình hành")), 0.8))
        d21 = dong(r"$\Rightarrow P$ là trung điểm $HD$")
        # 21
        doc_t(s, 21,
              (None, lambda: toi(s, h["P"], h["H"], h["D"]) + trang.them(d21), 0.8),
              (None, lambda: toi(s), 0.3))
        # 22
        doc_t(s, 22,
              (None, lambda: toi(s, (h["IP"], "vang"), (h["AD"], "vang")) + trang.lat(giu=[d21]) + trang.them(dong(
                  r"$IP\parallel AD$ (đường trung bình $\triangle AHD$)")), 0.8),
              ("mà đường thẳng", lambda: toi(s, (h["IP"], "vang"), (h["SN"], "vang")) + trang.them(dong(
                  r"Mà $d\perp AD$ $\Rightarrow SH\perp IP$")), 0.8))
        # 23
        doc_t(s, 23,
              (None, lambda: toi(s, (h["IH"], "ngoc"), (h["SP"], "ngoc")) + trang.them(dong(
                  r"$AH\perp BC$ $\Rightarrow IH\perp SP$")), 0.8))
        # 24
        doc_t(s, 24,
              (None, lambda: toi(s, tSIP, h["H"]) + trang.them(dong(
                  r"$\Rightarrow H$ là trực tâm $\triangle SIP$ $\Rightarrow PH\perp SI$")), 0.8),
              ("suy ra", lambda: toi(s, (h["PH"], "vang"), (h["SI"], "vang")), 0.5))
        # 25
        doc_t(s, 25,
              (None, lambda: toi(s, (h["OI"], "vang"), (h["HD"], "vang")) + trang.lat() + trang.them(dong(
                  r"$OI\parallel HD$ (đường trung bình $\triangle AHD$)")), 0.8),
              ("vậy", lambda: toi(s, (h["SI"], "vang"), (h["OI"], "vang")) + trang.them(dong(
                  r"$\Rightarrow OI\parallel PH$. Vậy $SI\perp OI$.", khung=True)), 0.8),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)
