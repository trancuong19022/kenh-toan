"""Tự kiểm nhãn điểm L9-B16-006. Chạy: py -3.11 -X utf8 kiem_nhan_006.py"""
import sys
from pathlib import Path
sys.argv = [sys.argv[0], "-ql"]
sys.path.insert(0, str(Path(__file__).absolute().parent))
import l9_b16_006_tiktok as m
from hinh_phang import kiem_nhan
h = m.hinh(m.P_O2)
print("hở nhỏ nhất:", h["_bao_cao_nhan"])
print("TỔNG LỖI:", kiem_nhan(h["_diem_nhan"], h["_net_nhan"], khe=0.05))
