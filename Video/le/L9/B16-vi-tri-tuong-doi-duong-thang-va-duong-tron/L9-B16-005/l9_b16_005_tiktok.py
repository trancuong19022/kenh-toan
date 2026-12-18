r"""L9-B16-005 — bản DỌC khung TikTok (như L9-B16-003, 004). Đề: (O; R) đường kính AB, C ∈ (O), AC > BC; tiếp tuyến tại A
cắt tia BC tại D; M trung điểm AD.  Hình vẽ ĐÚNG số liệu câu c (BC = R ⇒ △OBC đều). Thầy 2026-12-17: đường kính cho sẵn → AB NẰM NGANG
(A trái, B phải), tiếp tuyến tại A thẳng đứng, D phía trên A (AD = 2√3R): hình cao, đặt giữa khổ.
Mục lục (câu đọc → am-thanh\loi-doc.txt; kịch bản: kich-ban.md — NHÁP, Claude tự dựng theo lời thầy 2026-12-17):
  Canh1  đề + vẽ hình                                                             01–05
  Canh2  câu a (góc nội tiếp chắn nửa đường tròn; MC = MA; △OAM = △OCM ⇒ tiếp tuyến)   06–15
  Canh3  câu b (trung trực ⇒ OM ⊥ AC; △BCA ∽ △BAD ⇒ BC·BD = 4R²)                    16–24
  Canh4  câu c (thử làm → hướng làm → sơ đồ 2 trang, đọc chậm → giải)               25–43
Lệnh (trong thư mục này, R = ..\..\..\..\..\render.ps1):  R l9_b16_005_tiktok.py -ql -canh 1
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

# ---------------------------------------------------------------- hình (AB nằm ngang, A trái; D phía trên A)
R_ = 0.95
_, _, YG0, YG1 = vung_giai()
_XG = (X0 + X1) / 2 + 0.1
P_O = np.array([_XG, Y0 + 0.45 + R_, 0.0])                 # Cảnh 1: hình sát đáy vùng nội dung
P_O2 = np.array([_XG, YG1 - 0.42 - 2 * S3 * R_, 0.0])      # Cảnh 2–4: đỉnh D sát trên
Y_DAU = P_O2[1] - R_ - 0.55                                # mép trên đề mục câu


def diem(pO, r=R_):
    pO = np.asarray(pO, dtype=float)
    pA, pB = pO + LEFT * r, pO + RIGHT * r
    pC = pO + r * np.array([0.5, S3 / 2, 0.0])               # BC = R (∠BOC = 60°), AC > BC
    pD = pA + UP * 2 * S3 * r                                # BD = 4R, tiếp tuyến tại A thẳng đứng
    pM = (pA + pD) / 2
    pP = (pA + pC) / 2                                       # OM ∩ AC (OM trung trực AC)
    return dict(O=pO, A=pA, B=pB, C=pC, D=pD, M=pM, P=pP)


def hinh(pO=P_O, r=R_):
    P = diem(pO, r)
    h = {}
    for t in "OABCDM":
        h[t] = Diem(t, P[t], UP)
    O, A, B, C, D, M = (h[t] for t in "OABCDM")
    h["(O)"] = duong_tron(O, r)
    h["tt"] = doan(P["A"] + DOWN * 0.35, P["D"] + UP * 0.25)         # tiếp tuyến tại A (kéo dài nhẹ)
    for t in ["AB", "AC", "BC", "BD", "CD", "AD", "AM", "MD", "CM", "OC", "OM", "OA", "OB"]:
        h[t] = doan(h[t[0]], h[t[1]])
    h["vuong_A"] = goc_vuong(A, B, D, a=A_VUONG)
    h["vuong_C"] = goc_vuong(C, A, B, a=A_VUONG)                         # ∠ACB = 90°
    h["vuong_ACD"] = goc_vuong(C, A, D, a=A_VUONG)                       # ∠ACD = 90°
    h["vuong_OCM"] = goc_vuong(C, O, M, a=A_VUONG)                       # MC ⊥ OC
    h["vuong_P"] = goc_vuong(P["P"], P["M"], P["C"], a=A_VUONG)           # OM ⊥ AC
    h["vach_M"] = VGroup(vach_bang(P["A"], P["M"], OUT, 1), vach_bang(P["M"], P["D"], OUT, 1),
                         vach_bang(P["M"], P["C"], OUT, 1))
    h["vach_O"] = VGroup(vach_bang(P["O"], P["A"], OUT, 2), vach_bang(P["O"], P["C"], OUT, 2))
    # góc
    h["gocACB"] = GocSang(A, C, B)
    h["gocACD"] = GocSang(A, C, D)
    h["gocOAM"] = GocSang(O, A, M)
    h["gocOCM"] = GocSang(O, C, M)
    h["gocB"] = GocSang(A, B, D, r=0.42)
    h["gocBCA"] = GocSang(B, C, A)
    h["gocBAD"] = GocSang(B, A, D)
    # tam giác / tứ giác
    h["tgABC"] = HinhSang(A, B, C, canh=[h["AB"], h["BC"], h["AC"]], to=0.42)
    h["tgACD"] = HinhSang(A, C, D, canh=[h["AC"], h["CD"], h["AD"]], to=0.42)
    h["tgOAM"] = HinhSang(O, A, M, canh=[h["OA"], h["AM"], h["OM"]], to=0.42)
    h["tgOCM"] = HinhSang(O, C, M, canh=[h["OC"], h["CM"], h["OM"]], to=0.42)
    h["tgABD"] = HinhSang(A, B, D, canh=[h["AB"], h["BD"], h["AD"]], to=0.3)
    h["tgMCD"] = HinhSang(M, C, D, canh=[h["CM"], h["CD"], h["MD"]], to=0.42)
    h["tuGiac"] = HinhSang(O, C, D, M, canh=[h["OC"], h["CD"], h["MD"], h["OM"]], to=0.3)
    # nhãn điểm: né MỌI nét có thể hiện (một bộ cho cả bài)
    net_ = ["(O)", "tt", "AB", "AC", "BD", "OC", "OM", "CM", "vuong_A", "vuong_C", "vuong_ACD", "vuong_OCM", "vuong_P",
            "vach_M", "vach_O"]
    h["_net_nhan"] = [h[k] for k in net_]
    h["_diem_nhan"] = [h[t] for t in "OABCDM"]
    h["_bao_cao_nhan"] = dat_nhan_toi_uu(h["_diem_nhan"], h["_net_nhan"], khe=0.1)
    return h


Y_HINH_TREN = diem(P_O)["D"][1] + 0.45
VE1 = ["(O)", "AB", "AC", "BC", "BD", "tt", "vuong_A", "O", "A", "B", "C", "D", "M"]
CAU_BC = ["OC", "CM", "OM"]
VE1_DU = VE1 + CAU_BC


# ---------------------------------------------------------------- chữ đề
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
             r" Cho đường tròn $(O;R)$ đường kính $AB$. Lấy điểm $C$ thuộc $(O)$ sao cho $AC > BC$ ($C$ khác $A$, $B$).",
             r" Tiếp tuyến tại $A$ của $(O)$ cắt tia $BC$ tại $D$.",
             r" Gọi $M$ là trung điểm của $AD$.",
             font_size=co, arg_separator="", tex_environment=mp, color=WHITE)
    de[0].set_color(VANG_DE)
    g = VGroup(de,
               cau("a)", r"Chứng minh tam giác $ABC$ vuông tại $C$ và $MC$ là tiếp tuyến của đường tròn $(O)$."),
               cau("b)", [r"Chứng minh $OM\perp AC$ và ", r"$BC\cdot BD = 4R^2$", "."]),
               cau("c)", r"Biết $BC = R$. Tính theo $R$ chu vi tam giác $MCD$ và diện tích tứ giác $OCDM$."))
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


def gach_duoi(m):
    return Line([X0, 0, 0], [X1, 0, 0], stroke_width=1.6, color=WHITE, stroke_opacity=0.5).next_to(
        m, DOWN, buff=0.06).align_to([X0, 0, 0], LEFT)


def dau_cau(*phan):
    d = dong(*phan, nhan=True)
    d.align_to([X0, 0, 0], LEFT).align_to([0, Y_DAU, 0], UP)
    return d


DAU_A = (r"\textbf{a)}", r" Chứng minh $\triangle ABC$ vuông tại $C$ và $MC$ là tiếp tuyến của $(O)$.")
DAU_B = (r"\textbf{b)}", r" Chứng minh $OM\perp AC$ và ", r"$BC\cdot BD = 4R^2$", ".")
DAU_C = (r"\textbf{c)}", r" $BC = R$. Tính chu vi $\triangle MCD$ và diện tích tứ giác $OCDM$.")


def pp(nd):
    return dong(r"\textbf{Phương pháp:}", nd, nhan=True, khung="ngoc")


def dung_trang(cu_dong, tren):
    t = Trang(tren, YG0)
    for m in cu_dong:
        t.them(m)
    return t


def trang_cuoi_a():
    return [pp(r" chứng minh $MC\perp OC$ tại $C$, $C\in(O)$."),
            dong(r"Xét $\triangle OAM$ và $\triangle OCM$ có:"),
            dong(r"$OA = OC$ (bán kính)"), dong(r"$MA = MC$ (chứng minh trên)"), dong(r"$OM$ chung"),
            dong(r"$\Rightarrow \triangle OAM = \triangle OCM$ (c.c.c)"),
            dong(r"$\Rightarrow \widehat{OCM} = \widehat{OAM} = 90^\circ$ ($AD$ là tiếp tuyến tại $A$)"),
            dong(r"$\Rightarrow MC\perp OC$ tại $C$, mà $C\in(O)$"),
            dong(r"Vậy $MC$ là tiếp tuyến của $(O)$.", khung=True)]


def trang_cuoi_b():
    return [pp(r" $4R^2 = AB^2$, chứng minh hai tam giác \textbf{đồng dạng}."),
            dong(r"Xét $\triangle BCA$ và $\triangle BAD$ có:"),
            dong(r"$\widehat{B}$ chung", mau={0: VANG}),
            dong(r"$\widehat{BCA} = \widehat{BAD} = 90^\circ$", mau={0: NGOC}),
            dong(r"$\Rightarrow \triangle BCA \backsim \triangle BAD$ (g.g)"),
            dong(r"$\Rightarrow \dfrac{BC}{BA} = \dfrac{BA}{BD} \Rightarrow BC\cdot BD = BA^2$"),
            dong(r"Mà $BA = 2R$ $\Rightarrow$ ", r"$BC\cdot BD = 4R^2$", ".", khung=True, mau={1: VANG})]


# ================================================================ CẢNH 1 — Đề + vẽ hình (01–05)
class Canh1(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        de, ca, cb, cc = khoi_chu()
        h = hinh()
        O, A, B, C, D, M = (h[k] for k in "OABCDM")
        tron, AB, AC, BC, BD, tt, OC, CM, OM = (h[k] for k in ["(O)", "AB", "AC", "BC", "BD", "tt", "OC", "CM", "OM"])
        # 01 "Đề bài như sau. Cho đường tròn tâm o, bán kính rờ, đường kính a bê. Lấy điểm xê thuộc đường tròn sao cho a xê lớn hơn bê xê."
        doc_t(s, 1,
              (None, [hien(VGroup(de[0], de[1]))], 1.0),
              ("tâm o", lambda: toi(s, O, ra=[O]), 0.4),
              ("bán kính rờ", lambda: toi(s, tron, ve=[tron]), 1.0),
              ("đường kính a bê", lambda: toi(s, AB, ve=[AB], ra=[A, B]), 0.6),
              ("điểm xê", lambda: toi(s, C, ra=[C]), 0.4),
              ("a xê lớn hơn", lambda: toi(s, (AC, "vang"), ve=[AC]), 0.5),
              ("bê xê", lambda: toi(s, (AC, "vang"), (BC, "ngoc"), ve=[BC]), 0.5),
              (None, lambda: toi(s), 0.3))
        # 02 "Tiếp tuyến tại a của đường tròn o cắt tia bê xê tại đê. Gọi mờ là trung điểm của a đê."
        doc_t(s, 2,
              (None, lambda: [hien(VGroup(de[2], de[3]))], 0.8),
              ("tiếp tuyến tại a", lambda: toi(s, tt, ve=[tt, h["vuong_A"]]), 0.8),
              ("tia bê xê", lambda: toi(s, BD, ve=[BD]), 0.6),
              ("tại đê", lambda: toi(s, BD, D, ra=[D]), 0.4),
              ("trung điểm", lambda: toi(s, M, ra=[M]), 0.4),
              (None, lambda: toi(s), 0.3))
        # 03 "Câu a, chứng minh tam giác a bê xê vuông tại xê, và mờ xê là tiếp tuyến của đường tròn o."
        doc_t(s, 3,
              (None, [hien(ca)], 0.8),
              ("tam giác a bê xê", lambda: toi(s, h["tgABC"]), 0.5),
              ("mờ xê là", lambda: toi(s, (CM, "vang"), ve=[CM]), 0.5),
              ("tiếp tuyến", lambda: toi(s, (CM, "vang"), OC, ve=[OC]), 0.5),
              (None, lambda: toi(s), 0.3))
        # 04 "Câu bê, chứng minh o mờ vuông góc với a xê, và bê xê nhân bê đê bằng bốn rờ bình phương."
        doc_t(s, 4,
              (None, [hien(cb)], 0.8),
              ("o mờ vuông góc", lambda: toi(s, OM, ve=[OM]), 0.5),
              ("a xê", lambda: toi(s, OM, AC), 0.3),
              ("bê xê nhân", lambda: toi(s, (BC, "vang"), (BD, "ngoc")) + [cb[2].animate.set_color(VANG)], 0.4),
              (None, lambda: toi(s) + [cb[2].animate.set_color(WHITE)], 0.4))
        # 05 "Câu xê, biết bê xê bằng rờ. Tính theo rờ chu vi tam giác mờ xê đê và diện tích tứ giác o xê đê mờ."
        doc_t(s, 5,
              (None, lambda: [hien(cc)] + toi(s), 0.8),
              ("bê xê bằng rờ", lambda: toi(s, (BC, "vang")), 0.4),
              ("tam giác mờ xê đê", lambda: toi(s, (h["tgMCD"], "ngoc")), 0.5),
              ("tứ giác", lambda: toi(s, (h["tuGiac"], "vang")), 0.5),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)


# ================================================================ CẢNH 2 — Câu a (06–15)
class Canh2(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        chu1 = khoi_chu()
        h1 = hinh()
        s.add(chu1, *[h1[k] for k in VE1_DU])
        h = hinh(P_O2)
        DICH = P_O2 - P_O
        O, A, B, C, D, M = (h[k] for k in "OABCDM")
        AB, AC, BC, CD, AD, AM, MD, CM, OC, OM, OA = (h[k] for k in
                                                     ["AB", "AC", "BC", "CD", "AD", "AM", "MD", "CM", "OC", "OM", "OA"])
        dau = dau_cau(*DAU_A)
        gach = gach_duoi(dau)
        trang = Trang(gach.get_y() - 0.18, YG0)

        def doi_canh():
            con = [h1[k] for k in VE1]
            return [FadeOut(chu1, shift=UP * 0.3), *[FadeOut(h1[k]) for k in CAU_BC],
                    *[m.animate.shift(DICH) for m in con], ten_xuong_day(khung)]

        def thay_hinh():
            s.remove(*[h1[k] for k in VE1_DU])
            s.add(*[h[k] for k in VE1])
            return [hien(dau), Create(gach)]

        # 06 "Câu a. Ý thứ nhất, tam giác a bê xê có góc a xê bê là góc nội tiếp chắn nửa đường tròn."
        doc_t(s, 6,
              (None, doi_canh, 1.0),
              (None, thay_hinh, 0.7),
              ("tam giác a bê xê", lambda: toi(s, h["tgABC"]), 0.4),
              ("góc a xê bê", lambda: toi(s, h["gocACB"]) + trang.them(
                  dong(r"$\widehat{ACB}$ là góc nội tiếp chắn nửa đường tròn")), 0.7),
              ("nửa đường tròn", lambda: toi(s, h["gocACB"], AB), 0.35))
        # 07 "Nên góc a xê bê bằng chín mươi độ, tam giác a bê xê vuông tại xê."
        doc_t(s, 7,
              (None, lambda: trang.them(dong(r"$\Rightarrow \widehat{ACB} = 90^\circ$, $\triangle ABC$ vuông tại $C$.", khung=True)), 0.8),
              ("chín mươi độ", lambda: toi(s, h["gocACB"], ve=[h["vuong_C"]]), 0.5),
              ("tam giác a bê xê", lambda: toi(s, h["tgABC"]), 0.4),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        t = trang_cuoi_a()
        # 08 "Ý thứ hai, để chứng minh mờ xê là tiếp tuyến, ta chứng minh mờ xê vuông góc với bán kính o xê tại xê."
        doc_t(s, 8,
              (None, lambda: toi(s) + trang.lat() + trang.them(t[0]), 0.9),
              ("mờ xê là tiếp tuyến", lambda: toi(s, (CM, "vang"), ve=[CM]), 0.5),
              ("bán kính o xê", lambda: toi(s, (CM, "vang"), OC, ve=[OC]), 0.5))
        # 09 "Ta có góc a xê đê bằng chín mươi độ, vì kề bù với góc a xê bê."
        doc_t(s, 9,
              (None, lambda: toi(s) + trang.them(dong(r"Ta có $\widehat{ACD} = 90^\circ$ (kề bù với $\widehat{ACB}$)")), 0.8),
              ("góc a xê đê", lambda: toi(s, h["gocACD"], ve=[h["vuong_ACD"]]), 0.5),
              ("góc a xê bê", lambda: toi(s, h["gocACD"], h["gocACB"]), 0.35))
        tACD = (h["tgACD"], "ngoc")
        # 10 "Tam giác a xê đê vuông tại xê, có xê mờ là đường trung tuyến ứng với cạnh huyền a đê, nên mờ xê bằng mờ a."
        doc_t(s, 10,
              (None, lambda: toi(s, tACD) + trang.them(dong(
                  r"$\triangle ACD$ vuông tại $C$, $CM$ là trung tuyến ứng với cạnh huyền $AD$ $\Rightarrow MC = MA$")), 0.8),
              ("xê mờ là", lambda: toi(s, tACD, (CM, "vang")), 0.35),
              ("cạnh huyền a đê", lambda: toi(s, (CM, "vang"), (AD, "ngoc")), 0.35),
              ("mờ xê bằng mờ a", lambda: toi(s, (CM, "vang"), (AM, "vang"), ve=[h["vach_M"]]), 0.5))
        # 11 "Xét tam giác o a mờ và tam giác o xê mờ có o a bằng o xê, mờ a bằng mờ xê, và o mờ là cạnh chung."
        #    (mỗi yếu tố MỘT DÒNG)
        doc_t(s, 11,
              (None, lambda: toi(s) + trang.lat(giu=[t[0]]) + trang.them(t[1]), 0.8),
              ("o a bằng o xê", lambda: toi(s, (OA, "vang"), (OC, "vang"), ve=[OM, h["vach_O"]]) + trang.them(t[2]), 0.6),
              ("mờ a bằng mờ xê", lambda: toi(s, (OA, "vang"), (OC, "vang"), (AM, "ngoc"), (CM, "ngoc")) + trang.them(t[3]), 0.6),
              ("o mờ là cạnh chung", lambda: toi(s, (OA, "vang"), (OC, "vang"), (AM, "ngoc"), (CM, "ngoc"), OM) + trang.them(t[4]), 0.6))
        # 12 "Suy ra tam giác o a mờ bằng tam giác o xê mờ, theo trường hợp cạnh cạnh cạnh."
        doc_t(s, 12,
              (None, lambda: toi(s) + trang.them(t[5]), 0.7),
              ("tam giác o a mờ", lambda: toi(s, (h["tgOAM"], "vang")), 0.4),
              ("tam giác o xê mờ", lambda: toi(s, (h["tgOAM"], "vang"), (h["tgOCM"], "ngoc")), 0.4),
              (None, lambda: toi(s), 0.3))
        # 13 "Do đó góc o xê mờ bằng góc o a mờ, bằng chín mươi độ, vì a đê là tiếp tuyến tại a."
        doc_t(s, 13,
              (None, lambda: trang.them(t[6]), 0.8),
              ("góc o xê mờ", lambda: toi(s, (h["gocOCM"], "ngoc")), 0.4),
              ("góc o a mờ", lambda: toi(s, (h["gocOCM"], "ngoc"), (h["gocOAM"], "ngoc")), 0.4),
              ("mà góc o a mờ", lambda: toi(s, (h["gocOAM"], "ngoc")), 0.4),
              ("tiếp tuyến tại a", lambda: toi(s, (h["gocOAM"], "ngoc"), h["tt"], h["vuong_A"]), 0.4))
        # 14 "Suy ra mờ xê vuông góc với o xê tại xê."
        doc_t(s, 14,
              (None, lambda: toi(s) + trang.them(t[7]), 0.7),
              ("mờ xê vuông góc", lambda: toi(s, CM, OC, ve=[h["vuong_OCM"]]), 0.5),
              ("xê thuộc đường tròn", lambda: toi(s, C, h["(O)"]), 0.5))
        # 15 "Vậy mờ xê là tiếp tuyến của đường tròn o."
        doc_t(s, 15,
              (None, lambda: toi(s) + trang.them(t[8]), 0.8),
              ("mờ xê là", lambda: toi(s, (CM, "vang")), 0.4),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        nghi_canh(s)


# ================================================================ CẢNH 3 — Câu b (16–24)
VIS2 = VE1 + CAU_BC + ["vuong_C", "vuong_ACD", "vuong_OCM", "vach_M", "vach_O"]


class Canh3(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2)
        O, A, B, C, D, M = (h[k] for k in "OABCDM")
        AB, AC, BC, BD, AD, AM, CM, OC, OM, OA = (h[k] for k in ["AB", "AC", "BC", "BD", "AD", "AM", "CM", "OC", "OM", "OA"])
        s.add(*[h[k] for k in VIS2])
        dau_a = dau_cau(*DAU_A)
        gach = gach_duoi(dau_a)
        cu = dung_trang(trang_cuoi_a(), gach.get_y() - 0.18)
        s.add(dau_a, gach, *cu.dong)
        dau = dau_cau(*DAU_B)
        gach_b = gach_duoi(dau)
        trang = Trang(gach_b.get_y() - 0.18, YG0)

        def mo_cau_b():
            return [FadeOut(VGroup(dau_a, *cu.dong), shift=UP * 0.2), Transform(gach, gach_b),
                    FadeOut(h["vuong_ACD"]), FadeOut(h["vach_O"])]

        # 16 "Câu bê. Ý thứ nhất, để chứng minh o mờ vuông góc với a xê, ta chứng minh o mờ là đường trung trực của a xê."
        doc_t(s, 16,
              (None, mo_cau_b, 0.8),
              (None, lambda: [hien(dau)], 0.8),
              ("o mờ vuông góc", lambda: toi(s, (OM, "vang"), AC), 0.4),
              ("đường trung trực", lambda: toi(s) + trang.them(pp(r" chứng minh $OM$ là \textbf{đường trung trực} của $AC$.")), 0.8))
        # 17 "Ta có o a bằng o xê, cùng bằng bán kính, và mờ a bằng mờ xê, chứng minh ở câu a."
        doc_t(s, 17,
              (None, lambda: trang.them(dong(r"Ta có $OA = OC$ (bán kính), $MA = MC$ (câu a)")), 0.8),
              ("o a bằng o xê", lambda: toi(s, (OA, "vang"), (OC, "vang"), ve=[h["vach_O"]]), 0.5),
              ("mờ a bằng mờ xê", lambda: toi(s, (OA, "vang"), (OC, "vang"), (AM, "ngoc"), (CM, "ngoc")), 0.5))
        # 18 "Suy ra o mờ là đường trung trực của a xê, nên o mờ vuông góc với a xê."
        doc_t(s, 18,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow OM$ là đường trung trực của $AC$ $\Rightarrow OM\perp AC$.", khung=True)), 0.8),
              ("o mờ là", lambda: toi(s, (OM, "vang")), 0.35),
              ("vuông góc với a xê", lambda: toi(s, (OM, "vang"), AC, ve=[h["vuong_P"]]), 0.5),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        tb = trang_cuoi_b()
        gB, gC, gA = (h["gocB"], "vang"), (h["gocBCA"], "ngoc"), (h["gocBAD"], "ngoc")
        # 19 "Ý thứ hai, để chứng minh bê xê nhân bê đê bằng bốn rờ bình phương, ta nhận ra bốn rờ bình phương chính là a bê bình phương, rồi chứng minh hai tam giác đồng dạng."
        doc_t(s, 19,
              (None, lambda: toi(s) + [FadeOut(h["vach_O"]), FadeOut(h["vach_M"])] + trang.lat(), 0.6),
              ("bê xê nhân bê đê", lambda: toi(s, (BC, "vang"), (BD, "ngoc")) + [dau[2].animate.set_color(VANG)], 0.5),
              ("a bê bình phương", lambda: toi(s, (AB, "vang")) + [dau[2].animate.set_color(WHITE)], 0.4),
              ("hai tam giác đồng dạng", lambda: toi(s) + trang.them(tb[0]), 0.8))
        # 20 "Xét tam giác bê xê a và tam giác bê a đê có góc bê chung, và góc bê xê a bằng góc bê a đê bằng chín mươi độ."
        #    (đồng dạng: chỉ sáng CẶP GÓC; mỗi yếu tố MỘT DÒNG)
        doc_t(s, 20,
              (None, lambda: trang.them(tb[1]), 0.7),
              ("góc bê chung", lambda: toi(s, gB) + trang.them(tb[2]), 0.6),
              ("góc bê xê a", lambda: toi(s, gB, gC) + trang.them(tb[3]), 0.6),
              ("góc bê a đê", lambda: toi(s, gB, gC, gA), 0.4))
        # 21 "Suy ra tam giác bê xê a đồng dạng với tam giác bê a đê, theo trường hợp góc góc."
        doc_t(s, 21,
              (None, lambda: trang.them(tb[4]), 0.7),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.3))
        # 22 "Nên bê xê trên bê a bằng bê a trên bê đê."
        d22 = dong(r"$\Rightarrow \dfrac{BC}{BA} = \dfrac{BA}{BD}$")
        doc_t(s, 22,
              (None, lambda: trang.them(d22), 0.7),
              ("bê xê trên", lambda: toi(s, (BC, "vang"), (AB, "ngoc")), 0.35),
              ("bê a trên bê đê", lambda: toi(s, (AB, "ngoc"), (BD, "vang")), 0.35))
        # 23 "Do đó bê xê nhân bê đê bằng bê a bình phương."
        doc_t(s, 23,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow BC\cdot BD = BA^2$")), 0.7),
              ("bê xê nhân", lambda: toi(s, (BC, "vang"), (BD, "vang"), AB), 0.4))
        # 24 "Mà bê a bằng hai rờ, nên bê xê nhân bê đê bằng bốn rờ bình phương."
        doc_t(s, 24,
              (None, lambda: toi(s) + trang.them(tb[6]), 0.8),
              ("bê a bằng hai rờ", lambda: toi(s, (AB, "vang")), 0.4),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        nghi_canh(s)


# ================================================================ CẢNH 4 — Câu c (25–43)
VIS3 = VE1 + CAU_BC + ["vuong_C", "vuong_OCM", "vuong_P"]


def nut(*d, ly=None, co=30):
    ds = VGroup()
    for x in d:
        f = MathTex(*x, font_size=co, color=WHITE)
        f[0].set_color(VANG_DE)
        ds.add(f)
    ds.arrange(DOWN, buff=0.08)
    g = VGroup(ds)
    if ly:
        g.add(Tex(r"\textit{" + ly + "}", font_size=co * 0.7, color=WHITE).set_opacity(0.78).next_to(ds, DOWN, buff=0.06))
    return g


def so_do(loai, tren, day, co=30):
    """Sơ đồ MỘT NHÁNH / một trang, chuỗi dọc, mũi tên ĐỨNG từ nút dưới lên nút trên."""
    if loai == "chu_vi":
        n = {"P": nut(("P_{MCD}", "= MC + CD + DM")),
             "L2": nut(("MC", r"= MD = \tfrac12 AD"), ("CD", "= BD - BC"), ly="câu a: $MC = MA$"),
             "AD": nut(("AD^2", "= BD^2 - AB^2"), ly=r"$\triangle ABD$ vuông tại $A$")}
        tang = ["P", "L2", "AD", "DK"]
        dk = r"\begin{array}{c} BD = \dfrac{4R^2}{BC}\ \text{(câu b)} \\ BC = R,\ AB = 2R \end{array}"
    else:
        n = {"S": nut(("S_{OCDM}", "= S_{OCM} + S_{MCD}")),
             "L2": nut(("S_{OCM}", r"= S_{OAM} = \tfrac12 OA\cdot AM"), ("S_{MCD}", r"= \tfrac12 S_{ACD} = \tfrac14 AC\cdot CD"),
                       ly=r"$\triangle OCM = \triangle OAM$; $M$ trung điểm $AD$"),
             "AC": nut(("AC^2", "= AB^2 - BC^2"), ly=r"$\triangle ABC$ vuông tại $C$")}
        tang = ["S", "L2", "AC", "DK"]
        dk = r"AM,\ CD\ \text{(nhánh chu vi)};\ BC = R"
    d = MathTex(dk, font_size=co * 0.9, color=WHITE)
    n["DK"] = VGroup(d, SurroundingRectangle(d, color=VANG_DE, buff=0.1, stroke_width=1.8, corner_radius=0.05))
    rong = X1 - X0
    cao = [n[a].height for a in tang]
    k = min([1.0] + [rong / n[a].width for a in tang] + [(tren - day - 0.4 * (len(tang) - 1)) / sum(cao)])
    if k < 1:
        for v in n.values():
            v.scale(k)
        cao = [c * k for c in cao]
        print(f"[kiem] sơ đồ {loai} thu {k:.2f}")
    khe = min(0.75, (tren - day - sum(cao)) / (len(tang) - 1))
    y = tren
    for a, c in zip(tang, cao):
        n[a].move_to([(X0 + X1) / 2, y - c / 2, 0])
        y -= c + khe
    m = {tang[i + 1] + ">" + tang[i]: mui(n[tang[i + 1]], n[tang[i]]) for i in range(len(tang) - 1)}
    return n, m, tang


class Canh4(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2)
        O, A, B, C, D, M = (h[k] for k in "OABCDM")
        AB, AC, BC, BD, CD, AD, AM, MD, CM, OC, OM, OA = (h[k] for k in
                                                         ["AB", "AC", "BC", "BD", "CD", "AD", "AM", "MD", "CM", "OC", "OM", "OA"])
        s.add(*[h[k] for k in VIS3])
        dau_b = dau_cau(*DAU_B)
        gach = gach_duoi(dau_b)
        cu = dung_trang(trang_cuoi_b(), gach.get_y() - 0.18)
        s.add(dau_b, gach, *cu.dong)
        dau = dau_cau(*DAU_C)
        gach_c = gach_duoi(dau)
        trang = Trang(gach_c.get_y() - 0.18, YG0)
        tMCD, tOCM, tOAM, tACD, tABD, tABC, tq = ((h["tgMCD"], "ngoc"), (h["tgOCM"], "vang"), (h["tgOAM"], "vang"),
                                                   (h["tgACD"], "ngoc"), (h["tgABD"], "vang"), (h["tgABC"], "vang"),
                                                   (h["tuGiac"], "vang"))
        # 25 "Câu xê. Với bê xê bằng rờ, ta xét tam giác mờ xê đê và tứ giác o xê đê mờ trên hình."
        doc_t(s, 25,
              (None, lambda: [FadeOut(VGroup(dau_b, *cu.dong), shift=UP * 0.2), Transform(gach, gach_c),
                              FadeOut(h["vuong_P"])], 1.0),
              (None, lambda: [hien(dau)], 0.8),
              ("bê xê bằng rờ", lambda: toi(s, (BC, "vang")), 0.4),
              ("tam giác mờ xê đê", lambda: toi(s, tMCD), 0.5),
              ("tứ giác", lambda: toi(s, tq), 0.5),
              (None, lambda: toi(s), 0.3))
        thu = dong(r"\textbf{Thử làm trước khi xem sơ đồ nhé!}", nhan=True)
        thu.align_to([X0, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.25, 0], UP)
        huong = dong(r"\textbf{Hướng làm:}", nhan=True)
        y1 = dong(r"Chu vi: ", r"$MC = MD = \tfrac12 AD$", r"; ", r"$CD = BD - BC$", r".", mau={1: VANG, 3: NGOC})
        y2 = dong(r"Diện tích: $CM$ chia tứ giác thành ", r"$\triangle OCM$", r" và ", r"$\triangle MCD$", r".",
                  mau={1: VANG, 3: NGOC})
        hop = VGroup(huong, y1, y2).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        hop.align_to([X0 + 0.06, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.37, 0], UP)

        def vien(*m):
            return SurroundingRectangle(VGroup(*m), color=NGOC, buff=0.12, stroke_width=2.4, corner_radius=0.06
                                        ).stretch_to_fit_width(hop.width + 0.24).align_to(hop, LEFT).shift(LEFT * 0.12)

        khung_h = vien(huong, y1)
        # 26 "Thử làm trước khi xem sơ đồ nhé."
        doc_t(s, 26,
              (None, lambda: [hien(thu)], 0.8),
              (None, lambda: [Indicate(thu, color=VANG_DE, scale_factor=1.05)], 0.8))
        # 27 "Chu vi tam giác mờ xê đê cần mờ xê, xê đê và đê mờ. Mờ xê bằng mờ đê bằng một nửa a đê, còn xê đê bằng bê đê trừ bê xê."
        doc_t(s, 27,
              (None, lambda: [FadeOut(thu, shift=UP * 0.2), Create(khung_h), hien(huong)] + toi(s, tMCD), 0.8),
              ("mờ xê bằng mờ đê", lambda: toi(s, (CM, "vang"), (MD, "vang")) + [hien(y1)], 0.6),
              ("xê đê bằng", lambda: toi(s, (CD, "ngoc")), 0.35))
        # 28 "Với tứ giác, đoạn xê mờ chia nó thành tam giác o xê mờ và tam giác mờ xê đê."
        doc_t(s, 28,
              (None, lambda: toi(s, tq) + [hien(y2), khung_h.animate.become(vien(hop))], 0.8),
              ("đoạn xê mờ", lambda: toi(s, (CM, "vang")), 0.35),
              ("tam giác o xê mờ", lambda: toi(s, tOCM), 0.4),
              ("tam giác mờ xê đê", lambda: toi(s, tOCM, tMCD), 0.4))
        # ======== SƠ ĐỒ (2 trang, đọc chậm 0.85)
        y_sd = P_O2[1] - R_ - 0.55
        tieu1 = dong(r"\textbf{Sơ đồ phân tích}", r" — chu vi $\triangle MCD$", nhan=True)
        tieu2 = dong(r"\textbf{Sơ đồ phân tích}", r" — diện tích $OCDM$", nhan=True)
        for t_ in (tieu1, tieu2):
            t_.align_to([X0, 0, 0], LEFT).align_to([0, y_sd, 0], UP)
        n1, m1, th1 = so_do("chu_vi", tieu1.get_bottom()[1] - 0.25, YG0 + 0.05)
        n2, m2, th2 = so_do("dien_tich", tieu2.get_bottom()[1] - 0.25, YG0 + 0.05)

        def hn(n, m, *ks, mui_=()):
            return [hien(n[k]) for k in ks] + [GrowArrow(m[x]) for x in mui_]

        # 29 "Nhánh thứ nhất, chu vi bằng mờ xê cộng xê đê cộng đê mờ, mà mờ xê bằng mờ đê bằng một phần hai a đê."
        doc_t(s, 29,
              (None, lambda: toi(s) + [FadeOut(VGroup(dau, gach, hop, khung_h), shift=UP * 0.2)], 0.8),
              (None, lambda: [hien(tieu1)], 0.5),
              ("chu vi", lambda: toi(s, tMCD) + hn(n1, m1, "P"), 0.6),
              ("mà mờ xê", lambda: toi(s, (CM, "vang"), (MD, "vang"), AD) + hn(n1, m1, "L2", mui_=["L2>P"]), 0.6))
        # 30 "Xê đê bằng bê đê trừ bê xê, với bê đê tính từ câu bê. Còn a đê tính bằng định lí Pi-ta-go trong tam giác a bê đê vuông tại a."
        doc_t(s, 30,
              (None, lambda: toi(s, (CD, "ngoc")), 0.3),
              ("câu bê", lambda: toi(s, (BD, "vang")) + hn(n1, m1, "DK"), 0.7),
              ("còn a đê", lambda: toi(s, tABD) + hn(n1, m1, "AD", mui_=["DK>AD", "AD>L2"]), 0.7))
        trang1 = VGroup(tieu1, *n1.values(), *m1.values())
        # 31 "Nhánh thứ hai, diện tích tứ giác bằng diện tích tam giác o xê mờ cộng diện tích tam giác mờ xê đê."
        doc_t(s, 31,
              (None, lambda: toi(s) + [FadeOut(trang1, shift=UP * 0.3)], 0.6),
              (None, lambda: toi(s, tq) + [hien(tieu2)] + hn(n2, m2, "S"), 0.7),
              ("tam giác o xê mờ", lambda: toi(s, tOCM), 0.4),
              ("tam giác mờ xê đê", lambda: toi(s, tOCM, tMCD), 0.4))
        # 32 "Tam giác o xê mờ bằng tam giác o a mờ, vuông tại a. Tam giác mờ xê đê bằng một nửa tam giác a xê đê, vì mờ là trung điểm của a đê, mà tam giác a xê đê vuông tại xê."
        doc_t(s, 32,
              (None, lambda: toi(s, tOCM) + hn(n2, m2, "L2", mui_=["L2>S"]), 0.6),
              ("tam giác o a mờ", lambda: toi(s, tOCM, tOAM), 0.4),
              ("một nửa tam giác a xê đê", lambda: toi(s, tACD), 0.4),
              ("vuông tại xê", lambda: toi(s, tABC) + hn(n2, m2, "AC", "DK", mui_=["AC>L2", "DK>AC"]), 0.7))
        len2 = ["DK>AC", "AC>L2", "L2>S"]
        # 33 "Nhìn vào sơ đồ, đi từ trên xuống giúp ta tìm ra hướng giải, còn đi từ dưới lên là cách ta trình bày."
        doc_t(s, 33,
              (None, lambda: toi(s), 0.3),
              ("từ trên xuống", lambda: [LaggedStart(*[Indicate(n2[k][0], color=VANG_DE, scale_factor=1.05)
                                                        for k in th2], lag_ratio=0.2)], 1.4),
              ("từ dưới lên", lambda: [LaggedStart(*[ShowPassingFlash(
                  m2[x].copy().set_color(VANG_DE).set_stroke(width=5), time_width=0.6) for x in len2], lag_ratio=0.25)], 1.5))
        sd = VGroup(tieu2, *n2.values(), *m2.values())
        # ======== GIẢI
        # 34 "Bây giờ ta trình bày từ dưới lên. Theo câu bê, bê đê bằng bốn rờ bình phương chia bê xê, bằng bốn rờ."
        doc_t(s, 34,
              (None, lambda: toi(s) + [FadeOut(sd, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)], 0.9),
              ("theo câu bê", lambda: trang.them(dong(r"$BD = \dfrac{4R^2}{BC} = 4R$ (câu b)")), 0.7),
              ("bê đê bằng", lambda: toi(s, (BD, "vang")), 0.35))
        # 35 "Suy ra xê đê bằng bê đê trừ bê xê, bằng ba rờ."
        doc_t(s, 35,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow CD = BD - BC = 3R$")), 0.7),
              ("xê đê bằng", lambda: toi(s, (CD, "vang")), 0.35))
        # 36 "Xét tam giác a bê đê vuông tại a, a đê bình phương bằng bê đê bình phương trừ a bê bình phương, bằng mười hai rờ bình phương, nên a đê bằng hai rờ căn ba."
        doc_t(s, 36,
              (None, lambda: toi(s, tABD) + trang.them(dong(r"$AD^2 = BD^2 - AB^2 = 12R^2$")), 0.8),
              ("nên a đê", lambda: toi(s, (AD, "vang")) + trang.them(dong(r"$\Rightarrow AD = 2\sqrt3R$")), 0.6))
        # 37 "Mờ là trung điểm của a đê, nên mờ đê bằng mờ xê bằng rờ căn ba."
        doc_t(s, 37,
              (None, lambda: toi(s) + trang.them(dong(r"$MD = MC = \tfrac12 AD = \sqrt3R$")), 0.7),
              ("mờ đê bằng mờ xê", lambda: toi(s, (MD, "vang"), (CM, "vang"), ve=[h["vach_M"]]), 0.5))
        # 38 "Vậy chu vi tam giác mờ xê đê bằng mờ xê cộng xê đê cộng đê mờ, bằng ba cộng hai căn ba, tất cả nhân rờ."
        doc_t(s, 38,
              (None, lambda: toi(s, tMCD) + trang.them(dong(r"$P_{MCD} = MC + CD + DM$")) + trang.them(
                  dong(r"Vậy $P_{MCD} = (3 + 2\sqrt3)R$.", khung=True)), 0.8),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.4))
        # 39 "Diện tích tam giác o a mờ bằng một phần hai o a nhân a mờ, bằng rờ bình phương căn ba trên hai, nên diện tích tam giác o xê mờ cũng bằng rờ bình phương căn ba trên hai."
        doc_t(s, 39,
              (None, lambda: trang.lat() + trang.them(dong(r"$S_{OAM} = \tfrac12 OA\cdot AM = \dfrac{\sqrt3R^2}{2}$")), 0.8),
              ("tam giác o a mờ", lambda: toi(s, tOAM), 0.4),
              ("tam giác o xê mờ", lambda: toi(s, tOAM, tOCM) + trang.them(dong(r"$\triangle OCM = \triangle OAM$ (câu a)"))
               + trang.them(dong(r"$\Rightarrow S_{OCM} = S_{OAM} = \dfrac{\sqrt3R^2}{2}$")), 0.6))
        # 40 "Xét tam giác a bê xê vuông tại xê, a xê bình phương bằng a bê bình phương trừ bê xê bình phương, bằng ba rờ bình phương, nên a xê bằng rờ căn ba."
        doc_t(s, 40,
              (None, lambda: toi(s, tABC) + trang.them(dong(r"$AC^2 = AB^2 - BC^2 = 3R^2 \Rightarrow AC = \sqrt3R$")), 0.8),
              ("nên a xê", lambda: toi(s, (AC, "vang")), 0.35))
        # 41 "Diện tích tam giác a xê đê bằng một phần hai a xê nhân xê đê, bằng ba rờ bình phương căn ba trên hai."
        doc_t(s, 41,
              (None, lambda: toi(s, tACD) + trang.them(dong(r"$S_{ACD} = \tfrac12 AC\cdot CD = \dfrac{3\sqrt3R^2}{2}$")), 0.8))
        # 42 "Mờ là trung điểm của a đê, nên diện tích tam giác mờ xê đê bằng một nửa diện tích tam giác a xê đê, bằng ba rờ bình phương căn ba trên bốn."
        doc_t(s, 42,
              (None, lambda: toi(s, tMCD) + trang.lat() + trang.them(dong(r"$S_{OCM} = \dfrac{\sqrt3R^2}{2}$"))
               + trang.them(dong(r"$M$ là trung điểm của $AD$")) + trang.them(
                  dong(r"$\Rightarrow S_{MCD} = \tfrac12 S_{ACD} = \dfrac{3\sqrt3R^2}{4}$")), 0.8))
        # 43 "Vậy diện tích tứ giác o xê đê mờ bằng rờ bình phương căn ba trên hai cộng ba rờ bình phương căn ba trên bốn, bằng năm rờ bình phương căn ba trên bốn."
        doc_t(s, 43,
              (None, lambda: toi(s, tq) + trang.them(dong(
                  r"Vậy $S_{OCDM} = S_{OCM} + S_{MCD} = \dfrac{5\sqrt3R^2}{4}$.", khung=True)), 0.8),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)
