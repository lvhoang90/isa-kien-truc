# PCCC, nghiệm thu, hoàn công: cách dùng và căn cứ

Tra ngày 01/01/2027. Mở lại văn bản gốc và kiểm hiệu lực tại ngày làm: nhóm văn bản này đổi nhiều trong năm 2026.

## Làm được và không làm được
- Làm được: soát một số điều khoản theo số liệu người lập tự khai, vẽ sơ đồ thoát nạn hai phương án, đặt khung dấu hoàn công đúng mẫu, lập danh mục hồ sơ cần gom.
- Không soát: số lối ra của từng gian phòng (3.2.5), thang và lối thoát tầng hầm, nhà cao PCCC trên 50 m (Phụ lục A), vật liệu hoàn thiện, phần lớn mục D.2, cấp nước ngoài nhà. Danh sách đủ in ở đầu bảng PDF.
- Không làm được: thay văn bản thẩm định, biên bản nghiệm thu, chữ ký và con dấu của đơn vị đủ điều kiện; tính thủy lực chữa cháy, tăng áp, hút khói, chịu lửa kết cấu.
- Không ghi khống số liệu. Bản vẽ hoàn công phải theo số đo thực tế tại công trường, không lấy bản thiết kế đổi tên. Khi sai số nằm trong giới hạn cho phép, Nghị định 207 cho chụp lại bản vẽ thi công rồi đóng dấu, ký xác nhận (Phụ lục IIb.1.a).

## Bốn bước
1. Lập `nhà.json` theo mẫu `vi_du/du_lieu_mau/pccc-mat-gio.json`. Số nào chưa có để `null`.
2. `python scripts/thoat_nan.py tầng.json ra` vẽ sơ đồ từng tầng (PDF, DXF). Máy xét mọi chỗ ngồi, không chỉ chỗ xa nhất. Màn hình in "BỐ TRÍ CHƯA THOÁT ĐƯỢC" (mã thoát 2) là có chỗ kẹt, chỗ chỉ còn một lối hoặc lối ra bị bịt: sửa bàn ghế, phòng, cửa rồi chạy lại. Tầng chỉ có một lối ra cũng trả mã 2, vì chỉ được phép khi đủ điều kiện 3.2.6.2. Cửa buồng thang mở thẳng ra ngoài ở tầng trệt khai vào `loi_ra_rieng`, không tính là lối ra của người trong tầng. Kết quả số nằm trong `so-do-thoat-nan.json`; chép `xa_nhat`, `rong_loi`, `cua_hep` từ đó sang `nhà.json`, không gõ tay.
   `rong_loi` là bề rộng lớn nhất còn đi liền giữa các lối ra dùng chung, đo từng bước 5 cm, chưa kể ô cửa. `cua_hep` là ô cửa hẹp nhất phải đi qua giữa các lối ra, `false` khi không phải qua cửa nào. Có lối vòng không cửa thì máy đo theo lối vòng đó, dù lối qua cửa rộng hơn: sai lệch nếu có là về phía an toàn. Lối chính cần từ 1,0 m, hành lang chung trên 50 người từ 1,2 m.
   Mái nghiêng, gầm thang, dầm, ống thấp dưới 2 m: khai vào `thap`, máy coi là không đi được. Đo thiếu chỗ này là lỗi dễ gặp nhất ở nhà hình lạ.
3. `python scripts/pccc.py nhà.json ra` ra bảng PDF, CSV, JSON. "ĐẠT" chỉ nghĩa là số đã khai khớp yêu cầu ở dòng đó. Dòng KHÔNG ĐẠT: sửa thiết kế hoặc hỏi tư vấn, vì có điều khoản cho ngoại lệ. Dòng CẦN XÉT: có ngoại lệ kèm điều kiện, người có chuyên môn quyết. Dòng THIẾU: bổ sung số liệu.
4. `python scripts/ho_so_hoan_cong.py hồ-sơ.xlsx --ten "..."` ra bảng theo dõi. Thi công xong có thể chạy lại `thoat_nan.py` với kích thước đo thực tế, thêm `--hoan-cong 1` (một nhà thầu) hoặc `2` (thầu chính, thầu phụ, EPC, chìa khóa trao tay) để có sẵn khung dấu. Đây mới là sơ đồ kèm khung, chưa phải bộ bản vẽ hoàn công.

