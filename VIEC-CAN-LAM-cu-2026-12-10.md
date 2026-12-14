# Việc cần làm — kênh Toán (dùng chung PC và laptop)
Đọc đầu mỗi session. Cuối session (hoặc khi thầy nói "chốt"): cập nhật các mục dưới.

## Đang làm
- L9-C04-001 (video\le\L9\C04-he-thuc-luong\L9-C04-001\, lý thuyết 3 hệ thức, ngang + Short): kịch bản Cảnh 1 thầy duyệt
  lần 2 (2026-12-10); Cảnh 1 thầy duyệt ảnh ghép lượt 2 (ít màu: quầng đỏ, chiếu vàng; thẻ chữ xoay theo cạnh), đã tạo
  giọng 01–20 (114 s), dựng lại -ql có tiếng (147 s) → CHỜ THẦY DUYỆT NHỊP clip. Còn: kịch bản + code Cảnh 2–5, Short,
  thumbnail, youtube.txt. (tao_giong.py nay nhận cả doc_b(...) khi tìm câu của cảnh.)
Đợt 2026-12-08 (làm theo thứ tự, báo lại sau từng nhóm):
- [x] A1–A4 (xong 2026-12-08, ảnh ghép video\thu\THU-3D-001\anh-ghep-duyet.png; chờ thầy duyệt, chưa dựng lại -qh) Clip thử THU-3D-001 (video\thu\THU-3D-001\): giữ đổi x ↔ y theo hình SGK; giữ dòng thời gian mới (góc dọc BC
      đúng 5,5 s, đứng 1,5 s); dựng lại theo vùng an toàn CHUNG của kênh (x từ −3,0 đến 2,5), chạy lại kiểm 25 góc;
      nhãn O ở góc dọc BC bỏ qua. Gửi ảnh ghép duyệt rồi dừng.
- [x] B5 (xong: mục "Hình không gian (3D)") CLAUDE.md: khối bàn giao 3D chỉ mô tả vị trí đỉnh theo hình SGK; code tự đặt tọa độ, tự tính điểm phụ (H, I…),
      không nhập tay; kiểm chiều đặt tên đỉnh khớp hình SGK.
- [x] B6 (xong: dòng Vùng an toàn) CLAUDE.md: khối bàn giao không quy định vùng an toàn; luôn lấy theo CLAUDE.md.
- [x] B7 (xong: đã có đủ, chỉ thêm "khung lúc cảnh đứng yên" vào dòng ảnh ghép; bai-hoc đủ 3 mục) Kiểm các quy tắc từ L11-B07-001 đã có trong CLAUDE.md (sua-bai 3 đoạn; lời giải đủ 4 ý; biến đổi lặp có hoạt cảnh,
      phóng to + đếm; bước thay số không mở cảnh; nhãn trên cạnh / diện tích trong hình, công thức SGK trước, \dfrac;
      Đề có hình từ câu 1; loi-doc viết theo cách đọc; ảnh ghép lấy khung đứng yên), thiếu thì bổ sung.
      Kiểm bai-hoc.md có mục zoom chỉnh nét, tách nền/viền, ImageMobject.
- [x] C8 (xong: thu-vien\manim\hinh_3d.py + vung_an_toan_3d; tao_muc_luc.py thêm file; THU-3D-001 dùng thư viện) Thư viện: tạo ghim_roi_viet, chieu_diem, kiem_khi_xoay trong file 3D riêng (thu-vien\manim\), sinh lại MUC-LUC.md.
- [x] D10 (xong: youtube.txt; quy tắc youtube.txt ghi vào CLAUDE.md mục Chung; MUC-LUC-LE đã "xong, chờ đăng") L11-B07-001: sinh youtube.txt (tiêu đề "Toán 11 – Bài 7: Cấp số nhân | Bài toán tấm gỗ sơn xanh #shorts";
      mô tả: bài, dạng, mức, mấu chốt 1–2 câu, mời làm bài tương tự, hashtag). Từ nay mỗi video xong đều sinh youtube.txt.
      MUC-LUC-LE.md: "xong, chờ đăng".
- [x] 2026-12-08 Thông số hình 3D (đo từ video mẫu kenh-toan\mau\20261208-0017-47.0600486.mp4) → hằng + hàm trong hinh_3d.py
      (cham, nhan_dinh, co_gian_theo_sau, quang_sang, san_luoi); THU-3D-001 áp dụng, khung SGK -qh: video\thu\THU-3D-001\khung-sgk-qh.png.
      Thầy chọn "theo mẫu": chấm đỉnh cam MAU_CHAM + quầng nhẹ ở mọi chấm, nhãn Courier New đậm có viền nền,
      cảnh 3D nền trơn, BỎ CẢ sàn lưới (thầy: rối với mặt đáy; đã xóa san_luoi); chấm/quầng/nhãn luôn đè lên đường (z_index). Ảnh ghép: video\thu\THU-3D-001\anh-ghep-duyet.png.
