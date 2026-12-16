# Mục lục thư viện Manim (TỰ SINH bằng tao_muc_luc.py — đừng sửa tay)
Đọc file này trước; chỉ mở mã nguồn của hàm cần xem chi tiết.

## phong_cach_navy.py — Phong cách NAVY cho chuỗi Xác suất 10–12 (quy ước đầy đủ: docstring đầu file này).
  Hằng: NEN, THE, VANG, NGOC, DO, TRANG, XAM, SANG, FONT_SO, RONG_KY_TU_SO, VIEN, PX_MOI_DON_VI, OPACITY_LUOI, TG_HIEN, TI_LE_NAY, LECH_HIEN, TG_SO_CHAY, TAM_X, Y_TIEU_DE, Y_PHEP_TINH, DAY_AN_TOAN, KHE_TOI_THIEU, RONG_AN_TOAN
- nen_navy(trai=-8, phai=28, duoi=-14, tren=14, tam_sang=((0, 0),)) — Lưới ô rất mờ phủ rộng (để camera lia/zoom vẫn thấy nền) + quầng sáng ở các tâm.
- gan_vao_khung(scene, mob) — Giữ mob đứng yên trên màn hình khi camera (MovingCameraScene) lia/zoom.
- dung_nen_navy(scene, tam_sang=((0, 0),), **kw) — Đặt màu nền, lưới, quầng sáng và watermark bám khung. Trả về (nen, wm).
- mo_canh_navy(scene, khung=(0,), thu=False) — Mở một cảnh (file chia Canh1…CanhN): nền NAVY + watermark, quầng sáng ở các khung x trong `khung`
- tieu_de_navy(truoc, nhan, sau='', font_size=54, x=None) — Chữ trắng đậm, MỘT từ nhấn nghiêng vàng, không khung đỏ. vd tieu_de_navy("Một dự án", "khổng lồ").
- vua_rong(mob, toi_da=RONG_AN_TOAN) — Thu nhỏ mob nếu rộng quá vùng an toàn (giữ nguyên nếu đã vừa).
- dat_trai(mob, x, y) — Đặt mép TRÁI của mob tại x, tâm dọc tại y (canh trái các dòng phương trình). Trả về mob.
- the_bieu_tuong(noi_dung, canh=1.4, vien=VANG, ti_le=0.72) — Thẻ vuông bo góc, nền THE, viền dày, biểu tượng (SVG/Mobject) ở giữa.
- nhan_pill(chu, nen=NGOC, mau_chu=NEN, font_size=28, dem_x=0.32, dem_y=0.16, rong_toi_da=None) — Nhãn viên thuốc: corner_radius = nửa chiều cao, chữ đậm.
- so_text(chu, font_size=96, mau=VANG) — Số/biểu thức bằng font đơn cách đậm.
- phep_tinh(*phan, font_size=90, khe=0.22) — Biểu thức đơn cách, tô màu từng phần (màu số = màu cụm hình tương ứng).
- so_mu(co_so, mu, font_size=80, mau=VANG) — Lũy thừa đơn cách: so_mu("10", "6") → 10⁶. m[0] là cơ số (dùng canh hàng), m[1] là số mũ.
- hang_so(*phan, khe=0.2) — Xếp một hàng phép tính gồm so_text / so_mu; canh giữa theo cơ số (không theo số mũ).
- ho_doan_hop(p, q, hop, so_diem=80) — Khoảng hở (đơn vị khung) giữa đoạn thẳng p–q và hộp (x0, x1, y0, y1) trên mặt phẳng màn hình; 0 = chạm/cắt.
- kiem_chong(khe=KHE_TOI_THIEU, khe_duong=0.05, **vat) — In cảnh báo các cặp vật đè / sát nhau hơn `khe` (theo khung chữ nhật bao). Gọi trước doc()/play.
- kiem_le(cam_x=0, rong=8, **vat) — In cảnh báo vật lố ra ngoài vùng an toàn NGANG (bị cắt hai bên / cột nút che) khi camera ở tâm x = cam_x,
- SoChay(bat_dau=0, font_size=96, mau=VANG, nhan=None, **kw) — Số chạy (CHỈ khi đang đếm vật hiện ra, TG_SO_CHAY): ValueTracker + Text đơn cách. Dời/scale cả nhóm bình thường. · .chay_den()
- so_chay(bat_dau=0, **kw) — Viết tắt của SoChay(...).
- VongTienDo(tong, ban_kinh=0.55, mau=NGOC, font_size=56, mau_so=None, chu=None, **kw) — Vòng tròn NGOC có số ở giữa; v.chay_den(k) tô vòng tới k/tong và đếm số theo. · .chay_den()
- vong_tien_do(tong, **kw) — Viết tắt của VongTienDo(...).
- duong_noi(a, b, cong=0.0, mau=VANG, so_net=None, stroke_width=4) — Đường đứt nét vàng từ điểm/vật a sang b (cong ≠ 0 → cung). Hiện bằng Create.
- luoi_o(tong, cot=10, canh=0.28, khe=0.08, mau=NGOC) — Hàng/lưới ô vuông (viền) — tô dần bằng o.animate.set_fill(mau, 1).
- hien(mob, run_time=TG_HIEN, **kw) — Hiện: FadeIn + nảy nhẹ (0,9 → 1).
- hien_ket_qua(mob, cho=0.25, run_time=0.5) — Kết quả phép tính: dừng một nhịp rồi HIỆN THẲNG (không chạy số từ 0 — SoChay chỉ dùng khi đếm).
- hien_lan_luot(*mobs, lech=LECH_HIEN, moi=TG_HIEN) — Các phần tử hiện lệch nhau ~0,08 s.
- khung_bao(nhom, le=0.9, ti_le=None) — (tâm, rộng) để camera.frame ôm trọn nhom với lề `le` (đơn vị), giữ tỉ lệ khung.
- zoom_gom(scene, nhom, le=0.9, **kw) — Animation: camera lùi ra gom nhom thành bức tổng thể (chỉ khi cần chỗ viết thêm).
- lia_toi(scene, tam, rong=None, **kw) — Animation: camera lia tới tâm mới — sang ý mới chỉ lia, không zoom trang trí (rong=None giữ cỡ khung ban đầu).

