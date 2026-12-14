"""hinh_3d.py — Đồ nghề hình không gian (ThreeDScene, Cairo), phong cách NAVY. Xây dần theo video 3D.

    from hinh_3d import *
    H = chieu_diem(O, S, I)                        # điểm phụ tính bằng code, không nhập tay
    kiem_khi_xoay(self, {"nS": nhan_S, ...}, dau=(70*DEGREES, 18*DEGREES), cuoi=(90*DEGREES, 0))
    ghim_roi_viet(self, chu)                       # chữ ghim màn hình, ghim NGAY trước Write

Bài học kỹ thuật 3D: ghi-chu\\bai-hoc.md mục "Hình 3D". Mẫu dùng: video\\thu\\THU-3D-001\\thu_3d_001.py.

Thông số hình 3D (đo từ video mẫu, đơn vị: cạnh ngắn khung = 8; stroke 1 ≈ 0,01 đơn vị):
- (thầy chỉnh 2026-12-08: nét và chấm giảm ~30%.) Cạnh hình NET_CANH 2,1; cạnh khuất đứng yên nét đứt NET_KHUAT 1,75;
  khi xoay: liền NET_XOAY 1,4, opacity OPA_XOAY 0,35.
- Đường dựng thêm (OI, OH…) NET_PHU 2,1, màu theo vai trò; đường đang nhấn mạnh NET_NHAN 2,5.
- Chấm: MỌI đỉnh có chấm R_DINH 0,045; điểm dựng thêm (O, I, H…) R_PHU 0,05. Khi xoay: bán kính ×CO_XA 0,75 (xa)
  .. ×CO_GAN 1,25 (gần) theo độ sâu; nhãn co giãn nhẹ (±CO_NHAN). Điểm đang nói tới: ×R_NOI 1,3 + quầng sáng
  (bán kính QUANG_R 2,5 lần chấm, opacity QUANG_OPA 0,35).
- Nhãn đỉnh: chữ hoa cao CAO_NHAN (đã chỉnh 0,30 → 0,24 theo video mẫu 2), nét thường (không đậm), đẩy ra ngoài hình.
- Tỉ lệ đường kính chấm / bề rộng nét ≈ 0,09 / 0,021 ≈ 4.
- Thứ tự vẽ (góp ý B24): chấm trên cùng > quầng > đường > nhãn > mặt nối > lưới đáy
  (z_index Z_CHAM 4 > Z_QUANG 3 > cạnh 1/0 > Z_NHAN −0,5 > mặt −1 > lưới −2). Nhãn đặt lệch khỏi đường đi qua điểm.
  ThreeDCamera chỉ sắp theo độ sâu các vật shade_in_3d; Line/Polygon/Dot thường xếp theo z_index → đặt z_index là đủ.
  Đường: cạnh thấy (và đường trên mặt thấy) z_index Z_CANH 1 > đường khuất/đường trong hình 0 > lưới đáy −2.
- Nền cảnh 3D trơn NEN, KHÔNG lưới nền NAVY. Mặt phẳng đáy: lưới ô vuông đều, LUÔN hiện kể cả khi xoay (luoi_day,
  theo video mẫu; thầy chốt 2026-12-08, thay mặt đáy mờ dần cũ).
- Nhãn (video mẫu 2): chữ hoa cao CAO_NHAN 0,24, cách chấm XA_NHAN 0,28; điểm thuộc mặt đáy → nhãn DƯỚI chấm
  (huong_nhan(..., tren_day=True)), điểm trên cao → nhãn ra ngoài/lên trên.
"""
from manim import *
from phong_cach_navy import TAM_X, RONG_AN_TOAN, TRANG, NEN, ho_doan_hop

# ---------- Theo video mẫu (thầy chọn 2026-12-08) ----------
MAU_CHAM = ManimColor("#F2A53A")    # chấm đỉnh màu cam
QUANG_MOI_R, QUANG_MOI_OPA = 2.0, 0.18   # quầng nhẹ ở MỌI chấm (điểm đang nói tới: QUANG_R, QUANG_OPA)
FONT_NHAN = "Courier New"           # nhãn đỉnh: chữ máy chữ, nét thường, viền nền để nổi trên nét
# Cảnh 3D: nền trơn NEN, không lưới nền NAVY; mặt đáy kẻ lưới ô luôn hiện (luoi_day).
Z_QUANG, Z_CHAM = 3, 4   # quầng, chấm luôn vẽ trên đường/mặt (z_index 0)
Z_NHAN = -0.5            # nhãn DƯỚI mọi đường (0, 1), trên mặt nối (−1) và lưới đáy (−2): không che chấm, không che cạnh
Z_CANH = 1                          # cạnh THẤY + đường nằm trên mặt thấy (vd SI trên (SBC)): đè lên đường khuất/đường
                                    # bên trong hình (OI, SO, OH… để 0) dù vẽ sau → không có nét trong đè lên SC

# ---------- Thông số hình 3D ----------
NET_CANH = 2.1                      # thầy 2026-12-08: các nét giảm ~30% (3 → 2,1)
NET_KHUAT = 1.75
NET_XOAY = 1.4
OPA_XOAY = 0.35
NET_PHU = 2.1
NET_NHAN = 2.5
R_DINH = 0.045                      # chấm giảm ~30% (0,065 → 0,045)
R_PHU = 0.05
CO_XA, CO_GAN = 0.75, 1.25          # hệ số bán kính chấm theo độ sâu (xa → gần)
CO_NHAN = 0.08                      # nhãn co giãn nhẹ: 1 ± CO_NHAN
R_NOI = 1.3                         # chấm điểm đang nói tới
QUANG_R, QUANG_OPA = 2.5, 0.35      # quầng sáng quanh điểm đang nói tới
CAO_NHAN = 0.24                     # chiều cao chữ hoa nhãn đỉnh (đo video mẫu 2: 22–26 px / 748 px ≈ 0,24)
XA_NHAN = 0.28                      # khoảng từ chấm tới tâm nhãn
LUOI_SO_O, LUOI_NET, LUOI_OPA = 8, 1, 0.14   # lưới ô mặt đáy: số ô mỗi chiều, nét, độ đậm (thầy: 0,22 → 0,14)
LUOI_NEN_OPA = 0.03                 # nền phủ rất nhạt dưới lưới
# Màu khi GIẢNG (video mẫu 3, thầy chốt 2026-12-08): mọi đường/chấm/nhãn/chữ TRẮNG; chỉ đối tượng ĐANG được nhắc tới
# mới đổi màu, đúng lúc lời/dòng chữ nhắc tên nó: đường → đỏ hồng MAU_DUONG_NOI, mặt → tô cyan MAU_MAT_NOI.
# Sang bước/ý mới: trả các đường cũ về trắng, bỏ mặt cũ. Không thêm màu nào khác.
MAU_DUONG_NOI = ManimColor("#F08A84")   # đo video mẫu 3 (lõi nét ≈ #E88A8A trên nền tối)
MAU_MAT_NOI = ManimColor("#2EBFE0")     # tô mặt: đo được (24,90,108) trên nền (16,24,32) ≈ #2EBFE0 × 0,4
OPA_MAT_NOI = 0.4
MAU_VIEN_MAT = ManimColor("#9BE0F0")    # viền mặt đang nhắc (cạnh mặt không trùng đường đã có)


