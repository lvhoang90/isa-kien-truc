# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Bố trí chín mặt bằng Mắt Gió: phòng, bàn làm việc, cửa; kiểm lối đi rộng 0,9 m và quãng đường tới cửa thang.  python bo_tri.py -> mg/bo_tri.json"""
import os; DL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'du_lieu', '')
import json, math, numpy as np
from shapely.geometry import Polygon, Point, box, MultiPolygon
from shapely.ops import unary_union
from shapely import contains_xy
from skimage.graph import MCP_Geometric
from skimage.measure import label
import mat_gio as MG
TT = json.load(open(DL + 'tang.json')); LO = [l['o'] for l in MG.LOI]; loi = unary_union([box(a, c, b, e) for a, b, c, e in LO])
# lõi: (loại, x0, x1, y0, y1); cửa: (x, y, hướng ra, rộng)
LOI_CT = [('dem', 20.5, 23.2, 10.8, 12.8), ('thang', 20.5, 23.2, 12.8, 17.9), ('wc_nu', 18.2, 20.5, 10.8, 13.2), ('wc_nam', 18.2, 20.5, 13.2, 15.6), ('tm', 18.6, 20.5, 15.6, 17.6), ('kt', 18.2, 18.6, 15.6, 17.0),
          ('dem', 9.0, 11.7, 28.8, 30.8), ('thang', 9.0, 11.7, 23.7, 28.8), ('tm', 11.7, 13.6, 27.2, 29.0), ('tm', 11.7, 13.6, 29.0, 30.8), ('wc_tn', 11.7, 13.6, 24.4, 27.2)]
