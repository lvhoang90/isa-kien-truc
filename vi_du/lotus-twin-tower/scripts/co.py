"""Ảnh phát lên LED: cờ đỏ sao vàng (2:3, đỉnh sao cách tâm 1/5 chiều dài) gợn sóng, và bảng chữ chào năm mới."""
import chung, numpy as np, cv2, math
from PIL import Image, ImageDraw, ImageFont
W, H = 1800, 1200; S = 2
def song(w, h):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); u, v = x / w, y / h; p = 2 * np.pi * (2.1 * u + .35 * v + .10 * np.sin(2 * np.pi * v)); return x, y, u, p
def gon(a, bd, dm):
    h, w = a.shape[:2]; x, y, u, p = song(w, h); b = cv2.remap(a, x + bd * .5 * np.cos(p), y + bd * np.sin(p), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); return np.clip(b * (1 - dm + dm * (.5 + .5 * np.cos(p + .6)) ** 1.0)[..., None] , 0, 255).astype(np.uint8)
def vang(a, dm):                          # phần vàng giữ màu rực, chỉ sẫm rất nhẹ theo nếp
    f = a.astype(np.float32); m = (f[..., 1] > .45 * f[..., 0])[..., None]; k = f[..., :1] / np.maximum(f[..., :1].max(), 1); t = np.float32([255, 222, 20] if dm else [255, 236, 150]) * (1 - dm + dm * np.clip(k * 1.6 - .6, 0, 1)); return np.where(m, t, f).clip(0, 255).astype(np.uint8)
im = Image.new('RGB', (W * S, H * S), (218, 8, 14)); d = ImageDraw.Draw(im); R = W * S / 5; r = R * math.sin(math.radians(18)) / math.sin(math.radians(54))
d.polygon([(W * S / 2 + q * math.sin(math.radians(36 * k)), H * S / 2 - q * math.cos(math.radians(36 * k))) for k in range(10) for q in ((R, r)[k % 2],)], fill=(255, 224, 0)); a = np.array(im.resize((W, H), 3)); Image.fromarray(vang(gon(a, 26, .42), .16)).save('../assets/co.png')
def chu(f, w, h, ds, cao):
    im = Image.new('RGB', (w, h), (150, 4, 12)); d = ImageDraw.Draw(im); n = len(ds)
    for i, t in enumerate(ds):
        fs = int(h * cao)
        while True:
            F = ImageFont.truetype(chung.PHONG, fs); b = d.textbbox((0, 0), t, font=F)
            if b[2] - b[0] <= w * .88: break
            fs -= 4
        d.text((w / 2 - (b[0] + b[2]) / 2, h * (.5 + (i - (n - 1) / 2) * .29) - (b[1] + b[3]) / 2), t, font=F, fill=(255, 236, 150))
    Image.fromarray(vang(gon(np.array(im), 0, .35), 0)).save(f)
chu('../assets/chu.png', 1800, 1200, ['HAPPY', 'NEW', 'YEAR'], .32)
# ---- tranh cao phủ mặt sông của tháp: cờ bay mép lượn sóng, chữ vàng, bụi vàng rơi tắt dần; nền tối = đèn tắt, nhìn xuyên kính
PX = 24; TW, TH = int(51.7 * PX), int(80 * PX); C = np.zeros((TH, TW, 3), np.float32); Y, X = np.mgrid[0:TH, 0:TW].astype(np.float32)
fw, fh = 48.0 * PX, 32.0 * PX; fx, fy = 1.85 * PX, 3.2 * PX; u = (X - fx) / fw; p = 2 * np.pi * (1.7 * u - .1 + .22 * (Y - fy) / fh); dy = 1.25 * PX * np.sin(p) * np.clip(.25 + u, .25, 1.1); v = (Y - fy - dy) / fh
F = np.array(im.resize((W, H), 3)).astype(np.float32); K = cv2.remap(F, u * (W - 1), v * (H - 1), cv2.INTER_AREA if 0 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); sh = .5 + .5 * np.cos(p - .9); yl = (K[..., 1] > 110)[..., None]; C += np.where(yl, K * (.86 + .14 * sh[..., None]), K * (.5 + .5 * sh[..., None]))
nen = np.clip((Y / PX - 37) / 3, 0, 1) * np.clip((80 - Y / PX) / 9, 0, 1); C += (nen * (.55 + .45 * np.cos(2 * np.pi * (1.3 * X / TW + .5 * Y / TH))))[..., None] * np.float32([74, 1, 4])
t = Image.new('L', (TW, TH), 0); d = ImageDraw.Draw(t)
for i, c in enumerate(('HAPPY', 'NEW', 'YEAR')):
    Fo = ImageFont.truetype(chung.PHONG, int(13.2 * PX)); b = d.textbbox((0, 0), c, font=Fo); d.text((TW / 2 - (b[0] + b[2]) / 2, (45.5 + 11.2 * i) * PX - (b[1] + b[3]) / 2), c, font=Fo, fill=255)
m = np.array(t).astype(np.float32)[..., None] / 255; gd = (Y / PX - 38) / 32; C = C * (1 - m) + m * (np.float32([255, 236, 160]) * (1 - gd[..., None] * .25) + np.float32([0, -40, -80]) * gd[..., None] * .5); print('chữ rộng nhất', (np.where(m[..., 0].max(0) > .5)[0][[0, -1]] / PX).round(1))
Image.fromarray(C.clip(0, 255).astype(np.uint8)).save('../assets/tranh.png')
