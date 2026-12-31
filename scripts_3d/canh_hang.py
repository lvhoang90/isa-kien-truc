# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Thay máy bay trung tính trong cảnh sân bay bằng máy bay ba hãng giả định dựng theo bản vẽ công bố, thêm đoàn bay. HANG=0 thì không dùng tệp này."""
import os, sys, math, random; GOC_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, GOC_)
import bpy, san_bay_song as SB, nen3d as K_
from nen3d import *; from mathutils import Matrix, Vector
from may_bay_hang import may_bay_hang, LOAI
MB = dict(xanh_mb=('isa', 'a321', ''), thep_t=('adh', 'a321ceo', 'VN-X03'), do_mb=('fast', 'a321', 'VN-X02'), mb_vang=('isa', 'b787', '')); DEM_ = [0]
def may_bay(x, y, goc, m='xanh_mb', s=1.0, z=0, phuc_vu=False, den=False, nga=0):
    SB.vat_lieu_san_bay(); h, l, r = MB.get(m, MB['xanh_mb']); DEM_[0] += 1; a = math.radians(goc); q = 21.5
    may_bay_hang(x + q * math.cos(a), y + q * math.sin(a), goc, h, l, r, z, 45, den, nga)
    if phuc_vu: K_.KH.append(K_.KH[-1] @ Matrix.Translation((x, y, z)) @ Matrix.Rotation(a, 4, 'Z')); SB.doi_mat_dat(1.12); K_.KH.pop()
SB.may_bay = may_bay
def nap(ma):
    import xep_nguoi as X; X.nap(ma)
def tui_keo(x, y, goc, z=0, keo=True, mau_='den_nhua'):
    """Va li kéo của đoàn bay: vải đen, túi trước, tay kéo dài; keo=True nghiêng theo tay người đang đi."""
    t = f'tui_{mau_}'; o = dat(mau(t, [b(mau_, -.19, .19, -.12, .12, .05, .56, .03), b(mau_, -.165, .165, -.165, -.115, .10, .42, .02), b('den_lop' if 'den_lop' in M else 'den_nhua', -.10, .10, -.02, .02, .555, .58, .008)] + [b('thep_xam', e * .13 - .007, e * .13 + .007, .085, .099, .5, 1.02, .003) for e in (-1, 1)] + [b('den_nhua', -.145, .145, .075, .109, 1.0, 1.035, .01)] + [b('den_nhua', e * .16 - .02, e * .16 + .02, .07, .13, 0, .06, .015) for e in (-1, 1)] + [b('mbh_nhom' if 'mbh_nhom' in M else 'thep_xam', -.035, .035, -.168, -.164, .30, .345, .002)]), x, y, z, goc)
    if keo: o.matrix_world = o.matrix_world @ Matrix.Translation((0, .10, .02)) @ Matrix.Rotation(math.radians(38), 4, 'X') @ Matrix.Translation((0, -.10, 0))
    return o
def di(ma, x, y, goc, tui=True, z=0, ben=1):
    """Người đi hoặc đứng tại (x, y), mặt nhìn theo góc goc (0 là hướng -y), va li bên tay."""
    from xep_nguoi import nguoi; nap(ma); nguoi(ma, x, y, goc, z, s=1.0)
    if tui: a = math.radians(goc); dx, dy = -ben * .30, .62; tui_keo(x + dx * math.cos(a) - dy * math.sin(a), y + dx * math.sin(a) + dy * math.cos(a), goc, z, tui != 'dung', 'mb_xanh_dam' if ma.startswith('adh') and 'mb_xanh_dam' in M else 'den_nhua')
def vach_do(x, y, goc, so='', dai_=70, rong=21, z=.003):
    """Vạch sơn vị trí đỗ: tim vàng viền đen, vạch dừng bánh mũi, khung an toàn đỏ, số vị trí. (x, y) là chỗ mũi máy bay, thân kéo về sau."""
    from san_bay_song import vat_lieu_san_bay; vat_lieu_san_bay()
    for t, c_ in (('v_vang', (.72, .48, .03)), ('v_do', (.50, .05, .04)), ('v_den', (.022, .022, .022)), ('v_trang', (.72, .72, .70))): M.get(t) or M.__setitem__(t, vl(t, c_, .75))
    with khung(x, y, goc):
        hop(-dai_, 80, -.30, .30, z, z + .003, 'v_den'); hop(-dai_, 80, -.09, .09, z + .003, z + .006, 'v_vang')
        for d in (-4.0, -5.1, -6.8): hop(d - .1, d + .1, -1.4, 1.4, z + .003, z + .006, 'v_vang')
        P = [(6, 0), (2, -5.5), (-9, -8.2), (-12, -rong), (-34, -rong), (-36, -8), (-dai_ + 6, -8)]
        for e in (-1, 1):
            for (a, b_), (c_, d) in zip(P, P[1:]): thanh((a, e * b_, z), (c_, e * d, z), .22, .008, 'v_do')
        hop(9, 13.4, -2.6, 2.6, z + .006, z + .008, 'v_den')
        if so:
            cu = bpy.data.curves.new('so', 'FONT'); cu.body = so; cu.size = 4.2; cu.align_x = cu.align_y = 'CENTER'; o = bpy.data.objects.new('so', cu); sc = K_.sc; sc.collection.objects.link(o); o.data.materials.append(M['v_vang']); o.matrix_world = K_.KH[-1] @ Matrix.Translation((11.2, 0, z + .010)) @ Matrix.Rotation(math.radians(90), 4, 'Z')
