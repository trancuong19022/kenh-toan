r"""L9-B16-001 — bản DỌC trong khung TikTok (khung_tiktok.py), thử 2026-12-11. Dùng chung am-thanh\cau_NN.mp3 với bản ngang.

Thầy dặn (2026-12-11):
  • vẽ cạnh nào → cạnh đó SÁNG trong lúc vẽ (như lúc sáng 4 điểm cùng thuộc đường tròn) rồi trả về màu cũ;
  • Cảnh 1 vẽ HẾT hình của cả câu a, b, c (BD, CD, CE ⊥ BD, M, AM) để học sinh khỏi vẽ lại.
Bố cục: chữ trên (đề + a/b/c, cỡ chữ tự chọn lớn nhất vừa chỗ), hình dưới; mọi thứ trong vung_noi_dung() (né điểm mù TikTok).
Lệnh (trong thư mục này, R = ..\..\..\..\..\render.ps1):
  R l9_b16_001_tiktok.py -ql -canh 1 -cau 1,2,3,4,5,6
"""
import sys
from pathlib import Path

_p = Path(__file__).resolve().parent
while not (_p / "thu-vien" / "manim").is_dir() and _p.parent != _p:
    _p = _p.parent
sys.path.insert(0, str(_p / "thu-vien" / "manim"))

from manim import *
from manim_ultils import *                      # TexTemplate có gói vietnam
from loi_doc import *
from loi_doc import _gio, _so_play, _ghi_moc
from bo_cuc_ngang import cau_hinh_ngang
from hinh_phang import *
from phong_cach_mau5 import hien, DAI6
from khung_tiktok import dung_khung_tiktok, vung_noi_dung, vung_giai, ten_xuong_day, RONG_TT, CAO_TT
from hinh_3d import vach_bang                  # vạch bằng (dùng phap=OUT cho hình phẳng)

# ---------------------------------------------------------------- khung DỌC 1080×1920 (nháp -ql 270×480)
_cao_px = config.pixel_height                   # đọc TRƯỚC khi cau_hinh_ngang đổi
cau_hinh_ngang(__file__)                        # media dir, cache, LoiDoc (am-thanh cạnh file)
config.frame_size = (1080, 1920) if _cao_px >= 1080 else (270, 480)
config.frame_width, config.frame_height = RONG_TT, CAO_TT

X0, X1, Y0, Y1 = vung_noi_dung()                # x −3,0…2,5 · y ≈ −3,32…4,62
VANG_DE = ManimColor("#F0D838")

# ---------------------------------------------------------------- hình (tọa độ tự tính từ O, r, OA = K_OA·r)
# Thầy 2026-12-11: KHÔNG vẽ đúng OA = 2R (dữ kiện câu c) — khi đó trung điểm I của OA rơi đúng lên (O), hình trường hợp
# đặc biệt dễ làm HS hiểu sai câu a. Vẽ hình tổng quát; câu c dùng OA = 2R như dữ kiện.
R_ = 1.35
K_OA = 2.6
P_O = np.array([X0 + 0.15 + R_, Y0 + 0.1 + K_OA * R_ / 2, 0.0])   # đáy đường tròn (I) sát đáy vùng
P_A = P_O + RIGHT * K_OA * R_
P_I = (P_O + P_A) / 2                           # tâm đường tròn qua A, B, O, C (câu a)
R_I = K_OA * R_ / 2
Y_TRON_I_TREN = P_I[1] + R_I                    # mép trên đường tròn (I): chữ Cảnh 2 dừng trên đây
_OH = R_ ** 2 / (K_OA * R_)
_BH = np.sqrt(R_ ** 2 - _OH ** 2)
P_B = P_O + np.array([_OH, _BH, 0.0])
P_C = P_O + np.array([_OH, -_BH, 0.0])
P_H = P_O + np.array([_OH, 0.0, 0.0])
P_D = 2 * P_O - P_B                             # BD là đường kính
_u = normalize(P_D - P_B)
P_E = P_B + np.dot(P_C - P_B, _u) * _u          # chân đường cao từ C xuống BD
P_M = (P_C + P_E) / 2
Y_HINH_TREN = P_B[1] + 0.45                     # mép trên hình (nhãn B)


# Thầy 2026-12-11: ký hiệu góc vuông nhỏ lại (0,2 → 0,14) cho hình đỡ rối — cả ô vuông giữ trên hình lẫn ô sáng của GocSang.
A_VUONG = 0.14
R_GOC_B = 0.28                                  # thầy 2026-12-11: ký hiệu góc bằng nhau nhỏ lại (0,42 → 0,28)
import hinh_phang as _hp
_hp.CANH_VUONG = A_VUONG


def diem_hinh(k=K_OA, r=R_):
    """Các điểm của hình khi OA = k·R (O giữ nguyên). Cảnh 4 (câu c, OA = 2R): A trượt về k = 2, mọi điểm chạy theo."""
    pO = P_O.copy()
    pA = pO + RIGHT * k * r
    oh = r / k
    bh = np.sqrt(r ** 2 - oh ** 2)
    pB, pC, pH = pO + np.array([oh, bh, 0.0]), pO + np.array([oh, -bh, 0.0]), pO + np.array([oh, 0.0, 0.0])
    pD = 2 * pO - pB
    u = normalize(pD - pB)
    pE = pB + np.dot(pC - pB, u) * u
    pM = (pC + pE) / 2
    v = normalize(pA - pB)
    pK = pB + np.dot(pM - pB, v) * v                    # chân đường vuông góc từ M xuống AB (câu c)
    return dict(O=pO, A=pA, B=pB, C=pC, H=pH, D=pD, E=pE, M=pM, I=(pO + pA) / 2, K=pK), u


def hinh(dich=ORIGIN, k=K_OA, r=R_):
    """Toàn bộ hình (mọi câu). dich: dời cả hình (Cảnh 2: hình lên trên, lời giải bên dưới)."""
    d = np.asarray(dich, dtype=float)
    P, _u = diem_hinh(k, r)
    pO, pA, pB, pC, pH, pD, pE, pM, pI, pK = (P[c] + d for c in "OABCHDEMIK")
    R_I = k * r / 2
    h = {}
    h["O"] = Diem("O", pO, UL)
    h["A"] = Diem("A", pA, RIGHT)
    h["B"] = Diem("B", pB, normalize(pB - pO))
    h["C"] = Diem("C", pC, normalize(pC - pO))
    h["H"] = Diem("H", pH, UR)
    h["D"] = Diem("D", pD, normalize(pD - pO))
    n = np.array([-_u[1], _u[0], 0.0])
    h["E"] = Diem("E", pE, n * (1 if np.dot(n, pC - pE) < 0 else -1))
    h["M"] = Diem("M", pM, UP)
    h["(O)"] = duong_tron(h["O"], r)
    for t in ["AB", "AC", "OB", "OC", "OA", "BC", "BD", "CD", "CE", "AM"]:
        h[t] = doan(h[t[0]], h[t[1]])
    h["vuong_E"] = goc_vuong(h["E"], h["C"], h["B"], a=A_VUONG)
    h["vuong_B"] = goc_vuong(h["B"], h["O"], h["A"], a=A_VUONG)   # tiếp tuyến ⊥ bán kính tại tiếp điểm (thầy 2026-12-11)
    h["vuong_C"] = goc_vuong(h["C"], h["O"], h["A"], a=A_VUONG)
    # --- câu a: I trung điểm OA, trung tuyến BI, CI, đường tròn (I) nét đứt, vạch bằng, góc vuông tại H
    h["BI"] = doan(h["B"], pI)
    h["CI"] = doan(h["C"], pI)
    h["IO"], h["IA"] = doan(pI, h["O"]), doan(pI, h["A"])            # chỉ để sáng (nằm trên OA, không add)
    h["IB"], h["IC"] = h["BI"], h["CI"]
    h["(I)"] = duong_tron(pI, R_I)                                        # nét liền ẩn: chỉ để sáng
    h["I"] = Diem("I", pI, DOWN).nhan_tranh(h["OA"], h["BI"], h["CI"], h["(O)"], h["(I)"], h["BC"])
    h["(I)dut"] = DashedVMobject(duong_tron(pI, R_I), num_dashes=70).set_z_index(h["(O)"].z_index)
    h["vach_OI"] = VGroup(vach_bang(pO, pI, OUT, 1), vach_bang(pI, pA, OUT, 1))
    h["vach_AB"] = VGroup(vach_bang(pA, pB, OUT, 2), vach_bang(pA, pC, OUT, 2))
    h["vach_OB"] = VGroup(vach_bang(pO, pB, OUT, 3), vach_bang(pO, pC, OUT, 3))
    h["vuong_H"] = goc_vuong(h["H"], h["A"], h["B"], a=A_VUONG)
    # nhãn H, O nằm giữa nhiều nét (BI, CI, ô vuông H; đường tròn (I) đi qua O) → tự tìm chỗ trống
    h["H"].nhan_tranh(h["OA"], h["BC"], h["BI"], h["CI"], h["BD"], h["(O)"], h["vuong_H"])
    h["O"].nhan_tranh(h["OA"], h["OB"], h["OC"], h["BD"], h["(O)"], h["(I)"])
    h["gocB"] = GocSang(h["O"], h["B"], h["A"])
    h["gocC"] = GocSang(h["O"], h["C"], h["A"])
    h["tgB"] = HinhSang(h["O"], h["B"], h["A"], canh=[h["OB"], h["AB"], h["OA"]], to=0.42)   # tô kín như mẫu tgnt
    h["tgC"] = HinhSang(h["O"], h["C"], h["A"], canh=[h["OC"], h["AC"], h["OA"]], to=0.42)
    # nhãn M nằm giữa CE, AM, CD, BD → tự tìm chỗ trống (thầy 2026-12-11: M không chạm cạnh)
    h["M"].nhan_tranh(*(h[k] for k in ["CE", "AM", "CD", "BD", "BC", "OC", "(O)"]))
    # --- câu b: đoạn chỉ để sáng (nằm trên BD), góc, tam giác, cung giữ trên hình
    h["OD"], h["ED"] = doan(h["O"], h["D"]), doan(h["E"], h["D"])
    h["vuong_BCD"] = goc_vuong(h["C"], h["B"], h["D"], a=A_VUONG)          # góc nội tiếp chắn nửa đường tròn
    h["gocBCD"] = GocSang(h["B"], h["C"], h["D"])
    h["gocAOC"] = GocSang(h["A"], h["O"], h["C"], r=R_GOC_B)
    h["gocOCD"] = GocSang(h["O"], h["C"], h["D"], r=R_GOC_B)
    h["gocD"] = GocSang(h["C"], h["D"], h["O"], r=R_GOC_B)                 # ∠ODC = ∠CDE (E nằm trên DO)
    h["gocBOC"] = GocSang(h["B"], h["O"], h["C"], r=0.4)        # góc ở tâm (bọc ngoài ∠AOC)
    h["cungBC"] = cung(h["O"], h["B"], h["C"])                       # cung nhỏ BC (chỉ để sáng)
    h["gocACO"] = GocSang(h["A"], h["C"], h["O"])
    h["gocCED"] = GocSang(h["C"], h["E"], h["D"])
    h["tgACO"] = HinhSang(h["A"], h["C"], h["O"], canh=[h["AC"], h["OC"], h["OA"]], to=0.42)
    h["tgCED"] = HinhSang(h["C"], h["E"], h["D"], canh=[h["CE"], h["ED"], h["CD"]], to=0.42)
    h["tgBCD"] = HinhSang(h["B"], h["C"], h["D"], canh=[h["BC"], h["CD"], h["BD"]], to=0.42)
    h["tgOCD"] = HinhSang(h["O"], h["C"], h["D"], canh=[h["OC"], h["CD"], h["OD"]], to=0.42)
    h["cung_AOC"], h["cung_D"] = cung_goc(pA, pO, pC), cung_goc(pC, pD, pO)
    # --- câu c: K chân đường vuông góc từ M xuống AB; đoạn chỉ để sáng (nằm trên BC, BD, CE, AB)
    h["K"] = Diem("K", pK, UP)
    for t in ["BH", "HC", "BE", "EM", "MC", "BK", "AK"]:
        h[t] = doan(h[t[0]], h[t[1]])
    h["MK"] = doan(h["M"], h["K"])
    h["vuong_K"] = goc_vuong(h["K"], h["M"], h["B"], a=A_VUONG)
    h["K"].nhan_tranh(h["AB"], h["MK"], h["AM"], h["(O)"], h["vuong_K"])
    if k != K_OA:                                   # hình câu c: H, E, M né thêm các nét mới (MK, AM, EM…)
        nc = [h[t] for t in ["OA", "BC", "BD", "CD", "CE", "AM", "MK", "(O)", "vuong_H", "vuong_E"]]
        for p in "HEM":
            h[p].nhan_tranh(*nc)
    h["vach_BH"] = VGroup(vach_bang(pB, pH, OUT, 1), vach_bang(pH, pC, OUT, 1))
    h["vach_EM"] = VGroup(vach_bang(pE, pM, OUT, 2), vach_bang(pM, pC, OUT, 2))
    h["tgBCD_c"] = h["tgBCD"]
    h["tgBEMK"] = HinhSang(h["B"], h["E"], h["M"], h["K"], canh=[h["BE"], h["EM"], h["MK"], h["BK"]], to=0.42)
    h["tgAKM"] = HinhSang(h["A"], h["K"], h["M"], canh=[h["AK"], h["MK"], h["AM"]], to=0.42)
    return h


