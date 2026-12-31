"""Hậu kỳ đêm: lóa sáng quanh đèn, tách khối, nâng độ rực, làm nét. python hau.py vao ra [cỡ ngang]"""
import sys, cv2, numpy as np
a = cv2.imread(sys.argv[1], -1)[..., :3].astype(np.float32); a /= 65535 if a.max() > 255 else 255; h, w = a.shape[:2]
if len(sys.argv) > 3: W = int(sys.argv[3]); a = np.clip(cv2.resize(a, (W, round(h * W / w)), interpolation=cv2.INTER_LANCZOS4), 0, 1); h, w = a.shape[:2]
l = a ** 2.2; s = np.clip(l - .32, 0, None); B = lambda k: cv2.GaussianBlur(s, (0, 0), w * k)
l = l + .45 * B(.0022) + .30 * B(.008) + .20 * B(.03); b = np.clip(1 - np.exp(-l * 1.55), 0, None) / (1 - np.exp(-1.55)); b = np.clip(b, 0, 1) ** (1 / 2.2)
m = b.mean(2, keepdims=True); b = np.clip(m + (b - m) * 1.14, 0, 1); b = np.clip(b + .55 * (b - cv2.GaussianBlur(b, (0, 0), w * .0007)), 0, 1)
print(sys.argv[2], 'cháy %.2f %%' % (100 * (b.min(2) > .985).mean())); cv2.imwrite(sys.argv[2], (b * 255).round().astype('uint8'), [cv2.IMWRITE_JPEG_QUALITY, 95])
