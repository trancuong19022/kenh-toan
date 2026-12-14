r"""phong_cach_mau5.py — Phong cách MẪU 5 cho video 3D ngang (thầy chốt 2026-12-09; số đo: kenh-toan\mau\mau_5-do-dac.md).

    from hinh_3d import *
    from bo_cuc_ngang import *
    from phong_cach_mau5 import *          # nạp SAU hinh_3d / bo_cuc_ngang

    class Canh1(ThreeDScene):
        @mau5                              # dựng cảnh trong phong cách mẫu 5, xong trả thư viện như cũ
        def construct(self):
            mo_canh5(self, PHI, THETA, LECH)
            ...

Không đổi thẳng mặc định của hinh_3d (video cũ dựng lại vẫn giữ giao diện cũ): @mau5 đổi TẠM hằng + hàm của
hinh_3d và của file video lúc dựng cảnh.

Quy ước phong cách:
- Nền NEN #131B24; có phối cảnh (FOCAL5 = 14); sàn lưới rộng rất mờ tới mép khung (san_luoi) + mặt đáy lưới rõ hơn.
- Hình to (cao ~5 đơn vị); nét cạnh NET5 = 2,1; góc vuông 0,24 nét NET5_GV; chấm cam #D89848 r 0,045 (thầy giảm từ 3,5 / 0,08 ngày 2026-12-09).
- Nhãn đỉnh máy chữ ĐẬM cao 0,29 (nhan_dam). Đường nhấn TEAL #68D0B8 (hinh_3d.doi_mau).
- Chữ trình bày cỡ CO_TB = 38; chữ hiện bằng hien (trượt mượt từng ký tự), không Write.
- Đề mục vàng VANG5 căn giữa + gạch chân mờ hai đầu (de_muc_giua). Tên phần chuyển sắc DO → CAM5 → VANG.
- Nhãn ý ("Đường thứ nhất:", "Bước 1") chữ đậm teal (nhan_y) — KHÔNG viên thuốc. Nhấn chữ: chỉ đổi màu chính chữ.
- Câu hỏi người xem: HoiKhung (khung VANG, huy hiệu "?" lắc, đếm 5 s). Chứng minh dạng hệ: he().
- Đổi màu trong Succession: dùng doi_mau_vt / ngam_mau (ValueTracker), KHÔNG dùng .animate (vật hiện sớm).
"""
from manim import *
import hinh_3d as _H3
from hinh_3d import Duong3D, goc_vuong_3d, luoi_day, dem_nguoc, ghim_truoc
from bo_cuc_ngang import mo_canh_3d, buoc
from phong_cach_navy import VANG, DO, TRANG

# ---------- Hằng ----------
# Nét + chấm: thầy 2026-12-09 thấy mẫu 5 (3,5 / 0,08) dày, chấm to → về bằng kiểu 001 (2,1 / 0,045), các thứ khác giữ.
MAU5 = dict(NEN="#131B24", MAU_DUONG_NOI="#68D0B8", MAU_CHAM="#D89848", R_DINH=0.045, R_PHU=0.05, CAO_NHAN=0.29,
            NET_KHUAT=1.75, NET_XOAY=1.4)       # các hằng của hinh_3d (và file video) bị @mau5 đổi tạm
NEN5 = ManimColor(MAU5["NEN"])
TEAL5 = ManimColor(MAU5["MAU_DUONG_NOI"])
NET5, NET5_GV, FOCAL5 = 2.1, 1.4, 14           # nét cạnh, nét góc vuông, tiêu cự (có phối cảnh)
VANG5 = ManimColor("#F0D838")                    # đề mục
CAM5 = ManimColor("#F2994A")                     # giữa dải chuyển sắc DO → CAM5 → VANG
CO_TB = 38                                       # cỡ chữ trình bày (đo ảnh mẫu)
Y_TREN5 = 3.78                                   # mép trên khung dùng cho đề mục


# ---------- Bật / tắt phong cách ----------
def ap_mau5(ns=None):
    """Đổi hằng + hàm hinh_3d (và namespace ns của file video) sang mẫu 5; trả bản cũ cho tra_mau5."""
    cu = {}
    kho = [vars(_H3)] + ([ns] if ns is not None else [])
    for k, v in MAU5.items():
        moi = ManimColor(v) if isinstance(v, str) else v
        for n in kho:
            if k in n:
                cu[(id(n), k)] = (n, n[k])
                n[k] = moi
    for n in kho:                                # nhãn đỉnh đậm (Chop gọi hinh_3d.nhan_dinh)
        if "nhan_dinh" in n:
            cu[(id(n), "nhan_dinh")] = (n, n["nhan_dinh"])
            n["nhan_dinh"] = nhan_dam
    cu["dd"] = (Duong3D.__init__, Duong3D.__init__.__defaults__)      # nét cạnh mặc định của mọi Duong3D
    d = list(Duong3D.__init__.__defaults__)
    d[2] = NET5
    Duong3D.__init__.__defaults__ = tuple(d)
    cu["gv"] = (goc_vuong_3d, goc_vuong_3d.__defaults__)               # góc vuông to, nét dày hơn
    goc_vuong_3d.__defaults__ = (0.24, NET5_GV) + tuple(goc_vuong_3d.__defaults__[2:])
    cu["ch"] = (_H3.cham, _H3.cham.__defaults__)                       # chấm cam (mặc định mau gắn lúc định nghĩa)
    _H3.cham.__defaults__ = (False, ManimColor(MAU5["MAU_CHAM"]))
    return cu


