r"""L9-B16-006 — bản DỌC khung TikTok (như L9-B16-003…005). Đề: (O; R) đường kính AB, M trên tia đối tia BA, BM = R; tiếp tuyến
MC, CH ⊥ AB; tia MC cắt tiếp tuyến tại A ở D; BD qua trung điểm CH; hình viên phân BC.
Mục lục (câu đọc → am-thanh\loi-doc.txt; kịch bản: kich-ban.md — NHÁP, Claude tự dựng theo lời thầy 2026-12-17):
  Canh1  đề + vẽ hình                                                                     01–05
  Canh2  câu a (góc nội tiếp; Pythagore → MC; trung tuyến ứng cạnh huyền → △OBC đều → CH)     06–15
  Canh3  câu b (trung trực; Ta-lét trong △BAD và △MAD với số liệu câu a → K trung điểm CH)    16–27
  Canh4  câu c (tô viên phân → thử làm → hướng làm → sơ đồ 1 trang, đọc chậm → giải)         28–37
Lệnh (trong thư mục này, R = ..\..\..\..\..\render.ps1):  R l9_b16_006_tiktok.py -ql -canh 1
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

# ---------------------------------------------------------------- hình (AB nằm ngang, M bên phải B, D phía trên A)
R_ = 1.45
_, _, YG0, YG1 = vung_giai()
P_O = np.array([X0 + 0.3 + R_, Y0 + 0.45 + R_, 0.0])        # Cảnh 1: hình sát đáy vùng nội dung
P_O2 = np.array([P_O[0], YG1 - 0.45 - S3 * R_, 0.0])        # Cảnh 2–4: đỉnh D sát trên
Y_DAU = P_O2[1] - R_ - 0.5                                  # mép trên đề mục câu


def diem(pO, r=R_):
    pO = np.asarray(pO, dtype=float)
    pA, pB, pM = pO + LEFT * r, pO + RIGHT * r, pO + RIGHT * 2 * r
    pC = pO + r * np.array([0.5, S3 / 2, 0.0])
    pH = pO + RIGHT * r / 2
    pD = pA + UP * S3 * r
    pK = (pC + pH) / 2
    return dict(O=pO, A=pA, B=pB, M=pM, C=pC, H=pH, D=pD, K=pK)


def hinh(pO=P_O, r=R_):
    P = diem(pO, r)
    h = {}
    for t in "OABMCHDK":
        h[t] = Diem(t, P[t], UP)
    O, A, B, M, C, H, D, K = (h[t] for t in "OABMCHDK")
    h["(O)"] = duong_tron(O, r)
    h["tt"] = doan(P["A"] + DOWN * 0.35, P["D"] + UP * 0.25)          # tiếp tuyến tại A
    for t in ["AB", "BM", "AM", "OM", "MC", "CD", "MD", "AC", "BC", "OC", "CH", "OD", "BD", "OB", "OA", "OH", "HB",
              "AD", "KH", "CK", "MH", "BH"]:
        h[t] = doan(h[t[0]], h[t[1]])
    h["vuong_C"] = goc_vuong(C, A, B, a=A_VUONG)
    h["vuong_OCM"] = goc_vuong(C, O, M, a=A_VUONG)
    h["vuong_H"] = goc_vuong(H, B, C, a=A_VUONG)
    h["vuong_A"] = goc_vuong(A, B, D, a=A_VUONG)
    h["vach_BM"] = VGroup(vach_bang(P["O"], P["B"], OUT, 1), vach_bang(P["B"], P["M"], OUT, 1))
    h["vach_OH"] = VGroup(vach_bang(P["O"], P["H"], OUT, 2), vach_bang(P["H"], P["B"], OUT, 2))
    h["vach_D"] = VGroup(vach_bang(P["D"], P["A"], OUT, 3), vach_bang(P["D"], P["C"], OUT, 3))
    h["vach_K"] = VGroup(vach_bang(P["C"], P["K"], OUT, 1), vach_bang(P["K"], P["H"], OUT, 1))
    h["cungBC"] = Arc(radius=r, start_angle=0, angle=PI / 3, arc_center=P["O"], stroke_width=NET2,
                      color=TRANG).set_z_index(h["AB"].z_index)
    vp = VMobject(stroke_width=0, fill_color=QUANG_MAU["ngoc"], fill_opacity=0.4)
    vp.start_new_path(P["B"])
    vp.append_points(Arc(radius=r, start_angle=0, angle=PI / 3, arc_center=P["O"]).points)
    vp.add_line_to(P["B"])
    h["vienphan"] = vp.set_z_index(-2)
    h["quat"] = Sector(radius=r, start_angle=0, angle=PI / 3, arc_center=P["O"], stroke_width=0,
                       fill_color=QUANG_MAU["vang"], fill_opacity=0.35).set_z_index(-2)
    # góc
    h["gocACB"] = GocSang(A, C, B)
    h["gocBOC"] = GocSang(B, O, C, r=0.45)
    # tam giác
    h["tgABC"] = HinhSang(A, B, C, canh=[h["AB"], h["BC"], h["AC"]], to=0.42)
    h["tgOCM"] = HinhSang(O, C, M, canh=[h["OC"], h["MC"], h["OM"]], to=0.42)
    h["tgOBC"] = HinhSang(O, B, C, canh=[h["OB"], h["BC"], h["OC"]], to=0.42)
    h["tgOHC"] = HinhSang(O, H, C, canh=[h["OH"], h["CH"], h["OC"]], to=0.42)
    h["tgBAD"] = HinhSang(B, A, D, canh=[h["AB"], h["AD"], h["BD"]], to=0.3)
    h["tgMAD"] = HinhSang(M, A, D, canh=[h["AM"], h["AD"], h["MD"]], to=0.25)
    # nhãn điểm: né MỌI nét có thể hiện (một bộ cho cả bài)
    net_ = ["(O)", "tt", "AM", "MD", "AC", "BC", "OC", "CH", "OD", "BD", "vuong_C", "vuong_OCM", "vuong_H", "vuong_A",
            "vach_BM", "vach_OH", "vach_D", "vach_K"]
    h["_net_nhan"] = [h[k] for k in net_]
    h["_diem_nhan"] = [h[t] for t in "OABMCHDK"]
    h["_bao_cao_nhan"] = dat_nhan_toi_uu(h["_diem_nhan"], h["_net_nhan"], khe=0.1)
    return h


Y_HINH_TREN = diem(P_O)["D"][1] + 0.45
VE1 = ["(O)", "AB", "BM", "MC", "OC", "vuong_OCM", "CH", "vuong_H", "tt", "vuong_A", "CD", "O", "A", "B", "M", "C", "H", "D"]
CAU_BC = ["AC", "BC", "OD", "BD"]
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
             r" Cho đường tròn $(O;R)$ đường kính $AB$. Trên tia đối của tia $BA$ lấy điểm $M$ sao cho $BM = R$.",
             r" Từ $M$ kẻ tiếp tuyến $MC$ với $(O)$ ($C$ là tiếp điểm).",
             r" Kẻ $CH\perp AB$ tại $H$.",
             font_size=co, arg_separator="", tex_environment=mp, color=WHITE)
    de[0].set_color(VANG_DE)
    g = VGroup(de,
               cau("a)", r"Chứng minh tam giác $ABC$ vuông và tính độ dài các đoạn thẳng $MC$, $CH$ theo $R$."),
               cau("b)", r"Tia $MC$ cắt tiếp tuyến tại $A$ của $(O)$ ở $D$. Chứng minh $OD$ là đường trung trực của đoạn thẳng"
                         r" $AC$ và $BD$ đi qua trung điểm của $CH$."),
               cau("c)", r"Tính theo $R$ diện tích hình viên phân giới hạn bởi dây cung $BC$ và cung nhỏ $BC$."))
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


DAU_A = (r"\textbf{a)}", r" Chứng minh $\triangle ABC$ vuông; tính $MC$, $CH$ theo $R$.")
DAU_B = (r"\textbf{b)}", r" Chứng minh $OD$ là trung trực của $AC$ và $BD$ đi qua trung điểm của $CH$.")
DAU_C = (r"\textbf{c)}", r" Tính diện tích hình viên phân giới hạn bởi dây $BC$ và cung nhỏ $BC$.")


def pp(nd):
    return dong(r"\textbf{Phương pháp:}", nd, nhan=True, khung="ngoc")


def dung_trang(cu_dong, tren):
    t = Trang(tren, YG0)
    for m in cu_dong:
        t.them(m)
    return t


def trang_cuoi_a():
    return [dong(r"$B$ là trung điểm cạnh huyền $OM$ ($OB = BM = R$)"),
            dong(r"$\Rightarrow CB = \tfrac12 OM = R$ (trung tuyến ứng với cạnh huyền)"),
            dong(r"$\triangle OBC$ có $OB = OC = BC = R$ $\Rightarrow$ đều"),
            dong(r"Đường cao $CH$ cũng là trung tuyến $\Rightarrow OH = \dfrac R2$"),
            dong(r"$CH^2 = OC^2 - OH^2 = \dfrac{3R^2}{4}$"),
            dong(r"Vậy $CH = \dfrac{\sqrt3R}{2}$.", khung=True)]


def trang_cuoi_b():
    return [dong(r"$\triangle MAD$: $CH\parallel AD \Rightarrow \dfrac{CH}{AD} = \dfrac{MH}{MA} = \dfrac12$"),
            dong(r"$\Rightarrow CH = \tfrac12 AD$"),
            dong(r"$\Rightarrow KH = \tfrac12 CH$: $K$ là trung điểm của $CH$"),
            dong(r"Vậy $BD$ đi qua trung điểm của $CH$.", khung=True)]


# ================================================================ CẢNH 1 — Đề + vẽ hình (01–05)
class Canh1(Scene):
    def construct(self):
        s = self
        dung_khung_tiktok(s, lop=9)
        de, ca, cb, cc = khoi_chu()
        h = hinh()
        O, A, B, M, C, H, D, K = (h[k] for k in "OABMCHDK")
        tron, AB, BM, MC, OC, CH, tt, CD, AC, BC, OD, BD = (h[k] for k in
                                                           ["(O)", "AB", "BM", "MC", "OC", "CH", "tt", "CD", "AC", "BC", "OD", "BD"])
        # 01 "Đề bài như sau. Cho đường tròn tâm o, bán kính rờ, đường kính a bê. Trên tia đối của tia bê a lấy điểm mờ sao cho bê mờ bằng rờ."
        doc_t(s, 1,
              (None, [hien(VGroup(de[0], de[1]))], 1.0),
              ("tâm o", lambda: toi(s, O, ra=[O]), 0.4),
              ("bán kính rờ", lambda: toi(s, tron, ve=[tron]), 1.0),
              ("đường kính a bê", lambda: toi(s, AB, ve=[AB], ra=[A, B]), 0.6),
              ("tia đối", lambda: toi(s, BM, ve=[BM]), 0.6),
              ("điểm mờ", lambda: toi(s, BM, M, ra=[M]), 0.4),
              ("bê mờ bằng rờ", lambda: toi(s, (BM, "vang")), 0.4),
              (None, lambda: toi(s), 0.3))
        # 02 "Từ mờ kẻ tiếp tuyến mờ xê với đường tròn o, xê là tiếp điểm. Kẻ xê hát vuông góc với a bê tại hát."
        doc_t(s, 2,
              (None, lambda: [hien(de[2])], 0.7),
              ("tiếp tuyến mờ xê", lambda: toi(s, MC, ve=[MC], ra=[C]), 0.7),
              ("tiếp điểm", lambda: toi(s, MC, OC, ve=[OC, h["vuong_OCM"]]), 0.6),
              ("kẻ xê hát", lambda: [hien(de[3])] + toi(s, CH, ve=[CH, h["vuong_H"]]), 0.7),
              ("tại hát", lambda: toi(s, CH, H, ra=[H]), 0.4),
              (None, lambda: toi(s), 0.3))
        # 03 "Câu a, chứng minh tam giác a bê xê vuông, và tính độ dài các đoạn thẳng mờ xê, xê hát theo rờ."
        doc_t(s, 3,
              (None, [hien(ca)], 0.8),
              ("tam giác a bê xê", lambda: toi(s, h["tgABC"], ve=[AC, BC]), 0.7),
              ("mờ xê", lambda: toi(s, (MC, "vang")), 0.35),
              ("xê hát theo rờ", lambda: toi(s, (MC, "vang"), (CH, "ngoc")), 0.4),
              (None, lambda: toi(s), 0.3))
        # 04 "Câu bê, tia mờ xê cắt tiếp tuyến tại a của đường tròn o ở đê. Chứng minh o đê là đường trung trực của đoạn thẳng a xê, và bê đê đi qua trung điểm của xê hát."
        doc_t(s, 4,
              (None, [hien(cb)], 0.8),
              ("tia mờ xê", lambda: toi(s, CD, ve=[CD]), 0.6),
              ("tiếp tuyến tại a", lambda: toi(s, tt, ve=[tt, h["vuong_A"]]), 0.6),
              ("ở đê", lambda: toi(s, D, ra=[D]), 0.4),
              ("o đê là", lambda: toi(s, (OD, "vang"), ve=[OD]), 0.5),
              ("đoạn thẳng a xê", lambda: toi(s, (OD, "vang"), AC), 0.35),
              ("bê đê đi qua", lambda: toi(s, (BD, "ngoc"), ve=[BD]), 0.5),
              ("trung điểm của xê hát", lambda: toi(s, (BD, "ngoc"), CH), 0.4),
              (None, lambda: toi(s), 0.3))
        # 05 "Câu xê, tính theo rờ diện tích hình viên phân giới hạn bởi dây cung bê xê và cung nhỏ bê xê."
        doc_t(s, 5,
              (None, lambda: [hien(cc)] + toi(s), 0.8),
              ("hình viên phân", lambda: [FadeIn(h["vienphan"])], 0.6),
              ("dây cung bê xê", lambda: toi(s, (BC, "vang")), 0.35),
              ("cung nhỏ bê xê", lambda: toi(s, (BC, "vang"), (h["cungBC"], "vang")), 0.5),
              (None, lambda: toi(s) + [FadeOut(h["vienphan"])], 0.5))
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
        O, A, B, M, C, H = (h[k] for k in "OABMCH")
        AB, AC, BC, MC, OC, CH, OM, OB, BM, OH = (h[k] for k in ["AB", "AC", "BC", "MC", "OC", "CH", "OM", "OB", "BM", "OH"])
        dau = dau_cau(*DAU_A)
        gach = gach_duoi(dau)
        trang = Trang(gach.get_y() - 0.18, YG0)
        t = trang_cuoi_a()

        def doi_canh():
            con = [h1[k] for k in VE1 + ["AC", "BC"]]
            return [FadeOut(chu1, shift=UP * 0.3), FadeOut(h1["OD"]), FadeOut(h1["BD"]),
                    *[m.animate.shift(DICH) for m in con], ten_xuong_day(khung)]

        def thay_hinh():
            s.remove(*[h1[k] for k in VE1_DU])
            s.add(*[h[k] for k in VE1 + ["AC", "BC"]])
            return [hien(dau), Create(gach)]

        # 06 "Câu a. Ý thứ nhất, góc a xê bê là góc nội tiếp chắn nửa đường tròn, nên bằng chín mươi độ. Vậy tam giác a bê xê vuông tại xê."
        doc_t(s, 6,
              (None, doi_canh, 1.0),
              (None, thay_hinh, 0.7),
              ("góc a xê bê", lambda: toi(s, h["gocACB"]) + trang.them(dong(
                  r"$\widehat{ACB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) $\Rightarrow \triangle ABC$ vuông tại $C$.", khung=True)), 0.8),
              ("chín mươi độ", lambda: toi(s, h["gocACB"], ve=[h["vuong_C"]]), 0.4),
              ("tam giác a bê xê", lambda: toi(s, h["tgABC"]), 0.4),
              (None, lambda: toi(s), 0.3))
        # 07 "Ý thứ hai, tính mờ xê. Ta có o mờ bằng o bê cộng bê mờ, bằng hai rờ."
        doc_t(s, 7,
              (None, lambda: toi(s) + trang.lat() + trang.them(dong(r"$OM = OB + BM = 2R$")), 0.8),
              ("o mờ bằng", lambda: toi(s, (OM, "vang")), 0.35),
              ("o bê cộng", lambda: toi(s, (OB, "vang"), (BM, "ngoc")), 0.35))
        tOCM = (h["tgOCM"], "vang")
        # 08 "Mờ xê là tiếp tuyến tại xê, nên o xê vuông góc với mờ xê, tam giác o xê mờ vuông tại xê."
        doc_t(s, 8,
              (None, lambda: toi(s) + trang.them(dong(r"$OC\perp MC$ (tiếp tuyến) $\Rightarrow \triangle OCM$ vuông tại $C$")), 0.8),
              ("o xê vuông góc", lambda: toi(s, OC, MC, h["vuong_OCM"]), 0.4),
              ("tam giác o xê mờ", lambda: toi(s, tOCM), 0.4))
        # 09 "Theo định lí Pi-ta-go, mờ xê bình phương bằng o mờ bình phương trừ o xê bình phương, bằng ba rờ bình phương, nên mờ xê bằng rờ căn ba."
        doc_t(s, 9,
              (None, lambda: trang.them(dong(r"$MC^2 = OM^2 - OC^2 = 3R^2 \Rightarrow MC = \sqrt3R$.", khung=True)), 0.8),
              ("mờ xê bình", lambda: toi(s, tOCM, MC), 0.3),
              ("o mờ bình", lambda: toi(s, tOCM, MC, OM), 0.3),
              ("o xê bình", lambda: toi(s, tOCM, MC, OM, OC), 0.3),
              ("nên mờ xê", lambda: toi(s, (MC, "vang")), 0.35),
              (None, lambda: [], 0.5),
              (None, lambda: toi(s), 0.3))
        # 10 "Ý thứ ba, tính xê hát. Trong tam giác o xê mờ vuông tại xê, bê là trung điểm của cạnh huyền o mờ, vì o bê bằng bê mờ bằng rờ."
        doc_t(s, 10,
              (None, lambda: toi(s) + trang.lat() + trang.them(t[0]), 0.8),
              ("tam giác o xê mờ", lambda: toi(s, tOCM), 0.35),
              ("bê là trung điểm", lambda: toi(s, tOCM, B), 0.35),
              ("o bê bằng bê mờ", lambda: toi(s, OB, BM, ve=[h["vach_BM"]]), 0.5))
        # 11 "Nên xê bê là đường trung tuyến ứng với cạnh huyền, xê bê bằng một phần hai o mờ, bằng rờ."
        doc_t(s, 11,
              (None, lambda: toi(s) + trang.them(t[1]), 0.8),
              ("xê bê là", lambda: toi(s, (BC, "vang")), 0.35),
              ("một phần hai o mờ", lambda: toi(s, (BC, "vang"), OM), 0.35))
        tOBC = (h["tgOBC"], "vang")
        # 12 "Tam giác o bê xê có o bê bằng o xê bằng bê xê bằng rờ, nên là tam giác đều."
        doc_t(s, 12,
              (None, lambda: toi(s, tOBC) + trang.them(t[2]), 0.8),
              ("tam giác đều", lambda: toi(s, tOBC, h["gocBOC"]), 0.4))
        # 13 "Xê hát là đường cao của tam giác đều, nên cũng là đường trung tuyến, hát là trung điểm của o bê, o hát bằng rờ trên hai."
        doc_t(s, 13,
              (None, lambda: toi(s) + trang.them(t[3]), 0.8),
              ("xê hát là", lambda: toi(s, (CH, "vang")), 0.35),
              ("hát là trung điểm", lambda: toi(s, (CH, "vang"), H, ve=[h["vach_OH"]]), 0.5),
              ("o hát bằng", lambda: toi(s, (OH, "vang")), 0.35))
        tOHC = (h["tgOHC"], "ngoc")
        # 14 "Theo định lí Pi-ta-go trong tam giác o hát xê vuông tại hát, xê hát bình phương bằng o xê bình phương trừ o hát bình phương, bằng ba rờ bình phương trên bốn."
        doc_t(s, 14,
              (None, lambda: toi(s, tOHC) + trang.them(t[4]), 0.8),
              ("xê hát bình", lambda: toi(s, tOHC, CH), 0.3),
              ("o xê bình", lambda: toi(s, tOHC, CH, OC), 0.3),
              ("o hát bình", lambda: toi(s, tOHC, CH, OC, OH), 0.3))
        # 15 "Vậy xê hát bằng rờ căn ba trên hai."
        doc_t(s, 15,
              (None, lambda: toi(s, (CH, "vang")) + trang.them(t[5]), 0.8),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        nghi_canh(s)


# ================================================================ CẢNH 3 — Câu b (16–27)
VIS2 = VE1 + ["AC", "BC", "vuong_C", "vach_BM", "vach_OH"]


class Canh3(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        h = hinh(P_O2)
        O, A, B, M, C, H, D, K = (h[k] for k in "OABMCHDK")
        AC, OC, OA, OD, BD, AD, CD, CH, KH, BH, MH, AM, AB = (h[k] for k in
                                                            ["AC", "OC", "OA", "OD", "BD", "AD", "CD", "CH", "KH", "BH", "MH", "AM", "AB"])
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
                    FadeOut(h["vach_BM"]), FadeOut(h["vach_OH"])]

        # 16 "Câu bê. Ý thứ nhất, để chứng minh o đê là đường trung trực của a xê, ta chứng minh o và đê cùng cách đều a và xê."
        doc_t(s, 16,
              (None, mo_cau_b, 0.8),
              (None, lambda: [hien(dau)] + toi(s, OD, ve=[OD]), 0.9),
              ("cùng cách đều", lambda: toi(s, O, D) + trang.them(pp(r" chứng minh $O$ và $D$ \textbf{cùng cách đều} $A$ và $C$.")), 0.8))
        # 17 "Ta có o a bằng o xê, cùng bằng bán kính, và đê a bằng đê xê, tính chất hai tiếp tuyến cắt nhau."
        doc_t(s, 17,
              (None, lambda: trang.them(dong(r"$OA = OC$ (bán kính), $DA = DC$ (tính chất hai tiếp tuyến cắt nhau)")), 0.8),
              ("o a bằng o xê", lambda: toi(s, (OA, "vang"), (OC, "vang")), 0.4),
              ("đê a bằng đê xê", lambda: toi(s, (AD, "ngoc"), (CD, "ngoc"), ve=[h["vach_D"]]), 0.5))
        # 18 "Suy ra o đê là đường trung trực của đoạn thẳng a xê."
        doc_t(s, 18,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow OD$ là đường trung trực của $AC$.", khung=True)), 0.8),
              ("o đê là", lambda: toi(s, (OD, "vang"), AC), 0.4),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.3))
        # 19 "Ý thứ hai, gọi ca là giao điểm của bê đê và xê hát. Ta chứng minh ca hát bằng một phần hai xê hát, dựa vào định lí Ta-lét."
        doc_t(s, 19,
              (None, lambda: toi(s) + [FadeOut(h["vach_D"])] + trang.lat(), 0.6),
              ("gọi ca", lambda: toi(s, (BD, "ngoc"), CH, ve=[BD], ra=[K]), 0.7),
              ("ca hát bằng", lambda: toi(s, (KH, "vang"), CH), 0.4),
              ("định lí ta-lét", lambda: toi(s) + trang.them(pp(r" định lí \textbf{Ta-lét} với số liệu câu a.")), 0.8))
        # 20 "Xê hát và a đê cùng vuông góc với a bê, nên xê hát song song với a đê."
        doc_t(s, 20,
              (None, lambda: trang.them(dong(r"$CH\parallel AD$ (cùng vuông góc với $AB$)")), 0.7),
              ("xê hát và a đê", lambda: toi(s, (CH, "ngoc"), (AD, "ngoc")), 0.4),
              ("vuông góc với a bê", lambda: toi(s, (CH, "ngoc"), (AD, "ngoc"), AB, h["vuong_H"], h["vuong_A"]), 0.4),
              ("song song", lambda: toi(s, (CH, "ngoc"), (AD, "ngoc")), 0.35))
        # 21 "Từ câu a, hát là trung điểm của o bê, nên bê hát bằng rờ trên hai, mờ hát bằng ba rờ trên hai, và mờ a bằng ba rờ."
        doc_t(s, 21,
              (None, lambda: toi(s) + trang.them(dong(r"$BH = \dfrac R2$, $MH = \dfrac{3R}{2}$, $MA = 3R$ (câu a)")), 0.8),
              ("bê hát bằng", lambda: toi(s, (BH, "vang")), 0.35),
              ("mờ hát bằng", lambda: toi(s, (MH, "vang")), 0.35),
              ("mờ a bằng", lambda: toi(s, (AM, "vang")), 0.35))
        tBAD, tMAD = (h["tgBAD"], "vang"), (h["tgMAD"], "ngoc")
        # 22 "Trong tam giác bê a đê, ca hát song song với a đê, theo định lí Ta-lét, ca hát trên a đê bằng bê hát trên bê a, bằng một phần tư."
        doc_t(s, 22,
              (None, lambda: toi(s, tBAD) + trang.lat() + trang.them(dong(
                  r"$\triangle BAD$: $KH\parallel AD \Rightarrow \dfrac{KH}{AD} = \dfrac{BH}{BA} = \dfrac14$")), 0.8),
              ("ca hát song song", lambda: toi(s, tBAD, (KH, "vang"), AD), 0.4),
              ("bê hát trên bê a", lambda: toi(s, tBAD, BH, AB), 0.4))
        # 23 "Suy ra ca hát bằng một phần tư a đê."
        doc_t(s, 23,
              (None, lambda: toi(s, (KH, "vang")) + trang.them(dong(r"$\Rightarrow KH = \tfrac14 AD$")), 0.7))
        # 24 "Trong tam giác mờ a đê, xê hát song song với a đê, nên xê hát trên a đê bằng mờ hát trên mờ a, bằng một phần hai."
        doc_t(s, 24,
              (None, lambda: toi(s, tMAD) + trang.them(dong(
                  r"$\triangle MAD$: $CH\parallel AD \Rightarrow \dfrac{CH}{AD} = \dfrac{MH}{MA} = \dfrac12$")), 0.8),
              ("xê hát song song", lambda: toi(s, tMAD, (CH, "vang"), AD), 0.4),
              ("mờ hát trên mờ a", lambda: toi(s, tMAD, MH, AM), 0.4))
        # 25 "Suy ra xê hát bằng một phần hai a đê."
        doc_t(s, 25,
              (None, lambda: toi(s, (CH, "vang")) + trang.them(dong(r"$\Rightarrow CH = \tfrac12 AD$")), 0.7))
        # 26 "Do đó ca hát bằng một phần hai xê hát, tức là ca là trung điểm của xê hát."
        doc_t(s, 26,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow KH = \tfrac12 CH$: $K$ là trung điểm của $CH$")), 0.8),
              ("ca hát bằng", lambda: toi(s, (KH, "vang"), CH), 0.35),
              ("trung điểm", lambda: toi(s, K, ve=[h["vach_K"]]), 0.5))
        # 27 "Vậy bê đê đi qua trung điểm của xê hát."
        doc_t(s, 27,
              (None, lambda: toi(s, (BD, "vang"), K) + trang.them(dong(r"Vậy $BD$ đi qua trung điểm của $CH$.", khung=True)), 0.8),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        nghi_canh(s)


# ================================================================ CẢNH 4 — Câu c (28–37)
VIS3 = VIS2 + ["OD", "BD", "K", "vach_K"]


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


def so_do(tren, day, co=30):
    n = {"S": nut((r"S_{\text{viên phân}}", r"= S_{\text{quạt } OBC} - S_{OBC}")),
         "L2": nut((r"S_{\text{quạt}}", r"= \dfrac{\pi R^2\cdot n^\circ}{360}"), ("S_{OBC}", r"= \tfrac12 OB\cdot CH")),
         "BOC": nut((r"\widehat{BOC}", r"= 60^\circ"), ly=r"$\triangle OBC$ đều (câu a)")}
    tang = ["S", "L2", "BOC", "DK"]
    d = MathTex(r"OB = R,\ CH = \dfrac{\sqrt3R}{2}\ \text{(câu a)}", font_size=co * 0.9, color=WHITE)
    n["DK"] = VGroup(d, SurroundingRectangle(d, color=VANG_DE, buff=0.1, stroke_width=1.8, corner_radius=0.05))
    rong = X1 - X0
    cao = [n[a].height for a in tang]
    k = min([1.0] + [rong / n[a].width for a in tang] + [(tren - day - 0.4 * (len(tang) - 1)) / sum(cao)])
    if k < 1:
        for v in n.values():
            v.scale(k)
        cao = [c * k for c in cao]
        print(f"[kiem] sơ đồ thu {k:.2f}")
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
        O, A, B, M, C, H = (h[k] for k in "OABMCH")
        BC, OB, OC, CH = (h[k] for k in ["BC", "OB", "OC", "CH"])
        vp, quat, cung = h["vienphan"], h["quat"], h["cungBC"]
        s.add(*[h[k] for k in VIS3])
        dau_b = dau_cau(*DAU_B)
        gach = gach_duoi(dau_b)
        cu = dung_trang(trang_cuoi_b(), gach.get_y() - 0.18)
        s.add(dau_b, gach, *cu.dong)
        dau = dau_cau(*DAU_C)
        gach_c = gach_duoi(dau)
        trang = Trang(gach_c.get_y() - 0.18, YG0)
        tOBC, gBOC = (h["tgOBC"], "vang"), (h["gocBOC"], "vang")
        # 28 "Câu xê. Trước hết, ta tô hình viên phân giới hạn bởi dây bê xê và cung nhỏ bê xê."
        doc_t(s, 28,
              (None, lambda: [FadeOut(VGroup(dau_b, *cu.dong), shift=UP * 0.2), Transform(gach, gach_c),
                              FadeOut(h["vach_K"]), FadeOut(h["K"])], 1.0),
              (None, lambda: [hien(dau)], 0.8),
              ("ta tô", lambda: [FadeIn(vp)], 0.6),
              ("dây bê xê", lambda: toi(s, (BC, "vang")), 0.35),
              ("cung nhỏ bê xê", lambda: toi(s, (BC, "vang"), (cung, "vang")), 0.5),
              (None, lambda: toi(s), 0.3))
        thu = dong(r"\textbf{Thử làm trước khi xem sơ đồ nhé!}", nhan=True)
        thu.align_to([X0, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.25, 0], UP)
        huong = dong(r"\textbf{Hướng làm:}", nhan=True)
        y1 = dong(r"Viên phân = ", r"quạt $OBC$", r" bỏ đi ", r"$\triangle OBC$", r"; cần $\widehat{BOC}$ (câu a).",
                  mau={1: VANG, 3: NGOC})
        hop = VGroup(huong, y1).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        hop.align_to([X0 + 0.06, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.37, 0], UP)
        khung_h = SurroundingRectangle(hop, color=NGOC, buff=0.12, stroke_width=2.4, corner_radius=0.06)
        # 29 "Thử làm trước khi xem sơ đồ nhé."
        doc_t(s, 29,
              (None, lambda: [hien(thu)], 0.8),
              (None, lambda: [Indicate(thu, color=VANG_DE, scale_factor=1.05)], 0.8))
        # 30 "Hình viên phân bằng hình quạt o bê xê bỏ đi tam giác o bê xê. Mấu chốt là số đo góc bê o xê, đã có từ câu a."
        doc_t(s, 30,
              (None, lambda: [FadeOut(thu, shift=UP * 0.2), Create(khung_h), hien(huong)], 0.7),
              ("hình quạt", lambda: [FadeOut(vp), FadeIn(quat), hien(y1)], 0.6),
              ("bỏ đi tam giác", lambda: [FadeOut(quat)] + toi(s, tOBC), 0.5),
              ("góc bê o xê", lambda: toi(s, gBOC), 0.4),
              (None, lambda: toi(s) + [FadeIn(vp)], 0.4))
        # ======== SƠ ĐỒ (1 trang, đọc chậm 0.85)
        tieu = dong(r"\textbf{Sơ đồ phân tích}", r" — diện tích viên phân", nhan=True)
        tieu.align_to([X0, 0, 0], LEFT).align_to([0, Y_DAU, 0], UP)
        n, mt, th = so_do(tieu.get_bottom()[1] - 0.25, YG0 + 0.05)

        def hn(*ks, mui_=()):
            return [hien(n[k]) for k in ks] + [GrowArrow(mt[x]) for x in mui_]

        # 31 "Diện tích viên phân bằng diện tích hình quạt o bê xê trừ diện tích tam giác o bê xê."
        doc_t(s, 31,
              (None, lambda: toi(s) + [FadeOut(VGroup(dau, gach, hop, khung_h), shift=UP * 0.2)], 0.8),
              (None, lambda: [hien(tieu)] + hn("S"), 0.7),
              ("tam giác o bê xê", lambda: toi(s, tOBC), 0.4))
        # 32 "Hình quạt cần số đo góc bê o xê, bằng sáu mươi độ vì tam giác o bê xê đều. Còn diện tích tam giác o bê xê tính từ đường cao xê hát."
        doc_t(s, 32,
              (None, lambda: toi(s) + [FadeOut(vp), FadeIn(quat)] + hn("L2", mui_=["L2>S"]), 0.7),
              ("sáu mươi độ", lambda: toi(s, gBOC) + hn("BOC", mui_=["BOC>L2"]), 0.6),
              ("đường cao xê hát", lambda: [FadeOut(quat)] + toi(s, tOBC, (CH, "vang")) + hn("DK", mui_=["DK>BOC"]), 0.6))
        len_ = ["DK>BOC", "BOC>L2", "L2>S"]
        # 33 "Nhìn vào sơ đồ, đi từ trên xuống giúp ta tìm ra hướng giải, còn đi từ dưới lên là cách ta trình bày."
        doc_t(s, 33,
              (None, lambda: toi(s), 0.3),
              ("từ trên xuống", lambda: [LaggedStart(*[Indicate(n[k][0], color=VANG_DE, scale_factor=1.05)
                                                        for k in th], lag_ratio=0.2)], 1.4),
              ("từ dưới lên", lambda: [LaggedStart(*[ShowPassingFlash(
                  mt[x].copy().set_color(VANG_DE).set_stroke(width=5), time_width=0.6) for x in len_], lag_ratio=0.25)], 1.5))
        sd = VGroup(tieu, *n.values(), *mt.values())
        # ======== GIẢI
        # 34 "Bây giờ ta trình bày từ dưới lên. Tam giác o bê xê đều, nên góc bê o xê bằng sáu mươi độ."
        doc_t(s, 34,
              (None, lambda: toi(s) + [FadeOut(sd, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)], 0.9),
              ("tam giác o bê xê đều", lambda: toi(s, tOBC) + trang.them(dong(r"$\triangle OBC$ đều $\Rightarrow \widehat{BOC} = 60^\circ$")), 0.7),
              ("góc bê o xê", lambda: toi(s, gBOC), 0.35))
        # 35 "Diện tích hình quạt o bê xê bằng pi rờ bình phương nhân sáu mươi, chia ba trăm sáu mươi, bằng pi rờ bình phương trên sáu."
        doc_t(s, 35,
              (None, lambda: toi(s) + [FadeIn(quat)] + trang.them(dong(
                  r"$S_{\text{quạt } OBC} = \dfrac{\pi R^2\cdot 60}{360} = \dfrac{\pi R^2}{6}$")), 0.8))
        # 36 "Diện tích tam giác o bê xê bằng một phần hai o bê nhân xê hát, bằng rờ bình phương căn ba trên bốn."
        doc_t(s, 36,
              (None, lambda: [FadeOut(quat)] + toi(s, tOBC) + trang.them(dong(
                  r"$S_{OBC} = \tfrac12 OB\cdot CH = \dfrac{\sqrt3R^2}{4}$")), 0.8),
              ("o bê nhân xê hát", lambda: toi(s, tOBC, OB, (CH, "vang")), 0.4))
        # 37 "Vậy diện tích hình viên phân bằng pi rờ bình phương trên sáu trừ rờ bình phương căn ba trên bốn, bằng hai pi trừ ba căn ba, tất cả nhân rờ bình phương, trên mười hai."
        doc_t(s, 37,
              (None, lambda: toi(s) + [FadeIn(vp)] + trang.them(dong(
                  r"$S_{\text{viên phân}} = S_{\text{quạt } OBC} - S_{OBC} = \dfrac{\pi R^2}{6} - \dfrac{\sqrt3R^2}{4}$"))
               + trang.them(dong(r"Vậy $S_{\text{viên phân}} = \dfrac{(2\pi - 3\sqrt3)R^2}{12}$.", khung=True)), 0.8),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)
