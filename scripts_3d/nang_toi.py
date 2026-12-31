# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Nâng vùng tối, giữ vùng sáng (kiểu HDR nhẹ), không tạo quầng ở mép. python nang_toi.py anh.png [ra.png] [nâng tối=.3] [nâng chung=.88: nhỏ hơn thì sáng hơn]"""
import sys
import cv2, numpy as np
def nang(tep, k=.3, g=.88, ra=None):
    a = cv2.imdecode(np.fromfile(tep, np.uint8), cv2.IMREAD_COLOR).astype(np.float32) / 255; L = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY); r = 2 * max(8, a.shape[1] // 40) + 1
    b = lambda x: cv2.blur(x, (r, r)); m = b(L); v = b(L * L) - m * m; A = v / (v + .004); B = np.clip(b(A) * L + b(m - A * m), .004, 1); d = L / B      # lọc có dẫn hướng: tách sáng nền và chi tiết
    B2 = B ** g; B2 = B2 + k * (1 - B2) ** 3 * np.sqrt(B2) * (1 - np.exp(-B / .03)); o = a * (B2 * np.clip(d, .2, 4) ** 1.06 / np.maximum(L, .004))[..., None]
    m = o.mean(2, keepdims=True); o = m + (o - m) * 1.06; o = np.where(o > .85, .85 + .15 * np.tanh((o - .85) / .15), o); cv2.imencode('.png', np.clip(o * 255 + .5, 0, 255).astype(np.uint8))[1].tofile(ra or tep)
if __name__ == '__main__': a = sys.argv[1:]; nang(a[0], *(float(q) for q in a[2:4]), ra=a[1] if len(a) > 1 else None)
