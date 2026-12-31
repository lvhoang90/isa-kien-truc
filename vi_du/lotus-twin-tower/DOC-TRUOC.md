# Ví dụ nâng cao: Lotus Twin Tower

Hai tháp căn hộ 45 tầng ven sông, khối đế thương mại và văn phòng. Công trình, thương hiệu và số liệu đều giả định. Kết cấu, PCCC, thang máy, cầu nối, mành LED chưa tính toán.

Mã viết riêng cho công trình này. Muốn làm công trình khác thì chép cả gói `isa-kien-truc/` (ví dụ dùng chung mã và phông ở gốc gói), đổi số trong `mo_hinh.py` rồi sửa từng phần trong `canh.py`; không có nút bấm một lần là ra.

## Chạy
```
pip install -r ../../requirements-3d.txt     (không làm 3D thì dùng requirements.txt)
cd scripts
python mo_hinh.py              -> "MÔ HÌNH SẠCH"
python mb.py                   -> ra/mb.pdf, mb.png, "MẶT BẰNG SẠCH"
python banve.py                -> ra/a1.pdf, a1.dxf, a1.png, dòng đầu phải là "0 []"
python canh.py song 8 700 1050 -> ra/song.png, bản thử
python hau.py ../ra/song.png ../ra/song.jpg
```
Góc máy: `song` (từ sông), `noc` (sân thượng), `can` (cận cảnh căn hộ), `mai` (khối đế). Bản nét: 32-40 mẫu, 1600 đến 2670 px, CPU 4 nhân mất khoảng 10 phút hoặc hơn mỗi ảnh.

## Tệp
| Tệp | Việc |
|---|---|
| `mo_hinh.py` | Số liệu gốc: tầng, công năng, độ cong `lech()`, tầng vườn, cầu |
| `canh.py` | Cảnh đêm: kính, LED, nội thất, vườn, sân thượng, pháo hoa, thành phố |
| `nguoi.py` | Người: nam, nữ, trẻ em; áo dài, vest, đầm, đồ bơi; nhiều dáng |
| `logo.py` | Logo vẽ bằng hình học, dùng chung cho 3D, bản vẽ và SVG |
| `co.py` | Ảnh cờ và chữ phát trên mành LED |
| `chung.py` | Nối với `scripts/` và `assets/` ở gốc gói |
| `banve.py`, `mb.py` | Tờ A1 và mặt bằng màu |

Cây `jacaranda_tree` của Poly Haven (CC0) không kèm theo vì nặng. Muốn dùng thì tải về, đặt biến `CAY_BLEND` trỏ tới tệp .blend. Không có thì mã dùng cây tự dựng.
