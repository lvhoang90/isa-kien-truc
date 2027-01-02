# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Mắt Gió: khối văn phòng tự do sinh từ một hàm ẩn f(x, y, z); f < 0 là trong nhà.
Thân bầu có nếp xoắn, trừ đi một đường hầm gió chéo tây nam - đông bắc, hai mép nối mượt. Chạy: python mat_gio.py mg
Ra: lưới vỏ hình thoi trên mặt xuyến, các tầng cắt đúng mặt cong, độ vênh từng tấm, chỉ tiêu."""
import sys, json, math, os
import numpy as np, contourpy
from shapely.geometry import Polygon, Point, box
from shapely.ops import unary_union
import tim_khoi as TK
Z, DINH = TK.Z, TK.DINH; HOP = (6, 26, 6, 36, 37.0)
G = dict(tam=(16., 20.92), zc=18.1, a=9.95, b=14.8, c=18.15, cd=19.1, n=4.2, m=5.5, nep=1.5, xoan=1.25, vom=(5.6, 7.2, -.4), vr=(11.2, 11.6, 6.6), mat=(16., 21., 19.6), huong=228., doc=19., rong=3.7, cao=5.0, loe=.0105, noi=2.6)
def than(p):
    x, y, z = p[..., 0] - G['tam'][0], p[..., 1] - G['tam'][1], p[..., 2] - G['zc']; a = G['a'] - G['nep'] * .5; b = G['b'] - G['nep'] * .5; q = np.maximum(np.abs(z) / np.where(z > 0, G['c'], G['cd']), 1e-9) ** G['m']
    th = np.arctan2(y / b, x / a); r = (np.abs(x / a) ** G['n'] + np.abs(y / b) ** G['n'] + 1e-12); F = (r + q) ** (1 / 3.1)
    w = np.cos(3 * th - G['xoan'] * np.pi * p[..., 2] / 37 * 2 * .5 - 2.2); w = np.sign(w) * np.abs(w) ** .8; ben = 1 - .55 * q.clip(0, 1); return (F - 1) * 10.8 - G['nep'] * .5 * w * ben
D_ = math.radians(G['huong']); dc = math.radians(G['doc']); TR = np.array([-math.cos(D_) * math.cos(dc), -math.sin(D_) * math.cos(dc), math.sin(dc)])      # trục hầm: đi từ tây nam lên đông bắc
NG = np.array([-math.sin(D_), math.cos(D_), 0.]); NG = NG / np.linalg.norm(NG); LEN = np.cross(TR, NG); LEN = LEN if LEN[2] > 0 else -LEN
def ham(p):
    d = p - np.array(G['mat']); s = d @ TR; u = d @ NG; v = d @ LEN; l = 1 + G['loe'] * np.maximum(np.abs(s) - 3, 0) ** 1.55; return ((np.abs(u / (G['rong'] * l)) ** 2.3 + np.abs(v / (G['cao'] * l)) ** 2.3 + 1e-12) ** (1 / 2.3) - 1) * 4.6
def vom(p): v = (p - np.array(G['vom'])) / np.array(G['vr']); return ((v * v).sum(-1) ** .5 - 1) * 6.5      # vòm đón khách ở góc ngã tư
def noi(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.maximum(a, b) + h * h * h * k / 6
def f(p): return noi(noi(than(p), -ham(p), G['noi']), -vom(p), 1.6)
def gr(p, e=1e-3): return np.stack([(f(p + e * np.eye(3)[i]) - f(p - e * np.eye(3)[i])) / (2 * e) for i in range(3)], -1)
def keo(p, n=6):
    for _ in range(n): g = gr(p); p = p - (f(p) / (g * g).sum(-1))[..., None] * g
    return p
# ---- tầng: cắt mặt ẩn ở cao độ z, lui vào d mét
xs, ys = np.linspace(4, 28, 241), np.linspace(4, 38, 341)
def cat(z, d=0.):
    X, Y = np.meshgrid(xs, ys); v = f(np.stack([X, Y, np.full_like(X, z)], -1)); L = contourpy.contour_generator(xs, ys, v).lines(0.); P = [Polygon(l) for l in L if len(l) > 8]; P = sorted((q.buffer(0) for q in P), key=lambda q: -q.area); R = None
    for q in P: R = q if R is None else (R.difference(q) if R.contains(q.representative_point()) else R.union(q))
    return (R.buffer(-d) if d else R).simplify(.01)
LOI = [dict(ten='Lõi đông nam', o=(18.2, 23.2, 10.8, 17.8)), dict(ten='Lõi tây bắc', o=(9.0, 13.4, 24.4, 30.8))]
LUI_VO = .55      # bề dày vỏ: lưới thép, tấm, khe bảo trì
def _tret(P): return unary_union([P] + [box(q['o'][0] - .2, q['o'][2] - .2, q['o'][1] + .2, q['o'][3] + .2) for q in LOI]).buffer(1.2).buffer(-1.2)
def tang(): R = _tang(); R[0] = _tret(R[0]); return R
def _tang(): return [cat(Z[t] + (2. if t == 0 else .0), LUI_VO if t else 2.6) for t in range(9)]
# ---- lưới vỏ trên mặt xuyến: u quanh trục hầm, v quanh tiết diện thân
NU, NV = 76, 46
def luoi():
    P = np.zeros((NU, NV, 3)); C = np.array(G['mat'])
    for i in range(NU):
        t = 2 * math.pi * i / NU; r = math.cos(t) * NG + math.sin(t) * LEN; ro = np.linspace(0, 32, 1601); v = f(C + ro[:, None] * r); tr = np.where(v < 0)[0]; r0, r1 = ro[tr[0]], ro[tr[-1]]; m = C + (r0 * .5 + r1 * .5) * r
        K = 240; an = np.linspace(0, 2 * math.pi, K, False); d = np.cos(an)[:, None] * r + np.sin(an)[:, None] * TR; lo, hi = np.zeros(K), np.full(K, 26.)
        ss = np.linspace(.2, 26, 130); V = f(m + ss[None, :, None] * d[:, None]); k = (V > 0).argmax(1); lo, hi = ss[np.maximum(k - 1, 0)], ss[k]
        for _ in range(26): mi = (lo + hi) / 2; o = f(m + mi[:, None] * d) < 0; lo = np.where(o, mi, lo); hi = np.where(o, hi, mi)
        q = m + lo[:, None] * d; q = np.vstack([q, q[:1]]); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; k0 = 0; P[i] = np.stack([np.interp(np.arange(NV) / NV * L[-1], L, q[:, j]) for j in range(3)], -1)
    return P
def muot(P, n=60):
    """Trải đều nút trên mặt cong, mỗi vòng kéo lại đúng mặt f = 0."""
    for _ in range(n): P = keo(.5 * P + .125 * (np.roll(P, 1, 0) + np.roll(P, -1, 0) + np.roll(P, 1, 1) + np.roll(P, -1, 1)), 2)
    return keo(P, 5)
# ---- nút so le i + j chẵn, mỗi tấm thoi tâm tại i + j lẻ
IJ = [(i, j) for i in range(NU) for j in range(NV) if (i + j) % 2 == 0]; ID = {q: k for k, q in enumerate(IJ)}; TAM = [(i, j) for i in range(NU) for j in range(NV) if (i + j) % 2]; n_ = lambda i, j: ID[i % NU, j % NV]
Q = np.array([[n_(i - 1, j), n_(i, j - 1), n_(i + 1, j), n_(i, j + 1)] for i, j in TAM]); E = np.array([(n_(i, j), n_(i + 1, j + s)) for i, j in IJ for s in (1, -1)])
def venh(N):
    a, b, c, d = (N[Q[:, k]] for k in range(4)); n = np.cross(c - a, d - b); n /= np.linalg.norm(n, axis=1)[:, None]; return np.abs(((b - a) * n).sum(1))      # khoảng cách hai đường chéo, mét
def vay(N, h=.30):
    """Mỗi ô thoi có một đỉnh nhô ra ngoài, gập thành bốn tam giác phẳng. Trả về đỉnh nhô và bốn tam giác mỗi ô."""
    P = N[Q]; c = P.mean(1); g = gr(c); g /= np.linalg.norm(g, axis=1)[:, None]; L = np.sqrt(np.linalg.norm(np.cross(P[:, 2] - P[:, 0], P[:, 3] - P[:, 1]), axis=1) / 2); A = c + g * (h * L / 1.6)[:, None]; return A, np.stack([np.stack([P[:, k], P[:, (k + 1) % 4], A], 1) for k in range(4)], 1), g, L
if __name__ == '__main__':
    ra = sys.argv[1]; T = tang(); S = [t.area for t in T]; g = np.stack(np.meshgrid(np.linspace(4, 28, 97), np.linspace(4, 38, 137), np.linspace(.01, 40, 161), indexing='ij'), -1); tr = g[f(g) < 0]; lo, hi = tr.min(0), tr.max(0)
    bong = unary_union([cat(z) for z in np.arange(.5, 36.9, 1.)]); ao = [[round(a, 2) for a in (lo[0], hi[0], lo[1], hi[1], hi[2])], bong.area]
    print('sàn', [round(s) for s in S], 'tổng', round(sum(S)), 'hệ số', round(sum(S) / 1200, 3)); print('bao', ao[0], 'mật độ', round(bong.area / 1200, 3), 'trệt', round(cat(.1).area)); print('số mảnh mỗi tầng', [1 if t.geom_type == 'Polygon' else len(t.geoms) for t in T], [len(t.interiors) if t.geom_type == 'Polygon' else 0 for t in T])
    for l in LOI: b = box(l['o'][0], l['o'][2], l['o'][1], l['o'][3]); print(l['ten'], 'lọt trong nhà ở các tầng', [round(t.intersection(b).area / b.area, 2) for t in T])
    P = muot(luoi(), 120); N = np.array([P[q] for q in IJ]); v = venh(N) * 1000; L = np.linalg.norm(N[E[:, 0]] - N[E[:, 1]], axis=1); A, TG, g, cl = vay(N); tren = N[Q].mean(1)[:, 2] > 0
    print('ô', len(Q), 'trên đất', tren.sum(), 'tam giác', tren.sum() * 4, '| nếu để ô phẳng thì vênh mm', np.percentile(v[tren], (50, 90, 100)).round(), '| thanh', len(E), np.percentile(L, (0, 5, 50, 95, 100)).round(2), '| cạnh ô', np.percentile(cl[tren], (0, 50, 100)).round(2), '| lệch mặt ẩn mm', round(float(np.abs(f(N)).max() * 1000), 4))
    q = TG[tren].reshape(-1, 3); ng = (q.min(0), q.max(0)); print('mép ngoài kể cả đỉnh vảy', ng[0].round(2), ng[1].round(2)); assert ng[0][0] >= 6 and ng[1][0] <= 26 and ng[0][1] >= 6 and ng[1][1] <= 36 and ng[1][2] <= 37, 'lấn khối giới hạn'
    np.savez(f'{ra}/vo.npz', P=P, N=N, Q=Q, E=E, v=v, A=A, TG=TG, g=g, cl=cl); json.dump(dict(san=S, tong=sum(S), bao=[float(q) for q in ao[0]], mat_do=bong.area / 1200, tang=[[[list(p.exterior.coords), [list(h.coords) for h in p.interiors]] for p in ([t] if t.geom_type == 'Polygon' else t.geoms)] for t in T]), open(f'{ra}/tang.json', 'w'))