def cung_goc(P, Q, R, r=R_GOC_B):   # cùng bán kính cung sáng của GocSang: sáng lên thì trùng khít, không hai cung lệch nhau
    """Cung đánh dấu góc PQR (giữ trên hình sau khi chứng minh hai góc bằng nhau)."""
    a1 = np.arctan2(*(P - Q)[1::-1])
    a2 = np.arctan2(*(R - Q)[1::-1])
    g = (a2 - a1) % TAU
    if g > PI:
        a1, g = a2, TAU - g
    return Arc(radius=r, start_angle=a1, angle=g, arc_center=Q, stroke_width=1.8, color=WHITE)


# phần hình đã có ở cuối Cảnh 1 (thứ tự add) / phần của câu b, c (ẩn khi làm câu a)
VE_CANH1 = ["(O)", "AB", "AC", "OB", "OC", "OA", "BC", "BD", "CD", "CE", "AM", "vuong_B", "vuong_C", "vuong_E",
            "O", "A", "B", "C", "H", "D", "E", "M"]
CAU_BC = ["BD", "CD", "CE", "AM", "vuong_E", "D", "E", "M"]

# ---------------------------------------------------------------- chữ: đề + a/b/c, cỡ lớn nhất vừa chỗ
def _khoi_chu(co):
    em = f"{(X1 - X0) / (co / 28 * 0.2906):.1f}em"
    mp = "minipage}{" + em

    def cau(nhan, nd):
        """nd: chuỗi, hoặc list các phần (để tô màu riêng từng phần: t[1], t[2]…)."""
        nd = [nd] if isinstance(nd, str) else nd
        t = Tex(r"\raggedright\textbf{" + nhan + "}", " " + nd[0], *nd[1:], font_size=co, arg_separator="",
                tex_environment=mp, color=WHITE)
        t[0].set_color_by_gradient(*DAI6)
        return t

    de = Tex(r"\raggedright\textbf{Đề bài.}",
             r" Cho đường tròn $(O;R)$ và điểm $A$ nằm ngoài đường tròn.",
             r" Từ $A$ kẻ hai tiếp tuyến $AB$, $AC$ với $(O)$ ($B$, $C$ là các tiếp điểm).",
             r" Gọi $H$ là giao điểm của $OA$ và $BC$.",
             font_size=co, arg_separator="", tex_environment=mp, color=WHITE)
    de[0].set_color(VANG_DE)
    g = VGroup(de,
               cau("a)", r"Chứng minh bốn điểm $A$, $B$, $O$, $C$ cùng thuộc một đường tròn và $OA\perp BC$ tại $H$."),
               # tách hai vế để tô màu theo hình: cb[2] = AC·CD (vàng), cb[4] = CE·AO (đỏ); ~ và {…}: không ngắt dòng
               cau("b)", [r"Kẻ đường kính $BD$ của $(O)$. Vẽ đường cao $CE$ của $\triangle BCD$. Chứng minh ",
                          r"${AC\cdot CD}$", r"~$=$~", r"${CE\cdot AO}$", "."]),
               cau("c)", r"Gọi $M$ là trung điểm của $CE$. Tính $AM$ theo $R$, biết ${OA = 2R}$."))
    g.arrange(DOWN, buff=0.22, aligned_edge=LEFT).align_to([X0, 0, 0], LEFT).align_to([0, Y1, 0], UP)
    return g


def khoi_chu():
    for co in range(34, 19, -1):
        g = _khoi_chu(co)
        if g.get_bottom()[1] >= Y_HINH_TREN + 0.3 and g.get_right()[0] <= X1 + 0.02:
            print(f"[kiem] cỡ chữ đề = {co}")
            return g
    print("[kiem] chữ không vừa cả ở cỡ 20")
    return g


# ---------------------------------------------------------------- nhịp
def doc_b(sc, so, *nhip, nghi=None):
    """Như loi_doc.doc nhưng chia câu `so` thành NHIỀU NHỊP; nhịp = (hoạt cảnh | list | hàm trả list, run_time)."""
    if nghi is None:
        nghi = nghi_sau(so)
    t = LoiDoc.do_dai(so)
    bat_dau, anim = _gio(sc), _so_play(sc)
    if LoiDoc.co_file(so):
        r = sc.renderer
        if getattr(r, "skip_animations", False) and not getattr(r, "_original_skipping_status", True):
            r.skip_animations = False
        sc.add_sound(str(LoiDoc.file(so)))
    da = 0.0
    for a, rt in nhip:
        a = a() if callable(a) else a
        a = list(a) if isinstance(a, (list, tuple)) else [a]
        if a:
            sc.play(*a, run_time=rt)
            da += rt
    if da > t + 0.05:
        print(f"[kiem] câu {so}: các nhịp {da:.1f} s dài hơn câu đọc {t:.1f} s")
    dung_yen = _gio(sc)
    if t - da + nghi > 0:
        sc.wait(t - da + nghi)
    if bat_dau is not None:
        sc._het_tieng = bat_dau + t
    _ghi_moc(so, bat_dau, dung_yen, _gio(sc), type(sc).__name__, anim)


# ---------------------------------------------------------------- canh theo MỐC TỪNG CHỮ (am-thanh\moc_tu.json, tach_cau.py ghi)
import json, re, unicodedata


def _chuan(s):
    s = unicodedata.normalize("NFC", s).lower()
    return re.sub(r"[^\w\s]", " ", s).split()


_MOC = None


def moc_cau(so):
    """[(chữ, giây từ đầu câu)] của câu `so`; chưa có file mốc → rải đều theo độ dài câu."""
    global _MOC
    if _MOC is None:
        f = LoiDoc.thu_muc / "moc_tu.json"
        _MOC = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    if str(so) in _MOC:
        return [(w, t) for w, t in _MOC[str(so)]]
    tu = _chuan(re.sub(r"\[nghi:[\d.]+\]", "", LoiDoc.chu(so) or ""))
    d = LoiDoc.do_dai(so)
    return [(w, d * k / max(len(tu), 1)) for k, w in enumerate(tu)]


SOM = 0.08                                      # bắt đầu sáng trước chữ một chút (mắt kịp theo tai)


def doc_t(sc, so, *nhip, nghi=None):
    """Phát câu `so`; mỗi nhịp = (cụm chữ | None, hoạt cảnh | hàm trả list, run_time).
    Nhịp chạy ĐÚNG LÚC đọc tới cụm chữ (viết như loi-doc, vd "bê đê"); tìm lần lượt từ sau cụm trước. None = ngay."""
    if nghi is None:
        nghi = nghi_sau(so)
    t = LoiDoc.do_dai(so)
    bat_dau, anim = _gio(sc), _so_play(sc)
    if LoiDoc.co_file(so):
        r = sc.renderer
        if getattr(r, "skip_animations", False) and not getattr(r, "_original_skipping_status", True):
            r.skip_animations = False
        sc.add_sound(str(LoiDoc.file(so)))
    moc = moc_cau(so)
    tu = [w for w, _ in moc]
    tro, da = 0, 0.0
    for cum, a, rt in nhip:
        if cum is not None:
            c = _chuan(cum)
            k = next((i for i in range(tro, len(tu) - len(c) + 1) if tu[i:i + len(c)] == c), None)
            if k is None:
                print(f"[kiem] câu {so}: không thấy cụm '{cum}' trong lời đọc")
            else:
                tro = k + len(c)
                cho = moc[k][1] - SOM - da
                if cho > 0.02:
                    sc.wait(cho)
                    da += cho
                elif cho < -0.25:
                    print(f"[kiem] câu {so}: '{cum}' trễ {-cho:.2f} s (nhịp trước dài)")
        a = a() if callable(a) else a
        a = list(a) if isinstance(a, (list, tuple)) else [a]
        if a:
            sc.play(*a, run_time=rt)
            da += rt
    dung_yen = _gio(sc)
    if t - da + nghi > 0:
        sc.wait(t - da + nghi)
    if bat_dau is not None:
        sc._het_tieng = bat_dau + t
    _ghi_moc(so, bat_dau, dung_yen, _gio(sc), type(sc).__name__, anim)


def toi(sc, *moi, ve=(), ra=()):
    """Chuyển chỗ sáng sang `moi` (tắt mọi thứ đang sáng khác); ve = nét vẽ lúc này (sáng trong lúc vẽ),
    ra = điểm hiện lúc này. Gọi trong lambda. Màu riêng: truyền (vật, "vang") — vd hai vế đẳng thức hai màu
    (thầy 2026-12-11: AC·CD vàng, CE·AO đỏ). Mặc định đỏ."""
    vat = [m[0] if isinstance(m, tuple) else m for m in moi]
    mau = [m[1] if isinstance(m, tuple) else "do" for m in moi]
    cu = getattr(sc, "ds", [])                  # [(vật, màu)] đang sáng
    moi_ = list(zip(vat, mau))
    a = [Create(v) for v in ve] + [FadeIn(p, scale=0.5) for p in ra]
    # vật đổi màu (vd AC vàng → AC ngọc) cũng tắt rồi bật lại màu mới
    a += tat(*[v for v, m in cu if not any(v is x and m == mm for x, mm in moi_)])
    for v, m in moi_:
        if not any(v is x and m == mm for x, mm in cu):
            a += sang(v, mau=m)
    sc.ds = moi_
    return a