def tra_mau5(cu):
    """Trả lại thư viện như trước ap_mau5."""
    for k, (n, v) in cu.items():
        if k in ("dd", "gv", "ch"):
            n.__defaults__ = v
        else:
            n[k[1]] = v


def mau5(construct):
    """Trang trí construct của cảnh: dựng trong phong cách mẫu 5 (đổi cả hằng của file video), xong trả lại."""
    def boc(self):
        cu = ap_mau5(construct.__globals__)
        try:
            construct(self)
        finally:
            tra_mau5(cu)
    return boc


def mo_canh5(sc, phi, theta, lech):
    """mo_canh_3d + nền mẫu 5 + phối cảnh."""
    mo_canh_3d(sc, phi, theta, lech)
    sc.camera.background_color = NEN5
    sc.set_camera_orientation(phi=phi, theta=theta, focal_distance=FOCAL5)


def san_luoi(rong=18.0):
    """Sàn lưới rộng rất mờ (sân khấu) tới mép khung."""
    return luoi_day(np.array([0.0, 0.0, -0.02]), rong=rong, so_o=36, opa=0.07, nen_opa=0)


# ---------- Chữ ----------
def hien(m, run_time=1.5):
    """Chữ hiện mượt (thay Write): trượt nhẹ từ phải sang + mờ dần theo từng ký tự."""
    return FadeIn(m, shift=LEFT * 0.3, lag_ratio=0.01, run_time=run_time)


def nhan_y(s, co=None):
    """CŨ (teal) — chỉ còn cho Cảnh 2, 3 đã chốt của L11-B24-003. Video mới dùng nhan6 (màu chữ mẫu 6)."""
    return Tex(r"\textbf{" + s + "}", font_size=co or CO_TB, color=TEAL5)


DAI6 = ("#F06050", "#F0B040", "#F0E030")          # mẫu 6 (mau\mau6.mp4): dải chuyển sắc của nhãn ý / "Ví dụ 1."


def nhan6(s, co=None):
    """Nhãn ý màu chữ mẫu 6 (thầy chốt 2026-12-09): chữ đậm chuyển sắc từng chữ đỏ cam → cam → vàng (DAI6),
    vd "Đường thứ nhất:", "Ví dụ 1.". Thay nhan_y (teal)."""
    return Tex(r"\textbf{" + s + "}", font_size=co or CO_TB).set_color_by_gradient(*DAI6)


def dong6(*phan, nhan=None, co=None, buff=0.18):
    r"""Một dòng chữ mẫu 6: đoạn chẵn TRẮNG, đoạn lẻ = trọng tâm (tự viết \textbf{…}) màu VANG5; nhan → nhan6 đứng trước.
    Vd dong6(r"trong mặt đáy, kẻ $\perp$ ", r"\textbf{giao tuyến}", ".", nhan="Đường thứ nhất:")."""
    t = Tex(*phan, font_size=co or CO_TB, color=TRANG)
    for i in range(1, len(phan), 2):
        t[i].set_color(VANG5)
    return VGroup(nhan6(nhan, co), t).arrange(RIGHT, buff=buff, aligned_edge=DOWN) if nhan else t


def he(*dong_, sau=""):
    r"""Chuỗi Tex hệ { dòng1 \\ dòng2 } ⇒ kết luận (sau). Dùng: buoc(he(r"SO\perp BC", r"OI\perp BC", sau=r"\Rightarrow …"))."""
    return r"$\left\{\begin{array}{l}" + r"\\".join(dong_) + r"\end{array}\right." + sau + "$"


def de_muc_giua(s, y=Y_TREN5):
    """Đề mục: vàng VANG5 đậm, căn giữa khung, gạch chân trắng mờ dần hai đầu. Trả VGroup(chữ, gạch)."""
    t = Tex(r"\textbf{" + s + "}", font_size=46, color=VANG5).move_to(ORIGIN).align_to([0, y, 0], UP)
    g = Line(LEFT, RIGHT, stroke_width=2).set_width(t.width + 1.6).next_to(t, DOWN, buff=0.1)
    g.set_color([NEN5, ManimColor(TRANG), NEN5])
    g.set_stroke(opacity=0.6)
    return VGroup(t, g)


