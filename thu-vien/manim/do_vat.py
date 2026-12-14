"""do_vat.py — Đồ vật dùng chung mọi chuỗi video (phong cách NAVY), vẽ bằng code Manim.

    from do_vat import *

Quy ước: hàm có tham số (cỡ, số phần, màu theo hằng NAVY); bộ phận cần chuyển động riêng
được đặt tên làm thuộc tính (vd dt.cham, ve.than). SVG chỉ cho nhân vật / đồ vật nhiều đường cong
(thu-vien\\svg\\, nạp bằng bieu_tuong_svg).

Có: bieu_tuong_svg · ve_xe, cot_ve (tập 1) · dien_thoai, o_mat_khau, chu_so_quay (tập 2) · ban_phim_so (tập 3) · giay_note (L11-B04-001).
"""
from pathlib import Path
from manim import *
from phong_cach_navy import *

THU_MUC_SVG = Path(__file__).resolve().parent.parent / "svg"


def bieu_tuong_svg(ten, **kw):
    """Nạp thu-vien\\svg\\<ten>.svg, giữ màu gốc. vd bieu_tuong_svg("xe-khach")."""
    return SVGMobject(str(THU_MUC_SVG / f"{ten}.svg"), stroke_width=0, **kw)


# ---------- Vé ----------
def ve_xe(gio, mau=VANG, rong=2.0, cao=0.72, font_size=30):
    """Vé có giờ chạy: thân THE viền màu cụm, khấc hai bên, đường đứt cuống vé, giờ NGOC đơn cách."""
    than = RoundedRectangle(corner_radius=0.1, width=rong, height=cao,
                            fill_color=THE, fill_opacity=1, stroke_color=mau, stroke_width=4)
    # khấc lõm hai bên: nửa hình tròn màu nền ăn vào thân vé
    khac = VGroup(*[Sector(radius=cao * 0.14, angle=PI, start_angle=goc, arc_center=than.get_edge_center(h),
                           fill_color=NEN, fill_opacity=1, stroke_color=mau, stroke_width=4)
                    for h, goc in ((LEFT, -PI / 2), (RIGHT, PI / 2))])
    x_cuong = than.get_left()[0] + rong * 0.27
    cuong = DashedLine([x_cuong, than.get_bottom()[1] + 0.08, 0], [x_cuong, than.get_top()[1] - 0.08, 0],
                       dash_length=0.05, stroke_color=mau, stroke_width=2.5, stroke_opacity=0.7)
    cham = Dot(radius=0.05, color=mau).move_to([than.get_left()[0] + rong * 0.14, 0, 0])
    gio_t = Text(gio, font=FONT_SO, weight=BOLD, font_size=font_size, color=NGOC)
    gio_t.move_to([(x_cuong + than.get_right()[0] - cao * 0.14) / 2, 0, 0])   # canh giữa phần giữa cuống và khấc phải
    # z_index: khi tô/đổi màu riêng thân vé, Manim đưa thân lên trên cùng → giữ chữ, khấc luôn nổi trên thân
    VGroup(khac, cuong, cham, gio_t).set_z_index(1)
    v = VGroup(than, khac, cuong, cham, gio_t)
    v.than, v.gio = than, gio_t
    return v


def cot_ve(ds_gio, mau=VANG, khe=0.2, **kw):
    """Cột vé xếp dọc (như bảng giờ chạy)."""
    return VGroup(*[ve_xe(g, mau, **kw) for g in ds_gio]).arrange(DOWN, buff=khe)