Hiện có ngưỡng cho: văn phòng, trường phổ thông, trường cao đẳng, khách sạn. Loại khác: đọc quy chuẩn rồi thêm vào bảng `LOAI`.

## Các trường hay khai sai
- Phân biệt số ĐO từ mô hình với số TỰ KHAI theo ý đồ (cửa mở ra ngoài, tay vịn, thang ra thẳng ngoài trời). Ghi rõ trong `ghi_chu`; bảng soát không tự kiểm được nhóm tự khai.
- `cut`: lối ra có nằm trên hành lang cụt hay không. Bỏ trống thì dòng quãng đường ghi THIẾU khi gần ngưỡng.
- `hanh_lang`: cửa thang mở vào hành lang chung (true) hay mở thẳng vào khu làm việc (false). Để false thì sức thoát tính theo Bảng G.5, phía chặt hơn. `mat_do`: số người trên mỗi m2 lối thoát, chọn cột Bảng G.2a cho văn phòng.
- `cap_nguy_hiem`: cấp nguy hiểm cháy của kết cấu, S0 (an toàn nhất, kết cấu không cháy) đến S3 (dễ cháy nhất), đi cùng `bac_chiu_lua` để tra Bảng H.2. Trường phổ thông khai thêm `hoc_sinh` và `tieu_hoc` (true: tiểu học, false: THCS, THPT).
- `giat_cap`: danh sách chỗ chênh cao trên lối đi; không có thì ghi `[]`, bỏ trống là THIẾU.
- `dai_ngan_chay`: `{"loai": "tuong_dac", "cao": 1.0}`, `{"loai": "o_vang", "vuon": 0.6}` hoặc `{"loai": "kinh_phun", "day_mm": 6, "cach_dau_phun": 2, "cach_kinh": 0.5}`.
- `thang[].loai`: L1 (thang thường, có cửa sổ ra ngoài mỗi tầng), L2 (lấy sáng từ mái), N1 (đi qua ban công, lô gia hở), N2 (buồng thang tăng áp), N3 (qua khoang đệm tăng áp), KHOANG_DEM_TANG_AP (cả khoang đệm và buồng thang tăng áp). Thang kín khai thêm `chieu_sang_nhan_tao`. `ra_ngoai`: true hoặc "tien_sanh".
- `thong_tang`, `thoat_khoi`, `thoat_khoi_thong_tang`, `ham_sau` (m): khai để soát thoát khói và thang máy chữa cháy.

