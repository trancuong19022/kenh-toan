r"""hinh_phang.py — Vẽ hình PHẲNG (lớp 9: đường tròn, tam giác…) cùng kiểu với hình 3D mẫu 5, có quầng sáng nhấn mạnh.

    from hinh_phang import *
    A = Diem("A", [1, 2, 0], UR)            # chấm cam + quầng nhẹ + nhãn máy chữ (giống 3D)
    O = Diem("O", ORIGIN, DL, phu=True)
    c = duong_tron(O, 2);  ab = doan(A, B)
    self.play(*sang(A, ab))                   # điểm/đoạn ĐANG NHẮC TỚI: quầng sáng ĐỎ (kiểu highlight)
    self.play(*tat(A, ab))                    # sang ý mới: tắt quầng

Tính toán (giao điểm, tiếp điểm, tâm ngoại/nội tiếp…): dùng extra_hinhhocphang (đã sửa lỗi 2026-12-10; bán kính lấy
bằng ban_kinh(c), đúng cả khi đường tròn đã scale). Mẫu dùng: video\thu\THU-2D-001\thu_2d_001.py.

Quy ước (thầy 2026-12-10):
- Chấm, nhãn, nét, nền như hình 3D mẫu 5: chấm cam #D89848 r 0,045 + quầng nhẹ cùng màu; nhãn máy chữ (Courier New) nét
  thường, chữ hoa cao 0,29, viền màu nền; nét 2,1; nền #131B24; hình, chữ TRẮNG.
- Điểm được nhắc tới: quầng sáng ĐỎ MAU_SANG nhiều lớp mờ dần + vòng đỏ mảnh, chấm to ×R_NOI.
- Đoạn / đường tròn / cung được nhắc tới: thêm quầng đỏ chạy dọc nét (nhiều lớp nét to mờ dần nằm DƯỚI nét);
  nét giữ màu (muốn đổi màu nét thì sang(..., doi_net=True) → nét cũng đỏ).
- Sang ý mới: tat() các vật cũ trước khi sang() vật mới — mỗi lúc chỉ sáng vật đang nói tới.
"""
from manim import *
from phong_cach_navy import TRANG

# ---------- Thông số (lấy theo hình 3D mẫu 5 để hai loại video cùng một kiểu) ----------
NEN2 = ManimColor("#131B24")
MAU_CHAM2 = ManimColor("#D89848")
R_DINH2, R_PHU2 = 0.045, 0.05
FONT_NHAN2 = "Courier New"
CAO_NHAN2 = 0.29                           # chiều cao CHỮ CÁI nhãn (không tính dấu phẩy, chỉ số)
XA_NHAN2 = 0.30                            # tâm chấm → tâm nhãn
NET2 = 2.1
NET_KHUAT2 = 1.75

# Quầng sáng nhấn mạnh (highlight)
MAU_SANG = ManimColor("#FF4B4B")           # đỏ sáng, nổi trên nền tối (mặc định)
# Bảng màu quầng: sang(A, mau="vang") hoặc mau=ManimColor(...). Màu nhạt (vàng, trắng) tự giảm độ đậm (HE_SO_OPA)
# để giữa quầng không bệt.
QUANG_MAU = {
    "do": MAU_SANG,
    "cam": ManimColor("#FF8A3D"),
    "vang": ManimColor("#F5C542"),
    "xanh_la": ManimColor("#4FE08A"),
    "ngoc": ManimColor("#4FD1B5"),          # = teal đường nhấn của 3D
    "xanh": ManimColor("#3DB8FF"),
    "tim": ManimColor("#B57CFF"),
    "hong": ManimColor("#FF6FB5"),
    "trang": ManimColor("#F3F5F9"),
}
HE_SO_OPA = {"vang": 0.85, "trang": 0.7}
R_NOI2 = 1.35                              # chấm điểm đang nói tới to lên
def lop_mo_dan(trong, ngoai, dinh, so_lop=18, mu=2.0):
    """Các lớp (kích thước, opacity) từ NGOÀI vào TRONG, chồng lên nhau cho độ đậm tổng giảm ĐỀU từ `dinh` (sát tâm)
    về 0 (mép ngoài) theo (1 − t)^mu — nhiều lớp mỏng nên không thấy viền từng lớp (thầy 2026-12-10).
    Mỗi lớp tính sao cho độ đậm cộng dồn đúng đường cong: o_k = 1 − (1 − A_k)/(1 − A_{k−1})."""
    lop, truoc = [], 0.0
    for k in range(so_lop):
        t = 1 - k / (so_lop - 1)                    # 1 = mép ngoài … 0 = sát tâm
        kich = trong + (ngoai - trong) * t
        A = dinh * (1 - t) ** mu if k else dinh * 0.004
        lop.append((kich, max(0.0, 1 - (1 - A) / (1 - truoc))))
        truoc = A
    return tuple(lop)


