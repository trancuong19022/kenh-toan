"""phong_cach_navy.py — Phong cách NAVY cho chuỗi Xác suất 10–12 (quy ước đầy đủ: docstring đầu file này).

    from phong_cach_navy import *

    class exp1(MovingCameraScene):
        def construct(self):
            dung_nen_navy(self)                      # nền + lưới mờ + watermark bám khung
            tieu = tieu_de_navy("Về quê bằng", "một", "chuyến")
            ...

Ghi đè phần màu nền/tiêu đề của skill manim-toan-tqh; vẫn dùng Tex + vietnam (manim_ultils).

Quy ước phong cách (khung frame_width = 8 → 1 đơn vị ≈ PX_MOI_DON_VI px):
- Nền: NEN + lưới ô rất mờ (OPACITY_LUOI) + quầng sáng SANG ở giữa — nen_navy / dung_nen_navy.
- Tiêu đề: trắng đậm, MỘT từ nghiêng vàng, không khung đỏ — tieu_de_navy.
- Biểu tượng: thẻ bo góc nền THE, viền VANG dày VIEN — the_bieu_tuong.
- Hình minh họa: phẳng, không bóng đổ, chi tiết vừa phải; người = avatar tròn. Mặc định vẽ bằng code
  (hàm có tham số, màu theo hằng NAVY, bộ phận đặt tên để chuyển động riêng) trong do_vat.py / xac_suat.py;
  SVG (thu-vien\\svg\\) chỉ cho nhân vật, đồ vật nhiều đường cong, hình dùng chung với chibi.
- Số liệu: FONT_SO màu VANG cỡ lớn, nhãn XAM nhỏ bên dưới. SoChay (TG_SO_CHAY) CHỈ khi đang đếm vật hiện ra;
  kết quả sau dấu "=" hiện thẳng — hien_ket_qua.
- Nhãn: viên thuốc nền NGOC / TRANG / VANG, chữ NEN đậm — nhan_pill.
- Nối ý: đứt nét VANG (thẳng hoặc cung), hiện bằng Create — duong_noi.
- Đếm, tiến độ: VongTienDo, luoi_o (ô đầy dần), lưới avatar hiện lần lượt (LaggedStart) kèm số chạy.
- Máy quay (MovingCameraScene): sang ý mới chỉ LIA (lia_toi), không zoom trang trí; thu nhỏ (zoom_gom) chỉ khi
  cần chỗ viết thêm; phóng to chỉ khi cần nhìn rõ một hình.
- Chuyển động: hien = FadeIn + nảy (TI_LE_NAY → 1) trong TG_HIEN; phần tử lệch LECH_HIEN; mỗi lúc MỘT điểm nhìn.
"""
from manim import *
from manim_ultils import *          # TexTemplate có gói vietnam
from bo_cuc_doc import watermark

# ---------- Màu ----------
NEN = ManimColor("#0B1220")
THE = ManimColor("#111A2E")
VANG = ManimColor("#F5C542")        # nhấn
NGOC = ManimColor("#4FD1B5")        # thời gian, đúng
DO = ManimColor("#F06A5A")          # sai / lừa — tối đa 1 chỗ mỗi cảnh
TRANG = ManimColor("#F3F5F9")
XAM = ManimColor("#8A94A8")
SANG = ManimColor("#16233D")        # quầng sáng nền

FONT_SO = "Consolas"                # số liệu: font đơn cách (thay thế: JetBrains Mono)
RONG_KY_TU_SO = 0.0069              # bề rộng 1 ký tự FONT_SO ≈ RONG_KY_TU_SO × font_size (đơn vị)
VIEN = 6                            # độ dày viền thẻ (~4 px trên khung 1080)
PX_MOI_DON_VI = 135                 # frame_width = 8 → 1 đơn vị ≈ 135 px
OPACITY_LUOI = 0.05                 # độ mờ lưới nền

# ---------- Nhịp chuyển động ----------
TG_HIEN = 0.4                       # thời gian hiện một phần tử (FadeIn + nảy)
TI_LE_NAY = 0.9                     # nảy từ 0,9 → 1
LECH_HIEN = 0.08                    # các phần tử hiện lệch nhau
TG_SO_CHAY = 1.0                    # số chạy 0,8–1,2 s