## phong_cach_mau5.py — Phong cách MẪU 5 cho video 3D ngang (thầy chốt 2026-12-09; số đo: kenh-toan\mau\mau_5-do-dac.md).
  Hằng: MAU5, NEN5, TEAL5, VANG5, CAM5, CO_TB, Y_TREN5, DAI6
- ap_mau5(ns=None) — Đổi hằng + hàm hinh_3d (và namespace ns của file video) sang mẫu 5; trả bản cũ cho tra_mau5.
- tra_mau5(cu) — Trả lại thư viện như trước ap_mau5.
- mau5(construct) — Trang trí construct của cảnh: dựng trong phong cách mẫu 5 (đổi cả hằng của file video), xong trả lại.
- mo_canh5(sc, phi, theta, lech) — mo_canh_3d + nền mẫu 5 + phối cảnh.
- san_luoi(rong=18.0) — Sàn lưới rộng rất mờ (sân khấu) tới mép khung.
- hien(m, run_time=1.5) — Chữ hiện mượt (thay Write): trượt nhẹ từ phải sang + mờ dần theo từng ký tự.
- nhan_y(s, co=None) — CŨ (teal) — chỉ còn cho Cảnh 2, 3 đã chốt của L11-B24-003. Video mới dùng nhan6 (màu chữ mẫu 6).
- nhan6(s, co=None) — Nhãn ý màu chữ mẫu 6 (thầy chốt 2026-12-09): chữ đậm chuyển sắc từng chữ đỏ cam → cam → vàng (DAI6),
- dong6(*phan, nhan=None, co=None, buff=0.18) — Một dòng chữ mẫu 6: đoạn chẵn TRẮNG, đoạn lẻ = trọng tâm (tự viết \textbf{…}) màu VANG5; nhan → nhan6 đứng trước.
- he(*dong_, sau='') — Chuỗi Tex hệ { dòng1 \\ dòng2 } ⇒ kết luận (sau). Dùng: buoc(he(r"SO\perp BC", r"OI\perp BC", sau=r"\Rightarrow …")).
- de_muc_giua(s, y=Y_TREN5) — Đề mục: vàng VANG5 đậm, căn giữa khung, gạch chân trắng mờ dần hai đầu. Trả VGroup(chữ, gạch).
- ngam_mau(m, *mau, tre=6.0) — Ngả màu DẦN từng ký tự trái → phải, từ màu hiện tại sang dải chuyển sắc `mau` (mặc định DO → CAM5 → VANG).
- doi_mau_vt(*duong, mau=None, tu=None) — doi_mau an toàn trong Succession (đường chưa hiện vẫn chưa hiện): trả (vt, go) như ngam_mau.
- nhan_dam(chu, diem, huong, xa=0.34, mau=TRANG) — Nhãn đỉnh: máy chữ, cao CAO_NHAN (0,29), viền màu nền. @mau5 thay hinh_3d.nhan_dinh bằng hàm này.
- HoiKhung(s, *dong, giay=5, co=30) — Câu hỏi đóng khung VANG: huy hiệu '?' lắc qua lại phía trước, chữ hỏi giữa, vòng đếm ngược bên phải. · .vao, .dem()

## do_vat.py — Đồ vật dùng chung mọi chuỗi video (phong cách NAVY), vẽ bằng code Manim.
  Hằng: THU_MUC_SVG, GIAY, MEP_GIAY, GAP_GIAY, BANG_DINH, MUC, DO_GIAY, MUC_KQ
