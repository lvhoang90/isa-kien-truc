# Nhà phố: bố trí và tự soát công năng

Dùng khi thiết kế hoặc góp ý nhà phố, nhà ống, biệt thự, nhà ở riêng lẻ. Lỗi hay gặp khi trợ lý tự vẽ mặt bằng: thang đi vào vách cụt, muốn vào phòng này phải đi xuyên phòng ngủ khác, có phòng không có cửa, cánh cửa đập vào nhau. Vì vậy **phải chạy `scripts/soat_nha.py` và hết lỗi rồi mới vẽ đẹp hay dựng 3D**.

## Thứ tự làm
1. Hỏi: kích thước lô, hướng, mấy mặt thoáng, số người ở, số phòng ngủ, chỗ để xe, phòng thờ, có người già hay không. Thiếu thì ghi "giả định".
2. Đặt thang trước. Chọn chỗ thang, tính số bậc từ chiều cao tầng, chừa khoảng đứng ở chân và đầu thang trên mọi tầng.
3. Nối đầu thang với một lối đi chung. Mọi phòng ngủ và ít nhất một vệ sinh mở ra lối đó.
4. Đặt giếng trời hoặc khoảng lùi cho phòng ở giữa nhà.
5. Xếp vệ sinh các tầng thẳng nhau.
6. Khai tệp số liệu, chạy soát, sửa, chạy lại đến khi hết LỖI. Từng dòng NÊN XEM phải đọc và trả lời.
7. Mở phiếu PNG xem bằng mắt, rồi mới sang mặt bằng màu, 3D hoặc bản vẽ.

```
cd scripts
python soat_nha.py --mau ra               # ghi hai căn mẫu 5 x 20 m, một căn đúng, một căn có lỗi cài sẵn
python soat_nha.py nha.json ra            # phiếu PNG, bảng CSV
python soat_nha.py --thu                  # máy tự thử từng loại lỗi
```
Cách nhanh nhất: chép `ra/nha-pho-mau.json` rồi thay số.

## Khai số liệu (mm, gốc ở góc trái phía trước, y tăng vào trong nhà)
| Khóa | Ý nghĩa |
|---|---|
| `lo` | ranh đất `[x0, y0, x1, y1]` |
| `giap` | cạnh sát nhà bên: `x0` trái, `x1` phải, `y0` trước, `y1` sau |
| `tang` | danh sách tầng, từ dưới lên |
| `tang.cao` | chiều cao từ mặt sàn này tới mặt sàn trên |
| `tang.day_san` | bề dày sàn cộng trần, mặc định 150 |
| `tang.san` | phần sàn, tính tới mép ngoài tường |
| `tang.phong` | `ten`, `loai`, `r` (một hoặc nhiều hình chữ nhật, tính lọt lòng); `gam: true` nếu phòng nằm dưới gầm thang; `loi_rieng: true` nếu cố ý chỉ vào từ ngoài, như cửa hàng cho thuê |
| `tang.cua` | `huong` h hoặc v, `c` tim tường, `a` và `b` hai mép, `loai` D1, D2, T (ô trống), S (cửa sổ), `ban_le` a hoặc b, `mo` +1 hoặc -1 là phía cánh quay, `tuong` bề dày tường, `chinh: true` cho cửa chính nếu nhà có nhiều cửa ra ngoài |
| `tang.do` | đồ đạc: `ten`, `r`; `gam: true` nếu tủ nằm dưới gầm thang |
| `tang.thang` | thang đi LÊN từ tầng này, theo thứ tự bước: vế thẳng `{r, len, bac}`, chiếu nghỉ `{r}`, góc bậc rẽ quạt `{r, quat}` |
| `tang.thong_tang` | ô khoét sàn; bỏ trống thì lấy đúng hình thang tầng dưới |

