# Bản vẽ cơ điện (M&E): cách dùng và giới hạn

Tra ngày 01/01/2027. Bảng trị số, điều khoản, nguồn đọc: `co-dien-can-cu.md`.

## Mức của hồ sơ
Mức thiết kế cơ sở cho nhà văn phòng tới 12 tầng, để bàn phương án, dự trù chỗ đặt thiết bị, xin báo giá sơ bộ và giao cho tư vấn. **Không dùng để thi công, xin phép hay thẩm định.** Kỹ sư M&E có chứng chỉ hành nghề phải kiểm, sửa và ký; phần PCCC do đơn vị đủ điều kiện thiết kế.

## Chạy
```
cd scripts
python me_ve.py ../vi_du/du_lieu_mau/me-van-phong-nho.json ra     (mẫu nhỏ, 5 tầng chữ nhật: bắt đầu từ tệp này)
python me_ve.py ../vi_du/du_lieu_mau/me-mat-gio.json ra           (nhà 9 tầng hình tự do; cố ý giữ 1 mục KHÔNG ĐẠT ở tầng 1, mã thoát 2)
```
Ra bốn tệp: `co-dien.pdf` (A3, A2 hoặc A1 theo cỡ nhà, tỷ lệ 1:50 đến 1:1000), `co-dien.dxf`, `co-dien-bang-tinh.xlsx` (phụ tải, tải lạnh, khối lượng), `co-dien.json`. Mã thoát 2: còn mục KHÔNG ĐẠT, lỗi phối hợp hoặc chữ chồng; hồ sơ vẫn xuất để xem và sửa.

## Các tờ
| Nhóm | Tờ |
|---|---|
| Chung | ME-00 bảng soát, ME-01 căn cứ và giả định, ME-02 tổng mặt bằng hạ tầng kỹ thuật (khi có khai `lo`) |
| Điện, chiếu sáng | D-01 một sợi (trạm biến áp, tủ trung áp, tủ tổng, ATS, máy phát), D-02 bảng cáp và sụt áp, D-03 chống sét và nối đất, CS chiếu sáng, OC ổ cắm và động lực |
| Điều hòa, thông gió | H-01 sơ đồ đứng, DH mặt bằng |
| Cấp thoát nước | N-01 sơ đồ đứng, CN mặt bằng |
| PCCC | C-01 sơ đồ đứng, CC chữa cháy, BC báo cháy, P-01 ranh giới đấu nối giữa hai gói thầu, P-02 ma trận liên động và kịch bản chạy thử |
| Điện nhẹ, BMS | B-01 sơ đồ, B-02 danh sách điểm BMS, DN mặt bằng mạng, wifi, camera, loa, kiểm soát cửa |
| Phối hợp | P-03 dải cao độ trên trần, kiểm va chạm, độ phủ |

Tờ mặt bằng có hai số cuối là tầng: CS-04 là chiếu sáng tầng 4.

