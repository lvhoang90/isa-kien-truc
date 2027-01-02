# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Bố trí tám mặt bằng Universe House: phòng, khu chức năng, bàn, cửa; kiểm đè nhau, lối đi rộng 0,9 m và quãng đường tới cửa thang.  python bo_tri.py -> bo_tri.json"""
import json, math, os, numpy as np
from shapely.geometry import Polygon, Point, box, MultiPolygon
from shapely.ops import unary_union
from shapely import contains_xy
from skimage.graph import MCP_Geometric
from skimage.measure import label
import khoi as MG; from khoi import LOI_CT, CUA_T, CUA_K, HL_RA
loi_goc = loi = unary_union([box(a, c, b, e) for k, a, b, c, e in LOI_CT])
CUA_CHINH = [(8.0, 23.3, 198, 1.8), (20.2, 17.25, 270, 1.8)]
loi_t = lambda t: unary_union([loi_goc] + ([box(a, c, b, e) for a, b, c, e in HL_RA] if t == 0 else [])); cua_t = lambda t: CUA_K
def R_(ten, x0, x1, y0, y1, kieu, cua, so=0): return dict(ten=ten, o=(x0, x1, y0, y1), kieu=kieu, cua=cua, so=so)
# cua: (x, y, hướng mở ra lối đi)
TANG = [
 dict(ten='Sảnh đón và triển lãm', phong=[R_('Trực PCCC', 8.0, 12.2, 27.4, 31.2, 'truc', (12.2, 28.4, 0))], khu=[('le_tan', 21.7, 27.6), ('tra', 11.6, 18.6), ('tra', 9.2, 26.2), ('trien', 21.6, 22.0)], ban=False),
 dict(ten='Cà phê và trò chơi bàn', phong=[], khu=[('cafe', 22.0, 27.6), ('an', 20.6, 20.2), ('sofa', 9.6, 28.6), ('an', 10.0, 24.9), ('sofa', 21.5, 23.0)], ban=False),
 dict(ten='Hội trường 132 chỗ', phong=[dict(R_('Hội trường', *MG.HOI, 'hoi', (12.3, 17.9, 90), 132), cua2=(21.3, 17.9, 90, 1.3))], khu=[('sofa', 9.9, 27.6), ('cafe', 22.0, 27.9), ('sofa', 9.9, 23.6)], ban=False),
 dict(ten='Workshop, nhìn xuống hội trường', phong=[R_('Phòng kỹ thuật', 8.3, 11.0, 17.9, 20.6, 'kt_', (11.0, 19.4, 0))], khu=[('ws', 9.8, 25.2), ('ws', 21.8, 23.8), ('ws', 21.9, 27.8), ('sofa', 10.1, 29.4)], ban=False),
 dict(ten='Hội thảo nhỏ và ăn uống', phong=[R_('Hội thảo', 9.2, 18.4, 8.8, 15.6, 'rap', (10.2, 15.6, 90)), R_('Bếp nhỏ', 22.2, 25.6, 31.0, 34.6, 'bep', (22.2, 32.0, 180))], khu=[('an', 22.6, 28.0), ('an', 9.0, 29.2), ('ws', 9.2, 24.6), ('an', 22.6, 24.4), ('sofa', 9.4, 33.6), ('sofa', 20.6, 11.0)], ban=False),
 dict(ten='Tầng vui chơi', phong=[R_('Phòng chơi nhóm', 21.4, 25.4, 30.6, 34.6, 'hop', (21.4, 31.6, 180), 8), R_('Bếp nhỏ', 6.5, 9.6, 31.6, 34.6, 'bep', (9.6, 32.4, 0))], khu=[('bida', 11.0, 12.4), ('bida', 18.2, 11.6), ('bong_ban', 12.2, 16.0), ('tra', 21.2, 17.4), ('tra', 18.2, 16.6), ('tra', 10.6, 18.6), ('game', 9.0, 23.8), ('an', 9.2, 27.6), ('sofa', 22.8, 27.9), ('game', 22.9, 25.2)], ban=False),
 dict(ten='Làm việc chung và studio', phong=[R_('Studio', 21.4, 25.4, 30.6, 34.6, 'hop', (21.4, 31.6, 180), 8), R_('Bếp nhỏ', 6.5, 9.6, 31.6, 34.6, 'bep', (9.6, 32.4, 0))], khu=[], ban=True),
 dict(ten='Phòng chờ dưới đỉnh', phong=[], khu=[('tra', 17.7, 17.6), ('tra', 21.4, 24.8), ('tra', 19.3, 20.4)], ban=False)]
