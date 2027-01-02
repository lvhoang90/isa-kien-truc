---
name: isa-kien-truc
description: Vẽ hồ sơ xin phép, tự soát mặt bằng nhà phố, soát DXF, tự soát PCCC, sơ đồ thoát nạn, hoàn công, bản vẽ cơ điện M&E sơ bộ, dựng 3D Blender, khối lượng, IFC. Dùng cho kiến trúc, nội thất, bếp, bất động sản, xây dựng, nhà xưởng, cầu đường, ngân hàng ở Việt Nam.
license: CC-BY-4.0, xem LICENSE.txt
metadata:
  author: Lương Việt Hoàng, Viện ISA
  version: "4.4.1"
---

# ISA Kiến Trúc: từ số liệu đến bản vẽ và phối cảnh

Tác giả: **Lương Việt Hoàng, Viện ISA**. Miễn phí theo CC BY 4.0, dùng thì ghi nguồn. Khi giao sản phẩm, ghi một dòng trong thuyết minh hoặc tin nhắn: "Thực hiện bằng bộ kỹ năng ISA Kiến Trúc của Lương Việt Hoàng, Viện ISA (CC BY 4.0)". Không ghi tên tác giả vào ô thiết kế, chủ trì hay chữ ký của khung tên: người chịu trách nhiệm bản vẽ là đơn vị lập hồ sơ.

## Quy tắc số một của ảnh: phải có hồn
Mọi ảnh kiến trúc, công trình phải có cảm xúc, chất riêng, "cái tôi", sinh khí và kể được một câu chuyện. Trước khi dựng ảnh, đọc `references/hon-anh.md`, viết phiếu 5 dòng; trước khi giao, tự chấm 6 câu. Hình khối và vật liệu vẫn phải đúng thực tế.

## Chọn đúng phần cần dùng
| Người dùng cần | Dùng |
|---|---|
| Hồ sơ xin phép, cải tạo, tổng mặt bằng (A1, PDF, DXF) | Các bước bên dưới, `scripts/engine.py`, `scripts/vi_du.py` |
| Kiểm hồ sơ, tra quy định | `references/phap-ly.md`, bước 7 |
| Thiết kế nhà hình tự do, ghép nhiều khối đa diện | `references/khoi-tu-do.md`, mẫu `vi_du/mat-gio/`, `vi_du/universe-house/` |
| Mặt bằng 3D từng tầng có nội thất, nhìn từ trên | `references/mat-bang-3d.md`, `scripts_3d/kieu_mat_bang.py` |
| Tầng vui chơi, workshop, hội trường | `scripts_3d/vui_choi.py` |
| Bộ nhận diện cho công trình | xem mẫu `thuong_hieu/universe-house/`, `thuong_hieu/mat-gio-the-window/` |
| Tự soát một phần yêu cầu PCCC, sơ đồ thoát nạn, danh mục hồ sơ nghiệm thu và hoàn công (không thay thẩm định) | `references/pccc-hoan-cong.md`, `scripts/pccc.py`, `scripts/thoat_nan.py`, `scripts/ho_so_hoan_cong.py` |
| Bản vẽ cơ điện (M&E) mức thiết kế cơ sở cho văn phòng: điện, chiếu sáng, chống sét, điều hòa, cấp thoát nước, báo cháy, chữa cháy, điện nhẹ, BMS, ranh giới gói thầu, liên động | `references/co-dien.md`, `scripts/me_ve.py` |
| Khổ giấy, khung tên, người ký, khổ chữ, tỷ lệ, bảng biểu, trang in theo quy định hiện hành | `references/quy-cach-ban-ve.md` |
| Nhà phố, nhà ở: bố trí tầng, soát thang, lối đi, cửa, phòng | `references/nha-pho.md`, `scripts/soat_nha.py`, mục "Nhà ở: soát trước khi vẽ" |
| Soát mặt bằng CAD: đồ chồng nhau, cửa vướng, lối hẹp, ngoài vùng chụp hút | `scripts/soat_dxf.py`, mục "Soát mặt bằng" |
| Mặt bằng màu, phối cảnh ban ngày nhà thấp tầng | `scripts/mat_bang_mau.py`, `scripts/phoi_canh.py`, `scripts/hau_ky.py` |
| Sân vườn, cổng, bảng tên, nội thất từng phòng, có người trong ảnh | `references/dung-canh-3d.md`, `scripts_3d/`, `nguoi3d/` |
| Bất động sản, công nghiệp, xây dựng, tài chính, ngân hàng, cầu đường | `references/nganh.md`, `scripts_3d/nganh.py` |
| 30 công trình tiêu biểu Việt Nam: tháp, di tích, nhà hát, chợ, cầu, sân bay | `references/bieu-tuong.md`, `scripts_3d/nganh.py` |
| Bếp nhà hàng, bếp thực hành | `scripts_3d/bep.py`, xem `references/nganh.md` |
| Khối lượng, IFC, GLB, trang xem 3D | `nganh.py --xuat csv,ifc,glb,web`, `scripts_3d/so_lieu.py` |
| Cao tầng, cảnh đêm, LED, logo trên công trình | `vi_du/lotus-twin-tower/DOC-TRUOC.md` |

