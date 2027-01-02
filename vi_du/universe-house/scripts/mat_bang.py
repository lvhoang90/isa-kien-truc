# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Mặt bằng 3D từng tầng Universe House: cắt ngang tường ở 2,3 m, nhìn từ trên.  python mat_bang.py <tầng 1..8> <thư mục ra> <số mẫu> <bề rộng>"""
import sys, os, re
t = int(sys.argv[1]) - 1; RA, SPP, RONG = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); sys.argv = ['x', 'mb', RA, str(SPP), str(RONG)]
# nạp nguyên phần khai báo của canh.py vào đây để mặt bằng và phối cảnh dùng chung một mô hình
s0 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'canh.py'), encoding='utf8').read(); exec(s0[:s0.index("if __name__ == '__main__':")]); os.makedirs(RA, exist_ok=True)
TT = [[(list(g.exterior.coords), []) for g in da(RB.san(k))] for k in range(8)]; MG = RB; MGIO = False
import bmesh; from shapely.geometry import box, LineString
BJ = json.load(open(DL + 'bo_tri.json')); BJ['loi'] = [q for q in BJ['loi'] if q[0] not in BJ['loi_bo'].get(str(t), [])]; BJ['cua'] = [tuple(q) for q in BJ['cua']]; D = BJ['tang'][t]; z = Z[t] if t else 0.; CAT, CATV = 2.3, 2.15; R = random.Random(40 + t); K.rn.seed(t); VC.R = R
import kieu_mat_bang as KT_; KT_.vat_lieu(); from kieu_mat_bang import *; RT = random.Random(90 + t); kt9 = vl('kinh_sang9', (.72, .84, .86), .12); kt9.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .30; kt9['be_mat'] = 'khong'; M['kinh_trong'] = kt9; M.update(tham_a=nhieu('tham_a', (.44, .47, .46), (.52, .55, .54), 40, .97), tham_b=nhieu('tham_b', (.52, .40, .29), (.60, .48, .36), 40, .97), tham_c=nhieu('tham_c', (.30, .38, .42), (.37, .45, .49), 40, .97)); M.update(tuong3=vl('tuong3', (.86, .84, .80), .6), dinh3=vl('dinh3', (.045, .04, .038), .5), tham=vl('tham', (.34, .36, .35), .95), tham2=vl('tham2', (.50, .36, .25), .95), da3=vl('da3', (.72, .70, .66), .3), dong3=vl('dong3', (.75, .42, .22), .25, .9), toi3=vl('toi3', (.10, .10, .11), .7), man3=vl('man3', (.02, .03, .04), .15))
ps = [Polygon(a) for a, _ in TT[t]]; san = unary_union(ps); LT = Polygon()
da = lambda g: [g] if g.geom_type == 'Polygon' else [q for q in getattr(g, 'geoms', []) if q.geom_type == 'Polygon']
# sàn có ô thang: cắt theo phương đứng để không có lỗ
HO = [(a + (b - a) / 2 + .04, b - .09, c + 1.29, e - 1.29) for k, a, b, c, e in BJ['loi'] if k == 'thang'] + [(a + 1.29, b - 1.29, c + (e - c) / 2 + .04, e - .09) for k, a, b, c, e in BJ['loi'] if k == 'thang_x'] if t else []
def sanlt(g, z0, z1, m):
    for a, b, c, e in HO: g = g.difference(box(a, c, b, e))
    xs_ = sorted({0., 40.} | {(a + b) / 2 for a, b, c, e in HO})
    for x0, x1 in zip(xs_, xs_[1:]):
        for q in da(g.intersection(box(x0, 0, x1, 50))): q.area > .01 and lt(list(q.exterior.coords)[:-1], z0, z1, m)
