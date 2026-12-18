"""kiem_giong.py — Kiểm file câu (cau_NN.mp3) có đọc ĐỦ chữ không (giọng AI hay đọc sót cụm), nạp whisper MỘT lần.

Chạy TRONG thư mục video:  py -3.11 ..\\..\\..\\..\\..\\kiem_giong.py --cau 37-61
Cách so: whisper ghi tên điểm thành chữ cái ("ce", "bh") và số thành chữ số ("3", "16"), còn loi-doc viết theo cách đọc
("xê e", "bê hát", "ba", "mười sáu") → quy cả hai về cùng dạng (chữ cái + chữ số, bỏ dấu cách) rồi so ký tự.
Báo ⚠ khi: khớp < 80 %, tốc độ > 1,35 × trung vị cả loạt, HOẶC có cụm "THIẾU" (thầy 2026-12-17: giọng hay nuốt chữ
kiểu "bằng chín mươi độ" mà tốc độ vẫn bình thường) — cụm ≥ 4 ký tự của lời đọc không có (hoặc chỉ ≤ 40 %) trong bản nghe.
Mỗi câu ⚠ phải ĐỌC cột THIẾU: nghe sai tên chữ ("giờ" = rờ) thì bỏ qua; mất chữ thật → tạo lại câu (đổi cách viết nếu cần).
Đồng thời ghi am-thanh\\moc_tu.json (mốc từng chữ, như tach_cau.py) cho các câu đã kiểm.
"""
import argparse
import difflib
import re
import sys
import unicodedata
from pathlib import Path

from tao_giong import cho_luu, doc_loi, doc_ds_cau

CHU_CAI = {"a": "a", "bê": "b", "xê": "c", "đê": "d", "e": "e", "ép": "f", "hát": "h", "i": "i", "ca": "k",
           "mờ": "m", "nờ": "n", "o": "o", "pê": "p", "quy": "q", "rờ": "r", "ét": "s", "tê": "t"}
SO = [("một trăm tám mươi", "180"), ("ba trăm sáu mươi", "360"), ("sáu mươi", "60"), ("ba mươi", "30"),
      ("mười hai", "12"), ("một phần tư", "14"), ("chín mươi", "90"), ("sáu mươi ba", "63"), ("mười sáu", "16"), ("một phần hai", "12"), ("một", "1"),
      ("hai", "2"), ("ba", "3"), ("bốn", "4"), ("năm", "5"), ("sáu", "6"), ("bảy", "7"), ("tám", "8"), ("chín", "9")]
NGHE_SAI = {"giờ": "r", "chứ": "trừ", "tạm": "tam", "thương": "phương", "cân": "căn", "1 phần 2": "12"}


def chuan(t, la_ky_vong):
    t = unicodedata.normalize("NFC", t).lower()
    t = re.sub(r"[^\w\s]", " ", t)
    if la_ky_vong:
        for a, b in SO:
            t = re.sub(rf"\b{a}\b", b, t)
        t = " ".join(CHU_CAI.get(w, w) for w in t.split())
    else:
        t = re.sub(r"(?<=\w)\s*-\s*(?=\w)", " cộng ", unicodedata.normalize("NFC", t))   # whisper hay viết "cộng" thành "-"
        t = re.sub(r"[^\w\s]", " ", t.lower())
        for a, b in NGHE_SAI.items():
            t = re.sub(rf"\b{a}\b", b, t)
    return re.sub(r"\s+", "", t)


