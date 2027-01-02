# Ví dụ: Universe House

Nhà đa năng 8 tầng, bốn khối 5, 6, 7, 8 mặt cắm xuyên vào nhau; khối 6 mặt chia thành bốn lớp xoay. Có hội trường 132 chỗ, tầng vui chơi, xưởng sáng tạo, cà phê, làm việc chung. Lô đất, chỉ tiêu và tên gọi đều giả định. Tổng sàn khoảng 2.495 m².

```
pip install -r ../../requirements-3d.txt
cd scripts
python khoi.py      # in số mặt, diện tích từng tầng
python bo_tri.py      # xếp phòng, đồ; mỗi tầng phải ra "ok"
python ket_cau.py      # kiểm sơ bộ khung thép
python mat_bang.py 3 ../ra 24 1800      # mặt bằng 3D tầng 3 (1 đến 8)
python canh.py khop ../ra 24 1400      # phối cảnh hoàng hôn
```
Góc máy của `canh.py`: `khop`, `lech`, `san`, `bac`, `dong` (hoàng hôn); `ngay`, `gan`, `sau`, `cao`, `cao2` (ban ngày); `hoi` (trong hội trường). Thử 4 mẫu, 400 px trước.

| Tệp | Việc |
|---|---|
| `khoi.py` | Nguồn số liệu: đỉnh bốn khối, cao độ, lõi, cửa |
| `bo_tri.py` | Phòng và khu chức năng, kiểm khu lấn nhau trên 0,2 m², lối đi, quãng đường tới thang |
| `ket_cau.py` | Khung không gian đàn hồi tuyến tính, tải giả định |
| `canh.py` | Phối cảnh ngoài nhà và hội trường |
| `mat_bang.py` | Mặt bằng 3D từng tầng |

## Chưa làm, chưa xác minh
- Hội trường: sàn phẳng, hàng ghế cách nhau 0,88 m. Chưa kiểm quy định phòng cháy riêng cho phòng khán giả, chỗ cho xe lăn, tầm nhìn hàng sau, âm học.
- Quãng đường tới thang chỉ đo tới thang gần nhất, trên lưới 0,1 m, từ mọi chỗ đứng được trên sàn; dài nhất 24,4 m ở tầng 5. Chưa xét trường hợp một thang bị chặn.
- Khu bida và bóng bàn chừa đủ chơi giải trí, chưa đủ cho thi đấu.
- Kết cấu dùng tải giả định, hệ số 1,35 cho tĩnh tải và hoạt tải, 1,5 cho gió. Kỹ sư phải lập lại tổ hợp theo tiêu chuẩn.
- Động đất, ổn định tổng thể, mối nối, móng, dầm sàn, chống thấm khe giữa các khối.
- Gương chói, chim va kính, chi phí.

Hồ sơ thật cần kiến trúc sư, kỹ sư kết cấu, kỹ sư PCCC kiểm và ký. Bộ nhận diện của công trình: `thuong_hieu/universe-house/`.
