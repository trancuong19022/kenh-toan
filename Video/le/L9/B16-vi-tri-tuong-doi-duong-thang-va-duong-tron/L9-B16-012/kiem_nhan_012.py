"""Tự kiểm nhãn điểm L9-B16-012 (đề, câu 1–2, câu 3; OM = 1,55R). Chạy: py -3.11 -X utf8 kiem_nhan_012.py"""
import sys
from pathlib import Path
sys.argv = [sys.argv[0], "-ql"]
sys.path.insert(0, str(Path(__file__).absolute().parent))
import l9_b16_012_tiktok as m
from hinh_phang import kiem_nhan
tong = 0
for ten, h in [("de", m.hinh()), ("ab", m.hinh(m.P_O2, "ab")), ("c", m.hinh(m.P_O2, "c")), ("c2", m.hinh(m.P_O2, "c2"))]:
    print(ten, "hở nhỏ nhất:", h["_bao_cao_nhan"])
    tong += kiem_nhan(h["_diem_nhan"], h["_net_nhan"], khe=0.05)
print("TỔNG LỖI:", tong)
