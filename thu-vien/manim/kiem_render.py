"""kiem_render.py — Một lệnh cho mỗi vòng kiểm: render Manim → lọc log → trích khung lúc cảnh ĐỨNG YÊN của các câu → 1 ảnh ghép.

Chạy TRONG thư mục video qua vỏ PowerShell kenh-toan\\render.ps1 (cách dùng đầy đủ ở đầu render.ps1), hoặc trực tiếp:
    py -3.11 ..\\..\\thu-vien\\manim\\kiem_render.py xs04_hoan_vi.py -q l --cau 2 5 9
Tùy chọn:
    --canh X          File NHIỀU CẢNH (class Canh1…CanhN): số N → chỉ render CanhN. File một cảnh: tên cảnh
                      (mặc định scene_name = "..." trong file, không có thì class tapNN đầu tiên).
    -q l|m|h          chất lượng (mặc định l = nháp 15 fps, có cache; h = thành phẩm 60 fps, không cache)
    --cau N ...       trích khung các câu N lúc cảnh đã đứng yên (doc() ghi mốc thật vào C:\\video-tam\\kiem-<file>\\moc-<q>.jsonl)
    --giay T ...      trích thêm ở các mốc giây T (tính trên video được trích: cảnh đơn hoặc bản ghép)
    --giua N ...      trích thêm khung GIỮA hoạt cảnh của câu N (câu xoay/phóng: xem hình đang động, không chỉ lúc đứng yên)
    --khong-render    chỉ trích khung từ video đã có
    --ghep            file nhiều cảnh: KHÔNG render, ghép các CanhK.mp4 đã có (cùng chất lượng, kèm giọng) → <file>-ghep.mp4
    --anh             ảnh tĩnh: manim -s -n a,b (không quay video) → C:\\video-tam\\kiem-<file>\\anh.png
    -n a,b            dùng với --anh: chạy hoạt cảnh a..b, chụp khung cuối. Thay bằng --cau N: tự lấy số hoạt cảnh của câu N
                      từ mốc lần render trước (cảnh lúc câu N vừa hiện xong).
File nhiều cảnh, không --canh: render mọi cảnh trong MỘT lệnh manim rồi tự ghép → trích khung trên bản ghép.
Log chỉ in: [kiem_chong], [kiem_3d], lỗi (kèm 25 dòng cuối), đường dẫn video, thời lượng, đường dẫn ảnh ghép.
Tự kiểm hoạt cảnh (mọi lần có mốc): câu có chữ "xoay / nhìn từ / phóng to" → so các khung từ đầu tới hết hoạt cảnh
của câu (vùng hình: nửa phải nếu khung ngang); hình gần như không đổi → in [kiem_hoat_canh] LỖI (lời nói một đằng, hình một nẻo).
"""
import argparse
import importlib.util
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

THU_VIEN = Path(__file__).resolve().parent
sys.path.insert(0, str(THU_VIEN))
MEDIA = Path(r"C:\video-tam\manim")
TAM = Path(r"C:\video-tam")
FPS = {"l": 15, "m": 30, "h": 60}
RONG_ANH = 432                  # ảnh tĩnh rộng tối đa như khung trích (tiết kiệm khi xem)


def chay_manim(file, canh, q, them=(), file_moc=None):
    lenh = [sys.executable, "-m", "manim", f"-q{q}", *them, str(file), *canh]
    env = dict(os.environ)
    env.pop("KIEM_MOC", None)
    if file_moc:
        env["KIEM_MOC"] = str(file_moc)          # loi_doc.doc() ghi mốc thật từng câu vào đây
    kq = subprocess.run(lenh, cwd=file.parent, capture_output=True, text=True, encoding="utf-8", errors="replace",
                        env=env)
    dong = (kq.stdout + kq.stderr).splitlines()
    for d in dong:
        if "[kiem_chong]" in d or "[kiem_3d]" in d:
            print(d.strip())
    if kq.returncode != 0:
        print(f"LỖI render (mã {kq.returncode}) — 25 dòng cuối:")
        print("\n".join(dong[-25:]))
        sys.exit(1)
    khoa = [d.strip() for d in dong if "Permission denied" in d]
    if khoa:   # Manim vẫn trả mã 0 khi không ghi đè được mp4 (file đang mở trong trình phát)
        print("LỖI: không ghi được video — file mp4 đang bị mở. Đóng trình phát rồi chạy lại:")
        print("\n".join(khoa[:3]))
        sys.exit(1)