THAP = san.difference(RB.cao2(t, .25)) if t else Polygon(); HO_D = Polygon(); SU = san
sanlt(SU, z - .30 if t else -.02, z + .004, 'san_t'); sanlt(SU.buffer(-.06), z + .006, z + .02, 'san_go')
if MGIO and t == 4:      # lối hạ thấp luồn dưới bụng mắt: đáy, bậc hai đầu, thành và tay vịn
    R5 = TC.TR; o5 = np.array([R5['cx'], R5['cy']]); ve5 = lambda s0, s1, a, b: [tuple(o5 + TC._d * s + TC._n * q) for s, q in ((s0, a), (s0, b), (s1, b), (s1, a))]; L5 = (R5['bac'] - 1) * R5['mat']; h5 = R5['ha'] / R5['bac']
    lt(ve5(R5['s0'] - L5, R5['s1'] + L5, -.65, .65), z - R5['ha'] - .2, z - R5['ha'], 'san_t'); lt(ve5(R5['s0'], R5['s1'], -.6, .6), z - R5['ha'] + .002, z - R5['ha'] + .02, 'da3')
    for i in range(R5['bac'] - 1):
        for e, g in ((R5['s0'], -1), (R5['s1'], 1)): a, b = sorted((e + g * i * R5['mat'], e + g * (i + 1) * R5['mat'])); lt(ve5(a, b, -.6, .6), z - R5['ha'], z - R5['ha'] + h5 * (i + 1), 'da3')
    for q in (-1, 1): a, b = sorted((q * .6, q * .65)); lt(ve5(R5['s0'] - L5, R5['s1'] + L5, a, b), z - R5['ha'], z + .03, 'tuong3'); lt(ve5(R5['s0'] - L5, R5['s1'] + L5, *sorted((q * .615, q * .645))), z + .86, z + .90, 'inox'); [lt(ve5(s, s + .03, *sorted((q * .615, q * .645))), z + .02, z + .87, 'inox') for s in np.arange(R5['s0'] - L5, R5['s1'] + L5, 1.15)]
if MGIO and t == 6:      # nền nâng 20 cm phủ qua ống thép, dốc 1:8
    cn = san.buffer(-.1); [sanlt(cn.intersection(box(*b)), z + .021, z + .02 + h, 'tham2') for b, h in [((6, 12.2, 10.8, 17.), .2)] + [((6, 17. + .2 * i, 12, 17.2 + .2 * i), .2 - .025 * (i + 1)) for i in range(7)] + [((10.8 + .2 * i, 12.2, 11. + .2 * i, 15), .2 - .025 * (i + 1)) for i in range(7)] + [((6, 12. - .2 * i, 10., 12.2 - .2 * i), .2 - .025 * (i + 1)) for i in range(7)]]
CUA = [(x, y, w) for x, y, h, w in BJ['cua_thang'] + BJ['cua']] + [(*p['cua'][:2], 1.3 if p['kieu'] == 'hoi' else .9) for p in D['phong']] + [(p['cua2'][0], p['cua2'][1], 1.3) for p in D['phong'] if 'cua2' in p] + [(15.55, 21.3, 1.2), (14.1, 31.35, 1.2)] + ([q[:2] + (q[3],) for q in RB.CUA_RA] if not t else []); HC = {(x, y): h for x, y, h, w in BJ['cua_thang'] + BJ['cua']}; HC.update({tuple(p['cua'][:2]): p['cua'][2] for p in D['phong']}); HC.update({tuple(p['cua2'][:2]): p['cua2'][2] for p in D['phong'] if 'cua2' in p}); TM = {(12.3, 21.7), (12.3, 23.7)}; HC.update({(15.55, 21.3): 90, (14.1, 31.35): 0}); HC.update({q[:2]: q[2] for q in RB.CUA_RA} if not t else {})
_SO = [0]
def vach(a, b, day, m, h=CAT, mu='mu3'):
    """Vách a-b có chừa ô cửa nằm trên nó."""
    _SO[0] += 1; day -= .0015 * (_SO[0] % 7); h -= .0012 * (_SO[0] % 7); a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a)      # lệch li ti: hai phòng chung vách không còn mặt trùng khít gây vệt đen
    if L < .02: return
    u = (b - a) / L; n = np.array([-u[1], u[0]]) * day / 2; c = []
    for x, y, w in CUA:
        p = np.array([x, y]) - a; s = p @ u
        if abs(p @ n) / (day / 2) < .12 and 0 < s < L: c.append((s - w / 2, s + w / 2, (x, y)))
    c.sort(key=lambda q: q[0]); s0_ = -day / 2; doan_ = []
    for p, q, _ in c: doan_.append((s0_, p)); s0_ = q
    doan_.append((s0_, L + day / 2))
    for p, q in doan_:
        if q - p > .03: P = [tuple(a + u * p + n), tuple(a + u * p - n), tuple(a + u * q - n), tuple(a + u * q + n)]; lt(P, z + .005, z + h, m); lt(P, z + h, z + h + .012, mu)
    for p, q, k in c:
        if k in TM: P = [tuple(a + u * p + n * .5), tuple(a + u * p - n * .5), tuple(a + u * q - n * .5), tuple(a + u * q + n * .5)]; lt(P, z + .01, z + h, 'inox'); lt(P, z + h, z + h + .01, 'dinh3')
        elif k in HC:
            g_ = math.radians(HC[k]); ra_ = np.array([math.cos(g_), math.sin(g_)]) * (1 if k in ((19.2, 24.1), (19.2, 26.3)) or t == 0 and k in {q[:2] for q in RB.CUA_RA} else -1); e = a + u * p; f_ = e + ra_ * (q - p) * .97; v = u * .02; lt([tuple(e), tuple(e + v * 2), tuple(f_ + v * 2), tuple(f_)], z + .02, z + h, 'go' if k not in ((21.85, 10.8), (10.35, 30.8)) else 'dong3')