## Tệp vào
Đơn vị mét, gốc tọa độ tùy chọn, mọi tầng dùng chung gốc. Nếu khai `lo` thì gốc là góc dưới trái của lô.
- `cao_pccc`: chiều cao PCCC theo QCVN 06. Bỏ trống thì máy lấy chiều cao tới đỉnh tầng trên cùng, thiên về an toàn. Không được thấp hơn cao độ sàn tầng trên cùng. Trên 28 m máy tính tăng áp buồng thang, nhắc ống khô và thang máy chữa cháy.
- `tang[]`, từ dưới lên: `nguoi`, `z`, `cao`, `san` (đa giác hoặc nhiều đa giác), `phong`, `loi`, `vo`. Có thể thêm `ban` [x, y, hướng], `do` (đồ đạc), `thap` (vùng trần thấp), `loi_ra` [x, y, rộng, hướng] (tủ họng nước, nút ấn đặt theo đây; bỏ trống thì bảng soát báo KHÔNG ĐẠT), `cua_loi`.
- `phong[].kieu`: `hop`, `hoi_thao`, `bep`, `phong_rieng`. Phần còn lại là không gian làm việc mở. Khai thêm `cho` là số chỗ: phòng họp, hội thảo bỏ trống thì máy lấy 2 và 1 m2 mỗi người, kèm dòng CẦN XÉT.
- `loi[].kieu`: `thang`, `tm` (thang máy), `wc`, `dem` (khoang đệm), `truc`; `h` là [trái, dưới, phải, trên]. Vệ sinh khai thêm `xi` là số xí; tên có chữ "nam" thì máy thêm tiểu nam.
- `truc[]`: trục đứng thông mọi tầng, `kieu` là `dien` hoặc `nuoc`, `o` là ô trên sàn, `ra` là điểm tuyến đi ra. Trục không được nằm giữa phòng ở bất cứ tầng nào.
- `vo`: cách ngắn `{"mat": [{"huong": 180, "kinh": 40, "dac": 46}]}`, hướng tính từ Bắc theo chiều kim đồng hồ, diện tích m2. Cách này không kể bóng đổ nên dư tải; mái tính theo phần sàn không có tầng trên che, hoặc khai `mai` (m2). Kiểm SHGC theo từng mặt đứng chỉ có ở cách khai này. Nhà hình tự do khai bảng nắng theo giờ như mẫu Mắt Gió.
- `khung_ten`: đơn vị thiết kế, chủ đầu tư, người ký; xem `quy-cach-ban-ve.md`. Hai tệp mẫu dùng tên giả lập có chữ "demo": dự án thật phải thay hoặc xóa.
- `gia_dinh`: đổi trị số thiết kế. Danh sách ở biến `GD` đầu tệp `me_tinh.py`, đều in ra ở tờ ME-01.

## Đọc kết luận
- ĐẠT: số tính khớp mốc ở dòng đó, với số liệu và giả định đã khai. Không có nghĩa là hệ thống đạt quy chuẩn.
- ĐÃ CHỌN: máy lấy luôn mức yêu cầu làm trị số thiết kế, chưa phải kết quả kiểm.
- CẦN XÉT: phải có người có chuyên môn quyết. THIẾU: bổ sung số liệu.

## Chưa làm
- Nhà cao trên 28 m: hút khói, bù khí, tăng áp giếng thang máy và khoang đệm, tăng áp khi cửa ra ngoài mở, vị trí ống khô. Máy chỉ báo thiếu; chưa chốt máy phát khi chưa có các số này.
- Báo cháy trong khoảng trên trần giả; thủy lực và tầm với thật của vòi họng nước.
- Mặt bằng lớn hơn khoảng 1.500 m2 mỗi tầng chạy được nhưng chậm, thường cần thêm trục; xem kỹ các mục KHÔNG ĐẠT. Nhà cần máy biến áp trên 2.000 kVA thì máy dừng.
- Thủy lực ống chữa cháy, cấp nước; tổn thất ống gió; ngắn mạch và chọn lọc bảo vệ; tính rủi ro sét; mô phỏng chiếu sáng; độ ồn; kết cấu đỡ thiết bị.
- Va chạm với dầm, giằng: máy chỉ kiểm tuyến tim giữa các hệ M&E, chỗ vướng dàn lạnh, quạt, và ống nước ngưng với ống thoát tầng trên. Không thay mô hình phối hợp.
- Chiller, nhà xưởng, tầng hầm, bếp công nghiệp, phòng máy chủ: chưa có. Thông gió tầng hầm phải tính riêng.
- Khí hậu, mưa: đang dùng TP.HCM (`NGOAI`, hệ số mưa trong `me_tinh.py`). Tỉnh khác phải thay.

## Ranh giới gói PCCC khi tách thầu
Tờ P-01 là mẫu đưa vào hồ sơ mời thầu, chỉnh theo dự án. Ba điểm phải chốt trước khi ký hợp đồng: điểm giao nguồn điện tủ bơm; tiếp điểm khô dừng điều hòa, mở cửa, gọi thang; bên chủ trì và trả chi phí chạy thử liên động. Tờ P-02 dùng làm biên bản chạy thử: thử đơn động, thử từng cặp lệnh và phản hồi, thử liên động, rồi cắt điện lưới thử lại.

Nghị định 207/2026 yêu cầu chạy thử xong trước khi đề nghị nghiệm thu, nhưng không quy định cách chia gói M&E. Hồ sơ nghiệm thu, hoàn công: xem `pccc-hoan-cong.md`.