## Văn bản đang dùng
| Văn bản | Dùng cho | Nguồn |
|---|---|---|
| QCVN 06:2022/BXD và Sửa đổi 1:2023 (văn bản hợp nhất 92/2026) | thoát nạn, thang, chịu lửa, xe chữa cháy | [bản ký](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/10/92-vbhn-bxd.signed.pdf) |
| QCVN 10:2025/BCA, hiệu lực 30/12/2025 | báo cháy, chữa cháy, họng nước, loa, dụng cụ | [toàn văn](https://pccc.vn/qcvn-10-2025-bca/) |
| Nghị định 105/2025 | thẩm định, hồ sơ nghiệm thu PCCC | [bản ký](https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/5/105-ndcp.signed.pdf) |
| Nghị định 347/2026, hiệu lực 15/9/2026 | sửa Nghị định 105, Phụ lục III mới | [toàn văn](https://pccc.vn/nghi-dinh-347-2026-nd-cp/) |
| Nghị định 207/2026, hiệu lực 01/7/2026 | nghiệm thu, hồ sơ hoàn thành, hoàn công | [bản ký](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/6/207-ndcp.signed.pdf) |
| Nghị định 217/2026, hiệu lực 01/7/2026 | giấy phép xây dựng | [toàn văn](https://cpxd.vn/van-ban/2026-217-ndcp) |

QCVN 10, Nghị định 347 và 217 đọc ở trang đăng lại toàn văn, chưa so từng chữ với bản ký.

## Điểm mới dễ nhầm
- Từ 15/9/2026 bỏ thủ tục Công an kiểm tra công tác nghiệm thu PCCC (Nghị định 347, Điều 30.1). Chủ đầu tư tự tổ chức nghiệm thu, lập văn bản Mẫu PC18, khai báo trên cơ sở dữ liệu và chịu trách nhiệm.
- Bỏ thủ tục đó **không có nghĩa là không còn ai kiểm tra**. Công trình thuộc Điều 25 Nghị định 207 vẫn phải được cơ quan chuyên môn về xây dựng kiểm tra và có văn bản chấp thuận kết quả nghiệm thu trước khi sử dụng (Điều 29.2). Công an vẫn kiểm tra công trình đang thi công và cơ sở đang hoạt động.
- Đưa vào sử dụng khi chưa nghiệm thu PCCC: phạt 30 đến 50 triệu đồng; chưa có văn bản thẩm định thiết kế PCCC: 40 đến 50 triệu đồng (Nghị định 347, Điều 32).
- Cơ quan chuyên môn về xây dựng chỉ thẩm định phần PCCC của công trình vừa phải thẩm định báo cáo nghiên cứu khả thi, vừa thuộc Phụ lục III: bậc chịu lửa, khoang cháy, thoát nạn, chống khói, đường xe. Công trình khác thuộc Phụ lục III: chủ đầu tư tự thẩm định phần này theo Mẫu PC13 (Điều 6.1, 8.1). Công an thẩm định hệ thống và phương tiện PCCC (Điều 9).
- Diện thẩm định PCCC tính theo tổng sàn của nhà lớn nhất trong dự án, không cộng các nhà. Nhà nhỏ dùng chung hệ thống báo cháy, chữa cháy với nhà thuộc diện thì vẫn phải thẩm định phần hệ thống đó (Phụ lục III, ghi chú).
- Chuyển tiếp: hồ sơ thuộc thủ tục đã bãi bỏ thì dừng giải quyết và trả lại; giấy tờ đã cấp, còn hạn thì dùng tiếp (Nghị định 347, Điều 40.2 và 40.3).
- Cao PCCC trên 28 m kéo theo: thang không nhiễm khói, thang máy chữa cháy, ống khô DN65, thoát khói hành lang. Sàn hầm sâu trên 9 m cũng phải có thang máy chữa cháy.
- Trường cao đẳng, đại học, phổ thông từ 5 tầng hoặc từ 3.000 m2 sàn thuộc diện thẩm định PCCC.
- Lối thoát phải cao từ 2 m. Không để giật cấp dưới 45 cm trên lối thoát; bậc thì từ 3 bậc và có tay vịn, dốc thì không quá 1:6 (mục 3.3.6, 3.3.7).
- Trên lối thoát không đặt gương gây nhầm đường.
- Bản thang không được hẹp hơn cửa thoát mở vào thang. Tầng trên 50 người thì cửa từ 1,2 m, nên bản thang cũng từ 1,2 m.

## Chưa xác minh
- Khoản 5 Điều 6 Nghị định 105 (cơ quan xây dựng kiểm tra công tác nghiệm thu PCCC) bị bãi bỏ tại Điều 30.2 Nghị định 347, nhưng ngày hết hiệu lực có hai cách đọc theo Điều 41. Hỏi cơ quan chuyên môn trước khi nộp.
- Dự thảo QCVN 06 mới có thể ban hành năm 2027; quy định riêng của từng tỉnh, thành; thủ tục ghi nhận tài sản sau hoàn công tại văn phòng đăng ký đất đai.