def mat_noi(*diem, opa=OPA_MAT_NOI):
    """Mặt đang được nhắc tới (vd (SBC)): đa giác tô cyan MAU_MAT_NOI, không viền, z_index −1 (dưới mọi đường)."""
    return Polygon(*diem, fill_color=MAU_MAT_NOI, fill_opacity=opa, stroke_width=0).set_z_index(-1)


def doi_mau(*duong, mau=None):
    """Animation đổi màu đường khi lời nhắc tới (mặc định MAU_DUONG_NOI); mau=TRANG để trả về trắng.
    Dùng trong self.play(..., *doi_mau(SA, BC)). Đường nét đứt (DashedLine) đổi cả các đoạn con."""
    m = MAU_DUONG_NOI if mau is None else mau
    return [d.animate.set_stroke(color=m) for d in duong]


def cham(p, phu=False, mau=MAU_CHAM):
    """Chấm tại điểm 3D p: đỉnh R_DINH, điểm dựng thêm (phu=True) R_PHU. Chấm phẳng (Dot) → PHẢI ghim hướng
    (scene.camera.add_fixed_orientation_mobjects) và gắn co_gian_theo_sau để to/nhỏ theo độ sâu."""
    d = Dot(point=p, radius=R_PHU if phu else R_DINH, color=mau).set_z_index(Z_CHAM)   # luôn đè lên đường
    d.diem3d = np.array(p, dtype=float)
    d.vt_to = ValueTracker(1.0)                      # nhấn mạnh: animate d.vt_to tới R_NOI
    return d


def huong_nhan(diem, tam, tren_day=False, ngang=0.45):
    """Hướng đặt nhãn: điểm THUỘC MẶT ĐÁY (tren_day=True) → xuống dưới (−z) chếch ra ngoài theo phương ngang
    (như video mẫu: tên điểm đáy nằm dưới mặt đáy); điểm khác → từ tâm hình ra ngoài. tam: tâm hình.
    Quy tắc: nhãn điểm đáy và nhãn phụ (vd "chân đường cao") đều đặt DƯỚI đáy. Hướng chếch ra ngoài mà trúng một cạnh
    (vd đỉnh sau của đáy kiểu SGK) → truyền riêng hướng thẳng xuống np.array([0, 0, -1])."""
    v = np.asarray(diem, dtype=float) - np.asarray(tam, dtype=float)
    if not tren_day:
        return v
    v[2] = 0
    ngoai = normalize(v) * ngang if np.linalg.norm(v) > 1e-6 else np.zeros(3)
    return ngoai + np.array([0, 0, -1.0])


def luoi_day(tam, rong, so_o=LUOI_SO_O, net=LUOI_NET, opa=LUOI_OPA, nen_opa=LUOI_NEN_OPA, mau=TRANG):
    """Mặt phẳng đáy kẻ lưới ô vuông (như video mẫu): hình vuông cạnh `rong` trong mặt z = tam[2], chia so_o × so_o ô,
    mọi đường cùng độ đậm (KHÔNG mờ dần ra mép) + nền phủ rất nhạt. LUÔN hiện, kể cả khi xoay (không FadeOut).
    z_index −2: nằm dưới mọi cạnh, chấm, nhãn."""
    tam = np.asarray(tam, dtype=float)
    h, b = rong / 2, rong / so_o
    duong = VGroup()
    for k in range(so_o + 1):
        t = -h + k * b
        duong.add(Line(tam + [t, -h, 0], tam + [t, h, 0]), Line(tam + [-h, t, 0], tam + [h, t, 0]))
    duong.set_stroke(mau, width=net, opacity=opa)
    nen = Square(rong, fill_color=mau, fill_opacity=nen_opa, stroke_width=0).move_to(tam)
    return VGroup(nen, duong).set_z_index(-2)


def nhan_dinh(chu, diem, huong, xa=XA_NHAN, mau=TRANG):
    """Nhãn đỉnh: chữ máy chữ (FONT_NHAN) nét thường (KHÔNG đậm), chữ hoa cao CAO_NHAN, viền màu nền cho nổi trên nét,
    đặt tại điểm + hướng ra ngoài hình × xa. Ghim hướng như cham()."""
    t = Text(chu, font=FONT_NHAN, color=mau)
    t.scale_to_fit_height(CAO_NHAN)
    t.set_stroke(NEN, width=5, background=True)
    t.set_z_index(Z_NHAN)
    t.diem3d = np.array(diem, dtype=float) + normalize(np.asarray(huong, dtype=float)) * xa
    t.move_to(t.diem3d)
    t.vt_to = ValueTracker(1.0)
    return t


def co_gian_theo_sau(scene, *vat, ban_kinh=2.0, muc=None, tam=None):
    """Updater: chấm ×CO_XA..×CO_GAN, nhãn 1 ± CO_NHAN theo độ sâu so với camera (ban_kinh: nửa bề dày hình,
    độ sâu ±ban_kinh ứng với xa/gần nhất); nhân thêm vt_to (nhấn mạnh). Gọi sau khi tạo cham()/nhan_dinh().
    tam: tâm hình (hình dời khỏi gốc, vd khung ngang hình bên phải) — mặc định tâm camera."""
    cam = scene.camera
    tam = None if tam is None else np.asarray(tam, dtype=float)
    for m in vat:
        m.rong0 = m.width
        m.muc_sau = muc if muc is not None else (CO_NHAN if isinstance(m, (Tex, MathTex, Text)) else (CO_GAN - 1))

        def cap_nhat(m):
            phi, theta = cam.get_phi(), cam.get_theta()
            c = np.array([np.sin(phi) * np.cos(theta), np.sin(phi) * np.sin(theta), np.cos(phi)])
            goc = cam.frame_center if tam is None else tam
            s = np.clip(np.dot(m.diem3d - goc, c) / ban_kinh, -1, 1)
            m.scale_to_fit_width(m.rong0 * (1 + m.muc_sau * s) * m.vt_to.get_value())
            m.move_to(m.diem3d)

        m.add_updater(cap_nhat)
        cap_nhat(m)
    return vat


def quang_sang(d, he_so=QUANG_R, opa=QUANG_OPA):
    """Quầng sáng quanh chấm d: vòng mờ bán kính he_so × chấm, cùng màu, bám theo chấm (updater). Ghim hướng như cham().
    Mặc định = điểm đang nói tới (QUANG_R, QUANG_OPA); quầng nhẹ ở mọi chấm: quang_sang(d, QUANG_MOI_R, QUANG_MOI_OPA)."""
    q = Dot(point=d.get_center(), radius=he_so * d.width / 2, color=d.get_color(), fill_opacity=opa)
    q.add_updater(lambda q: q.scale_to_fit_width(he_so * d.width).move_to(d.get_center()))
    q.set_z_index(Z_QUANG)                           # trên đường/mặt, dưới chấm
    return q


# ---------- Quầng mềm (thầy 2026-12-10, giống hinh_phang): nhiều lớp mỏng, độ mờ giảm đều, không thấy viền ----------
# Hàm MỚI, không đổi quang_sang / Chop.sang cũ (video đã xong dựng lại vẫn như cũ). Video mới:
#   Chop(..., mem=True)                       quầng nhẹ ở mọi chấm cũng mờ dần (thay quầng một lớp)
#   self.play(*sang3(self, h.ch["H"], h.net["SA"], OI))     điểm/đường đang nhắc: quầng ĐỎ (mau="ngoc", "vang"…)
#   self.play(*tat3(h.ch["H"], h.net["SA"], OI))
from hinh_phang import lop_mo_dan, mau_quang, LOP_DIEM, LOP_NET, LOP_NHE, QUANG_MAU, MAU_SANG  # noqa: E402