def so_sanh(ky_vong, nghe):
    """→ (khớp, [cụm THIẾU]) giữa lời đọc và bản whisper nghe được."""
    k, n = chuan(ky_vong, True), chuan(nghe, False)
    sm = difflib.SequenceMatcher(None, k, n, autojunk=False)
    thieu = [k[i1:i2] for op, i1, i2, j1, j2 in sm.get_opcodes()
             if op in ("delete", "replace") and i2 - i1 >= 4 and (j2 - j1) <= 0.4 * (i2 - i1)]
    return sm.ratio(), thieu


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--tap", default=".")
    ap.add_argument("--cau", nargs="*")
    a = ap.parse_args()
    tap = Path(a.tap).resolve()
    tm, mau = cho_luu(tap)
    loi = doc_loi(tm)
    ds = [s for s in (doc_ds_cau(a.cau) if a.cau else sorted(loi)) if s in loi and (tm / mau.format(so=s)).exists()]

    import json
    from faster_whisper import WhisperModel
    from faster_whisper.audio import decode_audio
    from tach_cau import can_tu, chuan as chuan_tu
    md = WhisperModel("medium", device="cpu", compute_type="int8")
    kq, moc = [], {}
    for s in ds:
        f = tm / mau.format(so=s)
        au = decode_audio(str(f), sampling_rate=16000)
        dai = len(au) / 16000
        segs, _ = md.transcribe(au, language="vi", vad_filter=False, beam_size=5, word_timestamps=True,
                                condition_on_previous_text=False)
        segs = list(segs)
        nghe = " ".join(x.text for x in segs).strip()
        khop, thieu = so_sanh(loi[s], nghe)
        kq.append((s, dai, len(loi[s]) / max(dai, 0.1), khop, nghe, thieu))
        # mốc TỪNG CHỮ của loi-doc (giây từ đầu cau_NN.mp3) → moc_tu.json, như tach_cau.py (cảnh dùng doc_t để sáng hình)
        tu = [(t, w.start, w.end) for x in segs for w in (x.words or []) if w.end - w.start >= 0.02
              for t in chuan_tu(w.word)]
        ky = chuan_tu(loi[s])
        kh = can_tu(ky, [t[0] for t in tu]) if tu else [None] * len(ky)
        t = [tu[j][1] if j is not None else None for j in kh]
        biet = [i for i, x in enumerate(t) if x is not None]
        for i in range(len(t)):
            if t[i] is None:
                tr = max([b for b in biet if b < i], default=None)
                sa = min([b for b in biet if b > i], default=None)
                if tr is not None and sa is not None:
                    t[i] = t[tr] + (t[sa] - t[tr]) * (i - tr) / (sa - tr)
                elif sa is not None:
                    t[i] = max(t[sa] - 0.25 * (sa - i), 0.0)
                elif tr is not None:
                    t[i] = t[tr] + 0.3 * (i - tr)
                else:
                    t[i] = dai * i / max(len(t), 1)
        moc[str(s)] = [[w, round(min(max(x, 0.0), dai), 2)] for w, x in zip(ky, t)]
    f_moc = tm / "moc_tu.json"
    cu = json.loads(f_moc.read_text(encoding="utf-8")) if f_moc.exists() else {}
    cu.update(moc)
    f_moc.write_text(json.dumps(dict(sorted(cu.items(), key=lambda x: int(x[0]))), ensure_ascii=False, indent=0),
                     encoding="utf-8")
    tv = sorted(x[2] for x in kq)[len(kq) // 2] if kq else 1
    print(" câu |  giây | ký tự/s | khớp | nghe được")
    xau = []
    for s, dai, tdo, khop, nghe, thieu in kq:
        canh = khop < 0.8 or tdo > 1.35 * tv or bool(thieu)
        if canh:
            xau.append(s)
        print(f"  {s:2d} | {dai:5.2f} | {tdo:7.1f} | {khop:4.0%} | {'⚠ ' if canh else ''}{nghe}"
              + (f"\n       THIẾU: {' / '.join(thieu)}" if thieu else ""))
    print(f"Trung vị {tv:.1f} ký tự/s. " + (f"⚠ Nghe lại / tạo lại: {', '.join(map(str, xau))}" if xau else "Không câu nào đáng ngờ."))


if __name__ == "__main__":
    main()