- bieu_tuong_svg(ten, **kw) — Nạp thu-vien\svg\<ten>.svg, giữ màu gốc. vd bieu_tuong_svg("xe-khach").
- ve_xe(gio, mau=VANG, rong=2.0, cao=0.72, font_size=30) — Vé có giờ chạy: thân THE viền màu cụm, khấc hai bên, đường đứt cuống vé, giờ NGOC đơn cách.
- cot_ve(ds_gio, mau=VANG, khe=0.2, **kw) — Cột vé xếp dọc (như bảng giờ chạy).
- dien_thoai(cao=3.6, so_cham=6) — Điện thoại màn khóa (phẳng): thân THE viền TRANG, dòng "Nhập mật khẩu", dãy chấm, bàn phím 3×4.
- o_mat_khau(so_o=6, canh=0.8, khe=0.4, mau=XAM) — Dãy ô mật khẩu (vuông bo góc, nền THE). Tô một ô: o[i].animate.set_stroke(VANG).
- chu_so_quay(o, vt, font_size=56, mau=NGOC) — Chữ số trong ô o, đổi theo ValueTracker vt (hiện int(vt) mod 10) — "cuộn" 0 → 9 khi animate vt.
- ban_phim_so(canh=0.85, khe=0.22, cot=5, font_size=40, mau=XAM) — Bàn phím chữ số 0–9 (ô vuông bo góc nền THE, chữ TRANG đơn cách), xếp lưới `cot` cột.
- giay_note(tieu, w=6.5, h=3.6) — Tờ giấy note vàng ngà (tâm gốc tọa độ): mép sậm, góc gấp dưới phải, mẩu băng dính, tiêu đề đậm MUC góc trên trái.

## xac_suat.py — Đồ nghề RIÊNG chuỗi Xác suất (phong cách NAVY). Xây dần theo tập.
- luoi_so(hang=10, cot=10, rong=0.6, cao=0.48, khe=0.06, font_size=26, mau=NGOC) — Lưới mật khẩu 2 chữ số 00..99 (hàng k = các số bắt đầu bằng k). l[k] là hàng k; mỗi ô = VGroup(khung, chữ).
- nut_cay(chu, mau=VANG, rong=0.95, cao=0.4, font_size=22) — Nút trên cây đếm: thẻ nhỏ viền màu cụm, chữ trắng. n.than để tô sáng.
- cay_ngang(nhan1, nhan2, x=(-3.0, -1.2, 1.0), y_tren=2.7, buoc=0.38, khe_nhom=0.16, mau1=VANG, mau2=NGOC, goc=None) — Cây đếm nằm ngang 2 tầng: gốc → mỗi nút tầng 1 → đủ mọi nút tầng 2 (quy tắc nhân).
- cay_khong_lap(tap, do_sau=None, x=(-3.2, -1.9, -0.6, 0.7), x_la=2.1, y_tren=2.8, buoc=0.75, khe_nhom=0.25, mau=(VANG, NGOC, TRANG), rong_nut=0.55, cao_nut=0.44, font_size=26, font_la=36) — Cây ngang xếp KHÔNG LẶP các phần tử của `tap` (chỉnh hợp / hoán vị): tầng k chỉ còn các phần tử chưa dùng.

## hinh_3d.py — Đồ nghề hình không gian (ThreeDScene, Cairo), phong cách NAVY. Xây dần theo video 3D.
  Hằng: MAU_CHAM, FONT_NHAN, Z_NHAN, Z_CANH, NET_CANH, NET_KHUAT, NET_XOAY, OPA_XOAY, NET_PHU, NET_NHAN, R_DINH, R_PHU, CO_NHAN, R_NOI, CAO_NHAN, XA_NHAN, LUOI_NEN_OPA, MAU_DUONG_NOI, MAU_MAT_NOI, OPA_MAT_NOI, MAU_VIEN_MAT, Z_QUANG_DUONG, OPA_TO3, MAT_CHOP, CANH_CHOP, PHI_TREN