def cac_canh(file):
    """Danh sách cảnh Canh1…CanhN (theo số) nếu file chia cảnh; không có → None."""
    ma = file.read_text(encoding="utf-8-sig")
    ds = re.findall(r"^class\s+(Canh(\d+))\s*\(", ma, re.M)
    return [t for t, _ in sorted(ds, key=lambda x: int(x[1]))] or None


def do_canh(file):
    """File một cảnh: scene_name = "..." trong file, không có thì class tapNN(...) đầu tiên."""
    ma = file.read_text(encoding="utf-8-sig")
    m = re.search(r"""^scene_name\s*=\s*["'](\w+)["']""", ma, re.M) or re.search(r"^class\s+(tap\w*)\s*\(", ma, re.M)
    if not m:
        sys.exit(f"Không dò được tên cảnh trong {file.name} — thêm --canh")
    return m.group(1)


def tim_video(file, canh, q, bat_buoc=True):
    ds = sorted((MEDIA / "videos" / file.stem).glob(f"*p{FPS[q]}/{canh}.mp4"), key=lambda p: p.stat().st_mtime)
    if not ds:
        if bat_buoc:
            sys.exit(f"Không thấy video {canh}.mp4 ({FPS[q]} fps) trong {MEDIA / 'videos' / file.stem}")
        return None
    return ds[-1]


def do_dai_tieng(video):
    """Độ dài luồng tiếng (giây); không đọc được → 0."""
    kq = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=duration",
                         "-of", "csv=p=0", str(video)], capture_output=True, text=True)
    try:
        return float(kq.stdout.strip())
    except ValueError:
        return 0.0


def thong_tin(video):
    import av
    with av.open(str(video)) as c:
        return float(c.duration) / 1e6, bool(c.streams.audio)


def kieu_tieng(video):
    """(tần số lấy mẫu, số kênh) của tiếng trong video — để tiếng lặng thêm vào khớp, nối -c copy không lệch."""
    import av
    with av.open(str(video)) as c:
        a = c.streams.audio[0]
        return a.rate, a.channels


def ghep(file, ds_canh, q):
    """Nối CanhK.mp4 (kèm giọng) thành <file>-ghep.mp4 cùng thư mục; trả về (video, {canh: giây bắt đầu})."""
    vids, lech, cong = [], {}, 0.0
    for c in ds_canh:
        v = tim_video(file, c, q, bat_buoc=False)
        if v is None:
            print(f"Bỏ qua {c}: chưa có video {FPS[q]} fps (cảnh trống hoặc chưa render)")
            continue
        dai, co_tieng = thong_tin(v)
        vids.append((v, co_tieng))
        lech[c] = cong
        cong += dai
    if not vids:
        sys.exit("Không có cảnh nào để ghép.")
    tam = TAM / f"kiem-{file.stem}" / "ghep-tam"
    tam.mkdir(parents=True, exist_ok=True)
    co = [v for v, t in vids if t]
    ds = []
    if co:
        tan_so, kenh = kieu_tieng(co[0])
    for v, co_tieng in vids:
        if co and not co_tieng:                 # cảnh câm giữa các cảnh có giọng: thêm tiếng lặng để nối -c copy được
            ra = tam / f"{v.stem}-lang.mp4"
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(v), "-f", "lavfi", "-i",
                            f"anullsrc=r={tan_so}:cl={'mono' if kenh == 1 else 'stereo'}", "-shortest",
                            "-c:v", "copy", "-c:a", "aac", str(ra)], check=True)
            v = ra
        elif co_tieng and (dai_hinh := thong_tin(v)[0]) - do_dai_tieng(v) > 0.05:
            # Manim chỉ ghi tiếng tới hết câu cuối: lặng cuối cảnh (nghi_canh) KHÔNG có tiếng → nối -c copy để hở
            # luồng tiếng, trình phát chạy theo tiếng sẽ NHẢY qua đoạn lặng (B24: 0:08 → 0:12). Độn tiếng lặng cho bằng hình.
            ra = tam / f"{v.stem}-don.mp4"
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(v), "-af", "apad", "-t", f"{dai_hinh:.3f}",
                            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(ra)], check=True)
            v = ra
        ds.append(v)
    danh_sach = tam / "danh-sach.txt"
    danh_sach.write_text("".join(f"file '{p.as_posix()}'\n" for p in ds), encoding="utf-8")
    ra = vids[0][0].parent / f"{file.stem}-ghep.mp4"
    try:  # bản cũ đang mở trong trình phát (Windows khóa file) → ghi sang -ghep-2.mp4
        if ra.exists():
            with open(ra, "ab"):
                pass
    except PermissionError:
        ra = ra.with_name(f"{file.stem}-ghep-2.mp4")
        print(f"(bản ghép cũ đang mở → ghi sang {ra.name})")
    # Hình nối nguyên (-c:v copy); TIẾNG mã hóa lại thành MỘT luồng liền (các đoạn tiếng lẫn kiểu mã hóa Manim/ffmpeg
    # → vài trình phát điện thoại nhảy nhịp dù máy tính phát đúng). +faststart: mục lục (moov) lên đầu file cho điện thoại.
    kq = subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(danh_sach),
                         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
                         "-movflags", "+faststart", str(ra)],
                        capture_output=True, text=True, encoding="utf-8", errors="replace")
    if kq.returncode != 0:
        sys.exit("LỖI ghép (ffmpeg): " + kq.stderr.strip()[-600:] + "\n(file mp4 đang mở trong trình phát?)")
    print(f"Ghép {len(ds)} cảnh: {', '.join(lech)}")
    return ra, lech