# ---------- Vùng an toàn (khung 8 × 14,22; TikTok che 22% đáy) ----------
# Ngang: máy dài (iPhone 9:19,5, Android 20:9) phóng video kín chiều cao → Shorts/TikTok cắt mỗi bên ~0,8 đơn vị,
# chỉ còn thấy |x| ≲ 3,2; cột nút like/bình luận che thêm từ x ≈ 2,45. → nội dung trong x ∈ [−3,0 ; 2,5].
TAM_X = -0.25                       # tâm ngang vùng an toàn: đặt nội dung chính quanh x = TAM_X
Y_TIEU_DE = 5.5                     # hàng tiêu đề
Y_PHEP_TINH = -3.5                  # hàng phép tính / kết luận dưới cùng (cỡ chữ ≤ 100)
DAY_AN_TOAN = -3.98                 # không đặt gì quan trọng thấp hơn
KHE_TOI_THIEU = 0.3                 # khoảng hở tối thiểu giữa khung bao, nhãn, vòng số
RONG_AN_TOAN = 5.5                  # bề rộng tối đa một hàng nội dung (đặt quanh TAM_X): x từ −3,0 đến 2,5


# ---------- Nền và khung ----------
def nen_navy(trai=-8, phai=28, duoi=-14, tren=14, tam_sang=((0, 0),)):
    """Lưới ô rất mờ phủ rộng (để camera lia/zoom vẫn thấy nền) + quầng sáng ở các tâm."""
    luoi = VGroup()
    for x in range(int(trai), int(phai) + 1):
        luoi.add(Line([x, duoi, 0], [x, tren, 0]))
    for y in range(int(duoi), int(tren) + 1):
        luoi.add(Line([trai, y, 0], [phai, y, 0]))
    luoi.set_stroke(TRANG, width=1.5, opacity=OPACITY_LUOI)
    sang = VGroup()
    for (x, y) in tam_sang:
        for r, op in ((5.5, 0.10), (4.0, 0.14), (2.6, 0.18)):
            sang.add(Circle(radius=r, stroke_width=0, fill_color=SANG, fill_opacity=op).move_to([x, y, 0]))
    return VGroup(sang, luoi).set_z_index(-5)


def gan_vao_khung(scene, mob):
    """Giữ mob đứng yên trên màn hình khi camera (MovingCameraScene) lia/zoom."""
    khung = scene.camera.frame
    w0, tam0 = khung.width, khung.get_center().copy()
    lech = (mob.get_center() - tam0) / w0
    rong0 = mob.width

    def bam(m):
        m.scale(rong0 * khung.width / w0 / m.width)
        m.move_to(khung.get_center() + lech * khung.width)

    mob.add_updater(bam)
    return mob


def dung_nen_navy(scene, tam_sang=((0, 0),), **kw):
    """Đặt màu nền, lưới, quầng sáng và watermark bám khung. Trả về (nen, wm)."""
    scene.camera.background_color = NEN
    nen = nen_navy(tam_sang=tam_sang, **kw)
    wm = watermark()
    scene.add(nen, wm)
    if hasattr(scene.camera, "frame"):
        gan_vao_khung(scene, wm)
    return nen, wm


def mo_canh_navy(scene, khung=(0,), thu=False):
    """Mở một cảnh (file chia Canh1…CanhN): nền NAVY + watermark, quầng sáng ở các khung x trong `khung`
    (cảnh luôn bắt đầu ở khung x=0; muốn lia trong cảnh thì liệt kê thêm, vd khung=(0, 10)). thu=True: hiện vùng bị che."""
    nen, wm = dung_nen_navy(scene, tam_sang=[(x + TAM_X, 1) for x in khung], trai=-8, phai=max(khung) + 12)
    if thu:
        from bo_cuc_doc import khung_vung_an_toan
        scene.add(gan_vao_khung(scene, khung_vung_an_toan()))
    return nen, wm