def ngam_mau(m, *mau, tre=6.0):
    """Ngả màu DẦN từng ký tự trái → phải, từ màu hiện tại sang dải chuyển sắc `mau` (mặc định DO → CAM5 → VANG).
    Trả (vt, go): play vt.animate(run_time=…, rate_func=linear).set_value(1) rồi gọi go(). An toàn trong Succession."""
    mau = mau or (DO, CAM5, VANG)
    chu = list(m.family_members_with_points())
    dau = [ManimColor(c.get_fill_color()) for c in chu]
    dich = [c.get_fill_color() for c in m.copy().set_color_by_gradient(*mau).family_members_with_points()]
    vt = ValueTracker(0.0)

    def cap(_):
        t = vt.get_value() * (len(chu) + tre)
        for i, (c, a0, a1) in enumerate(zip(chu, dau, dich)):
            c.set_fill(interpolate_color(a0, a1, smooth(float(np.clip((t - i) / tre, 0, 1)))))
    m.add_updater(cap)
    return vt, lambda: m.remove_updater(cap)


def doi_mau_vt(*duong, mau=None, tu=None):
    """doi_mau an toàn trong Succession (đường chưa hiện vẫn chưa hiện): trả (vt, go) như ngam_mau.
    mau mặc định MAU_DUONG_NOI hiện hành, tu mặc định TRANG."""
    a = ManimColor(tu or TRANG)
    b = ManimColor(mau or _H3.MAU_DUONG_NOI)
    vt = ValueTracker(0.0)
    cap = lambda d: d.set_stroke(color=interpolate_color(a, b, vt.get_value()))
    for d in duong:
        d.add_updater(cap)
    return vt, lambda: [d.remove_updater(cap) for d in duong]


def nhan_dam(chu, diem, huong, xa=0.34, mau=TRANG):
    """Nhãn đỉnh: máy chữ, cao CAO_NHAN (0,29), viền màu nền. @mau5 thay hinh_3d.nhan_dinh bằng hàm này.
    Thầy 2026-12-09: KHÔNG đậm nữa (như L11-B24-001); tên hàm giữ để khỏi đổi chỗ gọi."""
    t = Text(chu, font=_H3.FONT_NHAN, color=mau)
    t.scale_to_fit_height(_H3.CAO_NHAN)
    t.set_stroke(_H3.NEN, width=5, background=True)
    t.set_z_index(_H3.Z_NHAN)
    t.diem3d = np.array(diem, dtype=float) + normalize(np.asarray(huong, dtype=float)) * xa
    t.move_to(t.diem3d)
    t.vt_to = ValueTracker(1.0)
    return t


# ---------- Câu hỏi người xem ----------
class HoiKhung(VGroup):
    """Câu hỏi đóng khung VANG: huy hiệu '?' lắc qua lại phía trước, chữ hỏi giữa, vòng đếm ngược bên phải.
    Dùng: ghim_truoc(sc, hk) → doc(sc, k, *hk.vao(), nghi=0.3) → hk.dem(sc)."""

    def __init__(s, *dong, giay=5, co=30):
        s.giay = giay
        s.huy = VGroup(Circle(radius=0.4, fill_color=VANG, fill_opacity=1, stroke_width=0),
                       Tex(r"\textbf{?}", font_size=60, color=NEN5))
        s.huy[1].move_to(s.huy[0])
        s.chu = buoc(*dong, co=co)
        s.vong, s.chay = dem_nguoc(giay, r=0.36, mau=VANG)
        hang = VGroup(s.huy, s.chu, s.vong).arrange(RIGHT, buff=0.3)
        s.khung = RoundedRectangle(width=hang.width + 0.5, height=hang.height + 0.45, corner_radius=0.18,
                                   stroke_color=VANG, stroke_width=2.5, fill_color=NEN5, fill_opacity=1).move_to(hang)
        super().__init__(s.khung, s.huy, s.chu, s.vong)   # vòng đếm trong nhóm để dời/thu cùng khung

    def vao(s):
        """Hoạt cảnh vào (khung + huy hiệu, rồi chữ). Vòng đếm chỉ vào lúc dem."""
        s.remove(s.vong)
        return [Succession(AnimationGroup(Create(s.khung), SpinInFromNothing(s.huy), run_time=0.8), hien(s.chu, 1.2))]

    def dem(s, sc):
        """Lắc '?' + đếm ngược s.giay giây, xong mờ cả khung."""
        st = {"t": 0.0, "a": 0.0}

        def lac(m, dt):                           # xoay quanh trục đứng (phía trước), không lật gương
            st["t"] += dt
            a = 0.9 * np.sin(TAU * st["t"] / 1.6)
            m.rotate(a - st["a"], axis=UP, about_point=m.get_center())
            st["a"] = a
        s.huy.add_updater(lac)
        ghim_truoc(sc, s.vong)
        sc.play(FadeIn(s.vong), run_time=0.3)
        sc.play(s.chay, run_time=s.giay, rate_func=linear)
        s.huy.clear_updaters()
        sc.play(FadeOut(s), FadeOut(s.vong), run_time=0.4)