if t == 3:      # nhìn xuống hội trường tầng dưới
    hoi_truong(z - 3.6, 3.6); a, b, c, e = RB.HOI; [lt(P, z - 3.6, z - .05, 'go_sang') for P in ([(a, c - .1), (b, c - .1), (b, c), (a, c)], [(a - .1, c - .1), (a, c - .1), (a, e), (a - .1, e)], [(b, c - .1), (b + .1, c - .1), (b + .1, e), (b, e)])]; hop(a, b, e - .05, e, z - 3.6, z + .02, 'go_sang'); hop(a + 2.8, b, e - .03, e, z + .02, z + 1.15, 'kinh_trong'); hop(a + 2.8, b, e - .04, e + .01, z + 1.15, z + 1.19, 'inox')
# lõi
def thang3(a, b, c, e):
    m = (a + b) / 2
    n = 10; y0, y1 = c + 1.29, e - 1.29; d_ = (y1 - y0) / n
    for i in range(n): zc = .165 * (i + 1); hop(a + .09, m - .04, y0 + i * d_, y0 + (i + 1) * d_, z + .02, z + zc - .035, 'nhe'), hop(a + .09, m - .04, y0 + i * d_ - .02, y0 + (i + 1) * d_, z + zc - .035, z + zc, 'go_sang'); t and hop(m + .04, b - .09, y0 + i * d_, y0 + (i + 1) * d_, z - .165 * (i + 1) - .17, z - .165 * (i + 1), 'da3')
    hop(m - .03, m + .03, y0, y1, z + .02, z + CAT - .2, 'inox'); t and hop(m + .04, b - .09, y0, y1, z - 2.2, z - 2.1, 'toi3')
    if t: [hop(p, q, r_, s_, z - 2.2, z - .005, 'tuong3') for p, q, r_, s_ in ((m - .02, m + .04, y0 - .06, y1 + .06), (b - .09, b - .03, y0 - .06, y1 + .06), (m - .02, b - .03, y0 - .06, y0), (m - .02, b - .03, y1, y1 + .06))]      # giếng thang kín bốn mặt, nhìn xuống không thủng nền