def tieu_de_navy(truoc, nhan, sau="", font_size=54, x=None):
    """Chữ trắng đậm, MỘT từ nhấn nghiêng vàng, không khung đỏ. vd tieu_de_navy("Một dự án", "khổng lồ").
    x: tâm ngang của khung (camera lia tới x) → tự đặt ở hàng tiêu đề [x + TAM_X, Y_TIEU_DE].
    Rộng quá vùng an toàn thì tự thu nhỏ (chừa 0,3 vì chữ nghiêng lấn ra ngoài khung bao)."""
    phan = [r"\textbf{" + truoc + "}~", r"\textbf{\textit{" + nhan + "}}"]
    if sau:
        phan.append(r"~\textbf{" + sau + "}")
    t = Tex(*phan, font_size=font_size, color=TRANG)
    t[1].set_color(VANG)
    vua_rong(t, RONG_AN_TOAN - 0.3)
    if x is not None:
        t.move_to([x + TAM_X, Y_TIEU_DE, 0])
    return t


def vua_rong(mob, toi_da=RONG_AN_TOAN):
    """Thu nhỏ mob nếu rộng quá vùng an toàn (giữ nguyên nếu đã vừa)."""
    if mob.width > toi_da:
        mob.scale_to_fit_width(toi_da)
    return mob


def dat_trai(mob, x, y):
    """Đặt mép TRÁI của mob tại x, tâm dọc tại y (canh trái các dòng phương trình). Trả về mob."""
    mob.move_to([x + mob.width / 2, y, 0])
    return mob


# ---------- Thẻ, nhãn, số ----------
def the_bieu_tuong(noi_dung, canh=1.4, vien=VANG, ti_le=0.72):
    """Thẻ vuông bo góc, nền THE, viền dày, biểu tượng (SVG/Mobject) ở giữa."""
    nen = RoundedRectangle(corner_radius=canh * 0.18, width=canh, height=canh,
                           fill_color=THE, fill_opacity=1, stroke_color=vien, stroke_width=VIEN)
    nd = noi_dung
    nd.scale_to_fit_width(canh * ti_le)
    if nd.height > canh * ti_le:
        nd.scale_to_fit_height(canh * ti_le)
    nd.move_to(nen)
    return VGroup(nen, nd)


def nhan_pill(chu, nen=NGOC, mau_chu=NEN, font_size=28, dem_x=0.32, dem_y=0.16, rong_toi_da=None):
    """Nhãn viên thuốc: corner_radius = nửa chiều cao, chữ đậm.
    rong_toi_da: bề rộng cho phép (vd khoảng trống giữa hai vật trừ 2·KHE_TOI_THIEU) → tự giảm cỡ chữ nếu vượt."""
    t = Tex(r"\textbf{" + chu + "}", font_size=font_size, color=mau_chu)
    if rong_toi_da is not None and t.width + 2 * dem_x > rong_toi_da:
        k = max(0.5, (rong_toi_da - 2 * dem_x) / t.width)
        return nhan_pill(chu, nen, mau_chu, font_size * k, dem_x, dem_y * k)
    h = t.height + 2 * dem_y
    v = RoundedRectangle(corner_radius=h / 2, width=t.width + 2 * dem_x, height=h,
                         fill_color=nen, fill_opacity=1, stroke_width=0)
    t.move_to(v)
    return VGroup(v, t)


def so_text(chu, font_size=96, mau=VANG):
    """Số/biểu thức bằng font đơn cách đậm."""
    return Text(str(chu), font=FONT_SO, weight=BOLD, font_size=font_size, color=mau)


def phep_tinh(*phan, font_size=90, khe=0.22):
    """Biểu thức đơn cách, tô màu từng phần (màu số = màu cụm hình tương ứng).
        pt = phep_tinh(("4", VANG), ("+", TRANG), ("3", NGOC), ("=", TRANG), ("7", VANG))
    pt[i] là phần thứ i → hien_lan_luot(pt[:4]) rồi hien_ket_qua(pt[4])."""
    return VGroup(*[so_text(c, font_size, m) for c, m in phan]).arrange(RIGHT, buff=khe)


