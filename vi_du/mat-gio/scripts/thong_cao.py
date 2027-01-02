# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Vùng đi được có cao thông thủy từ 2 m: trừ chỗ vỏ nghiêng và ống thép chờm vào."""
import os; DL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'du_lieu', '')
import json, numpy as np, mat_gio as MG
from shapely.geometry import LineString, Point
from shapely.ops import unary_union
Z = [0, 4.5] + [4.5 + 3.6 * i for i in range(1, 9)]; K = np.load(DL + 'khung.npz'); XX = K['Y']; AB = np.vstack([K['AB'], K['VIEN']]); CO = np.r_[K['co'], np.full(len(K['VIEN']), 4)]; RO = [.084, .11, .137, .137, .162, .203, .203, .254]
def ong(z, cao=2.0):
    R = []
    for (i, j), c in zip(AB, CO):
        a, b = XX[i], XX[j]
        if a[2] > b[2]: a, b = b, a
        r = RO[int(c)] if c < len(RO) else .254; lo, hi = z + .03 - r, z + cao + r
        if b[2] < lo or a[2] > hi: continue
        d = b[2] - a[2]; s, e = (0, 1) if d < 1e-6 else (max(0, (lo - a[2]) / d), min(1, (hi - a[2]) / d)); R.append(LineString([(a + (b - a) * s)[:2], (a + (b - a) * e)[:2]]).buffer(r + .03))
    return unary_union(R)
def vo(z, cao=2.0, lui=.1):
    V = None
    for h in np.arange(0, cao + .01, .25):
        q = MG.cat(z + h, lui); q = unary_union(list(q)) if isinstance(q, (list, tuple)) else q; V = q if V is None else V.intersection(q)
    return V
# tầng 5: dải lối đi hạ 1,05 m luồn dưới bụng mắt; tầng 7: nền nâng 20 cm phủ qua ống
TR = dict(ha=1.05, goc=-10., cx=22.4, cy=27.5, s0=-3.75, s1=3.75, rong=1.2, bac=6, mat=.27); NANG7 = .20
_d = np.array([np.sin(np.radians(TR['goc'])), np.cos(np.radians(TR['goc']))]); _n = np.array([_d[1], -_d[0]])
def dai(s0=None, s1=None, w=None):
    w = (w or TR['rong']) / 2; L = (TR['bac'] - 1) * TR['mat']; s0 = TR['s0'] - L if s0 is None else s0; s1 = TR['s1'] + L if s1 is None else s1; c = np.array([TR['cx'], TR['cy']]); return Polygon([tuple(c + _d * s + _n * q * w) for s, q in ((s0, -1), (s0, 1), (s1, 1), (s1, -1))])
def lan_can():
    w = .66; L = (TR['bac'] - 1) * TR['mat']; c = np.array([TR['cx'], TR['cy']]); return [LineString([tuple(c + _d * s + _n * q * w) for s in (TR['s0'] - L, TR['s1'] + L)]) for q in (-1, 1)]
from shapely.geometry import Polygon
def cong_cau():
    import cong as CG; q = CG.ds()[4]; u = CG._h(q[2]); v = np.array([-u[1], u[0]]); p = np.array(q[1]); return Polygon([tuple(p + u * a + v * b) for a, b in ((0, -q[4] / 2), (q[3], -q[4] / 2), (q[3], q[4] / 2), (0, q[4] / 2))])
def thap(t, san, cau=None):
    """Phần sàn tầng t (0..8) không đi được: dưới 2 m hoặc vướng ống."""
    if not t: return ong(0.).intersection(san).simplify(.02)      # tầng trệt: kính đứng, chỉ còn ống chống xiên
    z = MG.Z[t]; r = unary_union([ong(z + (NANG7 if t == 6 else 0)), san.difference(vo(z)).difference(cong_cau() if t == 5 else Polygon())]).intersection(san)
    if t == 4: r = r.difference(dai(w=1.3))
    return r.simplify(.02)
