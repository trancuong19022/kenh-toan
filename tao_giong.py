"""tao_giong.py — Tạo giọng đọc một tập bằng API ElevenLabs: am-thanh\\loi-doc.txt → từng file mp3 đúng chỗ LoiDoc đọc.

Chạy TRONG thư mục video (hoặc đưa đường dẫn thư mục tập):
    py -3.11 tao_giong.py --kiem                 kiểm khóa + giọng Đất (1 câu ngắn vào C:\\video-tam\\thu-giong\\kiem.mp3, in credit)
    py -3.11 ..\\..\\tao_giong.py --thu          chỉ liệt kê câu sẽ tạo + số ký tự (KHÔNG gọi API, không tốn credit)
    py -3.11 ..\\..\\tao_giong.py --cau 1        tạo thử riêng câu 1
    py -3.11 ..\\..\\tao_giong.py --cau 5-12 15  chỉ các câu 5…12 và 15 (khoảng a-b)
    py -3.11 ..\\..\\tao_giong.py --canh 2       chỉ các câu của cảnh Canh2 (dò doc(self|sc, K …) trong class Canh2
                                                của file code); thêm --thu để xem trước. Câu cảnh khác KHÔNG bị đụng.
    py -3.11 ..\\..\\tao_giong.py                tạo mọi câu CHƯA có file
    py -3.11 ..\\..\\tao_giong.py --ghep         như trên, xong ghép am-thanh\\nghe-thu-ca-tap.mp3
Tên file: lấy LoiDoc.thu_muc / LoiDoc.mau_ten trong file code xs*.py của tập (mặc định am-thanh\\cau_{so:02d}.mp3).
Quy tắc: giọng Đất, eleven_v4; mỗi câu 1 bản — câu đã có file thì BỎ QUA (sửa câu: xóa file đó rồi chạy lại).
Tối đa 4 câu cùng lúc; bị chặn (HTTP 429: quá lượt/phút hoặc quá số yêu cầu đồng thời) thì chờ rồi thử lại.
Khóa: dòng ELEVENLABS_API_KEY=... trong kenh-toan\\.env. KHÔNG in khóa, không ghi khóa ra đâu khác.
Dấu [nghi:x] cuối câu (nhịp nghỉ cho Manim, xem loi_doc.nghi_sau) bị bỏ trước khi gửi, không đọc, không tính ký tự.
Cuối chỉ in 1 dòng: "x/y câu xong, tổng z giây | credit dùng …, còn …".
"""
import argparse
import json
import re
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

KENH = Path(__file__).resolve().parent
FILE_ENV = KENH / ".env"
GIONG_DAT = "aEQHb3has84MZ9Noo4vP"
MO_HINH = "eleven_v4"
SONG_SONG = 4
SO_LAN_THU = 6
_khoa_in = threading.Lock()
_DAU_NGHI = re.compile(r"\s*\[nghi:\s*[\d.,]+\s*\]\s*$")   # khớp loi_doc.tach_nghi


def doc_khoa():
    if FILE_ENV.exists():
        for d in FILE_ENV.read_text(encoding="utf-8-sig").splitlines():
            if d.strip().startswith("ELEVENLABS_API_KEY="):
                k = d.split("=", 1)[1].strip().strip('"').strip("'")
                if k:
                    return k
    sys.exit(f"Thiếu ELEVENLABS_API_KEY trong {FILE_ENV}")


def cho_luu(tap):
    """(thư mục, mẫu tên) theo LoiDoc trong file code .py của tập (xsNN_*.py, l11_b07_001.py...);
    không thấy thì am-thanh\\cau_{so:02d}.mp3."""
    thu_muc, mau = "am-thanh", "cau_{so:02d}.mp3"
    for f in sorted(tap.glob("*.py")):
        ma = f.read_text(encoding="utf-8-sig")
        if "LoiDoc.mau_ten" not in ma:
            continue
        m = re.search(r"""^LoiDoc\.mau_ten\s*=\s*["']([^"']+)["']""", ma, re.M)
        if m:
            mau = m.group(1)
        m = re.search(r"""^LoiDoc\.thu_muc\s*=.*/\s*["']([^"']+)["']\s*$""", ma, re.M)
        if m:
            thu_muc = m.group(1)
        break
    return tap / thu_muc, mau


