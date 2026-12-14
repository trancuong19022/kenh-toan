"""tach_cau.py — Tách MỘT file audio cả bài (giọng AI bất kỳ, thầy gửi) thành từng câu am-thanh\\cau_NN.mp3 khớp loi-doc.txt.

Chạy TRONG thư mục video (như tao_giong.py):
    py -3.11 ..\\..\\tach_cau.py bai.mp3 --thu            chỉ in bảng câu ↔ giây + độ khớp, KHÔNG ghi file
    py -3.11 ..\\..\\tach_cau.py bai.mp3                  tách mọi câu trong loi-doc.txt (audio phải đọc ĐÚNG THỨ TỰ)
    py -3.11 ..\\..\\tach_cau.py canh2.wav --canh 2       audio chỉ chứa các câu của Canh2
    py -3.11 ..\\..\\tach_cau.py doan.m4a --cau 15-22     audio chỉ chứa câu 15…22
    thêm --ghi-de: câu đã có mp3 → đổi tên bản cũ thành cau_NN-cu.mp3 (-cu2…) rồi ghi bản mới (mặc định: bỏ qua câu đã có)

Cách làm: faster-whisper (offline, mô hình "medium", CPU int8) nghe ra chữ + mốc giây TỪNG TỪ → căn từng từ với loi-doc.txt
(quy hoạch động, so gần đúng nên đọc lệch vài chữ vẫn khớp) → mỗi câu lấy từ đầu…từ cuối khớp được → cắt ở chỗ LẶNG NHẤT
giữa hai câu, bỏ lặng thừa đầu/cuối (loi_doc.doc() tự thêm nghỉ) → ffmpeg ghi mp3 44,1 kHz 128 kbps.
Bản chữ nghe được lưu cạnh file audio (<tên>.whisper.json): sửa loi-doc.txt rồi chạy lại thì KHÔNG phải nghe lại.
Câu khớp < 70 % bị đánh dấu ⚠ → thầy nghe lại đúng câu đó. Tên/thư mục mp3 lấy theo LoiDoc trong file code (như tao_giong.py).
"""
import argparse
import difflib
import json
import re
import subprocess
import sys
import unicodedata
from functools import lru_cache
from pathlib import Path

from tao_giong import cho_luu, doc_loi, cau_cua_canh, doc_ds_cau

MO_HINH = "medium"
KHOP_TOT = 0.6        # 2 từ coi là khớp khi độ giống ≥ 0,6
CANH_BAO = 0.70       # câu khớp dưới 70 % → ⚠
DEM_DAU = 0.06        # giữ trước từ đầu (giây)
DEM_CUOI = 0.25       # tối đa giữ sau từ cuối trước khi cắt lặng
KHUNG = 0.01          # khung năng lượng 10 ms


def ffmpeg_exe():
    """ffmpeg trong PATH; cửa sổ cũ chưa nhận PATH mới thì dùng bản của imageio-ffmpeg."""
    import shutil
    f = shutil.which("ffmpeg")
    if f:
        return f
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        sys.exit("Không thấy ffmpeg (mở lại PowerShell sau khi cài, hoặc py -3.11 -m pip install imageio-ffmpeg)")


def chuan(chu):
    """Chữ thường, NFC, bỏ dấu câu → danh sách từ."""
    chu = unicodedata.normalize("NFC", chu).lower()
    return re.sub(r"[^\w\s]", " ", chu).split()


@lru_cache(maxsize=None)
def giong(a, b):
    if a == b:
        return 1.0
    return difflib.SequenceMatcher(None, a, b).ratio()


