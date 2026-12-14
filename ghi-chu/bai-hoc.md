# Bài học kỹ thuật (đọc khi gặp lỗi lạ, hoặc khi thầy hỏi "vì sao có quy tắc này")
Mục nào dùng ổn vài video → đề xuất chuyển vào skill manim-toan-tqh (ghi vào de-xuat-sua-skill.md).

## Lỗi đã gặp và cách sửa
- Khởi chạy Manim trong file: subprocess.run([sys.executable, "-m", "manim", file, *opts, scene]);
  KHÔNG os.system (Windows làm hỏng ngoặc kép khi đường dẫn có dấu cách).
- Animate riêng một phần của nhóm (vd v.than.animate) → Manim đưa phần đó lên trên cùng, che chữ → set_z_index(1) cho chữ.
- Số đổi qua nhiều giá trị (10 → 100 → …): giữ MỘT vật, Transform(vat, dich.copy()) từng bước.
  KHÔNG nối chuỗi ReplacementTransform(a, b), (b, c)… trong Succession: bản cũ còn đọng lại, số đè nhau.
- kiem_chong: truyền từng vật riêng; gom VGroup thì khung bao phủ cả chỗ trống → báo đè nhầm.
- Ước bề rộng số Consolas: mỗi ký tự ≈ 0,0069 × font_size (hằng RONG_KY_TU_SO). Vùng an toàn rộng RONG_AN_TOAN = 5,5 (x từ −3,0 đến 2,5)
  → dãy dài thì tách 2 hàng hoặc vua_rong(), tính trước khi đặt.
- render.ps1 báo LỖI và dừng khi mp4 đang mở (Permission denied) — đóng trình phát rồi chạy lại.
- Phóng to bằng MovingCamera (Cairo): nét dày lên đúng bằng hệ số zoom (KZ = 8 / bề rộng khung). Khi phóng to,
  animate set_stroke(width = w / KZ) cho bảng, lưới, khung vàng; vật tạo trong lúc phóng to thì đặt sẵn w / KZ;
  thu về thì trả nét gốc. (L11-B07-001, bước 3.)
- Vật có tô nền bị animate (kể cả chỉ đổi nét) → Manim đưa nó lên lớp trên cùng, che vật khác (bảng che hết ô sơn).
  Cách sửa: tách 2 lớp, nền (fill, không viền) và viền (không fill); chỉ animate lớp viền.
- Chi tiết nhỏ hơn 1 điểm ảnh (vd thảm chia 9 đến bước 5–6, hàng chục nghìn ô): vẽ bằng ImageMobject từ mảng numpy
  (729×729, resampling "box"), không vẽ từng Square.
- Ảnh ghép (kiem_render.py): lấy khung lúc cảnh đã ĐỨNG YÊN (sau hoạt cảnh cuối của câu), không lấy khung cuối câu,
  vì cuối câu hay trùng lúc câu sau đang chuyển cảnh → hình mờ, khó duyệt. doc() ghi mốc thật vào file, kiem_render đọc lại.
- Vật "bay ra" khỏi khung: các khung cách nhau 10 đơn vị → shift 8–10 sang phải là đáp đúng vào khung kế tiếp.
  Dùng FadeOut(vat, shift=RIGHT*6). (L11-B04-001, giấy note hiện ở màn sau.)
- Bọc khung quanh nội dung (SurroundingRectangle, thẻ công thức): vua_rong NỘI DUNG trước rồi mới bọc, không thì tràn mép.
- MathTex tách nhiều phần để tô màu: `\left( … \right)` phải nằm trong CÙNG một phần, không thì lỗi biên dịch.
  Cần tách ngoặc → `\Big(` … `\Big)` (`\bigg` làm ngoặc quá to so với \dfrac).
- Câu chữ dài (câu hỏi đề): tách 2 dòng cỡ ~42, không để vua_rong ép còn ~34 (khó đọc trên điện thoại).
- Nháp nhỏ (mẫu mới): frame_size theo pixel_height đọc TRƯỚC khi đặt frame_size (-ql 270×480, -qm 404×720 — cạnh chẵn cho
  bộ mã hóa; -qh 1080×1920); frame_width/height giữ nguyên nên bố cục, mốc câu, kiem_chong y hệt. Đo file 3 cảnh: 18,9 s → 13,1–13,8 s;
  chữ cỡ ≥ 28 vẫn đọc được ở 270 px, chữ nhỏ/dày soát bằng -anh -qh.
