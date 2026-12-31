"""Mặt bằng màu tầng căn hộ điển hình, đọc từ mo_hinh.py"""
import chung, mat_bang_mau as B, mo_hinh as M, math
from mat_bang_mau import *
S = .036; W0, H0 = 1960, 1205
c = canvas.Canvas('../ra/mb.pdf', pagesize=(W0, H0)); c.setFillColor('#ffffff'); c.rect(0, 0, W0, H0, fill=1, stroke=0)
v = Ve(c, 148, 128, S); t = M.TANG[0]; MAU.update(sanh='#fbe6d2', nghi='#dfe9f7', di='#f1ede5')
vb = M.vien(20); v.poly(vb, '#e6d6bb', '#9c8a6c', 1.4)
from shapely.geometry import Polygon, LineString
pv = Polygon(vb)
for y in range(-3000, 28500, 260):
    g = LineString([(-4000, y), (51000, y)]).intersection(pv); [v.poly(list(q.coords), None, '#d3bf9d', .5, False) for q in getattr(g, 'geoms', [g]) if q.length > 0]
for k in range(0, len(vb), 7):       # chậu cây ban công
    x, y = vb[k]; q = (x + (23100 - x) * .017, y + (12600 - y) * .033); v.poly([(q[0] + 330 * math.cos(a / 3), q[1] + 330 * math.sin(a / 3)) for a in range(19)], '#8fbf7d', '#5d8b4e', .6)
v.o(0, 0, M.L, M.W, MAU['di'])
for p in t.phong: [v.o(*q, MAU[p.loai]) for q in (p.r, p.them) if q]
[do_dac(v, d) for d in t.do]
def thang_ngang(x0, x1, y0, y1):
    m = (y0 + y1) / 2; a, b = x0 + 1100, x1 - 1100; n = 11
    for k in range(n + 1): x = a + (b - a) * k / n; v.poly([(x, y0), (x, y1)], None, '#8b8577', .6, False)
    v.o(a, m - 90, b, m + 90, '#ffffff', '#8b8577')
for p in t.phong:
    if p.ten.startswith('Thang'): thang_ngang(p.r[0], p.r[2], p.r[1], p.r[3])
    if p.ten == 'TM': x0, y0, x1, y1 = p.r; v.o(x0 + 180, y0 + 150, x1 - 180, y1 - 150, '#ffffff', '#6d7a80', .8); v.poly([(x0 + 180, y0 + 150), (x1 - 180, y1 - 150)], None, '#6d7a80', .7, False); v.poly([(x0 + 180, y1 - 150), (x1 - 180, y0 + 150)], None, '#6d7a80', .7, False)
v.hinh(M.khoi_tuong(t), DEN); [cua(v, o) for o in t.cua]; h = M.CT / 2
for x, y in M.COT: v.o(x - h, y - h, x + h, y + h, '#111111') if not (9000 < x < 37200 and 9000 < y < 16200) else None
nh = []
def chu(x, y, s, z, f='S', **k): n = len(v.chu); v.text(x, y, s, z, f, **k); nh.extend(v.chu[n:])
for p in t.phong:
    if p.ten.startswith('Hành lang') and 'sau' not in p.ten: chu(23100, 9950, 'Hành lang', 17)
    elif p.ten in ('Ngủ 1', 'Ngủ 2', 'Ngủ 3', 'WC', 'Giặt', 'Kỹ thuật'): x, y = p.nhan or ((p.r[0] + p.r[2]) / 2, (p.r[1] + p.r[3]) / 2); chu(x, y, p.ten, 16)
    elif p.ten.startswith('Thang'): chu((p.r[0] + p.r[2]) / 2, (p.r[1] + p.r[3]) / 2, 'Thang bộ', 16)
chu(23100, 15300, '8 thang máy', 17)
can = {}
for sx in (1, -1):
    for sy in (1, -1):
        X = (lambda x: x) if sx > 0 else (lambda x: M.L - x); Y = (lambda y: y) if sy > 0 else (lambda y: M.W - y)
        for ten, x, xa, xb in (('A', 6350, 0, 12600), ('B', 14480, 12600, 23100)):
            ds = sum(p.dt for p in t.phong if xa < (X(p.r[0]) + X(p.r[2])) / 2 < xb and (0 < (Y(p.r[1]) + Y(p.r[3])) / 2 < 9000 or (ten == 'A' and p.ten == 'Ngủ 3' and sy * 1 and (Y(p.r[1]) + Y(p.r[3])) / 2 < 12600 and (X(p.r[0]) + X(p.r[2])) / 2 < 5400)))
            can.setdefault(ten, []).append(round(ds, 1)); y = Y(4130 if ten == 'A' else 4150); chu(X(x), y + 480, 'Căn ' + ten, 25, 'X', col='#8a1f1b'); chu(X(x), y - 380, vn(ds) + ' m²', 19)
print(can)
v.chu = []
def kt(p, q, off, ng, s):
    P = (lambda k: (k, off)) if ng else (lambda k: (off, k)); v.poly([P(p), P(q)], None, NAU, 1.2, False)
    for k in (p, q): x, y = P(k); v.poly([(x - 230, y - 230), (x + 230, y + 230)], None, NAU, 1.6, False)
    x, y = P((p + q) / 2); v.text(*((x, y + 480) if ng else (x - 480, y)), s, 17, 'S', NAU, 0 if ng else 90, False)
[kt(a, b, 28500, 1, vn((b - a) / 1000)) for a, b in zip(M.TX, M.TX[1:])]; [kt(a, b, -3100, 0, vn((b - a) / 1000)) for a, b in zip(M.TY, M.TY[1:])]
y = 1130 - 0; e = []
vat = [(d[0], M.hinh_do(d)) for d in t.do] + [('cửa', o.quet()) for o in t.cua if o.quet()] + [('tường', M.khoi_tuong(t).difference(U)) for U in [__import__('shapely.ops', fromlist=['x']).unary_union([M.lo(o) for o in t.cua])]]
for s, b in nh: e += [f'{s} đè {k} {[round(q) for q in b.centroid.coords[0]]}' for k, g in vat if b.intersection(g).area > 3000]
for i, (a, b) in enumerate(nh): e += [f'{a} đè chữ {d}' for d, g in nh[i + 1:] if b.intersects(g)]
c.save(); import pymupdf; pymupdf.open('../ra/mb.pdf')[0].get_pixmap(dpi=100).save('../ra/mb.png'); print('\n'.join(e) or 'MẶT BẰNG SẠCH')
