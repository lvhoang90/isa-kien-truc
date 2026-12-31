# Tạo nhân vật mới

Gói đã có sẵn 30 nhân vật trong `nguoi3d/`, dùng luôn bằng `xep_nguoi.py`. Chỉ cần thư mục này khi muốn thêm người, đổi dáng hoặc đổi đồng phục.

## Chuẩn bị một lần
1. Tải tiện ích MPFB tại https://extensions.blender.org/add-ons/mpfb/ (giấy phép GPL-3, bản kế tục MakeHuman).
2. Tải các gói tài sản tại https://static.makehumancommunity.org/assets/assetpacks/index.html. Lấy đúng bản có đuôi `_cc0`: makehuman_system_assets, shirts01, pants01, shoes01, hair01, poses01, poses02, poses03.
3. Giải nén vào một thư mục, ví dụ `mpfb/`:
   - tiện ích: `mpfb/extensions/user_default/mpfb/`
   - tài sản: `mpfb/extensions/.user/user_default/mpfb/data/` (clothes, hair, poses, skins...)

Trước khi thêm món khác, mở tệp mô tả trong `data/packs/` và xem mục `license`. Chỉ dùng món ghi CC0. Trong shoes01 có đôi `culturalibre_heroine_boots_4` ghi CC-BY, gói này không dùng.

## Chạy
```
python dong_phuc.py mpfb                         tô lại vải thành đồng phục (cần opencv-python)
MPFB=mpfb python tao_nguoi.py b,c,k thu_muc_ra   dựng ba nhân vật, kèm ảnh xem-thu.png
```
Windows cmd: gõ `set MPFB=mpfb` trước, rồi chạy lệnh.

## Sửa gì ở đâu trong `tao_nguoi.py`
| Muốn | Sửa |
|---|---|
| Thêm người | một dòng trong `NG`: nam/nữ, tuổi, cân nặng, chiều cao, da, tóc, đồ, dáng, bước chân |
| Đổi cử chỉ | `CUCHI`: xương, trục, số độ. Trục X âm là đưa ra trước |
| Tay dang xa người | `KHEP`: số độ khép tay |
| Màu sơ mi, viền cổ học sinh | `TRANG_`, `XANH_`, hàm `dongphuc_hs` |
| Áo dài | hàm `aodai`: thân ôm vừa, tay dài, cổ đứng, hai tà rời |
| Cà vạt, ba lô, bìa hồ sơ, vợt | `cavat`, `balo`, `bia`, `vot` |

Không dựng khuôn mặt giống người thật khi chưa được người đó đồng ý. Ảnh đồng phục chỉ dùng để lấy kiểu áo và màu vải.
