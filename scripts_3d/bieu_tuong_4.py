# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Công trình biểu tượng, phần 4: cầu Ba Son, cầu Rồng, cầu Long Biên, cầu Nhật Tân, nhà ga T3 Tân Sơn Nhất, nhà ga Long Thành.
Trục cầu là trục x; mặt nước ở cao độ -1. Hình học theo số đã công bố và ảnh tư liệu, kết cấu chưa tính toán."""
from bieu_tuong_san import *

def vat_lieu_4():
    M.update(nhua_tp=nhieu('nhua_tp', (.055, .057, .060), (.075, .077, .080), .5, .9)); M['nhua_tp']['be_mat'] = 'nhua_duong'
    M.update(bt_cau=nhieu('bt_cau', (.40, .39, .37), (.52, .51, .485), .35, .85), trang_cau=nhieu('trang_cau', (.68, .68, .665), (.76, .76, .745), .3, .45), xanh_lan=vl('xanh_lan', (.030, .16, .055), .45, .2), inox_mat=vl('inox_mat', (.50, .54, .58), .35, .45), cap_=vl('cap_', (.66, .67, .68), .35, .3), vang_rong=nhieu('vang_rong', (.72, .36, .002), (.78, .405, .004), .4, .38), vang_dam=vl('vang_dam', (.50, .22, .010), .5), thep_gi=nhieu('thep_gi', (.085, .042, .024), (.23, .105, .050), 1.6, .8), da_tru=gach_lat('da_tru', (.27, .23, .17), (.40, .35, .27), (.17, .15, .12), 1.1, .5, .9, .5),
        mai_bac=nhieu('mai_bac', (.25, .27, .285), (.33, .35, .365), .04, .42), kinh_sb=vl('kinh_sb', (.035, .075, .085), .05, .25), tran_go=nhieu('tran_go', (.34, .20, .10), (.44, .27, .15), .6, .5), san_do=nhieu('san_do', (.30, .295, .28), (.38, .375, .355), .06, .9), dat_do=nhieu('dat_do', (.24, .13, .075), (.34, .20, .12), .05, .95), trang_mb=vl('trang_mb', (.80, .81, .82), .25), xanh_mb=vl('xanh_mb', (.03, .16, .28), .25), do_mb=vl('do_mb', (.50, .03, .03), .3), dem_mb=vl('dem_mb', (.02, .02, .022), .4))
    for k in ('bt_cau', 'trang_cau', 'san_do'): M[k]['be_mat'] = 'vua'
def cap(p, q, r=.09): ong([p, q], r, r, 'cap_', 5)
def mat_cau(x0, x1, B, z, lan=3, h=1.6, giua=0, buoc=6, m='trang_cau', lech=lambda x: 0, via=0):
    """Bản mặt cầu, làn xe, gờ chắn, đèn. z là hàm cao độ theo x."""
    X = [x0 + (x1 - x0) * i / max(1, round((x1 - x0) / buoc)) for i in range(max(1, round((x1 - x0) / buoc)) + 1)]
    for a, b_ in zip(X, X[1:]):
        def tam_(y0, y1, z0, z4, m_): p, q = lech(a), lech(b_); khoi([(a, y0 + p, z(a) + z0), (b_, y0 + q, z(b_) + z0), (b_, y1 + q, z(b_) + z0), (a, y1 + p, z(a) + z0), (a, y0 + p, z(a) + z4), (b_, y0 + q, z(b_) + z4), (b_, y1 + q, z(b_) + z4), (a, y1 + p, z(a) + z4)], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m_)
        tam_(-B + 2.2, B - 2.2, -h, -.02, m); tam_(-B, B, -.55, 0, m); tam_(-B + .5, B - .5, 0, .06, 'nhua_tp'); [tam_(s * B - .25, s * B + .25, 0, .32 if via else .95, m) for s in (-1, 1)]; giua and tam_(-giua / 2, giua / 2, 0, .35, 'bt_cau')
        if via:                                    # vỉa hè lát gạch đỏ, lan can thép xanh
            for s in (-1, 1):
                tam_(*sorted((s * (B - via), s * (B - .25))), .06, .24, 'gach_do'); tam_(*sorted((s * (B - via - .2), s * (B - via))), .06, .25, 'bt_cau'); [tam_(s * B - .035, s * B + .035, h_, h_ + .07, 'xanh_lan') for h_ in (.55, .78, 1.01)]; tam_(s * B - .06, s * B + .06, 1.24, 1.34, 'xanh_lan')
                for j in range(4): x = a + (b_ - a) * j / 4; thanh((x, s * B, z(x) + .3), (x, s * (B + .06), z(x) + 1.3), .10, .07, 'xanh_lan')
        w = (B - .9 - giua / 2 - via) / lan
        for s in (-1, 1):
            for j in range(1, lan): y = s * (giua / 2 + .3 + w * j); (int(a / buoc) % 2 == 0) and tam_(y - .08, y + .08, .06, .075, 'trang')
            tam_(s * (B - .85 - via) - .08, s * (B - .85 - via) + .08, .06, .075, 'trang'); tam_(s * (giua / 2 + .25) - .08, s * (giua / 2 + .25) + .08, .06, .075, 'trang' if giua else 'vach_vang')
def den_cau(x, y, z, h=9, s=1, m='cap_'): ong([(x, y, z), (x, y, z + h * .85), (x, y - s * .5, z + h * .97), (x, y - s * 2.0, z + h)], .11, .06, m, 6); hop(x - .18, x + .18, y - s * 2.6 - (.4 if s > 0 else -.0) if 0 else min(y - s * 2.6, y - s * 1.8), max(y - s * 2.6, y - s * 1.8), z + h - .08, z + h + .04, 'thep_t')

# ---------------- Cầu Ba Son
def cau_ba_son():
    """Cầu Ba Son (2022): cầu dây văng, trụ tháp hai nhánh cong cao 113 m nghiêng về phía Thủ Thiêm, sáu làn xe."""
    z = lambda x: 11.5 - 6.5 * min(1, max(0, abs(x + 60) - 190) / 260); B = 13.6; H = 108.0; C = 'trang_cau'; le = lambda x: .24 * max(0, -x - 262) + 0.0
    mat_cau(-430, 330, B, z, 3, 2.2, .8, 10, lech=le)
    def T(t, s): u = 1 - (1 - t) ** 1.0; return Vector((-7 * S_(PI * min(1, t * .9)) * .55 + 21 * t ** 2.3, s * (17.5 * (1 - t ** 1.7) + .7 * t), -1 + (H + 1) * t))      # nhánh tháp cong như cánh buồm
    N = 34
    for s in (-1, 1):
        V, F = [], []
        for i in range(N + 1): t = i / N; p = T(t, s); a, b_ = 3.7 * (1 - t) + 1.25 * t, 2.1 * (1 - t) + .8 * t; V += [tuple(p + Vector((e * a, f * b_, 0))) for e, f in ((-.7, -1), (.7, -1), (1, -.5), (1, .5), (.7, 1), (-.7, 1), (-1, .5), (-1, -.5))]
        khoi(V, [(8 * i + j, 8 * i + (j + 1) % 8, 8 * i + 8 + (j + 1) % 8, 8 * i + 8 + j) for i in range(N) for j in range(8)] + [tuple(8 * N + j for j in range(8))], C); lt(tron((0, s * 17.5), 6.5, 20), -4, .6, 'bt_cau')
    hop(-7.5, 7.5, -21, 21, -4, -.2, 'bt_cau')
    for i in range(28):                            # nhịp chính về phía quận 1
        t = .40 + .58 * i / 27; x = -30 - 162 * i / 27
        for s in (-1, 1): cap(tuple(T(t, s) - Vector((1.2, 0, 0))), (x, s * (B + .35), z(x) + .3), .10); hop(x - .5, x + .5, min(s * (B - .2), s * (B + .7)), max(s * (B - .2), s * (B + .7)), z(x) - .5, z(x) + .9, C)
    for i in range(14): t = .52 + .46 * i / 13; x = 58 + 34 * i / 13; [cap(tuple(T(t, s) + Vector((1.2, 0, 0))), (x, s * (B + .35), z(x) + .3), .12) for s in (-1, 1)]
    for x in (-200, -250, -300, -350, -400, 95, 145, 195, 245, 295): [tien(x, s * 6.5 + le(x), [(1.5, -4), (1.35, z(x) - 3.4)], 'bt_cau', 18) for s in (-1, 1)]; hop(x - 1.6, x + 1.6, -9.5 + le(x), 9.5 + le(x), z(x) - 3.5, z(x) - 2.0, 'bt_cau')
    for x in range(-420, 330, 30): [den_cau(x, s * (B + .1) + le(x), z(x) + .9, 8.5, s) for s in (-1, 1)]
    return z

# ---------------- Cầu Rồng
def cau_rong():
    """Cầu Rồng (2013): 666 m, rộng 37,5 m; thân rồng thép năm ống uốn lượn ở dải giữa, chui xuống tại trụ rồi vồng lên giữa nhịp."""
    z = lambda x: 9.5 - 4.5 * (abs(x) / 340) ** 2; B = 18.75; mat_cau(-333, 333, B, z, 3, 1.9, 4.6, 9, via=2.6); TR = [-300, -228, -100, 100, 228, 292]
    for x in TR: khoi([(x + e * 4.6, f * 14, -4) for e, f in ((-1, -1), (1, -1), (1, 1), (-1, 1))] + [(x + e * 5.6, f * 16, z(x) - 2) for e, f in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], 'bt_cau') if abs(x) < 230 else hop(x - 1.6, x + 1.6, -15, 15, -4, z(x) - 1.8, 'bt_cau')
    # đường tim thân rồng: (x, cao so với mặt cầu); dưới 0 là chui qua khe giữa
    K_ = [(-318, 1.2), (-306, 6.0), (-292, 9.0), (-278, 7.4), (-262, 3), (-250, -1.5), (-228, -4.6), (-206, -1.5), (-190, 6), (-164, 14.5), (-138, 6), (-122, -1.5), (-100, -4.8), (-78, -1.5), (-58, 9), (-30, 21), (0, 25.5), (30, 21), (58, 9), (78, -1.5), (100, -4.8), (122, -1.5), (138, 6), (164, 14.5), (190, 6), (206, -1.5), (228, -4.6), (240, -5.0)]
    P = []
    for i in range(len(K_) - 1):
        a, b_, c_, d = (K_[max(0, min(len(K_) - 1, i + j))] for j in (-1, 0, 1, 2))
        for j in range(7): t = j / 7; P.append(tuple(.5 * (2 * b_[k] + (c_[k] - a[k]) * t + (2 * a[k] - 5 * b_[k] + 4 * c_[k] - d[k]) * t * t + (3 * b_[k] - a[k] - 3 * c_[k] + d[k]) * t ** 3) for k in (0, 1)))
    P.append(K_[-1]); Q = [Vector((x, 0, z(x) + h)) for x, h in P]; n = len(Q); day_ = lambda i: min(1, .30 + .70 * min(i / 26, 1)); Y = Vector((0, 1, 0))
    def huong(i): d = (Q[min(n - 1, i + 1)] - Q[max(0, i - 1)]).normalized(); return d, Vector((-d.z, 0, d.x))
    for k in range(5):                             # năm ống thép xếp hình cung
        g = math.radians(-64 + 32 * k); ong([tuple(Q[i] + (Y * 1.95 * S_(g) + huong(i)[1] * 1.55 * C_(g)) * day_(i)) for i in range(n)], .62, .62, 'vang_rong', 9)
    for i in range(4, n - 6):                      # vây lưng và giằng ngang
        d, u = huong(i); k = day_(i); [thanh(tuple(Q[i] + (Y * 1.95 * S_(a) + u * 1.55 * C_(a)) * k), tuple(Q[i] + (Y * 1.95 * S_(b_) + u * 1.55 * C_(b_)) * k), .22, .22, 'vang_dam') for a, b_ in ((-1.1, -.55), (-.55, 0), (0, .55), (.55, 1.1), (-1.1, 1.1))]
        for a in (-.8, -.27, .27, .8): p = Q[i] + (Y * 2.0 * S_(a) + u * 1.6 * C_(a)) * k; r = (Y * S_(a) + u * C_(a)); t = Y * C_(a) - u * S_(a); khoi([tuple(p + t * .75 * k + r * .5), tuple(p - t * .75 * k + r * .5), tuple(p - d * 1.9 + r * 1.35 * k)], [(0, 1, 2)], 'vang_rong')
        q = Q[i] + u * 2.2 * k; khoi([tuple(q + Y * .16), tuple(q - Y * .16), tuple(q - d * 1.2 + u * 1.5 * k), tuple(q - d * 2.6 + u * .1)], [(0, 1, 2), (1, 3, 2), (3, 0, 2)], 'vang_rong')
    for x0, x1, m in ((-58, 58, 15), (-190, -138, 7), (138, 190, 7)):               # dây treo xuống dải giữa
        for j in range(m): x = x0 + (x1 - x0) * j / (m - 1); h = next((p for p in Q if p.x >= x), Q[-1]).z; [cap((x, s * 1.6, h - .3), (x, s * 1.9, z(x) + .3), .07) for s in (-1, 1)]
    co_rong(z); hop(-330, 330, -2.1, 2.1, z(300) - .2, z(300) - .1, 'gach_do') if 0 else None; dau_rong(267.5, z(267) + 9.0)
    for x0, x1 in ((254, 332), (-332, -322), (-262, -194), (194, 249), (-134, -62), (62, 134)):               # dải giữa lát gạch đỏ, bó vỉa bê tông
        m = max(2, int((x1 - x0) / 8)); [khoi([(x0 + (x1 - x0) * (j + e) / m, y, z(x0 + (x1 - x0) * (j + e) / m) + h) for e in (0, 1) for y, h in ((-2.33, .1), (2.33, .1), (2.33, .42), (-2.33, .42))], [(3, 2, 6, 7), (1, 5, 6, 2), (4, 0, 3, 7)], 'gach_do') for j in range(m)]
    for x in range(-318, 330, 27): [den_cau(x, s * (B - .1), z(x) + .9, 9, s) for s in (-1, 1)]
    return z
def co_rong(z):
    """Cổ rồng: năm ống thép tách rời, đai bu lông, bệ bê tông vát, chóp nhọn sau gáy (theo ảnh chụp từ trên cao)."""
    N_ = [(249.5, -1.0), (252.4, 2.2), (255.6, 5.0), (259.2, 7.2), (263.2, 8.7), (267.5, 9.5)]; P = []
    for i in range(len(N_) - 1):
        a, b_, c_, d = (N_[max(0, min(len(N_) - 1, i + j))] for j in (-1, 0, 1, 2))
        for j in range(5): t = j / 5; P.append(tuple(.5 * (2 * b_[k] + (c_[k] - a[k]) * t + (2 * a[k] - 5 * b_[k] + 4 * c_[k] - d[k]) * t * t + (3 * b_[k] - a[k] - 3 * c_[k] + d[k]) * t ** 3) for k in (0, 1)))
    Q = [Vector((x, 0, z(x) + h)) for x, h in P]; n = len(Q); Y = Vector((0, 1, 0)); d_ = [(Q[min(n - 1, i + 1)] - Q[max(0, i - 1)]).normalized() for i in range(n)]; u_ = [Vector((-d.z, 0, d.x)) for d in d_]
    for g in (-80, -42, 0, 42, 80):
        g = math.radians(g); T = [Q[i] + Y * 2.55 * S_(g) + u_[i] * 2.1 * C_(g) for i in range(n)]; ong([tuple(p) for p in T], .62, .62, 'vang_rong', 20)
        for i in (0, 12, 15):
            i = max(i, 6 if i == 0 else i); d = d_[i]; ong([tuple(T[i] - d * .17), tuple(T[i] + d * .17)], .80, .80, 'vang_rong', 20); w = u_[i]
            for j in range(10): a = 2 * PI * j / 10; q = T[i] + (Y * C_(a) + w * S_(a)) * .73; ong([tuple(q - d * .25), tuple(q + d * .25)], .05, .05, 'thep_t', 6)
        i = 13; d = d_[i]; r = u_[i] * C_(g) + Y * S_(g); c = T[i] + r * .5
        if abs(g) < 1: t = Y * C_(g) - u_[i] * S_(g); khoi([tuple(c + t * .62), tuple(c + r * .55), tuple(c - t * .62), tuple(c - r * .5), tuple(c - Vector((7.6, 0, 1.0)) + r * .7)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (3, 2, 1, 0)], 'vang_rong')
        x0 = T[1].x; y = T[1].y; zz = z(252); khoi([(x0 + a, y + b, zz + h) for b in (-.92, .92) for a, h in ((-4.6, -.1), (3.4, -.1), (-.1, 2.6 + 1.0 * C_(g)))], [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], 'bt_cau')
    [thanh(tuple(Q[i] + Y * 2.3 * S_(a) + u_[i] * 1.9 * C_(a)), tuple(Q[i] + Y * 2.3 * S_(b) + u_[i] * 1.9 * C_(b)), .2, .2, 'vang_dam') for i in (12, 15) for a, b in ((-1.4, -.73), (-.73, 0), (0, .73), (.73, 1.4), (-1.4, 1.4))]
def _muot(P, n=5, goc=48):
    """Làm mềm đường viền, giữ nguyên các mũi nhọn."""
    m = len(P); A = [Vector(p) for p in P]; nhon = []
    for i in range(m):
        u, v = A[i] - A[i - 1], A[(i + 1) % m] - A[i]; nhon.append(u.length < 1e-6 or v.length < 1e-6 or math.degrees(u.angle(v)) > goc)
    r = []
    for i in range(m):
        p1, p2 = A[i], A[(i + 1) % m]; t1 = (p2 - A[i - 1]) / 2 if not nhon[i] else p2 - p1; t2 = (A[(i + 2) % m] - p1) / 2 if not nhon[(i + 1) % m] else p2 - p1; L = (p2 - p1).length
        t1, t2 = (t * min(1, 1.2 * L / max(t.length, 1e-6)) for t in (t1, t2))
        for j in range(n): t = j / n; r.append(tuple((2 * t ** 3 - 3 * t * t + 1) * p1 + (t ** 3 - 2 * t * t + t) * t1 + (3 * t * t - 2 * t ** 3) * p2 + (t ** 3 - t * t) * t2))
    return r
def dau_rong(x, z, k=.66):
    """Đầu rồng (mẫu của nhà điêu khắc Phạm Văn Hạng), dựng theo tỷ lệ ảnh chụp ngang: bốn tấm thép cắt hình song song,
    lớp nổi gồm hàm răng cưa, khuyên tròn, mày cong, mắt hình trái tim, bờm lửa, râu cuộn. Tọa độ là ô lưới đo trên ảnh, 1 ô = k mét."""
    V, D = 'vang_rong', 'vang_dam'; Q = lambda P: [((u - 14) * k, (8 - v) * k) for u, v in P]
    def tam(P, y0, y1, m, mem=True):
        q = _muot(Q(P)) if mem else Q(P); n = len(q); S = sum(q[i][0] * q[(i + 1) % n][1] - q[(i + 1) % n][0] * q[i][1] for i in range(n)); q = q if S > 0 else q[::-1]; T_ = [tuple(t) for t in tessellate_polygon([[Vector((a, b_, 0)) for a, b_ in q]])]
        khoi([(x + a, y0, z + b_) for a, b_ in q] + [(x + a, y1, z + b_) for a, b_ in q], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + T_ + [tuple(n + i for i in t[::-1]) for t in T_], m)
    vong = lambda u, v, r, n=18, e=1.0: [(u + r * C_(2 * PI * i / n), v + e * r * S_(2 * PI * i / n)) for i in range(n)]
    SO = [(8.1, 5.0), (8.7, 4.0), (9.6, 3.1), (11, 3.12), (13.0, 2.9), (13.4, 2.2), (14, 1.65), (15, 1.25), (15.9, 1.25), (16.8, 1.65), (17.5, 2.55), (17.7, 2.2), (19.1, 2.65), (20.3, 2.35), (21, 2.5), (21.5, 2.9), (22.3, 2.0), (23, 1.4), (24.2, .95), (25, 1.15), (25.9, 1.15), (26.8, 1.75), (27.6, 2.5), (28.05, 3.3), (27.8, 4.2), (27.4, 3.5), (26.9, 3.9), (26.4, 3.3), (26.2, 3.95), (25.5, 4.3), (24.8, 4.1), (24.4, 3.8), (23.4, 4.2), (22.6, 5.0), (21.6, 6.2), (21.6, 8.2), (18, 10.6), (14, 9.6), (11, 8.0), (10.9, 7.0), (9.4, 5.95), (9.75, 5.6), (9.3, 5.45), (9.8, 5.15), (9.5, 5.0), (10.2, 4.5)]
    HAM = [(21.6, 6.35), (22.8, 6.3), (24, 6.05), (25, 5.5), (25.4, 4.9), (25.9, 4.7), (26.8, 4.95), (27.9, 5.9), (26.9, 6.4), (27.5, 7.4), (26.1, 7.5), (25.2, 8.6), (24.6, 8.1), (22.7, 10.4), (22.1, 9.6), (20.3, 11.6), (19.5, 10.3), (17.4, 12.4), (17.0, 10.7), (15.5, 11.6), (15.2, 9.7), (12.9, 9.8), (14.3, 7.95), (11.1, 8.0), (11.9, 6.7), (13, 6.05), (14.7, 5.9), (15.1, 5.2), (16, 4.2), (17.2, 3.2), (18.0, 3.6), (16.7, 5.0), (16.0, 6.4), (16.1, 7.6), (17.0, 8.5), (18.3, 8.9), (19.7, 8.6), (21, 7.8), (21.4, 7.0)]
    HAM2 = [(21.0, 7.0), (25.4, 5.2), (27.6, 5.2), (29.2, 7.05), (28.1, 7.6), (28.6, 8.5), (27.9, 8.6), (27.7, 9.6), (26.3, 10.6), (26.1, 10.0), (25.2, 11.0), (23.8, 12.1), (23.4, 11.6), (23.0, 12.0), (22.6, 11.4), (21, 11.6), (18, 10.5)]
    RAU = [(12.5, 5.7), (9.9, 6.0), (8, 6.65), (6.8, 6.7), (6.3, 6.15), (5.2, 5.85), (4.1, 6.2), (3.5, 7.2), (3.7, 8.2), (4.6, 8.8), (6, 9.0), (7.3, 8.5), (9, 7.5), (10.2, 6.9), (12.6, 7.2)]
    LUA = [[(5.2, 9.95), (6.4, 9.1), (8, 8.7), (9.6, 8.4), (10.9, 7.4), (14, 7.4), (14, 8.7), (11.8, 8.25), (10.3, 9.4), (8.5, 9.85)], [(6.6, 10.95), (8, 10.2), (10, 9.9), (12, 8.5), (15, 8.4), (15, 10.2), (12.3, 10.0), (10.6, 11), (9.2, 11.2)], [(6.3, 12.6), (7.5, 11.7), (10, 11.3), (12.6, 10.0), (15.5, 10.0), (16, 12), (13, 11.8), (11.5, 12.8), (9.5, 12.95)],
        [(9.9, 15.35), (11, 14), (12.5, 12.6), (14.5, 11.2), (17, 10.4), (20, 10.2), (21.3, 10.6), (19.8, 12.3), (17.5, 13), (16.2, 14.3), (15.7, 14.7), (15.2, 14), (15.3, 13.4), (13.2, 13.6), (12, 14.6), (10.9, 15.3)], [(20.8, 9), (24.6, 8.0), (24.4, 9.2), (23.3, 10.8), (22.7, 11.4), (22.4, 10.8), (21.8, 11.3), (21.6, 10.4)], [(25.0, 8.5), (26, 7.4), (26.9, 7.7), (26.7, 8.9), (26, 9.6), (25.2, 9.8)]]
    LUA2 = [(10.6, 15.9), (11.3, 15.6), (11.8, 16.4), (13.6, 15.9), (15.2, 14.6), (16.5, 14.9), (17.3, 15.4), (18.2, 14.3), (20.4, 13.4), (22.0, 12.4), (22.4, 11.4), (20, 10.6), (15, 11.4), (12.6, 13.4)]
    MAY_ = [(17.7, 2.25), (19.1, 2.7), (20.3, 3.1), (21.2, 3.8), (21.7, 5), (21.6, 6.2), (21.3, 6.95), (20.8, 6.95), (20.55, 6.45), (20.7, 5.9), (20.4, 5.2), (19.9, 4.6), (19.2, 4.15), (18.4, 3.85), (18.0, 3.2)]
    MUI = [(22.6, 3.0), (22.35, 2.2), (23, 1.45), (24.2, 1.05), (24.95, 1.4), (24.95, 2.2), (24.4, 2.85), (23.5, 3.1)]; MOI = [(21.3, 3.9), (22.5, 3.0), (23.6, 3.2), (24.6, 2.9), (24.5, 3.75), (23.4, 4.15), (22.6, 4.95), (21.75, 6.0), (21.75, 4.9)]
    # lõi nối các tấm: sống mũi, hộp sọ, hàm dưới; để hở khoang miệng
    LOI = ([(10.5, 3.6), (13.4, 3.1), (14.6, 1.9), (16, 1.8), (17.4, 2.9), (21.3, 3.3), (23, 1.9), (24.6, 1.5), (26.6, 2.1), (27.4, 3.0), (26.9, 3.3), (24.6, 3.2), (22.4, 4.4), (21.2, 6.3), (21.3, 7.4), (18, 9.6), (13, 9), (10.8, 5.5)], [(25.6, 5.6), (27, 6.2), (26.4, 7.8), (24.6, 9.4), (21.6, 10.8), (18, 11.8), (14.6, 12.6), (12.6, 13.2), (12.4, 11), (15, 9), (18, 8.6), (21.4, 7.2), (24.2, 6.6)])
    for P in LOI: tam(P, -2.95, 2.95, V if P is LOI[0] else D)
    for i, y in enumerate((-3.15, -1.05, 1.05, 3.15)):
        s = -1 if y < 0 else 1; t = .16
        for P, d in ((LUA2, -.42), (HAM2, -.40), (RAU, -.10), (SO, .0), *((L_, .13 + .05 * j) for j, L_ in enumerate(LUA))): yy = y + s * d; tam(P, yy - t / 2, yy + t / 2, V)
        tam(HAM, *sorted((y + s * .05, y + s * .48)), V, True); tam([(16, 5), (17.4, 3.4), (20.5, 3.6), (22, 5.6), (21.8, 8), (18.4, 9.4), (16, 8)], *sorted((y + s * .02, y + s * .30)), V)
        if abs(y) < 2: continue
        r = lambda d0, d1: sorted((y + s * d0, y + s * d1))
        tam(MOI, *r(.08, .24), V); tam(MUI, *r(.08, .42), V); tam(vong(25.4, 3.3, .92), *r(.08, .52), V, False); tam(MAY_, *r(.08, .80), V)
        for u, v in ((17.65, 3.5), (16.6, 4.05), (15.7, 5.0), (15.2, 6.0), (15.2, 6.85), (21.15, 6.65), (21.85, 7.2), (22.9, 7.1), (24.05, 7.0), (25.15, 6.35), (25.95, 5.45)): tam(vong(u, v, .40), *r(.05, .66), V, False)
        for u, v in ((15.4, 8.2), (16.9, 9.5), (18.45, 9.85), (20.75, 9.25), (22.85, 8.15), (25.05, 7.25)): tam(vong(u, v, .40), *r(.30, .487), D, False); [tam([(u + q_ * C_(a), v + q_ * S_(a)) for q_, a in ((.33, g), (.42, g), (.42, g + .36), (.33, g + .36))], *r(.30, .53), V, False) for g in [2 * PI * j / 18 for j in range(18)]]
        # mắt: vành nổi, lòng trũng, đồng tử trái tim bằng inox
        for g in [2 * PI * j / 36 for j in range(36)]: tam([(18.5 + q_ * C_(a), 5.15 + .94 * q_ * S_(a)) for q_, a in ((1.0, g), (1.24, g), (1.24, g + 2 * PI / 36 + .01), (1.0, g + 2 * PI / 36 + .01))], *r(.05, .72), V, False)
        tam(vong(18.5, 5.15, 1.05, 30, .94), *r(.05, .40), D, False); H = [(.060 * 16 * S_(q_) ** 3, .060 * (13 * C_(q_) - 5 * C_(2 * q_) - 2 * C_(3 * q_) - C_(4 * q_))) for q_ in [2 * PI * j / 40 for j in range(40)]]; c, e = C_(math.radians(38)), S_(math.radians(38)); tam([(18.58 + a * c + b_ * e, 5.12 + a * e - b_ * c) for a, b_ in H], *r(.52, .64), 'inox_mat', False)
    bau(x + 11.3 * k, 0, z + 3.0 * k, .42, .42, .42, 'thep_t', 18, 12); ong([(x + 7.5 * k, 0, z + 1.6 * k), (x + 11.3 * k, 0, z + 3.0 * k)], .2, .2, 'thep_t', 8)          # đầu phun lửa, nước

# ---------------- Cầu Long Biên
def cau_long_bien():
    """Cầu Long Biên (1899-1902, Daydé & Pillé): dàn thép hẫng nhịp dài ngắn xen kẽ, đường sắt giữa, hai lề xe hai bên."""
    G, D = 'thep_gi', 'da_tru'; z0 = 13.0; Lp = 178.0; n = 3; yb = 2.55
    def tren(x): u = (x % Lp) / Lp; u = min(u, 1 - u) * 2; return 6.0 + 11.0 * max(0, 1 - u * 2.05) ** 1.25 if u < .5 else 6.0                                 # biên trên võng
    X0 = -Lp * n; m = 12; e = Lp / (2 * m); X = [X0 + e * i for i in range(2 * m * 2 * n + 1)]
    for s in (-1, 1):
        y = s * yb; T = lambda x: (x, y, z0 + tren(x)); B = lambda x: (x, y, z0)
        for i, (a, b_) in enumerate(zip(X, X[1:])):
            thanh(T(a), T(b_), .42, .46, G); thanh(B(a), B(b_), .42, .50, G); thanh(T(a), B(b_), .26, .30, G) if i % 2 else thanh(B(a), T(b_), .26, .30, G)
            i % 2 == 0 and thanh(B(a), T(a), .20, .22, G); min(tren(a), tren(b_)) > 11 and thanh((a, y, z0 + 7.0), (b_, y, z0 + 7.0), .16, .18, G)
        for k in range(2 * n + 1): x = X0 + Lp * k; [thanh((x + d, y * 1.0, z0 - .2), (x + d * .35, y, z0 + tren(x)), .55, .60, G) for d in (-2.6, 2.6)]
    for i, x in enumerate(X):
        i % 2 == 0 and (thanh((x, -yb, z0 + tren(x)), (x, yb, z0 + tren(x)), .24, .30, G), thanh((x, -7.4, z0 - .35), (x, 7.4, z0 - .35), .30, .60, G))
        if i % 2 == 0 and i + 2 < len(X): b_ = X[i + 2]; thanh((x, -yb, z0 + tren(x)), (b_, yb, z0 + tren(b_)), .12, .12, G); thanh((x, yb, z0 + tren(x)), (b_, -yb, z0 + tren(b_)), .12, .12, G); [thanh((x, s * 7.3, z0 - .4), (x, s * 2.8, z0 - 1.6), .12, .14, G) for s in (-1, 1)]
    x1 = -X0
    for s in (-1, 1):                              # lề xe hẫng hai bên, lan can
        p, q = sorted((s * 3.1, s * 7.3)); hop(X0, x1, p, q, z0 - .02, z0 + .12, 'nhua_tp'); [thanh((X0, s * 7.35, z0 + h), (x1, s * 7.35, z0 + h), .06, .08, G) for h in (.45, 1.05)]; [hop(x - .04, x + .04, s * 7.35 - .04, s * 7.35 + .04, z0, z0 + 1.08, G) for x in [X0 + 2.0 * i for i in range(int(2 * x1 / 2.0))]]; hop(X0, x1, s * .5 - .035, s * .5 + .035, z0 + .28, z0 + .42, 'cap_')
    [hop(x - .11, x + .11, -1.25, 1.25, z0 + .14, z0 + .28, 'go_cu') for x in [X0 + .75 * i for i in range(int(2 * x1 / .75))]]; [hop(X0, x1, s * 1.1 - .12, s * 1.1 + .12, z0 - .3, z0 + .14, G) for s in (-1, 1)]
    for k in range(4 * n + 1):                     # trụ đá hộc
        x = X0 + Lp / 2 * k; w = 2.6 if k % 2 == 0 else 2.2; tr = lambda a, b_: [(x + a * C_(t) if abs(C_(t)) < .99 else x + a * C_(t), (b_ if S_(t) > 0 else -b_) + a * S_(t)) for t in [PI * (j / 8) + (PI if j > 8 else 0) for j in range(9)] + [PI + PI * j / 8 for j in range(9)]]
        loft(tr(w + .9, 4.4), tr(w, 4.0), -5, z0 - 1.9, D); lt(tr(w + .35, 4.2), z0 - 1.95, z0 - 1.2, D); lt(tr(w + 1.7, 4.8), -5, .6, D); hop(x - 1.0, x + 1.0, -3.0, 3.0, z0 - 1.2, z0 - .5, G)
    for i, x in enumerate(range(int(X0) + 10, int(x1), 34)): s = 1 if i % 2 else -1; den_cau(x, s * 7.4, z0, 5.2, s, 'gang')
    for a, b_ in ((X0 - 480, X0), (x1, x1 + 300)):              # nhịp dẫn hai đầu, dầm thấp trên trụ đá
        hop(a, b_, -7.3, 7.3, z0 - .4, z0 + .12, 'nhua_tp'); [hop(a, b_, y - .2, y + .2, z0 - 1.6, z0 + .9, G) for y in (-7.3, -2.6, 2.6, 7.3)]; [(hop(x - 1.1, x + 1.1, -5.5, 5.5, -5, z0 - 1.6, D), hop(x - 1.5, x + 1.5, -6, 6, z0 - 2.4, z0 - 1.6, D)) for x in range(int(a) + 15, int(b_), 30)]
    return lambda x: z0 + .12

# ---------------- Cầu Nhật Tân
def cau_nhat_tan():
    """Cầu Nhật Tân (2015): cầu dây văng năm trụ tháp hình chữ A, bốn nhịp chính 300 m."""
    z = lambda x: 17.0 - 5.0 * (max(0, abs(x) - 300) / 700) ** 1.5; B = 16.6; mat_cau(-750, 750, B, z, 4, 2.6, .8, 12); H = 92.0; C = 'trang_cau'
    for k in range(-2, 3):
        x = 300 * k; hop(x - 9, x + 9, -26, 26, -4, .8, 'bt_cau'); zd = z(x)
        for s in (-1, 1):                          # chân dạng, nhánh tháp chụm lại trên cao
            P = [(s * 13.5, .8), (s * 21.0, zd + 1.5), (s * 2.0, H * .80), (s * 1.45, H)]; W = [(2.7, 2.2), (2.3, 1.7), (1.9, 1.45), (1.5, 1.35)]; V, F = [], []
            for (y, h), (a, b_) in zip(P, W): V += [(x - a, y - b_, h), (x + a, y - b_, h), (x + a, y + b_, h), (x - a, y + b_, h)]
            khoi(V, [(4 * i + j, 4 * i + (j + 1) % 4, 4 * i + 4 + (j + 1) % 4, 4 * i + 4 + j) for i in range(3) for j in range(4)] + [(12, 13, 14, 15)], C)
        hop(x - 1.8, x + 1.8, -19, 19, zd - 5.2, zd - 2.7, C)
        for d in (-1, 1):
            for i in range(11): t = (i + 1) / 11; [cap((x + d * 1.2, s * 1.8, H * (.74 + .24 * t)), (x + d * (16 + 128 * t), s * (B + .1), z(x + d * (16 + 128 * t)) + .4), .13) for s in (-1, 1)]
    for x in (-746, -700, 700, 746): [tien(x, s * 8, [(1.6, -4), (1.6, z(x) - 2.4)], 'bt_cau', 16) for s in (-1, 1)]
    for x in range(-740, 750, 40): [den_cau(x, s * (B - .1), z(x) + .9, 9.5, s) for s in (-1, 1)]
    return z

# ---------------- sân bay
def may_bay(x, y, goc, m='xanh_mb', s=1.0):
    """Máy bay thân hẹp dài khoảng 38 m, sải cánh 34 m; màu minh họa, không hãng."""
    with khung(x, y, goc):
        R = [(-18.8, .25, 4.6), (-15, .95, 4.3), (-10, 1.75, 3.75), (-4, 1.98, 3.55), (10, 1.98, 3.55), (14.5, 1.75, 3.45), (17.2, 1.15, 3.25), (18.6, .45, 3.05), (19.0, .08, 2.98)]; n = 18; V = [(a * s, r * C_(2 * PI * j / n) * s, (h + r * S_(2 * PI * j / n)) * s) for a, r, h in R for j in range(n)]; khoi(V, [(n * i + (j + 1) % n, n * i + n + (j + 1) % n, n * i + n + j, n * i + j)[::-1] for i in range(len(R) - 1) for j in range(n)], 'trang_mb')
        def canh(P, m_, d=.35): k = len(P); khoi([(a * s, b_ * s, h * s) for a, b_, h in P] + [(a * s, b_ * s, (h + d) * s) for a, b_, h in P], [tuple(range(k))[::-1], tuple(range(k, 2 * k)), *[(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)]], m_)
        for e in (-1, 1):
            canh([(4.5, e * 1.6, 2.6), (-2.6, e * 17, 3.7), (-4.4, e * 17, 3.7), (-3.2, e * 1.6, 2.6)][::e], 'thep_t'); canh([(-14.6, e * .6, 4.9), (-18.0, e * 6.2, 5.3), (-19.3, e * 6.2, 5.3), (-18.0, e * .6, 4.9)][::e], 'trang_mb', .2)
            with khung(0, 0, 0): V = [(a * s, (e * 5.7 + r * C_(2 * PI * j / 14)) * s, (1.75 + r * S_(2 * PI * j / 14)) * s) for a, r in ((3.6, .95), (3.9, 1.12), (1.6, 1.1), (-.6, .6)) for j in range(14)]; khoi(V, [(14 * i + j, 14 * i + (j + 1) % 14, 14 * i + 14 + (j + 1) % 14, 14 * i + 14 + j) for i in range(3) for j in range(14)], m); khoi(V[:14], [tuple(range(14))], 'dem_mb')
            [hop(a * s - .13, a * s + .13, e * 1.94 * s - .03, e * 1.94 * s + .03, 4.0 * s, 4.35 * s, 'dem_mb') for a in [-11 + .82 * i for i in range(29)]]; tien(-1.6 * s, e * 3.2 * s, [(.14, .3), (.14, 2.6)], 'thep_t', 8); [tru(-1.6 * s, (e * 3.2 + d) * s, .5 * s, .02, .9 * s, 'dem_mb', 12) for d in (-.35, .35)]
        khoi([(a * s, b_, h * s) for b_ in (-.16, .16) for a, h in ((-12.8, 5.3), (-17.2, 11.4), (-19.4, 11.4), (-18.2, 5.0))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3)], m); tien(12.5 * s, 0, [(.12, .3), (.12, 2.2)], 'thep_t', 8); tru(12.5 * s, 0, .4 * s, .02, .75 * s, 'dem_mb', 12); khoi([(17.3 * s, -.55 * s, 3.75 * s), (17.3 * s, .55 * s, 3.75 * s), (16.2 * s, .75 * s, 4.45 * s), (16.2 * s, -.75 * s, 4.45 * s)], [(0, 1, 2, 3)], 'dem_mb')
def mai_song(X, y0, y1, zf, m, zt=None, day=1.2, ny=14):
    """Mái cong hai chiều: zf(x, y). Trả về không; mặt dưới ốp trần gỗ."""
    n = len(X); Yv = lambda x: [y0(x) + (y1(x) - y0(x)) * j / ny for j in range(ny + 1)]; V = [(x, y, zf(x, y)) for x in X for y in Yv(x)]; F = [((i) * (ny + 1) + j, (i + 1) * (ny + 1) + j, (i + 1) * (ny + 1) + j + 1, i * (ny + 1) + j + 1) for i in range(n - 1) for j in range(ny)]; khoi(V, F, m); U = [(x, y, z - day) for x, y, z in V]; khoi(U, [f[::-1] for f in F], 'tran_go')
    k = ny + 1; bien = [i * k for i in range(n)] + [(n - 1) * k + j for j in range(1, k)] + [i * k + ny for i in range(n - 2, -1, -1)] + [j for j in range(ny - 1, 0, -1)]; khoi([V[i] for i in bien] + [U[i] for i in bien], [(len(bien) + i, len(bien) + (i + 1) % len(bien), (i + 1) % len(bien), i) for i in range(len(bien))], m)
def vach_kinh(x0, x1, y, z0, zt, buoc=3.0, m='kinh_sb', nga=0.0):
    n = max(1, round((x1 - x0) / buoc)); e = (x1 - x0) / n
    for i in range(n): a, b_ = x0 + e * i, x0 + e * (i + 1); khoi([(a, y, z0), (b_, y, z0), (b_, y - nga, zt(b_)), (a, y - nga, zt(a))], [(0, 1, 2, 3)], m); thanh((a, y - .08, z0), (a, y - nga - .08, zt(a)), .14, .34, 'thep_t'); [thanh((a, y - .06 - nga * (h - z0) / (zt(a) - z0), h), (b_, y - .06 - nga * (h - z0) / (zt(b_) - z0), h), .09, .12, 'thep_t') for h in [z0 + 2.6 * j for j in range(1, int((min(zt(a), zt(b_)) - z0) / 2.6) + 1)]]
def ga_t3():
    """Nhà ga T3 Tân Sơn Nhất (2025): mái lượn sóng như tà áo dài, cầu cạn vào sảnh đi tầng trên, khối bốn tầng."""
    L, d = 188.0, 108.0; zf = lambda x, y: 20.5 + 3.6 * C_((x + 55) / 88) + 3.0 * S_(PI * min(1, max(0, (y + 22) / 118))) - .5 * (max(0, y - 40) / 12)
    X = [-L - 8 + (2 * L + 16) * i / 90 for i in range(91)]; mai_song(X, lambda x: -19 - 3 * S_(x / 60), lambda x: 64, zf, 'mai_bac', ny=16); [ong([(x, y, zf(x, y) + .10) for y in [-17 + 80 * j / 16 for j in range(17)]], .09, .09, 'mai_bac', 4) for x in X[::1]]
    zs = lambda x, y: 15.2 + 1.6 * C_((x + 60) / 120) + 2.4 * S_(PI * (y - 56) / 58); XS = [-268 + 592 * i / 110 for i in range(111)]; mai_song(XS, lambda x: 56, lambda x: 114, zs, 'mai_bac', ny=10); [ong([(x, y, zs(x, y) + .1) for y in [57 + 56 * j / 10 for j in range(11)]], .09, .09, 'mai_bac', 4) for x in XS]; vach_kinh(-L, L, 63.5, 15.5, lambda x: zf(x, 63) - 1.2, 4.0)          # khối sau dài suốt, dải kính giữa hai lớp mái
    for y0, y1, h in ((8, 10.5, .9), (26, 28.5, .9), (44, 46.5, .9)): khoi([(x, y, zf(x, y) + e) for x in X[6:-6:2] for y, e in ((y0, .1), (y0, h), (y1, h + .2), (y1, .1))], [(4 * i + j, 4 * i + 4 + j, 4 * i + 5 + j, 4 * i + 1 + j) for i in range(len(X[6:-6:2]) - 1) for j in range(3)], 'kinh_sb')      # dải lấy sáng
    vach_kinh(-L, L, 6, 8.6, lambda x: zf(x, 6) - 1.3, 3.2, nga=2.4); vach_kinh(-L, L, 10, .0, lambda x: 7.4, 4.0); hop(-L, L, 6, d, 7.4, 8.6, 'trang_cau'); hop(-L, L, 34, d, 0, 13.5, 'trang_cau')
    for s in (-1, 1):
        with khung(s * L, d / 2, 90 * s): vach_kinh(-d / 2 + 7 if s > 0 else -d / 2, d / 2 if s > 0 else d / 2 - 7, 0, 0, lambda x, s=s: min(zf(s * L, d / 2 + s * x), 30) - 1.4 if d / 2 + s * x < 60 else 14.0, 4.0)
    for i in range(13):                            # cột chữ V đỡ mái hiên
        x = -L + 12 + (2 * L - 24) * i / 12; tien(x, -7, [(.85, 8.5), (.62, 14.5)], 'trang_cau', 16); [ong([(x, -7, 14.2), (x + a, -7 + b_, zf(x + a, -7 + b_) - 1.2)], .34, .24, 'trang_cau', 8) for a, b_ in ((-7, -6), (7, -6), (-7, 8), (7, 8))]
    for x0, x1, y0 in ((-265, -L, 60), (L, 321, 58)): hop(x0, x1, y0 + 2, 108, 7.6, 8.6, 'trang_cau'); vach_kinh(x0, x1, y0, 0, lambda x: zs(x, 60) - 1.3, 4.0); hop(x0 + 2, x1 - 2, y0 + 12, 107, 0, 12.5, 'trang_cau'); hop(x0, x0 + .4, y0, 109, 0, 14.0, 'kinh_sb'); hop(x1 - .4, x1, y0, 109, 0, 14.0, 'kinh_sb')
    hop(-265, 321, 109, 109.4, 0, 14.2, 'kinh_sb'); [hop(x - .15, x + .15, 109.4, 109.7, 0, 14.2, 'thep_t') for x in range(-264, 322, 5)]
    zc = 8.6; hop(-L - 40, L + 40, -24, 6, zc - 1.6, zc, 'bt_cau'); hop(-L - 40, L + 40, -22, -8.5, zc, zc + .06, 'nhua_tp'); hop(-L - 40, L + 40, -24.3, -23.8, zc, zc + 1.0, 'trang_cau'); hop(-L - 40, L + 40, -8.5, 6, zc, zc + .2, 'lat_da'); [hop(-L - 40 + 6 * i, -L - 37 + 6 * i, y - .07, y + .07, zc + .06, zc + .08, 'trang') for i in range(66) for y in (-18.5, -15, -11.7)]
    for i in range(21): x = -L - 34 + 19.5 * i; [tien(x, y, [(.75, -.5), (.75, zc - 1.6)], 'bt_cau', 14) for y in (-20, -9)]
    for P in ([(-L - 40, -15.2, zc), (-242, -17, zc - .4), (-254, -23, zc - 1.0), (-261, -33, zc - 1.8), (-264, -48, zc - 2.8), (-266, -80, zc - 5.2), (-268, -112, zc - 7.6), (-269, -130, zc - 8.5)], [(L + 40, -15.2, zc), (238, -10, zc), (250, 0, zc - .2), (261, 11, zc - .6), (274, 19, zc - 1.2), (288, 21, zc - 1.9), (300, 16, zc - 2.7), (309, 4, zc - 3.6), (313, -10, zc - 4.4), (309, -28, zc - 5.2), (296, -46, zc - 6.4), (276, -66, zc - 8), (262, -80, zc - 8.5)]):      # nhánh phía đông theo tim đường bản đồ
        quet([Vector(p) for p in P], [(-6.8, -1.2), (6.8, -1.2), (6.8, 0), (-6.8, 0)], 'bt_cau'); quet([Vector((a, b_, c_ + .06)) for a, b_, c_ in P], [(-5.9, -.04), (5.9, -.04), (5.9, 0), (-5.9, 0)], 'nhua_tp'); [quet([Vector(p) for p in P], [(q - .2, 0), (q + .2, 0), (q + .2, .95), (q - .2, .95)], 'trang_cau') for q in (-6.6, 6.6)]; [tien(a, b_, [(.7, -.5), (.7, c_ - 1.1)], 'bt_cau', 12) for a, b_, c_ in P if c_ > 3]
    chu('NHÀ GA HÀNH KHÁCH T3', 0, -22.6, zf(0, -19) + .4, 2.6, 'xanh_mb', .15); hop(-22, 22, -22.4, -22.2, zf(0, -19) + .1, zf(0, -19) + .4, 'thep_t')
    lt(cn(-330, 330, d + 4, 330), -.2, .02, 'san_do'); lt(cn(-260, 260, -150, -26), -.15, .03, 'co'); lt(cn(-260, 260, -34, -26), -.15, .05, 'nhua_tp'); dai([(-260, -101), (260, -101)], 14, -.1, .06, 'nhua_tp')
    for i, x in enumerate(range(-268, 280, 48)): may_bay(x, d + 34, 270, ('xanh_mb', 'do_mb', 'thep_t', 'xanh_mb')[i % 4]); ong([(x + 6, d - 2, 6.0), (x + 9, d + 14, 5.4), (x + 4, d + 22, 5.2)], 1.7, 1.6, 'trang_cau', 8)
    for i in range(18): x = -238 + 28 * i; [cay('dua', x, -31 - 14 * (i % 2), .9, lon=True), i % 3 == 0 and cay('phuong_vi', x + 9, -74, 1.0, lon=True), i % 3 == 1 and cay('bang_lang', x + 5, -84, 1.0, lon=True)]
def xe_do(x, y, R): m = ('trang_mb', 'thep_t', 'dem_mb', 'do_mb', 'trang_mb')[R.randrange(5)]; hop(x - .9, x + .9, y - 2.2, y + 2.2, .3, .95, m); khoi([(x + a, y + b_, h) for a, b_, h in ((-.85, -1.3, .95), (.85, -1.3, .95), (.85, 1.6, .95), (-.85, 1.6, .95), (-.7, -.6, 1.5), (.7, -.6, 1.5), (.7, 1.1, 1.5), (-.7, 1.1, 1.5))], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], 'dem_mb'); hop(x - .7, x + .7, y - .6, y + 1.1, 1.49, 1.54, m)
from bieu_tuong_lt import ga_long_thanh
CT4 = dict(ba_son=cau_ba_son, cau_rong=cau_rong, long_bien=cau_long_bien, nhat_tan=cau_nhat_tan, tan_son_nhat=ga_t3, long_thanh=ga_long_thanh)
