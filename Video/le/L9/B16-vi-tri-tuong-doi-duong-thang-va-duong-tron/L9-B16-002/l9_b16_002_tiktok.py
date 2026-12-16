r"""L9-B16-002 — bản DỌC khung TikTok (như L9-B16-001). Đề: OA = 3R, đường kính BD, AD cắt (O) tại E.
Mục lục (câu đọc → am-thanh\loi-doc.txt; kịch bản: kich-ban.md, thầy duyệt 2026-12-15):
  Canh1  đề + vẽ hình                         01–05
  Canh2  câu a (trung tuyến ứng cạnh huyền)   06–22
  Canh3  câu b (góc nội tiếp + △AEB ∽ △ABD; KHÔNG hệ thức lượng) 23–33
  Canh4  câu c (vẽ hình → thử làm → hướng ý tưởng → sơ đồ 2 nhánh, đọc chậm → giải)  34–60
         (sửa 2026-12-16: S△CED = ½·CD·EF, EF = ⅓AK theo Ta-lét, AK = CH vì HCKA hình chữ nhật; kẻ trên hình ban đầu)
Lệnh (trong thư mục này qua junction ngắn, R = ..\..\..\..\..\render.ps1):  R l9_b16_002_tiktok.py -ql -canh 1
Dùng lại hàm chung của L9-B16-001 (doc_t, toi, dong, Trang, nut, mui) — import CHỌN TÊN, không kéo các cảnh của bài kia.
"""
import sys
from pathlib import Path

_d = Path(__file__).absolute().parent
sys.path.insert(0, str(_d.parent / "L9-B16-001"))
_p = _d
while not (_p / "thu-vien" / "manim").is_dir() and _p.parent != _p:
    _p = _p.parent
sys.path.insert(0, str(_p / "thu-vien" / "manim"))

from manim import *
from manim_ultils import *                      # TexTemplate có gói vietnam
from loi_doc import *
from bo_cuc_ngang import cau_hinh_ngang
from hinh_phang import *
from phong_cach_mau5 import hien, DAI6
from khung_tiktok import dung_khung_tiktok, vung_noi_dung, vung_giai, ten_xuong_day
from hinh_3d import vach_bang
from l9_b16_001_tiktok import doc_t, toi, dong, Trang, nut, mui, VANG_DE, X0, X1, Y0, Y1, A_VUONG

import l9_b16_001_tiktok as _b1
from khung_tiktok import RONG_TT, CAO_TT
cau_hinh_ngang(__file__)                         # LoiDoc → am-thanh của BÀI NÀY (import trên đã trỏ sang L9-B16-001)
config.frame_size = (1080, 1920) if _b1._cao_px >= 1080 else (270, 480)   # cau_hinh_ngang đặt khung ngang → đặt lại dọc
config.frame_width, config.frame_height = RONG_TT, CAO_TT
_b1._MOC = None                                  # mốc từng chữ đọc lại từ am-thanh\moc_tu.json của bài này

# ---------------------------------------------------------------- hình (OA = 3R, vẽ ĐÚNG tỉ lệ)
K_OA = 3.0
R_ = 1.3                                         # thầy 2026-12-16: hình TO hết mức (OA vẫn nằm ngang)
R_I = K_OA * R_ / 2
P_O = np.array([X0 + 0.05 + R_, Y0 + 0.1 + R_I, 0.0])       # đáy đường tròn (I) sát đáy vùng (Cảnh 1)


def diem(pO, r, k=K_OA):
    pO = np.asarray(pO, dtype=float)
    pA = pO + RIGHT * k * r
    oh = r / k
    bh = np.sqrt(r ** 2 - oh ** 2)
    pB, pC, pH = pO + np.array([oh, bh, 0.0]), pO + np.array([oh, -bh, 0.0]), pO + np.array([oh, 0.0, 0.0])
    pD = 2 * pO - pB
    # E: giao thứ hai của AD với (O): |A + t(D − A) − O|² = r², nghiệm khác t = 1
    v, w = pD - pA, pA - pO
    a, b, c = np.dot(v, v), 2 * np.dot(v, w), np.dot(w, w) - r ** 2
    t1, t2 = sorted(np.roots([a, b, c]).real)
    t = t1 if abs(t2 - 1) < abs(t1 - 1) else t2
    pE = pA + t * v
    return dict(O=pO, A=pA, B=pB, C=pC, H=pH, D=pD, E=pE, I=(pO + pA) / 2)


def hinh(pO=P_O, r=R_, nhan_cho="ab"):
    P = diem(pO, r)
    pO, pA, pB, pC, pH, pD, pE, pI = (P[c] for c in "OABCHDEI")
    rI = K_OA * r / 2
    h = {}
    h["O"] = Diem("O", pO, UL)
    h["A"] = Diem("A", pA, RIGHT)
    h["B"] = Diem("B", pB, normalize(pB - pO))
    h["C"] = Diem("C", pC, normalize(pC - pO))
    h["H"] = Diem("H", pH, UR)
    h["D"] = Diem("D", pD, normalize(pD - pO))
    h["E"] = Diem("E", pE, normalize(pE - pO))
    h["(O)"] = duong_tron(h["O"], r)
    for t in ["AB", "AC", "OB", "OC", "OA", "BC", "BD", "AD", "CD", "BE", "EC", "AE", "ED", "BH", "HC", "OH"]:
        h[t] = doan(h[t[0]], h[t[1]])
    h["vuong_B"] = goc_vuong(h["B"], h["O"], h["A"], a=A_VUONG)
    h["vuong_C"] = goc_vuong(h["C"], h["O"], h["A"], a=A_VUONG)
    h["vuong_H"] = goc_vuong(h["H"], h["O"], h["C"], a=A_VUONG)          # góc OHC: chừa góc OHB/BHA cho nhãn H (không lẫn giao BE∩OA)
    h["vuong_E"] = goc_vuong(h["E"], h["B"], h["D"], a=A_VUONG)          # ∠BED = 90° (câu b)
    h["vuong_BCD"] = goc_vuong(h["C"], h["B"], h["D"], a=A_VUONG)        # ∠BCD = 90° (câu b)
    # câu a
    h["BI"], h["CI"] = doan(h["B"], pI), doan(h["C"], pI)
    h["IO"], h["IA"] = doan(pI, h["O"]), doan(pI, h["A"])
    h["(I)"] = duong_tron(pI, rI)
    h["I"] = Diem("I", pI, DOWN)
    h["(I)dut"] = DashedVMobject(duong_tron(pI, rI), num_dashes=80).set_z_index(h["(O)"].z_index)
    h["vach_OI"] = VGroup(vach_bang(pO, pI, OUT, 1), vach_bang(pI, pA, OUT, 1))
    h["vach_AB"] = VGroup(vach_bang(pA, pB, OUT, 2), vach_bang(pA, pC, OUT, 2))
    h["vach_OB"] = VGroup(vach_bang(pO, pB, OUT, 3), vach_bang(pO, pC, OUT, 3))
    h["vach_BH"] = VGroup(vach_bang(pB, pH, OUT, 1), vach_bang(pH, pC, OUT, 1))
    h["vach_OD"] = VGroup(vach_bang(pB, pO, OUT, 2), vach_bang(pO, pD, OUT, 2))
    h["tgB"] = HinhSang(h["O"], h["B"], h["A"], canh=[h["OB"], h["AB"], h["OA"]], to=0.42)
    h["tgC"] = HinhSang(h["O"], h["C"], h["A"], canh=[h["OC"], h["AC"], h["OA"]], to=0.42)
    h["tgABD"] = HinhSang(h["A"], h["B"], h["D"], canh=[h["AB"], h["BD"], h["AD"]], to=0.42)
    h["tgBCD"] = HinhSang(h["B"], h["C"], h["D"], canh=[h["BC"], h["CD"], h["BD"]], to=0.42)
    h["tgBED"] = HinhSang(h["B"], h["E"], h["D"], canh=[h["BE"], h["ED"], h["BD"]], to=0.42)
    h["tgCED"] = HinhSang(h["C"], h["E"], h["D"], canh=[h["EC"], h["ED"], h["CD"]], to=0.42)
    h["tgCAD"] = HinhSang(h["C"], h["A"], h["D"], canh=[h["AC"], h["AD"], h["CD"]], to=0.3)
    h["tgOBA"] = h["tgB"]
    # tứ giác "EBCD" của đề = tứ giác LỒI có đỉnh theo thứ tự trên đường tròn B, E, C, D
    h["tuGiac"] = HinhSang(h["B"], h["E"], h["C"], h["D"], canh=[h["BE"], h["EC"], h["CD"], h["BD"]], to=0.3)
    # câu c (sửa 2026-12-16): hai đường cao EF, AK xuống đường thẳng CD → Ta-lét trong △DAK
    u = normalize(pD - pC)
    pF, pK = (pC + np.dot(p - pC, u) * u for p in (pE, pA))
    h["F"] = Diem("F", pF, DOWN)
    h["K"] = Diem("K", pK, DOWN)
    h["CK"] = doan(h["C"], h["K"], khuat=True)
    h["EF"] = doan(h["E"], h["F"], khuat=True)
    h["AK"] = doan(h["A"], h["K"], khuat=True)
    h["HA"] = doan(h["H"], h["A"])
    h["vuong_F"] = goc_vuong(h["F"], h["E"], h["C"], a=A_VUONG)
    h["vuong_K"] = goc_vuong(h["K"], h["A"], h["C"], a=A_VUONG)
    h["vuong_HCK"] = goc_vuong(h["C"], h["H"], h["K"], a=A_VUONG)
    h["vuong_AHC"] = goc_vuong(h["H"], h["A"], h["C"], a=A_VUONG)
    h["tgDAK"] = HinhSang(h["D"], h["A"], h["K"], canh=[h["AD"], h["AK"], h["CD"], h["CK"]], to=0.3)
    h["hcn"] = HinhSang(h["H"], h["C"], h["K"], h["A"], canh=[h["HC"], h["CK"], h["AK"], h["HA"]], to=0.3)
    # tam giác đồng dạng (thầy 2026-12-16: HS chưa học hệ thức lượng): △AEB ∽ △ABD, △OHB ∽ △OBA
    h["gocA"] = GocSang(h["B"], h["A"], h["D"], r=0.5)
    h["gocAEB"] = GocSang(h["A"], h["E"], h["B"])
    h["gocABD"] = GocSang(h["A"], h["B"], h["D"])
    h["gocO"] = GocSang(h["A"], h["O"], h["B"], r=0.28)
    h["gocOHB"] = GocSang(h["O"], h["H"], h["B"])
    h["gocOBA"] = GocSang(h["O"], h["B"], h["A"])
    h["gocBED"] = GocSang(h["B"], h["E"], h["D"])
    h["gocBCD"] = GocSang(h["B"], h["C"], h["D"])
    # ---- NHÃN ĐIỂM không chạm nét nào (thầy 2026-12-16): đặt một lượt bằng dat_nhan_toi_uu, né ĐỦ mọi nét của giai đoạn
    #      nhan_cho="ab" (Cảnh 1–3: có (I), BI, CI, vạch) | "c" (Cảnh 4: có EC, EF, AK, CK, ô vuông F, K, C, H)
    #      đúng nét của TỪNG giai đoạn: "a" Cảnh 1–2 (có (I), BI, CI; chưa có BE) | "b" Cảnh 3 (có BE, ô vuông E, C)
    #      | "c" Cảnh 4 (có BE, EC, EF, AK, CK, ô vuông F, K, C, H)
    chung = ["(O)", "AB", "AC", "OB", "OC", "OA", "BC", "BD", "AD", "CD", "vuong_B", "vuong_C", "vuong_H"]
    if nhan_cho == "c":
        net_ = chung + ["BE", "EC", "vuong_E", "vuong_BCD", "CK", "EF", "AK", "HA", "vuong_F", "vuong_K", "vuong_HCK",
                        "vuong_AHC", "vach_BH", "vach_OD"]
        ds = "OABCHDEFK"
    elif nhan_cho == "b":
        net_ = chung + ["BE", "vuong_E", "vuong_BCD"]
        ds = "OABCHDE"
    else:
        net_ = chung + ["BI", "CI", "(I)dut", "vach_OI", "vach_AB", "vach_OB"]
        ds = "OABCHDEI"
    h["_net_nhan"] = [h[k] for k in net_]
    h["_diem_nhan"] = [h[c] for c in ds]
    if r < R_:                                       # hình nhỏ (sơ đồ): chữ nhãn thu theo tỉ lệ hình, không chật hơn hình to
        for d_ in h["_diem_nhan"]:
            d_.nhan.scale(r / R_)
    h["_bao_cao_nhan"] = dat_nhan_toi_uu(h["_diem_nhan"], h["_net_nhan"], khe=0.1 * min(1.0, r / R_ + 0.2))
    return h


