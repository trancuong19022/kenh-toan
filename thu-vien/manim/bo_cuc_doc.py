"""bo_cuc_doc.py — Bố cục video dọc 9:16 theo phong cách Trần Quang Hùng.

Dùng kèm manim_ultils.py và extra_hinhhocphang.py:
    from bo_cuc_doc import *

    self.add(watermark(), tieu_de("TOÁN 9", "Ôn tập thi Tuyển sinh 10"))
    noi_dung = VGroup(hinh, cong_thuc, loi_giai)
    dat_trong_vung_an_toan(noi_dung, tieu_de_obj=tieu_de_bai)

Vùng an toàn: trên điện thoại, đáy video bị tên kênh + mô tả che, mép phải bị cột nút
like/bình luận che; máy màn dài (9:19,5, 20:9) còn cắt mất ~0,8 đơn vị mỗi bên (ứng dụng phóng video kín chiều cao).
Hàm dat_trong_vung_an_toan tự thu nhỏ (nếu cần) và đặt nội dung tránh các vùng đó.
Lúc làm thử, thêm self.add(khung_vung_an_toan()) để thấy vùng bị che (nhớ bỏ khi render bản đăng).
"""
from manim import *

# Phần bị che theo nền tảng (khung rộng 8): 'duoi' = tỉ lệ chiều cao bị che ở đáy,
# 'trai' / 'phai' = đơn vị mất ở mép trái / phải (cắt hai bên trên máy màn dài + cột nút bên phải)
VUNG_CHE = {
    "tiktok": {"duoi": 0.22, "trai": 1.0, "phai": 1.5},
    "shorts": {"duoi": 0.20, "trai": 1.0, "phai": 1.5},
    "reels":  {"duoi": 0.22, "trai": 1.0, "phai": 1.5},
}


def watermark(chu="Trần Quang Hùng", font="Chaniago", ben=None):
    """Watermark chữ dọc, rất mờ, nằm dưới mọi thứ. Khung dọc 9:16: mép PHẢI (sau cột nút).
    Khung ngang 16:9 (khong-gian-ngang: lời giải trái, hình phải): mép TRÁI để không đè lên hình. ben=LEFT/RIGHT: ép bên."""
    if ben is None:
        ben = LEFT if config.frame_width > config.frame_height else RIGHT
    w = (Text(chu, font=font, weight="BOLD", color=GRAY_A, fill_opacity=0.08, font_size=80)   # 0,04 quá mờ trên điện thoại (2026-12-08)
         .rotate(90 * DEGREES))
    if w.height > 0.9 * config.frame_height:        # khung ngang chỉ cao 8 → thu cho vừa
        w.scale_to_fit_height(0.9 * config.frame_height)
    return w.to_edge(ben, buff=0).set_z_index(-1)


def tieu_de(lop="TOÁN 9", ten="Ôn tập thi Tuyển sinh 10", font="Chaniago", font_size=34):
    """Tiêu đề: khung đỏ bo góc quanh tên lớp + tên bài màu RED_A có gạch chân MAROON_A.
    Trả về VGroup(title, box, underline); title nằm ở phần tử [0]."""
    title = Text(f"{lop}  {ten}", font=font, font_size=font_size).to_edge(UP)
    n = len(lop.replace(" ", ""))          # Text không tính dấu cách khi đánh chỉ số
    title[n:].set_color(RED_A)
    box = (
        RoundedRectangle(corner_radius=0.2, width=title[:n].width + 0.4, height=title[:n].height + 0.3,
                         color=RED_D, fill_opacity=0.5, z_index=-0.5)
        .move_to(title[:n])
        .shift(DOWN * 0.07)
    )
    return VGroup(title, box, Underline(title[n:], color=MAROON_A))


def gioi_han_an_toan(tieu_de_obj=None, nen_tang="tiktok", khoang_cach=0.4):
    """Trả về (tren, duoi, trai, phai): khung chữ nhật an toàn cho nội dung chính."""
    H, W = config.frame_height, config.frame_width
    che = VUNG_CHE.get(nen_tang, VUNG_CHE["tiktok"])
    tren = (tieu_de_obj.get_bottom()[1] - khoang_cach) if tieu_de_obj is not None else H / 2 - 1.0
    duoi = -H / 2 + che["duoi"] * H
    trai = -W / 2 + che["trai"]
    phai = W / 2 - che["phai"]
    return tren, duoi, trai, phai


def dat_trong_vung_an_toan(noi_dung, tieu_de_obj=None, nen_tang="tiktok", can_giua_doc=True):
    """Thu nhỏ (chỉ khi cần) và dời noi_dung vào vùng an toàn.
    can_giua_doc=True: căn giữa theo chiều dọc; False: đặt sát ngay dưới tiêu đề."""
    tren, duoi, trai, phai = gioi_han_an_toan(tieu_de_obj, nen_tang)
    k = min(1.0, (phai - trai) / noi_dung.width, (tren - duoi) / noi_dung.height)
    if k < 1:
        noi_dung.scale(k)
    if noi_dung.get_right()[0] > phai:
        noi_dung.shift(LEFT * (noi_dung.get_right()[0] - phai))
    if noi_dung.get_left()[0] < trai:
        noi_dung.shift(RIGHT * (trai - noi_dung.get_left()[0]))
    if can_giua_doc:
        noi_dung.shift(UP * ((tren + duoi) / 2 - noi_dung.get_center()[1]))
    else:
        noi_dung.shift(UP * (tren - noi_dung.get_top()[1]))
    return noi_dung


def khung_vung_an_toan(nen_tang="tiktok"):
    """Tô đỏ mờ các vùng bị giao diện ứng dụng che — chỉ dùng khi làm thử."""
    H, W = config.frame_height, config.frame_width
    che = VUNG_CHE.get(nen_tang, VUNG_CHE["tiktok"])
    day = Rectangle(width=W, height=che["duoi"] * H, fill_color=RED, fill_opacity=0.15, stroke_width=0)
    day.move_to([0, -H / 2 + che["duoi"] * H / 2, 0])
    cot = Rectangle(width=che["phai"], height=H * (1 - che["duoi"]), fill_color=RED, fill_opacity=0.15, stroke_width=0)
    cot.move_to([W / 2 - che["phai"] / 2, che["duoi"] * H / 2, 0])
    trai = Rectangle(width=che["trai"], height=H * (1 - che["duoi"]), fill_color=RED, fill_opacity=0.15, stroke_width=0)
    trai.move_to([-W / 2 + che["trai"] / 2, che["duoi"] * H / 2, 0])
    return VGroup(day, cot, trai).set_z_index(10)