Z_QUANG_DUONG = -0.7     # quầng đường: dưới mọi đường (0, 1) và nhãn (−0,5), trên mặt nối (−1), lưới đáy (−2)


def quang_mem(d, lop=LOP_DIEM, mau=MAU_SANG):
    """Quầng mềm quanh chấm d (cham()): các lớp tròn mờ dần, bám theo chấm (cả khi chấm co giãn theo độ sâu).
    PHẢI ghim hướng như cham() (sang3 tự ghim). lop: LOP_DIEM (nhấn mạnh) hoặc LOP_NHE (quầng nhẹ mọi chấm)."""
    mau, hs = mau_quang(mau)
    r = d.width / 2
    q = VGroup(*[Dot(d.get_center(), radius=k * r, color=mau, fill_opacity=o * hs, stroke_width=0) for k, o in lop])
    k_max = max(k for k, _ in lop)
    q.add_updater(lambda m: m.scale_to_fit_width(k_max * d.width).move_to(d.get_center()))
    q.set_z_index(Z_QUANG)
    return q


def _dau_cuoi(d):
    """Hai đầu của Line / DashedLine / Duong3D."""
    if isinstance(d, Duong3D):
        return d.lien.get_start(), d.lien.get_end()
    return d.get_start(), d.get_end()


def quang_duong(d, mau=MAU_SANG, lop=LOP_NET):
    """Quầng mềm dọc đường 3D (Line, DashedLine, Duong3D): các đoạn LIỀN nét to mờ dần, đầu tròn, nằm dưới đường.
    Đường khuất (nét đứt) vẫn có quầng liền để dễ nhìn. Bám hai đầu đường mỗi khung."""
    mau, hs = mau_quang(mau)
    a, b = _dau_cuoi(d)
    q = VGroup()
    for w, o in lop:
        l = Line(a, b, stroke_color=mau, stroke_width=w, stroke_opacity=o * hs)
        l.set_cap_style(CapStyleType.ROUND)
        q.add(l)

    def bam(m):
        a, b = _dau_cuoi(d)
        for l in m:
            l.put_start_and_end_on(a, b)
    q.add_updater(bam)
    q.set_z_index(Z_QUANG_DUONG)
    return q


OPA_TO3 = 0.16          # tô trong tam giác/mặt đang nhắc (cùng màu quầng)


class HinhSang3:
    """Tam giác / mặt đang được nhắc tới trong hình 3D: sáng MỌI đỉnh + MỌI cạnh cùng một màu + tô mờ bên trong.
        tg = HinhSang3(h.ch["S"], h.ch["B"], h.ch["C"], canh=[h.net["SB"], h.net["BC"], h.net["SC"]])
        self.play(*sang3(self, tg, mau="xanh")) … self.play(*tat3(tg))     # dùng chung sang3 / tat3 / chi_sang3
    dinh: chấm (cham(), có .diem3d); canh: đường đã có (Duong3D/Line) — cạnh thiếu tự tạo quầng theo hai đỉnh. to=0: không tô."""

    def __init__(self, *dinh, canh=(), to=OPA_TO3):
        self.dinh, self.to = list(dinh), to
        p = [np.asarray(getattr(d, "diem3d", d.get_center()), dtype=float) for d in dinh]
        self.p = p
        self.canh = []
        for i in range(len(p)):
            a, b = p[i], p[(i + 1) % len(p)]
            co = [c for c in canh if (np.allclose(_dau_cuoi(c)[0], a, atol=1e-4) and np.allclose(_dau_cuoi(c)[1], b, atol=1e-4))
                  or (np.allclose(_dau_cuoi(c)[0], b, atol=1e-4) and np.allclose(_dau_cuoi(c)[1], a, atol=1e-4))]
            self.canh.append(co[0] if co else Line(a, b, stroke_width=0))
        self.mat = None
        self._quang3 = None

    def _bat(self, sc, mau, doi_net, run_time):
        m, hs = mau_quang(mau)
        anim = sang3(sc, *self.dinh, *self.canh, mau=mau, doi_net=doi_net, run_time=run_time)
        if self.to:
            self.mat = Polygon(*self.p, fill_color=m, fill_opacity=self.to * hs, stroke_width=0).set_z_index(-1)
            anim.append(FadeIn(self.mat, run_time=run_time))
        self._quang3 = True
        return anim

    def _tat(self, run_time):
        anim = tat3(*self.dinh, *self.canh, run_time=run_time)
        if self.mat is not None:
            anim.append(FadeOut(self.mat, run_time=run_time))
            self.mat = None
        self._quang3 = None
        return anim


R_GOC3, KHE_CUNG3, NET_CUNG3, OPA_QUAT3, CANH_VUONG3 = 0.45, 0.08, 2.2, 0.32, 0.22


def _diem_3d(x):
    """Tọa độ 3D của chấm (cham(), có .diem3d) hoặc mảng."""
    return np.asarray(getattr(x, "diem3d", x.get_center() if isinstance(x, Mobject) else x), dtype=float)


class GocSang3:
    """Góc đang được nhắc tới trong hình 3D (vd góc SIO = GocSang3(h.ch["S"], h.ch["I"], h.ch["O"])): quạt tô + cung góc
    cùng màu + quầng mềm dọc cung, nằm TRONG mặt phẳng chứa góc. Dùng chung sang3 / tat3 / chi_sang3.
    so_cung 1–3; vuong=None → tự nhận góc vuông (≈90°) vẽ ô vuông; canh: hai cạnh góc (đường đã có) sáng theo."""

    def __init__(self, A, O, B, r=R_GOC3, so_cung=1, vuong=None, mau=None, canh=(), to=OPA_QUAT3):
        self.o = _diem_3d(O)
        a, b = _diem_3d(A) - self.o, _diem_3d(B) - self.o
        self.u = normalize(a)
        w = b - np.dot(b, self.u) * self.u
        self.w = normalize(w)
        self.th = float(np.arccos(np.clip(np.dot(self.u, normalize(b)), -1, 1)))
        self.r, self.so_cung, self.mau, self.canh, self.to = r, so_cung, mau, list(canh), to
        self.vuong = abs(self.th - PI / 2) < 1.5 * DEGREES if vuong is None else vuong
        self._vat, self._quang3 = [], None

    def _diem_cung(self, r, n=40):
        return [self.o + r * (np.cos(t) * self.u + np.sin(t) * self.w) for t in np.linspace(0, self.th, n)]

    def _bat(self, sc, mau, doi_net, run_time):
        mau = self.mau or mau
        m, hs = mau_quang(mau)
        o, u, w = self.o, self.u, self.w
        if self.vuong:
            a = CANH_VUONG3
            cung = [VMobject().set_points_as_corners([o + u * a, o + (u + w) * a, o + w * a])]
            quat = Polygon(o, o + u * a, o + (u + w) * a, o + w * a)
        else:
            cung = [VMobject().set_points_smoothly(self._diem_cung(self.r - k * KHE_CUNG3)) for k in range(self.so_cung)]
            quat = Polygon(o, *self._diem_cung(self.r))
        for c in cung:
            c.set_stroke(m, width=NET_CUNG3).set_fill(opacity=0)
        quat.set_fill(m, opacity=self.to * hs).set_stroke(width=0).set_z_index(-0.9)
        nhom = VGroup(*cung).set_z_index(Z_CANH + 0.2)
        quang = VGroup()
        for c in cung:
            for wd, op in LOP_NET:
                b = c.copy().set_stroke(m, width=wd, opacity=op * hs)
                b.set_cap_style(CapStyleType.ROUND)
                quang.add(b)
        quang.set_z_index(Z_QUANG_DUONG)
        self._vat, self._quang3 = [quat, nhom, quang], True
        return [FadeIn(quat, run_time=run_time), Create(nhom, run_time=run_time), FadeIn(quang, run_time=run_time)] \
            + sang3(sc, *self.canh, mau=mau, doi_net=doi_net, run_time=run_time)

    def _tat(self, run_time):
        anim = [FadeOut(v, run_time=run_time) for v in self._vat] + tat3(*self.canh, run_time=run_time)
        self._vat, self._quang3 = [], None
        return anim