Y_TRON_I_TREN = P_O[1] + R_I
Y_HINH_TREN = diem(P_O, R_)["B"][1] + 0.45
VE_CANH1 = ["(O)", "AB", "AC", "OB", "OC", "OA", "BC", "BD", "AD", "CD", "vuong_B", "vuong_C",
            "O", "A", "B", "C", "H", "D", "E"]
CAU_BC = ["BD", "AD", "CD", "D", "E"]


# ---------------------------------------------------------------- chữ đề (cỡ lớn nhất vừa chỗ)
def _khoi_chu(co):
    em = f"{(X1 - X0) / (co / 28 * 0.2906):.1f}em"
    mp = "minipage}{" + em

    def cau(nhan, nd):
        nd = [nd] if isinstance(nd, str) else nd
        t = Tex(r"\raggedright\textbf{" + nhan + "}", " " + nd[0], *nd[1:], font_size=co, arg_separator="",
                tex_environment=mp, color=WHITE)
        t[0].set_color_by_gradient(*DAI6)
        return t

    de = Tex(r"\raggedright\textbf{Đề bài.}",
             r" Cho đường tròn $(O;R)$ và điểm $A$ nằm ngoài đường tròn sao cho ${OA = 3R}$.",
             r" Từ $A$ vẽ hai tiếp tuyến $AB$, $AC$ đến $(O)$ ($B$, $C$ là hai tiếp điểm).",
             r" Gọi $H$ là giao điểm của $OA$ và $BC$.",
             font_size=co, arg_separator="", tex_environment=mp, color=WHITE)
    de[0].set_color(VANG_DE)
    g = VGroup(de,
               cau("a)", r"Chứng minh bốn điểm $A$, $B$, $O$, $C$ cùng thuộc một đường tròn và $OA\perp BC$ tại $H$."),
               cau("b)", [r"Vẽ đường kính $BD$, đường thẳng $AD$ cắt $(O)$ tại điểm thứ hai là $E$. Chứng minh ",
                          r"${AB^2}$", r"~$=$~", r"${AE\cdot AD}$", r" và $CD\parallel OA$."]),
               cau("c)", r"Tính theo $R$ chu vi $\triangle BCD$ và diện tích tứ giác $EBCD$."))
    g.arrange(DOWN, buff=0.22, aligned_edge=LEFT).align_to([X0, 0, 0], LEFT).align_to([0, Y1, 0], UP)
    return g


def khoi_chu():
    for co in range(42, 19, -1):
        g = _khoi_chu(co)
        if g.get_bottom()[1] >= Y_HINH_TREN + 0.3 and g.get_right()[0] <= X1 + 0.02:
            print(f"[kiem] cỡ chữ đề = {co}")
            return g
    print("[kiem] chữ không vừa cả ở cỡ 20")
    return g


VANG, NGOC, DO_ = QUANG_MAU["vang"], QUANG_MAU["ngoc"], MAU_SANG


def gach_duoi(m):
    return Line([X0, 0, 0], [X1, 0, 0], stroke_width=1.6, color=WHITE, stroke_opacity=0.5).next_to(
        m, DOWN, buff=0.06).align_to([X0, 0, 0], LEFT)


