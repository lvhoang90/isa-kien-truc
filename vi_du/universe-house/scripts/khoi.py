# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Universe House: bốn khối 7, 6, 5, 8 mặt cắm xuyên nhau, lô góc 30 x 40 m (giả định). Mọi hình, mặt bằng, số liệu đều đọc từ tệp này.
python khoi.py  -> in số liệu từng tầng"""
import math, numpy as np
from scipy.spatial import ConvexHull
from shapely.geometry import Polygon, MultiPoint, Point, box
from shapely.ops import unary_union
Z = [0, 4.5, 8.1, 11.7, 15.3, 18.9, 22.5, 26.1]; DINH = 36.9      # sàn 8 tầng; tầng 8 thông lên đỉnh bát diện
BIEN = box(6, 6, 26, 36)      # khoảng lùi
def da_giac(n, r, x, y, z0, z1, g): a = math.radians(g) + np.arange(n) * 2 * math.pi / n; return np.array([(x + r * math.cos(t), y + r * math.sin(t), z) for z in (z0, z1) for t in a])
def xoay(P, c, g): a = math.radians(g); R = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]]); return (P - c) @ R.T + c
def hop_(w, x, y, z0, z1, g): return xoay(np.array([(x + a * w / 2, y + b * w / 2, z) for z in (z0, z1) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]), np.array([x, y, 0]), g)
import os; CY8, CH5, D5, G8 = eval(os.environ.get('RB', '(23.4, 17.6, 35.8, 18)')); CAN = 14.4; X6, Y6 = 15.6, 15.55; GOC = (0, 24, 0, -14)      # khối lập phương bốn lớp, mỗi lớp một tầng, lớp 2 và 4 đang xoay dở
DS = [('7 mặt', 7, da_giac(5, 10.4, 16.0, 25.6, 0, 15.3, 90), 'm7')]
DS += [(f'6 mặt, lớp {i + 1}', 6, hop_(CAN, X6, Y6, Z[2 + i], Z[3 + i], g), 'm6') for i, g in enumerate(GOC)]
C8 = np.array([16.0, CY8, 26.1]); R8, H8 = 10.25, DINH - 26.1; DS += [('8 mặt', 8, xoay(np.array([C8 + np.array(v) * s for v, s in (((1, 0, 0), R8), ((-1, 0, 0), R8), ((0, 1, 0), R8), ((0, -1, 0), R8), ((0, 0, 1), H8), ((0, 0, -1), H8))]), C8, G8), 'm8')]
W5 = np.array([(x, y, z) for x in (6.1, 25.9) for y, z in ((CH5, 15.3), (35.9, 15.3), (35.9, D5))]); DS += [('5 mặt', 5, W5, 'm5')]
def mat_phang(P):
    h = ConvexHull(P); E = {}; [E.setdefault(tuple(np.round(e, 4)), e) for e in h.equations]; R = []
    for e in E.values():
        if any(abs(e - q[2]).max() < 1e-3 for q in R): continue
        v = np.unique(P[np.abs(P @ e[:3] + e[3]) < 1e-4].round(6), axis=0); c = v.mean(0); u = v[0] - c; u /= np.linalg.norm(u); w = np.cross(e[:3], u); v = v[np.argsort(np.arctan2((v - c) @ w, (v - c) @ u))]; R.append((e[:3], v, e))
    return R
MP = [mat_phang(k[2]) for k in DS]
def f1(i, p): return np.max([p @ e[:3] + e[3] for _, _, e in MP[i]], 0)
def f(p): return np.min([f1(i, p) for i in range(len(DS))], 0)
def cat1(i, z):
    """Mặt cắt ngang khối i ở cao độ z."""
    P = DS[i][2]; h = ConvexHull(P); Q = []
    for s in h.simplices:
        for a, b in ((0, 1), (1, 2), (2, 0)):
            p, q = P[s[a]], P[s[b]]
            if (p[2] - z) * (q[2] - z) <= 0 and abs(p[2] - q[2]) > 1e-9: t = (z - p[2]) / (q[2] - p[2]); Q.append((p + t * (q - p))[:2])
    return MultiPoint(Q).convex_hull if len(Q) > 2 else Polygon()
def cat(z, lui=0.): return unary_union([cat1(i, z).buffer(-lui) if cat1(i, z).area > 1 else Polygon() for i in range(len(DS))])
def san(t, lui=.25):
    """Sàn tầng t: phần nằm trong vỏ ở mặt sàn; vùng thấp là chỗ vỏ nghiêng cắt dưới 2 m."""
    a = cat(Z[t] + .02, lui)
    if t == 7: a = cat1(5, Z[7] + .02).buffer(-lui).union(a.intersection(box(11.2, 27, 15.2, 33.2)))      # tầng đỉnh chỉ nằm trong khối tám mặt, phần khối nêm để thông tầng
    if t == 3: a = max(a.difference(box(0, 0, 40, HOI[3])).geoms, key=lambda g: g.area) if a.difference(box(0, 0, 40, HOI[3])).geom_type != 'Polygon' else a.difference(box(0, 0, 40, HOI[3]))      # tầng 4 để trống phía nam: hội trường tầng 3 thông lên
    return a
HOI = (8.66, 22.54, 8.62, 17.9)      # hội trường tầng 3: x0, x1, y0, y1
def cao2(t, lui=.25): return cat(Z[t] + .02, lui).intersection(cat(Z[t] + 2.0, lui))
# lõi: (loại, x0, x1, y0, y1). Hai thang không khói, buồng đệm tăng áp; thang bắc nằm ngang
LOI_CT = [('dem', 14.2, 16.9, 19.5, 21.3), ('thang', 14.2, 16.9, 21.3, 26.4), ('tm', 12.3, 14.2, 20.7, 22.7), ('tm', 12.3, 14.2, 22.7, 24.7), ('kt', 12.8, 14.2, 24.7, 26.4), ('wc_nu', 16.9, 19.2, 22.7, 24.9), ('wc_nam', 16.9, 19.2, 24.9, 27.1),
          ('dem', 12.3, 14.1, 30.0, 32.7), ('thang_x', 14.1, 19.2, 30.0, 32.7)]
CUA_T = [(16.9, 20.4, 0, 1.2), (13.2, 30.0, 270, 1.2)]; CUA_K = [(12.3, 21.7, 180, 1.0), (12.3, 23.7, 180, 1.0), (19.2, 24.1, 0, .8), (19.2, 26.3, 0, .8), (12.8, 25.5, 180, .8)]
CUA_RA = [(15.5, 19.5, 270, 1.2), (13.2, 32.7, 90, 1.2)]; HL_RA = [(14.85, 16.15, 17.1, 19.5), (12.55, 13.85, 32.7, 34.6)]      # tầng trệt: cửa buồng đệm ra hành lang thoát riêng, thẳng ra ngoài trời
if __name__ == '__main__':
    for k, m in zip(DS, MP): assert len(m) == k[1], (k[0], len(m)); b = MultiPoint(k[2][:, :2]).convex_hull; print(k[0], 'mặt', len(m), k[2].min(0).round(2), k[2].max(0).round(2), 'trong khoảng lùi' if BIEN.buffer(.01).contains(b) else 'RA NGOÀI')
    S = [san(t).area for t in range(8)]; U = [cao2(t).area for t in range(8)]; print('sàn', [round(s) for s in S], round(sum(S))); print('cao 2 m', [round(s) for s in U], round(sum(U))); B = unary_union([MultiPoint(k[2][:, :2]).convex_hull for k in DS]); print('bóng', round(B.area), round(B.area / 1200, 3)); I = cao2(0)
    for t in range(1, 8): I = I.intersection(cao2(t))
    print('chung mọi tầng', round(I.area), [round(q, 1) for q in I.bounds]); print('cao PCCC', Z[7] + 1)