# Quầng điểm: bán kính 1,2 → 6,5 lần chấm, giữa đậm 0,8; quầng nét: bề rộng 3 → 32, sát nét đậm 0,75.
LOP_DIEM = lop_mo_dan(1.2, 6.5, 0.80, mu=1.5)   # mu nhỏ hơn: quầng điểm loang rộng hơn
LOP_NET = lop_mo_dan(3, 32, 0.75)
# Quầng nhẹ cùng màu ở MỌI chấm (lúc chưa nhắc): cũng mờ dần nhiều lớp, không thấy viền (thầy 2026-12-10).
LOP_NHE = lop_mo_dan(1.0, 3.0, 0.40, so_lop=14, mu=1.6)

# Thứ tự vẽ: chấm > quầng điểm > nhãn > nét > quầng nét > mặt
Z_MAT2, Z_QUANG_NET, Z_NET2, Z_NHAN2, Z_QUANG_DIEM, Z_CHAM2 = -1, 0.5, 1, 2, 3, 4


def _p(x):
    """Tọa độ của Diem / Dot / mảng."""
    if isinstance(x, Diem):
        return x.p.copy()
    if isinstance(x, Mobject):
        return x.get_center()
    return np.array(x, dtype=float)


# ---------- Nhãn ----------
def nhan_diem(chu, p, huong=UP, xa=XA_NHAN2, mau=TRANG):
    """Nhãn điểm máy chữ, nét thường. Hỗ trợ dấu phẩy (A', A'') và chỉ số (O_1, O_2):
    dựng RỜI chữ cái + dấu/chỉ số và ghép sát (Text("A'") của Courier để hở rộng, nhìn thành "A '")."""
    goc = chu.replace("'", "")
    so_phay = len(chu) - len(goc)
    ten, _, chi_so = goc.partition("_")
    t = Text(ten, font=FONT_NHAN2, color=mau)
    t.scale(CAO_NHAN2 / t[0].height)           # cỡ theo CHỮ CÁI đầu: A, M, O… cao như nhau
    g = VGroup(t)
    if chi_so:
        s = Text(chi_so, font=FONT_NHAN2, color=mau)
        s.scale(0.62 * CAO_NHAN2 / s[0].height)
        s.next_to(t, RIGHT, buff=0.02).align_to(t, DOWN).shift(DOWN * 0.08)
        g.add(s)
    truoc = t
    for _ in range(so_phay):                     # từng dấu phẩy rời, xếp sát (Text("''") hở cả một ô chữ)
        ph = Text("'", font=FONT_NHAN2, color=mau)
        ph.scale(0.45 * CAO_NHAN2 / ph[0].height)
        ph.next_to(truoc, RIGHT, buff=0.015 if truoc is t else 0.025).align_to(t, UP).shift(UP * 0.02)
        g.add(ph)
        truoc = ph
    g.set_stroke(NEN2, width=5, background=True)
    h = np.asarray(huong, dtype=float)
    g.move_to(np.asarray(p, dtype=float) + (normalize(h) * xa if np.linalg.norm(h) > 1e-9 else 0))
    g.set_z_index(Z_NHAN2)
    return g


# ---------- Điểm ----------
class Diem(VGroup):
    """Điểm = quầng nhẹ + chấm cam + nhãn. Thuộc tính: .p (tọa độ), .cham, .quang_nhe, .nhan.
    ten=None / "" → chỉ chấm (điểm chưa nhắc tên thì ẩn nhãn: Diem(..., an_nhan=True), hiện sau bằng FadeIn(d.nhan))."""

    def __init__(self, ten, p, huong=UP, phu=False, xa=XA_NHAN2, mau=MAU_CHAM2, an_nhan=False, **kw):
        super().__init__(**kw)
        self.p = np.array(p, dtype=float)
        self.ten = ten
        r = R_PHU2 if phu else R_DINH2
        self.cham = Dot(self.p, radius=r, color=mau).set_z_index(Z_CHAM2)
        self.quang_nhe = VGroup(*[Dot(self.p, radius=k * r, color=mau, fill_opacity=o, stroke_width=0)
                                  for k, o in LOP_NHE]).set_z_index(Z_QUANG_DIEM - 0.1)
        self.add(self.quang_nhe, self.cham)
        self.nhan = nhan_diem(ten, self.p, huong, xa) if ten else VGroup()
        if ten and not an_nhan:
            self.add(self.nhan)

    def dat_nhan(self, huong, xa=XA_NHAN2):
        """Đổi hướng nhãn (nhãn đè đường thì đặt hướng riêng)."""
        self.nhan.move_to(self.p + normalize(np.asarray(huong, dtype=float)) * xa)
        return self

    def nhan_tranh(self, *net, khe=0.12):
        """Đặt nhãn vào CHỖ TRỐNG NHẤT quanh điểm, né các nét (Line / Circle) truyền vào (thầy 2026-12-11: nhãn M
        không chạm cạnh). Xem huong_nhan_trong. Trả self."""
        if len(self.nhan):
            h, xa = huong_nhan_trong(self.p, net, self.nhan.width, self.nhan.height, khe=khe)
            self.dat_nhan(h, xa)
        return self