def sang3(sc, *vat, mau=MAU_SANG, doi_net=False, run_time=0.6):
    """BẬT quầng cho chấm (Dot từ cham(), vd h.ch["H"]) / đường (Line, Duong3D) đang được nhắc tới.
    Chấm: quầng mềm nở ra + chấm to ×R_NOI (qua vt_to). Đường: quầng hiện dần dọc đường; doi_net=True → đường cũng
    đổi sang màu quầng (vd mau="ngoc" + doi_net = teal như quy tắc cũ). Vật đã sáng thì bỏ qua."""
    anim = []
    for v in vat:
        if getattr(v, "_quang3", None) is not None:
            continue
        if isinstance(v, (HinhSang3, GocSang3)):
            anim += v._bat(sc, mau, doi_net, run_time)
            continue
        if isinstance(v, Dot):
            q = quang_mem(v, LOP_DIEM, mau)
            sc.camera.add_fixed_orientation_mobjects(q)
            sc.remove(q)
            anim.append(FadeIn(q, run_time=run_time))
            if hasattr(v, "vt_to"):
                anim.append(v.vt_to.animate(run_time=run_time).set_value(R_NOI))
        else:
            q = quang_duong(v, mau)
            anim.append(FadeIn(q, run_time=run_time))
            if doi_net:
                v._mau_cu3 = v.get_stroke_color() if not isinstance(v, Duong3D) else v.lien.get_stroke_color()
                anim.append(v.animate(run_time=run_time).set_stroke(color=mau_quang(mau)[0]))
        v._quang3 = q
    return anim


def tat3(*vat, run_time=0.5):
    """TẮT quầng (và trả chấm/đường về như cũ)."""
    anim = []
    for v in vat:
        q = getattr(v, "_quang3", None)
        if q is None:
            continue
        if isinstance(v, (HinhSang3, GocSang3)):
            anim += v._tat(run_time)
            continue
        v._quang3 = None
        anim.append(FadeOut(q, run_time=run_time))
        if isinstance(v, Dot) and hasattr(v, "vt_to"):
            anim.append(v.vt_to.animate(run_time=run_time).set_value(1.0))
        elif getattr(v, "_mau_cu3", None) is not None:
            anim.append(v.animate(run_time=run_time).set_stroke(color=v._mau_cu3))
            v._mau_cu3 = None
    return anim


def chi_sang3(sc, dang_sang, *moi, **kw):
    """Chuyển nhấn mạnh: tắt vật cũ không còn nhắc, bật vật mới. Trả (anim, danh sách mới) như hinh_phang.chi_sang."""
    giu = [v for v in dang_sang if any(v is m for m in moi)]
    cu = [v for v in dang_sang if not any(v is m for m in moi)]
    return tat3(*cu) + sang3(sc, *moi, **kw), giu + [v for v in moi if not any(v is g for g in giu)]


def chieu_diem(P, A, B):
    """Hình chiếu vuông góc của điểm P lên đường thẳng AB (mảng 3 tọa độ). vd H = chieu_diem(O, S, I)."""
    P, A, B = (np.asarray(v, dtype=float) for v in (P, A, B))
    u = B - A
    return A + u * np.dot(P - A, u) / np.dot(u, u)


def giao(P1, u1, P2, u2):
    """Giao điểm hai đường thẳng ĐỒNG PHẲNG P1 + s·u1 và P2 + t·u2 (bình phương tối thiểu). vd P = giao(M, CD, A, AD)."""
    P1, u1, P2, u2 = (np.asarray(v, dtype=float) for v in (P1, u1, P2, u2))
    s, _ = np.linalg.lstsq(np.array([u1, -u2]).T, P2 - P1, rcond=None)[0]
    return P1 + s * u1


def dien_tich(*p, k=1.0):
    """Diện tích đa giác phẳng (lồi, đỉnh theo thứ tự) trong không gian; k = hệ số tọa độ (1 m = k đơn vị) → kết quả m²."""
    p = [np.asarray(v, dtype=float) for v in p]
    s = sum(np.cross(p[i] - p[0], p[i + 1] - p[0]) for i in range(1, len(p) - 1))
    return float(np.linalg.norm(s) / 2 / k ** 2)


def chieu(sc, p):
    """Tọa độ MÀN HÌNH (z = 0) của điểm 3D p ở góc camera hiện tại — để đặt vật ghim màn hình đúng chỗ điểm."""
    cam = sc.camera
    cam.reset_rotation_matrix()
    q = cam.project_point(np.asarray(p, dtype=float))
    return np.array([q[0], q[1], 0.0])


def xoay_doi(sc, theta, phi, lech_moi=None):
    """MỘT hoạt cảnh trên theta_tracker: xoay camera tới (phi, theta) và (tùy) dời ảnh hình tới lech_moi (CameraLech).
    Dùng thẳng trong play/doc, không bọc Succession (xem xoay_camera)."""
    cam = sc.camera
    t0, p0 = cam.get_theta(), cam.get_phi()
    l0 = np.array(getattr(cam, "lech_man", ORIGIN), dtype=float)
    l1 = l0 if lech_moi is None else np.asarray(lech_moi, dtype=float)

    def f(_, a):
        k = smooth(a)
        cam.theta_tracker.set_value(t0 + (theta - t0) * k)
        cam.phi_tracker.set_value(p0 + (phi - p0) * k)
        if hasattr(cam, "lech_man"):
            cam.lech_man = l0 + (l1 - l0) * k
    return UpdateFromAlphaFunc(cam.theta_tracker, f)


def nhan_so(chu_, p, huong, xa=0.3, co=28, mau=TRANG):
    """Nhãn số đo 3D (Tex, viền nền) tại p + hướng·xa. Nhớ ghim_huong(sc, nhan) rồi FadeIn."""
    t = Tex(chu_, font_size=co, color=mau)
    t.set_stroke(NEN, width=5, background=True).set_z_index(Z_NHAN)
    return t.move_to(np.asarray(p, dtype=float) + normalize(np.asarray(huong, dtype=float)) * xa)


def nhan_man(chu_, p, co=30, mau=TRANG):
    """Nhãn GHIM MÀN HÌNH tại điểm màn hình p (vd chieu(sc, trung điểm) sau khi camera nhìn thẳng một mặt):
    chữ nằm ngang, không méo phối cảnh. Kết quả cuối: mau=VANG, đặt giữa hình. Nhớ ghim_truoc(sc, nhan)."""
    return Tex(chu_, font_size=co, color=mau).set_stroke(NEN, width=5, background=True) \
        .move_to(np.asarray(p, dtype=float)).set_z_index(Z_CHAM + 1)