for k, a, b, c, e in BJ['loi']:
    hop(a, b, c, e, z + .02, z + .034, {'wc_nu': 'gach_wc', 'wc_nam': 'gach_wc', 'wc_tn': 'gach_wc', 'dem': 'tham2', 'tm': 'toi3', 'kt': 'toi3'}.get(k, 'da3')) if not (t and k.startswith('thang')) else None
    for p, q in (((a, c), (b, c)), ((b, c), (b, e)), ((b, e), (a, e)), ((a, e), (a, c))): vach(p, q, .16, 'gach_mt' if k == 'tm' and not any(box(a_, c_, b_, e_).distance(Point((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)) < .06 for k_, a_, b_, c_, e_ in BJ['loi'] if k_ not in ('tm', 'kt')) else 'son')
    if k.startswith('wc'): d9 = .092; [vach(p, q, .02, 'gach_wc', CAT - .02) for p, q in (((a + d9, c + d9), (b - d9, c + d9)), ((b - d9, c + d9), (b - d9, e - d9)), ((b - d9, e - d9), (a + d9, e - d9)), ((a + d9, e - d9), (a + d9, c + d9)))]
    if k == 'thang_x':
        with khung(b, c, 90, 0): thang3(0, e - c, 0, b - a)
    m = (a + b) / 2
    if k == 'thang':
        thang3(a, b, c, e)
    if k == 'tm': hop(a + .14, b - .14, c + .14, e - .14, z + .03, z + .06, 'da_sang2'); [hop(p, q, r_, s_, z + .05, z + CAT - .05, 'inox') for p, q, r_, s_ in ((a + .14, a + .18, c + .14, e - .14), (a + .14, b - .14, e - .18, e - .14))]
    if k.startswith('wc') and not (k == 'wc_nu' and not t):
        nn = 1 if k == 'wc_tn' else 2
        for i in range(nn): do('bon_cau', a + .55 + 1.0 * i, e - .48, 180, z + .03); i and hop(a + .55 + 1.0 * i - .51, a + .55 + 1.0 * i - .49, e - 1.35, e - .08, z + .15, z + CAT, 'go_sang')
        do('chau_rua', b - .34, c + .55, 90, z + .03)
# vách kính sát vỏ: lùi theo chỗ vỏ nghiêng vào trong
for p in (ps):
    q = list(p.buffer(-.05).simplify(.04).exterior.coords)
    for a, b in zip(q, q[1:]):
        if MGIO and t == 4 and LineString([a, b]).distance(HO_D) < .05: continue
        a, b = np.array(a), np.array(b); L = np.linalg.norm(b - a); n = np.array([-(b - a)[1], (b - a)[0]]) / max(L, 1e-6) * .012; (lt([tuple(a + n), tuple(a - n), tuple(b - n), tuple(b + n)], z + .02, z + CATV, 'kinh_trong'), lt([tuple(a + n * 2), tuple(a - n * 2), tuple(b - n * 2), tuple(b + n * 2)], z + CATV, z + CATV + .04, 'nhom')) if not t else lt([tuple(a + n * 3), tuple(a - n * 3), tuple(b - n * 3), tuple(b + n * 3)], z + .02, z + .12, 'nhe')
for x, y, h, w in BJ['cua_chinh'] if not t else []:
    with khung(x, y, h - 90, z): [hop(s * w / 2 - .05, s * w / 2 + .05, -.09, .09, .0, CAT, 'dinh3') for s in (-1, 1)]; hop(-.03, .03, -.05, .05, .0, CAT, 'dinh3'); hop(-w / 2, w / 2, .25, 1.45, .0, .03, 'tham')
MAUP = [('son_gom', 'v_cat', 'song'), ('son_la', 'v_la', 'cay'), ('son_cham', 'v_cham', 'gio'), ('son_vang', 'v_gom', 'doi'), ('son_bien', 'v_bien', 'bien')]; _p = [t]
TRG = []      # chướng ngại để tìm chỗ đặt chậu cây
mau_ng = ['h', 'r', 'i']; TEN = []
for p in D['phong']:
    g = Polygon(p['dg']); a, b, c, e = g.bounds[0], g.bounds[2], g.bounds[1], g.bounds[3]; cx, cy = g.centroid.x, g.centroid.y; W, H = b - a, e - c; q = p['dg']; k = p['kieu']; _p[0] += 1; MP_ = MAUP[_p[0] % 5]; gc = math.radians(p['cua'][2]); dc = np.array([math.cos(gc), math.sin(gc)]); lt(q[:-1], z + .02, z + .032, {'hop': MP_[1], 'hoi': 'tham_ht', 'rap': 'v_cham', 'gd': 'v_cat'}.get(k, 'da3')); vien = san.exterior if san.geom_type == 'Polygon' else unary_union([s.exterior for s in ps])
    for u, v in zip(q, q[1:]):
        if Point((u[0] + v[0]) / 2, (u[1] + v[1]) / 2).distance(vien) < .12: continue
        mid = np.array([(u[0] + v[0]) / 2, (u[1] + v[1]) / 2]); n1 = np.array([v[1] - u[1], u[0] - v[0]]); n1 = n1 / max(1e-6, np.linalg.norm(n1)); n1 = n1 if n1 @ (mid - np.array([cx, cy])) > 0 else -n1; doi = n1 @ dc < -.5; Lm = math.dist(u, v)
        vach(u, v, .10, ('kinh_trong' if n1 @ dc > .5 else MP_[0] if doi else 'son') if k in ('hop', 'gd') else 'go_sang' if k in ('rap', 'hoi') else 'son')
        if k in ('hop', 'gd') and not (n1 @ dc > .5) and Lm > 1.6:
            with khung(mid[0] - n1[0] * .055, mid[1] - n1[1] * .055, math.degrees(math.atan2(-n1[1], -n1[0])) - 90, z): (hop(-.85, .85, 0, .05, .95, 1.92, 'den_nhua') if doi and k == 'hop' else ke_treo_tuong(-min(.9, Lm / 2 - .3), min(.9, Lm / 2 - .3), (1.15, 1.55), .22, _p[0] * 7) if k == 'gd' and doi else khung_tranh(MP_[2], 0, 1.5, min(1.3, Lm - .7), .8))
            # mặt ngoài vách: tranh lớn
            with khung(mid[0] + n1[0] * .055, mid[1] + n1[1] * .055, math.degrees(math.atan2(n1[1], n1[0])) - 90, z): Lm > 2.4 and khung_tranh(MAUP[(_p[0] + 2) % 5][2], 0, 1.5, 1.2, .8)
    if k == 'hop':
        n = p['so']; h2 = W >= H; L = min((n // 2 - (1 if n > 8 else 0)) * .62 + .3, (W if h2 else H) - 1.5); kk = (n - (2 if n > 8 else 0)) // 2; y_ = cy + (.2 if h2 else .3)
        with khung(cx, y_, 0 if h2 else 90, z + .03):
            hop(-L / 2, L / 2, -.55, .55, .71, .75, 'go_sang'); hop(-L / 2 + .5, L / 2 - .5, -.12, .12, 0, .71, 'dinh3')
            for i in range(kk):
                for s in (-1, 1): do('ghe_xoay', -L / 2 + L * (i + .5) / kk, s * .85, 0 if s < 0 else 180)
            if n > 8: do('ghe_xoay', L / 2 + .42, 0, 90); do('ghe_xoay', -L / 2 - .42, 0, -90)
            for i in range(max(1, kk - 1)): do('may_tinh_xach_tay', -L / 2 + L * (i + .6) / kk, -.3, 0, .75)
        for i in range(2): s = (-1, 1)[i]; w = -L / 2 + L * (i + .5) / kk; x1, y1_, g1 = (cx + w, y_ + s * .85, 0 if s < 0 else 180) if h2 else (cx - s * .85, y_ + w, 90 if s < 0 else 270); g1 = g1 if h2 else (270 if s > 0 else 90); ngoi(R.choice(mau_ng), x1, y1_, g1 if h2 else (-90 if x1 < cx else 90), z + .03)
    if k == 'kt_': do('ban_lam_viec', cx - .2, c + .5, 180, z + .03); do('ghe_xoay', cx - .2, c + 1.2, 180, z + .03); ngoi('h', cx - .2, c + 1.2, 180, z + .03)
    if k == 'hoi': hoi_truong(z, CAT)
    if k == 'rap':
        hop(a + 1.0, b - 1.4, e - 1.9, e - .9, z + .03, z + .20, 'san_go'); hop(a + 1.6, b - 2.0, e - .55, e - .50, z + .2, z + CAT, 'man3'); nguoi('k', (a + b) / 2 - .2, e - 1.4, 0, z + .2)
        for y in np.arange(c + 2.1, e - 2.0, .95):
            for x in np.arange(a + .7, b - .5, .58):
                if abs(x - (a + b) / 2) > .5 and g.buffer(-.45).contains(box(x - .2, y - .2, x + .2, y + .2)): do('ghe_nem', x, y, 0, z + .03); R.random() < .3 and ngoi(R.choice(mau_ng), x, y, 0, z + .03)
    if k == 'bep':
        tr_ = p['cua'][2] != 90; gb = da(g.buffer(-.06))[0].bounds; W_ = gb[2] - gb[0]; L_ = W_ - .05; tl_ = L_ > 2.0
        with (khung(gb[2] - .02, gb[3], 180, z + .03) if tr_ else khung(gb[0] + .02, gb[1], 0, z + .03)): quay_bep(L_, (.95 if tl_ else .4), L_ - .42, tl_); do_bep((1.45 if tl_ else .85), .22, .89, _p[0]); noi(L_ - .29, .30, .925)
        H > 2.3 and (do('ban_tron', cx + .1, cy + (-.5 if tr_ else .5), 0, z + .03, .85), [do('ghe_nem', cx + .1 + s_ * .62, cy + (-.5 if tr_ else .5), -s_ * 90, z + .03) for s_ in (-1, 1) if W > 2.2], cay_nho(cx + .1, cy + (-.5 if tr_ else .5), z + .66, .9))
    if k == 'gd':
        s = 1 if p['cua'][2] == 180 else -1; x, y = cx + s * .6, cy + .45; kk = 90 * s
        with khung(x, y, kk, z + .03): do('ban_lam_viec', 0, 0, 0, 0, (1.25, 1.1, 1)); do('ghe_xoay', 0, -.75, 0); do('may_tinh_xach_tay', 0, -.05, 0, .745); do('ghe_nem', -.45, .85, 180); do('ghe_nem', .45, .85, 180)
        a_ = math.radians(kk); ngoi(R.choice(mau_ng), x + .75 * math.sin(a_), y - .75 * math.cos(a_), kk, z + .03); cay_chau(cx, e - .5, 1.5, z + .03)
    if k == 'truc': do('ban_lam_viec', cx - .3, cy + .4, 90, z + .03); do('ghe_xoay', cx + .45, cy + .4, 90, z + .03); ngoi('h', cx + .45, cy + .4, 90, z + .03); do('tu_ho_so', a + .95, e - .35, 180, z + .03)
for k, x, y in D['khu']:
    do_khu(k, x, y, z + .03)
    if k == 'sofa':
        lt([(x + 1.35 * math.cos(q) , y + 1.2 * math.sin(q)) for q in np.arange(28) * 2 * math.pi / 28], z + .02, z + .036, ('v_cat', 'v_gom', 'v_cham')[(t + int(x)) % 3]); do('sofa', x, y + .72, 180, z + .03); do('ban_tra', x, y - .1, 0, z + .03, .8); [do('ghe_thu_gian', x + s * .78, y - .78, -s * -22, z + .03) for s in (-1, 1)]
        R.random() < .8 and ngoi(R.choice(mau_ng), x + .5, y + .66, 180, z + .03); cay_nho(x + .08, y - .1, z + .35, .8)
    if k == 'an':
        do('ban_tron', x, y, 0, z + .03, (1.75, 1.75, 1))
        for i in range(8): q = i * math.pi / 4; do('ghe_nem', x + .98 * math.cos(q), y + .98 * math.sin(q), math.degrees(q) + 90, z + .03); i in (1, 4, 6) and ngoi(mau_ng[i % 3], x + .98 * math.cos(q), y + .98 * math.sin(q), math.degrees(q) + 90, z + .03)
    if k == 'le_tan': hop(x - 1.4, x + 1.4, y - .55, y + .1, z + .03, z + 1.02, 'go_dung'); hop(x - 1.45, x + 1.45, y - .6, y + .15, z + 1.02, z + 1.06, 'da_sang'); hop(x - 1.38, x + 1.38, y - .57, y - .555, z + .08, z + .12, 'led'); [do('ghe_xoay', x + s * .6, y + .6, 180, z + .03) for s in (-1, 1)]; ngoi('r', x - .6, y + .6, 180, z + .03); nguoi('e', x + .5, y - 1.3, 180, z + .02)
    if k == 'cafe': hop(x + .45, x + 1.0, y - 1.8, y + 1.8, z + .03, z + 1.0, 'go_dung'); hop(x + .40, x + 1.02, y - 1.85, y + 1.85, z + 1.0, z + 1.04, 'da_sang'); [do('ghe_bar', x + .1, y + s, 0, z + .03) for s in (-1.2, -.4, .4, 1.2)]; hop(x + .55, x + .95, y + .9, y + 1.5, z + 1.04, z + 1.4, 'inox'); nguoi('p', x - .5, y - .4, 90, z + .02)
cum = unary_union([Point(x, y).buffer(1.02, cap_style=3) for x, y, k in D['ban']]).buffer(.45, join_style=2).buffer(-.45, join_style=2) if D['ban'] else Polygon(); can3 = unary_union([box(a, c, b, e).buffer(.12) for k, a, b, c, e in BJ['loi']] + [Polygon(p['dg']).buffer(.12) for p in D['phong']])
if MGIO and t == 4: can3 = can3.union(HO_D.buffer(.1))
for i, g in enumerate(da(cum.intersection(san.buffer(-.25)).difference(can3))):      # thảm dưới từng cụm bàn
    if g.area > 3 and not g.interiors: lt(list(g.exterior.coords)[:-1], z + .021, z + .027, ('tham_a', 'tham_b', 'tham_c')[(i + t) % 3])
for k, a, b, c, e in BJ['loi']:      # tranh lớn trên tường thang nhìn ra sàn
    if k == 'thang':
        for x, y, g in ((a - .085, (c + e) / 2, 90), (b + .085, (c + e) / 2, -90)):
            if san.contains(Point(x + (.9 if g < 0 else -.9), y)) and not any(box(a_, c_, b_, e_).buffer(.5).contains(Point(x + (.6 if g < 0 else -.6), y)) for k_, a_, b_, c_, e_ in BJ['loi'] if (a_, c_) != (a, c)):
                with khung(x, y, g, z): khung_tranh(MAUP[(t + int(x)) % 5][2], 0, 1.45, 2.2, 1.0)
a, b, c, e = 14.1, 19.2, 30.0, 32.7
for y, g in ((c - .085, 180), (e + .085, 0)):
    if san.contains(Point(16.6, y + (-.9 if g else .9))):
        with khung(16.6, y, g, z): khung_tranh(MAUP[(t + g) % 5][2], 0, 1.45, 2.4, 1.0)
for x, y, k in D['ban']: tren_ban(x, y, k, z + .02, RT)
for x, y, k in D['ban']:
    do('ban_lam_viec', x, y, k, z + .02); a = math.radians(k); gx, gy = x + .72 * math.sin(a), y - .72 * math.cos(a); do('ghe_xoay', gx, gy, k + R.uniform(-9, 9), z + .02); R.random() < .8 and do('may_tinh_xach_tay', x + .04 * math.sin(a), y - .04 * math.cos(a), k, z + .765); R.random() < .42 and ngoi(R.choice(mau_ng), gx, gy, k, z + .02)
# chậu cây và người đi lại: chỗ trống sát vỏ
VA = unary_union([THAP.buffer(.35), HO_D.buffer(1.0)] + [] + [Point(x, y).buffer(1.8) for x, y, h, w in (BJ['cua_chinh'] if not t else [])] + [box(a, c, b, e).buffer(1.25) for k, a, b, c, e in BJ['loi']] + [Polygon(p['dg']).buffer(.35) for p in D['phong']] + [Point(p['cua'][:2]).buffer(1.5) for p in D['phong']] + [Point(x, y).buffer(1.25) for x, y, k in D['ban']] + [Point(x, y).buffer(2.3 if k == 'cafe' else 1.9) for k, x, y in D['khu']]); dd = []
for p in ps:
    vg = (p.intersection(MG.cat(z + 1.9, .6)) if t else p).buffer(-.9)
    for v in (da(vg)[0].exterior,):
        for s in np.arange(0, v.length, .3):
            o = v.interpolate(s)
            if not VA.contains(o) and all(o.distance(q) > 1.9 for q in dd) and len(dd) < 12 and (t or o.y > 19): dd.append(o); cay_chau(o.x, o.y, R.uniform(1.2, 1.8), z + .02)
TR_ = san.buffer(-1.0).difference(VA.buffer(-.1)); n = 0
for _ in range(400):
    x, y = R.uniform(7, 25), R.uniform(7, 35)
    if n < (4 if t else 6) and TR_.contains(Point(x, y)) and all(math.dist((x, y), (q.x, q.y)) > 1.1 for q in dd): nguoi('eftupj'[n % 6], x, y, R.random() * 360, z + .02); dd.append(Point(x, y)); n += 1
if MGIO and t == 5:
    cau(); a, b = CAU['a'], CAU['b']; [nguoi(m, *(a + (b - a) * s_)[:2], k, z) for m, s_, k in (('e', .34, 200), ('f', .46, 30), ('u', .72, 318))]
if t == 0: san_vuon(); [nguoi(m, x, y, g, .0) for m, x, y, g in (('hk01', 17.2, 13.6, 200), ('hk06', 12.6, 14.2, 320), ('hk03', 5.2, 9.6, 20))]
K.GOC_CAY.clear(); chot(); bpy.context.view_layer.update(); VG = san.union(box(RB.HOI[0], RB.HOI[2], RB.HOI[1], RB.HOI[3])).buffer(.3) if t in (2, 3) else san.buffer(.3)
for o in list(K.sc.objects):      # đồ lạc ra ngoài mép sàn: bỏ
    l = o.matrix_world.translation
    if t and l.length > .1 and not VG.contains(Point(l.x, l.y)): print('LẠC', o.name, [round(v, 1) for v in l], flush=True); bpy.data.objects.remove(o)
cu = set(K.sc.objects); M['guong_troi'] = vl('guong_mo', (.66, .71, .76), .5, .3); M['guong_troi']['be_mat'] = 'khong'
for k_ in [q for q in M if re.fullmatch(r'k\d', q)]:      # kính vỏ trong mặt bằng: giữ màu, bỏ soi bóng để đồ đạc không in lại thành mảnh lạ
    c_ = {'k4': (.85, .55, .22), 'k5': (.85, .55, .22), 'k8': (.80, .30, .18), 'k7': (.45, .60, .82)}.get(k_, (.72, .84, .88)); m_ = vl('mb_' + k_, c_, .7); m_.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .32; m_.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = 0; m_['be_mat'] = 'khong'; print('kính', k_); M[k_] = m_
vo(); cot_guong() if t == 0 else None

bpy.context.view_layer.update()
for o in [o for o in K.sc.objects if o not in cu]:
    if o.type == 'MESH' and (o.data.name[:3] in ('vo_', 'cot') or t == 0 and o.location.length < .1):
        bm = bmesh.new(); bm.from_mesh(o.data)
        for h, s in ((z + .03 if t == 4 and o.data.name.split('.')[0] in ('vo_m7', 'vo_k7', 'vo_guong_ro', 'vo_guong_troi') else z - (.42 if t else .0), -1), (z + CATV, 1)): bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, h), plane_no=(0, 0, s), clear_outer=True)
        bm.to_mesh(o.data); bm.free()
    elif not (z - .8 < o.location.z < z + 2.4): bpy.data.objects.remove(o)
if t == 0: [bpy.data.objects.remove(o) for o in list(K.sc.objects) if o.type == 'MESH' and o.location.length > .1 and o.dimensions.z > 3.2]
KT_.nen(z if t else 0., t) if t else None; KT_.anh_sang()
ng_ = san.union(box(RB.HOI[0], RB.HOI[2], RB.HOI[1], RB.HOI[3])).bounds if t in (2, 3) else san.bounds; yy = (ng_[1] + ng_[3]) / 2 - (.7 if t in (2, 3) else 0); o = may((16. - 19.5, yy, z + 33.5), (15.9, yy, z), {3: .87, 4: .90}.get(t, 1.) * min(50, 43 * 27 / (ng_[3] - ng_[1]), 43 * 20 / (ng_[2] - ng_[0]))) if t else may((16. - 20., 21.6, 35.), (16.0, 21.6, 0), 42)
print('vật', len(K.sc.objects), flush=True); chup(f'{RA}/t{t + 1}.png', SPP, RONG, (3, 2)); os._exit(0)
