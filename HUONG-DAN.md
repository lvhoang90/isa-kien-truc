# ISA Kiến Trúc: từ số liệu đến bản vẽ và phối cảnh

Bộ kỹ năng cho trợ lý AI, phiên bản 4.4.1.

![Chín trong 30 công trình tiêu biểu Việt Nam](anh_mau/cong-trinh-viet-nam.jpg)

![Năm tòa tháp, mỗi tháp một câu chuyện](anh_mau/nam-toa-thap.jpg)

![Cảnh mẫu Trường Mẫu, công trình giả định](anh_mau/truong-mau.jpg)

![Ảnh mẫu Lotus Twin Tower, công trình giả định](anh_mau/lotus-twin-tower.jpg)

**Tác giả:** Lương Việt Hoàng, Viện ISA. **Miễn phí** theo CC BY 4.0: được dùng, chia sẻ, sửa đổi, chỉ cần ghi nguồn "Lương Việt Hoàng, Viện ISA".

## Làm được gì
- Bản vẽ sơ bộ khổ A1 (PDF, DXF), có khung tên, kích thước, bảng diện tích.
- Khung bản vẽ, khung tên, bảng biểu trình bày theo Nghị định 217/2026/NĐ-CP và dự thảo tiêu chuẩn khung tên mới. Chưa đối chiếu bản phát hành TCVN 14633:2026, xem `references/quy-cach-ban-ve.md`.
- Mặt bằng tô màu có nội thất.
- Phối cảnh 3D dựng bằng Blender từ đúng mô hình đó.
- Mặt bằng 3D từng tầng: cắt ngang tường, nhìn từ trên, có nội thất, người, màu nhấn từng phòng. Mẫu 9 tầng Mắt Gió và 8 tầng Universe House.
- Nhà ghép nhiều khối đa diện, lớp gương kính vạn hoa, hội trường 132 chỗ: ví dụ Universe House.
- Đồ cho không gian đa năng: bida, bóng bàn, máy chơi game, bàn workshop, ghế hội trường.
- Hai bộ nhận diện mẫu để tham khảo cách làm: Universe House và Mắt Gió - The Window (logo SVG, biểu tượng, hoa văn, sổ tay PDF).
- Cảnh quan, cổng trường, bảng LED, sân thể thao, nội thất phòng học, văn phòng, thư viện, cà phê, phòng lưu trú, vệ sinh.
- Mười một cảnh cho năm nhóm ngành: bất động sản, công nghiệp, xây dựng, cầu đường, tài chính - ngân hàng. Thêm bếp nhà hàng.
- Tự soát mặt bằng nhà phố trước khi vẽ: thang có lối ra, không đi xuyên phòng ngủ, phòng nào cũng vào được, cửa không vướng nhau.
- Soát mặt bằng DXF: đồ chồng nhau, cửa vướng, lối hẹp, thiết bị nằm ngoài chụp hút.
- Tự soát một số yêu cầu PCCC, vẽ sơ đồ thoát nạn từng tầng, đặt khung dấu bản vẽ hoàn công, lập bảng theo dõi 59 mục hồ sơ. Phần này giúp chuẩn bị, không thay thẩm định, nghiệm thu và chữ ký của đơn vị đủ điều kiện.
- Vẽ bản vẽ cơ điện (M&E) mức thiết kế cơ sở cho nhà văn phòng: điện, chiếu sáng, điều hòa, cấp thoát nước, báo cháy, chữa cháy, mạng, camera, BMS; có bảng tính Excel và bảng ranh giới khi tách gói PCCC. Kỹ sư M&E phải kiểm và ký.
- Từ cùng mô hình xuất bảng khối lượng (CSV), IFC cho phần mềm BIM, GLB và trang xem 3D.
- Đọc bảng của bạn: bảng lô đất thành sa bàn, bảng số liệu thành biểu đồ khối.
- 52 nhân vật 3D: học sinh sơ mi trắng, áo dài, thầy cô, người chơi thể thao, đầu bếp, công nhân, kỹ sư, khách đi đường, đoàn bay ba hãng; có mã để tạo thêm và đổi đồng phục.
- 30 công trình tiêu biểu Việt Nam đặt đúng phố xá, sông hồ theo bản đồ mở OpenStreetMap: năm tòa tháp cao (mỗi tháp một câu chuyện, tối lên đèn thấy người bên trong), Nhà thờ Đức Bà, Bưu điện, Nhà hát Thành phố, Bến Nhà Rồng, chợ Bến Thành, Dinh Độc Lập, Lăng Bác, Khuê Văn Các, Chùa Một Cột, Ngọ Môn, Chùa Cầu, Tháp Bà, ga Đà Lạt, cầu Rồng, cầu Long Biên, ga T3, sân bay Long Thành... Bảng số liệu, chất liệu, nguồn: `references/bieu-tuong.md`.
- Sáu kiểu trời ngày, đêm, mưa từ ảnh trời thật.
- 46 loài cây, hoa Việt Nam: phượng, bằng lăng, si, mai vàng, đào, sen hồng, dừa, tre và cây ăn trái.
- Ví dụ cao tầng Lotus Twin Tower: tháp cong, mành LED, kính, nội thất, người, logo (thư mục `vi_du/`).
- Bảng căn cứ pháp luật Việt Nam về xây mới và cải tạo (tra tháng 12/2026).

