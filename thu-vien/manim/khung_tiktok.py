r"""khung_tiktok.py — Khung nền video DỌC 9:16 cho TikTok (2026-12-11, theo ảnh khung mẫu thầy gửi; ảnh xem: nhan-dien\khung-tiktok-xem-truoc.png):
nền xanh đậm kẻ lưới mờ + quầng sáng, viên viền mờ ghi LỚP (trên phải), tên kênh "CƯỜNG DẠY TOÁN" (dưới trái).
Không có dữ liệu của khung cũ (logo, tên người khác, ảnh người, "Ví dụ 1"…).

    from khung_tiktok import *
    class Canh1(Scene):
        def construct(self):
            dung_khung_tiktok(self, lop=9)          # nền + lưới + viên "LỚP 9" + tên kênh, nằm dưới mọi thứ
            x0, x1, y0, y1 = vung_noi_dung()        # đặt nội dung bài TRONG khung này

ĐIỂM MÙ TikTok (khung rộng 8, cao 8·16/9 ≈ 14,22; 1 đơn vị = 135 px) — lấy theo CLAUDE.md mục Chung + mục Short:
  • trên: thanh trạng thái + hàng "Đang theo dõi | Dành cho bạn", nút LIVE, kính lúp → MU_TREN = 1,45 từ mép trên;
  • dưới: tên tài khoản, mô tả, nhạc, thanh điều hướng → MU_DUOI = 20 % chiều cao (≈ 2,84);
  • phải: cột avatar / tim / bình luận / lưu / chia sẻ / đĩa nhạc từ y ≈ +2,4 xuống đáy → x > MU_PHAI_X = 2,5;
  • hai mép: máy màn dài cắt ≈ 0,4 bên trái, ≈ 0,33 bên phải (cả chiều cao).
Viên lớp nằm ngay DƯỚI thanh trên (không ở sát mép như ảnh mẫu, vì ở đó kính lúp đè); tên kênh nằm trên vùng mô tả,
mép trái x = −3,0. diem_mu_tiktok() tô đỏ các điểm mù để kiểm bố cục (chỉ dùng khi kiểm, không đưa vào thành phẩm).
"""
from manim import *

# ---------- Màu (đo trên ảnh khung mẫu) ----------
NEN_TT = ManimColor("#132556")          # xanh đậm
LUOI_TT = ManimColor("#2A4A8C")         # đường lưới
QUANG_TT = ManimColor("#1F3C86")        # quầng sáng giữa
CAM_TT = ManimColor("#F5A21B")          # cam (viên nhấn — dùng cho nội dung, vd "VÍ DỤ 1")
CHU_TT = ManimColor("#F3F5F9")          # chữ trắng
VIEN_TT = ManimColor("#AEB8CC")         # viền viên lớp
FONT_TT = "Segoe UI"                    # chữ không chân (có sẵn trên Windows), nét HEAVY (Segoe UI Black)

# ---------- Kích thước (đơn vị khung, rộng 8) ----------
O_LUOI = 0.5                            # cạnh ô lưới
LUOI_OPA = 0.35
RONG_TT, CAO_TT = 8.0, 8 * 16 / 9

# ---------- Điểm mù TikTok ----------
MU_TREN = 1.45                          # thanh trên (tab, LIVE, kính lúp), tính từ mép trên
MU_DUOI = 0.2 * CAO_TT                  # vùng tên tài khoản + mô tả + nhạc + thanh điều hướng, tính từ mép dưới
MU_PHAI_X = 2.5                         # cột nút phải: x > 2,5 …
MU_PHAI_TU_Y = 2.4                      # … từ y ≈ +2,4 xuống đáy
CAT_TRAI, CAT_PHAI = 0.4, 0.33          # máy màn dài cắt hai mép
DAY_TT = -CAO_TT / 2 + MU_DUOI          # ≈ −4,27: mép trên vùng mô tả TikTok
X_TRAI_AN_TOAN = -3.0                   # mép trái an toàn của chữ (CLAUDE.md mục Chung)
DEM = 0.15                              # khoảng hở thêm giữa khung và điểm mù


def nen_tiktok(rong=RONG_TT, cao=CAO_TT):
    """Nền: màu NEN_TT + lưới ô vuông mờ + quầng sáng mềm giữa màn. Nằm dưới mọi thứ (z −10)."""
    nen = Rectangle(width=rong, height=cao, fill_color=NEN_TT, fill_opacity=1, stroke_width=0)
    quang = VGroup(*[Ellipse(width=rong * k * 1.4, height=cao * k, fill_color=QUANG_TT,
                             fill_opacity=0.06, stroke_width=0) for k in np.linspace(1.0, 0.3, 8)])
    doc = VGroup(*[Line([x, -cao / 2, 0], [x, cao / 2, 0]) for x in np.arange(-rong / 2, rong / 2 + 1e-6, O_LUOI)])
    ngang = VGroup(*[Line([-rong / 2, y, 0], [rong / 2, y, 0]) for y in np.arange(-cao / 2, cao / 2 + 1e-6, O_LUOI)])
    luoi = VGroup(doc, ngang).set_stroke(LUOI_TT, width=1.2, opacity=LUOI_OPA)
    return VGroup(nen, quang, luoi).set_z_index(-10)


