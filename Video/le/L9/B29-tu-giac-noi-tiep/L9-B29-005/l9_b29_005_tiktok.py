r"""L9-B29-005 — Ôn thi vào 10 (file TS10 tổng hợp ôn tập), ĐỀ 4 BÀI 5 — bản DỌC TikTok, CÂM (thầy 2026-12-24).
(O; R), d không cắt (O); OH ⊥ d tại H; K ∈ d; tiếp tuyến KA, KB (A, H khác phía OK).
a) KAOH nội tiếp (∠OAK + ∠OHK = 180°); b) I = AB ∩ OH: IA·IB = IH·IO (5 điểm K, A, O, H, B ∈ đường tròn đường kính OK,
∠BAH = ∠BOH → △IAH ∽ △IOB); c) OK = 2R, OH = R√3: S△KAB = 3√3R²/4 (J = AB ∩ OK).
Hình vẽ đúng số đo câu c: OH = R√3, HK = R → ∠AKO = 30°, A = O + (R, 0).
  Canh1 intro + đề 00–04 · Canh2 câu a 05–08 · Canh3 câu b 09–15 · Canh4 câu c 16–25
Lệnh:  ..\..\..\..\..\render.ps1 l9_b29_005_tiktok.py -ql -cau 4,8,15,20,25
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
R_, R1 = 1.3, 1.1
TEN = "OAKHBIJ"


def diem(pO, r):
    O = np.asarray(pO, dtype=float)
    H = O + v3(0, -np.sqrt(3) * r)
    K = H + v3(r, 0)
    A, B = tren_tron(O, r, 0), tren_tron(O, r, -120)
    return dict(O=O, A=A, K=K, H=H, B=B, I=giao_dt(A, B, O, H), J=giao_dt(A, B, O, K))


P_O = v3(CX - 0.3 * R1, Y0 + 0.55 + np.sqrt(3) * R1)
P_O2 = v3(CX - 0.3 * R_, YG1 - 0.35 - R_)
Y_DAU = P_O2[1] - np.sqrt(3) * R_ - 0.55


def hinh(pO=P_O, giai="de"):
    r = R1 if pO is P_O else R_
    P = diem(pO, r)
    h = {t: Diem(t, P[t], UP) for t in TEN}
    O, A, K, H, B, I, J = (h[t] for t in TEN)
    h["(O)"] = duong_tron(O, r)
    h["d"] = Line(v3(X0 + 0.15, P["H"][1]), v3(X1 - 0.15, P["H"][1]), stroke_width=NET2, color=WHITE)
    h["ten_d"] = MathTex("d", font_size=34, color=WHITE).next_to(h["d"].get_end(), DOWN + LEFT * 0.4, buff=0.12)
    for t in ["KA", "KB", "OA", "OB", "OH", "OK", "AB", "AH", "BH", "IA", "IB", "IH", "IO", "AJ", "KJ"]:
        h[t] = doan(h[t[0]], h[t[1]])
    Q = (P["O"] + P["K"]) / 2
    h["(OK)"] = DashedVMobject(Circle(radius=r, arc_center=Q, stroke_width=1.6, color=WHITE), num_dashes=70)
    h["(OK)"].set_stroke(opacity=0.75)
    h["vA"] = goc_vuong(A, O, K, a=A_VUONG)
    h["vB"] = goc_vuong(B, O, K, a=A_VUONG)
    h["vH"] = goc_vuong(H, O, K, a=A_VUONG)
    h["vJ"] = goc_vuong(J, A, K, a=A_VUONG)
    h["gOAK"] = GocSang(O, A, K, r=0.3)
    h["gOHK"] = GocSang(O, H, K, r=0.3)
    h["gOBK"] = GocSang(O, B, K, r=0.3)
    h["gBAH"] = GocSang(B, A, H, r=0.55)
    h["gBOH"] = GocSang(B, O, H, r=0.45)
    h["gAIH"] = GocSang(A, I, H, r=0.28)
    h["gOIB"] = GocSang(O, I, B, r=0.28)
    h["gAKO"] = GocSang(A, K, O, r=0.6)
    h["tgIAH"] = HinhSang(I, A, H, canh=[h["IA"], h["AH"], h["IH"]], to=0.42)
    h["tgIOB"] = HinhSang(I, O, B, canh=[h["IO"], h["OB"], h["IB"]], to=0.42)
    h["tgOAK"] = HinhSang(O, A, K, canh=[h["OA"], h["KA"], h["OK"]], to=0.35)
    h["tgAJK"] = HinhSang(A, J, K, canh=[h["AJ"], h["KJ"], h["KA"]], to=0.42)
    h["tgKAB"] = HinhSang(K, A, B, canh=[h["KA"], h["KB"], h["AB"]], to=0.3)
    h["tgKAOH"] = HinhSang(K, A, O, H, canh=[h["KA"], h["OA"], h["OH"]], to=0.3)
    net_ = ["(O)", "d", "KA", "KB", "OH", "vH", "ten_d"]
    ds = "OAKHB"
    if giai == "a":
        net_ += ["OA", "OK", "vA", "(OK)"]
    elif giai == "b":
        net_ += ["OA", "OK", "OB", "vA", "vB", "(OK)", "AB", "AH", "BH"]
        ds = "OAKHBI"
    elif giai == "c":
        net_ += ["OA", "OK", "vA", "AB", "vJ"]
        ds = "OAKHBJ"
    h["_net_nhan"] = [h[x] for x in net_]
    h["_diem_nhan"] = [h[t] for t in ds]
    h["_bao_cao_nhan"] = dat_nhan_toi_uu(h["_diem_nhan"], h["_net_nhan"], khe=0.1)
    return h


VE = ["(O)", "O", "d", "ten_d", "OH", "vH", "H", "K", "KA", "A", "KB", "B"]


def khoi_chu():
    return khoi_de(
        [r" Cho đường tròn $(O;R)$ và đường thẳng $d$ không cắt $(O;R)$. Dựng $OH\perp d$ tại $H$."
         r" Trên $d$ lấy điểm $K$ (khác $H$), qua $K$ vẽ hai tiếp tuyến $KA$, $KB$ của $(O;R)$"
         r" ($A$, $B$ là các tiếp điểm) sao cho $A$ và $H$ nằm về hai phía của đường thẳng $OK$."],
        [("a)", r"Chứng minh tứ giác $KAOH$ nội tiếp đường tròn."),
         ("b)", r"Đường thẳng $AB$ cắt đường thẳng $OH$ tại $I$. Chứng minh $IA\cdot IB = IH\cdot IO$."),
         ("c)", r"Khi $OK = 2R$, $OH = R\sqrt{3}$. Tính diện tích $\triangle KAB$ theo $R$.")],
        P_O[1] + R1 + 0.55)


DAU_A = (r"\textbf{a)}", r" Chứng minh $KAOH$ nội tiếp.")
DAU_B = (r"\textbf{b)}", r" $I = AB\cap OH$. Chứng minh $IA\cdot IB = IH\cdot IO$.")
DAU_C = (r"\textbf{c)}", r" $OK = 2R$, $OH = R\sqrt{3}$. Tính $S_{KAB}$ theo $R$.")
KQ_A = r"Vậy tứ giác $KAOH$ nội tiếp đường tròn đường kính $OK$."
KQ_B = r"Vậy $IA\cdot IB = IH\cdot IO$."


# ================================================================ CẢNH 1 (00–04)
class Canh1(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        intro_ts10(s, 4, 5)
        de, ca, cb, cc = khoi_chu()
        h = hinh()
        O, A, K, H, B = (h[t] for t in "OAKHB")
        # 01
        doc_t(s, 1,
              (None, [hien(de)], 1.2),
              ("đường tròn tâm o", lambda: toi(s, h["(O)"], ve=[h["(O)"]], ra=[O]), 0.9),
              ("đường thẳng đê", lambda: toi(s, h["d"], ve=[h["d"]]) + [FadeIn(h["ten_d"])], 0.8),
              ("dựng o hát", lambda: toi(s, h["OH"], ve=[h["OH"], h["vH"]], ra=[H]), 0.8),
              (None, lambda: toi(s), 0.3))
        # 02
        doc_t(s, 2,
              ("điểm ca", lambda: toi(s, K, ra=[K]), 0.5),
              ("tiếp tuyến ca a", lambda: toi(s, h["KA"], ve=[h["KA"]], ra=[A]), 0.7),
              ("ca bê", lambda: toi(s, h["KB"], ve=[h["KB"]], ra=[B]), 0.7),
              ("hai phía", lambda: toi(s, A, H), 0.5),
              (None, lambda: toi(s), 0.3))
        # 03
        doc_t(s, 3,
              ("câu a", lambda: [hien(ca)], 0.8),
              ("câu bê", lambda: [hien(cb)], 0.8),
              (None, lambda: toi(s), 0.3))
        # 04
        doc_t(s, 4,
              (None, [hien(cc)], 0.8),
              ("tam giác ca a bê", lambda: toi(s, A, B, K), 0.5),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 2 — câu a (05–08)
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
        gA, gH = (h["gOAK"], "vang"), (h["gOHK"], "ngoc")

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
              ("tổng hai góc đối", lambda: toi(s, ve=[h["OA"], h["OK"]]) + trang.them(
                  pp(r" chứng minh \textbf{tổng hai góc đối} bằng $180^\circ$.")), 0.8),
              ("tứ giác ca a o hát", lambda: toi(s, (h["tgKAOH"], "vang")), 0.6))
        # 06
        doc_t(s, 6,
              (None, lambda: toi(s, h["KA"], h["OA"], ve=[h["vA"]]) + trang.them(dong(
                  r"$KA\perp OA$ $\Rightarrow \widehat{OAK} = 90^\circ$")), 0.8),
              ("suy ra", lambda: toi(s, gA), 0.4))
        # 07
        doc_t(s, 7,
              (None, lambda: toi(s, h["OH"], h["d"]) + trang.them(dong(
                  r"$OH\perp d$ $\Rightarrow \widehat{OHK} = 90^\circ$")), 0.8),
              ("nên góc", lambda: toi(s, gH), 0.4))
        # 08
        doc_t(s, 8,
              (None, lambda: toi(s, gA, gH) + trang.them(dong(
                  r"$\Rightarrow \widehat{OAK} + \widehat{OHK} = 180^\circ$")), 0.8),
              ("vậy", lambda: toi(s, (h["(OK)"], "vang"), ve=[h["(OK)"]]) + trang.them(dong(KQ_A, khung=True)), 1.0),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 3 — câu b (09–15)
VIS_A = VE + ["OA", "OK", "vA", "(OK)"]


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
        tIAH, tIOB = (h["tgIAH"], "vang"), (h["tgIOB"], "ngoc")
        gA, gO = (h["gBAH"], "vang"), (h["gBOH"], "vang")

        # 09
        doc_t(s, 9,
              (None, lambda: [FadeOut(VGroup(dau_a, kq_a), shift=UP * 0.2), Transform(gach, gach_b),
                              FadeOut(h["OK"])], 0.8),
              (None, lambda: [hien(dau)] + toi(s, h["AB"], ve=[h["AB"]], ra=[h["I"]]), 0.8),
              ("tức là", lambda: trang.them(dong(
                  r"$IA\cdot IB = IH\cdot IO \Leftrightarrow \dfrac{IA}{IO} = \dfrac{IH}{IB}$")), 0.8),
              ("ta xét", lambda: toi(s, tIAH, tIOB, ve=[h["AH"], h["OB"]]), 0.7))
        # 10
        doc_t(s, 10,
              (None, lambda: toi(s, (h["gOBK"], "ngoc"), ve=[h["vB"]]) + trang.them(dong(
                  r"$\widehat{OBK} = 90^\circ$ $\Rightarrow B$ thuộc đường tròn đường kính $OK$")), 0.8),
              ("năm điểm", lambda: toi(s, (h["(OK)"], "vang"), h["K"], h["A"], h["O"], h["H"], h["B"]), 0.7))
        # 11
        doc_t(s, 11,
              (None, lambda: toi(s, gA, gO, ve=[h["BH"]]), 0.7),
              ("cung bê hát", lambda: toi(s, gA, gO, h["B"], h["H"]) + trang.them(dong(
                  r"$\Rightarrow \widehat{BAH} = \widehat{BOH}$ (cùng chắn cung $BH$)")), 0.8))
        # 12
        doc_t(s, 12,
              (None, lambda: toi(s, tIAH, tIOB) + trang.lat() + trang.them(dong(
                  r"Xét $\triangle IAH$ và $\triangle IOB$ có:")), 0.8),
              ("góc a i hát", lambda: toi(s, (h["gAIH"], "ngoc"), (h["gOIB"], "ngoc")) + trang.them(dong(
                  r"$\widehat{AIH} = \widehat{OIB}$", r" (đối đỉnh)", mau={0: NGOC})), 0.7))
        # 13
        doc_t(s, 13,
              (None, lambda: toi(s, gA, gO) + trang.them(dong(
                  r"$\widehat{IAH} = \widehat{IOB}$", r" (chứng minh trên)", mau={0: VANG})), 0.7))
        # 14
        doc_t(s, 14,
              (None, lambda: toi(s, tIAH, tIOB) + trang.them(dong(
                  r"$\Rightarrow \triangle IAH \backsim \triangle IOB$ (g.g)")), 0.8),
              (None, lambda: toi(s), 0.3))
        # 15
        doc_t(s, 15,
              (None, lambda: trang.them(dong(r"$\Rightarrow \dfrac{IA}{IO} = \dfrac{IH}{IB}$")), 0.8),
              ("vậy", lambda: toi(s, (h["IA"], "vang"), (h["IB"], "vang"), (h["IH"], "ngoc"), (h["IO"], "ngoc"))
               + trang.them(dong(KQ_B, khung=True)), 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 4 — câu c (16–25)
VIS_C = VE + ["OA", "AB", "I"]


class Canh4(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2, "c")
        s.add(*[h[k] for k in VIS_C])
        dau_b = dau_cau(Y_DAU, *DAU_B)
        gach = gach_duoi(dau_b)
        kq_b = dong(KQ_B, khung=True)
        dung_trang([kq_b], gach.get_y() - 0.18)
        s.add(dau_b, gach, kq_b)
        dau = dau_cau(Y_DAU, *DAU_C)
        gach_c = gach_duoi(dau)
        trang = Trang(gach_c.get_y() - 0.18, YG0)
        tOAK, tAJK, tKAB = (h["tgOAK"], "ngoc"), (h["tgAJK"], "vang"), (h["tgKAB"], "vang")
        gK = (h["gAKO"], "vang")
        # 16
        doc_t(s, 16,
              (None, lambda: [FadeOut(VGroup(dau_b, kq_b), shift=UP * 0.2), Transform(gach, gach_c),
                              FadeOut(h["I"])], 0.8),
              (None, lambda: [hien(dau)], 0.7),
              ("cho o ca", lambda: toi(s, (h["OK"], "vang"), ve=[h["OK"]]), 0.6),
              ("gọi giê", lambda: toi(s, h["J"], ra=[h["J"]]), 0.5),
              ("tam giác ca a bê", lambda: toi(s, tKAB), 0.6),
              (None, lambda: toi(s), 0.3))
        thu = thu_lam(s, 17, gach_c.get_y() - 0.25)
        # ======== SƠ ĐỒ
        t1 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ}", r" — câu c: tính $S_{KAB}$")
        n1 = [nut((r"S_{KAB}", r"= \dfrac{1}{2}AB\cdot KJ"), ly=r"$OK\perp AB$ tại $J$"),
              nut((r"AB", r"= 2AJ"), (r"AJ,\ KJ", r"\ \text{theo } KA,\ \widehat{AKO}"),
                  ly=r"$\triangle AJK$ vuông tại $J$"),
              nut((r"KA,\ \widehat{AKO}",), ly=r"$\triangle OAK$ vuông tại $A$"),
              khung_dk(r"OK = 2R,\ \ OA = R")]
        m1 = so_do_chuoi(n1, t1.get_bottom()[1] - 0.25, YG0 + 0.05)

        def hn(*ks, mui_=()):
            return [hien(n1[k]) for k in ks] + [GrowArrow(m1[x]) for x in mui_]

        # 18
        doc_t(s, 18,
              (None, lambda: [FadeOut(VGroup(dau, gach, thu), shift=UP * 0.2), hien(t1)], 0.8),
              ("vuông góc với a bê", lambda: toi(s, (h["OK"], "vang"), h["AB"], ve=[h["vJ"]]), 0.6),
              ("diện tích tam giác", lambda: hn(0) + toi(s, tKAB), 0.7))
        # 19
        doc_t(s, 19,
              (None, lambda: toi(s, (h["AJ"], "vang")), 0.5),
              ("tam giác a giê ca", lambda: hn(1, mui_=[0]) + toi(s, tAJK), 0.7))
        # 20
        doc_t(s, 20,
              ("tam giác o a ca", lambda: hn(2, mui_=[1]) + toi(s, tOAK), 0.7),
              ("với o ca", lambda: hn(3, mui_=[2]), 0.7),
              (None, lambda: toi(s), 0.3))
        sd1 = VGroup(t1, *n1, *m1)
        # ======== GIẢI
        d21 = dong(r"$\Rightarrow KA = R\sqrt{3}$")
        d22 = dong(r"$\Rightarrow \widehat{AKO} = 30^\circ$")
        # 21
        doc_t(s, 21,
              (None, lambda: [FadeOut(sd1, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)], 0.9),
              ("tam giác o a ca", lambda: toi(s, tOAK, (h["vA"], "ngoc")) + trang.them(dong(
                  r"$\triangle OAK$ vuông tại $A$: $KA^2 = OK^2 - OA^2$")), 0.8),
              ("bằng ba rờ", lambda: trang.them(dong(r"$= 4R^2 - R^2 = 3R^2$")), 0.7),
              ("suy ra", lambda: toi(s, (h["KA"], "vang")) + trang.them(d21), 0.7))
        # 22
        doc_t(s, 22,
              (None, lambda: toi(s, gK) + trang.them(dong(
                  r"$\sin\widehat{AKO} = \dfrac{OA}{OK} = \dfrac{1}{2}$")), 0.8),
              ("nên góc", lambda: trang.them(d22), 0.7))
        # 23
        doc_t(s, 23,
              (None, lambda: toi(s, tAJK, (h["vJ"], "ngoc")) + trang.lat(giu=[d21, d22]) + trang.them(dong(
                  r"$\triangle AJK$ vuông tại $J$:")), 0.8),
              ("a giê bằng", lambda: toi(s, (h["AJ"], "vang")) + trang.them(dong(
                  r"$AJ = KA\sin 30^\circ = \dfrac{R\sqrt{3}}{2}$")), 0.8),
              ("ca giê bằng", lambda: toi(s, (h["KJ"], "vang")) + trang.them(dong(
                  r"$KJ = KA\cos 30^\circ = \dfrac{3R}{2}$")), 0.8))
        # 24
        doc_t(s, 24,
              (None, lambda: toi(s, (h["AB"], "vang")) + trang.them(dong(r"$\Rightarrow AB = 2AJ = R\sqrt{3}$")), 0.8))
        # 25
        doc_t(s, 25,
              (None, lambda: toi(s, tKAB) + trang.lat() + trang.them(dong(
                  r"$S_{KAB} = \dfrac{1}{2}AB\cdot KJ = \dfrac{1}{2}\cdot R\sqrt{3}\cdot\dfrac{3R}{2}$")), 0.8),
              ("bằng ba căn ba", lambda: trang.them(dong(
                  r"Vậy $S_{KAB} = \dfrac{3\sqrt{3}R^2}{4}$.", khung=True)), 0.8),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)