def can_tu(ky_vong, nghe):
    """Căn 2 dãy từ (quy hoạch động). Trả về list: chỉ số từ nghe được khớp với từng từ kỳ vọng (None nếu không)."""
    n, m = len(ky_vong), len(nghe)
    GAP = 0.8
    INF = float("inf")
    d = [[INF] * (m + 1) for _ in range(n + 1)]
    bt = [[0] * (m + 1) for _ in range(n + 1)]   # 0 chéo, 1 bỏ từ kỳ vọng, 2 bỏ từ nghe
    d[0][0] = 0.0
    for j in range(1, m + 1):
        d[0][j], bt[0][j] = j * GAP * 0.5, 2   # từ thừa đầu file (lời chào…) rẻ hơn
    for i in range(1, n + 1):
        d[i][0], bt[i][0] = i * GAP, 1
        a = ky_vong[i - 1]
        di, dp = d[i], d[i - 1]
        for j in range(1, m + 1):
            c = dp[j - 1] + (1.0 - giong(a, nghe[j - 1]))
            k = 0
            v = dp[j] + GAP
            if v < c:
                c, k = v, 1
            v = di[j - 1] + GAP
            if v < c:
                c, k = v, 2
            di[j], bt[i][j] = c, k
    # cho phép từ thừa ở CUỐI file: lấy j tốt nhất ở hàng cuối
    j = min(range(m + 1), key=lambda jj: d[n][jj] + (m - jj) * GAP * 0.5)
    i, kq = n, [None] * n
    while i > 0 and j > 0:
        k = bt[i][j]
        if k == 0:
            if giong(ky_vong[i - 1], nghe[j - 1]) >= KHOP_TOT:
                kq[i - 1] = j - 1
            i, j = i - 1, j - 1
        elif k == 1:
            i -= 1
        else:
            j -= 1
    return kq


def nghe_chu(src, goi_y, ngon_ngu="vi"):
    """faster-whisper → [(từ, bắt đầu, kết thúc)], có cache <src>.whisper.json."""
    cache = src.with_suffix(src.suffix + ".whisper.json")
    if cache.exists() and cache.stat().st_mtime >= src.stat().st_mtime:
        return [tuple(t) for t in json.loads(cache.read_text(encoding="utf-8"))]
    from faster_whisper import WhisperModel
    print(f"Đang nghe {src.name} bằng faster-whisper ({MO_HINH}, CPU) — bài 5 phút mất vài phút…", flush=True)
    mh = WhisperModel(MO_HINH, device="cpu", compute_type="int8")
    # KHÔNG dùng initial_prompt: thử 2026-12-10 (L9-B16-001) whisper lặp lại chữ gợi ý ở đầu file với mốc 0 giây
    # → câu 1 bị lẹm chữ đầu. Tên điểm nghe thành chữ cái (bd, bc…) vẫn căn được nhờ câu kề.
    doan, _ = mh.transcribe(str(src), language=ngon_ngu, word_timestamps=True, vad_filter=True,
                            condition_on_previous_text=False)
    tu = []
    for s in doan:
        for w in (s.words or []):
            if w.end - w.start < 0.02:          # chữ mốc 0 giây = whisper bịa, bỏ
                continue
            for t in chuan(w.word):
                tu.append((t, round(w.start, 3), round(w.end, 3)))
    cache.write_text(json.dumps(tu, ensure_ascii=False), encoding="utf-8")
    return tu


# Chữ (đã nghe) có thể nằm trong câu quảng cáo giọng AI. Vbee chèn nhiều câu khác nhau, đều kết thúc bằng "Vbee.vn":
#   "Nội dung audio được sản xuất bởi Vbee.vn", "Nền tảng chuyển đổi văn bản thành giọng nói Vbee.vn" (nghe: "nên tảng
#   truyền đổi văn bản thành rộng nói vb vn")…
QC_TU = {"nội", "dung", "audio", "được", "sản", "xuất", "bởi", "nền", "nên", "tảng", "chuyển", "truyền", "đổi",
         "văn", "bản", "thành", "giọng", "rọng", "rộng", "nói", "vbee", "vb", "vn", "chấm", "bi", "vi", "en"}
QC_DAU = ("vb", "vbee")                        # mốc nhận ra quảng cáo: chữ "Vbee" (nghe thành "vb")