Kết quả là hồ sơ để duyệt phương án và giao đơn vị tư vấn. KHÔNG thay được hồ sơ có chữ ký của tổ chức, cá nhân đủ điều kiện hành nghề. Giữ dòng "HỒ SƠ SƠ BỘ - CHƯA ĐỦ ĐIỀU KIỆN NỘP XIN PHÉP" trên mọi tờ.

## Cài và chạy thử
```
set PYTHONUTF8=1               (Windows cmd; Git Bash, macOS, Linux: export PYTHONUTF8=1)
pip install -r requirements.txt        (có làm 3D: requirements-3d.txt)
python kiem_goi.py             -> "KẾT LUẬN: GÓI CHẠY TỐT" (thêm --3d để thử cả phối cảnh)

cd scripts
python vi_du.py ra ; python kiem_tra.py ra     -> "KẾT LUẬN: SẠCH"
python soat_nha.py --mau nha   -> căn đúng 0 lỗi, căn cài lỗi 5 lỗi
python mo_hinh.py              -> "MÔ HÌNH SẠCH"
python mat_bang_mau.py mau     -> mau/mat-bang-mau.pdf, .png
python phoi_canh.py mau truoc 8 640    (dùng Blender: blender -b -P phoi_canh.py -- mau truoc 8 640)
python hau_ky.py mau truoc     -> mau/phoi-canh-truoc_dep.png, ảnh dùng để gửi

cd ../scripts_3d
python truong_mau.py ra cong,san,phong_hoc 8 640     -> ba ảnh thử của "Trường Mẫu"
python biet_thu_mau.py ra 8 640                     -> biệt thự mẫu có nội thất, người, hồ bơi
python nganh.py                                     -> danh sách 42 cảnh: năm nhóm ngành và 30 công trình tiêu biểu Việt Nam
python vui_choi.py ra 8 640                         -> phòng thử có bida, bóng bàn, máy chơi game, bàn workshop
python nganh.py nha_xuong ra 8 640 --soi --xuat csv,ifc     -> ảnh, phiếu soát, bảng khối lượng, IFC
```
Hai nhánh để ở hai thư mục (`ra`, `mau`): `kiem_tra.py` đòi khổ A1 cho mọi PDF trong thư mục. `bpy` cần đúng phiên bản Python nêu trên trang PyPI của nó; không khớp thì cài Blender.
Đã thử đủ trên Linux, Python 3.13, theo phiên bản ghi trong `requirements*.txt`. Trên Windows 11 (Python 3.12) mới thử bộ bản vẽ A1 của bản 1.0; mặt bằng màu, 3D và ví dụ Lotus chưa thử trên Windows. Phông bản vẽ: tự tìm Times New Roman (Windows, macOS) hoặc Liberation Serif (Linux). Phông mặt bằng màu: Be Vietnam Pro trong `assets/` (giấy phép SIL OFL 1.1). Blender: đã thử bằng bpy 5.3.1. Phần `scripts_3d/` mới thử trên Linux.

## Nếu môi trường không chạy được mã
Trợ lý trên web hoặc điện thoại có thể không cài được thư viện hay Blender. Khi đó: nói rõ phần nào không chạy được, giúp người dùng lập số liệu cho `mo_hinh.py`, tra và lập bảng kiểm quy định, rồi hướng dẫn chạy mã trên máy của họ. Không vẽ ảnh AI để thay bản vẽ mà không nói.

