"""Tự kiểm nhãn điểm L9-B16-013 (đề, câu a, b, c; OA = 2,4R; câu c OA = 4R). Chạy: py -3.11 -X utf8 kiem_nhan_013.py"""
import sys
from pathlib import Path
sys.argv = [sys.argv[0], "-ql"]
sys.path.insert(0, str(Path(__file__).absolute().parent))
import l9_b16_013_tiktok as m
from hinh_phang import kiem_nhan
tong = 0
for ten, h in [("de", m.hinh()), ("a", m.hinh(m.P_O2, "a")), ("b", m.hinh(m.P_O2, "b")), ("c", m.hinh(m.P_OC, "c", m.K_C, m.R_C))]:
    print(ten, "hở nhỏ nhất:", h["_bao_cao_nhan"])
    tong += kiem_nhan(h["_diem_nhan"], h["_net_nhan"], khe=0.05)
print("TỔNG LỖI:", tong)
