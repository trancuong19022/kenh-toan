"""Tự kiểm nhãn điểm L9-B16-008 (Cảnh 1: hình nhỏ đủ nét câu c; câu a, b; câu c: OS = 2,2R; câu d: OS = 3R).
Chạy: py -3.11 -X utf8 kiem_nhan_008.py"""
import sys
from pathlib import Path
sys.argv = [sys.argv[0], "-ql"]
sys.path.insert(0, str(Path(__file__).absolute().parent))
import l9_b16_008_tiktok as m
from hinh_phang import kiem_nhan
tong = 0
for ten, h in [("canh1", m.hinh(m.P_O, m.K_AB, m.R1, giai="c1")), ("ab", m.hinh(m.P_O2)),
               ("c", m.hinh(m.P_O2, giai="c")), ("d", m.hinh(m.P_O3, m.K_D, m.R3, giai="d"))]:
    print(ten, "hở nhỏ nhất:", h["_bao_cao_nhan"])
    tong += kiem_nhan(h["_diem_nhan"], h["_net_nhan"], khe=0.05)
print("TỔNG LỖI:", tong)
print("Y_DAU_AB, Y_DAU_C, Y_DAU_D =", round(m.Y_DAU_AB, 2), round(m.Y_DAU_C, 2), round(m.Y_DAU_D, 2))
