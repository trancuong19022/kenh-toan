# Khu kênh video Toán
Mỗi session: `git pull` rồi đọc VIEC-CAN-LAM.md trước tiên; 'chốt' = cập nhật file đó (việc dở → 'Đang làm' đủ để máy kia làm tiếp; xong → 'Đã xong')
rồi `git add -A` → commit (message tiếng Việt, ngắn) → `git push`. Repo: github.com/trancuong19022/kenh-toan (private, nhánh main).
.gitignore bỏ .env, *.mp4, mau\, *.exe — mỗi máy tự chép .env và mau\. NGOẠI LỆ (thầy 2026-12-16): clip nháp -ql
chép vào thư mục video với tên nhap-….mp4 (vd nhap-tiktok-canh4.mp4, nhap-ca-bai.mp4) ĐƯỢC đưa lên git cùng ảnh ghép, mỗi lần
dựng nháp xong là commit + push luôn để thầy duyệt ở máy khác; thành phẩm -qh (xuat\) vẫn không đưa lên. Không sửa cùng một file trên hai máy cùng lúc; pull báo xung đột → dừng, hỏi tôi.

## Chung
- Video dọc 1080×1920 (trừ kiểu khong-gian-ngang, xem mục 3D), 60 fps cả chuỗi: thành phẩm luôn -qh; -ql (15 fps) chỉ dựng câm/kiểm, không xuất ra xuat\. Toán cấp 2–3, tiếng Việt.
- Toán có hình/công thức → Manim (skill manim-toan-tqh); kể chuyện nhân vật → chibi HTML (skill chibi-nhan-vat, sửa nhân vật: đọc thu-vien\chibi\quy-tac.md).
- Thư viện chỉ MỘT bản, KHÔNG chép vào thư mục video: thu-vien\manim\ (MUC-LUC.md; thêm/sửa hàm → `py -3.11 tao_muc_luc.py`), thu-vien\svg\, thu-vien\chibi\. Nhận diện kênh: nhan-dien\; mẫu đo phong cách: mau\.
- Mỗi video: video\NN-ten-bai\ gồm kich-ban.md, xsNN_ten_bai.py (cảnh tapNN), am-thanh\loi-doc.txt + cau_NN.mp3, xuat\. Đánh số: xem video\ VÀ video\README.md (máy kia có thể đã dùng số).
- Mỗi video XONG (cả tập chuỗi lẫn video lẻ) đều sinh youtube.txt cạnh file code: tiêu đề "Toán {lớp} – Bài {n}: {tên bài} | {tên bài toán} #shorts";
  mô tả: bài (SGK KNTT), dạng, mức, đề tóm 1 câu, mấu chốt 1–2 câu, mời làm bài tương tự (không ghi đáp số), hashtag. Mẫu: L11-B07-001\youtube.txt.
- Kịch bản do tôi viết, Claude góp ý. Chưa có → Claude viết nháp kich-ban.md ("Trạng thái: NHÁP"), chờ duyệt mới dựng.
- Trình bày toán: `\dfrac` thay `\tfrac` ở chỗ đủ rộng; nhãn độ dài đặt TRÊN cạnh, diện tích TRONG hình (ghi rõ m / m²);
  công thức viết dạng chuẩn SGK (vd S_n = u₁(1 − qⁿ)/(1 − q)) rồi mới thay số, không viết dạng đã thu gọn.
  Kết quả cuối "⇔ t = …" xuống dòng riêng (có khung màu); `\dfrac` cả trong viên thuốc, viên có công thức cỡ chữ ≥ 38.
- loi-doc.txt (mọi loại video): chữ cái/biến viết theo cách đọc ngay khi soạn (n → nờ, q → quy, S → ét, m → mờ), không để đến lúc tạo giọng.
- Nhịp giảng, câu cuối đoạn, lời nói khớp hình, thứ tự vẽ/nhãn: theo skill manim-toan-tqh. Ở đây: loi_doc.doc() tự tính nghỉ,
  cuối cảnh nghi_canh(self); câu dẫn hình mới → [nghi:2.5] cuối dòng loi-doc.txt (không đọc, sửa không tốn credit); câu xoay → render.ps1 -giua N.
