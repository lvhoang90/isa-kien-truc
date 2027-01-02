# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Bố trí thiết bị cơ điện trên từng tầng và đi tuyến từ trục kỹ thuật, tự kiểm độ phủ và va chạm. Đơn vị mét."""
import os, math, numpy as np, shapely
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union, nearest_points
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from me_tinh import LUX, LPD, GIO_TUOI
O_ = .25      # ô lưới đi tuyến
R_KHOI, R_TUONG, SPR_CACH, SPR_TUONG, SPR_MIN = 7.2, 5.1, 4.0, 2.0, 1.5      # TCVN 7568-14:2025; TCVN 7336:2021
R_LOA, R_WIFI, R_BINH, R_NUT = 6.0, 11.0, 20.0, 45.0      # loa, wifi: giả định; bình: QCVN 10:2025/BCA; nút ấn: TCVN 7568-14
# dải cao độ trong trần, tính từ đáy sàn trên xuống (m): mỗi hệ một dải riêng nên tuyến cắt nhau không đụng
DAI = {'thoat': (.05, .35), 'ngung': (.05, .35), 'gio': (.36, .51), 'hut': (.36, .51), 'chua_chay': (.52, .62), 'cap_nuoc': (.63, .67), 'lanh': (.68, .75), 'dien': (.76, .81), 'den': (.76, .81), 'nhe': (.82, .85), 'bao_chay': (.86, .88)}      # m dưới đáy sàn. Ống chữa cháy tới D80 (ngoài 89 mm); nước ngưng có bơm nâng, chảy dốc chung dải với ống thoát; đèn và ổ cắm chung thang cáp
TEN_HE = {'den': 'chiếu sáng', 'dien': 'động lực', 'lanh': 'ống môi chất', 'ngung': 'nước ngưng', 'nhe': 'điện nhẹ', 'bao_chay': 'báo cháy', 'chua_chay': 'chữa cháy', 'cap_nuoc': 'cấp nước', 'thoat': 'thoát nước', 'gio': 'ống gió tươi', 'hut': 'ống hút vệ sinh'}
DAY_MAY = .30      # dàn lạnh, quạt gió tươi chiếm 30 cm sát trần: tuyến ở các dải dưới phải đi vòng
R_NHIET, CACH_TUONG_BC = 3.6, .5      # đầu báo nhiệt cách nhau 7,2 m; đầu báo cách tường từ 0,5 m (TCVN 7568-14:2025)
def _ds(g): return [q for q in getattr(g, 'geoms', [g]) if q.geom_type == 'Polygon' and q.area > .3]
def nen(t, truc=()):
    """Phân vùng tầng: sàn, lõi, phòng, vùng thấp, không gian mở."""
    s = t['san'] if isinstance(t['san'][0][0], (list, tuple)) else [t['san']]; san = unary_union([Polygon(q).buffer(0) for q in s]).buffer(.01); loi = [(q, box(*q['h'])) for q in t['loi']]; L = unary_union([b for _, b in loi]) if loi else Polygon(); thap = unary_union([Polygon(q).buffer(0) for q in t.get('thap', []) if len(q) > 2]) if t.get('thap') else Polygon(); P = [(p, Polygon(p['dg']).buffer(0)) for p in t['phong']]; PH = unary_union([g for _, g in P]) if P else Polygon()
    mo = san.difference(unary_union([L, PH])).difference(thap).difference(unary_union([box(*q['o']) for q in truc]) if truc else Polygon()).buffer(-.25).buffer(.25); TH_ = san.difference(unary_union([L, PH])); return dict(thong=TH_, san=san, loi=loi, L=L, thap=thap, phong=P, mo=mo)
def _kc(a, B, vuong): x, y = np.abs(a[:, None, 0] - B[None, :, 0]), np.abs(a[:, None, 1] - B[None, :, 1]); return np.maximum(x, y) if vuong else np.hypot(x, y)
def nhin(g, a, B, r, vuong=0):
    """Ma trận: điểm B có nằm trong tầm r của a và không bị vách che."""
    shapely.prepare(g); d = _kc(a, B, vuong); M = d <= r; i, j = np.nonzero(M)
    if len(i): M[i, j] = shapely.covers(g, shapely.linestrings(np.stack([a[i], B[j]], 1)))
    return M
