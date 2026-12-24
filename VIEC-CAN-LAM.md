# Việc cần làm — kênh Toán
Đọc đầu mỗi session. Cuối session (hoặc khi thầy nói "chốt"): cập nhật các mục dưới.
Việc dở ghi vào 'Đang làm' đủ chi tiết để máy khác làm tiếp; xong thì chuyển xuống 'Đã xong'.
Bản cũ (trước khi làm lại từ đầu): VIEC-CAN-LAM-cu-2026-12-10.md — chỉ tra khi thầy bảo.

## Đang làm
- 2026-12-24 (máy này): THẦY GIAO "bài hình các đề" trong file TS10 TỔNG HỢP ÔN TẬP.docx (4 đề ôn thi vào 10), "chưa cần
  tiếng, cứ làm đi ko cần hỏi, xuất chất lượng cao luôn" → 6 video CÂM, TikTok dọc, ĐÃ XUẤT -qh (1080×1920, 60 fps) vào
  xuat\L9-B29-00k.mp4 (không lên git); nhap-ca-bai.mp4 (-ql) + anh-ghep.png lên git để thầy xem máy khác. CHỜ THẦY XEM.
  Thư mục Video\le\L9\B29-tu-giac-noi-tiep\ (SGK KNTT Bài 29), dùng chung ts10_chung.py (intro "Ôn thi vào lớp 10 —
  Đề n · Bài k" câu 00, cỡ chữ lời giải 34, hàm chân/giao/quạt). Mỗi bài: kich-ban.md (đề + hướng giải), loi-doc.txt
  (đủ câu để tạo giọng sau), code l9_b29_00k_tiktok.py; cấu trúc đề → a → b → c (thử làm → sơ đồ → giải).
  · 001 = Đề 1 Bài 7 (trực tâm, MN ⊥ KI: N trực tâm △KMI; c BC = R√3, S quạt = πR²/3) ~263 s
  · 002 = Đề 2 Bài 7 (OA = 2R; b △AHE ∽ △ADO c.g.c; c F trực tâm △BDI ⇒ IF ∥ AB, IF = 2R√3/5; 5 cảnh) ~329 s
  · 003 = Đề 3 Bài 6 (d ⊥ AD; b △SMB ∽ △SCN; c H trực tâm △SIP, OI ∥ HD ⇒ SI ⊥ OI) ~236 s
  · 004 = Đề 4 Bài 2 (AMHN; AM·AB = AH²; S quạt = 3π cm²) ~195 s
  · 005 = Đề 4 Bài 5 (KAOH; 5 điểm trên đường tròn đk OK ⇒ IA·IB = IH·IO; S△KAB = 3√3R²/4, OH = R√3 không cần) ~225 s
  · 006 = Đề 4 Bài 9 (nửa đường tròn; c giữ hình ∠ABE = 50° — hình 30° chật; ∠DEF = ∠DFE = 30°, chu vi R√(2+√3)) ~324 s
  Lời giải không dùng hệ thức lượng (đồng dạng); 4 điểm cùng thuộc đường tròn dùng tam giác vuông → đường tròn đường kính
  cạnh huyền (TS10 = cuối năm). CÒN: thầy xem; muốn có giọng → máy có .env tạo giọng theo loi-doc rồi dựng lại -qh.
- 2026-12-23 (máy này): THẦY GIAO 2 BÀI GIẢNG (thầy: "cứ làm đi ko cần hỏi") → kịch bản NHÁP + dựng câm -ql cả bài,
  CHỈ TikTok dọc (như các bài L9 gần đây), CHỜ THẦY DUYỆT kịch bản + nháp câm; CHƯA có giọng (máy này không có .env):
  · L9-B18-001 (Video\le\L9\B18-ham-so-y-ax2\, SGK KNTT Bài 18): đồ thị y = ax² — cách vẽ parabol, tìm tung độ, tìm
    hoành độ. Ví dụ y = ½x²: b) x = −4 → y = 8; c) y = 8 → x = ±4; lưu ý y < 0 vô nghiệm. 6 cảnh, câu 01–29, ~222 s.
    Hỏi thầy: thêm câu d "tung độ gấp đôi hoành độ" (½x² = 2x ⇒ x = 0; 4) không.
  · L9-B20-001 (Video\le\L9\B20-dinh-li-viete-va-ung-dung\, KNTT Bài 20): định lí Vi-ét + vì sao + 3 ứng dụng
    (tổng/tích x² − 5x + 3 = 0 ⇒ x₁² + x₂² = 19, bẫy Δ < 0; nhẩm nghiệm; tìm hai số tổng 7 tích 12). 5 cảnh, 01–27, ~249 s.
  Mỗi bài: kich-ban.md, am-thanh\loi-doc.txt, l9_b18_001_tiktok.py / l9_b20_001_tiktok.py, nhap-ca-bai.mp4 (câm), anh-ghep.png.
  CÒN: thầy duyệt → máy có .env: tao_giong_saydi.py → kiem_giong.py → dựng -ql có tiếng → duyệt nhịp → -qh.
  Sửa thư viện: l9_b16_001_tiktok.dong — bề rộng minipage theo cỡ chữ (trước đây co ≠ 28 tràn mép phải; bài cũ đều co 28, không đổi).