def _kc_doan(q, a, b):
    ab = b - a
    t = np.clip(np.dot(q - a, ab) / max(np.dot(ab, ab), 1e-12), 0, 1)
    return np.linalg.norm(q - (a + t * ab))


def huong_nhan_trong(p, net, rong, cao, khe=0.12, xa_min=XA_NHAN2):
    """(hướng, xa) đặt nhãn rộng×cao quanh điểm p sao cho KHUNG nhãn xa mọi nét nhất (thử 72 hướng × 4 mức xa).
    net: Line (đoạn) / Circle (đường tròn). Chọn hướng có khoảng hở ≥ khe gần điểm nhất; không có thì hở lớn nhất."""
    p = np.asarray(p, dtype=float)
    doan_, tron_ = [], []
    for n in net:
        if isinstance(n, Circle):
            tron_.append((n.get_center(), n.width / 2))
        else:
            doan_.append((n.get_start(), n.get_end()))
    mau = [np.array([x, y, 0.0]) for x in np.linspace(-rong / 2, rong / 2, 5) for y in np.linspace(-cao / 2, cao / 2, 5)]
    tot, tot_xa = None, None
    for xa in [xa_min, xa_min + 0.06, xa_min + 0.12, xa_min + 0.2]:
        ung = []
        for g in np.linspace(0, 2 * PI, 72, endpoint=False):
            h = np.array([np.cos(g), np.sin(g), 0.0])
            c = p + h * xa
            d = min([_kc_doan(c + m, a, b) for m in mau for a, b in doan_] +
                    [abs(np.linalg.norm(c + m - o) - r) for m in mau for o, r in tron_] + [9.0])
            ung.append((d, h))
        d, h = max(ung, key=lambda x: x[0])
        if d >= khe:
            return h, xa
        if tot is None or d > tot[0]:
            tot, tot_xa = (d, h), xa
    return tot[1], tot_xa


def _mau_net(vat, buoc=0.03):
    """Lấy mẫu điểm DỌC ĐÚNG đường vẽ của mọi vật (đoạn, đường tròn, nét đứt, ô vuông góc, cung, vạch…), mỗi ~buoc."""
    from manim.utils.bezier import bezier
    pts = []
    for m in vat:
        for sm in m.family_members_with_points():
            P = sm.points
            for i in range(0, len(P) - 3, 4):
                q = P[i:i + 4]
                dai = np.linalg.norm(q[3] - q[0]) + 1e-9
                n = max(2, int(dai / buoc) + 1)
                f = bezier(q)
                pts.extend(f(t) for t in np.linspace(0, 1, n))
    return np.array(pts)[:, :2] if pts else np.zeros((0, 2))


def _kc_hop(c, nua, pts):
    """Khoảng cách nhỏ nhất từ các điểm pts (N×2) tới hình chữ nhật tâm c, nửa kích thước nua (0 = chạm/chồng)."""
    if len(pts) == 0:
        return 9.0
    d = np.maximum(np.abs(pts - c[:2]) - nua, 0.0)
    return float(np.sqrt((d ** 2).sum(axis=1)).min())