- [x] 2026-12-08 Video 3D chuyển sang dạng NGANG mặc định (CLAUDE.md). Thử THU-3D-002 (video\thu\THU-3D-002\):
      16:9, 24,3 s, đề trên cùng, lời giải trái 5 dòng sáng hình tương ứng, hình phải, xoay nhìn dọc BC; -qh 45 s.
      hinh_3d thêm ghim_truoc, kiem_khi_xoay(vung=), co_gian_theo_sau(tam=). Chờ thầy xem xuat\THU-3D-002.mp4.
      Theo video mẫu 2: nhãn nhỏ lại 0,30 → 0,24, sát chấm hơn, điểm đáy nhãn dưới chấm (huong_nhan); thêm mặt đáy mờ
      (mat_day_mo, không kẻ ô). Đã dựng lại -qh (39 s).
      Lượt sau (thầy): mặt đáy kẻ lưới ô đều LUÔN hiện (luoi_day thay mat_day_mo, không fade khi xoay); nhãn bỏ đậm;
      nét và chấm giảm ~30% (NET_CANH 3 → 2,1, R_DINH 0,065 → 0,045…).
      Lượt 3: lưới mờ hơn (LUOI_OPA 0,22 → 0,14); cạnh thấy đè đường trong (Z_CANH, sửa OI đè SC ở giây 8).
      Lượt 4 (video mẫu 3): mọi thứ trắng, nhắc đường → đỏ hồng, nhắc mặt → cyan (hinh_3d.doi_mau, mat_noi);
      chữ đứng, toàn trắng. Đã dựng -qh, chờ thầy xem.
      Đã cài faster-whisper (PC, py -3.11, mô hình medium) → bản chữ mau\20261208-0105-07-loi-thoai.txt; cách giảng ghi CLAUDE.md mục 3D.
      Xem mẫu 4 (mau\mau_4.mp4, bản chữ mau\mau_4-loi-thoai.txt): cách nhấn mạnh hình + lời gom vào ghi-chu\giang-3d.md.
      Tổng kết phần 3D (thầy duyệt 2026-12-08) — hàm và hằng mới:
        hinh_3d.py — vẽ: cham, nhan_dinh, huong_nhan, luoi_day (thay mat_day_mo đã xóa), quang_sang, co_gian_theo_sau;
        tính/kiểm: chieu_diem, vung_an_toan_3d, kiem_khi_xoay; ghim chữ: ghim_truoc, ghim_roi_viet;
        nhấn mạnh: doi_mau (đổi màu đường), mat_noi (tô mặt); hằng Z_CANH, Z_CHAM, Z_NHAN, Z_QUANG, MAU_DUONG_NOI,
        MAU_MAT_NOI, LUOI_*, NET_*, R_*. Thư viện khác: phong_cach_navy.kiem_le, bo_cuc_doc.watermark(ben=).
      Chưa có (mẫu 4 dùng): cung góc 3D, biểu tượng tay chỉ 👉 → xem C9 ở "Việc tiếp theo" (vòng đếm ngược: ĐÃ có, hinh_3d.dem_nguoc).
- [x] 2026-12-08 Bỏ D11 (L11-B04-001 chỉ là video thử).
- [x] 2026-12-08 Watermark "Trần Quang Hùng" đậm hơn: fill_opacity 0,04 → 0,08 (bo_cuc_doc.watermark, dùng chung mọi video).
- [x] 2026-12-08 Vùng an toàn ngang thu còn x ∈ [−3,0 ; 2,5] (TAM_X −0,25, RONG_AN_TOAN 5,5; Shorts cắt 2 bên trên máy màn dài);
      thêm phong_cach_navy.kiem_le; L11-B07-001 đã chỉnh bố cục trong code nhưng KHÔNG dựng lại (thầy: áp từ video sau).