def vung_an_toan_3d(le=0.2):
    """(x_trai, x_phai, y_duoi, y_tren) trên màn hình theo kenh-toan\\CLAUDE.md, tự nhận kiểu khung:
    khong-gian-doc (9:16): vùng an toàn chung của kênh (x quanh TAM_X, chừa 20 % đáy, 10 % trên);
    khong-gian-ngang (16:9, frame_width > frame_height): chừa 10 % đáy (thanh điều khiển YouTube), các mép còn lại `le`."""
    W, H = config.frame_width, config.frame_height
    if W > H:
        return -W / 2 + le, W / 2 - le, -H / 2 + 0.1 * H, H / 2 - le
    return TAM_X - RONG_AN_TOAN / 2, TAM_X + RONG_AN_TOAN / 2, -H / 2 + 0.2 * H, H / 2 - 0.1 * H


def kiem_khi_xoay(scene, vat, dau, cuoi, an=(), an_tu=0.5, so_mau=24, khe=0.05, vung=None, duong=None, khe_duong=0.03):
    """Chiếu các vật (đỉnh, nhãn 3D) ở so_mau+1 góc dọc đường xoay dau=(phi, theta) → cuoi=(phi, theta):
    in vật ra ngoài vùng an toàn và cặp NHÃN chồng nhau (tên nhãn bắt đầu bằng "n"). Xong trả camera về `dau`.
    an: tên nhãn đã mờ hết từ t = an_tu (vd nhãn điểm phía sau khi nhìn dọc một cạnh) → không kiểm chồng sau đó.
    vung: (x0, x1, y0, y1) riêng cho hình (vd khung ngang: phần bên phải, dưới đề); mặc định vung_an_toan_3d().
    duong: {tên: Line/Duong3D} → kiểm thêm NHÃN CHẠM ĐƯỜNG (hở < khe_duong) ở góc đầu và góc cuối (nhãn nằm dưới đường
    → bị che; lúc đang xoay cạnh quét qua nhãn chốc lát là bình thường, không báo).
    Gọi SAU set_camera_orientation(focal_distance=...) và TRƯỚC các play. Trả về dict {lỗi: t đầu tiên}."""
    x0_at, x1_at, y0_at, y1_at = vung if vung is not None else vung_an_toan_3d()
    cam = scene.camera
    loi = {}
    for k in range(so_mau + 1):
        t = k / so_mau
        scene.set_camera_orientation(phi=dau[0] + (cuoi[0] - dau[0]) * t, theta=dau[1] + (cuoi[1] - dau[1]) * t)
        cam.reset_rotation_matrix()           # ma trận xoay chỉ làm mới khi chụp khung → không reset là chiếu sai
        hop = {}
        for ten, m in vat.items():
            q = cam.project_point(m.get_center())
            r, h = (m.width / 2, m.height / 2) if isinstance(m, (Tex, MathTex, Text)) else (0.05, 0.05)
            hop[ten] = (q[0] - r, q[0] + r, q[1] - h, q[1] + h)
            if hop[ten][0] < x0_at or hop[ten][1] > x1_at or hop[ten][2] < y0_at or hop[ten][3] > y1_at:
                loi.setdefault(f"{ten} ra ngoài vùng an toàn", t)
        nhan = [n for n in vat if n.startswith("n") and not (n in an and t >= an_tu)]
        for i in range(len(nhan)):
            for j in range(i + 1, len(nhan)):
                a, b = hop[nhan[i]], hop[nhan[j]]
                if max(a[0] - b[1], b[0] - a[1], a[2] - b[3], b[2] - a[3]) < khe:
                    loi.setdefault(f"{nhan[i]} ↔ {nhan[j]} chồng nhau", t)
        for n in (nhan if k in (0, so_mau) else ()):   # chạm đường: chỉ ở góc đầu/cuối (đang xoay thì cạnh quét qua nhãn là thường)
            for td, d in (duong or {}).items():
                p, q = _dau_doan(d)
                if ho_doan_hop(cam.project_point(p), cam.project_point(q), hop[n]) < khe_duong:
                    loi.setdefault(f"nhãn {n[1:]} chạm đường {td}", t)
    for d, t in loi.items():
        print(f"[kiem_3d] {d} (từ t={t:.2f} trên đường xoay)")
    if not loi:
        print("[kiem_3d] đường xoay: không lố, không chồng")
    scene.set_camera_orientation(phi=dau[0], theta=dau[1])
    cam.reset_rotation_matrix()
    return loi


def _dau_doan(d):
    """Hai đầu (3D) của Line hoặc Duong3D."""
    g = getattr(d, "lien", d)
    return g.get_start(), g.get_end()


def kiem_nhan_duong(scene, nhan, duong, khe=0.03):
    """Ở góc camera HIỆN TẠI: in nhãn chạm/sát hơn `khe` một đường (nhãn vẽ DƯỚI đường → chạm là bị che).
    nhan: {tên: nhãn nhan_dinh}, duong: {tên: Line/Duong3D}. Gọi sau set_camera_orientation, trước các play.
        kiem_nhan_duong(self, h.nh, {**h.net, "AC": h.AC, "SO": h.SO})
    Đường không đi cùng lúc với nhãn (vd hiện ở câu khác) vẫn bị kiểm: cảnh báo thừa thì bỏ qua. Trả về list lỗi."""
    cam = scene.camera
    cam.reset_rotation_matrix()
    loi = []
    for tn, m in nhan.items():
        c = cam.project_point(m.get_center())
        hop = (c[0] - m.width / 2, c[0] + m.width / 2, c[1] - m.height / 2, c[1] + m.height / 2)
        for td, d in duong.items():
            p, q = _dau_doan(d)
            ho = ho_doan_hop(cam.project_point(p), cam.project_point(q), hop)
            if ho < khe:
                loi.append((tn, td, round(ho, 3)))
                print(f"[kiem_3d] nhãn {tn} chạm đường {td} (hở {ho:.2f} < {khe})")
    return loi


def ghim_truoc(scene, *phan):
    """Ghim chữ vào màn hình nhưng CHƯA hiện (add_fixed_in_frame_mobjects tự add → gỡ ra), để tự Write cùng
    các hoạt cảnh hình: scene.play(Write(dong), Create(OI)). Gọi ngay trước play đó. Trả về phan."""
    for m in phan:
        scene.add_fixed_in_frame_mobjects(m)
        scene.remove(m)
    return phan


class CameraLech(ThreeDCamera):
    """ThreeDCamera dời ẢNH hình 3D trên màn hình thêm `lech_man` (đơn vị khung) SAU khi chiếu. Dùng cho khung ngang:
    đặt hình quanh gốc tọa độ (tâm xoay = frame_center = gốc), rồi dời ảnh sang nửa phải → xoay θ bao nhiêu hình vẫn
    đứng tại chỗ (cách cộng LECH vào tọa độ thì hình văng khi xoay lớn). Chữ ghim màn hình không bị dời.
        class Canh3(ThreeDScene):
            def __init__(self, **kw): super().__init__(camera_class=CameraLech, **kw)
            def construct(self): self.camera.lech_man = np.array([3.4, -1.6, 0]); ..."""
    lech_man = np.zeros(3)

    def project_points(self, points):
        p = super().project_points(points)
        p[:, 0] += self.lech_man[0]
        p[:, 1] += self.lech_man[1]
        return p


