# Các ngành: bất động sản, công nghiệp, xây dựng, cầu đường, tài chính - ngân hàng, bếp

Mọi cảnh trong gói là công trình giả định. Mã ở `scripts_3d/`, một lệnh cho tất cả:
```
python nganh.py                                              danh sách cảnh
python nganh.py kho_hang ra 8 640 --soi                      ảnh thử kèm phiếu soát
python nganh.py cong_truong ra 32 1920 --ngay 60,150,300     ba mốc tiến độ
python nganh.py nha_xuong ra 32 1920 --xuat csv,ifc,glb,web  số liệu và mô hình
python nganh.py sa_ban ra 32 1920 --du-lieu lo.csv           đọc bảng của người dùng
```
Bếp chạy bằng `python truong_mau.py ra bep 8 640`.

| Ngành | Cảnh | Mã, hàm dùng lại |
|---|---|---|
| Bất động sản | `khu_do_thi`, `sa_ban`, `can_ho` | `bat_dong_san.py`: `nha_pho biet_thu chung_cu doc_lo kiem_lo` |
| Công nghiệp | `nha_xuong`, `kho_hang`, `day_chuyen` | `cong_nghiep.py`: `nha_thep` và đồ xưởng |
| Xây dựng | `cong_truong` | `xay_dung.py`: `khung_nha tien_do gian_giao cau_thap lan_trai` |
| Cầu đường | `cau_day_vang`, `cau_vuot` | `cau_duong.py`: `tuyen` (cong tròn, trắc dọc), `mat_duong dam_hop lan_can_cau` |
| Tài chính, ngân hàng | `ngan_hang`, `bieu_do` | `tai_chinh.py`: `atm cua_ket quay_giao_dich doc_so` |
| Bếp | `bep` | `bep.py`: `bep_nha_hang chup_hut` và thiết bị |

## Quy trình cho dự án thật
1. Hỏi số đo, nguồn số đo, mục đích ảnh. Thiếu thì ghi "giả định".
2. Chép tệp ngành gần nhất ra dự án, thay số. Khai cấu kiện bằng `with cau_kien('cột', 'C1', tang='Tầng 2', ngay=60): hop(...)`.
3. Chạy `--soi` tới khi báo `CẢNH SẠCH`, rồi vẫn phải mở ảnh ra xem.
4. Ảnh nét, rồi xuất số liệu.

## Điều cần nói rõ với người nhận
- **Kết cấu:** tiết diện cột, dầm, móng, dây văng là kích thước minh họa, chưa tính toán.
- **Khối lượng CSV:** thể tích hình học của khối đã khai. Chưa trừ phần giao nhau giữa các cấu kiện, chưa có thép, hao hụt, đơn giá. Không dùng thẳng làm dự toán.
- **IFC4:** hình khối, tên, tầng, vật liệu; chưa có liên kết và thông số kỹ thuật. Đã mở lại bằng IfcOpenShell, không báo lỗi; chưa thử trong Revit, Archicad.
- **GLB, trang web:** vật liệu rút gọn thành màu phẳng. Trang web tải thư viện model-viewer từ mạng và phải mở qua máy chủ tĩnh.
- **Tuyến đường:** máy chỉ kiểm bán kính tối thiểu theo công thức và độ dốc, không thay đồ án tuyến.
- **Sa bàn:** tình trạng lô lấy đúng từ bảng; không tự điền giá, pháp lý.
- **Biểu đồ:** trục luôn từ 0, tối đa ba chuỗi và tám kỳ, ghi đơn vị và nguồn. Không bịa lãi suất, tỷ giá, tên ngân hàng thật.

## Mẫu bảng
- `vi_du/du_lieu_mau/lo_dat_mau.csv`: `ma_lo, loai (nha_pho, biet_thu, chung_cu), x, y, goc, rong, dai, tang, trang_thai (con, giu_cho, da_ban)`. Máy báo lô chồng nhau, trùng mã, thiếu cột.
- `vi_du/du_lieu_mau/so_lieu_mau.csv`: hai dòng đầu bắt đầu bằng `#` là tiêu đề và đơn vị; cột đầu là kỳ.

## Số tham khảo đã dùng, và mức tin cậy
Mở lại văn bản gốc trước khi dùng cho hồ sơ.

| Nội dung | Giá trị | Nguồn |
|---|---|---|
| Làn xe đường ô tô, 100-120 / 60-80 / 40 km/h | 3,75 / 3,50 / 2,75 m | TCVN 4054:2005, đọc qua bản chép tại atld.vn/law/2981 |
| Tĩnh không đứng | 4,75 m cấp I-III; 4,50 m cấp khác | như trên |
| Làn đường đô thị | 2,75-3,75 m | TCVN 13592:2022, bản chép tại atld.vn/law/3304 |
| Bề rộng vạch sơn | 15 cm | bài giới thiệu QCVN 41:2024; chiều dài nét đứt có nguồn ghi khác nhau, chưa xác minh |
| Kệ pallet: thanh 2,7 m | ba pallet rộng 0,8 m hoặc hai pallet 1,2 m | manutan.co.uk |
| Lối xe nâng | reach truck 2,63-2,77 m; đối trọng khoảng 3,66 m | Yale MR10-14e; OSHA |
| Cao sàn dock | khoảng 1,2 m | Mecalux |
| Máy rút tiền | 1440 x 450 x 640 mm | Hyosung MX5400, một mẫu máy làm ví dụ |
| Cao quầy giao dịch, tải trọng cầu (TCXDVN 104:2007) | chưa xác minh | |