- Bảng nhiều cột (7 cột / 0,88 đơn vị): ký hiệu lặp ở mỗi ô (≈) làm các ô dính nhau → đưa ký hiệu vào cột nhãn.
- trich_khung.trich(src, out, moc): `out` là THƯ MỤC (ảnh ghép = out\ghep.png). Đặt out tên "...png" sẽ sinh thư mục
  mang đuôi .png, chép đi thành thư mục, và OneDrive có thể không cho xóa (gặp ở THU-3D-002).

### Hình 3D (ThreeDScene, Cairo) — THU-3D-001
- Tọa độ đỉnh: kiểm CHIỀU ABCD (nhìn từ trên) trước khi chọn θ. Hình SGK "A sau-trái, B sau-phải, C trước-phải,
  D trước-trái" là XUÔI chiều kim đồng hồ; cho ngược chiều thì là ảnh gương, xoay θ nào cũng không khớp → đổi x ↔ y.
  Camera Manim ở hướng (sinφ cosθ, sinφ sinθ, cosφ); θ = 0 → camera ở +x, phải màn hình là +y.
- Xoay camera bọc trong Succession → ThreeDScene không nhận camera động, khung đóng băng (B24: lời "xoay hình" mà hình
  đứng yên; ảnh kiểm lấy lúc đứng yên nên không bắt được). Dùng hinh_3d.xoay_camera (ve=True: tới rồi về).
- Video nhảy cóc ở chỗ chuyển cảnh (B24: 0:08 → 0:12): Manim chỉ ghi tiếng tới hết câu cuối, lặng cuối cảnh không có
  tiếng → ghép -c copy để hở luồng tiếng, trình phát chạy theo tiếng thì nhảy qua. kiem_render.ghep nay tự độn tiếng lặng
  (apad) cho bằng hình. Kiểm: quét gói tiếng bằng ffprobe, không được có chỗ hở > 0,1 s.
  Máy tính phát đúng mà điện thoại vẫn nhảy nhịp (B24, 08/12): luồng tiếng nối từ đoạn mã hóa Manim + đoạn ffmpeg, moov ở
  cuối file → kiem_render.ghep nay mã hóa lại TIẾNG thành 1 luồng liền (hình copy) + -movflags +faststart.
  Chưa xác nhận trên điện thoại; nếu vẫn lỗi: kiểm điện thoại có đang giữ bản cũ (OneDrive lưu đệm) không.
- Nhãn z_index cao hơn chấm/đường → che điểm H, che đường AH, cạnh DC (B24). Nay: chấm > đường > nhãn.
  Nhãn dưới đường thì chạm là bị che → kiem_nhan_duong / kiem_khi_xoay(duong=...) báo; dò hướng nhãn bằng phép chiếu
  camera (thử vài hướng + xa), không đoán. Điểm nằm ngay sau một đường trên màn hình (A sau KI) → dời nhãn ngang.
- Nét khuất: tính bằng pháp tuyến mặt (khối lồi: cạnh khuất ⇔ cả hai mặt kề quay lưng camera), không đoán tay.
  Đoạn trong khối (SO, OI, OH) luôn đứt. Khi xoay: FadeOut bản đứt / FadeIn bản LIỀN MỜ (opacity ~0,35), xoay xong đổi lại;
  KHÔNG tính lại nét đứt mỗi khung (DashedLine 3D số vạch cố định, đổi giữa chừng sẽ nhảy).
- add_fixed_orientation_mobjects / add_fixed_in_frame_mobjects TỰ self.add → vật hiện ngay, FadeIn/Write sau đó vô nghĩa.
  Nhãn: self.camera.add_fixed_orientation_mobjects(nhan) (không add) rồi FadeIn. Chữ ghim: add_fixed_in_frame_mobjects(chu),
  self.remove(chu), rồi Write — ghim ngay trước Write, từng phần.
- Nhãn đặt ở tâm 3D = điểm + hướng ra ngoài hình × 0,32 (hướng từ tâm khối; O, I, H tự chọn; H theo pháp tuyến mặt).
- Nhìn dọc một cạnh: điểm phía sau trùng điểm phía trước (A trùng D, B và I trùng C) → nhãn điểm sau mờ hết trong NỬA ĐẦU
  lúc xoay (added_anims của move_camera, rate_func = smooth(min(1, 2t))), về thì hiện lại ở nửa sau.
