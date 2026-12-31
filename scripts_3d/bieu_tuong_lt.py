# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Nhà ga T1 cảng hàng không quốc tế Long Thành, dựng lại theo hiện trạng tháng 10 đến 12/2026.
Mép mái, cánh ra tàu, nhà để xe, đài không lưu đo trên ảnh chụp từ trên cao đã khớp với mặt bằng OpenStreetMap (sai số 5-10%).
Đỉnh mái 45,55 m và đài 123 m là số công bố; cao độ từng mép, bề dày mái, cao độ cầu cạn là ước lượng. Cây xanh, sân vườn trước ga là giả định cảnh hoàn thiện."""
import bpy, random
from hoa_van import *
import nen3d as K_
from xe_may import xe
def vat_lieu_lt():
    M.update(rung_cs=nhieu('rung_cs', (.012, .030, .014), (.030, .055, .024), .03, 1), vien_lt=vl('vien_lt', (.52, .54, .54), .4, .4), co_sb=nhieu('co_sb', (.050, .085, .022), (.085, .115, .040), .02, 1), dat_do=nhieu('dat_do', (.20, .075, .035), (.27, .115, .055), .015, 1), mai_lt=nhieu('mai_lt', (.185, .195, .200), (.215, .224, .226), .05, .55), mai_lt2=vl('mai_lt2', (.13, .15, .155), .5), tran_lt=vl('tran_lt', (.52, .51, .49), .34, .45), kinh_lt=K_.kinh('kinh_lt', (.62, .81, .80), .07), san_lt=nhieu('san_lt', (.44, .42, .40), (.56, .54, .51), 1.2, .10), den_lt=K_.phat('den_lt', (1, .74, .46), 14), den_xe=K_.phat('den_xe', (1, .90, .74), 4), bien_lt=vl('bien_lt', (.012, .013, .015), .3), chu_vang=K_.phat('chu_vang', (1, .62, .03), 1.5), da_via=nhieu('da_via', (.33, .32, .31), (.43, .42, .40), 2.5, .75), thep_lt=vl('thep_lt', (.62, .63, .64), .30, .85), kinh_giot=vl('kinh_giot', (.018, .030, .042), .12), lam_lt=vl('lam_lt', (.36, .42, .44), .4, .5), san_kem=nhieu('san_kem', (.36, .285, .185), (.44, .355, .245), .012, .9), bt_ga=nhieu('bt_ga', (.50, .49, .47), (.58, .57, .55), .3, .8))
    for k in ('mai_lt', 'mai_lt2', 'san_kem', 'kinh_giot', 'rung_cs', 'co_sb', 'dat_do'): M[k]['be_mat'] = 'khong'
    M['kinh_lt']['be_mat'] = 'kinh'; M['tran_lt']['be_mat'] = M['mai_lt']['be_mat'] = 'khong'; _tam(M['tran_lt'], 3.0, 1.5, .06, .16); _tam(M['mai_lt'], 18.0, 9.0, .06, .08, gan_=.6)
    for k in ('san_lt', 'da_via'): _tam(M[k], .9, .9, .10, .10); M[k]['be_mat'] = 'khong'
def _tam(m, a, b_, dm, dn, gan_=0):
    """Tấm ghép: mạch mảnh, mỗi tấm lệch nhẹ màu và độ bóng như ngoài thực tế; gan_: gân sóng dọc mái; vệt bụi kéo theo dốc."""
    from be_mat import Lop
    s = Lop(m); q = s.n('SeparateXYZ'); s.K(s.P, q.inputs[0]); x, y = q.outputs[0], q.outputs[1]; g = s.goc_nham(); v = s.n('TexWhiteNoise'); c = s.n('CombineXYZ'); s.K(s.t('FLOOR', s.t('DIVIDE', x, a)), c.inputs[0]); s.K(s.t('FLOOR', s.t('DIVIDE', y, b_)), c.inputs[1]); s.K(c.outputs[0], v.inputs[0]); w = v.outputs[0]
    mep = s.t('MINIMUM', s.t('PINGPONG', x, a / 2), s.t('PINGPONG', y, b_ / 2)); mach = s.mr(mep, .006 if a < 9 else .02, .016 if a < 9 else .05); s.dam(s.mr(w, 0, 1, 1 - dm, 1 + dm * .6, False)); s.dam(s.mr(mach, 0, 1, .80 if gan_ else .52, 1)); s.dam(s.mr(s.nh(.05 if gan_ else .4, 8, nham=.62), .3, .7, .88, 1.05)); s.loi(mach, .006, .8); s.loi(s.nh(.22, 2), .02, .25)
    s.nham(s.t('ADD', s.mr(w, 0, 1, max(.05, g - dn / 2), g + dn / 2, False), s.mr(s.nh(.6, 7), .35, .7, 0, .10)))
    if gan_: s.dam(s.mr(s.nh(1, 6, s.vc((.9, .035, .035))), .35, .72, 1.03, .84)); s.loi(s.mr(s.t('PINGPONG', x, gan_ / 2), 0, .05, 1, 0), .05, s.gan(60, 260))
E1 = [(-80, -10), (-94, 14), (-100, 48), (-95, 84), (-76, 118), (-50, 147), (-30, 180), (-22, 230)]
E2 = [(-156, -14), (-167, 6), (-171, 36), (-164, 72), (-146, 101), (-108, 132), (-62, 156), (-30, 188)]
E3 = [(-222, -31), (-233, -10), (-241, 22), (-242, 55), (-232, 92), (-200, 122), (-134, 140), (-58, 166)]
def _nt(P, t):
    """Nội suy Catmull-Rom trên danh sách điểm, t từ 0 đến 1."""
    n = len(P) - 1; u = min(t * n, n - 1e-9); i = int(u); f = u - i; a, b_, c_, d = (P[max(0, min(n, i + j))] for j in (-1, 0, 1, 2)); return tuple(.5 * (2 * b_[k] + (c_[k] - a[k]) * f + (2 * a[k] - 5 * b_[k] + 4 * c_[k] - d[k]) * f * f + (3 * b_[k] - a[k] - 3 * c_[k] + d[k]) * f ** 3) for k in range(len(b_)))
def _tuyen(T, x):
    for (a, b_), (c_, d) in zip(T, T[1:]):
        if x <= c_: f = max(0, (x - a) / (c_ - a)); f = f * f * (3 - 2 * f); return b_ + (d - b_) * f
    return T[-1][1]
cao_ = lambda y: _tuyen([(-12, 33.5), (92, 45.4), (138, 41.0), (188, 29.5), (240, 19.5)], y)
def _canh(k, n=34, m=14):
    """Lưới một cánh mái bên trái: hàng i chạy từ mép trước ra cổ, cột j từ trong ra ngoài."""
    R = []
    for i in range(n + 1):
        t = i / n; ngoai = _nt((E1, E2, E3)[k], t); H = []
        if k == 0: trong = (0, -9 if t == 0 else ngoai[1] + (1 - t) ** 6)
        else:
            q = _nt((E1, E2)[k - 1], min(1, .10 + .90 * t)); trong = (q[0] + 5, q[1] + (2 if t == 0 else 0))
            if t == 0: trong = ((-90, 10), (-163, -2))[k - 1]
        for j in range(m + 1):
            u = j / m; x, y = trong[0] + (ngoai[0] - trong[0]) * u, trong[1] + (ngoai[1] - trong[1]) * u; w = max(0, 1 - t * 5)
            if k == 0: ax = abs(x); y += w * 15 * (ax / 17 if ax < 17 else max(0, 1 - (ax - 17) / 61))                 # khe lõm hai bên mũi giọt nước
            tut = 1 - max(0, min(1, (y - 120) / 70)) * .55; H.append((x, y, cao_(y) - 7.4 * k * tut + (2.0 * S_(PI * u) if k else 0) - (3.4 if k == 0 else 3.0) * u * u * tut))
        R.append(H)
    return R
def _luoi(R, s, m, z=0, nguoc=False):
    n, q = len(R) - 1, len(R[0]); V = [(s * x, y, h + z) for H in R for x, y, h in H]; F = [(i * q + j, i * q + j + 1, (i + 1) * q + j + 1, (i + 1) * q + j) for i in range(n) for j in range(q - 1)]; dao = (s > 0) != nguoc; khoi(V, F if dao else [f[::-1] for f in F], m)
def _quet_w(P, W, TD, m, dau=True):
    """Quét tiết diện TD = [(tỷ lệ ngang, z)] theo tim P, nửa bề rộng W từng điểm."""
    P = [Vector(p) for p in P]; k = len(TD); V = []
    for i, p in enumerate(P):
        d = (P[min(i + 1, len(P) - 1)] - P[max(0, i - 1)]).normalized(); r = Vector((d.y, -d.x)); V += [(p.x + r.x * a * W[i], p.y + r.y * a * W[i], z) for a, z in TD]
    khoi(V, [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j)[::-1] for i in range(len(P) - 1) for j in range(k)] + ([tuple(range(k)), tuple((len(P) - 1) * k + j for j in range(k))[::-1]] if dau else []), m)
def nhanh_ra_tau(P, W, CUA, tau, s_cua=(-1, 1)):
    """Cánh ra tàu: chân bê tông, hai tầng kính, lam ngang, mái cong mép trắng dày, khe lấy sáng đuôi cá, cầu ống lồng."""
    from san_bay_song import may_bay
    n = 48; Q = [_nt(P, i / n) for i in range(n + 1)]; w = [_nt([(a,) for a in W], i / n)[0] for i in range(n + 1)]; V2 = [Vector(q) for q in Q]
    for m, a0, a1, z0, z1 in (('bt_ga', -.93, .93, 0, 4.6), ('kinh_lt', -.90, .90, 4.6, 12.6), ('bt_ga', -.96, .96, 8.4, 9.2), ('lam_lt', -.93, .93, 12.6, 14.4)): _quet_w(Q, w, [(a0, z0), (a1, z0), (a1, z1), (a0, z1)], m)
    _quet_w(Q, w, [(-1.10, 14.2), (1.10, 14.2), (1.10, 15.6), (.55, 18.0), (0, 18.9), (-.55, 18.0), (-1.10, 15.6)], 'mai_lt'); _quet_w(Q[-3:], w[-3:], [(-1.13, 13.6), (1.13, 13.6), (1.13, 15.9), (.55, 18.3), (0, 19.2), (-.55, 18.3), (-1.13, 15.9)], 'trang_cau')
    [_quet_w(Q[1:-1], w[1:-1], [(e - .012, z), (e + .012, z), (e + .012, z + .08), (e - .012, z + .08)], 'den_lt') for z in (8.25, 12.3) for e in (-.55, 0, .55)]; _quet_w(Q[1:-1], w[1:-1], [(-.42, 9.2), (.42, 9.2), (.42, 11.6), (-.42, 11.6)], 'go_sang')
    ks = [.05 + .02 * i / n if i < n * .55 else .06 + .42 * ((i - n * .55) / (n * .45)) ** 1.6 for i in range(n + 1)]; a = int(n * .12); e = n - 5; _quet_w(Q[a:e], [w[i] * ks[i] for i in range(a, e)], [(-1, 18.0), (1, 18.0), (1, 19.05), (0, 19.45), (-1, 19.05)], 'kinh_giot')
    for i in range(0, n, 1):                       # đố kính mảnh
        for t in (0, .5):
            p = V2[i].lerp(V2[i + 1], t); d = (V2[i + 1] - V2[i]).normalized(); r = Vector((d.y, -d.x)); ww = w[i] + (w[i + 1] - w[i]) * t; [thanh((p.x + r.x * g * ww * .905, p.y + r.y * g * ww * .905, 4.6), (p.x + r.x * g * ww * .905, p.y + r.y * g * ww * .905, 12.6), .12, .12, 'mai_lt2') for g in (-1, 1)]
    R = random.Random(len(P) + int(P[-1][0]))
    for j, t in enumerate(CUA):
        i = min(n - 1, int(t * n)); d = (V2[i + 1] - V2[i]).normalized()
        for g in s_cua:
            r = Vector((d.y, -d.x)) * g; p = V2[i]; q0, q1, q2 = p + r * (w[i] * .9), p + r * (w[i] + 13) + d * 2, p + r * (w[i] + 26) - d * 5; A = [_nt([(*q0, 11.4), (*q1, 10.6), (*q2, 7.6)], u / 8) for u in range(9)]
            quet([Vector(a_) for a_ in A], [(-2.6, -5.2), (2.6, -5.2), (2.6, 0), (-2.6, 0)], 'kinh_lt'); quet([Vector(a_) for a_ in A], [(-3.4, 0), (3.4, 0), (3.2, .8), (0, 1.3), (-3.2, .8)], 'mai_lt'); quet([Vector(a_) for a_ in A], [(-2.8, -5.9), (2.8, -5.9), (2.8, -5.2), (-2.8, -5.2)], 'trang_cau'); [tien(*(p + r * (w[i] + v)), [(.55, 0), (.55, 4.4 if v > 20 else 5.4)], 'bt_ga', 10) for v in (10, 24)]
            for e_ in (-1, 1): z = p + r * (w[i] + 24) - d * 5; u = z + d * (13 * e_) + r * 9; ong([(z.x, z.y, 4.9), (u.x, u.y, 4.4)], 1.45, 1.35, 'trang_cau', 8); tien(u.x, u.y, [(2.1, 2.6), (2.1, 6.0)], 'trang_cau', 14); tru(u.x, u.y, .45, .02, 2.7, 'mai_lt2', 8)
            if (j * 3 + (g > 0)) % 9 != 8 and tau: c = p + r * (w[i] + 47) + d * 15; may_bay(c.x, c.y, math.degrees(math.atan2(-r.y, -r.x)), ('xanh_mb', 'thep_t', 'do_mb')[(j + (g > 0)) % 3], 1.15, phuc_vu=True)
def dai_khong_luu(x, y):
    """Đài không lưu 123 m: thân thon xám trắng có sọc đen, đầu đài loe sọc ngang đen trắng, quả cầu ra-đa trên đỉnh."""
    T, D = 'trang_cau', 'mai_lt2'; tien(x, y, [(6.6, 0), (6.1, 30), (5.8, 62), (6.0, 80), (6.7, 88)], T, 40); a = math.radians(-112); quet([Vector((x + r * C_(a), y + r * S_(a), z)) for r, z in ((6.55, 2), (6.15, 30), (5.85, 62), (6.05, 80), (6.7, 87))], [(-.9, -.1), (.9, -.1), (.9, .1), (-.9, .1)], D) if False else [thanh((x + r * C_(a), y + r * S_(a), z), (x + q * C_(a), y + q * S_(a), h), 1.7, .5, D) for (r, z), (q, h) in zip(((6.5, 2), (6.05, 30), (5.75, 62), (5.95, 80)), ((6.05, 30), (5.75, 62), (5.95, 80), (6.7, 88)))]
    Z = [(6.7, 88), (8.6, 91), (10.2, 94), (11.0, 97), (11.2, 100), (11.0, 103), (10.6, 106), (10.0, 108)]
    for i, ((r, z), (q, h)) in enumerate(zip(Z, Z[1:])): tien(x, y, [(r, z), (q, h - 1.3)], T, 40); tien(x, y, [(q * .97, h - 1.3), (q * .97, h)], D, 40)
    tien(x, y, [(10.4, 108), (10.4, 108.8), (7.4, 109.0)], T, 40); tien(x, y, [(7.2, 109), (8.3, 113.4)], 'kinh_giot', 32); tien(x, y, [(9.0, 113.4), (9.0, 114.2), (4.6, 114.8)], T, 40); bau(x, y, 118.4, 4.6, 4.6, 4.6, 'trang_mb', 32, 18); ong([(x, y, 122.6), (x, y, 123)], .1, .05, T, 6)
    hop(x - 46, x + 40, y - 34, y - 12, 0, 9, D); hop(x - 48, x + 42, y - 36, y - 10, 9, 9.8, 'mai_lt'); hop(x + 18, x + 52, y + 8, y + 26, 0, 6, D); hop(x - 40, x - 14, y + 12, y + 26, 0, 6, T); vanh((x - 10, y - 66), 14, 26, 0, .12, 'san_kem'); lt(tron((x, y), 78, 40), -.2, .03, 'co')
def nha_de_xe(co_xe=True):
    """Tổ hợp nhà để xe trước ga: năm khối bo tròn và hai đầu hồi trăng khuyết, năm dải lan can trắng, mái có cây và ô đỗ."""
    ny = lambda x: 49 * max(.02, 1 - (abs(x) / 274) ** 3.2) ** .5; R = random.Random(9); from xe_may import xe, XE_CON; from cay_viet import cay
    for x0, x1, so in ((-272, -214, 5), (-208, -122, 5), (-116, -40, 5), (-32, 32, 3), (40, 116, 5), (122, 208, 5), (214, 272, 5)):
        n = 26; X = [x0 + (x1 - x0) * i / n for i in range(n + 1)]; bo = lambda x: 1 if abs(x0) > 210 and so == 5 and x0 < 0 or x0 > 210 else 1 - .16 * (abs(2 * (x - x0) / (x1 - x0) - 1)) ** 4; yt = lambda x: -116 - ny(x) * bo(x); ys = lambda x: -116 + ny(x) * bo(x); co_ = lambda e: [(x, yt(x) + e) for x in X] + [(x, ys(x) - e) for x in X[::-1]]
        lt(co_(3.2), 0, so * 4.0 - .4, 'dem_mb')
        for j in range(so): lt(co_(0), j * 4.0 + (3.2 if j else 3.4), j * 4.0 + 4.0, 'bt_ga'); P = co_(0); [thanh((*a, j * 4.0 + 4.55), (*b_, j * 4.0 + 4.55), .22, 1.15, 'trang_cau') for a, b_ in zip(P, P[1:] + P[:1])]; [hop(x - .35, x + .35, yt(x) + 1.0, yt(x) + 1.7, j * 4.0, j * 4.0 + 3.3, 'trang_cau') for x in X[1:-1:2]]
        z = so * 4.0
        if so == 5 and abs(x0 + x1) / 2 < 200:
            for e in (-.20, .20): u = (x0 + x1) / 2 + e * (x1 - x0); hop(u - 3.2, u + 3.2, -146, -86, z - .5, z + .06, 'dem_mb'); [hop(u + a_ - .15, u + a_ + .15, -146.2, -85.8, z, z + 1.1, 'trang_cau') for a_ in (-3.4, 3.4)]          # khe thông tầng
            lt(co_(1.2), z, z + .04, 'nhua_tp'); [hop(x - .06, x + .06, y - 2.5, y + 2.5, z + .04, z + .06, 'trang') for y in (-130, -119, -108) for x in [x0 + 12 + 2.6 * q_ for q_ in range(int((x1 - x0 - 24) / 2.6))] if min(abs(x - (x0 + x1) / 2 - e * (x1 - x0)) for e in (-.2, .2)) > 5]
            if co_xe:
                for x in X[3:-3]:
                    for y in (yt(x) + 9, ys(x) - 9, -130, -119, -108): R.random() < .86 and (abs(y + 119) > 12 or min(abs(x - (x0 + x1) / 2 - e * (x1 - x0)) for e in (-.2, .2)) > 5) and K_.KH.append(K_.KH[-1] @ Matrix.Translation((0, 0, z))) is None and (xe(*(lambda q: (q[0], x, y, R.choice((90, 270)), .04, q[1]))(R.choice(XE_CON))), K_.KH.pop())
        elif so == 3: lt([(x, -116 - ny(x) * .8) for x in X[2:-2]] + [(x, -116 + ny(x) * .8) for x in X[2:-2][::-1]], z, z + .35, 'co'); [cay('dua', x, -116 + e, .8, z + .2, 30 * i) for i, x in enumerate((-20, -7, 7, 20)) for e in (-24, 24)]
def ga_long_thanh():
    """Nhà ga T1 Long Thành: ba cặp cánh mái xếp lớp mũi nhọn, giọt nước lấy sáng ở giữa, ba nhánh ra tàu, cầu cạn, nhà để xe, đài không lưu."""
    vat_lieu_lt(); from san_bay_song import may_bay, vat_lieu_san_bay; vat_lieu_san_bay(); from cay_viet import cay; DAY = []; nguoc = [0]
    def xe_do(x, y, R): from xe_may import xe, XE_CON; k, m = R.choice(XE_CON + [('con', 'trang')] * 3); xe(k, x, y, 90 if nguoc[0] else 270, .24, m)
    for k in range(3):
        R = _canh(k); n, q = len(R) - 1, len(R[0]); day = lambda i, j: .55 + 2.3 * min(1, i / 5) * min(1, (q - 1 - j) / 3 + .12)
        U = [[(x, y, z - day(i, j)) for j, (x, y, z) in enumerate(H)] for i, H in enumerate(R)]; DAY += [p for H in U for p in H]
        for s in (-1, 1):
            _luoi(R, s, 'mai_lt'); _luoi(U, s, 'tran_lt', nguoc=True); B = [(0, j) for j in range(q)] + [(i, q - 1) for i in range(1, n + 1)]; V = [(s * R[i][j][0], *R[i][j][1:]) for i, j in B] + [(s * U[i][j][0], *U[i][j][1:]) for i, j in B]; e = len(B); khoi(V, [((i, i + 1, e + i + 1, e + i) if s < 0 else (i + 1, i, e + i, e + i + 1))[::-1] for i in range(e - 1)], 'mai_lt2')
            ong([(s * x, y, z + .05) for x, y, z in [R[i][j] for i, j in B]], .42, .42, 'vien_lt', 6); [ong([(s * a, b_, c_ + .02) for a, b_, c_ in H], .07, .07, 'mai_lt', 4) for H in R[4:-2:5]]
            if k < 2: W = [(U[i][q - 2][0], U[i][q - 2][1], U[i][q - 2][2]) for i in range(9, n - 4)]; khoi([(s * a, b_, c_) for a, b_, c_ in W] + [(s * a, b_, c_ - 7.2) for a, b_, c_ in W], [((i, i + 1, len(W) + i + 1, len(W) + i) if s > 0 else (i + 1, i, len(W) + i, len(W) + i + 1)) for i in range(len(W) - 1)], 'kinh_giot')
    # giọt nước: phần trước là tấm kim loại sáng, phần sau là lưới kính tam giác
    xe1 = lambda y: max(24, max(abs(x) for x, yy in [_nt(E1, i / 60) for i in range(61)] if abs(yy - y) < 6) if y > -6 else 72); hg = lambda x, y: cao_(y) - 3.4 * min(1, abs(x) / xe1(y)) ** 2
    def giot(y0, y1, n, m, z):
        w = lambda y: 34 * max(0, _nt([(q,) for q in (0, .24, .56, .82, .97, 1, .92, .74, .47, .20, 0)], (y + 9) / 189)[0]) + .05; r = 18;          # thon nhọn hai đầu, đo trên ảnh flycam nhìn thẳng xuống
        V = []
        for i in range(n + 1): y = y0 + (y1 - y0) * i / n; V += [(w(y) * (j / r * 2 - 1), y, hg(w(y) * (j / r * 2 - 1), y) + z + 1.0 * (1 - (j / r * 2 - 1) ** 2)) for j in range(r + 1)]
        khoi(V, [(i * (r + 1) + j, i * (r + 1) + j + 1, (i + 1) * (r + 1) + j + 1, (i + 1) * (r + 1) + j) for i in range(n) for j in range(r)], m); return V, r
    V, r = giot(-9, 57, 14, 'mai_lt', .20); [ong([V[i * (r + 1) + j] for i in range(15)], .12, .12, 'lam_lt', 4) for j in (0, r)]; V, r = giot(56, 180, 40, 'kinh_giot', .34); k = r + 1
    for i in range(40):
        for j in range(r): a, b_, c_, d = V[i * k + j], V[i * k + j + 1], V[(i + 1) * k + j + 1], V[(i + 1) * k + j]; [thanh(p, q, .11, .11, 'lam_lt') for p, q in ((a, b_), ((a, c_) if (i + j) % 2 else (b_, d)), (a, d)) if math.dist(p, q) > .3]
    for i in range(26): x = -30 + 60 * (i + .5) / 26; khoi([(p, q, hg(p, q) + 1.32) for p, q in ((x - 1.12, 57.5), (x, 52.5), (x + 1.12, 57.5))], [(0, 1, 2)], 'kinh_giot')          # răng cánh sen nhỏ mịn
    # tường kính: mặt trước dưới mái đón, mặt sân đỗ có lam ngang và chữ
    def duoi(x, y): L = sorted(((p[0] + abs(x)) ** 2 + (p[1] - y) ** 2, p[2]) for p in DAY)[:5]; return min(p[1] for p in L)
    TRC = [(-218, 24), (-206, 9), (-180, 7), (-110, 10), (0, 10)]; SAU = [(a * .955 if a < -80 else a, b_ + (3 if a < -200 else -5)) for a, b_ in [_nt(E3, t) for t in (.36, .44, .52, .6, .68, .76, .84)]] + [(-68, 152), (-24, 172)]
    for s in (-1, 1):
        for L_, sau in ((TRC, 0), ([TRC[0]] + SAU, 1)):
            for (a, b_), (c_, d) in zip(L_, L_[1:]):
                N = max(1, round(math.dist((a, b_), (c_, d)) / 5))
                for i in range(N):
                    p, q = ((s * (a + (c_ - a) * f), b_ + (d - b_) * f) for f in (i / N, (i + 1) / N)); h = min(duoi(*p), duoi(*q)); o = (1, 0, 3, 2) if (s > 0) != bool(sau) else (0, 1, 2, 3); m4 = lambda z0, z1, m, e=0: khoi([(*p, z0), (*q, z0), (*q, z1), (*p, z1)], [o], m)
                    m4(0, 4.6 if sau else 1.0, 'bt_ga'); m4(4.6 if sau else 1.0, h + .3, 'kinh_lt'); thanh((*p, 1), (*p, h), .11, .38, 'lam_lt'); [thanh((*p, z), (*q, z), .12, .20, 'lam_lt') for z in (4.6, 8.8, 13, 17.5, 22) if z < h]; thanh((*p, 8.6), (*q, 8.6), .5, 1.0, 'bt_ga')
                    if sau: [thanh((*p, 14 + .62 * j), (*q, 14 + .62 * j), .34, .16, 'lam_lt') for j in range(max(0, int((h - 14.4) / .62)))]
    tuong = [(s_ * a, b_) for s_, L_ in ((-1, (TRC[::-1] + SAU)), (1, (SAU[::-1] + TRC[:-1]))) for a, b_ in [(-p[0], p[1]) for p in L_]]; lt([(a * .97, b_ * .97 + 4) for a, b_ in [(-p[0], p[1]) for p in TRC] + [(p[0], p[1]) for p in TRC[::-1][1:]] + SAU + [(-p[0], p[1]) for p in SAU[::-1]]], 7.6, 8.4, 'san_lt'); lt([(-176, 78), (176, 78), (186, 100), (120, 142), (-120, 142), (-186, 100)], 8.4, 17, 'go_sang'); trong_ga(duoi)
    (a, b_), (c_, d) = SAU[4], SAU[6]; g = math.degrees(math.atan2(b_ - d, -c_ + a)); mx, my = -(a + c_) / 2, (b_ + d) / 2; gn = math.degrees(math.atan2(b_ - d, (-a) - (-c_))) + 180
    with khung(mx, my, gn): chu('CẢNG HÀNG KHÔNG QUỐC TẾ LONG THÀNH', 0, -1.2, 18.6, 2.3, 'trang_mb', .12); chu('LONG THANH INTERNATIONAL AIRPORT', 0, -1.2, 16.0, 1.5, 'trang_mb', .10)
    nhanh_ra_tau([(0, 168), (0, 240), (0, 330), (0, 440), (0, 550), (0, 643)], [26, 21, 20.5, 21, 24, 31], (.24, .39, .54, .69, .84), True)
    nhanh_ra_tau([(-222, 72), (-262, 92), (-330, 135), (-420, 200), (-505, 262), (-583, 316)], [27, 22, 20, 20, 22, 28], (.30, .46, .62, .78, .93), True, (-1, 1)); nhanh_ra_tau([(222, 72), (258, 88), (325, 125), (412, 182), (495, 238), (570, 287)], [27, 22, 20, 20, 22, 28], (.30, .46, .62, .78, .93), True, (-1, 1))
    # cầu cạn sát mặt kính, hai đầu quay thành vòng qua trục đường chính
    T = [(0, -8), (146, -13), (243, -27), (339, -62), (420, -100), (490, -146), (548, -205), (572, -275), (540, -340), (480, -366), (400, -338), (310, -300), (205, -272), (120, -264)]; zc = 8.4
    for s in (-1, 1):
        P = [_nt(T, i / 90) for i in range(91)]; Z = [zc if i < 46 else max(.3, zc - 8.1 * ((i - 46) / 40)) if i < 86 else .3 for i in range(91)]; W = [13 if i < 28 else max(7, 13 - .4 * (i - 28)) for i in range(91)]; X = [(s * a, b_) for a, b_ in P]
        def bang(e0, e1, z0, z1, m, i0=0):
            V = []
            for i, p in enumerate(X): a, b_ = Vector(X[max(0, i - 1)]), Vector(X[min(90, i + 1)]); d = (b_ - a).normalized(); r_ = Vector((d.y, -d.x)); V += [(p[0] + r_.x * e(W[i]), p[1] + r_.y * e(W[i]), Z[i] + z) for e, z in ((e0, z0), (e1, z0), (e1, z1), (e0, z1))]
            khoi(V, [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j)[::-1] for i in range(i0, 90) for j in range(4)], m)
        bang(lambda w: -w, lambda w: w, -1.6, 0, 'bt_ga'); bang(lambda w: -w + .9, lambda w: w - .9, -.02, .06, 'nhua_tp'); bang(lambda w: -w, lambda w: -w + .4, 0, 1.0, 'trang_cau', 27 if s > 0 else 0); bang(lambda w: w - .4, lambda w: w, 0, 1.0, 'trang_cau', 0 if s > 0 else 27); [bang(lambda w, f=f: w * f - .08, lambda w, f=f: w * f + .08, .06, .08, 'trang') for f in (-.45, 0, .45)]
        for i in range(2, 80, 3): z = Z[i] - 1.6; z > 1.5 and [tien(X[i][0], X[i][1] + e, [(.85, 0), (.85, z)], 'bt_ga', 12) for e in ((-6, 6) if i < 34 else (0,))]
        R = random.Random(11 + s)
        for i in range(14 if s < 0 else 22, 60, 2):
            nguoc[0] = s < 0
            if R.random() < .75: a = Vector(X[i]); b_ = Vector(X[i + 1]); d = (b_ - a).normalized(); r_ = Vector((d.y, -d.x)); p = a + r_ * R.choice((-.66, -.22, .22, .66)) * W[i]; K_.KH.append(K_.KH[-1] @ Matrix.Translation((p.x, p.y, Z[i] - .2)) @ Matrix.Rotation(math.atan2(d.y, d.x) - PI / 2, 4, 'Z')); xe_do(0, 0, R); K_.KH.pop()
        for x in range(8, 236, 14): y = -13 * (x / 146) ** 2 if x < 146 else -13 - .15 * (x - 146); tien(s * x, y - 17.5, [(.42, zc), (.36, zc + 11.5), (.50, zc + 11.55), (.50, zc + 11.7)], 'lam_lt', 16); tien(s * x, y - 17.5, [(.30, zc + 11.7), (.30, zc + 12.2)], 'den_xe', 12); tien(s * x, y - 17.5, [(.50, zc + 12.2), (.46, zc + 12.35)], 'lam_lt', 16)          # hàng cột tròn mảnh bên làn xe
    via_he(T, TRC); nha_de_xe()
    # đường trục chạy ngang trước ga, thảm cỏ, cây (giả định cảnh hoàn thiện)
    lt(tron((0, 200), 9000, 90), -2.2, -.9, 'rung_cs'); lt(cn_(-2300, 2300, -900, 1420), -1.2, -.2, 'co_sb'); [lt(cn_(-2300, 2300, y0, y1), -1.2, -.17, 'dat_do') for y0, y1 in ((840, 900), (1050, 1110), (1240, 1420))]; lt(cn_(-900, 900, -360, 62), -1.2, -.15, 'co_sb'); lt([(-640, 60), (-250, 20), (250, 20), (640, 60), (1250, 60), (1250, 760), (-1250, 760), (-1250, 60)], -.3, .02, 'san_kem'); lt([(-560, -60), (560, -60), (560, 40), (-560, 40)], -.3, .03, 'san_kem')
    M.get('khe_bt') or M.__setitem__('khe_bt', vl('khe_bt', (.16, .155, .145), .9)); [hop(x * 7.5 - .03, x * 7.5 + .03, 62, 758, .0215, .024, 'khe_bt') for x in range(-165, 166)]; [hop(-1248, 1248, y * 7.5 - .03, y * 7.5 + .03, .0215, .024, 'khe_bt') for y in range(9, 101)]          # khe co giãn tấm bê tông sân đỗ
    for a, b_, w, h in ((-330, 470, 62, 34), (330, 470, 62, 34), (-560, 600, 80, 30), (560, 600, 80, 30), (-880, 480, 90, 36), (880, 480, 90, 36), (-170, 720, 90, 14), (170, 720, 90, 14)): lt([(a + 1.5 * w * C_(t) * (1 + .25 * S_(t)) if 1 else a, b_ + h * S_(t)) for t in [2 * PI * i / 36 for i in range(36)]], 0, .06, 'co_sb')
    for y in (775, 1180): lt(cn_(-1900, 1900, y - 32, y + 32), -.3, .05, 'nhua_tp'); [hop(-1880 + 70 * i, -1845 + 70 * i, y - .6, y + .6, .05, .07, 'trang') for i in range(54)]
    for x in (-1000, -500, 500, 1000): dai([(x, 700), (x + 120, 1160)], 26, -.2, .05, 'nhua_tp')
    for y in (-205, -262): dai([(-1500, y), (1500, y)], 19, -.2, .05, 'nhua_tp'); [hop(-1490 + 16 * i, -1484 + 16 * i, y + e - .08, y + e + .08, .05, .07, 'trang') for i in range(187) for e in (-3.2, 3.2)]
    R = random.Random(4)
    for _ in range(90): y = R.choice((-205, -262)); nguoc[0] = y < -230; K_.KH.append(K_.KH[-1] @ Matrix.Translation((R.uniform(-700, 700), y + R.choice((-6.4, 0, 6.4)), -.2)) @ Matrix.Rotation(PI / 2, 4, 'Z')); xe_do(0, 0, R); K_.KH.pop()
    tranh = [(s_ * a, b_) for s_ in (-1, 1) for a, b_ in [_nt(T, i / 90) for i in range(91)]]
    def trong_cay(ten, x, y, *a, **k): return None if min(math.dist((x, y), t_) for t_ in tranh) < 19 else cay(ten, x, y, *a, **k)
    for i in range(150): x = -745 + 10 * i; trong_cay('dua', x, -233.5 + R.uniform(-3, 3), R.uniform(.85, 1.05), 0, R.uniform(0, 360), lon=True); i % 2 and trong_cay(('sao_den', 'bang_lang', 'phuong_vi', 'dau_rai')[(i // 2) % 4], x + R.uniform(-4, 4), R.choice((-184, -188, -284, -292)), R.uniform(.55, .8), 0, R.uniform(0, 360), lon=True)
    for y in (-194, -273): [den_duong(x, y, 1 if y > -230 else -1) for x in range(-720, 721, 36)]
    [cot_pha(x, y) for x, y in ((-150, 330), (150, 330), (-150, 520), (150, 520), (-420, 90), (420, 90), (-700, 420), (700, 420))]; dai_khong_luu(883, -120)
    for i in range(6): may_bay(-560 + 190 * i, 775, 180, ('xanh_mb', 'thep_t', 'do_mb')[i % 3], 1.2, den=True)
    may_bay(210, 700, 225, 'mb_vang', 1.2, den=True); may_bay(330, 1180, 180, 'thep_t', 1.25, 74, den=True, nga=13); may_bay(-1250, 1180, 180, 'do_mb', 1.2, den=True)
    from san_bay_song import doan_hanh_ly, _mm, xe_dau; [doan_hanh_ly(x, y, g, n) for x, y, g, n in ((-120, 236, 20, 4), (118, 262, 160, 3), (-250, 190, 200, 4), (262, 176, -20, 4), (-90, 420, 90, 3), (92, 480, -90, 4), (300, 300, 40, 3), (-330, 330, 140, 4))]; [dat(_mm('xe_dau', xe_dau), x, y, 0, g) for x, y, g in ((-104, 330, 90), (150, 250, 200), (-380, 300, 130))]; [xe('buyt', x, y, g, .02, 'trang') for x, y, g in ((-140, 380, 90), (135, 390, -90), (-200, 214, 10))]
def cn_(x0, x1, y0, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

def den_duong(x, y, h=1, z=0, cao=10.5):
    """Cột đèn đường cần cong; đèn thật chỉ bật khi trời tối (bau_troi.bat_den)."""
    tien(x, y, [(.085, z), (.05, z + cao)], 'thep_lt', 10); thanh((x, y, z + cao), (x, y - 2.2 * h, z + cao + .5), .09, .09, 'thep_lt'); hop(x - .16, x + .16, y - 2.9 * h - .35, y - 2.9 * h + .55, z + cao + .46, z + cao + .56, 'thep_lt'); hop(x - .13, x + .13, y - 2.9 * h - .28, y - 2.9 * h + .48, z + cao + .42, z + cao + .46, 'den_trang')
def cot_pha(x, y, cao=32):
    """Cột đèn pha sân đỗ: dàn đèn tròn trên đỉnh như ảnh hiện trạng."""
    tien(x, y, [(.34, 0), (.16, cao)], 'thep_lt', 14); vanh((x, y), 1.0, 1.25, cao - .2, cao, 'thep_lt', n=20)
    for i in range(10): a = 2 * PI * i / 10; hop(x + 1.5 * C_(a) - .28, x + 1.5 * C_(a) + .28, y + 1.5 * S_(a) - .28, y + 1.5 * S_(a) + .28, cao - .5, cao - .05, 'thep_t'); hop(x + 1.5 * C_(a) - .24, x + 1.5 * C_(a) + .24, y + 1.5 * S_(a) - .24, y + 1.5 * S_(a) + .24, cao - .54, cao - .5, 'den_xe')
def trong_ga(duoi):
    """Bên trong sảnh đi nhìn qua kính: cột thép bọc, đảo thủ tục trắng băng hiệu xanh, dải đèn trần."""
    for x in range(-168, 169, 24): [tien(x, y, [(.85, 8.4), (.85, 11), (.62, 11.05), (.62, duoi(x, y) - .1)], 'thep_lt', 20) for y in (24, 52)]
    for x in range(-174, 175, 12):
        for y in (18, 24, 31, 38, 46, 54, 62, 70): z = duoi(x, y) - .25; hop(x - 4.6, x + 4.6, y - .14, y + .14, z, z + .10, 'den_lt')
    for x in range(-156, 157, 24): hop(x - 1.6, x + 1.6, 34, 66, 8.4, 9.5, 'trang_cau'); hop(x - 1.2, x + 1.2, 34, 66, 11.6, 12.9, 'xanh_mb'); hop(x - 1.25, x + 1.25, 33.9, 66.1, 11.5, 11.6, 'den_lt'); [tien(x, y, [(.10, 9.5), (.10, 11.5)], 'thep_lt', 8) for y in (36, 50, 64)]
    for x in range(-108, 109, 9): z = duoi(x, 1); [hop(x - .22, x + .22, y - .22, y + .22, duoi(x, y) - .06, duoi(x, y) - .02, 'den_trang') for y in (-1, 6) if abs(x) > (40 if y < 0 else 24)]
def vali(x, y, z, goc, m, h=.62):
    """Va li vỏ cứng bo tròn, gân dọc, tay kéo, bốn bánh."""
    from nen3d import mau, dat, b; t = f'vali_{m}_{h}'; w = h * .34
    dat(mau(t, [b(m, -w, w, -.13, .13, .06, h, .045)] + [b(m, -w + .05 + q * (2 * w - .1) / 5 - .008, -w + .05 + q * (2 * w - .1) / 5 + .008, -.137, .137, .11, h - .05, .004) for q in range(6)] + [b('thep_lt', e * .10 - .009, e * .10 + .009, .075, .093, h - .02, h + .38, .003) for e in (-1, 1)] + [b('bien_lt', -.12, .12, .066, .10, h + .36, h + .395, .01), b('bien_lt', -.09, .09, -.02, .02, h, h + .025, .008)] + [b('bien_lt', e * (w - .05) - .02, e * (w - .05) + .02, f * .09 - .03, f * .09 + .03, 0, .06, .012) for e in (-1, 1) for f in (-1, 1)]), x, y, z, goc)
def xe_day(x, y, z, goc, hanh_ly=()):
    """Xe đẩy hành lý inox."""
    with khung(x, y, goc):
        for e in (-.27, .27): thanh((e, -.45, z + .14), (e, .45, z + .16), .03, .03, 'thep_lt'); thanh((e, .42, z + .16), (e, .52, z + 1.0), .03, .03, 'thep_lt'); [tru(e, f, .06, z, z + .12, 'bien_lt', 10) for f in (-.38, .38)]
        thanh((-.3, .52, z + 1.0), (.3, .52, z + 1.0), .035, .035, 'bien_lt'); hop(-.27, .27, -.45, .42, z + .14, z + .165, 'thep_lt'); hop(-.27, .27, .44, .46, z + .55, z + .85, 'thep_lt')
    for i, m in enumerate(hanh_ly): vali(x, y, z + .165 + .3 * i * 0 + .0, goc + 90 * i, m) if i == 0 else None
def via_he(T, TRC, z=8.4):
    """Vỉa hè sảnh đi trên cầu cạn: đá granit, bó vỉa, cột mốc inox, cửa ra vào có số, bảng chỉ dẫn nền đen chữ vàng, xe đẩy."""
    for s in (-1, 1):
        P = [_nt(T, i / 90) for i in range(29)]; P = [p for p in P if p[0] < 214]; bo = [(s * a, b_ + 13 - 4.4) for a, b_ in P]; ga = [(s * -a, b_ + .1) for a, b_ in TRC]; v = bo + ga; lt(v if s > 0 else v[::-1], z - .1, z + .17, 'da_via')
        for (a, b_), (c_, d) in zip(bo, bo[1:]): thanh((a, b_ - .10, z + .09), (c_, d - .10, z + .09), .22, .19, 'bt_ga')
        for i in range(1, 60):
            x = s * i * 3.0
            if abs(x) < 190: y = -13 * (x / 146) ** 2 if abs(x) < 146 else -13 - .15 * (abs(x) - 146); y = y * .39 - 8 + 8.95; tien(x, y, [(.075, z + .17), (.075, z + 1.05), (.05, z + 1.09)], 'thep_lt', 12)
    for i, x in enumerate(range(-150, 151, 30)):
        y = 10.35 if abs(x) < 120 else 11.6
        with khung(x, y): hop(-4.2, 4.2, -.55, .1, z + 3.35, z + 4.35, 'bien_lt'); hop(-4.2, 4.2, -.57, -.5, z + 3.30, z + 3.35, 'den_lt'); chu(f'CỬA {i + 1}', -2.4, -.57, z + 3.62, .46, 'chu_vang', .02); chu('GA ĐI  Departures', 1.3, -.57, z + 3.66, .38, 'chu_vang', .02); [hop(e - .05, e + .05, -.12, .05, z, z + 3.3, 'thep_lt') for e in (-3.2, -1.6, 0, 1.6, 3.2)]
    R = random.Random(21); MV = ('xanh_mb', 'do_mb', 'thep_t', 'bien_lt', 'chu_vang')
    for x in range(-140, 141, 20): [xe_day(x + 4 + .32 * j, 8.6, z + .17, 90, ()) for j in range(5)]
    for x in range(-120, 121, 15): hop(x - 1.1, x + 1.1, 7.2, 7.75, z + .55, z + .63, 'go_sang'); [hop(x + e - .05, x + e + .05, 7.2, 7.75, z + .17, z + .55, 'thep_lt') for e in (-.8, .8)]
def nguoi_san_bay():
    """Gọi sau chot(): người đi, người tiễn, xe dừng trả khách. Câu chuyện: sáng sớm, cả nhà tiễn con đi xa."""
    from xep_nguoi import nguoi; from xe_may import xe; z = 8.57; R = random.Random(8); n = lambda m, x, y, g: nguoi(m, x, y, g, z)
    n('hk05', -59.6, 3.2, 62); n('hk04', -57.6, 2.6, -75); n('hk06', -58.8, 4.4, -35); n('hk08', -59.5, 4.9, 20); vali(-60.0, 2.65, z, 30, 'xanh_mb', .66); vali(-59.2, 2.2, z, 75, 'do_mb', .50)
    n('hk01', -52, 7.0, 95); n('hk03', -45, 4.0, 110); vali(-45.5, 3.6, z, 60, 'thep_t'); n('hk02', -38, 7.0, 90); n('f', -30, 2.8, 30); n('hk11', -29.4, 3.6, 170); vali(-29.9, 2.3, z, 0, 'chu_vang', .55); n('e', -20, 6.6, 100); n('hk10', -11, 4.6, 80); n('j', -2, 7, 200); n('hk09', -1.2, 6.4, 20)
    from san_bay_song import nhom_khach, khach
    hut = lambda x: -13 * (x / 146) ** 2 * .39 if abs(x) < 146 else -5.1 - .06 * (abs(x) - 146)
    for i in range(150):            # vỉa hè: từng nhóm nói chuyện, từng dòng người kéo va li vào cửa
        x = R.uniform(-196, 196)
        if -64 < x < -53 or -75 < x < -64 and R.random() < .8: continue
        y = R.uniform(2.6, 8.0) + hut(x); nhom_khach(x, y, z, None, vali, None if R.random() < .45 else R.choice((90, 90, 270, 180)))
    for x in range(-156, 157, 24):    # hàng chờ làm thủ tục hai bên từng đảo
        for e in (-1, 1): [khach(R.choice(('hk04', 'hk05', 'hk06', 'hk08', 'hk09', 'hk11', 'hk09', 'hk11', 'k', 'j')), x + e * (2.6 + .8 * k) + R.uniform(-.15, .15), y, -90 * e + R.uniform(-15, 15), 8.4) for y in range(36, 64, 4) for k in range(R.randrange(0, 4))]
    for i in range(90): nhom_khach(R.uniform(-185, 185), R.uniform(13, 32), 8.4, None, vali, R.choice((90, 270, 180, 180)) if R.random() < .7 else None)
    XE = [('con', 'trang'), ('con', 'trang'), ('gam_cao', 'trang'), ('con', 'bac'), ('gam_cao', 'den'), ('con', 'la'), ('con', 'vang'), ('con', 'xanh'), ('gam_cao', 'be'), ('con', 'do')]
    for lan, (dy, b0, b1) in enumerate(((-3.0, 6.0, 8.5), (-8.5, 9, 26), (-14.4, 10, 34))):   # làn sát vỉa đỗ nối đuôi, hai làn ngoài chạy
        x = -200
        while x < 200:
            x += R.uniform(b0, b1)
            if lan == 0 and (-56 < x < -26 or -18 < x < 28) or lan == 1 and (-42 < x < -28 or 0 < x < 12 or 28 < x < 40) or lan == 2 and (-36 < x < -22 or 38 < x < 54): continue
            if lan and R.random() < .10: xe('buyt', x, dy + 2.6 * hut(x), 180, 8.46, R.choice(('trang', 'la', 'xanh'))); x += 8; continue
            k, m = R.choice(XE); xe(k, x, dy + 2.6 * hut(x), 180 - math.degrees(math.atan(-.0012 * x)), 8.46, m)
    for k, x, y, m in (('gam_cao', -51, -2.9, 'den'), ('con', -43, -2.9, 'trang'), ('con', -31, -2.8, 'bac'), ('gam_cao', -14, -2.6, 'trang'), ('con', 1, -2.6, 'trang'), ('gam_cao', 13, -2.7, 'be'), ('con', 24, -3, 'do'), ('con', 6, -8.2, 'bac'), ('buyt', 46, -14.5, 'trang'), ('gam_cao', 34, -8.5, 'trang'), ('con', 62, -4, 'xanh'), ('con', 84, -10, 'trang'), ('con', -36, -8.4, 'do'), ('gam_cao', -86, -5, 'trang'), ('con', -90, -9, 'trang'), ('con', -30, -14.6, 'xam'), ('gam_cao', 118, -13, 'den')): xe(k, x, y, 180, 8.46, m)
def troi_san_bay(kieu='som'):
    """som: nắng sớm lùa dưới mái; toi: vừa lên đèn."""
    import bau_troi; from mathutils import Vector as V_; sc = K_.sc; t = kieu == 'toi'; bau_troi.troi('hoang_hon', 68 if t else -38, 1.3 if t else None, .30 if t else .62); sc['khi_xa'] = 900
    for k, d in dict(den_lt=26 if t else 7, den_xe=30 if t else 3, chu_vang=3 if t else 1.6).items(): M[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = d
    if kieu == 'trua': bau_troi.troi('trua', -120); sc['khi_xa'] = 2600; return
    if kieu == 'som': [bpy.data.objects.remove(o) for o in list(sc.objects) if o.name.startswith('nang')]; K_._nang(-24, 13, 7.5, (1, .60, .32), .012); sc.view_settings.exposure = .28; sc.view_settings.look = 'AgX - High Contrast'
    if t:
        def den(x, y, z, w, mau_, goc=2.6): l = bpy.data.lights.new('nang_den', 'SPOT'); l.energy = w; l.color = mau_; l.spot_size = goc; l.spot_blend = .9; l.shadow_soft_size = .8; o = bpy.data.objects.new('nang_den', l); sc.collection.objects.link(o); o.location = (x, y, z)
        [den(x, y, 31, 52000, (1, .86, .68)) for x, y in ((-150, 330), (150, 330), (-150, 520), (150, 520), (-420, 90), (420, 90), (-700, 420), (700, 420))]; [den(s_ * x, -28, 20, 5200, (1, .80, .56)) for s_ in (-1, 1) for x in range(12, 240, 38)]; [den(x + e, y, 30, 2300, (1, .82, .60), 2.9) for x in (-240, -165, -78, 78, 165, 240) for e in (-18, 18) for y in (-146, -116, -86)]
        q = M['kinh_giot'].node_tree.nodes['Principled BSDF'].inputs; q['Emission Color'].default_value = (1, .70, .40, 1); q['Emission Strength'].default_value = .09; sc['toi'] = .8
