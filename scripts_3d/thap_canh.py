# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Một ngày của năm người khổng lồ: năm tòa tháp, năm thời khắc, năm câu chuyện dưới chân tháp.
Tháp, đường, sông, nhà quanh đặt theo OpenStreetMap; người, xe, ghe, diều là dàn cảnh minh họa."""
import math, random
from nen3d import *
from canh_quan import *
from hoa_van import bau
import nen3d as K_, thap_vat_lieu as VL, thap_than as T2, thap_viet as TV
from thap_viet import D
C_, S_ = math.cos, math.sin; X = None
def trong_(P, x, y):
    c = False
    for (a, b), (e, f) in zip(P, P[1:] + P[:1]):
        if (b > y) != (f > y) and x < (e - a) * (y - b) / (f - b) + a: c = not c
    return c
def nuoc(sau=(.060, .058, .038), gon=1.):
    """Mặt nước có gợn thật: ba cỡ sóng, phản chiếu trời và tháp, xa thì dịu lại."""
    m = M['song'] = vl('song', sau, .05); m['be_mat'] = 'khong'; t = m.node_tree; N = t.nodes; B = N['Principled BSDF']; B.inputs['IOR'].default_value = 1.33; g = N.new('ShaderNodeNewGeometry'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 2.4, 1); mp.inputs['Rotation'].default_value = (0, 0, .5); t.links.new(g.outputs['Position'], mp.inputs[0]); nor = None
    for co, d in ((.10, .20), (.55, .075), (2.8, .014)):
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = co; n.inputs['Detail'].default_value = 3; b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .55 * gon; b.inputs['Distance'].default_value = d; t.links.new(mp.outputs[0], n.inputs['Vector']); t.links.new(n.outputs[0], b.inputs['Height']); nor and t.links.new(nor, b.inputs['Normal']); nor = b.outputs[0]
    t.links.new(nor, B.inputs['Normal'])
def may2(vt, nhin, f, chan=.22):
    """Máy giữ ngang hẳn để tháp không đổ, chân trời nằm ở phần chan tính từ mép dưới."""
    may((vt[0], vt[1], 1.), (nhin[0], nhin[1], 1.), f); o = K_.sc.camera; o.location.z = vt[2]; o.data.shift_y = .5 - chan
def nen(k, mo=(), thoang=None):
    """Dựng tháp và khu phố quanh. mo: các vùng tròn (x, y, r) quanh máy phải để trống nhà, cây."""
    TV.vat_lieu_thap(); T2.vat_lieu(); VL.lap(TV, k); T2.THAP[k](); cu = {q: D[q][k] for q in ('quanh', 'xa', 'cay')}
    ngoai_ = lambda x, y, them=0: all(math.hypot(x - a, y - b) > r + them for a, b, r in mo); tb = lambda P: (sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P))
    D['quanh'][k] = [q for q in cu['quanh'] if ngoai_(*tb(q['bao']))]; D['xa'][k] = [q for q in cu['xa'] if ngoai_(q[0], q[1], 12)]; D['cay'][k] = [q for q in cu['cay'] if ngoai_(q[0], q[1]) and not (thoang and _thoang(q, *thoang))]
    if k == 'vietcombank': D['quanh'][k] = [dict(q, cao=4.6) if q.get('uoc') and tb(q['bao'])[0] > 105 else q for q in D['quanh'][k]]      # nhà ga tàu trên bến Bạch Đằng chỉ một tầng
    TV.boi_canh(k); k in ('landmark72', 'lotte') and tru_cau(k); [D[q].__setitem__(k, v) for q, v in cu.items()]
def _thoang(q, a, b, dai_, nua):
    d = Vector(b) - Vector(a); d.normalize(); p = Vector((q[0], q[1])) - Vector(a); t = p.dot(d); return 0 < t < dai_ and abs(p.dot(Vector((-d.y, d.x)))) < nua + t * .06
def ng(ma, x, y, z, goc=0, nhin=None, s=1.): global X; X = X or __import__('xep_nguoi'); return X.nguoi(ma, x, y, goc, z=z, nhin=nhin, s=s)
def lan_can(a, b, z, h=1.05, buoc=1.5, m='nep_toi', kinh_=False):
    a, b = Vector(a), Vector(b); n = max(1, round((b - a).length / buoc)); [thanh((*a.lerp(b, i / n), z), (*a.lerp(b, i / n), z + h), .06, .06, m) for i in range(n + 1)]; [thanh((*a, z + h * t), (*b, z + h * t), d, d, m, 8) for t, d in ((1, .07), (.75, .025), (.5, .025), (.25, .025))]
def ghe_go(x, y, g, z=-.95):
    from bieu_tuong_ls import ghe; M['nr_thuyen'] = nhieu('nr_thuyen', (.13, .075, .040), (.24, .15, .085), 3.5, .62); ghe(x, y, g, z)
def tau_song(x, y, g, z=-.95):
    """Tàu khách đường sông dài 18 m, vỏ trắng mái vàng, không nhãn hiệu."""
    with khung(x, y, g, z):
        P = [(-9, -2.1), (6, -2.1), (8, -1.2), (9.2, 0), (8, 1.2), (6, 2.1), (-9, 2.1)]; lt(P, -.3, .95, 'trang_son'); lt([(a * 1.01, b * 1.02) for a, b in P], .62, .80, 'vang_tau'); lt([(-8, -1.85), (5.2, -1.85), (6.4, 0), (5.2, 1.85), (-8, 1.85)], .95, 2.55, 'k_trong'); lt([(-8.6, -2.05), (5.8, -2.05), (7.1, 0), (5.8, 2.05), (-8.6, 2.05)], 2.55, 2.72, 'vang_tau')
        [hop(a - .06, a + .06, s * 1.88 - .03, s * 1.88 + .03, .95, 2.55, 'trang_son') for a in range(-8, 6, 2) for s in (-1, 1)]; thanh((3, 0, 2.7), (3, 0, 4.4), .06, .06, 'nep_toi', 8)
def chau(x, y, z, s=.7): tru(x, y, .20 * s / .7, z, z + .34, 'gom', 16); bui_thap(x, y, s, z + .28)
def luc_binh(cx, cy, r, n, z=-.95, hat=3):
    R = random.Random(hat)
    for _ in range(n): a, d = R.uniform(0, 6.28), r * math.sqrt(R.random()); bui_thap(cx + d * C_(a) * 1.9, cy + d * S_(a), R.uniform(.16, .30), z - .03)
def xe_duong(P, w, chieu, n, d0, d1, hat, z=-.55):
    """Xe con, xe buýt chạy thành làn theo một chiều đường."""
    from xe_may import xe; R = random.Random(hat); a, b = Vector(P[0]), Vector(P[1]); e = (b - a).normalized(); v = Vector((-e.y, e.x)); g = math.degrees(math.atan2(e.y, e.x)) + (0 if chieu > 0 else 180); lan = max(2, int(w / 3.4))
    for l in range(lan):
        s = d0 + R.uniform(0, 6)
        while s < d1:
            loai = R.choice(('sedan', 'suv', 'hatch', 'sedan', 'suv', 'buyt' if l == 0 and R.random() < .35 else 'sedan')); loai = loai if loai in DS_XE else R.choice(DS_XE); p = a + e * s + v * ((l + .5) * w / lan - w / 2 + R.uniform(-.2, .2)); xe(loai, p.x, p.y, g + R.uniform(-1, 1), z, R.choice(MAU_XE) if loai != 'buyt' else None); s += (13 if loai == 'buyt' else 6.2) + R.uniform(1.6, 7.5)
def phu():
    from xe_may import vat_lieu_nganh; vat_lieu_nganh(); M['vang_tau'] = vl('vang_tau', (.62, .36, .03), .4); M['gom'] = vl('gom', (.24, .085, .045), .75); [M.__setitem__(f'ao{i}', vl(f'ao{i}', c, .9)) for i, c in enumerate(((.62, .62, .60), (.10, .20, .42), (.55, .10, .09), (.62, .50, .16), (.16, .34, .28)))]; M['chieu'] = vl('chieu', (.52, .16, .08), .9); M['dieu1'] = vl('dieu1', (.75, .05, .03), .7); M['dieu2'] = vl('dieu2', (.85, .52, .04), .7); M['soi'] = vl('soi', (.75, .75, .73), .6)

# ---------------- 1. 5 giờ 50, Lotte Center Hà Nội
def lotte():
    """Tà áo buổi sớm: bờ hồ Ngọc Khánh lúc sương chưa tan, người dậy sớm tập thể dục, tháp hai vạt soi xuống nước."""
    c = (-152, -634); nen('lotte', ((-152, -630, 46),)); nuoc((.040, .052, .040), .30); phu(); z = -.75
    H = next(P for P in D['nuoc']['lotte'] if any(abs(a + 162) < 3 and abs(b + 620) < 3 for a, b in P)); bo = [(-219, -609), (-190, -615), (-162, -620), (-148, -619), (-137, -612), (-123, -599), (-115, -586), (-109, -571)]; bo = [(a + (6 if i > 4 else 0) * .15, b) for i, (a, b) in enumerate(bo)]
    dai([(a, b - 4.2) if i < 5 else (a + 4, b - 1) for i, (a, b) in enumerate(bo)], 8.6, -1.1, z, 'lat'); dai(bo, .5, -1.3, z + .18, 'da_sang'); [lan_can(a, b, z + .18, .95, 1.6) for a, b in zip(bo, bo[1:])]; hop(-260, -80, -690, -628.5, -1.1, z + .02, 'co')
    for x, y, s in ((-166.5, -626.5, 1.25), (-129, -616, 1.05), (-181, -622, 1.15), (-198, -619, 1.0)): cay_bong_mat(x, y, 'pho', s)
    for x, y in ((-158, -624.4), (-140, -619.8)): 
        with khung(x, y, 4, z): ghe_dai(1.9)
    for x, y in ((-160, -621.4), (-144, -617.6), (-126, -604)): den_vuon(x, y)
    chot(); ng('hk06', -151.2, -621.6, z, nhin=(-140, -590)); ng('hk05', -150.3, -621.9, z, nhin=(-142, -590)); ng('hk04', -147.0, -622.4, z, nhin=(-151, -622)); ng('hk02', -139.0, -616.6, z, nhin=(-126, -606)); ng('hk10', -136.4, -615.0, z, nhin=(-126, -606))
    import xe_hai_banh as H2; H2.xe_so(-155.6, -623.2, 100, 'do', z); return dict(may=((*c, .95), (-14, -40), 47, .27), gio='sang_som', az=-24, troi=70)
# ---------------- 2. 9 giờ, Vietcombank
def vietcombank():
    """Bậc thang đá bên sông: sáng sau đêm mưa, ghe neo giữa dòng Sài Gòn, tháp đá vàng leo từng bậc lên trời trong."""
    c = (345, -120); nen('vietcombank'); nuoc((.085, .066, .038), .8); phu(); ghe_go(325.5, -119.5, 150); ghe_go(300, -88, 40); tau_song(215, -66, 105)
    luc_binh(334, -111, 1.6, 26); luc_binh(322, -102, 2.2, 30, hat=8); luc_binh(300, -118, 3, 40, hat=5)
    for a, b in ((331.6, -119.6), (327.2, -117.4)): pass
    chot(); ng('hk10', 327.6, -120.7, -.58, nhin=(300, -100)); ng('hk09', 323.4, -118.3, -.58, nhin=(100, 0)); ng('hk09', 299, -88.8, -.58, 200); return dict(may=((*c, 1.15), (0, 0), 40, .22), gio='sau_mua', az=-52)
def tam_vai(x, y, z, g, m):
    """Áo phơi trên dây: thân áo có hai tay ngắn, hơi phồng gió."""
    e = Vector((C_(math.radians(g)), S_(math.radians(g)), 0)); w = Vector((-e.y, e.x, 0)); p = Vector((x, y, z)); H = [(-.09, .0), (-.24, -.04), (-.36, -.20), (-.27, -.27), (-.22, -.20), (-.23, -.62), (.23, -.60), (.22, -.20), (.27, -.27), (.36, -.20), (.24, -.04), (.09, 0), (0, -.05)]; n = len(H)
    V = [tuple(p + e * a + Vector((0, 0, b)) + w * (s_ * (.02 + .05 * -b) + .04 * math.sin(b * 9 + a * 5))) for s_ in (-1, 1) for a, b in H]; khoi(V, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], m)
def tru_cau(k, r=420, tam_=(0, 0)):
    """Cầu cạn: dầm hộp, trụ chữ T cách 30 m, lan can bê tông, đúng tim đường trên bản đồ."""
    for q in D['duong'][k]:
        if not q['cau']: continue
        zt = -.55 + 6.5 * q['cau']; P = [Vector(p) for p in q['p']]
        for a, b in zip(P, P[1:]):
            L = (b - a).length; e = (b - a) / max(L, .1); v = Vector((-e.y, e.x))
            if L < 2 or min((a - Vector(tam_)).length, (b - Vector(tam_)).length) > r + L: continue
            thanh((*a, zt - 1.6), (*b, zt - 1.6), q['w'] * .5, 1.5, 'be_tong_son'); [thanh((*(a + v * s_ * q['w'] / 2), zt + .42), (*(b + v * s_ * q['w'] / 2), zt + .42), .28, 1.0, 'be_tong_son') for s_ in (-1, 1)]
            for i in range(int(L // 30) + 1): p = a + e * min(L, 15 + 30 * i); T2.hop_x(p, e, 2.4, 1.8, -1.2, zt - 2.3, 'be_tong_son'); T2.hop_x(p, e, q['w'] * .72, 2.0, zt - 3.2, zt - 2.2, 'be_tong_son')
# ---------------- 3. 16 giờ 45, Bitexco
def bitexco():
    """Búp sen mở lúc tan mây: sân thượng nhà phố quận 1 sau cơn dông, người thợ chỉ cho đứa nhỏ xem chiếc đĩa vừa bắt nắng."""
    cx, cy = -148, -313; q = min(D['quanh']['bitexco'], key=lambda q: math.hypot(sum(p[0] for p in q['bao']) / len(q['bao']) - cx, sum(p[1] for p in q['bao']) / len(q['bao']) - cy)); Z = max(q['cao'], 2); cu = TV
    TV_nha = lambda P, z0, z1, i: VL.nha2(P, z0, z1, i, trang_tri=not trong_(list(map(tuple, P)), cx, cy)); g = VL.lap
    def lap2(tv, k): g(tv, k); tv.nha = TV_nha
    VL.lap = lap2; nen('bitexco'); VL.lap = g; nuoc(); phu(); e = Vector((-cx, -cy)).normalized(); r = Vector((e.y, -e.x)); P = [Vector(p) for p in q['bao']]; tr = 0
    while trong_([tuple(p) for p in P], *(Vector((cx, cy)) + e * (tr + .4))): tr += .4
    print('MEP', tr); f = lambda a, b: Vector((cx, cy)) + e * (tr - 9.2 + a) + r * b; lt([tuple(p) for p in P], Z - .05, Z + .05, 'gach_mai')
    n = [(p, P[(i + 1) % len(P)]) for i, p in enumerate(P)]; [(thanh((*a, Z + .45), (*b, Z + .45), .18, .9, 'be_tong_son'), thanh((*a, Z + .94), (*b, Z + .94), .30, .10, 'm_be_tong')) for a, b in n]
    return dict(q=q, Z=Z, f=f, e=e, r=r, P=P)
CANH2 = {}
# ---------------- 4. 18 giờ 05, Landmark 81
def landmark81():
    """Bó tre cuối ngày: bờ đông sông Sài Gòn, hai cha con thả diều, bó tháp cao thấp như bụi tre vừa lên đèn."""
    c = (651, -137); nen('landmark81', ((648, -134, 40),)); nuoc((.055, .052, .042), .55); phu(); z = -.72
    P = next(P for P in D['nuoc']['landmark81'] if trong_([tuple(p) for p in P], 560, -130)); x = 600
    while trong_([tuple(p) for p in P], x, -130): x += .5
    print('BO', x); b = x; hop(b - .5, b + 70, -210, -60, -1.15, z, 'co'); [bau(b - 1 + random.Random(i).uniform(-.8, .8), -210 + i * 1.1, z - .35, .5, .4, .35, 'da', 7, 5) for i in range(136)]
    c = (b + 17, -140); vx, vy = b + 5.5, -137.5; hop(vx + 1.5, vx + 3.3, vy - 4.2, vy - 2.4, z, z + .02, 'chieu'); d0 = Vector((vx + .2, vy, z + 1.25)); d1 = Vector((vx - 62, vy + 3.5, 38)); n = 26; Q = [tuple(d0.lerp(d1, i / n) - Vector((0, 0, 5.5 * math.sin(PI * i / n)))) for i in range(n + 1)]; [thanh(Q[i], Q[i + 1], .022, .022, 'soi', 4) for i in range(n)]
    u, w = Vector((.35, .93, .1)).normalized() * 1.9, Vector((.35, -.1, 1)).normalized() * 2.4; A = [d1 + w, d1 + u, d1 - w * 1.2, d1 - u]; [khoi([tuple(p) for p in (d1, A[i], A[(i + 1) % 4])], [(0, 1, 2), (2, 1, 0)], ('dieu1', 'dieu2')[i % 2]) for i in range(4)]
    t = A[2]; [thanh(tuple(t + Vector((.4 * math.sin(i), .5 * math.sin(i * .7), -.8 * i))), tuple(t + Vector((.4 * math.sin(i + 1), .5 * math.sin(i * .7 + .7), -.8 * (i + 1)))), .16, .02, 'dieu2') for i in range(7)]
    for X_, Y_, s in ((b + 9, -121, 1.2), (b + 7, -160, 1.1), (b + 14, -112, 1.2)): cay_bong_mat(X_, Y_, 'xanh', s)
    chot(); ng('hk09', vx + .6, vy - .35, z, nhin=(vx - 40, vy + 2)); ng('hk07', vx + .1, vy + .55, z, nhin=(vx - 40, vy + 2)); ng('hk10', vx + 1.2, vy - 2.6, z, nhin=(vx - 6, vy + 3)); return dict(may=((*c, z + 1.35), (-6, -34), 37, .235), gio='hoang_hon', az=172, co=True)
# ---------------- 5. 18 giờ 40, Landmark 72
def landmark72():
    """Giờ về nhà: vỉa hè đường Phạm Hùng, mẹ dắt con chờ xe buýt, dòng đèn xe chảy dưới cầu cạn về phía phiến kính khổng lồ."""
    c = Vector((93.2, -398.6)); nen('landmark72', ((90, -396, 15),), (tuple(c), (16, -90), 120, 9)); nuoc(); phu(); z = -.38; T_ = [(32, -296), (96, -384), (106, -396), (220, -543)]; e = (Vector((32, -296)) - Vector((96, -384))).normalized(); r = Vector((e.y, -e.x)); g = Vector((96, -384)) - r * 6.6; f = lambda a, b: g + e * a + r * b
    dai([tuple(f(90, -2.6)), tuple(f(0, -2.6)), tuple(f(-26, -4.4))], 5.2, -.9, z, 'lat'); dai([tuple(f(90, -.1)), tuple(f(0, -.1)), tuple(f(-26, -1.8))], .28, -.9, z + .03, 'da_sang')
    xe_duong([T_[1], T_[0]], 13.2, 1, 0, -4, 100, 4); xe_duong([(103, -333), (20, -224)], 13.2, -1, 0, -10, 118, 9); xe_duong([(142, -384), (103, -333)], 13.2, -1, 0, 0, 60, 12)
    # nhà chờ xe buýt: khung thép, mái kính, ghế, hộp đèn trống không chữ
    w = lambda a, b: f(6.6 + a, -3.4 + b)
    for a in (-2.4, 2.4): p = w(a, -.75); thanh((*p, z), (*p, z + 2.55), .10, .10, 'nep_toi')
    T2.hop_x(w(0, -.05), e, 1.9, 5.6, z + 2.55, z + 2.65, 'nep_toi'); T2.hop_x(w(0, -.05), e, 1.5, 5.0, z + 2.52, z + 2.545, 'den_cho'); T2.hop_x(w(0, -.78), e, .03, 4.6, z + .45, z + 2.2, 'k_trong'); T2.hop_x(w(.4, -.45), e, .42, 3.0, z + .42, z + .48, 'go'); T2.hop_x(w(2.55, -.1), e, 1.25, .14, z + .35, z + 2.2, 'hop_den'); M['hop_den'] = phat('hop_den', (1, .86, .64), 1.1); M['den_cho'] = phat('den_cho', (1, .80, .52), 7.)
    for s_ in (-10, 22, 46, 70): p, q = f(s_, -.7), f(s_, 1.9); thanh((*p, z), (*p, 8.8), .16, .16, 'nep_sang', 10); thanh((*p, 8.8), (*q, 9.3), .10, .10, 'nep_sang', 8); T2.hop_x(q, r, .34, .9, 9.2, 9.32, 'den')
    chot(); a, b = w(-1.7, .75), w(-1.9, .15); ng('hk10', a.x, a.y, z, nhin=tuple(f(-20, 9))); ng('hk08', b.x, b.y, z, nhin=tuple(a)); a = w(1.2, .35); ng('hk11', a.x, a.y, z, nhin=tuple(f(0, 4))); a = f(13.5, -1.6); ng('hk01', a.x, a.y, z, nhin=tuple(f(60, -2))); a = f(21, -3.1); ng('hk03', a.x, a.y, z, nhin=tuple(f(-20, -3)))
    return dict(may=((*c, z + 1.6), (26, -95), 23.5, .19), gio='len_den', az=95, den=1)
def bitexco_2(o):
    Z, f, e, r = o['Z'] + .05, o['f'], o['e'], o['r']; h = lambda a, b, l, w, z0, z1, m: T2.hop_x(f(a, b), e, w, l, Z + z0, Z + z1, m)
    # tum cầu thang, bồn nước inox, dàn dây phơi, chậu cây, ăng-ten
    h(6.8, -4.6, 3.4, 3.0, 0, 2.7, 'be_tong_son'); h(6.8, -4.6, 3.9, 3.5, 2.7, 2.85, 'm_be_tong'); p = f(5.08, -4.6); T2.hop_x(p, e, .95, .06, Z, Z + 2.05, 'm_nhua')
    for a, b in ((6.4, -4.9),):
        p = f(a, b); [thanh((*(p + r * s * .55 + e * t * .4), Z + 2.85), (*(p + r * s * .55 + e * t * .4), Z + 3.45), .05, .05, 'nep_toi') for s in (-1, 1) for t in (-1, 1)]; q0, q1 = p - r * .95, p + r * .95; thanh((*q0, Z + 4.0), (*q1, Z + 4.0), 1.12, 1.12, 'm_kem', 28); [thanh((*(p + r * t - r * .03), Z + 4.0), (*(p + r * t + r * .03), Z + 4.0), 1.17, 1.17, 'm_kem', 28) for t in (-.6, 0, .6)]
    for b in (3.4, 7.0): p = f(6.2, b); thanh((*p, Z), (*p, Z + 2.15), .06, .06, 'nep_toi', 8)
    for t in (2.1, 1.95): thanh((*f(6.2, 3.4), Z + t), (*f(6.2, 7.0), Z + t), .012, .012, 'soi', 4)
    [tam_vai(*f(6.2, 3.9 + .62 * i), Z + 1.52 + .03 * (i % 2), math.degrees(math.atan2(r.y, r.x)) + 4 * (i % 3 - 1), f'ao{(1, 0, 3, 2, 4)[i]}') for i in range(5)]
    for i, b in enumerate((-1.9, -1.2, -.4, 1.9, 2.6)): chau(*f(7.6, b), Z, (.55, .7, .5, .75, .6)[i])
    p = f(7.7, 3.9); thanh((*p, Z), (*p, Z + 4.6), .05, .05, 'nep_toi', 8); [thanh((*(p - r * w_), Z + z_), (*(p + r * w_), Z + z_), .018, .018, 'nep_sang', 6) for z_, w_ in ((4.5, .32), (4.25, .42), (4.0, .52), (3.75, .62))]
    R = random.Random(4); [lt([(c.x + .9 * R.uniform(.7, 1.2) * C_(PI * i / 7), c.y + .5 * R.uniform(.7, 1.2) * S_(PI * i / 7)) for i in range(14)], Z - .02, Z + .006, 'vung') for c in (f(3.4, 1.2), f(4.6, 3.6), f(3.0, -1.6))]; M['vung'] = vl('vung', (.05, .05, .05), .04); M['gach_mai'] = nhieu('gach_mai', (.20, .115, .08), (.30, .19, .14), 1.2, .8)
    chot(); a = f(5.6, 1.0); b = f(5.7, .15); ng('ks1', a.x, a.y, Z, nhin=tuple(f(60, 18))); ng('hk07', b.x, b.y, Z, nhin=tuple(f(60, 14))); c = f(-1.6, .4); return dict(may=((c.x, c.y, Z + 1.55), (2, -6), 32, .235), gio='nang_vang', az=212)