- 2026-12-22 (máy này): THẦY GIAO câu 4, 5, 6 đề KT cuối HK1 TP.HCM 2026–2027 (ảnh đề → de-goc.webp mỗi thư mục)
  → 3 nháp có tiếng XONG, đã gửi, CHỜ THẦY DUYỆT (chỉ TikTok):
  · Câu 6 → L9-B16-013 (nhap-ca-bai 187 s, 4 cảnh; ∠BCD = 90° góc nội tiếp chắn nửa đường tròn, ∠ABH = ∠BDC cùng phụ
    ∠CBD; câu c vẽ lại OA = 4R (CD = R/2), bỏ H, AC; AD = R√19 — chữ "19R²" thầy ghi trên đề là AD²).
  · Câu 4 → L9-B15-001 (129 s, 3 cảnh; bốn quạt ghép thành hình tròn; ≈ 74,1 m²).
  · Câu 5 → L9-B03-001 (95 s, 3 cảnh; hệ x, y như nháp thầy; thử lại bằng chấm tròn; 42 HS).
  Giọng: kiem_giong chỉ báo ⚠ do whisper viết số (15, 7,5, 42) — nghe không mất chữ.
  Thầy sửa (2026-12-22): câu 6c GIỮ hình cũ (không vẽ lại OA = 4R); thêm INTRO "Chữa đề cuối kì 1 — Sở GD&ĐT TP.HCM"
  (câu đọc 00, L9-B16-013\intro_de_hcm.py dùng chung 3 bài); câu 4b bỏ khung Phương pháp; câu 5 bỏ "Thử tự làm" (câu 04 xóa).
  → Câu 6 ĐÃ XUẤT xuat\L9-B16-013.mp4 (1080×1920, 60 fps, 196 s), đã gửi. Câu 4, 5: thầy DUYỆT nháp mới →
  ĐÃ XUẤT xuat\L9-B15-001.mp4 (140 s, 12 MB), xuat\L9-B03-001.mp4 (102 s, 9,6 MB), đã gửi.
  (xuat\*.mp4 không lên git: .gitignore *.mp4 — bản xuất chỉ ở máy này.) CẢ 3 XONG; chỉ TikTok (không youtube.txt/thumbnail).
- 2026-12-18 (máy này): THẦY GIAO L9-B16-012 LÀM TRƯỚC (ảnh đề Bài IV, chỉ bài hình) → nháp có tiếng XONG, đã gửi, CHỜ THẦY DUYỆT
  (nhap-ca-bai.mp4 262 s, anh-ghep-canh1…5.png; 5 cảnh, câu 3 tách 2 ý, sơ đồ đọc chậm; OM = 1,55R; nhãn E hở 0,041 < 0,05 —
  chỗ chật, không chạm nét). Lời giải không dùng hệ thức lượng / tứ giác nội tiếp: △AKH ∽ △MAO (g.g), △AKB ∽ △MNO (c.g.c),
  E = ON ∩ BK, góc ngoài △AKB + ∠EOK ⇒ ∠OEK = 90°.
  003–006: XONG lượt sửa giọng mất chữ (003-19, 003-26, 004-04, 005-11, 006-07, 006-30 viết lại câu ngắn / tránh "x bằng y"
  liền nhau mà giọng hay nuốt) → dựng lại cả 4 nhap-ca-bai + ảnh ghép 4 cảnh, đã gửi — CHỜ THẦY DUYỆT GOM.
