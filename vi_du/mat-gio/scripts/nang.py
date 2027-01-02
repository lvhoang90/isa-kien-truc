# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Nắng trực tiếp cả năm trên từng tam giác vảy (trời quang), rồi chọn gốm hay kính. python nang.py mg"""
import bpy, sys, json, numpy as np, tim_khoi as TK; from mathutils.bvhtree import BVHTree; from mathutils import Vector
ra = sys.argv[1]; d = np.load(f'{ra}/vo.npz'); T = d['TG'].reshape(-1, 3, 3); g = np.repeat(d['g'], 4, 0); n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); A = np.linalg.norm(n, axis=1) / 2; n /= np.maximum(2 * A, 1e-9)[:, None]; n *= np.sign((n * g).sum(1))[:, None]; c = T.mean(1)
V = T.reshape(-1, 3).tolist(); F = [(3 * i, 3 * i + 1, 3 * i + 2) for i in range(len(T))]
for x0, x1, y0, y1, z0, z1 in TK.LAN: k = len(V); V += [(x, y, z) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]; F += [(k + a, k + b, k + e, k + f) for a, b, e, f in ((0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7))]
b = BVHTree.FromPolygons(V, F); P = [Vector(q) for q in c + n * .03]; L = np.zeros(len(T)); tren = c[:, 2] > 0
for ng in TK.NGAY:
    for gi in TK.GIO:
        s, I = TK.mat_troi(ng, gi)
        if I <= 0: continue
        cs = n @ s; sv = Vector(s)
        for i in np.where(tren & (cs > .01))[0]:
            if b.ray_cast(P[i], sv)[0] is None: L[i] += I * cs[i] * .5 * 365 / 12 / 1000
# chọn: mỗi ô bốn tam giác; kính ở tam giác mát, gốm ở tam giác nắng; ô nào cũng có ít nhất một kính
L4, A4 = L.reshape(-1, 4), A.reshape(-1, 4); NG_ = 300.; K = L4 < NG_; K[np.arange(len(K)), L4.argmin(1)] = True; tr4 = tren.reshape(-1, 4); dt = A4[tr4].sum(); tong = (L4 * A4)[tr4].sum() / 1000; kin = (L4 * A4 * K)[tr4].sum() / 1000
S = json.load(open(f'{ra}/tang.json'))['tong']; deu = tong * A4[K & tr4].sum() / dt
r = dict(dien_tich=float(dt), kinh=float(A4[K & tr4].sum()), ty_kinh=float(A4[K & tr4].sum() / dt), nang_vo=float(tong), nang_kinh=float(kin), nang_neu_rai_deu=float(deu), cat=float(1 - kin / deu), kinh_tren_san=float(kin * 1000 / S), so_kinh=int((K & tr4).sum()), so_gom=int((~K & tr4).sum()), nang_max=float(L.max()), theo_so_kinh=[int(((K & tr4).sum(1)[tr4.any(1)] == k).sum()) for k in range(1, 5)])
json.dump(r, open(f'{ra}/nang.json', 'w'), indent=1); np.savez(f'{ra}/nang.npz', L=L4, K=K, A=A4, n=n.reshape(-1, 4, 3)); print(json.dumps(r, indent=0))