- Lệnh chạy Manim từng máy: xem ghi-chu\may.md. Giọng (từ 2026-12-14): API SaydiVoice, giọng HN - Minh Quân, TỪNG CÂU — `tao_giong_saydi.py` → `kiem_giong.py` (kiểm đọc sót + moc_tu.json), xem ghi-chu\giong.md; mỗi câu 1 bản. Vùng an toàn: chừa 20% đáy; ngang chỉ x ∈ [−3,0 ; 2,5] quanh tâm camera (máy màn dài cắt hai bên + cột nút phải; hằng TAM_X, RONG_AN_TOAN).
  Vùng an toàn LUÔN lấy theo dòng này; khối bàn giao không quy định (có ghi số khác thì bỏ qua).

## Một tập
- Bắt đầu: đọc thu-vien\manim\MUC-LUC.md, video\NHAT-KY-CHUOI.md, kich-ban.md (gộp 1 lệnh); chép xs_mau.py (kien-thuc) / xs_chua_bai_mau.py (chua-bai) thành xsNN_ten_bai.py.
  KHÔNG đọc/chạy code tập trước (trừ khi tôi bảo). Không đọc cả file thư viện: dùng hàm thì tra MUC-LUC; cần sửa/gỡ lỗi thì chỉ mở đúng hàm đó; MUC-LUC thiếu thì bổ sung docstring rồi sinh lại.
- Quy trình CHỐT TỪNG CẢNH (Canh1…N), mỗi cảnh 1 vòng:
  (1) kịch bản cảnh N: lời đọc + mô tả hoạt cảnh, chưa code → tôi duyệt;
  (2) code + dựng câm `render.ps1 … -ql -canh N` → tôi duyệt ảnh ghép;
  (3) tôi gửi audio cảnh N → `tach_cau.py <file> --canh N` (câu ⚠ khớp thấp: báo tôi nghe lại) → dựng lại `-ql -canh N` (có tiếng) → tôi xem clip, duyệt nhịp;
  (4) ghi 'Cảnh N: ĐÃ CHỐT' vào VIEC-CAN-LAM; không sửa cảnh đã chốt trừ khi tôi mở lại.
  Hết cảnh: `render.ps1 -qh` toàn bộ → `-ghep` → ảnh ghép cuối → xuat\ (xóa nháp trong xuat\: hỏi trước).
- Mẫu chia cảnh Canh1…N (mỗi đoạn 1 cảnh). Sửa nhanh: `-ql -canh N` chỉ dựng cảnh N (nháp có cache), `-anh -cau K` ảnh tĩnh không quay;
  dựng đủ (không -canh) hoặc `-ghep` → <file>-ghep.mp4 (cảnh + giọng), thành phẩm -qh chép bản ghép sang xuat\. Chi tiết: đầu render.ps1.
- Mỗi vòng kiểm = 1 lệnh render.ps1, xem 1 ảnh ghép (C:\video-tam\kiem-<file>\ghep.png; khung lấy lúc cảnh đã ĐỨNG YÊN), không xem từng khung. Tiết kiệm: gộp đọc nhiều file trong 1 lệnh; gộp nhiều chỗ sửa trong 1 lần; góp ý duyệt gom 1 lượt; token dành cho code cảnh.
- Kết thúc: ghi video\NHAT-KY-CHUOI.md (chữa bài thêm "Dùng: tập …"); lỗi gặp lần đầu → đề xuất ghi CLAUDE.md/thư viện, chờ tôi chọn.