- Kiểm vùng an toàn khi xoay: camera.project_point(p) — PHẢI gọi camera.reset_rotation_matrix() sau set_camera_orientation,
  vì ma trận xoay chỉ làm mới khi chụp khung (không reset → trả tọa độ chưa xoay, báo chồng nhầm). Lấy mẫu ~25 góc trên đường xoay.
- Phối cảnh gần SGK: set_camera_orientation(focal_distance=80) (mặc định 20 méo rõ). Tắt shading
  (camera.should_apply_shading = False) để mặt tô (SBC) giữ đúng màu NGOC khi xoay.
- Nền lưới + watermark + lưới vùng an toàn: add_fixed_in_frame_mobjects, không thì xoay theo hình.
  (Từ 2026-12-08 cảnh 3D: nền trơn, không lưới nào. Đã thử sàn lưới: rối khi ghép với mặt đáy, và khi camera nhìn
  ngang (φ = 90°) mọi đường sàn dồn thành 1 vệt sáng chạy hết bề ngang → thầy bỏ.)
  (Cùng ngày, theo video mẫu: chỉ MẶT ĐÁY kẻ lưới ô đều, cỡ vừa đáy hình (hinh_3d.luoi_day, opacity 0,22), LUÔN hiện.
  Lưới chỉ rộng bằng đáy nên lúc nhìn ngang chỉ là vạch mảnh dưới chân hình, chấp nhận được — không fade.)
- Chấm đè lên đường: ThreeDCamera chỉ sắp theo độ sâu vật có shade_in_3d; Line, Polygon, Dot thường xếp theo z_index
  rồi theo thứ tự add → đường Create sau (SO) vẽ đè lên chấm O. Sửa: z_index chấm/quầng/nhãn > 0 (hinh_3d.Z_*).
  Cùng lỗi với đường: OI (trong đáy, bị mặt SBC che) Create sau nên đè lên cạnh thấy SC → sai không gian.
  Sửa: cạnh thấy + đường trên mặt thấy (SI) z_index Z_CANH 1, đường khuất/đường trong để 0.
- Chấm/nhãn phẳng (Dot, Text) trong 3D: ghim hướng (camera.add_fixed_orientation_mobjects) rồi self.remove để FadeIn sau;
  to/nhỏ theo độ sâu bằng updater (hinh_3d.co_gian_theo_sau). Trong lúc chạy một animation trên chính vật đó, updater tạm dừng.
- -qh clip 10 s, 13 hoạt cảnh: ~15 s trên PC (Cairo 3D nhẹ khi ít mặt tô).
- Khung ngang (THU-3D-002, 1920×1080, 24 s: -qh 45 s trên PC): dời hình sang nửa phải bằng cách cộng LECH theo trục y
  (θ gần 0 thì phải màn hình ≈ +y) — không dời frame_center (camera xoay quanh nó, hình sẽ văng khi xoay).
  kiem_khi_xoay(vung=…) với vùng hình riêng (phải ranh cột, dưới đề); lúc nhìn ngang (φ = 90°) đỉnh S lên cao hơn → canh Z0.
  Cộng LECH chỉ ổn khi xoay ít. Xoay lớn (quanh SO 120°, L11-B24-001): hình đặt quanh gốc + hinh_3d.CameraLech
  (dời ẢNH sau khi chiếu, camera.lech_man) → xoay bao nhiêu hình vẫn đứng tại chỗ, chữ ghim màn hình không bị dời.
- Nét khuất khi xoay nhiều: hinh_3d.Duong3D tự đổi liền/đứt theo mặt quay về camera mỗi khung (khỏi tính tay cạnh khuất,
  khỏi FadeOut/FadeIn nét đứt quanh lần xoay). Hiện bằng Create, không FadeIn (updater đặt lại độ mờ).
- Vật ghim HƯỚNG (nhãn theo điểm 3D) mà gọi thêm ghim_truoc (ghim MÀN HÌNH) → tọa độ 3D bị hiểu là tọa độ màn hình,
  vật nhảy sai chỗ. Nhãn phụ ("chân đường cao") đặt z_index Z_NHAN + viền nền, không thì cạnh thấy (Z_CANH) vẽ đè.
- Cột chữ khung ngang rộng ~5,5 đơn vị: cỡ 30 chứa ~40 ký tự/hàng. Bước dài → tách 2 hàng (hàm buoc trong
  l11_b24_001.py), đừng để vua_rong thu cả cột (chữ bé không đọc được).