def xe_thang(x, y, goc, cao=4.9, m='trang'):
    """Xe thang hành khách: bậc nhôm, lan can kính mờ, chiếu nghỉ; đỉnh thang ở (x, y), dốc xuống theo +x."""
    n = int(cao / .18); hk = cao / n; q = [b('thung_nhom' if 'thung_nhom' in M else 'thep_xam', 1.3 + .29 * i, 1.3 + .29 * (i + 1) + .02, -.75, .75, cao - hk * (i + 1) - .04, cao - hk * (i + 1), .004) for i in range(n - 1)] + [b('thep_xam', -.2, 1.35, -1.0, 1.0, cao - .10, cao, .01)]; L_ = 1.3 + .29 * n
    for e in (-1, 1): q += [tt('xe_trang', (1.2, e * .82, cao - .12), (L_, e * .82, .12), .10, .30), tt('thep_xam', (-.2, e * .95, cao + 1.05), (1.2, e * .95, cao + 1.05), .045), tt('thep_xam', (1.2, e * .86, cao + 1.05), (L_, e * .86, 1.12), .045)] + [tt('thep_xam', (1.3 + (L_ - 1.4) * t, e * .86, cao * (1 - t)), (1.3 + (L_ - 1.4) * t, e * .86, cao * (1 - t) + 1.08), .035) for t in (0, .2, .4, .6, .8, 1)] + [tt('xe_trang', (.2, e * .8, .55), (.2, e * .8, cao - .1), .12, .12)]
    q += [b('xe_trang', -.1, L_ + .9, -.95, .95, .38, .78, .05)]
    from xe_may import banh; q += [p for a in (.9, L_ - .3) for e in (-1, 1) for p in banh(a, e * .80, .38, .24, e)]; dat(mau(f'xthang_{cao}', q), x, y, 0, goc)
def san_doan_bay(x0=205, y0=470, g0=90):
    """Đầu ca sáng: ba tàu bay của ba hãng đỗ xòe quạt, ba đoàn bay kéo va li đi về phía nhà ga. Mũi tàu hướng g0."""
    from xep_nguoi import nguoi; rr = random.Random(5)
    M.get('khe_bt') or M.__setitem__('khe_bt', vl('khe_bt', (.10, .10, .098), .9)); M.get('vet_lop') or M.__setitem__('vet_lop', vl('vet_lop', (.33, .315, .29), .8)); M.get('vet_dau') or M.__setitem__('vet_dau', vl('vet_dau', (.27, .255, .23), .6))
    with khung(x0, y0, g0 - 90, .021):
        for _ in range(46): x, y = rr.uniform(-60, 60), rr.uniform(-40, 34); r_ = rr.uniform(.05, .26); lt([(x + r_ * rr.uniform(.88, 1.04) * math.cos(a), y + r_ * .7 * rr.uniform(.88, 1.04) * math.sin(a)) for a in [2 * math.pi * j / 26 for j in range(26)]], .0004, .0012, 'vet_dau')
        for x, l in ((-3.6, 30), (-2.1, 30), (12, 40), (13.5, 40), (-22, 34), (-20.5, 34)): dai([(x, -30), (x + 1.2, l - 20), (x + 6, l)], .22, .0004, .0012, 'vet_lop')
    with khung(x0, y0, g0 - 90, .021):       # trong khung này mũi hướng +y, người đi về +y
        for x, y, g, h, l, r, cua, cc in ((0, 0, 90, 'isa', 'a350', 'VN-X01', 6.85, 5.0), (-47, -7, 82, 'fast', 'a321', 'VN-X02', 5.04, 3.42), (47, -7, 98, 'adh', 'a321ceo', 'VN-X03', 5.02, 3.42)):
            vach_do(x, y, g, {'isa': '15', 'fast': '14', 'adh': '16'}[h], 62, 20 if h != 'isa' else 24)
            may_bay_hang(x, y, g, h, l, r, 0, 80)
            a = math.radians(g); u = Vector((math.cos(a), math.sin(a))); w = Vector((-u.y, u.x)); p = Vector((x, y)) - u * cua + w * (2.55 if h == 'isa' else 1.98); xe_thang(p.x, p.y, g + 90, cc)
            with khung(x, y, g): [dat(SB._mm('coc_tieu', SB.coc_tieu), a_, b_) for a_, b_ in ((2.2, 0), (-19, 9 if h != 'isa' else 14), (-19, -9 if h != 'isa' else -14), (-3, -3.2))]; dat(SB._mm('bang_chuyen', SB.bang_chuyen), -14, -5.8 if h != 'isa' else -7.0, 0, 90); SB.tho(-12.4, -6.8 if h != 'isa' else -8.2, 60); SB.tho(2.9, 1.5, 250); SB.tho(-15.6, -7.4, 100); SB.doan_hanh_ly(-9, -11.5 if h != 'isa' else -13, 8, 4); dat(SB._mm('xe_dau', SB.xe_dau), -24, -14 if h != 'isa' else -17, 0, 176)
        # ba đoàn bay, đi về +y là goc 180
        for ma, x, y, g, t in (('isp', -.75, 21.6, 176, 1), ('isc', .85, 21.0, 183, 1), ('is1', -2.05, 20.2, 178, 1), ('is2', 2.25, 19.9, 180, 1), ('is1', 3.5, 18.9, 184, 1), ('fa2', -8.6, 18.6, 168, 1), ('fa1', -7.1, 18.9, 160, 'dung'), ('fa3', -9.9, 17.4, 172, 'dung'), ('fa2', -11.0, 18.4, 166, 1), ('ad3', 8.6, 18.6, 190, 1), ('ad1', 7.2, 18.9, 190, 1), ('ad2', 10.0, 18.0, 192, 1), ('ad1', 11.2, 17.2, 196, 1)): di(ma, x, y, g, t)
    K_.chot()