def giao_khong_ten(vat, diem, ban_kinh=0.12):
    """Giao điểm giữa các ĐOẠN thẳng trong vat (Line/DashedLine) mà KHÔNG trùng điểm có tên nào (cách > ban_kinh).
    Nhãn đặt gần những chỗ này dễ bị hiểu nhầm là tên của giao điểm (thầy 2026-12-16: "tưởng H là giao của BE với OA")."""
    doan_ = []
    for v in vat:
        if isinstance(v, (Line, DashedLine)) and not isinstance(v, Arrow):
            doan_.append((np.asarray(v.get_start())[:2], np.asarray(v.get_end())[:2]))
    ten = [d.p[:2] for d in diem]
    kq = []
    for i in range(len(doan_)):
        for j in range(i + 1, len(doan_)):
            (a, b), (c, d) = doan_[i], doan_[j]
            r, s_ = b - a, d - c
            den = r[0] * s_[1] - r[1] * s_[0]
            if abs(den) < 1e-9:
                continue
            t = ((c - a)[0] * s_[1] - (c - a)[1] * s_[0]) / den
            u = ((c - a)[0] * r[1] - (c - a)[1] * r[0]) / den
            if -1e-6 <= t <= 1 + 1e-6 and -1e-6 <= u <= 1 + 1e-6:
                p = a + t * r
                if all(np.linalg.norm(p - q) > ban_kinh for q in ten) and all(np.linalg.norm(p - q) > 0.02 for q in kq):
                    kq.append(p)
    return kq


def _kc_hai_hop(c1, n1, c2, n2):
    d = np.maximum(np.abs(c1[:2] - c2[:2]) - (n1 + n2), 0.0)
    return float(np.sqrt((d ** 2).sum()))


def dat_nhan_toi_uu(diem, vat, khe=0.1, xa_min=XA_NHAN2, so_huong=96):
    """Đặt nhãn MỌI điểm cho không chạm nét nào (thầy 2026-12-16: "điểm không bị đè lên các đoạn").
    diem: list Diem; vat: list nét (Line, Circle, DashedVMobject, goc_vuong, cung, vạch…) — truyền ĐỦ mọi nét có thể hiện.
    Né thêm chấm của điểm khác và nhãn đã đặt. Điểm bị vây kín nhất đặt trước. Mỗi nhãn: vị trí GẦN điểm nhất có khoảng hở
    ≥ khe tới mọi thứ; không có thì vị trí hở lớn nhất. Trả list (tên, khoảng hở) để kiểm."""
    pts = _mau_net(vat)
    an_ = giao_khong_ten(vat, diem)
    co = [d for d in diem if len(d.nhan)]
    cham = {id(d): (d.p[:2], getattr(d.cham, "width", 0.09) / 2) for d in diem}
    huong = [np.array([np.cos(g), np.sin(g), 0.0]) for g in np.linspace(0, 2 * PI, so_huong, endpoint=False)]
    muc_xa = [xa_min + x for x in (0.0, 0.03, 0.06, 0.1, 0.14, 0.19, 0.25, 0.32, 0.4, 0.5, 0.6)]

    def ung_vien(d, da_dat):
        nua = np.array([d.nhan.width / 2, d.nhan.height / 2])
        kq = []
        for xa in muc_xa:
            for h in huong:
                c = d.p + h * xa
                g = _kc_hop(c, nua, pts)
                for d2 in diem:
                    if d2 is not d:
                        p2, r2 = cham[id(d2)]
                        g = min(g, _kc_hop(c, nua, p2[None, :]) - r2)
                for c2, n2 in da_dat:
                    g = min(g, _kc_hai_hop(c, nua, c2, n2))
                kq.append((g, xa, c, _ro_cua(c, nua, d)))
        return kq, nua

    def _ro_cua(c, nua, d):
        """Nhãn phải RÕ LÀ CỦA điểm d: khung nhãn gần d hơn hẳn mọi điểm khác (≥ 1,3 lần) — không chạy sang chỗ điểm khác."""
        mine = _kc_hop(c, nua, d.p[None, :2])
        khac = min([_kc_hop(c, nua, d2.p[None, :2]) for d2 in diem if d2 is not d] +
                   [_kc_hop(c, nua, q[None, :]) for q in an_] + [9.0])
        return khac >= 1.2 * mine + 0.03

    # thứ tự: điểm ít chỗ trống nhất (đếm vị trí đạt khe khi chưa có nhãn nào) đặt trước
    def so_cho(d):
        kq, _ = ung_vien(d, [])
        return sum(1 for g, _, _, ro in kq if g >= khe and ro)

    da_dat, bao_cao = [], []
    for d in sorted(co, key=so_cho):
        # chữ co giãn theo chỗ trống (thầy 2026-12-16): cỡ chuẩn trước; điểm bị vây kín thì thu 88% → 78% để vẫn sát điểm
        goc_rong = d.nhan.width
        chon = None
        for k in (1.0, 0.88, 0.78):
            d.nhan.scale_to_fit_width(goc_rong * k)
            kq, nua = ung_vien(d, da_dat)
            ro = [x for x in kq if x[3]]
            # bậc 1: hở ≥ khe, gần nhất · bậc 2: hở ≥ 0,5·khe (≈7 px ở 1080p, vẫn thấy khe), gần nhất
            for nguong in (khe, 0.5 * khe):
                dat = [x for x in ro if x[0] >= nguong]
                if dat:
                    chon = min(dat, key=lambda x: (x[1], -x[0])) + (k,)
                    break
            if chon:
                break
        if not chon:                                     # bậc 3: cỡ nhỏ nhất, hở lớn nhất (ưu tiên vị trí rõ của điểm)
            ro = [x for x in kq if x[3]] or kq
            chon = max(ro, key=lambda x: x[0] - 0.1 * x[1]) + (0.78,)
        g, xa, c, _, k = chon
        d.nhan.scale_to_fit_width(goc_rong * k)
        nua = np.array([d.nhan.width / 2, d.nhan.height / 2])
        d.nhan.move_to(c)
        da_dat.append((c, nua))
        bao_cao.append((getattr(d, "ten", "?"), round(float(g), 3)) + (() if k == 1.0 else (f"chữ {int(k * 100)}%",)))
    return bao_cao