def vien_lop(lop=9, co=40):
    """Viên viền mờ bo tròn, nền tối trong suốt, chữ đậm "LỚP n" (chỉ ghi lớp)."""
    t = Text(f"LỚP {lop}", font=FONT_TT, weight="HEAVY", color=CHU_TT).scale(co / 100)
    v = RoundedRectangle(width=t.width + 0.6, height=t.height + 0.34, corner_radius=(t.height + 0.34) / 2,
                         fill_color=NEN_TT, fill_opacity=0.55, stroke_color=VIEN_TT, stroke_width=2.2,
                         stroke_opacity=0.8)
    return VGroup(v, t.move_to(v))


def ten_kenh(ten="CƯỜNG DẠY TOÁN", co=46):
    """Tên kênh chữ trắng đậm."""
    return Text(ten, font=FONT_TT, weight="HEAVY", color=CHU_TT).scale(co / 100)


def khung_tiktok(lop=9, ten="CƯỜNG DẠY TOÁN", rong=RONG_TT, cao=CAO_TT):
    """Cả khung: VGroup(nen, vien_lop, ten_kenh), đặt né mọi điểm mù TikTok:
    viên lớp ngay dưới thanh trên, mép phải lùi khỏi mép cắt; tên kênh mép trái −3,0, ngay trên vùng mô tả."""
    n = nen_tiktok(rong, cao)
    v = vien_lop(lop)
    v.move_to([rong / 2 - CAT_PHAI - 0.3 - v.width / 2, cao / 2 - MU_TREN - DEM - v.height / 2, 0])
    t = ten_kenh(ten)
    t.move_to([X_TRAI_AN_TOAN + t.width / 2, -cao / 2 + MU_DUOI + 0.3 + t.height / 2, 0])
    return VGroup(n, v.set_z_index(-9), t.set_z_index(-9))


def vung_noi_dung(khung=None, cao=CAO_TT):
    """(x0, x1, y0, y1) — vùng đặt nội dung bài: x ∈ [−3,0 ; 2,5], y từ dưới viên lớp xuống trên tên kênh (hở 0,3).
    khung = kết quả khung_tiktok/dung_khung_tiktok (None → tính theo vị trí chuẩn)."""
    if khung is None:
        khung = khung_tiktok(cao=cao)
    v, t = khung[1], khung[2]
    return X_TRAI_AN_TOAN, MU_PHAI_X, t.get_top()[1] + 0.3, v.get_bottom()[1] - 0.3


def ten_xuong_day(khung, cao=None, co=38, rt=0.8):
    """Lúc BẮT ĐẦU GIẢI (thầy 2026-12-11): tên kênh thu nhỏ, trượt xuống góc dưới trái (trong vùng mô tả TikTok,
    sát mép dưới — chỗ trong điểm mù ít bị chữ mô tả che nhất), nhường chỗ cho lời giải. Trả về animation.
    Sau đó dùng vung_giai() thay vung_noi_dung()."""
    cao = cao or config.frame_height
    t = khung[2]
    dich = t.copy().scale(co / 46)
    dich.move_to([X_TRAI_AN_TOAN + dich.width / 2, -cao / 2 + 0.4 + dich.height / 2, 0])
    return Transform(t, dich, run_time=rt)


def vung_giai(cao=None):
    """(x0, x1, y0, y1) — vùng nội dung khi tên kênh đã xuống đáy (ten_xuong_day): đáy = mép vùng mô tả + 0,15;
    trên = ngay dưới thanh trên TikTok (bên trái/giữa; viên lớp chiếm góc phải tới y ≈ 4,9 — hình cao sát trên
    phải tự né góc x > 1,8)."""
    cao = cao or config.frame_height
    return X_TRAI_AN_TOAN, MU_PHAI_X, -cao / 2 + MU_DUOI + DEM, cao / 2 - MU_TREN - DEM


def diem_mu_tiktok(rong=RONG_TT, cao=CAO_TT, mau=RED, opa=0.28):
    """CHỈ ĐỂ KIỂM: tô các điểm mù TikTok (trên, dưới, cột nút phải, hai mép cắt) + viền vùng nội dung (xanh)."""
    def o(x0, x1, y0, y1):
        return Rectangle(width=x1 - x0, height=y1 - y0, fill_color=mau, fill_opacity=opa,
                         stroke_width=0).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
    W, H = rong / 2, cao / 2
    g = VGroup(o(-W, W, H - MU_TREN, H), o(-W, W, -H, -H + MU_DUOI),
               o(MU_PHAI_X, W, -H + MU_DUOI, MU_PHAI_TU_Y),
               o(-W, -W + CAT_TRAI, -H, H), o(W - CAT_PHAI, W, -H, H))
    x0, x1, y0, y1 = vung_noi_dung(cao=cao)
    g.add(Rectangle(width=x1 - x0, height=y1 - y0, stroke_color=GREEN, stroke_width=3,
                    fill_opacity=0).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0]))
    return g.set_z_index(50)


def dung_khung_tiktok(scene, lop=9, ten="CƯỜNG DẠY TOÁN"):
    """Đặt khung vào cảnh (nằm dưới mọi nội dung). Trả về khung."""
    k = khung_tiktok(lop, ten, config.frame_width, config.frame_height)
    scene.add(k)
    return k