- L9-B16-001 (Video\le\L9\B16-vi-tri-tuong-doi-duong-thang-va-duong-tron\L9-B16-001\, Bài 6: hai tiếp tuyến, AM = 3R√7/4;
  ngang + Short): lời giải đã kiểm bằng số; kich-ban.md chia 4 cảnh.
  Cảnh 1: (1) kịch bản thầy DUYỆT (2026-12-10; giữ mặc định: A phải O, sáng điểm/đường khi đọc câu a, mã B16).
  (2) code l9_b16_001.py Canh1 + loi-doc 01–06, dựng câm -ql 46,5 s → anh-ghep-canh1.png — thầy DUYỆT (2026-12-10).
  (3) audio canh1.mp3 (32,9 s; thầy lỡ lưu đè lên loi-doc.txt → đã đổi tên + ghi lại loi-doc) → tach_cau --canh 1 → cau_01–06
  (nghe lại đủ đầu/cuối từng câu) → dựng -ql có tiếng 38,0 s: nhap-canh1-co-tieng.mp4 — CHỜ THẦY DUYỆT NHỊP.
  2026-12-11: thầy cho thử bản DỌC trong khung TikTok (thu-vien\manim\khung_tiktok.py): l9_b16_001_tiktok.py, dùng chung
  cau_01–06; vẽ nét nào sáng nét đó rồi tắt; Cảnh 1 vẽ HẾT hình câu a, b, c (BD, CD, CE⊥BD, E, M, AM).
  Thầy thêm: đọc tới đoạn/điểm/tam giác nào thì cái đó sáng ĐÚNG LÚC đọc → tach_cau.py giờ ghi am-thanh\moc_tu.json
  (mốc từng chữ); cảnh dùng doc_t(sc, so, ("bê đê", hoạt cảnh, giây), …) + toi() (chuyển chỗ sáng). Đã kiểm khung hình: khớp.
  Thầy thêm (2026-12-11): đẳng thức hai vế hai màu (AC·CD vàng, CE·AO đỏ — cả cạnh trên hình lẫn chữ trong đề);
  tiếp tuyến → nối bán kính OB, OC + ký hiệu vuông góc tại tiếp điểm. toi() nhận (vật, "vang").
  → nhap-tiktok-canh1.mp4 (35,9 s).
  **Cảnh 1 (bản TikTok l9_b16_001_tiktok.py): ĐÃ CHỐT (2026-12-11).** Thầy dặn lúc -qh: nhãn M né mọi cạnh → đã đổi
  sang hinh_phang.huong_nhan_trong (tự chọn hướng/xa nhãn xa các nét nhất).
  Chưa rõ: bản dọc TikTok thay hay đi kèm bản ngang (l9_b16_001.py, Cảnh 1 bản ngang chưa áp các góp ý trên).
  Cảnh 2 (câu a): (1) kịch bản lần 2 thầy DUYỆT (2026-12-11): trung tuyến ứng cạnh huyền (giữa HK1), I trung điểm OA;
  ẩn hẳn phần hình câu b, c (mở lại khi làm b, c); hình vẽ OA = 2,6R (KHÔNG đúng 2R: I sẽ rơi lên (O), trường hợp đặc biệt)
  → Cảnh 1 cũng đổi theo (A xa hơn) khi -qh; màu △OBA vàng / △OCA ngọc, AB = AC vàng / OB = OC đỏ.
  Bố cục theo mẫu tgnt (mau\tgnt-3.mp4, to9-tgnt.mp4): hình TRÊN CÙNG → đề mục "a) …" gạch chân → khung Phương pháp
  (viền ngọc) → lời giải, tự lật trang (class Trang). loi-doc 07–22 đã thêm.
  Thầy sửa thêm (2026-12-11): nhắc tam giác → tô KÍN (HinhSang to=0.42) suốt lúc xét; ý 2 (OA ⊥ BC) chứng minh bằng
  ĐƯỜNG TRUNG TRỰC (A, O cùng thuộc trung trực BC), xóa đường tròn (I)/BI/CI/I của ý 1, khung Phương pháp trước.
  Ý 2 rút gọn (thầy): OB = OC, AB = AC ⇒ trung trực ⇒ vuông góc. loi-doc Cảnh 2 = câu 07–23.
  (2) code Canh2 + dựng câm -ql 94 s → anh-ghep-tiktok-canh2.png.
  (3) audio canh2.mp3 (giọng Vbee, có câu quảng cáo "Nội dung audio được sản xuất bởi Vbee.vn" ở 61–64 s → tach_cau.py
  nay TỰ BỎ quảng cáo, hàm bo_quang_cao) → cau_07–23 + moc_tu.json → nhap-tiktok-canh2.mp4 (-ql có tiếng, 78,7 s)
  Thầy (2026-12-11): BẮT ĐẦU GIẢI thì tên kênh xuống góc dưới trái (khung_tiktok.ten_xuong_day), hình lên sát thanh
  trên, lời giải dùng vung_giai() (đáy −4,12 thay −3,32). Áp cho Cảnh 2 trở đi (Cảnh 3, 4 cũng vậy).
  Cảnh 2: ĐÃ CHỐT (2026-12-11). Cảnh 3 (câu b): kịch bản NHÁP câu 24–38 trong kich-ban.md (△BCD vuông: góc nội tiếp chắn nửa đường tròn — thầy chọn; OA ∥ CD;
  △ACO ∽ △CED g.g) — thầy bảo code luôn; bước tam giác cân tách 3 dòng (Xét △OCD có OC = OD = R ⇒ cân ⇒ góc = góc)
  → loi-doc Cảnh 3 = câu 24–40; Canh3 code + dựng câm -ql 91 s
  → anh-ghep-tiktok-canh3.png, nhap-tiktok-canh3.mp4 — thầy DUYỆT ảnh ghép (2026-12-11). Audio canh3.mp3 → cau_24–40 (quảng cáo Vbee kiểu mới "Nền tảng chuyển đổi
  văn bản thành giọng nói Vbee.vn" ở 60–63 s đã bỏ; bo_quang_cao nay bắt mọi câu kết thúc "Vbee") → nhap-tiktok-canh3.mp4
  (-ql có tiếng, 77,3 s). Thầy sửa: bước đồng dạng KHÔNG tô hai tam giác, chỉ tô cặp góc (góc vuông ngọc, ∠AOC = ∠CDE
  vàng, chữ cùng màu); câu 39 hai dòng: "⇒ AC/CE = CO/ED = AO/CD (tỉ số đồng dạng)" → xuống dòng "⇒ AC/CE = AO/CD" (tỉ lệ cần
  tìm) → câu 40 tích (lời đọc giữ nguyên, không ghi âm lại). Ký hiệu góc vuông thu nhỏ 0,2 → 0,14 (A_VUONG, áp cả
  hình Cảnh 1, 2 khi -qh). Ký hiệu góc bằng nhau (cung + quạt sáng) 0,42 → 0,28 (R_GOC_B), cung trắng giữ trên hình
  trùng khít cung sáng. Đề xuất chưa làm: góc sáng to/đặc hơn + làm mờ phần hình không liên quan.
  Cảnh 3: thầy MỞ LẠI (2026-12-11): ∠AOC = ∠CDE bằng góc nội tiếp + góc ở tâm (cùng = ½∠BOC) (+ nêu lý do OA phân giác trước) thay 8 câu cũ → loi-doc
  Cảnh 3 = 24–36; audio 24–26, 31–36 giữ (đã đổi tên file); audio canh3b.mp3 → cau_27–30 (đủ chữ) → nhap-tiktok-canh3.mp4 (-ql có tiếng, 64,8 s). Cảnh 3: ĐÃ CHỐT (2026-12-14). Cảnh 4 (câu c): kịch bản NHÁP câu 37–54 trong kich-ban.md (Pythagore + hệ thức lượng → kẻ MK ⊥ AB, BEMK hình
  chữ nhật → AM = 3√7R/4) — thầy DUYỆT (2026-12-14); loi-doc 37–54 đã thêm; Canh4 code: A trượt về OA = 2R + hình phóng to
  (hinh(dich, k, r), diem_hinh), K/MK/BEMK; dựng câm -ql 108 s → anh-ghep-tiktok-canh4.png, nhap-tiktok-canh4.mp4
  — CHỜ THẦY DUYỆT ảnh ghép, rồi audio câu 37–54 (canh4.mp3).
  Quy tắc MỚI cho MỌI câu c (thầy 2026-12-14): vẽ hình trước → SƠ ĐỒ TƯ DUY (phân tích ngược, mũi tên hướng lên) → giải.
  Cảnh 4: (1) kịch bản lần 2 thầy DUYỆT (2026-12-14): 37–38 vẽ hình (M, AM, MK ⊥ AB), 39–45 sơ đồ 9 tầng — mỗi nút ghi
  CÔNG THỨC + dòng LÝ DO nhỏ (thầy: "ghi rõ hơn"), 46–61 giải như bản cũ; loi-doc 37–61 đã thay.
  Audio: API SaydiVoice TỪNG CÂU (tao_giong_saydi.py, HN - Minh Quân) → cau_37–61 ĐỦ, kiem_giong.py: không câu nào đọc sót
  (~20,3 ký tự/s), moc_tu.json đã có 37–61. (canh4a/b.mp3 = bản web cả đoạn, Saydi đọc sót ở câu 39, 40, 44, 47, 48 → bỏ.)
  Code Canh4 MỚI (2026-12-14, PC "No folder": Manim 0.22.1 cài cho py -3.11): vẽ hình 37–38 → sơ đồ 9 tầng (so_do/nut/mui,
  hình nhỏ hs R 1,2 khi dựng sơ đồ, Transform bản sao) → giải 46–61. Dòng lý do rút gọn cho vừa bề ngang (K ∈ AB, E ∈ BD…).
  Thầy sửa (2026-12-14): CHƯA kẻ MK lúc đầu → 39 "Thử làm trước khi xem sơ đồ nhé." (nghỉ 4 s) → 40–41 HƯỚNG Ý TƯỞNG
  (khung "Hướng làm" lớn dần; MK kẻ ở 41) → sơ đồ 42–48 đọc chậm 0.85 → giải 49–64 (câu 39–61 cũ đánh số lại +3).
  **Cảnh 4: ĐÃ CHỐT (2026-12-15).** -qh cả 4 cảnh + ghép: xuat\L9-B16-001.mp4 (1080×1920, 60 fps, 5:47, 41,8 MB).
  ĐÃ XONG 2026-12-15: youtube.txt (7 chương, mốc tự đo — render.ps1 -chuong báo 00:00 với khổ dọc, cần sửa moc_chuong.py),
  thumbnail ngang + dọc (thumbnail_l9_b16_001.py → xuat\thumbnail-L9-B16-001[-short].png).
  SHORT (TẠM DỪNG theo lời thầy 2026-12-15): kịch bản short\kich-ban-short.md thầy DUYỆT (khung TikTok, gợi ý tới MK ⊥ AB);
  giọng API short\am-thanh\cau_01–08 + moc_tu.json ĐÃ CÓ, kiểm đủ chữ. CÒN: viết short\short_l9_b16_001.py (import
  l9_b16_001_tiktok: hinh(dich, k=2, r≈1,45), doc_t, toi, dong; đặt LoiDoc.thu_muc = short\am-thanh, thoi_luong_tam = {}
  TRƯỚC mọi doc_t) → dựng -ql → thầy duyệt → -qh → xuat\L9-B16-001-short.mp4 + short\youtube.txt.
  CÒN: dòng trong video\le\MUC-LUC-LE.md (file không có trong repo), NHAT-KY. Giọng Cảnh 1–3 = audio cũ (Vbee), Cảnh 4 =
  Saydi Minh Quân — thầy nghe liền xem có cần tạo lại 01–36 bằng API cho đồng giọng không.
  kiem_render.py: Path(a.file).absolute() thay resolve() (chạy qua junction ngắn khi đường dẫn ≥ 260 ký tự).
  toi() nay đổi màu được (vd AC vàng → ngọc); hinh() thêm OD, ED, góc/tam giác câu b, cung_goc.
  Ứng viên đưa vào thư viện: doc_t, toi, moc_cau (đang ở trong l9_b16_001_tiktok.py).
  tach_cau.py sửa 2026-12-10: bỏ initial_prompt (whisper bịa chữ đầu file), chia từ chưa khớp theo khoảng lặng dài nhất.
  Giọng: thầy gửi audio → tach_cau.py.

- L9-B16-002 (Video\le\L9\B16-…\L9-B16-002\, Câu 6: OA = 3R, AD cắt (O) tại E; dọc TikTok như 001): kịch bản thầy DUYỆT
  (2026-12-15; câu b dùng GÓC NỘI TIẾP chắn nửa đường tròn + hệ thức lượng; câu c sơ đồ 2 nhánh chu vi | diện tích,
  tứ giác "EBCD" = tứ giác lồi B, E, C, D). Giọng API cau_01–58 (sơ đồ 38–44 tốc độ 0.85), kiểm đủ chữ, moc_tu.json có.
  Code l9_b16_002_tiktok.py (import hàm chung từ L9-B16-001; Canh1–4) → nháp -ql cả bài 5:25: nhap-ca-bai.mp4,
  anh-ghep-canh2.png, anh-ghep-canh4.png — CHỜ THẦY DUYỆT. Sau đó: -qh → xuat\L9-B16-002.mp4, youtube.txt, thumbnail.
  2026-12-16 (máy PC, thầy duyệt sửa câu c): S△CED tính bằng HAI ĐƯỜNG CAO EF, AK ⊥ CD + Ta-lét trong △DAK
  (EF = ⅓AK, AK = CH vì HCKA hình chữ nhật) → lời đọc 37, 43 sửa, 55–58 cũ thành 55–60 mới; sơ đồ nút S2/S3 + mũi tên
  P2→S2, P3→S3; thầy chọn kẻ NGAY TRÊN HÌNH BAN ĐẦU (không phóng to): lúc tính (55–59) nét không dùng mờ đi, 60 hiện lại.
  Dựng câm -ql Cảnh 4 (190 s, câu mới chưa có tiếng) → nhap-canh4.mp4, anh-ghep-canh4.png — CHỜ THẦY DUYỆT.
  2026-12-16 (thầy): HS CHƯA HỌC HỆ THỨC LƯỢNG → thay bằng tam giác đồng dạng: △AEB ∽ △ABD (câu b 27–28, dùng lại
  cho BE câu 53), △OHB ∽ △OBA (OH, BH câu 46–47); sơ đồ ghi lý do đồng dạng (40, 42); câu 23 phương pháp "đồng dạng".
  Lật trang chủ động ở 27 (giữ BE ⊥ AD, AB ⊥ BD) và 48 (giữ OH, BH). Nháp câm mới: nhap-canh3.mp4, nhap-canh4.mp4 + ảnh ghép.
  2026-12-16 (máy No folder): ĐÃ tạo giọng 16 câu đó (40, 42, 43 tốc độ 0.85) + kiem_giong (đủ chữ, moc_tu.json cập nhật)
  → dựng -ql có tiếng: nhap-canh3.mp4 (52 s), nhap-canh4.mp4 (184 s) + ảnh ghép — CHỜ THẦY DUYỆT NHỊP Cảnh 3, 4.
  Thầy sửa (2026-12-16): đồng dạng câu 27, 46 mỗi yếu tố một dòng; sơ đồ câu c tách 2 TRANG (chu vi 38–40, diện tích
  41–44, chữ cỡ 30); nhãn H đặt cố định góc trên-phải. Dựng lại -ql → nhap-canh3.mp4, nhap-canh4.mp4 — CHỜ DUYỆT.
  Thầy (2026-12-16) "điểm không bị đè lên các đoạn": thư viện hinh_phang.dat_nhan_toi_uu + kiem_nhan (né đủ nét, chấm, nhãn;
  nhãn phải rõ của điểm mình); hinh(..., nhan_cho="a"|"b"|"c") bộ nét theo giai đoạn; ô vuông H chuyển sang góc OHB;
  kiem_nhan_002.py: 0 lỗi cả 5 biến thể hình. Dựng lại -ql 4 cảnh (nhap-canh1–4.mp4, anh-ghep-canh1–4.png) — thầy DUYỆT.
  **2026-12-17: -qh cả 4 cảnh + ghép → xuat\L9-B16-002.mp4 (1080×1920, 60 fps, 5:40, 41 MB) — bản TikTok XONG.**
  YouTube để sau (thầy: "yt từ từ"): CÒN youtube.txt; thumbnail_l9_b16_002.py đã viết (dọc ổn; ngang tiêu đề đè hình
  → dời hình sang phải / chữ nhỏ lại) — ảnh chưa chép vào xuat\.

- 4 BÀI MỚI (thầy gửi 2026-12-17, ảnh de-goc.png trong từng thư mục L9-B16-003…006): thầy bảo Claude TỰ LÀM lần lượt,
  xong bài nào dựng nháp có tiếng + gửi video, thầy DUYỆT GOM sau; được dùng tới 80% hạn mức TUẦN rồi dừng.
  2026-12-17 (máy "No folder"): CẢ 4 BÀI ĐÃ CÓ NHÁP -ql CÓ TIẾNG (nhap-ca-bai.mp4 + anh-ghep-canh1–4.png), đã gửi thầy,
  CHỜ THẦY DUYỆT GOM → sửa theo góp ý → -qh. THẦY 2026-12-17: KHÔNG làm bản YouTube (không youtube.txt, không
  thumbnail ngang) — CHỈ TikTok.
  - 003 (4:57): câu b ý 2 đã đổi theo thầy: cộng góc (∠IOD = ∠IDO = ∠ODB; ∠ODB + ∠DOB = 90°), bỏ đường trung bình;
    sơ đồ diện tích tách 2 trang. Còn hỏi thầy: câu c dùng tan (tỉ số lượng giác).
  - 004 (4:49), 005 (4:18), 006 (3:50): kiem_nhan 0 lỗi. 006 câu b ý 2 dùng Ta-lét hai lần (△BAD, △MAD) với số liệu
    câu a, không cần điểm E. 004 câu c cũng dùng tan.
  - Lỗi đã gặp: MathTex mặc định KHÔNG có gói vietnam → chữ Việt trong \text{} lỗi LaTeX; file video thêm
    `MathTex.set_default(tex_template=tex_template)` (có thể đưa vào manim_ultils — chờ thầy chọn).
  Máy D: .env đã có SAYDI_API_KEY (thầy dán 2026-12-17).

- 5 BÀI MỚI 007–011 (thầy gửi 3 ảnh 2026-12-17: "mỗi câu 1 bài, đốt hết hạn mức hàng tuần"; de-goc.png trong từng thư mục).
  2026-12-17 (máy D): CẢ 5 BÀI ĐÃ CÓ NHÁP -ql CÓ TIẾNG (nhap-ca-bai.mp4 + anh-ghep.png, giọng Saydi từng câu, kiem_nhan
  0 lỗi), CHỈ TikTok — CHỜ THẦY DUYỆT GOM → sửa → -qh.
  - 007 (4:54): MA = R√3, diện tích AC–CI–IB–cung BA = (π + √3)R²/3; CI bằng Pi-ta-go (△MNI, ACIN hình chữ nhật).
    File 007 chứa hàm dùng chung cho 008–011 (giao, chan, giao_tron, khoi_de, dau_cau, nut, so_do_chuoi…).
  - 008 (4:32): ĐỀ GỐC IN SAI (trộn M/S) — Claude sửa theo nghĩa, ghi rõ trong kich-ban.md → THẦY KIỂM LẠI ĐỀ.
    c) N trực tâm △SOQ (△AOS = △OCK g.c.g ⇒ AOKS hình chữ nhật); d) SO = 3R ⇒ SA = 2√2R, S(SACB) = 20√2R²/9.
  - 009 (4:37): OS = 2R, viên phân = (4π − 3√3)R²/12. 010 (4:03): S(AEFK) = 5√3R²/3. 011 (3:49): CE = R√2, cung πR/2, quạt πR²/4.
  - Câu nghe lại (whisper ⚠ nhưng tốc độ bình thường, giữ): 009 câu 22, 25, 33, 36; 010 câu 10, 18; 011 câu 8.
  - SỬA THƯ VIỆN (l9_b16_001_tiktok.Trang): lat(giu=…) + them() CÙNG một nhịp trước đây để hở trang (dòng mới đặt dưới
    vị trí CŨ của dòng ghim) → nay theo vị trí đích (_y). Đã dựng lại 005 (bản nháp cũ bị hở ở câu a) và 007.
  - SỬA THƯ VIỆN (hinh_phang.sang/tat): tắt + bật cùng một điểm trong MỘT nhịp (đổi từ hình này sang hình khác chung
    đỉnh) làm chấm TO DẦN (005 cuối câu c: chấm C to bằng hạt đậu) → nay đặt cỡ tuyệt đối theo bề rộng gốc.
    005 đã dựng lại cả bài (nhap-ca-bai.mp4 + anh-ghep.png thay 4 ảnh anh-ghep-canh*). 003, 004, 006 chưa soát lỗi này.
  - Sơ đồ câu c nhiều tầng: tách 2 trang (chữ nút to hơn) ở 008–011.
  - Hai lệnh render.ps1 chạy SONG SONG trên một máy → lỗi khóa file Tex cache (WinError 32): chạy lần lượt.

## Việc tiếp theo
(trống)

## Công cụ máy
Phiên bản từng máy: xem ghi-chu\may.md.

## Đã xong gần đây
(trống)
