# Mặt bằng 3D từng tầng: cắt ngang tường, nhìn từ trên

Dùng khi cần cho chủ đầu tư thấy từng tầng sắp xếp ra sao. Khách đọc hình này nhanh hơn bản vẽ nét. Mẫu chạy được: `vi_du/mat-gio/` (9 tầng, nhà cong) và `vi_du/universe-house/` (8 tầng, nhiều khối ghép). Thư viện kiểu dáng: `scripts_3d/kieu_mat_bang.py`.

## Nguyên tắc
1. **Một nguồn số liệu.** Tường, cửa, phòng, bàn đọc từ cùng tệp bố trí đã kiểm bằng máy (`du_lieu/bo_tri.json`). Không kê đồ riêng cho ảnh.
2. **Kiểm trước, dựng sau.** `bo_tri.py` phải ra "ok" ở mọi tầng: khu chức năng không lấn nhau, lấn lõi, lấn tường quá 0,2 m²; bàn và phòng có lối tới cả hai thang. Máy không kiểm đồ rời như chậu cây, và không thay việc kiểm thoát nạn.
3. **Chiều rộng cửa lấy từ số liệu.** Cửa hội trường, cửa thang, cửa sảnh không dùng chung một cỡ. Đối chiếu với phối cảnh: hai hình vẽ cùng một cửa phải cùng bề rộng.

## Công thức hình
| Việc | Trị số đã dùng | Vì sao |
|---|---|---|
| Cắt tường | cao 2,3 m | Thấp hơn thì phòng mất chiều sâu, cao hơn thì che đồ |
| Kính vỏ | cắt ở 2,15 m, trong khoảng 30 %, không soi bóng | Kính có phản chiếu in đồ đạc thành mảnh lạ trên sàn |
| Mặt cắt tường | nắp màu sáng riêng, dày 1 cm | Mắt tách ngay tường với sàn |
| Máy ảnh | phối cảnh, đặt cao 33,5 m, lệch 19,5 m, tiêu cự 37-50 mm tùy cỡ tầng | Thấy cả mặt sàn lẫn mặt trong tường. Trục đo nhìn phẳng và cứng |
| Nắng | xiên, cao 52 độ, bóng hơi mềm | Bóng dài vừa đủ đọc chiều cao đồ |
| Nền | xám ấm, không hoa văn | Nhà nổi lên, in ra sạch |
| Vật liệu | sàn gỗ, tường trắng ngà, một màu nhấn mỗi phòng, gạch ở khu vệ sinh và thang máy | Nhận ra công năng trước khi đọc chữ |
| Đồ rời | thảm, tranh, chậu cây, đồ nhỏ trên bàn, mỗi bàn một kiểu | Tầng có người ở, không giống kho bàn ghế |
| Người | 4-6 người đi lại, một phần ghế có người ngồi | Cho biết tỷ lệ |

## Lỗi hay gặp
- **Thanh, dầm, chân tam giác của tầng trên vắt ngang phòng.** Cắt mọi lưới ở cao độ 2,15 m, kể cả lưới không thuộc vỏ.
- **Mảnh vụn ngoài mép sàn.** Là đỉnh lam hoặc vảy của tầng dưới nhô lên. Cắt các lớp vỏ đó cao hơn mặt sàn 3 cm.
- **Vệt đen ở vách chung.** Hai phòng cùng vẽ một vách thì mặt trùng khít. Lệch mỗi vách vài phần nghìn mét.
- **Ô thang thủng nền.** Xây giếng thang kín bốn mặt, thấy bậc đi xuống.
- **Khoảng thông tầng trông như sàn.** Ghi chú ngay dưới hình.
- **Gương trên vỏ.** Đổi thành vật liệu mờ khi dựng mặt bằng, gương chỉ dùng cho phối cảnh.

## Chạy
```
cd vi_du/mat-gio/scripts
python mat_bang.py 6 ../ra 24 1800      # tầng 6, 24 mẫu, rộng 1800 px
cd ../../universe-house/scripts
python mat_bang.py 3 ../ra 24 1800      # tầng 3, hội trường
```
Thử 3 mẫu, 480 px trước. Bản nét mất khoảng 1-2 phút mỗi tầng trên máy 4 nhân. Mở xem từng tầng rồi mới ghép tấm tổng.

## Khi giao
Ghi: công trình nào là giả định, chỗ nào chưa xác minh, "Dựng bằng Blender, không phải ảnh AI". Hình này không thay mặt bằng có kích thước và không thay sơ đồ thoát nạn.
