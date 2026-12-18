"""sua_giong.py — Nghe lại (whisper) các câu, câu nào MẤT CHỮ thì tự tạo lại bằng API Saydi, nghe lại, tối đa --lan lần;
giữ bản thiếu ít nhất. Thầy 2026-12-17: "check lại giọng đọc cho hẳn hoi, nhiều cái bị mất chữ".

Chạy TRONG thư mục video:  py -3.11 -X utf8 ..\\..\\..\\..\\..\\sua_giong.py --cau 1-47 --cham 33-38
  --cham: các câu đọc chậm 0.85 (sơ đồ tư duy). Xong vẫn phải chạy kiem_giong.py (ghi moc_tu.json) và ĐỌC cột THIẾU
  còn lại: chỉ là whisper nghe sai tên chữ/số thì bỏ qua, mất chữ thật thì viết lại câu trong loi-doc.txt rồi chạy lại.
"""
import argparse
import sys
from pathlib import Path

from tao_giong import cho_luu, doc_loi, doc_ds_cau
from tao_giong_saydi import doc_khoa, tim_giong, tao_cau, GIONG_MAC_DINH
from kiem_giong import so_sanh


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--tap", default=".")
    ap.add_argument("--cau", nargs="*")
    ap.add_argument("--cham", nargs="*", default=[])
    ap.add_argument("--lan", type=int, default=3)
    a = ap.parse_args()
    tm, mau = cho_luu(Path(a.tap).resolve())
    loi = doc_loi(tm)
    ds = [s for s in (doc_ds_cau(a.cau) if a.cau else sorted(loi)) if s in loi]
    cham = set(doc_ds_cau(a.cham)) if a.cham else set()

    from faster_whisper import WhisperModel
    from faster_whisper.audio import decode_audio
    md = WhisperModel("medium", device="cpu", compute_type="int8")

    def nghe(f):
        segs, _ = md.transcribe(decode_audio(str(f), sampling_rate=16000), language="vi", vad_filter=False,
                                beam_size=5, condition_on_previous_text=False)
        return " ".join(x.text for x in segs).strip()

    khoa = doc_khoa()
    ma, _ = tim_giong(khoa, GIONG_MAC_DINH)
    con = []
    for s in ds:
        f = tm / mau.format(so=s)
        _, th = so_sanh(loi[s], nghe(f)) if f.exists() else (0, ["(chưa có file)"])
        thieu = sum(len(x) for x in th)
        lan = 0
        while th and lan < a.lan:
            lan += 1
            moi = f.with_name(f"{f.stem}.thu{lan}.mp3")
            try:
                tao_cau(khoa, ma, loi[s], moi, 0.85 if s in cham else 1.0)
            except Exception as e:
                print(f"  câu {s}: lần {lan} LỖI API — {e}")
                continue
            _, th2 = so_sanh(loi[s], nghe(moi))
            t2 = sum(len(x) for x in th2)
            if t2 < thieu or not f.exists():
                moi.replace(f)
                th, thieu = th2, t2
            else:
                moi.unlink(missing_ok=True)
        tt = "OK" if not th else "CÒN THIẾU: " + " / ".join(th)
        print(f"câu {s:2d}: {'tạo lại ' + str(lan) + ' lần, ' if lan else ''}{tt}", flush=True)
        if th:
            con.append(s)
    print("Còn phải xem (có thể chỉ là whisper nghe sai):", ", ".join(map(str, con)) if con else "không")


if __name__ == "__main__":
    main()