## Học từ công cụ mã nguồn mở
Gói chỉ học ý tưởng, không chép mã của các dự án dưới đây.

| Dự án | Giấy phép (theo PyPI) | Ý tưởng áp dụng |
|---|---|---|
| Infinigen (Indoors, arXiv 2406.11824) | BSD-3-Clause | quan hệ "đứng trên", "tựa vào" phải kiểm được: `soi_canh.py` |
| Holodeck (arXiv 2312.09067) | không dùng mã | xếp đồ theo quan hệ gần, cạnh tường, quay mặt vào |
| BlenderProc | GPL-3.0 | soát khoảng cách trước máy ảnh bằng lưới tia |
| IfcOpenShell | LGPL-3.0-or-later | cài thêm để ghi IFC |
| model-viewer | Apache-2.0 | trang xem 3D |
| ezdxf, Shapely | MIT, BSD-3-Clause | cài thêm để đọc DXF, đo hình |

## Tháp tiêu biểu Việt Nam
Hai mươi lăm công trình còn lại của bộ 30: xem `bieu-tuong.md`.

`nganh.py bitexco,landmark81,landmark72,lotte,vietcombank,nam_thap,kinh_bitexco,kinh_landmark72 ra 36 1200`

| Tòa | Số liệu dùng để dựng | Nguồn |
|---|---|---|
| Bitexco | 262,5 m, 68 tầng, 2010 | CTBUH |
| Landmark 81 | 461,2 m, 81 tầng, 2018 | CTBUH |
| Keangnam Landmark 72 | 350 m, 72 tầng; hai tháp căn hộ 212 m, 48 tầng | CTBUH |
| Lotte Center Hà Nội | 272 m, 65 tầng, 2014 | CTBUH |
| Vietcombank Tower | khoảng 206 m, 40 tầng; có nguồn ghi 35 tầng | CTBUH, Wikipedia |

### Năm câu chuyện dưới chân tháp
| Cảnh | Giờ | Câu chuyện |
|---|---|---|
| `lotte` | bình minh | ông bà đi dạo bên hồ Ngọc Khánh |
| `vietcombank` | 9 giờ sáng | ghe xuôi trên sông Sài Gòn |
| `bitexco` | chiều nắng | người thợ và đứa nhỏ trên sân thượng |
| `landmark81` | hoàng hôn | gia đình thả diều bên sông |
| `landmark72` | tan tầm | mẹ con chờ xe buýt |
| `kinh_bitexco`, `kinh_landmark72` | lên đèn | cận mặt kính, thấy người làm việc bên trong |

- Mã: thân tháp ở `thap_than.py`, vật liệu mặt dựng ở `thap_vat_lieu.py`, câu chuyện ở `thap_canh.py`. `landmark81` nặng nhất, máy 4 nhân mất khoảng 5 phút cho ảnh thử 300 px.
- Ảnh tháp được nâng vùng tối một bước nhẹ bằng `nang_toi.py`. Thêm `--tho` để lấy ảnh thô.
- Hình dáng đối chiếu với ảnh chụp công khai, không có bản vẽ của chủ đầu tư nên không phải mô hình đúng từng xăng-ti-mét. Nhà thầu mặt dựng, mã kính, chiều sâu phần chóp Vietcombank, đường kính thật của sân đỗ Bitexco: chưa xác minh.
- Người và nội thất sau ô cửa, mặt tiền các nhà xung quanh: minh họa.
- Là số liệu: đường bao tòa nhà, đường, sông, công viên trong bán kính khoảng 1,1 km, theo OpenStreetMap.
- Là ước lượng: độ thon, vị trí giật cấp (đo trên ảnh, có thể lệch vài mét); chiều cao nhà thấp không có thẻ cao độ; màu, mái và ô cửa các nhà xung quanh.
- Là minh họa: từng gốc cây, nhà ở xa hơn 1,1 km.
- Chiều cao các tòa trong Vinhomes Central Park (Landmark, Central, Park) lấy theo CTBUH.
- Chưa xác minh: chiều cao The Manor, Vinmec, Vinschool cạnh Landmark 81; Vinhomes Metropolis và Capital Place cạnh Lotte (trong mô hình đang thấp hơn thật).
- Không dùng làm căn cứ đo đạc, xin phép hay định giá.
