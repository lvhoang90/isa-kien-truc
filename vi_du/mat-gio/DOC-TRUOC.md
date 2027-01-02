# Ví dụ: Mắt Gió - The Window

Văn phòng 9 tầng hình tự do, sinh từ một hàm f(x, y, z), có một cửa gió xuyên qua giữa nhà. Lô góc 30 x 40 m và chỉ tiêu là giả định. Quy trình mười một bước: `references/khoi-tu-do.md`.

```
pip install -r ../../requirements-3d.txt
cd scripts
python mat_bang.py 6 ../ra 24 1800      # mặt bằng 3D tầng 6 (1 đến 9)
python canh.py toi ../ra 24 1400      # phối cảnh hoàng hôn
```
Góc máy của `canh.py`: `toi`, `mat` (hoàng hôn); `ngay`, `vom`, `cao`, `bac`, `cua`, `cong` (ban ngày). Thử 4 mẫu, 400 px trước.

Số liệu tính sẵn nằm trong `du_lieu/`. Đổi hình khối thì chạy lại theo thứ tự, kết quả ghi đè lên `du_lieu/`:
```
python mat_gio.py ../du_lieu      # vỏ và các tầng
python nang.py ../du_lieu      # nắng chiếu lên vỏ
python khung.py ../du_lieu      # khung ống thép
python canh.py toi ../ra 1 200      # ghi cau.json (cầu kính) cho bước sau
python bo_tri.py      # phòng, bàn, đường ra thang
```

| Tệp | Việc |
|---|---|
| `tim_khoi.py` | Lô đất, khoảng lùi, các phương án khối vuông để so sánh |
| `mat_gio.py` | Hàm hình khối, chia vỏ, cắt tầng, hai lõi |
| `cong.py`, `thong_cao.py` | Cổng qua lưới thép, cao thông thủy |
| `khung.py`, `nang.py` | Kiểm sơ bộ kết cấu, nắng |
| `bo_tri.py` | Phòng, bàn, lối đi |
| `canh.py`, `mat_bang.py` | Phối cảnh, mặt bằng 3D |

Tầng trệt không đo đường ra thang: hai thang mở thẳng ra ngoài trời, sảnh có cửa riêng. Chưa xét động đất, ổn định tổng thể, mối nối, móng, hội tụ nắng từ kính. Phần PCCC và M&E của tòa này: `vi_du/du_lieu_mau/`. Bộ nhận diện: `thuong_hieu/mat-gio-the-window/`.
