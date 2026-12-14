r"""L9-B16-001 — Hai tiếp tuyến cắt nhau, đường kính BD, AM = 3R√7/4 (Bài 6, ôn thi 9). Khổ NGANG 1920×1080.

Kịch bản: kich-ban.md (chốt từng cảnh). Lời đọc: am-thanh\loi-doc.txt. Giọng: thầy gửi audio → tach_cau.py.
Bố cục cố định cả bài (cảnh sau mở bằng đúng trạng thái cuối cảnh trước):
  trên cùng: đề phần chung (khoi_de) · cột trái x ≥ X_COT: câu a/b/c rồi lời giải · phải: hình (đường tròn r = 2,1, OA = 2r
  đúng tỉ lệ câu c).
Lệnh (trong thư mục này, R = ..\..\..\..\..\render.ps1):
  R l9_b16_001.py -ql -canh 1 -cau 1,2,3,4,5,6    dựng câm cảnh 1 → ảnh ghép
"""
import sys
from pathlib import Path

_p = Path(__file__).resolve().parent            # dò ngược lên tới kenh-toan\thu-vien\manim
while not (_p / "thu-vien" / "manim").is_dir() and _p.parent != _p:
    _p = _p.parent
sys.path.insert(0, str(_p / "thu-vien" / "manim"))

from manim import *
from manim_ultils import *                      # TexTemplate có gói vietnam
from loi_doc import *
from loi_doc import _gio, _so_play, _ghi_moc
from bo_cuc_doc import watermark
from bo_cuc_ngang import cau_hinh_ngang, khoi_de, X_COT, X_CHIA, RONG_COT, Y_DAY
from hinh_phang import *
from phong_cach_mau5 import hien, nhan6, DAI6, CO_TB

cau_hinh_ngang(__file__)

# ---------------------------------------------------------------- hình (tọa độ tự tính từ O, r, OA = 2r)
R_ = 2.1                                        # bán kính trên màn hình
P_O = np.array([2.45, -0.3, 0.0])
P_A = P_O + RIGHT * 2 * R_                      # OA = 2R (dữ kiện câu c) → vẽ đúng tỉ lệ ngay từ đầu
_OH = R_ ** 2 / (2 * R_)                        # OH = R²/OA
_BH = np.sqrt(R_ ** 2 - _OH ** 2)
P_B = P_O + np.array([_OH, _BH, 0.0])           # tiếp điểm trên
P_C = P_O + np.array([_OH, -_BH, 0.0])          # tiếp điểm dưới
P_H = P_O + np.array([_OH, 0.0, 0.0])

CO_DE = 36                                    # cỡ chữ câu a/b/c ở cột trái
EM_COT = f"{RONG_COT / (CO_DE / 28 * 0.2906):.1f}em"   # minipage vừa cột trái (1em ≈ 0,29 đơn vị ở cỡ 28)


def hinh_dau():
    """Các vật của hình phần đề (tới H). Trả dict tên → vật."""
    h = {}
    h["O"] = Diem("O", P_O, UL)
    h["A"] = Diem("A", P_A, RIGHT)
    h["B"] = Diem("B", P_B, normalize(P_B - P_O))
    h["C"] = Diem("C", P_C, normalize(P_C - P_O))
    h["H"] = Diem("H", P_H, DR)
    h["(O)"] = duong_tron(h["O"], R_)
    h["AB"] = doan(h["A"], h["B"])
    h["AC"] = doan(h["A"], h["C"])
    h["OA"] = doan(h["O"], h["A"])
    h["BC"] = doan(h["B"], h["C"])
    return h


def de_chung():
    """Đề phần chung trên cùng (3 câu đọc 01–03). Trả (de, gach, tren)."""
    return khoi_de([
        r"Cho đường tròn $(O;R)$ và điểm $A$ nằm ngoài đường tròn $(O)$.",
        r"Từ $A$ kẻ hai tiếp tuyến $AB$, $AC$ với đường tròn $(O)$ ($B$, $C$ là các tiếp điểm).",
        r"Gọi $H$ là giao điểm của $OA$ và $BC$.",
    ])


