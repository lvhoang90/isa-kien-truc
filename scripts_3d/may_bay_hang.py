# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Máy bay theo bản vẽ ba mặt công bố: A321 (Airbus AC A321, 07/2026), A350-900 (Airbus AC, bản sơ bộ 12/2012), 787-9 (Boeing D6-58333 Rev Q, 10/2025).
ISA Airlines, AndrewH Airways, FastMarcom Air là hãng giả định, không liên quan doanh nghiệp nào trùng hoặc gần tên. Muốn máy bay trung tính thì đặt HANG=0.
    may_bay_hang(x, y, goc, hang, loai, ...)   hang: isa, adh, fast;  loai: a321, a350, b787"""
import os, sys, math, bpy, numpy as np
from mathutils import Matrix, Vector
from PIL import Image, ImageDraw, ImageFont
from nen3d import *
import nen3d as K_
from xe_may import banh
from san_bay_song import vat_lieu_san_bay
G = os.path.dirname(os.path.abspath(__file__)); PI = math.pi; C_, S_ = math.cos, math.sin
P_ = lambda s: [tuple(float(v) for v in q.split(',')) for q in s.split()]
# số đo mét: x tính từ mũi, z trên mặt đất, đọc từ bản vẽ; cánh: (y, mép trước, dây cung, z, dày, nghiêng)
LOAI = dict(
 a321=dict(L=44.51, k=32.49, x0=181, zg=432, tren='181,327 186,313 200,303 222,292 245,273 262,262 290,252 330,244 400,238 1270,238 1350,236 1450,242 1560,248 1600,254 1627,261', duoi='181,327 190,345 215,359 250,368 300,373 360,374 1180,374 1250,370 1320,360 1450,331 1560,300 1627,280',
  rong='0,0 .3,.5 .9,.92 1.9,1.36 3.1,1.72 4.8,1.96 5.6,1.975 33.4,1.975 36.1,1.75 39.1,1.26 41,.94 42.2,.8 43.2,.6 44.2,.32 44.51,.2', w=(4.36, 4.84, 3.25, (2.45, 2.85)), win=(4.49, .533, .115, .17, 6.05, 34.8), cua=[(5.04, .84, 3.45, 5.40), (18.70, .55, 3.75, 4.92), (19.54, .55, 3.75, 4.92), (26.82, .80, 3.5, 5.25), (36.47, .84, 3.6, 5.5)],
  canh=[(0, 16.1, 7.2, 2.60, .13, 0), (1.6, 17.2, 6.07, 2.65, .13, 0), (6.35, 19.35, 3.92, 3.0, .115, 0), (16.2, 24.45, 1.62, 3.72, .10, 4), (17.0, 24.95, 1.45, 3.86, .09, 22), (17.55, 25.45, 1.25, 4.30, .085, 58), (17.78, 26.0, 1.05, 5.05, .08, 76), (17.90, 26.95, .72, 6.22, .08, 82)],
  dn=[(0, 38.6, 4.2, 4.95, .10, 0), (1.34, 39.4, 3.1, 5.0, .10, 0), (6.0, 42.35, 1.35, 5.45, .09, 0), (6.22, 42.75, .92, 5.47, .07, 0)], dd=[(5.3, 35.0, 42.35), (5.75, 36.0, 42.4), (6.15, 36.75, 42.5), (6.95, 37.55, 42.72), (11.4, 41.55, 43.5), (11.72, 41.95, 43.63), (11.85, 42.5, 43.67)],
  dc=(15.4, 19.0, 20.9, 5.75, 1.80, 1.36, 0), mui=(5.07, .38, 0), chinh=(21.97, 3.80, .58, 1), bung=(14.9, 26.3, 1.72, 2.15)),
 a350=dict(L=65.26, k=23.58, x0=54, zg=942, tren='54,848 60,832 75,815 100,797 115,780 130,770 160,757 200,747 270,741 1190,741 1300,747 1400,755 1520,763 1593,768', duoi='54,848 62,862 85,870 120,878 180,883 230,884 1110,884 1180,878 1280,862 1400,836 1500,813 1593,791',
  rong='0,0 .5,.77 1.3,1.32 2.4,1.82 3.8,2.15 6,2.54 8.8,2.87 11,2.98 47.9,2.98 52.3,2.65 55.6,2.1 58.4,1.49 61.1,1.05 63.3,.88 65.26,.28', w=(5.96, 6.64, 3.8, (2.75, 3.3)), win=(6.15, .63, .13, .20, 8.3, 51.3), cua=[(6.85, 1.07, 5.08, 7.25), (18.85, 1.07, 5.08, 7.25), (37.93, 1.07, 5.08, 7.25), (52.55, 1.07, 5.08, 7.25)],
  canh=[(0, 21.0, 15.0, 4.2, .13, 0), (2.7, 22.6, 13.3, 4.3, .13, 0), (4.5, 23.8, 12.1, 4.45, .125, 0), (10.5, 28.4, 7.9, 5.05, .11, 0), (20.4, 35.3, 4.3, 6.2, .10, 3), (28.4, 40.95, 2.35, 7.2, .095, 8), (29.9, 42.0, 2.05, 7.55, .09, 22), (31.2, 43.2, 1.75, 8.15, .085, 38), (32.0, 44.6, 1.3, 8.85, .08, 52), (32.37, 46.1, .55, 9.4, .08, 62)],
  dn=[(0, 57.2, 6.8, 6.6, .10, 0), (1.6, 58.4, 5.3, 6.65, .10, 0), (8.8, 63.95, 2.35, 7.4, .09, 0), (9.40, 65.0, 1.7, 7.47, .08, 0), (9.62, 66.2, .6, 7.5, .07, 0)], dd=[(7.5, 53.0, 62.1), (8.25, 54.6, 62.4), (8.7, 55.65, 62.6), (9.5, 56.45, 62.95), (16.3, 62.9, 66.4), (16.8, 63.5, 66.62), (17.0, 64.3, 66.7)],
  dc=(21.97, 28.1, 30.2, 10.5, 2.72, 1.95, 0), mui=(4.63, .53, 0), chinh=(33.29, 5.30, .70, 2), bung=(19.6, 42.8, 2.05, 3.2)),
 b787=dict(L=62.0, k=24.42, x0=43, zg=1420, tren='43,1328 48,1318 70,1295 95,1272 120,1255 155,1242 210,1230 280,1226 1180,1226 1280,1229 1400,1240 1490,1258 1557,1274', duoi='43,1328 50,1343 75,1355 130,1366 220,1371 1160,1371 1250,1360 1400,1328 1557,1286',
  rong='0,0 .4,.68 1.35,1.24 2.75,1.74 5,2.3 7.25,2.75 9,2.885 46,2.885 49.4,2.53 52.7,1.96 56,1.4 57.8,1.18 59.7,.73 62,.22', w=(5.45, 6.16, 3.55, (2.5,)), win=(5.74, .62, .14, .235, 8.2, 48.5), cua=[(6.31, 1.07, 4.6, 6.55), (18.3, 1.07, 4.6, 6.55), (35.4, 1.07, 4.6, 6.55), (49.6, 1.07, 4.6, 6.55)],
  canh=[(0, 20.2, 13.5, 4.1, .13, 0), (2.8, 21.7, 12.0, 4.3, .13, 0), (4, 22.7, 11.0, 4.4, .125, 0), (8, 25.5, 8.4, 4.8, .11, 2), (12.5, 28.6, 6.15, 5.35, .10, 3), (20, 33.75, 4.2, 6.5, .10, 5), (26.8, 38.4, 2.4, 7.65, .095, 8), (28.8, 40.4, 1.65, 8.1, .09, 10), (29.7, 41.95, .75, 8.3, .09, 11), (30.04, 43.1, .25, 8.36, .09, 11)],
  dn=[(0, 53.0, 6.9, 5.6, .10, 0), (2, 54.4, 5.3, 5.7, .10, 0), (9.0, 60.3, 2.0, 6.55, .09, 0), (9.6, 61.2, 1.4, 6.62, .08, 0), (9.9, 62.2, .6, 6.65, .07, 0)], dd=[(6.7, 48.2, 58.15), (7.75, 49.8, 58.55), (8.27, 51.1, 58.75), (9.2, 52.3, 59.1), (15.6, 58.6, 61.6), (16.2, 59.4, 61.85), (16.55, 61.0, 62.0)],
  dc=(20.8, 26.4, 28.7, 9.91, 2.78, 1.92, 1), mui=(5.41, .50, 0), chinh=(31.24, 4.90, .66, 2), bung=(18.9, 38.2, 1.95, 3.1)))
LOAI['a321ceo'] = dict(LOAI['a321'], cua=[(5.02, .84, 3.45, 5.40), (13.84, .76, 3.5, 5.35), (24.79, .76, 3.5, 5.35), (36.58, .84, 3.6, 5.5)], dc=(15.6, 19.6, 20.7, 5.75, 1.86, 1.20, 0))
def _do(D):
    if 'f' in D: return D
    q = lambda s: np.array([((x - D['x0']) / D['k'], (D['zg'] - y) / D['k']) for x, y in P_(s)]); a, b_, r = q(D['tren']), q(D['duoi']), np.array(P_(D['rong'])); u = lambda T: (lambda x: np.interp(x, T[:, 0], T[:, 1]))
    X = np.unique(np.concatenate([np.linspace(0, 1, 36) ** 2 * 7, np.linspace(7, D['L'] * .72, 24), np.linspace(D['L'] * .72, D['L'], 46)])); t, d, w = u(a)(X), u(b_)(X), u(r)(X)
    def mem(v, x0=None):           # làm mềm nét gãy của bản vẽ, giữ hai đầu
        for _ in range(3): v = np.concatenate([[v[0]], .25 * v[:-2] + .5 * v[1:-1] + .25 * v[2:], [v[-1]]])
        return v
    s = np.sqrt(np.clip(X, 0, 1.2) / 1.2); t[X < 1.2] = a[0, 1] + (u(a)(1.2) - a[0, 1]) * s[X < 1.2]; d[X < 1.2] = a[0, 1] + (u(b_)(1.2) - a[0, 1]) * s[X < 1.2]; w[X < 1.2] = u(r)(1.2) * s[X < 1.2]; t, d, w = mem(t), mem(d), mem(w)
    D['X'] = X; D['f'] = dict(zc=lambda x: np.interp(x, X, (t + d) / 2), h=lambda x: np.interp(x, X, (t - d) / 2), w=lambda x: np.interp(x, X, w)); D['Zc'], D['H'] = (t + d) / 2, (t - d) / 2; D['W'] = w; m = np.argmin(abs(X - D['L'] * .3)); D['zc'], D['R'] = D['Zc'][m], D['H'][m]; return D
# ------------------------------------------------ sơn: hàm màu theo tọa độ thật (x từ mũi, z cao, s cung dọc thân), 0..1 sRGB
def _anh(n): 
    f = os.path.join(G, '..', 'assets', 'hang_bay', n + '.png'); return np.asarray(Image.open(f).convert('L'), float) / 255
def _lay(m, u, v):
    """Lấy mẫu mặt nạ, u ngang 0..1, v dọc 0..1 từ trên."""
    h, w = m.shape; x, y = u * w - .5, v * h - .5; ok = (u > 0) & (u < 1) & (v > 0) & (v < 1); x, y = np.clip(x, 0, w - 1.01), np.clip(y, 0, h - 1.01); i, j = x.astype(int), y.astype(int); f, g = x - i, y - j; i2, j2 = np.minimum(i + 1, w - 1), np.minimum(j + 1, h - 1)
    return ((m[j, i] * (1 - f) + m[j, i2] * f) * (1 - g) + (m[j2, i] * (1 - f) + m[j2, i2] * f) * g) * ok
def _chu(s, f, bong=0, cao=160):
    if not s.strip(): return np.zeros((40, 160))
    F = ImageFont.truetype(f, cao); l, t, r, b_ = F.getbbox(s); im = Image.new('L', (r - l + 20 + int(bong * cao), b_ - t + 20)); ImageDraw.Draw(im).text((10 - l, 10 - t), s, 255, F); a = np.asarray(im.transform(im.size, Image.AFFINE, (1, bong, -bong * im.size[1] * .5, 0, 1, 0), Image.BICUBIC), float) / 255; return a
_mem = lambda v, e: np.clip(.5 + v / e, 0, 1)        # cạnh mềm rộng e mét
def _tron(C, m, mau_):
    m = m[..., None]; return C * (1 - m) + np.array(mau_, float) * m
def _sao(dx, dz, r):
    a = np.arctan2(dx, dz); k = 2 * PI / 5; t = np.abs((a + k / 2) % k - k / 2); d = np.hypot(dx, dz); c = r * .382 * S_(k / 2) ; ri = r * .382; x, y = d * np.sin(t), d * np.cos(t); x1, y1, x2, y2 = 0, r, ri * S_(k / 2), ri * C_(k / 2); return _mem(-((x - x1) * (y1 - y2) + (y - y1) * (x2 - x1)) / math.hypot(x2 - x1, y2 - y1), .015)
def _co(C, xx, z, x0, z0, w):
    """Cờ đỏ sao vàng, xx là hoành độ khi nhìn thẳng vào mặt đó."""
    m = _mem(w / 2 - abs(xx - x0), .012) * _mem(w / 3 - abs(z - z0), .012); C = _tron(C, m, (.80, .03, .05)); return _tron(C, _sao(xx - x0, z - z0, w * .2), (1, .82, .05))
HAI, KIM = (.035, .095, .200), (.735, .560, .300); LUC, LUC2, NGA, DONG_ = (.060, .185, .160), (.040, .135, .118), (.950, .920, .860), (.780, .560, .385); COB, SAN = (.030, .085, .760), (.985, .270, .130)
FN = lambda b_='SemiBold': os.path.join(G, '..', 'assets', f'BeVietnamPro-{b_}.ttf')
def _in(C, m, xv, sv, x0, x1, s0, mau_):
    """In mặt nạ m từ x0 đến x1 (tọa độ nhìn), chân chữ ở s0."""
    h = (x1 - x0) * m.shape[0] / m.shape[1]; return _tron(C, _lay(m, (xv - x0) / (x1 - x0), 1 - (sv - s0) / h), mau_)
def _son(hang, D, x, z, s, ben, phan, reg):
    """Màu nền và hình in. ben=-1 mặt trái (mũi bên trái), +1 mặt phải. xv là hoành độ nhìn: trái sang phải."""
    L, R, zc = D['L'], D['R'], D['zc']; xv = x if ben < 0 else -x; vx = lambda a, b_: (a, b_) if ben < 0 else (-b_, -a); C = np.zeros(x.shape + (3,)); zr = (z - zc) / R; zw = D['win'][0] - zc; q = s
    d0, d1 = D['dd'][0], D['dd'][-1]
    # ba hãng giả định: ISA Airlines, AndrewH Airways, FastMarcom Air
    u = x / L; big = L > 50; zt = d0[0] + (d1[0] - d0[0]) * .47; dd = lambda k: np.interp(zt, [p[0] for p in D['dd']], [p[k] for p in D['dd']]); xt = (dd(1) + dd(2)) / 2; H_ = d1[0] - d0[0]; b0 = zw + D['win'][3] + (.42 if big else .24); dx_ = -1 if ben < 0 else 1; ug = np.linspace(0, 1, 801); nk = np.exp(-(np.linspace(-2.4, 2.4, 121) ** 2) / 2); nk /= nk.sum(); muot = lambda X_, Y_: np.interp(u, ug, np.convolve(np.pad(np.interp(ug, X_, Y_), 60, mode='reflect', reflect_type='odd'), nk, 'valid'))
    if hang == 'isa':
        C[:] = (.945, .945, .935)
        if phan == 'than':
            e = muot((0, .05, .30, .60, .74, .86, .97, 1), (-1.05, -.84, -.70, -.60, -.36, .22, 1.35, 1.6)); C = _tron(C, _mem((e + .075 - zr) * R, .015), KIM); C = _tron(C, _mem((e - zr) * R, .015), HAI)
            a, w = (10.35, 7.5) if big else (8.7, 7.9); g = 2.0 if big else 1.75; b0 += .12; C = _in(C, _anh('isa_chu'), xv, q, *vx(a, a + w), b0, HAI); C = _in(C, _anh('isa_bieu'), xv, q, *vx(a - g - .5, a - .5), b0 - .30, KIM)
        else: C[:] = HAI; g = H_ * .52; C = _in(C, _anh('isa_bieu') if ben > 0 else _anh('isa_bieu')[:, ::-1], xv, z, *vx(xt - g / 2, xt + g / 2), zt - g * .30, KIM)
    if hang == 'adh':
        C[:] = LUC
        if phan == 'than':
            e = muot((0, .04, .35, .70, .84, .96, 1), (-.86, -.68, -.58, -.48, -.18, .95, 1.3)); C = _tron(C, _mem((e + .085 - zr) * R, .015) * _mem((zr - e) * R, .015), DONG_); C = _tron(C, _mem((e - zr) * R, .015), LUC2)
            a, w = (7.45, 9.7) if big else (6.6, 9.0); b0 += .12; C = _in(C, _anh('adh_chu'), xv, q, *vx(a, a + w), b0, NGA)
        else: C[:] = LUC2; g = H_ * .47; [C := _in(C, _anh(n_), xv, z, *vx(xt - g / 2, xt + g / 2), zt - g * .43, c_) for n_, c_ in (('adh_than', NGA), ('adh_ngang', DONG_))]
    if hang == 'fast':
        C[:] = (.955, .958, .965); k_ = .62
        if phan == 'than':
            v = x - z * k_ ; a = L * .635; C = _tron(C, _mem(v - a, .02), COB); C = _tron(C, _mem(v - a + 1.55, .02) * _mem(a - .55 - v, .02), SAN); C = _tron(C, _mem(v - a + 2.75, .02) * _mem(a - 2.15 - v, .02), COB)
            w = 9.4 if big else 10.2; a = 8.2 if big else 6.6; C = _in(C, _anh('fast_chu'), xv, q, *vx(a, a + w), zw + D['win'][3] + (.30 if big else .16), COB)
        else: C[:] = COB; g = H_ * .54; [C := _in(C, _anh(n_), xv, z, *vx(xt - g / 2, xt + g / 2), zt - g * .40, c_) for n_, c_ in (('fast_than', (.97, .97, .98)), ('fast_giua', SAN))]
    if phan == 'duoi': w = 1.15 if L > 50 else .75; zt = d1[0] - (.95 if L > 50 else .55); xt = np.interp(zt, [p[0] for p in D['dd']], [p[2] for p in D['dd']]) - (1.45 if L > 50 else .95); C = _co(C, xv, z, xt * (1 if ben < 0 else -1), zt, w)
    if phan == 'than':       # số đăng bạ và kiểu máy bay trước cửa cuối
        den_ = {'isa': HAI, 'adh': NGA, 'fast': (.97, .97, .98)}[hang]; xc = D['cua'][-1][0] - (1.3 if L < 50 else 1.6); w = 1.75 if L < 50 else 2.5; C = _in(C, _chu(reg, FN('SemiBold'), .15), xv, q, *vx(xc - w, xc), zw + .42, den_)
        ten = {'a321': 'AIRBUS A321neo', 'a321ceo': 'AIRBUS A321', 'a350': 'AIRBUS A350-900', 'b787': 'BOEING 787-9'}[D['ten']]; C = _in(C, _chu(ten, FN('SemiBold')), xv, q, *vx(xc - w * 1.05, xc - .05), zw - .62, den_)
    return np.clip(C, 0, 1)
def _chi_tiet(C, D, x, z, s, a, hang):
    """Kính buồng lái, ô cửa sổ, cửa khách, cửa hàng, đường ghép tấm vỏ."""
    zw, buoc, rw, rh, x0, x1 = D['win']; sw = zw - D['zc']; vien = {'isa': (.80, .86, .88), 'fast': (.86, .86, .87), 'adh': (.62, .65, .70)}[hang]; kinh = (.030, .038, .050)
    for p in np.arange(D['L'] * .12, D['L'] * .84, D['L'] * .073): C = C * (1 - .13 * _mem(.010 - abs(x - p), .010))[..., None]
    C = C * (1 - .10 * (_mem(.009 - abs(s - (sw + .62)), .010) + _mem(.009 - abs(s - (sw - 1.55)), .010)) * (x > 5) * (x < D['L'] * .8))[..., None]
    k = np.round((x - x0) / buoc); xc = x0 + k * buoc; ok = (xc >= x0) & (xc <= x1)
    for c_ in D['cua']: ok &= abs(xc - c_[0]) > c_[1] / 2 + .22 if c_[1] > .6 else abs(xc - c_[0]) > -1
    def sr(w, h, r): dx, dz = np.maximum(abs(x - xc) - (w - r), 0), np.maximum(abs(s - sw) - (h - r), 0); return r - np.hypot(dx, dz) + np.minimum(0, 0)
    C = _tron(C, _mem(sr(rw + .032, rh + .032, rw), .012) * ok * .75, vien); C = _tron(C, _mem(sr(rw, rh, rw * .92), .012) * ok, kinh)
    for xd, w, z0, z1 in D['cua']:
        r = .13; cx, cz = xd, (z0 + z1) / 2 - D['zc']; dx, dz = abs(x - cx) - (w / 2 - r), abs(s - cz) - ((z1 - z0) / 2 - r); d = np.hypot(np.maximum(dx, 0), np.maximum(dz, 0)) + np.minimum(np.maximum(dx, dz), 0) - r; C = _tron(C, _mem(.026 - abs(d), .012) * .95, {'isa': (.95, .96, .97), 'adh': (.42, .52, .48), 'fast': (.90, .91, .93)}[hang]); C = C * (1 - .5 * _mem(.008 - abs(d + .045), .008))[..., None]
        if w > .6: C = _tron(C, _mem(.085 - np.hypot(x - cx, (s - sw) * .72), .012), kinh); C = _tron(C, _mem(.11 - abs(x - cx + .16), .01) * _mem(.025 - abs(s - cz + .15), .01), (.55, .57, .60)); C = _tron(C, _mem(w / 2 - abs(x - cx), .01) * _mem(.03 - abs(s - (z0 - D['zc'] - .05)), .01), (.60, .62, .64))
    # kính buồng lái: dải giữa hai cao độ, chia nan
    z0, z1, xe_, nan_ = D['w']; m = _mem(z - z0 - .10 * np.clip((x - xe_ + .7) / .7, 0, 1), .015) * _mem(z1 - z - .06 * np.clip((x - xe_ + .9) / .9, 0, 1), .015) * _mem(xe_ - .25 * (z - z0) / (z1 - z0) - x, .015); n = _mem(np.abs(a - PI / 2) * D['f']['h'](x) - .035, .012)
    for p in nan_: n = n * _mem(abs(x - p - .35 * (z - z0) / (z1 - z0) + .15) - .028, .012)
    if D['ten'] == 'a350': dd = _mem(z - z0 + .10, .02) * _mem(z1 + .10 - z, .02) * _mem(xe_ + .16 - x, .02); C = _tron(C, dd, (.015, .016, .018)); C = _tron(C, m * n, (.075, .095, .115)); return C
    return _tron(_tron(C, m, (.30, .31, .32) if D['ten'] != 'b787' else (.06, .065, .07)), m * n, (.022, .030, .040))
def _luu(ten, C, nham=.22, kim=0, coat=.45):
    H, W = C.shape[:2]; im = bpy.data.images.new(ten, W, H); im.colorspace_settings.name = 'sRGB'; P = np.ones((H, W, 4), np.float32); P[..., :3] = C[::-1]; im.pixels.foreach_set(P.ravel()); im.pack(); q = vl(ten, (.8, .8, .8), nham, kim); q['be_mat'] = 'khong'; t = q.node_tree; i = t.nodes['Principled BSDF'].inputs; n = t.nodes.new('ShaderNodeTexImage'); n.image = im; n.extension = 'EXTEND'; t.links.new(n.outputs[0], i['Base Color']); i['Coat Weight'].default_value = coat; i['Coat Roughness'].default_value = .03
    # bụi bay rất nhẹ và độ gợn của tấm vỏ để phản chiếu không phẳng như nhựa
    z = t.nodes.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value = 1.1; z.inputs['Detail'].default_value = 4; o = t.nodes.new('ShaderNodeTexCoord'); t.links.new(o.outputs['Object'], z.inputs['Vector']); u = t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .035; u.inputs['Distance'].default_value = .05; t.links.new(z.outputs[0], u.inputs['Height']); t.links.new(u.outputs[0], i['Normal']); M[ten] = q; return ten
def _m(ten, mau_, n=.2, k=0):
    if ten not in M: M[ten] = vl(ten, mau_, n, k); M[ten]['be_mat'] = 'khong'
    return ten
lin = lambda c_: tuple(v / 12.92 if v < .04045 else ((v + .055) / 1.055) ** 2.4 for v in c_)
def _luoi_uv(ten, V, F, UV, m, tron=True):
    me = bpy.data.meshes.new(ten); me.from_pydata(V, [], F); u = me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv', [c_ for p in me.polygons for v in p.vertices for c_ in UV[v]]); me.materials.append(M[m]); me.polygons.foreach_set('use_smooth', [tron] * len(me.polygons)); me.update(); return me
AIRF = [(1, .02), (.80, .36), (.55, .78), (.28, 1), (.10, .72), (.02, .30), (0, 0), (.02, -.20), (.10, -.36), (.28, -.42), (.55, -.26), (.80, -.10), (1, -.02)]
def _canh_(T, e, m):
    from xe_may import _ghep
    H = [[(x + u * c_, e * (y - S_(math.radians(f)) * v * c_ * d / 2), z + C_(math.radians(f)) * v * c_ * d / 2) for u, v in AIRF] for y, x, c_, z, d, f in T]; return luoi_(m, *_ghep(H if e > 0 else H[::-1]))
def _noi(T, n=4):
    o = []
    for i in range(len(T) - 1):
        a, b_, c_, d = T[max(0, i - 1)], T[i], T[i + 1], T[min(len(T) - 1, i + 2)]
        for t in [j / n for j in range(n)]: o.append(tuple(b_[k] + (c_[k] - b_[k]) * t if i < 3 else .5 * (2 * b_[k] + (c_[k] - a[k]) * t + (2 * a[k] - 5 * b_[k] + 4 * c_[k] - d[k]) * t * t + (3 * b_[k] - 3 * c_[k] + d[k] - a[k]) * t ** 3) for k in range(len(b_))))
    return o + [T[-1]]
def _dung(hang, loai, reg, k, den):
    from xe_may import _ghep
    vat_lieu_san_bay(); D = _do(dict(LOAI[loai], ten=loai)); L = D['L']; f = D['f']; t = f'mbh_{hang}_{loai}_{reg}_{k}'; ME = []; X = np.unique(np.concatenate([D['X'], np.arange(0, L, .5)])); N = 48
    for ben, e in ((-1, 1), (1, -1)):       # mặt trái có y dương khi mũi hướng +x sau khi quay; vẽ theo từng nửa thân
        W = int(L * k); H = int(PI * D['R'] * k); xs = (np.arange(W) + .5) / k; xs = xs if ben < 0 else L - xs; x, a = np.meshgrid(xs, PI / 2 - (np.arange(H) + .5) / H * PI); z = f['zc'](x) + f['h'](x) * np.sin(a); s = D['R'] * np.arcsin(np.clip((z - D['zc']) / D['R'], -1, 1)); C = _son(hang, D, x, z, s, ben, 'than', reg); C = _chi_tiet(C, D, x, z, s, a, hang); C = C * (1 - .05 * np.clip(-np.sin(a), 0, 1) ** 2)[..., None]; m = _luu(f'{t}_{ben}', C)
        V = []; UV = []; F = []
        for xi in X:
            for j in range(N + 1): an = -PI / 2 + PI * j / N; V.append((-xi, -ben * -1 * f['w'](xi) * C_(an) * (1 if True else 1), f['zc'](xi) + f['h'](xi) * S_(an))); UV.append((xi / L if ben < 0 else 1 - xi / L, j / N))
        for i in range(len(X) - 1):
            for j in range(N): q = i * (N + 1) + j; w = (q, q + 1, q + N + 2, q + N + 1); F.append(w if ben < 0 else w[::-1])
        # mặt trái máy bay nằm phía y dương (mũi hướng +x)
        V = [(vx_, (abs(vy) if ben < 0 else -abs(vy)), vz) for vx_, vy, vz in V]; F = [q[::-1] for q in F]; ME.append(_luoi_uv(f'{t}_than{ben}', V, F, UV, m))
        # đuôi đứng: lưới theo mép trước, mép sau; dày theo biên dạng
        dd = D['dd']; z0, z1 = dd[0][0], dd[-1][0]; xa, xb = dd[0][1] - .1, max(p[2] for p in dd) + .1; W2, H2 = int((xb - xa) * k), int((z1 - z0 + .1) * k); xs = xa + (np.arange(W2) + .5) / k; xs = xs if ben < 0 else (xa + xb) - xs; x, z = np.meshgrid(xs, z1 + .05 - (np.arange(H2) + .5) / k); C = _son(hang, D, x, z, z - D['zc'], ben, 'duoi', reg); te = np.interp(z, [p[0] for p in dd], [p[2] for p in dd]); le = np.interp(z, [p[0] for p in dd], [p[1] for p in dd]); C = C * (1 - .35 * _mem(.012 - abs(x - te + .30 * (te - le)), .012))[..., None]; C = _tron(C, _mem(.16 - (x - le), .02) * (z > dd[3][0] + 1.2) * (z < z1 - .5), (.62, .63, .64)); m = _luu(f'{t}_d{ben}', C); V, UV, F = [], [], []; Zs = np.unique(np.concatenate([[p[0] for p in dd], np.linspace(z0, z1, 26)])); U = [(0, 0), (.012, .30), (.05, .58), (.14, .88), (.30, 1), (.50, .86), (.70, .55), (.88, .22), (1, .02)]
        for zz in Zs:
            a_, b_ = np.interp(zz, [p[0] for p in dd], [p[1] for p in dd]), np.interp(zz, [p[0] for p in dd], [p[2] for p in dd])
            for u, v in U: xx = a_ + u * (b_ - a_); dm = .048 * min(b_ - a_, 6.5) * v; V.append((-xx, dm if ben < 0 else -dm, zz)); UV.append(((xx - xa) / (xb - xa) if ben < 0 else 1 - (xx - xa) / (xb - xa), (zz - z0 + .05) / (z1 - z0 + .1)))
        n = len(U); F = [((i * n + j), (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(len(Zs) - 1) for j in range(n - 1)]; F += [tuple(range((len(Zs) - 1) * n, len(Zs) * n))]; F = F if ben < 0 else [q[::-1] for q in F]; ME.append(_luoi_uv(f'{t}_duoi{ben}', V, F, UV, m))
    son1 = _m('mbh_' + hang, lin({'isa': HAI, 'adh': LUC2, 'fast': COB}[hang]), .14); bung = _m('mbh_' + hang, (0, 0, 0)); can = _m('mbh_canh', (.46, .48, .50), .30, .15); vien = _m('mbh_nhom', (.80, .81, .82), .16, 1); toi = _m('mbh_toi', (.018, .018, .020), .5, .4); w_l = 'mbh_' + hang; M['mbh_canh'] if 0 else 0
    for n_ in (son1, w_l): i = M[n_].node_tree.nodes['Principled BSDF'].inputs; i['Coat Weight'].default_value = 1; i['Coat Roughness'].default_value = .03
    q = []; T = _noi([(y, x, c_, z, d, a) for y, x, c_, z, d, a in D['canh']]); T = [(y, -x, -c_, z, d, a) for y, x, c_, z, d, a in T]; cat = next(i for i, p in enumerate(T) if p[0] > (17.0 if L < 50 else 30.6 if loai == 'a350' else 99)) if loai != 'b787' else len(T)
    xc, xs_, xe_, ye, ze, re, rang = D['dc'][0], D['dc'][1], D['dc'][2], D['dc'][3], D['dc'][4], D['dc'][5], D['dc'][6]
    for e in (-1, 1):
        q += [_canh_(T[:cat + 1], -e, 'mbh_canh')] + ([_canh_(T[cat:], -e, w_l)] if cat < len(T) else []) + [_canh_([(y, -x, -c_, z, d, a) for y, x, c_, z, d, a in _noi(D['dn'], 3)], -e, 'mbh_canh')]
        # viền trước cánh bằng nhôm bóng, đường ghép cánh tà và cánh liệng
        for (a, b_) in zip(D['canh'][1:], D['canh'][2:]):
            if b_[0] < (16.5 if L < 50 else 29): q += [tt('mbh_nhom', (-a[1] + .02, e * a[0], a[3]), (-b_[1] + .02, e * b_[0], b_[3]), .13 if L < 50 else .2, 0, 10), tt('mbh_toi', (-a[1] - a[2] * .74, e * a[0], a[3] + a[2] * a[4] * .235), (-b_[1] - b_[2] * .74, e * b_[0], b_[3] + b_[2] * b_[4] * .235), .03, .02)]
        for y in ((4.87, 8.30, 11.91) if L < 50 else (7.86, 12.75, 17.02)):      # vỏ ray cánh tà
            c0 = [np.interp(y, [p[0] for p in D['canh']], [p[j] for p in D['canh']]) for j in (1, 2, 3)]; l = 1.9 if L < 50 else 3.2; o = []; xt = c0[0] + c0[1]
            for u in np.linspace(0, 1, 9): r = (.17 if L < 50 else .27) * math.sqrt(max(0, S_(PI * u))) + .004; o.append([(-(xt - l * .72 + l * u), e * y + r * .72 * C_(b0), c0[2] - .16 * l * .5 + r * S_(b0)) for b0 in [2 * PI * i / 14 for i in range(14)]])
            q.append(luoi_('mbh_canh', *_ghep(o)))
        ng = lambda a, r, dz=0, n=48: [(-a, e * ye + r * C_(2 * PI * j / n), ze + dz + r * S_(2 * PI * j / n)) for j in range(n)]; ln = xs_ - xc
        q += [luoi_('mbh_nhom', *_ghep([ng(xc + u * re, re * v) for u, v in ((.62, .835), (.28, .85), (.08, .885), (0, .935), (.03, .975), (.12, 1.0), (.26, 1.018))], True, False)), luoi_(son1, *_ghep([ng(xc + a, re * v) for a, v in ((.26 * re, 1.018), (ln * .22, 1.045), (ln * .42, 1.045), (ln * .66, 1.0), (ln * .86, .92), (ln, .845))], True, False)), luoi_('mbh_toi', *_ghep([ng(xc + a, re * v) for a, v in ((.62 * re, .835), (.95 * re, .83))], True, False)), luoi_('mbh_toi', *_ghep([ng(xc + .95 * re, re * .83), ng(xc + 1.0 * re, .01)], True, False)), luoi_('mbh_nhom', *_ghep([ng(xs_ - .7, re * .72), ng(xs_ + (xe_ - xs_) * .35, re * .56), ng(xs_ + (xe_ - xs_) * .5, re * .44)], True, False)), luoi_('mbh_toi', *_ghep([ng(xs_, re * .845), ng(xs_ - .5, re * .70)], True, False)), luoi_('mbh_nhom', *_ghep([ng(xs_ + (xe_ - xs_) * .3, re * .36), ng(xe_, .03)]))]
        if rang: q += [('m', son1, [(-(xs_ - .02), e * ye + re * .848 * C_(a - .13), ze + re * .848 * S_(a - .13)), (-(xs_ - .02), e * ye + re * .848 * C_(a + .13), ze + re * .848 * S_(a + .13)), (-(xs_ + .30), e * ye + re * .83 * C_(a), ze + re * .83 * S_(a))], [(0, 1, 2)], False) for a in [2 * PI * i / 24 for i in range(24)]]
        nb = 18 if L < 50 else 22       # cánh quạt xoắn
        for i in range(nb):
            a0 = 2 * PI * i / nb; V = []; m_ = 6
            for j in range(m_ + 1):
                r = re * (.26 + .565 * j / m_); tw = math.radians(28 + 34 * j / m_); ch = re * (.17 + .13 * S_(PI * min(1, j / m_ * .8 + .1))); sw = .10 * (j / m_) ** 2
                for d in (-.5, .5): V.append((-(xc + re * .74 + d * ch * C_(tw)), e * ye + r * C_(a0 + sw + d * ch * S_(tw) / r), ze + r * S_(a0 + sw + d * ch * S_(tw) / r)))
            q.append(('m', _m('mbh_quat', (.10, .10, .11), .28, .6), V, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(m_)], True))
        q += [luoi_('mbh_toi', *_ghep([ng(xc + re * (.80 - .62 * u), re * .29 * math.sqrt(1 - u ** 1.6) + .004, 0, 28) for u in (0, .2, .4, .6, .8, .93, 1)]))]
        yy = lambda y: [np.interp(y, [p[0] for p in D['canh']], [p[j] for p in D['canh']]) for j in (1, 2, 3)]; c0 = yy(ye)      # giá treo động cơ
        q.append(luoi_('mbh_canh', *_ghep([[(-x, e * ye + sg * w, z) for sg, z in ((-1, a), (1, a), (1, b_), (-1, b_))] for x, w, a, b_ in ((xc + ln * .22, .05, ze + re * .98, ze + re * 1.06), (xc + ln * .5, .16 * re / 1.36, ze + re * .85, c0[2] - .02 if c0[2] < ze + re * 1.3 else ze + re * 1.2), (c0[0] + .4, .19 * re / 1.36, ze + re * .55, c0[2] + .05), (c0[0] + c0[1] * .55, .08, c0[2] - .45, c0[2] - .1))])))
        if 0:        # sao trên vỏ động cơ
            for sd in (-1, 1):
                V = []; th = 0
                for i in range(10): r = (.50 if i % 2 == 0 else .191); a = PI / 2 + i * PI / 5; dx, dz = r * C_(a), r * S_(a); V.append((dx, dz))
                V.append((0, 0)); xm = xc + ln * .42; Q3 = [(-(xm) + dx, e * ye + sd * re * 1.052 * math.sqrt(max(0, 1 - ((dz + .1) / (re * 1.05)) ** 2)), ze + .1 + dz) for dx, dz in V]; fs = [(i, (i + 1) % 10, 10) for i in range(10)]; q.append(('m', _m('mbh_vang', lin(VJV), .2), Q3, fs, False))
        xg, yg, rg, tr = D['chinh']; q += [tt('mbh_nhom', (-xg, e * yg * .93, c0[2]), (-xg, e * yg, rg * 1.1), .26 if L < 50 else .40, 0, 14), tt('mbh_canh', (-xg + .5, e * yg * .9, c0[2]), (-xg, e * yg, rg * 1.9), .13, 0, 10), b('mbh_canh', -xg - .34, -xg + .30, e * yg + .28 * e - .02, e * yg + .28 * e + .02, rg * 2.1, c0[2] - .3, .02)] + [p for g in ((0,) if tr == 1 else (-.74, .74)) for d in (-.43, .43) for p in banh(-xg + g, e * yg + d * (1 if L < 50 else 1.45), rg, .36 if L < 50 else .5, 1 if d > 0 else -1)] + ([tt('mbh_nhom', (-xg - .74, e * yg, rg), (-xg + .74, e * yg, rg), .22, 0, 10)] if tr == 2 else [])
    xa, xb, za, hw = D['bung']; o = []        # vỏ bụng nối cánh
    for u in np.linspace(0, 1, 26): x = xa + (xb - xa) * u; p = S_(PI * u) ** .42 if 0 < u < 1 else .02; zz = D['zc'] - D['R'] * .55; o.append([(-x, hw * (.55 + .45 * p) * p * C_(a), zz + (zz - za) * p * S_(a) * (1 if S_(a) < 0 else .55)) for a in [2 * PI * j / 36 for j in range(36)]])
    q.append(luoi_(bung, *_ghep(o))); xn, rn, _ = D['mui']; zn = f['zc'](xn) - f['h'](xn); q += [tt('mbh_nhom', (-xn, 0, zn + .3), (-xn, 0, rn), .17 if L < 50 else .24, 0, 12), tt('mbh_canh', (-xn + .75, 0, zn + .1), (-xn, 0, rn * 2), .09, 0, 8)] + [p for d in (-.25, .25) for p in banh(-xn, d * (1 if L < 50 else 1.4), rn, .20 if L < 50 else .32, 1 if d > 0 else -1)] + [b({'isa': son1, 'fast': _m('mbh_trang2', (.84, .85, .86), .16), 'adh': son1}[hang], -xn - .62, -xn + .62, e * .36 - .012, e * .36 + .012, zn - .36, zn + .08, .01) for e in (-1, 1)]
    q += [luoi_('mbh_nhom', *_ghep([[(-L + .02 - d, r * C_(2 * PI * j / 20), float(f['zc'](L)) + r * S_(2 * PI * j / 20)) for j in range(20)] for d, r in ((0, .27 if L > 50 else .21), (-.0 + .06, .18), (.0, .02))])), o_(_m('mbh_do_den', (.6, .02, .02), .2), -L * .42, 0, .06, .06, D['zc'] + D['R'] - .03, D['zc'] + D['R'] + .08, .5)] + [_canh_ if 0 else b(son1, -L * u - .16, -L * u + .16, -.015, .015, D['zc'] + D['R'] - .02, D['zc'] + D['R'] + .32, .01) for u in (.22, .55)]
    if den: q += [c('den_mb', -xn + .12, d, .10, zn - .8, zn - .72, 0, PI / 2) for d in (-.22, .22)] + [c('den_mb', -(D['canh'][1][1] - .02), e * (D['R'] + .8), .14, D['canh'][1][3] - .02, D['canh'][1][3] + .08, 0, PI / 2) for e in (-1, 1)]
    return ME + [mau(t + '_khac', q)]
_KHO = {}
def may_bay_hang(x, y, goc, hang='isa', loai='a350', reg='VN-X01', z=0, k=60, den=False, nga=0, goc_mui=True, phuc_vu=False):
    """(x, y) là mũi máy bay, thân kéo về phía sau; goc=0 mũi hướng +x."""
    t = (hang, loai, reg, k, den); ds = _KHO.setdefault(t, None) or _KHO.__setitem__(t, _dung(*t)) or _KHO[t]; O = []
    for me in ds:
        o = dat(me, x, y, z, goc); O.append(o)
        if nga: o.matrix_world = o.matrix_world @ Matrix.Rotation(-math.radians(nga), 4, 'Y')
    return O
