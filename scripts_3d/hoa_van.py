# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Chi tiết kiến trúc cổ điển và truyền thống: tường có lỗ cửa thật, vòm, phào, cột, lan can con tiện, mái ngói, phù điêu, tượng.
Quy ước: mặt đứng nằm trên mặt phẳng y = 0 của khung hiện hành, nhìn từ phía -y; x chạy ngang, z chạy đứng."""
from mathutils.geometry import tessellate_polygon
from nen3d import *
import nen3d as K_
S_, C_ = math.sin, math.cos
def lo(x, z, w, h, vom=1.0, n=14):
    """Đường viền lỗ cửa: x tâm, z chân, rộng w, cao tổng h. vom=1 vòm bán nguyệt, 0 vuông, giữa 0 và 1 là vòm thoải, trên 1 là vòm nhọn."""
    r = w / 2
    if vom <= 0: return [(x - r, z), (x + r, z), (x + r, z + h), (x - r, z + h)]
    e = r * vom; zc = z + h - e
    if vom > 1:                                  # vòm nhọn: hai cung gặp nhau ở đỉnh
        R = (r * r + e * e) / (2 * r); b_ = math.asin(e / R); k = n // 2; N = [b_ * i / k for i in range(k + 1)]
        return [(x - r, z), (x + r, z)] + [(x + r - R + R * C_(t), zc + R * S_(t)) for t in N] + [(x - r + R - R * C_(t), zc + R * S_(t)) for t in N[::-1][1:]]
    R = (r * r + e * e) / (2 * e); a = math.asin(min(1, r / R))
    return [(x - r, z), (x + r, z)] + [(x + R * S_(t), zc + e - R + R * C_(t)) for t in [a - 2 * a * i / n for i in range(n + 1)]]
def tam(P, HO, y, m, nguoc=False):
    """Tấm phẳng đa giác P = [(x, z)] có các lỗ HO, đặt tại y, mặt quay về -y."""
    L = [P] + list(HO); Q = [p for q in L for p in q]; F = []
    for a, b_, c_ in tessellate_polygon([[Vector((x, z, 0)) for x, z in q] for q in L]):
        (x0, z0), (x1, z1), (x2, z2) = Q[a], Q[b_], Q[c_]; s = (x1 - x0) * (z2 - z0) - (x2 - x0) * (z1 - z0); F.append((a, b_, c_) if (s > 0) != nguoc else (a, c_, b_))
    khoi([(x, y, z) for x, z in Q], F, m)
def thanh_lo(P, y0, y1, m):
    """Mặt trong của lỗ, từ y0 đến y1."""
    n = len(P); khoi([(x, y, z) for y in (y0, y1) for x, z in P], [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], m)
def ban(P, y0, y1, m):
    """Tấm dày đứng theo đa giác lồi P = [(x, z)] ngược chiều kim đồng hồ, từ y0 (mặt trước) đến y1."""
    n = len(P); tam(P, [], y0, m); khoi([(x, y, z) for y in (y0, y1) for x, z in P], [((i + 1) % n, n + (i + 1) % n, n + i, i) for i in range(n)], m)
def vien(x, z, w, h, vom=1.0, b=.22, p=.08, m='trang', chan=False, n=14):
    """Gờ viền quanh lỗ cửa, rộng b, nhô p."""
    A, B = lo(x, z, w, h, vom, n), lo(x, z, w + 2 * b, h + b, vom, n); A = A[1:] + A[:1]; B = B[1:] + B[:1]; k = len(A); V = [(u, y, v) for y, L in ((-p, A), (-p, B), (.01, A), (.01, B)) for u, v in L]; F = []
    for i in range(k - 1): F += [(i, k + i, k + i + 1, i + 1)[::1], (k + i, 3 * k + i, 3 * k + i + 1, k + i + 1), (i + 1, 2 * k + i + 1, 2 * k + i, i)]
    khoi(V, F, m)
    if chan: hop(x - w / 2 - b - .1, x + w / 2 + b + .1, -p - .10, .01, z - .16, z, m)
def _rong(P, z):
    """Khoảng x của lỗ P tại cao z."""
    X = []
    for (a, b_), (c_, d) in zip(P, P[1:] + P[:1]):
        if (b_ > z) != (d > z): X.append(a + (z - b_) * (c_ - a) / (d - b_))
    return (min(X), max(X)) if X else None
def chop(x, z, w, h, vom, y, m='chop', mo=0):
    """Cửa chớp gỗ hai cánh nằm trong lỗ tại y: khung, đố giữa và từng nan nghiêng."""
    P = lo(x, z, w - .02, h - .01, vom); V, F = [], []; k = .09; t = z + .16
    while t < z + h - .10:
        q = _rong(P, t)
        if q and q[1] - q[0] > .25:
            for a, b_ in ((q[0] + k, x - k / 2), (x + k / 2, q[1] - k)):
                if b_ - a > .05: i = len(V); V += [(a, y - .005, t), (b_, y - .005, t), (b_, y + .035, t + .055), (a, y + .035, t + .055)]; F.append((i, i + 1, i + 2, i + 3))
        t += .078
    khoi(V, F, m); tam(P, [], y + .05, m + '_dam'); hop(x - k / 2, x + k / 2, y - .025, y + .04, z, z + h - .02, m); hop(x - w / 2, x + w / 2, y - .02, y + .04, z + h * .47, z + h * .47 + .10, m); hop(x - w / 2, x + w / 2, y - .02, y + .04, z, z + .13, m); vien_trong(P, y, k, m)
def vien_trong(P, y, k, m):
    n = len(P); cx = sum(p[0] for p in P) / n; cz = sum(p[1] for p in P) / n; Q = []
    for i in range(n):
        a, b_, c_ = P[i - 1], P[i], P[(i + 1) % n]; d1 = Vector((b_[0] - a[0], b_[1] - a[1])); d2 = Vector((c_[0] - b_[0], c_[1] - b_[1])); d1 = d1.normalized() if d1.length > 1e-6 else d2.normalized(); d2 = d2.normalized() if d2.length > 1e-6 else d1; q = Vector((-d1.y - d2.y, d1.x + d2.x)); q = q / max(q.length_squared / 2, .3) * k; Q.append((b_[0] + q.x, b_[1] + q.y))
    khoi([(x, yy, z) for yy, L in ((y - .02, P), (y - .02, Q), (y + .04, Q)) for x, z in L], [q for i in range(n) for j in [(i + 1) % n] for q in ((i, j, n + j, n + i), (n + i, n + j, 2 * n + j, 2 * n + i))], m)
def kinh_do(x, z, w, h, vom, y, m='khung_kinh', nx=2, nz=3, kinh='kinh_co'):
    """Cửa kính có đố: khung viền, đố đứng, đố ngang."""
    P = lo(x, z, w - .02, h - .01, vom); tam(P, [], y + .03, kinh); vien_trong(P, y, .08, m)
    for i in range(1, nx):
        u = x - w / 2 + w * i / nx; e = w / 2 * vom; t = z + h - e + (math.sqrt(max(0, 1 - ((u - x) / (w / 2)) ** 2)) * e if e else 0); hop(u - .025, u + .025, y - .01, y + .03, z, t - .03, m)
    for j in range(1, nz): t = z + (h - w / 2 * vom) * j / (nz - (0 if vom else 0)); q = _rong(P, t); q and hop(q[0], q[1], y - .012, y + .03, t - .025, t + .025, m)
def mat_dung(P, CUA, m, day=.38, m_trong=None):
    """Mặt tường P (đa giác hoặc (x0, x1, z0, z1)) với các cửa CUA = [dict(x, z, w, h, vom, kieu, vien, b, p)]. kieu: chop, kinh, toi, ho."""
    P = [(P[0], P[2]), (P[1], P[2]), (P[1], P[3]), (P[0], P[3])] if len(P) == 4 and not isinstance(P[0], tuple) else P; H = []
    for q in CUA:
        x, z, w, h, v = q['x'], q['z'], q['w'], q['h'], q.get('vom', 1.0); L = q.get('P') or lo(x, z, w, h, v, q.get('n', 14)); H.append(L); d = q.get('day', day); thanh_lo(L, 0, d, q.get('m_trong', m_trong or m)); k = q.get('kieu', 'chop')
        if k == 'chop': chop(x, z, w, h, v, d - .16, q.get('go', 'chop'))
        elif k == 'kinh': kinh_do(x, z, w, h, v, d - .12, nx=q.get('nx', 2), nz=q.get('nz', 3), m=q.get('mk', 'khung_kinh'))
        elif k == 'toi': tam(L, [], d, 'toi_')
        if q.get('vien'): vien(x, z, w, h, v, q.get('b', .2), q.get('p', .07), q['vien'], q.get('chan', True))
    tam(P, H, 0, m)
def phao(P, TD, m, kin=True):
    """Chạy phào theo mặt bằng P (ngược chiều kim đồng hồ), góc cắt mòi đúng. TD = [(nhô ra, cao độ)] từ dưới lên."""
    n = len(P); V = []; k = len(TD)
    for i in range(n):
        a, b_, c_ = (Vector(P[i - 1]) if kin or i else None), Vector(P[i]), (Vector(P[(i + 1) % n]) if kin or i < n - 1 else None); d1 = (b_ - a).normalized() if a else None; d2 = (c_ - b_).normalized() if c_ else None; d1 = d1 or d2; d2 = d2 or d1; q = Vector((d1.y + d2.y, -d1.x - d2.x)); q = q / max(q.length_squared / 2, .15); V += [(b_.x + q.x * r, b_.y + q.y * r, z) for r, z in TD]
    khoi(V, [(i * k + j, ((i + 1) % n) * k + j, ((i + 1) % n) * k + j + 1, i * k + j + 1) for i in range(n if kin else n - 1) for j in range(k - 1)], m)
    if not kin: khoi(V[:k] + [(P[0][0], P[0][1], TD[-1][1]), (P[0][0], P[0][1], TD[0][1])], [tuple(range(k + 1, -1, -1))], m); khoi(V[-k:] + [(P[-1][0], P[-1][1], TD[-1][1]), (P[-1][0], P[-1][1], TD[0][1])], [tuple(range(k + 2))], m)
def go_(z, h, ra): return [(0, z), (ra, z), (ra, z + h), (0, z + h)]
def co_phao(z, h, ra):
    """Tiết diện phào mái kiểu cổ điển, cao h, nhô ra."""
    return [(0, z), (ra * .12, z), (ra * .12, z + h * .18), (ra * .28, z + h * .22), (ra * .34, z + h * .40), (ra * .72, z + h * .46), (ra * .72, z + h * .66), (ra * .80, z + h * .70), (ra * .92, z + h * .80), (ra, z + h * .92), (ra, z + h), (0, z + h)]
def day_con(p, q, z, h, w, ra, m, buoc=.5, y=0):
    """Hàng con sơn, răng cưa dưới phào, chạy từ x = p đến q."""
    n = max(1, round((q - p) / buoc))
    for i in range(n + 1): x = p + (q - p) * i / n; hop(x - w / 2, x + w / 2, y - ra, y + .01, z, z + h, m)
def tien(x, y, TD, m, n=12, goc=0, k=(1, 1)):
    """Khối tròn xoay TD = [(bán kính, cao độ)]."""
    V = [(x + r * k[0] * C_(goc + 2 * PI * i / n), y + r * k[1] * S_(goc + 2 * PI * i / n), z) for r, z in TD for i in range(n)]; t = len(TD); khoi(V, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(t - 1) for i in range(n)] + [tuple(range(n - 1, -1, -1)), tuple((t - 1) * n + i for i in range(n))], m)
def bau(x, y, z, rx, ry, rz, m, n=10, k=6): tien(x, y, [(max(.02, S_(PI * i / k)), z - rz * C_(PI * i / k)) for i in range(k + 1)], m, n, k=(rx, ry))
def cot(x, y, z0, z1, r, m, dau='corinth', ranh=False):
    """Cột cổ điển: bệ vuông, gờ đáy, thân thon, đầu cột."""
    H = z1 - z0; hop(x - r * 1.4, x + r * 1.4, y - r * 1.4, y + r * 1.4, z0, z0 + r * .5, m); hd = r * (2.2 if dau == 'corinth' else .9); a, b_ = z0 + r * .5, z1 - hd
    tien(x, y, [(r * 1.34, a), (r * 1.38, a + r * .15), (r * 1.34, a + r * .3), (r * 1.14, a + r * .36), (r * 1.22, a + r * .5), (r * 1.02, a + r * .6)] + [(r * (1 - .15 * t ** 1.8), a + r * .6 + (b_ - a - r * .7) * t) for t in (0, .33, .6, .8, 1)] + [(r * .95, b_ - r * .08), (r * .95, b_)], m, 20)
    if dau == 'corinth':
        tien(x, y, [(r * .86, b_), (r * .90, b_ + hd * .5), (r * 1.18, b_ + hd * .86)], m, 16)
        for t, k, rr in ((.06, 8, .92), (.38, 8, 1.0)):
            for i in range(k): g = 2 * PI * (i + (.5 if t > .1 else 0)) / k; bau(x + C_(g) * r * rr, y + S_(g) * r * rr, b_ + hd * (t + .20), r * .17, r * .17, hd * .22, m, 6, 4); bau(x + C_(g) * r * (rr + .16), y + S_(g) * r * (rr + .16), b_ + hd * (t + .37), r * .15, r * .15, hd * .05, m, 6, 4)
        for i in range(4): g = PI / 4 + PI / 2 * i; bau(x + C_(g) * r * 1.24, y + S_(g) * r * 1.24, b_ + hd * .78, r * .22, r * .22, r * .24, m, 8, 4)
    else: tien(x, y, [(r * .9, b_), (r * 1.2, b_ + hd * .55)], m, 20)
    hop(x - r * 1.28, x + r * 1.28, y - r * 1.28, y + r * 1.28, z1 - hd * .13, z1, m)
def tru_ap(x, z0, z1, w, p, m, dau=.35):
    """Trụ áp tường: bệ, thân, đầu trụ."""
    hop(x - w / 2 - .06, x + w / 2 + .06, -p - .06, .01, z0, z0 + dau, m); hop(x - w / 2, x + w / 2, -p, .01, z0 + dau, z1 - dau, m)
    for t, e in ((0, .05), (.35, .02), (.62, .10)): hop(x - w / 2 - e, x + w / 2 + e, -p - e, .01, z1 - dau + dau * t, z1 - dau + dau * min(1, t + .38), m)
def con_tien(h, m):
    t = f'ct_{round(h * 100)}_{m}'
    if t not in _CT:
        r = .085; TD = [(r, 0), (r, h * .08), (r * .55, h * .11), (r * .62, h * .16), (r * 1.0, h * .32), (r * .92, h * .42), (r * .45, h * .70), (r * .42, h * .80), (r * .7, h * .84), (r * .5, h * .88), (r, h * .92), (r, h)]; n = 8; me = bpy.data.meshes.new(t); me.from_pydata([(a * C_(2 * PI * i / n), a * S_(2 * PI * i / n), z) for a, z in TD for i in range(n)], [], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(TD) - 1) for i in range(n)]); [me.materials.append(M[m])]; [setattr(q, 'use_smooth', True) for q in me.polygons]; _CT[t] = me
    return _CT[t]
_CT = {}
def lan_can(p, q, z, h=.95, m='trang', tru=True, buoc=.26, nhip=2.6):
    """Lan can con tiện từ p đến q (mặt bằng), chân tại z."""
    for t, me in list(_CT.items()):
        try: me.name
        except ReferenceError: del _CT[t]
    p, q = Vector(p), Vector(q); d = q - p; L = d.length; k = max(1, round(L / nhip)); g = math.degrees(math.atan2(d.y, d.x))
    with khung(p.x, p.y, g):
        hop(0, L, -.13, .13, z, z + .12, m); hop(0, L, -.15, .15, z + h - .14, z + h, m)
        for i in range(k):
            a, b_ = L * i / k + (.17 if tru else 0), L * (i + 1) / k - (.17 if tru else 0); n = max(1, round((b_ - a) / buoc))
            for j in range(n): dat(con_tien(h - .26, m), a + (b_ - a) * (j + .5) / n, 0, z + .12)
        if tru: [hop(L * i / k - .19, L * i / k + .19, -.19, .19, z, z + h + .05, m) for i in range(k + 1)]
def ong(P, r0, r1, m, n=6):
    """Ống mềm qua các điểm 3D, bán kính r0 đến r1."""
    P = [Vector(p) for p in P]; k = len(P); V = []; x0 = Vector((0, 1, 0))
    for i, p in enumerate(P):
        d = (P[min(i + 1, k - 1)] - P[max(i - 1, 0)]).normalized(); a = x0 - d * x0.dot(d); a = a.normalized() if a.length > .05 else d.orthogonal().normalized(); b_ = d.cross(a); r = r0 + (r1 - r0) * i / (k - 1); V += [p + a * r * C_(2 * PI * j / n) + b_ * r * S_(2 * PI * j / n) for j in range(n)]
    khoi(V, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k - 1) for j in range(n)] + [tuple(range(n - 1, -1, -1)), tuple((k - 1) * n + j for j in range(n))], m)
def cuon(x, z, r, m, chieu=1, goc=0, y=-.05, day=.16):
    """Một cuộn lá xoắn ốc."""
    ong([(x + chieu * r * (1 - .78 * t) * C_(goc + 7.2 * t), y - .02 * S_(3 * t), z + r * (1 - .78 * t) * S_(goc + 7.2 * t)) for t in [i / 13 for i in range(14)]], r * day * 1.25, r * day * .7, m, 5); bau(x, y, z, r * .22, r * .16, r * .22, m, 6, 4)
def phu_dieu(x, z, w, h, m='trang', y=-.02):
    """Mảng phù điêu đối xứng: khiên giữa, vỏ sò trên đỉnh, cuộn lá và dây hoa hai bên."""
    bau(x, y, z, w * .15, min(.16, w * .09), h * .30, m, 14, 8); [bau(x + w * .11 * C_(g), y - .04, z + h * .36 + h * .13 * S_(g), w * .032, w * .035, h * .10, m, 6, 4) for g in [PI * i / 6 for i in range(7)]]
    r = min(w, h) * .17
    for s in (-1, 1):
        cuon(x + s * w * .25, z + h * .16, r, m, s, PI * .9, y - .03); cuon(x + s * w * .28, z - h * .16, r * .85, m, s, -PI * .7, y - .03); cuon(x + s * w * .42, z + h * .02, r * .6, m, s, 2.2, y - .02)
        for i in range(6): t = i / 5; bau(x + s * w * (.10 + .34 * t), y - .03, z - h * (.30 + .10 * S_(PI * t)), r * .28, r * .26, r * .28, m, 6, 4)
def vong_hoa(x0, x1, z, sa, m, y=-.03, r=.07):
    """Dây hoa rủ giữa hai điểm."""
    n = max(6, int((x1 - x0) / r / 1.3)); [bau(x0 + (x1 - x0) * i / n, y - r * .4, z - sa * (1 - (2 * i / n - 1) ** 2), r * (.7 + .5 * S_(PI * i / n)), r, r * (.8 + .5 * S_(PI * i / n)), m, 6, 4) for i in range(n + 1)]
def tuong_nguoi(x, y, z, h, m, tay='chap', goc=0, canh=False):
    """Tượng người mặc áo choàng nhiều nếp, cao h. tay: chap (ôm trước ngực), do (đỡ dầm), xuoi, dang."""
    with khung(x, y, goc, z):
        n = 34; T = [(0, .150, .125), (.03, .152, .128), (.15, .128, .108), (.30, .118, .098), (.45, .115, .092), (.54, .112, .088), (.62, .100, .078), (.70, .112, .080), (.775, .122, .076), (.81, .100, .064), (.835, .046, .044), (.86, .034, .036)]; V = []
        for t, a, b_ in T:
            f = max(0, 1 - t / .72) * .10 + .02
            for i in range(n): g = 2 * PI * i / n; e = 1 + f * S_(g * 9 + t * 5) + f * .5 * S_(g * 5 - t * 7 + 1); V.append((a * h * e * C_(g), b_ * h * e * S_(g), t * h))
        k = len(T); khoi(V, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)] + [tuple((k - 1) * n + i for i in range(n))], m); bau(0, -.008 * h, h * .925, .046 * h, .056 * h, .072 * h, m, 14, 9); bau(0, .012 * h, h * .935, .055 * h, .058 * h, .070 * h, m, 14, 8); bau(0, -.064 * h, h * .915, .009 * h, .012 * h, .018 * h, m, 6, 4)
        for s in (-1, 1):
            Q = dict(chap=[(s * .115, 0, .785), (s * .150, -.02, .69), (s * .135, -.07, .62), (s * .05, -.125, .66), (0, -.135, .69)], do=[(s * .115, 0, .785), (s * .175, -.02, .84), (s * .15, -.03, .93), (s * .09, -.02, 1.0)], xuoi=[(s * .115, 0, .785), (s * .150, -.02, .66), (s * .150, -.05, .52), (s * .14, -.07, .47)], dang=[(s * .115, 0, .785), (s * .20, -.05, .80), (s * .30, -.06, .86)])[tay]; ong([tuple(c_ * h for c_ in p) for p in Q], .038 * h, .020 * h, m, 8)
            if canh:
                for j in range(7): u = j / 6; ong([(s * .05 * h, .07 * h, (.74 - .10 * u) * h), (s * (.22 + .10 * (1 - u)) * h, .10 * h, (.92 - .16 * u) * h), (s * (.42 - .10 * u) * h, .11 * h, (1.06 - .50 * u) * h)], .034 * h, .012 * h, m, 5)
        if tay == 'chap': bau(0, -.145 * h, .70 * h, .032 * h, .032 * h, .032 * h, m, 10, 6)
def hang_ngoi(ten, cao=.165, dam=.55):
    """Thêm hàng ngói chồng mí vào vật liệu: mỗi hàng cách nhau `cao` theo chiều đứng, mép dưới có bóng, từng viên đậm nhạt khác nhau."""
    m = M[ten]; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; q = b.inputs['Base Color']
    if not q.links or m.get('hang'): return
    c0 = q.links[0].from_socket; g = N.new('ShaderNodeNewGeometry'); x = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], x.inputs[0]); k = N.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; L.new(x.outputs[2], k.inputs[0]); k.inputs[1].default_value = 1 / cao
    f = N.new('ShaderNodeMath'); f.operation = 'FRACT'; L.new(k.outputs[0], f.inputs[0]); r = N.new('ShaderNodeValToRGB'); L.new(f.outputs[0], r.inputs[0]); e = r.color_ramp.elements; e[0].position, e[0].color = 0, (dam, dam, dam, 1); e[1].position, e[1].color = .16, (.93, .93, .93, 1); t = r.color_ramp.elements.new(1); t.color = (1.04, 1.04, 1.04, 1)
    fl = N.new('ShaderNodeMath'); fl.operation = 'FLOOR'; L.new(k.outputs[0], fl.inputs[0]); v = N.new('ShaderNodeVectorMath'); v.operation = 'SCALE'; L.new(g.outputs['Position'], v.inputs[0]); v.inputs['Scale'].default_value = 4.0; w = N.new('ShaderNodeVectorMath'); w.operation = 'FLOOR'; L.new(v.outputs[0], w.inputs[0]); cb = N.new('ShaderNodeCombineXYZ'); s2 = N.new('ShaderNodeSeparateXYZ'); L.new(w.outputs[0], s2.inputs[0]); L.new(s2.outputs[0], cb.inputs[0]); L.new(s2.outputs[1], cb.inputs[1]); L.new(fl.outputs[0], cb.inputs[2]); wn = N.new('ShaderNodeTexWhiteNoise'); L.new(cb.outputs[0], wn.inputs['Vector']); mr = N.new('ShaderNodeMapRange'); L.new(wn.outputs['Value'], mr.inputs[0]); mr.inputs[3].default_value, mr.inputs[4].default_value = .80, 1.12
    m1 = N.new('ShaderNodeVectorMath'); m1.operation = 'MULTIPLY'; L.new(c0, m1.inputs[0]); L.new(r.outputs[0], m1.inputs[1]); m2 = N.new('ShaderNodeVectorMath'); m2.operation = 'SCALE'; L.new(m1.outputs[0], m2.inputs[0]); L.new(mr.outputs[0], m2.inputs['Scale']); L.new(m2.outputs[0], q); m['hang'] = 1
def mai_phang(Q, m, buoc=.30, cao=.055, song=True):
    """Mặt mái ngói theo đa giác lồi 3D Q, cạnh Q[0]-Q[1] là diềm mái; các hàng ngói ống nổi thật chạy theo dốc."""
    Q = [Vector(q) for q in Q]; u = (Q[1] - Q[0]).normalized(); nn = u.cross(Q[-1] - Q[0]).normalized(); v = nn.cross(u); khoi([tuple(q) for q in Q], [tuple(range(len(Q)))], m)
    if not song: return
    P = [((q - Q[0]).dot(u), (q - Q[0]).dot(v)) for q in Q]; L = max(p[0] for p in P); a0 = min(p[0] for p in P); V, F = [], []; x = a0 + buoc / 2
    while x < L:
        Y = [b_ + (x - a) * (d - b_) / (c_ - a) for (a, b_), (c_, d) in zip(P, P[1:] + P[:1]) if (a > x) != (c_ > x)]
        if len(Y) > 1 and max(Y) - min(Y) > .15:
            y0, y1 = min(Y) - .06, max(Y); i = len(V); w = buoc * .30; V += [tuple(Q[0] + u * (x + a) + v * y + nn * b_) for y in (y0, y1) for a, b_ in ((-w, 0), (-w * .6, cao * .8), (0, cao), (w * .6, cao * .8), (w, 0))]; F += [(i + j, i + j + 1, i + j + 6, i + j + 5)[::1] for j in range(4)] + [(i, i + 4, i + 3, i + 2, i + 1)]
        x += buoc
    khoi(V, F, m)
def mai_hoi(x0, x1, y0, y1, z, h, m, vuon=.5, thut=None, m_nep=None, diem=None):
    """Mái bốn dốc: phủ x0..x1, y0..y1, chân tại z, cao h, đua ra vuon. thut: chiều dài phần dốc đầu hồi; None là 45 độ mặt bằng."""
    a, b_, c_, d = x0 - vuon, x1 + vuon, y0 - vuon, y1 + vuon; doc = b_ - a >= d - c_; t = thut if thut is not None else (min(b_ - a, d - c_) / 2)
    if doc: r1, r2 = (a + t, (c_ + d) / 2, z + h), (b_ - t, (c_ + d) / 2, z + h)
    else: r1, r2 = ((a + b_) / 2, c_ + t, z + h), ((a + b_) / 2, d - t, z + h)
    A, B, C, D = (a, c_, z), (b_, c_, z), (b_, d, z), (a, d, z)
    if doc: mai_phang([A, B, r2, r1], m); mai_phang([B, C, r2], m); mai_phang([C, D, r1, r2], m); mai_phang([D, A, r1], m); nep = [(A, r1), (B, r2), (C, r2), (D, r1), (r1, r2)]
    else: mai_phang([A, B, r1], m); mai_phang([B, C, r2, r1], m); mai_phang([C, D, r2], m); mai_phang([D, A, r1, r2], m); nep = [(A, r1), (B, r1), (C, r2), (D, r2), (r1, r2)]
    [thanh(Vector(p) + Vector((0, 0, .06)), Vector(q) + Vector((0, 0, .06)), .30, .22, m_nep or m, 8) for p, q in nep if (Vector(p) - Vector(q)).length > .1]; hop(a + .05, b_ - .05, c_ + .05, d - .05, z - .16, z, diem or m); return r1, r2
def dong_ho(x, y, z, r, m='trang', kim='den_nhua'):
    """Mặt đồng hồ đứng, quay về -y."""
    ban([(x + r * C_(2 * PI * i / 40), z + r * S_(2 * PI * i / 40)) for i in range(40)], y - .05, y, m); vanh_dung(x, z, r * .97, r * 1.12, y - .10, y, kim)
    for i in range(12): g = PI / 6 * i; thanh((x + r * .74 * S_(g), y - .062, z + r * .74 * C_(g)), (x + r * .90 * S_(g), y - .062, z + r * .90 * C_(g)), r * .055, .02, kim)
    for g, l, w in ((-1.0, .50, .08), (1.05, .74, .05)): thanh((x - r * .12 * S_(g), y - .075, z - r * .12 * C_(g)), (x + r * l * S_(g), y - .075, z + r * l * C_(g)), r * w, .02, kim)
def vanh_dung(x, z, r0, r1, y0, y1, m, a0=0, a1=360, n=40):
    """Vành hoặc cung vành đứng dày từ y0 (trước) đến y1."""
    A = [math.radians(a0 + (a1 - a0) * i / n) for i in range(n + 1)]; k = n + 1; V = [(x + r * C_(t), y, z + r * S_(t)) for y, r in ((y0, r0), (y0, r1), (y1, r0), (y1, r1)) for t in A]; khoi(V, [q for i in range(n) for q in ((i, k + i, k + i + 1, i + 1), (k + i, 3 * k + i, 3 * k + i + 1, k + i + 1), (i + 1, 2 * k + i + 1, 2 * k + i, i))] + ([] if abs(a1 - a0) >= 360 else [(0, 2 * k, 3 * k, k), (n, k + n, 3 * k + n, 2 * k + n)]), m)
def bac_thang(x0, x1, y0, n, cao, m, rong=.32, loe=0):
    """Bậc tam cấp đi lên theo +y, bậc trên cùng chạm y0; loe: mỗi bậc dưới rộng thêm."""
    for i in range(n): hop(x0 - loe * (n - 1 - i), x1 + loe * (n - 1 - i), y0 - rong * (n - i), y0, 0 if i == 0 else cao * i / n - .01, cao * (i + 1) / n, m)
def sao_co(x, y, z, w=1.5, goc=0):
    """Cờ đỏ sao vàng tỷ lệ 3:2, bay nhẹ, cán tại (x, y), mép trên z."""
    h = w * 2 / 3; n = 18; f = lambda u: .07 * w * S_(u * 7) * u
    with khung(x, y, goc):
        khoi([(w * i / n, f(i / n), z - h * j - .10 * w * (i / n) ** 2) for j in (0, 1) for i in range(n + 1)], [(n + 1 + i, n + 2 + i, i + 1, i) for i in range(n)], 'co_do')
        S = [(w / 2 + h * .3 * (1 if i % 2 == 0 else .382) * S_(PI / 5 * i), -h / 2 + h * .3 * (1 if i % 2 == 0 else .382) * C_(PI / 5 * i)) for i in range(10)]
        for s in (-1, 1): khoi([(u, f(u / w) + s * .012 * w, z + v - .10 * w * (u / w) ** 2) for u, v in S + [(w / 2, -h / 2)]], [(10, (i + 1) % 10, i) if s < 0 else (10, i, (i + 1) % 10) for i in range(10)], 'sao_vang')
def den_co(x, y, h=4.6, m='gang', bong=3):
    """Đèn đường kiểu cổ nhiều bóng cầu."""
    tien(x, y, [(.24, 0), (.24, .25), (.15, .35), (.17, .7), (.09, .85), (.065, 1.2), (.055, h * .8), (.08, h * .82), (.05, h * .86), (.05, h)], m, 10); bau(x, y, h + .18, .19, .19, .19, 'den', 12, 8)
    for i in range(bong - 1): g = PI * i + .001; X, Y = x + .62 * C_(g), y + .62 * S_(g); ong([(x, y, h * .82), (x + .35 * C_(g), y + .35 * S_(g), h * .78), (X, Y, h * .86)], .03, .025, m, 6); bau(X, Y, h * .86 + .17, .17, .17, .17, 'den', 12, 8)
def vat_lieu_co_dien():
    M.update(chop=vl('chop', (.020, .085, .055), .5), chop_dam=vl('chop_dam', (.008, .034, .022), .7), khung_kinh=vl('khung_kinh', (.030, .028, .026), .5), toi_=vl('toi_', (.012, .012, .013), .95), kinh_co=vl('kinh_co', (.022, .030, .034), .07), da_hoa=nhieu('da_hoa', (.36, .34, .31), (.44, .42, .385), .6, .75), gang=vl('gang', (.022, .034, .030), .5, .3), co_do=vl('co_do', (.62, .012, .012), .8), sao_vang=vl('sao_vang', (.95, .62, .015), .7), da_tuong=nhieu('da_tuong', (.60, .59, .56), (.70, .69, .66), 1.5, .55), dong_xanh=nhieu('dong_xanh', (.13, .24, .20), (.20, .32, .27), 1.5, .7, m=None), kem_mai=nhieu('kem_mai', (.36, .39, .42), (.46, .49, .52), .8, .45), ngoi_do=nhieu('ngoi_do', (.33, .085, .035), (.46, .150, .062), 1.7, .85), ngoi_cam=nhieu('ngoi_cam', (.44, .150, .060), (.56, .220, .095), 1.4, .85), chi=vl('chi', (.10, .11, .12), .5, .6), lat_san=gach_lat('lat_san', (.27, .255, .235), (.33, .31, .285), (.16, .15, .14), .60, .60, .7, .5), da_hoc=gach_lat('da_hoc', (.13, .125, .12), (.18, .172, .165), (.06, .06, .055), .22, .14, .85, .5))
    [hang_ngoi(k) for k in ('ngoi_do', 'ngoi_cam')]
    for k in ('da_tuong', 'da_hoa'): M[k]['be_mat'] = 'da'
    for k in ('ngoi_do', 'ngoi_cam', 'kem_mai', 'chop'): M[k]['be_mat'] = 'son' if k == 'chop' else 'vua'
    M['lat_san']['be_mat'] = M['da_hoc']['be_mat'] = 'gach'; M['kinh_co']['be_mat'] = 'khong'