def doc_moc(file_moc):
    if not file_moc.exists():
        return []
    ds = []
    for d in file_moc.read_text(encoding="utf-8").splitlines():
        try:
            ds.append(json.loads(d))
        except ValueError:
            pass
    return ds


def don_moc(file_moc, ds_canh):
    """Trước khi render: xóa mốc cũ của các cảnh sắp render (giữ mốc các cảnh khác); ds_canh None → xóa hết."""
    file_moc.parent.mkdir(parents=True, exist_ok=True)
    if ds_canh is None:
        file_moc.unlink(missing_ok=True)
        return
    giu = [r for r in doc_moc(file_moc) if r.get("canh") not in ds_canh]
    file_moc.write_text("".join(json.dumps(r) + "\n" for r in giu), encoding="utf-8")


def nap_loi_doc(file):
    """Chạy phần cấu hình của file cảnh (đặt LoiDoc.thu_muc / mau_ten), không render (__name__ != "__main__")."""
    spec = importlib.util.spec_from_file_location(file.stem, file)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)


def moc_cuoi_cau(file, ds_cau):
    """Mốc giây ngay trước khi hết mỗi câu (cộng dồn độ dài câu + nghỉ), lấy cấu hình LoiDoc từ file cảnh."""
    nap_loi_doc(file)
    from loi_doc import LoiDoc, nghi_sau
    moc, cong = {}, 0.0
    for so in range(1, max(ds_cau) + 1):
        cong += LoiDoc.do_dai(so) + nghi_sau(so)     # khớp nghi tự động của loi_doc.doc()
        if so in ds_cau:
            moc[so] = round(cong - 0.2, 2)
    return moc


def moc_dung_yen(file_moc, ds_cau, lech=None):
    """Mốc cảnh đứng yên của từng câu (sau hết hoạt cảnh ~0,3 s, không quá nửa đoạn đứng yên).
    lech {canh: giây bắt đầu trong video được trích}: câu thuộc cảnh không có trong lech thì bỏ."""
    moc = {}
    for r in doc_moc(file_moc):
        if r.get("cau") not in ds_cau:
            continue
        cong = 0.0
        if lech is not None:
            if r.get("canh") not in lech:
                continue
            cong = lech[r["canh"]]
        yen = max(0.0, r["het"] - r["dung_yen"])
        moc[r["cau"]] = round(cong + r["dung_yen"] + (min(0.3, yen / 2) if yen > 0.06 else -0.03), 2)
    return moc


TU_HOAT_CANH = re.compile(r"xoay|nhìn từ(?! phía này)|phóng to", re.IGNORECASE)   # "nhìn từ phía này" = góc đang có
NGUONG_DONG = 0.004             # tỉ lệ điểm ảnh vùng hình đổi rõ (> 40/255) tối thiểu để coi là "hình có động"


def anh_xam(video, ds_t, rong=320):
    """{t: ảnh xám numpy (rộng `rong`)} tại các mốc giây (seek tới khung khóa trước rồi giải mã tới t)."""
    import av
    import numpy as np
    kq = {}
    with av.open(str(video)) as c:
        s = c.streams.video[0]
        for t in sorted(ds_t):
            c.seek(int(max(0.0, t - 1.0) / s.time_base), stream=s, backward=True)
            for f in c.decode(s):
                if f.time is not None and f.time >= t - 1e-3:
                    im = f.to_image().convert("L")
                    im = im.resize((rong, int(im.height * rong / im.width)))
                    kq[t] = np.asarray(im, dtype=np.int16)
                    break
    return kq