# ================================================================ CẢNH 1 — Đề + vẽ hình (câu 01–05)
class Canh1(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        de, ca, cb, cc = khoi_chu()
        h = hinh()
        O, A, B, C, H, D, E = (h[k] for k in "OABCHDE")
        tron, AB, AC, OB, OC, OA, BC, BD, AD, CD, AE = (
            h[k] for k in ["(O)", "AB", "AC", "OB", "OC", "OA", "BC", "BD", "AD", "CD", "AE"])
        # 01 "Đề bài như sau. Cho đường tròn tâm o, bán kính rờ, và điểm a nằm ngoài đường tròn sao cho o a bằng ba rờ."
        doc_t(s, 1,
              (None, [hien(VGroup(de[0], de[1]))], 1.0),
              ("tâm o", lambda: toi(s, O, ra=[O]), 0.4),
              ("bán kính", lambda: toi(s, tron, ve=[tron]), 1.0),
              ("điểm a", lambda: toi(s, A, ra=[A]), 0.4),
              ("o a bằng ba rờ", lambda: toi(s, OA, ve=[OA]), 0.6))
        # 02 "Từ a vẽ hai tiếp tuyến a bê, a xê đến đường tròn, bê và xê là hai tiếp điểm. Gọi hát là giao điểm của o a và bê xê."
        doc_t(s, 2,
              (None, lambda: [hien(de[2])] + toi(s), 0.4),
              ("a bê", lambda: toi(s, AB, ve=[AB], ra=[B]), 0.45),
              ("a xê", lambda: toi(s, AC, ve=[AC], ra=[C]), 0.45),
              ("tiếp điểm", lambda: toi(s, OB, OC, AB, AC, ve=[OB, OC, h["vuong_B"], h["vuong_C"]]), 0.7),
              ("gọi hát", lambda: [hien(de[3])] + toi(s, BC, ve=[BC]), 0.5),
              ("o a và bê xê", lambda: toi(s, OA, BC, H, ra=[H]), 0.4),
              (None, lambda: toi(s), 0.3))
        # 03 "Câu a, chứng minh bốn điểm a, bê, o, xê cùng thuộc một đường tròn, và o a vuông góc với bê xê tại hát."
        doc_t(s, 3,
              (None, [hien(ca)], 0.8),
              ("bốn điểm", lambda: toi(s), 0.1),
              ("a", lambda: toi(s, A), 0.25),
              ("bê", lambda: toi(s, A, B), 0.25),
              ("o", lambda: toi(s, A, B, O), 0.25),
              ("xê", lambda: toi(s, A, B, O, C), 0.25),
              ("o a vuông", lambda: toi(s, OA), 0.4),
              ("bê xê tại", lambda: toi(s, OA, BC), 0.35),
              ("hát", lambda: toi(s, OA, BC, H), 0.3),
              (None, lambda: toi(s), 0.4))
        # 04 "Câu bê, vẽ đường kính bê đê, đường thẳng a đê cắt đường tròn tại điểm thứ hai là e. Chứng minh a bê bình phương bằng a e nhân a đê, và xê đê song song với o a."
        doc_t(s, 4,
              (None, [hien(cb)], 0.8),
              ("đường kính bê đê", lambda: toi(s, BD, ve=[BD], ra=[D]), 0.6),
              ("a đê cắt", lambda: toi(s, AD, ve=[AD]), 0.6),
              ("thứ hai là e", lambda: toi(s, E, ra=[E]), 0.4),
              ("a bê bình phương", lambda: toi(s, (AB, "vang")) + [cb[2].animate.set_color(VANG)], 0.4),
              ("a e nhân a đê", lambda: toi(s, (AB, "vang"), AE, AD) + [cb[4].animate.set_color(DO_)], 0.4),
              ("xê đê song song", lambda: toi(s, CD, ve=[CD]), 0.5),
              ("o a", lambda: toi(s, (CD, "ngoc"), (OA, "ngoc")), 0.4))
        # 05 "Câu xê, tính theo rờ chu vi tam giác bê xê đê và diện tích tứ giác e bê xê đê."
        doc_t(s, 5,
              (None, lambda: [hien(cc), cb[2].animate.set_color(WHITE), cb[4].animate.set_color(WHITE)] + toi(s), 0.8),
              ("tam giác bê xê đê", lambda: toi(s, h["tgBCD"]), 0.5),
              ("tứ giác", lambda: toi(s, (h["tuGiac"], "ngoc")), 0.5),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 2 — Câu a (câu 06–22), như L9-B16-001
class Canh2(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        _, _, YG0, YG1 = vung_giai()
        chu1 = khoi_chu()
        h1 = hinh()
        s.add(chu1, *[h1[k] for k in VE_CANH1])
        dich = np.array([0.0, YG1 - (Y_TRON_I_TREN + 0.05), 0.0])
        h = hinh(P_O + dich)
        O, A, B, C, H, I = (h[k] for k in "OABCHI")
        AB, AC, OB, OC, OA, BC, BI, CI, IO, IA = (h[k] for k in ["AB", "AC", "OB", "OC", "OA", "BC", "BI", "CI", "IO", "IA"])
        tronI, tgB, tgC = h["(I)"], h["tgB"], h["tgC"]
        dau = dong(r"\textbf{a)}", r" Chứng minh $A, B, O, C$ cùng thuộc một đường tròn và $OA\perp BC$ tại $H$.", nhan=True)
        dau.align_to([X0, 0, 0], LEFT).align_to([0, YG1 - 2 * R_I - 0.1 - 0.2, 0], UP)
        gach = gach_duoi(dau)
        trang = Trang(gach.get_y() - 0.18, YG0)
        pp = dong(r"\textbf{Phương pháp:}", r" tạo hai tam giác vuông có chung cạnh huyền",
                  r" $\Rightarrow$ tâm đường tròn là \textbf{trung điểm của cạnh huyền}.", nhan=True, khung="ngoc")

        def doi_canh():
            con = [h1[k] for k in VE_CANH1 if k not in CAU_BC]
            return [FadeOut(chu1, shift=UP * 0.3), *[FadeOut(h1[k]) for k in CAU_BC],
                    *[m.animate.shift(dich) for m in con], ten_xuong_day(khung)]

        def thay_hinh():
            s.remove(*[h1[k] for k in VE_CANH1])
            s.add(*[h[k] for k in VE_CANH1 if k not in CAU_BC])
            return [hien(dau), Create(gach)]

        # 06 "Câu a. Để chứng minh bốn điểm a, bê, o, xê cùng thuộc một đường tròn, ta sẽ tạo ra hai tam giác vuông có chung cạnh huyền từ bốn điểm này."
        doc_t(s, 6,
              (None, doi_canh, 1.0),
              (None, thay_hinh, 0.7),
              ("bốn điểm", lambda: toi(s), 0.1),
              ("a", lambda: toi(s, A), 0.25),
              ("bê", lambda: toi(s, A, B), 0.25),
              ("o", lambda: toi(s, A, B, O), 0.25),
              ("xê", lambda: toi(s, A, B, O, C), 0.25),
              ("hai tam giác vuông", lambda: toi(s) + trang.them(pp, hien_m=[pp[0][0], pp[0][1], pp[1]]), 0.8))
        # 07 "Khi đó, tâm đường tròn đi qua bốn điểm chính là trung điểm của cạnh huyền."
        doc_t(s, 7, (None, [hien(pp[0][2])], 0.8))
        # 08 "Đó chính là tam giác o bê a và tam giác o xê a, với cạnh huyền chung là o a."
        doc_t(s, 8,
              (None, lambda: trang.them(dong("Đó là ", r"$\triangle OBA$", " và ", r"$\triangle OCA$",
                                             r", cạnh huyền chung $OA$.", mau={1: VANG, 3: NGOC})), 0.8),
              ("tam giác o bê a", lambda: toi(s, (tgB, "vang")), 0.5),
              ("tam giác o xê a", lambda: toi(s, (tgB, "vang"), (tgC, "ngoc")), 0.5),
              ("chung là o a", lambda: toi(s, OA), 0.5),
              (None, lambda: toi(s), 0.4))
        # 09 "Gọi i là trung điểm của o a."
        doc_t(s, 9,
              (None, lambda: trang.lat() + trang.them(dong(r"Gọi $I$ là trung điểm của $OA$.")), 0.8),
              ("i là", lambda: toi(s, I, ra=[I]), 0.4),
              ("trung điểm", lambda: toi(s, I, IO, IA, ve=[h["vach_OI"]]), 0.5))
        tB = (tgB, "vang")
        # 10 "Xét tam giác o bê a vuông tại bê, vì a bê là tiếp tuyến của đường tròn o, có:"
        doc_t(s, 10,
              (None, lambda: toi(s) + trang.them(
                  dong("Xét ", r"$\triangle OBA$", r" vuông tại $B$ ($AB$ là tiếp tuyến của $(O)$) có:", mau={1: VANG})), 0.8),
              ("tam giác o bê a", lambda: toi(s, tB), 0.5),
              ("vuông tại bê", lambda: toi(s, tB, h["vuong_B"]), 0.4))
        # 11 "bê i là đường trung tuyến ứng với cạnh huyền o a."
        doc_t(s, 11,
              (None, lambda: toi(s, tB) + trang.them(dong(r"$BI$ là đường trung tuyến ứng với cạnh huyền $OA$")), 0.7),
              ("bê i", lambda: toi(s, tB, BI, ve=[BI]), 0.6))
        # 12 "Suy ra bê i bằng i o bằng i a bằng một phần hai o a."
        doc_t(s, 12,
              (None, lambda: toi(s, tB) + trang.them(dong(r"$\Rightarrow BI = IO = IA = \dfrac{1}{2}OA$ \hfill (1)")), 0.7),
              ("bê i bằng", lambda: toi(s, tB, BI), 0.3),
              ("i o bằng", lambda: toi(s, tB, BI, IO), 0.3),
              ("i a bằng", lambda: toi(s, tB, BI, IO, IA), 0.3),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        tC = (tgC, "ngoc")
        # 13 "Tương tự, xét tam giác o xê a vuông tại xê, vì a xê là tiếp tuyến của đường tròn o, có:"
        doc_t(s, 13,
              (None, lambda: trang.them(
                  dong("Xét ", r"$\triangle OCA$", r" vuông tại $C$ ($AC$ là tiếp tuyến của $(O)$) có:", mau={1: NGOC})), 0.8),
              ("tam giác o xê a", lambda: toi(s, tC), 0.5),
              ("vuông tại xê", lambda: toi(s, tC, h["vuong_C"]), 0.4))
        # 14 "xê i là đường trung tuyến ứng với cạnh huyền o a."
        doc_t(s, 14,
              (None, lambda: toi(s, tC) + trang.them(dong(r"$CI$ là đường trung tuyến ứng với cạnh huyền $OA$")), 0.7),
              ("xê i", lambda: toi(s, tC, CI, ve=[CI]), 0.6))
        # 15 "Suy ra xê i bằng i o bằng i a bằng một phần hai o a."
        doc_t(s, 15,
              (None, lambda: toi(s, tC) + trang.them(dong(r"$\Rightarrow CI = IO = IA = \dfrac{1}{2}OA$ \hfill (2)")), 0.7),
              ("xê i bằng", lambda: toi(s, tC, CI), 0.3),
              ("i o bằng", lambda: toi(s, tC, CI, IO), 0.3),
              ("i a bằng", lambda: toi(s, tC, CI, IO, IA), 0.3),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        # 16 "Từ một và hai, suy ra i a bằng i bê bằng i o bằng i xê."
        doc_t(s, 16,
              (None, lambda: trang.them(dong(r"Từ (1), (2) $\Rightarrow IA = IB = IO = IC$")), 0.7),
              ("i a bằng", lambda: toi(s, IA), 0.3),
              ("i bê bằng", lambda: toi(s, IA, BI), 0.3),
              ("i o bằng", lambda: toi(s, IA, BI, IO), 0.3),
              ("i xê", lambda: toi(s, IA, BI, IO, CI), 0.3))
        # 17 "Vậy bốn điểm a, bê, o, xê cùng thuộc đường tròn tâm i, bán kính một phần hai o a."
        ket1 = dong(r"Vậy $A, B, O, C$ cùng thuộc đường tròn tâm $I$, bán kính $\dfrac{1}{2}OA$.", khung=True)
        doc_t(s, 17,
              (None, lambda: toi(s) + trang.them(ket1), 0.8),
              ("bốn điểm", lambda: toi(s), 0.1),
              ("a", lambda: toi(s, A), 0.25),
              ("bê", lambda: toi(s, A, B), 0.25),
              ("o", lambda: toi(s, A, B, O), 0.25),
              ("xê", lambda: toi(s, A, B, O, C), 0.25),
              ("đường tròn tâm i", lambda: toi(s, I, tronI, ve=[h["(I)dut"]]), 1.0),
              (None, lambda: toi(s), 0.5))
        pp2 = dong(r"\textbf{Phương pháp:}", r" chứng minh $OA$ là \textbf{đường trung trực} của $BC$.",
                   nhan=True, khung="ngoc")
        y1 = [h["(I)dut"], BI, CI, I, h["vach_OI"]]
        # 18 "Ý tiếp theo, để chứng minh o a vuông góc với bê xê, ta chứng minh o a là đường trung trực của bê xê."
        doc_t(s, 18,
              (None, lambda: toi(s) + [FadeOut(v) for v in y1] + trang.lat() + trang.them(pp2), 0.9),
              ("o a vuông", lambda: toi(s, OA), 0.35),
              ("bê xê ta", lambda: toi(s, OA, BC), 0.35),
              (None, lambda: toi(s), 0.4))
        # 19 "Ta có o bê bằng o xê, cùng bằng bán kính."
        doc_t(s, 19,
              (None, lambda: trang.them(dong(r"Ta có: $OB = OC$ (cùng bằng bán kính)")), 0.7),
              ("o bê bằng", lambda: toi(s, OB), 0.35),
              ("o xê", lambda: toi(s, OB, OC, ve=[h["vach_OB"]]), 0.4))
        # 20 "a bê bằng a xê, tính chất hai tiếp tuyến cắt nhau."
        doc_t(s, 20,
              (None, lambda: trang.them(dong(r"$AB = AC$ (tính chất hai tiếp tuyến cắt nhau)")), 0.8),
              ("a bê bằng", lambda: toi(s, OB, OC, (AB, "vang")), 0.35),
              ("a xê", lambda: toi(s, OB, OC, (AB, "vang"), (AC, "vang"), ve=[h["vach_AB"]]), 0.4))
        # 21 "Suy ra o a là đường trung trực của bê xê."
        doc_t(s, 21,
              (None, lambda: trang.them(dong(r"$\Rightarrow OA$ là đường trung trực của $BC$")), 0.7),
              ("o a là", lambda: toi(s, OA), 0.4),
              ("bê xê", lambda: toi(s, OA, BC), 0.4))
        # 22 "Vậy o a vuông góc với bê xê tại hát."
        doc_t(s, 22,
              (None, lambda: trang.them(dong(r"$\Rightarrow OA \perp BC$ tại $H$.", khung=True)), 0.8),
              ("o a vuông", lambda: toi(s, OA), 0.35),
              ("bê xê tại", lambda: toi(s, OA, BC), 0.35),
              ("hát", lambda: toi(s, OA, BC, H, ve=[h["vuong_H"]]), 0.5),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 3 — Câu b (câu 23–33): GÓC NỘI TIẾP chắn nửa đường tròn
class Canh3(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        _, _, YG0, YG1 = vung_giai()
        dich = np.array([0.0, YG1 - (Y_TRON_I_TREN + 0.05), 0.0])
        h = hinh(P_O + dich, nhan_cho="b")
        O, A, B, C, H, D, E = (h[k] for k in "OABCHDE")
        AB, AC, OB, OC, OA, BC, BD, AD, CD, BE, AE = (h[k] for k in ["AB", "AC", "OB", "OC", "OA", "BC", "BD", "AD", "CD", "BE", "AE"])
        # ---- trạng thái cuối Cảnh 2
        s.add(*[h[k] for k in VE_CANH1 if k not in CAU_BC], h["vach_AB"], h["vach_OB"], h["vuong_H"])
        dau_a = dong(r"\textbf{a)}", r" Chứng minh $A, B, O, C$ cùng thuộc một đường tròn và $OA\perp BC$ tại $H$.", nhan=True)
        dau_a.align_to([X0, 0, 0], LEFT).align_to([0, YG1 - 2 * R_I - 0.1 - 0.2, 0], UP)
        gach = gach_duoi(dau_a)
        cu = Trang(gach.get_y() - 0.18, YG0)
        for m in [dong(r"\textbf{Phương pháp:}", r" chứng minh $OA$ là \textbf{đường trung trực} của $BC$.", nhan=True, khung="ngoc"),
                  dong(r"Ta có: $OB = OC$ (cùng bằng bán kính)"),
                  dong(r"$AB = AC$ (tính chất hai tiếp tuyến cắt nhau)"),
                  dong(r"$\Rightarrow OA$ là đường trung trực của $BC$"),
                  dong(r"$\Rightarrow OA \perp BC$ tại $H$.", khung=True)]:
            cu.them(m)
        s.add(dau_a, gach, *cu.dong)
        # ---- câu b
        dau = dong(r"\textbf{b)}", r" Chứng minh ", r"$AB^2$", r"$\;=\;$", r"$AE\cdot AD$", r" và $CD\parallel OA$.", nhan=True)
        dau.align_to([X0, 0, 0], LEFT).align_to(dau_a, UP)
        gach_b = gach_duoi(dau)
        trang = Trang(gach_b.get_y() - 0.18, YG0)
        pp = dong(r"\textbf{Phương pháp:}", r" chứng minh hai tam giác \textbf{đồng dạng}.", nhan=True, khung="ngoc")

        def mo_cau_b():
            return [FadeOut(VGroup(dau_a, *cu.dong), shift=UP * 0.2), FadeOut(h["vach_AB"]), FadeOut(h["vach_OB"]),
                    Transform(gach, gach_b)]

        # 23 "Câu bê. Ý thứ nhất, để chứng minh a bê bình phương bằng a e nhân a đê, ta chứng minh hai tam giác đồng dạng."
        doc_t(s, 23,
              (None, mo_cau_b, 0.8),
              (None, lambda: [hien(dau)] + toi(s, BD, AD, CD, ve=[BD, AD, CD]) + [FadeIn(D, E)], 1.0),
              ("a bê bình phương", lambda: toi(s, (AB, "vang")) + [dau[2].animate.set_color(VANG)], 0.4),
              ("a e nhân a đê", lambda: toi(s, (AB, "vang"), AE, AD) + [dau[4].animate.set_color(DO_)], 0.4),
              ("hai tam giác đồng dạng", lambda: toi(s) + trang.them(pp), 0.8))
        d25 = dong(r"$\Rightarrow BE\perp AD$")
        d26 = dong(r"Mà $AB\perp BD$ ($AB$ là tiếp tuyến tại $B$)")
        # 24 "Ta có góc bê e đê bằng chín mươi độ, vì là góc nội tiếp chắn nửa đường tròn."
        doc_t(s, 24,
              (None, lambda: trang.them(dong(r"Ta có $\widehat{BED} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn)")), 0.8),
              ("góc bê e đê", lambda: toi(s, BE, ve=[BE]), 0.5),
              ("chín mươi độ", lambda: toi(s, h["gocBED"], ve=[h["vuong_E"]]), 0.4),
              ("nửa đường tròn", lambda: toi(s, h["gocBED"], BD), 0.4))
        # 25 "Suy ra bê e vuông góc với a đê."
        doc_t(s, 25,
              (None, lambda: toi(s) + trang.them(d25), 0.6),
              ("bê e", lambda: toi(s, BE), 0.3),
              ("a đê", lambda: toi(s, BE, AD), 0.3))
        # 26 "Mà a bê vuông góc với bê đê, vì a bê là tiếp tuyến tại bê."
        doc_t(s, 26,
              (None, lambda: toi(s) + trang.them(d26), 0.7),
              ("a bê vuông", lambda: toi(s, AB), 0.3),
              ("bê đê", lambda: toi(s, AB, BD), 0.3),
              ("tiếp tuyến", lambda: toi(s, AB, BD, h["vuong_B"]), 0.3))
        gA, gE, gB = (h["gocA"], "vang"), (h["gocAEB"], "ngoc"), (h["gocABD"], "ngoc")
        # 27 "Xét tam giác a e bê và tam giác a bê đê có góc a chung, và góc a e bê bằng góc a bê đê bằng chín mươi độ."
        #    (thầy: xét đồng dạng chỉ sáng CẶP GÓC, không tô hai tam giác)
        doc_t(s, 27,
              (None, lambda: toi(s) + trang.lat(giu=[d25, d26]), 0.5),   # lật chủ động: khung AB² = AE·AD không đứng một mình
              (None, lambda: trang.them(dong(r"Xét $\triangle AEB$ và $\triangle ABD$ có:")), 0.7),
              # thầy 2026-12-16: MỖI YẾU TỐ MỘT DÒNG (kèm lý do), không gộp chung một dòng
              ("góc a chung", lambda: toi(s, gA) + trang.them(dong(r"$\widehat{A}$ chung", mau={0: VANG})), 0.6),
              ("góc a e bê", lambda: toi(s, gA, gE) + trang.them(dong(r"$\widehat{AEB} = \widehat{ABD} = 90^\circ$",
                                                                       r" ($BE\perp AD$, $AB\perp BD$)", mau={0: NGOC})), 0.6),
              ("góc a bê đê", lambda: toi(s, gA, gE, gB), 0.4))
        # 28 "Suy ra tam giác a e bê đồng dạng với tam giác a bê đê, nên a e trên a bê bằng a bê trên a đê, hay a bê bình phương bằng a e nhân a đê."
        doc_t(s, 28,
              (None, lambda: trang.them(dong(r"$\Rightarrow \triangle AEB \backsim \triangle ABD$ (g.g)")), 0.7),
              ("a e trên", lambda: toi(s, AE, AB) + trang.them(dong(r"$\Rightarrow \dfrac{AE}{AB} = \dfrac{AB}{AD}$")), 0.7),
              ("a bê trên a đê", lambda: toi(s, AE, AB, AD), 0.3),
              ("hay a bê", lambda: toi(s, (AB, "vang"), AE, AD) + trang.them(
                  dong(r"$\Rightarrow$ ", r"$AB^2$", r"$\;=\;$", r"$AE\cdot AD$", r".", khung=True, mau={1: VANG, 3: DO_})), 0.8),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        pp2 = dong(r"\textbf{Phương pháp:}", r" chứng minh $CD$ và $OA$ \textbf{cùng vuông góc} với $BC$.", nhan=True, khung="ngoc")
        # 29 "Ý thứ hai, để chứng minh xê đê song song với o a, ta chứng minh hai đường thẳng này cùng vuông góc với bê xê."
        doc_t(s, 29,
              (None, lambda: toi(s) + [FadeOut(h["vuong_E"]), FadeOut(BE)] + trang.lat() + trang.them(pp2), 0.9),
              ("xê đê song song", lambda: toi(s, (CD, "ngoc")), 0.35),
              ("o a", lambda: toi(s, (CD, "ngoc"), (OA, "ngoc")), 0.35),
              ("vuông góc với bê xê", lambda: toi(s, (CD, "ngoc"), (OA, "ngoc"), BC), 0.4))
        # 30 "Ta có góc bê xê đê bằng chín mươi độ, góc nội tiếp chắn nửa đường tròn."
        doc_t(s, 30,
              (None, lambda: toi(s) + trang.them(dong(r"Ta có $\widehat{BCD} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn)")), 0.8),
              ("góc bê xê đê", lambda: toi(s, h["gocBCD"], ve=[h["vuong_BCD"]]), 0.5),
              ("nửa đường tròn", lambda: toi(s, h["gocBCD"], BD), 0.4))
        # 31 "Suy ra xê đê vuông góc với bê xê."
        doc_t(s, 31,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow CD\perp BC$")), 0.6),
              ("xê đê", lambda: toi(s, CD), 0.3),
              ("bê xê", lambda: toi(s, CD, BC), 0.3))
        # 32 "Mà o a vuông góc với bê xê, chứng minh ở câu a."
        doc_t(s, 32,
              (None, lambda: toi(s) + trang.them(dong(r"Mà $OA\perp BC$ (câu a)")), 0.6),
              ("o a", lambda: toi(s, OA), 0.3),
              ("bê xê", lambda: toi(s, OA, BC, h["vuong_H"]), 0.3))
        # 33 "Vậy xê đê song song với o a."
        doc_t(s, 33,
              (None, lambda: toi(s) + trang.them(dong(r"Vậy $CD\parallel OA$.", khung=True)), 0.7),
              ("xê đê", lambda: toi(s, (CD, "ngoc")), 0.3),
              ("o a", lambda: toi(s, (CD, "ngoc"), (OA, "ngoc")), 0.3),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        nghi_canh(s)


# ================================================================ CẢNH 4 — Câu c (câu 34–58)
VIS3 = [k for k in VE_CANH1] + ["vuong_H", "vuong_BCD"]          # hình cuối Cảnh 3
VIS4 = VIS3 + ["BE", "EC", "vuong_E"]                              # hình câu c (đủ nét)


def nut_n(*dong_, ly=None, co=24):
    """Nút sơ đồ nhiều dòng (mỗi dòng 1 MathTex, phần đầu = đại lượng cần tìm tô vàng) + dòng lý do nhỏ."""
    ds = VGroup()
    for d in dong_:
        f = MathTex(*d, font_size=co, color=WHITE)
        f[0].set_color(VANG_DE)
        ds.add(f)
    ds.arrange(DOWN, buff=0.08)
    g = VGroup(ds)
    if ly:
        g.add(Tex(r"\textit{" + ly + "}", font_size=co * 0.7, color=WHITE).set_opacity(0.78).next_to(ds, DOWN, buff=0.06))
    return g


def so_do_trang(loai, x0, x1, tren, day, co=30):
    """Sơ đồ MỘT NHÁNH / một trang (thầy 2026-12-16: sơ đồ 2 nhánh chung trang chữ quá nhỏ → tách 2 trang, chữ cỡ 30).
    loai = "chu_vi" | "dien_tich". Bố cục tầng: [(khóa,) | (trái, phải)], mũi tên ĐỨNG từ nút dưới lên nút trên. Trả (n, m, thứ tự)."""
    N = lambda *d, ly=None: nut_n(*d, ly=ly, co=co)
    if loai == "chu_vi":
        n = {"P": N(("P_{BCD}", "= BD + BC + CD")),
             "BC": N(("BC", "= 2BH"), ly=r"$H$ trung điểm $BC$"),
             "CD": N(("CD", "= 2OH"), ly=r"$OH$ là đường trung bình"),
             "BH": N(("BH", "= \\dfrac{OB\\cdot AB}{OA}"), ("OH", "= \\dfrac{OB^2}{OA}"), ly=r"$\triangle OHB \backsim \triangle OBA$"),
             "AB": N(("AB^2", "= OA^2 - OB^2"), ly=r"$\triangle OBA$ vuông tại $B$")}
        tang = [("P",), ("BC", "CD"), ("BH",), ("AB",), ("DK",)]
        noi = [("BC", "P"), ("CD", "P"), ("BH", "BC"), ("BH", "CD"), ("AB", "BH"), ("DK", "AB")]
        dk = r"OA = 3R,\ OB = R"
    else:
        n = {"S": N(("S_{EBCD}", "= S_{BED} + S_{CED}")),
             "SB": N(("S_{BED}", "= \\tfrac12 BE\\cdot ED"), ly=r"$\triangle BED$ vuông tại $E$"),
             "SC": N(("S_{CED}", "= \\tfrac12 CD\\cdot EF"), ly=r"$EF\perp CD$"),
             "BE": N(("BE", "= \\dfrac{AB\\cdot BD}{AD}"), ("ED", "= AD - AE"), ly=r"$\triangle AEB \backsim \triangle ABD$"),
             "EF": N(("EF", "= \\tfrac13 AK"), ("AK", "= CH"), ly=r"Ta-lét; $HCKA$ hình chữ nhật"),
             "AD": N(("AE", "= \\dfrac{AB^2}{AD}"), ("AD^2", "= AB^2 + BD^2"), ly=r"câu b; $\triangle ABD$ vuông")}
        tang = [("S",), ("SB", "SC"), ("BE", "EF"), ("AD",), ("DK",)]
        noi = [("SB", "S"), ("SC", "S"), ("BE", "SB"), ("EF", "SC"), ("AD", "BE"), ("DK", "AD"), ("DK", "EF")]
        dk = r"BD = 2R;\ AB,\ CD,\ CH\ \text{(nhánh chu vi)}"
    d = MathTex(dk, font_size=co * 0.85, color=WHITE)
    n["DK"] = VGroup(d, SurroundingRectangle(d, color=VANG_DE, buff=0.1, stroke_width=1.8, corner_radius=0.05))
    rong = x1 - x0
    nua = (rong - 0.3) / 2
    k = min([1.0] + [nua / n[a].width for t in tang if len(t) == 2 for a in t] + [rong / n[t[0]].width for t in tang if len(t) == 1])
    cao = [max(n[a].height for a in t) for t in tang]
    k = min(k, (tren - day - 0.42 * (len(tang) - 1)) / sum(cao))
    if k < 1:
        for v in n.values():
            v.scale(k)
        cao = [c * k for c in cao]
        print(f"[kiem] sơ đồ {loai} thu {k:.2f}")
    khe = (tren - day - sum(cao)) / (len(tang) - 1)
    xm, xl, xr = (x0 + x1) / 2, x0 + nua / 2, x1 - nua / 2
    y = tren
    for t, c in zip(tang, cao):
        if len(t) == 1:
            n[t[0]].move_to([xm, y - c / 2, 0])
        else:
            n[t[0]].move_to([xl, y - c / 2, 0])
            n[t[1]].move_to([xr, y - c / 2, 0])
        y -= c + khe
    if loai == "dien_tich":
        n["AD"].set_x(xl)                                # cột trái dưới BE/ED: mũi tên DK → EF không cắt chữ
    m = {a + ">" + b: mui(n[a], n[b]) for a, b in noi}
    thu_tu = [a for t in tang for a in t]
    return n, m, thu_tu


class Canh4(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        _, _, YG0, YG1 = vung_giai()
        dich3 = np.array([0.0, YG1 - (Y_TRON_I_TREN + 0.05), 0.0])
        h3 = hinh(P_O + dich3, nhan_cho="b")
        # câu c: không cần (I) → hình dời lên sát trên, thêm chỗ chữ
        bh = R_ * np.sqrt(1 - 1 / K_OA ** 2)
        o4 = np.array([P_O[0], YG1 - 0.45 - bh, 0.0])
        h = hinh(o4, nhan_cho="c")
        y_dau = o4[1] - bh - 0.55
        # thầy 2026-12-16 "phóng to được, nhiều trang cũng được, quan trọng là dễ nhìn": KHÔNG thu nhỏ hình lúc làm sơ đồ nữa —
        # giữ hình to, sơ đồ đặt dưới (đo: trang chu vi cỡ 30, trang diện tích thu 0,93). hs = cùng chỗ, cùng cỡ với h.
        R_S, bh_s, o_s = R_, bh, o4.copy()
        hs = hinh(o_s, R_S, nhan_cho="c")
        y_sd = o_s[1] - bh_s - 0.45
        # ---- trạng thái cuối Cảnh 3
        s.add(*[h3[k] for k in VIS3])
        dau_b = dong(r"\textbf{b)}", r" Chứng minh ", r"$AB^2$", r"$\;=\;$", r"$AE\cdot AD$", r" và $CD\parallel OA$.", nhan=True)
        dau_b.align_to([X0, 0, 0], LEFT).align_to([0, YG1 - 2 * R_I - 0.1 - 0.2, 0], UP)
        gach = gach_duoi(dau_b)
        cu = Trang(gach.get_y() - 0.18, YG0)
        for m in [dong(r"\textbf{Phương pháp:}", r" chứng minh $CD$ và $OA$ \textbf{cùng vuông góc} với $BC$.", nhan=True, khung="ngoc"),
                  dong(r"Ta có $\widehat{BCD} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn)"),
                  dong(r"$\Rightarrow CD\perp BC$"), dong(r"Mà $OA\perp BC$ (câu a)"),
                  dong(r"Vậy $CD\parallel OA$.", khung=True)]:
            cu.them(m)
        s.add(dau_b, gach, *cu.dong)
        # ---- câu c
        dau = dong(r"\textbf{c)}", r" Tính theo $R$ chu vi $\triangle BCD$ và diện tích tứ giác $EBCD$.", nhan=True)
        dau.align_to([X0, 0, 0], LEFT).align_to([0, y_dau, 0], UP)
        gach_c = gach_duoi(dau)
        trang = Trang(gach_c.get_y() - 0.18, YG0)
        tam = []

        def doi(tu, sang_, ds):
            tam.clear()
            a = []
            for k in ds:
                c = tu[k].copy()
                s.remove(tu[k])
                s.add(c)
                tam.append(c)
                a.append(Transform(c, sang_[k]))
            return a

        def chot(sang_, ds):
            s.remove(*tam)
            s.add(*[sang_[k] for k in ds])
            return []

        # ======== (1) VẼ ĐỦ HÌNH
        # 34 "Câu xê. Trước hết, ta vẽ đủ hình, nối e với xê để có tứ giác e bê xê đê."
        doc_t(s, 34,
              (None, lambda: [FadeOut(VGroup(dau_b, *cu.dong), shift=UP * 0.2), Transform(gach, gach_c)]
               + doi(h3, h, VIS3), 1.2),
              (None, lambda: chot(h, VIS3) + [hien(dau)] + toi(s, h["BE"], ve=[h["BE"], h["vuong_E"]]), 0.8),
              ("nối e với xê", lambda: toi(s, h["EC"], ve=[h["EC"]]), 0.6),
              ("tứ giác", lambda: toi(s, (h["tuGiac"], "ngoc")), 0.5),
              (None, lambda: toi(s), 0.3))
        # ======== (1b) THỬ LÀM + HƯỚNG Ý TƯỞNG
        thu = dong(r"\textbf{Thử làm trước khi xem sơ đồ nhé!}", nhan=True)
        thu.align_to([X0, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.25, 0], UP)
        huong = dong(r"\textbf{Hướng làm:}", nhan=True)
        y1 = dong(r"Chu vi: $BD = 2R$; $BC = 2BH$; ", r"$OH$ là đường trung bình", r" $\Rightarrow CD = 2OH$.", mau={1: VANG})
        y2 = dong(r"Diện tích: đường chéo $ED$ chia thành ", r"$\triangle BED$", r" vuông tại $E$ và ", r"$\triangle CED$",
                  r" có đáy $CD$, chiều cao kẻ từ $E$.", mau={1: VANG, 3: NGOC})
        hop = VGroup(huong, y1, y2).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        hop.align_to([X0 + 0.06, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.37, 0], UP)

        def vien(*m):
            return SurroundingRectangle(VGroup(*m), color=NGOC, buff=0.12, stroke_width=2.4, corner_radius=0.06
                                        ).stretch_to_fit_width(hop.width + 0.24).align_to(hop, LEFT).shift(LEFT * 0.12)

        khung_h = vien(huong, y1)
        # 35 "Thử làm trước khi xem sơ đồ nhé."
        doc_t(s, 35,
              (None, lambda: [hien(thu)], 0.8),
              (None, lambda: [Indicate(thu, color=VANG_DE, scale_factor=1.05)], 0.8))
        # 36 "Chu vi tam giác bê xê đê cần ba cạnh. Bê đê bằng hai rờ có ngay, bê xê bằng hai lần bê hát, còn xê đê thì ta nhận ra o hát là đường trung bình của tam giác bê xê đê."
        doc_t(s, 36,
              (None, lambda: [FadeOut(thu, shift=UP * 0.2), Create(khung_h), hien(huong)] + toi(s, (h["tgBCD"], "vang")), 0.8),
              ("bê đê bằng", lambda: toi(s, h["BD"]) + [hien(y1)], 0.6),
              ("bê xê bằng", lambda: toi(s, h["BC"], h["BH"], ve=[h["vach_BH"]]), 0.5),
              ("o hát là", lambda: toi(s, (h["OH"], "vang"), (h["CD"], "vang"), ve=[h["vach_OD"]]), 0.5))
        # 37 "Với tứ giác, đường chéo e đê chia nó thành tam giác bê e đê vuông tại e, và tam giác xê e đê có chung đáy e đê với tam giác xê a đê."
        doc_t(s, 37,
              (None, lambda: toi(s, (h["tuGiac"], "ngoc")) + [hien(y2), khung_h.animate.become(vien(hop)),
                                                              FadeOut(h["vach_BH"]), FadeOut(h["vach_OD"])], 0.8),
              ("đường chéo e đê", lambda: toi(s, h["ED"]), 0.4),
              ("tam giác bê e đê", lambda: toi(s, (h["tgBED"], "vang")), 0.4),
              ("tam giác xê e đê", lambda: toi(s, (h["tgBED"], "vang"), (h["tgCED"], "ngoc")), 0.4),
              ("đáy xê đê", lambda: toi(s, (h["tgCED"], "ngoc"), (h["CD"], "vang")), 0.4))
        # ======== (2) SƠ ĐỒ — MỖI NHÁNH MỘT TRANG (thầy 2026-12-16), hình nhỏ hs, đọc chậm 0.85
        tieu1 = dong(r"\textbf{Sơ đồ phân tích}", r" — chu vi $\triangle BCD$", nhan=True)
        tieu2 = dong(r"\textbf{Sơ đồ phân tích}", r" — diện tích $EBCD$", nhan=True)
        for t in (tieu1, tieu2):
            t.align_to([X0, 0, 0], LEFT).align_to([0, y_sd, 0], UP)
        n1, m1, _ = so_do_trang("chu_vi", X0, X1, tieu1.get_bottom()[1] - 0.25, YG0 + 0.05)
        n2, m2, thu2 = so_do_trang("dien_tich", X0, X1, tieu2.get_bottom()[1] - 0.25, YG0 + 0.05)

        def hn(n, m, *ks, mui_=()):
            return [hien(n[k]) for k in ks] + [GrowArrow(m[x]) for x in mui_]

        # 38 "Nhánh thứ nhất, chu vi bằng bê đê cộng bê xê cộng xê đê."
        doc_t(s, 38,
              (None, lambda: toi(s), 0.2),
              (None, lambda: doi(h, hs, VIS4) + [FadeOut(VGroup(dau, gach, hop, khung_h), shift=UP * 0.2)], 0.9),
              (None, lambda: chot(hs, VIS4) + [hien(tieu1)], 0.5),
              ("chu vi", lambda: toi(s, (hs["tgBCD"], "vang")) + hn(n1, m1, "P"), 0.6))
        # 39 "Bê xê bằng hai lần bê hát, còn xê đê bằng hai lần o hát, đường trung bình của tam giác bê xê đê."
        doc_t(s, 39,
              (None, lambda: toi(s, hs["BC"], hs["BH"]) + hn(n1, m1, "BC", mui_=["BC>P"]), 0.6),
              ("xê đê bằng", lambda: toi(s, hs["CD"], hs["OH"]) + hn(n1, m1, "CD", mui_=["CD>P"]), 0.6))
        # 40 "Bê hát và o hát đều tính được nhờ hai tam giác đồng dạng o hát bê và o bê a, khi biết a bê."
        doc_t(s, 40,
              (None, lambda: toi(s, hs["BH"], hs["OH"]) + hn(n1, m1, "BH", mui_=["BH>BC", "BH>CD"]), 0.6),
              ("đồng dạng o hát bê", lambda: toi(s, (hs["gocO"], "vang"), (hs["gocOHB"], "ngoc"), (hs["gocOBA"], "ngoc")), 0.5),
              ("khi biết a bê", lambda: toi(s, (hs["AB"], "vang")) + hn(n1, m1, "AB", "DK", mui_=["AB>BH", "DK>AB"]), 0.7))
        # 41 "Nhánh thứ hai, diện tích tứ giác bằng diện tích tam giác bê e đê cộng diện tích tam giác xê e đê."
        trang1 = VGroup(tieu1, *n1.values(), *m1.values())
        doc_t(s, 41,
              (None, lambda: toi(s) + [FadeOut(trang1, shift=UP * 0.3)], 0.6),
              (None, lambda: toi(s, (hs["tuGiac"], "ngoc")) + [hien(tieu2)] + hn(n2, m2, "S"), 0.7),
              ("tam giác bê e đê", lambda: toi(s, (hs["tgBED"], "vang")) + hn(n2, m2, "SB", mui_=["SB>S"]), 0.6),
              ("tam giác xê e đê", lambda: toi(s, (hs["tgBED"], "vang"), (hs["tgCED"], "ngoc")) + hn(n2, m2, "SC", mui_=["SC>S"]), 0.6))
        # 42 "Tam giác bê e đê vuông tại e, cần bê e và e đê; hai đoạn này tính nhờ hai tam giác đồng dạng a e bê và a bê đê ở câu bê, khi biết a đê và a e."
        doc_t(s, 42,
              (None, lambda: toi(s, (hs["tgBED"], "vang")), 0.3),
              ("cần bê e", lambda: toi(s, hs["BE"], hs["ED"]) + hn(n2, m2, "BE", mui_=["BE>SB"]), 0.6),
              ("đồng dạng a e bê", lambda: toi(s, (hs["gocA"], "vang"), (hs["gocAEB"], "ngoc"), (hs["gocABD"], "ngoc")), 0.5),
              ("khi biết a đê", lambda: toi(s, hs["AD"], hs["AE"]) + hn(n2, m2, "AD", mui_=["AD>BE"]), 0.6))
        # 43 "Tam giác xê e đê có đáy xê đê, chiều cao e ép bằng một phần ba a ca theo định lí Ta-lét, còn a ca bằng xê hát vì tứ giác hát xê ca a là hình chữ nhật."
        doc_t(s, 43,
              (None, lambda: toi(s, (hs["tgCED"], "ngoc")), 0.3),
              ("đáy xê đê", lambda: toi(s, (hs["tgCED"], "ngoc"), (hs["CD"], "vang")), 0.4),
              ("định lí ta-lét", lambda: toi(s, hs["ED"], hs["AD"]) + hn(n2, m2, "EF", mui_=["EF>SC"]), 0.6),
              ("bằng xê hát", lambda: toi(s, (hs["HC"], "vang")), 0.4),
              ("hình chữ nhật", lambda: toi(s, (hs["HC"], "vang"), (hs["CD"], "ngoc"), (hs["OA"], "ngoc"))
               + hn(n2, m2, "DK", mui_=["DK>AD", "DK>EF"]), 0.6))
        # 44 "Nhìn vào sơ đồ, đi từ trên xuống giúp ta tìm ra hướng giải, còn đi từ dưới lên là cách ta trình bày."
        len2 = ["DK>AD", "DK>EF", "AD>BE", "EF>SC", "BE>SB", "SB>S", "SC>S"]
        doc_t(s, 44,
              (None, lambda: toi(s), 0.3),
              ("từ trên xuống", lambda: [LaggedStart(*[Indicate(n2[k][0], color=VANG_DE, scale_factor=1.05)
                                                        for k in thu2], lag_ratio=0.15)], 1.6),
              ("từ dưới lên", lambda: [LaggedStart(*[ShowPassingFlash(
                  m2[x].copy().set_color(VANG_DE).set_stroke(width=5), time_width=0.6) for x in len2], lag_ratio=0.18)], 1.8))
        n, mt = n2, m2                                   # phần sau (câu 45: dọn sơ đồ) dùng tên cũ
        tieu = tieu2
        # ======== (3) GIẢI từ dưới lên
        O, A, B, C, H, D, E = (h[k] for k in "OABCHDE")
        AB, OB, OA, BC, BD, AD, CD, BE, AE, ED, BH, HC, OH = (h[k] for k in
                                                           ["AB", "OB", "OA", "BC", "BD", "AD", "CD", "BE", "AE", "ED", "BH", "HC", "OH"])
        tB, tABD, tBED, tCED, tCAD = ((h["tgB"], "vang"), (h["tgABD"], "vang"), (h["tgBED"], "vang"),
                                      (h["tgCED"], "ngoc"), (h["tgCAD"], "ngoc"))
        sd = VGroup(tieu, *n.values(), *mt.values())
        d54 = dong(r"$S_{BED} = \tfrac12 BE\cdot ED = \dfrac{2\sqrt2R^2}{3}$")
        d59 = dong(r"$S_{CED} = \tfrac12 CD\cdot EF = \dfrac{2\sqrt2R^2}{27}$")
        d_AD = dong(r"$\Rightarrow AD = 2\sqrt3R$")
        d_ED = dong(r"$\Rightarrow ED = AD - AE = \dfrac{2\sqrt3R}{3}$")
        # 45 "Bây giờ ta trình bày từ dưới lên. Xét tam giác o bê a vuông tại bê, a bê bình phương bằng o a bình phương trừ o bê bình phương, bằng tám rờ bình phương, nên a bê bằng hai rờ căn hai."
        doc_t(s, 45,
              (None, lambda: toi(s), 0.2),
              (None, lambda: doi(hs, h, VIS4) + [FadeOut(sd, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)], 1.0),
              (None, lambda: chot(h, VIS4), 0.05),
              ("xét", lambda: trang.them(dong(r"$AB^2 = OA^2 - OB^2 = 8R^2 \Rightarrow AB = 2\sqrt2R$")), 0.8),
              ("tam giác o bê a", lambda: toi(s, tB), 0.4),
              ("a bê bình", lambda: toi(s, tB, AB), 0.3),
              ("o a bình", lambda: toi(s, tB, AB, OA), 0.3),
              ("o bê bình", lambda: toi(s, tB, AB, OA, OB), 0.3),
              ("nên a bê", lambda: toi(s, (AB, "vang")), 0.3))
        d_OH = dong(r"$\Rightarrow OH = \dfrac{OB^2}{OA} = \dfrac R3$")
        d_BH = dong(r"$BH = \dfrac{OB\cdot AB}{OA} = \dfrac{2\sqrt2R}{3}$")
        gO, gH, gB2 = (h["gocO"], "vang"), (h["gocOHB"], "ngoc"), (h["gocOBA"], "ngoc")
        # 46 "Xét tam giác o hát bê và tam giác o bê a có góc o chung, góc o hát bê bằng góc o bê a bằng chín mươi độ, nên hai tam giác đồng dạng."
        doc_t(s, 46,
              # thầy 2026-12-16: liệt kê đủ — Xét … có: / góc chung / góc vuông (mỗi yếu tố một dòng) ⇒ đồng dạng
              (None, lambda: toi(s) + trang.them(dong(r"Xét $\triangle OHB$ và $\triangle OBA$ có:")), 0.7),
              ("góc o chung", lambda: toi(s, gO) + trang.them(dong(r"$\widehat{O}$ chung", mau={0: VANG})), 0.6),
              ("góc o hát bê", lambda: toi(s, gO, gH) + trang.them(dong(r"$\widehat{OHB} = \widehat{OBA} = 90^\circ$",
                                                                         r" ($OA\perp BC$, $AB\perp OB$)", mau={0: NGOC})), 0.6),
              ("góc o bê a", lambda: toi(s, gO, gH, gB2), 0.4),
              ("đồng dạng", lambda: trang.them(dong(r"$\Rightarrow \triangle OHB \backsim \triangle OBA$ (g.g)")), 0.6))
        # 47 "Suy ra o hát trên o bê bằng bê hát trên a bê bằng o bê trên o a, nên o hát bằng rờ trên ba, và bê hát bằng hai rờ căn hai trên ba."
        doc_t(s, 47,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow \dfrac{OH}{OB} = \dfrac{BH}{AB} = \dfrac{OB}{OA}$")), 0.7),
              ("o hát trên", lambda: toi(s, OH, OB), 0.3),
              ("bê hát trên", lambda: toi(s, OH, OB, BH, AB), 0.3),
              ("o bê trên o a", lambda: toi(s, OB, OA), 0.3),
              ("nên o hát", lambda: toi(s, (OH, "vang")) + trang.them(d_OH), 0.6),
              ("bê hát bằng", lambda: toi(s, (BH, "vang")) + trang.them(d_BH), 0.6))
        # 48 "Hát là trung điểm của bê xê, nên bê xê bằng hai lần bê hát, bằng bốn rờ căn hai trên ba."
        doc_t(s, 48,
              (None, lambda: toi(s) + trang.lat(giu=[d_OH, d_BH]), 0.5),   # lật chủ động: khung chu vi không đứng một mình
              (None, lambda: trang.them(dong(r"$BC = 2BH = \dfrac{4\sqrt2R}{3}$")), 0.7),
              ("trung điểm", lambda: toi(s, BH, HC, H, ve=[h["vach_BH"]]), 0.45),
              ("bê xê bằng", lambda: toi(s, (BC, "vang")), 0.3))
        # 49 "O hát là đường trung bình của tam giác bê xê đê, nên xê đê bằng hai lần o hát, bằng hai rờ trên ba."
        doc_t(s, 49,
              (None, lambda: toi(s) + trang.them(dong(r"$CD = 2OH = \dfrac{2R}{3}$ (đường trung bình)")), 0.7),
              ("đường trung bình", lambda: toi(s, OH, (h["tgBCD"], "ngoc"), ve=[h["vach_OD"]]), 0.45),
              ("xê đê bằng", lambda: toi(s, (CD, "vang")), 0.3))
        # 50 "Vậy chu vi tam giác bê xê đê bằng hai rờ cộng bốn rờ căn hai trên ba cộng hai rờ trên ba, bằng tám cộng bốn căn hai, tất cả nhân rờ, trên ba."
        doc_t(s, 50,
              (None, lambda: toi(s, (h["tgBCD"], "vang")) + trang.them(
                  dong(r"Vậy $P_{BCD} = 2R + \dfrac{4\sqrt2R}{3} + \dfrac{2R}{3} = \dfrac{(8+4\sqrt2)R}{3}$.", khung=True)), 0.8),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.4))
        # 51 "Xét tam giác a bê đê vuông tại bê, a đê bình phương bằng a bê bình phương cộng bê đê bình phương, bằng mười hai rờ bình phương, nên a đê bằng hai rờ căn ba."
        doc_t(s, 51,
              (None, lambda: trang.lat() + trang.them(dong(r"$AD^2 = AB^2 + BD^2 = 12R^2$")), 0.8),
              ("tam giác a bê đê", lambda: toi(s, tABD), 0.4),
              ("a đê bình", lambda: toi(s, tABD, AD), 0.3),
              ("a bê bình", lambda: toi(s, tABD, AD, AB), 0.3),
              ("bê đê bình", lambda: toi(s, tABD, AD, AB, BD), 0.3),
              ("nên a đê", lambda: toi(s, (AD, "vang")) + trang.them(d_AD), 0.5))
        # 52 "Theo câu bê, a e bằng a bê bình phương chia a đê, bằng bốn rờ căn ba trên ba, suy ra e đê bằng a đê trừ a e, bằng hai rờ căn ba trên ba."
        doc_t(s, 52,
              (None, lambda: toi(s) + trang.them(dong(r"$AE = \dfrac{AB^2}{AD} = \dfrac{4\sqrt3R}{3}$")), 0.8),
              ("a e bằng", lambda: toi(s, (AE, "vang")), 0.3),
              ("e đê bằng", lambda: toi(s, (ED, "vang")) + trang.them(d_ED), 0.5))
        # 53 "Từ tam giác a e bê đồng dạng với tam giác a bê đê ở câu bê, ta có bê e trên bê đê bằng a bê trên a đê, nên bê e bằng hai rờ căn sáu trên ba."
        doc_t(s, 53,
              (None, lambda: toi(s) + trang.them(dong(r"$\triangle AEB \backsim \triangle ABD \Rightarrow \dfrac{BE}{BD} = \dfrac{AB}{AD}$")), 0.7),
              ("đồng dạng", lambda: toi(s, (h["gocA"], "vang"), (h["gocAEB"], "ngoc"), (h["gocABD"], "ngoc")), 0.4),
              ("bê e trên", lambda: toi(s, BE, BD), 0.3),
              ("a bê trên", lambda: toi(s, BE, BD, AB, AD), 0.3),
              ("nên bê e", lambda: toi(s, (BE, "vang")) + trang.them(dong(r"$\Rightarrow BE = \dfrac{AB\cdot BD}{AD} = \dfrac{2\sqrt6R}{3}$")), 0.6))
        # 54 "Diện tích tam giác bê e đê bằng một phần hai bê e nhân e đê, bằng hai rờ bình phương căn hai trên ba."
        doc_t(s, 54,
              (None, lambda: toi(s, tBED) + trang.them(d54), 0.7),
              ("bê e nhân", lambda: toi(s, tBED, BE, ED), 0.35))
        # ---- 55–59: kẻ hai đường cao NGAY TRÊN HÌNH BAN ĐẦU (thầy 2026-12-16: không phóng to)
        h5 = h
        MO = ["(O)", "AB", "AC", "OB", "OC", "BD", "BE", "EC", "B", "vuong_B", "vuong_C", "vuong_H", "vuong_BCD", "vuong_E"]

        def lam_mo():                               # nét không dùng mờ đi (giữ nguyên hình, chỉ bớt rối)
            for k in MO:
                h[k].save_state()
            return [h[k].animate.fade(0.75) for k in MO]
        THEM5 = ["CK", "EF", "AK", "F", "K", "vuong_F", "vuong_K", "vuong_AHC", "vuong_HCK"]
        EF5, AK5, CK5, HC5, CD5, ED5, AD5 = (h5[k] for k in ["EF", "AK", "CK", "HC", "CD", "ED", "AD"])
        tCED5, tDAK5, hcn5 = (h5["tgCED"], "ngoc"), (h5["tgDAK"], "vang"), (h5["hcn"], "ngoc")
        # 55 "Kẻ e ép và a ca cùng vuông góc với đường thẳng xê đê, ép và ca thuộc xê đê."
        doc_t(s, 55,
              (None, lambda: toi(s), 0.3),          # tắt sáng TRƯỚC khi đổi hình (tat chạy cùng doi sẽ vẽ lại chấm hình cũ)
              (None, lambda: trang.lat(giu=[d_AD, d_ED]) + [FadeOut(h["vach_BH"]), FadeOut(h["vach_OD"])] + lam_mo(), 0.8),
              (None, lambda: trang.them(dong(r"Kẻ $EF\perp CD$, $AK\perp CD$ ($F, K\in CD$)")), 0.7),
              ("kẻ e ép", lambda: toi(s, EF5, ve=[CK5, EF5, h5["vuong_F"]], ra=[h5["F"]]), 0.8),
              ("và a ca", lambda: toi(s, EF5, AK5, ve=[AK5, h5["vuong_K"]], ra=[h5["K"]]), 0.7),
              ("đường thẳng xê đê", lambda: toi(s, EF5, AK5, (CD5, "vang"), (CK5, "vang")), 0.4))
        # 56 "Tứ giác hát xê ca a có ba góc vuông nên là hình chữ nhật, suy ra a ca bằng xê hát, bằng hai rờ căn hai trên ba."
        doc_t(s, 56,
              (None, lambda: toi(s) + trang.them(dong(r"$HCKA$ là hình chữ nhật $\Rightarrow AK = CH = \dfrac{2\sqrt2R}{3}$")), 0.7),
              ("tứ giác hát", lambda: toi(s, hcn5), 0.4),
              ("ba góc vuông", lambda: toi(s, hcn5, ve=[h5["vuong_AHC"], h5["vuong_HCK"]]), 0.6),
              ("a ca bằng", lambda: toi(s, (AK5, "vang"), (HC5, "vang")), 0.4))
        # 57 "E ép song song với a ca vì cùng vuông góc với xê đê. Theo định lí Ta-lét trong tam giác đê a ca, e ép trên a ca bằng đê e trên đê a, bằng một phần ba."
        doc_t(s, 57,
              (None, lambda: toi(s) + trang.them(dong(r"$EF\parallel AK \Rightarrow \dfrac{EF}{AK} = \dfrac{DE}{DA} = \dfrac13$ (Ta-lét)")), 0.8),
              ("song song", lambda: toi(s, (EF5, "ngoc"), (AK5, "ngoc")), 0.4),
              ("tam giác đê a ca", lambda: toi(s, tDAK5), 0.4),
              ("e ép trên", lambda: toi(s, (EF5, "ngoc"), (AK5, "ngoc")), 0.3),
              ("đê e trên", lambda: toi(s, (EF5, "ngoc"), (AK5, "ngoc"), (ED5, "vang"), (AD5, "vang")), 0.4))
        # 58 "Suy ra e ép bằng một phần ba a ca, bằng hai rờ căn hai trên chín."
        doc_t(s, 58,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow EF = \dfrac13 AK = \dfrac{2\sqrt2R}{9}$")), 0.7),
              ("e ép bằng", lambda: toi(s, (EF5, "vang")), 0.35))
        # 59 "Diện tích tam giác xê e đê bằng một phần hai xê đê nhân e ép, bằng hai rờ bình phương căn hai trên hai mươi bảy."
        doc_t(s, 59,
              (None, lambda: toi(s, tCED5) + trang.them(d59), 0.7),
              ("xê đê nhân", lambda: toi(s, tCED5, CD5, EF5), 0.35))
        # 60 "Vậy diện tích tứ giác e bê xê đê bằng hai mươi rờ bình phương căn hai trên hai mươi bảy."  (hình về cỡ thường)
        doc_t(s, 60,
              (None, lambda: toi(s), 0.3),
              (None, lambda: [FadeOut(h[k]) for k in THEM5] + [Restore(h[k]) for k in MO], 0.8),
              (None, lambda: trang.lat(), 0.5),          # khung S_EBCD kèm hai diện tích thành phần (S_BED ở trang trước → ghi lại)
              (None, lambda: trang.them(d54.copy()) + trang.them(d59.copy()), 0.6),
              (None, lambda: toi(s, (h["tuGiac"], "vang")) + trang.them(
                  dong(r"Vậy $S_{EBCD} = S_{BED} + S_{CED} = \dfrac{20\sqrt2R^2}{27}$.", khung=True)), 0.8),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)