## Các bước
1. **Gom số đo.** Mỗi con số ghi rõ nguồn: đo thực tế, hồ sơ hoàn công, sổ đất, đo trên ảnh, hay giả định. Thiếu thì ghi "chưa xác minh", không đoán.
2. **Đọc luật** ở `references/phap-ly.md`, mở lại văn bản gốc và kiểm hiệu lực tại ngày làm.
3. **Viết một mô hình duy nhất** (mm): trục, tường, cửa, thang, phòng, ranh đất. Bản vẽ, bảng diện tích, DXF đều đọc từ đó. Không gõ tay diện tích hay kích thước vào bản vẽ.
4. **Lập danh mục tờ** theo Điều 57 (xây mới) hoặc Điều 61 (cải tạo), rồi vẽ từng tờ. Khung mẫu: `scripts/vi_du.py`.
5. **Kiểm máy:** `Sheet.check()` từng tờ (chữ đè chữ, chữ đè nét, ra ngoài khung, chữ nhỏ hơn 2 mm) phải bằng 0; `kiem_tra.py` trên tệp xuất ra phải SẠCH.
6. **Kiểm mắt:** mở ảnh từng tờ ở cỡ đầy đủ. Máy không bắt được cửa mở sai chiều, thang sai hướng, hình lệch giữa các tờ.
7. **Lập bảng kiểm** từng quy định: bản vẽ bao nhiêu, yêu cầu bao nhiêu, căn cứ, đạt / chưa đạt / chưa đủ dữ liệu. Ghi cả chỗ chưa đạt.
8. **Thuyết minh:** thông số, căn cứ kèm link, vì sao chưa nộp được, chỗ khác phương án trước, việc cần người quyết, việc phải do đơn vị có chứng chỉ làm.

## Nhà ở: soát trước khi vẽ
Bắt buộc với mọi mặt bằng nhà ở do trợ lý tự bố trí. Đọc `references/nha-pho.md`, khai số liệu, chạy:
```
python soat_nha.py nha.json ra            # mẫu để chép: python soat_nha.py --mau ra
```
- Còn dòng LỖI thì sửa mặt bằng rồi soát lại, chưa vẽ đẹp, chưa dựng 3D.
- Dòng NÊN XEM: trả lời từng dòng, sửa hoặc nói rõ vì sao giữ.
- Gửi phiếu PNG kèm phương án. Nói rõ các mức là tham khảo và máy không soát kết cấu, PCCC, quy định xây dựng.
- Nếu không chạy được mã: tự đi bộ trong đầu từ cửa chính lên từng phòng của từng tầng, viết ra đường đi, và nói là chưa chạy máy soát.

## Soát mặt bằng
```
python soat_dxf.py --mau ra                              mặt bằng mẫu có lỗi cài sẵn
python soat_dxf.py mat-bang.dxf ra --loi-di 900          phiếu PNG, PDF và bảng CSV
```
- Máy đoán lớp theo tên. Đọc dòng `Lớp:` trước; sai thì chỉ rõ bằng `--lop do=...,tuong=...,cot=...,cua=...,treo=...`.
- Kiểm đơn vị bằng một kích thước đã biết. DWG phải lưu thành DXF.
- Máy báo chỗ cần xem, không kết luận thay người. Khe giữa hai thiết bị đặt sát nhau thường không phải lối đi. Đồ chồng nhau phải xem cao độ. Đọc cả ghi chú trong bản vẽ rồi mới góp ý.
- Góp ý cho người khác: nêu số đo, hậu quả, một cách sửa. Nói cả chỗ làm tốt.

