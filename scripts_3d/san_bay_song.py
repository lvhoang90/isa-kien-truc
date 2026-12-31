# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Sự sống trong sân bay: máy bay, xe và người phục vụ mặt đất, hành khách, người đưa tiễn. Màu máy bay là màu minh họa, không hãng nào.
    may_bay(x, y, goc, mau_duoi, s)     mũi hướng +x; phuc_vu=True thì có đội mặt đất quanh máy bay
    khach(ma, x, y, goc, z)             nhân vật mặc đồ thường, mỗi người một màu áo
    hanh_khach(...)                     rải người theo nhóm, có va li"""
import bpy, math, random
from mathutils import Matrix, Vector
from nen3d import *
import nen3d as K_
from xe_may import _cr, _ghep, _cabin, _khung_xe, _cap_banh, banh, xe, XE_CON
R = random.Random(27); C_, S_ = math.cos, math.sin
def vat_lieu_san_bay():
    if 'mb_than' in M: return
    M.update(mb_than=vl('mb_than', (.80, .81, .82), .16), mb_bung=vl('mb_bung', (.46, .48, .50), .30), mb_canh=vl('mb_canh', (.50, .52, .54), .28, .25), mb_kinh=vl('mb_kinh', (.010, .013, .018), .06), mb_vien=vl('mb_vien', (.72, .73, .74), .12, 1), mb_tim=vl('mb_tim', (.03, .032, .035), .4, .6), mb_luc=vl('mb_luc', (.02, .20, .24), .20), mb_do=vl('mb_do', (.46, .028, .022), .20), mb_lam=vl('mb_lam', (.018, .060, .22), .20), mb_vang=vl('mb_vang', (.68, .34, .02), .22), den_mb=phat('den_mb', (1, .95, .84), 40), phan_quang=vl('phan_quang', (.62, .80, .02), .6), nhua_cam=vl('nhua_cam', (.85, .18, .01), .5), thung_nhom=vl('thung_nhom', (.60, .61, .62), .38, .8), bat_xam=vl('bat_xam', (.10, .13, .17), .8))
    for k in ('mb_than', 'mb_bung', 'mb_canh', 'mb_kinh', 'mb_luc', 'mb_do', 'mb_lam', 'mb_vang'): M[k]['be_mat'] = 'khong'
def _canh(P, m):
    """Cánh có biên dạng khí động: P = [(mép trước x, y, z, dây cung, dày)]."""
    H = [(0, 0), (.02, .30), (.10, .72), (.28, 1), (.55, .78), (.80, .36), (1, .02), (.80, -.10), (.55, -.26), (.28, -.42), (.10, -.36), (.02, -.20)]; return luoi_(m, *_ghep([[(x - u * c_, y, z + v * c_ * d / 2) for u, v in H] for x, y, z, c_, d in P]))
def _duoi(P, m): H = [(0, 0), (.05, .5), (.3, 1), (.7, .6), (1, 0), (.7, -.6), (.3, -1), (.05, -.5)]; return luoi_(m, *_ghep([[(x - u * c_, v * c_ * d / 2, z) for u, v in H] for x, z, c_, d in P]))
def _than_bay(m, den=False):
    T = _cr([(19.0, .06, 3.15), (18.7, .42, 3.20), (17.9, .92, 3.30), (16.6, 1.42, 3.46), (14.8, 1.80, 3.60), (12.6, 1.95, 3.66), (0, 1.975, 3.68), (-7.5, 1.975, 3.68), (-11, 1.80, 3.82), (-14.5, 1.32, 4.18), (-17.2, .74, 4.52), (-18.7, .28, 4.72)], 5); n = 48
    q = [luoi_('mb_than', *_ghep([[(x, r * C_(2 * PI * j / n), z + r * S_(2 * PI * j / n) * 1.03) for j in range(n)] for x, r, z in T]))]
    # vệt sơn thân sau và đuôi, bụng xám
    q += [luoi_(m, *_ghep([[(x, r * 1.004 * C_(a), z + r * 1.034 * S_(a)) for a in [PI * (.06 + .88 * j / 30) if i % 1 == 0 else 0 for j in range(31)]] for i, (x, r, z) in enumerate(T) if -18.7 <= x < -9.2], False, False))]
    q += [luoi_('mb_bung', *_ghep([[(x, r * 1.003 * C_(a), z + r * 1.033 * S_(a)) for a in [-PI * (.16 + .68 * j / 20) for j in range(21)]] for x, r, z in T if -14 < x < 15.5], False, False))]
    rz = lambda x: next(((r0 + (r1 - r0) * f, z0 + (z1 - z0) * f) for (x0, r0, z0), (x1, r1, z1) in zip(T, T[1:]) if x1 <= x <= x0 for f in [(x0 - x) / (x0 - x1)]))
    for e in (-1, 1):
        for i in range(47):
            x = 13.4 - .533 * i
            if abs(x - 1.2) > .8: r, z = rz(x); h = 4.12 - z; q.append(b('mb_kinh', x - .115, x + .115, e * (r * r - h * h) ** .5 - .02, e * (r * r - h * h) ** .5 + .02, 3.95, 4.29, .05))
        for x in (14.6, -12.2, 1.2):
            r, z = rz(x); w, h0, h1 = (.41, 3.05, 4.85) if x != 1.2 else (.27, 3.75, 4.75); g = lambda h: e * max(.1, r * r - ((h - z) / 1.03) ** 2) ** .5 * 1.006; P = [(x - w, h0), (x + w, h0), (x + w, h1), (x - w, h1)]; q += [tt('mb_tim', (a, g(h), h), (c_, g(k), k), .028, .02) for (a, h), (c_, k) in zip(P, P[1:] + P[:1])]
        for G4 in (((17.72, 60), (17.80, 87), (17.10, 87), (17.00, 64)), ((17.42, 33), (17.62, 55), (16.98, 60), (16.80, 38)), ((16.68, 36), (16.86, 57), (16.30, 57), (16.05, 40))):       # kính buồng lái ôm theo mặt cong
            V = []; k = 8
            for u in range(k + 1):
                for v in range(k + 1): f, g = u / k, v / k; xx, aa = ((1 - f) * (1 - g) * G4[0][n_] + f * (1 - g) * G4[1][n_] + f * g * G4[2][n_] + (1 - f) * g * G4[3][n_] for n_ in (0, 1)); r, z = rz(xx); aa = math.radians(aa); V.append((xx + .012, e * r * 1.012 * C_(aa), z + 1.043 * r * S_(aa)))
            q.append(luoi_('mb_kinh', V, [(u * 9 + v, u * 9 + v + 1, (u + 1) * 9 + v + 1, (u + 1) * 9 + v) for u in range(k) for v in range(k)], False))
        q += [_canh([(6.6, e * 1.2, 2.75, 7.4, .13), (3.0, e * 6.0, 3.05, 4.4, .115), (-2.0, e * 16.4, 3.85, 1.65, .10), (-2.6, e * 17.0, 4.2, 1.25, .09)][::e], 'mb_canh'), _canh([(-2.6, e * 17.0, 4.2, 1.25, .09), (-3.4, e * 17.28, 5.2, .85, .08), (-4.2, e * 17.4, 6.4, .45, .07)][::e], m), _canh([(-13.9, e * .6, 5.0, 3.6, .10), (-17.0, e * 6.2, 5.5, 1.4, .09)][::e], 'mb_than')]
        ng = lambda a, r: [(a, e * 5.75 + r * C_(2 * PI * j / 36), 1.92 + r * S_(2 * PI * j / 36)) for j in range(36)]
        q += [luoi_('mb_vien', *_ghep([ng(a, r) for a, r in ((6.15, .90), (6.32, .97), (6.34, 1.04), (6.15, 1.12), (5.9, 1.17))], True, False)), luoi_(m, *_ghep([ng(a, r) for a, r in ((5.9, 1.17), (5.0, 1.24), (3.9, 1.18), (2.6, .92))], True, False)), luoi_('mb_tim', *_ghep([ng(a, r) for a, r in ((6.15, .90), (5.3, .88), (5.2, .30))])), luoi_('mb_vien', *_ghep([ng(a, r) for a, r in ((5.2, .30), (5.6, .16), (5.75, .03))])), *[tt('mb_canh', (5.32, e * 5.75 + .27 * C_(w_), 1.92 + .27 * S_(w_)), (5.36, e * 5.75 + .87 * C_(w_ + .18), 1.92 + .87 * S_(w_ + .18)), .11, .03) for w_ in [2 * PI * i / 22 for i in range(22)]], luoi_('mb_tim', *_ghep([ng(a, r) for a, r in ((2.6, .90), (2.3, .55), (1.3, .12))])), _duoi_gia(e)]
        q += [tt('mb_vien', (-1.3, e * 3.3, 3.0), (-1.3, e * 3.8, .55), .20, 0, 12)] + [p for d in (-.42, .30) for p in banh(-1.3, e * 3.8 + d, .56, .38, e)]
    q += [_duoi([(-11.6, 5.0, 6.6, .05), (-13.6, 6.0, 5.2, .09), (-17.3, 11.7, 1.9, .085)], m), tt('mb_vien', (12.4, 0, 2.2), (12.6, 0, .4), .14, 0, 12)] + [p for d in (-.24, .24) for p in banh(12.6, d, .38, .20, 1 if d > 0 else -1)]
    if den: q += [c('den_mb', 12.75, d, .10, 1.75, 1.83, 0, PI / 2) for d in (-.22, .22)] + [c('den_mb', 6.0, e * 1.9, .13, 2.5, 2.6, 0, PI / 2) for e in (-1, 1)]
    return q
def _duoi_gia(e): return luoi_('mb_canh', *_ghep([[(x, e * 5.75 + w * s_, z) for s_, z in ((-1, z0), (1, z0), (1, z1), (-1, z1))] for x, w, z0, z1 in ((5.4, .10, 2.9, 3.1), (3.2, .17, 2.6, 3.25), (.2, .10, 2.75, 2.95))]))
MAU_DUOI = dict(xanh_mb='mb_luc', do_mb='mb_do', thep_t='mb_lam'); TAU = []
def may_bay(x, y, goc, m='xanh_mb', s=1.0, z=0, phuc_vu=False, den=False, nga=0):
    vat_lieu_san_bay(); m = MAU_DUOI.get(m, m); t = f'mb_{m}_{den}'; o = dat(mau(t, _than_bay(m, den) if t not in K_._MAU else []), x, y, z, goc, s)
    if nga: o.matrix_world = o.matrix_world @ Matrix.Rotation(-math.radians(nga), 4, 'Y')
    if phuc_vu:
        K_.KH.append(K_.KH[-1] @ Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(goc), 4, 'Z') @ Matrix.Scale(1, 4)); doi_mat_dat(s); K_.KH.pop()
    return o
# ---------------- xe mặt đất
def _mm(t, f): return mau(t, f() if t not in K_._MAU else [])
def dau_keo(): return [b('son_trang' if 'son_trang' in M else 'xe_trang', -1.4, 1.4, -.68, .68, .35, .95, .07), b('bat_xam', -1.0, -.45, -.55, .55, .95, 1.55, .05), b('kinh_xe', .25, .30, -.6, .6, 1.0, 1.85, .01), b('xe_trang', -1.05, .4, -.64, .64, 1.88, 1.96, .03)] + [tt('den_nhua', (x_, y, .95), (x_, y, 1.9), .05) for x_ in (-1.0, .3) for y in (-.6, .6)] + [p for x_ in (-.95, .95) for e in (-1, 1) for p in banh(x_, e * .62, .29, .18, e)] + [c('nhua_cam', -.9, 0, .07, 1.96, 2.12)]
def ro_mooc(k): R_ = random.Random(k); return [b('thep_xam', -1.25, 1.25, -.75, .75, .42, .50, .01)] + [tt('thep_xam', (x_, y, .5), (x_, y, 1.75), .045) for x_ in (-1.22, 1.22) for y in (-.72, .72)] + [b('mb_lam', -1.3, 1.3, -.8, .8, 1.75, 1.80, .01), tt('thep_xam', (1.25, 0, .4), (1.95, 0, .36), .05)] + [b(R_.choice(('mb_lam', 'mb_do', 'den_nhua', 'bat_xam', 'mb_luc', 'nhua_cam', 'mb_kinh')), -1.15 + .47 * i, -.74 + .47 * i, -.62 + .64 * j, -.06 + .64 * j, .5 + .33 * h, .80 + .33 * h, .05) for i in range(5) for j in range(2) for h in range(R_.randrange(2, 4))] + [p for x_ in (-.8, .8) for e in (-1, 1) for p in banh(x_, e * .6, .19, .12, e, False)]
def bang_chuyen(): return [b('xe_trang', -3.4, 3.0, -.95, .95, .38, .82, .06), b('bat_xam', -1.2, -.6, -.85, -.25, .82, 1.45, .05), tt('den_nhua', (-3.7, .30, .85), (4.3, .30, 2.55), .75, .12), tt('thep_xam', (-3.7, -.10, .98), (4.3, -.10, 2.68), .05, .20), tt('thep_xam', (-3.7, .70, .98), (4.3, .70, 2.68), .05, .20)] + [b(m, x_, x_ + .62, .10, .52, .98 + .2125 * (x_ + 3.4), 1.32 + .2125 * (x_ + 3.4), .06, 0, -.21) for x_, m in ((-2.6, 'mb_do'), (-.4, 'mb_lam'), (1.9, 'den_nhua'))] + [p for x_ in (-2.3, 2.0) for e in (-1, 1) for p in banh(x_, e * .85, .36, .24, e)]
def xe_dau(): return _cabin('xe_trang', 5.0, 2.45, 2.75, .85, 2.0) + _khung_xe(-4.4, 3.4) + _cap_banh((-3.2, -1.9, 3.9), 2.45, .50) + [c('thung_nhom', -.85, 0, 1.12, 2.05 - 3.6, 2.05 + 3.6, 0, PI / 2), b('mb_vang', -4.4, 2.7, -1.14, 1.14, 1.98, 2.10, .02), b('den_nhua', -4.4, 2.6, -.35, .35, 3.12, 3.22, .02)]
def xe_suat_an(): return _cabin('xe_trang', 4.6, 2.4, 2.75, .85, 1.9) + _khung_xe(-3.6, 3.2) + _cap_banh((-2.6, 3.4), 2.4, .46) + [b('xe_trang', -3.7, 2.5, -1.25, 1.25, 2.75, 5.15, .04), b('mb_luc', -3.72, 2.52, -1.265, 1.265, 3.35, 3.70, .005), b('thep_xam', 2.5, 4.3, -1.2, 1.2, 2.78, 2.88, .01)] + [tt('thep_xam', (-2.6, e * .8, .95), (1.7, e * .8, 2.7), .13) for e in (-1, 1)] + [tt('thep_xam', (1.7, e * .8, .95), (-2.6, e * .8, 2.7), .13) for e in (-1, 1)] + [tt('thep_xam', (4.28, e * 1.15, 2.88), (4.28, e * 1.15, 3.85), .04) for e in (-1, 1)]
def xe_day_lui(): return [b('mb_vang', -3.2, 3.2, -1.25, 1.25, .38, 1.25, .12), b('kinh_xe', -2.8, -1.1, -1.05, 1.05, 1.25, 2.05, .10), b('mb_vang', -2.85, -1.05, -1.1, 1.1, 2.03, 2.14, .04), c('nhua_cam', -1.95, 0, .09, 2.14, 2.34), tt('nhua_cam', (3.2, 0, .5), (6.6, 0, .42), .12, 0, 10)] + [p for x_ in (-2.0, 2.0) for e in (-1, 1) for p in banh(x_, e * 1.08, .48, .36, e)]
def coc_tieu(): return [b('nhua_cam', -.17, .17, -.17, .17, 0, .03, .005), o_('nhua_cam', 0, 0, .13, .13, .03, .55, .25), o_('xe_trang', 0, 0, .094, .094, .24, .36, .78)]
def tho(x, y, goc=0): from xep_nguoi import nguoi; nguoi(R.choice(('cn1', 'cn2', 'cn1', 'ks1', 'ks2')), x, y, goc, 0)
def doan_hanh_ly(x, y, goc, n=4):
    """Đầu kéo và n rơ-moóc hành lý nối đuôi."""
    K_.KH.append(K_.KH[-1] @ Matrix.Translation((x, y, 0)) @ Matrix.Rotation(math.radians(goc), 4, 'Z')); dat(_mm('dau_keo', dau_keo)); [dat(_mm(f'ro_{k}', lambda k=k: ro_mooc(k)), -3.4 - 3.25 * i, 0) for i in range(n) for k in [R.randrange(4)]]; K_.KH.pop()
def doi_mat_dat(s=1.0):
    """Đội phục vụ quanh một máy bay đang đỗ, gốc và hướng theo máy bay."""
    vat_lieu_san_bay(); f = s; dat(_mm('bang_chuyen', bang_chuyen), 5.9 * f, -6.0 * f, 0, 90 - 4); tho(4.4 * f, -7.2 * f, 80); tho(7.7 * f, -5.2 * f, 200); doan_hanh_ly(13 * f, -10.4 * f, 0, 4); tho(8.6 * f, -8.6 * f, 10)
    dat(_mm('xe_dau', xe_dau), -3.5 * f, -14.5 * f, 0, 180); tho(-.8 * f, -11.8 * f, 170); dat(_mm('xe_suat_an', xe_suat_an), -12.2 * f, -7.2 * f, 0, 90); dat(_mm('bang_chuyen', bang_chuyen), -8.2 * f, -6.6 * f, 0, 92) if R.random() < .6 else None; tho(-9.8 * f, -7.4 * f, 60)
    dat(_mm('xe_day_lui', xe_day_lui), 19.2 * f, 0, 0, 180); tho(17.4 * f, 2.6, 120); tho(21.5 * f, -2.2, -60); [dat(_mm('coc_tieu', coc_tieu), a * f, b_ * f) for a, b_ in ((-4.6, 18.6), (-4.6, -18.6), (-20, 0), (7.6, 5.7), (7.6, -5.7), (-18.6, 7.4), (-18.6, -7.4), (20, 3.5))]
    R.random() < .7 and doan_hanh_ly(-22 * f, -11 * f, R.choice((90, 60)), 3); R.random() < .6 and dat_xe('ban_tai', 10 * f, 9 * f, 30)
def dat_xe(k, x, y, g, m='trang', z=0): return xe(k, x, y, g, z, m)
# ---------------- hành khách mặc đồ thường
AO = [(.62, .60, .55), (.055, .085, .16), (.35, .045, .040), (.12, .20, .15), (.55, .40, .24), (.30, .40, .50), (.60, .30, .28), (.045, .045, .05), (.66, .56, .30), (.22, .16, .30), (.42, .44, .45), (.10, .28, .33)]
_KH = {}
def khach(ma, x, y, goc=0, z=0):
    from xep_nguoi import nap; i = R.randrange(len(AO)); k = (ma, i % 4)
    if k not in _KH:
        me = nap(ma)
        if me is None: return
        me = me.copy(); so = sum(map(ord, ma)); a = AO[(i % 4) * 3 + so % 3]
        for j, q in enumerate(me.materials):
            n = q.name.split('.')[0]
            if n in ('somi', 'cv_xanh', 'aodai') or n == 'vien' or n == 'cv_trang' or n == 'somi_co': c_ = a if n in ('somi', 'cv_xanh', 'aodai') else tuple(v * .8 for v in a)
            elif n.startswith('balo'): c_ = AO[(i * 5 + so) % len(AO)]
            elif ma[:2] == 'hk' and any(t in n.lower() for t in ('t-shirt', 'tshirt', 'polo')) and i % 4: c_ = a
            else: continue
            me.materials[j] = vl(f'kh_{ma}_{i % 4}_{j}', c_, .85)
        _KH[k] = me
    return dat(_KH[k], x, y, z, goc, R.uniform(.96, 1.03))
def nhom_khach(x, y, z, n=None, vali_=None, di=None, dao_choi=False):
    """Một nhóm: đứng quay vào nhau hoặc cùng đi về hướng di; có va li."""
    n = n or R.choice((1, 1, 2, 2, 3, 3, 4)); dung = ('hk04', 'hk05', 'hk06', 'hk08', 'hk09', 'hk11', 'hk04', 'hk09', 'hk11', 'k', 'j', 'e'); buoc = ('hk01', 'hk02', 'hk03', 'hk07', 'hk10', 'hk12', 'hk01', 'hk02', 'hk03', 'hk12', 't', 'u')
    if dao_choi: dung, buoc = dung[:9], buoc[:10]          # khách dạo chơi: không vét, không đồng phục
    for i in range(n):
        a = 2 * PI * i / n + R.uniform(-.3, .3); r = .30 + .17 * n if n > 1 else 0; px, py = (x + r * C_(a), y + r * S_(a)) if di is None else (x + .75 * (i % 2) + R.uniform(-.1, .1), y + 1.0 * (i // 2) + R.uniform(-.2, .2))
        khach(R.choice(dung if di is None else buoc), px, py, (math.degrees(math.atan2(x - px, py - y)) if n > 1 else R.uniform(0, 360)) if di is None else di + R.uniform(-9, 9), z)
        if vali_ and R.random() < .62: vali_(px + .45 * C_(a), py + .45 * S_(a), z, R.uniform(0, 360), R.choice(('mb_lam', 'mb_do', 'bat_xam', 'mb_luc', 'mb_vang', 'thung_nhom', 'den_nhua')), R.choice((.52, .62, .70)))
def huong_ve(dx, dy): return math.degrees(math.atan2(dx, -dy))
