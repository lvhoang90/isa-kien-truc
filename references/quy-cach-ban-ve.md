# Quy cách trang in, bản vẽ, bảng biểu

Tra ngày 02/01/2027. Các mẫu dưới đây đã cài sẵn trong `scripts/engine.py` (bản vẽ) và `scripts/trang_in.py` (bảng tính).

## Căn cứ và tình trạng
| Văn bản | Dùng cho | Tình trạng khi tra | Đã đọc |
|---|---|---|---|
| Nghị định 217/2026/NĐ-CP, Điều 18 [1] | Bản vẽ có kích cỡ, tỷ lệ, khung tên theo tiêu chuẩn; chữ ký trong khung tên | Hiệu lực từ 01/7/2026 | Trang đăng lại |
| TCVN 14633:2026 | Bố trí hình vẽ, chú thích, khung tên | Còn hiệu lực theo trang VSQI. Thay TCVN 5571:2012 và TCVN 5896:2012, hủy theo Quyết định 4728/QĐ-BKHCN ngày 11/12/2026 | **Chưa đọc bản phát hành.** Mới đọc dự thảo công khai [2] |
| TCVN 4607:2026, 4608:2026, 5672:2026, 5673:2026 | Ký hiệu, chữ và chữ số, hồ sơ bản vẽ | Còn hiệu lực theo trang VSQI | **Chưa đọc bản phát hành.** 4608 và 5672: đọc dự thảo |
| TCVN 7285:2003 (ISO 5457:1999) | Khổ giấy, lề, dấu định tâm, lưới miền | Còn hiệu lực theo trang VSQI | Trích dẫn trên trang khác, chưa đọc toàn văn |
| Nghị định 30/2020/NĐ-CP, Phụ lục I [3] | Trang văn bản, bảng in A4 | Chưa tìm thấy văn bản thay thế, chưa xác minh | Trang đăng lại |

**Phải mua và đối chiếu TCVN 14633:2026 bản chính thức trước khi dùng mẫu này cho hồ sơ nộp cơ quan nhà nước.** Khung tên đang theo bản dự thảo; bản phát hành có thể đã đổi kích thước hoặc số ô.

## Bản vẽ
- **Khổ giấy:** A4 đến A0. Máy chọn khổ nhỏ nhất còn vừa hình ở tỷ lệ thông thường: 1:50, 1:100, 1:200, 1:500, 1:1000. Mặt bằng các tầng trong một bộ cùng khổ, cùng tỷ lệ. Ví dụ Lotus gom tháp 45 tầng vào một tờ nên dùng tỷ lệ riêng, không phải mẫu để theo.
- **Lề:** trái 20 mm, ba lề còn lại 10 mm. Khung nét 0,7 mm. Bốn dấu định tâm. Lưới miền 50 mm tính từ tâm: số theo chiều ngang, chữ theo chiều đứng, bỏ I và O. Chữ của lưới cao 2,5 mm vì lề 10 mm hẹp; mức tham khảo là 3,5 mm.
- **Khung tên:** 180 x 65 mm, góc dưới bên phải, cạnh trùng khung bản vẽ.
- **Chữ:** không dưới 2 mm, tối đa bốn khổ trên một tờ: 2; 2,5; 3,5; 5 mm. Máy tự đưa mọi khổ chữ về bốn mức này.
- **Bảng:** viền ngoài và chân đầu bảng nét 0,35 mm, nét trong 0,13 mm. Bảng dài thì sang tờ sau, nhắc lại đầu bảng.
- **Ký hiệu ống:** C1 cấp nước sinh hoạt, C2 chữa cháy, T1 thoát nước sinh hoạt, theo dự thảo ký hiệu cấp thoát nước. Ổ cắm, đèn khẩn cấp, loa, camera vẽ theo dự thảo ký hiệu điện; họng nước chữa cháy theo dự thảo ký hiệu cấp thoát nước. Máy điều hòa, wifi, thẻ từ là ký hiệu riêng của bộ này, luôn có chú thích trên tờ.

## Khung tên
Nghị định 217/2026 đòi **tên và chữ ký của người trực tiếp thiết kế, người kiểm tra, chủ trì, chủ nhiệm thiết kế**; nhà thầu là tổ chức thì ký và đóng dấu của tổ chức. Ô "Người vẽ" lấy theo dự thảo tiêu chuẩn.

Khai trong tệp vào bằng khóa `khung_ten`, hoặc `engine.KHUNG_TEN.update(...)` khi viết mã:

| Khóa | Nội dung |
|---|---|
| `don_vi`, `chu_dau_tu`, `cong_trinh`, `dia_diem` | Đơn vị thiết kế, chủ đầu tư, công trình, địa điểm |
| `dai_dien`, `chu_nhiem`, `chu_tri`, `thiet_ke`, `kiem_tra`, `ve` | Họ tên từng người |
| `giai_doan`, `ngay`, `sua_doi` | Loại hồ sơ, ngày, số lần sửa đổi |
| `nha_thau`, `lap_hoan_cong`, `chi_huy_phu`, `chi_huy`, `giam_sat` | Chỉ dùng cho khung dấu bản vẽ hoàn công |

Mẫu: `vi_du/du_lieu_mau/khung-ten-demo.json`. **Mọi tên trong tệp đó là giả lập và có chữ "demo".** Máy in dòng LƯU Ý khi còn chữ "demo". Dự án thật phải thay bằng tên thật, hoặc xóa khóa để máy in ô chờ. Không đưa tên người thật vào khi họ chưa nhận việc. Máy không bao giờ tạo chữ ký hay con dấu.

## Bảng tính và trang văn bản
- Khổ A4, lề trên dưới từ 20 mm, trái 30 mm, phải 15 mm, Times New Roman, số trang ở giữa lề trên, không hiện ở trang đầu, nhắc lại đầu bảng. Danh mục theo dõi hồ sơ dùng khổ A3 vì có chín cột.
- Bảng nhiều cột được thu cho vừa bề rộng nên cỡ chữ khi in có thể dưới 13; bảng khối lượng thiết bị 18 cột in A4 chỉ còn khoảng 6,5 pt, nên in A3.
- Nghị định 30/2020 bắt buộc với cơ quan nhà nước. Trường tư, doanh nghiệp dùng làm mẫu tham khảo.
- Hồ sơ đóng thành tập, có bìa, danh mục, đánh số; gấp về A4 hoặc A3. Bộ này chưa tự lập bìa.

## Nguồn
1. <https://qlda.gxd.vn/van-ban/qlda/nghi-dinh-217-2026>
2. <https://vienkientrucquocgia.gov.vn/wp-content/uploads/2025/04/16.3.BanVeXD-NTacTrinhBay-5571.5896-HopDong85.310.12.pdf>
3. <https://hoatieu.vn/phap-luat/nghi-dinh-30-2020-nd-cp-ve-cong-tac-van-thu-195354>