def cau_cua_canh(tap, canh):
    """Số các câu mà class CanhN đọc: tìm doc(<biến>, K …) trong thân class (tới class kế tiếp ở cột 0)."""
    ten = f"Canh{canh}" if str(canh).isdigit() else str(canh)
    for f in sorted(tap.glob("*.py")):
        ma = f.read_text(encoding="utf-8-sig")
        m = re.search(rf"^class\s+{ten}\s*\(.*?(?=^class\s|\Z)", ma, re.M | re.S)
        if m:
            # doc(...), doc_b(...) (câu chia nhiều nhịp, L9-C04-001), doc_t(...) (canh theo mốc chữ, L9-B16-001)
            return sorted({int(k) for k in re.findall(r"\bdoc(?:_b|_t)?\(\s*\w+\s*,\s*(\d+)", m.group(0))}), f.name
    sys.exit(f"Không thấy class {ten} trong file .py của {tap}")


def doc_ds_cau(ds):
    """['5-12', '15'] → [5, …, 12, 15]."""
    kq = []
    for t in ds:
        for p in str(t).split(","):
            if not p.strip():
                continue
            if "-" in p:
                a, b = (int(x) for x in p.split("-", 1))
                kq += list(range(a, b + 1))
            else:
                kq.append(int(p))
    return kq


def doc_loi(tm):
    """{so: chữ đọc} từ loi-doc.txt (dòng 'NN | chữ', bỏ dòng #)."""
    ds = {}
    for d in (tm / "loi-doc.txt").read_text(encoding="utf-8-sig").splitlines():
        if d.strip() and not d.lstrip().startswith("#") and "|" in d:
            so, chu = d.split("|", 1)
            ds[int(so)] = _DAU_NGHI.sub("", chu).strip()      # bỏ dấu [nghi:x] (nhịp nghỉ cho Manim, không đọc)
    return ds


def tao_mot(khoa, chu, ra, giong, mo_hinh):
    """Gọi API cho một câu; ghi file tạm rồi đổi tên (lỗi giữa chừng không để lại file dở). Trả về None hoặc chuỗi lỗi."""
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{giong}?output_format=mp3_44100_128"
    than = json.dumps({"text": chu, "model_id": mo_hinh}).encode("utf-8")
    cho = 10
    for lan in range(SO_LAN_THU):
        req = urllib.request.Request(url, data=than, method="POST",
                                     headers={"xi-api-key": khoa, "Content-Type": "application/json",
                                              "Accept": "audio/mpeg"})
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                du_lieu = r.read()
            tam = ra.with_suffix(".tam")
            tam.write_bytes(du_lieu)
            tam.replace(ra)
            return None
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and lan < SO_LAN_THU - 1:
                time.sleep(cho)
                cho = min(cho * 2, 60)
                continue
            noi_dung = e.read().decode("utf-8", "replace")
            try:
                noi_dung = json.loads(noi_dung)["detail"]["message"]
            except Exception:
                pass
            return f"HTTP {e.code}: {str(noi_dung)[:120]}"
        except (urllib.error.URLError, TimeoutError) as e:
            if lan < SO_LAN_THU - 1:
                time.sleep(cho)
                continue
            return f"mạng: {e}"
    return "hết lượt thử"


FILE_KIEM = Path(r"C:\video-tam\thu-giong\kiem.mp3")
CAU_KIEM = "Xin chào, đây là giọng Đất."


def kiem():
    """Kiểm khóa + giọng Đất bằng 1 câu ngắn (không đụng tập nào); in credit còn lại nếu khóa có quyền User."""
    khoa = doc_khoa()
    FILE_KIEM.parent.mkdir(parents=True, exist_ok=True)
    loi = tao_mot(khoa, CAU_KIEM, FILE_KIEM, GIONG_DAT, MO_HINH)
    if loi:
        print(f"Khóa/giọng: LỖI — {loi}")
    else:
        print(f"Khóa hợp lệ, giọng Đất ({MO_HINH}) dùng được: {FILE_KIEM} ({do_dai(FILE_KIEM):.1f} giây, "
              f"{len(CAU_KIEM)} ký tự)")
    req = urllib.request.Request("https://api.elevenlabs.io/v1/user/subscription", headers={"xi-api-key": khoa})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            g = json.loads(r.read())
        da, toi_da = g.get("character_count", 0), g.get("character_limit", 0)
        print(f"Credit: còn {toi_da - da:,} / {toi_da:,} (gói {g.get('tier', '?')})".replace(",", "."))
    except urllib.error.HTTPError as e:
        print(f"Credit: không đọc được (HTTP {e.code}"
              + (" — khóa không có quyền User" if e.code in (401, 403) else "") + ")")
    except (urllib.error.URLError, TimeoutError) as e:
        print(f"Credit: lỗi mạng ({e})")
    sys.exit(1 if loi else 0)