def kiem_nhan(diem, vat, khe=0.08):
    """In nhãn nào chạm/sát (< khe) nét, chấm điểm khác hoặc nhãn khác. Trả số lỗi."""
    pts = _mau_net(vat)
    an_ = giao_khong_ten(vat, diem)
    co = [d for d in diem if len(d.nhan)]
    loi = 0
    for d in co:
        c, nua = d.nhan.get_center(), np.array([d.nhan.width / 2, d.nhan.height / 2])
        g = _kc_hop(c, nua, pts)
        for d2 in diem:
            if d2 is not d:
                g = min(g, _kc_hop(c, nua, d2.p[None, :2]) - getattr(d2.cham, "width", 0.09) / 2)
                if len(d2.nhan):
                    g = min(g, _kc_hai_hop(c, nua, d2.nhan.get_center(), np.array([d2.nhan.width / 2, d2.nhan.height / 2])))
        if g < khe:
            loi += 1
            print(f"[kiem_nhan] nhãn {getattr(d, 'ten', '?')} hở {g:.3f} < {khe}")
        mine = _kc_hop(c, nua, d.p[None, :2])
        for d2 in diem:
            if d2 is not d and _kc_hop(c, nua, d2.p[None, :2]) < 1.2 * mine + 0.03:
                loi += 1
                print(f"[kiem_nhan] nhãn {getattr(d, 'ten', '?')} gần điểm {getattr(d2, 'ten', '?')} quá (dễ nhầm)")
        for q in an_:
            if _kc_hop(c, nua, q[None, :]) < 1.2 * mine + 0.03:
                loi += 1
                print(f"[kiem_nhan] nhãn {getattr(d, 'ten', '?')} dễ nhầm là GIAO ĐIỂM của hai nét tại {np.round(q, 2)}")
    return loi


# ---------- Nét ----------
def doan(A, B, net=NET2, mau=TRANG, khuat=False):
    """Đoạn thẳng AB (A, B: Diem hoặc tọa độ). khuat=True → nét đứt mảnh."""
    a, b = _p(A), _p(B)
    if khuat:
        d = DashedLine(a, b, dash_length=0.1, stroke_width=NET_KHUAT2, color=mau)
    else:
        d = Line(a, b, stroke_width=net, color=mau)
    return d.set_z_index(Z_NET2)


def duong_thang(A, B, keo=1.0, net=NET2, mau=TRANG):
    """Đường thẳng qua A, B, kéo dài thêm `keo` (đơn vị) về hai phía."""
    a, b = _p(A), _p(B)
    u = normalize(b - a)
    return Line(a - u * keo, b + u * keo, stroke_width=net, color=mau).set_z_index(Z_NET2)


def duong_tron(O, r, net=NET2, mau=TRANG):
    """Đường tròn tâm O bán kính r (bắt đầu vẽ từ điểm bên phải, ngược kim đồng hồ)."""
    return Circle(radius=r, stroke_width=net, color=mau).move_to(_p(O)).set_z_index(Z_NET2)


def cung(O, A, B, net=NET2, mau=TRANG):
    """Cung nhỏ AB của đường tròn tâm O (đi ngược kim đồng hồ từ A nếu cung đó nhỏ hơn nửa vòng)."""
    o, a, b = _p(O), _p(A), _p(B)
    ga = np.arctan2(*(a - o)[1::-1])
    gb = np.arctan2(*(b - o)[1::-1])
    g = (gb - ga) % TAU
    if g > PI:
        ga, g = gb, TAU - g
    return Arc(radius=np.linalg.norm(a - o), start_angle=ga, angle=g, arc_center=o,
               stroke_width=net, color=mau).set_z_index(Z_NET2)