## Cài
| Nơi dùng | Cách cài |
|---|---|
| Claude (web, máy tính) | Mở phần Skills trong cài đặt, bật chạy mã, tải nguyên tệp .zip lên |
| Claude Code | Giải nén, chép thư mục vào `~/.claude/skills/` |
| Gemini (web, máy Mac) | Mở trang Skills, tải nguyên tệp .zip lên |
| Gemini CLI | Giải nén, chép thư mục vào `~/.gemini/skills/`, bật Agent Skills trong cài đặt |

Đã cài bản cũ tên `ban-ve-quy-hoach-xin-phep` thì gỡ bản đó trước, kẻo hai bản chạy chồng nhau.

Tên mục có thể đổi theo phiên bản ứng dụng. Muốn chạy đủ, kể cả 3D, thì dùng Claude Code hoặc Gemini CLI trên máy có Python và Blender. Bản web có thể chỉ tư vấn, lập số liệu và bảng kiểm.

Có hai tệp: bản đủ (khoảng 166 MB) và bản gọn (khoảng 27 MB). Trang web báo tệp quá lớn thì tải bản gọn; bản này không kèm người và xe quanh công trình tiêu biểu, chỉ có trời trưa và trời hoàng hôn, không kèm hai sổ tay nhận diện PDF, các phần khác vẫn chạy.

## Kiểm sau khi cài
```
pip install -r requirements.txt
python kiem_goi.py
```
Ra "KẾT LUẬN: GÓI CHẠY TỐT" là dùng được. Làm 3D thì cài `requirements-3d.txt` và chạy `python kiem_goi.py --3d`.

## Câu lệnh để thử
- "Soát giúp mặt bằng DXF này, chỗ nào vướng thì đánh số cho tôi."
- "Dựng mặt bằng 3D từng tầng theo bố trí này, xong ghép thành một tấm."
- "Dựng tầng vui chơi có hai bàn bida, bóng bàn và máy chơi game."
- "Tự soát PCCC tòa nhà này và vẽ sơ đồ thoát nạn từng tầng." (kết quả để chuẩn bị, không thay thẩm định)
- "Vẽ M&E sơ bộ cho văn phòng 5 tầng này, tách riêng gói PCCC." (kỹ sư M&E phải kiểm và ký)
- "Lập bảng theo dõi hồ sơ nghiệm thu, hoàn công cho công trình của tôi."
- "Dựng nhà xưởng 40 x 20 m, xuất bảng khối lượng và IFC."
- "Vẽ công trường 8 tầng ở ngày 60, 150 và 300."
- "Từ bảng lô đất này, dựng sa bàn tô màu theo tình trạng bán."
- "Dùng kỹ năng ISA Kiến Trúc, chạy ví dụ mẫu cho tôi xem."
- "Tôi có lô đất 10 x 20 m, vẽ mặt bằng màu nhà 2 tầng và phối cảnh."
- "Dựng sân trường có hồ phun, bồn hoa và học sinh mặc áo dài."
- "Dựng nội thất phòng học 6 x 8 m, bàn ghép nhóm, có màn hình tương tác."
- "Kiểm giúp hồ sơ xin phép cải tạo này còn thiếu gì."

## Lưu ý
Kết quả là hồ sơ sơ bộ để duyệt phương án. Tiết diện cột, dầm, cầu trong cảnh mẫu là kích thước minh họa, chưa tính kết cấu. Hồ sơ nộp cơ quan nhà nước phải do đơn vị đủ điều kiện hành nghề lập và ký. Kiểm lại hiệu lực văn bản pháp luật tại ngày sử dụng.