def bo_quang_cao(nghe):
    """Bỏ câu quảng cáo chèn trong audio giọng AI (Vbee, thầy 2026-12-11): tìm chữ "vb/vbee", lan hai phía qua các chữ
    thuộc QC_TU (tối đa 12 chữ trước, 3 sau). Chữ quảng cáo bị xóa khỏi bản nghe → khoảng đó thành khe lặng giữa hai câu,
    cắt câu tự né (lùi tới chỗ có tiếng). Chỉ bỏ khi lan được ≥ 3 chữ (tránh xóa nhầm chữ "vb" lẻ)."""
    tu = [t[0] for t in nghe]
    bo = set()
    for k in range(len(tu)):
        if not any(tu[k].startswith(x) for x in QC_DAU):
            continue
        a = k
        while a - 1 >= 0 and k - (a - 1) <= 12 and tu[a - 1] in QC_TU:
            a -= 1
        b = k
        while b + 1 < len(tu) and (b + 1) - k <= 3 and tu[b + 1] in QC_TU:
            b += 1
        if k - a >= 3:
            bo.update(range(a, b + 1))
    if bo:
        a, b = min(bo), max(bo)
        print(f"Đã bỏ quảng cáo {nghe[a][1]:.2f}–{nghe[b][2]:.2f} s: {' '.join(tu[k] for k in sorted(bo))}")
    return [t for k, t in enumerate(nghe) if k not in bo]


def nang_luong(src):
    """RMS từng khung 10 ms (16 kHz mono) + tổng độ dài."""
    import numpy as np
    from faster_whisper.audio import decode_audio
    a = decode_audio(str(src), sampling_rate=16000)
    k = int(16000 * KHUNG)
    so = len(a) // k
    rms = np.sqrt((a[: so * k].reshape(so, k) ** 2).mean(axis=1) + 1e-12)
    return rms, len(a) / 16000


def cho_lang(rms, a, b):
    """Giây lặng nhất trong [a, b]."""
    import numpy as np
    i, j = int(a / KHUNG), max(int(b / KHUNG), int(a / KHUNG) + 1)
    j = min(j, len(rms))
    if i >= j:
        return a
    return (i + int(np.argmin(rms[i:j]))) * KHUNG


def lui_dau(rms, a, gioi, nguong, khe=0.12):
    """Lùi mốc đầu câu a về chỗ BẮT ĐẦU có tiếng (mốc whisper hay trễ ở chữ đầu file), qua các khe lặng < khe giây,
    không lùi quá gioi."""
    j, g = int(a / KHUNG), int(gioi / KHUNG)
    lang = 0
    while j - 1 > g:
        if rms[j - 1] >= nguong:
            lang = 0
        else:
            lang += 1
            if lang * KHUNG >= khe:
                j += lang - 1
                break
        j -= 1
    return max(gioi, j * KHUNG - 0.03)