def goc_vuong(dinh, P, Q, a=0.2, net=1.4, mau=TRANG):
    """Ký hiệu góc vuông tại `dinh` (giữa tia dinh→P và dinh→Q)."""
    o = _p(dinh)
    u, v = normalize(_p(P) - o) * a, normalize(_p(Q) - o) * a
    return VMobject(stroke_width=net, color=mau).set_points_as_corners(
        [o + u, o + u + v, o + v]).set_z_index(Z_NET2)


def mat(*diem, mau=TRANG, opa=0.12):
    """Miền tô (tam giác, hình quạt…) nằm dưới mọi nét."""
    return Polygon(*[_p(d) for d in diem], fill_color=mau, fill_opacity=opa,
                   stroke_width=0).set_z_index(Z_MAT2)


# ---------- Quầng sáng nhấn mạnh (highlight) ----------
def mau_quang(mau):
    """Tên màu trong QUANG_MAU ("do", "vang"…) hoặc màu Manim → (màu, hệ số opacity)."""
    if isinstance(mau, str) and mau in QUANG_MAU:
        return QUANG_MAU[mau], HE_SO_OPA.get(mau, 1.0)
    return ManimColor(mau), 1.0


def quang_diem(d, mau=MAU_SANG):
    """Quầng đỏ quanh một điểm: các lớp tròn mờ dần ra ngoài, giữa chói, không viền. Bám theo chấm nếu chấm di chuyển."""
    cham = d.cham if isinstance(d, Diem) else d
    r = (d.cham.radius if isinstance(d, Diem) else cham.width / 2)
    mau, hs = mau_quang(mau)
    q = VGroup(*[Dot(cham.get_center(), radius=k * r, color=mau, fill_opacity=o * hs, stroke_width=0)
                 for k, o in LOP_DIEM])
    q.set_z_index(Z_QUANG_DIEM)
    q.add_updater(lambda m: m.move_to(cham.get_center()))
    return q


def quang_net(vat, mau=MAU_SANG):
    """Quầng đỏ dọc một nét (Line, DashedLine, Circle, Arc, đa giác…): các bản sao nét to, mờ dần, nằm DƯỚI nét."""
    goc = vat
    if isinstance(vat, DashedLine):                    # nét đứt: quầng liền cho dễ nhìn
        goc = Line(vat.get_start(), vat.get_end())
    q = VGroup()
    mau, hs = mau_quang(mau)
    for w, o in LOP_NET:
        b = goc.copy().clear_updaters()
        b.set_fill(opacity=0).set_stroke(color=mau, width=w, opacity=o * hs)
        b.set_cap_style(CapStyleType.ROUND)        # đầu mút tròn: quầng không bị cắt vuông ở hai đầu đoạn
        q.add(b)
    q.set_z_index(min(getattr(vat, "z_index", Z_NET2), Z_NET2) - 0.5)
    return q


OPA_TO = 0.13          # độ đậm tô trong tam giác/đa giác đang nhắc (cùng màu quầng)


def _trung(a, b, p, q, sai_so=1e-4):
    """Đoạn ab trùng đoạn pq (không kể chiều)."""
    return (np.allclose(a, p, atol=sai_so) and np.allclose(b, q, atol=sai_so)) or \
           (np.allclose(a, q, atol=sai_so) and np.allclose(b, p, atol=sai_so))


class _NhomSang:
    """Nhóm sáng (tam giác, góc…): sang()/tat() gọi _bat/_tat của nhóm."""
    _quang = None