# ---------- Điện thoại, ô mật khẩu ----------
def dien_thoai(cao=3.6, so_cham=6):
    """Điện thoại màn khóa (phẳng): thân THE viền TRANG, dòng "Nhập mật khẩu", dãy chấm, bàn phím 3×4.
    dt.cham = dãy chấm mật khẩu (để TransformFromCopy thành o_mat_khau)."""
    rong = cao * 0.52
    than = RoundedRectangle(corner_radius=rong * 0.16, width=rong, height=cao,
                            fill_color=THE, fill_opacity=1, stroke_color=TRANG, stroke_width=5)
    tai = RoundedRectangle(corner_radius=0.04, width=rong * 0.3, height=0.08, fill_color=XAM,
                           fill_opacity=0.6, stroke_width=0).move_to(than.get_top() + DOWN * 0.16)
    tren = than.get_top()[1]
    chu = Tex("Nhập mật khẩu", font_size=cao * 6, color=XAM).move_to([than.get_x(), tren - cao * 0.17, 0])
    cham = VGroup(*[Circle(radius=cao * 0.02, stroke_color=TRANG, stroke_width=2.5) for _ in range(so_cham)])
    cham.arrange(RIGHT, buff=cao * 0.042).move_to([than.get_x(), tren - cao * 0.27, 0])
    phim = VGroup()
    for k, s in enumerate(["1", "2", "3", "4", "5", "6", "7", "8", "9", "", "0", ""]):
        if not s:
            phim.add(VectorizedPoint())
            continue
        o = Circle(radius=cao * 0.045, stroke_color=XAM, stroke_width=2, stroke_opacity=0.6)
        phim.add(VGroup(o, Text(s, font=FONT_SO, font_size=cao * 5, color=TRANG).move_to(o)))
    for k, p in enumerate(phim):
        p.move_to([than.get_x() + (k % 3 - 1) * cao * 0.12, tren - cao * (0.42 + 0.115 * (k // 3)), 0])
    thanh = RoundedRectangle(corner_radius=0.03, width=rong * 0.35, height=0.06, fill_color=XAM,
                             fill_opacity=0.6, stroke_width=0).move_to(than.get_bottom() + UP * 0.14)
    dt = VGroup(than, tai, chu, cham, phim, thanh)
    dt.than, dt.cham = than, cham
    return dt


def o_mat_khau(so_o=6, canh=0.8, khe=0.4, mau=XAM):
    """Dãy ô mật khẩu (vuông bo góc, nền THE). Tô một ô: o[i].animate.set_stroke(VANG)."""
    return VGroup(*[RoundedRectangle(corner_radius=canh * 0.2, width=canh, height=canh, fill_color=THE,
                                     fill_opacity=1, stroke_color=mau, stroke_width=5)
                    for _ in range(so_o)]).arrange(RIGHT, buff=khe)


def chu_so_quay(o, vt, font_size=56, mau=NGOC):
    """Chữ số trong ô o, đổi theo ValueTracker vt (hiện int(vt) mod 10) — "cuộn" 0 → 9 khi animate vt."""
    return always_redraw(lambda: so_text(int(vt.get_value()) % 10, font_size, mau).move_to(o).set_z_index(2))


def ban_phim_so(canh=0.85, khe=0.22, cot=5, font_size=40, mau=XAM):
    """Bàn phím chữ số 0–9 (ô vuông bo góc nền THE, chữ TRANG đơn cách), xếp lưới `cot` cột.
    bp[d] là phím của chữ số d = VGroup(khung, chữ); làm mờ phím đã dùng: bp[d].animate.set_opacity(0.2)."""
    bp = VGroup()
    for d in range(10):
        k = RoundedRectangle(corner_radius=canh * 0.2, width=canh, height=canh, fill_color=THE, fill_opacity=1,
                             stroke_color=mau, stroke_width=4)
        bp.add(VGroup(k, so_text(d, font_size, TRANG).move_to(k)))
    return bp.arrange_in_grid(cols=cot, buff=khe)


# ---------- Giấy note (công thức nhắc lại; L11-B04-001) ----------
GIAY = ManimColor("#EADBA8")          # vàng ngà
MEP_GIAY = ManimColor("#B8994F")      # mép sậm
GAP_GIAY = ManimColor("#CDB878")      # góc gấp
BANG_DINH = ManimColor("#F4EFE2")
MUC = ManimColor("#2A2E3A")           # chữ mực tối trên giấy
DO_GIAY = ManimColor("#C2412F")       # đỏ mực: chỗ đổi trong công thức (dấu trừ, cos, π/2 −)
MUC_KQ = ManimColor("#8A5A00")        # kết quả trên giấy (vàng sậm) → bay về phương trình thành VANG


def giay_note(tieu, w=6.5, h=3.6):
    """Tờ giấy note vàng ngà (tâm gốc tọa độ): mép sậm, góc gấp dưới phải, mẩu băng dính, tiêu đề đậm MUC góc trên trái.
    Cách dùng: đặt nội dung (MUC / DO_GIAY / MUC_KQ) theo tọa độ quanh (0, 0), gom VGroup(note, nội dung…),
    .rotate(3*DEGREES).move_to(tâm); bay vào: note.shift(RIGHT*8) rồi animate về, sau đó Write nội dung;
    kết quả ReplacementTransform về phương trình chính; bay ra: FadeOut(…, shift=RIGHT*6) (không shift ≥ 8: lấn khung sau)."""
    f = 0.45
    giay = Polygon([-w / 2, h / 2, 0], [w / 2, h / 2, 0], [w / 2, -h / 2 + f, 0], [w / 2 - f, -h / 2, 0],
                   [-w / 2, -h / 2, 0], fill_color=GIAY, fill_opacity=1, stroke_color=MEP_GIAY, stroke_width=4)
    gap = Polygon([w / 2, -h / 2 + f, 0], [w / 2 - f, -h / 2 + f, 0], [w / 2 - f, -h / 2, 0],
                  fill_color=GAP_GIAY, fill_opacity=1, stroke_color=MEP_GIAY, stroke_width=2)
    bang = Rectangle(width=1.5, height=0.38, fill_color=BANG_DINH, fill_opacity=0.6, stroke_width=0)
    bang.rotate(-6 * DEGREES).move_to([0.4, h / 2, 0])
    tieu_de = Tex(r"\textbf{" + tieu + "}", font_size=36, color=MUC)
    dat_trai(tieu_de, -w / 2 + 0.35, h / 2 - 0.45)
    return VGroup(giay, gap, bang, tieu_de)
