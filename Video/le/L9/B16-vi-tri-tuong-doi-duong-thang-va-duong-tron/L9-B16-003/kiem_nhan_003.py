"""Tự kiểm nhãn điểm L9-B16-003 (nhãn không chạm nét / chấm / nhãn khác, không lẫn điểm khác hay giao điểm không tên).
Chạy (qua junction ngắn): py -3.11 -X utf8 kiem_nhan_003.py"""
import sys
from pathlib import Path
sys.argv = [sys.argv[0], "-ql"]
sys.path.insert(0, str(Path(__file__).absolute().parent))
import l9_b16_003_tiktok as m
from hinh_phang import kiem_nhan
net_ = ["nua", "AB", "Ax", "By", "CD", "OC", "OD", "OM", "AM", "BM", "OI", "(I)dut", "vuong_A", "vuong_B",
        "vuong_M", "vuong_O", "vuong_OI", "vuong_AMB", "vach_C", "vach_D", "vach_I", "nhan_x", "nhan_y"]
h = m.hinh(m.P_O2)
print("hở nhỏ nhất:", h["_bao_cao_nhan"])
print("TỔNG LỖI:", kiem_nhan([h[t] for t in "OABMCDI"], [h[k] for k in net_], khe=0.05))