- [ ] Video lẻ L11-B13-001 (3D ngang, B13 Hai mặt phẳng song song, vách ngăn chóp cụt, S = 93 m²): XONG 08/12/2026,
      xuat\L11-B13-001.mp4 (1920×1080, 60 fps, 5:48) + youtube.txt (có mốc chương), MUC-LUC-LE "xong, chờ đăng".
      Giọng: 41 câu, 4.051 ký tự, tool báo dùng 756 credit (số trễ, còn 29.868). Ảnh ghép cuối: anh-ghep-cuoi.png.
      Đã ghi tổng kết (08/12): quy tắc thầy chốt → kenh-toan\CLAUDE.md (video lẻ + mục 3D); quy tắc `\` kể cả python -c
      → CLAUDE.md gốc; lỗi kỹ thuật → ghi-chu\bai-hoc.md "L11-B13-001"; tốc độ/credit → ghi-chu\giong.md.
      Thư viện: hinh_3d thêm giao, dien_tich(k=), chieu, xoay_doi, nhan_so, nhan_man, Chop.don_nhan(z_cho=);
      bo_cuc_ngang thêm khoi_de, hoi_dem, KY_TU_MOI_GIAY 14,3; MUC-LUC.md sinh lại. ChopCut, CanhCo, trải mặt (mat_2d)
      để cục bộ trong l11_b13_001.py — gặp bài chóp cụt/trải mặt thứ 2 thì tổng quát hóa vào hinh_3d.
      Chờ thầy xem + đăng → ghi link vào MUC-LUC-LE.md.
- [ ] Video lẻ L11-B24-001 (3D ngang, hình chiếu của điểm lên mặt phẳng, video 1 của chuỗi): XONG 08/12/2026,
      xuat\L11-B24-001.mp4 (1920×1080, 60 fps, 5:54) + youtube.txt (có mốc chương), dòng MUC-LUC-LE.md "xong, chờ đăng".
      Giọng: 45 câu, 4.638 ký tự ≈ 4.638 credit (câu 13 tạo thử trước, không tạo lại). Chờ thầy đăng → ghi link vào MUC-LUC-LE.md.
      Việc kèm "bỏ ⚠️ bộ sách / xóa việc treo xác nhận bộ sách": không thấy trong CLAUDE.md lẫn file này → không sửa gì.
- [ ] Video lẻ L11-B24-002 (3D ngang, dạng 2: điểm thuộc đáy → mặt đứng, video 2 của chuỗi): XONG 08/12/2026,
      xuat\L11-B24-002.mp4 (1920×1080, 60 fps, 7:26) + youtube.txt (có mốc chương), MUC-LUC-LE "xong, chờ đăng".
      Giọng: 50 câu, 4.670 ký tự, tool báo dùng 1.773 credit (số trễ, còn 30.718). Ảnh ghép cuối: anh-ghep-cuoi.png.
      Chờ thầy xem + đăng → ghi link vào MUC-LUC-LE.md.
      Thư viện (việc "video 3D thứ hai" ở C9): mới bo_cuc_ngang.py (cau_hinh_ngang, chu, trang, de_muc, vien_thuoc, buoc,
      cot, khung_kq, dat_de, mo_canh_3d, xoa_het, xoay_qua_lai); hinh_3d.py thêm Chop (+ nhin_tu_tren / ve_nghieng:
      nhìn từ trên xuống, don_nhan: tự dò hướng nhãn), ghim_huong, MAT_CHOP, CANH_CHOP, PHI_TREN. l11_b24_001.py giữ bản
      cục bộ cũ (không sửa). Còn trong code 002, có thể đưa vào thư viện: TheBuoc (viên "Bước k"), cau_hoi + hoi_dem.
- [ ] Video lẻ L11-B24-003 (3D ngang, dạng 3: chân đường cao → mặt bên, video 3 của chuỗi): bản CŨ xong 08/12/2026 (đang LÀM LẠI, xem dưới),
      xuat\L11-B24-003.mp4 (1920×1080, 60 fps, 8:40) + youtube.txt (có mốc chương), MUC-LUC-LE "xong, chờ đăng".
      Giọng: 62 câu, 5.292 ký tự, 399 s, tool báo dùng 665 credit (số trễ, còn 28.339). Ảnh ghép: anh-ghep-duyet.png, anh-ghep-cuoi.png.
      Chờ thầy xem + đăng → ghi link vào MUC-LUC-LE.md.
      LÀM LẠI theo quy trình CHỐT TỪNG CẢNH (thầy chưa ưng bản 8:40, 2026-12-08): kịch bản từng cảnh ở kich-ban-canh.md.
        Cảnh 1 (tiêu đề + A, câu 01–10, 12, 13; bỏ 11, 14 + giấy note; hình α tổng quát theo hình thầy vẽ):
        (1) kịch bản: thầy DUYỆT. (2) code xong (Canh0 cũ gộp vào Canh1; class HinhAlpha cục bộ), dựng câm -ql:
        anh-ghep-canh1.png — thầy DUYỆT. (3) tao_giong --canh 1: 9 câu (02–09, 12), 853 ký tự (mp3 cũ đổi tên
        cau_NN-cu.mp3, gồm cả 11, 14 đã bỏ); dựng lại -ql -canh 1 có tiếng, 107,8 s.
        Cảnh 1: ĐÃ CHỐT (2026-12-08). Không sửa trừ khi thầy mở lại.
        Cảnh 2 (VD1, câu 15–43): (1) kịch bản thầy DUYỆT (lần 3). (2) code xong (note_cach thay note_meo; cây lý do
        "(cách dựng)"; ẩn cây khi trình bày), dựng câm -ql 211,9 s: anh-ghep-canh2.png + anh-note-canh2.png (note -qh)
        — thầy DUYỆT (J đọc "di", O đọc "o"). (3) tao_giong --canh 2: 12 câu, 1283 ký tự; thầy sửa: bỏ giấy note, câu 26–27 nói "chứng minh đảo ngược"
        (tìm mặt chứa OH, vuông góc BC; mp3 cũ → -cu2); câu 28 tách: 28 hỏi "hai đường nào?" + đếm 5 s, 29 (mới) trả lời SO, OI;
        câu hỏi 24, 28: chữ hỏi hiện lúc đọc, nghi=0.3 → vòng đếm vào ngay; dựng lại -ql có tiếng 209,6 s
        (C:\video-tam\manim\videos\l11_b24_003\270p15\Canh2.mp4).
        Cảnh 2: ĐÃ CHỐT (2026-12-08). Không sửa trừ khi thầy mở lại. (note_cach còn trong code nhưng không dùng.)
        Cảnh 3 (VD2, câu 44–59), Cảnh 4 (ghi nhớ, 60–63): (1) kịch bản NHÁP trong kich-ban-canh.md (sửa giống Cảnh 2:
        đề giữ, ẩn cây khi trình bày, bỏ ✓, đếm 5 s, viên bước; câu b kẻ AI ⊥ BC; câu 62 bỏ "song song", thêm 63
        chứng minh đảo ngược) — thầy DUYỆT (câu b kẻ AI cách dựng; thêm 63). loi-doc 50, 51, 56, 62, 63 đã sửa
        (mp3 cũ → -cu). Cảnh 3: (2) code xong, dựng câm -ql 135,7 s: anh-ghep-canh3.png — thầy DUYỆT.
        (3) tao_giong --canh 3 (50, 51, 56); dựng lại -ql có tiếng 139,0 s — CHỜ THẦY DUYỆT NHỊP.
        Sửa loi_doc.doc(): clip nháp -ql mất tiếng câu ngay sau hoạt cảnh lấy từ cache (skip_animations còn True →
        add_sound bị bỏ). Đã dựng lại Canh2, Canh3: chỉ còn lặng ở 2 chỗ đếm ngược mỗi cảnh. (-qh không cache nên không dính.) Cảnh 4 code sau khi chốt Cảnh 3.
      2026-12-09 (laptop): dựng lại Canh1–3 có tiếng; THẦY MỞ LẠI CẢNH 1 (chi tiết kich-ban-canh.md mục Cảnh 1): thẻ tiêu đề
        mới, câu hỏi HoiKhung (? xoay, khung, 5 s), chữ hien(); lời mới 01, 09, 13 (mp3 cũ đổi tên -cu/-cu2).
        Lượt 2 (tiêu đề "Hình chiếu của điểm lên mặt phẳng", chữ phải to theo mẫu, S → SO → O, Bước 1 chỉ ý chính) đã dựng;
        tao_giong --canh 1: câu 01, 09, 13 (464 ký tự); dựng -ql có tiếng 111,5 s, đủ tiếng 12 câu (thầy: tiếng ổn).
        Lượt 3: sửa SO hiện sớm giây 13 (doi_mau trong Succession → đổi màu qua ValueTracker); bỏ Wiggle viên dạng 3;
        hai dòng bước → viên teal đậm #0F6B60 chữ TRẮNG đậm "Đường thứ nhất" OI ⊥ AB / "Đường thứ hai" OH ⊥ SI — CHỜ THẦY DUYỆT.
        Lượt 4: cỡ chữ trình bày CO_TB = 38 (đo ảnh mẫu: chữ hoa cao ≈ 0,30 đơn vị), cột RONG_TB = 6,2; Cảnh 1 đã áp.
        Thầy dặn áp cho TOÀN BỘ phần trình bày → Cảnh 2, 3, 4 phải ngắt dòng lại (cột chứng minh, cây) — chưa làm.
        Lượt 5 THỬ phong cách mẫu 5 (mau\mau_5-do-dac.md) — CHỈ Cảnh 1, đổi tạm hằng thư viện trong construct (ap_mau5/tra_mau5):
        nền #131B24, hình ×1,15, FOCAL 14 (phối cảnh), sàn lưới rộng mờ, nét 3,5, chấm r 0,08 cam #D89848, nhãn đậm 0,29,
        đường nhấn teal #68D0B8, đề mục vàng căn giữa + gạch chân mờ. Ảnh: anh-ghep-canh1-mau5.png — CHỜ THẦY chọn giữ hay bỏ;
        giữ → đưa vào thư viện + CLAUDE.md mục 3D (đổi quy tắc đỏ hồng → teal), áp Cảnh 2–4.
        Lượt 6: thẻ tiêu đề 3 dạng trượt vào 0:05–0:07 (hien), dạng 1–2 ✓ mờ, dạng 3 không khung, ngả màu dần (quét từng chữ)
        sang chuyển sắc DO→CAM→VANG như tiêu đề; "Đường thứ nhất/hai:" bỏ viên thuốc → chữ đậm teal (màu đường nhấn).
        Cảnh 1: ĐÃ CHỐT LẠI (2026-12-09, phong cách mẫu 5). Thầy: "áp cả bài" → Cảnh 2, 3, 4 làm lại theo mẫu 5 + cỡ 38,
        từng cảnh gửi ảnh ghép duyệt (giọng giữ nguyên nếu không đổi lời). CLAUDE.md mục 3D đã ghi "PHONG CÁCH MẪU 5".
        2026-12-09: mẫu 5 đã tách thành thu-vien\manim\phong_cach_mau5.py (file video import *; Canh1 dựng kiểm giống hệt).
        2026-12-09 (sau): Cảnh 2 lượt 3 (kịch bản mới, câu 101–117, giọng đã tạo) dựng có tiếng 4:22, CHỜ THẦY DUYỆT (anh-ghep-canh2-luot3.png).
        Thầy: bỏ chữ cột phải (đề KHÔNG thêm a), b)). Cảnh 3 làm tương tự: bỏ ca/cb + vb. Còn Cảnh 4.
        ⏸ DỪNG 2026-12-09 (thầy chuyển việc khác): đã có @mau5 (ap_mau5/tra_mau5: hằng + nhan_dinh đậm + nét Duong3D +
        góc vuông), mo_canh5, san_luoi, nhan_y (chữ đậm teal thay viên thuốc), he() (hệ { } ⇒). CHỈ Canh1 dùng @mau5;
        Cảnh 2, 3 giữ nguyên bản chốt 08/12 (dong() cỡ 28, CotCuon Write). Khi làm tiếp Cảnh 2: thêm @mau5 + mo_canh5 + san_luoi,
        khoi_de co=CO_TB + "Ví dụ 1." chuyển sắc, viên Bước/Mặt → nhan_y, chứng minh dạng he(), dong(co=CO_TB),
        câu hỏi 24, 28 → HoiKhung; CotCuon: hien thay Write, buff ≥ 0,3; hình D1 to ~1,15 + chỉnh LECH1.
        (Đã ghi bai-hoc.md 09/12) Bài học: hoạt cảnh không "giới thiệu" (.animate, Wiggle, Indicate) trong Succession
        làm vật hiện ngay đầu chuỗi → Cảnh 2, 3 nên rà lại cùng lỗi.
        Cảnh 2: ĐÃ CHỐT LẠI (2026-12-09, lượt 4, 5:26): mẫu 5; hình vẽ theo ảnh SGK của thầy (CameraXien, chiếu song song);
          không xoay camera (bỏ câu 36, 112); sơ đồ SCD dựng lại từng tầng (câu mới 118–124); bỏ sàn lưới rộng.
          Ảnh: anh-ghep-canh2-luot4.png. mp3 cũ: cau_121-cu.mp3.
      ▶ VIỆC TIẾP (2026-12-09): Cảnh 3 làm lại theo danh sách "▶ LÀM LẠI Cảnh 3" trong kich-ban-canh.md
          (thầy: dùng HÌNH CŨ; câu a cũng nhận dạng + kẻ hai đường như Cảnh 2). Kịch bản lượt mới (câu 201–225)
          thầy DUYỆT; ảnh ghép DUYỆT; giọng 23 câu đã tạo (tool báo 328 credit, còn 24.156); dựng có tiếng 5:43
          (anh-ghep-canh3-moi.png). Thầy góp ý: nhãn H phải, AH câu a sót nét đứt, giải thích I trung điểm → đã sửa,
          thêm câu 226–227 (nhìn từ trên), giọng đã tạo, dựng có tiếng 5:58.
        Cảnh 3: ĐÃ CHỐT LẠI (2026-12-09, 5:58). Không sửa trừ khi thầy mở lại.
        Cảnh 4: ĐÃ CHỐT (2026-12-09, 0:20): chỉ chữ, ghi nhớ kẻ hai đường (câu 60, 61; 62–64 có giọng nhưng bỏ), màu chữ mẫu 6.
      ĐÃ XUẤT (2026-12-09): -qh toàn bộ 13:37 → xuat\L11-B24-003.mp4 (bản 08/12 đã xóa theo lời thầy);
          ảnh ghép cuối anh-ghep-cuoi.png; youtube.txt sửa mốc chương + mấu chốt; MUC-LUC-LE cập nhật. Chờ thầy đăng.
          (Mục "MAI LÀM TIẾP" dưới là bản cũ 08/12, bỏ qua.)
      003 LÀM LẠI NÉT (2026-12-09, thầy): mẫu 5 nét 3,5 → 2,1, chấm 0,08 → 0,045, nhãn bỏ đậm (thư viện + CLAUDE.md);
          xuất -qh lại, thay xuat\L11-B24-003.mp4, ghép lại bản gộp.
      BẢN GỘP (2026-12-09): B24-phep-chieu-vuong-goc\xuat-gop\L11-B24-001-003.mp4 (27:55, ffmpeg concat -c copy)
          + youtube.txt (mốc chương gộp). Sửa lại 1 video lẻ thì ghép lại (danh sách: C:\video-tam\gop-b24\ds.txt).
      ĐÃ XONG (2026-12-09): 001 (6:52) và 002 (7:26) xuất lại -qh, thay xuat\; youtube.txt sửa mốc chương
          (001 lệch từ trước tới ~1 phút, 002 lệch 1 s); ảnh anh-ghep-cuoi.png. Chi tiết quá trình:
      L11-B24-001 và 002 — CHỈ sửa Canh0 (thẻ mở đầu) theo kiểu 003, phần sau giữ nguyên.
          Đã: lời câu 01 mới (thầy duyệt; bản cũ C:\video-tam\l11_b24_00N-loi-doc-truoc.txt), hàm the_tieu_de + Canh0 mới
          (code cũ C:\video-tam\l11_b24_00N-truoc-canh0.py), cau_01.mp3 cũ → cau_01-cu.mp3, dựng câm (anh-ghep-canh0-moi.png).
          Thầy duyệt ảnh → đã tạo giọng câu 01 (tao_giong --cau 1; --canh không dò được doc trong hàm) → dựng có tiếng
          (001: 12,7 s; 002: 13,3 s). Tiếp: thầy xem clip → -qh toàn bộ → thay xuat\ (hỏi trước) → youtube.txt nếu mốc lệch.
      ▶ MAI LÀM TIẾP (dừng 2026-12-08), chạy trong thư mục L11-B24-003, lệnh theo đầu render.ps1:
        1. Thầy xem clip Cảnh 3 có tiếng (C:\video-tam\manim\videos\l11_b24_003\270p15\Canh3.mp4; máy kia: dựng lại
           `..\..\..\..\..\render.ps1 l11_b24_003.py -ql -canh 3`) → duyệt nhịp → ghi "Cảnh 3: ĐÃ CHỐT" (VIEC + kich-ban-canh.md).
        2. Cảnh 4 (Ghi nhớ): kịch bản ĐÃ DUYỆT (kich-ban-canh.md). Code Canh4: dòng 4 thay ("có sẵn đường vuông góc với cạnh
           đáy thì không cần kẻ đường 1"), thêm dòng 5 + doc 63 (chứng minh đảo ngược), khung VANG quanh cả khối → dựng câm
           `-ql -canh 4` → thầy duyệt ảnh → `tao_giong.py --canh 4` (câu 62, 63) → dựng có tiếng → duyệt nhịp → chốt.
        3. Hết cảnh: `render.ps1 l11_b24_003.py -qh` toàn bộ → `-qh -ghep` → ảnh ghép cuối → thay xuat\L11-B24-003.mp4
           (bản cũ 8:40; xóa/ghi đè: HỎI thầy trước) → sửa youtube.txt (mốc chương theo thời lượng mới, bỏ ý "song song").
      Hàm cục bộ (ứng viên thư viện khi gặp lần 2): cay() sơ đồ "kẻ hai đường", CotCuon (cột lời giải tự cuộn),
      ChopTG (chóp đáy tam giác, kế thừa Chop), them_diem, doi_dinh (biến hình đáy), doi_lech (dời ảnh khi nhìn từ trên).
- [ ] Video lẻ L11-B04-001: xong, chờ thầy đăng → ghi link vào video\le\MUC-LUC-LE.md (trạng thái dang).
- [ ] Video lẻ L11-B07-001: xong, chờ thầy đăng → ghi link vào video\le\MUC-LUC-LE.md (trạng thái dang).
      Không tạo lại câu 22 (giọng đọc rút gọn, hình ghi đủ công thức — thầy chấp nhận).

## Việc tiếp theo
- [ ] C9 (chưa làm, chờ 1–2 video 3D thật) thư viện 3D: canh_khuat, net_khuat_doi, goc_vuong_3d, nhan_3d;
      thêm theo mẫu 4: cung góc 3D, biểu tượng tay chỉ 👉. (ĐÃ làm khi dựng L11-B24-001: CameraLech, Duong3D
      — thay canh_khuat/net_khuat_doi —, goc_vuong_3d, vach_bang, dem_nguoc.)
      Video 3D thứ hai: chuyển hàm cục bộ của l11_b24_001.py vào thư viện (Chop → hinh_3d; chu/trang/de_muc/vien_thuoc/buoc/
      cot/khung_kq/dat_de → file bố cục ngang chung) + thêm ket_canh(scene) (khoảng lặng NGHI_CANH cuối cảnh).
- [ ] Skill manim-toan-tqh mục "Hình 3D": CHƯA ghi de-xuat-sua-skill.md — chờ 2–3 video 3D thật dùng ổn (thầy dặn 2026-12-08).
      Ứng viên: thứ tự lớp vẽ (lưới < mặt < đường trong < cạnh thấy < quầng < chấm < nhãn), ghim hướng chấm/nhãn,
      reset_rotation_matrix, cạnh khuất bằng pháp tuyến, "nói tới đâu hình sáng tới đó".
      Sau 2–3 video 3D: gom quy tắc màu, cấu trúc bài lý thuyết, cách vẽ đáy, khoảng lặng vào de-xuat-sua-skill.md.
      (chưa làm) do_vat.py: hàm phóng to có chỉnh nét + hàm thuoc (cạnh chia ba); hàm giay_note() (giấy note vàng cũ).
- [ ] Chưa làm (thầy hoãn): h. đưa hàm phóng to chỉnh nét + thuoc (cạnh chia ba) vào do_vat.py khi dùng thêm 1–2 video;
      i. chuyển quy tắc nét khi zoom + \dfrac sang skill manim-toan-tqh khi đã ổn.
- [ ] Tập 4 — Hoán vị (video\04-hoan-vi, chưa có thư mục): nối câu hỏi cuối tập 3 "dùng hết 10 chữ số" (10! = 3.628.800).
      Bắt đầu: thầy viết kịch bản hoặc bảo Claude soạn nháp; dùng lại xac_suat.cay_khong_lap cho cây hoán vị nhỏ.
- [ ] Tạo lại giọng tập 1 và 2 bằng gói Starter trước khi bật kiếm tiền cho kênh
      (giọng cũ làm lúc gói free: không có giấy phép thương mại). Khoảng 2.400 credit.
- [ ] Khi chuỗi chạy ổn 3–4 tập: tách phần "cách dựng một tập" trong CLAUDE.md thành skill riêng
      (CLAUDE.md đã rút còn 40 dòng; chi tiết ở ghi-chu\).
- [ ] Skill manim-toan-tqh: đề xuất "Loại video" ĐÃ DUYỆT, chờ thầy nói "gộp đề xuất sửa skill" → gói .skill trong cap-nhat-skill\
- [ ] Trên PC: kiểm `py -3.11 -m manim --version` và `py -3.14 -m manim --version`, ghi đúng lệnh chạy Manim của từng máy vào ghi-chu\may.md (CLAUDE.md chỉ ghi: xem may.md).
      Laptop đã là 0.22.1: nếu PC là 0.22.0 thì nâng PC lên 0.22.1 (PowerShell quyền Administrator nếu báo lỗi quyền).
- [ ] (Tùy, không gấp) Laptop: gỡ bản cài cũ C:\tools\Manim theo cách ghi trong ghi-chu\may.md — chỉ làm khi thầy đồng ý.

## Công cụ máy
Phiên bản từng máy: xem ghi-chu\may.md.

## Đã xong gần đây
- [x] 2026-12-07 Laptop nâng Manim 0.18.1 → 0.22.1 (numpy 2.4.6; cài bằng PowerShell Administrator). Chạy thử trên
      C:\video-tam\thu-mau\thu_canh.py: dựng nháp 59 s, -canh 2 14 s, -anh -cau 3 10 s, -ghep 2 s, ảnh đúng.
      Tập 3 dựng lại -ql OK (115,3 s, ảnh ghép đúng). Hai lần đầu lỗi dvisvgm rồi tự hết (ghi trong ghi-chu\may.md).
- [x] 2026-12-07 Nháp nhỏ: 3 mẫu đặt frame_size theo chất lượng (-ql 270×480, -qm 404×720, -qh 1080×1920), bố cục không đổi.
      File 3 cảnh tạm: dựng nháp 18,9 s → 13,1–13,8 s; kiem_chong và mốc câu y hệt; -anh đọc được chữ cỡ ≥ 28.
      trich_khung / ảnh -anh: thu về rộng tối đa 432 px, khung nhỏ giữ nguyên. Chữ nhỏ/dày: -anh -qh -cau K (ghi đầu render.ps1).
- [x] 2026-12-07 Tăng tốc vòng sửa (thử trên PC, Manim 0.22; laptop 0.18.1 CHƯA thử — lần đầu dùng ở laptop chạy thử 1 vòng):
      3 mẫu (xs_mau, xs_chua_bai_mau, sua_bai_mau) chia cảnh Canh1…N, mỗi cảnh mở bằng phong_cach_navy.mo_canh_navy;
      nháp -ql bật cache (config.disable_caching = pixel_height ≥ 1080, đặt TRƯỚC dòng frame_size — đã kiểm -ql 480 / -qm 720
      bật, -qh 1080 tắt; max_files_cached 2000; cache trong C:\video-tam\manim). Mẫu ghi chú: cảnh mới mở bằng đúng trạng thái
      cuối cảnh trước để chỗ cắt không lộ,
      -qh tắt cache. render.ps1 thêm -canh N, -ghep (nối CanhK.mp4 kèm giọng, cảnh câm tự thêm tiếng lặng), -anh -cau K / -anh -n a,b.
      doc() ghi thêm tên cảnh + số hoạt cảnh vào mốc. Tập cũ một cảnh vẫn chạy như trước. Đo: dựng lại không đổi 80 s → 31 s.
      Thư mục thử C:\video-tam\thu-mau\ (tạm, xóa được).
- [x] 2026-12-07 Tổng kết L11-B04-001 → kenh-toan\CLAUDE.md: (Trình bày toán) "⇔ t = …" xuống dòng riêng, \dfrac cả trong
      viên thuốc, viên có công thức cỡ ≥ 38; (sua-bai) công thức nhắc lại: tô đỏ chỗ đổi + mũi tên, áp vào 2 nhịp, bảng
      biến/kết quả ngay dưới + kết luận cùng màn, màu bàn giao quy về VANG / NGOC.
      ghi-chu\bai-hoc.md: bay ra dùng FadeOut(shift=RIGHT*6); vua_rong nội dung trước khi bọc khung; \left…\right không
      tách qua các phần MathTex (dùng \Big); câu dài tách 2 dòng; ký hiệu lặp của bảng đưa vào cột nhãn.
      Thư viện: phong_cach_navy.dat_trai, do_vat.giay_note (+ hằng GIAY, MEP_GIAY, GAP_GIAY, BANG_DINH, MUC, DO_GIAY,
      MUC_KQ); code tập đã chuyển sang dùng thư viện, chạy lại -ql OK; sinh lại MUC-LUC.md.
- [x] 2026-12-07 Video lẻ L11-B04-001 (sua-bai, PT lượng giác cơ bản, hai sóng âm → 4 + 13 = 17) XONG:
      video\le\L11\B04-phuong-trinh-luong-giac-co-ban\L11-B04-001\xuat\L11-B04-001.mp4 (1080×1920, 60 fps, 206 s,
      giọng Đất 30 câu ≈ 2.611 credit). 2 vòng duyệt: note dấu đỏ + mũi tên "đổi dấu góc", áp vào 2 nhịp (vế trái rồi "= …");
      "⇔ t = …" xuống dòng riêng; viên thuốc TH to hơn, \dfrac; bảng k / t ngay dưới k, so sánh + 4 + 13 = 17 cùng màn đếm.
      TH1 VANG / TH2 NGOC thay cho đỏ/xanh của bàn giao. Đáp số kiểm cả bằng đếm nghiệm số: 17, tự luyện 10.
- [x] 2026-12-07 Tổng kết L11-B07-001 → kenh-toan\CLAUDE.md: \dfrac; nhãn độ dài trên cạnh / diện tích trong hình;
      công thức dạng SGK rồi mới thay số; loi-doc viết chữ cái theo cách đọc (mọi loại video); sua-bai: Đề có hình từ câu 1,
      mỗi bước đủ 4 ý, biến đổi lặp có hoạt cảnh, bước then chốt phóng to + đếm "Lần 1…8", bước thay số không mở cảnh mới.
      ghi-chu\bai-hoc.md: nét khi zoom chia KZ; vật có fill bị animate lên lớp trên → tách nền/viền; chi tiết dưới 1 điểm ảnh
      → ImageMobject; ảnh ghép lấy khung lúc cảnh đứng yên.
      Sửa script: loi_doc.doc() ghi mốc thật (biến KIEM_MOC) → kiem_render.py lấy khung sau hoạt cảnh cuối của câu
      (file C:\video-tam\kiem-<file>\moc-<q>.jsonl; thiếu mốc thì ước như cũ). Đã thử trên L11-B07-001; sinh lại MUC-LUC.md.
- [x] 2026-12-07 Video lẻ L11-B07-001 (sua-bai, cấp số nhân, tấm gỗ sơn xanh) XONG:
      video\le\L11\B07-cap-so-nhan\L11-B07-001\xuat\L11-B07-001.mp4 (1080×1920, 60 fps, 151 s, giọng Đất 25 câu ≈ 2.036 credit).
      3 vòng duyệt: \dfrac; mỗi bước cạnh ô trước chia 3 → đoạn giữa thành cạnh ô sơn mới; bước 3 phóng to + "Lần 1…8";
      khi phóng to chia nét cho hệ số zoom (thu về trả nét gốc); kết: hình "Vì sao?" tô đến bước 6 + S6 ≈ 4,56 dưới khung q.
      Xuất lại: bước 1 nhãn "1 m" nằm trên cạnh, "1 m²" bên trong ô; S6 ghi đủ công thức u1(1−q⁶)/(1−q) (giọng giữ nguyên).
- [x] 2026-12-07 Loại video sua-bai (3 đoạn) + quy tắc đặt tên video lẻ vào CLAUDE.md; tạo video\le\MUC-LUC-LE.md,
      thu-vien\manim\sua_bai_mau.py (tự dò thư mục thu-vien), sinh lại MUC-LUC.md; tao_giong.py dò mọi *.py có LoiDoc
- [x] 2026-12-07 Quy tắc thư viện: không đọc cả file; dùng hàm tra MUC-LUC, sửa/gỡ lỗi chỉ mở đúng hàm, thiếu thì bổ sung docstring.
      Bảng phong cách NAVY chuyển vào phong_cach_navy.py (docstring đầu file + hằng mới RONG_KY_TU_SO, PX_MOI_DON_VI,
      OPACITY_LUOI, TG_HIEN, TI_LE_NAY, LECH_HIEN, TG_SO_CHAY; hàm hien/hien_lan_luot/SoChay/nen_navy dùng hằng, giá trị không đổi);
      sinh lại MUC-LUC.md; xóa bảng khỏi ghi-chu\bai-hoc.md. CLAUDE.md: lệnh Manim → xem ghi-chu\may.md.
- [x] 2026-12-07 Rút gọn kenh-toan\CLAUDE.md 108 → 40 dòng, không mất ý: chi tiết chuyển sang ghi-chu\may.md (máy, phiên bản),
      ghi-chu\giong.md (ElevenLabs, cờ tao_giong), ghi-chu\bai-hoc.md (lỗi đã gặp, lý do quy tắc, bảng NAVY đầy đủ);
      danh sách hàm/hằng xóa vì đã có trong MUC-LUC.md. Quy tắc dấu \ đã nằm ở CLAUDE.md gốc từ trước.
- [x] 2026-12-07 Thống nhất 60 fps cả chuỗi: thành phẩm luôn -qh; -ql 15 fps chỉ để kiểm (ghi rõ trong kenh-toan\CLAUDE.md,
      xs_mau.py, xs_chua_bai_mau.py). Chibi (thu-vien\chibi) vẫn CB.FPS = 30, ngoài chuỗi Manim, chưa đổi.
- [x] 2026-12-07 Quy tắc ghi chữ có dấu \ (Edit hoặc r"..."; không heredoc/sed/echo) đưa vào lam-viec\CLAUDE.md gốc;
      xóa dòng trùng ý trong day-hoc\CLAUDE.md
- [x] 2026-12-07 Tập 3 Cây và bảng XONG: xuat\tap03-cay-va-bang.mp4 (1080×1920, 60 fps, 115,5 s, giọng Đất 24 câu).
      Thầy duyệt thành phẩm 60 fps và duyệt giọng Đất. Thư viện thêm do_vat.ban_phim_so, xac_suat.cay_khong_lap.
- [x] 2026-12-07 Ước thời lượng câm: 13,4 ký tự/giây (đo tập 3), tự tính từ loi-doc.txt trong xs03, xs_mau.py, xs_chua_bai_mau.py
- [x] 2026-12-07 render.ps1 (kiem_render.py): báo LỖI và dừng khi mp4 đang mở (Permission denied / file không được ghi lại),
      không trích khung từ video cũ
- [x] 2026-12-07 tieu_de_navy tự thu nhỏ cho vừa vùng an toàn (RONG_AN_TOAN − 0,3); đã sinh lại MUC-LUC.md
- [x] 2026-12-07 Thầy duyệt giọng Đất (toàn bộ)
