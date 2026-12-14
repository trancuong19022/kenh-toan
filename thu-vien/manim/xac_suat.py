"""xac_suat.py — Đồ nghề RIÊNG chuỗi Xác suất (phong cách NAVY). Xây dần theo tập.

Đồ vật dùng chung (vé, điện thoại, ô mật khẩu, bieu_tuong_svg...) nằm ở do_vat.py;
file này import lại toàn bộ do_vat nên video cũ chỉ cần `from xac_suat import *` vẫn chạy.

Có: luoi_so, nut_cay, cay_ngang (tập 2) · cay_khong_lap (tập 3). (so_mu, hang_so đã chuyển sang phong_cach_navy.py.)
Còn chờ: lưới không gian mẫu, ghế/ô trống, xúc xắc, đồng xu, lá bài, hộp bi, Venn, ô 100 người.
"""
import itertools
from manim import *
from phong_cach_navy import *
from do_vat import *


# ---------- Lưới kết quả, cây đếm ----------
def luoi_so(hang=10, cot=10, rong=0.6, cao=0.48, khe=0.06, font_size=26, mau=NGOC):
    """Lưới mật khẩu 2 chữ số 00..99 (hàng k = các số bắt đầu bằng k). l[k] là hàng k; mỗi ô = VGroup(khung, chữ)."""
    hangs = VGroup()
    for i in range(hang):
        h = VGroup()
        for j in range(cot):
            k = RoundedRectangle(corner_radius=0.07, width=rong, height=cao, fill_color=THE, fill_opacity=1,
                                 stroke_color=mau, stroke_width=2, stroke_opacity=0.45)
            h.add(VGroup(k, so_text(f"{i}{j}", font_size, mau).move_to(k)))
        hangs.add(h.arrange(RIGHT, buff=khe))
    return hangs.arrange(DOWN, buff=khe)


def nut_cay(chu, mau=VANG, rong=0.95, cao=0.4, font_size=22):
    """Nút trên cây đếm: thẻ nhỏ viền màu cụm, chữ trắng. n.than để tô sáng."""
    than = RoundedRectangle(corner_radius=0.08, width=rong, height=cao, fill_color=THE, fill_opacity=1,
                            stroke_color=mau, stroke_width=4)
    t = Tex(chu, font_size=font_size, color=TRANG).move_to(than).set_z_index(1)
    n = VGroup(than, t)
    n.than = than
    return n


def cay_ngang(nhan1, nhan2, x=(-3.0, -1.2, 1.0), y_tren=2.7, buoc=0.38, khe_nhom=0.16,
              mau1=VANG, mau2=NGOC, goc=None):
    """Cây đếm nằm ngang 2 tầng: gốc → mỗi nút tầng 1 → đủ mọi nút tầng 2 (quy tắc nhân).
    nhan1: nhãn tầng 1 (vd ["Xe 1",...]); nhan2: nhãn tầng 2, lặp lại dưới MỖI nút tầng 1.
    Trả về VGroup có .goc, .tang1, .la (list các VGroup lá theo nút tầng 1), .canh1, .canh2 (đường đứt, chưa vẽ).
    Tọa độ x là tương đối; dời cả cây bằng shift."""
    n1, n2 = len(nhan1), len(nhan2)
    goc = goc or VGroup(Circle(radius=0.3, fill_color=THE, fill_opacity=1, stroke_color=TRANG, stroke_width=4),
                        Tex("Nhà", font_size=22, color=TRANG))
    la, tang1 = VGroup(), VGroup()
    y = y_tren
    for i in range(n1):
        nhom = VGroup()
        for j in range(n2):
            nhom.add(nut_cay(nhan2[j], mau2, rong=0.95, cao=buoc * 0.82).move_to([x[2], y, 0]))
            y -= buoc
        y -= khe_nhom
        la.add(nhom)
        tang1.add(nut_cay(nhan1[i], mau1, rong=0.95, cao=0.44).move_to([x[1], nhom.get_y(), 0]))
    goc.move_to([x[0], (la.get_top()[1] + la.get_bottom()[1]) / 2, 0])
    canh1 = VGroup(*[duong_noi(goc.get_right() + RIGHT * 0.05, t.get_left() + LEFT * 0.05, mau=mau1, stroke_width=3)
                     for t in tang1])
    canh2 = VGroup(*[VGroup(*[duong_noi(t.get_right() + RIGHT * 0.05, l.get_left() + LEFT * 0.05, mau=mau2,
                                        stroke_width=3, so_net=8) for l in nhom])
                     for t, nhom in zip(tang1, la)])
    c = VGroup(canh1, canh2, goc, tang1, la)
    c.goc, c.tang1, c.la, c.canh1, c.canh2 = goc, tang1, la, canh1, canh2
    return c