class HinhSang(_NhomSang):
    """Tam giác / đa giác đang được nhắc tới: sáng MỌI đỉnh + MỌI cạnh cùng một màu + tô mờ bên trong.
        tg = HinhSang(A, B, C, canh=[AB, BC, CA])     # đỉnh: Diem; canh: các đoạn ĐÃ vẽ (quầng gắn vào chúng)
        self.play(*sang(tg, mau="vang")) … self.play(*tat(tg))     # dùng chung sang / tat / chi_sang
    Cạnh không có trong `canh` (chưa vẽ / không muốn truyền) → tự tạo quầng theo hai đỉnh. to=0: không tô trong."""

    def __init__(self, *dinh, canh=(), to=OPA_TO):
        self.dinh = list(dinh)
        self.to = to
        p = [_p(d) for d in dinh]
        self.canh = []
        for i in range(len(p)):
            a, b = p[i], p[(i + 1) % len(p)]
            co = [c for c in canh if _trung(a, b, c.get_start(), c.get_end())]
            self.canh.append(co[0] if co else Line(a, b, stroke_width=0).set_z_index(Z_NET2))
        self.mat = None
        self._quang = None

    def _bat(self, mau, doi_net, run_time):
        m, hs = mau_quang(mau)
        anim = sang(*self.dinh, *self.canh, mau=mau, doi_net=doi_net, run_time=run_time)
        if self.to:
            self.mat = Polygon(*[_p(d) for d in self.dinh], fill_color=m, fill_opacity=self.to * hs,
                               stroke_width=0).set_z_index(Z_MAT2)
            anim.append(FadeIn(self.mat, run_time=run_time))
        self._quang = True
        return anim

    def _tat(self, run_time):
        anim = tat(*self.dinh, *self.canh, run_time=run_time)
        if self.mat is not None:
            anim.append(FadeOut(self.mat, run_time=run_time))
            self.mat = None
        self._quang = None
        return anim


R_GOC = 0.42           # bán kính cung góc
KHE_CUNG = 0.075       # khoảng giữa các cung (góc 2, 3 cung)
NET_CUNG = 2.2
OPA_QUAT = 0.32        # độ đậm quạt tô trong góc (cùng màu quầng)
CANH_VUONG = 0.2       # cạnh ký hiệu góc vuông


def goc_giua(A, O, B):
    """(góc bắt đầu, góc quay có dấu) của góc AOB (luôn ≤ 180°), đo từ tia OA sang tia OB."""
    o = _p(O)
    a, b = _p(A) - o, _p(B) - o
    g0 = np.arctan2(a[1], a[0])
    d = (np.arctan2(b[1], b[0]) - g0 + PI) % TAU - PI
    return g0, d


class GocSang(_NhomSang):
    """Góc đang được nhắc tới (vd góc BKD = GocSang(B, K, D)): quạt tô màu + cung góc cùng màu + quầng mềm dọc cung.
        g = GocSang(B, K, D, so_cung=2, mau="vang")   # góc bằng nhau: cùng màu / cùng số cung (như video ôn thi)
        self.play(*sang(g)) … self.play(*tat(g))      # dùng chung sang / tat / chi_sang (mau trong sang() ghi đè)
    so_cung: 1–3 cung; vach: số vạch cắt ngang cung (0–2); vuong=None → tự nhận góc vuông (≈90°) vẽ ô vuông.
    canh: các đoạn hai cạnh góc đã vẽ (sáng theo) — mặc định chỉ sáng cung + quạt."""

    def __init__(self, A, O, B, r=R_GOC, so_cung=1, vach=0, vuong=None, mau=None, canh=(), to=OPA_QUAT):
        self.A, self.O, self.B = A, O, B
        self.r, self.so_cung, self.vach, self.mau, self.canh, self.to = r, so_cung, vach, mau, list(canh), to
        g0, d = goc_giua(A, O, B)
        self.g0, self.d = g0, d
        self.vuong = abs(abs(d) - PI / 2) < 1.5 * DEGREES if vuong is None else vuong
        self._vat = []

    def _cung(self, m):
        o = _p(self.O)
        if self.vuong:
            u = np.array([np.cos(self.g0), np.sin(self.g0), 0])
            v = np.array([np.cos(self.g0 + self.d), np.sin(self.g0 + self.d), 0])
            a = CANH_VUONG
            return [VMobject(stroke_color=m, stroke_width=NET_CUNG).set_points_as_corners(
                [o + u * a, o + (u + v) * a, o + v * a])]
        return [Arc(radius=self.r - k * KHE_CUNG, start_angle=self.g0, angle=self.d, arc_center=o,
                    stroke_color=m, stroke_width=NET_CUNG) for k in range(self.so_cung)]

    def _bat(self, mau, doi_net, run_time):
        mau = self.mau or mau
        m, hs = mau_quang(mau)
        o = _p(self.O)
        cung = self._cung(m)
        if self.vuong:
            u = np.array([np.cos(self.g0), np.sin(self.g0), 0]) * CANH_VUONG
            v = np.array([np.cos(self.g0 + self.d), np.sin(self.g0 + self.d), 0]) * CANH_VUONG
            quat = Polygon(o, o + u, o + u + v, o + v)
        else:
            quat = Sector(radius=self.r, start_angle=self.g0, angle=self.d, arc_center=o)
        quat.set_fill(m, opacity=self.to * hs).set_stroke(width=0).set_z_index(Z_MAT2 + 0.5)
        vach = VGroup()
        if self.vach and not self.vuong:
            gm = self.g0 + self.d / 2
            for k in range(self.vach):
                g = gm + (k - (self.vach - 1) / 2) * 0.12 * np.sign(self.d)
                h = np.array([np.cos(g), np.sin(g), 0])
                vach.add(Line(o + h * (self.r - 0.1), o + h * (self.r + 0.1), stroke_color=m, stroke_width=NET_CUNG))
        nhom_cung = VGroup(*cung, *vach).set_z_index(Z_NET2 + 0.2)
        quang = VGroup(*[quang_net(c, mau) for c in cung])
        self._vat = [quat, nhom_cung, quang]
        self._quang = True
        return [FadeIn(quat, run_time=run_time), Create(nhom_cung, run_time=run_time),
                FadeIn(quang, run_time=run_time)] + sang(*self.canh, mau=mau, doi_net=doi_net, run_time=run_time)

    def _tat(self, run_time):
        anim = [FadeOut(v, run_time=run_time) for v in self._vat] + tat(*self.canh, run_time=run_time)
        self._vat, self._quang = [], None
        return anim


