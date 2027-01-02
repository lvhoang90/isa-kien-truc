# Nhà hình tự do: từ khối tới mặt bằng đi được

Quy trình rút từ tòa Mắt Gió (văn phòng 9 tầng, lô góc 30 x 40 m, số liệu giả định). Làm đúng thứ tự, bước sau sai thì quay lại bước trước.

1. **Giới hạn.** Dựng hộp lớn nhất được phép xây từ ranh đất, khoảng lùi, mật độ, chiều cao.
2. **Thử khối vuông trước.** Ít nhất bốn phương án cùng diện tích, cùng lõi thang; đo nắng, chấm điểm, thử đổi trọng số xem thứ hạng có lật không.
3. **Một phương trình.** Viết khối tự do thành một hàm ẩn f(x, y, z), tức công thức cho biết một điểm nằm trong hay ngoài nhà: âm là trong. Cắt mặt bằng, chia vỏ, tính kết cấu đều lấy từ hàm này, nên các hình luôn khớp nhau.
4. **Nói cái giá.** Ghi diện tích sàn mất đi so với khối vuông.
5. **Vỏ phẳng hóa.** Ô cong thì chia tam giác; đo độ vênh (bốn góc ô lệch khỏi mặt phẳng bao nhiêu), đếm số mảnh trùng nhau.
6. **Thử lực.** Giải lưới thanh, đổi cỡ ống tới khi không thanh nào quá tải; ghi rõ phần chưa xét: động đất, ổn định, mối nối, móng.
7. **Mặt bằng.** Xếp lõi, phòng, bàn rồi kiểm bằng máy. Từ mọi chỗ ngồi phải tới được cả hai thang.
8. **Mở cổng trong lưới kết cấu.** Liệt kê mọi chỗ người đi xuyên vỏ: cửa thang ra ngoài, cửa sảnh, hai đầu cầu. Cắt ống tại đó, hàn vào khung viền, cắt ống tại mặt tường lõi, rồi giải lại kết cấu. Lần đầu làm Mắt Gió đã quên bước này: ống bịt hai đầu cầu tầng 6 và chắn các lối ra tầng trệt, kiểm toán độc lập mới phát hiện.
9. **Đo cao thông thủy (khoảng trống thật trên đầu).** Với từng tầng, kể cả tầng trệt, trừ vùng vỏ nghiêng dưới 2 m và chỗ ống thép nhô qua sàn. Tính theo trục ống thật, không lấy mặt vỏ. Bước này từng bắt được lối thoát chỉ cao khoảng 1 m mà mặt bằng vẽ phẳng không thấy.
10. **Soát PCCC** theo `references/pccc-hoan-cong.md`, sửa rồi lặp lại từ bước 7.
11. **Dựng ảnh sau cùng.** Mặt bằng còn đổi thì chưa dựng ảnh.

Ảnh gương, nước, kính đổi màu: không đặt trên lối thoát, và phải mô phỏng chói, hội tụ nắng trước khi chốt vật liệu.

# Ghép nhiều khối đa diện: bài học từ Universe House

Nhà đa năng 8 tầng, lô góc 30 x 40 m giả định: bốn khối có 5, 6, 7 và 8 mặt cắm xuyên vào nhau. Mã và số liệu: `vi_du/universe-house/`.

1. **Mỗi khối là một bộ mặt phẳng.** Khai đỉnh, để máy dựng bao lồi rồi đếm số mặt. Điểm nằm trong nhà khi nằm trong ít nhất một khối. Sàn là hợp các lát cắt, nên các khối ăn vào nhau bao nhiêu cũng ra sàn liền.
2. **Cắm xuyên, không xếp chồng.** Chồng lên nhau thì hai lõi thang không đi thẳng. Tìm vị trí khối sao cho phần chung của mọi tầng chứa đủ hai lõi.
3. **Xoay từng lớp cao đúng một tầng.** Lệch rõ mới nhìn ra chủ ý: mẫu dùng 24 độ ở lớp 2 và 14 độ ở lớp 4. Lệch vài độ trông như lỗi thi công. Xoay xong kiểm lại khoảng lùi.
4. **Một khối, một màu, một kiểu mặt.** Bốn màu trầm đủ để mắt tách khối. Chỗ giao nhau để một khe sáng mảnh.
5. **Lớp kính vạn hoa.** Một lớp lát gương, mỗi ô nghiêng vài độ. Nó chỉ đẹp khi có trời, cây, phố thật quanh máy để soi; dựng trên nền trống thì thành mảng xám. Gương có thể gây chói và chim va vào kính: phải mô phỏng và hỏi chuyên môn trước khi chốt.
6. **Không lạm dụng dải đèn.** Nét đèn LED chạy khắp mặt nhà làm khối bị vụn. Bỏ bớt, giữ khe sáng và ánh đèn trong phòng.
7. **Hội trường chiếm hai tầng.** Đặt trong khối lớn nhất, tầng trên khoét sàn nhìn xuống. Kiểm số ghế, lối hông, hai cửa ra, đường ra thang xa nhất. Nâng bậc hàng ghế thì lối hông phải có bậc đi kèm; mẫu này chọn sàn phẳng. Quy định riêng cho phòng khán giả phải tra và tính lại, máy chưa kiểm phần này.
8. **Soát mọi góc rồi mới trình.** Ít nhất tám góc quanh nhà, hai góc từ trên cao, một góc ngước. Góc nào lộ đầu hồi trống hay đất trống thì sửa cảnh, không giấu góc đó.
9. **Tên gọi.** Khối vuông xoay dễ bị gọi theo tên một món đồ chơi có nhãn hiệu. Đặt tên riêng, tra nhãn hiệu trước khi dùng cho dự án thật.