def cay_khong_lap(tap, do_sau=None, x=(-3.2, -1.9, -0.6, 0.7), x_la=2.1, y_tren=2.8, buoc=0.75, khe_nhom=0.25,
                  mau=(VANG, NGOC, TRANG), rong_nut=0.55, cao_nut=0.44, font_size=26, font_la=36):
    """Cây ngang xếp KHÔNG LẶP các phần tử của `tap` (chỉnh hợp / hoán vị): tầng k chỉ còn các phần tử chưa dùng.
    x: hoành độ gốc rồi từng tầng (len = do_sau + 1); x_la: cột lá (chuỗi kết quả, mỗi chữ màu tầng của nó).
    Trả về VGroup có .goc, .tang[k] (nút tầng k+1), .canh[k] (đường đứt vào tầng k+1, chưa vẽ), .la (lá theo thứ tự),
    .nut[tiền_tố], .canh_vao[tiền_tố], .la_theo[đường_đi] (tiền tố / đường đi là tuple phần tử)."""
    tap = [str(t) for t in tap]
    d = do_sau or len(tap)
    mau = [mau[k % len(mau)] for k in range(d)]
    duong = list(itertools.permutations(tap, d))
    y_la, y = {}, y_tren
    for i, p in enumerate(duong):
        if i and p[0] != duong[i - 1][0]:
            y -= khe_nhom
        y_la[p] = y
        y -= buoc
    goc = Circle(radius=0.2, fill_color=THE, fill_opacity=1, stroke_color=TRANG, stroke_width=4)
    goc.move_to([x[0], (y_tren + y + buoc) / 2, 0])
    nut, canh_vao, tang, canh = {}, {}, [], []
    for k in range(1, d + 1):
        t, c = VGroup(), VGroup()
        for tt in dict.fromkeys(p[:k] for p in duong):
            ys = [y_la[p] for p in duong if p[:k] == tt]
            n = nut_cay(tt[-1], mau[k - 1], rong=rong_nut, cao=cao_nut, font_size=font_size)
            n.move_to([x[k], sum(ys) / len(ys), 0])
            cha = goc if k == 1 else nut[tt[:-1]]
            e = duong_noi(cha.get_right() + RIGHT * 0.04, n.get_left() + LEFT * 0.04, mau=mau[k - 1],
                          stroke_width=3, so_net=8)
            nut[tt], canh_vao[tt] = n, e
            t.add(n)
            c.add(e)
        tang.append(t)
        canh.append(c)
    la, la_theo = VGroup(), {}
    for p in duong:
        l = VGroup(*[so_text(ch, font_la, mau[k]) for k, ch in enumerate(p)]).arrange(RIGHT, buff=0.02)
        l.move_to([x_la, y_la[p], 0])
        la.add(l)
        la_theo[p] = l
    c = VGroup(goc, *canh, *tang, la)
    c.goc, c.tang, c.canh, c.la = goc, tang, canh, la
    c.nut, c.canh_vao, c.la_theo = nut, canh_vao, la_theo
    return c