def sang(*vat, mau=MAU_SANG, doi_net=False, run_time=0.6):
    """Animation BẬT quầng sáng cho các điểm (Diem) / nét đang được nhắc tới. Dùng: self.play(*sang(A, doan_AB)).
    Điểm: quầng đỏ nở ra + chấm to ×R_NOI2. Nét: quầng đỏ hiện dần dọc nét; doi_net=True → nét cũng chuyển màu quầng.
    mau: tên trong QUANG_MAU (do, cam, vang, xanh_la, ngoc, xanh, tim, hong, trang) hoặc màu Manim.
    Vật đã sáng thì bỏ qua (gọi lại không chồng quầng)."""
    anim = []
    for v in vat:
        if getattr(v, "_quang", None) is not None:
            continue
        if isinstance(v, _NhomSang):
            anim += v._bat(mau, doi_net, run_time)
        elif isinstance(v, Diem):
            q = quang_diem(v, mau)
            v._quang = q
            # cỡ TUYỆT ĐỐI theo bề rộng gốc (2026-12-17): tat + sang cùng điểm trong MỘT nhịp (vd chuyển từ tam giác này sang
            # tam giác khác chung đỉnh) trước đây scale chồng → chấm to dần mãi
            v._w0 = getattr(v, "_w0", None) or v.cham.width
            anim += [FadeIn(q, scale=0.3, run_time=run_time),
                     v.cham.animate(run_time=run_time).set(width=v._w0 * R_NOI2)]
        else:
            q = quang_net(v, mau)
            v._quang = q
            v._mau_cu = v.get_stroke_color()
            anim.append(Create(q, run_time=run_time * 1.4) if not isinstance(v, (Polygon, Circle))
                        else FadeIn(q, run_time=run_time))
            if doi_net:
                anim.append(v.animate(run_time=run_time).set_stroke(color=mau_quang(mau)[0]))
    return anim


def tat(*vat, run_time=0.5):
    """Animation TẮT quầng (và trả nét/chấm về như cũ). Dùng: self.play(*tat(A, doan_AB))."""
    anim = []
    for v in vat:
        q = getattr(v, "_quang", None)
        if q is None:
            continue
        if isinstance(v, _NhomSang):
            anim += v._tat(run_time)
            continue
        v._quang = None
        anim.append(FadeOut(q, run_time=run_time))
        if isinstance(v, Diem):
            v._w0 = getattr(v, "_w0", None) or v.cham.width / R_NOI2
            anim.append(v.cham.animate(run_time=run_time).set(width=v._w0))
        elif getattr(v, "_mau_cu", None) is not None and v.get_stroke_color() != v._mau_cu:
            anim.append(v.animate(run_time=run_time).set_stroke(color=v._mau_cu))
    return anim


def chi_sang(dang_sang, *moi, **kw):
    """Chuyển nhấn mạnh: tắt các vật trong `dang_sang` không còn nhắc, bật các vật `moi`. Trả (anim, danh sách mới).
    Dùng: an, ds = chi_sang(ds, B, doan_OB); self.play(*an)."""
    giu = [v for v in dang_sang if v in moi]
    return tat(*[v for v in dang_sang if v not in moi]) + sang(*moi, **kw), giu + [v for v in moi if v not in giu]