# QCVN 06 mục 3.2.9 và 3.4.1: tầng trên 50 người thì cửa thoát và vế thang thông thủy từ 1,2 m; mặt bậc từ 25 cm
CUA_T = [(21.85, 10.8, 270, 1.2), (10.35, 30.8, 90, 1.2)]; CUA_K = [(18.2, 12.4, 180, .8), (18.2, 14.9, 180, .8), (19.9, 17.6, 90, .9), (13.6, 28.1, 0, 1.0), (13.6, 29.9, 0, 1.0), (13.6, 26.5, 0, .9)]
loi = unary_union([box(a, c, b, e) for k, a, b, c, e in LOI_CT])
CUA_CHINH = [(14.35, 17.0, 226, 1.8), (15.2, 30.0, 90, 1.8)]      # hai cửa chính của sảnh, cửa đôi, mỗi cánh 0,9 m
LOI_BO = {5: ['wc_tn'], 6: ['wc_tn']}      # tầng 6, 7 bỏ phòng vệ sinh cánh bắc: lấy chỗ làm lối rộng trên 1,2 m nối hai thang
loi_t = lambda t: unary_union([box(a, c, b, e) for k, a, b, c, e in LOI_CT if k not in LOI_BO.get(t, [])]); cua_t = lambda t: [q for q in CUA_K if not (t in LOI_BO and q[:2] == (13.6, 26.5))]
def R_(ten, x0, x1, y0, y1, kieu, cua, so=0): return dict(ten=ten, o=(x0, x1, y0, y1), kieu=kieu, cua=cua, so=so)
# cua: (x, y, hướng mở ra lối đi)
TANG = [
 dict(ten='Sảnh đón', phong=[R_('Trực PCCC', 10.1, 13.0, 20.3, 23.6, 'truc', (13.0, 22.6, 0))], khu=[('le_tan', 15.8, 21.7), ("sofa", 18.35, 29.05), ("sofa", 18.35, 26.6), ('cafe', 19.9, 23.6)], ban=False),
 dict(ten='Hội nghị và ăn uống', phong=[R_('Hội thảo', 16.2, 24.4, 27.6, 34.6, 'rap', (17.2, 27.6, 270)), R_('Họp 8', 7.0, 11.2, 18.6, 22.8, 'hop', (11.2, 21.8, 0), 8), R_('Họp 6', 14.2, 17.4, 20.2, 24.0, 'hop', (15.0, 24.0, 90), 6)], khu=[('an', 15.7, 9.55), ('an', 21.9, 25.3), ('sofa', 21.6, 22.0), ('sofa', 15.1, 12.6)], ban=True),
 dict(ten='Làm việc mở', phong=[R_('Họp 8', 12.6, 16.6, 18.2, 22.2, 'hop', (13.4, 22.2, 90), 8), R_('Bếp nhỏ', 16.6, 19.4, 19.6, 22.2, 'bep', (18.6, 22.2, 90))], khu=[('sofa', 21.9, 20.4)], ban=True),
 dict(ten='Làm việc mở', phong=[R_('Họp 8', 14.9, 18.9, 21.5, 24.9, 'hop', (18.1, 24.9, 90), 8), R_('Bếp nhỏ', 18.9, 21.5, 22.3, 24.9, 'bep', (20.7, 24.9, 90))], khu=[], tranh=[(21.5, 19, 25, 26)], ban=True),
 dict(ten='Làm việc quanh vườn', phong=[R_('Họp 8', 15.1, 19.1, 29.4, 32.6, 'hop', (15.1, 31.8, 180), 8), R_('Bếp nhỏ', 15.1, 17.3, 27.2, 29.4, 'bep', (15.1, 28.4, 180))], khu=[('sofa', 15.7, 9.8)], tranh=[(20.5, 20.8, 25, 24.4)], ban=True),
 dict(ten='Hai cánh, một cầu', phong=[R_('Trình bày', 15.4, 19.8, 31.2, 35.3, 'hop', (15.4, 32.2, 180), 10), R_('Họp 8', 13.0, 16.9, 7.4, 11.5, 'hop', (16.9, 9.2, 0), 8)], khu=[], ban=True),
 dict(ten='Làm việc quanh mắt', phong=[R_('Họp 8', 10.2, 14.2, 8.8, 12.0, 'hop', (14.2, 10.6, 0), 8), R_('Bếp nhỏ', 15.2, 17.2, 7.4, 9.3, 'bep', (16.5, 9.3, 90))], khu=[('sofa', 16.2, 32.8)], tranh=[(6.8, 8.5, 10.1, 21.5)], ban=True),
 dict(ten='Làm việc mở', phong=[R_('Họp 8', 11.4, 15.4, 15.0, 18.4, 'hop', (14.6, 18.4, 90), 8), R_('Bếp nhỏ', 11.4, 14.0, 12.4, 15.0, 'bep', (14.0, 13.2, 0))], khu=[('sofa', 16.7, 32.2), ('sofa', 20.6, 20.6)], ban=True),
 dict(ten='Ban điều hành', phong=[R_('Hội đồng 14', 7.4, 14.2, 7.4, 12.2, 'hop', (12.4, 12.2, 90), 14), R_('Tổng giám đốc', 7.0, 11.6, 13.4, 18.2, 'gd', (11.6, 17.2, 0)), R_('Phó giám đốc', 7.0, 11.6, 18.2, 22.2, 'gd', (11.6, 19.2, 0)), R_('Phó giám đốc', 20.9, 25.2, 21.6, 26.6, 'gd', (20.9, 22.6, 180)), R_('Bếp nhỏ', 14.3, 16.5, 8.3, 10.6, 'bep', (15.7, 10.6, 90))], khu=[('sofa', 16.2, 20.4), ('sofa', 15.5, 14.8)], ban=True)]