## Chuỗi Xác suất 10–12 — phong cách NAVY
Lộ trình: Phép đếm (9 tập) → XS cổ điển → Quy tắc tính XS → Có điều kiện & Bayes. Dòng đầu kich-ban.md: "Loại: kien-thuc" / "Loại: chua-bai".
- kien-thuc (60–120 s): móc → chuyện → lật mở → giải mã → khái niệm → bài học.
- chua-bai (60–150 s, không mở chuyện): Đề (+câu hỏi giữ chân) → Nhận dạng (có thứ tự? lấy hết hay một phần? → công cụ, nối tập kiến thức) → Giải từng bước (tô màu nối đề) → Bẫy (sai cạnh đúng) → Tự luyện (đáp án video sau). Bài khó: Diagram thay Nhận dạng + Giải.
Quy tắc cốt lõi:
- Ví dụ đời thường (đi lại, mua sắm, ăn uống), tránh thi cử/HS giỏi. Quy tắc nhân: MỌI cặp lựa chọn phải ghép được thật.
- So sánh số có chữ nối ("12 hay 7 ?"), không để số và "?" rời. Tính kiểm mọi con số trước khi dựng.
- Không đè: cách nhau ≥ 0,3 đơn vị; nhãn giữa hai vật → đo khoảng trống (rong_toi_da=); kiem_chong (từng vật riêng) trước render.
- Dùng hết vùng an toàn: từ dưới tiêu đề tới DAY_AN_TOAN; dãy dài → tách 2 hàng / vua_rong, tính bề rộng trước khi đặt.
Phong cách (ghi đè nền/tiêu đề của skill; vẫn giữ Tex vietnam, lag_ratio, tô màu nối hình–chữ, watermark "Trần Quang Hùng"):
- Màu: NEN #0B1220 · THE #111A2E · VANG #F5C542 nhấn · NGOC #4FD1B5 thời gian/đúng · DO #F06A5A sai (≤1 chỗ/cảnh) · TRANG #F3F5F9 · XAM #8A94A8. Nền: lưới rất mờ + quầng sáng.
- Tiêu đề: trắng đậm, MỘT từ nghiêng vàng, không khung đỏ. Biểu tượng: thẻ bo góc nền THE viền VANG.
- Số liệu: đơn cách VANG cỡ lớn, nhãn XAM nhỏ dưới; SoChay CHỈ khi đếm vật hiện ra; kết quả sau "=" hiện thẳng.
- Nhãn: viên thuốc nền NGOC/TRANG/VANG chữ NEN đậm. Đếm/tiến độ: vòng NGOC, ô vuông đầy dần, lưới avatar LaggedStart.
- Nối ý: đứt nét VANG chạy bằng Create. Hình phẳng, không bóng, vẽ bằng code (do_vat.py; riêng XS: xac_suat.py); SVG chỉ cho nhân vật/nhiều đường cong/dùng chung chibi.
- Máy quay: sang ý chỉ LIA; thu nhỏ khi cần chỗ, phóng to khi cần nhìn rõ. Chuyển động: FadeIn nảy ~0,4 s, lệch ~0,08 s, mỗi lúc MỘT điểm nhìn.

## Video lẻ — loại sua-bai (3 đoạn), phong cách NAVY, lưu trong video\le\
- Nguồn: bài tôi đã sửa/hướng dẫn HS, chốt ở chat riêng, dán sang "khối bàn giao" (giữa `% ===== BAN-GIAO =====` và `% ===== HET =====`):
  meta `% ma: L11-B07-001 | lop: 11 | bai: B07-cap-so-nhan | loai: sua-bai | muc: VD`, `% trong-tam`, `% canh-goi-y`, `% hinh:` (nếu có),
  rồi 3 môi trường de, loigiai, tuluyen. LaTeX bán cấu trúc: chỉ đọc nội dung, KHÔNG biên dịch. Khối bàn giao thay cho kịch bản.
- 3 đoạn: Đề (chép lại, dùng hình theo `% hinh:`) → Lời giải (mỗi dòng trong loigiai = 1 bước = 1 nhịp hiện; dòng "Vì sao?" là
  điểm nhấn → cảnh minh họa theo `% canh-goi-y:`) → Bài tương tự (đề + đáp số, không giải). KHÔNG Nhận dạng, KHÔNG Bẫy, không tự thêm đoạn.
  Ngoại lệ: bàn giao ghi rõ cấu trúc khác thì theo bàn giao (vd L11-B13-001, 3D: Đề → Lời giải các Bước → Bẫy, không bài tương tự).
- youtube.txt: mục "Thử sức" hỏi một biến thể của bài (vd đổi số liệu), KHÔNG ghi đáp số.
- Đề: hình lên ngay từ câu 1, không để nửa dưới màn hình trống.
- Lời giải càng chi tiết càng tốt: mỗi bước đủ 4 ý cạnh → diện tích 1 ô → số ô → u_k (bài khác: đủ các ý tương ứng).
  Phép biến đổi lặp lại (vd cạnh chia 3) phải có hoạt cảnh. Bước then chốt: phóng to, đếm từng lần ("Lần 1…8").
  Bước chỉ thay số: ghi vào chỗ trống của cảnh đang có, không mở cảnh mới.