def kiem_hoat_canh(file, file_moc, lech, video):
    """Câu có chữ xoay / nhìn từ / phóng to: hình phải đổi trong lúc hoạt cảnh của câu. Trả về số câu lỗi."""
    import numpy as np
    try:
        nap_loi_doc(file)
        from loi_doc import LoiDoc
    except Exception as e:                       # không đọc được cấu hình → bỏ kiểm, không chặn
        print(f"[kiem_hoat_canh] bỏ qua (không nạp được LoiDoc: {e})")
        return 0
    loi = da_kiem = 0
    muc = []
    for r in sorted(doc_moc(file_moc), key=lambda r: r.get("cau", 0)):
        chu = LoiDoc.chu(r["cau"])
        m = TU_HOAT_CANH.search(chu)
        if not m:
            continue
        if lech is not None and r.get("canh") not in lech:
            continue
        cong = 0.0 if lech is None else lech[r["canh"]]
        t0, t1 = cong + r["bat_dau"], cong + r["dung_yen"]
        da_kiem += 1
        if t1 - t0 < 0.2:
            loi += 1
            print(f"[kiem_hoat_canh] LỖI câu {r['cau']}: nói \"{m.group(0)}\" nhưng câu không có hoạt cảnh nào")
            continue
        ds = [t0 + 0.03 + (t1 - t0 - 0.06) * k / 6 for k in range(7)]
        khung = anh_xam(video, ds)
        if len(khung) < 2:
            continue
        a = [khung[t] for t in sorted(khung)]
        x0 = int(a[0].shape[1] * 0.45) if a[0].shape[1] > a[0].shape[0] else 0   # khung ngang: chỉ vùng hình bên phải
        doi = max(float(np.mean(np.abs(b[:, x0:] - a[0][:, x0:]) > 40)) for b in a[1:])
        muc.append(f"{r['cau']}: {doi * 100:.1f}%")
        if doi < NGUONG_DONG:
            loi += 1
            print(f"[kiem_hoat_canh] LỖI câu {r['cau']}: nói \"{m.group(0)}\" mà hình gần như đứng yên "
                  f"(đổi {doi * 100:.2f}% < {NGUONG_DONG * 100:.1f}%)")
    if da_kiem:
        print(f"[kiem_hoat_canh] {da_kiem} câu có xoay/nhìn từ/phóng to, {loi} lỗi (hình đổi: {', '.join(muc)})")
    return loi