def phu(g, buoc, r, le=.3, tranh=None, cach=0, them=1, vach=1, thong=None, vuong=0, sat=.12, khe=None):
    """Lưới đều buoc x buoc dời cho vừa mặt bằng, thêm điểm ở góc còn hở, bỏ điểm thừa. vuong=1: mỗi thiết bị chỉ lo ô vuông cạnh 2r, nên hai thiết bị không cách quá 2r và không cách tường quá r. Trả về (các điểm, tỷ lệ phủ)."""
    ra = []; du = tong = 0
    for q in _ds(g):
        x0, y0, x1, y1 = q.bounds; X, Y = np.meshgrid(np.arange(x0 + .2, x1, .4), np.arange(y0 + .2, y1, .4)); S = np.c_[X.ravel(), Y.ravel()]; S = S[shapely.contains_xy(q, S[:, 0], S[:, 1])]
        if not len(S): continue
        tr = q.buffer(-min(le, .45 * 2 * q.area / q.length)); tr = tr if not tr.is_empty else q.buffer(-.02); cam = tr.difference(tranh) if tranh is not None and not tranh.is_empty else tr; cam = cam if not cam.is_empty else tr; qn = (q if thong is None else thong).buffer(.03); tot = None
        nhin_ = (lambda g, a, B, r: nhin(g, a, B, r, vuong)) if vach else lambda g, a, B, r: _kc(a, B, vuong) <= r
        if ra:      # mảnh trước đã che tới mảnh này thì không đặt thêm
            k = nhin_(qn, np.array(ra), S, r).any(0); du += k.sum(); tong += k.sum(); S = S[~k]
            if not len(S): continue
        if sat > .12 and q.area < 4 and q.buffer(-sat).is_empty: du += nhin_(qn, np.array(ra), S, r).any(0).sum() if ra else 0; tong += len(S); continue      # dải quá hẹp: không đặt sai khoảng cách, để hở và báo
        for a in np.arange(0, buoc, buoc / 5):
            for b in np.arange(0, buoc, buoc / 5):
                X, Y = np.meshgrid(np.arange(x0 + a, x1, buoc), np.arange(y0 + b, y1, buoc)); C = np.c_[X.ravel(), Y.ravel()]; C = C[shapely.contains_xy(cam, C[:, 0], C[:, 1])]
                if ra and cach and len(C): C = C[(np.hypot(C[:, None, 0] - np.array(ra)[None, :, 0], C[:, None, 1] - np.array(ra)[None, :, 1]) >= cach).all(1)]
                if not len(C): continue
                v = ((_kc(C, S, vuong) <= r).any(0)).sum() - 2.2 * len(C)
                if tot is None or v > tot[0]: tot = (v, C)
        C = tot[1] if tot else np.array([cam.representative_point().coords[0]]); M = nhin_(qn, C, S, r); lui = q.buffer(-sat); lui = lui if not lui.is_empty else q.buffer(-.12); hep = lui.difference(tranh) if tranh is not None else lui; S2 = S if vuong == 0 else np.vstack([S + d for d in ((0, 0), (.2, 0), (0, .2), (.2, .2))]); K = S2[shapely.contains_xy(hep, S2[:, 0], S2[:, 1])]      # dải hẹp cạnh lõi, sát vỏ vẫn đặt được
        if them and len(K):
            for luot in range(40):
                h0 = np.nonzero(~M.any(0))[0]
                if not len(h0): break
                K_ = K[np.hypot(K[:, None, 0] - S[None, h0, 0], K[:, None, 1] - S[None, h0, 1]).min(1) <= r * (1.42 if vuong else 1)] if len(K) * len(h0) < 4e7 else K; b_ = max(1, len(K_) * len(h0) // 60000); K_ = K_[luot % b_::b_]; C0 = len(C)
                if len(K_):
                    MK = nhin_(qn, K_, S[h0], r); con = np.ones(len(h0), bool)
                    while con.any():
                        n = (MK & con).sum(1).astype(float)
                        if cach: CA = np.vstack([C, np.array(ra)]) if ra else C; n[(np.hypot(K_[:, None, 0] - CA[None, :, 0], K_[:, None, 1] - CA[None, :, 1]) < cach).any(1)] = 0
                        k = n.argmax()
                        if n[k] < 1: break
                        C = np.vstack([C, K_[k]]); con &= ~MK[k]
                    if len(C) > C0: M = np.vstack([M, nhin_(qn, C[C0:], S, r)])
                if len(C) == C0 and luot >= b_ - 1 and sat > .3: lui = q.buffer(-.3); sat = .12; lui = lui.difference(q.buffer(-.56).buffer(.56)); K = S[shapely.contains_xy(lui.difference(khe) if khe is not None else lui, S[:, 0], S[:, 1])]; continue      # khe hẹp dưới 1 m: đặt giữa khe, báo cần xét
                if len(C) == C0 and luot >= b_ - 1:
                    if os.environ.get('SOI'): print('hở', round(r, 1), [tuple(map(float, S[j].round(1))) for j in h0[:8]])
                    break
            i = 0
            while i < len(C) and len(C) > 1:
                if np.delete(M, i, 0).any(0).sum() == M.any(0).sum(): C = np.delete(C, i, 0); M = np.delete(M, i, 0)
                else: i += 1
        du += M.any(0).sum(); tong += len(S); ra += [tuple(map(float, c)) for c in C]
    if os.environ.get('SOI') and du < tong: print('   hở', du, tong, round(r, 1))
    return ra, (du / tong if tong else 1.)
def rai(g, n, le=.5, tranh=None):
    """n điểm rải đều trong vùng g (chia cụm k trung bình, khởi tạo cố định)."""
    x0, y0, x1, y1 = g.bounds; X, Y = np.meshgrid(np.arange(x0 + .15, x1, .3), np.arange(y0 + .15, y1, .3)); S = np.c_[X.ravel(), Y.ravel()]; S = S[shapely.contains_xy(g, S[:, 0], S[:, 1])]; tr = g.buffer(-le); tr = tr.difference(tranh) if tranh is not None else tr; tr = tr if not tr.is_empty else g; K = S[shapely.contains_xy(tr, S[:, 0], S[:, 1])]; K = K if len(K) else S; n = min(n, len(K)); C = K[[0]]
    while len(C) < n: C = np.vstack([C, K[np.hypot(K[:, None, 0] - C[None, :, 0], K[:, None, 1] - C[None, :, 1]).min(1).argmax()]])
    for _ in range(25):
        w = np.hypot(S[:, None, 0] - C[None, :, 0], S[:, None, 1] - C[None, :, 1]).argmin(1); C = np.array([K[np.hypot(*(K - S[w == i].mean(0)).T).argmin()] if (w == i).any() else C[i] for i in range(n)])
    return [tuple(map(float, c)) for c in C]
def den_luoi(g, n, tranh=None):
    """Lưới đèn vuông đều, số đèn ít nhất là n. Bước lưới chẵn 0,15 m."""
    x0, y0, x1, y1 = g.bounds; tr = g.buffer(-.4); tr = tr if not tr.is_empty else g; best = None
    for b in np.arange(4.05, .95, -.15):
        for a in np.arange(0, b, .3):
            for c in np.arange(0, b, .3):
                X, Y = np.meshgrid(np.arange(x0 + a, x1, b), np.arange(y0 + c, y1, b)); k = shapely.contains_xy(tr, X.ravel(), Y.ravel()).sum()
                if k >= n and (best is None or k < best[0]): best = (k, np.c_[X.ravel(), Y.ravel()][shapely.contains_xy(tr, X.ravel(), Y.ravel())])
        if best: return [tuple(map(float, q)) for q in best[1]]
    return rai(g, n, .3)
class Tuyen:
    """Đi tuyến vuông góc trên lưới, tránh thang và giếng thang máy, hạn chế gãy khúc. Nhánh nối vào tuyến đã có."""
    def __init__(s, n, cam_them=None):
        g = n['san'].buffer(-.12); x0, y0, x1, y1 = g.bounds; s.x0, s.y0 = x0, y0; s.nx, s.ny = int((x1 - x0) / O_) + 1, int((y1 - y0) / O_) + 1; X, Y = np.meshgrid(x0 + O_ * np.arange(s.nx), y0 + O_ * np.arange(s.ny), indexing='ij'); s.P = np.c_[X.ravel(), Y.ravel()]; c = shapely.contains_xy(g, s.P[:, 0], s.P[:, 1]); w = np.ones(len(s.P))
        for q, b in n['loi']:
            k = shapely.contains_xy(b.buffer(.08), s.P[:, 0], s.P[:, 1])
            if q['kieu'] in ('tm', 'thang_may'): c &= ~k
            elif q['kieu'] == 'thang': w[k] = 150      # chỉ hệ phục vụ chính buồng thang, khoang đệm mới được đi qua; có kiểm ở dưới
            else: w[k] = 7
        for g_, c_ in cam_them or []: k = shapely.contains_xy(g_, s.P[:, 0], s.P[:, 1]); w[k] = np.maximum(w[k], c_)
        if not n['thap'].is_empty: w[shapely.contains_xy(n['thap'], s.P[:, 0], s.P[:, 1])] = 5
        s.ok = c; s.w = w; I = np.arange(len(s.P)).reshape(s.nx, s.ny); N = len(s.P); e = []
        for A, B, t in ((I[:-1].ravel(), I[1:].ravel(), 0), (I[:, :-1].ravel(), I[:, 1:].ravel(), N)): m = c[A] & c[B]; e.append((A[m] + t, B[m] + t, O_ * (w[A[m]] + w[B[m]]) / 2))
        k = np.nonzero(c)[0]; e.append((k, k + N, np.full(len(k), 1.2))); a, b, v = (np.concatenate(q) for q in zip(*e)); s.G = coo_matrix((v, (a, b)), (2 * N, 2 * N)).tocsr(); s.N = N
    def nut(s, p): d = np.hypot(*(s.P - np.array(p)).T); d = d + np.where((s.w >= 80) & (s.w < 150), .6, 0); d[~s.ok] = 1e9; return int(d.argmin())
    def cay(s, goc, dich):
        """Trả về danh sách đường gấp khúc và chiều dài tới từng đích."""
        g = s.nut(goc); cay = {g: 0.}; ra = [[tuple(goc), tuple(s.P[g])]] if math.dist(goc, s.P[g]) > .02 else []; dai = []
        for p in sorted(dich, key=lambda p: math.dist(p, goc)):
            k = s.nut(p); T = np.array(list(cay)); lim = float(np.abs(s.P[T] - s.P[k]).sum(1).min()) * 1.6 + 3; D, tr, _ = dijkstra(s.G, directed=False, indices=np.r_[T, T + s.N], min_only=True, return_predecessors=True, limit=lim)
            if not np.isfinite(D[k]) and not np.isfinite(D[k + s.N]): D, tr, _ = dijkstra(s.G, directed=False, indices=np.r_[T, T + s.N], min_only=True, return_predecessors=True)
            e = k if D[k] <= D[k + s.N] else k + s.N
            if not np.isfinite(D[e]): dai.append((p, None)); continue
            d = []
            while e >= 0: d.append(e % s.N); e = tr[e]
            d = [q for i, q in enumerate(d) if not i or q != d[i - 1]][::-1]; l = cay[d[0]]
            for a, b in zip(d, d[1:]): l += math.dist(s.P[a], s.P[b]); cay.setdefault(b, l)
            q = [tuple(map(float, s.P[i])) for i in d] + ([tuple(p)] if math.dist(p, s.P[k]) > .02 else [])
            if len(q) > 1: ra.append(list(LineString(q).simplify(.001).coords))
            dai.append((p, l + math.dist(p, s.P[k])))
        return ra, dai
def gan_vach(g, p, xa=.12):
    """Điểm trên vách của vùng g gần p nhất, lùi vào trong xa mét."""
    b = g.boundary; q = b.interpolate(b.project(Point(p))); c = g.buffer(-xa); c = c if not c.is_empty else g; b = c.boundary; r = b.interpolate(b.project(q)); return (r.x, r.y)
def thoat_tang(D, i):
    """Tuyến thoát nước của tầng i. Ống này nằm trong trần tầng i - 1, nên nước ngưng của tầng dưới phải tránh."""
    if i >= len(D['tang']): return []
    n = nen(D['tang'][i], D['truc']); tn = [k for k in D['truc'] if k['kieu'] == 'nuoc']; T = Tuyen(n); ra = []
    P = [b.centroid.coords[0] for a, b in n['loi'] if a['kieu'] == 'wc' and a.get('xi')] + [g.centroid.coords[0] for p, g in n['phong'] if p['kieu'] == 'bep']
    for k in tn:
        m = [p for p in P if min(tn, key=lambda k: math.dist(p, k['ra'])) is k]
        if m: ra += [[((k['o'][0] + k['o'][2]) / 2, (k['o'][1] + k['o'][3]) / 2), tuple(k['ra'])]] + T.cay(k['ra'], m)[0]
    return ra
def cua_truc(D): return unary_union([box(*k['o']).union(LineString([((k['o'][0] + k['o'][2]) / 2, (k['o'][1] + k['o'][3]) / 2), k['ra']])) for k in D['truc'] if k['kieu'] == 'nuoc']).buffer(.6)
def bo_tri(D, R, i):
    t = D['tang'][i]; n = nen(t, D['truc']); q = R['lanh'][i]; gd = R['gia_dinh']; T = Tuyen(n); V = {}; C = {}; truc = {k['ten']: k for k in D['truc']}; td = [k for k in D['truc'] if k['kieu'] == 'dien']; tn = [k for k in D['truc'] if k['kieu'] == 'nuoc']; loi_ = lambda *k: [(a, b) for a, b in n['loi'] if a['kieu'] in k]; khac = lambda P, r: unary_union([Point(p).buffer(r) for p in P]) if P else Polygon()
    vung = [('mo', n['mo'])] + [(p['kieu'], g) for p, g in n['phong']]; lm, hs = gd['den_lm'], gd['he_so_anh_sang']
    # ---- đèn
    den = []; lux = []
    for k, g in vung:
        if g.area < 1: continue
        e = lm * hs['mo' if k == 'mo' else 'phong'] * hs['bao_tri']; m = max(1, math.ceil(LUX[k] * g.area / e)); P = den_luoi(g, m); den += P; lux.append((k, g.area, len(P), len(P) * e / g.area, LUX[k]))
    V['den'] = den; nho = [b.centroid.coords[0] for a, b in loi_('wc', 'dem', 'truc') if b.area > .8] + [(x, y) for a, b in loi_('thang') for x, y in ((b.centroid.x, b.bounds[1] + .65), (b.centroid.x, b.bounds[3] - .65))]; V['den_nho'] = nho
    # ---- điều hòa: dàn lạnh cassette
    may = []; 
    for v, (k, g) in zip(q['vung'], vung):
        if g.area < 1 or k == 'bep' and g.area < 8: continue      # bếp nhỏ lấy gió hút, không đặt dàn lạnh riêng
        tai = q['tong'] * (v['m2'] * .55 / q['san'] + .45 * max(v['nguoi'], 1) / max(1, sum(max(z['nguoi'], 1) for z in q['vung']))); may += [(p, k) for p in rai(g, max(1, math.ceil(tai / 7.1)), .95, khac(den, .8))]
    V['lanh'] = [p for p, _ in may]; can = khac(den, .55).union(khac(V['lanh'], .75))
    ng = n['san'].exterior if n['san'].geom_type == 'Polygon' else max(_ds(n['san']), key=lambda g: g.area).exterior; nt = max(1, math.ceil(q['gio_m3h'] / 1000)); khu = n['mo'].intersection(ng.buffer(1.6)).difference(can.buffer(.4)).difference(khac([e[:2] for e in t['loi_ra']], 1.8)); V['tuoi'] = rai(khu if khu.area > 1 else n['mo'], nt, .5)
    can = can.union(unary_union([box(x - .67, y - .67, x + .67, y + .67) for x, y in V['lanh']] + [box(x - .85, y - .65, x + .85, y + .65) for x, y in V['tuoi']]))
    V['su_co'], C['su_co'] = phu(n['mo'], 7.5, 7.5, .3, can.union(khac(den, .75)), thong=n['thong']); V['su_co'] += [b.centroid.coords[0] for a, b in loi_('dem')]; V['exit'] = [(e[0], e[1]) for e in t['loi_ra']]
    # ---- chữa cháy tự động
    if R['chay']['spr']:
        S_ = [g for _, g in vung] + [b.buffer(-.08) for a, b in loi_('wc', 'dem')]; V['spr'] = []; c = []
        for g in S_:
            p, h = phu(g, 3.8, SPR_TUONG, .35, can, SPR_MIN, vuong=1, thong=n['thong'] if g is n['mo'] else None); V['spr'] += p; c.append((h, g.area))
        C['spr'] = sum(a * b for a, b in c) / sum(b for _, b in c)
    # ---- báo cháy: mỗi phòng, khoang đệm, trục ít nhất một đầu báo
    can2 = can.union(khac(V.get('spr', []), .3)); V['khoi'] = []; c = []
    V['nhiet'] = []; tuong = unary_union([n['san'].boundary, n['L'].boundary] + [g.boundary for _, g in n['phong']])
    for k, g in vung + [('dem', b.buffer(-.08)) for a, b in loi_('dem')]:
        r_, ten_ = (R_NHIET, 'nhiet') if k == 'bep' else (R_TUONG, 'khoi'); p, h = phu(g, min(9.6, 2 * r_ - .4), r_, .6, can2.union(khac(V['lanh'], 1.)).union(tuong.buffer(CACH_TUONG_BC)) if k != 'dem' else can2, .8, vuong=1, sat=CACH_TUONG_BC, khe=can2.union(khac(V['lanh'], 1.)), thong=n['thong'] if k == 'mo' else None); V[ten_] += p; c.append((h, g.area))
    V['khoi'] += [b.centroid.coords[0] for a, b in loi_('truc')] + [(b.centroid.x, b.bounds[3] - 1.2) for a, b in loi_('thang')]; C['khoi'] = sum(a * b for a, b in c) / sum(b for _, b in c)
    V['tu_cc'] = []; V['nut'] = []; sat_bc = [p for p in V['khoi'] + V['nhiet'] if Point(p).distance(tuong) < CACH_TUONG_BC - .02 and not any(b.contains(Point(p)) for a, b in loi_('truc'))]; rong_ = n['mo'].buffer(-.56).buffer(.56); hep_bc = [p for p in sat_bc if n['mo'].contains(Point(p)) and not rong_.contains(Point(p))]; sat_bc = [p for p in sat_bc if p not in hep_bc]
    for e in t['loi_ra'][:max(2, R['chay']['tia'])]:
        p = (e[0] - .9 * math.cos(math.radians(e[3] if len(e) > 3 else 0)), e[1]); a = gan_vach(n['mo'], p, .2); V['tu_cc'].append(a); pass
    V['nut'] = [gan_vach(n['mo'], (e[0], e[1] + .9), .15) for e in t['loi_ra']]
    mB = max(2, math.ceil(n['san'].area / 300)); V['binh'] = [gan_vach(n['mo'], p, .25) for p in (V['tu_cc'] if R['chay']['hong'] else [(e[0] + .5, e[1] - .6) for e in t['loi_ra'][:2]])]
    x0, y0, x1, y1 = n['san'].bounds; X, Y = np.meshgrid(np.arange(x0, x1, .5), np.arange(y0, y1, .5)); Q_ = np.c_[X.ravel(), Y.ravel()]; Q_ = Q_[shapely.contains_xy(n['mo'], Q_[:, 0], Q_[:, 1])]; bt_ = n['mo'].buffer(-.25).boundary; K_ = np.array([bt_.interpolate(d).coords[0] for d in np.arange(0, bt_.length, .8)]) if bt_.length else Q_
    while len(V['binh']) < 24 and len(Q_):      # thêm bình trên vách tới khi chỗ nào cũng cách bình không quá 14 m đường chim bay
        h_ = Q_[_kc(Q_, np.array(V['binh']), 0).min(1) > .7 * R_BINH] if V['binh'] else Q_
        if len(h_): k = (_kc(K_, h_, 0) <= .7 * R_BINH).sum(1); g_ = k.max() > (12 if len(V['binh']) >= mB + 3 else 0)      # đã thêm 3 bình mà còn hở dưới 3 m2 thì thôi, chỉ báo
        else: g_ = False
        if g_: V['binh'].append(tuple(map(float, K_[k.argmax()])))
        elif len(V['binh']) < mB: V['binh'].append(tuple(map(float, K_[_kc(K_, np.array(V['binh']), 0).min(1).argmax()] if V['binh'] else K_[0])))
        else: break
    xa_binh = float(_kc(Q_, np.array(V['binh']), 0).min(1).max()) if len(Q_) and V['binh'] else 0.
    # ---- nước
    nc = [b.centroid.coords[0] for a, b in loi_('wc') if a.get('xi')]; bp = [g.centroid.coords[0] for p, g in n['phong'] if p['kieu'] == 'bep']; V['wc'] = nc; V['bep'] = bp
    # ---- ổ cắm, mạng, loa, camera, cửa kiểm soát
    oc = []; B = list(t.get('ban', []))
    while B:
        a = B.pop(0); nh = [a]
        for b in list(B):
            if len(nh) < 4 and min(math.dist(b[:2], k[:2]) for k in nh) < 1.75: nh.append(b); B.remove(b)
        oc.append((sum(k[0] for k in nh) / len(nh), sum(k[1] for k in nh) / len(nh), len(nh)))
    V['o_san'] = oc; V['o_tuong'] = [gan_vach(g, (x, y)) for p, g in n['phong'] for x, y in [(g.bounds[0], g.centroid.y), (g.bounds[2], g.centroid.y)]] + [gan_vach(b.buffer(-.08), (b.bounds[2], b.bounds[1])) for a, b in loi_('wc')]
    can3 = can2.union(khac(V['khoi'], .4)); V['wifi'], C['wifi'] = phu(n['mo'], 13., R_WIFI, 1., can3, vach=0); V['loa'], C['loa'] = phu(n['mo'], 7.5, R_LOA, .6, can3.union(khac(V['wifi'], .5)), thong=n['thong']); V['loa'] += [p for g in [g for _, g in n['phong']] for p in rai(g, 1, .5, can3)]; V['cam'] = [gan_vach(n['mo'], (e[0], e[1] - 1.2), .25) for e in t['loi_ra']]; V['the'] = [gan_vach(n['mo'], (e[0], e[1] + .7), .1) for e in t['loi_ra']]
    # ---- tuyến
    gan = lambda p, K: min(K, key=lambda k: math.dist(p, k['ra'])); U = {}; dai = {}
    def di(ten, P, K):
        ra = []; L = []
        for k in K:
            m = [p for p in P if gan(p, K) is k]
            if m: a, b = T.cay(k['ra'], m); ra += [[tuple(((k['o'][0] + k['o'][2]) / 2, (k['o'][1] + k['o'][3]) / 2)), tuple(k['ra'])]] + a; L += b
        U[ten] = ra; dai[ten] = L
    may_ = unary_union([box(x - .55, y - .55, x + .55, y + .55) for x, y in V['lanh']] + [box(x - .73, y - .53, x + .73, y + .53) for x, y in V['tuoi']]); Tv = Tuyen(n, [(may_, 140)]); T0 = T
    di('thoat', nc + bp, tn); tren = [LineString(l) for l in thoat_tang(D, i + 1) if len(l) > 1]; tren = unary_union(tren).buffer(.16).difference(cua_truc(D)) if tren else Polygon(); T = Tuyen(n, [(tren, 130)]); di('ngung', V['lanh'], tn)
    lim_ = (DAI['ngung'][1] - DAI['ngung'][0] - .05) / .01
    for i_, (p, l) in enumerate(dai['ngung']):      # nhánh quá dài so với độ dốc: tìm đường riêng ngắn hơn tới bất cứ trục nước nào
        if l and l > lim_:
            x = min(((L_[0][1], a_, k) for k in tn for a_, L_ in [T.cay(k['ra'], [p])] if L_[0][1]), key=lambda q: q[0], default=None)
            if x and x[0] < l: dai['ngung'][i_] = (p, x[0]); U['ngung'] += x[1]
    T = Tv
    di('den', den + V['su_co'], td[:1]); di('dien', [p[:2] for p in oc] + V['o_tuong'] + V['lanh'] + V['tuoi'] + bp, td[:1]); di('lanh', V['lanh'], tn[-1:]); di('nhe', V['wifi'] + V['loa'] + V['cam'] + V['the'] + [p[:2] for p in oc], td[-1:]); di('bao_chay', V['khoi'] + V['nhiet'] + V['nut'], td[-1:])
    if not R['chay']['hong']: V['tu_cc'] = []
    if V.get('spr') or V['tu_cc']: di('chua_chay', V.get('spr', []) + V['tu_cc'], tn[:1])
    di('cap_nuoc', nc + bp, tn); T = T0
    # hút vệ sinh: vào trục nước gần nhất, thải trên mái, nên không có miệng thải nào ở mặt đứng gần miệng lấy gió tươi
    hut = []; xa_ = []
    for p in nc:
        w_ = next(b for a, b in loi_('wc') if b.centroid.distance(Point(p)) < .01); k = min(tn, key=lambda k: w_.distance(box(*k['o']))); o_ = box(*k['o'])
        if w_.distance(o_) < .35: q = nearest_points(Point(p), o_.buffer(-.05) if not o_.buffer(-.05).is_empty else o_)[1]; hut.append([p, (q.x, q.y)])
        else: xa_.append(p)
    U['hut'] = hut; dai['hut'] = []
    if xa_: di('hut', xa_, tn); U['hut'] += hut
    hb = unary_union([LineString(l).buffer(.4) for l in U['hut'] if len(l) > 1]) if U['hut'] else Polygon(); T = Tuyen(n, [(hb, 135)]); gio = []; TH = unary_union([b.buffer(-.1) for a, b in loi_('thang')]) if loi_('thang') else Polygon()
    for a in V['tuoi']:
        m = [p for p in V['lanh'] if min(V['tuoi'], key=lambda b: math.dist(p, b)) is a]; ga, _ = T.cay(a, m) if m else ([], 0); gio += ga; x = ng.interpolate(ng.project(Point(a))); gio.append([a, (x.x, x.y)])
    U['gio'] = gio; kiem = []
    for k, L in dai.items(): x = [p for p, l in L if l is None]; x and kiem.append(f'{TEN_HE[k]}: {len(x)} thiết bị không có đường tới trục, ví dụ ở ({x[0][0]:.1f}, {x[0][1]:.1f}). Thêm trục cho phần sàn tách rời')
    qua = {}
    for k in U:
        x = sum(LineString(l).intersection(TH).length for l in U[k] if len(l) > 1)
        if x > .1 and k != 'bao_chay': qua[k] = round(x, 1)      # cáp báo cháy vào buồng thang để nối đầu báo của chính thang
        if k in ('den', 'nhe', 'chua_chay', 'cap_nuoc', 'bao_chay', 'lanh', 'dien'):
            if os.environ.get('SOI'): [print(k, 'qua', [round(v, 1) for v in LineString(l).intersection(may_.buffer(-.13)).centroid.coords[0]], [tuple(round(v, 1) for v in p) for p in l]) for l in U[k] if len(l) > 1 and LineString(l).intersection(may_.buffer(-.13)).length > .05]
            x = sum(LineString(l).intersection(may_.buffer(-.13)).length > .05 and not may_.buffer(-.13).contains(Point(l[-1])) for l in U[k] if len(l) > 1);      # điểm cuối nằm dưới máy là hộp sàn, dây thả theo cột
            x and kiem.append(f'{TEN_HE[k]}: {x} đoạn đi qua chỗ dàn lạnh hoặc quạt gió tươi')
    xa_binh > .7 * R_BINH + .05 and kiem.append(f'chỗ xa nhất cách bình chữa cháy {xa_binh:.0f} m đường chim bay, mốc đường đi là 20 m: đặt thêm bình ở cột, vách giữa nhà')
    len(sat_bc) and kiem.append(f'{len(sat_bc)} đầu báo cách tường dưới 0,5 m, ví dụ ở ({sat_bc[0][0]:.1f}, {sat_bc[0][1]:.1f})')
    if R['chay']['hong'] and len(V['tu_cc']) < R['chay']['tia']: kiem.append(f"cần {R['chay']['tia']} tia nhưng chỉ đặt được {len(V['tu_cc'])} tủ họng nước: thiếu loi_ra hoặc phải thêm tủ trên trục đứng khác")
    if not V['nut']: kiem.append('không có nút ấn báo cháy vì chưa khai loi_ra')
    else:
        x0, y0, x1, y1 = n['san'].bounds; X, Y = np.meshgrid(np.arange(x0, x1, 1.), np.arange(y0, y1, 1.)); Q = np.c_[X.ravel(), Y.ravel()]; Q = Q[shapely.contains_xy(n['mo'], Q[:, 0], Q[:, 1])]; x = _kc(Q, np.array(V['nut']), 0).min(1).max() if len(Q) else 0; x > .7 * R_NUT and kiem.append(f'chỗ xa nhất cách nút ấn {x:.0f} m đường chim bay, mốc đường đi là 45 m: thêm nút')
    lng = max([l for _, l in dai['ngung'] if l] or [0]); hn = .05 + .01 * lng; cn = DAI['ngung'][1] - DAI['ngung'][0]; hn > cn and kiem.append(f'nước ngưng dài {lng:.1f} m, dốc 1 % cần {hn * 100:.0f} cm, dải chỉ có {cn * 100:.0f} cm: thêm trục nước')
    # ---- độ dốc ống thoát: nhánh dài nhất phải lọt trong dải cao độ
    lt = max([l for _, l in dai['thoat'] if l] or [0]); roi = .11 + .02 * lt; co = DAI['thoat'][1] - DAI['thoat'][0]; roi > co and kiem.append(f'ống thoát dài {lt:.1f} m cần {roi * 100:.0f} cm, dải chỉ có {co * 100:.0f} cm')
    va = []; ten = list(U)
    for a in range(len(ten)):
        for b in range(a + 1, len(ten)):
            if {ten[a], ten[b]} == {'thoat', 'ngung'}: continue      # ống thoát của tầng này nằm trong trần tầng dưới: kiểm chéo tầng ở tờ P-03
            A, B_ = DAI[ten[a]], DAI[ten[b]]
            if A[1] <= B_[0] or B_[1] <= A[0]: continue
            x = unary_union([LineString(l) for l in U[ten[a]] if len(l) > 1]).intersection(unary_union([LineString(l) for l in U[ten[b]] if len(l) > 1])) if U[ten[a]] and U[ten[b]] else Polygon(); k = [z for z in getattr(x, 'geoms', [x]) if not z.is_empty]
            if k: va.append((ten[a], ten[b], len(k), round(sum(z.length for z in k), 1)))
    vach_ = unary_union([n['L'].boundary] + [g.boundary for _, g in n['phong']]); gn = []; PP = [(k, p) for k in ('den', 'lanh', 'spr', 'khoi', 'nhiet', 'wifi', 'loa') for p in V.get(k, [])]; cach = {('den', 'lanh'): .7, ('den', 'spr'): .4, ('den', 'khoi'): .4, ('lanh', 'spr'): .5, ('lanh', 'khoi'): .9, ('lanh', 'nhiet'): .9, ('den', 'nhiet'): .4, ('spr', 'khoi'): .25, ('spr', 'spr'): SPR_MIN}
    for a in range(len(PP)):
        for b in range(a + 1, len(PP)):
            m = cach.get((PP[a][0], PP[b][0]))
            if m and math.dist(PP[a][1], PP[b][1]) < m - .02 and not LineString([PP[a][1], PP[b][1]]).intersects(vach_): gn.append((PP[a][0], PP[b][0], round(math.dist(PP[a][1], PP[b][1]), 2), [round(z, 1) for z in PP[a][1]]))
    return dict(n=n, V=V, U=U, phu=C, lux=lux, dai=dai, kiem=kiem, cung_dai=va, gan=gn, dai_thoat=lt, roi=roi, qua_thang=qua, hep_bc=len(hep_bc), dai_ngung=lng, roi_ngung=hn, xa_binh=xa_binh, bc_thang=round(sum(LineString(l).intersection(TH).length for l in U.get('bao_chay', []) if len(l) > 1), 1))
if __name__ == '__main__':
    import json, sys, time; from me_tinh import tinh, doc
    D = doc(sys.argv[1]); R = tinh(D)
    for i, t in enumerate(D['tang']):
        if len(sys.argv) > 2 and str(i + 1) not in sys.argv[2:]: continue
        z = time.time(); b = bo_tri(D, R, i); print(t['ten'], {k: len(v) for k, v in b['V'].items()}, {k: round(float(v), 3) for k, v in b['phu'].items()}, 'lux', min(x[3] / x[4] for x in b['lux']).__round__(2), b['kiem'], b['cung_dai'], b['gan'][:6], b['qua_thang'], round(b['dai_ngung'], 1), len(b['gan']), 'thoát', round(b['dai_thoat'], 1), f'{time.time() - z:.1f}s')