def so_mu(co_so, mu, font_size=80, mau=VANG):
    """Lũy thừa đơn cách: so_mu("10", "6") → 10⁶. m[0] là cơ số (dùng canh hàng), m[1] là số mũ."""
    a = so_text(co_so, font_size, mau)
    b = so_text(mu, font_size * 0.55, mau)
    b.next_to(a, RIGHT, buff=0.04).align_to(a, UP).shift(UP * a.height * 0.3)
    return VGroup(a, b)


def hang_so(*phan, khe=0.2):
    """Xếp một hàng phép tính gồm so_text / so_mu; canh giữa theo cơ số (không theo số mũ).
        hang_so(so_mu("10", "6", 66), so_text("=", 66, TRANG), so_text("1.000.000", 66))"""
    g = VGroup(*phan).arrange(RIGHT, buff=khe)
    y = g[0][0].get_y() if isinstance(g[0], VGroup) else g[0].get_y()
    for p in g:
        goc = p[0] if isinstance(p, VGroup) else p
        p.shift(UP * (y - goc.get_y()))
    return g


def ho_doan_hop(p, q, hop, so_diem=80):
    """Khoảng hở (đơn vị khung) giữa đoạn thẳng p–q và hộp (x0, x1, y0, y1) trên mặt phẳng màn hình; 0 = chạm/cắt."""
    x0, x1, y0, y1 = hop
    p, q = np.asarray(p, dtype=float)[:2], np.asarray(q, dtype=float)[:2]
    t = np.linspace(0, 1, so_diem)[:, None]
    d = p + (q - p) * t
    dx = np.maximum(np.maximum(x0 - d[:, 0], d[:, 0] - x1), 0)
    dy = np.maximum(np.maximum(y0 - d[:, 1], d[:, 1] - y1), 0)
    return float(np.min(np.hypot(dx, dy)))


def kiem_chong(khe=KHE_TOI_THIEU, khe_duong=0.05, **vat):
    """In cảnh báo các cặp vật đè / sát nhau hơn `khe` (theo khung chữ nhật bao). Gọi trước doc()/play.
        kiem_chong(vong_xe=vong_xe, nhan=khong_trung, bao_xe=bao_xe, AB=duong_AB)
    Cặp (đường thẳng Line, vật khác): đo theo ĐOẠN THẲNG (không theo hộp bao), sát hơn khe_duong → "chạm đường"
    (nhãn nằm DƯỚI đường nên chạm là bị che). Hai đường với nhau: không kiểm.
    Hình 3D (nhãn ghim hướng, đường 3D): dùng hinh_3d.kiem_nhan_duong / kiem_khi_xoay(duong=...).
    Trả về danh sách (tên1, tên2, khoảng hở). Khoảng hở âm = đang đè lên nhau."""
    ten = list(vat)
    loi = []
    for i in range(len(ten)):
        for j in range(i + 1, len(ten)):
            a, b = vat[ten[i]], vat[ten[j]]
            la, lb = isinstance(a, Line), isinstance(b, Line)
            if la and lb:
                continue
            if la or lb:
                d, m = (a, b) if la else (b, a)
                hop = (m.get_left()[0], m.get_right()[0], m.get_bottom()[1], m.get_top()[1])
                ho = ho_doan_hop(d.get_start(), d.get_end(), hop)
                if ho < khe_duong:
                    loi.append((ten[i], ten[j], round(ho, 2)))
                    print(f"[kiem_chong] {ten[i]} ↔ {ten[j]}: chạm đường (hở {ho:.2f} < {khe_duong})")
                continue
            dx = max(a.get_left()[0] - b.get_right()[0], b.get_left()[0] - a.get_right()[0])
            dy = max(a.get_bottom()[1] - b.get_top()[1], b.get_bottom()[1] - a.get_top()[1])
            ho = max(dx, dy)
            if ho < khe - 1e-3:
                loi.append((ten[i], ten[j], round(ho, 2)))
                print(f"[kiem_chong] {ten[i]} ↔ {ten[j]}: hở {ho:.2f} (< {khe})")
    return loi