def doc_credit(khoa):
    """Số ký tự credit còn lại (None nếu khóa không có quyền đọc / lỗi mạng). Không tốn credit."""
    req = urllib.request.Request("https://api.elevenlabs.io/v1/user/subscription", headers={"xi-api-key": khoa})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            g = json.loads(r.read())
        return g.get("character_limit", 0) - g.get("character_count", 0)
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, ValueError):
        return None


def do_dai(f):
    kq = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                        capture_output=True, text=True)
    try:
        return float(kq.stdout.strip())
    except ValueError:
        return 0.0


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Tạo giọng đọc một tập (ElevenLabs).")
    ap.add_argument("tap", nargs="?", default=".", help="thư mục tập (mặc định: thư mục hiện tại)")
    ap.add_argument("--cau", nargs="*", help="chỉ các câu này, nhận khoảng a-b (mặc định: mọi câu chưa có file)")
    ap.add_argument("--canh", help="chỉ các câu của cảnh CanhN (số N hoặc tên class)")
    ap.add_argument("--thu", action="store_true", help="chỉ liệt kê câu sẽ tạo, không gọi API")
    ap.add_argument("--ghep", action="store_true", help="xong thì ghép nghe-thu-ca-tap.mp3")
    ap.add_argument("--kiem", action="store_true",
                    help=f"kiểm khóa + giọng Đất: 1 câu ngắn vào {FILE_KIEM}, in credit còn lại")
    a = ap.parse_args()
    if a.kiem:
        kiem()

    tap = Path(a.tap).resolve()
    tm, mau = cho_luu(tap)
    loi = doc_loi(tm)
    file = {s: tm / mau.format(so=s) for s in loi}
    ds = doc_ds_cau(a.cau) if a.cau else []
    if a.canh:
        cua_canh, ten_file = cau_cua_canh(tap, a.canh)
        if not cua_canh:
            sys.exit(f"Canh{a.canh} trong {ten_file} chưa gọi doc() câu nào.")
        print(f"Canh{a.canh} ({ten_file}): câu {', '.join(map(str, cua_canh))}")
        ds = [s for s in ds if s in cua_canh] if ds else cua_canh
    thieu_loi = [s for s in ds if s not in loi]
    if thieu_loi:
        print("Chú ý: loi-doc.txt không có câu", ", ".join(map(str, thieu_loi)))
    chon = [s for s in (ds or sorted(loi)) if s in loi]
    can = [s for s in chon if not file[s].exists()]

    if a.thu:
        for s in can:
            print(f"  {file[s].name} | {len(loi[s]):3d} ký tự | {loi[s]}")
        print(f"Sẽ tạo {len(can)}/{len(chon)} câu, {sum(len(loi[s]) for s in can)} ký tự (≈ credit); "
              f"đã có {len(chon) - len(can)} câu → bỏ qua. Lưu vào {tm}")
        return

    loi_cau, credit = {}, ""
    if can:
        khoa = doc_khoa()
        truoc = doc_credit(khoa)
        with ThreadPoolExecutor(max_workers=SONG_SONG) as ex:
            for s, kq in zip(can, ex.map(lambda s: tao_mot(khoa, loi[s], file[s], GIONG_DAT, MO_HINH), can)):
                if kq:
                    loi_cau[s] = kq
        sau = doc_credit(khoa)
        if None not in (truoc, sau):
            so = lambda x: f"{x:,}".replace(",", ".")
            credit = f" | credit dùng {so(truoc - sau)}, còn {so(sau)} (số dùng có thể cập nhật trễ vài giây)"

    xong = [s for s in chon if file[s].exists()]
    tong = sum(do_dai(file[s]) for s in xong)
    if a.ghep and not loi_cau and xong:
        sys.path.insert(0, str(KENH / "thu-vien" / "manim"))
        import io, contextlib
        with contextlib.redirect_stdout(io.StringIO()):
            from loi_doc import LoiDoc, ghep_nghe_thu
            LoiDoc.thu_muc, LoiDoc.mau_ten = tm, mau
            ghep_nghe_thu()
    dong = f"{len(xong)}/{len(chon)} câu xong, tổng {tong:.1f} giây{credit}"
    if loi_cau:
        dong += " | LỖI " + "; ".join(f"câu {s}: {e}" for s, e in loi_cau.items())
    print(dong)
    sys.exit(1 if loi_cau else 0)


if __name__ == "__main__":
    main()