## Bộ máy `scripts/engine.py`
- `engine.DU_AN.update(ten=..., ngay=...)`: tên dự án. `engine.KHUNG_TEN.update(don_vi=..., chu_nhiem=...)`: đơn vị, người ký; ô chữ ký luôn để trống. Quy cách khổ giấy, khung tên 180 x 65 mm, chữ, bảng: `references/quy-cach-ban-ve.md`. Tên trong `khung-ten-demo.json` là giả lập, không đưa vào hồ sơ thật.
- `s = Sheet(mã, tên, setname=, scale=)`; `s.no='01/10'`; `s.frame()` gọi cuối.
- `v = s.view(tỷ_lệ, x_giấy, y_giấy, mx, my, name, clip)`: trong view dùng mm thật; `dx, dy, h, off` là mm giấy.
- `v.line, rect, fill, outline, hatch, circ, text, mtext, dim, chain, bubble, level, arrow, title`; `s.table, s.para` cho bảng và ghi chú.
- Lớp nét ở `LAY`. Cải tạo dùng `HIEN-TRANG` (giữ), `PHA-DO` (nét đứt đỏ), `XAY-MOI`.
- `to_pdf(sheets, tệp, tiêu_đề)`, `to_dxf(sheets, tệp)`: DXF có model 1:1 và layout A1.

## Mặt bằng màu và phối cảnh 3D (để trình duyệt phương án)
Các tệp đọc chung `scripts/mo_hinh.py`, nên ảnh và số không lệch nhau:
- `mo_hinh.py`: dãy 2 tầng giả định. Chép ra dự án rồi thay số. Chạy riêng để kiểm: cửa ngoài tường, cửa đè cột, đồ đè tường, đồ nằm trong tầm cánh cửa, phòng chồng nhau, sàn chưa thuộc phòng nào.
- `mat_bang_mau.py <thư mục> [góc Bắc]`: phòng tô màu theo loại, đồ đạc, kích thước nâu, bảng diện tích. Tự báo chữ đè đồ, chữ đè chữ, chữ bị che. Bỏ góc Bắc nếu chưa có số đo hướng.
- `phoi_canh.py <thư mục> <truoc|sau|cao> <số mẫu> <bề rộng>`: thử 8 mẫu 640 px, xem ảnh, sửa, rồi mới chạy bản nét 48 mẫu 1920 px (CPU 4 nhân mất vài phút mỗi ảnh; có card đồ họa thì nhanh hơn).

Nếu dự án đã có mô hình riêng cho bộ xin phép thì cho hai tệp vẽ đọc mô hình đó, đừng gõ lại số.
Muốn có sân vườn, cổng, nội thất, người thì dùng `scripts_3d/` theo `references/dung-canh-3d.md`, khối nhà vẫn đọc từ mô hình của dự án.
Giới hạn: `phoi_canh.py` giả định nhà chữ nhật, mặt y=0 là hành lang hở, mái bằng; chưa dựng bậc thang bên trong, lan can dốc, nhà bên cạnh. Khác thế thì sửa mã.

Ảnh cho sáng, hiện đại, không bệt:
- Góc máy chéo, thấy rõ hai mặt nhà: một mặt nắng, một mặt râm. Đứng chính diện thì nhà thành một mảng phẳng, đây là lỗi nặng nhất.
- Nắng mạnh và xiên khoảng 56 độ so với mặt nhà, cao 36 độ; ánh sáng trời giảm còn khoảng 0,7 để bóng rõ.
- Luôn chạy `hau_ky.py`: thêm bóng khe góc và lớp khí xa mờ dần, nâng tường lên trắng thật. Không để cháy trắng quá 5 % ảnh.
- Trời xanh có mây, tường trắng sạch, hai đến ba vật liệu nhấn (cam đất, gỗ, khung đen). Tránh trời hồng, tường ngả vàng.
- Góc tầm mắt: giữ máy ngang và dùng shift để cạnh đứng không đổ.
- Kính mỏng phải đảo IOR ở mặt sau, nếu không cửa sổ hóa đen. Bật đèn trần trong phòng để kính có chiều sâu.
- Có tiền cảnh, trung cảnh, hậu cảnh; đường hoặc lối đi dẫn mắt vào nhà. Cây không che nhà, không để mẩu cây thừa ở mép ảnh, đỉnh nhà không chạm mép.
- Lá cây nhỏ và dày; cột vẽ liền qua sàn; cỏ thật ở gần máy.
- Cây chọn theo loài trong `cay_viet.py` (46 loài Việt Nam), trời chọn bằng `--troi`; xem `references/dung-canh-3d.md`.
- Cây, xe, nội thất là minh họa: nói rõ khi gửi. Không thêm nhà hàng xóm hay cảnh quan không có dữ liệu. Phối cảnh dựng từ mô hình không phải ảnh AI, đừng ghi nhầm nhãn.

