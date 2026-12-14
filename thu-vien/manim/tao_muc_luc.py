"""tao_muc_luc.py — Sinh MUC-LUC.md: danh sách hàm/lớp/hằng của thư viện Manim (đọc ~70 dòng thay vì ~2000 dòng code).

    py -3.11 tao_muc_luc.py          (chạy lại mỗi khi thêm/sửa hàm trong thư viện)
Chỉ đọc mã nguồn (ast), không import manim nên chạy rất nhanh.
"""
import ast
import sys
from pathlib import Path

THU_MUC = Path(__file__).resolve().parent
# file chi tiết: in chữ ký + dòng đầu docstring; file gọn: chỉ liệt kê tên
CHI_TIET = ["phong_cach_navy.py", "phong_cach_mau5.py", "do_vat.py", "xac_suat.py", "hinh_3d.py", "hinh_phang.py", "bo_cuc_ngang.py", "loi_doc.py", "bo_cuc_doc.py", "trich_khung.py", "khung_tiktok.py"]
GON = ["manim_ultils.py", "extra_hinhhocphang.py"]
CONG_CU = ["kiem_render.py", "tao_muc_luc.py", "xs_mau.py", "xs_chua_bai_mau.py", "sua_bai_mau.py"]
# công cụ đặt ở kenh-toan\ (gọi từ thư mục video)
CONG_CU_NGOAI = ["../../render.ps1", "../../tach_cau.py", "../../tao_giong.py"]


def dong_dau(node):
    d = ast.get_docstring(node)
    if not d:
        return ""
    d = d.strip().splitlines()[0]
    return d.split(" — ", 1)[1] if d.split(" — ", 1)[0].endswith(".py") and " — " in d else d


def chu_ky(f):
    a = f.args
    ten = [x.arg for x in a.posonlyargs + a.args if x.arg not in ("self", "cls")]
    mac_dinh = len(a.defaults)
    ra = []
    for i, t in enumerate(ten):
        k = i - (len(ten) - mac_dinh)
        ra.append(f"{t}={ast.unparse(a.defaults[k])}" if k >= 0 else t)
    if a.vararg:
        ra.append("*" + a.vararg.arg)
    for x, d in zip(a.kwonlyargs, a.kw_defaults):
        ra.append(f"{x.arg}={ast.unparse(d)}" if d is not None else x.arg)
    if a.kwarg:
        ra.append("**" + a.kwarg.arg)
    return ", ".join(ra)


def mot_file(ten, chi_tiet):
    p = THU_MUC / ten
    if not p.exists():
        return []
    cay = ast.parse(p.read_text(encoding="utf-8"))
    dong = [f"## {ten} — {dong_dau(cay)}"]
    if not chi_tiet:
        tens = [n.name for n in cay.body if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and not n.name.startswith("_")]
        return dong + ["  " + ", ".join(tens)]
    hang = [t.id for n in cay.body if isinstance(n, ast.Assign) for t in n.targets
            if isinstance(t, ast.Name) and t.id.isupper()]
    if hang:
        dong.append("  Hằng: " + ", ".join(hang))
    for n in cay.body:
        if n.name.startswith("_") if hasattr(n, "name") else True:
            continue
        if isinstance(n, ast.FunctionDef):
            dong.append(f"- {n.name}({chu_ky(n)}) — {dong_dau(n)}")
        elif isinstance(n, ast.ClassDef):
            init = next((m for m in n.body if isinstance(m, ast.FunctionDef) and m.name == "__init__"), None)
            pt = [m.name for m in n.body if isinstance(m, ast.FunctionDef) and not m.name.startswith("_")]
            dong.append(f"- {n.name}({chu_ky(init) if init else ''}) — {dong_dau(n)}"
                        + (f" · .{', .'.join(pt)}()" if pt else ""))
    return dong


def main():
    ra = ["# Mục lục thư viện Manim (TỰ SINH bằng tao_muc_luc.py — đừng sửa tay)",
          "Đọc file này trước; chỉ mở mã nguồn của hàm cần xem chi tiết.", ""]
    for f in CHI_TIET:
        ra += mot_file(f, True) + [""] if (THU_MUC / f).exists() else []
    for f in GON:
        ra += mot_file(f, False) + [""] if (THU_MUC / f).exists() else []
    ra.append("## Công cụ dòng lệnh / mẫu (xem phần đầu file để biết cách chạy)")
    for f in CONG_CU + CONG_CU_NGOAI:
        p = THU_MUC / f
        if not p.exists():
            continue
        if f.endswith(".py"):
            mo_ta = dong_dau(ast.parse(p.read_text(encoding="utf-8")))
        else:
            mo_ta = p.read_text(encoding="utf-8-sig").splitlines()[0].lstrip("# ").split(" — ", 1)[-1]
        ten = f.replace("../../", "kenh-toan" + chr(92))
        ra.append(f"- {ten} — {mo_ta}")
    ra.append("")
    (THU_MUC / "MUC-LUC.md").write_text("\n".join(ra), encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"MUC-LUC.md: {len(ra)} dòng")


if __name__ == "__main__":
    main()
