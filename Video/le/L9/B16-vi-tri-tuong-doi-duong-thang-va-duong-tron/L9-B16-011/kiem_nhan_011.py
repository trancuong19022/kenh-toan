"""Tự kiểm nhãn điểm L9-B16-011 (hình câu a, b: OA = 2,3R; câu c: OA = R√2). Chạy: py -3.11 -X utf8 kiem_nhan_011.py"""
import sys
from pathlib import Path
sys.argv = [sys.argv[0], "-ql"]
sys.path.insert(0, str(Path(__file__).absolute().parent))
import l9_b16_011_tiktok as m
from hinh_phang import kiem_nhan
tong = 0
for ten, h in [("ab", m.hinh(m.P_O2)), ("c", m.hinh(m.P_O2, m.K_C, giai="c"))]:
    print(ten, "hở nhỏ nhất:", h["_bao_cao_nhan"])
    tong += kiem_nhan(h["_diem_nhan"], h["_net_nhan"], khe=0.05)
print("TỔNG LỖI:", tong)
