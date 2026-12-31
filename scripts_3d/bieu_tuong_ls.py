# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Tám công trình thời Pháp thuộc đến 1966 dựng lại theo hiện trạng: UBND TP.HCM, chợ Bến Thành, Nhà hát Thành phố, Nhà thờ Đức Bà, Dinh Độc Lập, Bến Nhà Rồng, Nhà hát Lớn Hà Nội, Ga Đà Lạt.
Mặt bằng theo OpenStreetMap; cao độ và chi tiết đo tỷ lệ trên ảnh chụp công khai (sai số khoảng 5-10%), không phải bản vẽ hiện trạng."""
import random
from hoa_van import *
from canh_quan import *
import nen3d as K_
from bieu_tuong_2 import cn, bon, mai_vn, rong
from bieu_tuong_3 import loft, vien_thuoc, co_vao
from be_mat import cu_hoa
from bieu_tuong_bd import _mau_, dat_, la_, chum, _mat_nguoi, _canh_chim
T = 'trang_co'

# ---------------- dùng chung
def day_(P, R, m, n=8):
    """Ống qua các điểm P với bán kính riêng từng điểm R."""
    P = [Vector(p) for p in P]; k = len(P); V = []; x0 = Vector((0, 1, 0))
    for i, p in enumerate(P):
        d = (P[min(i + 1, k - 1)] - P[max(i - 1, 0)]).normalized(); a = x0 - d * x0.dot(d); a = a.normalized() if a.length > .05 else d.orthogonal().normalized(); b_ = d.cross(a); V += [p + a * R[i] * C_(2 * PI * j / n) + b_ * R[i] * S_(2 * PI * j / n) for j in range(n)]
    khoi(V, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k - 1) for j in range(n)] + [tuple(range(n - 1, -1, -1)), tuple((k - 1) * n + j for j in range(n))], m)
def dau_(x, y, z, r, m, toc=True):
    """Đầu người của tượng: sọ, mũi, cằm, mớ tóc búi. r: nửa chiều cao đầu."""
    bau(x, y, z, r * .74, r * .80, r, m, 14, 10); bau(x, y - r * .74, z - r * .05, r * .14, r * .22, r * .28, m, 6, 5); bau(x, y - r * .45, z - r * .62, r * .42, r * .35, r * .32, m, 8, 6)
    if toc: [bau(x + r * .74 * C_(a), y - r * .05 + r * .5 * abs(C_(a)) * .3, z + r * (.25 + .70 * S_(a)), r * .30, r * .42, r * .28, m, 7, 5) for a in [math.radians(-20 + 220 * i / 8) for i in range(9)]]; bau(x, y + r * .72, z + r * .1, r * .45, r * .40, r * .45, m, 8, 6)
def nguoi_ngoi(x, y, z, h, m, s=1, tay=('gio', 'chong'), khan=False):
    """Tượng ngồi mặc áo choàng, cao h từ chân đến đỉnh đầu; đùi, đầu gối và nếp áo rõ. tay: gio, chong, dui; s: chiều nghiêng."""
    with khung(x, y, 0, z):
        K_.KH.append(K_.KH[-1] @ Matrix.Diagonal((h, h, h, 1)))
        day_([(0, .06, .33), (0, .06, .42), (s * .01, .05, .54), (s * .02, .03, .66), (s * .02, .03, .74), (s * .03, .02, .80)], [.12, .125, .095, .115, .085, .035], m, 14); [bau(s * .02 + e * .055, -.055, .655, .045, .04, .045, m, 8, 6) for e in (-1, 1)]; dau_(s * .04, .0, .895, .078, m)
        R = random.Random(int(h * 100)); CH = [((-.07, .02, .40), (-.12, -.28, .44), (-.10, -.30, .22), (-.13, -.36, .03)), ((.07, .02, .40), (.11, -.24, .40), (.14, -.22, .20), (.17, -.30, .03))]
        for a, b_, c_, d in CH: day_([a, b_, c_, d], [.095, .075, .055, .035], m, 10); bau(d[0], d[1] - .04, .03, .035, .07, .03, m, 7, 5)
        for i in range(6):                       # nếp áo phủ từ hông qua gối xuống chân
            t = .15 + .7 * i / 5; p = [tuple(Vector(CH[0][j]).lerp(Vector(CH[1][j]), t) + Vector((R.uniform(-.012, .012), .02 * R.random(), (.075, .055, 0, .02)[j]))) for j in range(4)]; day_(p, [.03, .032, .030, .034], m, 6)
        for i in range(7): g = PI * i / 6; day_([(.13 * C_(g), .08 + .08 * S_(g), .40), (.20 * C_(g), .06 + .12 * S_(g), .22), (.24 * C_(g), .02 + .14 * S_(g), .02)], [.05, .06, .05], m, 6)
        for e, t in zip((-s, s), tay):
            vai = (s * .02 + e * .115, .03, .745); Q = dict(gio=[vai, (e * .23, -.02, .80), (e * .17, -.03, .95)], chong=[vai, (e * .20, .06, .60), (e * .23, -.02, .46)], dui=[vai, (e * .17, -.03, .60), (e * .08, -.22, .50)], xa=[vai, (e * .25, -.03, .70), (e * .40, -.05, .74)])[t]; day_(Q, [.042, .034, .022], m, 8); bau(*Q[-1], .026, .026, .03, m, 6, 5)
        if khan:                                 # dải khăn phồng hình vỏ sò sau lưng
            for j in range(3): day_([(-s * .02 + (.42 - .05 * j) * C_(a), .14 - .02 * j, .72 + (.40 - .05 * j) * S_(a)) for a in [math.radians(12 + 190 * i / 16) for i in range(17)]], [.022 + .02 * S_(PI * i / 16) for i in range(17)], m, 6)
            for i in range(14): a, b_ = [math.radians(8 + 200 * (i + e) / 14) for e in (0, 1)]; k0, k1 = [.05 + .17 * S_(PI * (i + e) / 14) for e in (0, 1)]; f = lambda t, k: (-s * .02 + (.42 - k) * C_(t), .72 + (.40 - k) * S_(t)); P = [f(a, k0), f(a, 0), f(b_, 0), f(b_, k1)]; ban(P, .10, .16, m) if False else khoi([(q[0], y_, q[1]) for y_ in (.10, .17) for q in P], [(0, 1, 2, 3), (3, 2, 1, 0), (4, 5, 6, 7), (7, 6, 5, 4), (0, 3, 7, 4), (4, 7, 3, 0)], m)
            day_([(s * .30, .05, .30), (s * .42, .10, .55), (s * .40, .13, .80)], [.05, .04, .025], m, 7); day_([(-s * .38, .12, .70), (-s * .30, .05, .52), (-s * .16, .02, .42)], [.03, .045, .05], m, 7)
        K_.KH.pop()
def nguoi_dung(x, y, z, h, m, tay=('gio', 'xuoi'), goc=0, nghieng=.03, ao=True):
    """Tượng đứng, trọng tâm dồn một chân, áo choàng rủ nhiều nếp; tay riêng từng bên: gio, xuoi, do, xa, ngang."""
    with khung(x, y, goc, z):
        K_.KH.append(K_.KH[-1] @ Matrix.Diagonal((h, h, h, 1))); k = nghieng; day_([(k, 0, .50), (k, 0, .56), (.5 * k, -.005, .64), (0, 0, .73), (-.3 * k, 0, .80), (-.4 * k, 0, .845)], [.092, .090, .068, .088, .070, .030], m, 14); [bau(e * .045, -.07, .735, .036, .034, .036, m, 8, 6) for e in (-1, 1)]; dau_(-.4 * k, -.005, .925, .062, m); R = random.Random(int(h * 77))
        for e, g in ((-1, .02), (1, -.06)): day_([(k + e * .05, 0, .52), (e * .06, g, .29), (e * .065, g * .4, .05)], [.072, .052, .032], m, 9); bau(e * .07, g * .4 - .035, .02, .03, .065, .022, m, 7, 5)
        if ao:
            for i in range(24): a = 2 * PI * (i + R.uniform(-.25, .25)) / 24; r0, r1 = .094 + .008 * R.random(), .125 + .045 * R.random(); day_([(k + r0 * C_(a), r0 * .8 * S_(a), .55), (.4 * k + (r0 + .025) * C_(a + .1), (r0 + .03) * .85 * S_(a + .1), .32), (r1 * C_(a + .22), r1 * .85 * S_(a + .22), .015)], [.016, .022, .027], m, 6)
            day_([(-.02, -.09, .56), (.03, -.13, .40), (-.05, -.15, .22), (.04, -.15, .05)], [.03, .035, .03, .03], m, 7); day_([(-.085, -.02, .80), (0, -.10, .66), (.10, -.06, .53), (.09, .05, .50)], [.028, .032, .035, .03], m, 6)
        for e, t in zip((-1, 1), tay):
            v = (e * .100, 0, .800); Q = dict(gio=[v, (e * .175, -.02, .88), (e * .15, -.03, 1.02)], xuoi=[v, (e * .150, 0, .66), (e * .145, -.05, .52)], do=[v, (e * .185, -.01, .86), (e * .10, -.02, .985)], xa=[v, (e * .21, -.03, .76), (e * .34, -.05, .80)], ngang=[v, (e * .165, -.03, .69), (e * .05, -.13, .66)])[t]; day_(Q, [.036, .028, .018], m, 8); bau(*Q[-1], .021, .021, .026, m, 6, 5)
        K_.KH.pop()
def cung_gay(w, w2, cao, day_v, m, nen, ra=.8, y=0):
    """Hồi cung tròn đứt đoạn trên chân z = 0: nửa rộng w, chừa giữa +-w2, vành trắng dày day_v."""
    R = (w * w + cao * cao) / (2 * cao); zc = cao - R; a0 = math.degrees(math.asin(min(1, -zc / R))); a1 = math.degrees(math.acos(w2 / R))
    for s in (-1, 1):
        a, b_ = (a0, a1) if s > 0 else (180 - a1, 180 - a0); vanh_dung(0, zc, R - day_v * .45, R, y - ra, y + .3, m, a, b_, 14); vanh_dung(0, zc, R - day_v, R - day_v * .45, y - ra * .72, y + .3, m, a, b_, 14)
        P = [((R - day_v) * C_(math.radians(a + (b_ - a) * i / 14)), zc + (R - day_v) * S_(math.radians(a + (b_ - a) * i / 14))) for i in range(15)]; P = [p for p in P if p[1] > .02]; e = [(s * w2, .0), (s * (w - day_v), .0)]; ban((e + P) if s > 0 else (P + [e[1], e[0]]), y - ra * .32, y + .2, nen)
def bau_dinh(x, y, z, h, m): tien(x, y, [(h * .17, 0 + z), (h * .17, z + h * .12), (h * .08, z + h * .2), (h * .20, z + h * .42), (h * .22, z + h * .55), (h * .10, z + h * .72), (h * .13, z + h * .78), (h * .03, z + h)], m, 12)
def chum_la(w, h, m, R, y=-.06):
    """Chùm phù điêu treo: khiên, cuộn lá hai bên, trái rủ nhọn xuống; gốc ở tâm cạnh trên."""
    bau(0, y - .04, -h * .30, w * .10, .12, h * .22, m, 12, 8); [la_(0, -h * .28, h * .34, w * .09, PI / 2 + e * .5, y - .08, m) for e in (-2, -1, 0, 1, 2)]
    for s in (-1, 1):
        cuon(s * w * .20, -h * .26, h * .20, m, s, 2.6, y - .06, .20); cuon(s * w * .37, -h * .36, h * .19, m, -s, .4, y - .05, .20); cuon(s * w * .33, -h * .10, h * .11, m, s, 1.0, y - .04, .2)
        [la_(s * w * (.10 + .055 * i), -h * (.44 + .03 * (i % 2)), h * .24, w * .06, -PI / 2 + s * (.9 - .1 * i), y - .03, m) for i in range(7)]
    [la_(s * w * (.08 + .40 * R.random()), -h * (.08 + .42 * R.random()), h * .22, w * .055, R.uniform(0, 6.2), y - .015, m) for s in (-1, 1) for _ in range(16)]; hop(-w * .5, w * .5, y + .02, .02, -h * .05, 0, m); chum(0, -h * .58, w * .09, 16, R, y - .05, m); [bau(R.uniform(-1, 1) * w * .05 * (1 - i / 9), y - .06, -h * (.62 + .042 * i), w * .030, .06, w * .032, m, 6, 5) for i in range(9)]
def chum_dai(w, h, m, R, y=-.05):
    """Dải phù điêu treo dọc: đầu gù, hoa trái thon dần."""
    hop(-w * .5, w * .5, y - .06, .02, -h * .07, 0, m); cuon(-w * .22, -h * .15, w * .24, m, -1, 2.4, y - .08, .2); cuon(w * .22, -h * .15, w * .24, m, 1, 2.4, y - .08, .2)
    n = 8
    for i in range(n): t = i / (n - 1); r = w * (.40 - .28 * t); chum(0, -h * (.26 + .66 * t), r * .8, 5, R, y - .03, m); [la_(s * r * .3, -h * (.22 + .66 * t), r * 1.2, r * .55, -PI / 2 + s * .75, y - .01, m) for s in (-1, 1)]
    bau(0, y, -h * .97, w * .07, .05, h * .035, m, 7, 5)
def cua_ho(x, z, w, h, vom=1.0, day=.45, **k): return dict(x=x, z=z, w=w, h=h, vom=vom, kieu='ho', day=day, **k)
def nguoi_xa(): pass

def nha_pho_them(k, HANG, cao=(9, 22), hat=3):
    """Dãy nhà phố minh họa ở chỗ bản đồ còn trống. HANG = [(x0, y0, x1, y1)] tim mặt tiền; bỏ căn nào chạm nhà hoặc đường có trong OpenStreetMap."""
    if os.environ.get('TRONG') == '1': return
    import bieu_tuong as B
    KH2 = B.KHU.get(k, 'trung_tam'); (u, v), g, l = B.DAT[k]; g = math.radians(-g); q = lambda x, y: ((x - u) * C_(g) - (y - v) * S_(g), (x - u) * S_(g) + (y - v) * C_(g) + l); NH = [[q(*p) for p in e['bao']] for e in B.D['quanh'][KH2]]; DG = [([q(*p) for p in e['p']], e['w']) for e in B.D['duong'][KH2]]; R = random.Random(hat); i = 0
    for x0, y0, x1, y1 in HANG:
        L = math.hypot(x1 - x0, y1 - y0); a = math.degrees(math.atan2(y1 - y0, x1 - x0)); t = 0
        with khung(x0, y0, a):
            while t < L - 3.5:
                w = R.uniform(3.8, 6.5); d = R.uniform(12, 17); P = cn(t, t + w, 0, d); W = [(x0 + C_(math.radians(a)) * px - S_(math.radians(a)) * py, y0 + S_(math.radians(a)) * px + C_(math.radians(a)) * py) for px, py in P + [(t + w / 2, d / 2)]]; i += 1
                if not any(trong(N, *p) for N in NH for p in W) and not any(trong(W[:4], *p) for N in NH for p in N) and all(cach_duong(p, S, b_) for S, b_ in DG for p in W): h = R.uniform(*cao); B.nha_gan(P, h, i); R.random() < .4 and mai_hoi(t + .2, t + w - .2, .4, d - .4, h, 1.6, 'mai_ngoi', .1)
                t += w + .06
def cach_duong(p, S, w):
    for (a, b_), (c_, d) in zip(S, S[1:]):
        L2 = (c_ - a) ** 2 + (d - b_) ** 2 or 1; t = max(0, min(1, ((p[0] - a) * (c_ - a) + (p[1] - b_) * (d - b_)) / L2))
        if math.hypot(p[0] - a - t * (c_ - a), p[1] - b_ - t * (d - b_)) < w / 2 + 2.6: return False
    return True

# ---------------- dấu vết sự sống: xe máy dựng, lá rụng, đèn, người có việc
def _xe_may(son):
    """Xe tay ga dựng chân chống, dài 1,9 m, đầu quay về +x; không nhãn hiệu."""
    C = 'den_nhua'
    for x in (-.62, .64):
        K_.KH.append(K_.KH[-1] @ Matrix.Translation((x, 0, .265))); ong([(.215 * C_(2 * PI * i / 20), 0, .215 * S_(2 * PI * i / 20)) for i in range(21)], .050, .050, C, 8); vanh_dung(0, 0, .03, .15, -.03, .03, 'chi', n=16); K_.KH.pop()
    m = son; V = [(-.95, .74, .11), (-.72, .66, .17), (-.42, .58, .20), (-.12, .42, .20), (.05, .33, .19)]; k = 10; P = []
    for x, z, w in V: P += [(x, w * C_(2 * PI * j / k), z + .17 * S_(2 * PI * j / k) * (1 if x < -.2 else .6)) for j in range(k)]
    khoi(P, [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j)[::-1] for i in range(len(V) - 1) for j in range(k)] + [tuple(range(k)), tuple((len(V) - 1) * k + j for j in range(k))[::-1]], m)
    day_([(-.88, 0, .84), (-.50, 0, .82), (-.08, 0, .78)], [.12, .15, .10], C, 10); hop(-.05, .42, -.17, .17, .25, .33, C); khoi([(.36, -.20, .30), (.36, .20, .30), (.62, .17, .98), (.62, -.17, .98), (.46, -.20, .28), (.46, .20, .28), (.72, .12, .96), (.72, -.12, .96)], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m); bau(.70, 0, .92, .13, .14, .13, m, 10, 7); bau(.80, 0, .93, .05, .09, .06, 'nh_trang', 8, 5)
    ong([(.55, -.33, 1.04), (.62, 0, 1.02), (.55, .33, 1.04)], .022, .022, C, 6); [(ong([(.60, s * .20, 1.02), (.66, s * .30, 1.25)], .008, .008, 'chi', 4), bau(.67, s * .32, 1.29, .015, .07, .045, C, 7, 5)) for s in (-1, 1)]; day_([(.52, 0, .48), (.70, 0, .55), (.88, 0, .42)], [.06, .09, .05], m, 8); ong([(-.30, .16, .30), (-.80, .19, .42)], .045, .055, 'chi', 7); ong([(-.2, -.12, .28), (-.28, -.34, .02)], .012, .012, 'chi', 5); bau(-.97, 0, .72, .03, .08, .04, 'co_do', 7, 5)
def xe_may_dung(x, y, goc=0, i=0, z=0):
    M.setdefault('xm_do', vl('xm_do', (.36, .02, .02), .25)); M.setdefault('xm_xanh', vl('xm_xanh', (.02, .06, .20), .25)); M.setdefault('xm_trang', vl('xm_trang', (.68, .68, .66), .25)); M.setdefault('xm_den', vl('xm_den', (.02, .02, .022), .2)); [M[k].__setitem__('be_mat', 'khong') for k in ('xm_do', 'xm_xanh', 'xm_trang', 'xm_den')]; son = ('xm_den', 'xm_do', 'xm_trang', 'xm_xanh')[i % 4]
    with khung(x, y, goc, z): dat_(_mau_('xe_' + son, lambda: _xe_may(son)), 0, 0, 0)
def hang_xe_may(x0, y0, n, buoc=.62, huong=0, xe=90, hat=1, z=0):
    R = random.Random(hat); a = math.radians(huong); [xe_may_dung(x0 + buoc * i * C_(a), y0 + buoc * i * S_(a), xe + R.uniform(-7, 7), R.randrange(4), z) for i in range(n)]
def la_rung(x0, x1, y0, y1, n, z=.02, hat=1, m=('la_kho', 'la_uom')):
    """Lá khô rơi thưa trên mặt sân."""
    M.setdefault('la_kho', vl('la_kho', (.20, .10, .035), .8)); M.setdefault('la_uom', vl('la_uom', (.36, .24, .045), .8)); R = random.Random(hat)
    for i in range(n): x, y, g, k = R.uniform(x0, x1), R.uniform(y0, y1), R.uniform(0, 6.3), R.uniform(.05, .11); u, v = (C_(g) * k, S_(g) * k), (-S_(g) * k * .4, C_(g) * k * .4); khoi([(x - u[0], y - u[1], z + .006), (x + v[0], y + v[1], z + .02), (x + u[0], y + u[1], z + .012), (x - v[0], y - v[1], z + .004)], [(0, 3, 2, 1), (0, 1, 2, 3)], m[i % len(m)])
def den_hat(x, y, z, nhin, W, mau=(1, .72, .42), co=.5, goc=70):
    """Đèn rọi thật (spot) hướng tới điểm nhin."""
    l = bpy.data.lights.new('ls_den', 'SPOT'); l.energy = W; l.color = mau; l.spot_size = math.radians(goc); l.spot_blend = .8; l.shadow_soft_size = co; o = bpy.data.objects.new('ls_den', l); K_.sc.collection.objects.link(o); p, q = K_.KH[-1] @ Vector((x, y, z)), K_.KH[-1] @ Vector(nhin); o.location = p; o.rotation_euler = (q - p).to_track_quat('-Z', 'Y').to_euler(); return o
def den_toa(x, y, z, W, mau=(1, .70, .40), co=.3):
    l = bpy.data.lights.new('ls_den', 'POINT'); l.energy = W; l.color = mau; l.shadow_soft_size = co; o = bpy.data.objects.new('ls_den', l); K_.sc.collection.objects.link(o); o.location = K_.KH[-1] @ Vector((x, y, z)); return o
def dat_nguoi(DS):
    """DS = [(mã, x, y, điểm nhìn hoặc góc)]; 'nhom:fcg' là nhóm trò chuyện."""
    from xep_nguoi import nguoi, nhom, ngoi
    for ma, x, y, g, *z in DS:
        z = z[0] if z else None
        if ma.startswith('nhom:'): nhom(ma[5:], x, y, goc=g or 0, z=z)
        elif ma.startswith('ngoi:'): ngoi(ma[5:], x, y, g[0], g[1])
        else: nguoi(ma, x, y, nhin=g, z=z) if isinstance(g, tuple) else nguoi(ma, x, y, g, z)

# >>> dong
# ---------------- sinh khí: đám đông có việc, xe máy chạy, xích lô, va li
DI_ = ('hk01', 'hk02', 'hk03', 'hk10', 'hk12', 'hk01', 'hk02', 'hk03', 'hk10', 'hk12', 'hk07', 't', 'u', 'a', 'b'); DUNG_ = ('hk04', 'hk05', 'hk06', 'hk09', 'hk11', 'hk04', 'hk09', 'hk11', 'hk08', 'g', 'o', 'j', 'k'); _CHO = []
def _cach_ra(x, y, d):
    if any((x - a) ** 2 + (y - b_) ** 2 < d * d for a, b_ in _CHO): return False
    _CHO.append((x, y)); return True
def dong_nguoi(VUNG, hat=1, may=None, tranh=()):
    """VUNG = [(x0, x1, y0, y1, số nhóm, đích)]: đích là điểm đi tới, 'doc' là đi dọc trục x hai chiều, None là đứng chuyện trò. tranh: [(x, y, r)] chỗ dành cho nhân vật chính."""
    from xep_nguoi import nguoi; R = random.Random(hat)
    for x0, x1, y0, y1, n, dich in VUNG:
        dat_, thu = 0, 0
        while dat_ < n and thu < n * 12:
            thu += 1; x, y = R.uniform(x0, x1), R.uniform(y0, y1)
            if may and math.hypot(x - may[0], y - may[1]) < 10 or any(math.hypot(x - a, y - b_) < c_ for a, b_, c_ in tranh) or not _cach_ra(x, y, 1.9): continue
            dat_ += 1; k = R.choice((1, 2, 2, 3, 3, 4) if dich is None else (1, 1, 2, 2, 3))
            if dich is None and k > 1: g0 = R.uniform(0, 6.3); r = .32 + .13 * k; [nguoi(m_, x + r * C_(g0 + 2 * PI * i / k), y + r * S_(g0 + 2 * PI * i / k), nhin=(x, y)) for i, m_ in enumerate(R.sample(sorted(set(DUNG_)), k))]
            else:
                g = R.uniform(0, 360) if dich is None else R.choice((90, -90)) + R.uniform(-8, 8) if dich == 'doc' else math.degrees(math.atan2(dich[0] - x, y - dich[1])); a = math.radians(g); NH = R.sample(sorted(set(DI_)), k)
                for i in range(k): e = (i % 2) * .68; l = (i // 2) * .9 + R.uniform(-.15, .15); nguoi(NH[i], x + e * C_(a) - l * S_(a), y + e * S_(a) + l * C_(a), g + R.uniform(-7, 7))
def xe_chay(x, y, goc, i=0, z=0, hai=False):
    """Xe tay ga đang chạy, có người lái đội mũ bảo hiểm, ngồi hai người nếu hai."""
    from xe_hai_banh import xe_ga; from xep_nguoi import nguoi
    xe_ga(x, y, goc, ('den', 'do', 'trang', 'xanh', 'bac', 'kem')[i % 6], z); a = math.radians(goc); M.setdefault('mu_1', vl('mu_1', (.62, .62, .58), .3)); M.setdefault('mu_2', vl('mu_2', (.05, .12, .32), .3)); M.setdefault('mu_3', vl('mu_3', (.45, .04, .03), .3))
    for j, d in enumerate((-.10, -.52)[:2 if hai else 1]):
        o = nguoi('hir'[(i + j * 2) % 3], x + d * C_(a), y + d * S_(a), goc + 90, z=z + .33, s=1.0)
        if o: V = [v.co for v in o.data.vertices]; h = max(v.z for v in V); T_ = [v for v in V if v.z > h - .10]; q = o.matrix_world @ Vector((sum(v.x for v in T_) / len(T_), sum(v.y for v in T_) / len(T_), h - .085)); q = K_.KH[-1].inverted() @ q; bau(q.x, q.y, q.z, .135, .135, .125, 'mu_%d' % (1 + (i + j) % 3), 14, 9)
def dong_xe(DS, hat=1, z=0):
    """DS = [(x0, x1, y, hướng, số xe)]: xe máy chạy rải trên làn."""
    R = random.Random(hat); [xe_chay(x0 + (x1 - x0) * (i + R.uniform(.15, .85)) / n, y + R.uniform(-.7, .7), g + R.uniform(-4, 4), R.randrange(6), z, R.random() < .35) for x0, x1, y, g, n in DS for i in range(n)]
def bai_xe_(*a, **k): from xe_hai_banh import bai_xe, _vl; _vl('trang'); bai_xe(*a, **k)
def xich_lo_(x, y, goc=0, z=0): from xe_hai_banh import xich_lo, _vl; _vl('trang'); xich_lo(x, y, goc, z)
def va_li(x, y, goc=0, m='mu_2', z=0):
    M.setdefault('mu_2', vl('mu_2', (.05, .12, .32), .3)); M.setdefault('mu_3', vl('mu_3', (.45, .04, .03), .3)); M.setdefault('mu_1', vl('mu_1', (.62, .62, .58), .3))
    with khung(x, y, goc, z): hop(-.21, .21, -.12, .12, .05, .66, m); [hop(-.215, .215, e - .008, e + .008, .10, .62, 'den_nhua') for e in (-.05, .05)]; [ong([(e, .10, .64), (e, .10, 1.02)], .010, .010, 'chi', 5) for e in (-.12, .12)]; ong([(-.12, .10, 1.02), (.12, .10, 1.02)], .014, .014, 'den_nhua', 6); [bau(e, f, .03, .03, .03, .03, 'den_nhua', 6, 4) for e in (-.17, .17) for f in (-.08, .08)]
# <<< dong
# ---------------- 1. Trụ sở UBND TP. Hồ Chí Minh
UG, UT, UN = 'ub_kem', T, 'ub_chan'
def vat_lieu_ubnd():
    M.update(ub_kem=nhieu('v_ubk', (.80, .515, .205), (.84, .555, .240), .35, .8), ub_chan=nhieu('v_ubc', (.105, .068, .055), (.135, .090, .072), .7, .85), ub_chop=vl('ub_chop', (.085, .110, .065), .55), ub_chop_dam=vl('ub_chop_dam', (.030, .040, .024), .7), ub_sat=vl('ub_sat', (.17, .20, .165), .45, .3), ub_ngoi=nhieu('v_ubn', (.47, .085, .030), (.56, .125, .048), 1.6, .85), ub_ket=vl('ub_ket', (.30, .30, .31), .8), ub_da=nhieu('v_ubd', (.30, .295, .29), (.38, .375, .365), 1.2, .8), ub_trong=nhieu('v_ubt', (.36, .235, .10), (.42, .28, .125), .5, .85), ub_san=gach_lat('ub_san', (.085, .083, .082), (.115, .112, .110), (.05, .05, .05), .6, .3, .75, .5), ub_vay=nhieu('v_uby', (.36, .37, .37), (.46, .47, .46), 2.5, .8))
    hang_ngoi('ub_ngoi', .15)
    for k in ('ub_kem', 'ub_chan', 'ub_ngoi', 'ub_vay'): M[k]['be_mat'] = 'vua'
    M['ub_da']['be_mat'] = 'da'; M['ub_san']['be_mat'] = 'gach'
    cu_hoa('ub_kem', .05, .22, 0, 0, .05, .18, .1); cu_hoa('ub_chan', .10, .3, 0, 0, .1, .3, .1); cu_hoa('ub_ngoi', .10, .30, 0, 0, 0, .35, .1, .9); cu_hoa('ub_vay', .25, .5, 0, 0, 0, .3, .1, .9)      # vừa tu bổ, vệt mưa rất nhẹ dưới gờ
def _cong_sat(w=1.87, h=3.95):
    """Cánh cổng sắt uốn Art Nouveau, gốc ở tâm chân."""
    m = 'ub_sat'; r = w / 2; zc = h - r; hop(-r, r, -.03, .03, 0, .72, m); [hop(e - .30, e + .30, -.06, .0, .12, .60, m) for e in (-r / 2, r / 2)]; [hop(-r, r, -.045, .045, z, z + .06, m) for z in (.70, .86, 2.55)]; hop(-.035, .035, -.05, .05, 0, h - .02, m); vanh_dung(0, zc, r - .07, r, -.04, .04, m, 0, 180, 20); [hop(e - .04, e + .04, -.04, .04, 0, zc, m) for e in (-r + .04, r - .04)]
    vanh_dung(0, zc - .05, .36, .40, -.05, .02, m, n=26); vanh_dung(0, zc - .05, .22, .25, -.05, .02, m, n=22)
    for s in (-1, 1):
        [ong([(s * (.10 + .115 * i), 0, .9), (s * (.10 + .115 * i), 0, 2.5)], .012, .012, m, 5) for i in range(7)]; [cuon(s * .24, 1.05 + .5 * i, .19, m, s * (-1) ** i, .5, 0, .11) for i in range(3)]; [cuon(s * .66, 1.25 + .5 * i, .20, m, -s * (-1) ** i, 2.0, 0, .11) for i in range(3)]
        ong([(s * .05, 0, 2.6), (s * .35, 0, 2.72), (s * .62, 0, 3.0), (s * .60, 0, 3.35), (s * .36, 0, 3.55), (s * .12, 0, 3.72)], .022, .014, m, 6); [cuon(s * a, b_, c_, m, s * d, g, 0, .11) for a, b_, c_, d, g in ((.66, 2.80, .15, 1, 2), (.30, 2.85, .15, -1, 1), (.60, 3.30, .16, -1, .6), (.24, 3.62, .12, 1, 1.5), (.74, 3.05, .10, 1, 0))]; [ong([(s * .1 * i, 0, 2.6), (s * .16 * i, 0, zc + math.sqrt(max(0, (r - .1) ** 2 - (.16 * i) ** 2)))], .009, .009, m, 4) for i in range(1, 5)]
def _nhip_canh(p=3.0, h2=1.0):
    """Một nhịp cửa của cánh nhà, tâm x = 0: cửa vòm thoải hai tầng, chớp gỗ xanh rêu, hai ô trắng dưới bậu."""
    C = [dict(x=0, z=2.05, w=1.45, h=2.85, vom=.32, day=.30, go='ub_chop'), dict(x=0, z=8.35, w=1.45, h=2.85, vom=.32, day=.30, go='ub_chop')]; mat_dung((-p / 2, p / 2, .95, 13.4), C, UG)
    for z in (2.05, 8.35): vien(0, z, 1.45, 2.85, .32, .13, .05, UG, False); hop(-.92, .92, -.16, .02, z - .12, z, UG); [hop(s * .38 - .33, s * .38 + .33, -.035, .02, z - .62, z - .22, UT) for s in (-1, 1)]; hop(-.13, .13, -.10, .02, z + 2.80, z + 3.12, UT)
def _tru_canh():
    """Trụ dẹt trắng hai tầng giữa các nhịp cánh nhà."""
    hop(-.29, .29, -.16, .02, .95, 6.35, UT); hop(-.36, .36, -.22, .02, 6.10, 6.38, UT); hop(-.27, .27, -.15, .02, 7.55, 11.55, UT); hop(-.33, .33, -.20, .02, 7.35, 7.80, UT); hop(-.36, .36, -.22, .02, 11.95, 12.12, UT); [cuon(s * .17, 11.80, .11, UT, s, 2.3, -.17, .2) for s in (-1, 1)]; [la_(.13 * e, 11.50, .30, .13, PI / 2 - .2 * e, -.14, UT) for e in (-1, 0, 1)]; hop(-.30, .30, -.20, .02, 12.12, 13.0, UT)
def dai_ub(P, kin=False, ra=0):
    """Gờ sàn lầu và bộ mái của cánh nhà."""
    phao(P, [(0, 6.38), (.12, 6.38), (.16, 6.62), (.30, 6.66), (.30, 6.80), (0, 6.80)], UG, kin); phao(P, [(0, 6.80), (.42, 6.92), (.46, 7.06), (.46, 7.14), (0, 7.14)], UT, kin); phao(P, go_(7.14, .20, .10), UG, kin)
    phao(P, go_(12.12, .30, .10), UT, kin); phao(P, [(0, 12.95), (.16, 12.98), (.20, 13.14), (.52, 13.20), (.56, 13.38), (.62, 13.46), (.62, 13.54), (0, 13.54)], UG, kin); phao(P, go_(13.54, .06, .66), UT, kin)
def ubnd():
    """Trụ sở UBND TP. Hồ Chí Minh: khối giữa phẳng năm nhịp vòm, hai lầu mái ngói, nhóm tượng trên hồi cung đứt đoạn, tháp đồng hồ có sàn vọng, hai cánh dài."""
    vat_lieu_ubnd(); G, X, p = UG, 7.0, 2.85; SF, SL_ = .95, 7.10; R = random.Random(12); q5 = [p * i for i in (-2, -1, 0, 1, 2)]
    GAR = _mau_('ub_gar', lambda: chum_la(2.05, 1.35, UT, random.Random(4))); CON = _mau_('ub_con', lambda: chum_dai(.86, 1.95, UT, random.Random(5))); TREO = _mau_('ub_treo', lambda: chum_dai(1.0, 2.9, UT, random.Random(6))); HAT = _mau_('ub_hat', lambda: chum_dai(.36, .85, UT, random.Random(7))); CONG = _mau_('ub_cong', _cong_sat); COT = _mau_('ub_cot', lambda: cot(0, 0, 0, 4.85, .27, UT)); COT2 = _mau_('ub_cot2', lambda: cot(0, 0, 0, 4.85, .32, UT))
    HOA = _mau_('ub_hoa', lambda: (vanh_dung(0, 0, .15, .21, -.10, .02, UT, n=18), bau(0, -.05, 0, .13, .08, .13, UT, 10, 6), [la_(0, 0, .17, .09, 2 * PI * i / 8, -.08, UT) for i in range(8)]))
    NHIP = _mau_('ub_nhip', _nhip_canh); TRU = _mau_('ub_tru', _tru_canh)
    # ---- hai cánh gần, mỗi bên từ lầu ra: một nhịp cửa, cụm cổng lớn kẹp cột, bốn nhịp cửa
    for s in (-1, 1):
        with khung(X + s * 13.8, .9):
            K_.KH.append(K_.KH[-1] @ Matrix.Diagonal((1, 1, 1, 1))); f = lambda u: s * u; L = 22.0
            for u in (1.55, 11.65, 14.60, 17.55, 20.50): dat_(NHIP, f(u), 0, 0, (.983, 1, 1))
            for u in (10.17, 13.12, 16.07, 19.02, 21.75): dat_(TRU, f(u), 0, 0)
            a, b_ = sorted((f(3.02), f(10.18))); c_ = f(6.6)            # cụm cổng
            mat_dung((a, b_, .95, 13.4), [dict(x=c_, z=.95, w=2.7, h=4.35, vom=.18, kieu='toi', day=.5)] + [dict(x=c_ + e * 2.45, z=8.0, w=.95, h=3.05, vom=.35, day=.3, go='ub_chop') for e in (-1, 1)] + [dict(x=c_, z=8.35, w=1.75, h=2.85, vom=.32, day=.3, go='ub_chop')], G); vien(c_, .95, 2.7, 4.35, .18, .20, .08, G, False); hop(c_ - 1.35, c_ + 1.35, .30, .36, .95, 4.3, 'ub_chop'); [hop(c_ + e * .68 - .5, c_ + e * .68 + .5, .24, .31, z0, z1, 'ub_sat') for e in (-1, 1) for z0, z1 in ((1.15, 2.0), (2.2, 4.1))]
            dat_(GAR, c_, -.05, 6.35, .72); [hop(c_ + e * .42 - .36, c_ + e * .42 + .36, -.035, .02, 7.7, 8.1, UT) for e in (-1, 1)]
            for e in (-1, 1):                    # cặp cột có đai, bệ, mái đón có khiên
                k = c_ + e * 2.45; hop(k - 1.12, k + 1.12, -1.0, .02, 0, 1.15, G); hop(k - 1.18, k + 1.18, -1.06, .02, 1.15, 1.30, UT)
                for w in (-.72, .72): tien(k + w, -.55, [(.30, 1.3), (.30, 1.45), (.23, 1.5)] + [q_ for i in range(5) for q_ in ((.215, 1.55 + .86 * i), (.215, 1.98 + .86 * i), (.27, 1.99 + .86 * i), (.27, 2.38 + .86 * i))] + [(.22, 5.82), (.30, 5.95), (.33, 6.1)], UT, 18); hop(k + w - .34, k + w + .34, -.90, .02, 6.08, 6.22, UT); hop(k + w - .28, k + w + .28, -.14, .02, 1.3, 6.1, G); hop(k + w - .26, k + w + .26, -.15, .02, 7.5, 12.1, UT); hop(k + w - .35, k + w + .35, -.22, .02, 11.95, 12.12, UT); [cuon(k + w + d * .16, 11.80, .10, UT, d, 2.3, -.17, .2) for d in (-1, 1)]
                Q = [(k - 1.1, .02), (k - 1.1, -.92), (k + 1.1, -.92), (k + 1.1, .02)]; phao(Q, [(0, 6.22), (.06, 6.22), (.06, 6.85), (.34, 6.95), (.38, 7.12), (0, 7.12)], G, False); lt(Q, 6.2, 7.13, G); phao([(k - 1.0, .02), (k - 1.0, -.82), (k + 1.0, -.82), (k + 1.0, .02)], go_(7.13, .72, .02), G, False); lt([(k - .98, .02), (k - .98, -.80), (k + .98, -.80), (k + .98, .02)], 7.1, 7.85, G); phao([(k - 1.0, .02), (k - 1.0, -.82), (k + 1.0, -.82), (k + 1.0, .02)], go_(7.85, .10, .10), UT, False); dat_(GAR, k, -.92, 7.72, .56)
            hop(*sorted((f(.02), f(L))), -.10, .02, 0, .95, UN); hop(*sorted((f(.02), f(L))), -.14, .02, .95, 1.05, UN)
            Q = [(f(0), 0), (f(L), 0), (f(L), 12)] if s > 0 else [(f(L), 12), (f(L), 0), (f(0), 0)]; dai_ub(Q); phao(Q, go_(13.6, .85, -.12), G, False)
            for u in (3.05, 5.2, 8.0, 10.17, 13.12, 16.07, 19.02, 21.75): hop(f(u) - .26, f(u) + .26, .02, .34, 13.5, 14.62, UT)
            for u, w in zip((1.6, 4.1, 6.6, 9.1, 11.65, 14.6, 17.55, 20.4), (.95, .7, 1.0, .7, 1.05, 1.05, 1.05, .9)): [hop(f(u) + w * t - .10, f(u) + w * t + .10, .09, .13, 13.78, 14.16, 'ub_vay') for t in (-.75, -.45, -.15, .15, .45, .75)]
            phao(Q, go_(14.42, .12, -.04), UT, False); bau_dinh(f(21.75), .2, 14.62, .9, UT); tru_x = f(L)
            with khung(f(L), 6, 90 * s): mat_dung((-6, 6, 0, 14.4), [dict(x=x, z=z, w=1.35, h=2.7, vom=.3, day=.3, go='ub_chop') for x in (-3.4, 0, 3.4) for z in (2.05, 8.35)], G)
            tam(cn(*sorted((f(0), f(L))), 0, 14.4), [], 12, G, True); lt(cn(*sorted((f(.5), f(L - .4))), .5, 11.8), 13.2, 13.7, 'ub_da'); lt(cn(*sorted((f(.6), f(L - .5))), .7, 11.4), .1, 13.0, 'toi_')
            x0, x1 = sorted((f(1.0), f(18.4))); mai_hoi(x0, x1, .9, 11.4, 13.8, 3.5, 'ub_ngoi', .05, 4.2, UT); K_.KH.pop()
    # ---- hai cánh xa, thấp hơn
    NX = _mau_('ub_nx', lambda: (mat_dung((-1.6, 1.6, 0, 11.0), [dict(x=0, z=1.55, w=1.35, h=2.7, vom=.3, day=.3, go='ub_chop'), dict(x=0, z=6.65, w=1.35, h=2.55, vom=.3, day=.3, go='ub_chop')], G), hop(-1.6, 1.6, -.1, .02, 0, .8, UN), [vien(0, z, 1.35, h, .3, .12, .05, G, False) for z, h in ((1.55, 2.7), (6.65, 2.55))], [hop(e * 1.6 - .2 if e > 0 else -1.6, e * 1.6 if e > 0 else -1.4, -.13, .02, a, b_, UT) for e in (-1, 1) for a, b_ in ((.8, 5.1), (5.75, 9.5))], hop(-1.6, 1.6, -.2, .02, 5.2, 5.6, UT), hop(-1.6, 1.6, -.12, .02, 9.5, 9.75, UT), hop(-1.6, 1.6, -.30, .02, 10.2, 10.4, G), hop(-1.6, 1.6, -.48, .02, 10.4, 10.62, UT)))
    for x0, x1, s in ((-99.4, X - 35.8, -1), (X + 35.8, 99.4, 1)):
        n = round((x1 - x0) / 3.2); b_ = (x1 - x0) / n
        with khung(0, 2.6): [dat_(NX, x0 + b_ * (i + .5), 0, 0, (b_ / 3.2, 1, 1)) for i in range(n)]; mai_hoi(x0, x1, 0, 12, 10.9, 3.6, 'ub_ngoi', .1); lt(cn(x0 + .8, x1 - .8, .8, 11.6), .1, 10.6, 'toi_'); [hop(q - .02, q + .02, 0, 12, 0, 11.0, G) for q in (x0, x1)]; tam(cn(x0, x1, 0, 11), [], 12, G, True)
    hop(-60, 74, 30, 42, 0, 12.6, G); mai_hoi(-60, 74, 30, 42, 12.7, 3.4, 'ub_ngoi', .2); [hop(-59 + 3.3 * i - .9, -59 + 3.3 * i + .9, 29.9, 30.05, 8.6, 10.8, 'ub_chop') for i in range(41)]
    with khung(X, 0):
        # ---- hai lầu bên
        h, yl = 3.45, -1.35
        for s in (-1, 1):
            with khung(s * 10.35, yl):
                mat_dung((-h, h, 0, 17.0), [dict(x=0, z=2.15, w=2.15, h=2.95, vom=1.0, day=.42, go='ub_chop'), cua_ho(0, SL_ + .15, 2.65, 4.15, day=.9)], G); vien(0, 2.15, 2.15, 2.95, 1.0, .20, .05, G, False); [hop(e * .56 - .48, e * .56 + .48, -.035, .02, 1.45, 1.98, UT) for e in (-1, 1)]; hop(-1.2, 1.2, -.12, .02, 2.03, 2.15, G); vien(0, SL_ + .15, 2.65, 4.15, 1.0, .34, .12, UT, False, 22); [hop(e * 1.62 - .30, e * 1.62 + .30, -.20, .02, 9.72, 9.98, UT) for e in (-1, 1)]
                hop(-h, h, .9, 4.2, 7.0, 7.12, 'ub_da'); hop(-h + .1, h - .1, 4.1, 4.2, 7.1, 13, 'ub_trong'); [hop(e * h - .05 if e > 0 else -h + .02, e * h - .02 if e > 0 else -h + .05, .9, 4.2, 7.1, 13, 'ub_trong') for e in (-1, 1)]; hop(-h, h, .9, 4.2, 12.4, 12.5, UT); bau(0, 1.6, 11.3, .11, .11, .17, 'chi', 10, 6); ong([(0, 1.6, 11.3), (0, 1.6, 12.4)], .015, .015, 'chi', 5)
                hop(-h - .06, h + .06, -.12, .02, 0, 1.15, UN); hop(-h, h, -.06, .02, 1.15, 1.25, G)
                if True:                         # đá góc trắng ở mép trong
                    [hop(*sorted((-s * h, -s * (h - 1.20))), -.09, .02, 1.45 + .70 * i, 1.45 + .70 * i + .42, UT) for i in range(7)]; [hop(-s * h - .092 if s > 0 else h - .02, -s * h + .02 if s > 0 else h + .092, -.088, 1.3, 1.45 + .70 * i, 1.45 + .70 * i + .42, UT) for i in range(7)]
                # ban công: bản cong nhẹ, con sơn, lan can con tiện, đầu trụ cuộn
                P = [(-2.75, .02), (-2.75, -.75), (-2.2, -1.0), (0, -1.12), (2.2, -1.0), (2.75, -.75), (2.75, .02)]; phao(P, [(0, 6.62), (.05, 6.66), (.12, 6.84), (.26, 6.92), (.30, 7.08), (.30, 7.18), (0, 7.18)], G, False); lt(P, 6.7, 7.20, G); phao(P, go_(7.16, .07, .33), UT, False)
                [dat_(CON, e * 1.78, -.28, 6.72, .82) for e in (-1, 1)]; [hop(e * 1.78 - .22, e * 1.78 + .22, -.7, .02, 6.35, 6.72, UT) for e in (-1, 1)]; dat_(_mau_('ub_mu', lambda: (hop(-.62, .62, -.24, .02, -.10, 0, UT), [cuon(e * .42, -.26, .13, UT, e, 2.2, -.12, .2) for e in (-1, 1)], chum(0, -.32, .20, 12, random.Random(3), -.08, UT), hop(-.5, .5, -.12, .02, -.5, -.1, UT), [la_(.16 * e, -.42, .26, .12, -PI / 2 + .2 * e, -.08, UT) for e in (-2, -1, 0, 1, 2)])), 0, 0, 5.95)
                lan_can((-1.55, -.98), (1.55, -.98), 7.2, .92, UT, False, .23, 3.1)
                for e in (-1, 1): hop(e * 1.78 - .25, e * 1.78 + .25, -1.12, -.35, 7.2, 8.05, G); hop(e * 1.78 - .30, e * 1.78 + .30, -1.17, -.30, 8.05, 8.17, UT); [cuon(e * 1.78, 8.36, .20, UT, e, 0, -.72 + d, .3) for d in (-.12, .12)]; bau(e * 1.78, -.72, 8.36, .16, .26, .17, UT, 10, 6); hop(*sorted((e * 2.0, e * 2.75)), -.75, 0, 7.2, 7.42, UT); dat_(COT2, e * 2.42, -.46, 7.42)
                # bộ mái trên cột, dây hoa, khóa vòm
                for a, b_, y in ((-h, h, 0), (-2.95, -1.92, -.90), (1.92, 2.95, -.90), (-1.95, 1.95, -.46)): hop(a, b_, y - .06, .02, 12.27, 12.55, UT); hop(a, b_, y - .02, .02, 12.55, 13.05, G); hop(a, b_, y - .10, .02, 13.05, 13.18, UT); hop(a, b_, y - .32, .02, 13.18, 13.42, UT)
                [dat_(HOA, e * 2.42, -.92, 12.80, 1.15) for e in (-1, 1)]; [phu_dieu(e * 1.25, 12.80, 1.0, .42, UT, -.50) for e in (-1, 1)]
                for e in (-1, 1): R2 = random.Random(9); [(cuon(e * (1.35 + .24 * (i % 3)), 11.95 - .28 * (i // 3), .15, UT, (-1) ** i, i, -.06, .2), la_(e * (1.3 + .25 * (i % 3)), 11.75 - .22 * (i // 3), .26, .13, R2.uniform(0, 6), -.05, UT)) for i in range(6 if True else 0)]
                bau(0, -.32, 11.75, .24, .26, .42, UT, 12, 8); [cuon(e * .22, 11.95, .20, UT, e, 2.2, -.36, .22) for e in (-1, 1)]; [la_(.09 * e, 12.0, .40, .14, PI / 2 - .3 * e, -.50, UT) for e in (-2, -1, 0, 1, 2)]; hop(-.4, .4, -.5, .02, 12.05, 12.30, UT)
                with khung(0, 0, 0, 13.42): cung_gay(3.10, .95, 1.55, .42, UT, G, .95, -.05); hop(-3.05, 3.05, -.62, .02, 0, .06, UT); hop(-1.05, 1.05, -.75, .1, 0, .62, UT); K_.KH.append(K_.KH[-1] @ Matrix.Translation((0, -.35, .42)) @ Matrix.Rotation(math.radians(24 * s), 4, 'Z')); nguoi_ngoi(0, 0, 0, 2.5, UT, s, ('chong', 'gio'), True); K_.KH.pop(); [day_([(-.95 * s, -.8, .12 + .16 * i), (.7 * s, -.95, .18 + .10 * i)], [.13, .09], UT, 10) for i in range(2)]; chum(-s * .7, .55, .35, 16, R, -.6, UT); [tien(e * 2.92, -.3, [(.20, .70), (.26, .85), (.26, 1.0), (.10, 1.1), (.17, 1.35), (.09, 1.6), (.07, 2.3), (.10, 2.4), (.03, 2.65)], UT, 12) for e in (-1, 1)]
                for z in (.4, 3.2, 6.0): pass
                ong([(s * (h - .5), -.1, 1.2), (s * (h - .5), -.1, 12.2)], .06, .06, G, 8)
            for i, (x, y, g, w) in enumerate(((s * 10.35, yl, 0, h), (s * 10.35 + h, yl + h, 90, h), (s * 10.35, yl + 2 * h, 180, h), (s * 10.35 - h, yl + h, 270, h))):
                with khung(x, y, g): i and mat_dung((-w, w, 0 if (i == 1) != (s < 0) and i != 2 else 6, 17.0), [], G); [dat_(TREO, e * (w - .74), -.02, 16.75, (1.35, 1.1, 1)) for e in (-1, 1)]; [dat_(HAT, -1.75 + .70 * j, -.02, 16.75, (1.25, 1, 1.1)) for j in range(6)]; hop(-w, w, -.10, .02, 16.72, 16.85, UT)
            c_, y0 = s * 10.35, yl; Pn = cn(c_ - h, c_ + h, y0, y0 + 2 * h); phao(Pn, [(0, 16.85), (.18, 16.88), (.24, 17.05), (.62, 17.12), (.70, 17.32), (.95, 17.40), (.95, 17.56), (0, 17.60)], G); phao(Pn, go_(17.56, .10, 1.02), UT); bon(c_, y0 + h, h, h, lambda i, w: day_con(-w, w, 16.96, .22, .20, .60, G, .52)); lt(cn(c_ - h - .9, c_ + h + .9, y0 - .9, y0 + 2 * h + .9), 17.5, 17.62, 'ub_da')
            with khung(c_, y0 + h):              # mái chóp cụt, diềm sắt hoa trên đỉnh
                a, z0, z1, k = h + .25, 17.6, 21.2, 1.75
                for g in range(4):
                    with khung(0, 0, 90 * g): mai_phang([(-a, -a, z0), (a, -a, z0), (k, -k, z1), (-k, -k, z1)], 'ub_ngoi', .24); thanh((-a, -a, z0 + .03), (-k, -k, z1), .22, .20, UT, 8); hop(-k - .1, k + .1, -k - .14, -k + .1, z1 - .02, z1 + .20, 'ub_ket'); hop(-k, k, -k - .02, -k + .02, z1 + .32, z1 + .36, 'chi'); hop(-k, k, -k - .02, -k + .02, z1 + .62, z1 + .66, 'chi'); [(tien(-k + 2 * k * j / 12, -k, [(.016, z1 + .2), (.016, z1 + .9), (.045, z1 + .95), (.005, z1 + 1.15)], 'chi', 6), cuon(-k + 2 * k * (j + .5) / 12, z1 + .49, .09, 'chi', 1, 0, -k, .18)) for j in range(12)]; tien(-k, -k, [(.05, z1 + .2), (.05, z1 + 1.2), (.11, z1 + 1.28), (.04, z1 + 1.4), (.008, z1 + 2.5)], 'chi', 8); tien(-h - .55, -h - .55, [(.26, 17.66), (.26, 17.85), (.14, 17.95), (.24, 18.25), (.20, 18.45), (.05, 18.75)], UT, 12)
                lt(cn(-k, k, -k, k), z1 - .1, z1 + .02, 'ub_ket')
        # ---- khối giữa: mặt phẳng, năm cổng vòm, dải phù điêu, năm vòm lầu, bốn cột đơn
        W = 6.92; mat_dung((-W, W, SF - .1, SL_), [cua_ho(x, SF, 1.87, 3.95, day=.55) for x in q5], G); mat_dung((-W, W, SL_, 12.25), [cua_ho(x, SL_, 1.72, 4.05, day=.42) for x in q5], G)
        for x in q5:
            dat_(CONG, x, .38, SF); vien(x, SF, 1.87, 3.95, 1.0, .16, .05, G, False, 20); vien(x, SL_, 1.72, 4.05, 1.0, .20, .10, UT, False, 20); [hop(x + e * .98 - .16, x + e * .98 + .16, -.14, .02, 10.05, 10.27, UT) for e in (-1, 1)]; [hop(x + e * 1.0 - .11, x + e * 1.0 + .13, -.125, .02, SL_ + .02, 10.05, G) for e in (-1, 1)]; dat_(HOA, x, -.12, 11.32, .95); dat_(HOA, x, -.12, 12.78, 1.05); dat_(GAR, x, -.04, 6.62)
            lan_can((x - .84, -.12), (x + .84, -.12), SL_, .92, UT, False, .21, 1.7); [hop(x + e * 1.02 - .17, x + e * 1.02 + .17, -.30, .1, SL_, SL_ + .95, G) for e in (-1, 1)]
            hop(x - .8, x + .8, 2.60, 2.66, SL_, 10.0, 'ub_chop'); hop(x - .55, x + .55, 2.52, 2.62, SL_ + .1, 9.6, 'kinh_co'); [hop(x + e * .64 - .10, x + e * .64 + .10, 2.45, 2.62, SL_, 9.9, 'ub_chop') for e in (-1, 1)]; bau(x, 1.2, 11.25, .10, .10, .16, 'chi', 10, 6), ong([(x, 1.2, 11.4), (x, 1.2, 11.9)], .012, .012, 'chi', 5)
        hop(-W, W, .5, 7.6, .8, SF, 'ub_da'); hop(-W, W, 3.0, 3.1, SF, 6.6, 'toi_'); hop(-W, W, .42, 2.7, 6.9, SL_, 'ub_da'); hop(-W, W, 2.66, 2.8, SL_, 12.3, 'ub_trong'); hop(-W, W, .42, 2.7, 11.9, 12.0, UT)
        A = [(-W, 0), (W, 0)]; hop(-W, W, -.62, .02, 6.72, 6.98, G); hop(-W, W, -.72, .02, 6.98, SL_, UT); [dat_(CON, p * (i + .5), -.10, 6.72, 1.0) for i in (-2, -1, 0, 1)]
        for i in (-2, -1, 0, 1): x = p * (i + .5); hop(x - .42, x + .42, -.80, .02, SL_, 7.42, G); hop(x - .40, x + .40, -.78, .02, 7.42, 7.52, UT); dat_(_mau_('ub_cot1', lambda: cot(0, 0, 0, 4.72, .27, UT)), x, -.40, 7.52); hop(x - .32, x + .32, -.72, .02, 12.24, 13.05, UT); dat_(HOA, x, -.74, 12.72, 1.2); [cuon(x + e * .2, 12.98, .11, UT, e, 2.2, -.78, .2) for e in (-1, 1)]
        xb = 4.75
        for a, b_, y in ((-W, W, 0), (-xb, xb, -.40)): hop(a, b_, y - .06, .02, 12.22, 12.46, UT); hop(a, b_, y - .10, .02, 13.02, 13.14, UT); hop(a, b_, y - .34, .02, 13.14, 13.30, G); hop(a, b_, y - .46, .02, 13.30, 13.44, UT)
        hop(-xb, xb, -.38, .02, 12.46, 13.02, G); mat_dung((-W, W, 12.25, 13.4), [], G)
        # bảng chữ nhật vàng, đầu cuộn; mái cung đứt đoạn và nhóm tượng
        hop(-xb, xb, -.30, 1.6, 13.44, 14.85, G); hop(-3.05, 3.05, -.36, 0, 13.62, 14.72, UT); hop(-2.80, 2.80, -.39, 0, 13.80, 14.54, G)
        for s in (-1, 1): dat_(_mau_(f'ub_vo{s}', lambda: (cuon(s * .55, .55, .36, UT, s, 2.4, -.10, .2), cuon(-s * .25, .45, .30, UT, -s, .6, -.08, .2), hop(*sorted((s * .75, s * 1.1)), -.2, .02, 0, 1.25, UT), chum(s * .92, .75, .2, 9, random.Random(2), -.18, UT), [la_(-s * .7 + s * .2 * i, .25, .36, .16, PI / 2 + s * (.7 - .3 * i), -.08, UT) for i in range(5)])), s * 3.75, -.32, 13.46)
        hop(-xb - .1, xb + .1, -.55, 1.6, 14.85, 15.0, UT); hop(-xb - .35, xb + .35, -.95, 1.6, 15.0, 15.12, G); hop(-xb - .45, xb + .45, -1.05, 1.6, 15.12, 15.28, UT)
        with khung(0, 0, 0, 15.28):
            cung_gay(5.15, 1.95, 1.75, .50, UT, G, 1.0, .0); hop(-2.2, 2.2, -.95, .9, 0, .28, UT)
            nguoi_dung(-.42, -.45, .28, 3.30, UT, ('ngang', 'gio'), 8, .04); nguoi_dung(-1.45, -.52, .28, 2.05, UT, ('ngang', 'xuoi'), 25, .05, False); nguoi_dung(.62, -.55, .28, 1.95, UT, ('gio', 'xa'), -30, -.06, False)
            # con thú chồm ra bên phải
            K_.KH.append(K_.KH[-1] @ Matrix.Diagonal((1, 1, 1.28, 1)))
            day_([(.75, -.35, .95), (1.15, -.50, 1.12), (1.55, -.62, 1.00), (1.85, -.72, .72)], [.26, .34, .30, .16], UT, 12); bau(1.98, -.80, .62, .24, .26, .21, UT, 12, 8); bau(2.12, -.95, .54, .13, .15, .10, UT, 8, 6); [bau(1.90 + .18 * C_(a), -.66, .74 + .22 * S_(a), .11, .13, .11, UT, 7, 5) for a in [2 * PI * i / 9 for i in range(9)]]; [day_([(x, y, .95), (x + .10, y - .06, .60), (x + .04, y - .10, .30)], [.13, .085, .07], UT, 8) for x, y in ((1.0, -.62), (1.62, -.80), (1.12, -.25), (1.72, -.45))]; day_([(.72, -.3, .95), (.40, -.25, .75), (.34, -.35, .45)], [.06, .05, .07], UT, 7); K_.KH.pop()
            [day_([(-.75 + .22 * i, -.05, 2.5 - .12 * i), (-1.15 + .2 * i, -.05, 1.6), (-1.55 + .28 * i, -.12, .45)], [.07, .10, .08], UT, 7) for i in range(5)]; chum(-1.75, .45, .34, 14, R, -.35, UT); chum(.15, .45, .34, 12, R, -.55, UT); [la_(1.2 + .16 * i, .3, .5, .2, PI / 2 - .5 + .25 * i, -.10, UT) for i in range(6)]
        hop(-1.95, 1.95, .35, 3.0, 15.0, 18.75, G)   # tấm nền sau tượng: trụ, dây trái, vỏ sò
        for s in (-1, 1): hop(s * 1.45 - .36, s * 1.45 + .36, .20, .4, 15.3, 18.75, UT); [dat_(HAT, s * 1.45 + e * .17, .14, 18.45, (1.1, 1, 1.9)) for e in (-1, 1)]; cuon(s * 2.35, 17.0, .42, UT, s, 2.6, .55, .22); ong([(s * 2.0, .55, 18.2), (s * 2.15, .55, 17.5), (s * 2.7, .55, 16.85)], .09, .06, UT, 7)
        with khung(0, .30, 0, 18.1): bau(0, -.12, 0, .55, .22, .42, UT, 14, 8); [la_(0, .0, .72, .18, PI / 2 + .32 * e, -.2, UT) for e in range(-4, 5)]; [cuon(s * .75, -.05, .28, UT, s, 2.2, -.1, .2) for s in (-1, 1)]
        hop(-2.10, 2.10, .15, 3.0, 18.75, 18.95, UT); hop(-2.45, 2.45, -.15, 6.0, 18.95, 19.10, G); hop(-2.60, 2.60, -.30, 6.0, 19.10, 19.28, UT)
        # tầng lùi sau hồi: cửa tối, dây hoa, lan can trên đỉnh
        ys = 1.7
        with khung(0, ys): mat_dung((-W, W, 13.2, 17.0), [dict(x=e, z=13.9, w=1.5, h=1.55, vom=0, day=.3, go='ub_chop') for e in (-5.85, 5.85)] + [dict(x=e, z=13.9, w=1.0, h=1.55, vom=0, day=.3, go='ub_chop') for e in (-3.4, 3.4)], G); [dat_(HAT, s * (2.4 + .52 * i), -.02, 16.75, (1, 1, .9)) for s in (-1, 1) for i in range(9)]; [hop(*sorted((s * a, s * b_)), -.45, .3, 16.85, 17.12, m_) for s in (-1, 1) for a, b_, m_ in ((2.0, W, G),)]; [hop(*sorted((s * 2.0, s * W)), -.55, .3, 17.12, 17.24, UT) for s in (-1, 1)]
        for s in (-1, 1):
            lan_can(tuple(sorted((s * 2.5, s * (W - .1))))[:1] + (ys - .2,), tuple(sorted((s * 2.5, s * (W - .1))))[1:] + (ys - .2,), 17.24, .95, UT, False, .22, 4.3); [(hop(x - .26, x + .26, ys - .46, ys + .06, 17.24, 18.3, G), hop(x - .32, x + .32, ys - .52, ys + .12, 18.3, 18.42, UT), bau_dinh(x, ys - .2, 18.42, .95, UT)) for x in (s * 2.75, s * 4.7, s * 6.55)]; hop(*sorted((s * 4.85, s * W)), -.12, .1, 13.44, 14.15, G); phu_dieu(s * 5.9, 13.85, 1.9, .5, UT, -.14); hop(*sorted((s * 4.85, s * W)), -.2, .1, 14.15, 14.27, UT); bau_dinh(s * 5.55, .0, 14.27, 1.0, UT); hop(*sorted((s * 1.9, s * W)), .05, ys + .1, 13.3, 13.46, 'ub_da')
        lt(cn(-W, W, ys, 12), 16.9, 17.1, 'ub_da'); mat_z = [mat_dung] and None
        with khung(0, 12, 180): mat_dung((-W, W, 0, 17.2), [], G)
        mai_hoi(-W + .3, W - .3, 3.2, 12, 17.1, 2.0, 'ub_ngoi', .1); hop(-W + .3, W - .3, 3.0, 11.8, .2, 16.8, 'toi_')
        # ---- tháp đồng hồ
        yt, w = 2.55, 2.0
        def mat_thap(i, w):
            mat_dung((-w, w, 19.2, 26.0), [], G); hop(-w - .12, w + .12, -.12, .02, 19.28, 19.55, G); hop(-w, w, -.16, .02, 21.55, 21.78, UT)          # chân có cặp cuộn lớn
            for s in (-1, 1): cuon(s * .62, 20.55, .52, UT, s, 2.75, -.16, .17); cuon(s * 1.32, 20.10, .30, UT, -s, .4, -.13, .18); ong([(s * .3, -.12, 21.1), (s * .95, -.12, 20.9), (s * 1.5, -.12, 20.3), (s * 2.0, -.12, 19.85)], .10, .07, UT, 7); [la_(s * (.95 + .2 * j), 20.55 - .14 * j, .30, .13, PI / 2 - s * .6, -.12, UT) for j in range(5)]
            tien(0, -.14, [(.16, 20.6), (.20, 21.0), (.10, 21.25), (.20, 21.5), (.12, 21.8), (.03, 22.05)], UT, 10); [la_(.1 * e, 19.7, .9, .22, PI / 2 + .35 * e, -.12, UT) for e in (-1, 0, 1)]
            vanh_dung(0, 23.55, .72, 1.02, -.10, .02, G, n=36); vanh_dung(0, 23.55, .62, .74, -.17, .02, UT, n=36); ban([(.63 * C_(2 * PI * j / 40), 23.55 + .63 * S_(2 * PI * j / 40)) for j in range(40)], -.08, .0, 'nh_trang')
            [thanh((.44 * S_(g), -.10, 23.55 + .44 * C_(g)), (.55 * S_(g), -.10, 23.55 + .55 * C_(g)), .05 if j % 3 else .03, .015, 'den_nhua') for j in range(12) for g in [PI / 6 * j]]; [chu(t, x, -.10, 23.55 + z, .22, 'den_nhua', .01) for t, x, z in (('12', 0, .40), ('3', .42, 0), ('6', 0, -.40), ('9', -.42, 0))]; [thanh((-.10 * S_(g), -.125, 23.55 - .1 * C_(g)), (l * S_(g), -.125, 23.55 + l * C_(g)), b_, .015, 'den_nhua') for g, l, b_ in ((math.radians(105), .46, .035), (math.radians(278), .32, .05))]
            hop(-1.25, 1.25, -.30, .02, 24.52, 24.66, UT); hop(-1.35, 1.35, -.36, .02, 24.66, 24.74, UT); [dat_(HAT, s * .95, -.16, 24.5, (1, 1, 1.05)) for s in (-1, 1)]; phu_dieu(0, 25.25, 2.3, .75, UT, -.08); bau(0, -.12, 25.28, .36, .14, .32, UT, 12, 8); [hop(s * .92 - .19, s * .92 + .19, -.20, .02, 24.74, 25.75, UT) for s in (-1, 1)]
            hop(w - .30, w + .30, -.30, .30, 19.56, 21.77, G); hop(w - .36, w + .36, -.36, .36, 21.78, 21.95, UT)
            hop(-w - .1, w + .1, -.12, .02, 25.75, 26.0, UT)
        bon(0, yt + w - .6, w, w, mat_thap); yc = yt + w - .6
        for a in (-1, 1):
            for b_ in (-1, 1): x, y = a * w, yc + b_ * w; dat_(_mau_('ub_ct', lambda: (cot(0, 0, 0, 3.85, .24, UT), tien(0, 0, [(.29, 1.35), (.31, 1.4), (.31, 1.5), (.29, 1.55)], UT, 16))), x, y, 21.95)
        Pt = cn(-w - .1, w + .1, yc - w - .1, yc + w + .1); phao(Pt, [(0, 25.8), (.22, 25.82), (.26, 26.05), (.44, 26.12), (.52, 26.35), (.52, 26.45), (0, 26.5)], UT); lt(cn(-w - .5, w + .5, yc - w - .5, yc + w + .5), 26.38, 26.5, 'ub_ket')
        V9 = lambda r, k=.42: [(r, yc - r * k), (r, yc + r * k), (r * k, yc + r), (-r * k, yc + r), (-r, yc + r * k), (-r, yc - r * k), (-r * k, yc - r), (r * k, yc - r)]
        for g in range(4):                       # diềm ngói vảy vàng, con sơn đỡ sàn vọng
            with khung(0, yc, 90 * g):
                a, b_ = w - .1, 1.35; mai_phang([(-a, -a, 26.5), (a, -a, 26.5), (b_, -b_, 27.25), (-b_, -b_, 27.25)], G, .2, .05)
                for s in (-1, 1): x = s * .85; ong([(x, -1.2, 27.35), (x, -1.45, 27.75), (x, -1.95, 28.05), (x, -2.15, 28.35)], .16, .13, UT, 8); hop(x - .17, x + .17, -2.2, -1.2, 28.1, 28.42, UT); hop(x - .13, x + .13, -1.62, -1.2, 27.3, 28.2, UT)
                with khung(0, -1.36): vanh_dung(0, 27.75, .22, .34, -.12, .02, UT, n=18); bau(0, -.05, 27.75, .16, .1, .16, UT, 9, 6); hop(-.6, .6, -.06, .02, 27.42, 28.08, UT)
                with khung(0, 0, 45): ong([(0, -1.6, 27.4), (0, -1.9, 27.8), (0, -2.15, 28.1), (0, -2.25, 28.35)], .15, .12, UT, 8)
        lt(cn(-1.36, 1.36, yc - 1.36, yc + 1.36), 26.6, 32.0, G); lt(V9(2.28), 28.38, 28.62, G); phao(V9(2.28), [(0, 28.60), (.08, 28.62), (.14, 28.74), (.14, 28.82), (0, 28.84)], 'ub_ket'); lt(V9(2.3), 28.6, 28.83, 'ub_ket'); Q = V9(2.28)
        for a, b_ in zip(Q, Q[1:] + Q[:1]):
            L = math.dist(a, b_); n = max(2, round(L / .165)); [thanh((*a, z), (*b_, z), .045, .045, UT) for z in (28.95, 29.68, 29.86)]
            for j in range(n): t = j / n; x, y = a[0] + (b_[0] - a[0]) * t, a[1] + (b_[1] - a[1]) * t; ong([(x, y, 28.83), (x, y, 29.86)], .016 if j else .035, .016 if j else .035, UT, 5)
        for g in range(4):
            with khung(0, yc, 90 * g):
                with khung(0, -1.36): hop(-.42, .42, -.05, .02, 28.85, 30.9, 'ub_chop') if False else None; chop(0, 28.85, .85, 2.0, 1.0, -.05, 'ub_chop'); vien(0, 28.85, .85, 2.0, 1.0, .12, .07, G, False); [hop(s * 1.18 - .18, s * 1.18 + .18, -.07, .02, 28.85, 31.75, G) for s in (-1, 1)]; hop(-1.42, 1.42, -.08, .02, 31.55, 31.75, G)
        phao(cn(-1.36, 1.36, yc - 1.36, yc + 1.36), [(0, 31.75), (.14, 31.80), (.18, 32.0), (.18, 32.08), (0, 32.1)], UT); F_ = [(1.50, 32.05), (1.46, 32.35), (1.30, 32.68), (1.02, 32.92), (.62, 33.05)]; S4 = lambda r, z: [(x, yc + y, z) for x, y in vien_thuoc(-r, r, -r, r, r * .30, 3)]; ST = [S4(r, z) for r, z in F_]; k = len(ST[0]); khoi([q for r in ST for q in r], [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(4) for j in range(k)] + [tuple(4 * k + j for j in range(k))], 'ub_vay')
        for i, (r, z) in enumerate(F_[:-1]):
            for g in range(4):
                with khung(0, yc, 90 * g): n = 9 - i; [bau(-r * .85 + 1.7 * r * (j + .5) / n, -r + .07 + .05 * i, z + .16, r * .10, .05, .17, 'ub_vay', 7, 5) for j in range(n)]
        Z = [33.0, 33.75, 34.5, 35.25, 36.0]; g4 = ((-1, -1), (1, -1), (1, 1), (-1, 1)); f = lambda z: .50 - .10 * (z - 33) / 3
        for z0, z1 in zip(Z, Z[1:]): [(thanh((u * f(z0), yc + v * f(z0), z0), (u * f(z1), yc + v * f(z1), z1), .08, .08, UT), thanh((u * f(z0), yc + v * f(z0), z0), (a * f(z1), yc + b_ * f(z1), z1), .05, .05, UT), thanh((u * f(z1), yc + v * f(z1), z1), (a * f(z1), yc + b_ * f(z1), z1), .06, .06, UT)) for (u, v), (a, b_) in zip(g4, g4[1:] + g4[:1])]
        yf = yc - 1.75; day_([(0, yf, 28.8), (0, yf, 33.0), (0, yf, 36.4), (0, yf, 43.0)], [.075, .065, .055, .03], UT, 10); [thanh((0, yf, z), (0, yc - .4, z), .05, .05, UT) for z in (33.6, 35.9)]; bau(0, yf, 43.05, .09, .09, .09, UT, 8, 6); sao_co(0, yf, 42.8, 4.2)
        # ---- bậc đá xám rộng hết khối giữa
        for i in range(6): hop(-7.6 - .32 * (5 - i), 7.6 + .32 * (5 - i), -1.35 - .34 * (6 - i), .3, 0 if i == 0 else .158 * i - .01, .158 * (i + 1), 'ub_da')
def _chau(kieu):
    """Chậu cảnh trước tòa nhà. 0: bụi cắt tròn trong chậu men, 1: cây cảnh nhiều tầng tán trong chậu đỏ, 2: chậu hoa thấp chân cao, 3: cây cắt hình chóp."""
def dat_chau(x, y, kieu):
    m = ('ub_chau1', 'ub_chau2', 'ub_chau2', 'ub_chau1')[kieu]; LX = LA['xanh']
    if kieu == 0: hop(x - .36, x + .36, y - .36, y + .36, 0, .38, 'ub_ket'); tien(x, y, [(.30, .38), (.42, .70), (.48, .98), (.42, 1.0)], m, 18); dat(tan('ub_b0', .95, .62, .02, .95, 81, LX, so=3600, co_la=.045), x, y, .85, x * 37 % 360, 1.0)
    if kieu == 1:
        tien(x, y, [(.42, 0), (.62, .35), (.70, .70), (.62, .74)], m, 20); day_([(x, y, .6), (x + .08, y, 1.1), (x - .08, y + .05, 1.7), (x + .05, y, 2.2), (x, y, 2.7)], [.11, .09, .075, .06, .04], 'than', 8)
        for dx, z, s in ((-.48, 1.05, 1.15), (.52, 1.15, 1.15), (0, .95, 1.1), (.05, 1.45, 1.1), (-.42, 1.65, .95), (.42, 1.80, .95), (0, 2.1, .9), (0, 2.45, 1.0), (0, 2.65, .8), (0, 2.88, .5)): dat(tan('ub_b1', .42, .52, .02, .55, 83, LX, so=2200, co_la=.040), x + dx, y, z, z * 97 % 360, s)
    if kieu == 2: tien(x, y, [(.50, 0), (.42, .12), (.26, .30), (.30, .40), (.85, .78), (.98, .95), (.90, .98)], m, 24); [khom_hoa(x + .52 * C_(t), y + .52 * S_(t), 'hong', .8, .78) for t in [2 * PI * i / 7 for i in range(7)]]; bui_thap(x, y, 1.1, .8)
    if kieu == 3: tien(x, y, [(.34, 0), (.44, .4), (.46, .6), (.40, .62)], m, 18); [dat(tan('ub_b0', .95, .62, .02, .95, 81, LX, so=3600, co_la=.045), x, y, .45 + .42 * i, i * 70, 1.05 - .19 * i) for i in range(5)]
def nguoi_ubnd():
    """Sáng sớm ngày ra trường: một cô gái áo dài cầm hoa chụp ảnh với bạn, bạn bè đứng chờ lượt; người đi làm băng qua sân."""
    dat_nguoi([('c', 2.7, -30.4, (-3.4, -35.5)), ('a', -2.6, -33.0, (2.7, -30.4)), ('nhom:bys', -9.8, -29.0, 15), ('e', 13.5, -21, 95), ('u', 20.5, -15.5, 265), ('t', 5.0, -8.5, (7, 0)), ('j', -11, -14, 80)])
    dong_nguoi([(-30, 40, -4.6, -2.6, 14, 'doc'), (-30, 42, -27, -16, 9, None), (-30, 42, -27, -16, 8, (7, -4)), (-24, 40, -34, -28, 6, 'doc')], 11, (-6.5, -43), [(2.7, -30.4, 3), (-2.6, -33, 3.2), (-9.8, -29, 2), (0, -32, 3)]); dong_xe([(-34, 44, -8.2, 0, 8), (-34, 44, -12.6, 180, 7)], 5, .11)
    for i in range(6): a = i * 1.05; khom_hoa(2.7 + .14 * C_(a) - .20, -30.62 + .1 * S_(a), 'hong', .12, 1.02)
def san_ubnd():
    """Sân trước: đường lát đá sẫm có ô đá sáng, vỉa hè đá xám, hàng chậu cảnh."""
    M.update(ub_chau1=vl('ub_chau1', (.025, .055, .040), .25), ub_chau2=nhieu('ub_chau2', (.22, .045, .025), (.30, .070, .040), 3, .6)); X = 7.0
    lt(cn(-100, 104, -36, 3), -.20, .11, 'ub_san'); lt(cn(-100, 104, -5.2, 3), -.15, .19, 'ub_da'); [hop(X + 9 * i - .9, X + 9 * i + .9, -16.8, -15.0, 0, .122, 'da_tuong') for i in range(-6, 7, 2)]; [hop(X + 9 * i - .9, X + 9 * i + .9, -27.8, -26.0, 0, .122, 'da_tuong') for i in range(-5, 7, 2)]; hop(-100, 104, -11.4, -10.9, 0, .118, 'da_do')
    [dat_chau(X + 2.85 * (i + .5), -1.80, 1) for i in (-2, -1, 0, 1)]; [dat_chau(X + s * x, -4.4, 0) for s in (-1, 1) for x in (2.9, 6.1, 8.6)]; [dat_chau(X + s * x, y, 2) for s in (-1, 1) for x, y in ((10.6, -3.0), (13.6, -3.0))]; [dat_chau(X + s * x, -3.6, 0) for s in (-1, 1) for x in (24, 27, 30, 33)]; [dat_chau(X + s * x, -.6, 3) for s in (-1, 1) for x in (16.2, 25.4, 28.4, 31.4)]; [cay('cau_vua', X + s * x, -4.2, .9) for s in (-1, 1) for x in (44, 53, 62, 71, 80)]
from cay_viet import cay

# ---------------- 2. Chợ Bến Thành
def vat_lieu_cho():
    M.update(bt_kem=nhieu('v_btk', (.76, .61, .365), (.80, .66, .41), .3, .85), bt_chan=nhieu('v_btc', (.52, .36, .17), (.58, .41, .20), .5, .85), bt_ton=nhieu('v_btt', (.27, .026, .018), (.36, .042, .028), .35, .6), bt_ton2=nhieu('v_btt2', (.20, .024, .017), (.26, .036, .025), .5, .6), bt_ngoi=nhieu('v_btn', (.50, .130, .050), (.60, .190, .080), 1.8, .85), bt_lam=vl('bt_lam', (.055, .33, .60), .4), bt_chu=vl('bt_chu', (.20, .115, .045), .5, .3), bt_xi=nhieu('v_btx', (.24, .235, .22), (.33, .325, .31), .7, .9), bt_men=vl('bt_men', (.030, .060, .030), .25), bt_men2=nhieu('v_btm', (.52, .40, .16), (.66, .56, .30), 9, .3), bt_kinh=vl('bt_kinh', (.10, .12, .115), .2), bt_via=gach_lat('bt_via', (.22, .115, .080), (.28, .155, .11), (.15, .10, .08), .4, .2, .85, .5), bt_dong=vl('bt_dong', (.17, .10, .035), .4, .8), bt_b1=vl('bt_b1', (.34, .045, .040), .5), bt_b2=vl('bt_b2', (.045, .20, .22), .5), bt_b3=vl('bt_b3', (.62, .58, .48), .5), bt_b4=vl('bt_b4', (.10, .13, .30), .5), bt_cuon=vl('bt_cuon', (.42, .42, .40), .5, .3))
    hang_ngoi('bt_ngoi', .17)
    for k in ('bt_kem', 'bt_chan', 'bt_ngoi', 'bt_xi'): M[k]['be_mat'] = 'vua'
    M['bt_via']['be_mat'] = 'gach'
    cu_hoa('bt_kem', .10, .42, 0, .03, .1, .28, .1); cu_hoa('bt_chan', .14, .40, 0, .08, .1, .35, .1); cu_hoa('bt_ton', 0, .22, 0, 0, 0, .06, .1, .9); cu_hoa('bt_ton2', 0, .22, 0, 0, 0, .06, .1, .9); cu_hoa('bt_ngoi', .02, .32, 0, 0, 0, .12, .1, .9); cu_hoa('bt_xi', .04, .55, 0, 0, .3, .4, .1, .9)
BK = 'bt_kem'
def _nhip_cho(p=3.1, trong_='bt_b1'):
    """Một nhịp hành lang vòm quanh chợ: vòm dẹt, trụ vuông, dải mái đua đỏ, tường chắn mái kem, tường trong có bảng trơn."""
    a = p / 2; mat_dung((-a, a, 0, 4.75), [cua_ho(0, 0, p * .82, 4.02, .92, day=.45)], BK); hop(-a, -p * .41 + .02, -.05, .47, 0, 1.0, 'bt_chan'); hop(p * .41 - .02, a, -.05, .47, 0, 1.0, 'bt_chan'); khoi([(-a, .45, 0), (a, .45, 0), (a, .45, 4.7), (-a, .45, 4.7)], [(3, 2, 1, 0)], BK) if False else None
    hop(-a, a, -.22, .06, 4.66, 4.78, BK); mai_phang([(-a, -.42, 4.70), (a, -.42, 4.70), (a, 1.05, 5.02), (-a, 1.05, 5.02)], 'bt_ton', .26, .035); hop(-a, a, -.44, -.36, 4.58, 4.72, 'bt_ton2')
    hop(-a, a, 1.05, 1.30, 4.5, 5.72, BK); hop(-a, a, .99, 1.36, 5.72, 5.82, 'nh_trang'); hop(-a, a, .45, 3.2, 4.10, 4.20, 'bt_xi')
    if trong_ == 'cua': hop(-a, -1.0, 2.55, 2.75, 0, 4.1, BK); hop(1.0, a, 2.55, 2.75, 0, 4.1, BK); hop(-1.0, 1.0, 2.55, 2.75, 3.0, 4.1, BK); hop(-1.0, 1.0, 4.0, 4.1, 0, 3.1, 'toi_'); hop(-1.05, 1.05, 2.5, 2.56, 2.75, 3.05, 'bt_cuon')
    else: hop(-a, a, 2.55, 2.75, 0, 4.1, BK); hop(-a, a, 2.40, 2.56, 0, .95, 'bt_chan'); hop(-a + .18, a - .18, 2.50, 2.56, 1.02, 3.15, 'nh_trang'); hop(-a + .24, a - .24, 2.47, 2.52, 1.08, 3.09, trong_); hop(-a + .4, a - .4, 2.455, 2.48, 1.3, 1.42, 'nh_trang'); hop(-a + .4, a * .3, 2.455, 2.48, 1.55, 1.62, 'nh_trang')
    hop(-a, a, -.9, 2.6, 0, .16, 'bt_via')
def _song(w, h, n, k=5):
    """Ô hoa gió sóng: khung trắng, nền tối, n sóng ngang; gốc ở tâm."""
    hop(-w / 2, w / 2, -.012, .02, -h / 2, h / 2, 'toi_')
    for i in range(n): z = -h / 2 + h * (i + .5) / n; ong([(-w / 2 + w * j / (2 * k), -.035, z + (h / n) * .20 * (-1) ** j) for j in range(2 * k + 1)], h / n * .17, h / n * .17, 'nh_trang', 4)
    for q in ((-w / 2 - .09, w / 2 + .09, -h / 2 - .09, -h / 2), (-w / 2 - .09, w / 2 + .09, h / 2, h / 2 + .09), (-w / 2 - .09, -w / 2, -h / 2, h / 2), (w / 2, w / 2 + .09, -h / 2, h / 2)): hop(q[0], q[1], -.07, .1, q[2], q[3], 'nh_trang')
def _gom(w, h, kieu=0):
    """Bức phù điêu gốm: khung trắng, nền men xanh rêu, hình vật nuôi hoặc hoa trái nổi màu vàng trắng."""
    hop(-w / 2 - .12, w / 2 + .12, -.10, .02, -h / 2 - .12, h / 2 + .12, 'nh_trang'); hop(-w / 2, w / 2, -.12, .0, -h / 2, h / 2, 'bt_men'); m = 'bt_men2'
    if kieu == 0:                                # đầu bò trên, cá dưới
        z = h * .16; k = w / 1.35; bau(0, -.14, z, .22 * k, .07, .34 * k, m, 12, 8); bau(0, -.18, z - .24 * k, .15 * k, .07, .12 * k, 'nh_trang', 10, 6); [ong([(e * .14 * k, -.15, z + .24 * k), (e * .34 * k, -.15, z + .34 * k), (e * .38 * k, -.15, z + .52 * k)], .05 * k, .02 * k, 'nh_trang', 6) for e in (-1, 1)]; [bau(e * .32 * k, -.14, z + .14 * k, .13 * k, .04, .06 * k, m, 8, 5) for e in (-1, 1)]
        for zz, s in ((-h * .27, 1), (-h * .38, -1)): bau(0, -.14, zz, .34 * k, .05, .10 * k, m, 12, 6); ban([(s * .32 * k, zz), (s * .50 * k, zz - .11 * k), (s * .50 * k, zz + .11 * k)][::s], -.15, -.1, m)
    else: ban([(0, -h * .30), (w * .30, 0), (0, h * .30), (-w * .30, 0)], -.15, -.10, m); [bau(w * .22 * C_(a), -.15, -h * .12 + h * .15 * S_(a), w * .12, .04, h * .05, m, 8, 5) for a in [PI + PI * i / 4 for i in range(5)]]; [la_(0, -h * .2, h * .3, w * .15, PI / 2 + .5 * e, -.13, m) for e in (-2, -1, 0, 1, 2)]
def cong_cho(kieu, ten):
    """Khối cổng: thân giữa, hai cánh thấp hơn, trụ dẹt trắng vượt đỉnh tường. kieu 0: cổng Nam có vòm lớn; 1: ba cửa còn lại."""
    N = 'nh_trang'; a, b_ = 4.60, 10.8; H, h = 9.45, 7.55
    mat_dung((-a, a, 0, H), [cua_ho(0, 0, 4.75, 6.85, 1.0, day=.6, n=30, m_trong=BK)] if kieu == 0 else [cua_ho(0, 0, 3.4, 2.85, 0, day=.5)], BK); hop(-a, a, -.10, .75, H, H + .12, N); hop(-a, a, .5, .7, 0 if kieu else 7, H, BK) if kieu == 0 else None
    for s in (-1, 1):
        for x, w, z in ((3.05, .36, H + .32), (4.52, .42, H + .32)): hop(s * x - w / 2, s * x + w / 2, -.42, .5, 0, z, N)
        with khung(0, .25):
            c_ = s * 7.55; mat_dung(((s * a if s > 0 else -b_), (b_ if s > 0 else -a), 0, h), [cua_ho(c_, 0, 4.1, 3.0, 0, day=.5) if kieu == 0 else cua_ho(c_, 1.05, 4.1, 2.2, 0, day=.18)], BK); hop(*sorted((s * a, s * b_)), -.08, .5, h, h + .11, N)
            [hop(s * x - .17, s * x + .17, -.34, .4, 0, h + .30, N) for x in (9.98, 10.80)]
            [dat_(_mau_('bt_song', lambda: _song(.92, .68, 4)), c_ + 1.06 * (i - 1.5), -.03, 3.68) for i in range(4)]; hop(c_ - 2.25, c_ + 2.25, -.09, .02, 3.06, 3.22, N); [hop(c_ + e * 2.18 - .1, c_ + e * 2.18 + .1, -.115, .03, 0 if kieu == 0 else 1.0, 4.18, N) for e in (-1, 1)]; hop(c_ - 2.30, c_ + 2.30, -.13, .02, 4.10, 4.24, N); dat_(_mau_('bt_gom2', lambda: _gom(.82, .92, 1)), c_ + s * -.1, 0, 5.72)
            if kieu == 0: hop(c_ - 2.05, c_ + 2.05, .40, .52, 2.25, 3.0, 'bt_cuon'); [hop(c_ - 2.05, c_ + 2.05, .38, .41, 2.25 + .1 * i, 2.29 + .1 * i, 'bt_xi') for i in range(8)]; hop(c_ - 2.1, c_ + 2.1, 2.4, 2.5, 0, 3.05, 'toi_'); [hop(c_ + 1.02 * (i - 1.5) - .42, c_ + 1.02 * (i - 1.5) + .42, 1.5, 2.1, .2, 1.6, ('bt_b1', 'bt_b2', 'bt_b4', 'bt_b3')[i]) for i in range(4)]
            else: hop(c_ - 2.05, c_ + 2.05, .16, .20, 1.05, 3.25, 'bt_b1' if s > 0 else 'bt_b2'); hop(*sorted((s * a, s * b_)), -.06, .02, 0, .95, 'bt_chan')
        hop(s * a - .02, s * a + .02, .24, 6, 0, H, BK)
    if kieu == 0:
        vien(0, 0, 4.75, 6.85, 1.0, .10, .05, N, False, 30); dat_(_mau_('bt_gom1', lambda: _gom(1.25, 1.75, 0)), 0, 0, 7.98); [hop(e * 2.6 - .16, e * 2.6 + .16, -.0, .02, 0, 1, 'bt_chan') for e in ()]
        for q in ((-3.8, -.08, H + .1), (0, -.08, H + .1), (3.8, -.08, H + .1)): thanh((q[0], .12, H), (q[0], .12, H + .95), .05, .05, 'bt_xi')
        hop(-3.9, 3.9, .10, .15, H + .20, H + .25, 'bt_xi'); chu('CHỢ BẾN THÀNH', 0, 0, H + .78, 1.12, 'bt_chu', .07)
        hop(-2.6, 2.6, .6, 14, 0, .16, 'lat_san'); [hop(e * 2.7 - .1, e * 2.7 + .1, .6, 14, 0, 7, 'bt_xi') for e in (-1, 1)]; hop(-2.8, 2.8, .6, 14, 7.0, 7.1, 'bt_xi'); hop(-2.7, 2.7, 13.9, 14, 0, 7, 'toi_'); [hop(e * 2.2 - .5, e * 2.2 + .5, 1.6 + 2.4 * i, 3.5 + 2.4 * i, .1, 2.3, ('bt_b1', 'bt_b3', 'bt_b2', 'bt_b4')[(i + e) % 4]) for e in (-1, 1) for i in range(5)]; hop(-1.8, 1.8, 1.4, 1.46, 3.55, 4.0, 'bt_men')
    else:
        chu(ten, 0, -.05, 7.55, 1.35, 'bt_chu', .06); hop(-2.45, 2.45, -.10, .02, 3.3, 3.55, N); hop(-2.45, 2.45, -.10, .02, 6.05, 6.22, N); [hop(e * 2.36 - .1, e * 2.36 + .1, -.10, .02, 0, 6.2, N) for e in (-1, 1)]; [dat_(_mau_('bt_song2', lambda: _song(.58, 2.2, 13, 3)), e, -.03, 4.80) for e in (-1.86, -1.02, 1.02, 1.86)]; dat_(_mau_('bt_gom3', lambda: _gom(.95, 1.6, 1)), 0, -.02, 4.80); hop(-1.7, 1.7, 3.0, 3.1, 0, 3, 'toi_'); [hop(e * 1.95 - .25, e * 1.95 + .25, -.05, .3, 0, 2.85, 'bt_cuon') for e in (-1, 1)]; [hop(*sorted((s * 2.3, s * a)), -.05, .02, 0, .95, 'bt_chan') for s in (-1, 1)]
    hop(-b_ + .1, b_ - .1, .8, 6.6, 7.0, 7.3, 'bt_xi'); hop(-a, a, .8, 6.6, 7.3, 8.6, 'bt_xi'); [hop(s * b_ - .15, s * b_ + .15, .3, 6.6, 0, h, BK) for s in (-1, 1)]
def mai_dau_hoi(x0, x1, y0, y1, z, h, m='bt_ton', chong=.6, r2=.40, gio=None, lech=0):
    """Mái đầu hồi chạy dọc y, có mái chồng thông gió dài chong lần; đầu hồi tường kem có cửa vòm dẹt chia ô."""
    c_, w = (x0 + x1) / 2, (x1 - x0) / 2; zr = z + h; d = h / w; o = .45
    for s in (-1, 1): a, b_ = (y0 - o, y1 + o) if s < 0 else (y0 - o, y1 + o); e = (c_ + s * (w + .35), z - .35 * d); Q = [(e[0], b_, e[1]), (e[0], a, e[1]), (c_, a, zr), (c_, b_, zr)]; mai_phang(Q if s < 0 else [Q[1], Q[0], Q[3], Q[2]], m, .42, .04)
    [thanh((c_ + s * (w + .35), y, z - .35 * d - .09), (c_, y, zr - .09), .10, .22, 'bt_ton2') for s in (-1, 1) for y in (y0 - o, y1 + o)]
    for y, g in ((y0, 0), (y1, 180)):            # tường đầu hồi
        with khung(c_, y, g):
            P = [(-w, z - 1.2), (w, z - 1.2), (w, z), (0, zr), (-w, z)]
            if gio: mat_dung(P, [], BK); [khoi([(s * (1.0 + 2.05 * i), -.03, zr - d * (1.0 + 2.05 * i) - 1.15), (s * (2.7 + 2.05 * i), -.03, zr - d * (2.7 + 2.05 * i) - 1.15), (s * (2.7 + 2.05 * i), -.03, zr - d * (2.7 + 2.05 * i) - .45), (s * (1.0 + 2.05 * i), -.03, zr - d * (1.0 + 2.05 * i) - .45)], [(0, 1, 2, 3)[::s]], 'bt_kinh') for s in (-1, 1) for i in range(1, 5)]
            else: mat_dung(P, [dict(x=0, z=z - .30, w=2.5, h=1.25, vom=.45, kieu='kinh', nx=5, nz=3, day=.2, mk='nh_trang')], BK); [hop(s * (1.9 + .55 * i) - .2, s * (1.9 + .55 * i) + .2, -.03, .02, z - .72, z - .45, 'bt_kinh') for s in (-1, 1) for i in range(5)]
    if chong:                                    # mái chồng
        L = (y1 - y0) * chong; ya = (y0 + y1) / 2 - L / 2 + lech; yb = ya + L; k = w * r2; zk = zr - k * d; up = .75
        for s in (-1, 1): e = (c_ + s * (k + .35), zk + up - .35 * d); Q = [(e[0], yb, e[1]), (e[0], ya, e[1]), (c_, ya, zr + up), (c_, yb, zr + up)]; mai_phang(Q if s < 0 else [Q[1], Q[0], Q[3], Q[2]], m, .42, .04); hop(c_ + s * k - .05, c_ + s * k + .05, ya + .3, yb - .3, zk - .1, zk + up, 'toi_'); [hop(c_ + s * k - .08, c_ + s * k + .08, ya + .3 + i * 2.2, ya + .42 + i * 2.2, zk - .1, zk + up, 'bt_ton2') for i in range(int((L - .5) / 2.2) + 1)]
        [khoi([(c_ - k - .3, y, zk + up - .32 * d), (c_ + k + .3, y, zk + up - .32 * d), (c_, y, zr + up - .02), (c_, y, zk)], [(0, 3, 1, 2), (2, 1, 3, 0)], 'bt_ton2') for y in (ya + .3, yb - .3)]
def gieng_troi(x, y, z):
    """Hộp giếng trời trắng vát mép, bốn ô kính chữ thập."""
    N = 'nh_trang'; loft(cn(x - 2.15, x + 2.15, y - 2.15, y + 2.15), cn(x - 1.75, x + 1.75, y - 1.75, y + 1.75), z, z + .75, N); lt(cn(x - 1.75, x + 1.75, y - 1.75, y + 1.75), z + .70, z + .76, N); [hop(x + u * .82 - .60, x + u * .82 + .60, y + v * .82 - .60, y + v * .82 + .60, z + .76, z + .79, 'bt_kinh') for u in (-1, 1) for v in (-1, 1)]; hop(x - .3, x + .3, y - .3, y + .3, z + .76, z + 1.0, N)
def thap_cho():
    """Tháp đồng hồ lùi sau sân thượng cổng, bốn mặt như nhau."""
    N = 'nh_trang'; w = 3.70; yc = 6.9; W2 = 3.35
    def mat(i, w):
        mat_dung((-w, w, 7, 17.0), [], BK)
        for s in (-1, 1):
            x = s * (w - .42); hop(x - .30, x + .30, -.14, .02, 8.6, 14.7, N); hop(x - .38, x + .38, -.24, .02, 14.62, 14.82, N); hop(x - .32, x + .32, -.17, .02, 13.95, 14.62, N); [hop(x + e * .16 - .035, x + e * .16 + .035, -.20, .02, 14.05, 14.55, BK) for e in (-1, 0, 1)]
            hop(x - .26, x + .26, -.12, .02, 15.35, 16.9, N); [hop(x + e * .15 - .035, x + e * .15 + .035, -.17, .02, 15.5, 16.4, BK) for e in (-1, 0, 1)]; hop(x - .33, x + .33, -.2, .02, 16.4, 16.55, N)
        z0 = 13.75                               # khung nổi quanh đồng hồ: gờ chữ nhật, cung ở bốn góc, mảng trắng
        for q in ((-2.35, 2.35, 16.25, 16.37), (-2.35, 2.35, 10.55, 10.67), (-2.35, -2.23, 10.6, 16.3), (2.23, 2.35, 10.6, 16.3)): hop(q[0], q[1], -.07, .02, q[2], q[3], N)
        vanh_dung(0, z0, 1.92, 2.04, -.09, .02, N, 0, 360, 44); vanh_dung(0, z0, 1.52, 1.72, -.16, .02, N, n=44)
        for s in (-1, 1):
            for t, zz in ((1, 16.1), (-1, 10.85)): P = [(s * 2.1, zz)] + [(s * 2.18 * C_(a), z0 + t * 2.18 * S_(a)) for a in [math.radians(g) for g in range(20, 71, 10)] if abs(2.18 * C_(a)) < 2.1 and 2.18 * S_(a) < abs(zz - z0)]; P = P[:1] + [(s * 2.1, z0 + t * .75)] + P[1:] + [(s * .75, zz)]; P = P if s * t > 0 else P[::-1]; tam(P, [], -.035, N)
        ban([(1.5 * C_(2 * PI * j / 48), z0 + 1.5 * S_(2 * PI * j / 48)) for j in range(48)], -.10, .0, 'nh_trang'); vanh_dung(0, z0, 1.36, 1.50, -.22, .0, 'bt_lam', n=48); vanh_dung(0, z0, .84, .90, -.15, .0, 'bt_lam', n=40)
        [thanh((1.06 * S_(g), -.14, z0 + 1.06 * C_(g)), (1.40 * S_(g), -.14, z0 + 1.40 * C_(g)), .17, .08, 'bt_lam') for j in range(12) if j % 3 for g in [PI / 6 * j]]; [chu(t, x, -.12, z0 + z, .50, 'bt_lam', .05) for t, x, z in (('12', 0, 1.10), ('3', 1.13, 0), ('6', 0, -1.12), ('9', -1.13, 0))]; [thanh((-.2 * S_(g), -.20, z0 - .2 * C_(g)), (l * S_(g), -.20, z0 + l * C_(g)), b_, .03, 'bt_lam') for g, l, b_ in ((math.radians(-20), .75, .11), (math.radians(232), 1.15, .08))]
        khoi([(-2.2, -.12, 9.75), (2.2, -.12, 9.75), (2.2, -.12, 10.15), (1.1, -.12, 10.38), (0, -.12, 10.45), (-1.1, -.12, 10.38), (-2.2, -.12, 10.15)], [tuple(range(7))], N); hop(-2.2, 2.2, -.12, .02, 9.75, 9.85, N)
        [hop(-w - .02, w + .02, -.05, .02, z, z + .10, N) for z in (9.2, 8.6)]
    bon(0, yc, w, w, mat); P = cn(-w, w, yc - w, yc + w); phao(P, [(0, 16.85), (.12, 16.9), (.16, 17.12), (.46, 17.22), (.50, 17.42), (.82, 17.50), (.86, 17.78), (.86, 17.88), (0, 17.95)], N); lt(cn(-w - .8, w + .8, yc - w - .8, yc + w + .8), 17.80, 17.93, N)
    def tren(i, k):                              # tầng trên: ô lưới ngang, trụ góc có con sơn đỡ mái
        mat_dung((-k, k, 17.9, 20.6), [], BK); hop(-2.45, 2.45, -.05, .02, 18.78, 19.58, N); hop(-2.33, 2.33, -.07, .0, 18.90, 19.46, 'bt_kinh'); [hop(-2.33 + 4.66 * j / 40 - .02, -2.33 + 4.66 * j / 40 + .02, -.09, .0, 18.9, 19.46, 'bt_xi') for j in range(41)]; [hop(-2.33, 2.33, -.095, .0, 18.9 + .14 * j - .02, 18.9 + .14 * j + .02, 'bt_xi') for j in range(5)]
        for s in (-1, 1): x = s * (k - .28); hop(x - .28, x + .28, -.12, .02, 17.9, 20.6, N); [thanh((x, -.1 - .20 * j, 19.0 + .24 * j), (x, -.1 - .20 * j, 20.45), .30, .22, N) for j in range(6)]; hop(x - .22, x + .22, -1.75, 0, 20.22, 20.5, N)
    bon(0, yc, W2, W2, tren); e = W2 + 2.1; lt(cn(-e, e, yc - e, yc + e), 20.45, 20.62, N); phao(cn(-e, e, yc - e, yc + e), [(0, 20.45), (.05, 20.45), (.12, 20.68), (0, 20.7)], N)
    for g in range(4):
        with khung(0, yc, 90 * g): a = e + .18; mai_phang([(-a, -a, 20.66), (a, -a, 20.66), (.12, -.12, 23.3), (-.12, -.12, 23.3)], 'bt_ngoi', .24); thanh((-a, -a, 20.72), (-.1, -.1, 23.35), .20, .16, 'bt_ngoi', 8); tien(-a + .08, -a + .08, [(.05, 20.7), (.05, 21.0), (.10, 21.05), (.10, 21.15), (.02, 21.3)], 'bt_ton2', 8)
    tien(0, yc, [(.22, 23.2), (.26, 23.4), (.12, 23.5), (.30, 23.75), (.34, 23.9), (.14, 24.05), (.22, 24.3), (.24, 24.42), (.09, 24.55), (.14, 24.8), (.05, 24.95), (.03, 26.4)], 'bt_dong', 14)
def co_dang(x, y, z, w=1.5, goc=0):
    """Cờ Đảng: nền đỏ, búa liềm vàng, tỷ lệ 3:2."""
    h = w * 2 / 3; n = 18; f = lambda u: .07 * w * S_(u * 7) * u; m = 'sao_vang'
    with khung(x, y, goc):
        khoi([(w * i / n, f(i / n), z - h * j - .10 * w * (i / n) ** 2) for j in (0, 1) for i in range(n + 1)], [(n + 1 + i, n + 2 + i, i + 1, i) for i in range(n)], 'co_do')
        for s in (-1, 1):
            g = lambda u, v: (w / 2 + u * h, f(.5 + u * h / w) + s * .012 * w, z - h / 2 + v * h - .10 * w * (.5 + u * h / w) ** 2); L = [((r * C_(a) + .02, r * S_(a) - .01) for r in (0, 0)) for a in ()]
            A = [math.radians(-140 + 230 * i / 14) for i in range(15)]; V = [g(.02 + .24 * C_(a), .01 + .24 * S_(a)) for a in A] + [g(.02 + (.24 - .085 * S_(PI * i / 14)) * C_(a) - .03 * i / 14 * 0, .01 + (.24 - .085 * S_(PI * i / 14)) * S_(a)) for i, a in enumerate(A)]; khoi(V, [q[::s] for i in range(14) for q in [(i, i + 1, 16 + i, 15 + i)]], m)
            for P in ([(-.24, -.24), (-.19, -.28), (-.10, -.16), (-.15, -.12)], [(-.16, .10), (.16, -.24), (.22, -.18), (-.10, .16)], [(-.24, .10), (-.12, .22), (.0, .14), (-.14, .0)]): khoi([g(*p) for p in P], [(0, 1, 2, 3)[::s]], m)
def cho_ben_thanh():
    """Chợ Bến Thành: cổng Nam có tháp đồng hồ, hành lang vòm bo góc, mái chữ thập giữa mười hai mái đầu hồi, giếng trời trắng."""
    vat_lieu_cho(); W, D, r, Y = 50.0, 139.0, 8.0, 60.1; g_ = 10.95
    ND = [_mau_(f'bt_n{m}', lambda: _nhip_cho(3.1, m)) for m in ('bt_b1', 'bt_b2', 'bt_b3', 'bt_b4', 'cua')]
    def day_nhip(L, x0, cua=()):
        n = round(L / 3.1); p = L / n; [dat_(ND[4] if i in cua else ND[(i * 7 + 2) % 5 % 4], x0 + p * (i + .5), 0, 0, (p / 3.1, 1, 1)) for i in range(n)]
    for x, y, g, L1, L2, c1, c2 in ((0, 0, 0, W - r, W - r, 5, 4), (W, D / 2, 90, D / 2 - r, D / 2 - r, None, None), (0, D, 180, W - r, W - r, 5, 4), (-W, D / 2, 270, D / 2 - r, D / 2 - r, None, None)):
        t = {90: Y - D / 2, 270: -(Y - D / 2)}.get(g, 0)          # cửa Đông, Tây lệch theo tâm mái chữ thập
        with khung(x, y, g): day_nhip(L1 + t - g_, -L1, (c1,) if c1 is not None else (5, 9)); day_nhip(L2 - t - g_, t + g_, (c2,) if c2 is not None else (6, 12))
    for cx, cy, a0 in ((W - r, r, -90), (W - r, D - r, 0), (-W + r, D - r, 90), (-W + r, r, 180)):
        for i in range(4): a = math.radians(a0 + 90 * (i + .5) / 4); k = r * C_(PI / 16); dat_1 = 2 * r * S_(PI / 16)
        for i in range(4):
            a = math.radians(a0 + 90 * (i + .5) / 4); k = r * C_(PI / 16); L = 2 * r * S_(PI / 16)
            with khung(cx + k * C_(a), cy + k * S_(a), math.degrees(a) + 90): dat_(ND[(i + 1) % 4], 0, 0, 0, (L / 3.1 * 1.004, 1, 1))
    lt(vien_thuoc(-W + 1.1, W - 1.1, 1.1, D - 1.1, r - 1.1, 8), 5.0, 5.18, 'bt_ton'); lt(vien_thuoc(-W + 2.7, W - 2.7, 2.7, D - 2.7, r - 2.7, 8), .1, 4.6, 'toi_'); [hop(-W + 1.4 + 1.25 * i, -W + 1.46 + 1.25 * i, r if abs(-W + 1.4 + 1.25 * i) > W - r else 1.4, D - r if abs(-W + 1.4 + 1.25 * i) > W - r else D - 1.4, 5.17, 5.22, 'bt_ton2') for i in range(78)]; lt(vien_thuoc(-W - 3.6, W + 3.6, -3.8, D + 3.6, r + 3.6, 8), -.2, .14, 'bt_via')
    with khung(0, -.45): cong_cho(0, '')
    with khung(W + .35, Y, 90): cong_cho(1, 'CỬA ĐÔNG')
    with khung(-W - .35, Y, 270): cong_cho(1, 'CỬA TÂY')
    with khung(0, D + .35, 180): cong_cho(1, 'CỬA BẮC')
    # mái lớn giao nhau chữ thập, rồi bốn góc mỗi góc ba mái
    mai_dau_hoi(-11.7, 11.7, 7.2, 114, 7.55, 4.7, 'bt_ton', 0, gio=True)
    with khung(0, Y, 90): mai_dau_hoi(-11.5, 11.5, -43.3, 43.3, 7.55, 4.7, 'bt_ton', 0, gio=True)
    for a, b_, g in ((14.0, 46, 0), (74.5, 108, 0), (12.8, 34.5, 90), (-34.5, -12.8, 90)):           # mái chồng của bốn nhánh
        with khung(0, 0 if g == 0 else Y, g if g == 0 else 270):
            d, k, zr = .40, 4.6, 12.95
            for s in (-1, 1): e = (s * (k + .35), zr - (k + .35) * d); Q = [(e[0], b_, e[1]), (e[0], a, e[1]), (0, a, zr), (0, b_, zr)]; mai_phang(Q if s < 0 else [Q[1], Q[0], Q[3], Q[2]], 'bt_ton', .42, .04); hop(s * k - .05, s * k + .05, a + .3, b_ - .3, zr - k * d - .95, zr - k * d, 'toi_'); [hop(s * k - .08, s * k + .08, a + .3 + 2.4 * i, a + .42 + 2.4 * i, zr - k * d - .95, zr - k * d, 'bt_ton2') for i in range(int((b_ - a) / 2.4))]
            [khoi([(-k - .3, y, zr - (k + .3) * d), (k + .3, y, zr - (k + .3) * d), (0, y, zr - .02), (0, y, zr - k * d - .9)], [(0, 3, 1, 2), (2, 1, 3, 0)], 'bt_ton2') for y in (a + .25, b_ - .25)]
    for y0, y1 in ((8.6, 48.6), (71.8, 111.8)):
        for s in (-1, 1):
            [mai_dau_hoi(*sorted((s * (12.0 + 9.85 * i), s * (12.0 + 9.85 * (i + 1)))), y0, y1, 5.95, 1.95, 'bt_ton', .56, .48) for i in range(3)]; [gieng_troi(s * x, y, 5.18) for x in (15.8, 25.4, 35.2) for y in ((5.4,) if y0 < 50 else (114.6,))]; [gieng_troi(s * 44.6, y, 5.18) for y in ((15, 25, 34.6, 44.4) if y0 < 50 else (76, 86, 95.6, 105.4))]
    thap_cho()
    for x, f in ((4.35, sao_co),): ong([(x, 1.2, 9.4), (x, 1.2, 18.0)], .05, .03, 'nh_trang', 8); f(x, 1.2, 17.8, 2.4, 180 if x < 0 else 0)
    [hop(s * x - .18, s * x + .18, -.55, -.5, 2.9, 3.3, 'den') for s in () for x in ()]
def ganh_hang(x, y, goc, hoa=('vang', 'hong')):
    """Quang gánh: đòn tre cong, hai thúng có dây treo, đầy hoa quả; đặt trên vai người đứng ở (x, y)."""
    vat_ganh()
    with khung(x, y, goc):
        ong([(-.85, .1, 1.33), (-.4, .1, 1.42), (0, .1, 1.45), (.4, .1, 1.42), (.85, .1, 1.33)], .022, .022, 'tre_', 7)
        for i, s in enumerate((-1, 1)):
            q = s * .80; [thanh((q, .1, 1.33), (q + .27 * C_(a), .1 + .27 * S_(a), .52), .012, .012, 'tre_') for a in (.8, 2.4, 3.9, 5.5)]; tien(q, .1, [(.20, .30), (.29, .52), (.30, .54), (.27, .53)], 'thung_', 22); R = random.Random(i + 3); [bau(q + R.uniform(-.17, .17), .1 + R.uniform(-.17, .17), .55 + R.uniform(0, .05), .052, .052, .05, ('qua_cam', 'qua_xanh')[i], 9, 6) for _ in range(34)]
def sap_hang(x, y, goc, hat=0):
    """Sạp trái cây ba bậc trong chợ: mâm nghiêng về lối đi, trái cây xếp chóp, bó hoa và nón lá treo trên."""
    vat_ganh(); R = random.Random(hat); C = ('qua_cam', 'qua_xanh', 'qua_do', 'qua_vang')
    with khung(x, y, goc):
        hop(-1.2, 1.2, 0, 1.0, 0, .62, 'go'); [hop(-1.2, 1.2, .32 * i, .32 * i + .34, .60 + .16 * i, .66 + .16 * i, 'thung_') for i in range(3)]; [tru(e * 1.18, 1.0, .025, 0, 2.5, 'tre_', 6) for e in (-1, 1)]; thanh((-1.2, 1.0, 2.45), (1.2, 1.0, 2.45), .04, .04, 'tre_')
        for i in range(3):
            for j in range(5):
                m = C[(i + j + hat) % 4]; [bau(-.96 + .48 * j + u * .10, .16 + .32 * i + w * .09, .71 + .16 * i + h_, .055, .055, .052, m, 8, 5) for h_, G_ in ((0, [(-1.5, -1), (-.5, -1), (.5, -1), (1.5, -1), (-1.5, 0), (-.5, 0), (.5, 0), (1.5, 0), (-1, 1), (0, 1), (1, 1)]), (.08, [(-1, -.5), (0, -.5), (1, -.5), (-.5, .5), (.5, .5)]), (.15, [(-.5, 0), (.5, 0)])) for u, w in G_]
        [tien(-1.0 + .5 * j, .92, [(.21, 1.98 + .05 * (j % 2)), (.10, 2.10 + .05 * (j % 2)), (.005, 2.22 + .05 * (j % 2))], 'non_la', 18) for j in range(5)]
def vat_ganh():
    for t, c in (('qua_cam', (.75, .26, .02)), ('qua_xanh', (.14, .30, .04)), ('qua_do', (.48, .03, .02)), ('qua_vang', (.80, .52, .05)), ('non_la', (.62, .52, .32)), ('tre_', (.38, .24, .09))): M.setdefault(t, vl(t, c, .5))
    M.setdefault('thung_', nhieu('thung_', (.30, .19, .075), (.42, .28, .12), 14, .85))
def doi_non(ma, x, y, goc):
    """Người đội nón lá."""
    from xep_nguoi import nguoi; vat_ganh(); o = nguoi(ma, x, y, goc, s=1.0)
    if o: V = [v.co for v in o.data.vertices]; h = max(v.z for v in V); T_ = [v for v in V if v.z > h - .10]; q = K_.KH[-1].inverted() @ (o.matrix_world @ Vector((sum(v.x for v in T_) / len(T_), sum(v.y for v in T_) / len(T_), h))); tien(q.x, q.y, [(.225, q.z - .085), (.215, q.z - .075), (.10, q.z + .045), (.004, q.z + .125)], 'non_la', 24)
def nguoi_cho():
    """Sáng họp chợ: người bán gánh trái cây đi ngang cổng, cô áo dài xách giỏ quay lại nhìn, khách vào chợ, xe máy dựng sát hiên."""
    dat_nguoi([('c', -4.6, -13.2, (-8.4, -17.0)), ('b', -3.9, -12.8, (0, 0)), ]); doi_non('hk10', -8.4, -17.0, 65); doi_non('hk05', 11.5, -9.0, -10); ganh_hang(-8.4, -17.0, 155); bai_xe_(-33, -3.7, .66, 0, 17, 90, .10, 3); bai_xe_(12.6, -3.7, .66, 0, 24, 90, .10, 5); xich_lo_(-1.0, -17.6, 20, .10); xich_lo_(3.2, -19.0, 12, .10); ganh_hang(11.5, -9.0, 80)
    dong_nguoi([(-34, -11.5, -2.0, -.7, 9, 'doc'), (11.5, 46, -2.2, -.7, 14, 'doc'), (-3.6, 3.6, -5.0, -1.0, 7, (0, 6)), (-1.0, 1.0, 1.0, 7.5, 4, (0, 9)), (-10, 12, -12, -4.6, 9, (0, 2)), (-12, 34, -12, -4.6, 9, None), (2, 34, -15, -9, 7, 'doc')], 23, (-15.5, -26.5), [(-8.4, -17, 2.4), (-4.4, -13.1, 2.2), (-1, -17.6, 2.2), (3.2, -19, 2.2)]); dong_xe([(-4, 46, -16.0, 0, 7), (6, 48, -20.5, 180, 7)], 7, .105); la_rung(-20, 14, -20, -6, 46, .112, 21)
def san_cho():
    """Vỉa hè gạch đỏ, vạch người đi bộ, bụi xén và chậu cây hai bên cổng, hàng cây trong bồn trước chợ."""
    lt(cn(-75, 75, -24, -4.2), -.2, .105, 'nhua_tp' if 'nhua_tp' in M else 'nhua')
    for x in (-13.6, 13.6): [hop(x - 4.2 + 1.05 * i, x - 4.2 + 1.05 * i + .55, -9.6, -5.2, .10, .118, 'nh_trang') for i in range(9)]
    for s in (-1, 1): [sap_hang(s * 1.55, 1.6 + 2.6 * i, 90 * s, i + (s > 0)) for i in range(3)]; [sap_hang(s * 7.55 + e * 1.0, .55, 0, 3 + e) for e in (-1, 1)]; den_toa(s * 7.5, .4, 2.9, 40, (1, .80, .55), .2)
    [den_toa(0, y, 4.0, 90, (1, .80, .55), .25) for y in (2.0, 5.0)]
    for s in (-1, 1): [bui_xen(s * x, y, 1.0 + .2 * (i % 2)) for i, (x, y) in enumerate(((3.6, -1.6), (4.5, -1.5), (5.2, -2.2), (4.0, -2.5)))]; [(hop(s * x - .8, s * x + .8, -23.6, -22.0, .1, .8, 'nh_trang'), bui_xen(s * x, -22.8, 2.2)) for x in (22, 28, 34, 40)]
    [den_co(s * x, -3.4, 6.5, bong=2) for s in (-1, 1) for x in (17, 34)]; nha_pho_them('cho_ben_thanh', [(-110, 158, 110, 158), (-110, 186, 110, 186), (-110, 214, 110, 214), (72, -5, 72, 150), (100, -5, 100, 150), (130, 0, 130, 200), (-74, 150, -74, -5), (-104, 150, -104, -5), (-134, 150, -134, -5)])

# >>> nha_hat
# ---------------- 3. Nhà hát Thành phố
def vat_lieu_nha_hat():
    M.update(nt_tuong=nhieu('v_ntt', (.655, .610, .585), (.705, .665, .640), .35, .8), nt_be=nhieu('v_ntb', (.50, .385, .315), (.55, .43, .355), .45, .85), nt_nau=nhieu('v_ntn', (.215, .115, .060), (.265, .150, .082), .6, .88), nt_chi=nhieu('v_ntc', (.46, .36, .26), (.52, .42, .31), .6, .85), nt_mai=nhieu('v_ntm', (.185, .016, .020), (.255, .028, .030), 1.5, .75), nt_sat=vl('nt_sat', (.33, .31, .29), .5, .2), nt_vang=vl('nt_vang', (.42, .25, .09), .7), nt_m1=vl('nt_m1', (.27, .33, .24), .7), nt_m2=vl('nt_m2', (.50, .47, .33), .7), nt_m3=vl('nt_m3', (.55, .30, .24), .7), nt_m4=vl('nt_m4', (.50, .36, .12), .7), nt_m5=vl('nt_m5', (.14, .22, .19), .7), nt_da=nhieu('v_ntd', (.26, .255, .245), (.34, .33, .315), 1.0, .85))
    hang_ngoi('nt_mai', .30, .35); M.update(nt_anh=phat_('nt_anh', (1, .55, .22), 2.2), nt_anh2=phat_('nt_anh2', (1, .56, .24), .55), nt_anh3=phat_('nt_anh3', (1, .58, .28), .13), nt_kinh=vl('nt_kinh', (.30, .17, .07), .12))
    for k in ('nt_tuong', 'nt_be', 'nt_nau', 'nt_chi', 'nt_mai'): M[k]['be_mat'] = 'vua'
    M['nt_da']['be_mat'] = 'da'; M['nt_kinh']['be_mat'] = 'khong'
    cu_hoa('nt_tuong', .22, .45, 0, 0, .15, .25, .1); cu_hoa('nt_be', .12, .35, 0, 0, .1, .25, .1); cu_hoa('nt_nau', .20, .45, 0, .05, .15, .4, .1, lot=(.40, .30, .21)); cu_hoa('nt_mai', .25, .25, 0, 0, 0, .55, .1, .9); cu_hoa('nt_da', 0, .4, 0, 0, .2, .4, .1)
def phat_(ten, mau, manh):
    m = K_.phat(ten, mau, manh); m['be_mat'] = 'khong'; return m
def canh_thien_than(x, y, z, L, s, m, n=9, xoe=58):
    """Cánh thiên thần lớn vươn xiên lên, hai lớp lông; s: phía."""
    for lop, (k, w) in enumerate(((1, .15), (.62, .17))):
        for i in range(n):
            t = i / (n - 1); g = math.radians(58 - xoe * t); l = L * k * (1 - .45 * t); g_ = g if s > 0 else PI - g; x0, z0 = x + s * L * .16 * t, z - L * .10 * t; day_([(x0, y - .05 * lop, z0), (x0 + l * .5 * C_(g_ + s * .22), y + .02 - .06 * lop, z0 + l * .5 * S_(g_ + s * .22)), (x0 + l * C_(g_), y + .05 - .05 * lop, z0 + l * S_(g_))], [L * .030, L * w * .36, L * .018], m, 6)
def _phu_dieu_dung(kieu):
    """Phù điêu đứng trên mảng tường: 0: khiên trứng dài có hoa lá thòng; 1: đôi trẻ ôm nhạc cụ giữa cuộn lá."""
    R = random.Random(21 + kieu); m = T
    if kieu == 0:                                # cao khoảng 3,3 m, gốc ở tâm
        bau(0, -.10, .25, .30, .16, .52, m, 16, 10); vanh_dung(0, 0, 0, .01, 0, .01, m, n=4) if False else None; [bau(.42 * C_(a), -.08, .25 + .66 * S_(a), .085, .09, .10, m, 7, 5) for a in [2 * PI * i / 22 for i in range(22)]]; [la_(0, .85, .55, .20, PI / 2 + .42 * e, -.10, m) for e in range(-3, 4)]; bau(0, -.14, 1.02, .16, .13, .17, m, 9, 6)
        for s in (-1, 1): cuon(s * .42, .92, .20, m, s, 2.2, -.10, .2); cuon(s * .46, -.38, .20, m, -s, .4, -.10, .2); cuon(s * .20, -.70, .15, m, s, .4, -.10, .2); [la_(s * .40, .5 - .32 * i, .34, .15, (.3 if s > 0 else PI - .3) - s * .35 * i, -.06, m) for i in range(4)]
        [(bau(0, -.10, -.78 - .16 * i, .13 - .017 * i, .09, .11, m, 8, 5), [la_(0, -.72 - .16 * i, .27 - .03 * i, .13, -PI / 2 + s * .85, -.05, m) for s in (-1, 1)]) for i in range(6)]
    else:                                        # mảng gần vuông 1,5 x 1,8
        hop(-.74, .74, -.02, .02, -.92, .92, 'nt_tuong')
        for s in (-1, 1): nguoi_dung(s * .30, -.10, -.62, 1.18, m, ('gio', 'ngang') if s < 0 else ('ngang', 'gio'), -s * 18, .06 * s, False); cuon(s * .54, -.62, .20, m, s, .3, -.08, .2); cuon(s * .56, .58, .16, m, -s, 2.2, -.07, .2); [la_(s * (.15 + .14 * i), -.72, .30, .14, PI / 2 - s * (1.2 - .5 * i), -.05, m) for i in range(4)]
        bau(0, -.12, -.10, .15, .10, .24, m, 10, 7); [ong([(-.10 + .05 * i, -.2, .10), (-.12 + .06 * i, -.2, .52)], .012, .012, m, 4) for i in range(5)]; chum(0, -.62, .30, 16, R, -.08, m); [la_(R.uniform(-.6, .6), R.uniform(-.8, .8), .26, .12, R.uniform(0, 6), -.02, m) for _ in range(20)]
def khung_uon(w, h, m):
    """Khung sắt uốn trên đầu cửa: cung lớn, cuộn xoắn hai bên; gốc ở tâm cạnh dưới."""
    r = w / 2; ong([(-r, 0, .0), (-r * .6, 0, h * .30), (0, 0, h * .42), (r * .6, 0, h * .30), (r, 0, 0)], .035, .035, m, 5); [vanh_dung(s * r * .52, h * .66, r * .30, r * .37, -.03, .03, m, n=16) for s in (-1, 1)]; [cuon(s * r * .52, h * .66, r * .24, m, s, 0, 0, .16) for s in (-1, 1)]; vanh_dung(0, h * .80, r * .20, r * .27, -.03, .03, m, n=14); [ong([(s * r * .15, 0, h * .42), (s * r * .10, 0, h * .62)], .02, .02, m, 5) for s in (-1, 1)]; [cuon(s * r * .86, h * .30, r * .13, m, -s, 1, 0, .16) for s in (-1, 1)]
def nha_hat():
    """Nhà hát Thành phố: vòm lớn có vành phù điêu, cụm khiên và hai thiên thần, tranh ghép trong lòng vòm, hai tượng nữ đỡ ban công, bậc thềm xòe ba phía, mái đỏ hai khối."""
    vat_lieu_nha_hat(); N, B, G, m = T, 'nt_be', 'nt_tuong', 'nt_nau'; w, wc, yw = 16.15, 10.7, 1.0; Rr = random.Random(2)
    PH = [(0, 3.02), (.42, 3.02), (.42, 3.55), (.34, 3.66), (.34, 3.92), (.26, 4.05), (.20, 4.38), (.12, 4.55), (0, 4.6)]                      # bệ trắng nhiều gờ
    def nen(P):                                  # chân nâu có chỉ nhạt, bệ trắng, bộ mái
        phao(P, [(0, 0), (.34, 0), (.34, 3.02), (0, 3.02)], m, False); [phao(P, go_(z, .07, .365), 'nt_chi', False) for z in (1.98, 2.38, 2.78)]; phao(P, PH, N, False)
        phao(P, [(0, 11.92), (.16, 11.95), (.20, 12.10), (.20, 12.22), (0, 12.25)], N, False); phao(P, [(0, 13.15), (.10, 13.18), (.16, 13.32), (.30, 13.42), (.34, 13.62), (.52, 13.72), (.57, 13.92), (.57, 14.02), (0, 14.10)], N, False); phao(P, go_(14.08, 1.14, .08), B, False); phao(P, go_(15.22, .16, .20), N, False)
    def o_lan_can(x0, x1, y):                    # ô con tiện ngắn khoét trong tường chắn
        hop(x0 - .1, x1 + .1, y - .20, y + .1, 14.36, 15.10, N); hop(x0, x1, y - .215, y + .1, 14.46, 15.0, 'nt_chi'); n = round((x1 - x0) / .24); [tien(x0 + (x1 - x0) * (i + .5) / n, y - .26, [(.05, 14.46), (.09, 14.62), (.04, 14.82), (.07, 14.92), (.07, 15.0)], N, 8) for i in range(n)]
    CS0 = dict(z=5.95, w=2.15, h=4.60, vom=1.0, kieu='ho', day=.42)
    CART = _mau_('nt_c0', lambda: _phu_dieu_dung(0)); NHAC = _mau_('nt_c1', lambda: _phu_dieu_dung(1)); COT = _mau_('nt_cot', lambda: (cot(0, 0, 0, 7.72, .46, B, 'ionic'), hop(-.68, .68, -.68, .68, 0, .24, N), tien(0, 0, [(.66, .24), (.68, .32), (.56, .42), (.60, .52), (.50, .60)], N, 20), tien(0, 0, [(.42, 7.02), (.50, 7.08), (.42, 7.14), (.42, 7.24), (.56, 7.38)], N, 20), hop(-.62, .62, -.62, .62, 7.52, 7.73, N), [cuon(sx * .46, 7.32, .20, N, sx, 1.2, sy * .52, .24) for sx in (-1, 1) for sy in (-1, 1)])); DAY = _mau_('nt_day', lambda: (bau(0, -.10, 0, .20, .12, .22, N, 10, 7), [cuon(s * .30, .02, .16, N, s, 2.2, -.07, .22) for s in (-1, 1)], [la_(s * (.35 + .16 * i), -.02 - .02 * i, .36 - .03 * i, .17, (.15 if s > 0 else PI - .15) + s * (.5 if i % 2 else -.5), -.05, N) for s in (-1, 1) for i in range(5)], chum(0, -.1, .3, 9, random.Random(1), -.07, N)))
    # ---- hai cánh bên của mặt tiền
    for s in (-1, 1):
        a, b_ = sorted((s * wc, s * w)); c_ = s * 12.45
        with khung(0, yw):
            mat_dung((a, b_, 0, 14.1), [dict(CS0, x=c_), dict(x=c_ - s * .4, z=1.35, w=.95, h=1.05, vom=0, kieu='toi', day=.7)], G); kinh_do(c_, 5.95, 2.15, 4.60, 1.0, .30, 'da_tuong', 3, 4, 'nt_anh3'); vien(c_, 5.95, 2.15, 4.60, 1.0, .20, .10, N, False, 22); hop(c_ - 1.45, c_ + 1.45, -.26, .02, 5.72, 5.94, N); hop(c_ - 1.02, c_ + 1.02, .10, .2, 5.95, 6.75, 'nt_chi'); [hop(c_ + e * 1.25 - .19, c_ + e * 1.25 + .19, -.14, .02, 9.30, 9.55, N) for e in (-1, 1)]
            with khung(c_, .30, 0, 9.28): khung_uon(2.0, 1.15, 'da_tuong')
            dat_(DAY, c_, -.08, 10.75, .72); vong_hoa(c_ - .95, c_ + .95, 5.45, .42, N, -.05, .06); hop(c_ - 1.15, c_ + 1.15, -.05, .02, 5.52, 5.58, N)
            for e in (s * 14.93,): hop(e - .72, e + .72, -.14, .02, 4.55, 11.6, B); hop(e - .80, e + .80, -.22, .02, 11.55, 11.92, N); hop(e - .80, e + .80, -.20, .02, 4.5, 4.85, N)
            hop(*sorted((s * 10.75, s * 11.0)), -.05, .02, 4.6, 11.9, B); dat_(DAY, c_, -.06, 12.68, .95); c0 = c_ - s * .4; [ (cuon(c0 + e * .62, 2.42, .13, N, e, 2, -.44, .25), hop(c0 + e * .62 - .10, c0 + e * .62 + .10, -.46, -.3, 1.7, 2.42, N)) for e in (-1, 1)]; hop(c0 - .48, c0 + .48, -.385, .0, 1.35, 2.40, 'toi_')
        o_lan_can(*sorted((s * 11.35, s * 12.75)), yw); o_lan_can(*sorted((s * 13.35, s * 14.85)), yw)
        # ---- khối nhô: trụ dẹt ngoài, mảng phù điêu, cặp cột tròn
        a, b_ = sorted((s * 5.35, s * wc)); mat_dung((a, b_, 0, 14.1), [], G); hop(s * wc - .02, s * wc + .02, 0, yw + .1, 0, 14.1, G)
        hop(*sorted((s * 9.35, s * 10.55)), -.16, .02, 4.55, 11.6, B); hop(*sorted((s * 9.28, s * 10.62)), -.24, .02, 11.55, 11.92, N); hop(*sorted((s * 9.28, s * 10.62)), -.22, .02, 4.5, 4.85, N); hop(*sorted((s * 7.18, s * 7.55)), -.14, .02, 4.55, 11.92, B)
        q = s * 8.48; vien(q, 7.05, 1.40, 4.45, 0, .08, .08, N); hop(q - .78, q + .78, -.10, .02, 6.97, 7.06, N); dat_(CART, q, -.04, 9.45, (1.0, 1, 1.05)); hop(q - .86, q + .86, -.05, .02, 4.75, 6.75, N); dat_(NHAC, q, -.06, 5.75, (1.0, 1, 1.02)); dat_(DAY, q + s * .35, -.06, 12.68, 1.0)
        hop(*sorted((s * 4.72, s * 7.12)), -1.25, .02, 0, 3.02, m); P = [(s * 4.72, .02), (s * 4.72, -1.0), (s * 7.12, -1.0), (s * 7.12, .02)]; P = P if s > 0 else P[::-1]; lt(P, 3.0, 4.58, N); phao(P, PH, N, False); [phao(P, go_(z, .07, .275), 'nt_chi', False) for z in (1.98, 2.38, 2.78)]
        [dat_(COT, s * x, -.55, 4.58) for x in (5.22, 6.62)]; [hop(s * x - .34, s * x + .34, -.10, .02, 4.6, 12.2, B if x == 9 else G) for x in ()]
        hop(*sorted((s * 4.62, s * 7.22)), -1.12, .02, 12.30, 12.55, N); hop(*sorted((s * 4.70, s * 7.14)), -1.04, .02, 12.55, 13.2, G); dat_(DAY, s * 5.92, -1.08, 12.88, 1.0); P = [(s * 4.70, .02), (s * 4.70, -1.04), (s * 7.14, -1.04), (s * 7.14, .02)]; P = P if s > 0 else P[::-1]; phao(P, [(0, 13.18), (.12, 13.22), (.18, 13.36), (.30, 13.46), (.34, 13.64), (.46, 13.74), (.50, 13.94), (.50, 14.02), (0, 14.05)], N, False)
        o_lan_can(*sorted((s * 7.95, s * 9.35)), 0)
        # chân vòm và má trong
        hop(*sorted((s * 4.60, s * 5.35)), -.02, 4.6, 2.3, 13.7, G); hop(*sorted((s * 4.55, s * 4.62)), .3, 4.4, 4.6, 13.7, B)
    nen([(-w, 64.8), (-w, yw), (-wc, yw), (-wc, 0), (-7.0, 0)]); nen([(7.0, 0), (wc, 0), (wc, yw), (w, yw), (w, 64.8)])
    # ---- vành vòm lớn
    zc = 13.7; Y = 4.3
    for r0, r1, y0, y1, mm in ((4.60, 4.86, -.42, 4.8, N), (4.86, 5.02, -.62, 3.6, N), (5.02, 5.14, -.52, 3.6, N), (5.14, 6.14, -.40, 3.6, G), (6.14, 6.28, -.62, 4.8, N), (6.28, 6.46, -.86, 4.8, N), (6.46, 6.62, -1.0, 4.8, N)): vanh_dung(0, zc, r0, r1, y0, y1, mm, 0, 180, 56)
    [thanh((6.20 * C_(a), -.70, zc + 6.20 * S_(a)), (6.34 * C_(a), -.70, zc + 6.34 * S_(a)), .16, .16, N) for a in [PI * (i + .5) / 58 for i in range(58)]]
    for a0 in (22, 47, 68, 112, 133, 158):       # sáu mảng dây hoa lá theo cung
        for i in range(9): a = math.radians(a0 + (i - 4) * 2.1); r = 5.64 + .13 * S_(i * 1.3); la_(r * C_(a), zc + r * S_(a), .46 - .05 * abs(i - 4), .21, a + PI / 2 * (1 if i % 2 else -1) + (.6 if i % 3 else -.5), -.46, N); bau(r * C_(a), -.47, zc + r * S_(a), .10 + .05 * (i == 4), .10, .10 + .05 * (i == 4), N, 8, 5)
        a = math.radians(a0); [cuon(5.64 * C_(a + e * .07), zc + 5.64 * S_(a + e * .07), .20, N, e, a, -.46, .22) for e in (-1, 1)]
    vanh_dung(0, zc, 4.55, 4.61, .2, 4.4, B, 0, 180, 48); [vanh_dung(0, zc, 4.42, 4.56, y, y + .16, N, 0, 180, 48) for y in (3.0,)]
    # ---- đáy hốc: ba ô cửa chữ nhật, tranh ghép bán nguyệt
    with khung(0, Y):
        CC = ((-3.12, 1.86), (0, 2.45), (3.12, 1.86)); mat_dung([(-4.6, 2.3), (4.6, 2.3), (4.6, zc)] + [(4.6 * C_(PI * i / 36), zc + 4.6 * S_(PI * i / 36)) for i in range(1, 36)] + [(-4.6, zc)], [cua_ho(x, 2.3, w_, 3.35, 0, day=.3) for x, w_ in ((-2.95, 1.8), (0, 2.2), (2.95, 1.8))] + [dict(x=x, z=8.0, w=w_, h=3.55, vom=.35, kieu='ho', day=.35) for x, w_ in CC], B); [kinh_do(x, 8.0, w_, 3.55, .35, .23, 'da_tuong', 4 if x == 0 else 2, 5, 'nt_anh2') for x, w_ in CC]
        for x, w_ in CC:
            hop(x - w_ / 2, x + w_ / 2, -.03, .0, 11.5, 12.95, 'toi_')
            with khung(x, -.08, 0, 11.35): khung_uon(w_, 1.55, 'nt_sat')
        for x in (-1.82, 1.82, -4.32, 4.32): hop(x - .30, x + .30, -.24, .02, 8.0, 12.55, G); hop(x - .40, x + .40, -.32, .02, 12.45, 12.70, N); hop(x - .36, x + .36, -.42, .02, 8.0, 8.35, N)
        hop(-4.6, 4.6, -.12, .02, 12.95, 13.45, G); hop(-4.6, 4.6, -.18, .02, 13.45, 13.58, N); hop(-4.6, 4.6, -.20, .02, 12.85, 12.97, N)
        for r0, r1, y in ((3.42, 3.66, -.16), (1.76, 1.98, -.14)): vanh_dung(0, 13.6, r0, r1, y, .02, N, 0, 180, 44)
        nt, nr = 96, 11                          # tranh ghép mảnh: nền xanh rêu, vòng lá, hình người, trái vàng
        for j in range(nr):
            for i in range(nt):
                a, t = (i + .5) / nt, (j + .5) / nr; u = a * 7; k = abs(u - round(u - .5) - .5); f = math.hypot(k * 1.45, (t - .45) * 1.1); c_ = 'nt_m3' if f < .20 else 'nt_m2' if f < .34 else ('nt_m4' if abs(t - .5 - .32 * S_(a * 44)) < .09 else 'nt_m5' if abs(t - .5 - .32 * S_(a * 44 + 1.4)) < .10 else 'nt_m1'); c_ = Rr.choice(('nt_m1', 'nt_m2', 'nt_m5')) if Rr.random() < .14 else c_
                P = [(1.99 + 1.42 * (j + d) / nr, PI * (i + e) / nt) for d, e in ((.06, .06), (.94, .06), (.94, .94), (.06, .94))]; khoi([(r * C_(q), -.035, 13.61 + r * S_(q)) for r, q in P], [(0, 1, 2, 3)], c_)
        vanh_dung(0, 13.6, 1.98, 3.43, -.03, .0, 'nt_m2', 0, 180, 44); ban([(1.76 * C_(PI * i / 24), 13.6 + 1.76 * S_(PI * i / 24)) for i in range(25)], -.03, 0, 'nt_vang')
        hop(-1.15, 1.15, -.07, .0, 13.62, 13.74, N); hop(-1.05, 1.05, -.07, .0, 14.40, 14.50, N); ban([(-1.15, 14.5), (1.15, 14.5), (0, 14.98)], -.06, .0, N); [hop(x - .035, x + .035, -.06, .0, 13.74, 14.40, N) for x in [-1.0 + .222 * i for i in range(10)]]; [bau(.0 + 1.42 * C_(a), -.05, 13.62 + 1.42 * S_(a), .11, .04, .11, 'nt_m4', 7, 4) for a in [PI * (i + .5) / 13 for i in range(13)]]
        # sảnh dưới ban công: diềm phù điêu, cửa kính
        hop(-4.6, 4.6, -.18, .02, 5.95, 6.95, G); [dat_(DAY, x, -.20, 6.45, 1.0) for x in (-3, -1, 1, 3)]
        for x, w_ in ((-2.95, 1.8), (0, 2.2), (2.95, 1.8)): hop(x - w_ / 2, x + w_ / 2, .24, .27, 5.0, 5.65, 'nt_anh'); [hop(x + e - .04, x + e + .04, .18, .28, 2.3, 5.65, 'nt_sat') for e in (-w_ / 2 + .04, 0, w_ / 2 - .04)]; hop(x - w_ / 2, x + w_ / 2, .18, .28, 4.75, 4.85, 'nt_sat')
    # ---- ban công và hai tượng nữ đỡ
    hop(-4.62, 4.62, .15, Y + .02, 7.05, 7.60, G); hop(-4.62, 4.62, -.50, .16, 7.05, 7.62, N); hop(-2.55, 2.55, -.85, .0, 7.0, 7.72, N); hop(-4.70, 4.70, -.62, Y, 7.62, 7.92, N); hop(-2.65, 2.65, -.98, .0, 7.72, 7.96, N); dat_(DAY, 0, -.92, 7.38, 1.25); [la_(0, 7.32, .5, .2, PI / 2 + .45 * e, -.95, N) for e in range(-3, 4)]
    def sat_hoa(x0, x1, y):
        hop(x0, x1, y - .03, y + .03, 8.86, 8.93, 'nt_sat'); [hop(x0, x1, y - .015, y + .015, z, z + .03, 'nt_sat') for z in (8.02, 8.74)]; n = max(1, round((x1 - x0) / .72)); p = (x1 - x0) / n
        for i in range(n): c_ = x0 + p * (i + .5); [cuon(c_ + e * .17, 8.38 + d * .16, .16, 'nt_sat', e, d, y, .10) for e in (-1, 1) for d in (-1, 1)]; hop(x0 + p * i - .02, x0 + p * i + .02, y - .02, y + .02, 7.92, 8.88, 'nt_sat')
        hop(x1 - .02, x1 + .02, y - .02, y + .02, 7.92, 8.88, 'nt_sat')
    sat_hoa(-4.6, -2.6, -.50); sat_hoa(2.6, 4.6, -.50); sat_hoa(-2.55, 2.55, -.86)
    for s in (-1, 1): hop(s * 1.72 - .42, s * 1.72 + .42, -.75, .12, 2.28, 3.62, 'nt_da'); hop(s * 1.72 - .47, s * 1.72 + .47, -.80, .17, 3.50, 3.64, 'nt_da'); nguoi_dung(s * 1.72, -.32, 3.62, 3.46, N, ('do', 'do'), -s * 6, s * .055); hop(s * 1.72 - .32, s * 1.72 + .32, -.62, .0, 6.96, 7.08, N)
    # ---- cụm đỉnh vòm: khiên, đầu lá cọ, hai thiên thần nghiêng tựa
    with khung(0, -.95, 0, 20.0):
        hop(-2.0, 2.0, .0, 2.0, -.2, .35, N); bau(0, -.35, 1.05, .82, .42, 1.02, N, 22, 14); vanh_dung(0, 0, 0, .01, 0, .01, N, n=3) if False else None; [bau(1.0 * C_(a), -.30, 1.05 + 1.20 * S_(a), .17, .18, .17, N, 8, 6) for a in [2 * PI * i / 24 for i in range(24)]]
        for i in range(-4, 5): g = PI / 2 + .24 * i; day_([(.12 * i, -.15, 2.05), (.12 * i + .5 * C_(g), -.2, 2.05 + .5 * S_(g)), (.12 * i + (1.12 - .10 * abs(i)) * C_(g), -.12, 2.05 + (1.12 - .10 * abs(i)) * S_(g))], [.07, .13, .04], N, 7)
        bau(0, -.45, 2.15, .24, .22, .26, N, 10, 7); [cuon(s * .62, 2.05, .30, N, s, 2.2, -.35, .24) for s in (-1, 1)]
        for s in (-1, 1):
            K_.KH.append(K_.KH[-1] @ Matrix.Translation((s * 1.30, -.62, .10)) @ Matrix.Rotation(s * math.radians(34), 4, 'Y')); nguoi_dung(0, 0, 0, 2.35, N, ('gio', 'ngang') if s > 0 else ('ngang', 'gio'), s * 20, .05 * s); K_.KH.pop()
            canh_thien_than(s * 2.0, -.25, 1.42, 1.75, s, N, 10, 66); cuon(s * 1.0, .05, .52, N, s, 3.4, -.40, .26); cuon(s * 1.95, .20, .34, N, -s, .2, -.30, .26); [la_(s * (.5 + .28 * i), -.15, .62, .26, -PI / 2 + s * (.2 + .2 * i), -.30, N) for i in range(6)]
        [la_(.0, -.1, .9, .3, -PI / 2 + .35 * e, -.35, N) for e in (-2, -1, 0, 1, 2)]; ong([(0, .6, 2.6), (0, .6, 5.6)], .035, .015, 'nt_sat', 6)
    # ---- thân sau: hai mặt bên, lưng, mái
    y1 = 64.8; L = (y1 - yw) / 2; k = 11
    for s in (-1, 1):
        with khung(s * w, (yw + y1) / 2, 90 * s):
            X = [-L + 2 * L * (i + .5) / k for i in range(k)]; mat_dung((-L, L, 0, 14.1), [dict(CS0, x=x) for x in X] + [dict(x=x, z=1.35, w=.95, h=1.05, vom=0, kieu='toi', day=.7) for x in X], G)
            for x in X: kinh_do(x, 5.95, 2.15, 4.60, 1.0, .30, 'da_tuong', 3, 4, 'nt_anh3'); vien(x, 5.95, 2.15, 4.60, 1.0, .20, .10, N, False, 18); hop(x - 1.4, x + 1.4, -.24, .02, 5.72, 5.94, N)
            for x in [-L + .75 + (2 * L - 1.5) * i / k for i in range(k + 1)]: hop(x - .6, x + .6, -.14, .02, 4.55, 11.6, B); hop(x - .68, x + .68, -.22, .02, 11.55, 11.92, N)
        [o_lan_can_(s, y, w, N) for y in [yw + 2 * L * (i + .5) / k for i in range(k)]]
    with khung(0, y1, 180): mat_dung((-w, w, 0, 18), [], G)
    hop(-w + .5, w - .5, 4.5, y1 - .5, 14.0, 14.4, 'nt_da'); [hop(*sorted((s * 5.4, s * (w - .5))), 1.6, 4.52, 14.0, 14.39, 'nt_da') for s in (-1, 1)]; hop(-w + .8, w - .8, 10.6, y1 - 1, .1, 13.9, 'toi_')
    def mansard(x0, x1, ya, yb, z0, z1, d):
        A = [(x0, ya, z0), (x1, ya, z0), (x1, yb, z0), (x0, yb, z0)]; E = [(x0 + d, ya + d * .7, z1), (x1 - d, ya + d * .7, z1), (x1 - d, yb - d, z1), (x0 + d, yb - d, z1)]; [mai_phang([A[i], A[(i + 1) % 4], E[(i + 1) % 4], E[i]], 'nt_mai', .30, .03, False) for i in range(4)]; khoi(E, [(0, 1, 2, 3)], 'nt_mai'); [thanh(E[i], E[(i + 1) % 4], .28, .20, N if i == 9 else 'nt_mai', 8) for i in range(4)]; [thanh(A[i], E[i], .22, .18, 'nt_mai', 8) for i in range(4)]; thanh((E[0][0], E[0][1] - .05, z1 + .12), (E[1][0], E[1][1] - .05, z1 + .12), .22, .14, N)
    mansard(-14.9, 14.9, 4.75, 63, 14.3, 20.0, 2.3); mansard(-9.75, 9.75, 4.7, 44, 14.3, 22.0, 2.3); [tien(x, y, [(.06, 19.9), (.06, 20.3), (.03, 20.4), (.015, z)], 'nt_sat', 6) for x, y, z in ((-11.8, 7, 24.2), (11.8, 7, 24.2))]
    # ---- bậc thềm 13 cấp xòe ba phía, bệ đá thấp hai đầu
    n = 13; hz = 2.3 / n; hop(-4.6, 4.6, -.6, Y + 6, 2.1, 2.3, 'nt_da'); [hop(x - .5, x + .5, Y + 5.9, Y + 6, 2.3, 7, 'nt_be') for x in range(-5, 6)]; hop(-4.6, 4.6, Y + .5, Y + 6, 6.9, 7.0, 'nt_tuong')
    for i in range(n): e = i * .37; lt([(-4.62 - i * .56, .3), (-4.62 - i * .56, -1.30 - e), (4.62 + i * .56, -1.30 - e), (4.62 + i * .56, .3)], 0, 2.3 - hz * i - (.004 if i else 0), 'nt_da')
    for i in range(1, n): e = i * .37; hop(-4.62 - i * .56 - .01, 4.62 + i * .56 + .01, -1.33 - e, -1.29 - e, 2.3 - hz * i - .055, 2.3 - hz * i - .02, 'nt_chi') if False else None
    for s in (-1, 1): hop(s * 12.9 - 1.1, s * 12.9 + 1.1, -6.3, -5.4, 0, .55, 'nt_da')
def o_lan_can_(s, y, w, N):
    with khung(s * w, y, 90 * s): hop(-1.6, 1.6, -.20, .1, 14.36, 15.10, N); hop(-1.5, 1.5, -.215, .1, 14.46, 15.0, 'nt_chi'); [tien(-1.5 + 3 * (i + .5) / 12, -.26, [(.05, 14.46), (.09, 14.62), (.04, 14.82), (.07, 15.0)], N, 6) for i in range(12)]
def nguoi_nha_hat():
    """Trước giờ mở màn: khán giả bước lên thềm, một nhóm áo dài đợi bạn, người tài xế chờ, học sinh ngồi nghỉ trên bệ đá."""
    dat_nguoi([('y', -1.7, -3.45, (-.8, 6), 1.42), ('u', -.8, -3.05, (-.3, 6), 1.6), ('t', 2.2, -4.95, (.8, 6), .71), ('c', 3.0, -1.0, (-2, -9), 2.3), ('nhom:csf', -7.0, -7.4, 20), ('g', 5.6, -9.4, (0, 4)), ('b', 6.3, -9.1, (0, 6)), ('e', -11.6, -8.6, (-7, -7)), ('a', 11.2, -13.6, 250), ('j', -.5, 1.6, (0, -9), 2.3)]); from xe_may import xe; xe('con', 17.0, -14.2, 180, .02, 'den')
    dong_nguoi([(-15, 15, -10.8, -6.6, 13, None), (-14, 14, -10.8, -6.4, 9, (0, 2)), (-26, 26, -11.0, -9.6, 5, 'doc')], 31, (-9.5, -31), [(-7, -7.4, 1.8), (6, -9.2, 1.6), (15.6, -9, 1.4), (17.4, -9, 1.2), (-15.6, -9, 1.4), (-17.4, -9, 1.2), (-19.5, -7.6, 3.4)]); dong_xe([(-24, 26, -14.9, 0, 6), (-6, 28, -17.6, 180, 5)], 9, .02); xich_lo_(7.0, -13.4, 0, .02); xich_lo_(10.4, -13.5, 0, .02)
def san_nha_hat():
    """Sân lát đá trước nhà hát, bồn hoa, hàng cây cau hai bên; đường nhựa phía trước."""
    lt(cn(-34, 34, -11.5, 66), -.2, .10, 'lat_san'); hop(-34, 34, -11.75, -11.5, -.1, .16, 'da'); [den_co(s * x, y, 5.0, bong=3) for s in (-1, 1) for x, y in ((18.6, -7.5), (22, 14), (22, 34))]
    for s in (-1, 1):
        [(tru(s * x, -9.0, .62, .1, .62, 'nt_da', 20), khom_hoa(s * x, -9.0, h, 1.3, .55)) for x, h in ((15.6, 'hong'), (17.4, 'vang'))]; lt(cn(*sorted((s * 17.8, s * 21.0)), 3, 60), -.1, .22, 'co'); [cay('cau_vua', s * 19.4, y, .75) for y in range(5, 60, 7)]; [bui_xen(s * 18.6, y, 1.2) for y in range(4, 60, 3)]
    lt(cn(-60, 60, -27, -11.7), -.2, .015, 'nhua_tp' if 'nhua_tp' in M else 'nhua'); la_rung(-16, 16, -11.3, -7, 60, .102, 4); hang_xe_may(-21.5, -7.6, 7, .64, 0, 90, 3, .1)
    [den_hat(s * 8.4, -8.6, .3, (s * 9.0, 0, 9.5), 1500, goc=75) for s in (-1, 1)]; [den_hat(s * 13.4, -7.0, .3, (s * 13.2, 1, 9), 900, goc=75) for s in (-1, 1)]; [den_hat(s * 3.4, -1.0, 8.3, (s * 1.6, 3.8, 14.5), 330, goc=95) for s in (-1, 1)]; den_hat(0, -9.5, .3, (0, -.5, 20), 2200, goc=48); [den_toa(x, 6.2, 5.6, 260) for x in (-2.8, 0, 2.8)]; den_toa(0, 2.0, 6.7, 90)
# <<< nha_hat

# >>> duc_ba
# ---------------- 4. Nhà thờ Đức Bà
def vat_lieu_duc_ba():
    M.update(db_gach=gach_lat('db_gach', (.37, .066, .027), (.52, .118, .048), (.40, .22, .14), .23, .072, .9, .5), db_da=gach_lat('db_da', (.33, .170, .080), (.45, .240, .118), (.22, .120, .062), .95, .46, .9, .5), db_kem=nhieu('v_dbk', (.52, .40, .26), (.63, .50, .34), 1.4, .85), db_sam=nhieu('v_dbs', (.115, .095, .075), (.20, .16, .12), 1.6, .9), db_kemthiec=nhieu('v_dbt', (.40, .43, .47), (.56, .585, .61), .9, .55), db_luoi=nhieu('v_dbl', (.25, .175, .115), (.36, .26, .18), 2, .9), db_ngoi=nhieu('v_dbn', (.42, .115, .038), (.56, .180, .062), 1.2, .8), db_vang=vl('db_vang', (.90, .58, .16), .22, 1.0), db_la=vl('db_la', (.66, .65, .62), .6), db_me=nhieu('v_dbm', (.56, .56, .57), (.70, .70, .70), 1.2, .55), db_do=nhieu('v_dbd', (.15, .045, .035), (.24, .075, .055), 2.5, .3), db_cua=go('db_cua', (.085, .040, .020), (.15, .075, .036)))
    hang_ngoi('db_ngoi', .26, .45)
    for k in ('db_kem', 'db_sam', 'db_luoi', 'db_ngoi'): M[k]['be_mat'] = 'vua'
    M['db_gach']['be_mat'] = 'gach_xay'; M['db_da']['be_mat'] = 'da'; M['db_me']['be_mat'] = 'khong'; M['db_vang']['be_mat'] = 'khong'
    cu_hoa('db_gach', .16, .42, 0, 0, .12, .45, .1); cu_hoa('db_da', .30, .72, 0, 0, .15, .5, .1); cu_hoa('db_kem', .15, .55, 0, 0, .1, .35, .1); cu_hoa('db_kemthiec', 0, .5, 0, 0, 0, .35, 37); cu_hoa('db_ngoi', .15, .25, 0, 0, 0, .4, .1, .9)
def bon_mat(cx, cy, hw, hd, f):
    """Gọi f(i, nửa bề rộng) trong khung của từng mặt nhà chữ nhật: 0 trước, 1 phải, 2 sau, 3 trái."""
    for i, (x, y, g, w) in enumerate(((cx, cy - hd, 0, hw), (cx + hw, cy, 90, hd), (cx, cy + hd, 180, hw), (cx - hw, cy, 270, hd))):
        with khung(x, y, g): f(i, w)
def _thanh_gia(x, y, z, h, m='da_vang'): hop(x - h * .06, x + h * .06, y - h * .06, y + h * .06, z, z + h, m); hop(x - h * .30, x + h * .30, y - h * .06, y + h * .06, z + h * .58, z + h * .72, m)
def _luoi_hoa(w, h, vom=1):
    """Tấm hoa thủng: khung, hàng hoa sáu cánh đan nhau; gốc ở giữa chân."""
    P = lo(0, 0, w, h, vom, 14); ban(P, .10, .12, 'toi_'); n = max(2, round(w / .36)); p = w / n; nz = int((h - .1) / p)
    for j in range(nz):
        for i in range(n):
            x, z = -w / 2 + p * (i + .5), .05 + p * (j + .5)
            if z > h - w / 2 and math.hypot(x, z - (h - w / 2)) > w / 2 - p * .30: continue
            vanh_dung(x, z, p * .40, p * .53, -.02, .06, 'db_luoi', n=12); [hop(x - p * .05, x + p * .05, -.01, .05, z - p * .42, z + p * .42, 'db_luoi'), hop(x - p * .42, x + p * .42, -.01, .05, z - p * .05, z + p * .05, 'db_luoi')]; vanh_dung(x, z, .001, p * .15, -.02, .05, 'db_luoi', n=8)
def luoi_(x, z, w, h, y=.22): dat_(_mau_(f'db_luoi_{w:.2f}_{h:.2f}', lambda: _luoi_hoa(w, h)), x, y, z)
def vanh_luon(X, z, r, b, ra, p=.10, m='db_kem'):
    """Dải vành đá lượn: các vành nửa tròn nối nhau, hai đầu có đoạn ngang; mép ngoài có răng nhỏ."""
    for x in X:
        vanh_dung(x, z, r, r + b, -p, .03, m, 0, 180, 22); [thanh((x + (r + b) * C_(a), -p - .02, z + (r + b) * S_(a)), (x + (r + b + .07) * C_(a), -p - .02, z + (r + b + .07) * S_(a)), .06, .07, m) for a in [PI * (i + .5) / 15 for i in range(15)]]
    for s, x in ((-1, X[0]), (1, X[-1])): hop(*sorted((x + s * r, x + s * (r + b + ra))), -p, .03, z - .10, z + .12, m)
    for a, b_ in zip(X, X[1:]): (b_ - a > 2 * (r + b) + .02) and hop(a + r, b_ - r, -p, .03, z - .10, z + .12, m)
def goc_da(w, z0, z1, m='db_da'):
    """Đá góc xây cài răng, viên dài viên ngắn xen kẽ."""
    n = round((z1 - z0) / .46); h = (z1 - z0) / n
    for i in range(n):
        b = 1.10 if i % 2 else .78
        for s in (-1, 1): hop(*sorted((s * (w + .03), s * (w - b))), -.06, .02, z0 + h * i, z0 + h * (i + 1) - .012, m)
def rang_dai(x0, x1, z0, z1, m='db_kem', p=.16, buoc=.30):
    """Diềm đá khắc hàng vòm nhỏ."""
    hop(x0, x1, -p, .02, z0, z1, m); hop(x0, x1, -p - .08, .02, z1, z1 + .14, m); n = max(1, int((x1 - x0) / buoc)); q = (x1 - x0) / n; r = q * .36; [(vanh_dung(x0 + q * (i + .5), z0 + (z1 - z0) * .45, r * .55, r, -p - .05, -p + .01, m, 0, 180, 8), [hop(x0 + q * (i + .5) + s * r * .78 - r * .22, x0 + q * (i + .5) + s * r * .78 + r * .22, -p - .05, -p + .01, z0 + .04, z0 + (z1 - z0) * .45, m) for s in (-1, 1)]) for i in range(n)]
def cua_mieu():
    """Cửa mái dạng miếu trên chân chóp: hai cột nhỏ, khám vòm nhọn, mái nhọn, sườn mái chạy vào chóp có diềm sắt hoa. Gốc ở chân, mặt trước y=0."""
    Z = 'db_kemthiec'; w = 1.22
    for s in (-1, 1): tien(s * 1.02, .14, [(.17, 0), (.17, .28), (.11, .36), (.10, 2.5), (.17, 2.66), (.17, 2.8)], Z, 10); hop(*sorted((s * 1.10, s * w)), .12, 3.4, 0, 4.55, Z)
    tam([(-w, 0), (w, 0), (w, 2.9), (.0, 6.35), (-w, 2.9)], [lo(0, .75, 1.35, 3.05, 1.5, 12)], .06, Z); ban([(-.72, .7), (.72, .7), (.72, 3.9), (-.72, 3.9)], .9, .95, Z); thanh_lo(lo(0, .75, 1.35, 3.05, 1.5, 12), .06, .95, Z); vien(0, .95, .62, 1.35, 1, .09, .07, 'nh_trang', False); [hop(-.35, .35, .84, .90, .95 + .11 * i, 1.0 + .11 * i, 'nh_trang') for i in range(9)]; ban(lo(0, .95, .62, 1.35, 1, 10), .88, .9, 'toi_')
    hop(-w, w, -.05, .2, .0, .62, Z); [vanh_dung(-.8 + .4 * i, .32, .10, .15, -.09, -.04, Z, n=10) for i in range(5)]
    for s in (-1, 1): thanh((s * (w + .06), -.02, 2.82), (0, -.02, 6.5), .16, .30, Z); hop(*sorted((s * (w - .1), s * (w + .18))), -.10, 3.3, 4.30, 4.62, Z); hop(s * w - .02, s * w + .02, .30, 3.2, 2.9, 4.5, Z); khoi([(s * w, .30, 4.6), (s * w, 3.4, 4.6), (0, 3.4, 5.0), (0, .30, 5.0)], [(0, 1, 2, 3), (3, 2, 1, 0)], Z); [(hop(s * w - .012, s * w + .012, .35 + .3 * i, .372 + .3 * i, 4.6, 5.15 if i % 2 else 5.0, 'chi')) for i in range(10)]; hop(s * w - .012, s * w + .012, .32, 3.2, 4.84, 4.87, 'chi')
    tien(0, -.02, [(.09, 6.3), (.13, 6.55), (.05, 6.7), (.03, 7.0)], Z, 8); hop(-.02, .02, -.04, 0, 6.95, 7.6, 'chi'); hop(-.17, .17, -.04, 0, 7.28, 7.33, 'chi')
def thanh_gia_vang(x, y, z, h=3.73, sai=1.85):
    """Thánh giá mạ vàng mới lắp 2026: cao 3,73 m, sải ngang 1,85 m, đầu cánh loe ba thùy, đế nhiều tầng."""
    m = 'db_vang'; tien(x, y, [(.28, z - .55), (.34, z - .38), (.22, z - .2), (.30, z), (.13, z + .12)], m, 16); hop(x - .085, x + .085, y - .06, y + .06, z, z + h - .2, m); c = z + h * .66; hop(x - sai / 2 + .15, x + sai / 2 - .15, y - .06, y + .06, c - .085, c + .085, m)
    for dx, dz in ((sai / 2 - .14, 0), (-sai / 2 + .14, 0), (0, h * .34 - .14)): [bau(x + dx + .12 * C_(a), y, c + dz + .12 * S_(a), .095, .07, .095, m, 8, 6) for a in (0, PI / 2, PI, -PI / 2)]
    vanh_dung(x, c, .22, .27, y - .04, y + .04, m, n=20)
def duc_ba():
    """Nhà thờ Đức Bà Sài Gòn: hai tháp gạch đỏ góc đá, chóp kẽm, cửa hoa hồng tám lỗ quanh một, hậu cung nhiều múi. Trạng thái không giàn giáo, thánh giá vàng mới."""
    vat_lieu_duc_ba(); G, S, K, D, T, W, WC = 'db_gach', 'db_da', 'db_kem', 'db_sam', 'trang_co', 4.375, 3.92; Z = (9.6, 14.6, 25.2, 36.4); sin_ = S_; tron_ = lambda x, z, r, n=20: [(x + r * C_(2 * PI * j / n), z + r * S_(2 * PI * j / n)) for j in range(n)]
    def mat(i, w, truoc):                        # một mặt tháp, ba tầng dưới
        C = [dict(x=s * 1.02, z=9.95, w=1.25, h=3.35, kieu='ho', day=.25) for s in (-1, 1)] + [dict(x=s * 1.02, z=15.25, w=1.15, h=4.45, kieu='ho', day=.25) for s in (-1, 1)] + [dict(x=0, z=0, P=tron_(0, 21.05, .56), w=0, h=0, kieu='ho', day=.2)]
        if truoc: C.append(dict(x=0, z=.9, w=3.3, h=7.2, kieu='ho', day=1.7, m_trong=G))
        mat_dung((-w, w, 0, Z[2]), C, G, .5)
        for s in (-1, 1): luoi_(s * 1.02, 9.95, 1.25, 3.35); luoi_(s * 1.02, 15.25, 1.15, 4.45); [hop(s * 1.02 - .68, s * 1.02 + .68, -.08, .05, z - .14, z + .01, K) for z in (9.95, 15.25)]
        ban(tron_(0, 21.05, .58), .24, .26, 'toi_'); [vanh_dung(.27 * C_(a), 21.05 + .27 * S_(a), .10, .15, .14, .22, 'db_luoi', n=10) for a in [2 * PI * j / 6 for j in range(6)]]; vanh_dung(0, 21.05, .06, .13, .14, .22, 'db_luoi', n=10); vanh_dung(0, 21.05, .56, .92, -.10, .03, K, n=28)
        vanh_luon((-1.02, 1.02), 12.68, .66, .26, .22); vanh_luon((-1.02, 1.02), 19.12, .62, .30, .10)
        vanh_dung(0, 20.0, 2.42, 2.88, -.16, .03, K, 0, 180, 34); [thanh((2.88 * C_(a), -.19, 20 + 2.88 * S_(a)), (2.97 * C_(a), -.19, 20 + 2.97 * S_(a)), .11, .10, K) for a in [PI * (j + .5) / 34 for j in range(34)]]; vanh_dung(0, 20.0, 2.18, 2.30, -.05, .03, D, 0, 180, 30)
        for s in (-1, 1): hop(*sorted((s * 2.42, s * 2.88)), -.13, .03, 14.95, 19.7, K); hop(*sorted((s * 2.36, s * 2.98)), -.20, .03, 19.7, 20.0, K)
        rang_dai(-w + .8, w - .8, 8.75, 9.35); hop(-w, w, -.24, .02, 14.38, 14.62, S); hop(-w, w, -.16, .02, 14.18, 14.38, S)
        hop(-w + .7, w - .7, -.10, .02, 23.72, 23.86, K); hop(-w + .7, w - .7, -.10, .02, 24.62, 24.74, K); [ban([(x, 24.24 - .26), (x + .26, 24.24), (x, 24.24 + .26), (x - .26, 24.24)], -.07, .02, K) for x in (-2.6, 0, 2.6)]
        if truoc:
            vien(0, .9, 3.3, 7.2, 1, .30, .24, K, False); vanh_dung(0, 6.45, 1.95, 2.45, -.32, .03, K, 0, 180, 30); [thanh((2.45 * C_(a), -.36, 6.45 + 2.45 * S_(a)), (2.56 * C_(a), -.36, 6.45 + 2.56 * S_(a)), .12, .12, K) for a in [PI * (j + .5) / 28 for j in range(28)]]
            for s in (-1, 1): [tien(s * (1.88 + .34 * j), -.32, [(.18, 1.1), (.14, 1.3), (.125, 5.6), (.20, 6.1), (.20, 6.35)], K, 12) for j in (0, 1)]; hop(*sorted((s * 1.62, s * 2.62)), -.55, .02, 6.30, 6.48, K); hop(*sorted((s * 1.66, s * w)), -.62, .02, 0, 1.1, S)
            cua_go(0, .9, 3.3, 5.55, 1.35)
    def cua_go(x, z, w, h, y):                   # cửa gỗ hai cánh nhiều ô, ở sâu trong vòm
        hop(x - w / 2, x + w / 2, y, y + .12, z, z + h, 'db_cua'); hop(x - w / 2, x + w / 2, y - .06, y + .1, z + h, z + h + .22, K); ban([(x + w / 2 * C_(PI * i / 16), z + h + .22 + w / 2 * S_(PI * i / 16)) for i in range(17)], y, y + .1, 'toi_')
        for s in (-1, 1): [hop(x + s * w * .25 - w * .19, x + s * w * .25 + w * .19, y - .05, y, z + h * a, z + h * b, 'db_cua') for a, b in ((.05, .28), (.32, .62), (.66, .95))]; hop(x + s * .08 - .02, x + s * .08 + .02, y - .12, y - .05, z + h * .42, z + h * .50, 'db_vang')
        hop(x - .03, x + .03, y - .06, y, z, z + h, 'toi_')
    LA = _mau_('db_la', lambda: [khoi([(-.60, 0, 0), (.60, 0, 0), (.60, .30, .26), (-.60, .30, .26), (-.60, 0, .06), (.60, 0, .06), (.60, .30, .32), (-.60, .30, .32)], [(0, 1, 5, 4), (4, 5, 6, 7), (3, 2, 1, 0)], 'db_la')])
    def chuong(i, w):                            # tầng chuông thu nhỏ
        mat_dung((-w, w, Z[2], Z[3]), [dict(x=s * 1.05, z=26.3, w=1.25, h=6.5, kieu='ho', day=.65) for s in (-1, 1)], G, .5); goc_da(w, Z[2] + .5, Z[3] - .6); vanh_luon((-1.05, 1.05), 32.18, .72, .34, .42, .12)
        for s in (-1, 1): [dat_(LA, s * 1.05, .10, 26.42 + .42 * j) for j in range(14)]; hop(s * 1.05 - .62, s * 1.05 + .62, .50, .54, 26.3, 32.8, 'toi_'); hop(s * 1.05 - .74, s * 1.05 + .74, -.10, .05, 26.12, 26.3, S)
        n = 17; [hop(-w + 2 * w * (j + .5) / n - .13, -w + 2 * w * (j + .5) / n + .13, -.42, .02, Z[3] - .55, Z[3] - .18, S) for j in range(n)]; hop(-w, w, -.12, .02, Z[3] - .72, Z[3] - .55, S)
    CM = _mau_('db_mieu', cua_mieu)
    for sx in (-1, 1):
        cx = sx * 9.27; bon_mat(cx, W, W, W, lambda i, w: mat(i, w, i == 0)); bon_mat(cx, W, WC, WC, chuong); hop(cx - WC + .6, cx + WC - .6, W - WC + .6, W + WC - .6, 25, 36, 'toi_')
        for ex in (-1, 1):                       # trụ đá góc ở cả hai mặt, giật cấp lên cao
            for ey in (-1, 1):
                for z0, z1, p, b in ((0, Z[0], .78, 1.55), (Z[0], Z[1], .60, 1.42), (Z[1], 20.3, .46, 1.30), (20.3, 24.75, .32, 1.18)):
                    for a_, b_ in (((p, b), (-.02, b - .14)), ((-.02, b - .14), (p - .015, b - .02))):
                        X = sorted((cx + ex * (W + a_[0]), cx + ex * (W + a_[0] - a_[1]))); Y = sorted((W + ey * (W + b_[0]), W + ey * (W + b_[0] - b_[1]))); hop(X[0], X[1], Y[0], Y[1], z0, z1 - .02, S)
                        khoi([(X[0], Y[0], z1 - .02), (X[1], Y[0], z1 - .02), (X[1], Y[1], z1 - .02), (X[0], Y[1], z1 - .02), ((X[0] + X[1]) / 2 - .3, (Y[0] + Y[1]) / 2 - .3, z1 + .30), ((X[0] + X[1]) / 2 + .3, (Y[0] + Y[1]) / 2 - .3, z1 + .30), ((X[0] + X[1]) / 2 + .3, (Y[0] + Y[1]) / 2 + .3, z1 + .30), ((X[0] + X[1]) / 2 - .3, (Y[0] + Y[1]) / 2 + .3, z1 + .30)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], S)
        P = cn(cx - W - .06, cx + W + .06, -.06, 2 * W + .06); phao(P, [(0, 24.80), (.24, 24.84), (.30, 25.0), (.30, 25.2), (.02, 25.34), (-.42, 25.72)], S, True)
        P = cn(cx - WC, cx + WC, W - WC, W + WC); phao(P, [(0, Z[3] - .2), (.46, Z[3] - .18), (.52, Z[3] + .02), (.72, Z[3] + .12), (.78, Z[3] + .38), (.78, Z[3] + .50), (0, Z[3] + .62)], D); z = Z[3] + .55; q = WC + .32
        lt(cn(cx - q - .3, cx + q + .3, W - q - .3, W + q + .3), z - .1, z + .02, 'db_kemthiec'); n = 8; A = [PI / 8 + 2 * PI * i / n for i in range(n)]; k_ = math.tan(PI / 8)
        def vong8(a, t): return [(a, a * t), (a * t, a), (-a * t, a), (-a, a * t), (-a, -a * t), (-a * t, -a), (a * t, -a), (a, -a * t)]
        TT = [(q, .90, z), (q * .90, .80, z + 1.15), (2.95, k_ * 1.25, z + 3.2), (2.72, k_, z + 4.4), (.22, k_, 56.3)]; VV = [(cx + x, W + y, h) for a, t, h in TT for x, y in vong8(a, t)]; khoi(VV, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(TT) - 1) for i in range(n)] + [tuple(range((len(TT) - 1) * n, len(TT) * n))], 'db_kemthiec')
        E = [[Vector(VV[j * n + i]) for j in range(len(TT))] for i in range(n)]
        for e in E:
            for a, b in zip(e, e[1:]): thanh(a, b, .13, .13, 'db_kemthiec', 6)
            a, b = e[3], e[4]; o_ = (Vector((a.x, a.y, 0)) - Vector((cx, W, 0))).normalized(); [bau(*(a.lerp(b, t) + o_ * .10), .07, .07, .10, 'db_kemthiec', 6, 4) for t in [j / 19 for j in range(1, 19)]]
        for j in range(26):                      # mí ghép tấm kẽm ngang
            t = j / 26; hz = z + 4.4 + t * (56.3 - z - 4.4); a = 2.72 + t * (.22 - 2.72) + .012; vv = vong8(a, k_); [thanh((cx + x0, W + y0, hz), (cx + x1, W + y1, hz), .035, .045, 'db_kemthiec') for (x0, y0), (x1, y1) in zip(vv, vv[1:] + vv[:1])]
        for g in range(4):
            with khung(cx, W, 90 * g): dat_(CM, 0, -WC - .02, z, (1, 1, 1.13)); r_ = 2.72 - .60 * 2.52; vanh_dung(0, z + 4.4 + .60 * (56.3 - z - 4.4), .17, .34, -r_ - .18, -r_ + .2, 'db_kemthiec', n=16); ban(tron_(0, z + 4.4 + .60 * (56.3 - z - 4.4), .18), -r_ - .10, -r_ + .1, 'toi_')
        tien(cx, W, [(.22, 56.1), (.34, 56.4), (.16, 56.6)], 'db_kemthiec', 12); thanh_gia_vang(cx, W, 56.55)
    # ---- gian giữa: cửa lớn, ba cửa nhỏ, hoa hồng, đồng hồ, mép hồi răng cưa
    w = 4.92; yg = .45; ZH = 18.55; vong = lambda r, z, n=30: [(r * C_(2 * PI * i / n), z + r * S_(2 * PI * i / n)) for i in range(n)]
    with khung(0, yg):
        mat_dung([(-w, 0), (w, 0), (w, 25.2), (0, 30.2), (-w, 25.2)], [dict(x=0, z=.9, w=4.0, h=7.7, kieu='ho', day=2.0, m_trong=G)] + [dict(x=x, z=9.95, w=1.28, h=3.35, kieu='ho', day=.25) for x in (-2.15, 0, 2.15)] + [dict(x=0, z=0, w=0, h=0, P=vong(3.62, ZH, 44), kieu='ho', day=.35)], G, .5); [luoi_(x, 9.95, 1.28, 3.35) for x in (-2.15, 0, 2.15)]; vanh_luon((-2.15, 0, 2.15), 12.66, .68, .27, .45); [hop(x - .72, x + .72, -.08, .05, 9.81, 9.96, K) for x in (-2.15, 0, 2.15)]
        [vanh_dung(0, ZH, r, r + .14, y, .36, G if j % 2 else D, n=56) for j, (r, y) in enumerate(((3.62, .0), (3.48, .08), (3.34, .15)))]
        H = [vong2(1.98 * C_(t), ZH + 1.98 * S_(t), .47, 14) for t in [2 * PI * i / 8 for i in range(8)]] + [[((.62 + .09 * C_(8 * u)) * C_(u), ZH + (.62 + .09 * C_(8 * u)) * S_(u)) for u in [2 * PI * j / 48 for j in range(48)]]] + [vong2(2.62 * C_(t), ZH + 2.62 * S_(t), .16, 8) for t in [2 * PI * (i + .5) / 8 for i in range(8)]] + [vong2(1.22 * C_(t), ZH + 1.22 * S_(t), .13, 8) for t in [2 * PI * (i + .5) / 8 for i in range(8)]]
        tam(vong(3.36, ZH, 48), H, .18, K); [thanh_lo(h, .18, .36, K) for h in H]; ban(vong(3.3, ZH, 40), .37, .39, 'toi_'); vanh_dung(0, ZH, 3.02, 3.36, .08, .2, K, n=48)
        for t in [2 * PI * i / 8 for i in range(8)]: x, z = 1.98 * C_(t), ZH + 1.98 * S_(t); vanh_dung(x, z, .47, .56, .13, .2, K, n=18); [vanh_dung(x + .25 * C_(a), z + .25 * S_(a), .10, .15, .22, .30, 'db_luoi', n=9) for a in [2 * PI * j / 6 for j in range(6)]]; vanh_dung(x, z, .05, .12, .22, .30, 'db_luoi', n=9)
        for rr, kk, r in ((.20, 6, .10), (.47, 12, .11)): [vanh_dung(rr * C_(a), ZH + rr * S_(a), r * .62, r, .22, .30, 'db_luoi', n=8) for a in [2 * PI * j / kk for j in range(kk)]]
        [vanh_dung(0, 18.9, r0, r1, y, .02, m_, 24, 156, 40) for r0, r1, y, m_ in ((4.10, 4.24, -.06, G), (4.62, 4.98, -.28, D))]; [thanh((4.70 * C_(a), -.33, 18.9 + 4.70 * S_(a)), (4.86 * C_(a), -.33, 18.9 + 4.86 * S_(a)), .15, .12, D) for a in [math.radians(26 + 128 * j / 34) for j in range(35)]]; [hop(*sorted((s * 4.40, s * 4.92)), -.28, .02, 20.72, 21.02, D) for s in (-1, 1)]
        for s in (-1, 1): hop(*sorted((s * 3.72, s * 4.92)), -.34, .02, 17.0, 17.55, K); hop(*sorted((s * 3.60, s * 4.92)), -.44, .02, 17.55, 17.80, D); hop(*sorted((s * 4.02, s * 4.92)), -.16, .02, 14.7, 17.0, G)
        dong_ho(0, -.06, 25.45, 1.08); vanh_dung(0, 25.45, 1.20, 1.72, -.16, .02, K, n=36); rang_dai(-w + .1, w - .1, 8.95, 9.5, p=.24); hop(-w, w, -.24, .02, 14.38, 14.62, S)
        for s in (-1, 1):
            thanh((s * 5.0, -.06, 25.30), (0, -.06, 30.45), .72, .26, D); n = 11
            for i in range(n): x = w - .15 - (w - .5) * i / n; zt = 25.2 + (w - x) * 5.0 / w; hop(*sorted((s * (x - .45), s * x)), -.14, .02, zt - .72, zt - .02, K)
        hop(-.5, .5, -.3, .4, 30.1, 30.75, K); hop(-.13, .13, -.12, .12, 30.7, 32.5, D); hop(-.62, .62, -.12, .12, 31.55, 31.85, D); [bau(x, 0, z, .24, .15, .24, D, 8, 6) for x, z in ((-.6, 31.7), (.6, 31.7), (0, 32.4))]; ong([(0, .3, 30.6), (0, .3, 34.5)], .02, .012, 'chi', 5)
        vien(0, .9, 4.0, 7.7, 1, .34, .26, K, False); vanh_dung(0, 6.6, 2.34, 2.92, -.36, .03, K, 0, 180, 34); [thanh((2.92 * C_(a), -.40, 6.6 + 2.92 * S_(a)), (3.04 * C_(a), -.40, 6.6 + 3.04 * S_(a)), .13, .13, K) for a in [PI * (j + .5) / 32 for j in range(32)]] if False else None
        for s in (-1, 1): [tien(s * (2.28 + .36 * j), -.36, [(.18, 1.1), (.14, 1.3), (.13, 5.7), (.21, 6.2), (.21, 6.45)], K, 12) for j in (0, 1, 2)]; hop(*sorted((s * 2.0, s * 3.3)), -.62, .02, 6.42, 6.62, K); hop(*sorted((s * 2.04, s * w)), -.45, .02, 0, 1.1, S)
        cua_go(0, .9, 4.0, 5.6, 1.5)
    bac_thang(-13.5, 13.5, -.8, 5, .9, 'da_hoa', .36, .1)
    than_duc_ba(G, S, W, vong)
def vong2(x, z, r, n): return [(x + r * C_(2 * PI * j / n), z + r * S_(2 * PI * j / n)) for j in range(n)]
def than_duc_ba(G, S, W, vong):
    """Thân sau: gian giữa, hai gian bên, cánh ngang, hậu cung và năm nhà nguyện."""
    # thân nhà thờ: gian giữa, hai gian bên, cánh ngang, hậu cung
    y1, ya, yb, yc = 2 * W, 42.6, 55.9, 74.0; hg, hb, H, R = 5.4, 12.9, 19.4, 27.2
    for s in (-1, 1):
        for a, b_, kn in ((y1, ya, 6), (yb, yc, 3)):
            L = b_ - a
            with khung(s * hb, (a + b_) / 2, 90 * s):
                C = []
                for i in range(kn): x = -L / 2 + L * (i + .5) / kn; C += [dict(x=x + e * .62, z=2.4, w=.8, h=4.2, kieu='ho', vien=S, b=.14, p=.06) for e in (-1, 1)] + [dict(x=x, z=0, w=0, h=0, P=[(x + .45 * C_(t), 7.6 + .45 * S_(t)) for t in [2 * PI * j / 14 for j in range(14)]], kieu='toi')]
                mat_dung((-L / 2, L / 2, 0, 9.2), C, G, .4); hop(-L / 2, L / 2, -.25, .02, 0, 1.0, S); hop(-L / 2, L / 2, -.35, .02, 9.0, 9.5, S)
                for i in range(kn + 1): x = -L / 2 + L * i / kn; hop(x - .45, x + .45, -.95, .02, 0, 6.2, S); khoi([(x - .45, -.95, 6.2), (x + .45, -.95, 6.2), (x + .45, .02, 6.2), (x - .45, .02, 6.2), (x - .45, .02, 8.4), (x + .45, .02, 8.4)], [(0, 1, 5, 4), (1, 2, 5), (0, 4, 3)], S); x0 = L / 2 if s > 0 else -L / 2
            mai_phang([(s * (hb + .5), b_ if s < 0 else a, 9.4), (s * (hb + .5), a if s < 0 else b_, 9.4), (s * hg, a if s < 0 else b_, 13.4), (s * hg, b_ if s < 0 else a, 13.4)], 'db_ngoi')
            with khung(s * hg, (a + b_) / 2, 90 * s):
                C = [dict(x=-L / 2 + L * (i + .5) / kn + e * .72, z=14.4, w=.95, h=3.4, kieu='ho', vien=S, b=.16, p=.08) for i in range(kn) for e in (-1, 1)]; mat_dung((-L / 2, L / 2, 13, H), C, G, .4); hop(-L / 2, L / 2, -.35, .02, H - .4, H + .1, S)
                for i in range(kn + 1): x = -L / 2 + L * i / kn; hop(x - .35, x + .35, -.35, .02, 13, H, S)
        mai_phang([(s * (hg + .5), yc if s < 0 else y1 - .5, H), (s * (hg + .5), y1 - .5 if s < 0 else yc, H), (0, y1 - .5 if s < 0 else yc, R), (0, yc if s < 0 else y1 - .5, R)], 'db_ngoi')
        with khung(s * 17.05, (ya + yb) / 2, 90 * s):       # đầu hồi cánh ngang
            q = (yb - ya) / 2; C = [dict(x=x, z=3, w=1.0, h=5, kieu='ho', vien=S, b=.18) for x in (-2, 0, 2)] + [dict(x=x, z=12.2, w=1.0, h=4.4, kieu='ho', vien=S, b=.18) for x in (-3.4, -1.15, 1.15, 3.4)] + [dict(x=0, z=0, w=0, h=0, P=vong(.95, 20.6, 20), kieu='toi')]
            mat_dung([(-q, 0), (q, 0), (q, H), (0, R + .3), (-q, H)], C, G, .5); vanh_dung(0, 20.6, .95, 1.3, -.12, .02, S)
            for z in (10.4, H - .6): hop(-q, q, -.3, .02, z, z + .5, S)
            for e in (-1, 1): hop(e * q - .7, e * q + .7, -.7, .5, 0, H - 2, S); hop(e * q - .5, e * q + .5, -.4, .5, H - 2, H + 1.4, S); thanh((e * (q + .2), .1, H), (0, .1, R + .6), .8, .4, S)
            _thanh_gia(0, .1, R + .5, 1.6)
        for y, g in ((ya, 0), (yb, 180)):
            with khung(s * (hg + 17.05) / 2, y, g): L = (17.05 - hg) / 2; mat_dung((-L, L, 0, H), [dict(x=x, z=13, w=1.0, h=3.6, kieu='ho', vien=S, b=.16) for x in (-2.6, 2.6)], G, .4); hop(-L, L, -.35, .02, H - .4, H + .1, S)
        ym = (ya + yb) / 2; q = (yb - ya) / 2 + .4; A = [(s * 17.0, ym - q, H), (0, ym - q, H), (0, ym, R), (s * 17.0, ym, R)]; mai_phang(A if s < 0 else [A[1], A[0], A[3], A[2]], 'db_ngoi'); A = [(0, ym + q, H), (s * 17.0, ym + q, H), (s * 17.0, ym, R), (0, ym, R)]; mai_phang(A if s < 0 else [A[1], A[0], A[3], A[2]], 'db_ngoi')
    thanh((0, y1, R + .1), (0, yc, R + .1), .35, .3, 'db_ngoi', 8); thanh((-17, (ya + yb) / 2, R + .1), (17, (ya + yb) / 2, R + .1), .35, .3, 'db_ngoi', 8)
    def mui(cx, cy, r, z0, z1, zr, rr, a0, a1, n, w_, zc, hc, tru_=True):
        """Tường nhiều cạnh theo cung, có cửa vòm từng cạnh và mái nan quạt."""
        for i in range(n):
            t0, t1 = [math.radians(a0 + (a1 - a0) * (i + j) / n) for j in (0, 1)]; tm = (t0 + t1) / 2; L = r * S_((t1 - t0) / 2); d = r * C_((t1 - t0) / 2)
            with khung(cx + d * C_(tm), cy + d * S_(tm), math.degrees(tm) + 90):
                mat_dung((-L, L, z0, z1), [dict(x=0, z=zc, w=w_, h=hc, kieu='ho', vien=S, b=.15, p=.07)], G, .35); hop(-L - .1, L + .1, -.35, .02, z1 - .4, z1 + .05, S); tru_ and [hop(e * L - .28, e * L + .28, -.30, .1, z0, z1 - .3, S) for e in (-1, 1)]
            P = lambda q, t, z: (cx + q * C_(t), cy + q * S_(t), z); mai_phang([P(r + .55, t0, z1), P(r + .55, t1, z1)] + ([P(rr, t1, zr), P(rr, t0, zr)] if rr > .3 else [P(0, t0, zr)]), 'db_ngoi'); thanh(P(r + .5, t0, z1 + .1), P(max(rr, .05), t0, zr + .1), .28, .2, 'db_ngoi', 6)
    mui(0, yc, hg + .1, 12.5, H, R, 0, 0, 180, 7, 1.0, 14.4, 3.4); mui(0, yc, 10.8, 0, 9.0, 13.2, hg, 0, 180, 7, 1.0, 5.2, 2.6)
    for i in range(5): t = math.radians(18 + 36 * i); mui(11.6 * C_(t), yc + 11.6 * S_(t), 3.0, 0, 6.4, 8.8, 0, math.degrees(t) - 100, math.degrees(t) + 100, 5, .8, 2.6, 2.4)
    hop(-hb + .3, hb - .3, y1, yc, .2, 8.5, 'toi_'); hop(-hg + .4, hg - .4, y1, yc, 8, H - .4, 'toi_')
    for a_, b_ in (((0, 9), (0, 74)), ((-17, 49.2), (17, 49.2))):          # diềm sắt hoa bờ nóc
        n = 60 if a_[0] == 0 else 32
        for i in range(n): t = (i + .5) / n; x, y = a_[0] + (b_[0] - a_[0]) * t, a_[1] + (b_[1] - a_[1]) * t; hop(x - .02, x + .02, y - .02, y + .02, R + .2, R + .95, 'chi'); bau(x, y, R + .98, .05, .05, .09, 'chi', 5, 4)
        thanh((*a_, R + .62), (*b_, R + .62), .03, .03, 'chi')
def tuong_duc_me(x, y, goc=0):
    """Tượng Đức Mẹ Hòa Bình: đá cẩm thạch trắng xám, khăn choàng dài, hai tay nâng quả địa cầu trước ngực; bệ tròn đá đỏ. Cao tượng 4,6 m là ước lượng theo ảnh."""
    m, H = 'db_me', 4.6
    with khung(x, y, goc):
        tien(0, 0, [(2.6, 0), (2.6, .35), (2.1, .40), (2.1, .72), (1.22, .82), (1.18, 1.15), (.98, 1.35), (.98, 1.72), (1.12, 1.80), (1.12, 2.35), (.98, 2.42), (1.18, 2.62), (1.22, 2.85), (1.12, 2.95)], 'db_do', 48); [la_(0, 0, 0, 0, 0, 0, m) if False else None]; [bau(1.13 * C_(t), 1.13 * S_(t), 2.07, .10, .10, .16, 'db_sam', 7, 5) for t in [2 * PI * i / 24 for i in range(24)]]
        K_.KH.append(K_.KH[-1] @ Matrix.Diagonal((.74, .84, 1, 1))); bau(0, 0, 3.0, 1.05, .95, .55, m, 24, 8); z0 = 3.15; n = 72; VT = [(0, .205, .165, .10), (.05, .192, .155, .11), (.20, .158, .130, .09), (.38, .150, .118, .07), (.52, .155, .115, .05), (.62, .165, .112, .045), (.70, .170, .108, .035), (.765, .150, .092, .02), (.805, .085, .062, 0), (.83, .052, .050, 0)]; V = []
        for t, a, b, g in VT:
            for j in range(n): u = 2 * PI * j / n; r = 1 - g * (.5 + .5 * C_(13 * u + 2.2 * S_(2 * u) + t * 2.5)) - g * .5 * (.5 + .5 * C_(29 * u)); V.append((a * H * r * C_(u), b * H * r * S_(u), z0 + t * H))
        khoi(V, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(VT) - 1) for j in range(n)], m)
        KH = [(.10, .222, .185, 52), (.30, .200, .165, 50), (.50, .200, .150, 48), (.66, .205, .140, 46), (.76, .175, .122, 50), (.82, .110, .098, 50), (.87, .086, .094, 46), (.93, .080, .090, 44), (.975, .062, .068, 40), (1.0, .012, .012, 0)]; q = 44; V = []       # khăn choàng mở phía trước (-y)
        for lop in (0, 1):
            for t, a, b, g in KH:
                for j in range(q + 1): u = math.radians(-90 + g + (360 - 2 * g) * j / q); r = 1 - .045 * (.5 + .5 * C_(11 * u + t * 3)) * (t < .8) - .10 * lop; V.append((a * H * r * C_(u), b * H * r * S_(u) + .012 * H, z0 + t * H))
        k = q + 1; L = len(KH); F = []
        for lop in (0, 1): o = lop * L * k; F += [((o + i * k + j, o + i * k + j + 1, o + (i + 1) * k + j + 1, o + (i + 1) * k + j)[::1 if lop == 0 else -1]) for i in range(L - 1) for j in range(q)]
        F += [(i * k + e, (i + 1) * k + e, L * k + (i + 1) * k + e, L * k + i * k + e)[::1 if e else -1] for i in range(L - 1) for e in (0, q)]; khoi(V, F, m)
        zd = z0 + .895 * H; bau(0, -.02 * H, zd, .056 * H, .064 * H, .078 * H, m, 24, 18); bau(0, -.083 * H, zd - .012 * H, .009 * H, .012 * H, .020 * H, m, 10, 8); [bau(s * .023 * H, -.074 * H, zd + .008 * H, .011 * H, .008 * H, .0055 * H, m, 10, 6) for s in (-1, 1)]; bau(0, -.078 * H, zd - .040 * H, .014 * H, .008 * H, .005 * H, m, 10, 6); bau(0, -.070 * H, zd - .060 * H, .016 * H, .012 * H, .011 * H, m, 10, 6); [thanh((s * .035 * H, -.072 * H, zd + .021 * H), (s * .010 * H, -.082 * H, zd + .022 * H), .02, .02, m) for s in (-1, 1)]
        for s in (-1, 1):
            P = [(s * .150 * H, -.02 * H, z0 + .735 * H), (s * .175 * H, -.075 * H, z0 + .625 * H), (s * .105 * H, -.140 * H, z0 + .625 * H), (s * .045 * H, -.165 * H, z0 + .672 * H)]; day_(P, [.052 * H, .055 * H, .044 * H, .026 * H], m, 14); day_([(s * .045 * H, -.165 * H, z0 + .67 * H), (s * .028 * H, -.180 * H, z0 + .70 * H), (s * .010 * H, -.185 * H, z0 + .725 * H)], [.020 * H, .021 * H, .008 * H], m, 10); [day_([(s * (.030 - .006 * f) * H, -.182 * H, z0 + .698 * H), (s * (.014 - .006 * f) * H, -.192 * H, z0 + (.722 + .006 * f) * H)], [.007 * H, .005 * H], m, 6) for f in range(4)]
            [day_([(s * (.115 + .02 * f) * H, (-.128 + .02 * f) * H, z0 + (.59 - .02 * f) * H), (s * (.125 + .02 * f) * H, (-.140 + .02 * f) * H, z0 + .42 * H), (s * (.120 + .016 * f) * H, (-.130 + .02 * f) * H, z0 + (.24 + .05 * f) * H)], [.020 * H, .017 * H, .007 * H], m, 7) for f in range(3)]
        bau(0, -.185 * H, z0 + .735 * H, .034 * H, .034 * H, .034 * H, m, 18, 12); hop(-.012, .012, -.185 * H - .012, -.185 * H + .012, z0 + .765 * H, z0 + .80 * H, m); hop(-.045, .045, -.185 * H - .012, -.185 * H + .012, z0 + .783 * H, z0 + .789 * H, m); K_.KH.pop()
def _bo_cau(bay):
    m = 'bc_xam'; bau(0, 0, .13, .065, .13, .062, m, 10, 7); bau(0, -.135, .235, .030, .036, .032, 'bc_dam', 8, 6); day_([(0, -.08, .15), (0, -.12, .20), (0, -.135, .235)], [.045, .032, .026], 'bc_dam', 8); khoi([(-.035, .10, .12), (.035, .10, .12), (.05, .25, .10), (-.05, .25, .10)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'bc_dam'); [ong([(s * .025, -.01, .08), (s * .025, -.02, 0)], .006, .006, 'db_do', 4) for s in (-1, 1)]
    if bay: [khoi([(s * .04, -.08, .15), (s * .04, .08, .15), (s * .26, .05, .30), (s * .42, .10, .27), (s * .27, -.10, .31)], [(0, 1, 2, 4), (4, 2, 3), (4, 2, 1, 0), (3, 2, 4)], m) for s in (-1, 1)]
def dan_bo_cau(x, y, n, rx, ry, bay=6, z=.1, hat=7):
    M.setdefault('bc_xam', vl('bc_xam', (.22, .24, .27), .6)); M.setdefault('bc_dam', vl('bc_dam', (.07, .08, .10), .5)); [M[k].__setitem__('be_mat', 'khong') for k in ('bc_xam', 'bc_dam')]; R = random.Random(hat)
    for i in range(n + bay):
        a, r = R.uniform(0, 6.3), R.random() ** .6; f = i >= n
        with khung(x + rx * r * C_(a), y + ry * r * S_(a), R.uniform(0, 360), z + (R.uniform(1.0, 5.0) if f else 0)): dat_(_mau_(f'bc_{int(f)}', lambda: _bo_cau(f)), 0, 0, 0, 1.15)
def nguoi_duc_ba():
    """Sớm cuối tuần: hai nữ sinh áo dài dừng bên bầy bồ câu, nhóm bạn chụp hình, người đi lễ sớm bước vào cửa bên."""
    dat_nguoi([('c', -7.6, -44.5, (-5, -42)), ('y', -8.8, -45.2, (-5, -42)), ('g', -2.4, -46.2, (0, -36)), ('u', 4.0, -4.4, (0, 5)), ('t', 5.2, -4.8, (2, 5)), ('nhom:jf', 9.6, -8.0, 0), ('b', -9.4, -5.0, (-9, 3)), ('nhom:ks', 7.4, -43.8, 40)])
    dong_nguoi([(-11, 11, -8.8, -6.0, 9, (0, 6)), (-11.5, 11.5, -52, -40, 9, None), (-11, 12, -58, -46, 7, (0, -10)), (-16, 16, -15.5, -10, 11, None), (-22, 24, -14, -9.6, 6, 'doc')], 41, (-8.2, -65), [(-7.6, -44.6, 2.6), (-2.4, -46.2, 3), (0, -36, 6.4), (7.4, -43.8, 2), (-4, -42, 3.4)]); dong_xe([(-19, -15, -30, 90, 1), (-19, -15, -42, 90, 1), (16, 20, -34, -90, 1), (16, 20, -48, -90, 1), (16, 20, -22, -90, 1)], 6)
def san_duc_ba():
    """Công viên Công xã Paris: tượng Đức Mẹ giữa quảng trường lát đá, bồn hoa, thảm cỏ, dừa cảnh, bồ câu."""
    lt(cn(-19, 19, -9.5, 92), -.2, .10, 'lat_san'); P = [(-12.5, -64), (12.5, -64), (13.5, -26), (9, -17), (-9, -17), (-13.5, -26)]; lt(P, -.15, .105, 'lat_san'); dai(P, .28, -.1, .22, 'da', kin=True); tuong_duc_me(0, -36)
    for s in (-1, 1): Q = [(s * 5.0, -33), (s * 11.6, -31), (s * 11.8, -26.4), (s * 8, -18.4), (s * 2.2, -18.4), (s * 2.2, -29.4)]; Q = Q if s < 0 else Q[::-1]; Q = Q[::-1]; lt(Q, 0, .17, 'co'); dai(Q, .16, 0, .24, 'da', kin=True)
    [khom_hoa(4.2 * C_(t), -36 + 4.2 * S_(t), 'hong' if i % 2 else 'vang', .8, .1) for i, t in enumerate([2 * PI * i / 24 for i in range(24)]) if not -2.2 < t - 3 * PI / 2 < .6 or True]; [cay('cau_vua', s * 7.8, y, .42) for s in (-1, 1) for y in (-28.6, -22.5)]; [den_co(s * 13.2, y) for s in (-1, 1) for y in (-58, -42, -24)]
    dan_bo_cau(-4.2, -42.2, 34, 3.6, 1.9, 7, .11); la_rung(-12, 12, -62, -38, 70, .108, 5); hang_xe_may(12.4, -14.2, 6, .66, 0, 90, 5, .1)
# <<< duc_ba

# >>> dinh_doc_lap
# ---------------- 5. Dinh Độc Lập
def vat_lieu_dinh():
    M.update(dl_kem=nhieu('v_dlk', (.65, .570, .435), (.73, .650, .510), .7, .85), dl_tr=nhieu('v_dlt', (.72, .715, .69), (.78, .775, .75), .6, .7), dl_xay=gach_lat('dl_xay', (.20, .165, .125), (.30, .255, .195), (.12, .10, .08), .42, .14, .9, .5), dl_roi=nhieu('v_dlr', (.25, .115, .070), (.42, .235, .155), 1.6, .9), dl_sam=nhieu('v_dls', (.045, .040, .036), (.075, .068, .060), 2, .35), dl_nau=go('dl_nau', (.075, .032, .016), (.12, .055, .028)), dl_rem=nhieu('v_dlm', (.42, .47, .49), (.55, .60, .61), 3, .9), dl_nuoc=vl('dl_nuoc', (.85, .92, .97), .15), dl_bui=vl('dl_bui', (.95, .97, 1), .4))
    for k, a in (('dl_nuoc', .30), ('dl_bui', .45)): M[k].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = a; M[k]['be_mat'] = 'khong'
    for k in ('dl_kem', 'dl_tr'): M[k]['be_mat'] = 'vua'
    for k in ('dl_xay', 'dl_roi', 'dl_sam'): M[k]['be_mat'] = 'da'
    cu_hoa('dl_kem', .08, .42, 0, 0, .08, .30, 2); cu_hoa('dl_tr', .05, .30, 0, 0, 0, .15, 2); cu_hoa('dl_roi', .35, .35, 0, 0, 0, .3, .1)
def _rem_da(w, h):
    """Rèm hoa đá một gian: 4 thân, 3 đốt; hai đầu đốt nở chạm nhau, giữa thắt, để hở khe hạt thoi."""
    m = 'dl_kem'; n, t, p = 4, 3, w / 4; q = h / t; k = 12
    for i in range(n):
        x = -w / 2 + p * (i + .5); P = []
        for j in range(t):
            for e in range(k + (j == t - 1)): u = e / k; f = abs(2 * u - 1) ** 1.7; P.append((p * (.20 + .295 * f), .16 + .20 * f, q * (j + u)))
        V = [(x + s * a, y, z) for y0 in (0, 1) for a, d, z in P for s, y in ((-1, .30 if y0 else .06), (0, .30 if y0 else .06 - d), (1, .30 if y0 else .06))]; L = len(P); o = 3 * L
        khoi(V, [f_ for j in range(L - 1) for f_ in ((3 * j, 3 * j + 1, 3 * j + 4, 3 * j + 3), (3 * j + 1, 3 * j + 2, 3 * j + 5, 3 * j + 4), (3 * j + 2, o + 3 * j + 2, o + 3 * j + 5, 3 * j + 5), (o + 3 * j, 3 * j, 3 * j + 3, o + 3 * j + 3))], m)
    for j in range(t + 1): hop(-w / 2, w / 2, -.16, .30, max(0, q * j - .07), min(h, q * j + .07), m)
def _phu_dieu_be_tong(w, h, hat):
    """Ô bê tông đúc hoa văn khối cắt cạnh kiểu thập niên 1960."""
    R = random.Random(hat); hop(-w / 2, w / 2, -.04, .02, 0, h, 'dl_xay' if False else 'dl_kem'); n, k = 5, max(2, round(h / .28))
    for j in range(k):
        for i in range(n): a, b = -w / 2 + w * i / n, h * j / k; c, d = w / n, h / k; g = R.uniform(.06, .17); u, v = R.uniform(.25, .75), R.uniform(.25, .75); khoi([(a + .01, -.04, b + .01), (a + c - .01, -.04, b + .01), (a + c - .01, -.04, b + d - .01), (a + .01, -.04, b + d - .01), (a + c * u, -.04 - g, b + d * v)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], 'dl_kem')
def dinh_doc_lap():
    """Dinh Độc Lập: 21 gian chia 3+6+3+6+3, rèm hoa đá bốn thân ba đốt, ban công và mái đón giữa, dải sân thượng lùi, lầu Tứ phương vô sự."""
    vat_lieu_dinh(); K, T, w, y1 = 'dl_kem', 'dl_tr', 42.9, 28.0; ZB, ZT, ZS, ZD, ZM = 2.0, 5.95, 7.15, 18.6, 19.8
    B = [4.2] * 3 + [3.78] * 6 + [5.08] * 3 + [3.78] * 6 + [4.2] * 3; d = 2 * w / sum(B); X = [-w]
    for b in B: X.append(X[-1] + b * d)
    X[-1] = w
    # bệ ốp đá rối, mặt nghiêng, và phần sau
    P0, P1 = [(-w - 1.2, -7.4), (w + 1.2, -7.4), (w + 1.2, y1), (-w - 1.2, y1)], [(-w - .6, -5.6), (w + .6, -5.6), (w + .6, y1), (-w - .6, y1)]; loft(P0, P1, 0, ZB - .12, 'dl_roi'); lt([(-w - .7, -5.75), (w + .7, -5.75), (w + .7, y1), (-w - .7, y1)], ZB - .14, ZB, 'da_hoa')
    R = random.Random(4)
    for _ in range(620):                         # đá rối nổi mạch trên mặt nghiêng
        x, t = R.uniform(-w - .8, w + .8), R.random(); r = R.uniform(.16, .40)
        if abs(x) > 6: bau(x, -7.4 + 1.8 * t, (ZB - .12) * t, r, .10, r * R.uniform(.5, .8), 'dl_roi', 6, 4)
    hop(-w + 1.6, w - 1.6, 7.6, y1 - 1, ZB, ZT, 'toi_'); hop(-w + .3, w - .3, 2.6, y1, ZT, ZD, 'toi_'); hop(X[0], X[-1], -.55, y1 + .4, ZT + .02, ZS - .02, T)
    # tầng trệt
    for s in (-1, 1):
        a, b = sorted((s * (w - .5), s * -X[3])); a, b = (X[0] + .5, X[3]) if s < 0 else (X[18], X[21] - .5)
        with khung(0, 1.1): mat_dung((a, b, ZB, ZT), [dict(x=(X[i] + X[i + 1]) / 2, z=ZB + 1.7, w=1.35, h=1.75, vom=0, kieu='kinh', nx=2, nz=1, day=.25, mk=T, vien=T, b=.14, p=.08) for i in ((0, 1, 2) if s < 0 else (18, 19, 20))], 'dl_xay')
        with khung(s * (w - .5), y1 / 2 + .5, 90 * s): mat_dung((-y1 / 2 + .6, y1 / 2 - .6, ZB, ZT), [dict(x=x, z=ZB + 1.5, w=1.6, h=1.9, vom=0, kieu='kinh', nx=2, nz=1, day=.25, mk=T, vien=T, b=.14, p=.08) for x in (-10, -6, -2, 2, 6, 10)], 'dl_xay')
        xi = X[3] if s < 0 else X[18]; hop(xi - .15, xi + .15, 1.1, 8, ZB, ZT, 'dl_xay')
    for i in range(3, 19):                       # hiên: cột đá sẫm, tường trong, cửa kính, bồn cây
        x = X[i]; i in (3, 18) or (hop(x - .36, x + .36, .35, 1.05, ZB, ZT, 'dl_sam'), hop(x - .36, x + .36, 4.4, 5.1, ZB, ZT, 'dl_sam'))
        if i < 18:
            c = (X[i] + X[i + 1]) / 2; hop(X[i], X[i + 1], 7.45, 7.6, ZB, ZT, K); hop(c - 1.15, c + 1.15, 7.36, 7.46, ZB, ZB + 3.1, 'dl_nau'); [hop(c + e * .55 - .46, c + e * .55 + .46, 7.30, 7.38, ZB + .3, ZB + 2.95, 'kinh_co') for e in (-1, 1)]
            if abs(c) > 9 and i % 2: hop(c - .42, c + .42, -1.6, -.8, ZB, ZB + .75, T); bui_thap(c, -1.2, .75, ZB + .75)
            if abs(c) < 26: den_toa(c, 4, ZT - .5, 45, (1, .82, .60), .25)
    # thân: cột đứng, gian đặc, gian rèm
    RM = {}
    for i, x in enumerate(X):
        doi = i in (9, 10, 11, 12); [hop(x + e - .17, x + e + .17, -1.05, 1.2, ZT + .55, ZD, K) for e in ((-.36, .36) if doi else (0,))]; doi and hop(x - .2, x + .2, .1, 1.2, ZS, ZD, 'toi_')
    for i in range(21):
        a, b = X[i], X[i + 1]; l, r = (.53 if i in (9, 10, 11, 12) else .17), (.53 if i + 1 in (9, 10, 11, 12) else .17); a, b = a + l, b - r; c = (a + b) / 2; ww = b - a
        [hop(a, b, .95, 1.05, z0, z1, m) for z0, z1, m in ((17.35, ZD, 'kinh_co'), (ZS, 8.62, 'kinh_co'))]; hop(a, b, 1.25, 1.3, 17.35, ZD, 'dl_rem') if i % 3 else None; [hop(a + ww * f - .035, a + ww * f + .035, .85, .97, z0, z1, T) for f in (.02, .34, .66, .98) for z0, z1 in ((17.35, ZD), (ZS, 8.62))]; hop(a, b, .8, 1.0, 17.30, 17.40, T)
        if i in (0, 1, 2, 18, 19, 20):
            with khung(0, .25): mat_dung((a, b, 8.62, 17.32), [dict(x=c, z=13.55, w=1.35, h=1.75, vom=0, kieu='kinh', nx=2, nz=1, day=.3, mk='dl_nau'), dict(x=c, z=10.45, w=1.35, h=1.75, vom=0, kieu='kinh', nx=2, nz=1, day=.3, mk='dl_nau')], K)
            for z, h in ((12.28, 1.18), (9.2, 1.12)):
                with khung(c, .22, 0, z): _phu_dieu_be_tong(1.45, h, i * 7 + int(z))
            [hop(c + e * .78 - .05, c + e * .78 + .05, .10, .27, 9.1, 15.4, K) for e in (-1, 1)]
        elif i in (9, 10, 11): hop(a, b, .15, .6, 15.85, 17.32, K); hop(a, b, .15, .6, 8.62, 9.35, K); dat_(_mau_(f'dl_rem_{ww:.2f}', lambda: _rem_da(ww, 6.5)), c, .35, 9.35); hop(a, b, 2.2, 2.3, 9.35, 15.85, 'dl_sam')
        else: hop(a, b, .15, .6, 15.85, 17.32, K); hop(a, b, .15, .6, 8.62, 9.35, K); dat_(_mau_(f'dl_rem_{ww:.2f}', lambda: _rem_da(ww, 6.5)), c, .35, 9.35); hop(a, b, 2.2, 2.3, 9.35, 15.85, 'dl_sam'); hop(a, b, .95, 1.1, 9.35, 15.85, 'kinh_co')
    hop(-w - 1.5, w + 1.5, -2.0, y1 + 1.4, ZD, ZM - .02, T); hop(-w - 1.3, w + 1.3, -1.8, y1 + 1.2, ZM - .02, ZM + .05, 'dl_roi' if False else 'da_hoa'); hop(-w - .9, w + .9, -1.5, y1 + .8, ZD - .10, ZD, K)
    for s in (-1, 1):                            # hai đầu nhà
        with khung(s * w, y1 / 2, 90 * s):
            L = y1 / 2; k = 7; q = 2 * L / k; mat_dung((-L, L, ZS, ZD), [dict(x=-L + q * (i + .5), z=z, w=1.4, h=1.8, vom=0, kieu='kinh', nx=2, nz=1, day=.3, mk='dl_nau') for i in range(k) for z in (9.4, 13.4)], K); [hop(-L + q * i - .17, -L + q * i + .17, -1.0, .1, ZT + .55, ZD, K) for i in range(k + 1)]
    with khung(0, y1, 180): mat_dung((-w, w, 0, ZD), [], K)
    lt(cn(-16, 16, y1, 76), 0, 15.2, K); hop(-17, 17, y1, 77, 15.2, 16.0, T)
    # ban công giữa, mái đón, bậc và hai dốc cong
    hop(-5.15, 5.15, -4.3, .1, 8.95, 10.45, T); hop(-5.0, 5.0, -4.05, .2, 9.7, 10.47, 'da_hoa'); hop(-5.15, 5.15, -4.3, .1, 13.65, 14.75, T); hop(-4.6, 4.6, .12, .22, 10.45, 13.7, 'dl_nau'); [hop(x - .95, x + .95, .02, .14, 10.6, 13.5, 'kinh_co') for x in (-3.4, -1.1, 1.1, 3.4)]
    for s in (-1, 1): hop(*sorted((s * 4.0, s * 4.75)), -3.4, -2.7, 10.45, 13.65, K); [hop(s * x - .32, s * x + .32, -3.7, -3.1, 10.47, 11.0, T) for x in (2.2,)]; bui_thap(s * 2.2, -3.4, .55, 11.0); hop(*sorted((s * 5.6, s * 6.4)), -7.7, -6.9, ZB - 1.2, ZT + .5, K)
    hop(-8.75, 8.75, -9.2, 0, ZT + .5, ZT + 1.35, T); hop(-8.4, 8.4, -8.9, 0, ZT + .40, ZT + .5, K); bac_thang(-6.2, 6.2, -5.5, 12, ZB, 'da_hoa', .36)
    for s in (-1, 1):
        A = [(s * (6.8 + 22.5 * t), -7.2 - 3.4 * S_(t * PI / 2), ZB * (1 - t) + .10) for t in [i / 16 for i in range(17)]]
        for p, q in zip(A, A[1:]):
            khoi([(p[0], p[1] - 1.9, p[2]), (q[0], q[1] - 1.9, q[2]), (q[0], q[1] + 1.9, q[2]), (p[0], p[1] + 1.9, p[2]), (p[0], p[1] - 1.9, 0), (q[0], q[1] - 1.9, 0), (q[0], q[1] + 1.9, 0), (p[0], p[1] + 1.9, 0)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0), (4, 5, 1, 0) if s > 0 else (0, 1, 5, 4), (2, 6, 7, 3) if s < 0 else (3, 7, 6, 2)], 'da_hoa'); [thanh((p[0], p[1] + e, p[2] + .12), (q[0], q[1] + e, q[2] + .12), .28, .55, T) for e in (-2, 2)]
        hop(*sorted((s * 6.35, s * 7.1)), -9.6, -5.4, 0, ZB + .75, T); bui_thap(s * 6.72, -8.9, .8, ZB + .75)
    # sân thượng: dải nhà lùi, cau cảnh, cây hoa; lầu Tứ phương vô sự; cột cờ
    hop(-37.8, 37.8, 4.6, y1 - 4, ZM, 21.2, K); hop(-38.2, 38.2, 4.2, y1 - 3.6, 21.2, 21.75, T); [hop(*sorted((s * 11.5, s * 41.5)), -.9, -.25, ZM, ZM + .55, 'dl_roi') for s in (-1, 1)]
    for s in (-1, 1): [cay('cau_vua', s * x, 2.2, .42, ZM + .05) for x in (14.6, 18.8, 23, 27.3, 31.6)]; [bui_thap(s * x, -.55, .78, ZM + .5) for x in (12.5, 17, 22, 27, 32, 37, 40.5)]; [bui_thap(s * x, -.55, .45, ZM + .5) for x in range(13, 41, 2)]
    z = 21.75; hop(-10.6, 10.6, 4.0, 18, z, z + .12, 'da_hoa'); hop(-10.3, 10.3, 2.4, 19.5, 25.15, 26.0, T); hop(-9.7, 9.7, 3.0, 19, 24.95, 25.15, K)
    for x0, x1, m in ((-8.4, -7.0, K), (-6.8, -3.0, 'kinh_co'), (-2.9, 2.9, K), (3.0, 6.8, 'kinh_co'), (7.0, 8.4, K)): hop(x0, x1, 7.2 if m == K else 7.4, 16, z, 24.95, m)
    [hop(x - .06, x + .06, 7.2, 7.45, z, 24.95, 'dl_nau') for x in (-6.8, -4.9, -3.0, 3.0, 4.9, 6.8)]; hop(-1.3, 1.3, 7.1, 7.3, z, z + 2.6, 'dl_nau'); [hop(s * 9.0 - .2, s * 9.0 + .2, y - .2, y + .2, z, 24.95, K) for s in (-1, 1) for y in (4.6, 17)]
    [hop(-10.5, 10.5, 4.08, 4.12, z + h, z + h + .04, 'chi') for h in (.45, .75, 1.05)]; [hop(x - .02, x + .02, 4.08, 4.12, z, z + 1.08, 'chi') for x in [-10.5 + 1.5 * i for i in range(15)]]
    hop(-1.0, 1.0, -1.6, -.3, ZM, ZM + 1.3, T); [tru(x, -1.0, .07, ZM + 1.3, h, 'nh_trang', 10) for x, h in ((-.0, 31.0), (-1.15, 29.4), (1.15, 29.6))]; sao_co(0, -1.0, 30.7, 4.2)
    for zz in range(6): ong([(-35, 9, 21.7 + zz * .75), (-34.6 - .06 * zz, 9, 22.45 + zz * .75)], .03, .03, 'chi', 4); ong([(-34.2, 9, 21.7 + zz * .75), (-34.6 + .06 * zz, 9, 22.45 + zz * .75)], .03, .03, 'chi', 4)
    [ong([(-34.6 - 1.3 * C_(a), 9, 25.0 - 1.3 * S_(a)), (-34.6 + 1.3 * C_(a), 9, 25.0 + 1.3 * S_(a))], .03, .03, 'chi', 4) for a in (0, .8, 1.57, 2.36)]
def bonsai(x, y, s=1.0, z=0):
    """Cây thế tán tầng trong chậu tròn."""
    tien(x, y, [(.55 * s, z), (.75 * s, z + .12), (.95 * s, z + .75 * s), (1.0 * s, z + .80 * s), (.85 * s, z + .80 * s)], 'da_hoa', 20); ong([(x, y, z + .7 * s), (x + .12 * s, y, z + 1.6 * s), (x - .05 * s, y, z + 2.9 * s)], .11 * s, .05 * s, 'go', 7)
    for i, (r, h) in enumerate(((1.25, 1.35), (1.10, 1.85), (.92, 2.35), (.72, 2.85), (.50, 3.3))):
        for a in [2 * PI * j / 5 + i for j in range(5)]: bui_thap(x + r * .55 * s * C_(a), y + r * .55 * s * S_(a), r * .62 * s, z + (h - .25) * s)
def dai_phun_nuoc(x, y):
    """Hồ phun nước tròn: thành thấp, vành hàng rào xén, một tia giữa cao và vòng tia vòm tỏa ra."""
    R = random.Random(8)
    with khung(x, y):
        vanh((0, 0), 11.4, 11.8, -.1, .75, 'dl_tr', n=72); tru(0, 0, 11.5, -.1, .45, 'nuoc', 72); vanh((0, 0), 12.0, 13.4, -.1, .80, 'co', n=72); vanh((0, 0), 13.5, 14.0, -.1, .22, 'dl_tr', n=72)
        for r, n in ((12.35, 74), (13.05, 80)): [bui_xen(r * C_(2 * PI * i / n), r * S_(2 * PI * i / n), .95) for i in range(n)]; [bui_thap(12.7 * C_(2 * PI * i / 150), 12.7 * S_(2 * PI * i / 150), .8, .62) for i in range(150)]
        G = lambda x, y, z, r: bau(x, y, z, r, r, r * 1.5, 'dl_bui', 5, 4)
        def tia(a, r0, r1, h, k=18, day=.011):
            """Tia nước mảnh, liền ở gốc rồi vỡ dần thành giọt về phía ngọn và lúc rơi."""
            vo = R.uniform(.34, .58); q = lambda t: ((r0 + (r1 - r0) * t) * C_(a), (r0 + (r1 - r0) * t) * S_(a), .5 + 4 * h * t * (1 - t)); m = int(k * vo)
            day_([q(vo * i / m) for i in range(m + 1)], [day * (1 + .5 * i / m) for i in range(m + 1)], 'dl_nuoc', 5)
            for _ in range(30): t = vo + (1 - vo) * R.random(); e = .03 + .11 * (t - vo) / (1 - vo); X, Y, Z = q(t); G(X + R.gauss(0, e), Y + R.gauss(0, e), max(.47, Z + R.gauss(0, e)), R.uniform(.008, .022))
        [tia(2 * PI * i / 64 + R.uniform(-.03, .03), 1.6, 8.4 + R.uniform(-.7, .7), 4.3 + R.uniform(-.7, .7)) for i in range(64)]; [tia(2 * PI * i / 26 + R.uniform(-.08, .08), .3, 1.6 + 1.4 * R.random(), 7.0 + R.uniform(-1.6, 1.6), day=.014) for i in range(26)]; day_([(0, 0, .5), (0, 0, 5), (0, 0, 9.5)], [.045, .04, .015], 'dl_nuoc', 8)
        for _ in range(1500): h = 11.0 * R.random() ** .8; e = .05 + .10 * (11 - h) / 3; G(R.gauss(0, e), R.gauss(0, e), .5 + h, R.uniform(.008, .026))
        for _ in range(700): a, r = R.uniform(0, 6.3), R.gauss(8.3, .55); G(r * C_(a), r * S_(a), .46 + .28 * R.random() ** 2, R.uniform(.012, .030))
def nguoi_dinh():
    """Buổi sáng tham quan: cô giáo dừng lớp bên hồ phun nước kể chuyện, các em đứng quây lại; vài khách đi dọc lối vào."""
    dat_nguoi([('p', -10.6, -57.6, (-13.2, -58.6)), ('a', -13.0, -57.2, (-10.6, -57.6)), ('g', -13.6, -58.3, (-10.6, -57.6)), ('c', -13.1, -59.4, (-10.6, -57.6)), ('b', -12.0, -60.0, (-10.6, -57.6)), ('o', -11.0, -60.2, (-10.6, -57.6)), ('s', -14.3, -59.6, (-10.6, -57.6)), ('y', 7.5, -53.0, (12, -30)), ('t', 17, -40, (20, -12)), ('u', 18, -40.8, (20, -12)), ('nhom:ej', -4.2, -8.4, 30)])
    dong_nguoi([(-34, 34, -12.4, -8.2, 11, 'doc'), (-16, 16, -13, -8.4, 5, None), (12, 26, -32, -20, 3, None)], 51, (-17, -72), [(-12.5, -58.5, 5)])
def san_dinh():
    """Thảm cỏ tròn, hồ phun nước đúng trục, bốn cặp cây thế, cờ hai cánh, tán cây lớn sát hai đầu nhà."""
    lt(cn(-62, 62, -112, -7.4), -.3, .0, 'lat_san'); lt([(44 * C_(t), -56 + 43 * S_(t)) for t in [2 * PI * i / 72 for i in range(72)]], -.2, .10, 'co'); dai([(44 * C_(t), -56 + 43 * S_(t)) for t in [2 * PI * i / 72 for i in range(72)]], .22, -.1, .18, 'da', kin=True); dai_phun_nuoc(0, -34)
    for s in (-1, 1):
        [bonsai(s * x, y, 1.15, .05) for x, y in ((17.5, -14.6), (25, -12.6), (33.5, -11.8), (41, -11.4))]; [(tru(s * x, -10.6, .045, 0, 5.4, 'nh_trang', 8), sao_co(s * x, -10.6, 5.3, 1.9, 90 - s * 60)) for x in (30, 37, 44)]
        [cay(t, s * x, y, k) for t, x, y, k in (('xa_cu', 51, -6, 1.5), ('dau_rai', 56, 10, 1.6), ('xa_cu', 53, 24, 1.5), ('sao_den', 53, -26, 1.4), ('xa_cu', 60, -50, 1.5))]; [bui_xen(s * x, -8.4, 1.5) for x in (39, 46)]; [khom_hoa(s * x, -8.9, 'hong', 1.0, .1) for x in (12, 14, 47, 48.5)]
    cay('xa_cu', -25.5, -78, 1.35); la_rung(-24, -4, -76, -56, 90, .11, 6)
# <<< dinh_doc_lap

# >>> nha_rong
# ---------------- 6. Bến Nhà Rồng
def vat_lieu_nha_rong():
    M.update(nr_hong=nhieu('v_nrh', (.60, .305, .205), (.68, .37, .255), .5, .85), nr_chan=nhieu('v_nrc', (.36, .155, .095), (.44, .20, .125), .8, .9), nr_ngoi=nhieu('v_nrn', (.27, .060, .028), (.39, .100, .046), 1.0, .85), nr_gach=gach_lat('nr_gach', (.40, .130, .062), (.50, .185, .095), (.25, .12, .08), .30, .30, .8), nr_men=nhieu('v_nrm', (.42, .48, .47), (.66, .69, .66), 3.5, .35), nr_xanh=vl('nr_xanh', (.03, .06, .13), .5), nr_vang=vl('nr_vang', (.72, .46, .09), .35, .6), nr_do=vl('nr_do', (.50, .03, .025), .5), nr_dong=nhieu('v_nrd', (.075, .055, .035), (.14, .105, .065), 3, .38), nr_kegach=nhieu('v_nrk', (.33, .28, .20), (.50, .44, .33), 1.8, .95), nr_ke=gach_lat('nr_ke', (.22, .19, .14), (.40, .34, .25), (.12, .105, .08), .42, .28, .95, .5), nr_song=nhieu('v_nrs', (.130, .088, .046), (.175, .122, .066), .06, .10), nr_thuyen=go('nr_thuyen', (.10, .055, .030), (.17, .10, .055)))
    hang_ngoi('nr_ngoi', .24, .55); M['nr_dong'].node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = .8
    for k in ('nr_hong', 'nr_chan', 'nr_ngoi'): M[k]['be_mat'] = 'vua'
    for k in ('nr_men', 'nr_dong', 'nr_xanh'): M[k]['be_mat'] = 'khong'
    M['nr_kegach']['be_mat'] = 'da'
    cu_hoa('nr_hong', .14, .36, .0, .10, .15, .38, .1, lot=(.72, .52, .42)); cu_hoa('nr_chan', .5, .5, 0, .2, .2, .4, .1, lot=(.5, .36, .28)); cu_hoa('nr_ngoi', .01, .45, 0, 0, 0, .10, .1, .9); cu_hoa('nr_men', .10, .5, 0, 0, 0, .2, 18); cu_hoa('nr_kegach', .7, .4, 0, 0, 0, .4, -1.2)
def nha_rong():
    """Bến Nhà Rồng: vòm tầng trệt, hiên cột tầng lầu, sân thượng lát gạch, tầng ba lùi vào dưới mái ngói lớn có hai rồng trên nóc."""
    vat_lieu_nha_rong(); H, T, S = 'nr_hong', 'trang_co', 'sat_nau'; M['sat_nau'] = vl('sat_nau', (.115, .040, .025), .55, .3); M['chop_nau'] = vl('chop_nau', (.085, .022, .015), .55); M['chop_nau_dam'] = vl('chop_nau_dam', (.030, .010, .008), .7)
    hw, s = 17.3, 27.5; hd = cy = s / 2; h1, h2, h3 = 5.0, 9.5, 10.75; g = 2.0
    def lan_sat(x0, x1, z, h=.95):               # lan can sắt có ô chữ X
        [hop(x0, x1, -.02, .02, q, q + .045, S) for q in (z + .08, z + h * .72, z + h)]; n = max(1, round((x1 - x0) / .62)); e = (x1 - x0) / n
        for k in range(n): a, b_ = x0 + e * k, x0 + e * (k + 1); thanh((a, 0, z + .10), (b_, 0, z + h * .72), .025, .025, S); thanh((b_, 0, z + .10), (a, 0, z + h * .72), .025, .025, S); hop(b_ - .015, b_ + .015, -.015, .015, z, z + h, S)
    def mat(i, L):
        n = 9 if i % 2 == 0 else 7; a = L - g; p = 2 * a / n; X = [-a + p * (k + .5) for k in range(n)]
        mat_dung((-L, L, 0, h1), [dict(x=x, z=.35, w=p - .92, h=3.85, kieu='ho', day=.75, vien=H, b=.10, p=.05, chan=False) for x in X], H, .75)
        for k in range(n + 1): x = -a + p * k; r = .46; hop(x - r - .06, x + r + .06, -.07, .1, 2.86, 3.04, T); 0 < k < n and (hop(x - .36, x + .36, -.02, .70, h1, h2, H), hop(x - .46, x + .46, -.12, .78, h2 - .42, h2 - .28, T), hop(x - .42, x + .42, -.08, .74, h2 - .28, h2 - .14, T), hop(x - .40, x + .40, -.04, .72, h1, h1 + .4, H))
        for e in (-1, 1): x0, x1 = sorted((e * a, e * L)); hop(x0, x1, -.10, .8, 0, h3 + .1, H); hop(x0 - .08, x1 + .08, -.20, .8, h2 - .42, h2 - .14, T); hop(x0 - .08, x1 + .08, -.20, .85, h3 + .1, h3 + .28, T); hop(x0 - .04, x1 + .04, -.14, .8, 2.86, 3.04, T)
        for k in range(n): x = X[k]; q = p / 2 - .38; [None for _ in (0,)]; [(lan_sat(x - q, x + q, z)) for z in (h1 + .02,)]
        with khung(0, .3): [lan_sat(X[k] - p / 2 + .32, X[k] + p / 2 - .32, h2 + .12, 1.0) for k in range(n)]
        for k in range(1, n): x = -a + p * k; hop(x - .34, x + .34, 0, .66, h2, h3 + .05, H); hop(x - .42, x + .42, -.08, .74, h3 + .05, h3 + .17, T); khoi([(x - .42, -.08, h3 + .17), (x + .42, -.08, h3 + .17), (x + .42, .74, h3 + .17), (x - .42, .74, h3 + .17), (x, .33, h3 + .42)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], T)
        hop(-a, a, 0, .7, h2 - .14, h2 + .05, H); hop(-L, L, -.09, .02, h1 - .10, h1 + .06, T); hop(-L, L, -.16, .7, h2 + .02, h2 + .16, T); hop(-L, L, -.12, .02, 0, .35, 'nr_chan')
        with khung(0, 3.5): mat_dung((-L + 3.5, L - 3.5, 0, h2), [dict(x=x, z=.36, w=1.35, h=3.1, vom=0, go='chop_nau', vien=H, b=.10, day=.3) for x in X if abs(x) < L - 4.6] + [dict(x=x, z=h1 + .10, w=1.4, h=3.1, vom=0, go='chop_nau', vien=H, b=.10, day=.3) for x in X if abs(x) < L - 4.6], H)
    bon(0, cy, hw, hd, mat); q = 3.5; [lt(cn(-hw + .3, hw - .3, .3, s - .3), z - .22, z, m) for z, m in ((h1, 'nr_hong'), (h2 + .10, 'nr_gach'))]; lt(cn(-hw + .1, hw - .1, .1, s - .1), 0, .34, 'nr_gach'); hop(-hw + 4, hw - 4, 4, s - 4, .4, h2, 'toi_')
    z = h2 + .1; z1 = 13.25                        # tầng ba lùi vào sau sân thượng
    def tren(i, L):
        n = 7 if i % 2 == 0 else 5; X = [-L + 2 * L * (k + .5) / n for k in range(n)]; mat_dung((-L, L, z, z1), [dict(x=x, z=z + .85 if k != n // 2 else z + .08, w=1.15, h=1.55 if k != n // 2 else 2.3, vom=0, go='chop_nau', day=.25) for k, x in enumerate(X)], H); [hop(-L + 2 * L * k / n - .24, -L + 2 * L * k / n + .24, -.08, .02, z, z1, H) for k in range(n + 1)]; hop(-L, L, -.10, .02, z1 - .3, z1 - .12, T)
    bon(0, cy, hw - q, hd - q, tren); M['hoi_nha'] = M['nr_hong']
    w, d = hw - q + .75, hd - q + .75; a, b_ = mai_vn(-w, w, cy - d, cy + d, z1, 5.3, 'nr_ngoi', ho=.62, nhac=.05, R=2.2, nep=T, tran=H, cong_=.05, buoc=.24, mui=False)
    [bau(e * (hw - .3), 1, 0, .01, .01, .01, T, 4, 3) for e in ()]
    for i, (x, y) in enumerate([(e * (w + .05), cy + f * (d + .05)) for e in (-1, 1) for f in (-1, 1)]):      # cuộn mây bốn góc mái
        with khung(x, y, 45 * (1 if x * (y - cy) < 0 else -1) + (0 if y < cy else 180) + (0 if x > 0 else 0)):
            hop(-.42, .30, -.13, .13, z1 + .18, z1 + .50, T); cuon(.10, z1 + .86, .42, T, 1, .6, -.02, .26); cuon(-.40, z1 + .66, .25, T, -1, .6, -.02, .24); bau(.36, 0, z1 + 1.26, .13, .13, .13, T, 8, 6)
    zr = a[2] + .10; X0 = abs(a[0]); hop(-X0, X0, cy - .17, cy + .17, zr - .3, zr + .62, H); [hop(-X0 - .1, X0 + .1, cy - .24, cy + .24, z0, z0 + .13, T) for z0 in (zr - .05, zr + .58)]
    u = X0 * .52; hop(-u, u, cy - .16, cy + .16, zr + .7, zr + 1.05, H); hop(-u - .1, u + .1, cy - .22, cy + .22, zr + 1.03, zr + 1.16, T); [hop(x - .5, x + .5, cy - .20, cy + .20, zr + .24, zr + .44, T) for x in [-u + .5 + (2 * u - 1) * i / 7 for i in range(8)]]
    for e in (-1, 1): rong_dap(e * X0 * .56, cy, zr + .70, X0 * .42, e)
    # phù hiệu giữa nóc: đĩa trắng, đầu ngựa, mỏ neo, vương miện
    zp = zr + 1.95; [(cuon(s * .95, zr + 1.42, .34, T, s, .4, cy, .26), cuon(s * 1.55, zr + 1.32, .22, T, -s, .4, cy, .24), la_(s * .6, zr + 1.2, .8, .3, .5 if s > 0 else PI - .5, cy - .1, T)) for s in (-1, 1)]
    for g in (0, 180):
        with khung(0, cy, g):
            vanh_dung(0, zp, .60, .72, -.18, .02, T, n=28); ban([(.62 * C_(2 * PI * i / 28), zp + .62 * S_(2 * PI * i / 28)) for i in range(28)], -.10, 0, 'nh_trang'); ban([(q * .40, zp + r_ * .46) for q, r_ in ((-.62, -.72), (.42, -.72), (.40, -.30), (.62, .10), (.50, .52), (.30, .78), (.22, 1.05), (.08, .80), (-.18, .66), (-.62, .22), (-.88, -.02), (-.80, -.22), (-.52, -.20), (-.18, -.02), (-.30, -.36))], -.15, -.10, 'nr_xanh'); ong([(-.42, -.14, zp - .30), (0, -.14, zp - .52), (.42, -.14, zp - .30)], .04, .04, 'nr_xanh', 6)
    tien(0, cy, [(.30, zp + .70), (.36, zp + .78), (.36, zp + .88), (.30, zp + .92)], 'nr_vang', 14); bau(0, cy, zp + 1.04, .30, .30, .20, 'nr_do', 14, 8); [ong([(.33 * C_(t), cy + .33 * S_(t), zp + .9), (.30 * C_(t), cy + .30 * S_(t), zp + 1.14), (0, cy, zp + 1.28)], .035, .03, 'nr_vang', 5) for t in [2 * PI * i / 6 for i in range(6)]]; bau(0, cy, zp + 1.34, .07, .07, .08, 'nr_vang', 8, 6); tien(0, cy, [(.02, zp + 1.3), (.012, zp + 2.9)], 'chi', 5)
    for e, k_ in ((-1, 0), (1, 1)):              # hai cột cờ nghiêng nhẹ giữa mặt dài
        p, q_ = (e * .30, .5, h2 + .1), (e * 1.15, -.35, h2 + 5.2); ong([p, q_], .04, .03, 'nh_trang', 8); (sao_co if k_ else co_dang)(q_[0], q_[1], q_[2] - .05, 2.1)
    [(tien(x, y, [(.03, h3 + .4), (.03, h3 + .85)], 'chi', 6), bau(x, y, h3 + 1.0, .13, .13, .16, 'nh_trang', 10, 7)) for x, y in [(e * (hw - 1.0), y) for e in (-1, 1) for y in (1.0, s - 1.0)]]
def rong_dap(x, y, z, L, e):
    """Rồng đắp nổi trên nóc: thân dày uốn sóng nằm sát bờ nóc, đuôi phía trong, đầu ngẩng quay ra đầu hồi; mây cuộn đỡ dưới thân."""
    m = 'nr_men'; P = [(0, .30), (.14, .62), (.30, .34), (.47, .66), (.63, .40), (.78, .72), (.88, 1.0), (.94, 1.28)]; rong([(x + e * L * t, y, z + h) for t, h in P], .33, m, 1.05)
    for t, h, r in ((.07, .22, .20), (.22, .26, .26), (.38, .24, .24), (.55, .26, .28), (.71, .26, .26), (.86, .40, .32), (.97, .34, .24)): cuon(x + e * L * t, z + h, r, m, e, t * 5, y, .30)
    hop(*sorted((x, x + e * L)), y - .14, y + .14, z, z + .22, m); [la_(x + e * L * (.02 - .02 * j), z + .45 + .1 * j, .75, .22, (PI - .5 - .4 * j) if e > 0 else .5 + .4 * j, y, m) for j in range(3)]
def _dong_nguoi(ma):
    """Bản sao người đứng, thay toàn bộ vật liệu bằng đồng."""
    from xep_nguoi import nap
    me = nap(ma)
    if me is None: return None
    me = me.copy()
    for i in range(len(me.materials)): me.materials[i] = M['nr_dong']
    return me
def tuong_nguoi_thanh_nien(x, y):
    """Tượng đồng người thanh niên Nguyễn Tất Thành trên bệ đá đỏ: dáng đứng khái quát, không tạc chân dung."""
    for r, z0, z1 in ((3.6, 0, .18), (3.1, .18, .36)): tru(x, y, r, z0, z1, 'da_hoa', 40)
    hop(x - 1.15, x + 1.15, y - 1.15, y + 1.15, .3, .7, 'da_do'); loft(cn(x - .95, x + .95, y - .95, y + .95), cn(x - .78, x + .78, y - .78, y + .78), .7, 2.5, 'da_do'); hop(x - .92, x + .92, y - .92, y + .92, 2.5, 2.66, 'da_do'); hop(x - .55, x + .55, y - .90, y - .80, 1.35, 1.95, 'nr_vang'); me = _dong_nguoi('t'); me and dat(me, x, y, 2.66, 0, 1.75)
KE_SONG = [(-57, 20), (-54, 5), (-46, -5), (-38, -17), (-28, -28), (-13, -40), (16, -49), (70, -60), (96, -63)]        # mép nước theo OpenStreetMap, khung riêng
def chau_kieng(x, y, kieu=0, s=1.0):
    """Chậu đất nung trồng cây uốn: 0 tháp tầng, 1 tán tròn, 2 búp nhọn."""
    tien(x, y, [(.34 * s, .1), (.52 * s, .55 * s + .1), (.58 * s, .62 * s + .1), (.50 * s, .62 * s + .1)], 'nr_chan', 16); z = .1 + .6 * s
    if kieu == 0: ong([(x, y, z), (x, y, z + 2.0 * s)], .05, .03, 'go', 6); [bui_thap(x + r * .4 * C_(a) * s, y + r * .4 * S_(a) * s, r * s, z + h * s) for r, h in ((.62, .15), (.52, .65), (.42, 1.1), (.30, 1.5)) for a in (0, 2.1, 4.2)]
    elif kieu == 1: ong([(x, y, z), (x + .1, y, z + .8 * s)], .07, .05, 'go', 6); [bui_thap(x + .45 * C_(a) * s, y + .45 * S_(a) * s, .85 * s, z + (.6 + .25 * (i % 2)) * s) for i, a in enumerate((0, 1.25, 2.5, 3.8, 5.0))]
    else: [bui_thap(x, y, r * s, z + h * s) for r, h in ((.80, 0), (.78, .45), (.62, .9), (.42, 1.3))]
def song_va_ke():
    """Nước phù sa có gợn sóng nhỏ hai cỡ; vệt rêu mỏng loang theo mực nước trên mái kè."""
    m = M['nr_song']; m['be_mat'] = 'khong'; t = m.node_tree; N = t.nodes; B = N['Principled BSDF']; B.inputs['Roughness'].default_value = .10; g = N.new('ShaderNodeNewGeometry'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 2.6, 1); mp.inputs['Rotation'].default_value = (0, 0, .35); t.links.new(g.outputs['Position'], mp.inputs['Vector']); nor = None
    for co, k, d in ((.55, .55, .22), (2.6, .45, .045)):
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = co; n.inputs['Detail'].default_value = 3; b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = k; b.inputs['Distance'].default_value = d; t.links.new(mp.outputs[0], n.inputs['Vector']); t.links.new(n.outputs[0], b.inputs['Height']); nor and t.links.new(nor, b.inputs['Normal']); nor = b.outputs[0]
    t.links.new(nor, B.inputs['Normal'])
    m = M['nr_ke']; m['be_mat'] = 'khong'; t = m.node_tree; N = t.nodes; B = N['Principled BSDF']; i = B.inputs['Base Color']; cu = i.links[0].from_socket; g = N.new('ShaderNodeNewGeometry'); x = N.new('ShaderNodeSeparateXYZ'); t.links.new(g.outputs['Position'], x.inputs[0]); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .9; n.inputs['Detail'].default_value = 7; t.links.new(g.outputs['Position'], n.inputs['Vector']); a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; t.links.new(n.outputs[0], a.inputs[0]); a.inputs[1].default_value = -1.1; t.links.new(x.outputs[2], a.inputs[2]); q = N.new('ShaderNodeMapRange'); t.links.new(a.outputs[0], q.inputs[0]); [q.inputs[j].__setattr__('default_value', v) for j, v in ((1, -1.55), (2, -.92), (3, .85), (4, 0))]; mx = N.new('ShaderNodeMixRGB'); t.links.new(q.outputs[0], mx.inputs[0]); t.links.new(cu, mx.inputs[1]); mx.inputs[2].default_value = (.055, .060, .026, 1); t.links.new(mx.outputs[0], i)
def ghe(x, y, goc, z=-1.12):
    """Ghe gỗ nhỏ có mui tre, dài 7 m."""
    n = 14; V = []
    for i in range(n + 1): t = 2 * i / n - 1; b = .78 * (1 - abs(t) ** 2.6) + .10; zt = .42 + .62 * abs(t) ** 2.4; V += [(3.5 * t, -b, zt), (3.4 * t, -b * .62, -.12 + .45 * abs(t) ** 3), (3.4 * t, b * .62, -.12 + .45 * abs(t) ** 3), (3.5 * t, b, zt), (3.42 * t, b * .84, zt - .02), (3.35 * t, b * .5, .12 + .4 * abs(t) ** 3), (3.35 * t, -b * .5, .12 + .4 * abs(t) ** 3), (3.42 * t, -b * .84, zt - .02)]
    with khung(x, y, goc, z):
        khoi(V, [(8 * i + j, 8 * i + (j + 1) % 8, 8 * (i + 1) + (j + 1) % 8, 8 * (i + 1) + j) for i in range(n) for j in range(8)], 'nr_thuyen'); [hop(q - .12, q + .12, -.62, .62, .36, .42, 'nr_thuyen') for q in (-2.2, 1.6, 2.4)]
        A = [PI * i / 12 for i in range(13)]; khoi([(q, .80 * C_(t), .42 + .95 * S_(t)) for q in (-1.5, .9) for t in A], [(i, 13 + i, 14 + i, i + 1) for i in range(12)] + [(i + 1, 14 + i, 13 + i, i) for i in range(12)], 'go'); ong([(3.0, .5, .6), (4.6, 1.3, -.2)], .03, .03, 'go', 5)
def san_nha_rong():
    """Khuôn viên bên sông: kè đá, hàng rào cây xén, sân lát, tượng đồng, chậu kiểng, hàng cây tán tròn, bãi xe máy."""
    B0 = [(-57, 60), *KE_SONG, (96, 60)]; lt(B0, -1.4, .10, 'lat_san'); lt([(-57.5, 59), (-57.5, 20), *KE_SONG[1:], (900, -110), (900, 1500), (-160, 1500)], -2, -.16, 'nen_tp' if 'nen_tp' in M else 'lat'); hop(-1500, 1500, -1500, 1500, -1.6, -1.22, 'nr_song')
    song_va_ke(); k = len(KE_SONG); NV = [Vector((b_[1] - a[1], a[0] - b_[0])).normalized() for a, b_ in zip(KE_SONG, KE_SONG[1:])]; NG = [(NV[max(0, i - 1)] + NV[min(k - 2, i)]).normalized() * 2.6 for i in range(k)]; CH = [(x + n_.x, y + n_.y, -1.3) for (x, y), n_ in zip(KE_SONG, NG)]
    for (x0, y0), (x1, y1) in zip(KE_SONG, KE_SONG[1:]):   # kè đá xiên xuống nước, bó vỉa, hàng rào xén
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); nx, ny = dy / L, -dx / L; khoi([(x0, y0, .12), (x1, y1, .12), CH[KE_SONG.index((x1, y1))], CH[KE_SONG.index((x0, y0))]], [(3, 2, 1, 0)], 'nr_ke'); R = random.Random(int(L)); [bau(x0 + dx * t + nx * 2.6 * u, y0 + dy * t + ny * 2.6 * u, .12 - 1.42 * u, R.uniform(.18, .34), R.uniform(.16, .3), .12, 'nr_kegach', 6, 4) for t, u in [(R.random(), R.random()) for _ in range(0)]]
        thanh((x0, y0, .16), (x1, y1, .16), .35, .22, 'da', 4); m = int(L / .75); [bui_xen(x0 + dx * (i + .5) / m - nx * 1.3, y0 + dy * (i + .5) / m - ny * 1.3, 1.02) for i in range(m)]; [den_co(x0 + dx * (i + .5) * 14 / L - nx * 2.6, y0 + dy * (i + .5) * 14 / L - ny * 2.6, 3.4, bong=1) for i in range(int(L / 14))]
    chau_kieng(-6.5, -16, 0, 1.35); cay('viet', -9.6, -17.5, .95); lt(cn(-34, 34, -3.6, -1.2), 0, .13, 'nr_gach')
    for x0, x1, y0, y1 in ((8, 32, -36, -22), (24, 44, -14, 6)): lt(cn(x0, x1, y0, y1), 0, .16, 'co'); dai(cn(x0, x1, y0, y1), .16, 0, .24, 'da', kin=True); [bui_xen(x, y0 + .6, .8) for x in range(x0 + 1, x1, 1)]
    R = random.Random(12)
    for x in (-15.5, -12, -8.6, -5.2, 5.2, 8.6, 12, 15.5): chau_kieng(x, -2.4, 0 if abs(x) > 9 else 1, .85)
    for i in range(26): x, y = R.uniform(-27, 7), R.uniform(-35, -8); (math.hypot(x + 6.5, y + 19.5) > 4.6 and y > -30 - (x + 27) * .35 + 3) and chau_kieng(x, y, R.randrange(3), R.uniform(.8, 1.25))
    for t, x, y, s in (('viet', -13.5, -7.6, 1.55), ('viet', 5.6, -9.6, 1.45), ('viet', 13.8, -13.5, 1.35), ('viet', 21.5, -15.5, 1.45), ('viet', 29.5, -19.5, 1.5), ('nhan', 35.5, -26.5, 1.3), ('nhan', 28.5, -10.5, 1.0), ('viet', 27, 2, 1.1), ('sao_den', 30, 14, 1.1), ('viet', 38, -8, 1.2), ('viet', -27, 6, 1.1), ('nhan', -33, -4, 1.0), ('sao_den', 26, 30, 1.2), ('viet', -24, 32, 1.2), ('sao_den', -8, 38, 1.3), ('sao_den', 10, 40, 1.3)): cay(t, x, y, s)
    [den_toa(x, 1.6, z, 60, (1, .72, .42), .2) for x in (-13, -6.5, 0, 6.5, 13) for z in (4.2, 8.6)]; bai_xe_(10, -40.5, .64, -.16, 24, 78, .1, 9); hop(-46, -24, 14, 24, .1, 3.4, 'nr_hong'); mai_hoi(-46, -24, 14, 24, 3.4, 3.0, 'nr_ngoi', .6); la_rung(-28, 24, -34, -5, 160, .108, 10); ghe(3.2, -54.3, 14); ong([(5.55, -53.4, .25), (6.6, -55.0, -1.35)], .025, .035, 'go', 6)
    for i in range(26): a, r = R.uniform(0, 6.3), R.uniform(0, 2.6); bui_thap(-20 + r * C_(a) * 1.8, -57 + r * S_(a), R.uniform(.22, .4), -1.36)
def nguoi_nha_rong():
    """Chiều trên bến: ông giáo dẫn học trò đứng trong sân bến kể chuyến tàu rời bến năm 1911; chiếc ghe về bến."""
    dat_nguoi([('k', -7.9, -21.0, (-5.0, -23)), ('g', -5.2, -21.6, (-7.9, -21)), ('c', -4.6, -22.8, (-7.9, -21)), ('b', -6.4, -23.0, (-7.9, -21)), ('y', 3.0, -12.0, (3, 0)), ('u', 12.5, -17.5, (6, -3)), ('nhom:fj', -18.5, -13.0, 40), ('t', 17, -20.5, (28, -20)), ('hk09', 5.35, -53.75, (0, -56), -.72)])
    dong_nguoi([(-24, 6, -31, -20, 13, None), (-20, 20, -8.6, -4.4, 10, 'doc'), (-12, 10, -20, -10, 7, (0, 0)), (6, 26, -21, -16, 6, None), (8, 24, -39.4, -37.4, 6, (10, -20))], 61, None, [(-6.2, -21.4, 3.0), (-6.5, -16, 3.2)])
# <<< nha_rong

# >>> nha_hat_ha_noi
# ---------------- 7. Nhà hát Lớn Hà Nội
def vat_lieu_hn():
    M.update(hn_vang=nhieu('v_hnv', (.56, .315, .042), (.63, .375, .068), .5, .85), hn_trang=nhieu('v_hnt', (.70, .675, .60), (.77, .75, .68), .6, .75), hn_da=gach_lat('hn_da', (.050, .056, .066), (.082, .090, .104), (.022, .025, .03), .22, .16, .55, .5), hn_bac=nhieu('v_hnb', (.13, .145, .140), (.20, .215, .205), 1.4, .8), hn_chop=vl('hn_chop', (.060, .022, .013), .55), hn_chop_dam=vl('hn_chop_dam', (.022, .009, .006), .7), hn_go=go('hn_go', (.050, .022, .011), (.09, .042, .02)), hn_chu=vl('hn_chu', (.50, .27, .035), .35, .7), hn_hoa=vl('hn_hoa', (.17, .060, .018), .7), hn_nau=vl('hn_nau', (.075, .032, .020), .6), hn_sat=vl('hn_sat', (.018, .018, .02), .45, .4), hn_gach=gach_lat('hn_gach', (.30, .115, .065), (.40, .170, .10), (.2, .15, .12), .30, .30, .85), hn_hong=gach_lat('hn_hong', (.34, .20, .165), (.42, .27, .225), (.2, .18, .17), .40, .40, .8), hn_kinh=phat_('hn_kinh', (1, .62, .28), .9))
    for k in ('hn_vang', 'hn_trang'): M[k]['be_mat'] = 'vua'
    for k in ('hn_da', 'hn_bac'): M[k]['be_mat'] = 'da'
    cu_hoa('hn_vang', .06, .30, 0, .04, .12, .28, .9, lot=(.70, .62, .45)); cu_hoa('hn_trang', .05, .30, 0, 0, .10, .16, .9); cu_hoa('hn_bac', .05, .35, 0, 0, .2, .4, 0); cu_hoa('hn_da', .02, .35, 0, 0, 0, .3, 17, .9)
def o_hoa_hn(w, h):
    """Ô ghép hoa văn: nền nâu, dây hoa vàng đồng uốn sóng."""
    hop(-w / 2, w / 2, -.05, .0, -h / 2, h / 2, 'hn_hoa'); [hop(-w / 2, w / 2, -.08, .0, z - .03, z + .03, 'hn_chu') for z in (-h / 2, h / 2)]; n = max(2, round(w / (h * .95))); p = w / n
    for i in range(n): x = -w / 2 + p * (i + .5); vanh_dung(x, 0, h * .14, h * .22, -.08, -.04, 'hn_chu', n=14); bau(x, -.06, 0, h * .09, .03, h * .09, 'hn_chu', 8, 5); [cuon(x + s * p * .33, s * h * .10, h * .20, 'hn_chu', s, 1, -.06, .20) for s in (-1, 1)]
def ban_cong_hn():
    """Ban công cong đỡ bằng một con sơn vữa hình phễu nhiều cánh; gốc: tâm, sàn z=0, tường y=0, nhô về -y."""
    N, a = 26, [PI * i / 25 for i in range(26)]; TD = [(.14, .18, -1.40), (.32, .38, -1.32), (.38, .46, -1.18), (.70, .78, -.92), (1.04, 1.06, -.60), (1.16, 1.18, -.46), (1.16, 1.18, -.34), (1.28, 1.28, -.28), (1.32, 1.32, -.06), (1.32, 1.32, .02)]; V = []
    for k, (rx, ry, z) in enumerate(TD): V += [(rx * C_(-t) * (1 - (.07 * abs(S_(5 * t)) if 2 <= k <= 4 else 0)), -ry * S_(t) * (1 - (.10 * abs(S_(5 * t)) if 2 <= k <= 4 else 0)) , z) for t in a]
    khoi(V, [(j * N + i + 1, j * N + i, (j + 1) * N + i, (j + 1) * N + i + 1) for j in range(len(TD) - 1) for i in range(N - 1)] + [tuple(range((len(TD) - 1) * N, len(TD) * N))], 'hn_trang')
    [cuon(s * .60, -.78, .24, 'hn_trang', s, .5, -.62, .24) for s in (-1, 1)]; bau(0, -.60, -1.05, .18, .15, .22, 'hn_trang', 10, 7); [la_(s * .10, -1.0, .42, .20, PI / 2 + s * .5, -.78, 'hn_trang') for s in (-1, 0, 1)]
    for i in range(24): t = PI * (i + .5) / 24; tien(1.18 * C_(t), -1.18 * S_(t), [(.035, .02), (.075, .22), (.035, .46), (.055, .62)], 'hn_nau', 7)
    [khoi([(r * C_(t), -r * S_(t), z) for z in (.62, .78) for r in (1.06, 1.31) for t in a], [f for i in range(N - 1) for f in ((i, i + 1, N + i + 1, N + i), (2 * N + i, 3 * N + i, 3 * N + i + 1, 2 * N + i + 1), (N + i, N + i + 1, 3 * N + i + 1, 3 * N + i))], 'hn_trang')]
def cot_hn(h):
    """Cột tròn Ionic thân khía rãnh, vành hoa lá ở một phần tư dưới và sát đầu cột."""
    m, r = 'hn_trang', .55; tien(0, 0, [(.80, 0), (.80, .16), (.76, .20), (.80, .30), (.74, .40), (.62, .46), (.68, .56), (.60, .66)], m, 28); n = 20; Z = [(.66, 1.0), (h * .25, .995), (h * .6, .95), (h - .95, .86)]
    V = [(r * k * q * C_(t), r * k * q * S_(t), z) for z, k in Z for t, q in [(2 * PI * (i + e) / n, g) for i in range(n) for e, g in ((0, 1), (.22, 1), (.5, .925), (.78, 1))]]; c = 4 * n; khoi(V, [(j * c + i, j * c + (i + 1) % c, (j + 1) * c + (i + 1) % c, (j + 1) * c + i) for j in range(3) for i in range(c)], m)
    for z, k in ((h * .25, 1.0), (h - 1.22, .875)):
        tien(0, 0, [(r * k, z - .30), (r * k + .06, z - .28), (r * k + .06, z - .22), (r * k + .02, z - .20), (r * k + .02, z + .20), (r * k + .06, z + .22), (r * k + .06, z + .28), (r * k, z + .30)], m, 28); [bau((r * k + .03) * C_(t), (r * k + .03) * S_(t), z + .07 * (-1) ** i, .085, .085, .10, m, 6, 4) for i, t in enumerate([2 * PI * i / 18 for i in range(18)])]
    tien(0, 0, [(.47, h - .95), (.56, h - .85), (.49, h - .78), (.49, h - .60), (.62, h - .42), (.62, h - .34)], m, 24); hop(-.66, .66, -.66, .66, h - .20, h, m); hop(-.60, .60, -.60, .60, h - .36, h - .20, m); [cuon(sx * .52, h - .50, .27, m, sx, 1.4, sy * .56, .26) for sx in (-1, 1) for sy in (-1, 1)]; [hop(*sorted((sx * .36, sx * .66)), -.56, .56, h - .64, h - .36, m) for sx in (-1, 1)]
def vom_goc_hn(x, y, r, z, h):
    """Vòm bốn múi lợp đá đen vút lên đỉnh, sống trắng đắp nổi, cửa bầu dục khung hoa văn."""
    T, N = 'hn_trang', 12; hop(x - r - .12, x + r + .12, y - r - .12, y + r + .12, z, z + .75, T); f = lambda t: (r * (1 - t ** 1.9) * .93 + r * .07 * (1 - t) + .30 * t, z + .75 + h * t)
    for g in range(4):
        with khung(x, y, 90 * g):
            Q = [f(i / N) for i in range(N + 1)]; khoi([(s * p, -p, q) for p, q in Q for s in (-1, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(N)], 'hn_da'); day_([(p, -p, q) for p, q in Q], [.24 - .10 * i / N for i in range(N + 1)], T, 8); [bau(p * 1.0, -p, q, .20, .20, .13, T, 7, 5) for p, q in Q[1:-1:2]]
            zc = z + .75 + h * .46; p = f(.46)[0]; k_ = _mau_('hn_cua_vom', cua_vom_hn); K_.KH.append(K_.KH[-1] @ Matrix.Translation((0, -p - .02, zc)) @ Matrix.Rotation(math.radians(-24), 4, 'X')); dat_(k_, 0, 0, 0, r / 2.15); K_.KH.pop()
    q = z + .75 + h; tien(x, y, [(.52, q - .18), (.60, q), (.42, q + .14), (.36, q + .5), (.50, q + .62), (.44, q + .75), (.26, q + .85), (.24, q + 1.15), (.34, q + 1.25), (.16, q + 1.4), (.10, q + 1.65), (.03, q + 1.8), (.015, q + 4.2)], T, 16); [cuon(x + s * .42, q + .25, .22, T, s, 1, y - .35, .25) for s in (-1, 1)]
def cua_vom_hn():
    T = 'hn_trang'; ov = lambda a, b, n=26: [(a * C_(2 * PI * i / n), b * S_(2 * PI * i / n)) for i in range(n)]; P, Q = ov(.60, .72), ov(.36, .46); tam(P, [Q], -.26, T); thanh_lo(P, -.26, .4, T); thanh_lo(Q, -.26, .1, T); ban(Q, -.06, -.04, 'hn_nau'); [bau(.62 * C_(t), -.24, .74 * S_(t), .09, .10, .09, T, 6, 4) for t in [2 * PI * i / 16 for i in range(16)]]; [cuon(s * .55, .66, .24, T, s, 2, -.22, .25) for s in (-1, 1)]; [cuon(s * .50, -.70, .20, T, -s, 0, -.22, .25) for s in (-1, 1)]; [la_(0, .72, .42, .2, PI / 2 + .5 * e, -.22, T) for e in (-1, 0, 1)]
def be_den_hn():
    """Bệ trắng nhô trước khối góc: khung bảng, vòng hoa cuộn hai bên, đèn sắt trên đỉnh."""
    T = 'hn_trang'; hop(-1.10, 1.10, -.95, .05, 0, .55, T); hop(-.82, .82, -.75, .05, .55, 3.7, T); hop(-1.0, 1.0, -.92, .05, 3.7, 3.95, T); hop(-.86, .86, -.80, .05, 3.95, 4.15, T); vien(0, .95, 1.10, 2.25, 0, .10, .06, T, y=-.75) if False else [hop(a, b, -.81, -.74, c, d, T) for a, b, c, d in ((-.60, .60, .85, .95), (-.60, .60, 3.2, 3.3), (-.60, -.50, .85, 3.3), (.50, .60, .85, 3.3))]
    [cuon(0, 2.75 - .55 * i, .22, T, (-1) ** i, 0, -.78, .24) for i in range(3)]; [la_(0, 1.1 + .35 * i, .42, .18, PI / 2 + s * .8, -.76, T) for i in range(6) for s in (-1, 1)]
    for s in (-1, 1): cuon(s * 1.02, .95, .48, T, s, 0, -.35, .30); cuon(s * .98, 3.2, .34, T, s, 2.4, -.35, .30); day_([(s * .92, -.35, 3.1), (s * 1.06, -.35, 2.4), (s * .98, -.35, 1.6), (s * 1.18, -.35, 1.1)], [.10, .17, .15, .20], T, 8); [bau(s * (1.0 + .06 * (i % 2)), -.45, 1.5 + .25 * i, .13, .12, .12, T, 7, 5) for i in range(7)]
    tien(0, -.38, [(.16, 4.15), (.16, 4.3), (.06, 4.4), (.05, 5.1), (.08, 5.2)], 'hn_sat', 10); [(ong([(0, -.38, 5.0), (s * .28, -.38, 4.92), (s * .42, -.38, 5.15)], .025, .025, 'hn_sat', 5), tien(s * .42, -.38, [(.06, 5.15), (.12, 5.2), (.15, 5.5), (.05, 5.62), (.02, 5.72)], 'den', 8)) for s in (-1, 1)]; tien(0, -.38, [(.07, 5.25), (.14, 5.3), (.17, 5.65), (.06, 5.8), (.02, 5.95)], 'den', 8)
def su_tu_canh(x, y, z, s=1.0, goc=0):
    """Linh vật có cánh ngồi trên trụ tường hồi (dáng khái quát theo ảnh cận)."""
    m = 'hn_trang'
    with khung(x, y, goc, z):
        day_([(0, .55 * s, .45 * s), (0, .1 * s, .75 * s), (0, -.45 * s, 1.0 * s), (0, -.62 * s, 1.35 * s)], [.36 * s, .36 * s, .34 * s, .24 * s], m, 10); bau(0, -.72 * s, 1.62 * s, .25 * s, .30 * s, .28 * s, m, 10, 7); bau(0, -1.0 * s, 1.52 * s, .13 * s, .16 * s, .12 * s, m, 8, 5); [bau(.27 * C_(t) * s, -.60 * s, (1.62 + .30 * S_(t)) * s, .12 * s, .12 * s, .12 * s, m, 6, 4) for t in [2 * PI * i / 9 for i in range(9)]]
        for e in (-1, 1): day_([(e * .22 * s, -.45 * s, .9 * s), (e * .24 * s, -.60 * s, .45 * s), (e * .24 * s, -.62 * s, 0)], [.14 * s, .10 * s, .11 * s], m, 7); bau(e * .27 * s, .45 * s, .35 * s, .17 * s, .38 * s, .34 * s, m, 8, 6); [day_([(e * .25 * s, (-.05 + .10 * i) * s, 1.05 * s), (e * .45 * s, (.15 + .16 * i) * s, (1.75 - .06 * i) * s), (e * .42 * s, (.10 + .24 * i) * s, (2.25 - .24 * i) * s)], [.05 * s, .10 * s, .03 * s], m, 5) for i in range(6)]
        ong([(0, .9 * s, .3 * s), (0, 1.25 * s, .8 * s), (0, 1.05 * s, 1.25 * s)], .07 * s, .04 * s, m, 6); hop(-.45 * s, .45 * s, -.85 * s, .95 * s, -.12 * s, .02, m)
def nha_hat_ha_noi():
    """Nhà hát Lớn Hà Nội (1901-1911): mười cột Ionic, năm ban công cong, bốn vòm góc lợp đá đen, bậc thềm hai vế."""
    vat_lieu_hn(); V, T, S = 'hn_vang', 'hn_trang', 'hn_da'; b0, hw, e_, zc, YG = 2.3, 15.2, 9.15, .99, -1.15; z1, z2, z3 = 7.3, 14.1, 17.2; hc = z2 - 6.0
    for i in range(6): e = 6 - i; hop(-19.5 - .40 * e, 19.5 + .40 * e, -7.3 - .40 * e, 6, .165 * i, .165 * (i + 1), 'hn_bac')
    hop(-19.5, 19.5, -7.3, 78, 0, zc - .004, 'hn_bac')
    for i in range(8): e = 8 - i; hop(-e_ - .2, e_ + .2, -1.5 - .36 * e, 3, zc + (b0 - zc) * i / 8, zc + (b0 - zc) * (i + 1) / 8 - .003 * (i == 7), 'hn_bac')
    hop(-hw + .4, hw - .4, 1.2, 70, .5, b0, V)
    COT = _mau_('hn_cot', lambda: cot_hn(hc)); BC = _mau_('hn_bc', ban_cong_hn); X = [-8.4 + 3.36 * i for i in range(6)]; XB = [-6.72 + 3.36 * i for i in range(5)]
    # hiên năm gian: vòm bẹt vàng dưới, cột tròn trên, ban công cong rời
    with khung(0, .36): mat_dung((-e_, e_, b0, z1), [dict(x=x, z=b0, w=2.0, h=3.62, vom=.45, kieu='ho', day=.8, chan=False) for x in XB], V, .8); [vien(x, b0, 2.0, 3.62, .45, .16, .06, V, False) for x in XB]
    hop(-e_, e_, .40, 4.2, z1 - .12, z1 + .02, 'hn_gach'); hop(-e_, e_, .30, .5, z1 - .22, z1 + .01, T); hop(-e_, e_, .6, 4.2, z2 - .02, z2 + .2, T)
    for x in X:                                   # đế cột rãnh ngang
        hop(x - .80, x + .80, -.55, .98, b0, b0 + .5, V); [hop(x - .72, x + .72, -.47, .96, b0 + .56 + .60 * i, b0 + .56 + .60 * (i + 1) - .06, V) for i in range(5)]; hop(x - .68, x + .68, -.43, .95, b0, 5.6, V); hop(x - .74, x + .74, -.50, .97, 5.52, 5.68, T); hop(x - .86, x + .86, -.62, 1.0, 5.68, 6.0, T); dat_(COT, x, .20, 6.0)
    for x in XB: dat_(BC, x, .37, z1 + .05); hop(x - .30, x + .30, .18, .4, b0 + 3.45, b0 + 3.9, T); hop(x - .24, x + .24, .25, .7, z2 - .55, z2 + .05, T); den_toa(x, 2.4, z1 - .7, 70, (1, .72, .42), .2); den_toa(x, 2.4, z2 - .8, 60, (1, .74, .45), .2)
    with khung(0, 4.2):                           # tường trong: cửa gỗ vòm dưới, cửa vòm hoa gió trên, hàng cột nhỏ
        mat_dung((-e_, e_, b0, z2), [dict(x=x, z=b0, w=1.8, h=3.5, vom=1, kieu='ho', day=.35) for x in XB] + [dict(x=x, z=z1 + .05, w=1.75, h=4.4, vom=1, kieu='ho', day=.35) for x in XB], V)
        for x in XB:
            for z, w_, h_ in ((b0, 1.8, 3.5), (z1 + .05, 1.75, 4.4)):
                hop(x - w_ / 2, x + w_ / 2, .2, .3, z, z + h_ - w_ / 2, 'hn_go'); [hop(x + s * w_ * .25 - .30, x + s * w_ * .25 + .30, .16, .21, z + h_ * .24, z + h_ - w_ / 2 - .15, 'hn_kinh') for s in (-1, 1)]; ban([(x + w_ / 2 * C_(PI * i / 14), z + h_ - w_ / 2 + w_ / 2 * S_(PI * i / 14)) for i in range(15)], .22, .3, 'hn_kinh'); [thanh((x, .18, z + h_ - w_ / 2), (x + w_ / 2 * C_(a), .18, z + h_ - w_ / 2 + w_ / 2 * S_(a)), .05, .05, 'hn_go') for a in [PI * i / 6 for i in range(1, 6)]]; vanh_dung(x, z + h_ - w_ / 2, w_ * .20, w_ * .26, .14, .22, 'hn_go', 0, 180, 14); vien(x, z, w_, h_, 1, .20, .10, T, False); hop(x - .16, x + .16, -.2, .02, z + h_ - .1, z + h_ + .42, T)
        for x in X: tien(x, -.55, [(.26, b0), (.26, b0 + .3), (.20, b0 + .4), (.18, z1 - .9), (.28, z1 - .6), (.28, z1 - .5)], T, 14); tien(x, -.55, [(.30, z1), (.30, z1 + .3), (.22, z1 + .4), (.19, z2 - .8), (.32, z2 - .4), (.32, z2)], T, 14); hop(x - .3, x + .3, -.1, .02, z1, z2, T)
    for i in (0, 1, 3, 4):                         # cổng sắt hoa
        x = XB[i]; [hop(x + q - .015, x + q + .015, 1.6, 1.63, b0, b0 + 1.75 + .25 * abs(q), 'hn_sat') for q in [-1.0 + .16 * j for j in range(13)]]; [hop(x - 1.02, x + 1.02, 1.59, 1.64, b0 + q, b0 + q + .05, 'hn_sat') for q in (.15, 1.0, 1.6)]; [cuon(x + s * .5, b0 + .57, .28, 'hn_sat', s, 0, 1.6, .10) for s in (-1, 1)]
    # hai khối góc
    OH = _mau_('hn_o', lambda: o_hoa_hn(1.75, .62)); BD = _mau_('hn_be', be_den_hn)
    for s in (-1, 1):
        x0, x1 = sorted((s * e_, s * hw)); xc = s * 12.05
        with khung(0, YG):
            mat_dung((x0, x1, zc, z2), [dict(x=xc, z=z1 + 1.15, w=1.55, h=3.45, vom=0, day=.3, go='hn_chop')], V); zb = zc
            for i in range(7): z = zb + .05 + .66 * i; hop(x0 - .02, x1 + .02, -.12, .02, z, z + .60, V)
            hop(x0 - .05, x1 + .05, -.20, .02, zb, zb + .45, V); hop(x0 - .04, x1 + .04, -.22, .03, 5.68, 6.0, T); hop(x0, x1, -.10, .02, z1 - .2, z1 + .12, T)
            vien(xc, z1 + 1.15, 1.55, 3.45, 0, .26, .12, T, False); hop(xc - 1.25, xc + 1.25, -.42, .02, z1 + 4.95, z1 + 5.2, T); hop(xc - 1.12, xc + 1.12, -.30, .02, z1 + 4.75, z1 + 4.95, T); [cuon(xc + e * 1.0, z1 + 4.55, .2, T, e, 1, -.2, .26) for e in (-1, 1)]; vong_hoa(xc - .8, xc + .8, z1 + 5.75, .32, T, -.08, .06); bau(xc, -.1, z1 + 5.75, .22, .10, .28, T, 9, 6)
            hop(xc - 1.15, xc + 1.15, -.34, .02, z1 + .78, z1 + .95, T); [tien(xc - .85 + .17 * i, -.20, [(.035, z1 + .95), (.065, z1 + 1.1), (.03, z1 + 1.3), (.05, z1 + 1.45)], 'hn_nau', 6) for i in range(11)]; hop(xc - 1.05, xc + 1.05, -.30, -.10, z1 + 1.45, z1 + 1.55, T); [hop(a, b, -.07, .02, c, d, T) for a, b, c, d in ((xc - .95, xc + .95, 6.25, 6.36), (xc - .95, xc + .95, 7.02, 7.13), (xc - .95, xc - .84, 6.25, 7.13), (xc + .84, xc + .95, 6.25, 7.13))]
            for q in (s * 9.86, s * 14.45): hop(q - .72, q + .72, -.60, .02, zb, 5.55, V); hop(q - .80, q + .80, -.68, .02, zb, zb + .5, V); [hop(q - .76, q + .76, -.64, .02, zb + .60 + .66 * i, zb + .60 + .66 * i + .58, V) for i in range(6)]; hop(q - .84, q + .84, -.74, .02, 5.68, 6.0, T); dat_(COT, q, -.02, 6.0)
            dat_(BD, xc, -.30, zb); den_hat(xc, -2.6, 1.3, (xc, 0, 11), 260, (1, .78, .5), .3, 80)
            hop(x0 + .25, x1 - .25, -.30, .02, z2 + .98, z2 + 1.80, T); [dat_(OH, xc + e * 1.50, -.31, z2 + 1.39) for e in (-1, 1)]; vanh_dung(xc, z2 + 1.39, .001, .42, -.40, -.3, T, n=22); vanh_dung(xc, z2 + 1.39, .28, .36, -.46, -.4, T, n=22)
        hop(s * e_ - .03, s * e_ + .03, YG, 1, zc, z2, V)
    # diềm trên cột: chạy theo khối góc nhô, dải bảng chữ, răng cưa, phào
    P = [(-hw - .2, YG - .28), (-e_ + .1, YG - .28), (-e_ + .1, -.45), (e_ - .1, -.45), (e_ - .1, YG - .28), (hw + .2, YG - .28), (hw + .2, 15), (-hw - .2, 15)]
    lt(P, z2 - .02, z3 - .05, T); phao(P, [(0, z2), (.08, z2 + .02), (.08, z2 + .32), (.15, z2 + .36), (.15, z2 + .66), (.28, z2 + .78), (.28, z2 + .88), (0, z2 + .92)], T)
    phao(P, [(0, z3 - 1.15), (.10, z3 - 1.10), (.14, z3 - .95), (.14, z3 - .82), (.62, z3 - .52), (.92, z3 - .50), (.95, z3 - .22), (1.08, z3 - .05), (1.08, z3 + .02), (0, z3 + .12)], T); [hop(x - .13, x + .13, -1.12, -.45, z3 - .80, z3 - .50, T) for x in [-8.7 + .56 * i for i in range(32)]]
    for s in (-1, 1): [hop(x - .13, x + .13, YG - .96, YG - .28, z3 - .80, z3 - .50, T) for x in [s * (e_ + .2 + .56 * i) for i in range(11)]]; [hop(*sorted((s * (hw + .2), s * (hw + .88))), y - .13, y + .13, z3 - .80, z3 - .50, T) for y in [YG + .2 + .56 * i for i in range(28)]]
    hop(-5.9, 5.9, -.50, -.4, z2 + 1.02, z2 + 1.76, V); [hop(-6.0, 6.0, -.53, -.4, z, z + .07, T) for z in (z2 + .96, z2 + 1.76)]; chu('NHÀ HÁT LỚN HÀ NỘI', 0, -.52, z2 + 1.39, .66, 'hn_chu', .05); [dat_(OH, s * 7.75, -.47, z2 + 1.39) for s in (-1, 1)]; [vanh_dung(s * 6.4, z2 + 1.39, .001, .22, -.55, -.4, T, n=16) for s in (-1, 1)]
    # đỉnh tường: lan can con tiện, trụ có bình thấp, trụ góc vai cuộn
    zt = z3 + .10; lan_can((-8.6, -.55), (8.6, -.55), zt, 1.10, T, False, .27)
    def tru_binh(x, y): hop(x - .36, x + .36, y - .36, y + .36, zt, zt + 1.35, T); hop(x - .46, x + .46, y - .46, y + .46, zt + 1.30, zt + 1.45, T); tien(x, y, [(.20, zt + 1.45), (.16, zt + 1.55), (.36, zt + 1.78), (.40, zt + 1.92), (.26, zt + 2.08), (.12, zt + 2.14), (.10, zt + 2.26), (.02, zt + 2.34)], T, 14)
    def tru_vai(x, y):
        hop(x - .55, x + .55, y - .55, y + .55, zt, zt + 1.6, T); hop(x - .68, x + .68, y - .68, y + .68, zt + 1.55, zt + 1.75, T); hop(x - .40, x + .40, y - .40, y + .40, zt + 1.75, zt + 2.4, T); tien(x, y, [(.45, zt + 2.4), (.50, zt + 2.55), (.22, zt + 2.75), (.12, zt + 2.95)], T, 12); [(cuon(x + e * .52, zt + 1.98, .26, T, e, 1, y - .45, .28), cuon(x + e * .72, zt + .5, .30, T, e, 0, y - .5, .28)) for e in (-1, 1)]
    [tru_binh(x, -.55) for x in (-5.04, -1.68, 1.68, 5.04)]; [tru_binh(s * 8.5, -.55) for s in (-1, 1)]
    for s in (-1, 1): lan_can((s * 10.3, YG - .35), (s * 14.4, YG - .35), zt, 1.10, T, False, .27); [tru_vai(s * x, YG - .25) for x in (9.75, 14.95)]; [tru_binh(s * 14.95, y) for y in (3.0, 7.0, 11.0)]; [lan_can((s * 14.95, a), (s * 14.95, b), zt, 1.10, T, False, .30) for a, b in ((-.8, 2.6), (3.4, 6.6), (7.4, 10.6), (11.4, 14.6))]; vom_goc_hn(s * 12.25, 2.35, 2.15, zt, 4.3)
    # hai hông và thân sau
    for s in (-1, 1):
        with khung(s * (hw + .02), 6.9, 90 * s):
            mat_dung((-8.05, 8.05, zc, z2), [dict(x=x, z=q, w=1.5, h=h_, vom=v, day=.3, vien=T, b=.22, p=.1, go='hn_chop') for x in (-4.6, 0, 4.6) for q, h_, v in ((b0 + 1.1, 3.0, .4), (z1 + 1.0, 3.7, 0))], T); [hop(-8.05, 8.05, -.10, .02, zc + .05 + .66 * i, zc + .65 + .66 * i, V) for i in range(7)]; hop(-8.05, 8.05, -.22, .02, 5.68, 6.0, T); hop(-8.05, 8.05, -.12, .02, z1 - .2, z1 + .12, T)
            for x in (-6.9, -2.3, 2.3, 7.2): q = x; hop(q - .72, q + .72, -.45, .02, zc, 5.68, V); dat_(COT, q, .05, 6.0)
            [(hop(x - 1.2, x + 1.2, -.4, .02, z1 + 4.95, z1 + 5.2, T), dat_(OH, x, -.22, z2 + 1.39)) for x in (-4.6, 0, 4.6)]
        with khung(s * 18.2, 45, 90 * s):
            mat_dung((-30, 30, zc, z2), [dict(x=-27 + 4.5 * i, z=q, w=1.5, h=h_, vom=v, day=.3, vien=T, b=.22, p=.1, go='hn_chop') for i in range(13) for q, h_, v in ((b0 + 1.1, 3.0, .4), (z1 + .9, 3.9, 1))], V); [tru_ap(-29.2 + 4.5 * i, 6.0, z2, .8, .18, T, .7) for i in range(14)]; hop(-30, 30, -.1, .02, z1 - .1, z1 + .25, T); [hop(-30, 30, -.10, .02, zc + .05 + .66 * i, zc + .65 + .66 * i, V) for i in range(7)]; hop(-30, 30, -.22, .02, 5.68, 6.0, T); [dat_(OH, -27 + 4.5 * i, -.12, z2 + 1.39) for i in range(13)]
        with khung(s * (hw + 1.7), 14.98): mat_dung((-1.5, 1.5, zc, z2), [], V)
        hop(*sorted((s * hw, s * (hw + 2.6))), 8.0, 14.4, zc, 7.0, T); lan_can((s * (hw + 2.5), 8.1), (s * (hw + 2.5), 14.3), 7.0, .95, T, True, .3, 3); [hop(*sorted((s * (hw + 2.55), s * (hw + 2.75))), y - .5, y + .5, zc, 6.6, T) for y in (8.6, 13.8)]; hop(*sorted((s * (hw + 2.58), s * (hw + 2.66))), 9.6, 12.8, zc, 5.0, 'hn_go')
        # mái kính khung sắt hình quạt xòe
        cx, cy, n = s * (hw + 2.5), 11.2, 14; A = [(-90 if s > 0 else 90) + 180 * i / n for i in range(n + 1)]; P0 = [(cx + 1.0 * C_(math.radians(a)), cy + 1.3 * S_(math.radians(a)), 6.7) for a in A]; P1 = [(cx + 4.6 * C_(math.radians(a)), cy + 4.4 * S_(math.radians(a)), 5.5) for a in A]
        for i in range(n): khoi([P0[i], P1[i], P1[i + 1], P0[i + 1]], [(0, 1, 2, 3), (3, 2, 1, 0)], 'kinh_co'); thanh(P1[i], P1[i + 1], .10, .38, 'hn_sat'); [bau(*(Vector(P1[i]).lerp(Vector(P1[i + 1]), t) - Vector((0, 0, .02))), .07, .07, .08, 'hn_chu', 5, 4) for t in (.2, .5, .8)]
        [thanh(p, q, .06, .12, 'hn_sat') for p, q in zip(P0, P1)]; [tru(cx + 4.2 * C_(math.radians(a)), cy + 4.0 * S_(math.radians(a)), .07, .1, 5.5, 'hn_sat', 10) for a in (A[2], A[7], A[12])]
    Q = [(-18.3, 15), (18.3, 15), (18.3, 75), (-18.3, 75)]; phao(Q, co_phao(z2 + .2, .5, .3), T); lt(Q, z2 + .1, z3, T); phao(Q, co_phao(z3 - .45, .75, .9), T); [lan_can((s * 18.2, 16), (s * 18.2, 74), zt, 1.0, T, True, .4, 3.4) for s in (-1, 1)]
    lt(cn(-14.4, 14.4, .4, 15), z3, zt + .04, 'hn_gach'); lt(cn(-17.4, 17.4, 15, 74), z3, zt + .04, 'hn_gach')
    A, B = [(-9.3, 1.2, zt), (9.3, 1.2, zt), (9.3, 17, zt), (-9.3, 17, zt)], [(-6.6, 7.6, zt + 3.7), (6.6, 7.6, zt + 3.7), (6.6, 10.4, zt + 3.7), (-6.6, 10.4, zt + 3.7)]; khoi(A + B, [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)] + [(4, 5, 6, 7)], S); [thanh(a, b, .28, .22, T, 6) for a, b in zip(A, B)]; [thanh(B[i], B[(i + 1) % 4], .25, .22, T, 6) for i in range(4)]; [(cuon(x, zt + 4.15, .22, 'hn_sat', 1, 0, 7.6, .10), cuon(x + .35, zt + 4.15, .22, 'hn_sat', -1, 0, 7.6, .10)) for x in [-6.3 + .72 * i for i in range(18)]]; hop(-6.6, 6.6, 7.58, 7.62, zt + 4.4, zt + 4.45, 'hn_sat')
    O = [(13 * C_(math.radians(180 + 180 * i / 24)), 34 + 9 * S_(math.radians(180 + 180 * i / 24))) for i in range(25)]; W = O + [(13, 69), (-13, 69)]; lt(W, zt, zt + 3.9, T); phao(W, co_phao(zt + 3.6, .6, .7), T); k = [(.12 * x, 46 + (y - 46) * .30) for x, y in W]; loft(W, k, zt + 4.2, zt + 10.6, S); lt(k, zt + 10.5, zt + 10.8, T); [ong([(*W[i], zt + 4.3), (*k[i], zt + 10.7)], .12, .09, T, 5) for i in range(0, 25, 3)]
    for i in range(1, 24, 2): a = math.radians(180 + 180 * i / 24); x, y = 13.1 * C_(a), 34 + 9.1 * S_(a); K_.KH.append(K_.KH[-1] @ Matrix.Translation((x, y, zt + 2.0)) @ Matrix.Rotation(math.atan2(9 * C_(a), -13 * S_(a)) if False else a + PI / 2, 4, 'Z')); vanh_dung(0, 0, .42, .66, -.12, .1, T, n=20); vanh_dung(0, 0, .001, .43, -.04, .1, 'hn_nau', n=20); K_.KH.pop()
    for s in (-1, 1): hop(*sorted((s * 12.2, s * 13.6)), 47.2, 48.8, zt, zt + 7.4, T); su_tu_canh(s * 12.9, 48, zt + 7.5, 1.15, 90 * s); thanh((s * 12.9, 48, zt + 7.0), (0, 48, zt + 12.2), .7, .8, T); [vom_goc_hn(s * 16.0, y, 2.0, zt, 4.0) for y in (20.0, 71.0)]
    tien(0, 1.0, [(.10, zt), (.05, zt + 8.0)], 'nh_trang', 8); sao_co(0, 1.0, zt + 7.9, 3.2, -18); tien(1.6, 6, [(.04, zt), (.012, zt + 8)], 'chi', 5)
def o_che(x, y, z=2.12, m='ls_o_do', r=.56):
    """Chiếc ô đang mở, tám múi, cán tới tay người."""
    M.setdefault('ls_o_do', vl('ls_o_do', (.42, .03, .03), .5)); M.setdefault('ls_o_den', vl('ls_o_den', (.02, .022, .028), .4)); M.setdefault('ls_o_xanh', vl('ls_o_xanh', (.03, .12, .22), .5)); M.setdefault('ls_o_trang', vl('ls_o_trang', (.62, .60, .55), .5)); n = 8; V = [(x, y, z + .24)] + [(x + r * q * C_(2 * PI * (i + e) / n) * (1 if e == 0 else .95), y + r * q * S_(2 * PI * (i + e) / n) * (1 if e == 0 else .95), z + h - (0 if e else .015)) for q, h in ((.55, .165), (1, -.02)) for i in range(n) for e in (0, .5)]; c = 2 * n
    F = [(0, 1 + i, 1 + (i + 1) % c) for i in range(c)] + [(1 + i, 1 + c + i, 1 + c + (i + 1) % c, 1 + (i + 1) % c) for i in range(c)]; khoi(V, F + [f[::-1] for f in F], m); ong([(x, y, z + .30), (x, y, z - .95)], .011, .011, 'chi', 5)
def hop_dan(x, y, goc, z):
    """Hộp đàn vĩ cầm đeo lưng."""
    M.setdefault('ls_hopdan', vl('ls_hopdan', (.045, .018, .012), .45))
    with khung(x, y, goc, z): bau(0, .23, 1.02, .16, .09, .22, 'ls_hopdan', 12, 8); bau(0, .23, 1.32, .13, .08, .18, 'ls_hopdan', 12, 8); day_([(0, .23, 1.40), (0, .22, 1.62), (0, .22, 1.80)], [.08, .06, .05], 'ls_hopdan', 8)
def nguoi_nhhn():
    """Mưa thu: cô sinh viên áo dài khoác hộp đàn, che ô đỏ, vội băng qua quảng trường tới buổi hòa nhạc; đôi bạn già chung ô trên thềm."""
    dat_nguoi([('y', 10.8, -24.0, (4, -8)), ('hk05', 3.1, -5.6, (1, 3), .99), ('hk06', 2.4, -5.5, (0, 3), .99), ('b', -6.0, -9.8, (-3, 2)), ('e', 6.72, 1.9, (4, -16), 2.3), ('j', -3.8, 2.0, 90, 2.3), ('hk09', -2.9, 2.0, -90, 2.3), ('a', -16.5, -15.0, 80), ('k', -.2, 1.8, (3, -20), 2.3)]); from xep_nguoi import huong
    R = random.Random(8); CH = ('ls_o_den', 'ls_o_xanh', 'ls_o_trang', 'ls_o_den', 'ls_o_do'); V_ = [(R.uniform(-15, 22), R.uniform(-22, -11), i) for i in range(17)]
    for x, y, i in V_:
        if math.hypot(x - 10.8, y + 24) > 3.5 and _cach_ra(x, y, 2.2): g = huong(x, y, 0, 0) if i % 3 else 90 * (-1) ** i; a = math.radians(g); dat_nguoi([(DI_[i % 15], x, y, g)]); i % 4 == 1 and dat_nguoi([(DI_[(i + 4) % 15], x + .5 * C_(a), y + .5 * S_(a), g)]); o_che(x + .02 + (.24 * C_(a) if i % 4 == 1 else 0), y + .02 + (.24 * S_(a) if i % 4 == 1 else 0), 2.17, CH[i % 5], .68 if i % 4 == 1 else .56)
    [dat_nguoi([(DUNG_[(i * 5 + 3) % 13], x, y, g, 2.3)]) for i, (x, y, g) in enumerate(((-6.4, 1.9, 10), (-5.7, 2.2, -40), (6.0, 2.4, 20), (-1.9, -.9, 180), (1.9, 2.3, -20), (3.4, 2.0, 30), (-7.0, 2.6, 60), (2.6, 2.6, 70)))]; o_che(10.72, -23.9, 2.15, 'ls_o_do'); hop_dan(10.8, -24.0, huong(10.8, -24, 4, -8), 0.165); o_che(2.75, -5.5, 3.05, 'ls_o_den', .66); o_che(-6.0, -9.75, 2.15, 'ls_o_xanh'); o_che(-16.4, -15.0, 2.12, 'ls_o_trang')
def san_nhhn():
    """Quảng trường trước nhà hát: dải gạch hồng sát thềm, đèn cổ, hàng cau và cây lớn hai bên, lá sấu rụng."""
    lt(cn(-23.5, 23.5, -12.2, 84), -.2, .178, 'hn_hong'); hop(-23.5, 23.5, -12.4, -12.2, -.1, .20, 'da'); lt(cn(-70, 70, -60, -12.4), -.25, .162, 'nhua_tp' if 'nhua_tp' in M else 'nhua')
    for s in (-1, 1): den_co(s * 13.6, -9.4, 5.0); den_co(s * 21.5, -8.5, 5.0); den_toa(s * 13.6, -9.4, 5.3, 90, (1, .78, .5), .2); [cay('cau_vua', s * 25.5, y, .95) for y in (4, 13, 22, 31)]; [bui_xen(s * x, 3.0, 1.2) for x in (23, 24.6, 26.2)]; [cay('xa_cu', s * 32, y, 1.25) for y in (0, 14, 30)]
    for s, t in ((-1, 'HÒA NHẠC MÙA THU'), (1, 'ĐÊM NHẠC THÍNH PHÒNG')):
        hop(s * 18.6 - 1.2, s * 18.6 + 1.2, -2.0, -1.9, 1.6, 7.6, 'hn_nau'); [tru(s * 18.6 + e * 1.25, -1.95, .05, 0, 7.8, 'hn_sat', 8) for e in (-1, 1)]; chu(t.split(' ')[0] + ' ' + t.split(' ')[1], s * 18.6, -2.02, 3.2, .34, 'hn_chu', .02); chu(' '.join(t.split(' ')[2:]), s * 18.6, -2.02, 2.6, .30, 'hn_chu', .02); vanh_dung(s * 18.6, 5.6, .55, .66, -2.05, -2.0, 'hn_chu', n=26); ong([(s * 18.6 - .5, -2.05, 4.4), (s * 18.6 + .3, -2.05, 6.6)], .03, .02, 'hn_chu', 5)
    la_rung(-30, 30, -34, -12.6, 150, .168, 12)
# <<< nha_hat_ha_noi

# >>> ga_da_lat
# ---------------- 8. Ga Đà Lạt
def vat_lieu_dl():
    M.update(dl_vang=nhieu('v_dgv', (.56, .315, .042), (.63, .375, .068), .6, .85), dl_trang=nhieu('v_dgt', (.66, .65, .60), (.75, .74, .69), .7, .75), dl_ngoi=gach_lat('dl_ngoi', (.105, .026, .013), (.225, .058, .026), (.05, .022, .016), .20, .13, .85, .5), dl_do=nhieu('v_dgd', (.155, .024, .019), (.21, .040, .029), .8, .75), dl_nen=nhieu('v_dgn', (.20, .045, .035), (.27, .07, .05), 1.2, .5), dl_san=nhieu('v_dgs', (.12, .12, .115), (.24, .24, .23), .9, .95), dl_mang=vl('dl_mang', (.045, .04, .036), .9), dl_da=gach_lat('dl_da', (.17, .165, .155), (.26, .25, .235), (.10, .095, .09), .34, .24, .9, .5), dl_lat=gach_lat('dl_lat', (.22, .235, .25), (.30, .315, .33), (.15, .16, .17), .9, .6, .6, .5), dl_tl=nhieu('v_dtl', (.035, .075, .022), (.075, .125, .035), 3, .8), dl_vo=nhieu('v_dvo', (.10, .062, .040), (.17, .11, .075), 6, .95), dl_dd=vl('dl_dd', (.018, .019, .021), .45, .5), dl_bat=vl('dl_bat', (.42, .035, .03), .6))
    for t, c, k in (('do', (.50, .012, .010), .16), ('vang', (.80, .42, .02), .26), ('la', (.015, .16, .055), .15), ('lam', (.010, .07, .30), .18), ('sang', (1, .60, .26), .34)): M['dl_k_' + t] = phat_('dl_k_' + t, c, k) if t == 'sang' else vl('dl_k_' + t, [q * .42 for q in c], .12)
    for k in ('dl_vang', 'dl_trang', 'dl_do'): M[k]['be_mat'] = 'vua'
    M['dl_ngoi']['be_mat'] = 'vua'; M['dl_da']['be_mat'] = 'da'
    cu_hoa('dl_vang', .03, .26, 0, .03, .10, .08, .1, lot=(.72, .66, .52)); cu_hoa('dl_trang', .06, .34, 0, .02, .1, .20, .1); cu_hoa('dl_do', .05, .25, 0, .04, .1, .4, .1, lot=(.42, .28, .2)); cu_hoa('dl_ngoi', 0, .50, 0, 0, 0, .12, .1, .9); cu_hoa('dl_san', .04, .5, 0, 0, .3, .4, .1); cu_hoa('dl_da', 0, .25, 0, 0, 0, .3, 0)
KM = ('dl_k_vang', 'dl_k_do', 'dl_k_la', 'dl_k_sang', 'dl_k_lam', 'dl_k_vang', 'dl_k_sang', 'dl_k_do')
def tang_mai_dl(P, z):
    """Diềm mái nhiều lớp: gờ trắng, hàng ngói đứng, gờ trắng, máng tối."""
    phao(P, [(-.9, z), (0, z), (.02, z + .20), (-.04, z + .21)], 'dl_trang'); phao(P, [(-.02, z + .20), (.0, z + .23), (-.20, z + .62), (-.24, z + .62)], 'dl_ngoi'); phao(P, [(-.22, z + .60), (-.17, z + .60), (-.17, z + .78), (-.32, z + .79)], 'dl_trang'); phao(P, [(-.31, z + .79), (-.33, z + .66), (-.62, z + .66), (-.62, z + .75)], 'dl_mang')
def cua_mau(w, h, giua=False, hat=1):
    """Cửa kính màu lớn: 3 dải đứng hẹp - rộng - hẹp, 3 tầng, dải giữa chia ô nhỏ 4 x 4, ô dưới lớn. Gốc giữa chân."""
    T, R = 'dl_trang', random.Random(hat); X = [-w / 2, -w * .235, w * .235, w / 2]; Z = [0, h * .335, h * .80, h]; hop(-w / 2, w / 2, .10, .14, 0, h, 'toi_'); b = .15
    for i, x in enumerate(X): hop(x - (b if 0 < i < 3 else .12), x + (b if 0 < i < 3 else .12), -.17, .12, -.12, h + .12, T)
    for z in Z: hop(-w / 2, w / 2, -.165, .12, z - b * .8, z + b * .8, T)
    for i in range(3):
        for j in range(3):
            x0, x1, z0, z1 = X[i] + b, X[i + 1] - b, Z[j] + b * .8, Z[j + 1] - b * .8
            if giua and i == 1 and j == 2: continue
            nx, nz = {(1, 1): (4, 4), (1, 0): (1, 3), (1, 2): (4, 1), (0, 1): (1, 3), (2, 1): (1, 3)}.get((i, j), (1, 2) if j == 0 else (1, 1)); dx, dz = (x1 - x0) / nx, (z1 - z0) / nz
            for p in range(nx):
                for q in range(nz): hop(x0 + dx * p, x0 + dx * (p + 1), .02, .06, z0 + dz * q, z0 + dz * (q + 1), ('dl_k_vang', 'dl_k_do', 'dl_k_lam')[q] if (i, j) == (1, 0) else R.choice(KM))
            if (i, j) != (1, 0): [hop(x0 + dx * p - .045, x0 + dx * p + .045, -.10, .06, z0, z1, T) for p in range(1, nx)]; [hop(x0, x1, -.10, .06, z0 + dz * q - .045, z0 + dz * q + .045, T) for q in range(1, nz)]
    if giua:                                     # bảng tên ngay đầu cửa giữa
        hop(-w / 2 + .10, w / 2 - .10, -.20, .06, Z[2] + .02, h + .02, T); hop(-w / 2 + .24, w / 2 - .24, -.225, -.1, Z[2] + .13, h - .09, 'dl_do'); hop(-w / 2 + .30, w / 2 - .30, -.24, -.1, Z[2] + .19, h - .15, 'dl_vang')
def gia_do():
    """Giá đỡ trắng gắn tường, dưới có con sơn thuôn."""
    T = 'dl_trang'; hop(-.62, .62, -.55, .02, .30, .46, T); hop(-.50, .50, -.46, .02, .16, .30, T); hop(-.24, .24, -.34, .02, -.02, .16, T); [tien(0, -.20, [(.02, -.75), (.13, -.66), (.07, -.56), (.16, -.42), (.10, -.30), (.17, -.12), (.17, 0)], T, 10)]
def ga_da_lat():
    """Ga Đà Lạt (1932-1938): ba đầu hồi vai gãy gợi núi Langbiang, cửa kính màu, mái ngói bo góc nhiều lớp, hai mái đón tròn đầu."""
    vat_lieu_dl(); V, T, N, D = 'dl_vang', 'dl_trang', 'dl_ngoi', 'dl_do'; hw, sd, cy = 26.0, 14.4, 7.2; z0, zb, zt = 4.75, 10.0, 14.3
    P0 = vien_thuoc(-hw, hw, 0, sd, 5.0, 12); GX = 6.9
    # trệt: hiên mở tối, tường trong đỏ sẫm phần dưới, trụ vàng, băng ghế trắng, nền đỏ
    lt(co_vao(P0, -.4), 0, .16, 'dl_nen'); I = co_vao(P0, 3.4); lt(I, .1, 3.5, V); lt(co_vao(P0, 3.32), .1, 1.35, D); lt(co_vao(P0, 3.30), 1.35, 1.48, T); lt(co_vao(P0, 1.4), 3.30, 3.45, T)
    for x in [-20.5, -16.4, -12.3, 12.3, 16.4, 20.5]:
        hop(x - 1.45, x + 1.45, 3.22, 3.45, .16 if abs(x) < 13 else 1.7, 2.95, 'toi_'); hop(x - 1.35, x + 1.35, 3.30, 3.36, 1.75, 2.85, 'dl_k_sang') if abs(x) > 13 else hop(x - .9, x + .9, 3.24, 3.3, .3, 2.7, 'dl_k_sang'); [hop(x + e - .05, x + e + .05, 3.12, 3.3, 1.7, 2.95, T) for e in (-1.45, -.48, .48, 1.45)]; [hop(x - 1.5, x + 1.5, 3.12, 3.3, z - .05, z + .05, T) for z in (1.7, 2.95)] if abs(x) > 13 else None; den_toa(x, 1.6, 3.1, 55, (1, .74, .45), .2)
    for x in (-22.6, -18.4, -14.3, -10.4, 10.4, 14.3, 18.4, 22.6): hop(x - .24, x + .24, 1.7, 2.2, .1, 3.35, V); hop(x - .27, x + .27, 1.67, 2.23, .1, .9, D)
    hop(-10, 10, 3.28, 3.46, .16, 3.3, D); [hop(x - 1.25, x + 1.25, 3.18, 3.3, .16, 2.9, 'hn_go' if 'hn_go' in M else 'go') for x in (-7.2, -3.6, 0, 3.6, 7.2)]; [hop(x + e * .6 - .48, x + e * .6 + .48, 3.12, 3.2, 1.0, 2.7, 'dl_k_sang') for x in (-7.2, -3.6, 0, 3.6, 7.2) for e in (-1, 1)]; [den_toa(x, 0, 3.0, 70, (1, .74, .45), .2) for x in (-7, 0, 7)]
    for x in (-19.3, -15.2, -1.9, 1.9, 15.2, 19.3): [hop(x - .85, x + .85, 2.35 + .11 * i, 2.43 + .11 * i, .52 + .0 * i, .57, T) for i in range(5)]; [hop(x - .85, x + .85, 2.90 + .03 * i, 2.94 + .03 * i, .68 + .13 * i, .77 + .13 * i, T) for i in range(4)]; [hop(x + e * .75 - .03, x + e * .75 + .03, 2.35, 3.0, .16, .55, T) for e in (-1, 1)]
    # mái hiên dưới và băng cửa kính màu trên
    tang_mai_dl(P0, 3.25); A = co_vao(P0, .62); B = co_vao(P0, 2.5); loft(A, B, 3.98, 4.82, N); P1 = co_vao(P0, 2.55); lt(P1, 4.3, 4.92, T); lt(co_vao(P1, .12), 4.6, 5.50, V); phao(co_vao(P1, .10), [(0, 5.42), (.12, 5.44), (.12, 5.62), (0, 5.66)], T); lt(co_vao(P1, .45), 5.3, 6.9, T); G = co_vao(P1, .42); mau = 0
    for a, b_ in zip(G, G[1:] + G[:1]):
        L = math.hypot(b_[0] - a[0], b_[1] - a[1])
        if L > .3:
            with khung((a[0] + b_[0]) / 2, (a[1] + b_[1]) / 2, math.degrees(math.atan2(b_[1] - a[1], b_[0] - a[0]))):
                k = max(1, round(L / .92)); p = L / k
                for i in range(k): mau += 1; hop(-L / 2 + p * i + .07, -L / 2 + p * (i + 1) - .07, -.02, .02, 5.92, 6.48, KM[(mau * 5 + mau // 3) % 8]); hop(-L / 2 + p * i - .07, -L / 2 + p * i + .07, -.10, .02, 5.84, 6.56, T)
                hop(-L / 2, L / 2, -.10, .02, 5.80, 5.92, T); hop(-L / 2, L / 2, -.10, .02, 6.48, 6.60, T)
    P2 = co_vao(P0, 1.75); tang_mai_dl(P2, 6.55); A = co_vao(P2, .62); B = co_vao(P2, 3.55); loft(A, B, 7.28, 10.05, N); xr = hw - 10.2; E = [(max(-xr, min(xr, x)), cy + (y - cy) * .02) for x, y in B]; loft(co_vao(P2, 3.47), E, 10.07, 12.35, N); [thanh((s * (hw - 6.6), cy + e * (sd / 2 - 6.2), 10.15), (s * xr, cy, 12.42), .24, .16, T) for s in (-1, 1) for e in (-1, 1)]; ong([(-xr, cy, 12.42), (xr, cy, 12.42)], .13, .13, N, 7)
    for s in (-1, 1):                            # khe thông gió trắng ở chỗ gãy mái hai đầu
        for e in (-1, 1): y = cy + e * 2.25; x0, x1 = sorted((s * (hw - 9.2), s * (hw - 5.6))); hop(x0, x1, min(y, y + e * .25), max(y, y + e * .25), 9.65, 10.5, 'dl_mang'); [hop(x0 - .05, x1 + .05, min(y, y + e * .40), max(y, y + e * .40), z, z + .13, T) for z in (9.6, 9.95, 10.3)]; [hop(x - .08, x + .08, min(y, y + e * .40), max(y, y + e * .40), 9.6, 10.43, T) for x in (x0, x1)]
    # ba đầu hồi vai gãy
    y0, yb = .75, 13.6
    for i in (-1, 0, 1):
        x = i * GX; o = i or 0; TR = [(-3.0, zb), (0, zt), (3.0, zb)]
        def canh(e):                             # cạnh dưới: mép ngoài của hồi hai bên loe ôm xuống
            return [(e * 3.0, zb), (e * 3.55, 8.2), (e * 4.25, 6.5), (e * 5.1, z0)] if e == o else [(e * 3.0, zb), (e * 3.12, 7.2), (e * 3.22, 6.2)]
        Lk, Rk = canh(-1), canh(1); W = [(Lk[-1][0], z0), (Rk[-1][0], z0)] + [q for q in reversed(Rk) if q[1] > z0] + [(0, zt)] + [q for q in Lk if q[1] > z0]; W = [W[0]] + W[1:]
        w, h = 3.35, 4.62
        with khung(x, y0):
            tam(W, [[(-w / 2, 5.2), (w / 2, 5.2), (w / 2, 5.2 + h), (-w / 2, 5.2 + h)]], 0, V)
            with khung(0, .05, 0, 5.2): cua_mau(w, h, i == 0, 5 + i)
            hop(-w / 2 - .25, w / 2 + .25, -.30, .05, 4.95, 5.12, T); hop(-3.05, 3.05, -.12, .02, zb - .10, zb + .10, T)
            for e, k in ((-1, Lk), (1, Rk)):
                for p, q in zip([(0, zt)] + k, k): thanh((p[0], -.10, p[1]), (q[0], -.10, q[1]), .22, .17, T); n_ = (Vector((q[0] - p[0], q[1] - p[1]))).normalized(); nx, nz = (-n_.y * -e if False else 0, 0); u = Vector((-n_.y, n_.x)) * (1 if (Vector((-n_.y, n_.x)).x * e < 0) else -1); thanh((p[0] + u.x * .21, -.05, p[1] + u.y * .21), (q[0] + u.x * .21, -.05, q[1] + u.y * .21), .13, .13, D)
            for e in (-1, 1): e == o or dat_(_mau_('dl_gia', gia_do), e * 3.42, 0, 6.6)
            if o: dat_(_mau_('dl_gia', gia_do), o * 2.65, 0, 6.6)
            ban(cn(-3.0, 3.0, 4.1, 5.0), .0, .1, V)
            if i == 0:
                zc = 11.35; tru_d = [(1.05 * C_(2 * PI * j / 48), zc + 1.05 * S_(2 * PI * j / 48)) for j in range(48)]; ban(tru_d, -.14, 0, 'nh_trang')
                for j in range(12):
                    a = PI * j / 6; c_, s_ = .82 * C_(a), .82 * S_(a)
                    if j % 3 == 0: thanh((c_ * .90, -.16, zc + s_ * .90), (c_ * 1.14, -.16, zc + s_ * 1.14), .13, .05, 'den_nhua')
                    else: bau(c_, -.145, zc + s_, .095, .03, .095, 'den_nhua', 10, 6)
                bau(0, -.15, zc, .23, .04, .23, 'den_nhua', 16, 8); thanh((0, -.18, zc), (.30, -.18, zc + .42), .07, .03, 'den_nhua'); thanh((0, -.19, zc), (.38, -.19, zc - .62) if False else (-.02, -.19, zc + .74), .05, .03, 'den_nhua'); chu('DALAT', 0, -.21, 5.2 + h * .90 + .02, .66, 'dl_do', .06)
        for e, k in ((-1, Lk), (1, Rk)):          # các mặt mái ngói chạy xuyên ra sau, ba chóp phía đường ray
            K = [(0, zt)] + k
            for p, q in zip(K, K[1:]): u = Vector((q[0] - p[0], q[1] - p[1])).normalized(); nx, nz = (-u.y, u.x) if -u.y * e > 0 else (u.y, -u.x); g = [(q, .02), (p, .02), (p, -.14), (q, -.14)]; khoi([(x + a[0] + nx * d, yy, a[1] + nz * d) for yy in (y0 - .02, yb) for a, d in g], [(0, 1, 5, 4), (4, 5, 1, 0)][:1] + [(1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (0, 3, 2, 1), (4, 5, 6, 7)] if e < 0 else [(4, 5, 1, 0), (5, 6, 2, 1), (6, 7, 3, 2), (7, 4, 0, 3), (1, 2, 3, 0), (7, 6, 5, 4)], N)
        ong([(x, y0 - .05, zt + .06), (x, yb + .1, zt + .06)], .10, .10, N, 6)
        with khung(x, yb, 180): tam([(-q[0], q[1]) for q in reversed(W)][::1] if False else [(-3.2, 6.2), (3.2, 6.2), (3.0, zb), (0, zt), (-3.0, zb)], [], 0, V); [thanh((0, -.1, zt), (e * 3.0, -.1, zb), .22, .17, T) for e in (-1, 1)]
    for s in (-1, 1): hop(*sorted((s * 2.9, s * 4.0)), 2.2, 3, 4.3, zb + .3, V); tien(s * GX / 2, 1.2, [(.045, 6.4), (.03, 13.6)], 'dl_dd', 6); (sao_co if s > 0 else co_dang)(s * GX / 2, 1.2, 13.5, 1.7)
    hop(-GX - 5.0, GX + 5.0, .55, 1.1, 4.45, 4.85, T); hop(-3.0, 3.0, .35, .9, 4.4, 4.95, T)
    for s in (-1, 1):                            # ô cong nhỏ kiểu buồng lái sát cụm hồi
        c = (s * 11.9, 2.95); tien(*c, [(1.55, 4.55), (1.55, 5.35), (1.62, 5.40), (1.62, 5.60), (1.22, 5.68), (1.22, 6.62), (1.50, 6.64), (1.52, 6.80), (.3, 7.0)], T, 36); vanh(c, 1.23, 1.25, 5.92, 6.48, 'dl_k_do', n=36); [hop(c[0] + 1.25 * C_(a) - .05, c[0] + 1.25 * C_(a) + .05, c[1] + 1.25 * S_(a) - .05, c[1] + 1.25 * S_(a) + .05, 5.8, 6.6, T) for a in [2 * PI * j / 12 for j in range(12)]]
        # mái đón tròn đầu
        x = s * GX; VT = lambda d: vien_thuoc(x - 4.3 + d, x + 4.3 - d, -9.0 + d, 3.0 - d, 4.05 - d, 14); C = VT(0); tang_mai_dl(C, 3.22); C2 = VT(1.95); loft(VT(.62), C2, 3.95, 4.72, N); lt(C2, 4.0, 4.94, T); lt(VT(2.17), 4.4, 4.96, 'dl_mang'); lt(VT(2.27), 4.4, 4.985, 'dl_san'); lt(VT(.9), 3.24, 3.34, T)
        for e in (-1, 1): tru(x + e * 1.75, -5.9, .27, .1, 3.3, D, 18); O = [(x + e * 1.75 + 1.05 * C_(2 * PI * j / 24), -5.9 + .72 * S_(2 * PI * j / 24)) for j in range(24)]; lt(O, 0, .62, T); lt(co_vao(O, .12), .5, .64, 'dat'); [khom_hoa(x + e * 1.75 + .62 * C_(a), -5.9 + .42 * S_(a), 'hong' if j % 2 else 'vang', .42, .58) for j, a in enumerate([2 * PI * j / 7 for j in range(7)])]
        den_toa(x, -4.5, 3.0, 60, (1, .76, .48), .2)
    # cánh trái dài, cánh phải ngắn
    for p, q, y1, y2 in ((-46.5, -24.5, 1.6, 9.6), (24.5, 31.0, 3.4, 10.6)):
        L = q - p; n = max(1, int(L / 4.4)); hop(p + .8, q, y1 + .9, y2 - .8, .1, 3.3, D); hop(p + .74, q, y1 + .84, y1 + .92, 1.35, 1.48, T)
        for i in range(n): x = p + 1 + L / n * (i + .5); vh = i == n - 2; hop(x - 1.5, x + 1.5, y1 + .80, y1 + .9, .1 if vh else 1.6, 2.8, V if vh else 'toi_'); vh or (hop(x - 1.35, x + 1.35, y1 + .77, y1 + .82, 1.7, 2.7, 'dl_k_sang'), [hop(x + d - .05, x + d + .05, y1 + .70, y1 + .82, 1.6, 2.8, T) for d in (-1.5, -.5, .5, 1.5)], [hop(x - 1.55, x + 1.55, y1 + .70, y1 + .82, z, z + .1, T) for z in (1.55, 2.75)])
        P = vien_thuoc(p, q, y1, y2, 1.0, 5); tang_mai_dl(P, 2.95); W = co_vao(P, .62); my = (y1 + y2) / 2; loft(W, [(max(p + 2.2, min(q - 1, x)), my + (y - my) * .03) for x, y in W], 3.68, 6.2, N); ong([(p + 2.2, my, 6.22), (q - 1, my, 6.22)], .11, .11, N, 6)
        if p < -30:
            for x in (-33.2,): hop(x - 1.7, x + 1.7, y1 + 1.6, my, 4.5, 5.35, T); [hop(x - 1.4 + .47 * i, x - 1.4 + .47 * i + .34, y1 + 1.55, y1 + 1.62, 4.75, 5.2, 'toi_') for i in range(6)]; khoi([(x - 1.9, y1 + 1.45, 5.4), (x + 1.9, y1 + 1.45, 5.4), (x + 1.7, my, 6.15), (x - 1.7, my, 6.15)], [(0, 1, 2, 3), (3, 2, 1, 0)], N); [thanh((x + e * 1.85, y1 + 1.4, 5.45), (x + e * 1.75, my, 6.2), .2, .35, T) for e in (-1, 1)]
            [(hop(x - .5, x + .5, my + 1.0, my + 1.9, 4.6, 6.7, T), [hop(x - .56, x + .56, my + .94, my + 1.96, z, z + .1, T) for z in (5.9, 6.3, 6.7)]) for x in (-43.5, -26.8)]
    khoi([(31, 1.5, 3.1), (39, 1.5, 2.8), (39, 10, 3.2), (31, 10, 3.5)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'dl_bat'); [tru(x, y, .05, 0, 2.85, 'dl_dd', 8) for x in (31.2, 38.8) for y in (1.7, 9.8)]
def _thong(hat):
    """Thông ba lá: thân cao trụi, tán thưa thành cụm trên cao."""
    R = random.Random(hat); H = 15.0; X = [(R.uniform(-.25, .25) * i / 6, R.uniform(-.25, .25) * i / 6, H * i / 6) for i in range(7)]; day_(X, [.27 - .035 * i for i in range(7)], 'dl_vo', 9); V, F = [], []
    for i in range(30):
        z = R.uniform(.48, 1.0) * H; a = R.uniform(0, 6.3); L = (1.15 - .75 * (z / H - .48) / .52) * R.uniform(1.8, 3.4); p = (.0, .0, z - .5); q = (L * C_(a), L * S_(a), z + R.uniform(.0, .8)); day_([p, ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, z + .05), q], [.075, .05, .025], 'dl_vo', 5)
        for j in range(5):
            t = R.uniform(.45, 1.05); c = (q[0] * t + R.uniform(-.35, .35), q[1] * t + R.uniform(-.35, .35), z - .4 + (q[2] - z + .4) * t + R.uniform(-.1, .35))
            for _ in range(46): u = Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(.55, .8))).normalized(); l = R.uniform(.30, .62); v = u.cross(Vector((R.random(), R.random(), R.random()))).normalized() * .018; o = Vector(c); k = len(V); V += [tuple(o - v), tuple(o + v), tuple(o + u * l + v * .3), tuple(o + u * l - v * .3)]; F.append((k, k + 1, k + 2, k + 3))
    khoi(V, F, 'dl_tl')
def thong(x, y, s=1.0, i=0): dat_(_mau_(f'dl_thong{i % 3}', lambda: _thong(40 + i % 3)), x, y, 0, s)
def dau_may(x, y, goc):
    """Đầu máy hơi nước cũ và toa gỗ nằm trong sân ga."""
    m = 'dl_dd'
    with khung(x, y, goc):
        hop(-4.2, 4.2, -1.1, 1.1, .85, 1.15, m); ong([(-1.2, 0, 2.05), (4.1, 0, 2.05)], .78, .78, m, 20); ong([(4.1, 0, 2.05), (4.5, 0, 2.05)], .82, .70, m, 20); tien(3.5, 0, [(.22, 2.7), (.20, 3.5), (.34, 3.75), (.30, 3.8)], m, 14); [bau(q, 0, 2.85, .34, .34, .38, m, 12, 8) for q in (.4, 1.9)]; hop(-3.9, -1.2, -1.25, 1.25, 1.1, 3.3, m); hop(-4.2, -1.0, -1.45, 1.45, 3.3, 3.45, m); [hop(-3.3, -2.0, e * 1.26 - .02, e * 1.26 + .02, 2.2, 3.0, 'toi_') for e in (-1, 1)]; bau(4.55, 0, 2.6, .16, .20, .20, 'den', 10, 7); hop(4.2, 4.4, -1.2, 1.2, .7, 1.1, 'dl_do')
        for e in (-1, 1): [vanh_dung(q, .62, .02, .56, e * .98 - .07, e * .98 + .07, m, n=20) for q in (-2.4, -1.0, .4)]; [vanh_dung(q, .42, .02, .36, e * .98 - .07, e * .98 + .07, m, n=16) for q in (2.2, 3.4)]; hop(-2.4, 3.2, e * 1.10 - .04, e * 1.10 + .04, .55, .68, 'chi')
        for d in (-13.4,): hop(d - 6.4 + 6, d + 6.4, -1.35, 1.35, .9, 3.2, 'hn_go' if 'hn_go' in M else 'go'); hop(d - .6, d + 6.6, -1.5, 1.5, 3.2, 3.4, 'chi'); [hop(d + q, d + q + .7, e * 1.36 - .02, e * 1.36 + .02, 1.9, 2.8, 'dl_k_sang') for q in (.4, 1.6, 2.8, 4.0, 5.2) for e in (-1, 1)]
def san_da_lat():
    """Sân đá viên trước ga, bồn thế, vườn cẩm tú cầu, thông; phía sau là sân ga mái dài, đường ray, đầu máy hơi nước, đồi thông."""
    lt(cn(-52, 48, -31, 1), -.2, .02, 'dl_da'); P = [(-52, -5.5), (-13, -5.0), (-12, -1), (12, -1), (13, -5.0), (48, -5.5), (48, 3), (-52, 3)]; lt(P, -.15, .09, 'dl_lat'); lt(cn(-52, 48, 3, 24), -.2, .02, 'dl_lat')
    for x, y, r in ((-31, -8.8, 1.9), (24.5, -9.5, 1.6)): hop(x - r, x + r, y - 1.1, y + 1.1, 0, .72, 'dl_dd'); hop(x - r + .1, x + r - .1, y - 1.0, y + 1.0, .6, .74, 'dat'); ong([(x, y, .7), (x + .3, y, 1.4), (x - .2, y, 2.1)], .16, .07, 'go', 7); [bui_thap(x + a, y + b, c, h) for a, b, c, h in ((.8, 0, .95, 1.2), (-.9, .1, .9, 1.4), (.1, .1, 1.0, 1.95), (.5, -.3, .7, 1.7), (-1.3, 0, .6, 1.1))]
    for s in (-1, 1): lt(cn(*sorted((s * 17, s * 46)), -27, -15.5), 0, .16, 'co'); dai(cn(*sorted((s * 17, s * 46)), -27, -15.5), .2, 0, .26, 'dl_trang', kin=True); [khom_hoa(s * 18 + s * (i % 14) * 1.0, -16.6 - (i // 14) * 1.0, ('hong', 'vang', 'hong')[i // 14], 1.15, .16) for i in range(42)]; [bui_xen(s * x, -26.2, 1.1) for x in range(18, 46, 2)]
    [bui_xen(x, .8, .8) for x in range(-45, -28, 1)]; [khom_hoa(x + .5, .3, 'hong', .8, .1) for x in range(-45, -28, 1)]
    # sân ga phía sau, thẳng góc nhà chính (theo ảnh chụp từ trên)
    x0, x1 = -17.0, -6.0; hop(x0 + 1, x1 - 1, 18, 92, 0, .75, 'dl_san'); [tru(x, y, .16, .7, 4.6, 'dl_do', 10) for x in (x0 + 3, x1 - 3) for y in range(20, 92, 8)]; hop(x0, x1, 17, 93, 4.6, 4.85, 'dl_san'); [hop(x0, x1, y - .22, y + .22, 4.8, 5.1, T_) for T_ in ('dl_trang',) for y in range(17, 94, 8)]; [hop(x, x + .5, 17, 93, 4.86, 5.0, 'dl_trang') for x in (x0, -11.7, x1 - .5)]
    for xr in (-20.5, -3.0, 1.6): [hop(xr + e * .5 - .04, xr + e * .5 + .04, 16, 190, .10, .24, 'chi') for e in (-1, 1)]; [hop(xr - 1.0, xr + 1.0, y - .11, y + .11, .02, .12, 'go') for y in range(16, 190, 1)]
    dau_may(-20.5, 40, 90); hop(-62, -34, 26, 44, 0, 4.0, 'dl_vang'); mai_hoi(-62, -34, 26, 44, 4.0, 5.5, 'dl_ngoi', 1.0)
    for i in range(14): lt(cn(6 + (i % 7) * 5.2, 10.4 + (i % 7) * 5.2, 26 + (i // 7) * 14, 38 + (i // 7) * 14), 0, .14, 'dat'); [khom_hoa(7 + (i % 7) * 5.2 + j % 4, 27 + (i // 7) * 14 + (j // 4) * 1.5, ('hong', 'vang')[(i + j // 4) % 2], .9, .12) for j in range(28)]
    R = random.Random(31)
    for i in range(130):
        x, y = R.uniform(-150, 150), R.uniform(52, 230)
        if -26 < x < 10 or -64 < x < -32 and y < 50: continue
        thong(x, y, R.uniform(.8, 1.35), i)
    for i, (x, y, s) in enumerate(((-52, 14, 1.15), (-57, 4, 1.0), (-49, 24, 1.2), (43, 18, 1.1), (47, 9, 1.2), (52, -4, 1.05), (38, 26, 1.0), (-60, -12, 1.2), (55, -20, 1.1))): thong(x, y, s, i)
    for i in range(46): x, y = (R.uniform(36, 105), R.uniform(8, 70)) if i % 3 else (R.uniform(-95, -66), R.uniform(-6, 60)); thong(x, y, R.uniform(1.0, 1.55), i)
    la_rung(-14, 14, -24, -9, 60, .024, 13)
def nguoi_da_lat():
    """Sớm Đà Lạt: đôi bạn trẻ đợi tàu trước mái đón, cô gái ngồi ghế trắng trong hiên, người thợ quét lá, xe dựng bên bồn cây."""
    dat_nguoi([('b', -9.6, -12.2, (-3, -2)), ('a', -8.9, -12.5, (-3, -2)), ('c', 1.2, -7.4, (-8, -14)), ('nhom:fk', 10.5, -11.2, 20), ('y', 3.6, -16.0, (0, 0)), ('j', -15.6, -1.2, (-9, -8)), ('t', 17, -7.5, 250)]); bai_xe_(13.8, -4.3, .68, 0, 8, 90, .09, 4); va_li(-10.2, -12.3, 20, 'mu_3'); va_li(-8.3, -12.4, -10, 'mu_2')
    dong_nguoi([(-11, 12, -7.6, -1.4, 11, None), (-24, 24, -3.4, .6, 9, 'doc'), (-14, 18, -20, -9, 9, (0, 1)), (-6, 22, -18, -9, 6, None)], 71, (-19, -30), [(-9.2, -12.3, 2.4), (1.2, -7.4, 1.4), (-6.9, -5.9, 3.4), (6.9, -5.9, 3.4), (-19.3, 2.4, 1), (-15.2, 2.4, 1)]); [va_li(x, y, g, m) for x, y, g, m in ((4.6, -9.6, 30, 'mu_1'), (-4.2, -4.0, 70, 'mu_3'), (12.2, -8.6, 10, 'mu_2'))]
# <<< ga_da_lat

CT_MOI = dict(ubnd=ubnd, cho_ben_thanh=cho_ben_thanh,
    duc_ba=duc_ba,
    dinh_doc_lap=dinh_doc_lap,
    nha_hat=nha_hat,
    ga_da_lat=ga_da_lat,
    nha_hat_ha_noi=nha_hat_ha_noi,
    nha_rong=nha_rong)
SAN_MOI = dict(ubnd=san_ubnd, cho_ben_thanh=san_cho,
    duc_ba=san_duc_ba,
    dinh_doc_lap=san_dinh,
    nha_hat=san_nha_hat,
    ga_da_lat=san_da_lat,
    nha_hat_ha_noi=san_nhhn,
    nha_rong=san_nha_rong)
MAY_MOI = dict(ubnd=((-6.5, -43, 1.7), (6.8, 0, 17.2), 23, (4, 3), -140, ('nha_hat',)),
    cho_ben_thanh=((-15.5, -26.5, 1.7), (.6, 0, 11.0), 24, (4, 3), -138, ()),
    duc_ba=((-8.2, -65, 1.7), (1.4, 0, 28.0), 31, (4, 5), -150, ('buu_dien',)),
    dinh_doc_lap=((-17, -72, 1.7), (3, 0, 11.8), 25, (16, 9), -140, ()),
    nha_hat=((-9.5, -31, 1.75), (.5, 0, 11.0), 27, (4, 3), -150, ()),
    ga_da_lat=((-15.5, -25, 1.75), (.8, 0, 6.9), 25, (16, 9), -140, ()),
    nha_hat_ha_noi=((16.5, -36, 1.75), (-1.2, 0, 10.6), 27, (4, 3), -60, ()),
    nha_rong=((10, -70, 1.9), (-.6, 0, 6.4), 36, (16, 11), -148, ()))
BAO_MOI = dict(ubnd=(100, 44), cho_ben_thanh=(52, 140),
    duc_ba=(18, 92),
    dinh_doc_lap=(44, 77),
    nha_hat=(17, 66),
    ga_da_lat=(47, 20),
    nha_hat_ha_noi=(24, 82),
    nha_rong=(18, 28))
RONG_MOI = dict(cho_ben_thanh=75,
    duc_ba=26,
    dinh_doc_lap=62,
    nha_hat=30,
    ga_da_lat=60,
    nha_hat_ha_noi=34,
    nha_rong=62)
TROI_MOI = dict(ubnd=('trua', -140), cho_ben_thanh=('trua', -138),
    duc_ba=('trua', -150),
    dinh_doc_lap=('trua', -140),
    nha_hat=('chang_vang', -150),
    ga_da_lat=('trua', -140),
    nha_hat_ha_noi=('mua', -60),
    nha_rong=('hoang_hon', -148))
NGUOI_MOI = dict(ubnd=nguoi_ubnd, cho_ben_thanh=nguoi_cho,
    duc_ba=nguoi_duc_ba,
    dinh_doc_lap=nguoi_dinh,
    nha_hat=nguoi_nha_hat,
    ga_da_lat=nguoi_da_lat,
    nha_hat_ha_noi=nguoi_nhhn,
    nha_rong=nguoi_nha_rong)
TU_BO = {'nha_rong'}          # tự dựng bờ sông, bỏ nền và bờ tự sinh
