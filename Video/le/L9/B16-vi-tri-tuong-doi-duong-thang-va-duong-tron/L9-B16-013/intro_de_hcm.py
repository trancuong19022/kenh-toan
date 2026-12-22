"""Intro chung cho các video chữa đề KT cuối HK1 Sở GD&ĐT TP.HCM 2026–2027 (thầy 2026-12-22):
L9-B16-013 (câu 6), L9-B15-001 (câu 4), L9-B03-001 (câu 5). Câu đọc 00 trong loi-doc mỗi bài.
Không đặt config ở đây (file video tự cau_hinh_ngang) — chỉ import sau khi file video đã nạp l9_b16_001_tiktok."""
from manim import *
from phong_cach_mau5 import DAI6
from l9_b16_001_tiktok import doc_t, VANG_DE, X0, X1, Y0, Y1


def intro_de(s, so_cau, cum_cau):
    """Màn "Chữa đề cuối kì 1 — Sở GD&ĐT TP. Hồ Chí Minh — Câu …"; cum_cau = cụm "câu …" có trong câu đọc 00."""
    t1 = Tex(r"\textbf{CHỮA ĐỀ CUỐI KÌ 1}", font_size=60)
    t1.set_color_by_gradient(*DAI6)
    t2 = Tex(r"\textbf{Sở Giáo dục và Đào tạo}", font_size=38, color=WHITE)
    t3 = Tex(r"\textbf{Thành phố Hồ Chí Minh}", font_size=38, color=WHITE)
    t4 = Tex(r"Năm học 2026 -- 2027", font_size=32, color=WHITE).set_opacity(0.85)
    t5 = Tex(rf"\textbf{{Câu {so_cau}}}", font_size=56, color=VANG_DE)
    g = VGroup(t1, VGroup(t2, t3).arrange(DOWN, buff=0.14), t4, t5).arrange(DOWN, buff=0.42)
    if g.width > X1 - X0:
        g.scale_to_fit_width(X1 - X0)
    g.move_to([(X0 + X1) / 2, (Y0 + Y1) / 2 + 0.3, 0])
    vach = Line([X0 + 0.6, 0, 0], [X1 - 0.6, 0, 0], stroke_width=2, color=VANG_DE).next_to(t1, DOWN, buff=0.2)
    khung = SurroundingRectangle(t5, color=VANG_DE, buff=0.16, stroke_width=2.4, corner_radius=0.08)
    doc_t(s, 0,
          (None, [FadeIn(t1, shift=DOWN * 0.3), GrowFromCenter(vach)], 0.9),
          ("sở giáo dục", [FadeIn(g[1], shift=UP * 0.2)], 0.7),
          ("năm học", [FadeIn(t4)], 0.5),
          (cum_cau, [FadeIn(t5, scale=1.3), Create(khung)], 0.7))
    s.play(FadeOut(VGroup(g, vach, khung), shift=UP * 0.3), run_time=0.6)