def dong_cau(nhan, noi_dung):
    """Một câu hỏi của đề ở cột trái: nhãn "a)" đậm chuyển sắc (mẫu 6) + nội dung trắng, ngắt dòng trong cột."""
    t = Tex(r"\textbf{" + nhan + "}", " " + noi_dung, font_size=CO_DE, arg_separator="",
            tex_environment="minipage}{" + EM_COT, color=WHITE)
    t[0].set_color_by_gradient(*DAI6)
    return t


def cau_abc(tren):
    """Ba câu a, b, c xếp dọc ở cột trái, mép trên tại y = tren."""
    g = VGroup(
        dong_cau("a)", r"Chứng minh bốn điểm $A$, $B$, $O$, $C$ cùng thuộc một đường tròn và $OA\perp BC$ tại $H$."),
        dong_cau("b)", r"Kẻ đường kính $BD$ của đường tròn $(O)$. Vẽ đường cao $CE$ của $\triangle BCD$. "
                       r"Chứng minh ${AC\cdot CD = CE\cdot AO}$."),     # {…}: công thức không bị ngắt dòng
        dong_cau("c)", r"Gọi $M$ là trung điểm của $CE$. Tính độ dài $AM$ theo $R$, biết ${OA = 2R}$."),
    ).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
    g.align_to([X_COT, 0, 0], LEFT).align_to([0, tren, 0], UP)
    if g.get_bottom()[1] < Y_DAY:
        print(f"[kiem] câu a/b/c thấp hơn đáy an toàn: {g.get_bottom()[1]:.2f} < {Y_DAY:.2f}")
    if g.get_right()[0] > X_CHIA:
        print(f"[kiem] câu a/b/c lấn sang vùng hình: {g.get_right()[0]:.2f} > {X_CHIA:.2f}")
    return g


def doc_b(sc, so, *nhip, nghi=None):
    """Như loi_doc.doc nhưng chia câu `so` thành NHIỀU NHỊP chạy lần lượt trong lúc đọc.
    nhip = (hoạt cảnh | list | hàm trả list, run_time). Hàm được gọi ngay trước khi chạy nhịp đó
    (sang/tat phải dựng đúng lúc: tat() đọc trạng thái do sang() để lại)."""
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


def mo_canh(sc):
    sc.camera.background_color = NEN2
    sc.add(watermark())


# ================================================================ CẢNH 1 — Đề + dựng hình tới H (câu 01–06)
class Canh1(Scene):
    def construct(self):
        mo_canh(self)
        de, gach, tren = de_chung()
        abc = cau_abc(tren + 0.05)
        h = hinh_dau()
        O, A, B, C, H = (h[k] for k in "OABCH")

        # 01 — đề câu 1; O → đường tròn → A
        doc_b(self, 1,
              ([hien(de.cau[0], run_time=2.2), FadeIn(gach), FadeIn(O, scale=0.5)], 2.2),
              (Create(h["(O)"]), 1.6),
              (FadeIn(A, scale=0.5), 0.6))
        # 02 — tiếp tuyến AB (từ A tới B) rồi AC
        doc_b(self, 2,
              ([hien(de.cau[1], run_time=2.4), Create(h["AB"])], 1.2),
              ([FadeIn(B, scale=0.5), Create(h["AC"])], 1.2),
              (FadeIn(C, scale=0.5), 0.6))
        # 03 — OA, BC, H
        doc_b(self, 3,
              ([hien(de.cau[2], run_time=1.6), Create(h["OA"])], 1.0),
              (Create(h["BC"]), 0.8),
              (FadeIn(H, scale=0.5), 0.5))
        # 04 — câu a: sáng A, B, O, C rồi OA, BC
        doc_b(self, 4,
              ([hien(abc[0], run_time=2.0)], 2.0),
              (lambda: sang(A, B, O, C), 0.8),
              (lambda: tat(A, B, O, C) + sang(h["OA"], h["BC"]), 0.9),
              nghi=0.0)
        self.play(*tat(h["OA"], h["BC"]))
        self.wait(NGHI_MUC - 0.5)
        # 05, 06 — câu b, c (hình BD, CE, M dựng ở cảnh của câu đó)
        doc(self, 5, hien(abc[1], run_time=2.4), toi_da=2.4)
        doc(self, 6, hien(abc[2], run_time=2.0), toi_da=2.0)
        nghi_canh(self)