# ================================================================ CẢNH 1 — Đề + vẽ hết hình câu a, b, c (câu 01–06)
class Canh1(Scene):
    def construct(self):
        dung_khung_tiktok(self, lop=9)
        de, ca, cb, cc = khoi_chu()
        h = hinh()
        O, A, B, C, H, D, E, M = (h[k] for k in "OABCHDEM")
        tron, AB, AC, OB, OC, OA, BC, BD, CD, CE, AM = (
            h[k] for k in ["(O)", "AB", "AC", "OB", "OC", "OA", "BC", "BD", "CD", "CE", "AM"])
        s = self

        # 01 "Đề bài như sau. Cho đường tròn tâm o, bán kính e rờ, và điểm a nằm ngoài đường tròn."
        doc_t(s, 1,
              (None, [hien(VGroup(de[0], de[1]))], 1.0),
              ("tâm o", lambda: toi(s, O, ra=[O]), 0.4),
              ("bán kính", lambda: toi(s, tron, ve=[tron]), 1.0),
              ("điểm a", lambda: toi(s, A, ra=[A]), 0.4))
        # 02 "Từ a, kẻ hai tiếp tuyến a bê và a xê với đường tròn, bê và xê là các tiếp điểm."
        doc_t(s, 2,
              (None, lambda: [hien(de[2])] + toi(s), 0.4),
              ("a bê", lambda: toi(s, AB, ve=[AB], ra=[B]), 0.45),
              ("a xê", lambda: toi(s, AC, ve=[AC], ra=[C]), 0.45),
              ("đường tròn", lambda: toi(s, tron), 0.4),
              ("bê và xê là", lambda: toi(s, B, C), 0.4),
              # tiếp điểm → nối bán kính OB, OC + ký hiệu vuông góc (tiếp tuyến ⊥ bán kính), để HS nhận dạng
              ("tiếp điểm", lambda: toi(s, OB, OC, AB, AC,
                                        ve=[OB, OC, h["vuong_B"], h["vuong_C"]]), 0.7))
        # 03 "Gọi hát là giao điểm của o a và bê xê."
        doc_t(s, 3,
              (None, lambda: [hien(de[3])] + toi(s), 0.4),
              ("o a", lambda: toi(s, OA, ve=[OA]), 0.5),
              ("bê xê", lambda: toi(s, BC, ve=[BC]), 0.5),
              (None, lambda: toi(s, H, ra=[H]), 0.4),
              (None, lambda: toi(s), 0.4))
        # 04 "Câu a, chứng minh bốn điểm a, bê, o, xê cùng thuộc một đường tròn, và o a vuông góc với bê xê tại hát."
        doc_t(s, 4,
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
        # 05 "Câu bê, kẻ đường kính bê đê của đường tròn o. Vẽ đường cao xê e của tam giác bê xê đê.
        #     Chứng minh a xê nhân xê đê bằng xê e nhân a o."
        tg = HinhSang(B, C, D, canh=[BC, CD, BD])
        doc_t(s, 5,
              (None, [hien(cb)], 0.8),
              ("bê đê của", lambda: toi(s, BD, ve=[BD], ra=[D]), 0.6),
              ("xê e của", lambda: toi(s, CE, ve=[CE, h["vuong_E"]], ra=[E]), 0.6),
              ("tam giác", lambda: toi(s, CD, ve=[CD]), 0.4),
              (None, lambda: toi(s, tg), 0.4),
              # hai vế hai màu: AC·CD vàng, CE·AO đỏ (thầy 2026-12-11)
              # chữ trong đề đổi màu cùng lúc với hình
              ("a xê nhân", lambda: toi(s, (AC, "vang")) + [cb[2].animate.set_color(QUANG_MAU["vang"])], 0.35),
              ("xê đê bằng", lambda: toi(s, (AC, "vang"), (CD, "vang")), 0.35),
              ("xê e nhân", lambda: toi(s, (AC, "vang"), (CD, "vang"), CE) + [cb[4].animate.set_color(MAU_SANG)], 0.35),
              ("a o", lambda: toi(s, (AC, "vang"), (CD, "vang"), CE, OA), 0.35))
        # 06 "Câu xê, gọi mờ là trung điểm của xê e. Tính độ dài a mờ theo e rờ, biết o a bằng hai e rờ."
        doc_t(s, 6,
              (None, lambda: [hien(cc), cb[2].animate.set_color(WHITE), cb[4].animate.set_color(WHITE)] + toi(s), 0.8),
              ("mờ là", lambda: toi(s, M, ra=[M]), 0.4),
              ("xê e", lambda: toi(s, M, CE), 0.4),
              ("a mờ", lambda: toi(s, AM, ve=[AM]), 0.6),
              ("o a bằng", lambda: toi(s, OA), 0.4),
              (None, lambda: toi(s), 0.5))
        nghi_canh(self)

# ---------------------------------------------------------------- lời giải: dòng chữ + trang tự lật
CO_LG = 28                                      # cỡ chữ lời giải (màn dọc)
_EM_LG = f"{(X1 - X0) / (CO_LG / 28 * 0.2906):.1f}em"


def dong(*phan, nhan=False, khung=False, mau=None, co=CO_LG):
    """Một dòng lời giải (minipage vừa vùng chữ, tự xuống dòng). nhan=True: phần đầu là nhãn đậm chuyển sắc (mẫu 6).
    khung=True: khung VANG (kết luận); khung="ngoc": khung ngọc (Phương pháp, như mẫu tgnt).
    mau={i: màu}: tô phần thứ i (vd tên tam giác cùng màu với hình)."""
    t = Tex(r"\raggedright " + phan[0], *phan[1:], font_size=co, arg_separator="",
            tex_environment="minipage}{" + f"{(X1 - X0) / (co / 28 * 0.2906):.1f}em", color=WHITE)   # 2026-12-23: bề rộng theo cỡ chữ (co ≠ 28 trước đây tràn phải)
    if nhan:
        t[0].set_color_by_gradient(*DAI6)
    for i, m in (mau or {}).items():
        t[i].set_color(m)
    if khung:
        mk = QUANG_MAU["ngoc"] if khung == "ngoc" else VANG_DE
        return VGroup(t, SurroundingRectangle(t, color=mk, buff=0.1, stroke_width=2.4, corner_radius=0.06))
    return t


class Trang:
    """Cột lời giải tự lật trang: dòng mới đặt dưới dòng trước; không còn chỗ (thấp hơn `day`) → bỏ các dòng cũ
    (trừ dòng ghim), dồn dòng ghim lên đầu, dòng mới xuống dưới. them() trả list hoạt cảnh (lật + hiện dòng mới)."""

    def __init__(self, tren, day, khe=0.16):
        self.tren, self.day, self.khe = tren, day, khe
        self.dong, self.ghim = [], []
        self._y = None          # mép trên dòng kế tiếp (tính theo vị trí ĐÍCH, kể cả khi hoạt cảnh lật chưa chạy)

    def _xep(self, ds):
        y, an = self.tren, []
        for g in ds:
            dich = np.array([X0 - g.get_left()[0], y - g.get_top()[1], 0.0])
            if np.linalg.norm(dich) > 1e-3:
                an.append(g.animate.shift(dich))
            y -= g.height + self.khe
        return an, y

    def lat(self, giu=()):
        """Lật trang chủ động: chỉ giữ các dòng trong `giu` (+ dòng ghim)."""
        giu = [g for g in self.dong if g in self.ghim or any(g is x for x in giu)]
        an = [FadeOut(g) for g in self.dong if not any(g is x for x in giu)]
        a2, self._y = self._xep(giu)
        self.dong = giu
        return an + a2

    def them(self, m, ghim=False, hien_m=None):
        """hien_m: chỉ hiện các phần này của m lúc này (phần còn lại hiện sau, vd khung Phương pháp 2 nhịp)."""
        # 2026-12-17: lat(giu=…) rồi them() trong CÙNG một nhịp → dòng ghim chưa dời (animate chưa chạy) → trước đây
        # dòng mới rơi xuống dưới vị trí CŨ, để hở một khoảng trống. Nay lấy vị trí đích đã tính (self._y).
        y = self._y if self._y is not None else (self.dong[-1].get_bottom()[1] - self.khe if self.dong else self.tren)
        m.align_to([X0, 0, 0], LEFT).align_to([0, y, 0], UP)
        an = []
        if m.get_bottom()[1] < self.day:
            an = self.lat()
            _, y = self._xep(self.dong)
            m.align_to([0, y, 0], UP)
            if m.get_bottom()[1] < self.day:
                print(f"[kiem] dòng cao quá, vẫn không vừa trang: đáy {m.get_bottom()[1]:.2f} < {self.day:.2f}")
        self.dong.append(m)
        self._y = m.get_bottom()[1] - self.khe
        if ghim:
            self.ghim.append(m)
        return an + [hien(VGroup(*hien_m) if hien_m else m)]


# ================================================================ CẢNH 2 — Câu a (câu 07–22)
# Thầy 2026-12-11: trang mới — hình câu a LÊN TRÊN, lời giải BÊN DƯỚI; ẩn phần hình câu b, c (mở lại khi làm b, c);
# cách làm giữa HK1: trung tuyến ứng với cạnh huyền (I trung điểm OA). Màu: △OBA vàng / △OCA ngọc; AB = AC vàng / OB = OC đỏ.
DAU_A = r"\textbf{a)} Chứng minh $A, B, O, C$ cùng thuộc một đường tròn và $OA\perp BC$ tại $H$."


class Canh2(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        # bắt đầu giải (thầy 2026-12-11): tên kênh xuống góc dưới trái (điểm mù), hình lên sát thanh trên → thêm chỗ giải
        _, _, YG0, YG1 = vung_giai()
        # trạng thái cuối Cảnh 1
        chu1 = khoi_chu()
        h1 = hinh()
        ve1 = [h1[k] for k in VE_CANH1]
        s.add(chu1, *ve1)
        # bố cục mới: đề mục a) trên cùng → hình → lời giải
        # như mẫu tgnt: hình TRÊN CÙNG → đề mục câu (gạch chân) → Phương pháp (khung) → lời giải
        tren_hinh = YG1
        dich = np.array([0.0, tren_hinh - (Y_TRON_I_TREN + 0.05), 0.0])
        h = hinh(dich)
        O, A, B, C, H, I = (h[k] for k in "OABCHI")
        AB, AC, OB, OC, OA, BC, BI, CI, IO, IA = (h[k] for k in ["AB", "AC", "OB", "OC", "OA", "BC", "BI", "CI", "IO", "IA"])
        tron, tronI, tgB, tgC, gocB, gocC = (h[k] for k in ["(O)", "(I)", "tgB", "tgC", "gocB", "gocC"])
        dau = dong(r"\textbf{a)}", r" Chứng minh $A, B, O, C$ cùng thuộc một đường tròn và $OA\perp BC$ tại $H$.", nhan=True)
        dau.align_to([X0, 0, 0], LEFT).align_to([0, tren_hinh - 2 * R_I - 0.1 - 0.2, 0], UP)
        gach = Line([X0, 0, 0], [X1, 0, 0], stroke_width=1.6, color=WHITE, stroke_opacity=0.5)
        gach.next_to(dau, DOWN, buff=0.06).align_to([X0, 0, 0], LEFT)
        trang = Trang(gach.get_y() - 0.18, YG0)
        VANG, NGOC = QUANG_MAU["vang"], QUANG_MAU["ngoc"]
        pp = dong(r"\textbf{Phương pháp:}", r" tạo hai tam giác vuông có chung cạnh huyền",
                  r" $\Rightarrow$ tâm đường tròn là \textbf{trung điểm của cạnh huyền}.", nhan=True, khung="ngoc")

        def doi_canh():
            """Ẩn chữ Cảnh 1 + phần câu b, c; dời hình lên; rồi thay bằng bộ hình mới (cùng chỗ) cho sang/tắt."""
            con = [h1[k] for k in VE_CANH1 if k not in CAU_BC]
            return [FadeOut(chu1, shift=UP * 0.3), *[FadeOut(h1[k]) for k in CAU_BC],
                    *[m.animate.shift(dich) for m in con], ten_xuong_day(khung)]

        # 07 "Câu a. Để chứng minh bốn điểm a, bê, o, xê cùng thuộc một đường tròn, ta sẽ tạo ra hai tam giác vuông
        #     có chung cạnh huyền từ bốn điểm này."
        def thay_hinh():
            s.remove(*[h1[k] for k in VE_CANH1])
            s.add(*[h[k] for k in VE_CANH1 if k not in CAU_BC])
            return [hien(dau), Create(gach)]
        doc_t(s, 7,
              (None, doi_canh, 1.0),
              (None, thay_hinh, 0.7),
              ("bốn điểm", lambda: toi(s), 0.1),
              ("a", lambda: toi(s, A), 0.25),
              ("bê", lambda: toi(s, A, B), 0.25),
              ("o", lambda: toi(s, A, B, O), 0.25),
              ("xê", lambda: toi(s, A, B, O, C), 0.25),
              ("hai tam giác vuông", lambda: toi(s) + trang.them(pp, hien_m=[pp[0][0], pp[0][1], pp[1]]), 0.8))
        # 08 "Khi đó, tâm đường tròn đi qua bốn điểm chính là trung điểm của cạnh huyền."
        doc_t(s, 8,
              (None, [hien(pp[0][2])], 0.8))
        # 09 "Đó chính là tam giác o bê a và tam giác o xê a, với cạnh huyền chung là o a. Cùng đi chứng minh nhé."
        doc_t(s, 9,
              (None, lambda: trang.them(dong("Đó là ", r"$\triangle OBA$", " và ", r"$\triangle OCA$",
                                             r", cạnh huyền chung $OA$.", mau={1: VANG, 3: NGOC})), 0.8),
              ("tam giác o bê a", lambda: toi(s, (tgB, "vang")), 0.5),
              ("tam giác o xê a", lambda: toi(s, (tgB, "vang"), (tgC, "ngoc")), 0.5),
              ("chung là o a", lambda: toi(s, OA), 0.5),
              ("cùng đi", lambda: toi(s), 0.4))
        # 10 "Gọi i là trung điểm của o a."
        doc_t(s, 10,
              (None, lambda: trang.lat() + trang.them(dong(r"Gọi $I$ là trung điểm của $OA$.")), 0.8),
              ("i là", lambda: toi(s, I, ra=[I]), 0.4),
              ("trung điểm", lambda: toi(s, I, IO, IA, ve=[h["vach_OI"]]), 0.5))
        # 11 "Xét tam giác o bê a vuông tại bê, vì a bê là tiếp tuyến của đường tròn o, có:"
        # Thầy 2026-12-11 (mẫu to9-tgnt): nhắc tam giác → tô KÍN tam giác, giữ tô suốt lúc đang xét (11–13).
        tB = (tgB, "vang")
        doc_t(s, 11,
              (None, lambda: toi(s) + trang.them(
                  dong("Xét ", r"$\triangle OBA$", r" vuông tại $B$ ($AB$ là tiếp tuyến của $(O)$) có:",
                       mau={1: VANG})), 0.8),
              ("tam giác o bê a", lambda: toi(s, tB), 0.5),
              ("vuông tại bê", lambda: toi(s, tB, h["vuong_B"]), 0.4))   # ô vuông sáng (GocSang tắt kéo theo đỉnh của tam giác)
        # 12 "bê i là đường trung tuyến ứng với cạnh huyền o a."
        doc_t(s, 12,
              (None, lambda: toi(s, tB) + trang.them(dong(r"$BI$ là đường trung tuyến ứng với cạnh huyền $OA$")), 0.7),
              ("bê i", lambda: toi(s, tB, BI, ve=[BI]), 0.6))
        # 13 "Suy ra bê i bằng i o bằng i a bằng một phần hai o a."
        doc_t(s, 13,
              (None, lambda: toi(s, tB) + trang.them(dong(r"$\Rightarrow BI = IO = IA = \dfrac{1}{2}OA$ \hfill (1)")), 0.7),
              ("bê i bằng", lambda: toi(s, tB, BI), 0.3),
              ("i o bằng", lambda: toi(s, tB, BI, IO), 0.3),
              ("i a bằng", lambda: toi(s, tB, BI, IO, IA), 0.3),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        # 14 "Tương tự, xét tam giác o xê a vuông tại xê, vì a xê là tiếp tuyến của đường tròn o, có:"
        tC = (tgC, "ngoc")
        doc_t(s, 14,
              (None, lambda: trang.them(
                  dong("Xét ", r"$\triangle OCA$", r" vuông tại $C$ ($AC$ là tiếp tuyến của $(O)$) có:",
                       mau={1: NGOC})), 0.8),
              ("tam giác o xê a", lambda: toi(s, tC), 0.5),
              ("vuông tại xê", lambda: toi(s, tC, h["vuong_C"]), 0.4))
        # 15 "xê i là đường trung tuyến ứng với cạnh huyền o a."
        doc_t(s, 15,
              (None, lambda: toi(s, tC) + trang.them(dong(r"$CI$ là đường trung tuyến ứng với cạnh huyền $OA$")), 0.7),
              ("xê i", lambda: toi(s, tC, CI, ve=[CI]), 0.6))
        # 16 "Suy ra xê i bằng i o bằng i a bằng một phần hai o a."
        doc_t(s, 16,
              (None, lambda: toi(s, tC) + trang.them(dong(r"$\Rightarrow CI = IO = IA = \dfrac{1}{2}OA$ \hfill (2)")), 0.7),
              ("xê i bằng", lambda: toi(s, tC, CI), 0.3),
              ("i o bằng", lambda: toi(s, tC, CI, IO), 0.3),
              ("i a bằng", lambda: toi(s, tC, CI, IO, IA), 0.3),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.4))
        # 17 "Từ một và hai, suy ra i a bằng i bê bằng i o bằng i xê."
        doc_t(s, 17,
              (None, lambda: trang.them(dong(r"Từ (1), (2) $\Rightarrow IA = IB = IO = IC$")), 0.7),
              ("i a bằng", lambda: toi(s, IA), 0.3),
              ("i bê bằng", lambda: toi(s, IA, BI), 0.3),
              ("i o bằng", lambda: toi(s, IA, BI, IO), 0.3),
              ("i xê", lambda: toi(s, IA, BI, IO, CI), 0.3))
        # 18 "Vậy bốn điểm a, bê, o, xê cùng thuộc đường tròn tâm i, bán kính một phần hai o a."
        ket1 = dong(r"Vậy $A, B, O, C$ cùng thuộc đường tròn tâm $I$, bán kính $\dfrac{1}{2}OA$.", khung=True)
        doc_t(s, 18,
              (None, lambda: toi(s) + trang.them(ket1), 0.8),
              ("bốn điểm", lambda: toi(s), 0.1),
              ("a", lambda: toi(s, A), 0.25),
              ("bê", lambda: toi(s, A, B), 0.25),
              ("o", lambda: toi(s, A, B, O), 0.25),
              ("xê", lambda: toi(s, A, B, O, C), 0.25),
              ("đường tròn tâm i", lambda: toi(s, I, tronI, ve=[h["(I)dut"]]), 1.0),
              (None, lambda: toi(s), 0.5))
        # ---- Ý 2 (thầy 2026-12-11): chứng minh bằng ĐƯỜNG TRUNG TRỰC; xóa hình ý 1 (đường tròn (I), BI, CI, I, vạch);
        #      giới thiệu PHƯƠNG PHÁP trước.
        pp2 = dong(r"\textbf{Phương pháp:}", r" chứng minh $OA$ là \textbf{đường trung trực} của $BC$.",
                   nhan=True, khung="ngoc")
        y1 = [h["(I)dut"], BI, CI, I, h["vach_OI"]]
        # 19 "Ý tiếp theo, để chứng minh o a vuông góc với bê xê, ta chứng minh o a là đường trung trực của bê xê."
        doc_t(s, 19,
              (None, lambda: toi(s) + [FadeOut(v) for v in y1] + trang.lat() + trang.them(pp2), 0.9),
              ("o a vuông", lambda: toi(s, OA), 0.35),
              ("bê xê ta", lambda: toi(s, OA, BC), 0.35),
              ("đường trung trực", lambda: [], 0.1),
              (None, lambda: toi(s), 0.4))
        AB_, AC_ = (AB, "vang"), (AC, "vang")
        # Thầy 2026-12-11: ý 2 chỉ cần OB = OC, AB = AC ⇒ trung trực ⇒ vuông góc.
        # 20 "Ta có o bê bằng o xê, cùng bằng bán kính."
        doc_t(s, 20,
              (None, lambda: trang.them(dong(r"Ta có: $OB = OC$ (cùng bằng bán kính)")), 0.7),
              ("o bê bằng", lambda: toi(s, OB), 0.35),
              ("o xê", lambda: toi(s, OB, OC, ve=[h["vach_OB"]]), 0.4))
        # 21 "a bê bằng a xê, tính chất hai tiếp tuyến cắt nhau."
        doc_t(s, 21,
              (None, lambda: trang.them(dong(r"$AB = AC$ (tính chất hai tiếp tuyến cắt nhau)")), 0.8),
              ("a bê bằng", lambda: toi(s, OB, OC, AB_), 0.35),
              ("a xê", lambda: toi(s, OB, OC, AB_, AC_, ve=[h["vach_AB"]]), 0.4))
        # 22 "Suy ra o a là đường trung trực của bê xê."
        doc_t(s, 22,
              (None, lambda: trang.them(dong(r"$\Rightarrow OA$ là đường trung trực của $BC$")), 0.7),
              ("o a là", lambda: toi(s, OA), 0.4),
              ("bê xê", lambda: toi(s, OA, BC), 0.4))
        # 23 "Vậy o a vuông góc với bê xê tại hát."
        doc_t(s, 23,
              (None, lambda: trang.them(dong(r"$\Rightarrow OA \perp BC$ tại $H$.", khung=True)), 0.8),
              ("o a vuông", lambda: toi(s, OA), 0.35),
              ("bê xê tại", lambda: toi(s, OA, BC), 0.35),
              ("hát", lambda: toi(s, OA, BC, H, ve=[h["vuong_H"]]), 0.5),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)

# ================================================================ CẢNH 3 — Câu b (câu 24–38)
# Thầy 2026-12-11: ∠BCD = 90° là GÓC NỘI TIẾP CHẮN NỬA ĐƯỜNG TRÒN; OA ∥ CD → ∠AOC = ∠OCD = ∠ODC → △ACO ∽ △CED (g.g).
# Màu: AC·CD vàng, CE·AO đỏ (như Cảnh 1); △ACO vàng, △CED ngọc (tô kín); góc sáng đỏ.
class Canh3(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)          # tên kênh đã ở đáy (từ Cảnh 2)
        _, _, YG0, YG1 = vung_giai()
        VANG, NGOC, DO_ = QUANG_MAU["vang"], QUANG_MAU["ngoc"], MAU_SANG
        dich = np.array([0.0, YG1 - (Y_TRON_I_TREN + 0.05), 0.0])
        h = hinh(dich)
        O, A, B, C, H, D, E = (h[k] for k in "OABCHDE")
        AB, AC, OB, OC, OA, BC, BD, CD, CE, OD = (h[k] for k in ["AB", "AC", "OB", "OC", "OA", "BC", "BD", "CD", "CE", "OD"])
        tA, tC = (h["tgACO"], "vang"), (h["tgCED"], "ngoc")
        gAOC, gOCD, gD = h["gocAOC"], h["gocOCD"], h["gocD"]
        # ---- trạng thái cuối Cảnh 2 (dựng lại y hệt)
        s.add(*[h[k] for k in VE_CANH1 if k not in CAU_BC], h["vach_AB"], h["vach_OB"], h["vuong_H"])
        dau_a = dong(r"\textbf{a)}", r" Chứng minh $A, B, O, C$ cùng thuộc một đường tròn và $OA\perp BC$ tại $H$.", nhan=True)
        dau_a.align_to([X0, 0, 0], LEFT).align_to([0, YG1 - 2 * R_I - 0.1 - 0.2, 0], UP)
        gach = Line([X0, 0, 0], [X1, 0, 0], stroke_width=1.6, color=WHITE, stroke_opacity=0.5)
        gach.next_to(dau_a, DOWN, buff=0.06).align_to([X0, 0, 0], LEFT)
        cu = Trang(gach.get_y() - 0.18, YG0)
        for m in [dong(r"\textbf{Phương pháp:}", r" chứng minh $OA$ là \textbf{đường trung trực} của $BC$.",
                       nhan=True, khung="ngoc"),
                  dong(r"Ta có: $OB = OC$ (cùng bằng bán kính)"),
                  dong(r"$AB = AC$ (tính chất hai tiếp tuyến cắt nhau)"),
                  dong(r"$\Rightarrow OA$ là đường trung trực của $BC$"),
                  dong(r"$\Rightarrow OA \perp BC$ tại $H$.", khung=True)]:
            cu.them(m)
        s.add(dau_a, gach, *cu.dong)
        # ---- bố cục câu b
        dau = dong(r"\textbf{b)}", r" Chứng minh ", r"$AC\cdot CD$", r"$\;=\;$", r"$CE\cdot AO$", ".", nhan=True)
        dau.align_to([X0, 0, 0], LEFT).align_to(dau_a, UP)
        gach_b = gach.copy().next_to(dau, DOWN, buff=0.06).align_to([X0, 0, 0], LEFT)
        trang = Trang(gach_b.get_y() - 0.18, YG0)
        pp = dong(r"\textbf{Phương pháp:}", r" đẳng thức tích $\Rightarrow$ tỉ lệ thức $\Rightarrow$ chứng minh"
                  r" \textbf{hai tam giác đồng dạng}.", nhan=True, khung="ngoc")
        an_cu = [h["vach_AB"], h["vach_OB"]]

        def mo_cau_b():
            return ([FadeOut(VGroup(dau_a, *cu.dong), shift=UP * 0.2)] + [FadeOut(v) for v in an_cu]
                    + [Transform(gach, gach_b)])

        # 24 "Câu bê. Để chứng minh a xê nhân xê đê bằng xê e nhân a o, ta đưa đẳng thức tích về tỉ lệ thức,
        #     rồi chứng minh hai tam giác đồng dạng."
        doc_t(s, 24,
              (None, mo_cau_b, 0.8),
              (None, lambda: [hien(dau)] + toi(s, BD, CD, CE, ve=[BD, CD, CE]) + [FadeIn(D, E, h["vuong_E"])], 1.0),
              ("a xê nhân", lambda: toi(s, (AC, "vang"), (CD, "vang")) + [dau[2].animate.set_color(VANG)], 0.4),
              ("xê e nhân", lambda: toi(s, (AC, "vang"), (CD, "vang"), CE, OA) + [dau[4].animate.set_color(DO_)], 0.4),
              ("tỉ lệ thức", lambda: toi(s) + trang.them(pp), 0.8))
        # 25 "Ta có a xê nhân xê đê bằng xê e nhân a o, tương đương a xê trên xê e bằng a o trên xê đê."
        doc_t(s, 25,
              (None, lambda: trang.them(dong(r"$AC\cdot CD$", r"$\;=\;$", r"$CE\cdot AO$",
                                             r"$\;\Leftrightarrow\;\dfrac{AC}{CE} = \dfrac{AO}{CD}$",
                                             mau={0: VANG, 2: DO_})), 0.8),
              ("a xê nhân", lambda: toi(s, (AC, "vang"), (CD, "vang")), 0.35),
              ("xê e nhân", lambda: toi(s, (AC, "vang"), (CD, "vang"), CE, OA), 0.35),
              ("a xê trên", lambda: toi(s, (AC, "vang"), (CE, "ngoc")), 0.35),
              ("a o trên", lambda: toi(s, (AC, "vang"), (CE, "ngoc"), (OA, "vang"), (CD, "ngoc")), 0.35),
              (None, lambda: toi(s), 0.4))
        # 26 "a xê và a o nằm trong tam giác a xê o, còn xê e và xê đê nằm trong tam giác xê e đê.
        #     Vậy ta cần chứng minh hai tam giác này đồng dạng."
        doc_t(s, 26,
              (None, lambda: trang.them(dong(r"$\Rightarrow$ Cần chứng minh ", r"$\triangle ACO$", r" $\backsim$ ",
                                             r"$\triangle CED$", mau={1: VANG, 3: NGOC})), 0.8),
              ("a xê và", lambda: toi(s, (AC, "vang"), (OA, "vang")), 0.35),
              ("tam giác a xê o", lambda: toi(s, tA), 0.45),
              ("xê e và", lambda: toi(s, tA, (CE, "ngoc"), (CD, "ngoc")), 0.35),
              ("tam giác xê e đê", lambda: toi(s, tA, tC), 0.45),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.4))
        # 27–29 (thầy 2026-12-11, mở lại Cảnh 3): ∠CDE = ∠AOC nhanh hơn — góc nội tiếp & góc ở tâm cùng chắn cung BC,
        #       OA phân giác ∠BOC: cùng bằng ½∠BOC. Màu: ∠BDC, ∠AOC vàng; ∠BOC ngọc; cung BC ngọc.
        gBOC, cBC = h["gocBOC"], h["cungBC"]
        # 27 "Ta có góc bê đê xê bằng một phần hai góc bê o xê, góc nội tiếp và góc ở tâm cùng chắn cung bê xê."
        doc_t(s, 27,
              (None, lambda: toi(s) + trang.lat() + trang.them(dong(r"Ta có $\widehat{BDC} = \dfrac{1}{2}\widehat{BOC}$",
                                                      r" (góc nội tiếp và góc ở tâm cùng chắn cung $BC$)")), 0.8),
              ("góc bê đê xê", lambda: toi(s, (gD, "vang")), 0.4),
              ("góc bê o xê", lambda: toi(s, (gD, "vang"), (gBOC, "ngoc")), 0.4),
              ("cung bê xê", lambda: toi(s, (gD, "vang"), (gBOC, "ngoc"), (cBC, "ngoc")), 0.45))
        # 28 "Mà o a là tia phân giác của góc bê o xê, theo tính chất hai tiếp tuyến cắt nhau."
        #    (thầy 2026-12-11: nêu lý do phân giác trước rồi mới suy ra ½∠BOC)
        doc_t(s, 28,
              (None, lambda: toi(s) + trang.them(dong(r"Mà $OA$ là tia phân giác của $\widehat{BOC}$",
                                                      r" (tính chất hai tiếp tuyến cắt nhau)")), 0.8),
              ("o a là", lambda: toi(s, OA), 0.4),
              ("góc bê o xê", lambda: toi(s, OA, (gBOC, "ngoc")), 0.4),
              ("hai tiếp tuyến", lambda: toi(s, OA, (gBOC, "ngoc"), (AB, "vang"), (AC, "vang")), 0.4))
        # 29 "Suy ra góc a o xê bằng một phần hai góc bê o xê."
        doc_t(s, 29,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow \widehat{AOC} = \dfrac{1}{2}\widehat{BOC}$")), 0.7),
              ("góc a o xê", lambda: toi(s, (gAOC, "vang")), 0.4),
              ("góc bê o xê", lambda: toi(s, (gAOC, "vang"), (gBOC, "ngoc")), 0.4))
        # 30 "Do đó góc a o xê bằng góc xê đê e."
        doc_t(s, 30,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow \widehat{AOC} = \widehat{CDE}$", khung=True)), 0.8),
              ("góc a o xê", lambda: toi(s, (gAOC, "vang"), ve=[h["cung_AOC"]]), 0.45),
              ("góc xê đê e", lambda: toi(s, (gAOC, "vang"), (gD, "vang"), ve=[h["cung_D"]]), 0.45),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.4))
        # 31–34 (thầy 2026-12-11): KHÔNG tô hai tam giác; chỉ tô cặp góc: góc vuông = góc vuông (ngọc),
        #       ∠AOC = ∠CDE (vàng) — chữ cùng màu với góc.
        gV = [(h["gocACO"], "ngoc"), (h["gocCED"], "ngoc")]
        gY = [(gAOC, "vang"), (gD, "vang")]
        # 31 "Xét tam giác a xê o và tam giác xê e đê có:"
        doc_t(s, 31,
              (None, lambda: toi(s) + trang.lat() + trang.them(dong(r"Xét ", r"$\triangle ACO$", r" và ", r"$\triangle CED$",
                                                                    r" có:")), 0.8))
        # 32 "góc a xê o bằng góc xê e đê bằng chín mươi độ, vì a xê là tiếp tuyến và xê e là đường cao;"
        doc_t(s, 32,
              (None, lambda: trang.them(dong(r"$\widehat{ACO} = \widehat{CED} = 90^\circ$", mau={0: NGOC})), 0.7),
              ("góc a xê o", lambda: toi(s, gV[0]), 0.4),
              ("góc xê e đê", lambda: toi(s, *gV), 0.4))
        # 33 "góc a o xê bằng góc xê đê e, chứng minh trên."
        doc_t(s, 33,
              (None, lambda: trang.them(dong(r"$\widehat{AOC} = \widehat{CDE}$", r" (chứng minh trên)", mau={0: VANG})), 0.7),
              ("góc a o xê", lambda: toi(s, *gV, gY[0]), 0.4),
              ("góc xê đê e", lambda: toi(s, *gV, *gY), 0.4))
        # 34 "Suy ra tam giác a xê o đồng dạng với tam giác xê e đê, theo trường hợp góc góc."
        doc_t(s, 34,
              (None, lambda: trang.them(dong(r"$\Rightarrow \triangle ACO \backsim \triangle CED$ (g.g)")), 0.8),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.4))
        # 35 "Suy ra a xê trên xê e bằng a o trên xê đê."  (thầy 2026-12-11): dòng 1 = tỉ số đồng dạng (ghi chú),
        #     xuống dòng → tỉ lệ cần tìm; câu 40 → tích.
        doc_t(s, 35,
              (None, lambda: trang.them(dong(r"$\Rightarrow \dfrac{AC}{CE} = \dfrac{CO}{ED} = \dfrac{AO}{CD}$",
                                             r" (tỉ số đồng dạng)")), 0.7),
              ("a xê trên", lambda: toi(s, (AC, "vang"), (CE, "ngoc"))
               + trang.them(dong(r"$\Rightarrow \dfrac{AC}{CE} = \dfrac{AO}{CD}$")), 0.5),
              ("a o trên", lambda: toi(s, (AC, "vang"), (CE, "ngoc"), (OA, "vang"), (CD, "ngoc")), 0.35))
        # 36 "Vậy a xê nhân xê đê bằng xê e nhân a o."
        doc_t(s, 36,
              (None, lambda: toi(s) + trang.them(dong(r"Vậy ", r"$AC\cdot CD$", r"$\;=\;$", r"$CE\cdot AO$", r".",
                                                      khung=True, mau={1: VANG, 3: DO_})), 0.8),
              ("a xê nhân", lambda: toi(s, (AC, "vang"), (CD, "vang")), 0.35),
              ("xê e nhân", lambda: toi(s, (AC, "vang"), (CD, "vang"), CE, OA), 0.35),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)

