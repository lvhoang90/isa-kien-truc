# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Cảnh quan: thảm cỏ, lối đi, quảng trường hồ phun, bồn hoa, hồ sen, giàn hoa, bàn dù, sân thể thao, cây.
Mỗi hàm vẽ quanh gốc của khung hiện hành; đặt chỗ bằng `with khung(x, y, goc):`. Mặt đất z = 0."""
from nen3d import *
import nen3d as K_

# ---- mặt nền
def tham_co(P): lt(P, -.05, .015, 'co')
def san_gach_co(P, m='gach_co'): lt(P, -.04, .02, m)          # 'gach_co' gạch lỗ đỏ, 'xe_co' ô bê tông cho xe
def loi_di(P, w=1.8, m='lat'): dai(P, w, -.03, .035, m)
def bo_via(P, h=.16, w=.14, m='da'): dai(P, w, -.02, h, m, kin=True)
def duong_xe(P, w=6, vach=True):
    dai(P, w, -.05, .02, 'nhua'); [dai([(a[0] + (b_[0] - a[0]) * i / n, a[1] + (b_[1] - a[1]) * i / n), (a[0] + (b_[0] - a[0]) * (i + .5) / n, a[1] + (b_[1] - a[1]) * (i + .5) / n)], .12, .02, .026, 'vach') for a, b_ in zip(P, P[1:]) for n in [max(1, int(math.hypot(b_[0] - a[0], b_[1] - a[1]) / 4))] for i in range(n)] if vach else None

def cay_via_he(x, y, loai='pho', s=.8):
    """Cây đường phố có ô đất riêng trên vỉa hè."""
    hop(x - .75, x + .75, y - .75, y + .75, -.02, .035, 'da'); hop(x - .62, x + .62, y - .62, y + .62, -.02, .045, 'dat'); cay_bong_mat(x, y, loai, s); K_.GOC_CAY.pop()

# ---- bối cảnh
def vung_quanh(tranh, tam=(0, 0), hat=2, r=330, day=.70, z=-.3):
    """Khối nhà xám giản lược và cây quanh dự án, để công trình chính nổi lên. tranh: các ô [(x0, x1, y0, y1)] để trống."""
    'sb_nha' in M or M.update(sb_nha=vl('sb_nha', (.40, .41, .41), .85)); R = random.Random(hat); g = int(r / 26)
    for i in range(-g, g + 1):
        for j in range(-g, g + 1):
            x, y = tam[0] + i * 27 + R.uniform(-3, 3), tam[1] + j * 25 + R.uniform(-3, 3)
            if any(a - 11 < x < b_ + 11 and c_ - 10 < y < d + 10 for a, b_, c_, d in tranh) or R.random() < .14: continue
            if R.random() > day: [(cay_bong_mat(x + R.uniform(-9, 9), y + R.uniform(-8, 8), 'xanh', R.uniform(.9, 1.5))) for _ in range(3)]; continue
            w, d, xa = R.uniform(12, 19), R.uniform(10, 16), math.hypot(x - tam[0], y - tam[1]) > 170; q = R.choice((6, 9, 9, 13, 16, 24) if xa else (6, 7, 9, 11)); hop(x - w / 2, x + w / 2, y - d / 2, y + d / 2, z, q, f'sb_nha{R.randrange(3)}' if 'sb_nha1' in M else 'sb_nha'); hop(x - w * .2, x + w * .2, y - d * .25, y + d * .2, q, q + 2.2, 'sb_nha')

# ---- cây
def cay_bong_mat(x, y, loai='xanh', s=1.0):
    """loai: tên loài trong cay_viet.CAY (phuong_vi, bang_lang, xoai...) hoặc nhóm: xanh, pho (cây vỉa hè), phuong, sao."""
    from cay_viet import cay; return cay(loai, x, y, s)
def cau_vua(x, y, s=1.0): from cay_viet import cay; return cay('cau_vua', x, y, s * .85)
def bui_xen(x, y, s=1.0): i = K_.rn.randrange(2); return dat(tan(f'bx{i}', 1.0, .62, .05, .95, 70 + i, LA['xanh'], so=2600, co_la=.045), x, y, 0, K_.rn.random() * 360, s)
def bui_thap(x, y, s=.6, z=0): i = K_.rn.randrange(2); return dat(tan(f'bt{i}', .7, .55, .05, .7, 75 + i, LA['sang'], so=900, co_la=.06), x, y, z, K_.rn.random() * 360, s)
def khom_hoa(x, y, mau_='hong', s=.7, z=.12): i = K_.rn.randrange(2); return dat(tan(f'kh_{mau_}{i}', .62, .36, .12, .75, 60 + i, LA['xanh'], HOA[mau_], .62, 520, .045), x, y, z, K_.rn.random() * 360, s)
def duong_xi(x, y, s=1.0, z=0): i = K_.rn.randrange(2); return dat(tau_la(f'dx{i}', 26, .75, .035, .42, 30 + i, LA['sang'], ho=True, doan=7), x, y, z, K_.rn.random() * 360, s)
def hang_rao_cay(a, b_, buoc=.75, s=1.0): n = max(1, int(math.hypot(b_[0] - a[0], b_[1] - a[1]) / buoc)); [bui_thap(a[0] + (b_[0] - a[0]) * i / n, a[1] + (b_[1] - a[1]) * i / n, s * K_.rn.uniform(.95, 1.15)) for i in range(n + 1)]
def da_canh(x, y, s=.5):
    R, q = K_.rn, []
    for z, k in ((0, 1), (.45, .95), (.8, .55)): q += [(s * k * (.8 + .35 * R.random()) * math.cos(i * PI / 4), s * k * (.7 + .3 * R.random()) * math.sin(i * PI / 4), s * z * (.9 + .2 * R.random()) - .03) for i in range(8)]
    me = bpy.data.meshes.new('da_canh'); me.from_pydata(q, [], [(8 * j + i, 8 * j + (i + 1) % 8, 8 * j + 8 + (i + 1) % 8, 8 * j + 8 + i) for j in (0, 1) for i in range(8)] + [tuple(range(16, 24))]); me.materials.append(M['da']); me.update(); dat(me, x, y)
def bon_hoa(P, mau_='hong', buoc=.40, vien=True):
    """Bồn hoa trong đa giác P. mau_: do, vang, hong, tim, trang, hoặc danh sách màu xen kẽ."""
    lt(P, -.02, .16, 'dat'); vien and bo_via(P, .24, .14); x0, x1, y0, y1 = min(p[0] for p in P), max(p[0] for p in P), min(p[1] for p in P), max(p[1] for p in P); ds = [mau_] if isinstance(mau_, str) else list(mau_)
    for i in range(int((x1 - x0) / buoc) + 2):
        for j in range(int((y1 - y0) / buoc) + 2):
            x, y = x0 + i * buoc + (j % 2) * buoc / 2 + K_.rn.uniform(-.06, .06), y0 + j * buoc + K_.rn.uniform(-.06, .06)
            if trong(P, x, y) and cach(P, x, y) > .12: khom_hoa(x, y, ds[(i // 3) % len(ds)], .62 + .2 * K_.rn.random())

# ---- quảng trường, nước, giàn
def quang_truong(ho_phun=True, r=5.3):
    """Quảng trường tròn bán kính r, hồ phun ba bậc, bốn ghế cong, vành hoa bốn cung. Lối vào ở 0, 90, 180, 270 độ."""
    O = (0, 0); lt(tron(O, r, 48), -.03, .05, 'be'); lt(tron(O, r * .85, 48), -.02, .056, 'lat'); lt(tron(O, r * .74, 48), -.02, .062, 'be')
    if ho_phun:
        for r0, r1, a, z, m in ((1.95, 2.35, 0, .5, 'da'), (1.88, 2.45, .5, .57, 'trang'), (.82, .98, .9, 1.12, 'da')): vanh(O, r0, r1, a, z, m, n=48)
        lt(tron(O, 1.96), 0, .42, 'nuoc'); tru(0, 0, .32, 0, .9, 'da'); tru(0, 0, .9, .85, .94, 'da', 28); tru(0, 0, .84, .94, 1.06, 'nuoc', 28); tru(0, 0, .12, .9, 1.7, 'da'); tru(0, 0, .42, 1.62, 1.72, 'da'); tru(0, 0, .05, 1.7, 2.5, 'bot_nuoc', 8)
        for r_, n, h, d in ((.42, 8, 1.7, 1.0), (.98, 14, 1.05, .42)):
            for i in range(n):
                a = i * 2 * PI / n
                for k in range(6):
                    q = r_ * .35 + r_ * 1.15 * k / 6 if r_ < .5 else r_ + .42 * k / 6; z = (h + .35 * math.sin(PI * min(1, k / 3)) - .0275 * k * k) if r_ < .5 else h - (h - d) * (k / 6) ** 1.6; x, y = q * math.cos(a), q * math.sin(a); hop(x - .022, x + .022, y - .022, y + .022, z - .13, z + .03, 'bot_nuoc')
    for a in (45, 135, 225, 315): vanh(O, r * .86, r * .945, .38, .45, 'go', a - 16, a + 16, 8); [vanh(O, r * .875, r * .935, 0, .38, 'da', a + k - 1.5, a + k + 1.5, 1) for k in (-12, 0, 12)]
    for a, h, g in ((16, 'do', 'trang'), (106, 'vang', 'tim'), (196, 'do', 'trang'), (286, 'vang', 'tim')):
        for r0, r1, m in ((r + .05, r + .70, h), (r + .70, r + 1.45, g)): bon_hoa(tron(O, r1, 9, a, a + 58) + tron(O, r0, 9, a, a + 58)[::-1], m, vien=False)
        bo_via(tron(O, r + 1.45, 9, a, a + 58) + tron(O, r + .05, 9, a, a + 58)[::-1], .24, .14)
    [bui_xen((r + 1) * math.cos(math.radians(a + k)), (r + 1) * math.sin(math.radians(a + k)), 1.0) for a in (0, 90, 180, 270) for k in (-13, 13)]
def ho_sen(P):
    """Hồ nước viền đá trong đa giác P (nên qua muot() trước), có lá sen, đá và khóm cây quanh bờ."""
    lt(P, -.03, .06, 'nuoc'); bo_via(P, .16, .34); x0, x1, y0, y1 = min(p[0] for p in P), max(p[0] for p in P), min(p[1] for p in P), max(p[1] for p in P); from cay_viet import cay; C = []
    for _ in range(int((x1 - x0) * (y1 - y0) * 4)):
        u, v = K_.rn.uniform(x0, x1), K_.rn.uniform(y0, y1)
        if len(C) < (x1 - x0) * (y1 - y0) / 14 and trong(P, u, v) and cach(P, u, v) > 1.25 and all(math.hypot(u - a, v - b_) > 2.2 for a, b_ in C): C.append((u, v)); cay('sen' if len(C) % 3 else 'sung', u, v, .75, .062)
    cx, cy = sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P); n = 18
    for i in range(n):
        q = P[i * len(P) // n]; e = math.hypot(q[0] - cx, q[1] - cy) or 1; u, v = q[0] + (q[0] - cx) / e * .62, q[1] + (q[1] - cy) / e * .62
        if i % 3 == 0: da_canh(u, v, K_.rn.uniform(.3, .6))
        elif i % 3 == 1: duong_xi(u, v, K_.rn.uniform(.6, .9))
        elif i < n * .7: khom_hoa(u, v, 'tim', .8, 0)
def gian_hoa(w=5.0, d=7.0, hoa=True):
    """Giàn gỗ phủ hoa giấy, hai bàn ăn trưa có ghế băng."""
    hop(-w / 2, w / 2, -d / 2, d / 2, -.03, .12, 'san')
    for x in (-w / 2 + .35, w / 2 - .35): [hop(x - .09, x + .09, y - .09, y + .09, .1, 2.7, 'trang') for y in (-d / 2 + .4, 0, d / 2 - .4)]; hop(x - .07, x + .07, -d / 2 - .1, d / 2 + .1, 2.7, 2.88, 'go')
    n = int(d / .33); [hop(-w / 2 - .35, w / 2 + .35, y - .035, y + .035, 2.88, 3.02, 'go') for y in [-d / 2 + i * d / n for i in range(n + 1)]]
    for y in (-d / 4, d / 4): ban_bang(0, y, w - 3.0)
    if hoa: [dat(tan('gy%d' % (i % 2), .55, .7, .2, .5, 80 + i % 2, LA['xanh'], HOA['hong'], .55, 1500, .06), K_.rn.uniform(-w / 2, w / 2) if i % 3 else K_.rn.choice((-w / 2, w / 2)), -d / 2 + d * (i + .5) / 20, 2.95, i * 77, .75 + .35 * K_.rn.random()) for i in range(20)]
def ban_bang(x, y, L=2.0, z=.12):
    with khung(x, y, 0, z):
        hop(-L / 2, L / 2, -.4, .4, .68, .73, 'go'); [hop(s * (L / 2 - .3) - .05, s * (L / 2 - .3) + .05, -.25, .25, 0, .68, 'nhom') for s in (-1, 1)]
        for k in (-.72, .72): hop(-L / 2, L / 2, k - .16, k + .16, .40, .45, 'go'); [hop(s * (L / 2 - .35) - .05, s * (L / 2 - .35) + .05, k - .1, k + .1, 0, .40, 'nhom') for s in (-1, 1)]
def ban_du(m1='cam', m2='trang'):
    """Bàn tròn ba ghế dưới dù. Chỗ ngồi cách tâm .84 m ở góc 30, 150, 270 độ."""
    tru(0, 0, .42, .71, .75, 'go', 28); tru(0, 0, .04, 0, 2.53, 'trang', 10); tru(0, 0, .28, 0, .06, 'da', 20)
    for k in range(8): [lt(tron((0, 0), 1.32 - .33 * j, 1, k * 45 + 22, k * 45 + 67) + tron((0, 0), max(.01, 1.32 - .33 * (j + 1) - .02), 1, k * 45 + 22, k * 45 + 67)[::-1], 2.15 + .10 * j, 2.255 + .10 * j, m1 if k % 2 else m2) for j in range(4)]
    for a in (30, 150, 270):
        with khung(.84 * math.cos(math.radians(a)), .84 * math.sin(math.radians(a)), a): hop(-.21, .21, -.21, .21, .43, .47, 'go'); hop(.17, .21, -.21, .21, .47, .85, 'go'); [hop(x, x + .03, y, y + .03, 0, .43, 'nhom') for x in (-.2, .17) for y in (-.2, .17)]
def ghe_dai(L=2.0): hop(-L / 2, L / 2, -.22, .22, .40, .46, 'go'); [hop(x - .06, x + .06, -.12, .12, 0, .40, 'da') for x in (-L / 2 + .3, L / 2 - .3)]
def den_vuon(x, y): tru(x, y, .05, 0, 2.9, 'nhom', 10); tru(x, y, .22, 2.86, 2.94, 'nhom', 12); tru(x, y, .17, 2.83, 2.865, 'den', 12); l = bpy.data.lights.new('vuon', 'POINT'); l.energy = 60; l.color = (1, .82, .58); l.shadow_soft_size = .15; q = bpy.data.objects.new('den_vuon', l); K_.sc.collection.objects.link(q); q.location = diem(x, y, 2.7)

# ---- thể thao. Trục dài theo y
def _vach(*a): hop(*a, .03, .0575, 'vach')
def san_bong_chuyen():
    """Sân 9 x 18 m, vùng an toàn 1,8 m hai bên, 1,5 m hai đầu. Lưới 2,43 m."""
    P = [(-6.3, -10.5), (6.3, -10.5), (6.3, 10.5), (-6.3, 10.5)]; lt(P, -.03, .045, 'san_la'); bo_via(P, .10); hop(-4.5, 4.5, -9, 9, -.02, .052, 'san_xanh'); [_vach(x, x + .07, -9, 9) for x in (-4.5, 4.45)]; [_vach(-4.5, 4.52, y, y + .07) for y in (-9, -3, -.03, 3, 8.95)]
    [tru(x, 0, .06, 0, 2.55, 'cam') for x in (-5.2, 5.2)]; [hop(-5.2, 5.2, -.008, .008, 1.45 + i * .095, 1.462 + i * .095, 'luoi') for i in range(11)]; [hop(-4.75 + i * .127, -4.738 + i * .127, -.008, .008, 1.45, 2.41, 'luoi') for i in range(76)]; hop(-5.2, 5.2, -.02, .02, 2.38, 2.45, 'vach')
def san_bong_ro_3x3():
    """Sân 15 x 11 m, một rổ ở đầu +y."""
    P = [(-8.6, -7), (8.6, -7), (8.6, 7), (-8.6, 7)]; t = 5.5; lt(P, -.03, .045, 'san_xanh'); bo_via(P, .10); hop(-7.5, 7.5, t - 11, t, -.02, .052, 'san_cam'); hop(-2.45, 2.45, t - 5.8, t, -.02, .0545, 'san_xanh'); [_vach(x, x + .07, t - 11, t) for x in (-7.5, 7.43)]; [_vach(-7.5, 7.5, y, y + .07) for y in (t - 11, t - .07)]; [_vach(x, x + .07, t - 5.8, t) for x in (-2.45, 2.38)]; _vach(-2.45, 2.45, t - 5.8, t - 5.73)
    for r, y, k in ((6.75, t - 1.575, 12), (1.8, t - 5.8, 0)): vanh((0, y), r, r + .07, .03, .0578, 'vach', 180 + k * 0, 360, 48)
    [_vach(x, x + .07, t - 1.575, t) for x in (-6.82, 6.75)]; tru(0, t + .75, .11, 0, 3.3, 'xanh'); hop(-.06, .06, t - 1.15, t + .75, 3.2, 3.35, 'xanh'); hop(-.9, .9, t - 1.2, t - 1.15, 2.9, 3.95, 'trang'); hop(-.3, .3, t - 1.215, t - 1.19, 3.05, 3.5, 'cam'); vanh((0, t - 1.575), .22, .25, 3.03, 3.06, 'cam', n=20); [hop(.2 * math.cos(a) - .006, .2 * math.cos(a) + .006, t - 1.575 + .2 * math.sin(a) - .006, t - 1.575 + .2 * math.sin(a) + .006, 2.62, 3.03, 'luoi') for a in [i * PI / 10 for i in range(20)]]
def khu_tap():
    """Sàn 10,8 x 7,8 m: xà đơn, xà kép, ghế gập bụng, xoay eo, hai bàn bóng bàn ở x = 2,8."""
    P = [(-5.4, -3.9), (5.4, -3.9), (5.4, 3.9), (-5.4, 3.9)]; lt(P, -.03, .05, 'san_cam'); bo_via(P, .10); [tru(x, 2.7, .05, 0, 2.4, 'nhom') for x in (-4.4, -2.9, -1.4)]; hop(-4.4, -2.9, 2.67, 2.73, 2.3, 2.36, 'inox'); hop(-2.9, -1.4, 2.67, 2.73, 1.95, 2.01, 'inox')
    for x in (-4.3, -3.75): [tru(x, y, .045, 0, 1.4, 'xanh') for y in (-1.3, .7)]; hop(x - .03, x + .03, -1.5, .9, 1.36, 1.42, 'inox')
    for x in (-2.3, -1.2): hop(x - .2, x + .2, -1.5, 0, .45, .52, 'xanh'); [tru(x, y, .05, 0, .45, 'nhom') for y in (-1.3, -.2)]; hop(x - .3, x + .3, .05, .12, .75, .81, 'inox')
    for x in (-4.2, -2.4, -.6): tru(x, -2.9, .07, 0, 1.45, 'cam'); hop(x - .45, x + .45, -2.93, -2.87, 1.4, 1.46, 'inox'); [hop(x + a, x + a + .23, -3.25, -2.55, .22, .27, 'nhom') for a in (-.35, .12)]; hop(x - .3, x + .3, -2.95, -2.85, .24, .30, 'cam')
    for y in (-1.9, 1.7): hop(1.43, 4.17, y - .76, y + .76, .70, .76, 'san_xanh'); hop(1.43, 4.17, y - .012, y + .012, .76, .765, 'vach'); hop(2.785, 2.815, y - .85, y + .85, .76, .91, 'luoi'); [hop(2.8 + k - .1, 2.8 + k + .1, y - .45, y + .45, 0, .70, 'da') for k in (-.9, .9)]
def den_san(x, y): tru(x, y, .09, 0, 7.6, 'nhom'); hop(x - .45, x + .45, y - .12, y + .12, 7.5, 7.68, 'den')