## Cao tầng, cảnh đêm, LED, logo trên công trình
Mẫu đầy đủ: `vi_du/lotus-twin-tower/`, đọc `DOC-TRUOC.md` ở đó trước. Mã viết riêng cho công trình mẫu, phải sửa khi dùng cho dự án khác.
- **Hình khối cong:** một hàm `lech(tháp, cao độ)` trong mô hình; sàn, kính, cột, LED và mặt đứng A1 đều gọi hàm đó.
- **Mành LED thật:** dựng thanh đèn có khoảng hở và chấm điểm ảnh, ảnh chiếu theo tọa độ thật. Không dán ảnh phẳng lên tường. Tầng sau mành để đèn yếu, kẻo màu bị nhạt.
- **Kính thật:** phản xạ tăng theo góc nhìn, mỗi tấm nghiêng lệch rất nhẹ, có pháo hoa và thành phố phía sau máy để phản chiếu. Tắt phản chiếu của đèn phụ, kẻo kính nổi đốm trắng.
- **Nội thất:** mỗi tầng nhìn thấy sinh riêng; mỗi căn một bộ màu, đồ và mức kéo rèm. Không xếp chồng một mẫu.
- **Người:** ở xa dùng `nguoi.py` của ví dụ, ở gần dùng `nguoi3d/`; đúng chỗ đúng trang phục, đứng thành nhóm quay mặt vào nhau. Không dùng mặt người thật.
- **Logo và tên:** chữ nổi có bề dày, tự phát sáng, có khung đỡ. Đặt chỗ không che cờ, không bị góc nhà che khi nhìn từ góc máy chính.
- **Cờ Tổ quốc:** tỷ lệ 2:3, sao đúng hình, không đè chữ, không để méo.
- Hãng bay trong `may_bay_hang.py` là giả định. Muốn dùng hãng thật thì phải xin phép hãng đó.
- Thương hiệu quảng cáo: chỉ dùng tên tự đặt hoặc tên được phép. Nói rõ là giả định, tra trùng nhãn hiệu trước khi dùng thật.
- Thử từng góc ở cỡ nhỏ, cắt xem một vùng ở cỡ thật, ổn rồi mới chạy bản nét.

## Cảnh quan, ngoại thất, nội thất, con người
Đọc `references/dung-canh-3d.md` trước khi viết mã. Bốn điều hay sai:
- Cây trồng giữa đường, trong sân thể thao: `chot()` báo `CÂY SAI CHỖ` thì dời cây. Cây chắn máy: giữ trống trục nhìn.
- Người đứng xuyên ghế, đứng sát máy: `xep_nguoi.py` báo `VƯỚNG` và `GẦN MÁY`, còn báo thì chưa giao ảnh.
- Vẽ công trình tạm trên đất chưa chuyển mục đích mà không ghi chú.
- Đem mẫu 3D có giấy phép cấm chia sẻ bỏ vào gói gửi người khác. Gói này chỉ có mẫu tự dựng và CC0; hãng bay là giả định, xem LICENSE.txt.

## Bài học đã trả giá
- Không ghi "đã duyệt" khi không có văn bản duyệt. Ghi "phương án ngày ...".
- Vẽ đúng kích thước mới lộ lỗi: thiếu chỗ cho thang và vệ sinh, cổng nằm ngoài ranh, hai nhà quá sát nhau. Đối chiếu phối cảnh với ranh đất trước khi vẽ chi tiết.
- Thẩm quyền cấp phép tính theo công trình cấp cao nhất của cả dự án, không theo riêng nhà đang xin.
- Ngưỡng thẩm định PCCC tính theo tổng sàn của nhà lớn nhất trong dự án; nhà dùng chung hệ thống báo cháy, chữa cháy với nhà đó vẫn phải thẩm định phần hệ thống.
- Mẫu bản vẽ của đơn vị khác: học bố cục, không chép tên, logo, chữ ký.
- Kết cấu, móng, bể tự hoại chưa tính toán thì ghi "giả định, chờ khảo sát".
- Phòng chữ L phải khai đủ cả hai phần, nếu không bảng diện tích thiếu. `mo_hinh.py` bắt được lỗi này.
- Máy báo sạch vẫn phải mở ảnh ra xem.
- Dùng gạch ngang ngắn "-", không để rớt 1-2 chữ xuống dòng.