- mat_noi(*diem, opa=OPA_MAT_NOI) — Mặt đang được nhắc tới (vd (SBC)): đa giác tô cyan MAU_MAT_NOI, không viền, z_index −1 (dưới mọi đường).
- doi_mau(*duong, mau=None) — Animation đổi màu đường khi lời nhắc tới (mặc định MAU_DUONG_NOI); mau=TRANG để trả về trắng.
- cham(p, phu=False, mau=MAU_CHAM) — Chấm tại điểm 3D p: đỉnh R_DINH, điểm dựng thêm (phu=True) R_PHU. Chấm phẳng (Dot) → PHẢI ghim hướng
- huong_nhan(diem, tam, tren_day=False, ngang=0.45) — Hướng đặt nhãn: điểm THUỘC MẶT ĐÁY (tren_day=True) → xuống dưới (−z) chếch ra ngoài theo phương ngang
- luoi_day(tam, rong, so_o=LUOI_SO_O, net=LUOI_NET, opa=LUOI_OPA, nen_opa=LUOI_NEN_OPA, mau=TRANG) — Mặt phẳng đáy kẻ lưới ô vuông (như video mẫu): hình vuông cạnh `rong` trong mặt z = tam[2], chia so_o × so_o ô,
- nhan_dinh(chu, diem, huong, xa=XA_NHAN, mau=TRANG) — Nhãn đỉnh: chữ máy chữ (FONT_NHAN) nét thường (KHÔNG đậm), chữ hoa cao CAO_NHAN, viền màu nền cho nổi trên nét,
- co_gian_theo_sau(scene, *vat, ban_kinh=2.0, muc=None, tam=None) — Updater: chấm ×CO_XA..×CO_GAN, nhãn 1 ± CO_NHAN theo độ sâu so với camera (ban_kinh: nửa bề dày hình,
- quang_sang(d, he_so=QUANG_R, opa=QUANG_OPA) — Quầng sáng quanh chấm d: vòng mờ bán kính he_so × chấm, cùng màu, bám theo chấm (updater). Ghim hướng như cham().
- quang_mem(d, lop=LOP_DIEM, mau=MAU_SANG) — Quầng mềm quanh chấm d (cham()): các lớp tròn mờ dần, bám theo chấm (cả khi chấm co giãn theo độ sâu).
- quang_duong(d, mau=MAU_SANG, lop=LOP_NET) — Quầng mềm dọc đường 3D (Line, DashedLine, Duong3D): các đoạn LIỀN nét to mờ dần, đầu tròn, nằm dưới đường.
- HinhSang3(*dinh, canh=(), to=OPA_TO3) — Tam giác / mặt đang được nhắc tới trong hình 3D: sáng MỌI đỉnh + MỌI cạnh cùng một màu + tô mờ bên trong.
- GocSang3(A, O, B, r=R_GOC3, so_cung=1, vuong=None, mau=None, canh=(), to=OPA_QUAT3) — Góc đang được nhắc tới trong hình 3D (vd góc SIO = GocSang3(h.ch["S"], h.ch["I"], h.ch["O"])): quạt tô + cung góc
- sang3(sc, *vat, mau=MAU_SANG, doi_net=False, run_time=0.6) — BẬT quầng cho chấm (Dot từ cham(), vd h.ch["H"]) / đường (Line, Duong3D) đang được nhắc tới.
- tat3(*vat, run_time=0.5) — TẮT quầng (và trả chấm/đường về như cũ).
- chi_sang3(sc, dang_sang, *moi, **kw) — Chuyển nhấn mạnh: tắt vật cũ không còn nhắc, bật vật mới. Trả (anim, danh sách mới) như hinh_phang.chi_sang.
- chieu_diem(P, A, B) — Hình chiếu vuông góc của điểm P lên đường thẳng AB (mảng 3 tọa độ). vd H = chieu_diem(O, S, I).
- giao(P1, u1, P2, u2) — Giao điểm hai đường thẳng ĐỒNG PHẲNG P1 + s·u1 và P2 + t·u2 (bình phương tối thiểu). vd P = giao(M, CD, A, AD).
- dien_tich(*p, k=1.0) — Diện tích đa giác phẳng (lồi, đỉnh theo thứ tự) trong không gian; k = hệ số tọa độ (1 m = k đơn vị) → kết quả m².
- chieu(sc, p) — Tọa độ MÀN HÌNH (z = 0) của điểm 3D p ở góc camera hiện tại — để đặt vật ghim màn hình đúng chỗ điểm.
- xoay_doi(sc, theta, phi, lech_moi=None) — MỘT hoạt cảnh trên theta_tracker: xoay camera tới (phi, theta) và (tùy) dời ảnh hình tới lech_moi (CameraLech).
- nhan_so(chu_, p, huong, xa=0.3, co=28, mau=TRANG) — Nhãn số đo 3D (Tex, viền nền) tại p + hướng·xa. Nhớ ghim_huong(sc, nhan) rồi FadeIn.
- nhan_man(chu_, p, co=30, mau=TRANG) — Nhãn GHIM MÀN HÌNH tại điểm màn hình p (vd chieu(sc, trung điểm) sau khi camera nhìn thẳng một mặt):
- vung_an_toan_3d(le=0.2) — (x_trai, x_phai, y_duoi, y_tren) trên màn hình theo kenh-toan\CLAUDE.md, tự nhận kiểu khung:
- kiem_khi_xoay(scene, vat, dau, cuoi, an=(), an_tu=0.5, so_mau=24, khe=0.05, vung=None, duong=None, khe_duong=0.03) — Chiếu các vật (đỉnh, nhãn 3D) ở so_mau+1 góc dọc đường xoay dau=(phi, theta) → cuoi=(phi, theta):
- kiem_nhan_duong(scene, nhan, duong, khe=0.03) — Ở góc camera HIỆN TẠI: in nhãn chạm/sát hơn `khe` một đường (nhãn vẽ DƯỚI đường → chạm là bị che).
- ghim_truoc(scene, *phan) — Ghim chữ vào màn hình nhưng CHƯA hiện (add_fixed_in_frame_mobjects tự add → gỡ ra), để tự Write cùng
- CameraLech() — ThreeDCamera dời ẢNH hình 3D trên màn hình thêm `lech_man` (đơn vị khung) SAU khi chiếu. Dùng cho khung ngang: · .project_points()
- xoay_camera(sc, theta=None, phi=None, ve=False, giu=0.15, rate_func=linear) — Hoạt cảnh xoay camera tới (phi, theta); ve=True: tới rồi giữ (giu = phần thời gian) rồi về góc cũ.
- CameraXien() — CameraLech + phép chiếu SONG SONG kiểu SGK (ma trận Q 2×3) ở góc nhìn chính: đáy bình hành ra đúng hình bình hành · .project_points()
- khop_anh(anh, D, cao_man=4.1, ten='SABCDO', goc='O', tren='S', duoi='D') — Ma trận Q (2×3) cho CameraXien: tọa độ 3D → tọa độ màn (gốc tại điểm `goc`), khớp ẢNH thầy gửi (bình phương nhỏ
- thu_phong(sc, z1) — Hoạt cảnh đổi zoom camera tới z1 (trên zoom_tracker, như xoay_camera), vd thu 0,8 khi nhìn từ trên cho đáy
- doi_lech(sc, moi) — Hoạt cảnh dời ẢNH hình (CameraLech.lech_man) tới `moi`, chạy cùng nhìn từ trên / về nghiêng.
- an_duong(sc, *duong) — Bỏ hẳn Duong3D (hoặc vật có updater đặt độ mờ) khỏi cảnh. FadeOut KHÔNG làm mờ được Duong3D vì updater đặt lại
- huong_camera(cam) — Vectơ đơn vị từ tâm hình về phía camera (theo φ, θ hiện tại).
- mat_thay(mat, tam, c) — Mặt (danh sách ≥ 3 đỉnh) của khối lồi có tâm `tam` có quay về phía camera (hướng c) không.
- Duong3D(scene, a, b, mat=None, tam=ORIGIN, net=NET_CANH, mau=TRANG, dash=0.1) — Đoạn AB của khối lồi TỰ đổi nét theo góc nhìn (updater, chạy cả khi xoay): · .khuat, .cap_nhat()
- goc_vuong_3d(dinh, P, Q, a=0.18, net=1.4, mau=TRANG) — Ký hiệu góc vuông tại `dinh` giữa hai tia dinh→P và dinh→Q (nằm trong mặt chứa hai tia).
- vach_bang(a, b, phap, so=1, dai=0.16, khe=0.06, net=1.6, mau=TRANG) — Vạch đánh dấu đoạn bằng nhau ở giữa đoạn ab: `so` vạch (1, 2, 3 cho các cặp khác nhau), vuông góc với ab
- dem_nguoc(giay=3, r=0.42, mau=TRANG) — Vòng đếm ngược (như video mẫu 4) khi hỏi người xem: vòng mờ + cung chạy hết + số giây ở giữa.
- ghim_roi_viet(scene, *phan, run_time=1.0, lech=0.0) — Chữ ghim màn hình (ThreeDScene): ghim TỪNG phần ngay trước khi Write phần đó.
- ghim_huong(sc, *vat) — Vật phẳng (chấm, nhãn, quầng) luôn quay mặt về camera; gỡ khỏi cảnh để tự FadeIn sau.
- Chop(s, sc, D_, phu='', huong_rieng=None, tren_day='ABCD', xa_rieng=None, ban_kinh=2.1, mem=False) — Hình chóp S.ABCD: cạnh tự đổi nét (Duong3D), lưới đáy, chấm, nhãn, quầng của MỌI điểm trong D_. · .duong, .diem, .sang, .canh_hien, .don_nhan, .nhin_tu_tren, .ve_nghieng()

## hinh_phang.py — Vẽ hình PHẲNG (lớp 9: đường tròn, tam giác…) cùng kiểu với hình 3D mẫu 5, có quầng sáng nhấn mạnh.
  Hằng: NEN2, MAU_CHAM2, FONT_NHAN2, CAO_NHAN2, XA_NHAN2, NET2, NET_KHUAT2, MAU_SANG, QUANG_MAU, HE_SO_OPA, R_NOI2, LOP_DIEM, LOP_NET, LOP_NHE, OPA_TO, R_GOC, KHE_CUNG, NET_CUNG, OPA_QUAT, CANH_VUONG
- lop_mo_dan(trong, ngoai, dinh, so_lop=18, mu=2.0) — Các lớp (kích thước, opacity) từ NGOÀI vào TRONG, chồng lên nhau cho độ đậm tổng giảm ĐỀU từ `dinh` (sát tâm)
- nhan_diem(chu, p, huong=UP, xa=XA_NHAN2, mau=TRANG) — Nhãn điểm máy chữ, nét thường. Hỗ trợ dấu phẩy (A', A'') và chỉ số (O_1, O_2):
- Diem(ten, p, huong=UP, phu=False, xa=XA_NHAN2, mau=MAU_CHAM2, an_nhan=False, **kw) — Điểm = quầng nhẹ + chấm cam + nhãn. Thuộc tính: .p (tọa độ), .cham, .quang_nhe, .nhan. · .dat_nhan, .nhan_tranh()
- huong_nhan_trong(p, net, rong, cao, khe=0.12, xa_min=XA_NHAN2) — (hướng, xa) đặt nhãn rộng×cao quanh điểm p sao cho KHUNG nhãn xa mọi nét nhất (thử 72 hướng × 4 mức xa).
- giao_khong_ten(vat, diem, ban_kinh=0.12) — Giao điểm giữa các ĐOẠN thẳng trong vat (Line/DashedLine) mà KHÔNG trùng điểm có tên nào (cách > ban_kinh).
- dat_nhan_toi_uu(diem, vat, khe=0.1, xa_min=XA_NHAN2, so_huong=96) — Đặt nhãn MỌI điểm cho không chạm nét nào (thầy 2026-12-16: "điểm không bị đè lên các đoạn").
- kiem_nhan(diem, vat, khe=0.08) — In nhãn nào chạm/sát (< khe) nét, chấm điểm khác hoặc nhãn khác. Trả số lỗi.
- doan(A, B, net=NET2, mau=TRANG, khuat=False) — Đoạn thẳng AB (A, B: Diem hoặc tọa độ). khuat=True → nét đứt mảnh.
- duong_thang(A, B, keo=1.0, net=NET2, mau=TRANG) — Đường thẳng qua A, B, kéo dài thêm `keo` (đơn vị) về hai phía.
- duong_tron(O, r, net=NET2, mau=TRANG) — Đường tròn tâm O bán kính r (bắt đầu vẽ từ điểm bên phải, ngược kim đồng hồ).
- cung(O, A, B, net=NET2, mau=TRANG) — Cung nhỏ AB của đường tròn tâm O (đi ngược kim đồng hồ từ A nếu cung đó nhỏ hơn nửa vòng).
- goc_vuong(dinh, P, Q, a=0.2, net=1.4, mau=TRANG) — Ký hiệu góc vuông tại `dinh` (giữa tia dinh→P và dinh→Q).
- mat(*diem, mau=TRANG, opa=0.12) — Miền tô (tam giác, hình quạt…) nằm dưới mọi nét.
- mau_quang(mau) — Tên màu trong QUANG_MAU ("do", "vang"…) hoặc màu Manim → (màu, hệ số opacity).
- quang_diem(d, mau=MAU_SANG) — Quầng đỏ quanh một điểm: các lớp tròn mờ dần ra ngoài, giữa chói, không viền. Bám theo chấm nếu chấm di chuyển.
- quang_net(vat, mau=MAU_SANG) — Quầng đỏ dọc một nét (Line, DashedLine, Circle, Arc, đa giác…): các bản sao nét to, mờ dần, nằm DƯỚI nét.
- HinhSang(*dinh, canh=(), to=OPA_TO) — Tam giác / đa giác đang được nhắc tới: sáng MỌI đỉnh + MỌI cạnh cùng một màu + tô mờ bên trong.
- goc_giua(A, O, B) — (góc bắt đầu, góc quay có dấu) của góc AOB (luôn ≤ 180°), đo từ tia OA sang tia OB.
- GocSang(A, O, B, r=R_GOC, so_cung=1, vach=0, vuong=None, mau=None, canh=(), to=OPA_QUAT) — Góc đang được nhắc tới (vd góc BKD = GocSang(B, K, D)): quạt tô màu + cung góc cùng màu + quầng mềm dọc cung.
- sang(*vat, mau=MAU_SANG, doi_net=False, run_time=0.6) — Animation BẬT quầng sáng cho các điểm (Diem) / nét đang được nhắc tới. Dùng: self.play(*sang(A, doan_AB)).
- tat(*vat, run_time=0.5) — Animation TẮT quầng (và trả nét/chấm về như cũ). Dùng: self.play(*tat(A, doan_AB)).
- chi_sang(dang_sang, *moi, **kw) — Chuyển nhấn mạnh: tắt các vật trong `dang_sang` không còn nhắc, bật các vật `moi`. Trả (anim, danh sách mới).

## bo_cuc_ngang.py — Bố cục video NGANG 16:9 (khong-gian-ngang): chữ cột trái, hình 3D bên phải, đề trải ngang trên cùng.
  Hằng: Y_DAY, X_COT, X_CHIA, RONG_COT, VUNG_HINH, CO, FOCAL, KY_TU_MOI_GIAY, MA_MAU
- cau_hinh_ngang(file_code) — Gọi đầu file video ngang: khung 1920×1080 khi -qh (nháp -ql 480×270, có cache), media ở C:
- chu(s, co=CO, dam=False, mau=TRANG) — Tex có tô màu theo đánh dấu [d:..] [c:..] [v:..] [n:..]. Phần còn lại màu `mau`.
- trang(s) — Bỏ đánh dấu màu [d:..] [c:..] [v:..] [n:..] → chữ trắng.
- de_muc(s, co=40) — Đề mục phần (A., B.): đậm, chuyển màu DO → VANG như video mẫu.
- vien_thuoc(s, nen=VANG, co=32) — Viên thuốc: nền màu `nen`, chữ NEN đậm (dạng toán, bước).
- buoc(*hang, co=CO) — Một bước lời giải = 1–2 hàng ngắn (≤ ~40 ký tự ở cỡ 30, cột 5,5 đơn vị). Chữ TRẮNG hết (bỏ đánh dấu màu).
- cot(*dong, tren, buff=0.3, x=X_COT, rong=RONG_COT) — Xếp các dòng thành cột trái, mép trên tại y = tren. Quá rộng → in cảnh báo và thu nhỏ.
- khung_kq(m) — Khung VANG quanh định nghĩa / kết quả.
- dat_de(*dong, co=28) — Khối đề trên cùng + gạch ngang. Trả về (de, gach, y_tren_cot).
- khoi_de(phan, nhan='\\textbf{Đề bài.}', co=28, rong='44em') — Đề 3D ngang (thầy chốt L11-B13-001): MỘT Tex minipage căn đều hai bên, chỉ nhãn "Đề bài." VANG, còn lại TRẮNG.
- hoi_dem(sc, hoi, giay=6) — Câu hỏi `hoi` (đã hiện ở cột trái) + vòng đếm ngược ngay dưới; hết giờ cả hai biến mất.
- mo_canh_3d(sc, phi, theta, lech) — Mở cảnh 3D ngang (scene dùng camera_class=CameraLech): nền NEN, góc camera, dời ảnh hình `lech`, watermark trái.
- xoa_het(sc, run_time=0.6) — Hết đoạn: mờ hết mọi thứ trừ watermark (cảnh sau mở từ màn trống).
- xoay_qua_lai(sc, theta=None, phi=None) — Camera tới (phi, theta) rồi về góc cũ (hinh_3d.xoay_camera, ve=True).

## loi_doc.py — Cho lời đọc (file âm thanh từng câu) TỰ CANH THỜI GIAN cảnh Manim.
  Hằng: NGHI_CAU, NGHI_MUC, NGHI_HOI, NGHI_CANH, _DE_MUC, _DAU_NGHI
- LoiDoc() —  · .file, .co_file, .do_dai, .chu, .nghi_tay()
- tach_nghi(chu) — '… chữ [nghi:2.5]' → ('… chữ', 2.5); không có dấu → (chữ, None). tao_giong.py dùng hàm này
- nghi_sau(so) — Khoảng lặng sau câu `so`, theo loi-doc.txt (thứ tự ưu tiên):
- nghi_canh(scene, giay=NGHI_CANH) — Cuối cảnh: chờ sao cho từ lúc hết tiếng câu cuối tới hết cảnh đủ `giay` (không cộng dồn với nghỉ sau câu).
- doc(scene, so, *hieu_ung, ti_le=0.7, toi_da=3.0, nghi=None, **kwargs) — Phát câu đọc số `so` và chạy các hiệu ứng vừa trong thời gian câu đó.
- ghep_nghe_thu(ra=None, nghi=0.4, tu=1, den=None) — Ghép các câu đọc (theo LoiDoc.thu_muc / mau_ten) thành 1 file nghe thử, mỗi câu cách nhau `nghi` giây.
- bang_do_dai(tu=1, den=None) — In bảng độ dài từng câu (để lên kịch bản). Chạy: python -c "from loi_doc import *; bang_do_dai()"

## bo_cuc_doc.py — Bố cục video dọc 9:16 theo phong cách Trần Quang Hùng.
  Hằng: VUNG_CHE
- watermark(chu='Trần Quang Hùng', font='Chaniago', ben=None) — Watermark chữ dọc, rất mờ, nằm dưới mọi thứ. Khung dọc 9:16: mép PHẢI (sau cột nút).
- tieu_de(lop='TOÁN 9', ten='Ôn tập thi Tuyển sinh 10', font='Chaniago', font_size=34) — Tiêu đề: khung đỏ bo góc quanh tên lớp + tên bài màu RED_A có gạch chân MAROON_A.
- gioi_han_an_toan(tieu_de_obj=None, nen_tang='tiktok', khoang_cach=0.4) — Trả về (tren, duoi, trai, phai): khung chữ nhật an toàn cho nội dung chính.
- dat_trong_vung_an_toan(noi_dung, tieu_de_obj=None, nen_tang='tiktok', can_giua_doc=True) — Thu nhỏ (chỉ khi cần) và dời noi_dung vào vùng an toàn.
- khung_vung_an_toan(nen_tang='tiktok') — Tô đỏ mờ các vùng bị giao diện ứng dụng che — chỉ dùng khi làm thử.

## trich_khung.py — Kiểm hình rẻ: trích vài khung từ video, thu nhỏ, GHÉP thành 1 ảnh để xem một lần.
  Hằng: TI_LE, RONG_TOI_DA, MOI_HANG
- trich(src, out, moc) — Trích khung tại các mốc giây `moc` từ video src → out\k_<giây>.png (40%) + out\ghep.png.

## khung_tiktok.py — Khung nền video DỌC 9:16 cho TikTok (2026-12-11, theo ảnh khung mẫu thầy gửi; ảnh xem: nhan-dien\khung-tiktok-xem-truoc.png):
  Hằng: NEN_TT, LUOI_TT, QUANG_TT, CAM_TT, CHU_TT, VIEN_TT, FONT_TT, O_LUOI, LUOI_OPA, MU_TREN, MU_DUOI, MU_PHAI_X, MU_PHAI_TU_Y, DAY_TT, X_TRAI_AN_TOAN, DEM
- nen_tiktok(rong=RONG_TT, cao=CAO_TT) — Nền: màu NEN_TT + lưới ô vuông mờ + quầng sáng mềm giữa màn. Nằm dưới mọi thứ (z −10).
- vien_lop(lop=9, co=40) — Viên viền mờ bo tròn, nền tối trong suốt, chữ đậm "LỚP n" (chỉ ghi lớp).
- ten_kenh(ten='CƯỜNG DẠY TOÁN', co=46) — Tên kênh chữ trắng đậm.
- khung_tiktok(lop=9, ten='CƯỜNG DẠY TOÁN', rong=RONG_TT, cao=CAO_TT) — Cả khung: VGroup(nen, vien_lop, ten_kenh), đặt né mọi điểm mù TikTok:
- vung_noi_dung(khung=None, cao=CAO_TT) — (x0, x1, y0, y1) — vùng đặt nội dung bài: x ∈ [−3,0 ; 2,5], y từ dưới viên lớp xuống trên tên kênh (hở 0,3).
- ten_xuong_day(khung, cao=None, co=38, rt=0.8) — Lúc BẮT ĐẦU GIẢI (thầy 2026-12-11): tên kênh thu nhỏ, trượt xuống góc dưới trái (trong vùng mô tả TikTok,
- vung_giai(cao=None) — (x0, x1, y0, y1) — vùng nội dung khi tên kênh đã xuống đáy (ten_xuong_day): đáy = mép vùng mô tả + 0,15;
- diem_mu_tiktok(rong=RONG_TT, cao=CAO_TT, mau=RED, opa=0.28) — CHỈ ĐỂ KIỂM: tô các điểm mù TikTok (trên, dưới, cột nút phải, hai mép cắt) + viền vùng nội dung (xanh).
- dung_khung_tiktok(scene, lop=9, ten='CƯỜNG DẠY TOÁN') — Đặt khung vào cảnh (nằm dưới mọi nội dung). Trả về khung.

## manim_ultils.py — 
  ir, TransformByGlyphMap, search_shape_in_text, search_shapes_in_text, group_shapes_in_text, colorize_similar_tex, all_sizes_symbol

## extra_hinhhocphang.py — 
  get_lines_intersection, get_divided_point, get_parallel_line, get_perpendicular_line, get_projection_on_line, reflect_point_about_line, get_centroid, get_projection_point, get_altitude_foot_points, get_orthocenter, calculate_side_lengths, calculate_angles, get_circumcenter, get_circumcenter_radius, get_angle_bisectors, get_incenter, get_incircle_radius, calculate_semi_perimeter, get_excenter, get_excircle_radius, ban_kinh, get_point_on_circle, get_tangent_direction_point, get_tangent_points_to_circle, get_line_circle_intersections, get_circle_circle_intersections, DotWithLabel, EqualLineMarker, LinearValueTable, QuadraticValueTable, create_polygon, AngleWithSector, ArcWithColor, EllipseWithDash, Diagram, ParallelMaker, AngleWithSector1

## Công cụ dòng lệnh / mẫu (xem phần đầu file để biết cách chạy)
- kiem_render.py — Một lệnh cho mỗi vòng kiểm: render Manim → lọc log → trích khung lúc cảnh ĐỨNG YÊN của các câu → 1 ảnh ghép.
- tao_muc_luc.py — Sinh MUC-LUC.md: danh sách hàm/lớp/hằng của thư viện Manim (đọc ~70 dòng thay vì ~2000 dòng code).
- xs_mau.py — MẪU tập KIẾN THỨC chuỗi Xác suất (NAVY), 6 cảnh Canh1…Canh6 (móc → chuyện → lật mở → giải mã → khái niệm → bài học).
- xs_chua_bai_mau.py — MẪU tập CHỮA BÀI chuỗi Xác suất (NAVY), 5 cảnh Canh1…Canh5 (đề → nhận dạng → giải → bẫy → tự luyện).
- sua_bai_mau.py — MẪU video lẻ SỬA BÀI (NAVY), 3 cảnh: Canh1 Đề → Canh2 Lời giải → Canh3 Bài tương tự. Dùng: chép sang video\le\L11\B07-ten-bai\L11-B07-001\l11_b07_001.py.
- kenh-toan\render.ps1 — Một lệnh mỗi vòng kiểm: render Manim → lọc log (chỉ [kiem_chong], lỗi, đường dẫn) → ảnh ghép khung lúc cảnh ĐỨNG YÊN của các câu (mốc thật do doc() ghi).
- kenh-toan\tach_cau.py — Tách MỘT file audio cả bài (giọng AI bất kỳ, thầy gửi) thành từng câu am-thanh\cau_NN.mp3 khớp loi-doc.txt.
- kenh-toan\tao_giong.py — Tạo giọng đọc một tập bằng API ElevenLabs: am-thanh\loi-doc.txt → từng file mp3 đúng chỗ LoiDoc đọc.
