# Dựng cảnh 3D: kiến trúc, cảnh quan, ngoại thất, nội thất, con người

Mã trong `scripts_3d/`, chạy bằng `bpy` hoặc Blender. Đơn vị mét, z hướng lên. Không dùng mẫu hay ảnh vật liệu tải về, trừ nhân vật trong `nguoi3d/` (CC0).

## Chạy thử
```
cd scripts_3d
python truong_mau.py ra cong,san 8 640          xem thử, mỗi ảnh khoảng nửa phút trên CPU 4 nhân
python truong_mau.py ra tat_ca 32 1920          bản nét
python biet_thu_mau.py ra 48 1920              biệt thự mẫu trong video giới thiệu
blender -b -P truong_mau.py -- ra cong 8 640    khi dùng Blender thay cho bpy
```
Góc: `cong, san, cao, dem` và `phong_hoc, van_phong, thu_vien, ca_phe, luu_tru, ve_sinh, bep`. Đặt biến `LUONG=2` để giới hạn số luồng khi chạy hai việc cùng lúc.

## Khung chung của một cảnh
```python
from nen3d import *; from canh_quan import *; from ngoai_that import *; from noi_that import *; from xep_nguoi import *
moi()                                   # xóa cảnh, tạo vật liệu
with khung(12, 5, 90): gian_hoa()       # dời tới (12, 5), xoay 90 độ; lồng nhau được
hop(0, 4, 0, 3, 0, 2.8, 'trang')        # khối nhà tự khai: x0, x1, y0, y1, z0, z1, vật liệu
chot()                                  # đổ khối thành lưới, bắt buộc trước khi đặt người
nhom('fcg', 3, 8); troi_ngay()
may((-10, 11, 1.9), (3, 24, 2.6), 21); chup('ra/anh.png', 8, 640)
```
Công trình thật: đọc trục, tường, cửa từ mô hình của dự án (`scripts/mo_hinh.py`, đơn vị mm nên chia 1000), rồi gọi `hop`/`lt`. Đừng gõ lại số và đừng dùng `nha_mau()` thay cho nhà thật.

## Có sẵn những gì
| Tệp | Hàm |
|---|---|
| `nen3d.py` | khối `hop lt tru vanh dai`; vật liệu `vl nhieu go gach_lat gach_co da_ong kinh phat anh_sang`; mẫu nhiều mảnh `mau dat`; cây `tan tau_la`; chữ `chu`; trời `troi_ngay hoang_hon noi_that`; `den_mat may chup` |
| `canh_quan.py` | `tham_co san_gach_co loi_di duong_xe bo_via`; `cay_bong_mat cau_vua bui_xen bui_thap khom_hoa duong_xi hang_rao_cay da_canh bon_hoa`; `quang_truong ho_sen gian_hoa ban_du ban_bang ghe_dai den_vuon`; `san_bong_chuyen san_bong_ro_3x3 khu_tap den_san` |
| `ngoai_that.py` | `cong_go` (trụ biểu trưng, dầm lam gỗ phủ cây, cửa lùa, chốt bảo vệ, tường đá ong), `chot_bao_ve lam_go hop_go day_leo`; `bang_led bang_ten dia_logo`; `nha_mau` |
| `noi_that.py` | đồ rời `do('ten', x, y, goc)`, tên xem từ điển `DO`; `cay_chau cay_nho bon_cay vuon_dung lam_tuong lam_tran rem man_hinh bien_phong`; phòng `phong_hoc van_phong thu_vien ca_phe phong_luu_tru ve_sinh`, đổi cỡ bằng `w, d, h` |
| `vui_choi.py` | `do_khu(loại, x, y, z)` với loại `bida bong_ban game ws trien tra`, chỗ cần chừa xem `KHU`; `hoi_truong(z, (x0, x1, y0, y1))` có sân khấu, ghế, sàn phẳng; gọi `vat_lieu()` trước |
| `kieu_mat_bang.py` | tranh, kệ, đèn bàn, quầy bếp, chậu cây, nắng và nền cho mặt bằng 3D; xem `references/mat-bang-3d.md` |
| `xep_nguoi.py` | `nguoi nhom ngoi qua_gan`; danh sách nhân vật ở `NHAN_VAT` |
| `bep.py` | thiết bị bếp nhà hàng trong `DO`; `chup_hut ke_treo khay_gn`; phòng `bep_nha_hang` |
| `nganh.py` và năm tệp ngành | xem `nganh.md` |
| `xe_may.py` | `xe('ten', x, y, goc)`, máy công trường, container |
| `soi_canh.py` | `soi(may)`: vật lơ lửng, chồng nhau, sát máy ảnh |
| `so_lieu.py` | `cau_kien(...)` thành CSV, IFC, GLB, web |
| `tao_nguoi/` | tạo nhân vật, đổi đồng phục, xem `DOC-TRUOC.md` ở đó |