- Vật ghim màn hình mà updater TẠO LẠI con (Integer.set_value, always_redraw có con) → con mới không được ghim, bị chiếu
  theo camera, chạy lệch (số đếm ngược nằm tận mép phải). Tạo sẵn các trạng thái rồi đổi opacity (xem dem_nguoc);
  Arc vẽ lại bằng always_redraw nhớ arc_center.
- Đặt tọa độ đáy theo trục MÀN HÌNH (phải / xa) rồi đổi sang x, y theo θ: phải = (−sinθ, cosθ), xa = −(cosθ, sinθ).
  Trước khi render, kiểm mặt nào thấy bằng pháp tuyến hướng ra ngoài · hướng camera (> 0 là thấy): L11-B24-001 VD2 để
  θ = 18° thì mặt SAB quay lưng, SA thành nét đứt → θ = −25°. Mặt đáy có pháp tuyến hướng xuống nên luôn "khuất" khi nhìn từ trên.
  co_gian_theo_sau(tam=TAM) khi hình lệch khỏi gốc, không thì độ sâu bị lệch. Chữ khung ngang: lời giải cỡ ≥ 42, đề ≥ 36;
  màu XAM quá mờ cho chữ/đường cần đọc → dùng TRANG.
- Viết chữ cùng lúc với hình: hinh_3d.ghim_truoc(scene, dong) rồi play(Write(dong), Create(…)).
- Nhãn theo video mẫu 2 (mau\20261208-0037-55…mp4): chữ hoa ~0,24 đơn vị, sát chấm (0,28); điểm thuộc mặt đáy → nhãn
  DƯỚI chấm (huong_nhan tren_day=True: −z chếch ra ngoài). Mặt phẳng đáy mờ = nhiều hình vuông đồng tâm opacity nhỏ
  (giữa đậm, mép mờ; Polygon không tô chuyển sắc opacity được); ẩn khi nhìn ngang như sàn lưới cũ.

### L11-B13-001 (chóp cụt, thiết diện song song, 08/12/2026)
- Dấu hiệu file bị ghi `\` qua shell (heredoc, python -c): LaTeX báo ký tự lạ U+0007/U+0009, Python báo UnicodeDecodeError,
  đường dẫn mất "\a" (`\anh-ghep` → `nh-ghep`). Sửa bằng Edit, hoặc chr(92) trong script.
- Python 3.11: f-string không được có `\` trong biểu thức `{...}` → tính biến trước rồi mới chèn.
- Tex dài tự ngắt dòng xấu → tex_environment="minipage}{44em" (khung ngang). Tex(*phan) mặc định dính chữ các phần
  → arg_separator=" ". dat_de phải trả lại chính Tex (không bọc VGroup) để còn đánh chỉ số de[0], de[1]….
- `CC'^2` báo double superscript (dấu ' là mũ) → `\mathrm{CC'}^2`.
- Cột chữ tràn: tách hàng buoc(a, b), rút tiêu đề viên thuốc; câu chốt đóng khung đưa lên vùng hình; bảng số chạy đặt trên hình.
- Chóp cụt cao/thấp ≈ 5,3/20 trông dẹt → φ = 80°, hệ số thu K = 0,21 cho hình đứng hơn.
- Nhìn thẳng một mặt rồi ghi số: chờ camera dừng hẳn, tạo nhãn bằng nhan_man (ghim màn hình, add_fixed_in_frame_mobjects)
  đặt theo tọa độ màn hình của trung điểm cạnh → chữ nằm ngang, không méo theo phối cảnh.
- Lột bớt hình 3D cho một bước: gom cạnh/đỉnh/nhãn không dùng thành danh sách hằng (CANH_AN_B3, DIEM_AN_B3), FadeOut
  một lượt, bước sau FadeIn lại; Duong3D vẫn tự đổi nét khuất nên không phải vẽ lại.
- Số chạy (ValueTracker BM 9→17) trong ThreeDScene: Text tạo lại mỗi khung phải ghim lại vào màn hình mỗi lần
  (cùng lỗi với dem_nguoc); dùng Text đơn cách, dấu phẩy thập phân.
- Nhãn điểm cùng vai trò (H ngang I): dời nhãn H lên trên cho thẳng hàng nhãn I, đừng để mặc định huong_nhan.
- Tốc độ đọc thật 14,3 ký tự/s (ước 13,4 làm khung câm ngắn hơn giọng thật ~6 %).
- Hoạt cảnh không "giới thiệu" (.animate, doi_mau, Wiggle, Indicate) đặt trong Succession: vật được thêm vào cảnh NGAY
  đầu chuỗi → hiện sớm (L11-B24-003: SO hiện trước S). Đổi màu bằng ValueTracker + updater, hoặc đặt lệnh đó ở bước đầu chuỗi.