# ================================================================ CẢNH 4 — Câu c (câu 37–64)
# Thầy 2026-12-14 (quy tắc MỌI câu c): VẼ ĐỦ HÌNH (37–38) → SƠ ĐỒ TƯ DUY phân tích ngược 9 tầng (39–45; mỗi nút = công thức
# + dòng lý do nhỏ, mũi tên hướng LÊN, không khoanh/ngoặc) → GIẢI từ dưới lên (46–61, như bản đã duyệt).
# Đầu cảnh A TRƯỢT về đúng OA = 2R (câu c không dùng I nên không lo trường hợp đặc biệt). Lúc dựng sơ đồ hình THU NHỎ
# (dựng hình thứ hai bán kính R_S rồi Transform, như lúc A trượt — không scale vì HinhSang/GocSang dựng sẵn theo tọa độ).
VIS3 = [k for k in VE_CANH1 if k not in ("AM", "M")] + ["vuong_H"]      # hình cuối Cảnh 3
VIS4 = VIS3 + ["AM", "MK", "vuong_K", "M", "K"]                          # hình câu c (đủ nét phụ)


def nut(*ct, ly=None, vang=0, co=27):
    """Nút sơ đồ: công thức (MathTex, phần `vang` = đại lượng cần tìm tô vàng) + dòng lý do nhỏ nghiêng ngay dưới."""
    f = MathTex(*ct, font_size=co, color=WHITE)
    if vang is not None:
        f[vang].set_color(VANG_DE)
    if not ly:
        return VGroup(f)
    l = Tex(r"\textit{" + ly + "}", font_size=co * 0.7, color=WHITE).set_opacity(0.78)
    l.next_to(f, DOWN, buff=0.06)
    return VGroup(f, l)