def xoay_camera(sc, theta=None, phi=None, ve=False, giu=0.15, rate_func=linear):
    """Hoạt cảnh xoay camera tới (phi, theta); ve=True: tới rồi giữ (giu = phần thời gian) rồi về góc cũ.
    Dùng trong play/doc như mọi hiệu ứng: doc(sc, 22, xoay_camera(sc, theta=T + 120*DEGREES, ve=True), toi_da=6).
    KHÔNG bọc tracker camera trong Succession/AnimationGroup lồng: ThreeDScene không thấy camera động → hình ĐỨNG YÊN
    (lỗi B24 câu 6, 22). Hàm này là 1 hoạt cảnh trên chính theta_tracker nên luôn xoay được.
    rate_func: dồn phần xoay vào một khúc thời gian, vd lambda t: min(1, 2 * t) = xoay xong ở nửa đầu."""
    cam = sc.camera
    t0, p0 = cam.get_theta(), cam.get_phi()
    t1 = t0 if theta is None else theta
    p1 = p0 if phi is None else phi
    nua = (1 - giu) / 2

    def k(a):
        if not ve:
            return smooth(a)
        if a < nua:
            return smooth(a / nua)
        return 1.0 if a < 1 - nua else smooth((1 - a) / nua)

    def cap_nhat(_, a):
        cam.theta_tracker.set_value(t0 + (t1 - t0) * k(a))
        cam.phi_tracker.set_value(p0 + (p1 - p0) * k(a))

    return UpdateFromAlphaFunc(cam.theta_tracker, cap_nhat, rate_func=rate_func)


class CameraXien(CameraLech):
    """CameraLech + phép chiếu SONG SONG kiểu SGK (ma trận Q 2×3) ở góc nhìn chính: đáy bình hành ra đúng hình bình hành
    (phối cảnh làm nó thành hình thang). φ ≤ phi_thuong → chiếu thường (nhìn từ trên vẫn thấy đáy vuông/đều thật);
    giữa hai mức trộn mượt theo φ. Dùng (L11-B24-003):
        def __init__(self, **kw): ThreeDScene.__init__(self, camera_class=CameraXien, **kw)
        ... mo_canh5(self, PHI, THETA, LECH)
        self.camera.Q = khop_anh(ANH, D) (theo ảnh)  hoặc  self.camera.generate_rotation_matrix()[:2].copy() (theo góc)
        self.camera.phi_xien = PHI
    Lấy ma trận theo góc PHẢI dùng generate_rotation_matrix(): get_rotation_matrix() trong construct còn là bản cũ."""
    Q, phi_xien, phi_thuong = None, 70 * DEGREES, 25 * DEGREES

    def project_points(self, points):
        p = ThreeDCamera.project_points(self, points)
        if self.Q is not None:
            w = smooth(float(np.clip((self.get_phi() - self.phi_thuong) / (self.phi_xien - self.phi_thuong), 0, 1)))
            if w > 0:
                X = np.asarray(points, dtype=float) - self.frame_center
                p[:, :2] = (1 - w) * p[:, :2] + w * (X @ self.Q.T) * self.get_zoom()
        p[:, 0] += self.lech_man[0]
        p[:, 1] += self.lech_man[1]
        return p


def khop_anh(anh, D, cao_man=4.1, ten="SABCDO", goc="O", tren="S", duoi="D"):
    """Ma trận Q (2×3) cho CameraXien: tọa độ 3D → tọa độ màn (gốc tại điểm `goc`), khớp ẢNH thầy gửi (bình phương nhỏ
    nhất trên các điểm `ten`). anh = {tên: (x_px, y_px)} đo trên ảnh (y hướng xuống); D = {tên: tọa độ 3D}.
    cao_man: khoảng cách dọc `tren` → `duoi` trên màn (đơn vị khung)."""
    k = cao_man / (anh[duoi][1] - anh[tren][1])
    X = np.array([D[t] for t in ten])
    T = np.array([[(anh[t][0] - anh[goc][0]) * k, -(anh[t][1] - anh[goc][1]) * k] for t in ten])
    Q, *_ = np.linalg.lstsq(X, T, rcond=None)
    return Q.T


def thu_phong(sc, z1):
    """Hoạt cảnh đổi zoom camera tới z1 (trên zoom_tracker, như xoay_camera), vd thu 0,8 khi nhìn từ trên cho đáy
    khỏi chạm chữ, rồi thu_phong(sc, 1.0) khi về góc cũ."""
    cam = sc.camera
    z0 = cam.zoom_tracker.get_value()
    return UpdateFromAlphaFunc(cam.zoom_tracker, lambda m, a: m.set_value(z0 + (z1 - z0) * smooth(a)))


def doi_lech(sc, moi):
    """Hoạt cảnh dời ẢNH hình (CameraLech.lech_man) tới `moi`, chạy cùng nhìn từ trên / về nghiêng."""
    cam = sc.camera
    l0, l1 = np.array(cam.lech_man, dtype=float), np.array(moi, dtype=float)

    def f(_, a):
        cam.lech_man = l0 + (l1 - l0) * smooth(a)
    return UpdateFromAlphaFunc(Mobject(), f)


def an_duong(sc, *duong):
    """Bỏ hẳn Duong3D (hoặc vật có updater đặt độ mờ) khỏi cảnh. FadeOut KHÔNG làm mờ được Duong3D vì updater đặt lại
    độ mờ mỗi khung (lỗi L11-B24-003: nét đứt AH còn ở 3:02). Gọi sau hoạt cảnh muốn ẩn, hoặc thay FadeOut."""
    for d in duong:
        d.clear_updaters()
        sc.remove(d, *d.submobjects)


def huong_camera(cam):
    """Vectơ đơn vị từ tâm hình về phía camera (theo φ, θ hiện tại)."""
    phi, theta = cam.get_phi(), cam.get_theta()
    return np.array([np.sin(phi) * np.cos(theta), np.sin(phi) * np.sin(theta), np.cos(phi)])


def mat_thay(mat, tam, c):
    """Mặt (danh sách ≥ 3 đỉnh) của khối lồi có tâm `tam` có quay về phía camera (hướng c) không."""
    a, b, d = (np.asarray(p, dtype=float) for p in mat[:3])
    n = np.cross(b - a, d - a)
    if np.dot(n, np.asarray(tam, dtype=float) - a) > 0:
        n = -n
    return np.dot(n, c) > 1e-9


