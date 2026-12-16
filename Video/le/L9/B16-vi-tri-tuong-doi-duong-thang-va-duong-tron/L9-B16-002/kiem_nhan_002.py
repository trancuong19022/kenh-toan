"""Tự kiểm nhãn điểm L9-B16-002: mọi biến thể hình (Cảnh 1, Cảnh 2–3, Cảnh 4 hình to, hình nhỏ sơ đồ) — nhãn nào chạm nét /
chấm / nhãn khác thì in ra. Chạy (qua junction ngắn):  py -3.11 -X utf8 kiem_nhan_002.py"""
import sys
from pathlib import Path
sys.argv = [sys.argv[0], "-ql"]                    # khung nháp như render.ps1 -ql
sys.path.insert(0, str(Path(__file__).absolute().parent))
import l9_b16_002_tiktok as m
from hinh_phang import kiem_nhan
from khung_tiktok import vung_giai

_, _, YG0, YG1 = vung_giai()
dich3 = m.np.array([0.0, YG1 - (m.Y_TRON_I_TREN + 0.05), 0.0])
bh = m.R_ * m.np.sqrt(1 - 1 / m.K_OA ** 2)
o4 = m.np.array([m.P_O[0], YG1 - 0.45 - bh, 0.0])
R_S = 1.0
bh_s = R_S * m.np.sqrt(1 - 1 / m.K_OA ** 2)
o_s = m.np.array([(m.X0 + m.X1) / 2 - R_S - 0.15, YG1 - 0.38 - bh_s, 0.0])
tong = 0
for ten, h in [("Cảnh 1", m.hinh()), ("Cảnh 2", m.hinh(m.P_O + dich3)), ("Cảnh 3", m.hinh(m.P_O + dich3, nhan_cho="b")),
               ("Cảnh 4 hình to", m.hinh(o4, nhan_cho="c")), ("Cảnh 4 hình nhỏ (sơ đồ)", m.hinh(o_s, R_S, nhan_cho="c"))]:
    print(f"== {ten}: hở nhỏ nhất từng nhãn {h['_bao_cao_nhan']}")
    tong += kiem_nhan(h["_diem_nhan"], h["_net_nhan"], khe=0.06)
print("TỔNG LỖI:", tong)