def mui(con, cha, **kw):
    """Mũi tên hướng LÊN từ nút con (dưới) tới nút cha (trên)."""
    a = con.get_top() + UP * 0.03
    b = cha.get_bottom() + DOWN * 0.03
    return Arrow(a, b, buff=0, stroke_width=2.2, tip_length=0.11, max_tip_length_to_length_ratio=0.3,
                 max_stroke_width_to_length_ratio=20, color=WHITE, **kw).set_opacity(0.85)


def so_do(x0, x1, tren, day):
    """Dựng 9 tầng nút (chưa add). Trả (n: dict nút, m: dict mũi tên, cao: hệ số thu)."""
    n = {
        "AM": nut("AM^2", "= AK^2 + MK^2", ly=r"$\triangle AKM$ vuông tại $K$"),
        "AK": nut("AK", "= AB - BK", ly=r"$K\in AB$"),
        "MK": nut("MK", "= BE", ly=r"$BEMK$ hình chữ nhật"),
        "BK": nut("BK", "= EM = \\tfrac{1}{2}CE", ly=r"$M$ trung điểm $CE$"),
        "BE": nut("BE", "= BD - DE", ly=r"$E\in BD$"),
        "CE": nut("CE", "= \\dfrac{AC\\cdot CD}{AO}", ly=r"câu b"),
        "DE": nut("DE", "= \\dfrac{CD^2}{BD}", ly=r"hệ thức lượng"),
        "CD": nut("CD^2", "= BD^2 - BC^2", ly=r"$\triangle BCD$ vuông tại $C$"),
        "BC": nut("BC", "= 2BH", ly=r"$H$ trung điểm $BC$"),
        "BH": nut("BH", "\\cdot OA = OB\\cdot AB", ly=r"hệ thức lượng $\triangle OBA$"),
        "AB": nut("AB^2", "= OA^2 - OB^2", ly=r"$\triangle OBA$ vuông tại $B$"),
        "DK": nut("OA = 2R,\\ OB = R,\\ BD = 2R", vang=None),
    }
    n["DK"] = VGroup(n["DK"][0], SurroundingRectangle(n["DK"][0], color=VANG_DE, buff=0.08, stroke_width=1.6,
                                                      corner_radius=0.05))
    tang = [["AM"], ["AK", "MK"], ["BK", "BE"], ["CE", "DE"], ["CD"], ["BC"], ["BH"], ["AB"], ["DK"]]
    LANE = x0 + 0.07                                     # làn mũi tên dài AB → AK (mép trái)
    L = x0 + 0.24
    rong = x1 - L
    # thu cả sơ đồ nếu cao/rộng quá
    cao_t = [max(n[k].height for k in t) for t in tang]
    k_thu = min(1.0, (tren - day - 0.3 * (len(tang) - 1)) / sum(cao_t),     # khe tầng ≥ 0,3: mũi tên đứng, không cắt chữ
                rong / max(n["BK"].width + n["BE"].width + 0.3, n["CE"].width + n["DE"].width + 0.3,
                           n["AK"].width + n["MK"].width + 0.3))
    if k_thu < 1:
        for v in n.values():
            v.scale(k_thu)
        cao_t = [c * k_thu for c in cao_t]
        print(f"[kiem] sơ đồ thu {k_thu:.2f}")
    khe = (tren - day - sum(cao_t)) / (len(tang) - 1)
    xm = (L + x1) / 2
    y = tren
    for t, c in zip(tang, cao_t):
        yc = y - c / 2
        for k in t:
            n[k].set_y(yc)
        y -= c + khe
    # cột: trái (AK, AB) sát làn; phải (MK, BE, DE) sát mép phải; giữa (AM, CD, BC, BH, DK)
    n["AK"].align_to([L, 0, 0], LEFT)
    n["AB"].align_to([L, 0, 0], LEFT)
    for k in ["MK", "BE", "DE"]:
        n[k].align_to([x1, 0, 0], RIGHT)
    n["BK"].align_to([L + 0.5, 0, 0], LEFT)
    n["CE"].set_x(n["BK"].get_x())
    for k in ["AM", "CD", "BC", "BH"]:
        n[k].set_x(xm + 0.25)
    n["DK"].set_x(n["AB"].get_x())
    if n["AB"].get_right()[0] > n["BH"].get_left()[0] - 0.1 and n["DK"].get_left()[0] < L:
        n["DK"].align_to([L, 0, 0], LEFT)
    m = {}
    for con, cha in [("AK", "AM"), ("MK", "AM"), ("BK", "AK"), ("BE", "MK"), ("CE", "BK"), ("DE", "BE"),
                     ("CD", "CE"), ("CD", "DE"), ("BC", "CD"), ("BH", "BC"), ("AB", "BH"), ("DK", "AB")]:
        m[con + ">" + cha] = mui(n[con], n[cha])
    # mũi tên dài AB → AK theo làn trái (gấp khúc, đầu mũi tên vào cạnh trái AK)
    yA, yK = n["AB"].get_y(), n["AK"].get_y()
    lan = VMobject(stroke_width=2.2, stroke_color=WHITE, stroke_opacity=0.85, fill_opacity=0).set_points_as_corners(
        [[L - 0.03, yA, 0], [LANE, yA, 0], [LANE, yK, 0], [L - 0.14, yK, 0]])
    dau = ArrowTriangleFilledTip(length=0.11, width=0.11, color=WHITE).set_opacity(0.85)
    dau.move_to([L - 0.085, yK, 0])
    m["AB>AK"] = VGroup(lan, dau)
    return n, m


