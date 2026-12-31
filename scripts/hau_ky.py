# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Hậu kỳ ảnh từ phoi_canh.py: bóng khe góc, xa mờ dần, nâng sáng, lóa nhẹ. Đây là bước làm ảnh hết bệt.
python hau_ky.py <thư mục> <góc>      (cần numpy, pillow, scipy, OpenEXR)"""
import os, sys, numpy as np, OpenEXR
from PIL import Image
from scipy.ndimage import gaussian_filter as G, maximum_filter as MX, median_filter as MD
d, k = sys.argv[1], sys.argv[2]; vao = os.path.join(d, 'phoi-canh-' + k)
a = np.asarray(Image.open(vao + '.png').convert('RGB')).astype(np.float32) / 255
C = {n: c for p in OpenEXR.File(vao + '.exr', separate_channels=True).parts for n, c in p.channels.items()}; f = lambda e: [C[n].pixels for n in C if n.endswith(e)][0]
z = f('Depth.Z' if any(n.endswith('Depth.Z') for n in C) else 'Depth.V'); ao = f('AO.R' if any(n.endswith('AO.R') for n in C) else 'Occlusion.R')
z = MD(z, 3); troi = z > 1500; ao = G(np.clip(ao, 0, 1), 1.2); a *= np.where(troi, 1, .62 + .38 * ao)[..., None]
h = np.where(troi, 0, 1 - np.exp(-np.clip(z - 45, 0, None) / 260))[..., None] * .8; h = np.where(troi[..., None], MX(h, (3, 3, 1)) * .45, h); a = a * (1 - h) + np.array([.80, .88, .95]) * h
wh = np.percentile(a[~troi].max(1), 98.5); a = np.clip(a / wh * .95, 0, 1.2); L = a.mean(2, keepdims=True); L2 = np.clip(L, 0, 1) ** .95; L2 = L2 - .035 * np.sin(2 * np.pi * L2)
a = L2 + (a - L) * L2 / np.maximum(L, .02) * .97; s = np.clip(a - .9, 0, 1); a = a + .15 * np.stack([G(s[..., i], a.shape[1] / 90) for i in range(3)], 2)
Image.fromarray((np.clip(a, 0, 1) * 255).round().astype('uint8')).save(vao + '_dep.png'); trang = float((np.clip(a, 0, 1).min(2)[~troi] > .985).mean()); print('XONG', vao + '_dep.png', '| cháy trắng %.1f %%' % (100 * trang), '(nên dưới 5 %; hơn thì giảm exposure)')