class Duong3D(VGroup):
    """Đoạn AB của khối lồi TỰ đổi nét theo góc nhìn (updater, chạy cả khi xoay):
    thấy → liền NET (z_index Z_CANH, đè đường trong); khuất + đứng yên → nét đứt NET_KHUAT; khuất + đang xoay → liền
    mảnh NET_XOAY, mờ OPA_XOAY (nét đứt nhấp nháy khi xoay). Đang xoay = góc camera đổi so với khung trước.
    mat: các mặt chứa đoạn (mỗi mặt = list đỉnh); khuất khi MỌI mặt đó quay lưng. mat=[] → đường bên trong khối
    (SO, KI…), luôn khuất. mat=None → luôn thấy. Đổi màu: doi_mau(d) như Line. Hiện: Create(d) (không FadeIn)."""

    def __init__(self, scene, a, b, mat=None, tam=ORIGIN, net=NET_CANH, mau=TRANG, dash=0.1):
        self.lien = Line(a, b, color=mau, stroke_width=net)
        self.dut = DashedLine(a, b, color=mau, stroke_width=NET_KHUAT, dash_length=dash, dashed_ratio=0.55)
        super().__init__(self.lien, self.dut)
        self.cam, self.mat, self.tam, self.net = scene.camera, mat, np.asarray(tam, dtype=float), net
        self._goc = None
        self.add_updater(lambda m: m.cap_nhat())
        self.cap_nhat()

    def khuat(self):
        if self.mat is None:
            return False
        c = huong_camera(self.cam)
        return not any(mat_thay(m, self.tam, c) for m in self.mat)

    def cap_nhat(self):
        goc = (self.cam.get_phi(), self.cam.get_theta())
        xoay = self._goc is not None and max(abs(goc[0] - self._goc[0]), abs(goc[1] - self._goc[1])) > 1e-7
        self._goc = goc
        if not self.khuat():
            self.lien.set_stroke(width=self.net, opacity=1)
            self.dut.set_stroke(opacity=0)
            self.set_z_index(Z_CANH)
        elif xoay:
            self.lien.set_stroke(width=NET_XOAY, opacity=OPA_XOAY)
            self.dut.set_stroke(opacity=0)
            self.set_z_index(0)
        else:
            self.lien.set_stroke(opacity=0)
            self.dut.set_stroke(width=NET_KHUAT, opacity=1)
            self.set_z_index(0)
        return self


def goc_vuong_3d(dinh, P, Q, a=0.18, net=1.4, mau=TRANG):
    """Ký hiệu góc vuông tại `dinh` giữa hai tia dinh→P và dinh→Q (nằm trong mặt chứa hai tia)."""
    dinh = np.asarray(dinh, dtype=float)
    u = normalize(np.asarray(P, dtype=float) - dinh) * a
    v = normalize(np.asarray(Q, dtype=float) - dinh) * a
    return VMobject(stroke_color=mau, stroke_width=net).set_points_as_corners([dinh + u, dinh + u + v, dinh + v])