- Công thức nhắc lại (giấy note, do_vat.giay_note): tô đỏ chỗ đổi + mũi tên + chú thích ngắn (DO được dùng cho chỗ đổi, không chỉ chỗ sai);
  áp vào bài 2 nhịp: ghi vế gốc trước, rồi mới "= kết quả". Thay giá trị: bảng biến trên / kết quả ngay dưới, so sánh và kết luận
  trên cùng màn (thu bước cũ lấy chỗ). Màu trong bàn giao quy về NAVY: hai trường hợp = VANG / NGOC.
- Quy trình: khối bàn giao → (chốt từng cảnh như mục Một tập) → -qh → ghép. Mẫu: thu-vien\manim\sua_bai_mau.py.
- Mã `L{lớp}-B{bài 2 số}-{stt 3 số}` (stt đếm riêng từng bài; ôn tập chương: `L11-C02-001`), theo bài SGK Kết nối tri thức.
  Thư mục `video\le\L{lớp}\B{bài}-{ten-bai-khong-dau}\{ma}\` (vd `video\le\L11\B07-cap-so-nhan\L11-B07-001\`; ôn chương `L11\C02-on-tap\`).
  Trong thư mục: ban-giao.tex, code {ma_gạch_dưới}.py (vd l11_b07_001.py), am-thanh\, xuat\{ma}.mp4.
- Mỗi video 1 dòng trong video\le\MUC-LUC-LE.md (nhóm theo lớp → bài): mã | tên bài | dạng | trạng thái | link đăng.
- Không đưa tên HS, lớp, trường vào file hay lời đọc (cần thì gọi "một bạn").

## Short giới thiệu + thumbnail (cho video lẻ đã xong; thầy chốt 2026-12-09, mẫu: L11-B13-001\short\)
- Short: thư mục {ma}\short\ (am-thanh\ riêng, không trùng cau_NN của video đầy đủ); short_{ma}.py import file video (hình, tọa độ),
  ghi đè khung dọc 1080×1920 (đọc config.pixel_height TRƯỚC import), LoiDoc.thu_muc = short\am-thanh, thoi_luong_tam = {}.
- Bố cục: đề trên (x −3,5 → 2,85, mép trên FH/2 − 1,45: né hàng nút ‹/kính lúp), hình dưới (x −3,0 → 2,5), ~50 s < 1 phút.
  Điện thoại cắt ≈ 0,4 mép trái, ≈ 0,33 mép phải. Watermark: 2 chữ nhỏ (cao 6) dọc mép phải, mép x = 3,6, ở y = ±FH/4.
- Nhịp 9 câu: móc (câu hỏi) → tóm đề → điểm/mặt đề cho → dựng thiết diện → xoay 1 vòng suốt 2 câu (số đo ẩn khi xoay)
  → gợi ý hướng làm → "Bạn tính ra bao nhiêu? Bình luận" → "Lời giải chi tiết ở video liên kết bên dưới" + mũi tên. KHÔNG nói đáp số.
- Đăng: gắn "Video liên quan" → video đầy đủ (vị trí link YouTube tự đặt, không chỉnh được). short\youtube.txt có #shorts.
- Thumbnail (ngang 1920×1080 + dọc cho Short): CHỈ tên bài toán (không "Toán 11 · Bài n", không tên bài) to, đậm, chuyển sắc
  DO → CAM5 → VANG; khung VANG "… = ? m²"; hình phóng to, bớt nhãn điểm phụ, đối tượng chính tô CAM→VANG, mặt liên quan TEAL.
  Code thumbnail_*.py cạnh file video (ngang) / trong short\ (dọc): `-qh -s`, ảnh vào xuat\thumbnail-{ma}[-short].png.

## Hình không gian (3D, ThreeDScene) — từ 12/2026
| Kiểu | Khung | Dùng cho |
|---|---|---|
| khong-gian-ngang | 16:9, 1920×1080 | MẶC ĐỊNH cho mọi video 3D (cần chỗ cho hình + lời giải); lý thuyết, bài dài |
| khong-gian-doc | 9:16 như cũ | hiếm: chỉ bài 3D rất ngắn, đơn giản, cho Shorts |
- Video 3D làm dạng NGANG, trừ khi tôi nói rõ làm dọc. Mẫu ngang: video\thu\THU-3D-002\.
- Ngang: đề trải ngang trên cùng; lời giải bên trái ~45%; hình bên phải ~55%.
- PHONG CÁCH MẪU 5 (thầy chốt 2026-12-09, số đo mau\mau_5-do-dac.md; code: thu-vien\manim\phong_cach_mau5.py, cảnh dùng @mau5):
  nền #131B24; chỉ lưới trong mặt đáy, KHÔNG sàn lưới rộng bên ngoài (thầy bỏ 2026-12-09); có phối cảnh (FOCAL 14); hình to (cao ~5 đơn vị);
  nét cạnh 2,1, khuất 1,75; chấm cam #D89848 r 0,045 + quầng (thầy giảm từ 3,5 / 0,08 ngày 2026-12-09: dày, to); nhãn đỉnh máy chữ nét thường (không đậm, thầy bỏ 2026-12-09) cao 0,29; chữ trình bày cỡ 38;
  đề mục vàng #F0D838 căn giữa + gạch chân mờ hai đầu; KHÔNG viên thuốc.
  MÀU CHỮ theo mẫu 6 (mau\mau6.mp4, thầy chốt 2026-12-09; teal chữ "xấu", bỏ): thân chữ trắng; nhãn ý ("Đường thứ nhất:",
  "Ví dụ 1.") đậm chuyển sắc từng chữ #F06050 → #F0B040 → #F0E030; chữ trọng tâm đậm vàng #F0D838. Teal chỉ cho đường trên hình.
  Code: phong_cach_mau5.nhan6, dong6 (nhan_y teal chỉ còn cho Cảnh 2, 3 đã chốt của L11-B24-003).
  Mục dưới mâu thuẫn với dòng này → dòng này thắng.
- Mặt đáy dùng lưới ô mờ (luoi_day), luôn hiện.
- Đáy vẽ kiểu SGK (cạnh trước nằm ngang, cạnh khuất đứt); đề không nói đáy đặc biệt thì vẽ tứ giác thường;
  nhãn điểm đáy và nhãn phụ đặt dưới đáy. Góc nhìn chính CHIẾU SONG SONG (hinh_3d.CameraXien), không phối cảnh:
  đáy bình hành/vuông phải ra hình bình hành như SGK. Tôi gửi ảnh hình → đo tọa độ điểm trên ảnh, khớp camera theo ảnh
  (hinh_3d.khop_anh) trước khi tự chọn góc; nhãn đè thì đặt hướng nhãn riêng từng điểm.
- Màu (mẫu mau\20261208-0105-07… + L11-B24-001): HÌNH — mọi đường, chấm, nhãn TRẮNG, tên điểm/đường/mặt chữ ĐỨNG;
  lời/dòng chữ nhắc đường nào → đúng lúc đó đường ấy TEAL #68D0B8 (hinh_3d.doi_mau; trước 12/2026 đỏ hồng), nhắc mặt nào → mặt đó cyan (hinh_3d.mat_noi);
  sang ý mới: trả về trắng, bỏ mặt cũ; không màu nào khác trên hình. CHỮ — lời giải, lý thuyết, ghi nhớ TRẮNG hết (nhấn ý
  bằng hình); màu chỉ ở đề mục (A./B. chuyển DO→VANG, 1./2. NGOC), chữ "Ví dụ n." VANG, khung VANG cho định nghĩa/kết quả,
  dấu ✓ NGOC. KHÔNG viên thuốc. Nhấn chữ: chỉ đổi màu chính chữ/công thức, không đổi màu nền hay vật chứa chữ.
- Chữ hiện bằng hien() (trượt mượt từng ký tự, phong_cach_mau5.hien), không dùng Write.
- Dựng hình đúng thứ tự vẽ tay: điểm → đường xuất phát từ điểm đó → chân đường.
- Hình đã vẽ xong thì GIỮ góc nhìn ban đầu suốt bài (HS luyện theo đúng góc đó): không quay sang hướng khác;
  đường bị co/khuất thì chỉ nhích nhẹ (θ vài độ, nhìn cao hơn chút) hoặc lột bớt hình. Nhìn từ trên xuống chỉ khi tôi yêu cầu,
  TRỪ một trường hợp: chân đường vuông góc rơi vào điểm đặc biệt (trung điểm, tâm) → có hoạt cảnh nhìn từ trên giải thích
  cặn kẽ vì sao (cạnh bằng nhau + vạch bằng, đường cao = trung tuyến…), xong quay về ĐÚNG góc cũ.
- Bài nhiều ví dụ cùng phương pháp: mỗi ví dụ/câu mở bằng NHẬN DẠNG (vd "chân đường cao + mặt bên → kẻ hai đường",
  giao tuyến → đường thứ nhất). Sơ đồ cây: mỗi phần dựng lại TỪ ĐẦU từng tầng (không "chỉ đổi tên"); mũi tên hướng LÊN,
  không khoanh, không ngoặc; lời giải có dòng "Mà AH ⊂ (…) ⇒ BC ⊥ AH"; câu chốt hiện chậm, ngả màu.
- Cảnh Ghi nhớ: NGẮN, CHỈ CHỮ (3–4 dòng, 1–2 câu đọc), không sơ đồ, không hình; nhắc lại cách làm.
- Video 3D dài: cảnh thay đổi lớn → dựng câm cho tôi xem bố cục TRƯỚC khi tạo giọng (tránh tạo rồi bỏ).
  youtube.txt: mốc chương lấy từ mốc thật sau bản -qh (`render.ps1 … -chuong`), không ước lượng.
- Cấu trúc bài lý thuyết: thẻ tiêu đề = tên phần to chuyển sắc + gạch chân mờ + danh sách dạng (đã học: ✓ mờ; đang học:
  ngả màu chuyển sắc), KHÔNG chương, KHÔNG tác giả → A. Lý thuyết (1., 2.: định nghĩa đóng khung) → B. Bài tập
  (Ví dụ 1, 2…) → Ghi nhớ.
- Cách giảng + nhấn mạnh 3D (video mẫu 3, 4): ĐỌC ghi-chu\giang-3d.md trước khi viết lời đọc/kịch bản 3D. Tóm tắt:
  nói tới đâu hình sáng tới đó (đường, mặt, quầng điểm, cung góc); đối tượng đề bài giữ màu nhấn suốt bài; đi qua hướng
  sai dễ nghĩ rồi chỉ vì sao sai; hỏi người xem + đếm ngược; chữ trên màn chỉ ghi ý trọng tâm, giải thích để ở lời.
  Trước khi gọi tên một đường, nói nó là gì theo khái niệm đã học (vd "giao tuyến của mặt bên với mặt đáy").
  Câu chốt nhắc lại CÁCH LÀM, không nhắc lại tên gọi.
- Đề bài 3D ngang: Tex minipage căn đều hai bên; chỉ chữ "Đề bài." VANG (không ngoặc []), phần đề còn lại TRẮNG.
- Nhãn điểm: điểm chưa nhắc tới thì ẩn nhãn, hiện lại đúng câu nhắc; điểm dựng thêm có chấm + nhãn ngay lúc dựng;
  điểm cùng vai trò thì nhãn cùng kiểu. Mỗi bước chỉ giữ các mặt/cạnh đang dùng (lột bớt hình), bước sau trả lại.
- Nhìn thẳng một mặt (trải phẳng): nhãn số đo nằm ngang (góc 0°), kết quả đặt giữa hình, màu VANG.
- Câu chốt đóng khung không chen dưới cột chữ đã kín: đưa lên vùng hình, khung không chạm chữ khác.
- Ngang — vùng an toàn: chừa 10% đáy (thanh điều khiển YouTube); chữ mờ (watermark) không đè lên hình
  → watermark() tự sang mép TRÁI khi khung ngang (chiếm x < −6,2), cột lời giải bắt đầu từ x ≈ −6,1.
- Dọc: theo vùng an toàn chung của kênh (mục Chung).
- Hai kiểu dùng chung hàm vẽ hình trong thu-vien\manim\ (hinh_3d.py), chỉ khác bố cục.
- Video ngang có thể xuất slide (manim-slides) để giảng trên lớp, không cần lồng tiếng.
- Khối bàn giao 3D chỉ mô tả vị trí đỉnh theo hình SGK (vd A sau-trái, B sau-phải…). Code TỰ đặt tọa độ và TỰ tính
  điểm phụ (H, I, trung điểm, hình chiếu…) bằng hàm (hinh_3d.chieu_diem…), không nhập tay số đã tính.
- Kiểm chiều đặt tên đỉnh (nhìn từ trên, xuôi/ngược kim đồng hồ) khớp hình SGK trước khi chọn góc camera: lệch là ảnh gương, xoay không sửa được.
- Thư viện: thu-vien\manim\hinh_3d.py; bài học 3D: ghi-chu\bai-hoc.md mục "Hình 3D". Clip thử: THU-3D-001 (dọc), THU-3D-002 (ngang).

## Hình phẳng (2D, lớp 9 đường tròn…) — từ 12/2026
- Vẽ bằng thu-vien\manim\hinh_phang.py (Diem, doan, duong_tron, cung, goc_vuong); tính giao điểm/tiếp điểm/tâm bằng
  extra_hinhhocphang (bán kính: ban_kinh(c), không dùng c.radius). Mẫu: video\thu\THU-2D-001\.
- Điểm, nhãn, nét, nền giống hình 3D mẫu 5 (chấm cam + quầng nhẹ, nhãn máy chữ nét thường cao 0,29, nét 2,1, nền #131B24).
- Nhắc tới điểm → quầng sáng ĐỎ quanh điểm; nhắc tới đoạn/đường tròn/cung → quầng đỏ dọc nét (sang / tat / chi_sang),
  thầy chốt 2026-12-10. Mỗi lúc chỉ sáng vật đang nói tới; sang ý mới thì tắt. Quầng = nhiều lớp mờ dần, không thấy viền;
  quầng nhẹ ở mọi chấm cũng vậy. Màu khác: mau="vang"/"ngoc"/… (bảng QUANG_MAU).
  Nhắc tới tam giác/mặt → sáng mọi đỉnh + mọi cạnh cùng màu + tô mờ trong: HinhSang (2D) / HinhSang3 (3D), dùng chung sang/tat.
  Nhắc tới góc → quạt tô + cung cùng màu + quầng dọc cung: GocSang (2D) / GocSang3 (3D); góc vuông tự ra ô vuông;
  góc bằng nhau: cùng màu + cùng số cung (so_cung), hai góc sát nhau thêm vạch (vach=1) để tách.
- CHỨNG MINH (thầy chốt 2026-12-10, cả 2D lẫn 3D): lời đọc hoặc dòng chữ nhắc tới điểm, đường, tam giác, góc nào thì cái đó PHẢI
  sáng, đúng lúc nhắc — không bỏ sót (vd "Xét △KBD và △FCD có" → sáng hai tam giác; "Ta có OB = OC" → sáng OB, OC).
  Hết hoạt cảnh của dòng/bước đó → tat() trả hình về bình thường rồi mới sang dòng sau.
- Lời đọc video ôn thi Toán 9 (đường tròn, tứ giác nội tiếp…): ĐỌC ghi-chu\giang-on-thi-9.md trước khi viết loi-doc.txt.
- Lớp 9 (giữa HK1), 4 điểm cùng thuộc đường tròn: dùng TRUNG TUYẾN ỨNG VỚI CẠNH HUYỀN (hai tam giác vuông chung cạnh huyền,
  I trung điểm → IA = IB = IO = IC), KHÔNG dùng "nhìn dưới góc vuông"/"đường tròn đường kính" như có sẵn (thầy chốt 2026-12-11).
  Góc vuông đỉnh trên đường tròn chắn đường kính thì dùng "góc nội tiếp chắn nửa đường tròn". Bài dạy thời điểm khác: hỏi tôi.
- Lớp 9: HS CHƯA HỌC HỆ THỨC LƯỢNG trong tam giác vuông (thầy chốt 2026-12-16) → không dùng AB² = AE·AD, BH·OA = OB·AB… như
  có sẵn; chứng minh hai tam giác đồng dạng (g.g: góc chung + góc vuông) → tỉ số → suy ra đẳng thức. Xét đồng dạng: chỉ sáng
  CẶP GÓC (góc chung vàng, góc vuông ngọc), không tô hai tam giác. Pythagore vẫn dùng bình thường.
  Trình bày đồng dạng (thầy 2026-12-16): "Xét △… và △… có:" → MỖI YẾU TỐ MỘT DÒNG kèm lý do (góc chung / góc = góc = 90°
  (…⊥…)) → "⇒ △… ∽ △… (g.g)" → tỉ số. Không gộp hai yếu tố chung một dòng, không bỏ bước liệt kê.
- Sơ đồ tư duy câu c có NHIỀU NHÁNH (vd chu vi + diện tích): MỖI NHÁNH MỘT TRANG (thầy 2026-12-16: hai nhánh chung một
  trang chữ quá nhỏ), chữ nút cỡ ~30, lý do ngắn; nhánh sau ghi rõ đại lượng lấy từ nhánh trước trong khung dữ kiện.
- NHÃN ĐIỂM KHÔNG ĐƯỢC CHẠM NÉT (thầy 2026-12-16, rất quan trọng): cuối hàm dựng hình gọi hinh_phang.dat_nhan_toi_uu(điểm,
  ĐỦ MỌI NÉT có thể hiện ở giai đoạn đó — đoạn, đường tròn, nét đứt, ô vuông góc, vạch bằng); giai đoạn khác nét (câu a có (I),
  câu c có đường phụ) thì dựng hình riêng với bộ nét riêng. Trước khi dựng: chạy kiem_nhan (vd kiem_nhan_002.py) phải
  0 lỗi, rồi soát lại trên ảnh ghép. KHÔNG đặt hướng nhãn bằng tay, không dùng nhan_tranh với danh sách nét thiếu.
  Nhãn còn phải RÕ LÀ CỦA điểm mình: không gần điểm khác, không gần GIAO ĐIỂM KHÔNG TÊN của hai nét (thầy: "tưởng H là giao
  của BE với OA") — dat_nhan_toi_uu/kiem_nhan đã tính cả giao điểm không tên; chỗ quá chật thì chữ nhãn tự thu 88%/78%.
- Chứng minh TIẾP TUYẾN (thầy 2026-12-17): kết luận đủ HAI ý cả trên màn lẫn lời đọc — "MC ⊥ OC tại C" VÀ "C ∈ (O)"
  ⇒ MC là tiếp tuyến. Câu đọc có "bằng chín mươi độ" sau một vế dài dễ bị giọng nuốt: tách thành câu riêng ("Mà góc … bằng chín mươi độ").
- ĐƯỜNG KÍNH CHO SẴN trong đề (vd "đường kính AB") → vẽ NẰM NGANG (thầy 2026-12-17), A trái B phải, dù hình thành cao/dẹt.
- Ưu tiên DỄ NHÌN (thầy 2026-12-16): hình TO hết mức trong vùng an toàn (không xoay hình khác đề, vd OA vẫn nằm ngang);
  không thu nhỏ hình khi dựng sơ đồ nếu sơ đồ đặt dưới vẫn vừa (đo trước); chữ lời giải/sơ đồ chia NHIỀU TRANG thoải mái.
- MỌI câu c (thầy chốt 2026-12-14): vẽ đủ hình trước (cả đường phụ) → SƠ ĐỒ TƯ DUY phân tích ngược từ điều cần tìm về dữ kiện
  (dựng từng tầng, mũi tên hướng LÊN, không khoanh, không ngoặc) → rồi mới giải (đi theo sơ đồ từ dưới lên).
- TOÀN BỘ bài lớp 9 (thầy chốt 2026-12-10): video chính KHỔ NGANG 1920×1080 (bố cục ngang như 3D: đề trên, lời giải trái,
  hình phải; vùng an toàn ngang) + một Short dọc dẫn link về video chính (theo mục "Short giới thiệu + thumbnail").
  Lưu như video lẻ: video\le\L9\B{bài}-{ten-bai}\L9-B{bài}-{stt}\ (SGK KNTT); 5 video mẫu dọc trong mau\ chỉ để học cách dùng từ.
- Áp cả cho video 3D MỚI (2026-12-10): Chop(..., mem=True) + sang3 / tat3 / chi_sang3 trong hinh_3d (mẫu video\thu\THU-3D-003\).
  Video 3D đã xong giữ kiểu cũ (quang_sang, Chop.sang, doi_mau). Đường teal kiểu cũ: sang3(..., mau="ngoc", doi_net=True).

## Ghi chú (đọc khi cần)
- ghi-chu\may.md — khi lỗi cài đặt / đổi máy / phiên bản.
- ghi-chu\giong.md — khi tạo giọng gặp lỗi hoặc đổi giọng/gói (cờ, khóa .env, credit, cách đọc chữ).
- ghi-chu\bai-hoc.md — khi gặp lỗi lạ, hoặc khi tôi hỏi "vì sao có quy tắc này". Thông số phong cách đầy đủ: docstring + hằng của phong_cach_navy.py.