- Hai phòng có mép trùng nhau là thông nhau, không có tường. Có tường thì chừa khoảng hở bằng bề dày tường.
- `len`: `+x`, `-x`, `+y`, `-y`. `bac` là số lần bước lên của vế, kể cả bước lên chiếu nghỉ hoặc lên sàn.
- `quat`: số mặt bậc trong góc rẽ. Chiếu nghỉ phẳng tính là 1.
- Góc hoặc chiếu nghỉ ở đầu hay cuối thang phải có thêm `len`, là hướng bước vào hoặc bước ra. Máy tự cộng lần bước lên góc đó hoặc lên sàn.
- Cửa từ ngoài vào nhà: `c` là tim tường ngoài của tầng dưới cùng. Có sân thì khai sân là một phòng loại `san` và đặt ô trống `T` ở mép sân làm cổng.
- Cửa lùa, cửa cuốn khai `T`, vì không có cánh quay.
- Không khai `chinh` thì máy lấy cửa vào sân, khách hoặc sảnh gần mặt trước nhất.
- Loại phòng: `di khach bep ngu wc tho lam_viec sinh_hoat kho thay_do ban_cong san gieng xe`.

## Máy soát gì
| Nhóm | Nội dung |
|---|---|
| Thang | nằm trọn trong nhà, không đâm tường, không lấn ranh đất; chân và đầu thang có khoảng đứng, không đâm vách, không nằm trong phòng ngủ; đi tới được; bậc cao, mặt bậc, bề rộng; không đụng đầu; các vế nối liền |
| Đường đi | phòng nào cũng vào được từ cửa chính; không đi xuyên phòng ngủ hay vệ sinh (vệ sinh, thay đồ, ban công riêng của phòng ngủ thì được); chỗ hẹp; trong phòng ngủ, khách, bếp, sinh hoạt, làm việc, thờ có nhiều cửa: từ cửa này sang cửa kia không bị đồ, tường hay thang thắt lại (khe dưới 500 mm là LỖI, từ 500 tới dưới 700 là NÊN XEM) |
| Cửa | cánh đập nhau, trúng đồ, trúng thang, trúng ô thang, vướng tường; cửa hẹp; cửa mở ra khoảng không; cửa đi, cửa sổ mở sang nhà bên |
| Phòng | chồng nhau, ra ngoài sàn, sàn vượt ranh đất, phòng ngủ nhỏ, phòng ngủ thiếu tường ngăn, phòng không có ánh sáng trời (ô kính thông sang phòng khác, như bếp, không tính là cửa sổ); cửa lấy sáng nằm hết dưới sàn tầng trên (đi thẳng ra 2,5 m mà không có chỗ nào hở trời từ 400 mm; phòng thông mép từ 2 m với phòng đủ sáng thì không báo; cạnh khai trong `giap` coi như có nhà bên; sân sau bị che hết tới ranh cũng tính là kín) |
| Giữa các tầng | vệ sinh nằm trên bếp, phòng thờ, phòng ngủ; sàn vươn xa |

Mức mặc định, đổi được bằng tham số: lối đi 700, khoảng đầu 2000, bậc cao tối đa 190, mặt bậc 240, vế thang và chiếu nghỉ 800, cửa phòng 750, cửa vệ sinh 650 mm, phòng ngủ 9 m². **Đây là mức tham khảo để soát ý tưởng, chưa đối chiếu tiêu chuẩn, không được trích như quy định.** Hồ sơ thật phải lấy số từ quy chuẩn còn hiệu lực.

## Máy không soát
Kết cấu, móng, điện nước, PCCC và lối thoát nạn, mật độ xây dựng, khoảng lùi, chiều cao được phép, phong thủy, hướng nắng gió. Không biết thang xoắn, nhà có hai cầu thang, lệch tầng, tường xiên hay cong. Góc rẽ quạt chỉ được tính cao độ; mặt bậc ở đó phải tự đo. Chiều cao dưới gầm thang phải tự kiểm. Mới thử trên Linux, với nhà ngang 4 đến 7 m. Không thấy lỗi nghĩa là không thấy lỗi trong bảng trên, không có nghĩa là bản vẽ đã đúng.

Góp ý nhà của người khác: nói chỗ làm tốt trước, rồi nêu số đo, hậu quả và một cách sửa. Không đăng mặt bằng nhà người khác khi chưa được đồng ý.