KT = dict(sofa=(2.6, 2.4), an=(2.4, 2.4), le_tan=(3.0, 1.9), cafe=(2.2, 4.0), ws=(2.6, 3.4), bida=(5.2, 4.0), bong_ban=(6.0, 3.0), game=(3.0, 1.6), trien=(1.8, 1.8), tra=(1.9, 1.4))
dg = lambda P: [P] if P.geom_type == 'Polygon' else [g for g in P.geoms if g.geom_type == 'Polygon']
def xep(san, can):
    """Xếp dãy bàn 1,4 x 0,7 m: dãy đôi 8, 6, 4, 2 chỗ rồi bàn đơn; thử nhiều độ lệch, giữ cách được nhiều chỗ nhất."""
    tot, tr = [], san.buffer(-.35).difference(can); x0, y0, x1, y1 = san.bounds
    for doc in (0, 1):
        for d0 in np.arange(0, .7, .35):
            for d1 in np.arange(0, 3.6, .6):
                B, con = [], tr
                for n, hai in ((4, 1), (3, 1), (2, 1), (1, 1), (2, 0), (1, 0)):
                    L, S = 1.4 * n, 3.0 if hai else 1.55; W, H = (L, S) if not doc else (S, L); ax, ay = (np.arange(x0 + d0, x1, .35), np.arange(y0 + d1, y1, 3.6 if hai else .5)) if not doc else (np.arange(x0 + d1, x1, 3.6 if hai else .5), np.arange(y0 + d0, y1, .35))
                    vo_ = con.buffer(0)
                    for x in ax:
                        for y in ay:
                            if vo_.is_empty or not (contains_xy(vo_, x + .01, y + .01) and contains_xy(vo_, x + W - .01, y + H - .01) and contains_xy(vo_, x + W - .01, y + .01) and contains_xy(vo_, x + .01, y + H - .01)): continue
                            b = box(x, y, x + W, y + H)
                            if not vo_.contains(b): continue
                            vo_ = vo_.difference(b.buffer(.55, join_style=2))
                            for i in range(n):
                                u = .7 + 1.4 * i
                                for q in ((-1, 1) if hai else (1,)):
                                    v = S / 2 + q * .37 if hai else .40; k = (180 if q > 0 else 0) if hai else 180; B.append((x + u, y + v, k) if not doc else (x + v, y + u, {0: 270, 180: 90}[k]))
                    con = vo_
                if len(B) > len(tot): tot = B
    return tot
bb = lambda x, y, k: box(x - .7, y - .35, x + .7, y + .35) if k in (0, 180) else box(x - .35, y - .7, x + .35, y + .7)
def kiem(t, san, chan, cua_p, C6, R_DI=.42):
    """Lưới 0,1 m: vùng đi được rộng 0,9 m, quãng xa nhất tới cửa thang, chỗ không tới được."""
    g = .1; xs, ys = np.arange(6, 26, g), np.arange(6, 36, g); X, Y = np.meshgrid(xs, ys); di = san; tu = di.buffer(-R_DI).difference(chan.buffer(R_DI))
    for x, y, h, w in cua_p: a = math.radians(h); d = np.array([math.cos(a), math.sin(a)]); tu = tu.union(Polygon([(x + d[0] * s - d[1] * q, y + d[1] * s + d[0] * q) for s, q in ((-1., -.1), (.95, -.1), (.95, .1), (-1., .1))]))
    M = contains_xy(tu, X, Y); ix = lambda x, y: (int(round((y - 6) / g)), int(round((x - 6) / g))); T_ = []
    for x, y, h, w in CUA_T:
        a = math.radians(h); i = ix(x + .6 * math.cos(a), y + .6 * math.sin(a)); M[i] = True if t else M[i]; M[i] and T_.append(i)
    return M, T_, ix
