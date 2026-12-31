# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Công trình biểu tượng, phần 3: Nhà Quốc hội, Nhà hát Lớn Hà Nội, ga Đà Lạt, Chùa Cầu, tháp Bà Po Nagar, Ngọ Môn.
Kích thước đã công bố và phần ước theo ảnh ghi trong bảng SL của bieu_tuong.py."""
from bieu_tuong_2 import *

def vat_lieu_3():
    M.update(chu_vang=vl('chu_vang', (.45, .27, .06), .35, .6), da_vang_kim=vl('da_vang_kim', (.72, .46, .11), .3, .8), qh_da=nhieu('qh_da', (.60, .59, .56), (.70, .69, .66), .5, .6), kinh_luc=vl('kinh_luc', (.030, .115, .090), .10, .25), kinh_sau=vl('kinh_sau', (.018, .024, .028), .06, .1),
        vang_hn=nhieu('vang_hn', (.62, .40, .115), (.69, .455, .150), .5, .85), trang_hn=nhieu('trang_hn', (.64, .62, .56), (.73, .71, .65), .7, .8), da_den=gach_lat('da_den', (.050, .054, .062), (.090, .095, .105), (.025, .027, .03), .30, .16, .45, .5), bac_da=nhieu('bac_da', (.27, .275, .27), (.37, .37, .36), 2, .8),
        ngoi_dl=nhieu('ngoi_dl', (.27, .080, .040), (.42, .150, .080), 1.8, .85), vang_dl=nhieu('vang_dl', (.62, .37, .07), (.69, .43, .10), .6, .85), do_dl=nhieu('do_dl', (.19, .035, .025), (.25, .055, .038), .8, .8),
        ngoi_hc=nhieu('ngoi_hc', (.34, .175, .125), (.56, .37, .29), 2.6, .9), do_hc=nhieu('do_hc', (.33, .045, .032), (.42, .075, .055), .9, .9), su_lam=vl('su_lam', (.040, .135, .42), .2), da_hc=gach_lat('da_hc', (.27, .265, .245), (.40, .39, .36), (.17, .165, .15), .62, .30, .9, .5),
        gach_cham=gach_lat('gach_cham', (.33, .135, .058), (.50, .235, .110), (.24, .105, .055), .30, .065, .95, .5), gach_cham_cu=gach_lat('gach_cham_cu', (.19, .105, .060), (.36, .195, .110), (.13, .075, .045), .30, .065, .95, .5), sa_thach=nhieu('sa_thach', (.115, .110, .100), (.21, .20, .18), 3, .85),
        gach_vo=gach_lat('gach_vo', (.050, .042, .036), (.135, .100, .078), (.11, .10, .085), .34, .10, .92, .5), da_thanh=gach_lat('da_thanh', (.150, .160, .165), (.26, .27, .27), (.09, .095, .095), .95, .42, .7, .5), hoang_ly=nhieu('hoang_ly', (.50, .215, .030), (.66, .33, .055), 2.4, .28), thanh_ly=nhieu('thanh_ly', (.020, .075, .045), (.055, .150, .090), 2.4, .28),
        nep_hue=nhieu('nep_hue', (.40, .36, .27), (.58, .53, .42), 2, .8), hoa_hue=nhieu('hoa_hue', (.36, .16, .05), (.50, .27, .09), 5, .5), kinh_ho=vl('kinh_ho', (.05, .06, .065), .08))
    hang_ngoi('ngoi_dl', .17); hang_ngoi('ngoi_hc', .16); hang_ngoi('hoang_ly', .17, .7); hang_ngoi('thanh_ly', .17, .7)
    for k in ('vang_hn', 'trang_hn', 'vang_dl', 'do_dl', 'do_hc', 'nep_hue'): M[k]['be_mat'] = 'vua'
    for k in ('qh_da', 'bac_da', 'sa_thach', 'da_thanh', 'da_hc'): M[k]['be_mat'] = 'da'
    for k in ('gach_cham', 'gach_cham_cu', 'gach_vo'): M[k]['be_mat'] = 'gach_xay'

def loft(P, Q, z0, z1, m, lat=False):
    """Mặt nối hai vòng cùng số điểm (mái đua, mái chóp cụt, thân loe)."""
    n = len(P); khoi([(*p, z0) for p in P] + [(*q, z1) for q in Q], [(i, (i + 1) % n, n + (i + 1) % n, n + i)[::-1 if lat else 1] for i in range(n)], m)
def vien_thuoc(x0, x1, y0, y1, r, n=8):
    """Chữ nhật bo góc bán kính r, ngược chiều kim đồng hồ."""
    r = min(r, (x1 - x0) / 2, (y1 - y0) / 2); return [(x + r * C_(math.radians(a + 90 * i / n)), y + r * S_(math.radians(a + 90 * i / n))) for x, y, a in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)) for i in range(n + 1)]
def co_vao(P, d):
    """Thu đều vòng lồi P vào trong d mét."""
    n = len(P); O = []
    for i in range(n):
        a, b_, c_ = (Vector(P[j % n]) for j in (i - 1, i, i + 1)); u, w = (b_ - a), (c_ - b_); u = u.normalized() if u.length > 1e-6 else w.normalized(); w = w.normalized() if w.length > 1e-6 else u; q = Vector((-u.y - w.y, u.x + w.x)); q.normalize(); O.append(tuple(b_ + q * d / max(.5, q.dot(Vector((-u.y, u.x))))))
    return O

# ---------------- Nhà Quốc hội
def quoc_hoi():
    """Nhà Quốc hội (2014): khối vuông 102 m, lam đá đứng, tám khối hộp nhô quanh phòng họp tròn bọc kính xanh."""
    D, K = 'qh_da', 'kinh_sau'; a, cy = 51.0, 52.0; z1, z2, z3 = 6.8, 18.0, 29.2
    def lam(x0, x1, z, h, p=1.42, w=.50, d=.95, y=0): n = max(1, round((x1 - x0) / p)); e = (x1 - x0) / n; [hop(x0 + e * (i + .5) - w / 2, x0 + e * (i + .5) + w / 2, y, y + d, z, h, D) for i in range(n)]
    def mat(i, L):
        lo_ = 9.5 if i == 0 else 0
        for x0, x1 in ((-L, -lo_), (lo_, L)) if lo_ else ((-L, L),): lam(x0, x1, .3, z1 - .5, 2.13, .72, 1.1); hop(x0, x1, 1.6, 1.8, .3, z1, K); lam(x0, x1, z1 + .9, z2, 1.42); hop(x0, x1, 1.0, 1.2, z1, z2, K); hop(x0, x1, -.12, 1.4, z1 - .5, z1 + .9, D); hop(x0, x1, 0, 1.2, 11.9, 12.7, D)
        hop(-L, L, -.12, 2.0, z2, z2 + 1.1, D); hop(-L, L, -.2, 5.5, 0, .3, 'da_hoa')
        for s in (-1, 1):
            for x0, x1 in ((8.2, 22.8), (30.4, 45.0)):
                p, q = sorted((s * x0, s * x1)); hop(p + .5, q - .5, .75, 15.5, z2 + 1.1, z3 - .4, 'kem_bt' if 0 else D); lam(p, q, z2 + .9, z3 - .9, 1.04, .46, .9); hop(p, q, -.05, 15.8, z3 - .9, z3, D)
                for e in (p, q): [hop(e - .3, e + .3, 1.5 + 1.3 * j, 2.1 + 1.3 * j, z2 + 1, z3 - .5, D) for j in range(7)]
            p, q = sorted((s * 22.8, s * 30.4)); hop(p, q, 6.0, 6.2, z2, z3 - 3.2, K); [hop(x - .05, x + .05, 5.9, 6.0, z2, z3 - 3.2, 'khung_kinh') for x in [p + (q - p) * j / 5 for j in range(6)]]; [hop(p, q, 5.88, 6.0, z - .05, z + .05, 'khung_kinh') for z in (21.5, 24, z3 - 3.2)]; hop(p, q, 5.6, 14, z3 - 3.2, z3 - 2.7, D)
        if i == 0:                               # sảnh chính kính hai bên cột cao
            hop(-9.5, 9.5, 5, 5.2, .3, z3 - 3, K); [hop(x - .06, x + .06, 4.85, 5, .3, z3 - 3, 'khung_kinh') for x in [-9.5 + 19 * j / 12 for j in range(13)]]; [hop(-9.5, 9.5, 4.85, 5, z - .07, z + .07, 'khung_kinh') for z in (6, 9.4, 12.8, 16.2, 19.6, 23)]; [hop(x - .5, x + .5, .2, 1.5, 0, z2, D) for x in (-9.0, -5.4, 5.4, 9.0)]
            hop(-9.8, 9.8, -9.5, 5, 6.4, 7.0, 'khung_kinh'); [hop(x - .35, x + .35, -8.3, -7.6, 0, 6.4, D) for x in (-8, 8)]; hop(-9.5, 9.5, 0, 1.4, z2 - 3.4, z2, D); vanh_dung(0, z2 - 1.7, 0.01, 1.35, -.16, 0, 'chu_do', n=32); vanh_dung(0, z2 - 1.7, 1.15, 1.42, -.22, 0, 'da_vang_kim', n=32); chu('★', 0, -.22, z2 - 1.7, .9, 'da_vang_kim', .03) if 0 else [ban([(0 + .55 * (1 if j % 2 == 0 else .4) * S_(PI * j / 5), z2 - 1.6 + .55 * (1 if j % 2 == 0 else .4) * C_(PI * j / 5)) for j in (k, k - 1)] + [(0, z2 - 1.6)], -.22, -.1, 'da_vang_kim') for k in range(10)]
    M['da_vang_kim'] = vl('da_vang_kim', (.72, .46, .11), .3, .8); bon(0, cy, a, a, mat); lt(cn(-a + 1.5, a - 1.5, cy - a + 1.5, cy + a - 1.5), z2 - .4, z2 + .2, D); lt(cn(-a + 12, a - 12, cy - a + 12, cy + a - 12), z2, z3 - 2.6, D)
    n = 72; R = lambda z: 21.5 + 7.5 * max(0, (z - 24) / 14.6) ** 1.25                 # phòng họp Diên Hồng loe dần lên
    Z = [26 + 12.6 * j / 7 for j in range(8)]; [loft(tron((0, cy), R(z0), n), tron((0, cy), R(z4), n), z0, z4, 'kinh_luc') for z0, z4 in zip(Z, Z[1:])]; [vanh((0, cy), R(z) - .1, R(z) + .10, z - .05, z + .05, 'thanh_xanh', n=n) for z in [26 + .6 * j for j in range(22)]]; M['thanh_xanh'] = vl('thanh_xanh', (.055, .19, .15), .35, .4)
    vanh((0, cy), R(38.6) - 1.2, R(38.6) + .25, 38.5, 39.0, 'thanh_xanh', n=n); lt(tron((0, cy), R(38.6) - 1, n), 37.6, 37.9, 'thep_t'); tien(0, cy - 18, [(.14, 38), (.06, 50)], 'thep_t', 10); sao_co(0, cy - 18, 49.8, 5.4)

# ---------------- Nhà hát Lớn Hà Nội
def nha_hat_ha_noi():
    """Nhà hát Lớn Hà Nội (1901-1911): sáu cột Ionic lớn, tường vàng phào trắng, vòm góc lợp đá đen."""
    V, T, S = 'vang_hn', 'trang_hn', 'da_den'; b0 = 2.6; hw = 15.0; e_ = 9.9
    z1, z2, z3 = 7.3, 14.1, 17.2
    [hop(-11.6 - .36 * (18 - i), 11.6 + .36 * (18 - i), -.34 * (18 - i), 3, b0 * i / 18, b0 * (i + 1) / 18, 'bac_da') for i in range(18)]; hop(-19.5, 19.5, 0, 78, 0, b0, V); hop(-19.7, 19.7, -.12, 78, b0 - .25, b0, T)
    X = [-7.5 + 3.0 * i for i in range(6)]         # hiên năm gian
    with khung(0, 3.4): mat_dung((-9.6, 9.6, b0, z2), [dict(x=x, z=b0, w=1.85, h=3.9, vom=.45, kieu='kinh', nx=2, nz=4, day=.4, vien=V, b=.18, chan=False) for x in (-6, -3, 0, 3, 6)] + [dict(x=x, z=z1 + .2, w=1.7, h=4.5, vom=1, kieu='kinh', nx=2, nz=5, day=.4, vien=T, b=.18, chan=False) for x in (-6, -3, 0, 3, 6)], V)
    with khung(0, 1.0): mat_dung((-9.1, 9.1, b0, z1), [dict(x=x, z=b0, w=2.05, h=4.0, vom=.42, kieu='ho', day=.75, vien=V, b=.16, p=.05, chan=False) for x in (-6, -3, 0, 3, 6)], V, .75)
    hop(-9.6, 9.6, 1.0, 3.5, z1 - .1, z1 + .2, T); hop(-9.6, 9.6, .8, 3.6, z2, z2 + .3, T)
    for x in X: hop(x - .72, x + .72, -.35, 1.1, b0, 5.7, V); hop(x - .8, x + .8, -.45, 1.1, 5.7, 6.0, T); cot(x, .32, 6.0, z2, .53, T, 'ionic', True)
    [lan_can((X[i] + .8, .95), (X[i + 1] - .8, .95), z1 + .15, .95, T, False, .24) for i in range(5)]; [(hop(x - .85, x + .85, .25, 1.1, z1 - .35, z1 + .1, T), cuon(x - .6, z1 - .5, .2, T, 1, y=.7), cuon(x + .6, z1 - .5, .2, T, -1, y=.7)) for x in (-6, -3, 0, 3, 6)]
    def mat_ben(x0, x1, dy=0):                    # mảng góc
        x = (x0 + x1) / 2; w = x1 - x0; mat_dung((x0, x1, b0, z2), [dict(x=x, z=z1 + 1.0, w=1.5, h=3.5, vom=0, day=.3, vien=T, b=.28, p=.12)], V); [hop(x0, x1, -.10, 0, b0 + .12 + .62 * i, b0 + .62 * (i + 1), V) for i in range(5)]; [(hop(q - .55, q + .55, -.2, .05, b0, 5.7, V), hop(q - .62, q + .62, -.28, .05, 5.7, 6.0, T), tru_ap(q, 6.0, z2, .95, .22, T, .7)) for q in (x0 + .7, x1 - .7)]; phu_dieu(x, b0 + 2.4, 1.6, 2.2, T, -.12); hop(x - 1.35, x + 1.35, -.5, .1, z1 + .5, z1 + .75, T); lan_can((x - 1.25, -.4), (x + 1.25, -.4), z1 + .75, .8, T, False, .22); hop(x - 1.2, x + 1.2, -.35, 0, z1 + 4.9, z1 + 5.12, T); [hop(x + s * 1.05 - .12, x + s * 1.05 + .12, -.25, 0, z1 + 4.55, z1 + 4.9, T) for s in (-1, 1)]
    mat_ben(-hw, -9.6); mat_ben(9.6, hw)
    P = [(-hw - .2, -.25), (hw + .2, -.25), (hw + .2, 15), (-hw - .2, 15)]; phao(P, co_phao(z2 + .2, .6, .35), T); lt(co_vao(P, .1), z2 + .1, z3, T); hop(-7.8, 7.8, -.2, .1, z2 + .95, z3 - 1.05, V); chu('NHÀ HÁT LỚN HÀ NỘI', 0, -.22, z2 + 1.42, .62, 'chu_vang', .03); [hop(s * 12.3 - 1.5, s * 12.3 + 1.5, -.3, .1, z2 + .95, z3 - 1.05, 'hoa_hue') for s in (-1, 1)]; day_con(-hw, hw, z3 - .75, .3, .2, .55, T, .55, -.25); phao(P, co_phao(z3 - .45, .75, .95), T)
    zt = z3 + .35; [(lan_can((-9.4, -.1), (9.4, -.1), zt, 1.05, T, True, .26, 3.0)), [tien(x, -.1, [(.20, zt + 1.2), (.34, zt + 1.5), (.30, zt + 1.8), (.08, zt + 2.15)], T, 10) for x in X]]
    def vom_goc(x, y, r, z, h):                    # vòm bốn múi lợp đá đen, sống trắng, cửa tròn
        hop(x - r - .1, x + r + .1, y - r - .1, y + r + .1, z, z + 1.0, T); N = 9; f = lambda t: (r * (1 - t ** 2.0) ** .62 + .42 * t, z + 1.0 + h * t)
        for g in range(4):
            with khung(x, y, 90 * g):
                R_ = [f(i / N) for i in range(N + 1)]; khoi([(s * p, -p, q) for p, q in R_ for s in (-1, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(N)], S); ong([(p, -p, q) for p, q in R_], .15, .12, T, 7); vanh_dung(0, z + 1.0 + h * .40, .34, .62, -f(.30)[0] - .25, -f(.5)[0] + .1, T, n=20); vanh_dung(0, z + 1.0 + h * .40, .01, .34, -f(.30)[0] - .05, -f(.5)[0] + .1, 'toi_', n=20); lan_can((-r, -r - .35), (r, -r - .35), z, .95, T, True, .24, 2.2)
        q = z + 1.0 + h; tien(x, y, [(.55, q - .1), (.62, q + .1), (.38, q + .35), (.52, q + .7), (.30, q + 1.1), (.12, q + 1.5), (.03, q + 3.6)], T, 14)
    [vom_goc(s * 12.2, 3.0, 2.35, zt, 4.9) for s in (-1, 1)]
    def ben(s):                                    # hai mặt hông
        with khung(s * hw, 7.5 if 0 else 0, 90 * s):
            pass
    for s in (-1, 1):
        with khung(s * (hw + .02), 7.4, 90 * s): mat_dung((-7.6, 7.6, b0, z2), [dict(x=x, z=q, w=1.5, h=h_, vom=v, day=.3, vien=T, b=.22, p=.1) for x in (-4.6, 0, 4.6) for q, h_, v in ((b0 + 1.1, 3.0, .4), (z1 + .9, 3.9, 0))], V); [tru_ap(x, b0, z2, .9, .2, T, .7) for x in (-7.0, -2.3, 2.3, 7.0)]; hop(-7.6, 7.6, -.1, .02, z1 - .1, z1 + .25, T)
        with khung(s * 18.2, 45, 90 * s): mat_dung((-30, 30, b0, z2), [dict(x=-27 + 4.5 * i, z=q, w=1.5, h=h_, vom=v, day=.3, vien=T, b=.22, p=.1) for i in range(13) for q, h_, v in ((b0 + 1.1, 3.0, .4), (z1 + .9, 3.9, 1))], V); [tru_ap(-29.2 + 4.5 * i, b0, z2, .8, .18, T, .7) for i in range(14)]; hop(-30, 30, -.1, .02, z1 - .1, z1 + .25, T)
    hop(-18.2, -hw, 14.9, 15.1, b0, z2, V); hop(hw, 18.2, 14.9, 15.1, b0, z2, V); Q = [(-18.3, 15), (18.3, 15), (18.3, 75), (-18.3, 75)]; phao(Q, co_phao(z2 + .2, .5, .3), T); lt(Q, z2 + .1, z3, T); phao(Q, co_phao(z3 - .45, .75, .9), T)
    [lan_can((s * 18.2, 16), (s * 18.2, 74), zt, 1.0, T, True, .4, 3.4) for s in (-1, 1)]; mai_hoi(-10.5, 10.5, 4.5, 15, zt, 3.0, S, .1, 5); lt(cn(-17, 17, 15, 74), z3, zt + .1, 'ngoi_man')
    lt(cn(-13, 13, 27, 70), zt, zt + 3.8, T); phao(cn(-13, 13, 27, 70), co_phao(zt + 3.5, .6, .6), T); n = 15          # mái phòng khán giả và sân khấu
    A = [(-13, 27 + 0)] ; O = [(13 * C_(math.radians(180 + 180 * i / 24)), 34 + 9 * S_(math.radians(180 + 180 * i / 24))) for i in range(25)]; W = O + [(13, 69), (-13, 69)]; k = [(.12 * x, 46 + (y - 46) * .30) for x, y in W]; loft(W, k, zt + 4.1, zt + 11.2, S); lt(k, zt + 11.1, zt + 11.35, T); [ong([(*W[i], zt + 4.2), (*k[i], zt + 11.3)], .10, .08, 'thep_t', 5) for i in range(0, 25, 3)]
    [vom_goc(s * 16.0, 20.0, 2.0, zt, 4.2) for s in (-1, 1)]; [vom_goc(s * 16.0, 71.0, 2.0, zt, 4.2) for s in (-1, 1)]; tien(0, 1.6, [(.10, zt), (.05, zt + 9)], 'thep_t', 8); sao_co(0, 1.6, zt + 8.9, 3.4)
    for s in (-1, 1): hop(min(s * 18.6, s * 23.4), max(s * 18.6, s * 23.4), 18, 27, 6.6, 6.9, 'gang'); mai_hoi(min(s * 18.6, s * 23.4), max(s * 18.6, s * 23.4), 18, 27, 6.9, 1.0, 'gang', .1); [tru(s * 23, y, .09, 0, 6.6, 'gang', 10) for y in (18.5, 22.5, 26.5)]

# ---------------- Ga Đà Lạt
def ga_da_lat():
    """Ga Đà Lạt (1932-1938): ba mái chóp nhọn như núi Langbiang, mái ngói bo góc nhiều lớp, tường vàng."""
    V, T, N, D = 'vang_dl', 'trang_hn', 'ngoi_dl', 'do_dl'; hw, sd = 26.0, 14.0; cy = 7.0
    P0 = vien_thuoc(-hw, hw, 0, sd, 4.2)
    lt(co_vao(P0, 2.4), 0, 4.0, V); lt(co_vao(P0, 2.3), 0, 1.0, D); Q = co_vao(P0, 2.38)
    for x in [-22 + 3.4 * i for i in range(14)]: abs(x) > 9.4 and (hop(x - 1.1, x + 1.1, 2.24, 2.5, 1.0, 3.2, 'kinh_ho'), [hop(x + d - .05, x + d + .05, 2.18, 2.3, 1.0, 3.2, T) for d in (-1.1, -.37, .37, 1.1)], [hop(x - 1.1, x + 1.1, 2.18, 2.3, z - .05, z + .05, T) for z in (1.0, 2.1, 3.2)])
    def vanh_mai(P, z, d, h):                     # một lớp mái đua ngói có diềm trắng
        lt(P, z - .10, z + .34, T); phao(P, [(0, z - .28), (.10, z - .28), (.10, z + .02), (0, z + .02)], N); loft(co_vao(P, -.05), co_vao(P, d), z + .34, z + .34 + h, N)
    vanh_mai(P0, 3.75, 2.9, 1.15); P1 = co_vao(P0, 2.2); lt(co_vao(P1, .9), 4.8, 6.6, T); G = co_vao(P1, .86)
    for a, b_ in zip(G, G[1:] + G[:1]):           # băng cửa sổ thấp trên cao
        L = math.hypot(b_[0] - a[0], b_[1] - a[1])
        if L > .3:
            with khung((a[0] + b_[0]) / 2, (a[1] + b_[1]) / 2, math.degrees(math.atan2(b_[1] - a[1], b_[0] - a[0]))): hop(-L / 2 + .02, L / 2 - .02, -.05, .02, 5.35, 6.15, 'kinh_ho'); k = max(1, round(L / .85)); [hop(-L / 2 + L * i / k - .06, -L / 2 + L * i / k + .06, -.09, .02, 5.35, 6.15, T) for i in range(k + 1)]; hop(-L / 2, L / 2, -.09, .02, 5.72, 5.78, T)
    vanh_mai(P1, 6.45, 1.0, .55); P2 = co_vao(P1, .95); vanh_mai(P2, 7.15, .2, .12); xr = hw - 10.5; E = [(max(-xr, min(xr, x)), cy + (y - cy) * .02) for x, y in P2]; loft(co_vao(P2, -.02), E, 7.55, 12.2, N); ong([(-xr, cy, 12.25), (xr, cy, 12.25)], .14, .14, T, 7)
    for i in (-1, 0, 1):                          # ba đầu hồi nhọn
        x = i * 5.3; q = 3.05; y0 = 1.1 if i else .6; zt = 13.6; zc = 6.9; yb = cy
        W = [(x - 2.35, 4.4), (x + 2.35, 4.4), (x + 2.35, zc + .8), (x + .05, zt - .8), (x - .05, zt - .8), (x - 2.35, zc + .8)]; [None]
        with khung(0, y0): tam(W, [], .0, V)
        for s in (-1, 1): hop(min(x + s * 2.35, x + s * 2.2), max(x + s * 2.35, x + s * 2.2), y0, yb, 4.4, zc + 1.2, V)
        gx, gz = 3, 5; w, h, z0 = 2.75, 4.3, 5.1                      # cửa kính ô trắng cao
        hop(x - w / 2, x + w / 2, y0 - .03, y0 + .01, z0, z0 + h, 'kinh_ho'); [hop(x - w / 2 + w * j / gx - .11, x - w / 2 + w * j / gx + .11, y0 - .16, y0, z0, z0 + h, T) for j in range(gx + 1)]; [hop(x - w / 2 - .11, x + w / 2 + .11, y0 - .13, y0, z0 + h * j / gz - .07, z0 + h * j / gz + .07, T) for j in range(gz + 1)]
        for s in (-1, 1):                         # hai mái dốc, diềm trắng loe chân
            a, b_, c_ = (x + s * 2.95, zc - .55), (x + s * 2.35, zc + 1.0), (x, zt); y9 = cy + 2
            for (p, z), (u, v) in ((a, b_), (b_, c_)): A = [(p, y0 - .55, z), (p, y9, z), (u, y9, v), (u, y0 - .55, v)]; khoi(A + [(e, f, g + .16) for e, f, g in A], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 3, 7, 4), (1, 5, 6, 2), (0, 4, 5, 1), (3, 2, 6, 7)], N); thanh((p, y0 - .58, z + .06), (u, y0 - .58, v + .06), .14, .34, T)
        ong([(x, y0 - .6, zt + .16), (x, cy + 2, zt + .16)], .12, .12, N, 7)
    dong_ho(0, .5, 11.15, .72, T); vanh_dung(0, 11.15, .72, .90, .42, .62, D, n=30); chu('DALAT', 0, .42, 9.72, .62, 'chu_do', .05); [tien(s * 2.7, .4, [(.05, 9), (.04, 13.2)], 'thep_t', 6) for s in (-1, 1)]; [sao_co(s * 2.7, .4, 13.1, 1.5) for s in (-1, 1)]
    for s in (-1, 1):                             # hai mái đón khách tròn đầu
        C = vien_thuoc(s * 5.4 - 3.4, s * 5.4 + 3.4, -8.2, 3, 3.35, 12); lt(C, 3.6, 4.05, T); loft(co_vao(C, -.04), co_vao(C, .85), 4.05, 4.55, N); lt(co_vao(C, .85), 4.0, 4.62, T); lt(co_vao(C, 1.15), 4.5, 4.66, 'san_dl'); [tru(s * 5.4 + p, -4.9, .24, 0, 3.6, D, 14) for p in (-2.0, 2.0)]; tru(s * 5.4, -6.9, .24, 0, 3.6, D, 14); lt(vien_thuoc(s * 5.4 - 2.6, s * 5.4 + 2.6, -7.6, 1, 2.6, 10), 0, .18, D)
    M['san_dl'] = nhieu('san_dl', (.15, .15, .145), (.24, .24, .23), 1.2, .9); lt(cn(-9.2, 9.2, 1.4, 3), .1, 3.7, 'kinh_ho'); [hop(x - .16, x + .16, 1.2, 1.6, 0, 3.75, D) for x in [-9.2 + 2.3 * i for i in range(9)]]
    for s in (-1, 1):                             # hai cánh thấp
        p, q = sorted((s * (hw - 1), s * (hw + 9))); mat_dung_ = [dict(x=p + 1.6 + 2.6 * i, z=1.1, w=1.5, h=1.9, vom=0, kieu='kinh', nx=3, nz=2, day=.2) for i in range(4)]
        with khung(0, 4.2): mat_dung((p, q, 0, 3.5), mat_dung_, V)
        hop(p, q, 4.4, 11.6, 0, 3.5, V); hop(p, q, 4.1, 4.25, 0, 1.0, D); lt(cn(p - .5, q + .5, 3.2, 12.6), 3.4, 3.7, T); mai_hoi(p, q, 3.4, 12.4, 3.7, 2.4, N, .15, 4.5)

# ---------------- Chùa Cầu Hội An
def chua_cau():
    """Chùa Cầu (Lai Viễn Kiều): cầu gỗ mái ngói trên trụ gạch đá, hai đầu tường đỏ, miếu nhỏ phía sau."""
    W, N, T, D = 'go_cu', 'ngoi_hc', 'trang_hn', 'do_hc'; L = 9.0; d = 4.4; zn = -2.9
    f = lambda x: .75 * max(0, 1 - (x / 6.4) ** 2)                # mặt cầu cong
    X = [-6.4 + 12.8 * i / 24 for i in range(25)]; TR = [(-6.0, .9), (-4.0, .9), (-2.0, 1.1), (2.0, 1.1), (4.0, .9), (6.0, .9)]
    for x, w in TR: hop(x - w / 2, x + w / 2, -.15, d + .15, zn - .6, -.75 + f(x) * .6, 'da_hc'); hop(x - w / 2 - .12, x + w / 2 + .12, -.3, d + .3, zn - .6, zn + .3, 'da_hc')
    for y0, y1 in ((-.16, .12), (d - .12, d + .16)):          # dầm vòm quét vôi
        for i in range(24): a, b_ = X[i], X[i + 1]; khoi([(a, y0, f(a) - .62), (b_, y0, f(b_) - .62), (b_, y0, f(b_)), (a, y0, f(a)), (a, y1, f(a) - .62), (b_, y1, f(b_) - .62), (b_, y1, f(b_)), (a, y1, f(a))], [(0, 1, 2, 3), (7, 6, 5, 4), (3, 2, 6, 7), (4, 5, 1, 0)], T)
        ong([(x, y0 if y0 < 0 else y1, f(x) - .05) for x in X], .06, .06, T, 6)
    for i in range(24): a, b_ = X[i], X[i + 1]; khoi([(a, 0, f(a) + .02), (b_, 0, f(b_) + .02), (b_, d, f(b_) + .02), (a, d, f(a) + .02)], [(0, 1, 2, 3)], W); (thanh((a, .3, f(a) - .25), (a, d - .3, f(a) - .25), .14, .2, W))
    hop(-.95, .95, -.2, -.17, f(0) - .42, f(0) - .2, 'do_hc')
    for y in (.12, d - .12):                       # cột gỗ, lan can song tiện
        C = [-6.3, -4.2, -2.1, 0, 2.1, 4.2, 6.3]; [thanh((x, y, f(x)), (x, y, 3.05 + f(x) * .5), .17, .17, W) for x in C]
        for a, b_ in zip(C, C[1:]):
            for h in (.22, .82): thanh((a, y, f(a) + h), (b_, y, f(b_) + h), .07, .07, W)
            for j in range(1, 14): x = a + (b_ - a) * j / 14; z = f(a) + (f(b_) - f(a)) * j / 14; tien(x, y, [(.018, z + .22), (.032, z + .42), (.018, z + .55), (.03, z + .66), (.016, z + .8)], W, 6)
            thanh((a, y, 2.6 + f(a) * .5), (b_, y, 2.6 + f(b_) * .5), .09, .22, W)
    for s in (-1, 1): p, q = sorted((s * 6.35, s * 10.3)); hop(p, q, -.35, .05, -.4, 2.75, D); hop(p, q, d - .05, d + .35, -.4, 2.75, D); hop(p, q, -.1, d + .1, -.45, 0, 'da_hc'); hop(p - .03, q + .03, -.40, .08, -3.4, -.4, 'da_hc'); [hop(p, q, y - .1, y + .1, 2.7, 2.95, T) for y in (-.15, d + .15)]
    def mai_ngang(x0, x1, z, h, dy=0):            # mái hai dốc chạy dọc cầu, ngói âm dương hàng nổi
        b9 = d / 2 + 1.05; c0 = d / 2; n = max(2, round((x1 - x0) / .30)); Vv, F, K_ = [], [], 6; nn = [(0, 0), (.32, 0), (.42, .07), (.58, .07), (.68, 0), (1, 0)]
        for s in (-1, 1):
            Vv, F = [], []
            for i in range(n):
                for e, k in nn:
                    x = x0 + (x1 - x0) * (i + e) / n; zz = lambda v: z + f(x) * dy + h * (.72 * v + .28 * v * v)
                    for j in range(K_): v = j / (K_ - 1); Vv.append((x, c0 + s * b9 * (1 - v), zz(v) + k))
            C = 6 * n; F = [(i * K_ + j, (i + 1) * K_ + j, (i + 1) * K_ + j + 1, i * K_ + j + 1)[::1 if s < 0 else -1] for i in range(C - 1) for j in range(K_ - 1)]; khoi(Vv, F, N); khoi([(a, b_, g - .13) for a, b_, g in Vv], [t[::-1] for t in F], W); khoi([p for i in range(C) for p in (Vv[i * K_], (*Vv[i * K_][:2], Vv[i * K_][2] - .13))], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2)[::-1 if s < 0 else 1] for i in range(C - 1)], T)
        R_ = [(x0 + (x1 - x0) * i / 12, c0, z + f(x0 + (x1 - x0) * i / 12) * dy + h + .16) for i in range(13)]; ong(R_, .17, .17, T, 8); [hop(R_[i][0], R_[i + 1][0] + .01, c0 - .09, c0 + .09, R_[i][2], R_[i][2] + .30, T if i % 3 else D) for i in range(12)]; ong([(a, b_, g + .32) for a, b_, g in R_], .045, .045, T, 6)
        for x in (x0, x1):                        # bờ dải hai bên, đuôi cuộn sứ lam
            for s in (-1, 1): ong([(x, c0 + s * b9 * (1 - v), z + f(x) * dy + h * (.72 * v + .28 * v * v) + .12 + .45 * (1 - v) ** 4) for v in [i / 8 for i in range(9)]], .14, .14, T, 7); y = c0 + s * (b9 + .1); z9 = z + f(x) * dy + .62; ong([(x, y, z9), (x, y + s * .16, z9 + .14), (x, y + s * .16, z9 + .32), (x, y, z9 + .36), (x, y - s * .03, z9 + .25)], .11, .04, T, 7); bau(x, y + s * .06, z9 + .22, .09, .07, .09, 'su_lam', 8, 5)
        return R_
    R_ = mai_ngang(-6.6, 6.6, 3.0, 1.55, .5); [mai_ngang(min(s * 6.55, s * 10.7), max(s * 6.55, s * 10.7), 2.72, 1.55) for s in (-1, 1)]; mai_ngang(-1.75, 1.75, 3.62, 1.62, .5)
    def hoa_bo(x, z, s): [bau(x + s * i * .22, d / 2, z + .10 + .16 * S_(i * 1.4) + .02 * i, .08, .06, .09, 'su_lam' if i % 3 == 1 else T, 8, 5) for i in range(7)]; rong([(x + s * .2, d / 2, z + .16), (x + s * .55, d / 2, z + .26), (x + s * .9, d / 2, z + .19), (x + s * 1.15, d / 2, z + .32)], .035, T, .6); [bau(x + s * (1.4 + .3 * i), d / 2, z + .03, .11, .06, .06, 'su_lam' if i % 2 else T, 8, 5) for i in range(4)]
    for s in (-1, 1): hoa_bo(s * .1, 6.02, s); hoa_bo(s * 3.6, 5.18, s); hoa_bo(s * 7.2, 4.72, s)
    y0 = d; hop(-2.6, 2.6, y0 + .4, y0 + 5.2, -3.4, .3, 'da_hc'); hop(-2.4, 2.4, y0 + .5, y0 + 5.0, .3, 3.0, D); hop(-2.5, 2.5, y0 + .3, y0 + .5, .3, 2.9, W); A, B = mai_vn(-3.1, 3.1, y0 + .3, y0 + 5.6, 3.3, 2.3, N, ho=.6, nhac=.4, R=1.6, buoc=.28, nep=T, tran=W); luong_long(A, B, A[2] + .4, .07, 'su_lam')

# ---------------- Tháp Bà Po Nagar
def po_nagar():
    """Tháp Bà Po Nagar: tháp chính gạch Chăm cao khoảng 23 m, bốn tầng thu dần, tiền sảnh vòm nhọn, tháp Nam mái chóp."""
    G, C, S = 'gach_cham', 'gach_cham_cu', 'sa_thach'; cy = 10.2; a = 4.9
    def cap(cx, cy, r, z, L, m): [hop(cx - r - e, cx + r + e, cy - r - e, cy + r + e, z + p, z + q + .004, m) for e, p, q in L]
    cap(0, cy, a, 0, [(1.0, 0, .55), (.75, .55, .95), (.90, .95, 1.2), (.55, 1.2, 1.7), (.35, 1.7, 2.1), (.48, 2.1, 2.35), (.18, 2.35, 2.75)], G); hop(-a, a, cy - a, cy + a, 2.7, 12.2, G)
    def tru_gach(i, L):                           # năm trụ áp, khe giữa, cửa giả vòm nhiều lớp
        for x, w, p in ((-L + .55, 1.1, .36), (L - .55, 1.1, .36), (-L * .52, .8, .30), (L * .52, .8, .30)): hop(x - w / 2, x + w / 2, -p, 0, 2.7, 11.2, G); hop(x - w * .28, x + w * .28, -p - .10, 0, 3.1, 10.9, G); [hop(x - w / 2 - e, x + w / 2 + e, -p - e, 0, z, z + .22, G) for e, z in ((.14, 2.75), (.08, 3.0), (.08, 10.7), (.16, 10.95))]
        if i:
            for k in range(5): e = k * .17; vien(0, 2.8, 1.5 + 2 * e, 5.6 + 1.6 * e, 1.9, .20, 1.25 - .20 * k, C if k % 2 else G); 
            hop(-.72, .72, -.95, 0, 2.8, 7.0, C); hop(-1.7, 1.7, -1.0, 0, 2.3, 2.85, G); tuong_nguoi(0, -.98, 2.85, 2.1, S)
    bon(0, cy, a, a, tru_gach); cap(0, cy, a, 11.2, [(.42, 0, .25), (.60, .25, .5), (.80, .5, .8), (.62, .8, 1.0), (.38, 1.0, 1.25)], G)
    z, r = 12.3, a * .80
    for t in range(3):                            # các tầng trên lặp hình tháp dưới
        h = (3.3, 2.6, 1.9)[t]; hop(-r, r, cy - r, cy + r, z, z + h, G if t < 1 else C)
        def tang(i, L, z=z, h=h, r=r):
            [hop(x - r * .10, x + r * .10, -.20, 0, z, z + h * .86, G) for x in (-L * .88, -L * .48, L * .48, L * .88)]; [vien(0, z, r * .34 + .3 * k, h * .62 + .22 * k, 1.8, .13, .40 - .1 * k, C) for k in range(3)]; hop(-r * .17, r * .17, -.15, 0, z, z + h * .5, 'toi_' if t == 0 else C)
        bon(0, cy, r, r, tang); cap(0, cy, r, z + h * .82, [(.22, 0, h * .06), (.38, h * .06, h * .12), (.24, h * .12, h * .19)], C)
        for sx in (-1, 1):                         # tháp góc nhỏ
            for sy in (-1, 1): q = r + .32; x, y = sx * q, cy + sy * q; k = (1.0, .78, .6)[t]; [hop(x - e * k, x + e * k, y - e * k, y + e * k, z + p * k, z + g * k, C) for e, p, g in ((.62, -.1, .35), (.50, .35, 1.2), (.62, 1.2, 1.4), (.42, 1.4, 1.95), (.50, 1.95, 2.1), (.30, 2.1, 2.55), (.15, 2.55, 3.0))]
        z += h; r *= .76
    [hop(-r * e, r * e, cy - r * e, cy + r * e, z + p, z + g, C) for e, p, g in ((.9, 0, .5), (1.0, .5, .65), (.7, .65, 1.2))]; tien(0, cy, [(.95, z + 1.2), (1.12, z + 1.5), (.85, z + 2.2), (.42, z + 2.7), (.05, z + 3.0)], S, 16)
    def sanh(y0, y1, w, h, z0=1.6):               # tiền sảnh vòm nhọn giật cấp
        hop(-w - .5, w + .5, y0 - .4, y1, 0, z0 * .55, G); hop(-w - .25, w + .25, y0 - .2, y1, z0 * .55, z0, G); [hop(s * w - .5 if s > 0 else -w, w if s > 0 else -w + .5, y0, y1, z0, z0 + h * .5, G) for s in (-1, 1)]; N = 30
        for i in range(N): e = lambda t: w * (1 - t ** 2.3) ** .8 + .10; t0 = i / N; hop(-e(t0) - .07 * (i % 5 == 0), e(t0) + .07 * (i % 5 == 0), y0 - .09 * (i % 5 == 0) + .55 * t0 ** 3, y1, z0 + h * (.42 + .58 * t0), z0 + h * (.42 + .58 * (i + 1) / N), C if i % 3 else G)
        [hop(s * (w - .2) - .42, s * (w - .2) + .42, y0 - .25, y0 + .3, z0, z0 + h * .44, G) for s in (-1, 1)]; [tien(s * .85, y0 - .35, [(.24, z0), (.24, z0 + .5), (.17, z0 + .6), (.17, z0 + 2.5), (.25, z0 + 2.65), (.25, z0 + 2.9)], S, 10) for s in (-1, 1)]; hop(-1.25, 1.25, y0 - .6, y0, z0 + 2.9, z0 + 3.25, S); hop(-.7, .7, y0 - .1, y0 + .02, z0, z0 + 2.95, 'toi_'); [vien(0, z0 + 3.25, 1.6 + .5 * k, 1.5 + .42 * k, 1.5, .22, .52 - .13 * k, C if k % 2 else G) for k in range(3)] if 0 else None
        with khung(0, y0): Q = lo(0, z0 + 3.25, 2.1, 2.0, 1.8); [ban(Q, -.30, .05, S)]; vien(0, z0 + 3.25, 2.1, 2.0, 1.8, .22, .42, C); tuong_nguoi(0, -.36, z0 + 3.4, 1.15, S, 'dang')
    sanh(.2, cy - a - .2, 2.35, 7.6); bac_thang(-1.5, 1.5, -.2, 8, 1.55, 'gach_cham', .33)
    x0, y0, q = -13.6, 11.2, 3.5                  # tháp Nam: thân vuông, mái chóp cong
    cap(x0, y0, q, 0, [(.8, 0, .5), (.6, .5, 1.0), (.3, 1.0, 1.7)], G); hop(x0 - q, x0 + q, y0 - q, y0 + q, 1.7, 7.0, G); bon(x0, y0, q, q, lambda i, L: ([hop(x - .4, x + .4, -.22, 0, 1.7, 6.6, G) for x in (-L + .4, -L * .42, L * .42, L - .4)], [vien(0, 1.7, 1.3 + .34 * k, 3.6 + .25 * k, 1.8, .18, .7 - .17 * k, C) for k in range(4)], hop(-.65, .65, -.4, 0, 1.7, 4.4, 'toi_' if i == 0 else C))); cap(x0, y0, q, 6.6, [(.25, 0, .2), (.42, .2, .5), (.2, .5, .8)], G); N = 40
    for i in range(N): t = i / N; e = q * .97 * (1 - t ** 1.25) + .25; hop(x0 - e, x0 + e, y0 - e, y0 + e, 7.4 + 9.6 * t, 7.4 + 9.6 * (i + 1) / N, G)
    tien(x0, y0, [(.5, 17), (.62, 17.3), (.3, 18.0), (.04, 18.6)], S, 12)

# ---------------- Ngọ Môn
def ngo_mon():
    """Ngọ Môn (1833): nền đài chữ U gạch vồ và đá thanh, lầu Ngũ Phụng gỗ lim, mái giữa hoàng lưu ly, các mái bên thanh lưu ly."""
    G, D, H, X_, S = 'gach_vo', 'da_thanh', 'hoang_ly', 'thanh_ly', 'son_do'; a = 27.95; b_ = 17.2; yc = 11.2; ys = 25.3; h = 5.2
    def mat_dai(x0, x1, y, goc, L, C, m, x=0, yy=0):
        with khung(x, yy, goc): mat_dung((-L, L, 0, h), C, m, 1.6)
    mat_dai(0, 0, 0, 0, b_, [dict(x=0, z=0, w=3.65, h=4.2, vom=0, kieu='ho', day=5), dict(x=-8.2, z=0, w=2.7, h=3.7, vom=0, kieu='ho', day=5), dict(x=8.2, z=0, w=2.7, h=3.7, vom=0, kieu='ho', day=5)], D, 0, yc)
    [hop(x - w / 2, x + w / 2, yc + 4.9, yc + 5.1, 0, q, 'son_do') for x, w, q in ((0, 3.65, 4.2), (-8.2, 2.7, 3.7), (8.2, 2.7, 3.7))]
    for s in (-1, 1):
        q = (a + b_) / 2; L = (a - b_) / 2; mat_dai(0, 0, 0, 0, L, [], G, s * q, 0); mat_dai(0, 0, 0, 90 * s, ys / 2, [], G, s * a, ys / 2); hop(s * q - L + .05, s * q + L - .05, .1, ys, 0, h - .02, G) if 0 else None
        with khung(s * b_, yc / 2, -90 * s): mat_dung((-yc / 2, yc / 2, 0, h), [dict(x=.3 * s, z=0, w=2.4, h=3.5, vom=1, kieu='toi', day=1.6, vien=D, b=.55, p=.10, chan=False)], G, 1.6)
        vanh_dung(s * q, 3.1, .30, .52, -.06, .04, D, n=20); hop(s * q - L, s * q + L, -.10, .3, 0, .5, D)
    U = [(-a, 0), (-b_, 0), (-b_, yc), (b_, yc), (b_, 0), (a, 0), (a, ys), (-a, ys)]
    for P in (cn(-a, -b_, 0, ys), cn(b_, a, 0, ys), cn(-b_, b_, yc, ys)): lt(P, h - .02, h + .22, D)
    def lan_hue(p, q, z, hh=1.0):                 # lan can gạch hoa men nhiều ô
        L = math.hypot(q[0] - p[0], q[1] - p[1])
        with khung((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))):
            n = max(1, round(L / 1.7)); e = L / n; hop(-L / 2, L / 2, -.10, .10, z, z + .22, 'nep_hue'); hop(-L / 2, L / 2, -.13, .13, z + hh - .16, z + hh, 'nep_hue'); hop(-L / 2, L / 2, -.05, .05, z + .2, z + hh - .1, 'da_thanh')
            for i in range(n + 1): x = -L / 2 + e * i; hop(x - .11, x + .11, -.14, .14, z, z + hh + .05, 'nep_hue')
            for i in range(n): x = -L / 2 + e * (i + .5); hop(x - e / 2 + .22, x + e / 2 - .22, -.085, .085, z + .32, z + hh - .26, 'hoa_hue' if i % 2 else 'thanh_ly')
    [lan_hue(p, q, h + .2) for p, q in zip(U, U[1:] + U[:1])]
    z0 = h + .22; zn = z0 + 1.05; za = zn + 3.0; zb = za + 1.35; zc = zb + 2.35        # nền lầu, diềm mái dưới, sàn trên, diềm mái trên
    lt(cn(-b_ - 1, b_ + 1, yc + 1.8, ys - 1.4), z0, zn, D); [lt(cn(min(s * (b_ + 1.4), s * (a - 1.4)), max(s * (b_ + 1.4), s * (a - 1.4)), 1.4, ys - 1.4), z0, zn, D) for s in (-1, 1)]
    def lau(x0, x1, y0, y1, m, hc=0, ho=.55, mo=(1.9, 1.9, 1.9, 1.9)):
        """Một toà lầu hai tầng: hàng cột son, mái hiên dưới, vách gỗ có cửa tròn, mái trên."""
        w, d = x1 - x0, y1 - y0; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; t = 1.9; za_, zb_, zc_ = za + hc, zb + hc, zc + hc
        def hang(i, L): n = max(1, round(2 * L / 2.5)); [tien(-L + 2 * L * j / n, 0, [(.17, zn), (.16, za_ + .3)], S, 12) for j in range(n + 1)]; [tien(-L + 2 * L * j / n, 0, [(.26, zn), (.26, zn + .14), (.18, zn + .2)], D, 12) for j in range(n + 1)]; hop(-L, L, -.07, .07, za_ - .10, za_ + .16, S); [hop(-L + 2 * L * (j + .5) / n - 2 * L / n / 2 + .2, -L + 2 * L * (j + .5) / n + L / n - .2, -.03, .03, za_ - .38, za_ - .10, 'hoa_hue') for j in range(n)]
        bon(cx, cy, w / 2, d / 2, hang); hop(x0 + t, x1 - t, y0 + t, y1 - t, zn, za_ + .6, 'go_son') if 0 else [hop(x0 + t + e, x0 + t + e + .25, y0 + t, y1 - t, zn, za_, 'go_son') for e in (w * .3,)]
        o = .95; mai_hien(x0 - o, x1 + o, y0 - o, y1 + o, t + o + .15, za_, 1.25, m)
        X0, X1, Y0, Y1 = x0 + mo[0], x1 - mo[1], y0 + mo[2], y1 - mo[3]; ux, uy, hx, hy = (X0 + X1) / 2, (Y0 + Y1) / 2, (X1 - X0) / 2, (Y1 - Y0) / 2
        def vach(i, L):
            n = max(1, round(2 * L / 2.4)); C = [dict(x=-L + 2 * L * (j + .5) / n, z=zb_ + .55, w=1.0, h=1.2, vom=1, kieu='toi', day=.3, vien='hoa_hue', b=.12, p=.05) for j in range(n) if n % 2 == 0 or j % 2 == n // 2 % 2]
            mat_dung((-L, L, za_ + .6, zc_ + .1), C, 'go_son', .3); [hop(-L + 2 * L * j / n - .10, -L + 2 * L * j / n + .10, -.12, .02, za_ + .6, zc_, S) for j in range(n + 1)]; hop(-L, L, -.09, .02, zc_ - .30, zc_ - .05, 'hoa_hue'); hop(-L, L, -.09, .02, zb_ + .3, zb_ + .42, S)
        bon(ux, uy, hx, hy, vach); q = .55
        def lg(i, L): hop(-L, L, -.05, .05, zb_ + .62, zb_ + .70, 'hoa_hue'); hop(-L, L, -.04, .04, zb_ - .02, zb_ + .08, S); [hop(x - .03, x + .03, -.03, .03, zb_, zb_ + .65, 'hoa_hue') for x in [-L + 2 * L * j / max(1, round(2 * L / .32)) for j in range(max(1, round(2 * L / .32)) + 1)]]
        bon(ux, uy, hx + q, hy + q, lg); u = 1.15; P, Q = mai_vn(X0 - u, X1 + u, Y0 - u, Y1 + u, zc_, min(hx, hy) * .62 + .5, m, ho=ho, nhac=.42, R=2.2, buoc=.26, nep='nep_hue', tran='go_son'); luong_long(P, Q, P[2] + .42, .085, 'rong_men'); k = (Vector(Q) - Vector(P)) / 9; [bau(*(Vector(P) + k * j + Vector((0, 0, .50))), .13, .13, .17, 'hoa_hue' if j % 2 else 'rong_men', 8, 5) for j in range(10)]
    y1, y2 = yc + 3.0, ys - 2.4
    lau(-11.2, 11.2, y1, y2, H, .75)
    for s in (-1, 1):
        g = lambda p, q: (min(s * p, s * q), max(s * p, s * q)); lau(*g(10.6, 19.6), y1 + .1, y2 - .1, X_, 0, .6, (0, 0, 1.9, 1.9)); lau(*g(b_ + 1.9, a - 1.9), 9.4, y2 + .3, X_, .35, .6, (1.9, 1.9, 0, 1.9)); lau(*g(b_ + 1.9, a - 1.9), 2.0, 10.6, X_, .75)
def mai_hien(x0, x1, y0, y1, sau, z, h, m, nep='nep_hue'):
    """Mái hiên bốn phía quanh thân lầu, sâu `sau`, góc hếch."""
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    for g, L, B in ((0, (x1 - x0) / 2, (y1 - y0) / 2), (90, (y1 - y0) / 2, (x1 - x0) / 2), (180, (x1 - x0) / 2, (y1 - y0) / 2), (270, (y1 - y0) / 2, (x1 - x0) / 2)):
        with khung(cx, cy, g):
            n = max(4, round(2 * L / .26)); V, U = [], []; N = 5
            for i in range(n):
                for e, nn in ((0, 0), (.3, 0), (.4, .05), (.6, .05), (.7, 0), (1, 0)):
                    u = -L + 2 * L * (i + e) / n; vm = min(1, (L - abs(u)) / sau)
                    for j in range(N): v = vm * j / (N - 1); y = -B + sau * v; k = max(0, 1 - math.hypot(L - abs(u), sau * v) / 2.0); zz = z + h * (.65 * v + .35 * v * v) + .34 * k ** 2.2; V.append((u, y, zz + nn)); U.append((u, y, zz - .10))
            C = 6 * n; F = [(i * N + j, (i + 1) * N + j, (i + 1) * N + j + 1, i * N + j + 1) for i in range(C - 1) for j in range(N - 1)]; khoi(V, F, m); khoi(U, [f[::-1] for f in F], 'go_son'); khoi([p for i in range(C) for p in (V[i * N], U[i * N])], [(2 * i + 2, 2 * i + 3, 2 * i + 1, 2 * i) for i in range(C - 1)], m)
            P = [(L - sau * v, -B + sau * v, z + h * (.65 * v + .35 * v * v) + .34 * max(0, 1 - math.hypot(sau * v, sau * v) / 2.0) ** 2.2 + .08) for v in [j / 6 for j in range(7)]]; ong(P, .10, .10, nep, 7); p = Vector(P[0]); d = Vector((.707, -.707, 0)); ong([p, p + d * .2 + Vector((0, 0, .10)), p + d * .34 + Vector((0, 0, .28)), p + d * .28 + Vector((0, 0, .46)), p + d * .12 + Vector((0, 0, .44))], .09, .03, 'rong_men', 6)
CT3 = dict(quoc_hoi=quoc_hoi, nha_hat_ha_noi=nha_hat_ha_noi, ga_da_lat=ga_da_lat, chua_cau=chua_cau, po_nagar=po_nagar, ngo_mon=ngo_mon)
