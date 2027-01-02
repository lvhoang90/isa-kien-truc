# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Kiểm sơ bộ khung vỏ: khung không gian tuyến tính đàn hồi, nút cứng, hai lõi bê tông, sàn là thanh giằng. python khung.py mg
Tải giả định; chưa xét ổn định tổng thể, động đất, liên kết, móng. Không thay hồ sơ kết cấu."""
import sys, json, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl; from shapely.geometry import Polygon, Point, box; from shapely.ops import nearest_points; from shapely import contains_xy
import mat_gio as M, cong as CG
ra = sys.argv[1]; d = np.load(f'{ra}/vo.npz'); N, E = d['N'].copy(), d['E']; Z = M.Z; ONG = [(.168, .006), (.219, .008), (.273, .010), (.273, .016), (.324, .020), (.406, .025), (.406, .040), (.508, .050)]      # cỡ ống thép thử, từ nhẹ đến nặng
ES, EC = 2.1e11, 3.0e10; FY = 355e6; TINH, HOAT, VO, GIO = 5.0e3, 3.0e3, 1.0e3, 1.6e3
RK = .162; KHUNG_ = (.324, .025)      # khung viền cổng: ống 324 x 25
# cắt vỏ tại mặt đất: thanh xuyên z = 0 dừng ở chân ngàm
giu = [(a, b) for a, b in E if max(N[a, 2], N[b, 2]) > .05]; X = list(N); EL = []; chan = set()
for a, b in giu:
    if N[a, 2] < 0: a, b = b, a
    if N[a, 2] < .35: chan.add(a)      # nút sát đất nằm trong đế bê tông
    if N[b, 2] < 0 and N[a, 2] < .35: continue
    if N[b, 2] < 0: t = N[a, 2] / (N[a, 2] - N[b, 2]); X.append(N[a] + t * (N[b] - N[a])); b = len(X) - 1; chan.add(b); 
    if np.linalg.norm(X[a] - X[b]) > .05: EL.append((a, b, 'vo'))
    else: chan.add(a)
# trục ống thật nằm trong vỏ 0,32 m. Ống xuyên lõi thang tầng trệt: cắt và neo vào tường bê tông; ống xuyên cổng: cắt và hàn vào khung viền
X = list(CG.truc(np.array(X))); X = [np.array(p) for p in X]; RO = ONG[2][0] / 2; bo_loi, bo_cong = 0, 0; HL = [(8.9, 11.8, 23.6, 30.9), (11.6, 13.7, 24.3, 30.9), (18.1, 23.3, 10.7, 18.0)]
def cat_bo(EL, trong_, nut):
    """Cắt phần thanh nằm trong khối; mỗi đầu cắt thành nút mới qua hàm nut."""
    R = []; n = 0; tt = np.linspace(0, 1, 801)
    for a, b, l in EL:
        k = trong_(X[a] + (X[b] - X[a]) * tt[:, None])
        if not k.any(): R.append((a, b, l)); continue
        n += 1; i, j = k.argmax(), 800 - k[::-1].argmax()
        for dau, t in ((a, i), (b, j)):
            if 0 < t < 800:
                p = X[a] + (X[b] - X[a]) * tt[t]; q = len(X); X.append(p); nut(q); R.append((dau, q, l)) if np.linalg.norm(p - X[dau]) > .04 else None
    return R, n
for o in HL:
    EL, n = cat_bo(EL, lambda P, o=o: (P[:, 0] > o[0]) & (P[:, 0] < o[1]) & (P[:, 1] > o[2]) & (P[:, 1] < o[3]) & (P[:, 2] < 4.5), chan.add); bo_loi += n
VIEN = []
for q in CG.ds():
    e = RK + .03; cao, nua = q[5] + e, q[4] / 2 + e; u = CG._h(q[2]); v = np.array([-u[1], u[0]]); cau_ = q[6] > 1; tren = []
    EL, n = cat_bo(EL, lambda P, q=q: (lambda L: (L[:, 0] > -.2) & (L[:, 0] < q[3] + .2) & (np.abs(L[:, 1]) < nua) & (L[:, 2] > (-.45 if cau_ else -.1)) & (L[:, 2] < cao))(CG.trong(q, P)), tren.append); bo_cong += n
    for nhom in ([[k for k in tren if CG.trong(q, X[k])[0] < q[3] / 2], [k for k in tren if CG.trong(q, X[k])[0] >= q[3] / 2]] if cau_ else [tren]):
        L = {k: CG.trong(q, X[k]) for k in nhom}; s0 = np.mean([w[0] for w in L.values()]); day = -.45 if cau_ else 0.
        goc = [(-nua, day), (-nua, cao), (nua, cao), (nua, day)]; canh = list(zip(goc, goc[1:] + goc[:1])) if cau_ else list(zip(goc, goc[1:])); dv = []
        for (a1, c1), (a2, c2) in canh: dv.append((a1, c1, a2, c2, np.hypot(a2 - a1, c2 - c1)))
        cv = np.cumsum([0] + [w[4] for w in dv]); pt = {float(c): None for c in cv[:-1 if cau_ else None]}; noi = []
        for k, w in L.items():
            m = min(((np.hypot(w[1] - (a1 + (a2 - a1) * t), w[2] - (c1 + (c2 - c1) * t)), cv[i] + t * d_) for i, (a1, c1, a2, c2, d_) in enumerate(dv) for t in [np.clip(((w[1] - a1) * (a2 - a1) + (w[2] - c1) * (c2 - c1)) / d_ ** 2, 0, 1)])); c = round(m[1] / .1) * .1; c = min(pt, key=lambda g: abs(g - c)) if min(abs(g - c) for g in pt) < .06 else c; pt.setdefault(c, None); noi.append((k, c))
        for c in pt:
            i = min(len(dv) - 1, max(0, np.searchsorted(cv, c, 'right') - 1)); a1, c1, a2, c2, d_ = dv[i]; t = (c - cv[i]) / d_; y, h = a1 + (a2 - a1) * t, c1 + (c2 - c1) * t; X.append(np.array([*(np.array(q[1]) + u * s0 + v * y), q[6] + h])); pt[c] = len(X) - 1; not cau_ and h < .05 and chan.add(pt[c])
        th = sorted(pt); EL += [(pt[a], pt[b], 'khung') for a, b in zip(th, th[1:] + (th[:1] if cau_ else [])) if b is not None and a != b]; EL += [(k, pt[c], 'tai') for k, c in noi if np.linalg.norm(X[k] - X[pt[c]]) > .03]; VIEN.append((q[0], round(float(s0), 2), len(nhom)))
        for k, c in noi:
            if np.linalg.norm(X[k] - X[pt[c]]) <= .03: EL = [(pt[c] if a == k else a, pt[c] if b == k else b, l) for a, b, l in EL]
print('ống cắt ở lõi', bo_loi, 'ở cổng', bo_cong, VIEN)
song = {k for a, b, _ in EL for k in (a, b)}
LOI = {}
for k, q in enumerate(M.LOI):
    x0, x1, y0, y1 = q['o']
    for t in range(10): LOI[k, t] = len(X); X.append(np.array([(x0 + x1) / 2, (y0 + y1) / 2, Z[t]]))
    chan.add(LOI[k, 0]); EL += [(LOI[k, t], LOI[k, t + 1], f'loi{k}') for t in range(9)]
T = json.load(open(f'{ra}/tang.json'))['tang']; X = np.array(X); P = np.zeros((len(X), 6)); nv = np.arange(len(N)); W = 0
for t in range(1, 9):
    R = [Polygon(a, h) for a, h in T[t]]; gan = [k for k in nv if k in song and abs(X[k, 2] - Z[t]) < 1.1]; XY = X[gan][:, :2]; nhan = {}; B = .5
    for p in R:
        a, b, c, e = p.bounds; gx, gy = np.meshgrid(np.arange(a + B / 2, c, B), np.arange(b + B / 2, e, B)); o = contains_xy(p, gx, gy); dt = p.area / max(1, o.sum())
        for x, y in zip(gx[o], gy[o]):
            q = np.array([x, y]); w = dt * (TINH + HOAT); W += w; dv = np.linalg.norm(XY - q, axis=1); k = gan[dv.argmin()]; v1 = dv.min(); ds = [box(l['o'][0], l['o'][2], l['o'][1], l['o'][3]).distance(Point(x, y)) for l in M.LOI]; c_ = int(np.argmin(ds)); v2 = ds[c_]; f = v2 / (v1 + v2 + 1e-9); P[k, 2] -= w * f; P[LOI[c_, t], 2] -= w * (1 - f); nhan[k, c_] = 1
    EL += [(k, LOI[c_, t], 'san') for k, c_ in nhan]; len(R) == 1 and EL.append((LOI[0, t], LOI[1, t], 'noi'))
# tải vỏ và gió
Ao = d['TG']; ar = np.linalg.norm(np.cross(Ao[:, :, 1] - Ao[:, :, 0], Ao[:, :, 2] - Ao[:, :, 0]), axis=2).sum(1) / 2; g = d['g']; PG = {h: np.zeros_like(P) for h in 'xy'}
for (a_, q, gg) in zip(ar, d['Q'], g):
    q = [k for k in q if N[k, 2] > 0 and k in song] or [min((k for k in song if k < len(N)), key=lambda k: np.linalg.norm(N[k] - N[q[0]]))]
    for k in q: P[k, 2] -= a_ * VO / len(q); [PG[h].__setitem__((k, i), PG[h][k, i] + GIO * .65 * a_ * abs(gg[i]) / len(q)) for i, h in enumerate('xy')]
def td(loai, c=0):
    if loai == 'vo': a, b = ONG[c][0] / 2, ONG[c][0] / 2 - ONG[c][1]; A = np.pi * (a * a - b * b); I = np.pi * (a ** 4 - b ** 4) / 4; return ES, ES / 2.6, A, I, I, 2 * I
    if loai in ('khung', 'tai'): a, b = KHUNG_[0] / 2, KHUNG_[0] / 2 - KHUNG_[1]; A = np.pi * (a * a - b * b); I = np.pi * (a ** 4 - b ** 4) / 4; return ES, ES / 2.6, A, I, I, 2 * I
    if loai.startswith('loi'):
        o = M.LOI[int(loai[3])]['o']; b, h, s = o[1] - o[0], o[3] - o[2], .3; A = b * h - (b - 2 * s) * (h - 2 * s); f = lambda b, h: (b * h ** 3 - (b - 2 * s) * (h - 2 * s) ** 3) / 12; return EC, EC / 2.4, A * .7, f(b, h) * .5, f(h, b) * .5, 1.5 * f(b, h) * .2
    return ES, ES / 2.6, .012, 1e-9, 1e-9, 1e-9
P_ = P.copy(); CO = np.full(len(EL), 2)
for vong in range(30):
    P = P_.copy(); I_, J_, V_ = [], [], []; KE = []; A_g = np.zeros(len(X))
    for z_, (a, b, l) in enumerate(EL):
        v = X[b] - X[a]; L = np.linalg.norm(v); e, gm, A, Iy, Iz, Jt = td(l, CO[z_]); ex = v / L; up = np.array([0, 0, 1.]) if abs(ex[2]) < .98 else np.array([1., 0, 0]); ey = np.cross(up, ex); ey /= np.linalg.norm(ey); ez = np.cross(ex, ey); R = np.kron(np.eye(4), np.array([ex, ey, ez])); k = np.zeros((12, 12)); 
        for i, j, w in ((0, 6, e * A / L), (3, 9, gm * Jt / L)): k[i, i] = k[j, j] = w; k[i, j] = k[j, i] = -w
        for (i, r, sg, I) in ((1, 5, 1, Iz), (2, 4, -1, Iy)):
            q = [i, r, i + 6, r + 6]; k[np.ix_(q, q)] += e * I / L ** 3 * np.array([[12, sg * 6 * L, -12, sg * 6 * L], [sg * 6 * L, 4 * L * L, -sg * 6 * L, 2 * L * L], [-12, -sg * 6 * L, 12, -sg * 6 * L], [sg * 6 * L, 2 * L * L, -sg * 6 * L, 4 * L * L]])
        dof = np.r_[a * 6:a * 6 + 6, b * 6:b * 6 + 6]; K = R.T @ k @ R; I_.append(np.repeat(dof, 12)); J_.append(np.tile(dof, 12)); V_.append(K.ravel()); KE.append((k @ R, dof, A, L, l, CO[z_])); 
        if l in ('vo', 'khung', 'tai'): P[[a, b], 2] -= A * L * 7850 * 9.81 / 2
    n = len(X) * 6; dung = {k for a, b, _ in EL for k in (a, b)}; K = sp.csc_matrix((np.concatenate(V_), (np.concatenate(I_), np.concatenate(J_))), (n, n)); tu = np.array([k * 6 + i for k in sorted(dung) if k not in chan for i in range(6)]); lu = sl.splu(K[tu][:, tu]); ph = lambda F: (lambda u: (u.__setitem__(tu, lu.solve(F.ravel()[tu])), u)[1])(np.zeros(n))
    uP, uG = ph(P), {h: ph(PG[h]) for h in 'xy'}; kq = {}; tong = np.zeros(len(EL))
    def us(u):
        o = np.zeros(len(EL)); nen = np.zeros(len(EL))
        for i, (kr, dof, A, L, l, c_) in enumerate(KE):
            if l in ('vo', 'khung'): r_ = ONG[c_][0] / 2 if l == 'vo' else KHUNG_[0] / 2; iv = td(l, c_)[3]; q = kr @ u[dof]; mm = max(np.hypot(q[4], q[5]), np.hypot(q[10], q[11])); o[i] = abs(q[0]) / A + mm * r_ / iv; nen[i] = max(0, q[0]) / (np.pi ** 2 * ES * iv / L ** 2)
        return o, nen
    for h in 'xy':
        for s in (1, -1): a, b = us(1.35 * uP + s * 1.5 * uG[h]); tong = np.maximum(tong, a); kq['eu'] = max(kq.get('eu', 0), b.max())

    vo = np.array([l == 'vo' for *_, l in EL]); u_ = tong / FY; print('vòng', vong, 'mức dùng lớn nhất', round(u_[vo].max(), 2), 'thép', round(sum(k[2] * k[3] for k in KE if k[4] == 'vo') * 7.85), 'tấn', flush=True)
    len_ = vo & (u_ > .85) & (CO < len(ONG) - 1); xuong = vo & (u_ < .30) & (CO > 0) & (vong < 5)
    if vong >= 5 and not len_.any(): break
    CO[len_] += 1; CO[xuong & ~len_] -= 1
vo = np.array([l == 'vo' for *_, l in EL]); UP = uP.reshape(-1, 6); nvt = [k for k in dung if k < len(N)]; dinh = [k for k in nvt if N[k, 2] > 33]
kh = lambda u: np.linalg.norm(u.reshape(-1, 6)[dinh][:, :2], axis=1).max(); R = K @ uP - P.ravel(); tl = R.reshape(-1, 6)[sorted(chan), 2].sum()
r = dict(nut=len(dung), thanh=int(vo.sum()), bac_tu_do=len(tu), ong={f'{a*1000:.0f} x {b*1000:.0f}': int((CO[vo] == i).sum()) for i, (a, b) in enumerate(ONG)}, us_khung=float(tong[np.array([l == 'khung' for *_, l in EL])].max() / FY), ong_cat_loi=bo_loi, ong_cat_cong=bo_cong, thep_tan=float(sum(k[2] * k[3] for k in KE if k[4] in ('vo', 'khung', 'tai')) * 7.85), vong_mm=float(-UP[nvt, 2].min() * 1000), ngang_x_mm=float(kh(uG['x']) * 1000), ngang_y_mm=float(kh(uG['y']) * 1000), ty_ngang=float(36.9 / max(kh(uG['x']), kh(uG['y']))), us_p50=float(np.percentile(tong[vo], 50) / FY), us_p99=float(np.percentile(tong[vo], 99) / FY), us_max=float(tong.max() / FY), euler_max=float(kq['eu']), can_bang=float(tl / -P[:, 2].sum()), tai_kN=float(-P[:, 2].sum() / 1000), phan_vo=float(1 - R.reshape(-1, 6)[[LOI[0, 0], LOI[1, 0]], 2].sum() / tl))
json.dump(r, open(f'{ra}/khung.json', 'w'), indent=1); np.savez(f'{ra}/khung.npz', VIEN=np.array([(a, b) for a, b, l in EL if l in ('khung', 'tai')]), Y=X, X=X, AB=np.array([(a, b) for a, b, l in EL if l == 'vo']), us=tong[vo] / FY, co=CO[vo], u=UP[:, :3]); print(json.dumps(r, indent=0))
