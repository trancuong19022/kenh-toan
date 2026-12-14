"""Mốc chương YouTube cho video chia cảnh: in giờ:phút bắt đầu từng câu TRÊN BẢN GHÉP (cộng dồn độ dài Canh1…N),
kèm đầu lời đọc, để chọn mốc chương cho youtube.txt. Mốc thật do loi_doc.doc() ghi (C:\\video-tam\\kiem-<file>\\moc-<q>.jsonl).
Chạy TRONG thư mục video, sau bản -qh:   ..\\..\\render.ps1 l11_b24_003.py -qh -chuong
(hoặc py -3.11 -X utf8 <đường dẫn>\\moc_chuong.py l11_b24_003.py h)."""
import json
import re
import subprocess
import sys
from pathlib import Path

THU = Path(r"C:\video-tam")


def do_dai(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(f)]).decode().strip())


def main(file, q="h"):
    ten = Path(file).stem
    thu_vd = {"h": "1080p60", "l": "270p15", "m": "720p30"}.get(q, "1080p60")
    goc = THU / "manim" / "videos" / ten / thu_vd
    moc = [json.loads(d) for d in (THU / f"kiem-{ten}" / f"moc-{q}.jsonl").read_text(encoding="utf-8").splitlines() if d.strip()]
    loi = {}
    f_loi = Path("am-thanh") / "loi-doc.txt"
    if f_loi.exists():
        for d in f_loi.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^(\d+)\s*\|\s*(.*)$", d)
            if m:
                loi[int(m.group(1))] = re.sub(r"\[nghi:[^\]]*\]", "", m.group(2)).strip()
    co_trong_file = set(re.findall(r"(?m)^class (Canh\d+)\(", Path(file).read_text(encoding="utf-8")))
    canh = sorted({m["canh"] for m in moc if m["canh"] in co_trong_file and (goc / f"{m['canh']}.mp4").exists()},
                  key=lambda c: int(re.sub(r"\D", "", c) or 0))     # chỉ cảnh còn trong file (bỏ CanhK.mp4 cũ sót lại)
    bu = 0.0
    for c in canh:
        dai = do_dai(goc / f"{c}.mp4")
        print(f"== {c}  bắt đầu {int(bu) // 60:02d}:{int(bu) % 60:02d}  dài {dai:.1f} s")
        for m in (m for m in moc if m["canh"] == c):
            t = int(bu + m["bat_dau"])
            print(f"  {t // 60:02d}:{t % 60:02d}  câu {m['cau']:>3}  {loi.get(m['cau'], '')[:70]}")
        bu += dai
    print(f"Tổng {int(bu) // 60:02d}:{int(bu) % 60:02d}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