class Canh4(Scene):
    def construct(self):
        s = self
        khung = dung_khung_tiktok(s, lop=9)
        khung[2].become(ten_xuong_day(khung).target_mobject)
        _, _, YG0, YG1 = vung_giai()
        VANG, NGOC, DO_ = QUANG_MAU["vang"], QUANG_MAU["ngoc"], MAU_SANG
        dich = np.array([0.0, YG1 - (Y_TRON_I_TREN + 0.05), 0.0])
        h1 = hinh(dich)                                 # OA = 2,6R (Cảnh 1–3)
        # OA = 2R (câu c): A gần O hơn → phóng to cho đầy bề ngang (r 1,35 → R_C), O sát mép trái, B sát mép trên
        R_C = 1.6
        bh_c = R_C * np.sqrt(3) / 2
        o_c = np.array([X0 + 0.15 + R_C, YG1 - 0.45 - bh_c, 0.0])
        h = hinh(o_c - P_O, k=2.0, r=R_C)
        y_dau_c = o_c[1] - bh_c - 0.62
        # hình NHỎ lúc dựng sơ đồ (0,75), căn giữa bề ngang
        R_S = 1.2
        bh_s = R_S * np.sqrt(3) / 2
        o_s = np.array([(X0 + X1) / 2 - R_S / 2 - 0.1, YG1 - 0.42 - bh_s, 0.0])
        hs = hinh(o_s - P_O, k=2.0, r=R_S)
        y_sd = o_s[1] - bh_s - 0.5                      # mép trên vùng sơ đồ
        # ---- trạng thái cuối Cảnh 3 (dựng lại y hệt)
        s.add(*[h1[k] for k in VIS3], h1["cung_AOC"], h1["cung_D"])
        y_dau = YG1 - 2 * R_I - 0.1 - 0.2
        dau_b = dong(r"\textbf{b)}", r" Chứng minh ", r"$AC\cdot CD$", r"$\;=\;$", r"$CE\cdot AO$", ".", nhan=True)
        dau_b[2].set_color(VANG)
        dau_b[4].set_color(DO_)
        dau_b.align_to([X0, 0, 0], LEFT).align_to([0, y_dau, 0], UP)
        gach = Line([X0, 0, 0], [X1, 0, 0], stroke_width=1.6, color=WHITE, stroke_opacity=0.5)
        gach.next_to(dau_b, DOWN, buff=0.06).align_to([X0, 0, 0], LEFT)
        cu = Trang(gach.get_y() - 0.18, YG0)
        for m in [dong(r"Xét ", r"$\triangle ACO$", r" và ", r"$\triangle CED$", r" có:"),
                  dong(r"$\widehat{ACO} = \widehat{CED} = 90^\circ$", mau={0: NGOC}),
                  dong(r"$\widehat{AOC} = \widehat{CDE}$", r" (chứng minh trên)", mau={0: VANG}),
                  dong(r"$\Rightarrow \triangle ACO \backsim \triangle CED$ (g.g)"),
                  dong(r"$\Rightarrow \dfrac{AC}{CE} = \dfrac{CO}{ED} = \dfrac{AO}{CD}$", r" (tỉ số đồng dạng)"),
                  dong(r"$\Rightarrow \dfrac{AC}{CE} = \dfrac{AO}{CD}$"),
                  dong(r"Vậy ", r"$AC\cdot CD$", r"$\;=\;$", r"$CE\cdot AO$", r".", khung=True, mau={1: VANG, 3: DO_})]:
            cu.them(m)
        s.add(dau_b, gach, *cu.dong)
        # ---- câu c: đề mục
        dau = dong(r"\textbf{c)}", r" Gọi $M$ là trung điểm của $CE$. Tính $AM$ theo $R$, biết $OA = 2R$.", nhan=True)
        dau.align_to([X0, 0, 0], LEFT).align_to([0, y_dau_c, 0], UP)
        gach_c = gach.copy().next_to(dau, DOWN, buff=0.06).align_to([X0, 0, 0], LEFT)
        trang = Trang(gach_c.get_y() - 0.18, YG0)

        def mo_cau_c():
            return ([FadeOut(VGroup(dau_b, *cu.dong), shift=UP * 0.2), FadeOut(h1["cung_AOC"]), FadeOut(h1["cung_D"]),
                     Transform(gach, gach_c)] + [Transform(h1[k], h[k]) for k in VIS3])

        def doi_hinh():
            s.remove(*[h1[k] for k in VIS3])
            s.add(*[h[k] for k in VIS3])
            return [hien(dau)]

        tam = []

        def doi(tu, sang_, ds):
            """Đổi bộ hình (tu → sang_) các khóa ds: Transform BẢN SAO (giữ nguyên tu để còn đổi ngược lại),
            chot_doi() thay bản sao bằng vật thật. Gọi SAU khi đã tắt hết chỗ sáng (toi(s))."""
            tam.clear()
            a = []
            for k in ds:
                c = tu[k].copy()
                s.remove(tu[k])
                s.add(c)
                tam.append(c)
                a.append(Transform(c, sang_[k]))
            return a

        def chot_doi(tu, sang_, ds):
            s.remove(*tam)
            s.add(*[sang_[k] for k in ds])
            return []

        # ======== (1) VẼ ĐỦ HÌNH
        # 37 "Câu xê. Trước hết, ta vẽ đủ hình với o a bằng hai rờ."
        doc_t(s, 37,
              (None, mo_cau_c, 1.4),
              (None, doi_hinh, 0.8),
              ("o a bằng hai rờ", lambda: toi(s, (h["OA"], "vang")), 0.4))
        # 38 "Mờ là trung điểm của xê e, nối a mờ."  (thầy 2026-12-14: CHƯA kẻ MK — để HS tự nghĩ, kẻ ở câu 41)
        doc_t(s, 38,
              (None, lambda: toi(s), 0.3),
              ("trung điểm", lambda: toi(s, h["EM"], h["MC"], ra=[h["M"]]), 0.5),
              ("nối a mờ", lambda: toi(s, h["AM"], ve=[h["AM"]]), 0.6),
              (None, lambda: toi(s), 0.3))

        # ======== (1b) THỬ LÀM + HƯỚNG Ý TƯỞNG (thầy 2026-12-14: vì sao nghĩ ra kẻ MK ⊥ AB)
        thu = dong(r"\textbf{Thử làm trước khi xem sơ đồ nhé!}", nhan=True)
        thu.align_to([X0, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.25, 0], UP)
        y1 = dong(r"Cần đưa $AM$ vào tam giác vuông", r" — nhưng $AM$ chưa thuộc tam giác vuông nào.")
        y2 = dong(r"$CE\perp BD$, $AB\perp BD$ $\Rightarrow CE\parallel AB$.")
        y3 = dong(r"Kẻ $MK\perp AB$: ", r"$\triangle AKM$ vuông tại $K$", r", ", r"$BEMK$ là hình chữ nhật",
                  r" $\Rightarrow MK = BE,\ BK = EM$.", mau={1: VANG, 3: NGOC})
        huong = dong(r"\textbf{Hướng làm:}", nhan=True)
        hop = VGroup(huong, y1, y2, y3).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        hop.align_to([X0 + 0.06, 0, 0], LEFT).align_to([0, gach_c.get_y() - 0.37, 0], UP)

        def vien(*m):                   # khung ngọc ôm các dòng đang hiện (khung lớn dần theo dòng)
            return SurroundingRectangle(VGroup(*m), color=NGOC, buff=0.12, stroke_width=2.4, corner_radius=0.06
                                        ).stretch_to_fit_width(hop.width + 0.24).align_to(hop, LEFT).shift(LEFT * 0.12)

        khung_h = vien(huong, y1)
        hT, hQ = (h["tgAKM"], "vang"), (h["tgBEMK"], "ngoc")
        # 39 "Thử làm trước khi xem sơ đồ nhé."  (+ nghỉ 4 s để HS dừng video tự làm)
        doc_t(s, 39,
              (None, lambda: toi(s) + [hien(thu)], 0.8),
              (None, lambda: [Indicate(thu, color=VANG_DE, scale_factor=1.05)], 0.8))
        # 40 "Để tính a mờ, ta cần đưa a mờ vào một tam giác vuông, nhưng hiện a mờ chưa nằm trong tam giác vuông nào."
        doc_t(s, 40,
              (None, lambda: [FadeOut(thu, shift=UP * 0.2), Create(khung_h), hien(huong)], 0.7),
              ("để tính a mờ", lambda: toi(s, (h["AM"], "vang")), 0.4),
              ("nhưng hiện", lambda: [hien(y1)], 0.8))
        # 41 "Ta thấy xê e và a bê cùng vuông góc với bê đê, nên xê e song song với a bê. Vì vậy ta kẻ mờ ca vuông góc với a bê. Khi đó tam giác a ca mờ vuông tại ca, và bê e mờ ca là hình chữ nhật, giúp đưa mờ ca, bê ca về các đoạn bê e, e mờ."
        doc_t(s, 41,
              (None, lambda: toi(s, (h["CE"], "ngoc"), (h["AB"], "ngoc")) + [hien(y2), khung_h.animate.become(vien(huong, y1, y2))], 0.8),
              ("bê đê", lambda: toi(s, (h["CE"], "ngoc"), (h["AB"], "ngoc"), h["BD"], h["vuong_E"], h["vuong_B"]), 0.4),
              ("song song", lambda: toi(s, (h["CE"], "ngoc"), (h["AB"], "ngoc")), 0.35),
              ("kẻ mờ ca", lambda: toi(s, h["MK"], ve=[h["MK"], h["vuong_K"]], ra=[h["K"]]) + [hien(y3), khung_h.animate.become(vien(hop))], 0.8),
              ("tam giác a ca mờ", lambda: toi(s, hT), 0.4),
              ("hình chữ nhật", lambda: toi(s, hQ), 0.4),
              ("đưa mờ ca", lambda: toi(s, (h["MK"], "vang"), (h["BE"], "vang")), 0.35),
              ("bê ca", lambda: toi(s, (h["MK"], "vang"), (h["BE"], "vang"), (h["BK"], "ngoc"), (h["EM"], "ngoc")), 0.35))

        # ======== (2) SƠ ĐỒ TƯ DUY (hình nhỏ hs)
        tieu = dong(r"\textbf{Sơ đồ phân tích}", nhan=True)
        tieu.align_to([X0, 0, 0], LEFT).align_to([0, y_sd, 0], UP)
        n, mt = so_do(X0, X1, tieu.get_bottom()[1] - 0.2, YG0 + 0.05)
        O, A, B, C, H, D, E, M, K = (hs[k] for k in "OABCHDEMK")
        (AB, AC, OB, OA, BC, BD, CD, CE, AM, BH, HC, BE, EM, MC, BK, AK, MK, DE) = (hs[k] for k in [
            "AB", "AC", "OB", "OA", "BC", "BD", "CD", "CE", "AM", "BH", "HC", "BE", "EM", "MC", "BK", "AK", "MK", "ED"])
        tB, tBCD, tT, tQ = (hs["tgB"], "vang"), (hs["tgBCD"], "ngoc"), (hs["tgAKM"], "vang"), (hs["tgBEMK"], "ngoc")

        def vao_so_do():
            return doi(h, hs, VIS4) + [FadeOut(VGroup(dau, gach, hop, khung_h), shift=UP * 0.2)]

        def hien_nut(*ks, mui_=()):
            return [hien(n[k]) for k in ks] + [GrowArrow(mt[x]) if isinstance(mt[x], Arrow) else Create(mt[x])
                                               for x in mui_]

        # 42 "Để tính a mờ, ta xét tam giác a ca mờ vuông tại ca: a mờ bình phương bằng a ca bình phương cộng mờ ca bình phương. Vậy ta cần tính a ca và mờ ca."
        doc_t(s, 42,
              (None, lambda: toi(s), 0.2),
              (None, vao_so_do, 0.9),
              (None, lambda: chot_doi(h, hs, VIS4) + [hien(tieu)], 0.6),
              ("để tính a mờ", lambda: toi(s, (AM, "vang")) + hien_nut("AM"), 0.6),
              ("tam giác a ca mờ", lambda: toi(s, tT), 0.4),
              ("a ca bình", lambda: toi(s, tT, AK), 0.3),
              ("mờ ca bình", lambda: toi(s, tT, AK, MK), 0.3),
              ("vậy ta cần tính", lambda: toi(s, AK, MK), 0.3))
        # 43 "A ca bằng a bê trừ bê ca. Tứ giác bê e mờ ca là hình chữ nhật, nên mờ ca bằng bê e."
        doc_t(s, 43,
              (None, lambda: toi(s, AK) + hien_nut("AK", mui_=["AK>AM"]), 0.6),
              ("a bê trừ bê ca", lambda: toi(s, AK, AB, BK), 0.35),
              ("tứ giác", lambda: toi(s, tQ) + hien_nut("MK", mui_=["MK>AM"]), 0.6),
              ("mờ ca bằng bê e", lambda: toi(s, (MK, "vang"), (BE, "vang")), 0.35))
        # 44 "Bê ca bằng e mờ, mà mờ là trung điểm của xê e, nên bê ca bằng một phần hai xê e. Còn bê e bằng bê đê trừ đê e."
        doc_t(s, 44,
              (None, lambda: toi(s, (BK, "ngoc"), (EM, "ngoc")) + hien_nut("BK", mui_=["BK>AK"]), 0.6),
              ("trung điểm", lambda: toi(s, EM, MC, M), 0.35),
              ("còn bê e", lambda: toi(s, BE) + hien_nut("BE", mui_=["BE>MK"]), 0.6),
              ("bê đê trừ", lambda: toi(s, BD, DE), 0.35))
        # 45 "Theo câu bê, xê e bằng a xê nhân xê đê chia a o. Còn đê e bằng xê đê bình phương chia bê đê, hệ thức lượng trong tam giác vuông bê xê đê. Cả hai đều cần xê đê."
        doc_t(s, 45,
              (None, lambda: toi(s, CE) + hien_nut("CE", mui_=["CE>BK"]), 0.6),
              ("a xê nhân", lambda: toi(s, CE, (AC, "vang"), (CD, "vang"), (OA, "ngoc")), 0.35),
              ("còn đê e", lambda: toi(s, DE) + hien_nut("DE", mui_=["DE>BE"]), 0.6),
              ("tam giác vuông bê xê đê", lambda: toi(s, tBCD, DE), 0.35),
              ("cả hai đều cần", lambda: toi(s, (CD, "vang")), 0.35))
        # 46 "Tam giác bê xê đê vuông tại xê, nên xê đê bình phương bằng bê đê bình phương trừ bê xê bình phương. Mà hát là trung điểm bê xê, nên bê xê bằng hai lần bê hát."
        doc_t(s, 46,
              (None, lambda: toi(s, tBCD) + hien_nut("CD", mui_=["CD>CE", "CD>DE"]), 0.7),
              ("xê đê bình", lambda: toi(s, tBCD, CD), 0.3),
              ("bê đê bình", lambda: toi(s, tBCD, CD, BD), 0.3),
              ("bê xê bình", lambda: toi(s, tBCD, CD, BD, BC), 0.3),
              ("mà hát", lambda: toi(s, BH, HC, H) + hien_nut("BC", mui_=["BC>CD"]), 0.6),
              ("hai lần bê hát", lambda: toi(s, BH), 0.3))
        # 47 "Trong tam giác vuông o bê a, đường cao bê hát cho ta bê hát nhân o a bằng o bê nhân a bê. Còn a bê tính ngay từ o a bằng hai rờ và o bê bằng rờ; a bê cũng dùng để tính a ca."
        doc_t(s, 47,
              (None, lambda: toi(s, tB) + hien_nut("BH", mui_=["BH>BC"]), 0.6),
              ("đường cao bê hát", lambda: toi(s, tB, BH), 0.3),
              ("còn a bê", lambda: toi(s, (AB, "vang")) + hien_nut("AB", mui_=["AB>BH"]), 0.6),
              ("o a bằng hai rờ", lambda: toi(s, (AB, "vang"), OA, OB) + hien_nut("DK", mui_=["DK>AB"]), 0.6),
              ("cũng dùng để tính", lambda: toi(s, (AB, "vang"), AK) + hien_nut(mui_=["AB>AK"]), 0.7))
        # 48 "Nhìn vào sơ đồ, đi từ trên xuống giúp ta tìm ra hướng giải, còn đi từ dưới lên là cách ta trình bày."
        thu_tu = ["AM", "AK", "MK", "BK", "BE", "CE", "DE", "CD", "BC", "BH", "AB", "DK"]
        len_ = ["DK>AB", "AB>BH", "AB>AK", "BH>BC", "BC>CD", "CD>CE", "CD>DE", "CE>BK", "DE>BE", "BK>AK", "BE>MK",
                "AK>AM", "MK>AM"]
        doc_t(s, 48,
              (None, lambda: toi(s), 0.3),
              ("từ trên xuống", lambda: [LaggedStart(*[Indicate(n[k][0], color=VANG_DE, scale_factor=1.06)
                                                        for k in thu_tu], lag_ratio=0.12)], 1.6),
              ("từ dưới lên", lambda: [LaggedStart(*[ShowPassingFlash(
                  (mt[x][0] if isinstance(mt[x], VGroup) else mt[x]).copy().set_color(VANG_DE).set_stroke(width=5),
                  time_width=0.6) for x in len_], lag_ratio=0.15)], 1.8))

        # ======== (3) GIẢI từ dưới lên (hình to h, đề mục c trở lại)
        O, A, B, C, H, D, E, M, K = (h[k] for k in "OABCHDEMK")
        (AB, AC, OB, OA, BC, BD, CD, CE, AM, BH, HC, BE, EM, MC, BK, AK, MK, DE) = (h[k] for k in [
            "AB", "AC", "OB", "OA", "BC", "BD", "CD", "CE", "AM", "BH", "HC", "BE", "EM", "MC", "BK", "AK", "MK", "ED"])
        tB, tBCD = (h["tgB"], "vang"), (h["tgBCD"], "ngoc")
        sd = VGroup(tieu, *n.values(), *mt.values())

        def ra_so_do():
            return doi(hs, h, VIS4) + [FadeOut(sd, shift=DOWN * 0.2), FadeIn(VGroup(dau, gach), shift=DOWN * 0.2)]

        # 49 "Bây giờ ta trình bày từ dưới lên. Xét tam giác o bê a vuông tại bê, ta có a bê bình phương bằng o a bình phương trừ o bê bình phương, bằng ba rờ bình phương."
        doc_t(s, 49,
              (None, lambda: toi(s), 0.2),
              (None, ra_so_do, 1.0),
              (None, lambda: chot_doi(hs, h, VIS4), 0.05),
              ("xét", lambda: trang.them(dong(r"$AB^2 = OA^2 - OB^2 = 4R^2 - R^2 = 3R^2$")), 0.8),
              ("tam giác o bê a", lambda: toi(s, tB), 0.4),
              ("a bê bình", lambda: toi(s, tB, AB), 0.3),
              ("o a bình", lambda: toi(s, tB, AB, OA), 0.3),
              ("o bê bình", lambda: toi(s, tB, AB, OA, OB), 0.3))
        # 50 "Suy ra a bê bằng a xê bằng rờ căn ba."
        doc_t(s, 50,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow AB = AC = R\sqrt{3}$")), 0.7),
              ("a bê bằng", lambda: toi(s, (AB, "vang")), 0.3),
              ("a xê", lambda: toi(s, (AB, "vang"), (AC, "vang")), 0.3))
        # 51 "Trong tam giác o bê a có đường cao bê hát, ta có bê hát nhân o a bằng o bê nhân a bê."
        doc_t(s, 51,
              (None, lambda: toi(s) + trang.them(dong(r"$BH\cdot OA = OB\cdot AB$")), 0.7),
              ("tam giác o bê a", lambda: toi(s, tB), 0.4),
              ("đường cao bê hát", lambda: toi(s, tB, BH), 0.4),
              ("bê hát nhân", lambda: toi(s, BH, OA), 0.3),
              ("o bê nhân", lambda: toi(s, BH, OA, OB, AB), 0.3))
        # 52 "Suy ra bê hát bằng rờ căn ba trên hai."
        doc_t(s, 52,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow BH = \dfrac{R\sqrt{3}}{2}$")), 0.7),
              ("bê hát bằng", lambda: toi(s, BH), 0.35))
        # 53 "Mà hát là trung điểm của bê xê, nên bê xê bằng rờ căn ba."
        doc_t(s, 53,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow BC = 2BH = R\sqrt{3}$")), 0.7),
              ("trung điểm", lambda: toi(s, BH, HC, H, ve=[h["vach_BH"]]), 0.45),
              ("bê xê bằng", lambda: toi(s, BC), 0.35),
              (None, lambda: toi(s), 0.3))
        # 54 "Xét tam giác bê xê đê vuông tại xê, ta có xê đê bình phương bằng bê đê bình phương trừ bê xê bình phương, bằng rờ bình phương."
        doc_t(s, 54,
              (None, lambda: trang.lat() + trang.them(dong(r"$CD^2 = BD^2 - BC^2 = 4R^2 - 3R^2 = R^2$")), 0.8),
              ("tam giác bê xê đê", lambda: toi(s, tBCD), 0.4),
              ("xê đê bình", lambda: toi(s, tBCD, CD), 0.3),
              ("bê đê bình", lambda: toi(s, tBCD, CD, BD), 0.3),
              ("bê xê bình", lambda: toi(s, tBCD, CD, BD, BC), 0.3))
        # 55 "Suy ra xê đê bằng rờ."
        doc_t(s, 55,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow CD = R$")), 0.6),
              ("xê đê bằng", lambda: toi(s, CD), 0.35))
        # 56 "Theo câu bê, xê e bằng a xê nhân xê đê chia a o, bằng rờ căn ba trên hai."
        doc_t(s, 56,
              (None, lambda: toi(s) + trang.them(dong(r"$CE = \dfrac{AC\cdot CD}{AO} = \dfrac{R\sqrt{3}}{2}$")), 0.7),
              ("xê e bằng", lambda: toi(s, CE), 0.3),
              ("a xê nhân", lambda: toi(s, CE, (AC, "vang"), (CD, "vang")), 0.35),
              ("chia a o", lambda: toi(s, CE, (AC, "vang"), (CD, "vang"), (OA, "ngoc")), 0.35))
        # 57 "Suy ra e mờ bằng một phần hai xê e, bằng rờ căn ba trên bốn."
        doc_t(s, 57,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow EM = \dfrac{1}{2}CE = \dfrac{R\sqrt{3}}{4}$")), 0.7),
              ("e mờ bằng", lambda: toi(s, EM, ve=[h["vach_EM"]]), 0.4),
              ("xê e", lambda: toi(s, EM, MC), 0.35))
        # 58 "Cũng trong tam giác bê xê đê, xê đê bình phương bằng đê e nhân đê bê, nên đê e bằng rờ trên hai."
        doc_t(s, 58,
              (None, lambda: toi(s) + trang.them(dong(r"$CD^2 = DE\cdot DB \Rightarrow DE = \dfrac{R}{2}$")), 0.7),
              ("tam giác bê xê đê", lambda: toi(s, tBCD), 0.4),
              ("xê đê bình", lambda: toi(s, tBCD, CD), 0.3),
              ("đê e nhân", lambda: toi(s, CD, DE, BD), 0.35),
              ("đê e bằng", lambda: toi(s, DE), 0.3))
        # 59 "Suy ra bê e bằng bê đê trừ đê e, bằng ba rờ trên hai."
        doc_t(s, 59,
              (None, lambda: toi(s) + trang.them(dong(r"$\Rightarrow BE = BD - DE = \dfrac{3R}{2}$")), 0.7),
              ("bê e bằng", lambda: toi(s, BE), 0.35),
              (None, lambda: [], 0.6),
              (None, lambda: toi(s), 0.3))
        # 60 "Tứ giác bê e mờ ca có ba góc vuông tại bê, e, ca, nên là hình chữ nhật."  (MK đã kẻ ở câu 38)
        tQ = (h["tgBEMK"], "ngoc")
        doc_t(s, 60,
              (None, lambda: trang.lat() + trang.them(dong(r"Tứ giác $BEMK$ có $\widehat{B} = \widehat{E} = \widehat{K} = 90^\circ$",
                                                                   r" $\Rightarrow BEMK$ là hình chữ nhật")), 0.8),
              ("tứ giác", lambda: toi(s, tQ), 0.45),
              ("tại bê", lambda: toi(s, tQ, h["vuong_B"]), 0.3),
              ("e", lambda: toi(s, tQ, h["vuong_B"], h["vuong_E"]), 0.3),
              ("ca", lambda: toi(s, tQ, h["vuong_B"], h["vuong_E"], h["vuong_K"]), 0.3),
              ("hình chữ nhật", lambda: toi(s, tQ), 0.4))
        d58 = dong(r"$\Rightarrow MK = BE = \dfrac{3R}{2},\ BK = EM = \dfrac{R\sqrt{3}}{4}$")
        # 61 "Suy ra mờ ca bằng bê e bằng ba rờ trên hai, và bê ca bằng e mờ bằng rờ căn ba trên bốn."
        doc_t(s, 61,
              (None, lambda: toi(s) + trang.them(d58), 0.8),
              ("mờ ca bằng", lambda: toi(s, (MK, "vang")), 0.3),
              ("bê e bằng", lambda: toi(s, (MK, "vang"), (BE, "vang")), 0.3),
              ("bê ca bằng", lambda: toi(s, (MK, "vang"), (BE, "vang"), (BK, "ngoc")), 0.3),
              ("e mờ bằng", lambda: toi(s, (MK, "vang"), (BE, "vang"), (BK, "ngoc"), (EM, "ngoc")), 0.3))
        # 62 "Do đó a ca bằng a bê trừ bê ca, bằng ba rờ căn ba trên bốn."
        doc_t(s, 62,
              (None, lambda: toi(s) + trang.lat(giu=[d58]), 0.5),          # lật xong rồi mới thêm (them() đo theo vị trí hiện tại)
              (None, lambda: trang.them(dong(r"$\Rightarrow AK = AB - BK = \dfrac{3R\sqrt{3}}{4}$")), 0.7),
              ("a ca bằng", lambda: toi(s, AK), 0.3),
              ("a bê trừ", lambda: toi(s, AK, (BK, "ngoc")), 0.3))
        # 63 "Xét tam giác a ca mờ vuông tại ca, a mờ bình phương bằng a ca bình phương cộng mờ ca bình phương, bằng sáu mươi ba rờ bình phương trên mười sáu."
        #    (kịch bản: "= 63R²/16" xuống dòng riêng — bản cũ tự ngắt dòng xấu ở dấu "=")
        tT = (h["tgAKM"], "vang")
        doc_t(s, 63,
              (None, lambda: toi(s) + trang.them(dong(r"$AM^2 = AK^2 + MK^2 = \dfrac{27R^2}{16} + \dfrac{36R^2}{16}$")), 0.8),
              ("tam giác a ca mờ", lambda: toi(s, tT), 0.45),
              ("a mờ bình", lambda: toi(s, tT, AM), 0.3),
              ("a ca bình", lambda: toi(s, AM, AK), 0.3),
              ("mờ ca bình", lambda: toi(s, AM, AK, MK), 0.3),
              ("sáu mươi ba", lambda: trang.them(dong(r"$\phantom{AM^2}\;= \dfrac{63R^2}{16}$")), 0.6))
        # 64 "Vậy a mờ bằng ba rờ căn bảy trên bốn."
        doc_t(s, 64,
              (None, lambda: toi(s) + trang.them(dong(r"Vậy $AM = \dfrac{3R\sqrt{7}}{4}$.", khung=True)), 0.8),
              ("a mờ bằng", lambda: toi(s, (AM, "vang")), 0.4),
              (None, lambda: [], 0.8),
              (None, lambda: toi(s), 0.5))
        nghi_canh(s)
