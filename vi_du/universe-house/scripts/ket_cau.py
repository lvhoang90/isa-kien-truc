# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Kiểm sơ bộ kết cấu Universe House: dàn thép quanh vỏ từng khối, hai lõi bê tông, bốn cột xiên. Khung không gian đàn hồi tuyến tính, nút cứng.
Tải giả định, hệ số 1,35 cho tĩnh tải và hoạt tải, 1,5 cho gió. Chưa xét động đất, ổn định tổng thể, mối nối, móng, rung sàn. Không thay hồ sơ kết cấu.  python ket_cau.py"""
import os; DL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'du_lieu', '')
import numpy as np, json, math, scipy.sparse as sp, scipy.sparse.linalg as sl
from shapely.geometry import Polygon, Point, box, LineString; from shapely import contains_xy
import khoi as R
ES, EC, FY = 2.1e11, 3e10, 355e6; TINH, HOAT, VO, GIO = 5e3, 4e3, 1e3, 1.6e3; Z = R.Z
H_ = [(.20, .008), (.25, .010), (.30, .012), (.35, .016), (.40, .020), (.50, .025), (.60, .032), (.70, .040)]      # hộp thép vuông: cạnh, dày
X, TEN = [], {}
def nut(p):
    k = tuple(np.round(p, 2)); q = next((v for u, v in TEN.items() if abs(u[2] - k[2]) < .05 and math.dist(u, k) < .45), None)
    if q is None: q = len(X); X.append(np.array(p, float)); TEN[k] = q
    return q
EL = []; co_ = set()
def them(a, b, l):
    if a != b and (min(a, b), max(a, b)) not in co_: co_.add((min(a, b), max(a, b))); EL.append((a, b, l))
MUC = [0, 1, 2, 3, 4, 5, 6, 7]; VG = {}
def vong(i, z, so=None):
    g = R.cat1(i, z); g = g.simplify(.05).buffer(-.3, join_style=2).simplify(.05); return g
def dan(i, ds_z, n_canh):
    """Dàn quanh khối i: thanh ngang từng tầng, thanh đứng và thanh chéo mỗi khoang."""
    L = []
    for z in ds_z:
        P = np.array(vong(i, z).exterior.coords)[:-1]; P = P if Polygon(P).exterior.is_ccw else P[::-1]; r = []
        if i < 5 or i == 6: o = np.argmin(np.arctan2(P[:, 1] - P[:, 1].mean(), P[:, 0] - P[:, 0].mean()).round(4)); P = np.roll(P, -o, 0)
        for a, b in zip(P, np.roll(P, -1, 0)): r += [a + (b - a) * k / n_canh for k in range(n_canh)]
        L.append([nut((*q, z)) for q in r])
    for r in L: [them(a, b, 'vo') for a, b in zip(r, r[1:] + r[:1])]
    for r, s in zip(L, L[1:]):
        if len(r) != len(s): raise SystemExit(f'khối {i} lệch số nút')
        n = len(r); [(them(r[j], s[j], 'vo'), them(r[j], s[(j + 1) % n], 'vo') if (j + 0) % 2 else them(r[(j + 1) % n], s[j], 'vo')) for j in range(n)]
    return L
K7 = dan(0, [0, 4.5, 8.1, 11.7, 15.28], 4); chan = set(K7[0]); K6 = [dan(1 + i, [Z[2 + i] + .02, Z[3 + i] - .02], 4) for i in range(4)]
K5 = dan(6, [15.32, 18.9, 22.5, 26.1, 29.7, 33.3], 4)
# khối tám mặt: bốn đỉnh giữa, mũi trên, mũi dưới, chia ba mỗi cạnh
V8 = R.DS[5][2]; c8 = V8.mean(0); V8 = c8 + (V8 - c8) * .965; bt = [V8[j] for j in (0, 2, 1, 3)]; tr, du = V8[4], V8[5]
tam = lambda a, b, c, n: {(i, j): nut(a + (b - a) * i / n + (c - a) * j / n) for i in range(n + 1) for j in range(n + 1 - i)}
for dinh in (tr, du):
    for a, b in zip(bt, bt[1:] + bt[:1]):
        T = tam(dinh, a, b, 3)
        for (i, j), q in T.items(): [them(q, T[k], 'vo') for k in ((i + 1, j), (i, j + 1), (i + 1, j - 1)) if k in T]
for (i, j), q in [((0, 0), q) for q in {q for q in TEN.values() if 22 < X[q][2] < 23.2 and q not in K6[3][1] and q not in {w for l in K5 for w in l}}]:      # chân chống từ bát diện xuống mép nóc khối trắng
    for k in sorted(K6[3][1], key=lambda k: np.linalg.norm(X[k] - X[q]))[:3]: them(q, k, 'vo')
# nối các lớp xoay: cột ngắn từ mỗi nút góc xuống nút gần nhất của lớp dưới
LOI = {}; LO = [((12.3, 19.2, 19.5, 27.1), 7), ((12.3, 19.2, 30.0, 32.7), 7)]
for k, (o, cao) in enumerate(LO):
    for t in range(8): LOI[k, t] = len(X); X.append(np.array([(o[0] + o[1]) / 2, (o[2] + o[3]) / 2, Z[t]]))
    chan.add(LOI[k, 0]); EL += [(LOI[k, t], LOI[k, t + 1], f'loi{k}') for t in range(7)]
COT = []
for x in (11.2, 20.0):
    g_ = nut((x, 11.6, 0)); chan.add(g_)
    for s in (-1, 1): q = min(K6[0][0], key=lambda k: np.linalg.norm(X[k][:2] - [x + s * 2.4, 8.7])); COT.append((g_, q)); them(g_, q, 'cot')
X = np.array(X); ngoai = [k for k in range(len(X)) if k not in LOI.values()]; P = np.zeros((len(X), 6)); noi = set(); S = []
for t in range(1, 8):      # sàn: tải chia cho nút vỏ gần nhất và lõi; dầm sàn làm việc như thanh giằng
    g = R.san(t); S.append(g.area); gan = [k for k in ngoai if abs(X[k][2] - Z[t]) < .12 and g.buffer(.6).contains(Point(X[k][:2]))]; XY = X[gan][:, :2]; B = .5; a, b, c, e = g.bounds; gx, gy = np.meshgrid(np.arange(a + B / 2, c, B), np.arange(b + B / 2, e, B)); o = contains_xy(g, gx, gy); dt = g.area / o.sum()
    for x, y in zip(gx[o], gy[o]):
        w = dt * (TINH + HOAT); dv = np.linalg.norm(XY - [x, y], axis=1); k = gan[dv.argmin()]; ds = [box(q[0], q[2], q[1], q[3]).distance(Point(x, y)) for q, _ in LO]; c_ = int(np.argmin(ds)); f = ds[c_] / (dv.min() + ds[c_] + 1e-9); P[k, 2] -= w * f; P[LOI[c_, t], 2] -= w * (1 - f)
    for k in gan: d_ = [box(q[0], q[2], q[1], q[3]).distance(Point(X[k][:2])) for q, _ in LO]; noi.add((k, LOI[int(np.argmin(d_)), t], 'san'))
    noi.add((LOI[0, t], LOI[1, t], 'noi'))
    for i, k in enumerate(gan):      # các nút cùng tầng thuộc hai khối khác nhau được sàn nối cứng trong mặt phẳng
        for j in np.argsort(np.linalg.norm(X[gan][:, :2] - X[k][:2], axis=1))[1:4]: noi.add((min(k, gan[j]), max(k, gan[j]), 'dam'))
EL += [(a, b, l) for a, b, l in noi if (min(a, b), max(a, b)) not in co_]
dien = {}
for i, mp in enumerate(R.MP):      # tải vỏ và gió đặt vào nút gần nhất
    for n, v, e in mp:
        if n[2] < -.99: continue
        from shapely.geometry import MultiPoint; u = v[1] - v[0]; u /= np.linalg.norm(u); w = np.cross(n, u); pg = Polygon([((q - v[0]) @ u, (q - v[0]) @ w) for q in v]); a, b, c, d = pg.bounds; gx, gy = np.meshgrid(np.arange(a + .4, c, .8), np.arange(b + .4, d, .8)); o = contains_xy(pg, gx, gy)
        for s, r in zip(gx[o], gy[o]):
            p = v[0] + u * s + w * r
            if min(R.f1(j, p + n * .1) for j in range(7) if j != i) < 0: continue
            k = ngoai[np.linalg.norm(X[ngoai] - p, axis=1).argmin()]; q = dien.setdefault(k, np.zeros(4)); q += .64 * np.array([*np.abs(n[:2]), 0, 1])
PG = {h: np.zeros_like(P) for h in 'xy'}
for k, q in dien.items(): P[k, 2] -= q[3] * VO; PG['x'][k, 0] += GIO * .65 * q[0]; PG['y'][k, 1] += GIO * .65 * q[1]
def td(l, c):
    if l in ('vo', 'cot', 'dam'):
        b, t = H_[c]; i = b - 2 * t; A = b * b - i * i; I = (b ** 4 - i ** 4) / 12; return ES, ES / 2.6, A, I, I, 1.6 * I
    if l[:3] == 'loi': o = LO[int(l[3])][0]; b, h, s = o[1] - o[0], o[3] - o[2], .35; A = (b * h - (b - 2 * s) * (h - 2 * s)) * .7; f = lambda b, h: (b * h ** 3 - (b - 2 * s) * (h - 2 * s) ** 3) / 12 * .5; return EC, EC / 2.4, A, f(b, h), f(h, b), f(b, h) * .4
    return ES, ES / 2.6, .012, 8e-5, 8e-5, 8e-5
CO = np.full(len(EL), 2); CO[[i for i, q in enumerate(EL) if q[2] == 'cot']] = 4; P0 = P.copy(); thep = np.array([q[2] in ('vo', 'cot', 'dam') for q in EL])
for vg in range(40):
    P = P0.copy(); I_, J_, V_, KE = [], [], [], []
    for z_, (a, b, l) in enumerate(EL):
        v = X[b] - X[a]; L = np.linalg.norm(v); e, gm, A, Iy, Iz, Jt = td(l, CO[z_]); ex = v / L; up = np.array([0, 0, 1.]) if abs(ex[2]) < .98 else np.array([1., 0, 0]); ey = np.cross(up, ex); ey /= np.linalg.norm(ey); ez = np.cross(ex, ey); Ro = np.kron(np.eye(4), np.array([ex, ey, ez])); k = np.zeros((12, 12))
        for i, j, w in ((0, 6, e * A / L), (3, 9, gm * Jt / L)): k[i, i] = k[j, j] = w; k[i, j] = k[j, i] = -w
        for i, r, sg, I in ((1, 5, 1, Iz), (2, 4, -1, Iy)): q = [i, r, i + 6, r + 6]; k[np.ix_(q, q)] += e * I / L ** 3 * np.array([[12, sg * 6 * L, -12, sg * 6 * L], [sg * 6 * L, 4 * L * L, -sg * 6 * L, 2 * L * L], [-12, -sg * 6 * L, 12, -sg * 6 * L], [sg * 6 * L, 2 * L * L, -sg * 6 * L, 4 * L * L]])
        dof = np.r_[a * 6:a * 6 + 6, b * 6:b * 6 + 6]; K = Ro.T @ k @ Ro; I_.append(np.repeat(dof, 12)); J_.append(np.tile(dof, 12)); V_.append(K.ravel()); KE.append((k @ Ro, dof, A, L, Iz))
        if thep[z_]: P[[a, b], 2] -= A * L * 7850 * 9.81 / 2
    n = len(X) * 6; K = sp.csc_matrix((np.concatenate(V_), (np.concatenate(I_), np.concatenate(J_))), (n, n)); tu = np.array([k * 6 + i for k in range(len(X)) if k not in chan for i in range(6)]); lu = sl.splu(K[tu][:, tu]); ph = lambda F: (lambda u: (u.__setitem__(tu, lu.solve(F.ravel()[tu])), u)[1])(np.zeros(n)); uP = ph(P); uG = {h: ph(PG[h]) for h in 'xy'}; us = np.zeros(len(EL))
    for h in 'xy':
        for s in (1, -1):
            u = 1.35 * uP + 1.5 * s * uG[h]
            for i, (kr, dof, A, L, I) in enumerate(KE):
                if not thep[i]: continue
                q = kr @ u[dof]; B_ = H_[CO[i]][0]; m = max(abs(q[4]) + abs(q[5]), abs(q[10]) + abs(q[11])); N_ = max(0, q[0]); ncr = np.pi ** 2 * ES * I / L ** 2; lam = math.sqrt(A * FY / ncr); ph_ = .5 * (1 + .34 * (lam - .2) + lam ** 2); chi = min(1, 1 / (ph_ + math.sqrt(max(1e-9, ph_ ** 2 - lam ** 2)))); us[i] = max(us[i], (N_ / (chi * A) if q[0] > 0 else abs(q[0]) / A) / FY + m * B_ / 2 / I / FY)      # nén có xét uốn dọc, đường cong b của Eurocode 3
    len_ = thep & (us > .9) & (CO < 7); xuong = thep & (us < .35) & (CO > 0) & (vg < 4)
    if vg >= 4 and not len_.any(): break
    CO[len_] += 1; CO[xuong & ~len_] -= 1
UP = uP.reshape(-1, 6); Rz = (K @ uP - P.ravel()).reshape(-1, 6)[sorted(chan), 2]; hoat = np.array([math.hypot(*(uG[h].reshape(-1, 6)[k, :2])) for h in 'xy' for k in ngoai if X[k][2] > 33]); treo = [k for k in K6[1][0] + K6[1][1]]
bo = lambda d: float(max(d)) if len(d) else 0
W = float(sum(q[2] * q[3] for i, q in enumerate(KE) if thep[i]) * 7.85); cot = [i for i, q in enumerate(EL) if q[2] == 'cot']
xau = sorted(ngoai, key=lambda k: UP[k, 2])[:5]; print('võng nhất', [(X[k].round(1).tolist(), round(-1000 * UP[k, 2])) for k in xau])
r = dict(nut=len(X), thanh_thep=int(thep.sum()), thep_tan=round(W), thep_kg_m2=round(W * 1000 / (sum(S) + R.san(0).area)), muc_dung_max=round(float(us.max()), 2), muc_dung_cot=round(float(us[cot].max()), 2), co_cot=H_[int(CO[cot].max())], co_max=H_[int(CO[thep].max())], vong_khoi_trang_mm=round(-1000 * min(UP[k, 2] for k in treo)), vong_khoi_vang_mm=round(-1000 * min(UP[k, 2] for l in K5 for k in l)), vong_max_mm=round(-1000 * UP[ngoai, 2].min()), ngang_dinh_mm=round(1000 * bo(hoat), 1), ty_ngang=round(36900 / (1000 * bo(hoat))), can_bang=round(float(Rz.sum() / -P[:, 2].sum()), 6), tai_kN=round(float(-P[:, 2].sum() / 1000)), vong_lap=vg)
json.dump(r, open(DL + 'ket_cau.json', 'w'), indent=1, ensure_ascii=False); np.savez(DL + 'ket_cau.npz', X=X, AB=np.array([q[:2] for i, q in enumerate(EL) if thep[i]]), us=us[thep], co=CO[thep]); print(json.dumps(r, indent=0, ensure_ascii=False))
