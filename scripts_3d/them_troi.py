# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Thêm bầu trời chụp thật từ Poly Haven (CC0) vào thư mục troi/: tách mặt trời, đo hướng, độ mạnh, màu nắng, nén nhỏ.
    python them_troi.py ten_trong_goi ma_poly_haven        ví dụ: python them_troi.py chieu rustig_koppie_puresky
Chọn mã có đuôi _puresky tại polyhaven.com/hdris/skies. Cần numpy, opencv-python-headless, OpenEXR."""
import json, math, os, sys, tempfile, urllib.request
import numpy as np
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'troi')
def xu_ly(ten, ma, tep):
    import cv2, OpenEXR
    a = cv2.imread(tep, cv2.IMREAD_UNCHANGED)[..., ::-1].astype(np.float32); h, w = a.shape[:2]; a = a[:h // 2]; L = a @ np.array([.2126, .7152, .0722], np.float32); H = h // 2
    el = (H - np.arange(H) - .5) / H * math.pi / 2; dw = (math.pi / 2 / H) * (2 * math.pi / w) * np.cos(el)[:, None]; m = cv2.GaussianBlur(L, (0, 0), w / 700); y, x = np.unravel_index(m.argmax(), m.shape); u, v = np.meshgrid(np.arange(w), np.arange(H)); du = np.abs(u - x); du = np.minimum(du, w - du) * math.cos(el[y]); r = np.hypot(du, v - y) * 360 / w
    vien = a[(r > 3.2) & (r < 4.2)]; tran = np.percentile(vien, 90, axis=0); tren = np.clip(a - tran, 0, None) * (r < 4)[..., None]; E = (tren * dw[..., None]).sum((0, 1)); a = a - tren      # phần vượt quầng sáng là mặt trời
    troi = (a * (dw * np.sin(el)[:, None])[..., None]).sum((0, 1)); os.makedirs(T, exist_ok=True); OpenEXR.File({'compression': OpenEXR.DWAA_COMPRESSION, 'type': OpenEXR.scanlineimage}, {'RGB': OpenEXR.Channel(a.astype(np.float16).copy())}).write(os.path.join(T, ten + '.exr'))
    f = os.path.join(T, 'troi.json'); D = json.load(open(f, encoding='utf8')) if os.path.exists(f) else {}; lum = lambda c: float(c @ np.array([.2126, .7152, .0722])); D[ten] = dict(nguon=ma, u=round(float((x + .5) / w), 5), cao=round(math.degrees(float(el[y])), 2), nang=[round(float(q), 4) for q in E], troi=[round(float(q), 4) for q in troi], chan=[round(float(q), 4) for q in a[-6:].mean((0, 1))]); json.dump(D, open(f, 'w', encoding='utf8'), indent=1)
    print(ten, D[ten], 'nắng thẳng / trời %.2f' % (lum(E) * math.sin(el[y]) / lum(troi)), '%.1f MB' % (os.path.getsize(os.path.join(T, ten + '.exr')) / 1e6))
if __name__ == '__main__':
    if len(sys.argv) < 3: raise SystemExit(__doc__)
    ten, ma = sys.argv[1:3]; t = os.path.join(tempfile.mkdtemp(), 'a.hdr'); q = urllib.request.Request(f'https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/4k/{ma}_4k.hdr', headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(q, timeout=180) as r, open(t, 'wb') as f: f.write(r.read())
    xu_ly(ten, ma, t); os.remove(t)
