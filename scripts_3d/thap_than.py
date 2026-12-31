# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Hình khối năm tòa tháp: Landmark 81, Bitexco, Vietcombank, Landmark 72, Lotte Center Hà Nội.
Đường bao: © OpenStreetMap contributors, ODbL 1.0. Chiều cao, số tầng: CTBUH, Wikipedia. Bậc giật cấp, khe, đường cong: đo tỷ lệ trên ảnh chụp công khai, sai số 2-5 m, xem references/thap-viet.md.
Không phải bản vẽ của chủ đầu tư. Không gắn thương hiệu."""
import json, os, math
from nen3d import *
from canh_quan import *
import nen3d as K_, thap_vat_lieu as VL
D = json.load(open(os.path.join(K_.GOC, '..', 'du_lieu', 'thap_viet_osm.json'), encoding='utf-8'))
def bao(k, i): return [tuple(p) for p in next(q['bao'] for q in D['thap'][k] if q['id'] == i)]
def dt2(P): return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1]))
def nghich(P): return list(P) if dt2(P) > 0 else list(P)[::-1]
def tam(P): S = dt2(P) / 2; return tuple(sum((a[i] + b[i]) * (a[0] * b[1] - b[0] * a[1]) for a, b in zip(P, P[1:] + P[:1])) / 6 / S for i in (0, 1))
def loi(P):
    P = sorted(set(P)); H = []
    for Q in (P, P[::-1]):
        k = []
        for p in Q:
            while len(k) > 1 and (k[-1][0] - k[-2][0]) * (p[1] - k[-2][1]) - (k[-1][1] - k[-2][1]) * (p[0] - k[-2][0]) <= 0: k.pop()
            k.append(p)
        H += k[:-1]
    return H
def vat_lieu():
    """Vật liệu riêng của từng tháp, bổ sung cho bộ chung."""
    VL.nap(); k = VL.kinh_thap
    k('l81_kinh', ((.70, .84, .90), (.32, .42, .44), .26), 'can_ho', 1.55, 3.6, ty_le=.22); k('bx_kinh', ((.93, .94, .95), (.74, .77, .80), .27), 'van_phong', 1.45, 3.85, ty_le=.45); k('bx_khe', ((.70, .74, .78), (.30, .33, .35), .20), 'van_phong', 1.45, 3.85)
    k('vcb_kinh', ((.86, .92, .96), (.66, .72, .76), .30), 'van_phong', 1.6, 4.6, ty_le=.4); k('l72_kinh', ((.46, .84, .96), (.34, .62, .70), .28), 'van_phong', 1.6, 4.2); k('l72_tren', ((.46, .84, .96), (.34, .62, .70), .28), 'can_ho', 1.6, 3.3, ty_le=.35); k('l72_ch', 'trung_tinh', 'can_ho', 1.8, 1.9, ty_le=.45)
    k('lt_kinh', ((.64, .88, .88), (.44, .62, .60), .27), 'van_phong', 1.5, 4.2); k('lt_tren', ((.64, .88, .88), (.44, .62, .60), .27), 'khach_san', 1.5, 3.6); k('lt_hop', ((.20, .52, .95), (.12, .26, .46), .22), 'van_phong', 2.0, 4.)
    VL.lam_kim_loai('lam_nau', (.185, .150, .125), .55); VL.lam_kim_loai('lam_bx', (.075, .062, .056), .5); VL.granite('da_vcb', (.66, .455, .235), .45, (1.2, .9)); VL.lam_kim_loai('lam_vcb', (.30, .245, .165), .5); VL.lam_kim_loai('lam_toi', (.075, .080, .088), .45); VL.lam_kim_loai('lam_xam', (.34, .335, .32), .4); VL.nhom_anod('nep_sang', (.66, .68, .70), .30); VL.nhom_anod('nep_toi', (.13, .14, .15), .38); VL.nhom_anod('vay_bx', (.40, .39, .38), .36)
    VL.granite('da_vang', (.56, .46, .33), .45, (1.6, .9)); VL.granite('da_sang', (.52, .51, .49), .40); VL.granite('da_dam', (.20, .195, .19), .34); VL.be_tong_son('nep_kem', (.72, .66, .52), .55); VL.be_tong_son('trang_son', (.80, .81, .81), .5); VL.be_tong_son('be_ch', (.56, .48, .38), .7)
    M['kinh_mo'] = vl('kinh_mo', (.70, .76, .78), .32, .1); M['toi_khe'] = vl('toi_khe', (.018, .020, .023), .5); M['thep_trang'] = vl('thep_trang', (.62, .64, .66), .38, .5); M['mai_san'] = vl('mai_san', (.30, .30, .29), .85)
# ---------------- vỏ tháp
def vong(P, o):
    """Chia đường bao thành ô rộng khoảng o. Trả về [(cạnh, tỷ lệ trên cạnh)], giữ nguyên góc."""
    r = []
    for i, (a, c) in enumerate(zip(P, P[1:] + P[:1])): n = max(1, round(math.hypot(c[0] - a[0], c[1] - a[1]) / o)); r += [(i, j / n) for j in range(n)]
    return r
def ngoai(R):
    n = len(R); W = []
    for i in range(n): a, b, c = Vector(R[i - 1]), Vector(R[i]), Vector(R[(i + 1) % n]); p, q = (b - a), (c - b); p = Vector((p.y, -p.x)).normalized() if p.length > 1e-6 else Vector((0, 0)); q = Vector((q.y, -q.x)).normalized() if q.length > 1e-6 else p; m = p + q; m = m.normalized() if m.length > 1e-6 else q; W.append(m / max(.5, m.dot(q)))
    return W
def than(P, z0, z1, tang, kinh, P1=None, o=1.5, hb=.8, bang='spandrel', nan='nep_toi', dn=.14, rn=.07, vay=0, day=.14, m_vay='nep_toi', chon=None, mai='mai_san', lc=0):
    """Thân tháp: mỗi tầng một dải bụng, một hàng ô kính, vây ngang, nan đứng. P1: đường bao ở đỉnh (cùng số đỉnh).
    chon(cạnh, tỷ lệ, z) trả về vật liệu thay cho cả ô, hoặc None. lc: lan can kính cao lc mét trên mái."""
    if dt2(P) < 0: P = P[::-1]; P1 = P1 and P1[::-1]
    V = vong(P, o); n = len(V); T = lambda z: (z - z0) / (z1 - z0)
    def R(z):
        Q = P if not P1 else [tuple(a[k] + (b[k] - a[k]) * T(z) for k in (0, 1)) for a, b in zip(P, P1)]; return [tuple(Q[i][k] + (Q[(i + 1) % len(Q)][k] - Q[i][k]) * t for k in (0, 1)) for i, t in V]
    if not P1: R0 = R(z0); W0 = ngoai(R0); R = lambda z: R0
    dz = (z1 - z0) / tang; Ks = {}
    def o_(A, B, za, zb, i, m): V_, F_ = Ks.setdefault(m, ([], [])); b = len(V_); j = (i + 1) % n; V_.extend([(*A[i], za), (*A[j], za), (*B[j], zb), (*B[i], zb)]); F_.append((b, b + 1, b + 2, b + 3))
    vanh_ = lambda A, W, e, za, zb, m: khoi([(p[0] + w.x * f, p[1] + w.y * f, z) for f, z in ((0, za), (e, za), (e, zb), (0, zb)) for p, w in zip(A, W)], [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for k in range(3) for i in range(n)], m)
    N = [([], []) for _ in range(1)]
    for t in range(tang):
        a = z0 + t * dz; b = a + dz; A, B, C = R(a), R(a + hb), R(b); W = W0 if not P1 else ngoai(A)
        for i in range(n):
            m = chon and chon(V[i][0], V[i][1], a + dz / 2)
            if m: o_(A, C, a, b, i, m)
            else: hb > 0 and o_(A, B, a, a + hb, i, bang); o_(B, C, a + hb, b, i, kinh)
        if vay: vanh_(B, W, vay, a + hb - day, a + hb, m_vay)
        if nan:
            V_, F_ = N[0]; W1 = W0 if not P1 else ngoai(C)
            for i in range(n):
                p, q = Vector(A[i]), Vector(C[i]); w, w1 = W[i], W1[i]; u = Vector((-w.y, w.x)).normalized() * rn / 2; k = len(V_); V_.extend([(*(p - u), a), (*(p - u + w * dn), a), (*(p + u + w * dn), a), (*(p + u), a), (*(q - u), b), (*(q - u + w1 * dn), b), (*(q + u + w1 * dn), b), (*(q + u), b)]); F_.extend([(k + 1, k, k + 4, k + 5), (k + 2, k + 1, k + 5, k + 6), (k + 3, k + 2, k + 6, k + 7)])
    for m, (V_, F_) in Ks.items(): khoi(V_, F_, m)
    nan and khoi(*N[0], nan); E = R(z1); mai and khoi([(*p, z1 - .02) for p in E], [tuple(range(n))], mai); W = W0 if not P1 else ngoai(E); vanh_(E, W, .16, z1 - .5, z1 + .12, bang)
    if lc: khoi([(*p, z) for z in (z1 + .1, z1 + lc) for p in E], [f for i in range(n) for f in ((i, (i + 1) % n, n + (i + 1) % n, n + i),)], kinh); khoi([(p[0] - w.x * .1, p[1] - w.y * .1, z) for z in (z1 + .1, z1 + lc) for p, w in zip(E, W)], [(n + i, n + (i + 1) % n, (i + 1) % n, i) for i in range(n)], 'spandrel')
    return E
def hop_x(p, e, w, l, z0, z1, m): e = Vector(e).normalized(); u = Vector((-e.y, e.x)); p = Vector(p[:2]); lt([tuple(p + e * a * l / 2 + u * b * w / 2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], z0, z1, m)
def giua(p, q, t): return tuple(p[k] + (q[k] - p[k]) * t for k in (0, 1))

# ================= LANDMARK 81
H81 = [[103, 173, 283, 283, 166, 68], [200, 215, 366, 373, 215, 177], [200, 331, 387, 387, 380, 276], [200, 331, 387, 396, 380, 276], [120, 180, 298, 298, 127, 94], [60, 130, 187, 187, 80, 53]]
DAI81 = ((93, 96.4), (188, 191.4), (269, 272.4), (356, 359.8))
def landmark81():
    """Landmark 81: bó 36 ống vuông 9,3 m cao thấp như bụi tre, chóp giàn thép rỗng tới 461,2 m."""
    O, u, v, g = Vector((-13.5, -20.1)), Vector((.7815, .6239)), Vector((-.6239, .7815)), 9.3; X = lambda i, j: O + (u * i + v * j) * g; de = bao('landmark81', 622296615); z_de = 35
    c = Vector(tam(nghich(de))); than(de, .3, 7, 1, 'k_trong', o=3.2, hb=.3, bang='da_dam', nan='nep_sang', dn=.4, rn=.3, mai=None); lt(de, 0, .3, 'da_dam')
    than(de, 7, 31, 5, 'k_trong', o=2.2, hb=2.3, bang='da_sang', nan='da_sang', dn=.35, rn=.45, mai=None); than(de, 31, z_de, 1, 'lam_toi', o=6, hb=.4, bang='da_sang', nan=None, lc=1.3)
    q = Vector(tam(nghich(bao('landmark81', 622296616))))
    for i in range(46):       # vườn trên mái đế
        a = nghich(de)[i % len(de)]; b = nghich(de)[(i + 1) % len(de)]; p = Vector(giua(a, b, (i * .37) % 1)); p = p + (c - p).normalized() * (3.5 + i % 3); bui_thap(p.x, p.y, 1.3 + .5 * (i % 3), z_de + .1)
    H = lambda i, j: H81[j][i] if 0 <= i < 6 and 0 <= j < 6 else z_de; Ks = {}
    def qd(a, b, za, zb, m): V_, F_ = Ks.setdefault(m, ([], [])); k = len(V_); V_.extend([(*a, za), (*b, za), (*b, zb), (*a, zb)]); F_.append((k, k + 1, k + 2, k + 3))
    def hopd(p, w, r, e, za, zb, m):       # thanh đứng nhô e ra ngoài, rộng r
        t = Vector((-w.y, w.x)) * r / 2; a, b, c_, d = p - t, p - t + w * e, p + t + w * e, p + t; V_, F_ = Ks.setdefault(m, ([], [])); k = len(V_); V_.extend([(*s, z) for z in (za, zb) for s in (a, b, c_, d)]); F_.extend([(k + 1, k, k + 4, k + 5)[::-1], (k + 1, k + 2, k + 6, k + 5), (k + 2, k + 3, k + 7, k + 6), (k + 4, k + 5, k + 6, k + 7)])
    for j in range(6):
        for i in range(6):
            h = H(i, j); goc = [X(i, j), X(i + 1, j), X(i + 1, j + 1), X(i, j + 1)]; lt([tuple(p) for p in goc], h - .3, h, 'mai_san')
            for s, (di, dj) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
                h2 = H(i + di, j + dj)
                if h2 >= h: continue
                a, b = goc[s], goc[(s + 1) % 4]; e = (b - a).normalized(); w = Vector((e.y, -e.x)); a1, b1 = a + e * .30, b - e * .30; so = 6; z = h2
                qd(a - w * .5, b - w * .5, h2, h, 'toi_khe')       # khe tối giữa hai ống
                while z < h - .2:
                    tg = 3.6 if z < 276 else 7.2; zt = min(h, (math.floor((z - z_de + .01) / tg) + 1) * tg + z_de) if z < 276 else min(h, z + 7.2 if h - z > 9 else h); dai = next((d for d in DAI81 if d[0] < (z + zt) / 2 < d[1] + 1.2), None)
                    A = [a1 + (b1 - a1) * k / so for k in range(so + 1)]
                    if dai: qd(a1, b1, z, zt, 'lam_toi')
                    else:
                        hb = .55 if tg < 5 else .8; ban = tg < 5 and 40 < z < 268
                        [qd(A[k], A[k + 1], z, z + hb, 'spandrel') for k in range(so)]
                        for k in range(so):
                            if ban and k in (2, 3) and 70 < z < 262 and (s + i + j) % 2 == 0 and round(z / 3.6) % 3: qd(A[k], A[k + 1], z + hb, zt, 'toi_khe'); qd(A[k] + w * .05, A[k + 1] + w * .05, z + hb, z + hb + 1.0, 'l81_kinh'); continue
                            tg > 5 and qd(A[k], A[k + 1], z + hb, z + hb + (zt - z - hb) / 2, 'l81_kinh'); qd(A[k], A[k + 1], z + hb + (zt - z - hb) / 2 if tg > 5 else z + hb, zt, 'l81_kinh')
                        qd(a1 + w * .10, b1 + w * .10, z + hb - .22, z + hb, 'nep_toi')
                    z = zt
                for k in range(1, so): hopd(A[k], w, .09, .16, h2, h, 'nep_toi')
                for p in (a1, b1): hopd(p, w, .42, .22, h2, h + 2.4, 'nep_sang')
                [hopd(a1 + (b1 - a1) * f, w, .10, .24, h2, min(h, 268), 'led_tre') for f in (.25, .75) if h2 < 262]
                qd(a1, b1, h, h + 2.2, 'l81_kinh'); qd(b1 - w * .1, a1 - w * .1, h, h + 2.2, 'spandrel'); qd(a1 + w * .12, b1 + w * .12, h + 2.1, h + 2.35, 'nep_sang')
            if h in (380, 283, 276, 298): [bui_thap(p.x, p.y, 1.1, h) for p in (goc[0].lerp(goc[2], .3), goc[1].lerp(goc[3], .35), goc[0].lerp(goc[2], .7))]
    for m, (V_, F_) in Ks.items(): khoi(V_, F_, m)
    # chóp giàn thép: hộp vuông 8,9 m, không thu nhỏ
    c = X(3.5, 2.5); r = 4.45; z0, z1, k = 387, 454.6, 10; Q = [c + (u * a + v * b) * r for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; T = 'thep_trang'
    for a, b in zip(Q, Q[1:] + Q[:1]):
        thanh((*a, z0), (*a, z1 + .4), .75, .75, T)
        for t in (.2, .4, .6, .8): p = a.lerp(b, t); thanh((*p, z0), (*p, z1), .26, .42, T)
        for n in range(k + 1): z = z0 + (z1 - z0) * n / k; thanh((*a, z), (*b, z), .55, .55, T)
    for n in range(k + 1): z = z0 + (z1 - z0) * n / k; thanh((*Q[0], z), (*Q[2], z), .22, .22, T); thanh((*Q[1], z), (*Q[3], z), .22, .22, T); n < k and tru(c.x, c.y, .28, z + .5, z + 1.1, 'led_chop', 10)
    for a in Q: thanh((*a, z1), (c.x, c.y, 458.2), .4, .4, T)
    for n in range(5): z = 457.6 + n * .72; thanh((c.x, c.y, z), (c.x, c.y, z + .72), .34, .34, 'do' if n % 2 == 0 and 'do' in M else 'trang', 10)
    tru(c.x + 8, c.y + 8.5, 1.3, 396, 398.5, 'nep_toi', 12); thanh((c.x + 8, c.y + 8.5, 398.5), (c.x + 14, c.y + 13, 401.5), .9, .7, 'nep_toi')

# ================= BITEXCO
def noi_suy(z, T): return T[0][1] if z <= T[0][0] else next((a[1] + (b[1] - a[1]) * (z - a[0]) / (b[0] - a[0]) for a, b in zip(T, T[1:]) if z <= b[0]), T[-1][1])
def muot_ns(z, T): return sum(noi_suy(z + d, T) for d in (-8, -4, 0, 4, 8)) / 5
def bitexco():
    """Bitexco: hai lớp vỏ cong úp vào nhau như búp sen, vỏ lưng vút tới 262,5 m, đĩa sân đỗ nhô ở 191,4 m."""
    H_ = loi(bao('bitexco', 1222241871) + bao('bitexco', 1222241874) + bao('bitexco', 1222241872)); d = Vector((.530, -.848)); w = Vector((.848, .530)); c = Vector(tam(H_)); L_ = [((Vector(p) - c).dot(d), (Vector(p) - c).dot(w)) for p in muot(H_, 6)]; s0, s1 = min(p[0] for p in L_), max(p[0] for p in L_); LL = s1 - s0
    # nửa đường bao mỗi phía, tính từ đầu lưng (tây bắc) tới mũi (đông nam), chia đều theo cung
    def nua(e):
        P = sorted((p for p in L_ if p[1] * e >= 0), key=lambda p: math.atan2(p[1] * e, -(p[0] - (s0 + s1) / 2))); P = [(s0, 0)] + P + [(s1, 0)]; C = [0]
        for a, b in zip(P, P[1:]): C.append(C[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
        n = round(C[-1] / 1.45); r = []
        for i in range(n + 1): t = C[-1] * i / n; k = max(0, min(len(P) - 2, next((j for j in range(len(C) - 1) if C[j + 1] >= t), len(P) - 2))); f = (t - C[k]) / max(1e-6, C[k + 1] - C[k]); r.append(((P[k][0] + (P[k + 1][0] - P[k][0]) * f - s0) / LL, P[k][1] + (P[k + 1][1] - P[k][1]) * f))
        return r
    NE, SW = nua(1), nua(-1)
    lui = lambda z: muot_ns(z, ((-30, .5), (30, .3), (70, 0), (122, 1.3), (173, 4.1), (199, 6.), (233, 8.4), (262.5, 11.4), (290, 14))) * LL / 58.3      # mép lưng lùi vào
    mui = lambda z: muot_ns(z, ((-30, 57.4), (30, 57.9), (70, 58.3), (137, 56.2), (190, 56.7), (290, 56.7))) * LL / 58.3
    be_ = lambda z: muot_ns(z, ((-30, .97), (30, .985), (70, 1.), (136, .94), (191, .81), (230, .64), (255, .46), (262.5, .38), (290, .2)))
    luong = lambda z: noi_suy(z, ((191, 37.6), (215, 32.6), (241, 26.7), (255, 22.8), (262.5, 20.7))) * LL / 58.3      # mép trước của vỏ lưng, trên sân đỗ
    seam_ne = lambda z: mui(z) if z < 136 else noi_suy(z, ((136, 56.2 * LL / 58.3), (165, 48.2 * LL / 58.3), (191, 37.6 * LL / 58.3))) if z < 191 else luong(z)
    seam_sw = lambda z: noi_suy(z, ((22, 49 * LL / 58.3), (110, 45 * LL / 58.3), (191, 37.6 * LL / 58.3))) if z < 191 else luong(z)
    def diem(q, z, r=0): a, b = lui(z), mui(z); s = a + q[0] * (b - a); return s, q[1] * be_(z)
    XY = lambda s, t: c + d * (s + s0) + w * t
    def nua_vong(Q, z, seam, r):        # các điểm một phía, cắt ở đường nối; r: nhô ra ngoài
        P = [diem(q, z) for q in Q]; e = 1 if Q is NE else -1; o = []
        for i, p in enumerate(P):
            if p[0] > seam:
                a = P[i - 1]; f = (seam - a[0]) / max(1e-6, p[0] - a[0]); p = (seam, a[1] + (p[1] - a[1]) * f) if a[0] < seam else o_cuoi
            o_cuoi = p; o.append(p)
        N = []
        for i, p in enumerate(o): a, b = P[max(0, i - 1)], P[min(len(P) - 1, i + 1)]; t = Vector((b[0] - a[0], b[1] - a[1])); m = Vector((-t.y, t.x)) * e; m = m.normalized() if m.length > 1e-6 else Vector((-1, 0)); N.append((-1., 0.) if i == 0 else tuple(m))
        return [XY(p[0] + n[0] * r, p[1] + n[1] * r) for p, n in zip(o, N)], o
    Ks = {}
    def qd(a, b, c_, e, m):
        if (a - b).length < .02 and (c_ - e).length < .02: return
        V_, F_ = Ks.setdefault(m, ([], [])); k = len(V_); V_.extend([tuple(a), tuple(b), tuple(c_), tuple(e)]); F_.append((k, k + 1, k + 2, k + 3))
    z3 = lambda P, z: [Vector((p.x, p.y, z)) for p in P]
    de = bao('bitexco', 1222241873); than(de, .3, 6, 1, 'k_trong', o=2.8, hb=.3, bang='da_dam', nan='nep_sang', dn=.3, rn=.2, mai=None); than(de, 6, 22.5, 4, 'bx_khe', o=1.8, hb=.8, bang='da_dam', nan='nep_toi', lc=1.2)
    dz = 3.85
    # vỏ trước: vòng kín từ chân tới 187, vòng kính sáng ngay dưới sân đỗ
    z = 0.
    while z < 187:
        b = min(187, z + dz); hb = .55; ks = 'k_trong' if z > 180 else 'bx_kinh'; A = {q: nua_vong(NE, q, 1e9, 0)[0][::-1] + nua_vong(SW, q, 1e9, 0)[0][1:-1] for q in (z, z + hb, b)}; n = len(A[z]); F = nua_vong(NE, z + hb, 1e9, .30)[0][::-1] + nua_vong(SW, z + hb, 1e9, .30)[0][1:-1]; P, Q, R = z3(A[z], z), z3(A[z + hb], z + hb), z3(A[b], b); T1, T0 = z3(F, z + hb), z3(F, z + hb - .13)
        for i in range(n): j = (i + 1) % n; i, j = j, i; qd(P[i], P[j], Q[j], Q[i], 'vay_bx'); qd(Q[i], Q[j], R[j], R[i], ks); qd(T0[i], T0[j], T1[j], T1[i], 'vay_bx'); qd(T1[i], T1[j], Q[j], Q[i], 'vay_bx'); qd(P[i], P[j], T0[j], T0[i], 'nep_toi')
        z = b
    khoi([tuple(p) for p in R], [tuple(range(n))], 'mai_san')
    # vỏ lưng: dải hở ôm lưng, nhô 0,9 m so với vỏ trước, hai mép chạy chéo lên sân đỗ
    z = 0.; ZT = 250.25
    while z < ZT - .1:
        b = min(ZT, z + dz); hb = .55; vy = .30 if z < 195 else .75
        lay = lambda q, r: (nua_vong(NE, q, seam_ne(q), r), nua_vong(SW, q, seam_sw(q), r))
        S_ = {q: lay(q, .9) for q in (z, z + hb, b)}; Fv = lay(z + hb, .9 + vy); Ft = lay(z, 0), lay(b, 0)
        for e in (0, 1):
            P, Q, R = (z3(S_[q][e][0], q) for q in (z, z + hb, b)); T1, T0 = z3(Fv[e][0], z + hb), z3(Fv[e][0], z + hb - .13); o = S_[z][e][1]; HQ = NE if e == 0 else SW
            for i in range(len(P) - 1):
                x, y = (i + 1, i) if e == 0 else (i, i + 1); sn = HQ[i][0]; lam = 107 <= z + dz / 2 <= 116.6 and ((e == 0 and .06 + (z - 107) * .004 < sn < .80) or (e == 1 and sn < .05 and False)); 
                if lam: qd(P[x], P[y], R[y], R[x], 'lam_bx')
                else: qd(P[x], P[y], Q[y], Q[x], 'vay_bx'); qd(Q[x], Q[y], R[y], R[x], 'bx_kinh')
                k_ = 1 if z < 195 or sn < .30 - .0 * z else 0
                qd(T0[x], T0[y], T1[y], T1[x], 'vay_bx'); qd(T1[x], T1[y], Q[y], Q[x], 'vay_bx'); qd(P[x], P[y], T0[y], T0[x], 'nep_toi')
            # mép vỏ: bản kim loại sáng dày chạy theo đường nối
            a0, a1 = z3([S_[z][e][0][-1], Ft[0][e][0][-1]], z), z3([S_[b][e][0][-1], Ft[1][e][0][-1]], b); x, y = (0, 1) if e == 1 else (1, 0); qd(a0[x], a0[y], a1[y], a1[x], 'nep_sang'); thanh(tuple(a0[0]), tuple(a1[0]), .42, .42, 'nep_sang')
        if z > 183:           # mặt trước của vỏ lưng, trên sân đỗ: lõm vào
            def lom(q):
                p, r_ = nua_vong(NE, q, seam_ne(q), .5)[1][-1], nua_vong(SW, q, seam_sw(q), .5)[1][-1]; return [XY(p[0] - 3.2 * math.sin(PI * k / 10) * min(1, abs(p[1] - r_[1]) / 20), p[1] + (r_[1] - p[1]) * k / 10) for k in range(11)]
            P, Q, R = z3(lom(z), z), z3(lom(z + hb), z + hb), z3(lom(b), b)
            for i in range(10): toi = 243 < z and 3 <= i <= 6; qd(P[i + 1], P[i], Q[i], Q[i + 1], 'nep_toi'); qd(Q[i + 1], Q[i], R[i], R[i + 1], 'toi_khe' if toi else 'bx_khe')
        z = b
    # đỉnh hở: tấm kính mờ xếp đứng, mép trên vát từ 262,5 (lưng) xuống 255 (mặt trước)
    P = {q: (nua_vong(NE, q, luong(q), .9)[0], nua_vong(SW, q, luong(q), .9)[0]) for q in (ZT, 256.)}; vong_ = P[ZT][0][::-1] + P[ZT][1][1:]; g = sum((Vector(p) for p in vong_), Vector((0, 0))) / len(vong_); khoi([(p.x, p.y, ZT) for p in vong_], [tuple(range(len(vong_)))][::-1], 'mai_san')
    for e in (0, 1):
        for i in range(len(P[ZT][e]) - 1):
            x, y = (i + 1, i) if e == 0 else (i, i + 1); HQ = NE if e == 0 else SW; f = lambda k: 255 + 7.5 * max(0, 1 - ((P[ZT][e][k] - XY(lui(ZT), 0)).dot(d)) / (luong(ZT) - lui(ZT))); A = P[ZT][e]; B = [g + (p - g) * (.93 - .14 * (f(k) - 255) / 7.5) for k, p in enumerate(A)]
            if (A[x] - A[y]).length < .05: continue
            for h0, h1, m in ((0, .30, 'bx_kinh'), (.30, .64, 'kinh_mo'), (.64, 1, 'kinh_mo')): t = lambda k, h: Vector((*(A[k].lerp(B[k], h)), ZT + (f(k) - ZT) * h)); qd(t(x, h0), t(y, h0), t(y, h1), t(x, h1), m); qd(t(y, h0), t(x, h0), t(x, h1), t(y, h1), 'nep_sang')
            i % 2 == 0 and thanh(tuple(t(x, 0)), tuple(Vector((*(A[x].lerp(B[x], 1)), ZT + (f(x) - ZT)))), .12, .22, 'nep_sang'); thanh((*B[x], f(x)), (*B[y], f(y)), .24, .24, 'nep_sang')
    for m, (V_, F_) in Ks.items(): khoi(V_, F_, m)
    thanh((*g, ZT), (*g, 261.0), .5, .5, 'nep_toi', 10); thanh((g.x - w.x * 4, g.y - w.y * 4, 261.), (g.x + w.x * 3, g.y + w.y * 3, 261.), .6, .5, 'nep_toi')
    # sân đỗ trực thăng: đĩa mỏng, đáy là mặt phẳng nghiêng, dày ở thân và gần bằng 0 ở mép ngoài
    k = LL / 58.3; sA, sB = 39 * k, 74.6 * k; rs, rt = (sB - sA) / 2, 15.6; sc_ = (sA + sB) / 2; n = 72; zt = 191.4; E = lambda f: [XY(sc_ + rs * f * math.cos(2 * PI * i / n), rt * f * math.sin(2 * PI * i / n)) for i in range(n)]; day = lambda f: [zt - .55 - 8.2 * max(0, (1 - (1 + f * math.cos(2 * PI * i / n)) / 2)) ** 1.0 for i in range(n)]
    lop = [([(*p, zt) for p in E(1)]), ([(*p, zt - .5) for p in E(1.004)])]; khoi(lop[0], [tuple(range(n))], 'san_do'); khoi(lop[1] + lop[0], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 'nep_sang')
    G = [1., .8, .6, .4, .2]; Rg = [[(*p, z_) for p, z_ in zip(E(f), day(f))] for f in G]; khoi(sum(Rg, []), [(a * n + (i + 1) % n, a * n + i, (a + 1) * n + i, (a + 1) * n + (i + 1) % n) for a in range(4) for i in range(n)], 'day_dia'); khoi(Rg[0] + lop[1], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 'day_dia')
    for f in G[:4]: q = [(*p, z_ - .04) for p, z_ in zip(E(f), day(f))]; [thanh(q[i], q[(i + 1) % n], .10, .08, 'nep_toi') for i in range(n)]
    for i in range(0, n, 6): thanh(tuple(Vector(Rg[0][i]) - Vector((0, 0, .04))), tuple(Vector(Rg[4][i]) - Vector((0, 0, .04))), .08, .08, 'nep_toi')
    A, B = E(1.0), E(1.085); [thanh((*B[i], zt + .35), (*B[(i + 1) % n], zt + .35), .10, .10, 'nep_sang') for i in range(n)]; [thanh((*A[i], zt - .1), (*B[i], zt + .35), .07, .07, 'nep_sang') for i in range(0, n, 3)]
    p = XY(sc_, 0); R_ = 6.6; [thanh((*(p + d * R_ * math.cos(2 * PI * i / 40) + w * R_ * math.sin(2 * PI * i / 40)), zt + .02), (*(p + d * R_ * math.cos(2 * PI * (i + 1) / 40) + w * R_ * math.sin(2 * PI * (i + 1) / 40)), zt + .02), .5, .03, 'trang') for i in range(40)]
    for x in (-1.7, 1.7): hop_x(p + w * x, d, .7, 5, zt, zt + .04, 'trang')
    hop_x(p, w, .7, 3.4, zt, zt + .04, 'trang'); q = XY(sB - 1.2, 3); thanh((*q, zt), (*q, zt + 8), .14, .14, 'nep_sang', 8); khoi([(q.x + w.x * x, q.y + w.y * x, zt + 8 - z_) for x, z_ in ((0, 0), (0, 2.6), (3.9, 2.9), (3.9, .3))], [(0, 1, 2, 3)], 'do_co'); return dict(sB=XY(sB, 0), tam=c, d=d, w=w)

# ================= VIETCOMBANK
def vietcombank():
    """Vietcombank Tower: bậc thang đá vàng và kính leo dần về phía sông, kết bằng bản đá mảnh vút tới 206 m."""
    k = 206 / 213.2; de = bao('vietcombank', 402859385); lt(de, 0, .4, 'da_vcb'); than(de, .4, 6.5, 1, 'k_trong', o=2.6, hb=.3, bang='da_dam', nan='da_vcb', dn=.5, rn=.6, mai=None)
    than(de, 6.5, 30, 5, 'vcb_kinh', o=1.6, hb=1.6, bang='da_vcb', nan='da_vcb', dn=.45, rn=.50, mai=None); than(de, 30, 38, 1, 'lam_xam', o=2, hb=.8, bang='da_vcb', nan='da_vcb', dn=.5, rn=.4, lc=1.2)
    B = sorted((q for q in D['thap']['vietcombank'] if q['id'] in range(1597963460, 1597963469)), key=lambda q: float(q['cao'])); z = 38.; n1, n2 = Vector((5.3, -16.6)), Vector((16., 6.9)); e = (n2 - n1).normalized(); ra = Vector((e.y, -e.x)); m0 = Vector((10., -6.3))
    for q in B:
        P = nghich([tuple(p) for p in q['bao']]); h = float(q['cao']) * k; tren = h > 147
        def chon(c, t, z_, P=P):
            a, b = Vector(P[c]), Vector(P[(c + 1) % len(P)]); g = a.lerp(b, t)
            if (g - m0).length < 2.6 and abs((b - a).normalized().dot(e)) > .8 and 54 < z_ < 170: return 'vcb_kinh'
            if z_ > 145: return 'lam_vcb'
        if h - z < 1.5: continue
        t = max(1, round((h - z) / 4.6)); than(P, z, h, t, 'vcb_kinh', o=1.55, hb=.9, bang='spandrel', nan='da_vcb', dn=.42, rn=.30, vay=.30, day=.16, m_vay='nep_sang', chon=chon); E = P; n = len(P); W = ngoai(P)
        for i, p in enumerate(P):        # góc bậc: trụ đá dày hơn, vượt mái 1,6 m
            p = Vector(p); a, b = (p - Vector(P[i - 1])), (Vector(P[(i + 1) % n]) - p)
            if a.length > 1.2 and b.length > 1.2 and a.normalized().dot(b.normalized()) < .5: hop_x(p + W[i] * .1, a, .75, .75, z, h + 1.8, 'da_vcb')
        z = h
    # bản đá chóp: bề dày 1,5 m, sâu 4,6 m, chạy từ 158 tới 206, chia tấm
    p = Vector((10.2, -4.9)); g = p - ra * .4
    for i in range(12): a = 158 + 4 * i; hop_x(g, ra, 1.5, 4.6 if i < 6 else 4.2, a, a + 3.94, 'da_vcb'); hop_x(g, ra, 1.3, 4.0, a + 3.94, a + 4, 'toi_khe')
    [hop_x(g + e * s * 1.15, ra, .22, 3.6, 158, 189, 'nep_sang') for s in (-1, 1)]; hop_x(g, ra, 1.62, 4.4, 205.7, 206, 'nep_sang')
    # sảnh cột phía công trường Mê Linh: sáu trụ đá tròn, mái kính
    a, b = Vector((-36.5, -14.5)), Vector((-5.5, -16.2)); y = (b - a).normalized(); o = Vector((y.y, -y.x))
    for i in range(6): p = a.lerp(b, .04 + .184 * i) + o * 4.2; tru(p.x, p.y, .85, 0, 12.6, 'da_vcb', 28); tru(p.x, p.y, 1.1, 0, .6, 'da_dam', 28)
    c = a.lerp(b, .5) + o * 2.9; hop_x(c, y, 7.2, 33.5, 12.6, 13.5, 'da_vcb')

# ================= LANDMARK 72
TB72 = [(3.6, 57.2), (13.4, 57.7), (20, 60.2), (25.2, 63.1), (27.9, 65.5), (26, 68.9), (27.2, 69.8), (23.1, 77.6), (25.6, 79.4), (32.1, 73.4), (33.1, 74.6), (36.3, 71.7), (41.5, 76.8), (47, 83.8), (51.7, 91.7), (49.9, 93.6), (50.8, 95.4), (41.7, 100.2), (30.4, 104.6), (18.8, 107.7), (4.1, 109.9), (-2.1, 105.2), (-3.2, 94.7), (-3.9, 84.2), (-2.9, 71.2), (-.6, 58.4)]
def landmark72():
    """Landmark 72: một phiến kính xanh khổng lồ 328,6 m, cột chóp 349 m, hai tháp căn hộ cong 212 m đứng cạnh."""
    de = bao('landmark72', 1327061631); lt(de, 0, .4, 'da_dam'); than(de, .4, 7, 1, 'k_trong', o=3, hb=.3, bang='da_dam', nan='nep_sang', dn=.2, rn=.18, mai=None); than(de, 7, 27, 4, 'k_trong', o=3.2, hb=3.4, bang='da_sang', nan='da_sang', dn=.12, rn=.5, lc=1.2)
    P = nghich(bao('landmark72', 1327061627)); c = Vector(tam(P)); e = Vector((.7986, .6018)); w = Vector((-e.y, e.x)); X = [((Vector(p) - c).dot(e), (Vector(p) - c).dot(w)) for p in P]; x0, x1 = min(p[0] for p in X), max(p[0] for p in X); khe = (Vector((-14.3, -106.2)), Vector((56., -52.8)))
    def chon(P, dai):
        def f(i, t, z):
            a, b = Vector(P[i]), Vector(P[(i + 1) % len(P)]); g = a.lerp(b, t)
            if min((a.lerp(b, .5) - k).length for k in khe) < 3.2: return 'toi_khe'
            for z0, z1 in dai:
                if z0 <= z <= z1 and abs((b - a).normalized().dot(e)) > .7 and .17 < ((g - c).dot(e) - x0) / (x1 - x0) < .82: return 'lam_nau'
        return f
    than(P, 27, 220, 46, 'l72_kinh', o=1.6, hb=.75, nan='nep_toi', dn=.05, rn=.06, vay=.55, day=.22, m_vay='nhom_dam', chon=chon(P, ((212.8, 219.4),)))
    fx, fy = ((x1 - x0) - 6) / (x1 - x0), .945; P2 = [tuple(c + e * ((x0 + x1) / 2 + (x - (x0 + x1) / 2) * fx) + w * y * fy) for x, y in X]
    than(P2, 220, 320, 30, 'l72_tren', o=1.6, hb=.65, nan='nep_toi', dn=.05, rn=.06, vay=.50, day=.20, m_vay='nhom_dam', chon=chon(P2, ((263.6, 268.6),)))
    Y = [(p, (Vector(p) - c).dot(e), (Vector(p) - c).dot(w)) for p in P2]; than(P2, 320, 327.5, 2, 'l72_tren', o=1.6, hb=.65, nan='nep_toi', dn=.05, rn=.06, vay=.5, day=.2, m_vay='nhom_dam', chon=chon(P2, ()), mai=None); khoi([(*p, 321.) for p in P2], [tuple(range(len(P2)))], 'mai_san')
    g = c + e * (x0 + 14) + w * 8; hop_x(g, e, 12, 18, 321, 329.6, 'l72_tren'); hop_x(c + e * 4, e, 14, 22, 321, 325.5, 'be_tong_son'); hop_x(c + e * 24 - w * 4, e, 8, 12, 321, 326.5, 'lam_kim_loai'); q = c + e * 6; thanh((*q, 325.5), (*q, 331), .9, .9, 'thep_trang'); thanh((*(q - w * 7), 332), (*(q + w * 9), 331), .8, .8, 'thep_trang')
    m = khe[0] + (c - khe[0]).normalized() * -1.4 + (c - khe[0]).normalized() * 3.0; [thanh((*m, a), (*m, b), r, r, 'trang', 14) for a, b, r in ((312, 331, 1.1), (331, 340, .75), (340, 346, .42), (346, 349, .2))]; [hop_x(m, w, 1.2, 9, z - .4, z + .4, 'trang') for z in (316, 321, 326)]; q = m + w * 3; [thanh((*(q + e * a), 321), (*(q + e * a), 337), .16, .16, 'thep_trang') for a in (0, .9)]; [thanh((*q, z), (*(q + e * .9), z), .1, .1, 'thep_trang') for z in range(322, 337)]
    # hai tháp căn hộ: băng trắng xen băng kính, hai dải bê tông be, vương miện lưới kim loại
    for B, tt in ((nghich(bao('landmark72', 1327061626)), 0), (nghich(TB72), 1)):
        g = Vector(tam(B)); goc = lambda p: math.atan2(p[1] - g.y, p[0] - g.x); T = (2.55, -2.3) if tt == 0 else (.35, 2.4)
        def ch(i, t, z, B=B, T=T, goc=goc): p = Vector(B[i]).lerp(Vector(B[(i + 1) % len(B)]), t); return 'be_ch' if min(abs((goc(p) - a + PI) % (2 * PI) - PI) for a in T) < .075 else None
        E = than(B, 27, 212, 50, 'l72_ch', o=1.8, hb=1.85, bang='trang_son', nan=None, vay=.25, day=.2, m_vay='trang_son', chon=ch); n = len(E); W = ngoai(E); E = [Vector(p) for p in E]
        for i in range(n):
            a, b = E[i], E[(i + 1) % n]; i % 2 == 0 and thanh((*a, 212), (*a, 219.5), .22, .3, 'thep_trang'); [thanh((*a, z), (*b, z), .18, .18, 'thep_trang') for z in (214, 215.8, 217.6, 219.4)]
        lt([tuple(g + (p - g) * .55) for p in E], 212, 217, 'be_tong_son')

# ================= LOTTE CENTER HÀ NỘI
def lotte():
    """Lotte Center Hà Nội: hai phiến kính cùng cao 272 m, khe chữ V lệch như hai tà áo dài."""
    de = next(q['bao'] for q in D['thap']['lotte'] if q['id'] == 1195985607); de = nghich([tuple(p) for p in de]); d2 = nghich([tuple(p) for p in next(q['bao'] for q in D['thap']['lotte'] if q['id'] == 1195985608)])
    tay = lambda P: (lambda i, t, z: 'lt_hop' if Vector(P[i]).lerp(Vector(P[(i + 1) % len(P)]), t).x < -52 and Vector(P[i]).lerp(Vector(P[(i + 1) % len(P)]), t).y < 14 else None)
    for P in (de, d2): than(P, 0, 6, 1, 'k_trong', o=3, hb=.3, bang='da_dam', nan='nep_sang', dn=.2, rn=.2, mai=None); than(P, 6, 36, 6, 'k_trong', o=2.4, hb=2.6, bang='trang_son', nan='trang_son', dn=.12, rn=.35, chon=tay(P), lc=1.4)
    P0, P1, P6, P7 = (-39.2, -33.2), (-51.7, 2.4), (32.4, 30.6), (42.6, -3.8); ng = lambda a, b, t: tuple(a[k] + (b[k] - a[k]) * t for k in (0, 1)); f0, f1 = (36 - 36) / 231, (272 - 36) / 231
    khe = dict(nT=((-10., -17.6), (-2.5, -13.6)), nD=((14.3, -9.6), (1.2, -12.3)), bD=((-.5, 14.), (-6.8, 10.8)), bT=((-24.4, 7.2), (-10.6, 9.6))); C0 = {k: ng(*v, f0) for k, v in khe.items()}; C1 = {k: ng(*v, f1) for k, v in khe.items()}
    def hoi(a, b):      # đầu hồi có khe đứng giữa: rộng 8,6 m, lùi 1,3 m, hai nẹp kem 1,5 m
        a, b = Vector(a), Vector(b); e = (b - a).normalized(); L = (b - a).length; w = Vector((e.y, -e.x)); m = L * .505; q = lambda s, r=0: tuple(a + e * s - w * r); return [q(0), q(m - 5.8), q(m - 4.3), q(m - 4.3, 1.3), q(m + 4.3, 1.3), q(m + 4.3), q(m + 5.8), q(L)]
    # phiến tây (P1 -> P0 đi ngược kim đồng hồ), phiến đông (P7 -> P6)
    for ten, hh, A, B in (('T', hoi(P1, P0), ('nT', 'bT'), 0), ('D', hoi(P7, P6), ('bD', 'nD'), 1)):
        d_, t_ = [hh + [C[A[0]], C[A[1]]] for C in (C0, C1)]
        def chon(i, t, z, B=B):
            if i in (1, 5): return 'nep_kem'
            if i in (2, 4): return 'nep_kem'
            if i == 3: return 'lam_nau' if (z < 140 and .12 < t < .88) or 256 < z < 262 else None
            if i in (0, 6) and z > 266: return 'lam_nau'
        for za, zb, n, k_ in ((36, 141, 25, 'lt_kinh'), (141, 272, 36, 'lt_tren')): g = lambda z: [ng(a, b, (z - 36) / 236) for a, b in zip(d_, t_)]; than(g(za), za, zb, n, k_, P1=g(zb), o=1.5, hb=.7, nan='nep_toi', dn=.06, rn=.06, vay=.16, day=.14, m_vay='nep_toi', chon=chon, mai='mai_san' if zb > 200 else None, lc=2.4 if zb > 200 else 0)
    # trong khe: mặt kính lùi, cột ô lam nâu ở giữa, vài hàng kính sáng cắt ngang
    for a, b in (('nT', 'nD'), ('bD', 'bT')):
        def G(z, lu): t = (z - 36) / 236; p, q = Vector(ng(C0[a], C1[a], t)), Vector(ng(C0[b], C1[b], t)); e = (q - p).normalized(); w = Vector((e.y, -e.x)); r = lu * (1 - t) + .35; return p - w * r, q - w * r
        for i in range(61):
            za, zb = 36 + i * 236 / 61, 36 + (i + 1) * 236 / 61; (p, q), (p1, q1) = G(za, 2.6), G(zb, 2.6); n = max(1, round((q - p).length / 1.6)); sang = i % 9 == 4
            for j in range(n):
                f, h = j / n, (j + 1) / n; giua_ = .34 < (f + h) / 2 < .66 and not sang; m = 'lam_nau' if giua_ else 'k_trong' if sang else 'lt_kinh'; khoi([(*p.lerp(q, f), za + .5), (*p.lerp(q, h), za + .5), (*p1.lerp(q1, h), zb), (*p1.lerp(q1, f), zb)], [(0, 1, 2, 3)], m); khoi([(*p.lerp(q, f), za), (*p.lerp(q, h), za), (*p.lerp(q, h), za + .5), (*p.lerp(q, f), za + .5)], [(0, 1, 2, 3)], 'spandrel')
    for k in khe: p, q = C0[k], C1[k]; thanh((*p, 36), (*q, 273), .75, .75, 'nep_kem'); thanh((p[0], p[1], 36), (q[0], q[1], 273), .16, .95, 'led_ao')
    for a, b in ((P1, P0), (P7, P6)):
        h = hoi(a, b); [thanh((*h[i], 36), (*h[i], 273), .16, .6, 'led_ao') for i in (1, 6)]
    q = Vector((-28, -8)); hop_x(q, (1, .3), 12, 20, 272, 276.5, 'be_tong_son'); hop_x((18, 9), (1, .3), 12, 18, 272, 276, 'lam_kim_loai'); thanh((*q, 276.5), (*q, 281), .8, .8, 'thep_trang'); thanh((q.x - 9, q.y - 3, 282), (q.x + 6, q.y + 2, 281), .7, .7, 'thep_trang')
THAP = dict(landmark81=landmark81, bitexco=bitexco, vietcombank=vietcombank, landmark72=landmark72, lotte=lotte)
def den_led(sang=0.):
    """Vật liệu đèn trang trí. sang=0 ban ngày: dải nhôm mờ; 1: chạng vạng."""
    for t, c, k in (('led_tre', (1, .56, .20), 5.), ('led_chop', (.9, .95, 1), 14.), ('led_ao', (.85, .93, 1), 5.)):
        M[t] = vl(t, (.55, .55, .54), .35, .4); b = M[t].node_tree.nodes['Principled BSDF'].inputs; b['Emission Color'].default_value = (*c, 1); b['Emission Strength'].default_value = k * sang; M[t]['be_mat'] = 'khong'
    M['san_do'] = vl('san_do', (.20, .26, .24), .8); M['day_dia'] = vl('day_dia', (.50, .52, .53), .36, .55); M['do_co'] = vl('do_co', (.55, .015, .015), .6)