## Con người
- 52 nhân vật: học sinh (sơ mi trắng quần tây, áo dài trắng), thầy cô và lãnh đạo, người chơi thể thao, đầu bếp, công nhân, kỹ sư, khách đi đường, đoàn bay. Mã và mô tả ở `nguoi3d/DOC-TRUOC.md`; dáng ngồi là `h, i, r`.
- Đặt đúng chỗ, đúng việc: thầy cô đón ở cổng, học sinh đi về phía lớp, nhóm nói chuyện quay mặt vào nhau, người ngồi khớp ghế.
- Máy báo `VƯỚNG` là chỗ đứng có vật cao hơn .32 m: dời người. Báo `GẦN MÁY` thì lùi người ra; mẫu này đẹp ở khoảng cách từ 3 m, không dùng cận mặt.
- Không lặp một nhân vật cạnh nhau. Người không che cửa, biển tên hay chi tiết chính.
- Ghi rõ là nhân vật 3D minh họa. Không dựng mặt người thật khi chưa được đồng ý.
- Cần người thật hơn cho ảnh cận: mẫu quét như Renderpeople đẹp hơn, nhưng giấy phép không cho gửi tệp 3D cho người khác. Chỉ dùng trong ảnh, không bỏ vào gói này.

## Cảnh quan
- Chia lớp: mặt đường, sân cứng, lối đi, bồn hoa, bụi thấp, cây bóng mát. Cây to không trồng trên đường xe, lối đi, sân thể thao; `chot()` tự soát và báo `CÂY SAI CHỖ`.
- Cây không chắn máy: giữ trống 6 m quanh trục nhìn, hoặc dời máy.
- Gạch lỗ trồng cỏ thấm nước, hợp sân đi bộ và chỗ đậu xe; lối đi chính vẫn cần dải phẳng cho xe lăn và giày cao gót.
- Đất trồng lúa, đất nông nghiệp: chưa chuyển mục đích thì sân, hồ, giàn đều phải ghi "chờ thủ tục đất".
- Hồ nước gần trẻ em: ghi độ sâu, lan can hoặc vành cây.

## Ngoại thất
- Gỗ ngoài trời trong ảnh nên đề xuất nhôm vân gỗ hoặc composite khi làm thật.
- Cổng: kiểm chiều cao và bề rộng cho xe chữa cháy, lộ giới, trụ điện trước cổng.
- Bảng LED vẽ từng điểm sáng, nền đen, có khung. Tên trường đặt trên khung xương sau lan can sân thượng hoặc trên mái đón. Biển hiệu thật cần xem quy định quảng cáo, chưa xác minh theo từng địa phương.
- Không có logo thì để `dia_logo()` trống. Không tự vẽ logo cho đơn vị thật.

## Nội thất
- Mỗi phòng một chức năng, một bộ đồ, một mảng màu nhấn. Gỗ sáng, trắng và một màu của đơn vị là đủ.
- Phòng học: màn hình tương tác thay bảng, bàn gập ghép nhóm được, có cách xếp `hang`, `nhom`, `gon`.
- Vệ sinh: bàn đá dài, gương tròn hắt sáng, cây xanh. Hồ sơ thật nhớ buồng cho người khuyết tật và thông gió.
- Phòng không có cửa sổ phải ghi ra để kiến trúc sư xử lý, không vẽ cửa sổ giả.
- Máy đặt ở góc phòng, cao 1,5-1,65 m, tiêu cự 17-20 mm; đừng để ghế, cây ngay trước máy.
- Muốn đồ chi tiết hơn: Poly Haven là CC0. BlenderKit có hai loại giấy phép, loại Royalty Free không cho gửi tệp mẫu cho người khác.

## Quy trình ra ảnh
1. Dựng khối, chạy 6-8 mẫu ở 640 px, mở ảnh xem.
2. Sửa: cây chắn, người vướng, chữ khó đọc, vật lơ lửng, vân gỗ sai chiều.
3. Xem cận bảng LED, biển tên, tay người ở cỡ thật.
4. Bản nét 28-48 mẫu, 1920 px. Trên CPU 4 nhân, cảnh nhiều cây mất vài phút mỗi ảnh; chạy tối đa hai việc cùng lúc.
5. Giới thiệu là ảnh dựng từ mô hình 3D, không phải ảnh AI, cũng không phải ảnh chụp.

"Định hướng theo LEED" chỉ là hướng thiết kế. Không ghi đạt chứng nhận khi chưa có.

## Cây Việt Nam, bầu trời, tháp thật (bản 4.0)
- `from cay_viet import cay; cay('mai_vang', x, y)`: 46 loài. Mặc định là cỡ cây trồng công trình vài năm đầu; thêm `lon=True` để có cây trưởng thành. Cây si trưởng thành có rễ phụ và bạnh rễ.
- Bảng `LON` ghi chiều cao, bán kính tán, chân tán và bán kính thân. Đây là cỡ thường gặp để diễn họa, không phải số đo một cây cụ thể. Khi làm hồ sơ cây xanh, dùng số đo của vườn ươm.
- Xem cả nhóm cạnh người 1,70 m: `python cay_viet.py ra 32 720 bong_mat` (hoặc `an_trai`, `cau_dua`, `hoa_bui`, hay tên một loài). Thêm biến `CAN=1` để chụp cận hoa lá.
- Trời: `nganh.py <cảnh> ra 36 1920 --troi trua,nang,hoang_hon,chang_vang,dem,mua`. Trời tối thì cửa sổ và đèn tự sáng.
- Nguồn trời, đều của Poly Haven, CC0: kloofendal_48d_partly_cloudy_puresky, rustig_koppie_puresky, belfast_sunset_puresky, qwantani_dusk_1_puresky, qwantani_moonrise_puresky, overcast_soil_puresky.
- Thuật toán tán cây: chiếm không gian, Runions và cộng sự, 2007.