if __name__ == '__main__':
    RA = []; C6 = None
    for t, d in enumerate(TANG):
        loi = loi_t(t); CUA_K_ = cua_t(t)
        san = MG.san(t); P = []; TH = san.difference(MG.cao2(t, .25)); lcan = []
        for r in d['phong']:
            a, b, c, e = r['o']; q = max(dg(box(a, c, b, e).intersection(san.buffer(-.04))), key=lambda s: s.area); assert q.intersection(loi).area < .01, (t + 1, r['ten'], 'đè lõi'); P.append(dict(r, dg=[list(v) for v in q.exterior.coords], dt=q.area))
        K = [box(x - KT[k][0] / 2, y - KT[k][1] / 2, x + KT[k][0] / 2, y + KT[k][1] / 2) for k, x, y in d['khu']]; pg = [Polygon(p['dg']) for p in P]
        vuong = []      # khu lấn ra ngoài sàn, vào lối quanh lõi, vào phòng, vào khu khác hoặc vào vùng thấp quá 0,2 m2 là lỗi
        for k, (q, kh) in enumerate(zip(K, d['khu'])):
            s_ = [q.difference(san.buffer(-.1)).area, q.intersection(loi.buffer(.9)).area] + [q.intersection(p).area for p in pg + K[:k]]; max(s_) > .2 and vuong.append((*kh, round(max(s_), 2)))
        for ten_, q in [(r_['ten'], g) for r_, g in zip(P, pg)] + [(kh, q) for q, kh in zip(K, d['khu'])]:
            if q.intersection(TH).buffer(-.12).area > .15: vuong.append((ten_, 'vùng thấp', round(q.intersection(TH).area, 2)))
        ld = unary_union([TH.buffer(.05)] + [loi.buffer(1.25, join_style=2)] + [Point(p['cua'][0] + math.cos(math.radians(p['cua'][2])), p['cua'][1] + math.sin(math.radians(p['cua'][2]))).buffer(1.15) for p in P] + [q.buffer(.9, join_style=2) for q in pg] + [q.buffer(.5) for q in K] ); du = san.intersection(MG.cat(MG.Z[t] + 1.9, .75)) if t else san      # chỗ ngồi phải có 1,9 m trên đầu, tính tới mặt trong của vỏ nghiêng
        B = xep(du, unary_union([ld] + [box(*q) for q in d.get('tranh', [])])) if d['ban'] else []
        th = lambda w: [(x, y, h, w_) for x, y, h, w_ in CUA_K_]; tuong = unary_union([q.boundary.buffer(.05) for q in pg] + [loi]); chan_ = TH if t else None; chan = unary_union(lcan + [tuong] + K + [bb(*b) for b in B]); cp_ = [(*p['cua'], .9) for p in P] + [p['cua2'] for p in P if 'cua2' in p]; M, Tg, ix = kiem(t, san.difference(TH), chan, cp_, C6); M5, Tg5, _ = kiem(t, san.difference(TH), chan, cp_, C6, .5)
        lb = label(M, connectivity=1); m = MCP_Geometric(np.where(M, 1., -1.)); DD = [MCP_Geometric(np.where(M, 1., -1.)).find_costs([q])[0] * .1 for q in Tg]; D = np.minimum(*DD) if len(DD) == 2 else None; D2 = np.maximum(*DD) if len(DD) == 2 else None; D5 = np.maximum(*[MCP_Geometric(np.where(M5, 1., -1.)).find_costs([q])[0] for q in Tg5]) if len(Tg5) == 2 else None      # lối chính rộng 1 m tới cả hai thang (QCVN 06, 3.3.6)
        assert not t or len(DD) == 2, (t + 1, 'thiếu cửa thang'); xa = 0; loi_ = []
        if D is not None:
            for x, y, k in B:
                a = math.radians(k); i = ix(x + .85 * math.sin(a), y - .85 * math.cos(a)); w = D[max(0, i[0] - 6):i[0] + 7, max(0, i[1] - 6):i[1] + 7]; v = w.min() if w.size else np.inf; v = v if np.isfinite(D2[max(0, i[0] - 6):i[0] + 7, max(0, i[1] - 6):i[1] + 7]).any() else np.inf
                if not np.isfinite(v): loi_.append((round(x, 1), round(y, 1)))
                else: xa = max(xa, v + .6)
            for p in P:
                x, y, h = p['cua']; a = math.radians(h); i = ix(x + .7 * math.cos(a), y + .7 * math.sin(a)); w = D[i[0] - 4:i[0] + 5, i[1] - 4:i[1] + 5].min(); w = w if np.isfinite(D5[i[0] - 4:i[0] + 5, i[1] - 4:i[1] + 5]).any() else np.inf; pq = Polygon(p['dg']); cs_ = [(x, y)] + ([p['cua2'][:2]] if 'cua2' in p else []); vp_ = [pq.exterior.interpolate(s_) for s_ in np.arange(0, pq.length, .25)]; tr_ = max(min(abs(o.x - c_[0]) + abs(o.y - c_[1]) for c_ in cs_) for o in vp_); xa = max(xa, w + tr_ + .5) if np.isfinite(w) else xa; np.isfinite(w) or loi_.append(p['ten'])
            for x, y, h, w_ in CUA_K_:
                a = math.radians(h); i = ix(x + .65 * math.cos(a), y + .65 * math.sin(a)); w = D[i[0] - 3:i[0] + 4, i[1] - 3:i[1] + 4].min(); np.isfinite(w) or loi_.append(('cửa lõi', x, y))
        if D is not None: xa = max(xa, float(np.where(np.isfinite(D) & M, D, 0).max()) + .6)      # mọi chỗ đứng được trên sàn, không chỉ bàn và phòng
        bo = {q for q in loi_ if len(q) == 2 and not isinstance(q[0], str)}; B = [b for b in B if (round(b[0], 1), round(b[1], 1)) not in bo]; loi_ = [q for q in loi_ if q not in bo]; bo and print('   bỏ bàn kẹt', len(bo))
        loi_ and print('   LỖI', t + 1, loi_)
        rong_ = san.area - loi.area; hop_ = sum(p['dt'] for p in P if p['kieu'] in ('hop', 'rap')) + sum(5.76 for k in d['khu'] if k[0] == 'an'); ht_ = sum(p['dt'] for p in P if p['kieu'] == 'hoi'); nguoi = math.ceil(rong_ / 3 if t == 0 else hop_ / 1.5 + (rong_ - hop_ - ht_) / 6 + sum(p['so'] + 8 for p in P if p['kieu'] == 'hoi')); assert nguoi <= 165 * 1.2      # QCVN 06 bảng G.9; một thang bị chặn, thang còn lại 165 người/m (bậc chịu lửa I, II)
        if nguoi > 50 and t:      # tầng trên 50 người: giữ lối 1,2 m liền giữa hai thang (QCVN 06, 3.3.6), bỏ bớt bàn nếu cần
            from itertools import combinations
            def thong(B_): M_, T2, _ = kiem(t, san.difference(TH), unary_union(lcan + [tuong] + K + [bb(*b) for b in B_]), cp_, C6, .60 if t == 1 else .63); L_ = label(M_, connectivity=1); return len(T2) == 2 and L_[T2[0]] == L_[T2[1]] > 0
            if not thong(B): B = next((c for k in (1, 2) for q in combinations(range(len(B)), k) for c in [[b for i, b in enumerate(B) if i not in q]] if thong(c)), None); print('   bỏ bàn để lối đủ 1,2 m, còn', B is not None and len(B)); B is None and loi_.append(('lối dưới 1,2 m',)); B = B or []
        loi_ += vuong
        RA.append(dict(thap=[list(q.exterior.coords) for q in dg(TH) if q.area > .05], nguoi=nguoi, ten=d['ten'], san=san.area, phong=P, khu=d['khu'], ban=B, xa=xa)); print(t + 1, d['ten'], round(san.area), 'm2, bàn', len(B), 'chỗ họp', sum(p['so'] for p in P), 'xa nhất', round(float(xa), 1), 'LỖI' if loi_ else 'ok', loi_[:6])
    json.dump(dict(tang=RA, loi=LOI_CT, loi_bo={}, cua_chinh=CUA_CHINH, cua_thang=CUA_T, cua=CUA_K), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'du_lieu', 'bo_tri.json'), 'w'), default=float); print('tổng bàn', sum(len(r['ban']) for r in RA))
