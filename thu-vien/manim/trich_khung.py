"""trich_khung.py — Kiểm hình rẻ: trích vài khung từ video, thu nhỏ, GHÉP thành 1 ảnh để xem một lần.

    py -3.11 trich_khung.py <video.mp4> <thu_muc_ra> <giây1> <giây2> ...
    → <thu_muc_ra>\\k_<giây>.png (rộng tối đa 432 px) và <thu_muc_ra>\\ghep.png (tối đa 3 khung một hàng)
Để thư mục ra ở C:\\video-tam\\ (ngoài OneDrive).
"""
import sys
from pathlib import Path

import av
from PIL import Image

TI_LE = 0.4
RONG_TOI_DA = 432          # = 1080 × 0,4: khung rộng hơn thì thu về bề rộng này; nháp nhỏ (270×480) giữ nguyên, không phóng
MOI_HANG = 3


def trich(src, out, moc):
    """Trích khung tại các mốc giây `moc` từ video src → out\k_<giây>.png (40%) + out\ghep.png.
    `out` là THƯ MỤC (tự tạo), KHÔNG phải tên ảnh: ảnh ghép luôn là out\ghep.png."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    moc = sorted(moc)
    anh = []
    with av.open(str(src)) as c:
        print("Thời lượng video:", round(float(c.duration) / 1e6, 2), "s")
        i = 0
        for f in c.decode(c.streams.video[0]):
            if i >= len(moc):
                break
            if f.time >= moc[i]:
                im = f.to_image()
                k = min(1.0, RONG_TOI_DA / im.width)
                if k < 1:
                    im = im.resize((int(im.width * k), int(im.height * k)))
                im.save(out / f"k_{moc[i]:05.1f}.png")
                anh.append(im)
                i += 1
    if anh:
        w, h = anh[0].size
        cot = min(MOI_HANG, len(anh))
        hang = (len(anh) + cot - 1) // cot
        ghep = Image.new("RGB", (cot * w + (cot - 1) * 10, hang * h + (hang - 1) * 10), "white")
        for k, im in enumerate(anh):
            ghep.paste(im, ((k % cot) * (w + 10), (k // cot) * (h + 10)))
        ghep.save(out / "ghep.png")
        print("Ảnh ghép:", out / "ghep.png")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")      # PowerShell mặc định cp1252, không in được tiếng Việt
    trich(sys.argv[1], sys.argv[2], [float(t) for t in sys.argv[3:]])