def cat_lang_cuoi(rms, a, b, nguong):
    """Lùi b về sau âm cuối (bỏ lặng đuôi), không lùi qua a."""
    j = min(int(b / KHUNG), len(rms)) - 1
    while j > int(a / KHUNG) and rms[j] < nguong:
        j -= 1
    return min(b, (j + 3) * KHUNG)   # chừa 30 ms đuôi


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Tách audio cả bài thành cau_NN.mp3 theo loi-doc.txt.")
    ap.add_argument("audio", help="file audio (mp3, wav, m4a…)")
    ap.add_argument("--tap", default=".", help="thư mục video (mặc định: thư mục hiện tại)")
    ap.add_argument("--cau", nargs="*", help="audio chỉ chứa các câu này (nhận khoảng a-b)")
    ap.add_argument("--canh", help="audio chỉ chứa các câu của CanhN")
    ap.add_argument("--thu", action="store_true", help="chỉ in bảng, không ghi file")
    ap.add_argument("--ghi-de", action="store_true", help="câu đã có mp3: đổi tên bản cũ -cu rồi ghi mới")
    ap.add_argument("--ngon-ngu", default="vi", help=argparse.SUPPRESS)   # chỉ để chạy thử (vd en)
    a = ap.parse_args()

    tap = Path(a.tap).resolve()
    src = Path(a.audio).resolve()
    if not src.exists():
        sys.exit(f"Không thấy file audio: {src}")
    tm, mau = cho_luu(tap)
    loi = doc_loi(tm)
    ds = sorted(loi)
    if a.cau:
        ds = [s for s in doc_ds_cau(a.cau) if s in loi]
    if a.canh:
        cua_canh, _ = cau_cua_canh(tap, a.canh)
        ds = [s for s in ds if s in cua_canh]
    if not ds:
        sys.exit("Không có câu nào để tách (kiểm loi-doc.txt / --cau / --canh).")

    ky_vong, thuoc = [], []           # từ kỳ vọng + câu của từng từ
    for s in ds:
        for t in chuan(loi[s]):
            ky_vong.append(t)
            thuoc.append(s)
    nghe = nghe_chu(src, " ".join(loi[s] for s in ds), a.ngon_ngu)
    if not nghe:
        sys.exit("faster-whisper không nghe ra chữ nào — file có tiếng không?")
    nghe = bo_quang_cao(nghe)
    khop = can_tu(ky_vong, [t[0] for t in nghe])

    # mỗi câu: từ nghe đầu…cuối khớp được
    kq = {}
    for s in ds:
        idx = [khop[i] for i in range(len(ky_vong)) if thuoc[i] == s and khop[i] is not None]
        tong = sum(1 for x in thuoc if x == s)
        if idx:
            kq[s] = {"dau": nghe[min(idx)][1], "cuoi": nghe[max(idx)][2], "khop": len(idx) / tong,
                     "j0": min(idx), "j1": max(idx)}
        else:
            kq[s] = None

    rms, tong_giay = nang_luong(src)
    import numpy as np
    nguong = max(float(np.percentile(rms, 95)) * 0.04, 1e-4)
    co = [s for s in ds if kq[s]]

    def diem_cat(e, b):
        """Chỗ lặng nhất giữa từ kết thúc lúc e và từ bắt đầu lúc b (mốc chồng → lấy giữa)."""
        return (e + b) / 2 if b <= e else cho_lang(rms, max(e - 0.05, 0), b + 0.02)

    # Giữa hai câu kề: các từ nghe được CHƯA khớp (tên điểm nghe thành chữ cái "bd", "bc"…) chia theo KHOẢNG LẶNG DÀI NHẤT
    # từ từ khớp cuối câu trước tới từ khớp đầu câu sau (thử 2026-12-10: cắt sát từ khớp cuối làm mất "bê xê" cuối câu).
    for x, y in zip(co, co[1:]):
        i0, i1 = kq[x]["j1"], kq[y]["j0"]
        k = max(range(i0, i1), key=lambda i: nghe[i + 1][1] - nghe[i][2]) if i1 > i0 else i0
        e, b = nghe[k][2], nghe[min(k + 1, len(nghe) - 1)][1]
        c = diem_cat(e, b)
        kq[x].update(cat_sau=c, het_tu=e)
        kq[y].update(cat_truoc=c, dau_tu=b)
    # Đầu câu đầu / cuối câu cuối: gộp các từ chưa khớp sát bên (khe < 0,35 s), xa hơn coi là lời thừa.
    r0, r9 = kq[co[0]], kq[co[-1]]
    j = r0["j0"]
    while j > 0 and nghe[j][1] - nghe[j - 1][2] < 0.35:
        j -= 1
    r0["dau_tu"] = nghe[j][1]
    j = r9["j1"]
    while j < len(nghe) - 1 and nghe[j + 1][1] - nghe[j][2] < 0.35:
        j += 1
    r9["het_tu"] = nghe[j][2]
    for s in co:
        r = kq[s]
        dau, het = r.get("dau_tu", r["dau"]), r.get("het_tu", r["cuoi"])
        tren = r.get("cat_truoc", 0.0)
        a0 = max(tren, lui_dau(rms, dau, tren, nguong))           # lùi tới chỗ bắt đầu có tiếng
        duoi = r.get("cat_sau", tong_giay)
        b0 = cat_lang_cuoi(rms, het - 0.1, min(duoi, het + 0.6), nguong)   # bỏ lặng đuôi theo âm lượng
        r["a"], r["b"] = round(max(a0, 0.0), 3), round(max(b0, a0 + 0.2), 3)

    # mốc TỪNG CHỮ của loi-doc (giây tính từ đầu cau_NN.mp3) → am-thanh\moc_tu.json: cảnh dùng để sáng hình
    # ĐÚNG LÚC đọc tới tên đoạn/điểm. Chữ không khớp được (tên điểm nghe thành "bd"…) nội suy giữa hai chữ khớp kề.
    moc = {}
    for s in co:
        r = kq[s]
        vt = [i for i in range(len(ky_vong)) if thuoc[i] == s]
        t = [nghe[khop[i]][1] if khop[i] is not None else None for i in vt]
        biet = [k for k, x in enumerate(t) if x is not None]
        for k in range(len(t)):
            if t[k] is not None:
                continue
            truoc = max([b for b in biet if b < k], default=None)
            sau = min([b for b in biet if b > k], default=None)
            if truoc is not None and sau is not None:
                t[k] = t[truoc] + (t[sau] - t[truoc]) * (k - truoc) / (sau - truoc)
            elif sau is not None:
                t[k] = t[sau] - 0.25 * (sau - k)
            else:
                t[k] = t[truoc] + 0.3 * (k - truoc)
        moc[s] = [[ky_vong[i], round(min(max(x - r["a"], 0.0), r["b"] - r["a"]), 2)] for i, x in zip(vt, t)]

    # bảng
    print(f"{'câu':>4} | {'giây':>15} | {'dài':>5} | khớp | nghe được")
    xau = []
    for s in ds:
        r = kq[s]
        if not r:
            print(f"{s:>4} | {'—':>15} | {'—':>5} |  0 % | ⚠ KHÔNG tìm thấy câu này trong audio")
            xau.append(s)
            continue
        nghe_duoc = " ".join(t[0] for t in nghe[r["j0"]: r["j1"] + 1])
        dau = "⚠ " if r["khop"] < CANH_BAO else ""
        if dau:
            xau.append(s)
        print(f"{s:>4} | {r['a']:7.2f}–{r['b']:7.2f} | {r['b'] - r['a']:5.2f} | {r['khop'] * 100:3.0f} % | "
              f"{dau}{nghe_duoc[:70]}")
    if xau:
        print(f"⚠ Nghe lại câu: {', '.join(map(str, xau))} (khớp thấp: giọng đọc khác chữ, đọc sót, hoặc audio thiếu câu).")
    if a.thu:
        print("(--thu: chưa ghi file)")
        return

    tm.mkdir(parents=True, exist_ok=True)
    ghi, bo = [], []
    for s in co:
        ra = tm / mau.format(so=s)
        if ra.exists():
            if not a.ghi_de:
                bo.append(s)
                continue
            k, cu = 1, ra.with_name(ra.stem + "-cu" + ra.suffix)
            while cu.exists():
                k += 1
                cu = ra.with_name(f"{ra.stem}-cu{k}{ra.suffix}")
            ra.rename(cu)
        r = kq[s]
        tam = ra.with_suffix(".tam.mp3")
        p = subprocess.run([ffmpeg_exe(), "-v", "error", "-y", "-i", str(src), "-ss", f"{r['a']:.3f}", "-to", f"{r['b']:.3f}",
                            "-ac", "1", "-ar", "44100", "-c:a", "libmp3lame", "-b:a", "128k", str(tam)],
                           capture_output=True, text=True)
        if p.returncode != 0:
            print(f"Câu {s}: ffmpeg LỖI — {p.stderr.strip()[:200]}")
            continue
        tam.replace(ra)
        ghi.append(s)
    f_moc = tm / "moc_tu.json"
    cu = json.loads(f_moc.read_text(encoding="utf-8")) if f_moc.exists() else {}
    cu.update({str(s): moc[s] for s in ghi})
    f_moc.write_text(json.dumps(dict(sorted(cu.items(), key=lambda x: int(x[0]))), ensure_ascii=False, indent=0),
                     encoding="utf-8")
    dong = f"Đã ghi {len(ghi)}/{len(ds)} câu vào {tm} (+ mốc từng chữ: moc_tu.json)"
    if bo:
        dong += f" | bỏ qua {len(bo)} câu đã có file ({', '.join(map(str, bo))}; dùng --ghi-de để thay)"
    print(dong)


if __name__ == "__main__":
    main()
