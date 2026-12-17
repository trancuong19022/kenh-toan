r"""L9-B16-007 — bản DỌC khung TikTok (như L9-B16-003…006). Đề: M ngoài (O; R), tiếp tuyến MA, MB, H = MO ∩ AB; đường kính AC,
CM cắt (O) tại E; MA² = MH·MO = ME·MC, ∠MHE = ∠MCO; tiếp tuyến tại C cắt MB tại I, MA = R√3 → diện tích AC–CI–IB–cung BA.
Mục lục (câu đọc → am-thanh\loi-doc.txt; kịch bản: kich-ban.md — NHÁP, Claude tự dựng theo lời thầy 2026-12-17):
  Canh1  đề + vẽ hình (OM = 2,5R)                                                         01–04
  Canh2  câu a (trung trực → MO ⊥ AB; trung tuyến ứng cạnh huyền → 4 điểm)                05–14
  Canh3  câu b (△MHA ∽ △MAO, △MEA ∽ △MAC g.g; △MHE ∽ △MCO c.g.c)                         15–25
  Canh4  câu c (hình trượt về OM = 2R → thử làm → hướng làm → sơ đồ 2 trang → giải)       26–43
Hàm dùng chung cho L9-B16-008…011: khoi_de, gach_duoi, dau_cau, pp, nut, khung_dk, so_do_chuoi, giao, chan.
Lệnh (trong thư mục này, R = ..\..\..\..\..\render.ps1):  R l9_b16_007_tiktok.py -ql -canh 1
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
from l9_b16_001_tiktok import doc_t, toi, dong, Trang, mui, VANG_DE, X0, X1, Y0, Y1, A_VUONG

import l9_b16_001_tiktok as _b1
from khung_tiktok import RONG_TT, CAO_TT
cau_hinh_ngang(__file__)                         # LoiDoc → am-thanh của BÀI NÀY
config.frame_size = (1080, 1920) if _b1._cao_px >= 1080 else (270, 480)
config.frame_width, config.frame_height = RONG_TT, CAO_TT
_b1._MOC = None
MathTex.set_default(tex_template=tex_template)          # chữ Việt trong \text{} của công thức sơ đồ

VANG, NGOC, DO_ = QUANG_MAU["vang"], QUANG_MAU["ngoc"], MAU_SANG
S3 = np.sqrt(3)
_, _, YG0, YG1 = vung_giai()


# ================================================================ HÀM DÙNG CHUNG (008–011 import từ đây)
def giao(P, d, Q, e):
    """Giao của đường thẳng P + s·d và Q + t·e (mặt phẳng z = 0)."""
    m = np.array([[d[0], -e[0]], [d[1], -e[1]]])
    s, _ = np.linalg.solve(m, (np.asarray(Q) - np.asarray(P))[:2])
    return np.asarray(P, dtype=float) + s * np.asarray(d, dtype=float)


def chan(P, A, B):
    """Chân đường vuông góc hạ từ P xuống đường thẳng AB."""
    A, B, P = (np.asarray(x, dtype=float) for x in (A, B, P))
    u = (B - A) / np.linalg.norm(B - A)
    return A + ((P - A) @ u) * u


def giao_tron(M, V, O, r):
    """Giao điểm thứ hai của đường thẳng đi qua M, hướng tới điểm V (V nằm trên (O; r)) với (O; r)."""
    v, w = V - M, M - O
    return M + (w @ w - r * r) / (v @ v) * v


def _khoi_de(co, de_phan, cac_cau):
    em = f"{(X1 - X0) / (co / 28 * 0.2906):.1f}em"
    mp = "minipage}{" + em

    def cau(nhan, nd):
        nd = [nd] if isinstance(nd, str) else nd
        t = Tex(r"\raggedright\textbf{" + nhan + "}", " " + nd[0], *nd[1:], font_size=co, arg_separator="",
                tex_environment=mp, color=WHITE)
        t[0].set_color_by_gradient(*DAI6)
        return t

    de = Tex(r"\raggedright\textbf{Đề bài.}", *de_phan, font_size=co, arg_separator="", tex_environment=mp, color=WHITE)
    de[0].set_color(VANG_DE)
    g = VGroup(de, *[cau(n, nd) for n, nd in cac_cau])
    g.arrange(DOWN, buff=0.2, aligned_edge=LEFT).align_to([X0, 0, 0], LEFT).align_to([0, Y1, 0], UP)
    return g


def khoi_de(de_phan, cac_cau, y_duoi):
    """Đề (de_phan: các phần chữ sau "Đề bài.", mỗi phần hiện riêng) + các câu [(nhãn, nội dung)]; cỡ chữ lớn nhất vừa
    từ Y1 xuống y_duoi."""
    for co in range(42, 17, -1):
        g = _khoi_de(co, de_phan, cac_cau)
        if g.get_bottom()[1] >= y_duoi and g.get_right()[0] <= X1 + 0.02:
            print(f"[kiem] cỡ chữ đề = {co}")
            return g
    print("[kiem] chữ đề không vừa cả ở cỡ 18")
    return g


def gach_duoi(m):
    return Line([X0, 0, 0], [X1, 0, 0], stroke_width=1.6, color=WHITE, stroke_opacity=0.5).next_to(
        m, DOWN, buff=0.06).align_to([X0, 0, 0], LEFT)


def dau_cau(y_dau, *phan):
    d = dong(*phan, nhan=True)
    d.align_to([X0, 0, 0], LEFT).align_to([0, y_dau, 0], UP)
    return d


def pp(nd):
    return dong(r"\textbf{Phương pháp:}", nd, nhan=True, khung="ngoc")


def dung_trang(cu_dong, tren):
    t = Trang(tren, YG0)
    for m in cu_dong:
        t.them(m)
    return t


def nut(*d, ly=None, co=30):
    """Nút sơ đồ: mỗi d = (vế trái VÀNG, phần còn lại…) một dòng công thức; ly = dòng lý do nhỏ (Tex)."""
    ds = VGroup()
    for x in d:
        f = MathTex(*x, font_size=co, color=WHITE)
        f[0].set_color(VANG_DE)
        ds.add(f)
    ds.arrange(DOWN, buff=0.08)
    g = VGroup(ds)
    if ly:
        g.add(Tex(r"\textit{" + ly + "}", font_size=co * 0.72, color=WHITE).set_opacity(0.8).next_to(ds, DOWN, buff=0.06))
    return g


def khung_dk(tex, co=27):
    d = MathTex(tex, font_size=co, color=WHITE)
    return VGroup(d, SurroundingRectangle(d, color=VANG_DE, buff=0.1, stroke_width=1.8, corner_radius=0.05))


def so_do_chuoi(nodes, tren, day, khe_max=0.7):
    """Xếp các nút từ trên xuống (nút cuối = khung dữ kiện) giữa tren/day, thu nhỏ nếu cần;
    trả danh sách mũi tên mt[i]: hướng LÊN từ nút i+1 tới nút i."""
    rong = X1 - X0 - 0.1
    cao = [n.height for n in nodes]
    k = min([1.0] + [rong / n.width for n in nodes] + [(tren - day - 0.3 * (len(nodes) - 1)) / sum(cao)])
    if k < 1:
        for n in nodes:
            n.scale(k)
        cao = [c * k for c in cao]
        print(f"[kiem] sơ đồ thu {k:.2f}")
    khe = min(khe_max, (tren - day - sum(cao)) / max(1, len(nodes) - 1))
    y = tren
    for n, c in zip(nodes, cao):
        n.move_to([(X0 + X1) / 2, y - c / 2, 0])
        y -= c + khe
    return [mui(nodes[i + 1], nodes[i]) for i in range(len(nodes) - 1)]


def tieu_so_do(y, *phan):
    t = dong(*phan, nhan=True)
    t.align_to([X0, 0, 0], LEFT).align_to([0, y, 0], UP)
    return t


# ================================================================ HÌNH (O trái, M phải, OM nằm ngang; A trên, B dưới)
R_ = 1.4
K_AB, K_C = 2.5, 2.0              # OM/R: câu a, b vẽ 2,5 (K không rơi lên (O)); câu c đúng số đo OM = 2R
TEN = "OMABHCKEIN"


def diem(pO, k=K_AB, r=R_):
    pO = np.asarray(pO, dtype=float)
    hx, hy = r / k, r * np.sqrt(1 - 1 / k ** 2)
    pM = pO + RIGHT * k * r
    pA, pB = pO + np.array([hx, hy, 0.0]), pO + np.array([hx, -hy, 0.0])
    pH = pO + RIGHT * hx
    pC = 2 * pO - pA
    pK = (pO + pM) / 2
    pE = giao_tron(pM, pC, pO, r)
    oc = pC - pO
    pI = giao(pC, np.array([-oc[1], oc[0], 0.0]), pM, pB - pM)
    pN = chan(pI, pM, pA)
    return dict(O=pO, M=pM, A=pA, B=pB, H=pH, C=pC, K=pK, E=pE, I=pI, N=pN)


_e25, _e2 = diem(ORIGIN, K_AB), diem(ORIGIN, K_C)
DUOI = max(R_, -_e25["I"][1], -_e2["I"][1])                    # hình xuống thấp nhất dưới O
O_X = X0 + 0.35 + R_
P_O = np.array([O_X, Y0 + 0.45 + DUOI, 0.0])                    # Cảnh 1: hình sát đáy vùng nội dung
P_O2 = np.array([O_X, YG1 - 0.4 - K_AB * R_ / 2, 0.0])           # Cảnh 2–4: đường tròn (K) sát trên
Y_DAU = P_O2[1] - DUOI - 0.5                                    # mép trên đề mục câu


def hinh(pO=P_O, k=K_AB, r=R_, giai="ab"):
    P = diem(pO, k, r)
    h = {}
    for t in TEN:
        h[t] = Diem(t, P[t], UP)
    O, M, A, B, H, C, K, E, I, N = (h[t] for t in TEN)
    h["(O)"] = duong_tron(O, r)
    h["(K)"] = DashedVMobject(duong_tron(K, k * r / 2), num_dashes=90).set_z_index(h["(O)"].z_index)
    for t in ["MA", "MB", "MO", "AB", "OA", "OB", "AC", "MC", "AE", "HE", "CI", "BI", "IN", "AK", "OK", "KM", "BK",
              "OC", "MH", "ME", "AN", "NM", "OI", "MI"]:
        h[t] = doan(h[t[0]], h[t[1]])
    h["vuong_A"] = goc_vuong(A, M, O, a=A_VUONG)
    h["vuong_B"] = goc_vuong(B, M, O, a=A_VUONG)
    h["vuong_H"] = goc_vuong(H, M, A, a=A_VUONG)
    h["vuong_E"] = goc_vuong(E, A, M, a=A_VUONG)
    h["vuong_C"] = goc_vuong(C, O, I, a=A_VUONG)
    h["vuong_N"] = goc_vuong(N, M, I, a=A_VUONG)
    h["vach_OAOB"] = VGroup(vach_bang(P["O"], P["A"], OUT, 1), vach_bang(P["O"], P["B"], OUT, 1))
    h["vach_MAMB"] = VGroup(vach_bang(P["M"], P["A"], OUT, 2), vach_bang(P["M"], P["B"], OUT, 2))
    h["vach_K"] = VGroup(vach_bang(P["O"], P["K"], OUT, 3), vach_bang(P["K"], P["M"], OUT, 3))
    h["vach_IBIC"] = VGroup(vach_bang(P["I"], P["B"], OUT, 2), vach_bang(P["I"], P["C"], OUT, 2))
    # góc
    h["gM1"] = GocSang(A, M, O, r=0.55)
    h["gMHA"] = GocSang(M, H, A)
    h["gMAO"] = GocSang(M, A, O)
    h["gM2"] = GocSang(A, M, C, r=0.6)
    h["gMEA"] = GocSang(M, E, A)
    h["gMAC"] = GocSang(M, A, C)
    h["gM3"] = GocSang(O, M, C, r=0.8)
    h["gMHE"] = GocSang(M, H, E, r=0.3)
    h["gMCO"] = GocSang(M, C, O, r=0.3)
    h["gAEC"] = GocSang(A, E, C)
    h["gAOM"] = GocSang(A, O, M, r=0.4)
    h["gAOB"] = GocSang(A, O, B, r=0.32)
    # tam giác / tứ giác
    h["tgOAM"] = HinhSang(O, A, M, canh=[h["OA"], h["MA"], h["MO"]], to=0.42)
    h["tgOBM"] = HinhSang(O, B, M, canh=[h["OB"], h["MB"], h["MO"]], to=0.42)
    h["tgOAK"] = HinhSang(O, A, K, canh=[h["OA"], h["AK"], h["OK"]], to=0.42)
    h["tgMNI"] = HinhSang(M, N, I, canh=[h["NM"], h["IN"], h["MI"]], to=0.35)
    h["tgOCI"] = HinhSang(O, C, I, canh=[h["OC"], h["CI"], h["OI"]], to=0.42)
    h["tgOBI"] = HinhSang(O, B, I, canh=[h["OB"], h["BI"], h["OI"]], to=0.42)
    h["tgACIN"] = HinhSang(A, C, I, N, canh=[h["AC"], h["CI"], h["IN"], h["AN"]], to=0.3)
    # miền cần tính (câu c): quạt AOB (cung nhỏ) + tứ giác OCIB
    gA = np.arctan2(*(P["A"] - P["O"])[1::-1])
    gB = np.arctan2(*(P["B"] - P["O"])[1::-1])
    cung = Arc(radius=r, start_angle=gB, angle=gA - gB, arc_center=P["O"])
    vung = VMobject(stroke_width=0, fill_color=NGOC, fill_opacity=0.4)
    vung.start_new_path(P["A"])
    for q in ("C", "I", "B"):
        vung.add_line_to(P[q])
    vung.append_points(cung.points)
    h["vung"] = vung.set_z_index(-2)
    h["quat"] = Sector(radius=r, start_angle=gB, angle=gA - gB, arc_center=P["O"], stroke_width=0,
                       fill_color=VANG, fill_opacity=0.38).set_z_index(-2)
    h["tugiac"] = Polygon(P["O"], P["C"], P["I"], P["B"], stroke_width=0, fill_color=NGOC,
                          fill_opacity=0.38).set_z_index(-2)
    h["cungAB"] = cung.copy().set_stroke(TRANG, NET2).set_z_index(h["MA"].z_index)
    # nhãn điểm: né MỌI nét có thể hiện ở giai đoạn đó
    if giai == "ab":
        net_ = ["(O)", "(K)", "MA", "MB", "MO", "AB", "AC", "MC", "AE", "HE", "CI", "BI", "AK", "BK", "vuong_A",
                "vuong_B", "vuong_H", "vuong_E", "vuong_C", "vach_OAOB", "vach_MAMB", "vach_K"]
        ds = "OMABHCKEI"
    else:
        net_ = ["(O)", "MA", "MB", "MO", "AC", "OB", "CI", "BI", "IN", "AK", "OI", "vuong_A", "vuong_C", "vuong_N",
                "vach_K", "vach_IBIC"]
        ds = "OMABCKIN"
    h["_net_nhan"] = [h[x] for x in net_]
    h["_diem_nhan"] = [h[t] for t in ds]
    h["_bao_cao_nhan"] = dat_nhan_toi_uu(h["_diem_nhan"], h["_net_nhan"], khe=0.1)
    return h


Y_HINH_TREN = P_O[1] + R_ + 0.4
VE1 = ["(O)", "O", "M", "MA", "OA", "vuong_A", "A", "MB", "OB", "vuong_B", "B", "MO", "AB", "H"]
CAU_B = ["AC", "C", "MC", "E", "HE"]
CAU_C = ["CI", "BI", "vuong_C", "I"]
VE1_DU = VE1 + CAU_B + CAU_C


def khoi_chu():
    return khoi_de(
        [r" Từ điểm $M$ ở ngoài đường tròn tâm $O$, bán kính $R$ kẻ hai tiếp tuyến $MA$, $MB$ ($A$, $B$ là các tiếp điểm).",
         r" Gọi $H$ là giao điểm của $MO$ và $AB$."],
        [("a)", r"Chứng minh $MO$ vuông góc với $AB$ và bốn điểm $M, A, O, B$ cùng thuộc một đường tròn."),
         ("b)", r"Vẽ đường kính $AC$ của $(O)$; $CM$ cắt $(O)$ tại $E$ ($E$ khác $C$). Chứng minh:"
                r" $MA^2 = MH\cdot MO = ME\cdot MC$ và $\widehat{MHE} = \widehat{MCO}$."),
         ("c)", r"Qua $C$ vẽ tiếp tuyến với $(O)$ cắt $MB$ tại $I$. Giả sử $MA = R\sqrt3$, tính diện tích giới hạn bởi"
                r" đường kính $AC$, đoạn $CI$, đoạn $IB$ và cung nhỏ $BA$ theo $R$.")],
        Y_HINH_TREN + 0.3)


DAU_A = (r"\textbf{a)}", r" Chứng minh $MO\perp AB$ và $M, A, O, B$ cùng thuộc một đường tròn.")
DAU_B = (r"\textbf{b)}", r" Chứng minh $MA^2 = MH\cdot MO = ME\cdot MC$ và $\widehat{MHE} = \widehat{MCO}$.")
DAU_C = (r"\textbf{c)}", r" $MA = R\sqrt3$. Tính diện tích giới hạn bởi $AC$, $CI$, $IB$ và cung nhỏ $BA$.")


def dong_a2():
    return [dong(r"Gọi $K$ là trung điểm của $OM$."),
            dong(r"$\triangle OAM$ vuông tại $A$ (tiếp tuyến), $AK$ là trung tuyến ứng với cạnh huyền"),
            dong(r"$\Rightarrow AK = KO = KM$ \hfill (1)"),
            dong(r"Tương tự, $\triangle OBM$ vuông tại $B$ $\Rightarrow BK = KO = KM$ \hfill (2)"),
            dong(r"Từ (1), (2) $\Rightarrow KA = KB = KO = KM$"),
            dong(r"Vậy $M, A, O, B$ cùng thuộc đường tròn tâm $K$, bán kính $\dfrac12 OM$.", khung=True)]


def dong_b2():
    return [dong(r"Xét $\triangle MHE$ và $\triangle MCO$ có:"),
            dong(r"$\widehat{M}$ chung", mau={0: VANG}),
            dong(r"$\dfrac{MH}{MC} = \dfrac{ME}{MO}$ (chứng minh trên)"),
            dong(r"$\Rightarrow \triangle MHE \backsim \triangle MCO$ (c.g.c)"),
            dong(r"Vậy $\widehat{MHE} = \widehat{MCO}$.", khung=True)]


# ================================================================ CẢNH 1 — Đề + vẽ hình (01–04)
class Canh1(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        de, ca, cb, cc = khoi_chu()
        h = hinh()
        O, M, A, B, H, C, K, E, I, N = (h[t] for t in TEN)
        tron, MA, MB, MO, AB, OA, OB, AC, MC, HE, CI, BI = (h[k] for k in
                                                           ["(O)", "MA", "MB", "MO", "AB", "OA", "OB", "AC", "MC", "HE", "CI", "BI"])
        # 01 "Đề bài như sau. Từ điểm mờ ở ngoài đường tròn tâm o, bán kính rờ, kẻ hai tiếp tuyến mờ a, mờ bê, với a và bê là các tiếp điểm. Gọi hát là giao điểm của mờ o và a bê."
        doc_t(s, 1,
              (None, [hien(VGroup(de[0], de[1]))], 1.0),
              ("điểm mờ", lambda: toi(s, M, ra=[M]), 0.4),
              ("tâm o", lambda: toi(s, O, ra=[O]), 0.4),
              ("bán kính rờ", lambda: toi(s, tron, ve=[tron]), 0.9),
              ("tiếp tuyến mờ a", lambda: toi(s, MA, ve=[MA], ra=[A]), 0.6),
              ("mờ bê", lambda: toi(s, MB, ve=[MB], ra=[B]), 0.6),
              ("tiếp điểm", lambda: toi(s, OA, OB, ve=[OA, OB, h["vuong_A"], h["vuong_B"]]), 0.7),
              ("gọi hát", lambda: [hien(de[2])] + toi(s, MO, AB, ve=[MO, AB]), 0.8),
              ("mờ o và a bê", lambda: toi(s, H, ra=[H]), 0.4),
              (None, lambda: toi(s), 0.3))
        # 02 "Câu a, chứng minh mờ o vuông góc với a bê, và bốn điểm mờ, a, o, bê cùng thuộc một đường tròn."
        doc_t(s, 2,
              (None, [hien(ca)], 0.8),
              ("mờ o vuông góc", lambda: toi(s, (MO, "vang"), AB), 0.4),
              ("bốn điểm", lambda: toi(s, M, A, O, B), 0.5),
              (None, lambda: toi(s), 0.3))
        # 03 "Câu bê, vẽ đường kính a xê của đường tròn o, xê mờ cắt đường tròn o tại e. Chứng minh mờ a bình phương bằng mờ hát nhân mờ o, bằng mờ e nhân mờ xê, và góc mờ hát e bằng góc mờ xê o."
        doc_t(s, 3,
              (None, [hien(cb)], 0.8),
              ("đường kính a xê", lambda: toi(s, AC, ve=[AC], ra=[C]), 0.6),
              ("xê mờ cắt", lambda: toi(s, MC, ve=[MC]), 0.6),
              ("tại e", lambda: toi(s, E, ra=[E]), 0.4),
              ("mờ a bình phương", lambda: toi(s, (MA, "vang")), 0.35),
              ("mờ hát nhân mờ o", lambda: toi(s, (MA, "vang"), (MO, "ngoc")), 0.35),
              ("mờ e nhân mờ xê", lambda: toi(s, (MA, "vang"), (MO, "ngoc"), MC), 0.35),
              ("góc mờ hát e", lambda: toi(s, (h["gMHE"], "vang"), ve=[HE]), 0.6),
              ("góc mờ xê o", lambda: toi(s, (h["gMHE"], "vang"), (h["gMCO"], "vang")), 0.4),
              (None, lambda: toi(s), 0.3))
        # 04 "Câu xê, qua xê vẽ tiếp tuyến với đường tròn o, cắt mờ bê tại i. Giả sử mờ a bằng rờ căn ba, tính diện tích phần hình giới hạn bởi đường kính a xê, đoạn xê i, đoạn i bê và cung nhỏ bê a."
        doc_t(s, 4,
              (None, [hien(cc)], 0.8),
              ("qua xê vẽ", lambda: toi(s, CI, ve=[CI, h["vuong_C"]]), 0.6),
              ("cắt mờ bê", lambda: toi(s, CI, BI, ve=[BI]), 0.5),
              ("tại i", lambda: toi(s, I, ra=[I]), 0.4),
              ("mờ a bằng rờ căn ba", lambda: toi(s, (MA, "vang")), 0.35),
              ("phần hình", lambda: toi(s) + [FadeIn(h["vung"])], 0.6),
              ("đường kính a xê", lambda: toi(s, (AC, "vang")), 0.3),
              ("đoạn xê i", lambda: toi(s, (AC, "vang"), (CI, "vang")), 0.3),
              ("đoạn i bê", lambda: toi(s, (AC, "vang"), (CI, "vang"), (BI, "vang")), 0.3),
              ("cung nhỏ bê a", lambda: toi(s, (AC, "vang"), (CI, "vang"), (BI, "vang"), (h["cungAB"], "vang")), 0.4),
              (None, lambda: toi(s) + [FadeOut(h["vung"])], 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 2 — Câu a (05–14)
class Canh2(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        chu1 = khoi_chu()
        h1 = hinh()
        s.add(chu1, *[h1[k] for k in VE1_DU])
        h = hinh(P_O2)
        DICH = P_O2 - P_O
        O, M, A, B, H, C, K = (h[t] for t in "OMABHCK")
        MA, MB, MO, AB, OA, OB, AK, BK, OK, KM = (h[k] for k in ["MA", "MB", "MO", "AB", "OA", "OB", "AK", "BK", "OK", "KM"])
        dau = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau)
        trang = Trang(gach.get_y() - 0.18, YG0)
        a2 = dong_a2()

        def doi_canh():
            return [FadeOut(chu1, shift=UP * 0.3), *[FadeOut(h1[k]) for k in CAU_B + CAU_C],
                    *[h1[k].animate.shift(DICH) for k in VE1], ten_xuong_day(khung)]

        def thay_hinh():
            s.remove(*[h1[k] for k in VE1_DU])
            s.add(*[h[k] for k in VE1])
            return [hien(dau), Create(gach)]

        tA, tB = (h["tgOAM"], "vang"), (h["tgOBM"], "ngoc")
        # 05 "Câu a. Ý thứ nhất, để chứng minh mờ o vuông góc với a bê, ta chứng minh mờ o là đường trung trực của a bê."
        doc_t(s, 5,
              (None, doi_canh, 1.0),
              (None, thay_hinh, 0.7),
              ("mờ o vuông góc", lambda: toi(s, MO, AB), 0.4),
              ("đường trung trực", lambda: toi(s, (MO, "vang"), AB) + trang.them(
                  pp(r" chứng minh $MO$ là \textbf{đường trung trực} của $AB$.")), 0.8),
              (None, lambda: toi(s), 0.3))
        # 06 "Ta có o a bằng o bê, cùng bằng bán kính."
        doc_t(s, 6,
              (None, lambda: trang.them(dong(r"Ta có: $OA = OB$ (cùng bằng bán kính)")), 0.7),
              ("o a bằng", lambda: toi(s, OA), 0.35),
              ("o bê", lambda: toi(s, OA, OB, ve=[h["vach_OAOB"]]), 0.4))
        # 07 "Mờ a bằng mờ bê, tính chất hai tiếp tuyến cắt nhau."
        doc_t(s, 7,
              (None, lambda: trang.them(dong(r"$MA = MB$ (tính chất hai tiếp tuyến cắt nhau)")), 0.7),
              ("mờ a bằng", lambda: toi(s, OA, OB, (MA, "vang")), 0.35),
              ("mờ bê", lambda: toi(s, OA, OB, (MA, "vang"), (MB, "vang"), ve=[h["vach_MAMB"]]), 0.4))
        # 08 "Suy ra mờ o là đường trung trực của a bê, nên mờ o vuông góc với a bê tại hát."
        doc_t(s, 8,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow MO$ là đường trung trực của $AB$")), 0.7),
              ("mờ o là", lambda: toi(s, (MO, "vang")), 0.35),
              ("nên mờ o", lambda: toi(s, (MO, "vang"), AB, ve=[h["vuong_H"]]) + trang.them(
                  dong(r"$\Rightarrow MO\perp AB$ tại $H$.", khung=True)), 0.8),
              (None, lambda: toi(s), 0.4))
        # 09 "Ý thứ hai, ta tạo hai tam giác vuông có chung cạnh huyền. Đó là tam giác o a mờ và tam giác o bê mờ, với cạnh huyền chung là o mờ."
        pp2 = pp(r" tạo hai tam giác vuông chung cạnh huyền $\Rightarrow$ tâm là \textbf{trung điểm cạnh huyền}.")
        doc_t(s, 9,
              (None, lambda: [FadeOut(h["vach_OAOB"]), FadeOut(h["vach_MAMB"])] + trang.lat() + trang.them(pp2), 0.9),
              ("tam giác o a mờ", lambda: toi(s, tA) + trang.them(dong(
                  "Đó là ", r"$\triangle OAM$", " và ", r"$\triangle OBM$", r", cạnh huyền chung $OM$.", mau={1: VANG, 3: NGOC})), 0.6),
              ("tam giác o bê mờ", lambda: toi(s, tA, tB), 0.5),
              ("chung là o mờ", lambda: toi(s, (MO, "vang")), 0.4),
              (None, lambda: toi(s), 0.3))
        # 10 "Gọi ca là trung điểm của o mờ."
        doc_t(s, 10,
              (None, lambda: trang.lat() + trang.them(a2[0]), 0.8),
              ("ca là", lambda: toi(s, K, ra=[K]), 0.4),
              ("trung điểm", lambda: toi(s, K, OK, KM, ve=[h["vach_K"]]), 0.5))
        # 11 "Tam giác o a mờ vuông tại a, vì mờ a là tiếp tuyến, nên a ca là đường trung tuyến ứng với cạnh huyền, a ca bằng ca o bằng ca mờ."
        doc_t(s, 11,
              (None, lambda: toi(s, tA) + trang.them(a2[1]), 0.8),
              ("a ca là", lambda: toi(s, tA, (AK, "vang"), ve=[AK]), 0.6),
              ("a ca bằng", lambda: toi(s, AK) + trang.them(a2[2]), 0.6),
              ("ca o bằng", lambda: toi(s, AK, OK), 0.3),
              ("ca mờ", lambda: toi(s, AK, OK, KM), 0.3))
        # 12 "Tương tự, tam giác o bê mờ vuông tại bê, nên bê ca bằng ca o bằng ca mờ."
        doc_t(s, 12,
              (None, lambda: toi(s, tB) + trang.them(a2[3]), 0.8),
              ("bê ca bằng", lambda: toi(s, BK, ve=[BK]), 0.5),
              ("ca o bằng", lambda: toi(s, BK, OK), 0.3),
              ("ca mờ", lambda: toi(s, BK, OK, KM), 0.3))
        # 13 "Suy ra ca a bằng ca bê bằng ca o bằng ca mờ."
        doc_t(s, 13,
              (None, lambda: toi(s) + trang.them(a2[4]), 0.7),
              ("ca a bằng", lambda: toi(s, AK), 0.3),
              ("ca bê bằng", lambda: toi(s, AK, BK), 0.3),
              ("ca o bằng", lambda: toi(s, AK, BK, OK), 0.3),
              ("ca mờ", lambda: toi(s, AK, BK, OK, KM), 0.3))
        # 14 "Vậy bốn điểm mờ, a, o, bê cùng thuộc đường tròn tâm ca, bán kính một phần hai o mờ."
        doc_t(s, 14,
              (None, lambda: toi(s) + trang.them(a2[5]), 0.8),
              ("mờ", lambda: toi(s, M), 0.25),
              ("a", lambda: toi(s, M, A), 0.25),
              ("o", lambda: toi(s, M, A, O), 0.25),
              ("bê", lambda: toi(s, M, A, O, B), 0.25),
              ("đường tròn tâm ca", lambda: toi(s, K, h["(K)"], ve=[h["(K)"]]), 1.0),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 3 — Câu b (15–25)
VIS_A = VE1 + ["vuong_H", "(K)", "AK", "BK", "K", "vach_K"]


class Canh3(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2)
        O, M, A, B, H, C, K, E = (h[t] for t in "OMABHCKE")
        MA, MO, MH, ME, MC, AC, AE, HE, OC = (h[k] for k in ["MA", "MO", "MH", "ME", "MC", "AC", "AE", "HE", "OC"])
        s.add(*[h[k] for k in VIS_A])
        dau_a = dau_cau(Y_DAU, *DAU_A)
        gach = gach_duoi(dau_a)
        cu = dung_trang(dong_a2(), gach.get_y() - 0.18)
        s.add(dau_a, gach, *cu.dong)
        dau = dau_cau(Y_DAU, *DAU_B)
        gach_b = gach_duoi(dau)
        trang = Trang(gach_b.get_y() - 0.18, YG0)
        b2 = dong_b2()
        g1, gH, gA1 = (h["gM1"], "vang"), (h["gMHA"], "ngoc"), (h["gMAO"], "ngoc")
        g2, gE, gA2 = (h["gM2"], "vang"), (h["gMEA"], "ngoc"), (h["gMAC"], "ngoc")
        g3 = (h["gM3"], "vang")

        def mo_cau_b():
            return [FadeOut(VGroup(dau_a, *cu.dong), shift=UP * 0.2), Transform(gach, gach_b),
                    *[FadeOut(h[k]) for k in ["(K)", "AK", "BK", "K", "vach_K"]]]

        # 15 "Câu bê. Ý thứ nhất, để chứng minh các đẳng thức tích, ta chứng minh các cặp tam giác đồng dạng."
        doc_t(s, 15,
              (None, mo_cau_b, 0.8),
              (None, lambda: [hien(dau)] + toi(s, AC, ve=[AC], ra=[C]), 0.8),
              (None, lambda: toi(s, MC, ve=[MC], ra=[E]), 0.7),
              ("đồng dạng", lambda: toi(s) + trang.them(pp(r" chứng minh các cặp \textbf{tam giác đồng dạng}.")), 0.8))
        # 16 "Xét tam giác mờ hát a và tam giác mờ a o, có góc mờ chung, và góc mờ hát a bằng góc mờ a o bằng chín mươi độ."
        doc_t(s, 16,
              (None, lambda: trang.them(dong(r"Xét $\triangle MHA$ và $\triangle MAO$ có:")), 0.7),
              ("góc mờ chung", lambda: toi(s, g1) + trang.them(dong(r"$\widehat{M}$ chung", mau={0: VANG})), 0.6),
              ("góc mờ hát a", lambda: toi(s, g1, gH) + trang.them(dong(
                  r"$\widehat{MHA} = \widehat{MAO} = 90^\circ$", r" ($MO\perp AB$, $MA\perp OA$)", mau={0: NGOC})), 0.6),
              ("góc mờ a o", lambda: toi(s, g1, gH, gA1), 0.4))
        d1 = dong(r"$\Rightarrow \dfrac{MH}{MA} = \dfrac{MA}{MO} \Rightarrow MA^2 = MH\cdot MO$ \hfill (1)")
        # 17 "Suy ra tam giác mờ hát a đồng dạng với tam giác mờ a o, nên mờ hát trên mờ a bằng mờ a trên mờ o, hay mờ a bình phương bằng mờ hát nhân mờ o."
        doc_t(s, 17,
              (None, lambda: trang.them(dong(r"$\Rightarrow \triangle MHA \backsim \triangle MAO$ (g.g)")), 0.7),
              ("nên mờ hát trên", lambda: toi(s, MH, MA) + trang.them(d1), 0.7),
              ("mờ a trên mờ o", lambda: toi(s, MA, MO), 0.3),
              ("hay mờ a", lambda: toi(s, (MA, "vang")), 0.3),
              ("mờ hát nhân mờ o", lambda: toi(s, (MA, "vang"), (MO, "ngoc")), 0.3),
              (None, lambda: toi(s), 0.3))
        # 18 "Tiếp theo, góc a e xê bằng chín mươi độ, vì là góc nội tiếp chắn nửa đường tròn, nên a e vuông góc với mờ xê."
        doc_t(s, 18,
              (None, lambda: trang.lat(giu=[d1]) + trang.them(dong(
                  r"$\widehat{AEC} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) $\Rightarrow AE\perp MC$")), 0.8),
              ("góc a e xê", lambda: toi(s, (h["gAEC"], "vang"), ve=[AE]), 0.6),
              ("nửa đường tròn", lambda: toi(s, (h["gAEC"], "vang"), AC), 0.4),
              ("a e vuông góc", lambda: toi(s, AE, MC, ve=[h["vuong_E"]]), 0.5))
        # 19 "Xét tam giác mờ e a và tam giác mờ a xê, có góc mờ chung, và góc mờ e a bằng góc mờ a xê bằng chín mươi độ."
        doc_t(s, 19,
              (None, lambda: toi(s) + trang.them(dong(r"Xét $\triangle MEA$ và $\triangle MAC$ có:")), 0.7),
              ("góc mờ chung", lambda: toi(s, g2) + trang.them(dong(r"$\widehat{M}$ chung", mau={0: VANG})), 0.6),
              ("góc mờ e a", lambda: toi(s, g2, gE) + trang.them(dong(
                  r"$\widehat{MEA} = \widehat{MAC} = 90^\circ$", r" ($AE\perp MC$, $MA\perp AC$)", mau={0: NGOC})), 0.6),
              ("góc mờ a xê", lambda: toi(s, g2, gE, gA2), 0.4))
        d2 = dong(r"$\Rightarrow \dfrac{ME}{MA} = \dfrac{MA}{MC} \Rightarrow MA^2 = ME\cdot MC$ \hfill (2)")
        # 20 "Suy ra tam giác mờ e a đồng dạng với tam giác mờ a xê, nên mờ e trên mờ a bằng mờ a trên mờ xê, hay mờ a bình phương bằng mờ e nhân mờ xê."
        doc_t(s, 20,
              (None, lambda: trang.them(dong(r"$\Rightarrow \triangle MEA \backsim \triangle MAC$ (g.g)")), 0.7),
              ("nên mờ e trên", lambda: toi(s, ME, MA) + trang.them(d2), 0.7),
              ("mờ a trên mờ xê", lambda: toi(s, MA, MC), 0.3),
              ("hay mờ a", lambda: toi(s, (MA, "vang")), 0.3),
              ("mờ e nhân mờ xê", lambda: toi(s, (MA, "vang"), (MC, "ngoc")), 0.3),
              (None, lambda: toi(s), 0.3))
        kq1 = dong(r"Từ (1), (2): $MA^2 = MH\cdot MO = ME\cdot MC$.", khung=True)
        # 21 "Từ hai kết quả trên, mờ a bình phương bằng mờ hát nhân mờ o, bằng mờ e nhân mờ xê."
        doc_t(s, 21,
              (None, lambda: trang.them(kq1), 0.8),
              ("mờ a bình phương", lambda: toi(s, (MA, "vang")), 0.3),
              ("mờ hát nhân mờ o", lambda: toi(s, (MA, "vang"), (MO, "ngoc")), 0.3),
              ("mờ e nhân mờ xê", lambda: toi(s, (MA, "vang"), (MO, "ngoc"), MC), 0.3),
              (None, lambda: toi(s), 0.4))
        # 22 "Ý thứ hai, từ mờ hát nhân mờ o bằng mờ e nhân mờ xê, suy ra mờ hát trên mờ xê bằng mờ e trên mờ o."
        doc_t(s, 22,
              (None, lambda: [FadeOut(AE), FadeOut(h["vuong_E"])] + trang.lat(giu=[kq1]) + trang.them(dong(
                  r"$MH\cdot MO = ME\cdot MC \Rightarrow \dfrac{MH}{MC} = \dfrac{ME}{MO}$")), 0.8),
              ("mờ hát trên mờ xê", lambda: toi(s, (MH, "vang"), (MC, "vang")), 0.35),
              ("mờ e trên mờ o", lambda: toi(s, (MH, "vang"), (MC, "vang"), (ME, "ngoc"), (MO, "ngoc")), 0.35),
              (None, lambda: toi(s), 0.3))
        # 23 "Xét tam giác mờ hát e và tam giác mờ xê o, có góc mờ chung, và mờ hát trên mờ xê bằng mờ e trên mờ o."
        doc_t(s, 23,
              (None, lambda: toi(s, HE, ve=[HE]) + trang.lat() + trang.them(b2[0]), 0.7),
              ("góc mờ chung", lambda: toi(s, g3) + trang.them(b2[1]), 0.6),
              ("mờ hát trên mờ xê", lambda: toi(s, g3, (MH, "vang"), (MC, "vang")) + trang.them(b2[2]), 0.6),
              ("mờ e trên mờ o", lambda: toi(s, g3, (MH, "vang"), (MC, "vang"), (ME, "ngoc"), (MO, "ngoc")), 0.35))
        # 24 "Suy ra tam giác mờ hát e đồng dạng với tam giác mờ xê o, theo trường hợp cạnh, góc, cạnh."
        doc_t(s, 24,
              (None, lambda: toi(s, g3) + trang.them(b2[3]), 0.7))
        # 25 "Vậy góc mờ hát e bằng góc mờ xê o."
        doc_t(s, 25,
              (None, lambda: toi(s, (h["gMHE"], "vang")) + trang.them(b2[4]), 0.8),
              ("góc mờ xê o", lambda: toi(s, (h["gMHE"], "vang"), (h["gMCO"], "vang")), 0.4),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        nghi_canh(s)


# ================================================================ CẢNH 4 — Câu c (26–43)
VIS_B = VE1 + ["vuong_H", "AC", "C", "MC", "E", "HE"]
GIU_C = ["(O)", "O", "M", "A", "B", "C", "MA", "MB", "MO", "OA", "OB", "AC", "vuong_A", "vuong_B"]


class Canh4(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h1 = hinh(P_O2)
        s.add(*[h1[k] for k in VIS_B])
        h = hinh(P_O2, K_C, giai="c")
        O, M, A, B, C, K, I, N = (h[t] for t in "OMABCKIN")
        MA, MB, MO, OA, OB, AC, CI, BI, IN, AK, OK, OI, OC, MI, NM, AN = (h[k] for k in
            ["MA", "MB", "MO", "OA", "OB", "AC", "CI", "BI", "IN", "AK", "OK", "OI", "OC", "MI", "NM", "AN"])
        vung, quat, tugiac = h["vung"], h["quat"], h["tugiac"]
        dau_b = dau_cau(Y_DAU, *DAU_B)
        gach = gach_duoi(dau_b)
        cu = dung_trang(dong_b2(), gach.get_y() - 0.18)
        s.add(dau_b, gach, *cu.dong)
        dau = dau_cau(Y_DAU, *DAU_C)
        gach_c = gach_duoi(dau)
        trang = Trang(gach_c.get_y() - 0.18, YG0)
        gAOB, gAOM = (h["gAOB"], "vang"), (h["gAOM"], "vang")
        tOAK, tOAM, tMNI = (h["tgOAK"], "vang"), (h["tgOAM"], "vang"), (h["tgMNI"], "ngoc")
        tOCI, tOBI = (h["tgOCI"], "vang"), (h["tgOBI"], "ngoc")

        def mo_cau_c():
            return [FadeOut(VGroup(dau_b, *cu.dong), shift=UP * 0.2), Transform(gach, gach_c),
                    *[FadeOut(h1[k]) for k in ["MC", "E", "HE", "AB", "H", "vuong_H"]]]

        def truot():
            return [Transform(h1[k], h[k]) for k in GIU_C]

        def ve_tt():
            s.remove(*[h1[k] for k in GIU_C])
            s.add(*[h[k] for k in GIU_C])
            return toi(s, CI, ve=[CI, h["vuong_C"]])

        # 26 "Câu xê. Với mờ a bằng rờ căn ba, ta vẽ lại hình cho đúng số đo. Qua xê vẽ tiếp tuyến, cắt mờ bê tại i, rồi tô phần hình cần tính."
        doc_t(s, 26,
              (None, mo_cau_c, 0.9),
              (None, lambda: [hien(dau)], 0.8),
              ("vẽ lại hình", truot, 1.4),
              ("qua xê vẽ", ve_tt, 0.6),
              ("cắt mờ bê", lambda: toi(s, CI, BI, ve=[BI], ra=[I]), 0.6),
              ("tô phần hình", lambda: toi(s) + [FadeIn(vung)], 0.7))
        thu = dong(r"\textbf{Thử làm trước khi xem sơ đồ nhé!}", nhan=True)
        thu.align_to([X0, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.25, 0], UP)
        huong = dong(r"\textbf{Hướng làm:}", nhan=True)
        y1 = dong(r"$S$ = ", r"quạt $AOB$", r" + ", r"tứ giác $OCIB$", r"; cần $\widehat{AOB}$ và $CI$.",
                  mau={1: VANG, 3: NGOC})
        y2 = dong(r"Gọi $K$ là trung điểm $OM$; kẻ $IN\perp MA$.")
        hop = VGroup(huong, y1, y2).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        hop.align_to([X0 + 0.06, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.37, 0], UP)
        khung_h = SurroundingRectangle(hop, color=NGOC, buff=0.12, stroke_width=2.4, corner_radius=0.06)
        # 27 "Thử làm trước khi xem sơ đồ nhé."
        doc_t(s, 27,
              (None, lambda: [hien(thu)], 0.8),
              (None, lambda: [Indicate(thu, color=VANG_DE, scale_factor=1.05)], 0.8))
        # 28 "Phần hình gồm hình quạt o a bê và tứ giác o xê i bê. Hình quạt cần số đo góc a o bê, còn tứ giác cần độ dài xê i. Ta gọi ca là trung điểm của o mờ, và kẻ i nờ vuông góc với mờ a."
        doc_t(s, 28,
              (None, lambda: [FadeOut(thu, shift=UP * 0.2), Create(khung_h), hien(huong)], 0.7),
              ("hình quạt", lambda: [FadeOut(vung), FadeIn(quat), hien(y1)], 0.6),
              ("tứ giác o xê i bê", lambda: [FadeOut(quat), FadeIn(tugiac)], 0.5),
              ("góc a o bê", lambda: [FadeOut(tugiac)] + toi(s, gAOB), 0.4),
              ("độ dài xê i", lambda: toi(s, (CI, "vang")), 0.35),
              ("gọi ca", lambda: [hien(y2)] + toi(s, K, ra=[K], ve=[h["vach_K"]]), 0.6),
              ("kẻ i nờ", lambda: toi(s, IN, ve=[IN, h["vuong_N"]], ra=[N]), 0.7),
              (None, lambda: toi(s) + [FadeIn(vung)], 0.4))
        # ======== SƠ ĐỒ trang 1 — nhánh hình quạt (đọc chậm 0.85)
        t1 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ}", r" — nhánh 1: hình quạt $AOB$")
        n1 = [nut((r"S", r"= S_{\text{quạt } AOB} + S_{OCIB}")),
              nut((r"S_{\text{quạt } AOB}", r"= \dfrac{\pi R^2\cdot n^\circ}{360}"), ly=r"$n^\circ = \widehat{AOB}$"),
              nut((r"\widehat{AOB}", r"= 2\,\widehat{AOM}"), ly=r"$MO$ là tia phân giác của $\widehat{AOB}$"),
              nut((r"\widehat{AOM}", r"= 60^\circ"), ly=r"$\triangle OAK$ đều ($AK = OK = OA = R$)"),
              khung_dk(r"OM = 2R\ \text{(Pi-ta-go, } MA = R\sqrt3)")]
        m1 = so_do_chuoi(n1, t1.get_bottom()[1] - 0.25, YG0 + 0.05)
        # ======== SƠ ĐỒ trang 2 — nhánh tứ giác
        t2 = tieu_so_do(Y_DAU, r"\textbf{Sơ đồ}", r" — nhánh 2: tứ giác $OCIB$")
        n2 = [nut((r"S_{OCIB}", r"= 2S_{OCI} = OC\cdot CI"), ly=r"$\triangle OCI = \triangle OBI$ (cạnh huyền $OI$ chung, $OC = OB$)"),
              nut((r"MI^2", r"= MN^2 + IN^2"), ly=r"Pi-ta-go trong $\triangle MNI$, đặt $CI = x$"),
              nut((r"MI = R\sqrt3 + x", r",\ \ MN = R\sqrt3 - x"), ly=r"$IB = IC = x$ (hai tiếp tuyến), $AN = CI$"),
              nut((r"IN", r"= AC = 2R"), ly=r"$ACIN$ là hình chữ nhật (ba góc vuông)"),
              khung_dk(r"MA = MB = R\sqrt3\ \text{(đề)},\ \ AC = 2R")]
        m2 = so_do_chuoi(n2, t2.get_bottom()[1] - 0.25, YG0 + 0.05)

        def hn(ns, ms, *ks, mui_=()):
            return [hien(ns[k]) for k in ks] + [GrowArrow(ms[x]) for x in mui_]

        # 29 "Diện tích cần tìm bằng diện tích hình quạt o a bê cộng diện tích tứ giác o xê i bê."
        doc_t(s, 29,
              (None, lambda: toi(s) + [FadeOut(VGroup(dau, gach, hop, khung_h), shift=UP * 0.2)], 0.8),
              (None, lambda: [hien(t1)] + hn(n1, m1, 0), 0.7),
              ("hình quạt o a bê", lambda: [FadeOut(vung), FadeIn(quat)], 0.4),
              ("tứ giác o xê i bê", lambda: [FadeIn(tugiac)], 0.4),
              (None, lambda: [FadeOut(quat), FadeOut(tugiac), FadeIn(vung)], 0.4))
        # 30 "Nhánh thứ nhất, hình quạt cần góc a o bê, bằng hai lần góc a o mờ. Góc a o mờ bằng sáu mươi độ vì tam giác o a ca đều, mà điều này cần o mờ bằng hai rờ."
        doc_t(s, 30,
              ("góc a o bê", lambda: toi(s, gAOB) + hn(n1, m1, 1, mui_=[0]), 0.6),
              ("hai lần góc a o mờ", lambda: toi(s, gAOM) + hn(n1, m1, 2, mui_=[1]), 0.6),
              ("sáu mươi độ", lambda: toi(s, tOAK, ve=[AK]) + hn(n1, m1, 3, mui_=[2]), 0.6),
              ("o mờ bằng hai rờ", lambda: toi(s, (MO, "vang")) + hn(n1, m1, 4, mui_=[3]), 0.6),
              (None, lambda: toi(s), 0.3))
        sd1 = VGroup(t1, *n1, *m1)
        # 31 "Nhánh thứ hai, tứ giác o xê i bê gồm hai tam giác vuông bằng nhau, nên diện tích bằng o xê nhân xê i."
        doc_t(s, 31,
              (None, lambda: [FadeOut(sd1, shift=UP * 0.2), FadeOut(vung), FadeIn(tugiac)], 0.7),
              (None, lambda: [hien(t2)] + hn(n2, m2, 0), 0.7),
              ("hai tam giác vuông", lambda: [FadeOut(tugiac)] + toi(s, tOCI, tOBI, ve=[OI]), 0.6),
              ("o xê nhân xê i", lambda: toi(s, OC, (CI, "vang")), 0.4))
        # 32 "Xê i tính bằng định lí Pi-ta-go trong tam giác mờ nờ i. Muốn vậy cần mờ i và mờ nờ, nhờ hai tiếp tuyến cắt nhau tại i, và cần i nờ, nhờ hình chữ nhật a xê i nờ."
        doc_t(s, 32,
              ("pi-ta-go", lambda: toi(s, tMNI) + hn(n2, m2, 1, mui_=[0]), 0.6),
              ("cần mờ i", lambda: toi(s, (MI, "vang"), (NM, "ngoc")), 0.4),
              ("hai tiếp tuyến", lambda: toi(s, (BI, "vang"), (CI, "vang"), ve=[h["vach_IBIC"]]) + hn(n2, m2, 2, mui_=[1]), 0.6),
              ("cần i nờ", lambda: toi(s, (IN, "vang")), 0.4),
              ("hình chữ nhật", lambda: toi(s, (h["tgACIN"], "ngoc")) + hn(n2, m2, 3, 4, mui_=[2, 3]), 0.7),
              (None, lambda: toi(s), 0.3))
        len_ = [3, 2, 1, 0]
        # 33 "Nhìn vào sơ đồ, đi từ trên xuống giúp ta tìm ra hướng giải, còn đi từ dưới lên là cách ta trình bày."
        doc_t(s, 33,
              ("từ trên xuống", lambda: [LaggedStart(*[Indicate(n[0], color=VANG_DE, scale_factor=1.05)
                                                        for n in n2[:-1]], lag_ratio=0.2)], 1.4),
              ("từ dưới lên", lambda: [LaggedStart(*[ShowPassingFlash(
                  m2[x].copy().set_color(VANG_DE).set_stroke(width=5), time_width=0.6) for x in len_], lag_ratio=0.25)], 1.5))
        sd2 = VGroup(t2, *n2, *m2)
        # ======== GIẢI
        d_quat = dong(r"$S_{\text{quạt } AOB} = \dfrac{\pi R^2\cdot 120}{360} = \dfrac{\pi R^2}{3}$")
        d_x = dong(r"$\Leftrightarrow x = \dfrac{R\sqrt3}{3}$, tức $CI = \dfrac{R\sqrt3}{3}$")
        # 34 "Bây giờ ta trình bày từ dưới lên. Tam giác o a mờ vuông tại a, nên o mờ bình phương bằng o a bình phương cộng a mờ bình phương, bằng bốn rờ bình phương, o mờ bằng hai rờ."
        doc_t(s, 34,
              (None, lambda: [FadeOut(sd2, shift=DOWN * 0.2), FadeOut(h["vach_IBIC"]),
                              FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)], 0.9),
              ("tam giác o a mờ", lambda: toi(s, tOAM) + trang.them(dong(
                  r"$\triangle OAM$ vuông tại $A$: $OM^2 = OA^2 + AM^2 = 4R^2 \Rightarrow OM = 2R$")), 0.7),
              ("o mờ bằng hai rờ", lambda: toi(s, (MO, "vang")), 0.35))
        # 35 "Ca là trung điểm của cạnh huyền o mờ, nên a ca bằng o ca bằng rờ, bằng o a. Tam giác o a ca đều, nên góc a o mờ bằng sáu mươi độ."
        doc_t(s, 35,
              (None, lambda: toi(s, (AK, "vang")) + trang.them(dong(
                  r"$AK = OK = \tfrac12 OM = R = OA \Rightarrow \triangle OAK$ đều")), 0.7),
              ("o ca bằng", lambda: toi(s, (AK, "vang"), (OK, "vang")), 0.3),
              ("bằng o a", lambda: toi(s, (AK, "vang"), (OK, "vang"), (OA, "vang")), 0.3),
              ("tam giác o a ca đều", lambda: toi(s, tOAK), 0.4),
              ("góc a o mờ", lambda: toi(s, gAOM) + trang.them(dong(r"$\Rightarrow \widehat{AOM} = 60^\circ$")), 0.6))
        # 36 "Mờ o là tia phân giác của góc a o bê, nên góc a o bê bằng một trăm hai mươi độ."
        doc_t(s, 36,
              (None, lambda: toi(s, (MO, "vang")) + trang.them(dong(
                  r"$MO$ là tia phân giác của $\widehat{AOB}$ $\Rightarrow \widehat{AOB} = 120^\circ$")), 0.7),
              ("góc a o bê", lambda: toi(s, gAOB), 0.4))
        # 37 "Diện tích hình quạt o a bê bằng pi rờ bình phương nhân một trăm hai mươi, chia ba trăm sáu mươi, bằng pi rờ bình phương trên ba."
        doc_t(s, 37,
              (None, lambda: toi(s) + [FadeOut(vung), FadeIn(quat)] + trang.them(d_quat), 0.8),
              (None, lambda: [], 0.6))
        # 38 "Tiếp theo, tứ giác a xê i nờ có ba góc vuông nên là hình chữ nhật, suy ra i nờ bằng a xê bằng hai rờ, và a nờ bằng xê i."
        doc_t(s, 38,
              (None, lambda: [FadeOut(quat)] + toi(s, (h["tgACIN"], "ngoc")) + trang.lat(giu=[d_quat]) + trang.them(dong(
                  r"$ACIN$ có ba góc vuông $\Rightarrow$ hình chữ nhật $\Rightarrow IN = AC = 2R$, $AN = CI$")), 0.8),
              ("i nờ bằng a xê", lambda: toi(s, (IN, "vang"), (AC, "vang")), 0.4),
              ("a nờ bằng xê i", lambda: toi(s, (AN, "ngoc"), (CI, "ngoc")), 0.4))
        # 39 "Đặt xê i bằng ích. Ta có i bê bằng i xê bằng ích, tính chất hai tiếp tuyến cắt nhau. Nên mờ i bằng mờ bê cộng bê i, bằng rờ căn ba cộng ích, còn mờ nờ bằng rờ căn ba trừ ích."
        doc_t(s, 39,
              (None, lambda: toi(s, (CI, "vang")) + trang.them(dong(
                  r"Đặt $CI = x$; $IB = IC = x$ (tính chất hai tiếp tuyến cắt nhau)")), 0.7),
              ("i bê bằng i xê", lambda: toi(s, (BI, "vang"), (CI, "vang"), ve=[h["vach_IBIC"]]), 0.5),
              ("nên mờ i", lambda: toi(s, (MI, "vang")) + trang.them(dong(
                  r"$MI = MB + BI = R\sqrt3 + x$, $MN = MA - AN = R\sqrt3 - x$")), 0.7),
              ("mờ nờ bằng", lambda: toi(s, (MI, "vang"), (NM, "ngoc")), 0.35))
        # 40 "Theo định lí Pi-ta-go trong tam giác mờ nờ i vuông tại nờ, rờ căn ba cộng ích, tất cả bình phương, bằng rờ căn ba trừ ích, tất cả bình phương, cộng bốn rờ bình phương."
        doc_t(s, 40,
              (None, lambda: toi(s, tMNI) + trang.them(dong(
                  r"$\triangle MNI$ vuông tại $N$: $(R\sqrt3 + x)^2 = (R\sqrt3 - x)^2 + 4R^2$")), 0.8))
        # 41 "Rút gọn được bốn căn ba rờ ích bằng bốn rờ bình phương, nên ích bằng rờ căn ba trên ba."
        doc_t(s, 41,
              (None, lambda: trang.them(dong(r"$\Leftrightarrow 4\sqrt3Rx = 4R^2$")), 0.7),
              ("nên ích", lambda: toi(s, (CI, "vang")) + trang.them(d_x), 0.7))
        # 42 "Hai tam giác vuông o xê i và o bê i bằng nhau, nên diện tích tứ giác o xê i bê bằng hai lần diện tích tam giác o xê i, bằng o xê nhân xê i, bằng rờ bình phương căn ba trên ba."
        doc_t(s, 42,
              (None, lambda: toi(s, tOCI, tOBI) + trang.lat(giu=[d_x]) + trang.them(dong(
                  r"$\triangle OCI = \triangle OBI$ (cạnh huyền $OI$ chung, $OC = OB$)")), 0.8),
              ("nên diện tích", lambda: toi(s) + [FadeIn(tugiac)] + trang.them(dong(
                  r"$\Rightarrow S_{OCIB} = 2S_{OCI} = OC\cdot CI = \dfrac{R^2\sqrt3}{3}$")), 0.7))
        # 43 "Vậy diện tích cần tìm bằng pi rờ bình phương trên ba cộng rờ bình phương căn ba trên ba, bằng pi cộng căn ba, tất cả nhân rờ bình phương, trên ba."
        doc_t(s, 43,
              (None, lambda: [FadeOut(tugiac), FadeIn(vung)] + trang.them(dong(
                  r"$S = S_{\text{quạt } AOB} + S_{OCIB} = \dfrac{\pi R^2}{3} + \dfrac{R^2\sqrt3}{3}$")), 0.8),
              ("bằng pi cộng", lambda: trang.them(dong(r"Vậy $S = \dfrac{(\pi + \sqrt3)R^2}{3}$.", khung=True)), 0.8),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)