- Clip nháp -ql dùng cache mất tiếng: đã sửa trong loi_doc.doc() (gắn tiếng sau khi play, không phụ thuộc cache).
- Chạy Manim ngoài render.ps1 → lỗi dvisvgm: cần đo kích thước chữ thì in số đo ngay trong cảnh, dựng qua render.ps1.
- Clip đang mở trong trình phát → dựng lại báo PermissionError: đóng trình phát trước.

### L11-B24-003 làm lại mẫu 5 (09/12/2026, tổng kết đủ: video\le\L11\B24-…\L11-B24-003\tong-ket.md)
- camera.get_rotation_matrix() trong construct còn là ma trận CŨ (trước khi set góc) → Cảnh 3 lần đầu ra nhìn từ trên.
  Cần ma trận theo góc hiện tại: camera.generate_rotation_matrix().
- Duong3D có updater đặt lại độ mờ mỗi khung → FadeOut không làm mờ (nét đứt AH câu a còn ở 3:02).
  Bỏ hẳn: hinh_3d.an_duong(sc, d) (clear_updaters + remove cả submobjects).
- Phối cảnh (FOCAL) làm đáy hình bình hành thành hình thang, thầy chê → hinh_3d.CameraXien (chiếu song song ở góc
  chính, φ nhỏ tự về chiếu thường để nhìn từ trên thấy đáy thật). Nhãn đè dù chỉnh góc nhiều lần → đo tọa độ trên ảnh
  thầy gửi, hinh_3d.khop_anh.
- Nhìn từ trên: lưới đáy chạm gạch chân đề → thu_phong(sc, 0.8) + doi_lech sang chỗ trống, về nghiêng thì trả lại 1.0.
- `py -3.11 -I` bỏ qua PYTHONIOENCODING → in tiếng Việt lỗi cp1252: thêm `-X utf8`.
- Em đã dùng sed sửa dòng có `\perp` (vi phạm quy tắc) — may không khớp nên file không hỏng. Chữ có `\`: CHỈ Edit.
- Kịch bản Ghi nhớ duyệt rồi đổi 2 lần → tạo giọng 62–64 (~430 ký tự) rồi bỏ: cảnh đổi lớn thì dựng câm cho thầy xem trước.
- Mốc chương youtube.txt cũ lệch hết khi video dài thêm: lấy bằng `render.ps1 … -qh -chuong`.
- Thư mục 1080p60 còn CanhK.mp4 của cảnh đã bỏ (Canh0): công cụ cộng dồn độ dài phải lọc theo class còn trong file.

## Lý do các quy tắc
- Chừa 20% đáy: vùng chữ của TikTok/Reels/Shorts, DAY_AN_TOAN ≈ −3,98. Ngang chỉ x ∈ [−3,0 ; 2,5]: máy màn dài
  (9:19,5, 20:9) phóng video kín chiều cao nên cắt mỗi bên ~0,8 đơn vị, cột nút bên phải che thêm (L11-B07-001 mất nhãn "3 m").
- 60 fps cả chuỗi: thống nhất thành phẩm; -ql (15 fps) chỉ để kiểm nhanh, không xuất.
- Ví dụ quy tắc nhân phải ghép được thật: vd vé xe/tàu phải bỏ giờ chạy, vì xe 21:00 không kịp tàu 07:15.
- Ví dụ đời thường, tránh thi cử / học sinh giỏi: mọi HS đều thấy mình trong đó.
- Kết quả phép tính hiện thẳng (không chạy số từ 0): chạy số chỉ hợp khi đang ĐẾM vật hiện ra.
- Camera chỉ lia, không zoom trang trí: mỗi lúc một điểm nhìn, zoom liên tục gây rối.
- Không đọc code tập trước / mã nguồn thư viện: tốn token; MUC-LUC.md + file mẫu đủ để dựng.
- Kiểm bằng 1 ảnh ghép thay vì từng khung: ảnh là phần tốn token nhất.
- Mỗi câu giọng chỉ 1 bản: tốn credit; sửa câu nào xóa đúng file câu đó.

## Phong cách NAVY
Thông số đầy đủ nằm trong code: docstring đầu file + hằng số của thu-vien\manim\phong_cach_navy.py (tra MUC-LUC.md).