def kiem_le(cam_x=0, rong=8, **vat):
    """In cảnh báo vật lố ra ngoài vùng an toàn NGANG (bị cắt hai bên / cột nút che) khi camera ở tâm x = cam_x,
    bề rộng khung rong (phóng to: rong nhỏ hơn 8). Giới hạn: TAM_X ± RONG_AN_TOAN/2, co theo rong/8.
        kiem_le(XB, pill=pill_b, k1=k1)
    Trả về danh sách (tên, phần lố); lố âm = trái, dương = phải."""
    k = rong / 8
    trai = cam_x + (TAM_X - RONG_AN_TOAN / 2) * k
    phai = cam_x + (TAM_X + RONG_AN_TOAN / 2) * k
    loi = []
    for ten, m in vat.items():
        if m.get_left()[0] < trai - 1e-3:
            loi.append((ten, round(m.get_left()[0] - trai, 2)))
        if m.get_right()[0] > phai + 1e-3:
            loi.append((ten, round(m.get_right()[0] - phai, 2)))
    for ten, d in loi:
        print(f"[kiem_le] {ten} lố {'trái' if d < 0 else 'phải'} {abs(d):.2f}")
    return loi


class SoChay(VGroup):
    """Số chạy (CHỈ khi đang đếm vật hiện ra, TG_SO_CHAY): ValueTracker + Text đơn cách. Dời/scale cả nhóm bình thường.
        s = SoChay(0, mau=VANG).move_to(...);  self.play(s.chay_den(4))"""

    def __init__(self, bat_dau=0, font_size=96, mau=VANG, nhan=None, **kw):
        super().__init__(**kw)
        self.vt = ValueTracker(bat_dau)
        self.font_size, self.mau = font_size, mau
        mau_so = so_text(8, font_size, mau)
        self.neo = Rectangle(width=mau_so.width, height=mau_so.height, stroke_opacity=0, fill_opacity=0)
        self._h0 = self.neo.height
        self.so = always_redraw(self._ve)
        self.add(self.neo, self.so)
        if nhan:
            self.nhan = Tex(nhan, font_size=font_size * 0.3, color=XAM).next_to(self.neo, DOWN, buff=0.12)
            self.add(self.nhan)

    def _ve(self):
        t = so_text(int(round(self.vt.get_value())), self.font_size, self.mau)
        t.scale(self.neo.height / self._h0)
        return t.move_to(self.neo)

    def chay_den(self, gia_tri, run_time=TG_SO_CHAY, **kw):
        kw.setdefault("rate_func", smooth)          # cho phép truyền rate_func=linear
        return self.vt.animate(run_time=run_time, **kw).set_value(gia_tri)


def so_chay(bat_dau=0, **kw):
    """Viết tắt của SoChay(...)."""
    return SoChay(bat_dau, **kw)


class VongTienDo(VGroup):
    """Vòng tròn NGOC có số ở giữa; v.chay_den(k) tô vòng tới k/tong và đếm số theo.
    chu: chữ CỐ ĐỊNH ở giữa thay cho số đếm (str → so_text, hoặc Mobject), vd
        VongTienDo(1, ban_kinh=0.95, chu=VGroup(so_text("11,6", 50, NGOC), Tex("ngày", font_size=28, color=XAM))
                   .arrange(DOWN, buff=0.08))  → v.chay_den(1) chỉ tô vòng, chữ đứng yên (ẩn lúc đầu: FadeIn(v.so))."""

    def __init__(self, tong, ban_kinh=0.55, mau=NGOC, font_size=56, mau_so=None, chu=None, **kw):
        super().__init__(**kw)
        self.tong = tong
        self.vt = ValueTracker(0)
        self.nen = Circle(radius=ban_kinh, stroke_color=XAM, stroke_width=VIEN, stroke_opacity=0.3)
        self._r0 = ban_kinh
        self.mau, self.font_size = mau, font_size
        self.mau_so = mau_so or mau
        self.cung = always_redraw(self._ve_cung)
        if chu is None:
            self.so = always_redraw(self._ve_so)
        else:
            self.so = (so_text(chu, font_size, self.mau_so) if isinstance(chu, str) else chu).move_to(self.nen)
        self.add(self.nen, self.cung, self.so)

    def _k(self):
        return self.nen.width / (2 * self._r0)

    def _ve_cung(self):
        p = self.vt.get_value() / self.tong
        r = self.nen.width / 2
        if p <= 1e-4:
            return VMobject()
        return Arc(radius=r, start_angle=PI / 2, angle=-TAU * min(p, 1), arc_center=self.nen.get_center(),
                   stroke_color=self.mau, stroke_width=VIEN * self._k() ** 0.5)

    def _ve_so(self):
        return so_text(int(round(self.vt.get_value())), self.font_size, self.mau_so).scale(self._k()).move_to(self.nen)

    def chay_den(self, k, run_time=1.0, **kw):
        kw.setdefault("rate_func", linear)
        return self.vt.animate(run_time=run_time, **kw).set_value(k)


