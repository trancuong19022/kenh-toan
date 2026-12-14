"""tao_giong_saydi.py — Tạo giọng TỪNG CÂU bằng API SaydiVoice (thay Vbee/ElevenLabs từ 2026-12-14):
am-thanh\\loi-doc.txt → am-thanh\\cau_NN.mp3 (mỗi câu 1 file, KHÔNG cần tach_cau.py).

Chạy TRONG thư mục video (như tao_giong.py):
    py -3.11 ..\\..\\..\\..\\..\\tao_giong_saydi.py --ds-giong        liệt kê giọng tiếng Việt (voice_id  tên)
    py -3.11 ..\\..\\..\\..\\..\\tao_giong_saydi.py --thu --cau 37-61 chỉ in câu + số ký tự, KHÔNG gọi API
    py -3.11 ..\\..\\..\\..\\..\\tao_giong_saydi.py --cau 39           tạo riêng câu 39
    py -3.11 ..\\..\\..\\..\\..\\tao_giong_saydi.py --canh 4           các câu của Canh4
    py -3.11 ..\\..\\..\\..\\..\\tao_giong_saydi.py                    mọi câu CHƯA có file
    thêm --ghi-de: câu đã có mp3 → đổi tên bản cũ cau_NN-cu.mp3 rồi tạo mới (mặc định: bỏ qua câu đã có)
Khóa: SAYDI_API_KEY trong kenh-toan\\.env (KHÔNG in, KHÔNG commit). Giọng kênh: GIONG_MAC_DINH (ghi-chu\\giong.md).
API: POST https://voice.saydi.ai/api/v1/audio/speech (OpenAI-compatible), tài liệu https://voice.saydi.ai/llms-full.txt.
"""
import argparse
import json
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from tao_giong import cho_luu, doc_loi, cau_cua_canh, doc_ds_cau

GOC = "https://voice.saydi.ai/api"
GIONG_MAC_DINH = "vi-hn-minh-quan"    # "HN - Minh Quân" (nam, miền Bắc); thầy chốt 2026-12-14
MO_HINH = "tts-1-hd"                  # 32 bước, chất lượng cao hơn tts-1
TOC_DO = 1.0
SONG_SONG = 3


def doc_khoa():
    f = Path(__file__).with_name(".env")
    if f.exists():
        for d in f.read_text(encoding="utf-8-sig").splitlines():
            if d.strip().startswith("SAYDI_API_KEY="):
                return d.split("=", 1)[1].strip().strip('"').strip("'")
    sys.exit("Thiếu SAYDI_API_KEY trong kenh-toan\\.env — báo thầy, không tự tạo.")


def goi(khoa, duong, du_lieu=None, thu_lai=4):
    """GET/POST tới API; 429 → chờ Retry-After rồi thử lại. Trả (bytes, headers)."""
    for lan in range(thu_lai + 1):
        req = urllib.request.Request(GOC + duong, method="POST" if du_lieu is not None else "GET",
                                     data=None if du_lieu is None else json.dumps(du_lieu).encode("utf-8"),
                                     headers={"Authorization": f"Bearer {khoa}", "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return r.read(), r.headers
        except urllib.error.HTTPError as e:
            loi = e.read().decode("utf-8", "replace")[:300]
            if e.code == 429 and "insufficient_quota" not in loi and lan < thu_lai:
                cho = float(e.headers.get("Retry-After") or 5)
                time.sleep(cho)
                continue
            raise RuntimeError(f"HTTP {e.code}: {loi}") from None


def ds_giong(khoa):
    b, _ = goi(khoa, "/samples?lang=vi")
    return json.loads(b)


def tim_giong(khoa, ten):
    if ten.startswith(("vi-", "vc_")):
        return ten, ten
    for v in ds_giong(khoa):
        if ten in (v.get("display_name"), v.get("name"), v.get("voice_id")):
            return v["voice_id"], v.get("display_name", ten)
    sys.exit(f"Không thấy giọng '{ten}' — chạy --ds-giong để xem mã giọng.")


def tao_mot(khoa, giong, chu, ra):
    b, h = goi(khoa, "/v1/audio/speech",
               {"model": MO_HINH, "voice": giong, "input": chu, "response_format": "mp3", "speed": TOC_DO})
    if b[:1] == b"{":
        raise RuntimeError("API trả JSON thay vì audio: " + b[:300].decode("utf-8", "replace"))
    ra.write_bytes(b)
    return h.get("X-OV-Chars"), h.get("X-OV-Voice")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Tạo giọng từng câu bằng API SaydiVoice.")
    ap.add_argument("--tap", default=".", help="thư mục video (mặc định: thư mục hiện tại)")
    ap.add_argument("--cau", nargs="*", help="chỉ các câu này (nhận khoảng a-b)")
    ap.add_argument("--canh", help="chỉ các câu của CanhN")
    ap.add_argument("--giong", default=GIONG_MAC_DINH, help="tên hiển thị hoặc voice_id")
    ap.add_argument("--thu", action="store_true", help="chỉ in câu + số ký tự, không gọi API")
    ap.add_argument("--ghi-de", action="store_true", help="câu đã có mp3: đổi tên bản cũ -cu rồi tạo mới")
    ap.add_argument("--ds-giong", action="store_true", help="liệt kê giọng tiếng Việt")
    a = ap.parse_args()

    khoa = None if a.thu else doc_khoa()
    if a.ds_giong:
        for v in ds_giong(khoa):
            print(f"{v['voice_id']}\t{v.get('display_name', '')}\t{v.get('gender', '')}\t{v.get('accent', '')}")
        return

    tap = Path(a.tap).resolve()
    tm, mau = cho_luu(tap)
    loi = doc_loi(tm)
    ds = sorted(loi)
    if a.cau:
        ds = [s for s in doc_ds_cau(a.cau) if s in loi]
    if a.canh:
        cua_canh, _ = cau_cua_canh(tap, a.canh)
        ds = [s for s in ds if s in cua_canh]

    viec = []
    for s in ds:
        ra = tm / mau.format(so=s)
        if ra.exists():
            if not a.ghi_de:
                print(f"Câu {s:02d}: đã có {ra.name} — bỏ qua (dùng --ghi-de để tạo lại)")
                continue
            k, cu = 1, ra.with_name(ra.stem + "-cu.mp3")
            while cu.exists():
                k += 1
                cu = ra.with_name(f"{ra.stem}-cu{k}.mp3")
            if not a.thu:
                ra.rename(cu)
        viec.append((s, loi[s], ra))

    tong = sum(len(c) for _, c, _ in viec)
    if a.thu:
        for s, c, ra in viec:
            print(f"Câu {s:02d} ({len(c):4d} ký tự) → {ra.name}: {c}")
        print(f"Tổng {len(viec)} câu, {tong} ký tự (chưa gọi API).")
        return
    if not viec:
        return
    ma, ten = tim_giong(khoa, a.giong)
    print(f"Giọng: {ten} ({ma}), {MO_HINH}, tốc độ {TOC_DO} — {len(viec)} câu, {tong} ký tự")

    def lam(v):
        s, c, ra = v
        try:
            tinh, noi = tao_mot(khoa, ma, c, ra)
            return f"Câu {s:02d}: OK {ra.name} ({ra.stat().st_size // 1024} KB, tính {tinh or '?'} ký tự)"
        except Exception as e:
            return f"Câu {s:02d}: LỖI — {e}"

    with ThreadPoolExecutor(SONG_SONG) as ex:
        for dong in ex.map(lam, viec):
            print(dong, flush=True)


if __name__ == "__main__":
    main()
