# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Công trình biểu tượng, phần 2: mái cong truyền thống và các công trình ở TP.HCM, Hà Nội.
Mặt chính nằm trên y = 0, quay về -y. Số liệu công bố và phần ước lượng ghi trong bieu_tuong.SL."""
from hoa_van import *
from canh_quan import *
import nen3d as K_
def cn(x0, x1, y0, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def bon(cx, cy, hw, hd, f):
    for i, (x, y, g, w) in enumerate(((cx, cy - hd, 0, hw), (cx + hw, cy, 90, hd), (cx, cy + hd, 180, hw), (cx - hw, cy, 270, hd))):
        with khung(x, y, g): f(i, w)
def tam_giat(cx, cy, D, m):
    """Khối giật cấp D = [(rộng, sâu, z0, z1)]."""
    for w, d, z0, z1 in D: hop(cx - w / 2, cx + w / 2, cy - d / 2, cy + d / 2, z0, z1, m)

# ---------------- mái ngói cong
def mai_vn(x0, x1, y0, y1, z, h, m, ho=1.0, nhac=.55, R=3.0, buoc=.27, nep='vua_nep', tran='go_son', cong_=.42, mui=True, thut=None):
    """Mái truyền thống: dốc võng, bốn góc hết cong. ho < 1: phần trên là đầu hồi đứng (mái hai chái). Trả về hai đầu bờ nóc."""
    W, D = x1 - x0, y1 - y0; doc = W >= D; B = (D if doc else W) / 2; t = thut or B; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; L = (W if doc else D) / 2
    zv = lambda v: h * ((1 - cong_) * v + cong_ * v * v); hop_ = lambda p, q: (cx + p, cy + q) if doc else (cx - q, cy + p)
    def cao(p, q, v): e = min(math.hypot(abs(p) - L, abs(q) - B), R) / R; return z + zv(v) + nhac * (1 - e) ** 2.2
    def P(p, q, v, n=0): x, y = hop_(p, q); return (x, y, cao(p, q, v) + n)
    N = 9
    def mat(chinh, s):
        dai_ = L if chinh else B; k = max(4, round(2 * dai_ / buoc)); V, F, U, G = [], [], [], []; b_ = 2 * dai_ / k
        for i in range(k):
            for e, nn in ((0, 0), (.30, 0), (.40, .055), (.60, .055), (.70, 0), (1, 0)):
                u = -dai_ + b_ * (i + e); c_ = dai_ - abs(u)
                if chinh: vm = 1 if c_ >= t * ho - 1e-6 else c_ / t
                else: vm = min(ho, c_ / B)
                for j in range(N):
                    v = max(0, vm) * j / (N - 1); q = B * (1 - v) if chinh else L - t * v; a = P(s * u, -s * q, v, nn) if chinh else P(s * q, s * u, v, nn); V.append(a); U.append((a[0], a[1], a[2] - nn - .11))
        C = 6 * k; F = [(i * N + j, (i + 1) * N + j, (i + 1) * N + j + 1, i * N + j + 1) for i in range(C - 1) for j in range(N - 1)]; khoi(V, F, m); khoi(U, [f[::-1] for f in F], tran)
        khoi([p for i in range(C) for p in (V[i * N], U[i * N])], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2)[::-1] for i in range(C - 1)], m)
    for s in (1, -1): mat(True, s); mat(False, s)
    r = L - t * ho; a, b_ = P(-r, 0, 1, .06), P(r, 0, 1, .06)
    for sx in (-1, 1):
        for sy in (-1, 1):                       # bờ dải chạy theo góc mái, đầu hất cong
            Q = [P(sx * (L - t * v), sy * B * (1 - v), v, .10) for v in [ho * i / 9 for i in range(10)]]; ong(Q, .13, .13, nep, 8)
            if mui: d = Vector(Q[0]) - Vector(Q[1]); d.z = 0; d.normalize(); p = Vector(Q[0]); ong([p, p + d * .20 + Vector((0, 0, .10)), p + d * .34 + Vector((0, 0, .26)), p + d * .32 + Vector((0, 0, .44)), p + d * .18 + Vector((0, 0, .50)), p + d * .12 + Vector((0, 0, .39))], .11, .04, nep, 7)
            if ho < 1: ong([P(sx * r, sy * B * (1 - v), v, .12) for v in [ho + (1 - ho) * i / 6 for i in range(7)]], .13, .13, nep, 8)
        if ho < 1:                               # đầu hồi
            T = [P(sx * (r - .10), y, 1 - abs(y) / B, -.02) for y in [B * (1 - ho) * (i / 6 - 1) for i in range(13)]]; khoi(T, [tuple(range(13)) if sx > 0 else tuple(range(12, -1, -1))], 'hoi_nha')
    ong([a, b_], .17, .17, nep, 8); d = (Vector(b_) - Vector(a)).normalized(); w = .10
    n = Vector((-d.y, d.x, 0)) * w; khoi([tuple(Vector(p) + s * n + Vector((0, 0, zz))) for p in (a, b_) for s in (-1, 1) for zz in (-.05, .42)], [(0, 1, 5, 4), (2, 6, 7, 3), (1, 3, 7, 5), (0, 2, 3, 1), (4, 5, 7, 6)], nep); return a, b_
def rong(P, r, m, dau=1.0):
    """Rồng uốn theo các điểm P (đầu ở điểm cuối): thân thuôn, vây lưng, đầu có sừng, râu, chân."""
    P = [Vector(p) for p in P]; Q = []
    for i in range(len(P) - 1):                  # làm mượt Catmull-Rom
        a, b_, c_, d = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]; Q += [.5 * (2 * b_ + (c_ - a) * t + (2 * a - 5 * b_ + 4 * c_ - d) * t * t + (3 * b_ - a - 3 * c_ + d) * t ** 3) for t in [j / 6 for j in range(6)]]
    Q.append(P[-1]); n = len(Q)
    for i in range(n - 1): a = r * (.25 + .85 * S_(PI * min(1, (i + .5) / n * .75 + .06))); ong([Q[i], Q[i + 1]], a, a, m, 8)
    for i in range(1, n - 1): d = (Q[i + 1] - Q[i - 1]).normalized(); u = Vector((0, 0, 1)); u = (u - d * u.dot(d)); u = u.normalized() if u.length > .1 else Vector((0, 0, 1)); a = r * (.25 + .85 * S_(PI * min(1, i / n * .75 + .06))); thanh(Q[i] + u * a * .8, Q[i] + u * a * 1.9 - d * a * .7, a * .30, a * .9, m)
    p = Q[-1]; d = Q[-1] - Q[-3]; d.z *= .3; d.normalize(); k = r * 1.25 * dau; z = Vector((0, 0, 1)); s_ = d.cross(z)
    ong([p, p + d * k * 1.1 + z * k * .25, p + d * k * 2.6 + z * k * .1], k * 1.05, k * .55, m, 8); ong([p + d * k * .6 - z * k * .6, p + d * k * 2.2 - z * k * .85], k * .5, k * .25, m, 6)
    for e in (-1, 1): ong([p + z * k * .8 + s_ * e * k * .4, p - d * k * 1.0 + z * k * 1.9 + s_ * e * k * .7, p - d * k * 1.3 + z * k * 2.8 + s_ * e * k * .8], k * .22, k * .06, m, 5); bau(*(p + d * k * .9 + z * k * .85 + s_ * e * k * .55), k * .25, k * .25, k * .25, m, 6, 4); ong([p + d * k * 2.4 + s_ * e * k * .4, p + d * k * 3.4 + z * k * .6 + s_ * e * k * 1.0, p + d * k * 3.2 + z * k * 1.5 + s_ * e * k * 1.3], k * .10, k * .04, m, 4)
def luong_long(a, b_, z, r, m, day=.85):
    """Lưỡng long chầu nguyệt trên bờ nóc từ a đến b_ (hai điểm mặt bằng)."""
    a, b_ = Vector((*a[:2], z)), Vector((*b_[:2], z)); c_ = (a + b_) / 2; L = (b_ - a).length / 2
    for p in (a, b_): d = c_ - p; rong([p + d * t * day + Vector((0, 0, r * (1.2 + 1.7 * abs(S_(t * 7.5)) + (2.4 if t > .93 else 0)))) for t in (0, .13, .26, .40, .54, .68, .82, .92, 1.0)], r, m)
    g = math.degrees(math.atan2(b_.y - a.y, b_.x - a.x))
    with khung(c_.x, c_.y, g): vanh_dung(0, z + r * 5.2, 0, r * 1.7, -r * .35, r * .35, m, n=20); [thanh((r * 1.6 * C_(t), 0, z + r * 5.2 + r * 1.6 * S_(t)), (r * 2.8 * C_(t), 0, z + r * 5.2 + r * 2.8 * S_(t)), r * .3, r * .5, m) for t in [PI * i / 6 for i in range(-1, 8)]]; hop(-r * 1.4, r * 1.4, -r * .5, r * .5, z, z + r * 3.4, m)
def vat_lieu_2():
    M.update(vua_nep=nhieu('vua_nep', (.42, .40, .36), (.60, .575, .52), 1.6, .9), go_son=nhieu('go_son', (.105, .022, .014), (.16, .038, .022), 2.5, .55), hoi_nha=nhieu('hoi_nha', (.115, .028, .018), (.17, .045, .028), 2, .6), ngoi_ta=nhieu('ngoi_ta', (.17, .075, .045), (.30, .135, .080), 2.2, .9), hong_nr=nhieu('hong_nr', (.60, .275, .185), (.67, .325, .225), .6, .85), hong_dam=nhieu('hong_dam', (.42, .155, .100), (.48, .190, .125), .8, .85), kem_bt=nhieu('kem_bt', (.66, .58, .44), (.73, .655, .515), .7, .85), ngoi_nr=nhieu('ngoi_nr', (.40, .135, .060), (.55, .215, .100), 2.4, .85), rong_men=nhieu('rong_men', (.50, .54, .50), (.72, .73, .68), 7, .25), chan_bt=nhieu('chan_bt', (.31, .235, .15), (.38, .295, .20), .8, .9), ngoi_bt=nhieu('ngoi_bt', (.36, .115, .075), (.47, .165, .11), 1.2, .85),
        granit=gach_lat('granit', (.150, .155, .160), (.205, .210, .215), (.085, .088, .09), 1.6, .8, .42, .5), granit_s=nhieu('granit_s', (.40, .395, .38), (.50, .49, .47), 3, .45), da_nau=nhieu('da_nau', (.13, .035, .025), (.20, .060, .042), 2.5, .35), chu_do=vl('chu_do', (.17, .022, .018), .4), gach_cc=gach_lat('gach_cc', (.150, .070, .045), (.260, .125, .080), (.20, .18, .15), .30, .085, .92, .5), da_ong_=nhieu('da_ong_', (.20, .10, .06), (.30, .17, .10), 2.5, .95), voi_cu=nhieu('voi_cu', (.50, .485, .45), (.70, .685, .645), 1.1, .92), son_do=nhieu('son_do', (.26, .024, .014), (.33, .040, .022), 2, .5), gom_bh=vl('gom_bh', (.72, .73, .68), .18), gom_xanh_dong=vl('gom_xanh_dong', (.06, .28, .26), .15), gom_xanh=vl('gom_xanh', (.035, .135, .085), .25), da_nd=nhieu('da_nd', (.145, .075, .045), (.27, .155, .10), 2.5, .8), dl_trang=nhieu('dl_trang', (.66, .645, .60), (.735, .72, .68), .6, .8), gach_bt=gach_lat('gach_bt', (.29, .125, .075), (.37, .170, .105), (.24, .20, .16), .30, .30, .85, .5), go_cu=nhieu('go_cu', (.075, .034, .020), (.125, .062, .038), 3, .7), nuoc_ho=nhieu('nuoc_ho', (.022, .040, .020), (.032, .055, .028), .2, .06), thep_t=vl('thep_t', (.80, .81, .82), .35, .1))
    [hang_ngoi(k) for k in ('ngoi_ta', 'ngoi_bt', 'ngoi_nr')]
    for k in ('hong_nr', 'hong_dam', 'kem_bt', 'chan_bt', 'ngoi_bt', 'vua_nep', 'voi_cu', 'dl_trang'): M[k]['be_mat'] = 'vua'
    for k in ('granit', 'granit_s', 'da_nau', 'da_ong_', 'da_nd'): M[k]['be_mat'] = 'da'
    for k in ('gach_cc', 'gach_bt'): M[k]['be_mat'] = 'gach_xay' if k == 'gach_cc' else 'gach'
    for k in ('go_son', 'go_cu', 'son_do', 'hoi_nha'): M[k]['be_mat'] = 'son'

# ---------------- Bến Nhà Rồng
def nha_rong():
    """Bến Nhà Rồng: vòm tầng trệt, hiên cột tầng lầu, sân thượng lát gạch, tầng ba lùi vào dưới mái ngói lớn có hai rồng trên nóc."""
    H, T, S = 'hong_nr', 'trang_co', 'sat_nau'; M['sat_nau'] = vl('sat_nau', (.115, .040, .025), .55, .3); M['chop_nau'] = vl('chop_nau', (.085, .022, .015), .55); M['chop_nau_dam'] = vl('chop_nau_dam', (.030, .010, .008), .7)
    hw, s = 17.3, 27.5; hd = cy = s / 2; h1, h2, h3 = 5.0, 9.5, 10.75; g = 2.0
    def lan_sat(x0, x1, z, h=.95):               # lan can sắt có ô chữ X
        [hop(x0, x1, -.02, .02, q, q + .045, S) for q in (z + .08, z + h * .72, z + h)]; n = max(1, round((x1 - x0) / .62)); e = (x1 - x0) / n
        for k in range(n): a, b_ = x0 + e * k, x0 + e * (k + 1); thanh((a, 0, z + .10), (b_, 0, z + h * .72), .025, .025, S); thanh((b_, 0, z + .10), (a, 0, z + h * .72), .025, .025, S); hop(b_ - .015, b_ + .015, -.015, .015, z, z + h, S)
    def mat(i, L):
        n = 9 if i % 2 == 0 else 7; a = L - g; p = 2 * a / n; X = [-a + p * (k + .5) for k in range(n)]
        mat_dung((-L, L, 0, h1), [dict(x=x, z=.35, w=p - .92, h=3.85, kieu='ho', day=.75, vien=H, b=.10, p=.05, chan=False) for x in X], H, .75)
        for k in range(n + 1): x = -a + p * k; r = .46; hop(x - r - .06, x + r + .06, -.07, .1, 2.42, 2.62, T); 0 < k < n and (hop(x - .36, x + .36, -.02, .70, h1, h2, H), hop(x - .46, x + .46, -.12, .78, h2 - .42, h2 - .28, T), hop(x - .42, x + .42, -.08, .74, h2 - .28, h2 - .14, T), hop(x - .40, x + .40, -.04, .72, h1, h1 + .4, H))
        for e in (-1, 1): x0, x1 = sorted((e * a, e * L)); hop(x0, x1, -.10, .8, 0, h3 + .1, H); hop(x0 - .08, x1 + .08, -.20, .8, h2 - .42, h2 - .14, T); hop(x0 - .08, x1 + .08, -.20, .85, h3 + .1, h3 + .28, T); hop(x0 - .04, x1 + .04, -.14, .8, 2.42, 2.62, T)
        for k in range(n): x = X[k]; q = p / 2 - .38; [None for _ in (0,)]; [(lan_sat(x - q, x + q, z)) for z in (h1 + .02,)]
        with khung(0, .3): [lan_sat(X[k] - p / 2 + .32, X[k] + p / 2 - .32, h2 + .12, 1.0) for k in range(n)]
        for k in range(1, n): x = -a + p * k; hop(x - .34, x + .34, 0, .66, h2, h3 + .05, H); hop(x - .42, x + .42, -.08, .74, h3 + .05, h3 + .17, T); khoi([(x - .42, -.08, h3 + .17), (x + .42, -.08, h3 + .17), (x + .42, .74, h3 + .17), (x - .42, .74, h3 + .17), (x, .33, h3 + .42)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], T)
        hop(-a, a, 0, .7, h2 - .14, h2 + .05, H); hop(-L, L, -.09, .02, h1 - .10, h1 + .06, T); hop(-L, L, -.16, .7, h2 + .02, h2 + .16, T); hop(-L, L, -.12, .02, 0, .35, 'hong_dam')
        with khung(0, 3.5): mat_dung((-L + 3.5, L - 3.5, 0, h2), [dict(x=x, z=.36, w=1.35, h=3.1, vom=0, go='chop_nau', vien=H, b=.10, day=.3) for x in X if abs(x) < L - 4.6] + [dict(x=x, z=h1 + .10, w=1.4, h=3.1, vom=0, go='chop_nau', vien=H, b=.10, day=.3) for x in X if abs(x) < L - 4.6], H)
    bon(0, cy, hw, hd, mat); q = 3.5; [lt(cn(-hw + .3, hw - .3, .3, s - .3), z - .22, z, m) for z, m in ((h1, 'hong_nr'), (h2 + .10, 'gach_bt'))]; lt(cn(-hw + .1, hw - .1, .1, s - .1), 0, .34, 'gach_bt'); hop(-hw + 4, hw - 4, 4, s - 4, .4, h2, 'toi_')
    z = h2 + .1; z1 = 13.25                        # tầng ba lùi vào sau sân thượng
    def tren(i, L):
        n = 7 if i % 2 == 0 else 5; X = [-L + 2 * L * (k + .5) / n for k in range(n)]; mat_dung((-L, L, z, z1), [dict(x=x, z=z + .85 if (k + i) % 3 else z + .08, w=1.15, h=1.55 if (k + i) % 3 else 2.3, vom=0, go='chop_nau', day=.25) for k, x in enumerate(X)], H); [hop(-L + 2 * L * k / n - .24, -L + 2 * L * k / n + .24, -.08, .02, z, z1, H) for k in range(n + 1)]; hop(-L, L, -.10, .02, z1 - .3, z1 - .12, T)
    bon(0, cy, hw - q, hd - q, tren); M['hoi_nha'] = M['hong_nr']
    w, d = hw - q + .75, hd - q + .75; a, b_ = mai_vn(-w, w, cy - d, cy + d, z1, 6.0, 'ngoi_nr', ho=.62, nhac=.45, R=3.2, nep=T, tran=H, cong_=.34, buoc=.24, mui=False)
    for e in (-1, 1):                             # bờ dải trắng dày, đầu cuộn
        for f in (-1, 1): x, y = e * (w + .1), cy + f * (d + .1); hop(x - .25, x + .25, y - .25, y + .25, z1 + .25, z1 + .95, T); vanh_xoan(x, y, z1 + 1.15, .34, T, 45 * e * f)
    A, B = Vector(a), Vector(b_); zr = a[2] + .38; hop(a[0], b_[0], cy - .16, cy + .16, zr - .4, zr + .12, T); [hop(x - .9, x + .9, cy - .10, cy + .10, zr + .1, zr + .34, H) for x in (-3, -5.0, 3, 5.0)]
    for e, p in ((-1, A), (1, B)): L = p.x * .42; rong([(p.x * .45, cy, zr + .15), (p.x * .56, cy, zr + .42), (p.x * .66, cy, zr + .22), (p.x * .77, cy, zr + .50), (p.x * .88, cy, zr + .38), (p.x * .97, cy, zr + .72), (p.x * 1.04, cy, zr + 1.05)], .20, 'rong_men', 1.25)
    ban([(-1.5, zr), (1.5, zr), (.9, zr + .45), (.35, zr + .6), (-.35, zr + .6), (-.9, zr + .45)], cy - .12, cy + .12, T); bau(0, cy, zr + 1.0, .42, .16, .52, 'da_hoc', 18, 9); [vanh_dung(0, zr + 1.0, .40, .50, cy - .2, cy + .2, T, n=24)]; tien(0, cy, [(.34, zr + 1.5), (.40, zr + 1.62), (.44, zr + 1.95), (.20, zr + 1.95)], 'hong_dam', 12); tien(0, cy, [(.03, zr + 1.9), (.02, zr + 3.4)], 'chi', 6)
def vanh_xoan(x, y, z, r, m, goc):
    with khung(x, y, goc): ong([(r * (1 - .72 * t) * C_(5.6 * t - 1.6), 0, z + r * (1 - .72 * t) * S_(5.6 * t - 1.6)) for t in [k / 14 for k in range(15)]], .12, .06, m, 6)
def mai_phang_4(A, B, z0, z1, m):
    for i in range(4): j = (i + 1) % 4; mai_phang([(*A[i], z0), (*A[j], z0), (*B[j], z1), (*B[i], z1)], m); thanh((*A[i], z0 + .05), (*B[i], z1 + .05), .28, .22, m, 8)

# ---------------- Chợ Bến Thành và ga trung tâm
def cho_ben_thanh():
    """Chợ Bến Thành: tháp đồng hồ cửa Nam, dãy vòm thấp quanh chợ, mái ngói nhiều cấp."""
    K, C, N = 'kem_bt', 'chan_bt', 'ngoi_bt'; w, sau, hv = 49.4, 137.4, 5.4
    def day(x0, x1, y, g, cx=0):                 # hàng hiên vòm thoải
        L = x1 - x0; n = max(1, round(L / 5.2)); p = L / n
        mat_dung((x0, x1, 0, hv), [dict(x=x0 + p * (j + .5), z=.0, w=p - 1.0, h=4.25, vom=.62, kieu='toi', day=1.3, vien=K, b=.22, p=.10, chan=False) for j in range(n)], K, 1.3); hop(x0, x1, -.45, .02, hv - .35, hv + .05, K); hop(x0, x1, -.12, .3, hv, hv + .55, K)
        for j in range(n + 1): x = min(x1 - .5, max(x0 + .5, x0 + p * j)); hop(x - .5, x + .5, -.14, .02, 0, hv - .35, K); hop(x - .52, x + .52, -.17, .02, 0, 1.15, C)
        for j in range(n): x = x0 + p * (j + .5); q = j % 3; hop(x - p / 2 + .6, x + p / 2 - .6, .9, 1.0, .1, 2.9, ('kinh_co', 'cuon_sat', 'kinh_co')[q]); hop(x - p / 2 + .6, x + p / 2 - .6, .55, .95, 2.9, 3.15, 'mai_xanh' if q else 'ngoi_bt')
    M.update(cuon_sat=vl('cuon_sat', (.42, .44, .45), .5, .4), mai_xanh=vl('mai_xanh', (.035, .15, .16), .6))
    for s in (-1, 1):
        with khung(0, 1.2): day(min(s * 8.8, s * 44.4), max(s * 8.8, s * 44.4), 0, 0)
        q = [(s * 44.4, 1.2), (s * 48.4, 3.4), (s * 49.4, 8)]
        for a, b_ in zip(q, q[1:]):
            a, b_ = (a, b_) if s > 0 else (b_, a); L = math.dist(a, b_)
            with khung(*a, math.degrees(math.atan2(b_[1] - a[1], b_[0] - a[0]))): mat_dung((0, L, 0, hv + .55), [], K); hop(0, L, -.05, .02, 0, 1.15, C); hop(0, L, -.45, .02, hv - .35, hv + .05, K)
        for y0, y1 in ((8, 61), (76, sau - 4)):
            with khung(s * w, (y0 + y1) / 2, 90 * s): day(-(y1 - y0) / 2, (y1 - y0) / 2, 0, 0)
        with khung(s * (w + .3), 68.5, 90 * s): mat_dung([(-7.5, 0), (7.5, 0), (7.5, 8.2), (3.8, 8.6), (3.8, 10.6), (0, 11.8), (-3.8, 10.6), (-3.8, 8.6), (-7.5, 8.2)], [dict(x=0, z=0, w=5.0, h=5.4, vom=0, kieu='toi', day=2, vien=K, b=.4, p=.2, chan=False)] + [dict(x=e * 5.4, z=0, w=2.2, h=3.4, vom=0, kieu='toi') for e in (-1, 1)], K); [hop(e * 3.8 - .3, e * 3.8 + .3, -.35, .02, 0, 11.0, K) for e in (-1, 1)]
    with khung(0, sau - .4, 180): mat_dung((-48, 48, 0, hv + .4), [], K)
    # mái: mái dốc thấp quanh, dãy mái cao có cửa thoáng, chạy ngang và dọc
    for s in (-1, 1):
        A = [(s * (w - .8), sau - 1, hv + .4), (s * (w - .8), 2.6, hv + .4), (s * 34, 2.6, 8.4), (s * 34, sau - 1, 8.4)]; mai_phang(A if s < 0 else [A[1], A[0], A[3], A[2]], N, .45)
        for x0, x1 in ((34, 20), (20, 6)): xm = (x0 + x1) / 2; Q = [(s * x0, 9, 8.6), (s * x0, sau - 1, 8.6), (s * xm, sau - 1, 11.6), (s * xm, 9, 11.6)]; mai_phang(Q if s > 0 else [Q[1], Q[0], Q[3], Q[2]], N, .45); Q = [(s * x1, 9, 8.6), (s * x1, sau - 1, 8.6), (s * xm, sau - 1, 11.6), (s * xm, 9, 11.6)]; mai_phang(Q if s < 0 else [Q[1], Q[0], Q[3], Q[2]], N, .45); ban([(s * xm - 7, 8.6), (s * xm + 7, 8.6), (s * xm, 11.6)], 9.0, 9.2, K)
        A = [(min(s * 8, s * 48), 1.6, hv + .5), (max(s * 8, s * 48), 1.6, hv + .5), (max(s * 8, s * 44), 9.0, 8.7), (min(s * 8, s * 44), 9.0, 8.7)]; mai_phang(A, N, .45)
    Q = lambda x0, x1, z0, z1: [(x0, 10, z0), (x0, sau - 2, z0), (x1, sau - 2, z1), (x1, 10, z1)]; hop(-7.4, 7.4, 10, sau - 2, 8, 12.2, 'toi_'); mai_phang(Q(8.6, 0, 12.2, 15.0), N, .45); mai_phang([Q(-8.6, 0, 12.2, 15.0)[i] for i in (1, 0, 3, 2)], N, .45)
    # khối cổng Nam
    mat_dung([(-8.8, 0), (8.8, 0), (8.8, 7.6), (6.6, 7.6), (6.6, 9.4), (5.0, 9.4), (5.0, 11.2), (-5.0, 11.2), (-5.0, 9.4), (-6.6, 9.4), (-6.6, 7.6), (-8.8, 7.6)], [dict(x=0, z=0, w=4.4, h=6.2, kieu='toi', day=2.6, vien=K, b=.30, p=.12, chan=False)] + [dict(x=s * 6.9, z=0, w=2.0, h=3.3, vom=0, kieu='toi', day=.6, vien=K, b=.2) for s in (-1, 1)] + [dict(x=s * 3.7, z=2.4 + 1.5 * j, w=.65, h=.65, vom=0, kieu='kinh', nx=2, nz=2, mk='trang_co') for s in (-1, 1) for j in (0, 1, 2)], K, .5)
    for s in (-1, 1): [hop(s * x - .35, s * x + .35, -.40, .02, 0, z, K) for x, z in ((4.75, 11.5), (2.75, 7.4), (8.4, 7.9))]; [hop(min(s * a, s * b_), max(s * a, s * b_), -.02, 6, 0, z, K) for a, b_, z in ((5.0, 8.8, 7.55), (0, 5.0, 11.15))] if False else None
    hop(-8.8, 8.8, .5, 7, 0, 7.5, K) if False else [hop(s * 8.8 - .2, s * 8.8 + .2, 0, 7, 0, 7.6, K) for s in (-1, 1)]; hop(-6.6, 6.6, .3, 7, 7.4, 9.35, K); hop(-5, 5, .3, 7, 9.3, 11.15, K); hop(-5.2, 5.2, -.25, .02, 11.0, 11.35, K); hop(-8.8, 8.8, -.08, .02, 0, 1.1, C); hop(-.55, .55, -.12, 0, 7.4, 8.7, 'chan_bt'); hop(-.42, .42, -.15, 0, 7.55, 8.55, 'gom_bh'); [bau(.22 * C_(t), -.17, 8.05 + .28 * S_(t), .09, .05, .11, 'gom_xanh_dong', 8, 5) for t in [2 * PI * k / 7 for k in range(7)]]; bau(0, -.18, 8.05, .11, .06, .14, 'gom_xanh_dong', 10, 6)
    chu('CHỢ BẾN THÀNH', 0, -.25, 9.75, 1.25, 'gang', .06)
    y0 = .9; a = 3.25; cy = y0 + a; zt = 21.0
    def mat(i, L): mat_dung([(-L - .35, 11), (L + .35, 11), (L, zt), (-L, zt)], [dict(x=x, z=18.9, w=1.35, h=1.0, vom=0, kieu='toi') for x in (-1.7, 0, 1.7)], K); dong_ho(0, -.12, 15.6, 1.45, 'trang_co', 'xanh_dh'); vanh_dung(0, 15.6, 1.62, 1.95, -.22, 0, K); hop(-L - .1, L + .1, -.25, .02, 17.9, 18.25, K); [hop(e * L - .5, e * L + .5, -.18, .02, 11, 17.9, K) for e in (-.88, .88)]; hop(-L - .3, L + .3, -.35, .02, 12.6, 12.95, K)
    M['xanh_dh'] = vl('xanh_dh', (.035, .16, .28), .5); bon(0, cy, a, a, mat); hop(-a - .9, a + .9, cy - a - .9, cy + a + .9, zt, zt + .35, K); mai_hoi(-a, a, cy - a, cy + a, zt + .35, 2.4, N, 1.35); [thanh((e * (a + .1), cy + f * (a + .1), zt - .9), (e * (a + 1.1), cy + f * (a + 1.1), zt + .1), .16, .16, K) for e in (-1, 1) for f in (-1, 1)]; tien(0, cy, [(.22, zt + 2.6), (.30, zt + 3.0), (.08, zt + 3.4), (.04, zt + 5.6)], 'gang', 8)
GA = (4.0, -78.0)
def ga_ben_thanh():
    """Ga trung tâm Bến Thành: nhà ga lấy sáng hình đĩa, giếng trời hoa sen 21,6 m, cao 6 m, trên quảng trường trước chợ."""
    T = 'trang_ga'; M.update(trang_ga=vl('trang_ga', (.80, .81, .82), .28, .05), kinh_ga=kinh('kinh_ga', (.50, .66, .72), .75), kinh_vach=kinh('kinh_vach', (.62, .74, .78), .85), nhom_ga=vl('nhom_ga', (.62, .64, .66), .3, .7)); R = 10.8
    with khung(*GA):
        tien(0, 0, [(R + 2.0, -.02), (R + 2.0, .06)], 'da_hoc', 72); vanh((0, 0), R - 1.9, R - 1.2, .06, .55, T, n=72); n = 48
        for i in range(n): a, b_ = 2 * PI * i / n, 2 * PI * (i + 1) / n; r0, r1 = R - 1.55, R - 2.5; p = [(r0 * C_(a), r0 * S_(a), .55), (r0 * C_(b_), r0 * S_(b_), .55), (r1 * C_(b_), r1 * S_(b_), 3.55), (r1 * C_(a), r1 * S_(a), 3.55)]; khoi(p, [(0, 1, 2, 3)], 'kinh_vach'); thanh(p[0], p[3], .09, .16, T); thanh([(p[0][k] * .5 + p[3][k] * .5) for k in range(3)], [(p[1][k] * .5 + p[2][k] * .5) for k in range(3)], .05, .06, T)
        P = [(R - 3.0, 3.5), (R - 1.2, 3.55), (R + .6, 3.95), (R + 1.05, 4.25), (R + .9, 4.55), (R - .3, 4.95), (R - 1.9, 5.10), (R - 1.9, 4.8), (R - 3.0, 4.5)]; m = 96; khoi([(r * C_(2 * PI * i / m), r * S_(2 * PI * i / m), z) for r, z in P for i in range(m)], [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(len(P) - 1) for i in range(m)], T)
        # vòm kính: khung cánh sen là hai họ đường xoắn đối nhau
        rk = R - 1.9; z_ = lambda r: 5.05 + .95 * (1 - (r / rk) ** 2); k = 24; V = [(q * rk / 14 * C_(2 * PI * i / 72), q * rk / 14 * S_(2 * PI * i / 72), z_(q * rk / 14) - .05) for q in range(1, 15) for i in range(72)]; khoi(V + [(0, 0, z_(0) - .05)], [(j * 72 + i, (j + 1) * 72 + i, (j + 1) * 72 + (i + 1) % 72, j * 72 + (i + 1) % 72) for j in range(13) for i in range(72)] + [(1008, i, (i + 1) % 72) for i in range(72)], 'kinh_ga')
        def diem_(l, i, d=0): f = [1, .845, .70, .565, .44, .325, .22, .12][l]; g = 2 * PI * (i + (l % 2) / 2) / k; r = rk * f + d; return Vector((r * C_(g), r * S_(g), z_(r)))
        for l in range(7):
            for i in range(k):
                if l >= 5 and i % 2: continue
                e = 1 if l < 5 else 2
                for j in ((0, -1) if l % 2 == 0 else (0, 1)):
                    if l < 5: ong([diem_(l, i), (diem_(l, i) + diem_(l + 1, i + j)) / 2 * 1.0 + Vector((0, 0, .03)), diem_(l + 1, i + j)], .055, .055, T, 6)
                if l >= 4: ong([diem_(l, i), diem_(l + 1, i)], .05, .05, T, 6)
        [vanh((0, 0), rk * f - .07, rk * f + .07, z_(rk * f) - .06, z_(rk * f) + .05, T, n=72) for f in (1, .44, .12)]
        [chu(t, 0, -R + .35, 3.05, .42, 'nhom_ga', .04) for t in ('GA BẾN THÀNH',)] if False else None

# ---------------- Dinh Độc Lập
def dinh_doc_lap():
    """Dinh Độc Lập: rèm hoa đá hình đốt trúc, tầng trệt ốp đá nâu, lầu Tứ phương vô sự trên mái."""
    T, N = 'dl_trang', 'da_nd'; w = 42.9; y1 = 28.0; Z = (4.3, 5.5, 13.3, 16.6)
    hop(-w + 2.5, w - 2.5, 4.0, y1 - 2, 0, Z[0], 'toi_'); [hop(a, b_, 2.2, 6, 0, Z[0], N) for a, b_ in ((-w + 1, -32), (32, w - 1), (-20, -14), (14, 20))]; hop(-w + 2, w - 2, 3.4, 3.5, 0, 3.7, 'kinh_co')
    hop(-w - .8, w + .8, -1.2, y1 + .8, Z[0], Z[0] + .35, T); hop(-w - .8, w + .8, -1.2, -1.0, Z[0], Z[1] + .35, T); [hop(x - .12, x + .12, -1.28, -1.0, Z[0] + .2, Z[1] + .35, T) for x in [-w + 1.0 * i for i in range(int(2 * w) + 1)]]
    # khung cột đứng, ô rèm hoa đá
    n = 22; p = 2 * w / n; dac = (0, 1, n - 2, n - 1)
    hop(-w, w, 2.6, y1, Z[0], Z[3], T); hop(-w + 7.9, w - 7.9, 2.5, 2.62, Z[1] + .2, Z[2] + 2.4, 'kinh_co')
    for i in range(n + 1):
        x = -w + p * i; e = .32 if i % 2 == 0 else .20; hop(x - e, x + e, -.55, 2.6, Z[0], Z[3], T)
        if i < n:
            a, b_ = x + .3, x + p - .3
            if i in dac: hop(a - .1, b_ + .1, .5, 2.6, Z[1], Z[3] - 1, T); [(hop((a + b_) / 2 - .8, (a + b_) / 2 + .8, .42, .52, z, z + 1.5, 'kinh_co'), hop((a + b_) / 2 - .95, (a + b_) / 2 + .95, .25, .52, z - .15, z, T), hop((a + b_) / 2 - .95, (a + b_) / 2 + .95, .25, .52, z + 1.5, z + 1.65, T)) for z in (6.6, 9.8, 13.6)]; continue
            for j in range(3):                    # đốt trúc: thân thắt, mắt phình
                u = a + (b_ - a) * (j + .5) / 3; h = Z[2] - Z[1] - .6; r = (b_ - a) / 6 * .80
                P = []; m = 3
                for k in range(m):
                    z0 = Z[1] + .4 + h * k / m; q = h / m; P += [(1.0, z0), (1.0, z0 + .10), (.55, z0 + .42), (.38, z0 + q * .5), (.55, z0 + q - .42), (1.0, z0 + q - .10)]
                V = [(u + s * r * f, y, z) for y in (.15, .75) for f, z in P for s in (-1, 1)]; t = len(P); khoi(V, [q_ for k in range(t - 1) for q_ in ((2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2), (2 * k + 1, 2 * (t + k) + 1, 2 * (t + k) + 3, 2 * k + 3), (2 * (t + k), 2 * k, 2 * k + 2, 2 * (t + k) + 2))], T)
            hop(a, b_, -.1, 2.6, Z[2] - .2, Z[2] + .25, T); hop(a, b_, .1, .9, Z[1], Z[1] + .4, T); [hop(a + (b_ - a) * f - .05, a + (b_ - a) * f + .05, 1.6, 1.7, Z[2] + .2, Z[3], T) for f in (.33, .67)]
    hop(-w - 1.5, w + 1.5, -1.9, y1 + 1.4, Z[3], Z[3] + .9, T); hop(-w - .6, w + .6, -1.0, y1 + .6, Z[3] + .9, Z[3] + 1.15, 'da_hoa'); [hop(x - .10, x + .10, -1.95, -1.88, Z[3], Z[3] + .9, 'da_hoa') for x in [-w + p * i for i in range(n + 1)]]
    for s in (-1, 1):
        with khung(s * w, y1 / 2, 90 * s): [hop(x - .25, x + .25, -.5, .02, Z[0], Z[3], T) for x in [-y1 / 2 + 2.4 + 3.3 * i for i in range(8)]]; [hop(x - .9, x + .9, -.04, .02, z, z + 1.6, 'kinh_co') for z in (6.6, 9.8, 13.6) for x in [-y1 / 2 + 4.05 + 3.3 * i for i in range(7)]]
        [(hop(s * x - .8, s * x + .8, .8, 2.4, Z[3] + 1.1, Z[3] + 1.6, T), bui_xen_cao(s * x, 1.6, Z[3] + 1.6)) for x in (16, 22, 28, 34, 40)]
    # phần sau hình chữ T
    lt(cn(-16, 16, y1, 76), 0, 14.2, T); hop(-17, 17, y1, 77, 14.2, 15.0, T)
    # ban công giữa ba tầng và lầu Tứ phương
    for z, b_, r in ((Z[0] + .1, 9.0, 5.2), (9.2, 7.8, 3.6), (13.0, 6.6, 3.0)): hop(-b_, b_, -r, 0, z, z + .45, T); hop(-b_, b_, -r, -r + .18, z + .45, z + 1.25, T)
    for s in (-1, 1): [hop(s * x - .32, s * x + .32, -r + .3, -r + .95, z0, z1, T) for x, r, z0, z1 in ((8.0, 5.2, 0, 4.4), (4.0, 5.2, 0, 4.4), (6.6, 3.6, 4.8, 9.2), (5.4, 3.0, 9.6, 13.0), (5.4, 3.0, 13.4, 16.6))]
    z = Z[3] + 1.1; hop(-14.5, 14.5, 1.5, 17, z, z + .3, T); hop(-9.5, 9.5, 4, 14.5, z, z + 3.6, 'kinh_co'); [hop(x - .22, x + .22, y - .22, y + .22, z, z + 3.7, T) for x in [-12 + 3 * i for i in range(9)] for y in (2.4, 16)]; hop(-15.5, 15.5, .2, 18.2, z + 3.6, z + 4.3, T); hop(-13.5, 13.5, 2, 16.5, z + 4.3, z + 4.7, T); hop(-6, 6, 3.4, 14, z + 4.7, z + 6.0, T); hop(-7, 7, 2.6, 14.8, z + 6.0, z + 6.4, T)
    tru(0, -1.0, .11, Z[3], 31, 'thep_t', 12); sao_co(0, -1.0, 30.8, 4.2); bac_thang(-11, 11, -5.2, 5, .75, 'da_hoa', .4, .2) if False else hop(-12, 12, -7.5, 2.4, 0, .35, 'da_hoa')
def bui_xen_cao(x, y, z):
    with khung(0, 0, 0, z): bui_xen(x, y, .8)

# ---------------- Lăng Chủ tịch Hồ Chí Minh
def lang_bac():
    """Lăng Chủ tịch Hồ Chí Minh: ba lớp, bậc thềm giật cấp, hàng cột vuông đá hoa cương, mái tam cấp."""
    G, S = 'granit', 'granit_s'; cy = 18.2
    tam_giat(0, cy, [(41.2, 36.4, 0, 2.4), (37.6, 33.4, 2.4, 5.0), (34.6, 31.2, 5.0, 7.6), (32.0, 29.4, 7.6, 9.6), (30.4, 27.8, 9.6, 10.3)], G)
    hw, hd = 14.4, 13.1; hop(-hw + 2.2, hw - 2.2, cy - hd + 2.2, cy + hd - 2.2, 10.3, 17.2, 'da_nau'); L6 = [i / 5 * 2 - 1 for i in range(6)]
    for f in L6:
        for x, y in [(f * hw, -hd), (f * hw, hd)] + ([(-hw, f * hd), (hw, f * hd)] if abs(f) < .99 else []): hop(x - .72, x + .72, cy + y - .72, cy + y + .72, 10.3, 17.2, S); hop(x - .78, x + .78, cy + y - .78, cy + y + .78, 10.3, 10.6, S)
    tam_giat(0, cy, [(30.4, 27.8, 17.2, 19.0), (31.2, 28.6, 19.0, 19.5), (27.6, 25.0, 19.5, 20.6), (24.4, 21.8, 20.6, 21.6)], S)
    y = cy - 13.9; chu('CHỦ TỊCH', 0, y - .03, 18.50, .62, 'chu_do', .06); chu('HỒ-CHÍ-MINH', 0, y - .03, 17.32, 1.30, 'chu_do', .08)
    hop(-4.6, 4.6, -1.0, 6, 0, 5.4, G); hop(-3.0, 3.0, -1.06, -.9, .0, 4.2, 'toi_'); [hop(s * 3.3 - .3, s * 3.3 + .3, -1.35, 0, 0, 4.6, S) for s in (-1, 1)]; hop(-3.9, 3.9, -1.4, 0, 4.2, 4.8, S)
    for s in (-1, 1): hop(min(s * 5.2, s * 20.6), max(s * 5.2, s * 20.6), -2.4, 0, 0, .9, G); [khom_hoa(s * (6 + .8 * i), -1.6, 'hong' if i % 3 else 'vang', .9, .9) for i in range(18)]

# ---------------- Cột cờ Hà Nội
def cot_co():
    """Cột cờ Hà Nội: ba tầng đế gạch thu dần, thân bát giác có lỗ thoáng hình quạt, lầu vọng canh."""
    G, V = 'gach_cc', 'vua_nep'; cy = 21.25
    D = [(21.25, 0, 3.1), (13.5, 3.1, 6.8), (6.4, 6.8, 11.9)]
    for k, (h, z0, z1) in enumerate(D):
        def mat(i, L):
            C = [dict(x=0, z=z0 + .1, w=1.7, h=2.7, kieu='toi', day=1.2, vien=V, b=.28, p=.12, chan=False)] if k == 1 or (k == 2 and i == 0) else []; mat_dung([(-L - .35, z0), (L + .35, z0), (L, z1), (-L, z1)], C, G, .6)
            hop(-L - .12, L + .12, -.16, .1, z1 - .12, z1 + .08, V); n = max(3, round(2 * L / 2.4)); p = 2 * L / n
            for j in range(n + 1): x = -L + p * j; hop(x - .22, x + .22, -.14, .30, z1, z1 + 1.12, G)
            for j in range(n):                    # lan can gạch hoa thủng
                a = -L + p * j + .22; b_ = a + p - .44; hop(a, b_, 0, .2, z1, z1 + .22, G); hop(a - .1, b_ + .1, -.05, .25, z1 + .90, z1 + 1.05, V); q = max(2, round((b_ - a) / .42)); [thanh((a + (b_ - a) * (u + e) / q, .1, z1 + .22), (a + (b_ - a) * (u + 1 - e) / q, .1, z1 + .90), .07, .12, G) for u in range(q) for e in (0, 1)]
        bon(0, cy, h, h, mat); hop(-h + .02, h - .02, cy - h + .02, cy + h - .02, z1 - .1, z1 + .02, 'gach_bt')
    for z0, z1, h, b_ in ((3.1, 6.8, 13.5, 11), (0, 3.1, 21.25, 0)): [hop(-2, 2, cy - h - .34 * (n_ + 1), cy - h, z0 + (z1 - z0) * (10 - n_ - 1) / 10 - .02 if n_ < 9 else z0, z0 + (z1 - z0) * (10 - n_) / 10, 'gach_bt') for n_ in range(10)] if b_ == 0 else [hop(2.6 + .32 * n_, 2.6 + .32 * (n_ + 1), cy - h - 1.7, cy - h, z0, z1 - (z1 - z0) * n_ / 12, G) for n_ in range(12)]
    r0, r1, z0, z1 = 2.95, 2.25, 11.9, 30.1
    for i in range(8):                            # thân bát giác
        t = PI / 8 + PI / 4 * i; r = lambda z: r0 + (r1 - r0) * (z - z0) / (z1 - z0); f = math.tan(PI / 8); g = math.degrees(t) + 90; a = math.atan2(r0 - r1, z1 - z0)
        q = lambda e, z, d=0: ((r(z) + d) * C_(t) - e * S_(t), cy + (r(z) + d) * S_(t) + e * C_(t), z); khoi([q(-r(z0) * f, z0), q(r(z0) * f, z0), q(r(z1) * f, z1), q(-r(z1) * f, z1)], [(0, 1, 2, 3)], G); e = r0 * f; thanh(q(r0 * f, z0, .03), q(r1 * f, z1, .03), .24, .24, G, 6)
        for j in range(6):                        # lỗ thoáng hình quạt
            z = z0 + 2.4 + 2.75 * j; B = [(.42 * C_(u), .42 * S_(u)) for u in [PI * (.14 + .72 * v / 8) for v in range(9)]] + [(.12 * C_(u), .12 * S_(u)) for u in (PI * .86, PI * .14)]; P = [q(x, z + y - .25, .015) for x, y in B]; khoi(P, [tuple(range(len(P)))], 'toi_'); C = [q(x * 1.16, z + y * 1.16 - .27, .05) for x, y in B]; [thanh(C[u], C[(u + 1) % len(C)], .06, .08, V) for u in range(len(C))]
    for z, d, h in ((11.9, .35, .3), (29.9, .32, .3), (30.2, .55, .22), (32.9, .30, .2)): tien(0, cy, [(r_ / C_(PI / 8) + d, z_) for r_, z_ in ((r0 if z < 20 else r1 * (.72 if z > 31 else 1), z), (r0 if z < 20 else r1 * (.72 if z > 31 else 1), z + h))], V, 8, PI / 8 + PI / 8 - PI / 8)
    for i in range(8):                            # lầu vọng canh tám cửa
        t = PI / 4 * i; u = 1.62
        with khung(u * C_(t + PI / 8), cy + u * S_(t + PI / 8), math.degrees(t + PI / 8) + 90): L = u * math.tan(PI / 8); mat_dung((-L, L, 30.4, 33.0), [dict(x=0, z=30.7, w=.78, h=1.7, kieu='toi', day=.3, vien=V, b=.08, chan=False)], G, .3)
    tien(0, cy, [(2.1, 33.1), (1.7, 33.3), (.42, 34.1), (.40, 34.6)], V, 8, PI / 8); tru(0, cy, .16, 34.4, 41.2, 'thep_t', 12); sao_co(.15, cy, 41.0, 6.2)

# ---------------- Khuê Văn Các
def _tuong_gach(x0, x1, y, h, m='gach_cc'): hop(x0, x1, y - .25, y + .25, 0, h, m); hop(x0, x1, y - .36, y + .36, h, h + .12, 'vua_nep'); n = 7; khoi([(x, y + s * .42, h + .12) for x in (x0, x1) for s in (-1, 1)] + [(x0, y, h + .48), (x1, y, h + .48)], [(0, 2, 5, 4), (3, 1, 4, 5), (1, 0, 4), (2, 3, 5)], 'ngoi_ta')
def khue_van_cac():
    """Khuê Văn Các: bốn trụ gạch vuông, gác gỗ son có bốn cửa tròn tỏa tia, mái ngói hai tầng tám góc."""
    V, S = 'voi_cu', 'son_do'; cy = 3.15; a = 2.6
    hop(-4.3, 4.3, -1.2, 7.5, 0, .25, 'da_hoa'); hop(-3.7, 3.7, -.6, 6.9, .25, .55, 'da_hoa')
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * a, cy + sy * a; hop(x - .62, x + .62, y - .62, y + .62, .55, .90, V); hop(x - .52, x + .52, y - .52, y + .52, .90, 4.0, V); hop(x - .60, x + .60, y - .60, y + .60, 4.0, 4.2, V)
            for g in range(4):
                with khung(x, y, 90 * g): [hop(p, q, -.55, -.5, z0, z1, V) for p, q, z0, z1 in ((-.42, .42, 1.1, 1.17), (-.42, .42, 3.72, 3.79), (-.42, -.36, 1.1, 3.79), (.36, .42, 1.1, 3.79))]; [phu_dieu(0, z, .62, .8, V, -.52) for z in (1.75, 2.45, 3.15)]
    b_ = 3.05; hop(-b_, b_, cy - b_, cy + b_, 4.2, 4.42, S); bon(0, cy, b_, b_, lambda i, L: (hop(-L, L, -.06, .12, 4.05, 4.45, S), hop(-L, L, -.02, .06, 5.15, 5.23, S), hop(-L, L, -.02, .06, 4.60, 4.66, S), [hop(x - .03, x + .03, -.02, .05, 4.42, 5.2, S) for x in [-L + .22 * j for j in range(int(2 * L / .22) + 1)]], [hop(x - .07, x + .07, -.05, .10, 4.42, 5.38, S) for x in (-L, -L / 3, L / 3, L)]))
    c_ = 2.15; ch = 'go_son'
    def gac(i, L):
        R = 1.02; zc = 5.72; O = [(R * C_(2 * PI * j / 36), zc + R * S_(2 * PI * j / 36)) for j in range(36)]; mat_dung((-L, L, 4.42, 7.05), [dict(x=0, z=0, w=0, h=0, P=O, kieu='ho', day=.10)], S, .1); vanh_dung(0, zc, R, R + .12, -.05, .12, ch, n=36); vanh_dung(0, zc, .30, .38, 0, .07, ch, n=24)
        [thanh((.36 * C_(t), .035, zc + .36 * S_(t)), (R * C_(t), .035, zc + R * S_(t)), .045, .05, ch) for t in [2 * PI * j / 16 for j in range(16)]]; [hop(s * L - .12, s * L + .12, -.10, .14, 4.42, 7.05, ch) for s in (-1, 1)]; [hop(-L, L, -.05, .05, z, z + .14, ch) for z in (4.42, 6.86)]; [hop(s * 1.62 - .02, s * 1.62 + .02, -.03, .02, 4.6, 6.86, ch) for s in (-1, 1)]
    bon(0, cy, c_, c_, gac)
    for sx in (-1, 1):
        for sy in (-1, 1): thanh((sx * 2.1, cy + sy * 2.1, 6.5), (sx * 3.1, cy + sy * 3.1, 7.0), .10, .18, ch)
    q = 3.35; mai_vong(0, cy, q, 1.75, 6.98, 7.75, 'ngoi_ta', .42); bon(0, cy, 1.72, 1.72, lambda i, L: (hop(-L, L, 0, .1, 7.5, 8.35, S), [hop(-L + 2 * L * j / 6 - .02, -L + 2 * L * j / 6 + .02, -.03, 0, 7.75, 8.3, ch) for j in range(7)]))
    A, B = mai_vn(-2.55, 2.55, cy - 2.2, cy + 2.2, 8.25, 1.65, 'ngoi_ta', ho=.62, nhac=.42, R=1.6, buoc=.22, nep='vua_nep'); luong_long(A, B, A[2] + .36, .055, 'vua_nep')
    bac_thang(-1.7, 1.7, -1.2, 2, .25, 'da_hoa', .34); lt(cn(-2.05, 2.05, .8, 5.5), .55, .56, 'gach_bt')
def mai_vong(cx, cy, r0, r1, z0, z1, m, nhac=.4, buoc=.22, sx=1.0):
    """Mái vòng tầng dưới bốn phía, từ nửa cạnh r0 (diềm) lên r1 (chân tầng trên), bốn góc hếch."""
    for g in range(4):
        with khung(cx, cy, 90 * g):
            n = max(6, round(2 * r0 / buoc)); V, U = [], []; N = 6
            for i in range(n):
                for e, nn in ((0, 0), (.3, 0), (.4, .045), (.6, .045), (.7, 0), (1, 0)):
                    u = -r0 + 2 * r0 * (i + e) / n; vm = min(1, (r0 - abs(u)) / (r0 - r1))
                    for j in range(N): v = vm * j / (N - 1); y = -(r0 - (r0 - r1) * v); k = max(0, 1 - math.hypot(r0 - abs(u), r0 + y) / (r0 * .5)); z = z0 + (z1 - z0) * (.6 * v + .4 * v * v) + nhac * k ** 2.2; V.append((u, y, z + nn)); U.append((u, y, z - .09))
            C = 6 * n; F = [(i * N + j, (i + 1) * N + j, (i + 1) * N + j + 1, i * N + j + 1) for i in range(C - 1) for j in range(N - 1)]; khoi(V, F, m); khoi(U, [f[::-1] for f in F], 'go_son'); khoi([p for i in range(C) for p in (V[i * N], U[i * N])], [(2 * i + 2, 2 * i + 3, 2 * i + 1, 2 * i) for i in range(C - 1)], m)
            P = []
            for j in range(7): v = j / 6; q = r0 - (r0 - r1) * v; k = max(0, 1 - math.hypot(r0 - q, r0 - q) / (r0 * .5)); P.append((q, -q, z0 + (z1 - z0) * (.6 * v + .4 * v * v) + nhac * k ** 2.2 + .07))
            ong(P, .085, .085, 'vua_nep', 7); p = Vector(P[0]); d = Vector((.707, -.707, 0)); ong([p, p + d * .2 + Vector((0, 0, .12)), p + d * .34 + Vector((0, 0, .34)), p + d * .28 + Vector((0, 0, .56)), p + d * .12 + Vector((0, 0, .58))], .075, .025, 'vua_nep', 6)

# ---------------- Chùa Một Cột
def mot_cot():
    """Chùa Một Cột (Liên Hoa Đài): lầu gỗ vuông 3 m đặt trên một cột đá đường kính 1,2 m giữa hồ sen."""
    W, V = 'go_cu', 'voi_cu'; cy = 2.6; zs = 4.0; m0 = -.9                 # mặt nước hồ
    for z0, z1, r in ((m0 - .5, 1.5, .62), (1.5, zs - .3, .60)): tien(0, cy, [(r, z0), (r, z1)], 'granit_s', 32)
    tien(0, cy, [(.64, 1.46), (.66, 1.5), (.64, 1.54)], 'granit_s', 32); q = 2.0
    for i in range(8):                            # tám thanh chống cong như cuống sen
        t = PI / 4 * i + 0; r = q * (1.32 if i % 2 else 1.0); ong([(.55 * C_(t), cy + .55 * S_(t), 1.75), (.9 * C_(t), cy + .9 * S_(t), 2.25), (r * .75 * C_(t), cy + r * .75 * S_(t), 3.0), (r * C_(t), cy + r * S_(t), 3.72)], .13, .11, W, 8)
    for s in (-1, 0, 1): hop(-2.25, 2.25, cy + s * 1.45 - .12, cy + s * 1.45 + .12, 3.50, 3.76, W); hop(s * 1.45 - .12, s * 1.45 + .12, cy - 2.25, cy + 2.25, 3.72, 3.95, W)
    hop(-2.3, 2.3, cy - 2.3, cy + 2.3, 3.93, 4.06, W)
    def lan(i, L):
        for a, b_ in (((-L, -.75), (.75, L)) if i == 0 else ((-L, L),)): [hop(a, b_, -.03, .03, z, z + .06, W) for z in (4.22, 4.62)]; [hop(x - .02, x + .02, -.02, .02, 4.06, 4.62, W) for x in [a + (b_ - a) * j / max(1, round((b_ - a) / .14)) for j in range(max(1, round((b_ - a) / .14)) + 1)]]
        [hop(s * L - .06, s * L + .06, -.06, .06, 4.06, 4.80, W) for s in (-1, 1)]
    bon(0, cy, 2.2, 2.2, lan); a = 1.5
    for sx in (-1, 1):
        for sy in (-1, 1): tien(sx * a, cy + sy * a, [(.13, 4.06), (.12, 6.55)], W, 14); thanh((sx * a, cy + sy * a, 6.0), (sx * 2.5, cy + sy * 2.5, 6.42), .10, .14, W)
    def vach(i, L):
        if i == 0: [hop(s * 1.12 - .33, s * 1.12 + .33, .02, .08, 4.1, 6.3, W) for s in (-1, 1)]; [[hop(s * 1.12 - .28, s * 1.12 + .28, 0, .02, z, z + .04, 'go_son') for z in (4.7, 5.3, 5.9)] for s in (-1, 1)]
        else: hop(-L, L, .02, .08, 4.1, 6.3, W); [hop(-L + 2 * L * j / 8 - .02, -L + 2 * L * j / 8 + .02, 0, .03, 4.1, 6.3, 'go_son') for j in range(9)]
        hop(-L, L, -.05, .12, 6.28, 6.52, W); hop(-L, L, -.03, .09, 4.06, 4.2, W)
    bon(0, cy, a, a, vach); hop(-.55, .55, cy + .5, cy + 1.3, 4.06, 4.9, 'son_do'); hop(-.6, .6, cy + 1.15, cy + 1.32, 4.9, 6.1, 'da_vang_kim'); bau(0, cy + .85, 5.2, .22, .18, .34, 'da_vang_kim', 14, 8); bau(0, cy + .85, 5.62, .12, .12, .14, 'da_vang_kim', 12, 8)
    A, B = mai_vn(-2.75, 2.75, cy - 2.75, cy + 2.75, 6.45, 2.35, 'ngoi_ta', ho=.55, nhac=.60, R=2.2, buoc=.21, tran=W); luong_long(A, B, A[2] + .36, .075, 'vua_nep')
    n = 13; y0 = cy - 2.3; r = .30                # thang gạch, tường chắn vôi trắng
    for i in range(n): hop(-.72, .72, y0 - r * (n - i), y0 - r * (n - i - 1) + .02, m0 if i > 3 else 0, zs * (i + 1) / n, 'gach_bt')
    y9 = y0 - r * n
    for s in (-1, 1): ban_nghieng(s * .92, y9 - .25, y0 + .02, .95, zs + .95, V, 1.5, m0); [hop(s * .92 - .22, s * .92 + .22, y - .22, y + .22, 0 if y < y0 - 2 else 2.6, z, V) for y, z in ((y9 - .25, 1.55), (y0 - .15, zs + 1.25))]; [tien(s * .92, y, [(.10, z), (.20, z + .12), (.22, z + .28), (.12, z + .45), (.03, z + .55)], V, 12) for y, z in ((y9 - .25, 1.55), (y0 - .15, zs + 1.25))]
    M['da_vang_kim'] = vl('da_vang_kim', (.72, .46, .11), .3, .8)
def ban_nghieng(x, y0, y1, z0, z1, m, cao, day):
    """Tường chắn thang: đỉnh dốc từ (y0, z0) lên (y1, z1)."""
    khoi([(x + s * .14, y, z) for s in (-1, 1) for y, z in ((y0, 0), (y1, 0), (y1, z1), (y0, z0))], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 4, 7, 3), (3, 7, 6, 2), (1, 2, 6, 5)], m); thanh((x, y0, z0 + .05), (x, y1, z1 + .05), .36, .12, m)

# ---------------- Tháp Rùa
def thap_rua():
    """Tháp Rùa giữa hồ Gươm: ba tầng thu dần, cửa vòm nhọn kiểu gothic, tầng đỉnh như vọng lâu mái cong."""
    V = 'reu_vua'; M['reu_vua'] = nhieu('reu_vua', (.17, .165, .135), (.66, .64, .57), 2.3, .95); cy = 2.3
    def tang(hw, hd, z0, z1, nx, ny, w, hc, ma):
        def mat(i, L): k = nx if i % 2 == 0 else ny; mat_dung((-L, L, z0, z1), [dict(x=-L + 2 * L * (j + .5) / k, z=z0 + .35, w=w, h=hc, vom=1.45, kieu='ho', day=.35, vien=V, b=.10, p=.05, chan=False) for j in range(k)], V, .35); [hop(x - .14, x + .14, -.10, .02, z0, z1 - .2, V) for x in [-L + .12 + (2 * L - .24) * j / k for j in range(k + 1)]]
        bon(0, cy, hw, hd, mat); P = cn(-hw, hw, cy - hd, cy + hd); phao(P, co_phao(z1 - .25, .42, .28), V); hop(-hw + .02, hw - .02, cy - hd + .02, cy + hd - .02, z1 - .04, z1 + .15, V); hop(-hw + .9, hw - .9, cy - hd + .8, cy + hd - .8, z0, z1, 'toi_') if ma else None
    hop(-4.2, 4.2, cy - 3.3, cy + 3.3, -.1, .45, V); hop(-3.7, 3.7, cy - 2.8, cy + 2.8, .45, .8, V)
    tang(3.14, 2.27, .8, 3.55, 3, 2, 1.30, 2.05, False); tang(2.4, 1.83, 3.7, 6.0, 3, 2, .98, 1.65, False); bon(0, cy, 3.1, 2.25, lambda i, L: [hop(e * L - .14, e * L + .14, -.14, .14, 3.7, 4.35, V) for e in (-1, 1)])
    a = 1.34; bon(0, cy, a, a * .82, lambda i, L: (mat_dung((-L, L, 6.1, 7.55), [dict(x=0, z=0, w=0, h=0, P=[(.33 * C_(2 * PI * j / 20), 6.9 + .33 * S_(2 * PI * j / 20)) for j in range(20)], kieu='toi', day=.2)], V, .2), vanh_dung(0, 6.9, .33, .42, -.05, .02, V, n=20)))
    mai_vong_cn(a + .32, a * .82 + .32, .55, .42, cy, 7.5, 8.05, V); bon(0, cy, .55, .42, lambda i, L: hop(-L, L, 0, .1, 7.9, 8.4, V)); mai_vn(-.85, .85, cy - .68, cy + .68, 8.35, .55, V, ho=1, nhac=.22, R=.6, buoc=.17, nep=V, tran=V, mui=False); tien(0, cy, [(.10, 8.9), (.14, 9.05), (.02, 9.35)], V, 8)
    return
def mai_vong_cn(hw, hd, iw, id_, cy, z0, z1, m):
    A, B = cn(-hw, hw, cy - hd, cy + hd), cn(-iw, iw, cy - id_, cy + id_)
    for i in range(4): j = (i + 1) % 4; mai_phang([(*A[i], z0), (*A[j], z0), (*B[j], z1), (*B[i], z1)], m, .17, .03); ong([(*A[i], z0 + .12), (*[A[i][k] * .8 + B[i][k] * .2 for k in (0, 1)], z0 + .10), (*B[i], z1 + .04)], .05, .05, m, 6)
CT2 = dict(nha_rong=nha_rong, cho_ben_thanh=cho_ben_thanh, ga_ben_thanh=ga_ben_thanh, dinh_doc_lap=dinh_doc_lap, lang_bac=lang_bac, cot_co=cot_co, khue_van_cac=khue_van_cac, mot_cot=mot_cot, thap_rua=thap_rua)