def vong_tien_do(tong, **kw):
    """Viết tắt của VongTienDo(...)."""
    return VongTienDo(tong, **kw)


def duong_noi(a, b, cong=0.0, mau=VANG, so_net=None, stroke_width=4):
    """Đường đứt nét vàng từ điểm/vật a sang b (cong ≠ 0 → cung). Hiện bằng Create."""
    pa = a if isinstance(a, np.ndarray) else a.get_center()
    pb = b if isinstance(b, np.ndarray) else b.get_center()
    goc = Line(pa, pb) if abs(cong) < 1e-6 else ArcBetweenPoints(pa, pb, angle=cong)
    n = so_net or max(6, int(np.linalg.norm(pb - pa) / 0.18))
    return DashedVMobject(goc.set_stroke(mau, stroke_width), num_dashes=n, dashed_ratio=0.55)


def luoi_o(tong, cot=10, canh=0.28, khe=0.08, mau=NGOC):
    """Hàng/lưới ô vuông (viền) — tô dần bằng o.animate.set_fill(mau, 1)."""
    g = VGroup(*[RoundedRectangle(corner_radius=canh * 0.18, width=canh, height=canh,
                                  stroke_color=mau, stroke_width=3, fill_color=mau, fill_opacity=0)
                 for _ in range(tong)])
    return g.arrange_in_grid(cols=cot, buff=khe)


# ---------- Chuyển động ----------
def hien(mob, run_time=TG_HIEN, **kw):
    """Hiện: FadeIn + nảy nhẹ (0,9 → 1)."""
    return FadeIn(mob, scale=TI_LE_NAY, run_time=run_time, rate_func=rate_functions.ease_out_cubic, **kw)


def hien_ket_qua(mob, cho=0.25, run_time=0.5):
    """Kết quả phép tính: dừng một nhịp rồi HIỆN THẲNG (không chạy số từ 0 — SoChay chỉ dùng khi đếm)."""
    return Succession(Wait(cho), hien(mob, run_time=run_time))


def hien_lan_luot(*mobs, lech=LECH_HIEN, moi=TG_HIEN):
    """Các phần tử hiện lệch nhau ~0,08 s."""
    if len(mobs) == 1 and isinstance(mobs[0], (VGroup, Group)):
        mobs = list(mobs[0])
    n = len(mobs)
    tong = moi + lech * (n - 1)
    return LaggedStart(*[hien(m, run_time=moi) for m in mobs], lag_ratio=lech / moi if n > 1 else 0,
                       run_time=tong)


def khung_bao(nhom, le=0.9, ti_le=None):
    """(tâm, rộng) để camera.frame ôm trọn nhom với lề `le` (đơn vị), giữ tỉ lệ khung."""
    ti_le = ti_le or config.frame_width / config.frame_height
    rong = max(nhom.width + 2 * le, (nhom.height + 2 * le) * ti_le)
    return nhom.get_center(), rong


def zoom_gom(scene, nhom, le=0.9, **kw):
    """Animation: camera lùi ra gom nhom thành bức tổng thể (chỉ khi cần chỗ viết thêm)."""
    tam, rong = khung_bao(nhom, le)
    return scene.camera.frame.animate(**kw).set(width=rong).move_to(tam)


def lia_toi(scene, tam, rong=None, **kw):
    """Animation: camera lia tới tâm mới — sang ý mới chỉ lia, không zoom trang trí (rong=None giữ cỡ khung ban đầu)."""
    rong = rong or config.frame_width
    return scene.camera.frame.animate(**kw).set(width=rong).move_to(tam)