def vach_bang(a, b, phap, so=1, dai=0.16, khe=0.06, net=1.6, mau=TRANG):
    """Vạch đánh dấu đoạn bằng nhau ở giữa đoạn ab: `so` vạch (1, 2, 3 cho các cặp khác nhau), vuông góc với ab
    trong mặt có pháp tuyến `phap` (vd OUT cho đoạn trên mặt đáy; np.cross(A - S, C - S) cho đoạn trong (SAC))."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    doc_ = normalize(b - a)
    ngang = normalize(np.cross(doc_, np.asarray(phap, dtype=float))) * dai / 2
    m = (a + b) / 2
    return VGroup(*[Line(m + (k - (so - 1) / 2) * khe * doc_ - ngang, m + (k - (so - 1) / 2) * khe * doc_ + ngang,
                         stroke_width=net, color=mau) for k in range(so)])


def dem_nguoc(giay=3, r=0.42, mau=TRANG):
    """Vòng đếm ngược (như video mẫu 4) khi hỏi người xem: vòng mờ + cung chạy hết + số giây ở giữa.
    Trả về (vat, hoat_canh): ghim (ghim_truoc) rồi play(FadeIn(vat)); play(hoat_canh, run_time=giay, rate_func=linear)."""
    t = ValueTracker(giay)
    nen = Circle(radius=r, stroke_color=mau, stroke_width=2, stroke_opacity=0.25)
    cung = always_redraw(lambda: Arc(radius=r, start_angle=PI / 2, angle=-TAU * max(t.get_value(), 1e-3) / giay,
                                     arc_center=nen.get_center(), stroke_color=mau, stroke_width=4))
    # arc_center: cung vẽ lại MỖI khung → phải bám tâm vòng nền (thiếu thì cung nằm ở gốc tọa độ, lệch khỏi vòng)
    # Số tạo SẴN (giay … 1), chỉ đổi độ hiện: Integer.set_value tạo chữ số con MỚI, không được ghim
    # (fixed_in_frame) → ThreeDScene chiếu chúng theo camera, số chạy lệch xa khỏi vòng.
    so = VGroup(*[Integer(k, font_size=40, color=mau).move_to(nen) for k in range(giay, 0, -1)])

    def _hien(m):
        k = int(np.ceil(t.get_value() - 1e-6))
        for i, c in enumerate(m):
            c.set_opacity(1 if giay - i == k else 0)
    so.add_updater(_hien)
    _hien(so)
    return VGroup(nen, cung, so), t.animate.set_value(0)


def ghim_roi_viet(scene, *phan, run_time=1.0, lech=0.0):
    """Chữ ghim màn hình (ThreeDScene): ghim TỪNG phần ngay trước khi Write phần đó.
    add_fixed_in_frame_mobjects tự add (chữ hiện ngay) → gỡ ra rồi mới Write. lech: nghỉ giữa các phần (giây)."""
    for m in phan:
        scene.add_fixed_in_frame_mobjects(m)
        scene.remove(m)
        scene.play(Write(m), run_time=run_time)
        if lech:
            scene.wait(lech)


# =====================================================================================================
# Hình chóp S.ABCD dùng chung (chuyển từ L11-B24-001 ngày 08/12/2026)
# =====================================================================================================
MAT_CHOP = {"SAB": "SAB", "SBC": "SBC", "SCD": "SCD", "SDA": "SDA", "day": "ABCD"}
CANH_CHOP = {"AB": ["SAB", "day"], "BC": ["SBC", "day"], "CD": ["SCD", "day"], "DA": ["SDA", "day"],
             "SA": ["SAB", "SDA"], "SB": ["SAB", "SBC"], "SC": ["SBC", "SCD"], "SD": ["SCD", "SDA"]}
CANH_DAY, CANH_BEN = ("AB", "BC", "CD", "DA"), ("SA", "SB", "SC", "SD")
PHI_TREN = 0.6 * DEGREES        # "nhìn từ trên xuống" (phi = 0 tuyệt đối làm hướng θ không xác định)


def ghim_huong(sc, *vat):
    """Vật phẳng (chấm, nhãn, quầng) luôn quay mặt về camera; gỡ khỏi cảnh để tự FadeIn sau."""
    sc.camera.add_fixed_orientation_mobjects(*vat)
    sc.remove(*vat)


class Chop:
    """Hình chóp S.ABCD: cạnh tự đổi nét (Duong3D), lưới đáy, chấm, nhãn, quầng của MỌI điểm trong D_.
    D_: {tên: tọa độ} có đủ S, A, B, C, D (+ điểm phụ). phu: tên điểm phụ (chấm R_PHU).
    tren_day: các điểm thuộc đáy (nhãn dưới chấm). huong_rieng / xa_rieng: chỉnh nhãn riêng từng điểm.
    s.net[cạnh], s.ch / s.nh / s.q / s.qm [điểm]; s.duong(a, b, mat) tạo đường thêm (mat=["day"]: đường trong đáy).
    Nhìn từ trên xuống: s.nhin_tu_tren(...) / s.ve_nghieng() (ẩn S + cạnh bên, đường đáy thành nét liền, dời nhãn)."""

    def __init__(s, sc, D_, phu="", huong_rieng=None, tren_day="ABCD", xa_rieng=None, ban_kinh=2.1, mem=False):
        """mem=True (video mới, thầy 2026-12-10): quầng nhẹ ở mọi chấm mờ dần nhiều lớp (quang_mem, LOP_NHE);
        nhấn mạnh điểm/đường dùng sang3 / tat3 (quầng mềm) thay s.sang."""
        s.sc, s.D = sc, D_
        s.tam = sum(D_[t] for t in "SABCD") / 5
        s.tam_day = sum(D_[t] for t in "ABCD") / 4
        s.duong_day = []                                    # mọi đường nằm trong đáy (để nhìn từ trên thành nét liền)
        s.net = {e: s.duong(e[0], e[1], fs) for e, fs in CANH_CHOP.items()}
        s.day = luoi_day(np.array([s.tam_day[0], s.tam_day[1], -0.01]), rong=5.6)
        s.ch = {t: cham(p, phu=t in phu) for t, p in D_.items()}
        huong = {t: huong_nhan(D_[t], s.tam_day, tren_day=True) for t in tren_day}
        huong["S"] = OUT
        huong.update(huong_rieng or {})
        s.nh = {t: nhan_dinh(t, D_[t], huong[t], xa=(xa_rieng or {}).get(t, XA_NHAN)) for t in D_}
        s.q = {t: quang_sang(d) for t, d in s.ch.items()}
        ghim_huong(sc, *s.ch.values(), *s.nh.values(), *s.q.values())
        co_gian_theo_sau(sc, *s.ch.values(), *s.nh.values(), ban_kinh=ban_kinh)
        if mem:                                     # tạo SAU co_gian (chấm đã đúng cỡ) để quầng bám đúng bề rộng chấm
            s.qm = {t: quang_mem(d, LOP_NHE, d.get_color()) for t, d in s.ch.items()}
        else:
            s.qm = {t: quang_sang(d, QUANG_MOI_R, QUANG_MOI_OPA) for t, d in s.ch.items()}
        ghim_huong(sc, *s.qm.values())
        s._tren = None

    def duong(s, a, b, mat=None):
        """mat: tên các mặt chứa đoạn (["SAB"]…); [] = đường bên trong khối; None = luôn thấy."""
        m = None if mat is None else [[s.D[t] for t in MAT_CHOP[f]] for f in mat]
        d = Duong3D(s.sc, s.D[a], s.D[b], mat=m, tam=s.tam)
        if mat and "day" in mat:
            s.duong_day.append(d)
        return d

    def diem(s, t):
        return VGroup(s.qm[t], s.ch[t], s.nh[t])

    def sang(s, t, bat=True):
        """Điểm đang nói tới: quầng + chấm to (bat=False: trả về)."""
        return [FadeIn(s.q[t]) if bat else FadeOut(s.q[t]), s.ch[t].vt_to.animate.set_value(R_NOI if bat else 1.0)]

    def canh_hien(s):
        return LaggedStart(*[Create(e) for e in s.net.values()], lag_ratio=0.08)

    def don_nhan(s, ten, duong, xa=XA_NHAN, khe_nhan=0.1, z_cho=None):
        """Ở góc camera HIỆN TẠI: dò hướng nhãn cho các điểm `ten` (chuỗi tên) sao cho xa MỌI đường trong `duong`
        ({tên: Line/Duong3D}, như kiem_nhan_duong) và không chồng nhãn khác. Thử 16 hướng ngang × 3 độ cao,
        chọn hướng có khoảng hở nhỏ nhất lớn nhất. In hướng đã chọn. Gọi sau mo_canh_3d, trước các play.
        z_cho: {tên: (các độ cao thử)} — vd điểm thuộc đáy chỉ thử (-0.9,) để nhãn luôn DƯỚI (L11-B13-001)."""
        cam = s.sc.camera
        cam.reset_rotation_matrix()

        def hop(m, c):
            return (c[0] - m.width / 2, c[0] + m.width / 2, c[1] - m.height / 2, c[1] + m.height / 2)

        doan = [tuple(cam.project_point(p) for p in _dau_doan(d)) for d in duong.values()]
        for t in ten:
            m = s.nh[t]
            khac = [hop(s.nh[u], cam.project_point(s.nh[u].get_center())) for u in s.nh if u != t]
            tot, chon = -9.0, None
            for z in (z_cho or {}).get(t, (-0.9, 0.0, 0.7)):
                for k in range(16):
                    v = np.array([np.cos(k * PI / 8), np.sin(k * PI / 8), z])
                    p = s.D[t] + normalize(v) * xa
                    h = hop(m, cam.project_point(p))
                    ho = min([ho_doan_hop(a, b, h) for a, b in doan] or [9.0])
                    for o in khac:
                        dx = max(o[0] - h[1], h[0] - o[1]); dy = max(o[2] - h[3], h[2] - o[3])
                        ho = min(ho, max(dx, dy) - khe_nhan + 0.03)
                    if ho > tot:
                        tot, chon = ho, p
            m.diem3d = chon
            m.move_to(chon)
            print(f"[kiem_3d] don_nhan {t}: hở {tot:.2f}")

    def nhin_tu_tren(s, theta=0.0, huong=None, an=(), xa=0.34):
        """Hoạt cảnh (list, đưa vào doc/play): camera nhìn thẳng từ trên xuống, mờ S + cạnh bên + `an` (mặt cyan…),
        mọi đường trong đáy thành nét liền, nhãn điểm đáy dời ra ngang (nhìn từ trên, nhãn "dưới chấm" trùng chấm).
        huong: {tên: vectơ ngang} cho nhãn điểm phụ; đỉnh đáy mặc định ra ngoài từ tâm đáy."""
        cam = s.sc.camera
        nhan_moi = {}
        for t in s.D:
            if t == "S":
                continue
            v = (huong or {}).get(t)
            if v is None:
                v = s.D[t] - s.tam_day
                if np.linalg.norm(v[:2]) < 1e-6:
                    v = np.array([1.0, 1.0, 0.0])
            v = np.array([v[0], v[1], 0.0], dtype=float)
            nhan_moi[t] = s.D[t] + normalize(v) * xa
        an = [m for m in an]
        s._tren = dict(goc=(cam.get_phi(), cam.get_theta()), an=an,
                       nhan={t: s.nh[t].diem3d.copy() for t in nhan_moi})
        return [xoay_camera(s.sc, theta=theta, phi=PHI_TREN), s._doi_nhan(nhan_moi, phang=True),
                FadeOut(s.diem("S")), *[FadeOut(s.net[e]) for e in CANH_BEN], *[FadeOut(m) for m in an]]

    def ve_nghieng(s, hien=None):
        """Ngược nhin_tu_tren: về góc cũ, hiện lại S + cạnh bên + vật đã ẩn (hien: thay danh sách vật hiện lại)."""
        t0 = s._tren
        an = t0["an"] if hien is None else list(hien)
        return [xoay_camera(s.sc, theta=t0["goc"][1], phi=t0["goc"][0]), s._doi_nhan(t0["nhan"], phang=False),
                FadeIn(s.diem("S")), *[FadeIn(s.net[e]) for e in CANH_BEN], *[FadeIn(m) for m in an]]

    def _doi_nhan(s, moi, phang):
        cu = {t: s.nh[t].diem3d.copy() for t in moi}
        mat_cu = {id(d): d.mat for d in s.duong_day}
        if phang:
            s._mat_day = mat_cu

        def f(_, a):
            k = smooth(a)
            for t, p in moi.items():
                s.nh[t].diem3d = cu[t] + (p - cu[t]) * k
            for d in s.duong_day:
                d.mat = (None if a > 0.5 else mat_cu[id(d)]) if phang else \
                        (s._mat_day.get(id(d), d.mat) if a > 0.5 else None)
        return UpdateFromAlphaFunc(Mobject(), f)