def che_do_anh(file, a, nhieu):
    """manim -s -n a,b → 1 ảnh PNG khung cuối (không quay video)."""
    canh, n = a.canh, a.n
    if a.cau:
        tim = [r for f in (f"moc-{a.q}.jsonl", "moc-l.jsonl", "moc-h.jsonl")
               for r in doc_moc(TAM / f"kiem-{file.stem}" / f) if r.get("cau") == a.cau[0] and r.get("anim") is not None]
        if not tim:
            sys.exit(f"Chưa có mốc của câu {a.cau[0]} — render một lần (không --anh) trước, hoặc dùng -n a,b")
        n = f"0,{tim[0]['anim']}"
        canh = canh or tim[0].get("canh")
    if not n:
        sys.exit("--anh cần -n a,b hoặc --cau N")
    if not canh:
        if nhieu:
            sys.exit("File nhiều cảnh: --anh cần --canh N (hoặc --cau N)")
        canh = do_canh(file)
    anh_dir = MEDIA / "images" / file.stem
    bat_dau = time.time()
    chay_manim(file, [canh], a.q, ("-s", "-n", n))
    moi = [p for p in anh_dir.glob("*.png") if p.stat().st_mtime >= bat_dau - 1]
    if not moi:
        sys.exit(f"LỖI: không thấy ảnh mới trong {anh_dir}")
    from PIL import Image
    im = Image.open(max(moi, key=lambda p: p.stat().st_mtime))
    k = min(1.0, RONG_ANH / im.width)            # ảnh -qh 1080 → 432; nháp nhỏ 270 giữ nguyên
    if k < 1:
        im = im.resize((int(im.width * k), int(im.height * k)))
    ra = TAM / f"kiem-{file.stem}" / "anh.png"
    ra.parent.mkdir(parents=True, exist_ok=True)
    im.save(ra)
    print(f"Ảnh tĩnh {canh}, hoạt cảnh {n}: {ra}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("canh", nargs="?")
    ap.add_argument("--canh", dest="canh2")
    ap.add_argument("-q", default="l", choices=["l", "m", "h"])
    ap.add_argument("--cau", type=int, nargs="*", default=[])
    ap.add_argument("--giay", type=float, nargs="*", default=[])
    ap.add_argument("--giua", type=int, nargs="*", default=[])
    ap.add_argument("--khong-render", action="store_true")
    ap.add_argument("--ghep", action="store_true")
    ap.add_argument("--anh", action="store_true")
    ap.add_argument("-n")
    a = ap.parse_args()
    file = Path(a.file).absolute()      # KHÔNG resolve(): chạy qua junction ngắn khi đường dẫn thật ≥ 260 ký tự (cwd lỗi)
    ds_canh = cac_canh(file)
    a.canh = a.canh2 or a.canh
    if a.canh and a.canh.isdigit():
        a.canh = f"Canh{a.canh}"

    if a.anh:
        che_do_anh(file, a, ds_canh is not None)
        return

    file_moc = TAM / f"kiem-{file.stem}" / f"moc-{a.q}.jsonl"
    if ds_canh:                                  # ---- file nhiều cảnh ----
        chon = [a.canh] if a.canh else ds_canh
        if a.ghep:
            chon, a.khong_render = ds_canh, True
        if not a.khong_render:
            bat_dau = time.time()
            don_moc(file_moc, chon)
            chay_manim(file, chon, a.q, file_moc=file_moc)
            cu = [c for c in chon if (v := tim_video(file, c, a.q, False)) is not None and v.stat().st_mtime < bat_dau - 1]
            if cu:
                print("Chú ý: không ghi lại video (cảnh trống, hoặc mp4 đang mở):", ", ".join(cu))
        if len(chon) == 1:
            video, lech = tim_video(file, chon[0], a.q), {chon[0]: 0.0}
        else:
            video, lech = ghep(file, chon, a.q)
    else:                                        # ---- file một cảnh (các tập cũ) ----
        a.canh = a.canh or do_canh(file)
        lech = None
        if not a.khong_render:
            bat_dau = time.time()
            don_moc(file_moc, None)
            chay_manim(file, [a.canh], a.q, file_moc=file_moc)
        video = tim_video(file, a.canh, a.q)
        if not a.khong_render and video.stat().st_mtime < bat_dau - 1:
            sys.exit(f"LỖI: {video.name} không được ghi lại lần này (file mp4 đang mở trong trình phát?) — "
                     "đóng trình phát rồi chạy lại; KHÔNG trích khung từ video cũ.")
    import av
    with av.open(str(video)) as c:
        tong = float(c.duration) / 1e6
        v = c.streams.video[0]
        print(f"Video: {video}  ({v.width}×{v.height}, {float(v.guessed_rate or v.average_rate):.0f} fps, {tong:.1f} s)")
        co_tieng = bool(c.streams.audio)
    if ds_canh and len(lech or {}) == 1:         # xem nhanh MỘT cảnh: báo có tiếng hay câm
        if co_tieng:
            print(f"Clip cảnh CÓ TIẾNG (mở để duyệt nhịp): {video}")
        else:
            print(f"Clip cảnh CÂM (chưa có mp3 các câu của cảnh — tạo: tao_giong.py --canh {chon[0][4:]}): {video}")

    kiem_hoat_canh(file, file_moc, lech, video)
    moc = list(a.giay)
    for r in doc_moc(file_moc):                  # khung GIỮA hoạt cảnh của các câu --giua
        if r.get("cau") in a.giua and (lech is None or r.get("canh") in lech):
            cong = 0.0 if lech is None else lech[r["canh"]]
            moc.append(round(cong + (r["bat_dau"] + r["dung_yen"]) / 2, 2))
    if a.cau:
        yen = moc_dung_yen(file_moc, a.cau, lech)
        thieu = [c for c in a.cau if c not in yen]
        theo_cau = dict(yen)
        if thieu and lech is None:
            theo_cau.update(moc_cuoi_cau(file, thieu))
            print("Câu không có mốc thật (ước cuối câu):", ", ".join(map(str, thieu)))
        elif thieu:
            print("Câu không thuộc cảnh vừa xem / chưa có mốc (bỏ):", ", ".join(map(str, thieu)))
        theo_cau = dict(sorted(theo_cau.items()))
        if theo_cau:
            print("Mốc khung (cảnh đứng yên):", ", ".join(f"câu {k} → {t} s" for k, t in theo_cau.items()))
        moc += list(theo_cau.values())
    moc = sorted(t for t in moc if 0 <= t < tong)
    if moc:
        from trich_khung import trich
        trich(video, TAM / f"kiem-{file.stem}", moc)


if __name__ == "__main__":
    main()
