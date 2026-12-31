"""Nối ví dụ với bộ mã và phông dùng chung ở gốc gói. Gọi đầu tiên trong mỗi tệp: import chung"""
import os, sys
DAY = os.path.dirname(os.path.abspath(__file__)); GOC = os.path.abspath(os.path.join(DAY, '..', '..', '..')); MA = os.path.join(GOC, 'scripts'); PHONG = os.path.join(GOC, 'assets', 'BeVietnamPro-ExtraBold.ttf')
if not os.path.exists(os.path.join(MA, 'engine.py')): sys.exit('Thiếu thư mục scripts/ ở gốc gói. Hãy giữ nguyên cấu trúc isa-kien-truc/, đừng chép riêng ví dụ ra ngoài.')
if DAY not in sys.path: sys.path.insert(0, DAY)          # mo_hinh.py của ví dụ phải được đọc trước bản ở gốc
if MA not in sys.path: sys.path.append(MA)
os.chdir(DAY)                                            # chạy được từ bất kỳ thư mục nào