KT = dict(sofa=(2.6, 2.4), an=(2.4, 2.4), le_tan=(3.0, 1.9), cafe=(2.2, 4.0))
dg = lambda P: [P] if P.geom_type == 'Polygon' else [g for g in P.geoms if g.geom_type == 'Polygon']
def cau():
    c = np.array(MG.G['mat']) + MG.TR * 3.0; n = MG.NG; z = MG.Z[5] if hasattr(MG, 'Z') else 20.; w = json.load(open(DL + 'cau.json'))['cau'] / 2 + 1.; e = np.array([-n[1], n[0]]); return Polygon([(c[:2] + n[:2] * s * w + e * t * 1.2).tolist() for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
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
    g = .1; xs, ys = np.arange(6, 26, g), np.arange(6, 36, g); X, Y = np.meshgrid(xs, ys); di = san if t != 5 else unary_union([san, C6]); tu = di.buffer(-R_DI).difference(chan.buffer(R_DI))
    for x, y, h, w in cua_p: a = math.radians(h); d = np.array([math.cos(a), math.sin(a)]); tu = tu.union(Polygon([(x + d[0] * s - d[1] * q, y + d[1] * s + d[0] * q) for s, q in ((-1., -.1), (.95, -.1), (.95, .1), (-1., .1))]))
    M = contains_xy(tu, X, Y); ix = lambda x, y: (int(round((y - 6) / g)), int(round((x - 6) / g))); T_ = []
    for x, y, h, w in CUA_T:
        a = math.radians(h); i = ix(x + .6 * math.cos(a), y + .6 * math.sin(a)); M[i] = True if t else M[i]; M[i] and T_.append(i)
    return M, T_, ix
import thong_cao as TC
if __name__ == '__main__':
    RA = []; C6 = cau()
    for t, d in enumerate(TANG):
        loi = loi_t(t); CUA_K_ = cua_t(t)
        ps = [Polygon(a) for a, _ in TT['tang'][t]]; san = unary_union(ps); P = []; TH = TC.thap(t, san, C6); lcan = [q.buffer(.02) for q in TC.lan_can()] if t == 4 else []
        for r in d['phong']:
            a, b, c, e = r['o']; q = max(dg(box(a, c, b, e).intersection(san.buffer(-.04))), key=lambda s: s.area); assert q.intersection(loi).area < .01, (t + 1, r['ten'], 'đè lõi'); P.append(dict(r, dg=[list(v) for v in q.exterior.coords], dt=q.area))
        K = [box(x - KT[k][0] / 2, y - KT[k][1] / 2, x + KT[k][0] / 2, y + KT[k][1] / 2) for k, x, y in d['khu']]; pg = [Polygon(p['dg']) for p in P]
        vuong = []      # khu lấn ra ngoài sàn, vào lối quanh lõi, vào phòng, vào khu khác hoặc vào vùng thấp quá 0,2 m2 là lỗi
        for k, (q, kh) in enumerate(zip(K, d['khu'])):
            s_ = [q.difference(san.buffer(-.1)).area, q.intersection(loi.buffer(.9)).area] + [q.intersection(p).area for p in pg + K[:k]]; max(s_) > .2 and vuong.append((*kh, round(max(s_), 2)))
        for ten_, q in [(r_['ten'], g) for r_, g in zip(P, pg)] + [(kh, q) for q, kh in zip(K, d['khu'])]:
            if q.intersection(TH).buffer(-.12).area > .15: vuong.append((ten_, 'vùng thấp', round(q.intersection(TH).area, 2)))
        ld = unary_union(([TH.buffer(.05), TC.dai(w=1.5)] if t == 4 else [TH.buffer(.05)]) + [loi.buffer(1.25, join_style=2)] + [Point(p['cua'][0] + math.cos(math.radians(p['cua'][2])), p['cua'][1] + math.sin(math.radians(p['cua'][2]))).buffer(1.15) for p in P] + [q.buffer(.9, join_style=2) for q in pg] + [q.buffer(.5) for q in K] + ([C6.buffer(1.0)] if t == 5 else [])); du = san.intersection(MG.cat(MG.Z[t] + 1.9, .75)) if t else san      # chỗ ngồi phải có 1,9 m trên đầu, tính tới mặt trong của vỏ nghiêng
        B = xep(du, unary_union([ld] + [box(*q) for q in d.get('tranh', [])])) if d['ban'] else []
        th = lambda w: [(x, y, h, w_) for x, y, h, w_ in CUA_K_]; tuong = unary_union([q.boundary.buffer(.05) for q in pg] + [loi]); chan_ = TH if t else None; chan = unary_union(lcan + [tuong] + K + [bb(*b) for b in B]); cp_ = [(*p['cua'], .9) for p in P]; M, Tg, ix = kiem(t, san.difference(TH), chan, cp_, C6); M5, Tg5, _ = kiem(t, san.difference(TH), chan, cp_, C6, .5)
        lb = label(M, connectivity=1); m = MCP_Geometric(np.where(M, 1., -1.)); DD = [MCP_Geometric(np.where(M, 1., -1.)).find_costs([q])[0] * .1 for q in Tg]; D = np.minimum(*DD) if len(DD) == 2 else None; D2 = np.maximum(*DD) if len(DD) == 2 else None; D5 = np.maximum(*[MCP_Geometric(np.where(M5, 1., -1.)).find_costs([q])[0] for q in Tg5]) if len(Tg5) == 2 else None      # lối chính rộng 1 m tới cả hai thang (QCVN 06, 3.3.6)
        assert not t or len(DD) == 2, (t + 1, 'thiếu cửa thang'); xa = 0; loi_ = []
        if D is not None:
            for x, y, k in B:
                a = math.radians(k); i = ix(x + .85 * math.sin(a), y - .85 * math.cos(a)); w = D[max(0, i[0] - 6):i[0] + 7, max(0, i[1] - 6):i[1] + 7]; v = w.min() if w.size else np.inf; v = v if np.isfinite(D2[max(0, i[0] - 6):i[0] + 7, max(0, i[1] - 6):i[1] + 7]).any() else np.inf
                if not np.isfinite(v): loi_.append((round(x, 1), round(y, 1)))
                else: xa = max(xa, v + .6)
            for p in P:
                x, y, h = p['cua']; a = math.radians(h); i = ix(x + .7 * math.cos(a), y + .7 * math.sin(a)); w = D[i[0] - 4:i[0] + 5, i[1] - 4:i[1] + 5].min(); w = w if np.isfinite(D5[i[0] - 4:i[0] + 5, i[1] - 4:i[1] + 5]).any() else np.inf; pq = Polygon(p['dg']); tr_ = max(math.dist((x, y), c) for c in p['dg']); xa = max(xa, w + tr_ + .5) if np.isfinite(w) else xa; np.isfinite(w) or loi_.append(p['ten'])
            for x, y, h, w_ in CUA_K_:
                a = math.radians(h); i = ix(x + .65 * math.cos(a), y + .65 * math.sin(a)); w = D[i[0] - 3:i[0] + 4, i[1] - 3:i[1] + 4].min(); np.isfinite(w) or loi_.append(('cửa lõi', x, y))
        if D is not None: xa = max(xa, float(np.where(np.isfinite(D) & M, D, 0).max()) + .6)      # mọi chỗ đứng được trên sàn, không chỉ bàn và phòng
        bo = {q for q in loi_ if len(q) == 2 and not isinstance(q[0], str)}; B = [b for b in B if (round(b[0], 1), round(b[1], 1)) not in bo]; loi_ = [q for q in loi_ if q not in bo]; bo and print('   bỏ bàn kẹt', len(bo))
        assert not loi_, (t + 1, loi_)
        rong_ = san.area - loi.area; hop_ = sum(p['dt'] for p in P if p['kieu'] in ('hop', 'rap')) + sum(5.76 for k in d['khu'] if k[0] == 'an'); nguoi = math.ceil(rong_ / 3 if t == 0 else hop_ / 1.5 + (rong_ - hop_) / 6); assert nguoi <= 165 * 1.2      # QCVN 06 bảng G.9; một thang bị chặn, thang còn lại 165 người/m (bậc chịu lửa I, II)
        if nguoi > 50:      # tầng trên 50 người: giữ lối 1,2 m liền giữa hai thang (QCVN 06, 3.3.6), bỏ bớt bàn nếu cần
            from itertools import combinations
            def thong(B_): M_, T2, _ = kiem(t, san.difference(TH), unary_union(lcan + [tuong] + K + [bb(*b) for b in B_]), cp_, C6, .60 if t == 1 else .63); L_ = label(M_, connectivity=1); return len(T2) == 2 and L_[T2[0]] == L_[T2[1]] > 0
            if not thong(B): B = next((c for k in (1, 2) for q in combinations(range(len(B)), k) for c in [[b for i, b in enumerate(B) if i not in q]] if thong(c)), None); print('   bỏ bàn để lối đủ 1,2 m, còn', B is not None and len(B)); assert B is not None, (t + 1, 'lối dưới 1,2 m')
        loi_ += vuong
        RA.append(dict(thap=[list(q.exterior.coords) for q in dg(TH) if q.area > .05], nguoi=nguoi, ten=d['ten'], san=san.area, phong=P, khu=d['khu'], ban=B, xa=xa)); print(t + 1, d['ten'], round(san.area), 'm2, bàn', len(B), 'chỗ họp', sum(p['so'] for p in P), 'xa nhất', round(float(xa), 1), 'LỖI' if loi_ else 'ok', loi_[:6])
    json.dump(dict(tang=RA, cau=list(C6.exterior.coords), loi=LOI_CT, loi_bo=LOI_BO, cua_chinh=CUA_CHINH, cua_thang=CUA_T, cua=CUA_K), open(DL + 'bo_tri.json', 'w'), default=float); print('tổng bàn', sum(len(r['ban']) for r in RA))
