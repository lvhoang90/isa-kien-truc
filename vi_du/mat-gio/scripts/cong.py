# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Cổng trong lưới thép: chỗ người đi xuyên vỏ. Mỗi cổng là một khối hộp phải trống; thanh nào chạm thì bỏ, thay bằng khung viền."""
import os; DL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'du_lieu', '')
import json, numpy as np, mat_gio as MG
Z = [0, 4.5] + [4.5 + 3.6 * i for i in range(1, 9)]
def _h(k): a = np.radians(k); return np.array([np.cos(a), np.sin(a)])
# tên, điểm đầu (x, y), hướng đi ra, dài, rộng thông thủy, cao thông thủy, cao độ nền
def ds():
    c = np.array(MG.G['mat']) + MG.TR * 3.0; n = MG.NG[:2]; w = json.load(open(DL + 'cau.json'))['cau'] / 2 + 2.; k = np.degrees(np.arctan2(n[1], n[0]))
    return [('Thang đông nam', (21.85, 10.9), 270, 5.0, 1.5, 2.3, 0.), ('Thang tây bắc', (10.35, 30.7), 90, 4.0, 1.5, 2.3, 0.), ('Sảnh tây nam', (14.35, 17.0), 226, 6.0, 2.0, 2.4, 0.), ('Sảnh bắc', (15.2, 29.9), 90, 4.0, 2.0, 2.4, 0.), ('Cầu tầng 6', tuple(c[:2] - n * w), k, 2 * w, 2.0, 2.2, Z[5])]
def trong(q, P):
    """Tọa độ điểm P trong hệ của cổng: dọc, ngang, cao."""
    u = _h(q[2]); v = np.array([-u[1], u[0]]); d = P[..., :2] - np.array(q[1]); return np.stack([d @ u, d @ v, P[..., 2] - q[6]], -1)
def cham(q, a, b, r, them=.05):
    t = np.linspace(0, 1, 81)[:, None]; L = trong(q, a + (b - a) * t); e = r + them
    return bool(((L[:, 0] > -e) & (L[:, 0] < q[3] + e) & (np.abs(L[:, 1]) < q[4] / 2 + e) & (L[:, 2] > -.02) & (L[:, 2] < q[5] + e)).any())
def trong_cong(p, e=.15):
    return any(-.3 < L[0] < q[3] + .3 and abs(L[1]) < q[4] / 2 + e and -.25 < L[2] < q[5] + e for q in ds() for L in [trong(q, np.array(p))])
def loi_cham(o, a, b, r):
    """Đoạn ống nằm trong lõi ở tầng trệt: trả về tỉ lệ cắt (đầu, cuối) hoặc None."""
    t = np.linspace(0, 1, 401); P = a + (b - a) * t[:, None]; k = (P[:, 0] > o[0] - r) & (P[:, 0] < o[1] + r) & (P[:, 1] > o[2] - r) & (P[:, 1] < o[3] + r) & (P[:, 2] < 4.5); return (t[k].min(), t[k].max()) if k.any() else None
def truc(X):
    g = MG.gr(X); g /= np.maximum(np.linalg.norm(g, axis=1), .2)[:, None]; Y = X - g * .32; Y[X[:, 2] < .1, 2] = 0; return Y
if __name__ == '__main__':
    import thong_cao as TC; K = TC.K; X, AB, CO = TC.XX, TC.AB, TC.CO
    for q in ds():
        c = [i for i, (a, b) in enumerate(AB) if cham(q, X[a], X[b], TC.RO[CO[i]])]; L = [trong(q, (X[AB[i][0]] + X[AB[i][1]]) / 2).round(1).tolist() for i in c]; print(q[0], len(c), [(TC.RO[CO[i]] * 2, i) for i in c], L)
    from bo_tri import LOI_CT
    C = [(8.9 - .0, 11.7, 23.7, 30.8), (11.7, 13.6, 24.4, 30.8), (18.2, 23.2, 10.8, 17.9)]
    for o in C: print(o, [(i, [round(v, 2) for v in s], X[AB[i][0]].round(1).tolist(), X[AB[i][1]].round(1).tolist()) for i, (a, b) in enumerate(AB) if (s := loi_cham(o, X[a], X[b], TC.RO[CO[i]]))])
