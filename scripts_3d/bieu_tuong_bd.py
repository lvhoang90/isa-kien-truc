# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Bưu điện Trung tâm Sài Gòn, dựng lại theo hiện trạng (lớp sơn vàng kem từ 2015).
Mặt bằng theo OpenStreetMap; cao độ đo tỷ lệ trên ảnh chụp thẳng mặt (sai số khoảng 3-5%), không phải bản vẽ hiện trạng."""
import random
from hoa_van import *
import nen3d as K_
def vat_lieu_bd():
    M.update(bd_vang=nhieu('v_bd', (.70, .475, .175), (.76, .53, .215), .5, .82), bd_chan=nhieu('v_bd2', (.150, .062, .030), (.195, .085, .042), .6, .85), bd_xanh=vl('bd_xanh', (.012, .070, .038), .6), bd_hoa=vl('bd_hoa', (.42, .36, .045), .6), bd_bien=vl('bd_bien', (.23, .055, .030), .6), bd_chu=vl('bd_chu', (.62, .42, .16), .6), bd_lam=vl('bd_lam', (.085, .27, .42), .5), bd_do=vl('bd_do', (.50, .045, .040), .5), bd_mat=vl('bd_mat', (.36, .47, .43), .4), bd_kim=vl('bd_kim', (.62, .40, .07), .4, .5), bd_ngoi=nhieu('v_bdn', (.40, .135, .060), (.52, .195, .090), 1.4, .85), thep_do=vl('thep_do', (.42, .045, .035), .6), thep_tr=vl('thep_tr', (.70, .69, .67), .6), dong_nau=vl('dong_nau', (.075, .045, .025), .5, .6), rem=vl('rem', (.60, .62, .60), .9))
    from be_mat import cu_hoa; [M[k].__setitem__('be_mat', 'vua') for k in ('bd_vang', 'bd_chan')]          # mới sơn lại nên dấu vết nhẹ: vệt nước dưới gờ, chân tường ẩm, ngói lên rêu
    cu_hoa('bd_vang', reu=.16, vet=.68, troc=.16, nut=.25, phai=.5, lot=(.50, .40, .22)); cu_hoa('bd_chan', reu=.42, vet=.25, troc=.22, nut=.2, phai=.5); cu_hoa('bd_ngoi', reu=.55, vet=.5, nut=0, phai=.7, ngua=.7)
    hang_ngoi('bd_ngoi')
    for k in ('bd_vang', 'bd_chan', 'bd_ngoi'): M[k]['be_mat'] = 'vua'
    for k in ('bd_hoa', 'bd_chu', 'bd_lam', 'bd_do', 'bd_mat', 'bd_bien'): M[k]['be_mat'] = 'khong'
G, T, B = 'bd_vang', 'trang_co', 'bd_chan'
def _mau_(ten, f):
    """Dựng một chi tiết bằng f() quanh gốc tọa độ rồi gộp thành lưới dùng lại nhiều lần."""
    if ten in _KH:
        try: _KH[ten][0].name; return _KH[ten]
        except ReferenceError: pass
    cu = {k: (len(v[0]), len(v[1])) for k, v in K_.G.items()}; L = K_.KH[:]; K_.KH[:] = [Matrix.Identity(4)]; f(); K_.KH[:] = L; r = []
    for m, (v, f_) in K_.G.items():
        n0, n1 = cu.get(m, (0, 0))
        if len(v) > n0: me = bpy.data.meshes.new(f'{ten}_{m}'); me.from_pydata(v[n0:], [], [tuple(i - n0 for i in q) for q in f_[n1:]]); me.materials.append(M[m]); r.append(me); del v[n0:]; del f_[n1:]
    _KH[ten] = r; return r
_KH = {}
def dat_(L, x, y, z, s=1): [dat(me, x, y, z, 0, s) for me in L]
def la_(x, z, dai_, rong, goc, y, m=T, cong=.25):
    """Một lá nổi: gốc (x, z), chĩa theo góc goc (radian)."""
    c, s = C_(goc), S_(goc); P = [(0, 0, .02), (.35, .5, .3), (.35, -.5, .3), (.7, .34, .22), (.7, -.34, .22), (1, cong * .4, .05), (.35, 0, 1), (.7, 0, .7)]
    V = [(x + dai_ * a * c - rong * (b + cong * a * a) * s, y - rong * .42 * h, z + dai_ * a * s + rong * (b + cong * a * a) * c) for a, b, h in P]; khoi(V, [(0, 6, 1), (0, 2, 6), (1, 6, 7, 3), (6, 2, 4, 7), (3, 7, 5), (7, 4, 5)][::1], m); khoi(V, [(0, 1, 6), (0, 6, 2), (1, 3, 7, 6), (6, 7, 4, 2), (3, 5, 7), (7, 5, 4)], m) if False else None
def chum(x, z, r, n, R, y, m=T): [bau(x + r * R.uniform(-1, 1), y - r * .3 * R.random(), z + r * R.uniform(-1, 1), r * .34, r * .30, r * .34, m, 7, 5) for _ in range(n)]
def diem_xanh(x0, x1, z0, z1, y, m=1):
    """Diềm nền xanh đậm vẽ nửa vòng tròn đồng tâm màu vàng."""
    if x1 - x0 < .1: return
    hop(x0, x1, y, .05, z0, z1, 'bd_xanh'); h = z1 - z0; b = h * 1.15; n = max(1, round((x1 - x0) / b)); V, F = [], []; yy = y - .004
    for i in range(n):
        c = x0 + (x1 - x0) * (i + .5) / n; zt = z1 - h * .12
        for r0, r1, k in ((.47, .54, 10), (.34, .40, 9), (.0, .20, 8)):
            for j in range(k):
                q = len(V); a0, a1 = PI + PI * j / k, PI + PI * (j + 1) / k; V += [(c + h * r * C_(a), yy, zt + h * r * S_(a)) for r, a in ((r0, a0), (r1, a0), (r1, a1), (r0, a1))]; F.append((q, q + 1, q + 2, q + 3))
        q = len(V); cc = c + (x1 - x0) / n / 2; V += [(cc - h * .16, yy, z0 + h * .06), (cc + h * .16, yy, z0 + h * .06), (cc, yy, z0 + h * .42)]; cc < x1 - .05 and F.append((q, q + 1, q + 2)) if False else (F.append((q, q + 1, q + 2)) if cc < x1 - .05 else None)
    khoi(V, F, 'bd_hoa'); hop(x0, x1, yy - .001, .02, z0, z0 + h * .05, 'bd_hoa')
def _mat_nguoi(x, y, z, h, m=T, toc=True):
    """Mặt người trẻ, tóc xoăn; h là chiều cao mặt."""
    bau(x, y, z + h * .06, h * .385, h * .36, h * .46, m, 20, 14); bau(x, y - h * .06, z - h * .24, h * .27, h * .27, h * .30, m, 18, 10); bau(x, y - h * .30, z - h * .02, h * .055, h * .10, h * .15, m, 8, 6); bau(x, y - h * .33, z - h * .10, h * .075, h * .06, h * .05, m, 8, 5); bau(x, y - h * .30, z - h * .235, h * .115, h * .06, h * .022, m, 10, 5); bau(x, y - h * .295, z - h * .285, h * .095, h * .06, h * .026, m, 10, 5); bau(x, y - h * .25, z - h * .40, h * .13, h * .09, h * .08, m, 8, 5)
    for s in (-1, 1): ong([(x + s * h * .05, y - h * .325, z + h * .14), (x + s * h * .15, y - h * .325, z + h * .17), (x + s * h * .26, y - h * .24, z + h * .12)], h * .030, h * .02, m, 6); bau(x + s * h * .145, y - h * .285, z + h * .07, h * .075, h * .045, h * .040, m, 8, 5); bau(x + s * h * .20, y - h * .20, z - h * .14, h * .11, h * .10, h * .12, m, 8, 5)
    if toc: R = random.Random(3); [bau(x + h * .42 * C_(a) * q, y - h * (.20 + .10 * R.random()), z + h * (.12 + .42 * S_(a) * q), h * .10, h * .10, h * .10, m, 8, 5) for q in (1, .84) for a in [math.radians(-28 + 236 * i / 15) for i in range(16)]]
def _canh_chim(x, y, z, L, s, m=T):
    """Cánh chim nhỏ xòe lên."""
    for i in range(7): t = i / 6; g = math.radians(82 - 62 * t); la_(x + s * L * .10 * i / 2, z + L * .02 * i, L * (1 - .42 * t), L * .17, g if s > 0 else PI - g, y - .02 * (6 - i), m, .25 * s)
def _bien_ten(kieu):
    """Tấm phù điêu ghi tên nhà bác học, cao 1,75 m, gốc ở tâm bảng chữ."""
    R = random.Random(5 + kieu); hop(-.50, .50, -.10, .02, -.24, .24, T); hop(-.40, .40, -.105, -.02, -.155, .155, 'bd_bien'); [hop(a, b_, -.135, .0, c_, d, T) for a, b_, c_, d in ((-.47, .47, .165, .235), (-.47, .47, -.235, -.165), (-.47, -.41, -.2, .2), (.41, .47, -.2, .2))]
    hop(-.58, .58, -.22, .02, .25, .32, T); hop(-.62, .62, -.26, .02, .32, .37, T); [bau(-.56 + .08 * i, -.22, .245, .032, .03, .045, T, 6, 4) for i in range(15)]
    for s in (-1, 1): cuon(s * .40, .47, .12, T, s, 2.4, -.12); [la_(s * (.22 + .10 * i), .40, .22, .10, math.radians(90 - s * (20 + 14 * i)), -.08) for i in range(3)]
    if kieu: tien(0, -.16, [(.17, .52), (.19, .56), (.15, .68), (.05, .78), (.02, .84)], T, 12); [_canh_chim(s * .10, -.16, .54, .30, s) for s in (-1, 1)]; _mat_nguoi(0, -.12, .47, .20, toc=False)
    else: _mat_nguoi(0, -.13, .56, .27); [la_(.19 * C_(a), .56 + .19 * S_(a), .15, .10, a, -.06) for a in [math.radians(-10 + 25 * i) for i in range(9)]]
    for s in (-1, 1):                              # vòng cuộn, dây hoa trái rủ xuống
        cuon(s * .40, -.40, .17, T, s, .6, -.10); cuon(s * .20, -.44, .13, T, -s, .2, -.12); [bau(s * (.52 - .07 * i), -.13, -.52 - .055 * i, .055, .055, .06, T, 7, 5) for i in range(6)]; [la_(s * .52, -.42 - .05 * i, .20, .10, -PI / 2 + s * (1.1 - .3 * i), -.06) for i in range(4)]
    [bau(R.uniform(-1, 1) * .17 * (1 - i / 22), -.15 - .05 * R.random(), -.48 - .030 * i, .05, .05, .055, T, 7, 5) for i in range(20)]; [la_(0, -.36 - .13 * i, .24, .11, -PI / 2 + s * (.75 - .12 * i), -.09) for i in range(5) for s in (-1, 1)]; bau(0, -.12, -1.10, .05, .05, .08, T, 8, 5)
def _dau_thu():
    """Mặt đầu thú và lá trên đầu trụ dẹt, cao khoảng 0,8 m."""
    hop(-.34, .34, -.20, .02, .30, .40, T); hop(-.28, .28, -.16, .02, .22, .30, T); _mat_nguoi(0, -.10, .0, .34); [cuon(s * .20, .14, .10, T, s, 2.2, -.12) for s in (-1, 1)]; [la_(s * .06, -.12 - .07 * i, .24, .12, -PI / 2 + s * (.55 - .15 * i), -.05) for s in (-1, 1) for i in range(3)]; bau(0, -.08, -.40, .05, .05, .10, T, 7, 5)
def _dau_tru(w=.50):
    """Đầu trụ dẹt kiểu composite, cao 0,58 m, gốc ở chân."""
    hop(-w / 2 - .03, w / 2 + .03, -.17, .02, 0, .045, T); hop(-w / 2, w / 2, -.13, .02, .04, .46, T); hop(-w / 2 - .09, w / 2 + .09, -.25, .02, .50, .58, T)
    for s in (-1, 1): cuon(s * w * .40, .40, .10, T, s, 2.2, -.20)
    [la_(w * .42 * (i / 2 - 1), .05, .20 if i % 2 else .27, .15, PI / 2, -.13) for i in range(5)]; bau(0, -.20, .40, .07, .06, .07, T, 8, 5); [la_(e * w * .22, .22, .20, .11, PI / 2 + e * .25, -.15) for e in (-1, 1)]
def _la_co():
    """Một nhịp diềm đỉnh tường: lá cọ đứng giữa hai vòm nhỏ, nhịp 0,76 m."""
    for s in (-1, 1): vanh_dung(s * .38, .22, .20, .26, -.05, .06, T, 0 if s < 0 else 90, 90 if s < 0 else 180, 6); la_(s * .38, .06, .32, .15, PI / 2, -.02)
    ban([(-.38, 0), (.38, 0), (.38, .34), (-.38, .34)], -.02, .06, T); [la_(e * .055, .02, .44 - abs(e) * .07, .11, PI / 2 - e * .22, -.05) for e in (-2, -1, 0, 1, 2)]
    hop(-.10, .10, -.09, .06, .38, .50, T); [la_(e * .035, .46, .26 - abs(e) * .05, .085, PI / 2 - e * .30, -.05) for e in (-2, -1, 0, 1, 2)]; bau(0, 0, .60, .09, .07, .16, T, 10, 6); [bau(e * .13, -.07, .10, .05, .05, .05, T, 6, 4) for e in (-1, 1)]
def _canh_goc(s):
    """Lá cánh lớn cong vểnh ở góc diềm, cao khoảng 1,35 m."""
    P = [(-.42, 0), (.30, 0), (.44, .30), (.48, .72), (.40, 1.30), (.22, 1.34), (-.08, 1.12), (-.32, .80), (-.44, .42)]; P = [(s * a, b_) for a, b_ in P]; P = P if s > 0 else P[::-1]; ban(P, -.14, .14, T); [la_(s * (.24 - .07 * i), .16 + .05 * i, 1.0 - .11 * i, .17, PI / 2 + s * (.02 + .16 * i), -.13, T, .2 * s) for i in range(6)]; cuon(-s * .28, .20, .20, T, -s, 0, -.17); ong([(s * .33, -.14, .1), (s * .43, -.14, .7), (s * .32, -.14, 1.30)], .05, .035, T, 6)
def ranh_da(x0, x1, z0, z1, tranh=(), buoc=.40):
    """Tường giả đá rãnh ngang: các gờ vữa dày 5 cm, chừa khoảng tranh = [(xa, xb, za, zb)]."""
    n = max(1, round((z1 - z0) / buoc)); h = (z1 - z0) / n
    for i in range(n):
        a, b_ = z0 + h * i + .022, z0 + h * (i + 1) - .022; X = [x0]
        for xa, xb, za, zb in sorted(tranh):
            if za < b_ - .02 and zb > a + .02: X += [xa, xb]
        X.append(x1); [hop(p, q, -.055, .02, a, b_, G) for p, q in zip(X[::2], X[1::2]) if q - p > .03]
def dai_ngang(x0, x1, z, L, y=0): [hop(x0, x1, y - r, y + .03, z + a, z + a + h, m) for a, h, r, m in L]
def cua_chop(x, z, w, h, vom, day=.30): return dict(x=x, z=z, w=w, h=h, vom=vom, day=day)
TEN = {-1: ('', '', '', 'DESCARTES', 'FRANKLIN', 'LAPLACE', 'LOUIS XI'), 1: ('GAY LUSSAC', 'GALVANI', 'FARADAY', '', '', '', '')}
def canh_nha(L, n, mut=0, ten=None, chi_tiet=True):
    """Một mặt cánh nhà dài L trong khung giữa: n gian vòm, mut = -1, 1: đầu có khối đầu hồi 4 m nhô nhẹ."""
    x0, x1 = -L / 2, L / 2; a, b_ = (x0 + (4.0 if mut < 0 else 0), x1 - (4.0 if mut > 0 else 0)); p = (b_ - a) / n; X = [a + p * (i + .5) for i in range(n)]; TR = [a + p * i for i in range(n + 1)]; C = []
    for x in X: C += [cua_chop(x, 3.05, 1.42, 2.72, .28), cua_chop(x, 8.05, 1.52, 2.85, 1.0)]
    mat_dung((a, b_, 0, 13.2), C, G); tr_ = [(x - .71, x + .71, 2.9, 5.80) for x in X]; hop(a, b_, -.10, .02, 0, 2.02, B); [hop(a, b_, -.14, .02, z, z + .09, T) for z in (.55, 1.98)]; hop(a, b_, -.12, .02, 2.07, 2.35, G); ranh_da(a, b_, 2.35, 6.55, tr_)
    for i, x in enumerate(X):
        [hop(x + e * .47 - .20, x + e * .47 + .20, -.075, .02, 2.46, 2.80, T) for e in (-1, 0, 1)]; ban([(x - .20, 5.72), (x + .20, 5.72), (x + .30, 6.52), (x - .30, 6.52)], -.13, .02, T); hop(x - .80, x + .80, -.12, .05, 2.90, 3.03, G)
        for e in (-1, 1): thanh((x + e * .74, -.056, 5.60), (x + e * 1.06, -.056, 6.40), .03, .03, 'bd_chan')
        vien(x, 8.05, 1.52, 2.85, 1.0, .26, .09, G, False, 18); vanh_dung(x, 10.14, 1.02, 1.09, -.13, .02, T, 0, 180, 18); vanh_dung(x, 10.14, .80, .84, -.105, .02, T, 0, 180, 18)
        for e in (-1, 1): hop(*sorted((x + e * .76, x + e * 1.10)), -.10, .02, 8.05, 10.02, G); hop(*sorted((x + e * .73, x + e * 1.14)), -.15, .02, 10.02, 10.14, T)
        chi_tiet and dat_(_mau_('khoa_', lambda: (bau(0, -.13, .12, .12, .10, .20, T, 8, 6), [cuon(s * .14, .14, .09, T, s, 2.2, -.12) for s in (-1, 1)], la_(0, -.08, .22, .13, -PI / 2, -.10))), x, 0, 11.14)
        hop(x - 1.10, x + 1.10, -.10, .02, 7.32, 7.95, G); hop(x - 1.0, x + 1.0, -.104, .0, 7.40, 7.88, 'da_tuong') if 0 else None; [vanh_dung(x + e * .56, 7.64, .0 + .13, .20, -.14, .02, T, n=16) for e in (-1, 0, 1)]; [bau(x + e * .56, -.10, 7.64, .10, .04, .10, T, 10, 5) for e in (-1, 0, 1)]; [hop(x + e - .035, x + e + .035, -.13, .02, 7.40, 7.88, T) for e in (-.84, -.28, .28, .84)]; hop(x - 1.12, x + 1.12, -.17, .02, 7.95, 8.05, T)
        chi_tiet and dat_(_mau_('chim_', lambda: (bau(0, -.12, 0, .10, .10, .13, T, 8, 6), [_canh_chim(s * .06, -.10, .02, .26, s) for s in (-1, 1)])), x, 0, 7.18)
    for i, x in enumerate(TR):
        x += .12 if i == 0 else (-.12 if i == n else 0); w = .27; hop(x - w, x + w, -.16, .02, 7.15, 11.35, G); hop(x - w - .05, x + w + .05, -.22, .02, 7.12, 7.34, T); chi_tiet and dat_(_mau_('thu_', _dau_thu), x, -.12, 11.45); hop(x - w - .06, x + w + .06, -.24, .02, 11.80, 11.92, T)
        [hop(x - .24, x + .24, -.10, .02, z, z + .24, T) for z in (3.15, 4.02)]
        if chi_tiet and 0 < i < n or (chi_tiet and mut): dat_(_mau_(f'bien_{i % 2}', lambda: _bien_ten(i % 2)), x, -.06, 5.92); t = (ten or {}).get(i); t and chu(t, x, -.172, 5.92, min(.17, .98 / max(4, len(t))), 'bd_chu', .004)
    if mut:                                        # khối đầu hồi nhô, một cửa chữ nhật có mũ
        c, d = (x0, a) if mut < 0 else (b_, x1); xm = (c + d) / 2
        with khung(0, -.22):
            mat_dung((c, d, 0, 13.2), [cua_chop(xm, 3.05, 1.2, 2.72, 0), cua_chop(xm, 8.05, 1.15, 2.35, 0)], G); [hop(e - .0 if e == c else e - .22, e + .22 if e == c else e, 0, .3, 0, 13.2, G) for e in (c, d)]; hop(c, d, -.10, .02, 0, 2.02, B); [hop(c, d, -.14, .02, z, z + .09, T) for z in (.55, 1.98)]; ranh_da(c, d, 2.35, 6.55, [(xm - .6, xm + .6, 2.9, 5.8)])
            vien(xm, 8.05, 1.15, 2.35, 0, .16, .08, T); hop(xm - .95, xm + .95, -.34, .02, 10.95, 11.10, T); phu_dieu(xm, 10.68, 1.3, .42, T, -.06); [hop(xm + e * .84 - .07, xm + e * .84 + .07, -.26, .02, 10.35, 10.95, T) for e in (-1, 1)]; ban([(xm - .18, 5.77), (xm + .18, 5.77), (xm + .27, 6.52), (xm - .27, 6.52)], -.13, .02, T)
            for e in (c + .34, d - .34): hop(e - .27, e + .27, -.16, .02, 7.15, 11.35, G); dat_(_mau_('thu_', _dau_thu), e, -.12, 11.45); dat_(_mau_('bien_1', lambda: _bien_ten(1)), e, -.06, 5.92, .86)
            _dai_tang(c, d)
        _dai_tang(a, b_)
    else: _dai_tang(x0, x1)
def _dai_tang(a, b_):
    """Diềm giữa hai tầng và diềm dưới mái cánh."""
    diem_xanh(a, b_, 6.66, 6.98, -.10); dai_ngang(a, b_, 6.55, ((0, .10, .15, T), (.43, .10, .17, T), (.53, .14, .24, T), (.67, .08, .16, G))); diem_xanh(a, b_, 12.02, 12.36, -.13); hop(a, b_, -.17, .02, 11.92, 12.02, T); hop(a, b_, -.17, .02, 12.36, 12.44, T)
def dinh_canh(P, thua=1.55):
    """Phào và diềm tường thấp của hai cánh, hoa tròn gắn thưa."""
    phao(P, [(0, 12.44), (.20, 12.44), (.24, 12.62), (.62, 12.70), (.62, 12.86), (.74, 12.92), (.80, 13.06), (.80, 13.12), (0, 13.12)], G); phao(P, go_(13.10, .09, .86), T); phao(P, go_(13.19, .52, .60), G); phao(P, go_(13.71, .10, .70), T)
    for a, b_ in zip(P, P[1:] + P[:1]):
        a, b_ = Vector(a), Vector(b_); L = (b_ - a).length
        with khung(a.x, a.y, math.degrees(math.atan2(b_.y - a.y, b_.x - a.x))): n = max(1, round(L / thua)); L > 3 and [(vanh_dung(L * (j + .5) / n, 13.45, .10, .17, -.68, -.58, T, n=14), bau(L * (j + .5) / n, -.62, 13.45, .07, .05, .07, T, 8, 5)) for j in range(n)]
def buu_dien():
    """Bưu điện Trung tâm Sài Gòn: tường vàng kem, cửa chớp xanh, vòm sảnh đồng hồ, phù điêu trắng, diềm xanh hoa văn, mái ngói."""
    vat_lieu_bd(); w0, w1, yw, sau, m_ = 9.0, 34.8, 1.1, 16.4, 4.55; L = w1 - w0; rm = .40           # m_: nửa bề rộng mảng giữa thụt vào
    for s in (-1, 1):
        with khung(s * (w0 + w1) / 2, yw): canh_nha(L, 7, s, dict(enumerate(TEN[s])) if s > 0 else {i: t for i, t in enumerate(TEN[-1])})
        with khung(s * w1, yw + (sau - yw) / 2, 90 * s): canh_nha(sau - yw, 4, 0, chi_tiet=False)
        with khung(s * 27, sau, 180): canh_nha(15.6, 5, 0, chi_tiet=False)
        ong([(s * (w0 + .14), yw - .12, .4), (s * (w0 + .14), yw - .12, 12.2)], .07, .07, G, 10)
        dinh_canh([(s * w0, sau), (s * w0, yw), (s * w1, yw), (s * w1, sau)][::(-1 if s < 0 else 1)][0:4] if False else (cn_(w0, w1, yw, sau) if s > 0 else cn_(-w1, -w0, yw, sau))); hop(*sorted((s * w0, s * (w1 - .1))), yw + .1, sau - .1, 12.9, 13.25, 'da_tuong')
        for x in (w1 + .55, w1 - 4.2): dat_(_mau_(f'goc_{s}', lambda: _canh_goc(s)), s * x, yw - .55, 13.80, .62)
        # mái cánh: bốn dốc thoải, đỉnh dừng cách đầu nhà 0,17 bề rộng toàn nhà
        a, b_, c_, d = s * (w0 - .3), s * (w1 - .5), yw + .4, sau - .4; ym, zt, z = (c_ + d) / 2, 16.4, 13.3; r, e = (a, ym, zt), (s * (w1 - 11.8), ym, zt)
        for Q in ([(a, c_, z), (b_, c_, z), e, r], [(b_, d, z), (a, d, z), r, e]): mai_phang(Q if s > 0 else [Q[1], Q[0], Q[3], Q[2]], 'bd_ngoi')
        Q = [(b_, c_, z), (b_, d, z), e]; mai_phang(Q if s > 0 else [Q[1], Q[0], Q[2]], 'bd_ngoi'); [thanh(p, q, .30, .24, 'bd_ngoi', 8) for p, q in ((e, (b_, c_, z + .1)), (e, (b_, d, z + .1)))]
        hop(*sorted((a, e[0])), ym - .11, ym + .11, zt - .1, zt + .12, 'bd_ngoi'); hop(*sorted((a, e[0])), ym - .11, ym + .11, zt + .40, zt + .50, 'bd_ngoi'); [hop(min(a, e[0]) + .3 * i, min(a, e[0]) + .3 * i + .12, ym - .07, ym + .07, zt + .1, zt + .42, 'bd_ngoi') for i in range(int(abs(a - e[0]) / .3))]; ong([e, (e[0], ym, zt + 4.6)], .035, .012, 'thep_t', 6)
    # ---- khối giữa
    WG = lambda x: dict(x=x, z=14.55, w=1.18, h=1.95, vom=0, kieu='ho', day=.32); XN = [2 * i * .96 for i in range(-2, 3)]; xb = (m_ + w0) / 2
    def cua_kinh4(x, y):
        hop(x - .59, x + .59, y + .05, y + .07, 14.55, 16.5, 'rem'); [hop(x + e - .04, x + e + .04, y - .02, y + .05, 14.55, 16.5, 'chop') for e in (-.55, -.28, 0, .28, .55)]; [hop(x - .59, x + .59, y - .02, y + .05, z, z + .09, 'chop') for z in (14.55, 15.98, 16.41)]
    with khung(0, rm):                             # mảng giữa có vòm sảnh
        mat_dung((-m_, m_, .9, 19.0), [dict(x=0, z=.9, w=6.9, h=9.65, kieu='ho', day=1.1, m_trong=T, n=40)] + [WG(x) for x in XN], G); [cua_kinh4(x, .2) for x in XN]
    for s in (-1, 1):                              # hai gian ngoài nhô
        with khung(s * xb, 0):
            q = (w0 - m_) / 2; mat_dung((-q, q, 0, 19.0), [cua_chop(0, 3.05, 1.42, 2.72, 0), cua_chop(0, 8.55, 1.22, 2.25, 0), WG(0)], G); cua_kinh4(0, .2); hop(-q if s > 0 else q - .02, -q + .02 if s > 0 else q, 0, rm, .0, 19.0, G)
            hop(-q, q, -.16, .02, 0, 2.02, B); [hop(-q - .02, q + .02, -.22, .02, z, z + .10, T) for z in (.55, 1.55, 1.98)]; hop(-q, q, -.17, .02, 2.08, 2.35, G); ranh_da(-q, q, 2.35, 6.55, [(-.71, .71, 2.9, 5.8)]); ban([(-.22, 5.77), (.22, 5.77), (.33, 6.52), (-.33, 6.52)], -.13, .02, T); hop(-.80, .80, -.12, .05, 2.90, 3.03, G); [hop(e * .47 - .20, e * .47 + .20, -.075, .02, 2.46, 2.80, T) for e in (-1, 0, 1)]; [thanh((e * .74, -.056, 5.80), (e * 1.06, -.056, 6.40), .03, .03, 'bd_chan') for e in (-1, 1)]
            for j, e in enumerate((-1, 1)):
                x = e * 1.52; dat_(_mau_(f'bien_{j}', lambda: _bien_ten(j)), x, -.06, 5.86); t = {-1: ('VOLTA', 'F. ARAGO'), 1: ('CHAPPE', 'AMPERE')}[s][j]; chu(t, x, -.172, 5.86, .135, 'bd_chu', .004); [hop(x - .24, x + .24, -.10, .02, z, z + .24, T) for z in (3.15, 4.02)]
                hop(x * 1.17 - .30, x * 1.17 + .30, -.18, .02, 7.15, 11.95, G); hop(x * 1.17 - .36, x * 1.17 + .36, -.24, .02, 7.12, 7.36, T); dat_(_mau_('thu_', _dau_thu), x * 1.17, -.14, 11.95, 1.1); hop(x * 1.17 - .37, x * 1.17 + .37, -.26, .02, 12.34, 12.46, T)
                for xx in (x * .985 - .29, x * .985 + .29): hop(xx - .19, xx + .19, -.16, .02, 14.0, 16.55, G); hop(xx - .24, xx + .24, -.21, .02, 14.0, 14.22, T); dat_(_mau_('dtru', lambda: _dau_tru(.38)), xx, -.05, 16.50); hop(xx - .15, xx + .15, -.13, .02, 17.12, 17.75, T); dat_(_mau_('conx', lambda: (cuon(0, .36, .13, T, 1, 0, -.12), [la_(e_ * .05, .02, .34, .10, PI / 2, -.10) for e_ in (-1, 1)])), xx, 0, 17.15)
            vien(0, 8.55, 1.22, 2.25, 0, .15, .07, T); hop(-1.02, 1.02, -.36, .02, 11.42, 11.58, T); hop(-.92, .92, -.28, .02, 11.32, 11.42, T); phu_dieu(0, 11.10, 1.5, .46, T, -.08); [(hop(e * .90 - .08, e * .90 + .08, -.26, .02, 10.55, 11.32, T), cuon(e * .90, 10.55, .10, T, 1, 0, -.2)) for e in (-1, 1)]; hop(-1.25, 1.25, -.10, .02, 7.38, 7.86, G); dat_(_mau_('chim_', lambda: (bau(0, -.12, 0, .10, .10, .13, T, 8, 6), [_canh_chim(s_ * .06, -.10, .02, .26, s_) for s_ in (-1, 1)])), 0, 0, 7.26, 1.2)
            diem_xanh(-q, q, 6.66, 6.98, -.14); dai_ngang(-q - .02, q + .02, 6.55, ((0, .10, .19, T), (.43, .10, .21, T), (.53, .14, .30, T), (.67, .08, .20, G))); dat_(_mau_('odieu', lambda: phu_dieu(0, 0, 1.15, .36, T, -.02)), 0, 0, 14.24); diem_xanh(-.72, .72, 17.28, 17.58, -.05); vien(0, 17.28, 1.44, .30, 0, .06, .08, T)
    for x in [(a + b_) / 2 for a, b_ in zip(XN, XN[1:])]:          # bốn trụ đơn giữa năm cửa
        with khung(x, rm): hop(-.19, .19, -.16, .02, 14.0, 16.55, G); hop(-.24, .24, -.21, .02, 14.0, 14.22, T); dat_(_mau_('dtru', lambda: _dau_tru(.38)), 0, -.05, 16.50); hop(-.15, .15, -.13, .02, 17.12, 17.75, T); dat_(_mau_('conx', lambda: None), 0, 0, 17.15)
    with khung(0, rm):
        for x in XN: dat_(_mau_('odieu', lambda: None), x, 0, 14.24); diem_xanh(x - .64, x + .64, 17.28, 17.58, -.05); vien(x, 17.28, 1.28, .30, 0, .06, .08, T)
    A = [(-w0, 0), (-m_, 0), (-m_, rm), (m_, rm), (m_, 0), (w0, 0), (w0, sau), (-w0, sau)]                       # mặt bằng có hai gian nhô, phào chạy gãy theo
    phao(A, [(0, 12.46), (.16, 12.46), (.16, 12.54), (0, 12.54)], T); [diem_xanh(a, b_, 12.54, 12.92, y - .10) if False else None for a, b_, y in ()]
    for a, b_, y in ((-w0, -m_, 0), (-m_, m_, rm), (m_, w0, 0)):
        with khung(0, y): diem_xanh(a, b_, 12.54, 12.92, -.10); day_con(a + .1, b_ - .1, 13.10, .12, .07, .27, T, .16)
    phao(A, [(0, 12.92), (.18, 12.92), (.20, 13.08), (.30, 13.10), (.30, 13.24), (.62, 13.32), (.62, 13.50), (.74, 13.58), (.78, 13.72), (.10, 13.84), (0, 13.84)], T); phao(A, go_(13.84, .16, .10), G); phao(A, go_(16.98 + .10, .07, .12), T)
    for a, b_, y in ((-w0, -m_, 0), (-m_, m_, rm), (m_, w0, 0)):
        with khung(0, y): n = round((b_ - a) / .62); [(hop(a + (b_ - a) * (i + .5) / n - .13, a + (b_ - a) * (i + .5) / n + .13, -1.0, .02, 17.98, 18.30, G), hop(a + (b_ - a) * (i + .5) / n - .16, a + (b_ - a) * (i + .5) / n + .16, -1.04, .02, 18.30, 18.36, G)) for i in range(n)]
    for i, (g, x) in enumerate(((90, w0), (270, -w0))):
        with khung(x, sau / 2, g):
            XX = [-6.2 + 2.07 * j for j in range(7)]; mat_dung((-sau / 2, sau / 2, 12, 19.0), [WG(x_) for x_ in XX], G); [cua_kinh4(x_, .2) for x_ in XX]; [(hop(x_ - .19, x_ + .19, -.16, .02, 14.0, 16.55, G), dat_(_mau_('dtru', lambda: None), x_, -.05, 16.5)) for x_ in [-7.6] + [(p + q) / 2 for p, q in zip(XX, XX[1:])] + [7.6]]; n = 26; [hop(-8.1 + 16.2 * (j + .5) / n - .13, -8.1 + 16.2 * (j + .5) / n + .13, -1.0, .02, 17.98, 18.30, G) for j in range(n)]
    with khung(0, sau, 180): mat_dung((-w0, w0, 12, 19.0), [WG(x_) for x_ in (-6.4, -4.2, -2.1, 0, 2.1, 4.2, 6.4)], G)
    phao(A, [(0, 17.75), (.10, 17.75), (.14, 17.95), (0, 17.98)], T); phao(A, [(0, 18.36), (1.18, 18.36), (1.18, 18.66), (0, 18.66)], G); phao(A, [(1.10, 18.66), (1.24, 18.66), (1.30, 18.84), (1.30, 18.94), (0, 18.94)], T); hop(-w0 - 1.0, w0 + 1.0, .2, sau + 1.0, 18.6, 18.92, 'da_tuong')
    DM = _mau_('la_co', _la_co)
    for a, b_, y in ((-w0 - 1.0, -m_ - .6, -1.05), (-m_ - .1, m_ + .1, rm - 1.05), (m_ + .6, w0 + 1.0, -1.05)): n = max(1, round((b_ - a) / .76)); [dat_(DM, a + (b_ - a) * (i + .5) / n, y, 18.94, (1 * (b_ - a) / n / .76, 1, 1)) for i in range(n)]
    for g, x in ((90, w0 + 1.05), (270, -w0 - 1.05)):
        with khung(x, sau / 2, g): [dat_(DM, -8.7 + .76 * (i + .5), 0, 18.94) for i in range(23)]
    for s in (-1, 1): [dat_(_mau_(f'goc_{e}', lambda: _canh_goc(e)), x, -1.12, 18.94, k_) for x, e, k_ in ((s * (w0 + 1.0), s, 1.0), (s * (m_ + .55), -s, 1.12))]
    # ---- vòm sảnh
    with khung(0, rm):
        zc, r = 7.10, 3.45; vanh_dung(0, zc, r, 4.05, -.10, .02, G, 0, 180, 48); vanh_dung(0, zc, r + .04, r + .10, -.15, .0, T, 0, 180, 48); vanh_dung(0, zc, 4.05, 4.35, -.18, .02, G, 0, 180, 48); vanh_dung(0, zc, 4.35, 4.42, -.24, .02, T, 0, 180, 48); [hop(*sorted((s * r, s * 4.42)), -.12, .02, 2.05, zc, G) for s in (-1, 1)]
        for i in range(53): a = PI * (i + .5) / 53; bau(4.20 * C_(a), -.22, zc + 4.20 * S_(a), .085, .08, .10, T, 8, 5); b = PI * i / 53; i and la_(4.30 * C_(b), zc + 4.30 * S_(b), .24, .10, b + PI, -.19)
        for s in (-1, 1): hop(*sorted((s * 3.40, s * 4.50)), -.26, .05, 6.98, 7.12, T); ranh_da(*sorted((s * 3.46, s * m_)), 2.35, 6.55); hop(*sorted((s * 3.46, s * m_)), -.10, .02, .9, 2.02, B); [hop(*sorted((s * 3.46, s * m_)), -.14, .02, z, z + .09, T) for z in (1.55, 1.98)]; diem_xanh(*sorted((s * 3.46, s * m_)), 6.66, 6.92, -.10); hop(*sorted((s * 3.46, s * m_)), -.16, .02, 6.55, 6.66, T)
        R = random.Random(8); XT, ZT = 4.42, 12.25                    # hai mảng phù điêu góc vòm
        for s in (-1, 1):
            P = [(s * XT, zc + 1.0), (s * XT, ZT), (s * .9, ZT)] + [(4.46 * C_(a), zc + 4.46 * S_(a)) for a in [(PI / 2 - s * (PI / 2 - math.radians(g))) for g in range(78, 11, -5)]]; P = [(x, z) for x, z in P if z <= ZT + .001]; tam(P, [], -.05, T); hop(*sorted((s * XT, s * (XT - .10))), -.12, .02, zc + 1.0, ZT, T); hop(*sorted((s * 1.2, s * XT)), -.12, .02, ZT - .08, ZT + .02, T)
            with khung(s * 3.62, 0, 0, 11.35): _mat_nguoi(0, -.12, .02, .62); [la_(.36 * C_(a), .36 * S_(a), .34, .20, a, -.10) for a in [2 * PI * i / 14 for i in range(14)]]
            trong = lambda x, z, k: abs(x) < XT - k and z < ZT - k and math.hypot(x, z - zc) > 4.50 + k and z > zc + 1.2 and math.hypot(abs(x) - 3.62, z - 11.35) > .62 + k * .6
            CU = []
            for _ in range(900):
                k = (.30, .22, .15)[min(2, _ // 220)]; x, z = R.uniform(1.0, 4.4), R.uniform(8.2, 12.2)
                if trong(x, z, k * .8) and all(math.hypot(x - a, z - b_) > (k + c_) * .80 for a, b_, c_ in CU): CU.append((x, z, k)); cuon(s * x, z, k, T, s * R.choice((-1, 1)), R.uniform(0, 6), -.08); [la_(s * x + k * .8 * C_(g), z + k * .8 * S_(g), k * 1.2, k * .62, g + .7, -.06) for g in [R.uniform(0, 1) + 2 * PI * i / 5 for i in range(5)] if trong(abs(s * x + k * 1.5 * C_(g + .4)), z + k * 1.5 * S_(g + .4), .02)]
        with khung(0, 0, 0, 11.75):                 # đầu thần Mercury: mũ có cánh, vỏ sò, cành lá hai bên
            _mat_nguoi(0, -.42, 0, 1.12); tien(0, -.40, [(.40, .30), (.42, .42), (.33, .64), (.14, .82), (.04, .90)], T, 16); [_canh_chim(s * .28, -.46, .42, .85, s) for s in (-1, 1)]; ban([(-.40, .85), (.40, .85), (.44, 1.10), (.34, 1.42), (0, 1.66), (-.34, 1.42), (-.44, 1.10)], -.34, -.08, T); [la_(0, .85, .74, .17, PI / 2 + .28 * i, -.32) for i in range(-3, 4)]; [cuon(s * .24, .98, .18, T, s, 2, -.36) for s in (-1, 1)]
            for s in (-1, 1):
                ong([(s * .5, -.18, -.1), (s * 1.2, -.16, .30), (s * 2.15, -.14, .72)], .05, .02, T, 6); [la_(s * (.6 + .15 * i), -.05 + .075 * i + R.uniform(-.02, .02), .46 - .012 * i, .19, (g if s > 0 else PI - g), -.16) for i in range(11) for g in (R.uniform(.9, 1.3), R.uniform(-.5, -.1), .42)]
                cuon(s * .82, -.20, .30, T, s, 2.0, -.24); cuon(s * 1.05, -.52, .22, T, -s, .6, -.20); chum(s * .62, .10, .22, 14, R, -.32); chum(s * .70, -.52, .24, 14, R, -.26); [la_(s * (.45 + .10 * i), -.55 - .04 * i, .42, .20, -PI / 2 + s * (.2 + .22 * i), -.16) for i in range(6)]
            [bau(.44 * C_(a), -.40, -.42 + .30 * S_(a), .085, .08, .09, T, 8, 5) for a in [PI + PI * i / 8 for i in range(9)]]; [la_(.14 * i, -.70, .40, .17, -PI / 2 + .12 * i, -.24) for i in range(-3, 4)]
        # lưới sắt, chữ, đồng hồ, dầm đinh tán
        y = .55; h_ = lambda x, k=0: zc + math.sqrt(max(.01, (3.42 - k) ** 2 - x * x)); X = [-3.24 + .27 * i for i in range(25)]; [hop(x - .022, x + .022, y, y + .05, 6.45, h_(x), T) for x in X]; vanh_dung(0, zc, 3.30, 3.45, y - .05, y + .12, T, 0, 180, 40)
        for s in (-1, 1): hop(s * 1.22 - .09, s * 1.22 + .09, y - .10, y + .10, .9, h_(1.22), T); hop(s * 1.22 - .15, s * 1.22 + .15, y - .16, y + .14, 9.75, 9.9, T)
        for x in X:
            if abs(x) > 1.35: tien(x, y - .02, [(.02, 7.35), (.055, 7.42), (.02, 7.52)], T, 6); S = [(x + (.075 if i % 2 == 0 else .032) * S_(PI / 5 * i), 7.60 + (.075 if i % 2 == 0 else .032) * C_(PI / 5 * i)) for i in range(10)]; tam(S, [], y - .04, 'bd_kim'); [cuon(x + e * .068, 6.95, .065, T, e, 1.6, y - .02) for e in (-1, 1)]
        [hop(*sorted((s * 1.22, s * 3.3)), y - .03, y + .06, z, z + .05, T) for s in (-1, 1) for z in (6.62, 7.22)]
        hop(-3.45, 3.45, y - .14, y + .16, 5.92, 6.50, T); [hop(-3.45, 3.45, y - .20, y + .16, z, z + .08, T) for z in (5.88, 6.46)]; [vanh_dung(s * (1.62 + .50 * i), 6.21, .0, .165, y - .19, y - .1, 'bd_kim', n=18) for s in (-1, 1) for i in range(4)]; chu('1886 • 1891', 0, y - .15, 6.20, .30, 'bd_chan', .012)
        hop(-3.45, 3.45, y + .02, y + .06, 5.05, 5.92, 'chop_dam'); [vien(x, 5.05, 1.95, .74, .35, .07, .04 - y, 'chop') if False else [hop(x - .98, x + .98, y - .04, y + .08, z, z + .07, 'chop') for z in (5.02, 5.80)] for x in (-2.32, 0, 2.32)]
        for s in (-1, 1): [hop(s * e - .05, s * e + .05, y - .05, y + .08, .9, 5.1, 'chop') for e in (1.36, 3.38)]; hop(s * 2.35 - .04, s * 2.35 + .04, y - .02, y + .05, .9, 5.1, 'chop') if 0 else None
        def canh_cua(x, g):
            with khung(x, y + .05, g): [hop(0, 1.0, -.03, .03, z, z + .09, 'chop') for z in (.92, 2.1, 4.9)]; [hop(e, e + .06, -.03, .03, .92, 5.0, 'chop') for e in (0, .94)]; [hop(.1 + .12 * i, .125 + .12 * i, -.012, .012, 2.1, 4.9, 'chop') for i in range(7)]; hop(.05, .95, -.01, .01, 1.0, 2.1, 'chop')
        [canh_cua(x, g) for x, g in ((-3.32, 82), (-1.40, 98), (1.40, 82), (3.32, 98))]
        gio, zd = y - .30, 8.10; vanh_dung(0, zd, .98, 1.13, gio - .16, gio + .06, 'bd_xanh', n=48); vanh_dung(0, zd, .0, .99, gio - .04, gio + .02, 'bd_mat', n=48)
        [thanh((r0 * S_(g), gio - .05, zd + r0 * C_(g)), (.90 * S_(g), gio - .05, zd + .90 * C_(g)), .075 if i % 5 == 0 else .018, .015, 'den_nhua') for i in range(60) for g in [PI * i / 30] for r0 in [.66 if i % 5 == 0 else .82]]; [thanh((-l * .22 * S_(g), gio - .075, zd - l * .22 * C_(g)), (l * S_(g), gio - .075, zd + l * C_(g)), w, .02, 'den_nhua') for g, l, w in ((math.radians(98), .52, .10), (math.radians(138), .78, .07))]; bau(0, gio - .08, zd, .07, .04, .07, 'den_nhua', 10, 5)
        def cong(t, rr, co, m, g0, g1, day):
            for i, c_ in enumerate(t):
                if c_ == ' ': continue
                a = math.radians(g0 + (g1 - g0) * i / (len(t) - 1)); K_.KH.append(K_.KH[-1] @ Matrix.Translation((rr * S_(a), gio, zc + .55 + rr * C_(a))) @ Matrix.Rotation(a, 4, 'Y')); chu(c_, 0, 0, 0, co, m, day, phong='BeVietnamPro-SemiBold.ttf'); K_.KH.pop()
        cong('BƯU ĐIỆN', 2.22, .92, 'bd_lam', -46, 46, .05); cong('THÀNH PHỐ HỒ CHÍ MINH', 1.70, .235, 'bd_do', -47, 47, .02)
        # sảnh nhìn qua cửa
        hop(-3.45, 3.45, 1.1, 12, .80, .88, 'lat_san'); [hop(*sorted((s * 3.45, s * 3.6)), 1.1, 12, .9, 11, G) for s in (-1, 1)]; hop(-3.6, 3.6, 12, 12.1, .9, 11, G); hop(-3.6, 3.6, 1.1, 12, 10.8, 11, T); [tru(s * 2.4, yy, .13, .9, 10.8, 'chop', 12) for s in (-1, 1) for yy in (4.5, 8.5)]
        # mái hiên sắt treo
        V = [(-3.95, -3.3, 5.05), (3.95, -3.3, 5.05), (3.55, .3, 5.55), (-3.55, .3, 5.55)]; khoi(V + [(a, b_, c_ + .09) for a, b_, c_ in V], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], 'dong_xanh'); hop(-4.0, 4.0, -3.38, -3.28, 4.88, 5.24, T); [thanh((s * 4.0, -3.33, 5.06), (s * 3.6, .1, 5.55), .08, .34, T) for s in (-1, 1)]; [bau(-3.9 + .26 * i, -3.39, z, .022, .015, .022, 'thep_t', 6, 4) for i in range(31) for z in (4.93, 5.19)]
        for x in (-3.5, -1.22, 1.22, 3.5): ong([(x, .3, 3.9), (x, -.5, 4.3), (x, -1.7, 4.75), (x, -3.2, 4.95)], .05, .03, T, 8); ong([(x, .3, 5.4), (x, -3.2, 5.0)], .035, .035, T, 6); [cuon(x, 4.75 + .06 * i, .20 - .04 * i, T, 1, 0, -.35 - .7 * i) for i in range(3)]; ong([(x, .3, 8.0 if abs(x) > 2 else 9.6), (x, -3.0, 5.2)], .018, .018, 'thep_t', 5)
    for s in (-1, 1): hop(s * 4.0 - .28, s * 4.0 + .28, rm - .08, rm, 2.75, 3.05, 'bd_kim')
    # mái chóp, lồng thông gió, cột cờ, tháp ăng ten phía sau
    r1, r2 = mai_hoi(-w0 + .4, w0 - .4, .6, sau - .2, 18.95, 3.3, 'bd_ngoi', .2, 7.0); xm, ym = 0, sau / 2; hop(-1.3, 1.3, ym - 1.1, ym + 1.1, 21.6, 22.6, G); mai_hoi(-1.4, 1.4, ym - 1.2, ym + 1.2, 22.6, .9, 'bd_ngoi', .3, 1.0)
    ong([(0, 1.0, 18.9), (0, 1.0, 25.6)], .05, .03, 'thep_tr', 8); sao_co(0, 1.0, 25.4, 2.4)
    H, y0 = 46.0, 24.0; q = lambda z: 1.75 * (1 - (z - 12) / (H - 12)) + .42; n = 15; Z = [12 + (H - 12) * (1 - (1 - i / n) ** 1.15) for i in range(n + 1)]
    for i in range(n):
        a, b_ = q(Z[i]), q(Z[i + 1]); mm = 'thep_do' if (i // 2) % 2 == 0 else 'thep_tr'; g4 = ((-1, -1), (1, -1), (1, 1), (-1, 1))
        for j in range(4): (u, v), (p, t) = g4[j], g4[(j + 1) % 4]; thanh((u * a, y0 + v * a, Z[i]), (u * b_, y0 + v * b_, Z[i + 1]), .13, .13, mm); thanh((u * a, y0 + v * a, Z[i]), (p * b_, y0 + t * b_, Z[i + 1]), .06, .06, mm); thanh((p * a, y0 + t * a, Z[i]), (u * b_, y0 + v * b_, Z[i + 1]), .06, .06, mm); thanh((u * a, y0 + v * a, Z[i]), (p * a, y0 + t * a, Z[i]), .07, .07, mm)
    for z, g in ((27, 40), (31, 200), (36, 120), (41, 300), (43, 30)): a = math.radians(g); tien(1.6 * C_(a), y0 + 1.6 * S_(a), [(.55, z), (.6, z + .12), (.55, z + .24)], 'thep_tr', 14)
    ong([(0, y0, H), (0, y0, H + 5)], .05, .02, 'thep_do', 6)
    bac_thang(-w0 + .5, w0 - .5, -.25, 6, .9, 'da_hoa', .36, .10); hop(-m_, m_, -.25, rm + .6, 0, .9, 'da_hoa')
    lt(cn_(-19, 19, 16.4, 47), 0, 12.5, G); mai_hoi(-19, 19, 16.6, 47, 12.6, 4.6, 'bd_ngoi'); lt(cn_(-21.5, 21.5, 47, 58.4), 0, 11.5, G); mai_hoi(-21.5, 21.5, 47, 58.4, 11.6, 4.0, 'bd_ngoi'); [hop(*sorted((s * (w0 + .3), s * (w1 - .7))), 2.2, sau - .8, .1, 12.4, 'toi_') for s in (-1, 1)]
def san_buu_dien():
    """Sân trước: đá viên sẫm lát cung, tường thấp sơn vàng cong ra, rào sắt xanh, hai trụ cổng có lồng đèn, đèn năm bóng, cau vua, cụm tượng đồng."""
    from canh_quan import khom_hoa, bui_xen; from cay_viet import cay
    M.update(da_vien=gach_lat('da_vien', (.075, .070, .068), (.12, .112, .106), (.040, .037, .034), .16, .11, .8, .5)); M['da_vien']['be_mat'] = 'gach'
    lt(cn_(-40, 40, -30, 1), -.15, .05, 'da_vien'); hop(-40, 40, -3.4, 1.0, .0, .12, 'da_hoa')
    for s in (-1, 1):
        P = [(s * 11.2, -5.4), (s * 14.5, -7.6), (s * 20, -9.4), (s * 27, -10.4), (s * 34, -10.6), (s * 34, -.2), (s * 11.2, -.2)]; lt(P, 0, .42, 'co'); W = P[:5]
        for a, b_ in zip(W, W[1:]):
            thanh((*a, .45), (*b_, .45), .30, .90, G); thanh((*a, .93), (*b_, .93), .40, .08, G); L = math.dist(a, b_); n = int(L / .15)
            for t in range(n): x, y = a[0] + (b_[0] - a[0]) * t / n, a[1] + (b_[1] - a[1]) * t / n; tru(x, y, .013, .95, 1.72, 'chop', 5); bau(x, y, 1.75, .022, .022, .05, 'chop', 5, 3)
            [thanh((*a, z), (*b_, z), .04, .04, 'chop') for z in (1.08, 1.60)]
        x, y = s * 11.2, -5.4                      # trụ cổng: bệ, thân ô nổi, mũ, lồng đèn
        for w, z0, z1, m in ((.62, 0, .50, G), (.66, .50, .60, T), (.50, .60, 2.35, G), (.56, 2.35, 2.45, T), (.68, 2.45, 2.60, G), (.74, 2.60, 2.70, T), (.52, 2.70, 2.86, G)): hop(x - w, x + w, y - w, y + w, z0, z1, m)
        for g in range(4):
            with khung(x, y, 90 * g): vien(0, .85, .58, 1.2, 0, .05, .54, T) if False else [hop(a, b_, -.53, -.49, c_, d, T) for a, b_, c_, d in ((-.34, .34, .80, .85), (-.34, .34, 2.10, 2.15), (-.34, -.29, .8, 2.15), (.29, .34, .8, 2.15))]
        tien(x, y, [(.10, 2.86), (.13, 2.95), (.05, 3.02), (.05, 3.18), (.15, 3.24)], 'gang', 10); tien(x, y, [(.13, 3.24), (.21, 3.72)], 'den', 6); [thanh((x + .13 * C_(a), y + .13 * S_(a), 3.24), (x + .22 * C_(a), y + .22 * S_(a), 3.74), .025, .025, 'gang') for a in [PI * i / 3 for i in range(6)]]; tien(x, y, [(.26, 3.72), (.20, 3.80), (.05, 3.96), (.07, 4.02), (.01, 4.12)], 'gang', 6)
        X, Y = s * 14.6, -10.6                     # đèn năm bóng đứng ngoài sân
        tien(X, Y, [(.26, 0), (.26, .30), (.17, .42), (.19, .85), (.09, 1.0), (.065, 1.5), (.05, 3.7), (.09, 3.76), (.045, 3.85), (.045, 4.35)], 'dong_nau', 12); bau(X, Y, 4.52, .19, .19, .19, 'den', 14, 9)
        for i in range(4): a = PI / 4 + PI / 2 * i; u, v = X + .62 * C_(a), Y + .62 * S_(a); ong([(X, Y, 3.45), (X + .30 * C_(a), Y + .30 * S_(a), 3.30), (X + .56 * C_(a), Y + .56 * S_(a), 3.52), (u, v, 3.72)], .03, .025, 'dong_nau', 7); bau(u, v, 3.90, .18, .18, .18, 'den', 14, 9)
        for i, (px, py, q) in enumerate(((20.5, -4.6, .62), (22.6, -3.4, .70), (24.2, -5.2, .58), (28.2, -4.2, .66), (30.4, -5.6, .60), (32.0, -3.4, .68))): cay('cau_kieng', s * px, py, q, .4, 50 * i)
        for px, r, h in ((16.6, .95, 2.9), (12.6, .55, 1.5)): bau(s * px, -4.6 if px > 14 else -3.2, .4 + h / 2, r, r, h / 2, 'la_xen', 24, 14) if 'la_xen' in M else bui_xen(s * px, -4.2, 1.5)
        [bui_xen(s * q, -8.2 - .10 * (q - 16), .8) for q in (17.5, 19.5, 22, 25, 28, 31)]; [khom_hoa(s * (13.2 + 1.2 * i), -5.4 - .18 * i, 'hong', .7, .42) for i in range(10)]
        for i in range(2): q = s * (8.3 + 1.0 * i); tien(q, -2.9 - .3 * i, [(.42, .12), (.46, .2), (.40, .3), (.46, .62), (.52, .66)], 'da_hoa', 16); bui_xen(q, -2.9 - .3 * i, .62)
    # cụm tượng đồng ngành bưu điện, đầu phải (dáng khái quát, chưa đo chi tiết)
    tien(29.6, -7.4, [(1.7, .4), (1.7, .75), (1.35, .8), (1.3, 1.6), (1.45, 1.7)], 'da_do', 24); tuong_nguoi(29.2, -7.4, 1.7, 2.6, 'dong_nau', 'do'); tuong_nguoi(30.2, -7.1, 1.7, 2.3, 'dong_nau', 'xuoi')
def cn_(x0, x1, y0, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

# --- sinh khí trước bưu điện -------------------------------------------------------------------
def bo_cau(x, y, goc=0, z=.05, kieu=0):
    """Chim bồ câu: kieu 0 đứng ngẩng, 1 cúi mổ, 2 đang bay."""
    M.get('cau_xam') or M.update(cau_xam=vl('cau_xam', (.20, .22, .26), .6), cau_co=vl('cau_co', (.05, .11, .10), .35), cau_chan=vl('cau_chan', (.45, .12, .08), .6))
    def than(m, P, k=12):
        """Khối thon theo các vòng (x, z, nửa ngang, nửa cao)."""
        V = [(x, a * math.cos(2 * PI * t / k), z + h * math.sin(2 * PI * t / k)) for x, z, a, h in P for t in range(k)]; n = len(P)
        return luoi_(m, V, [(i * k + t, i * k + (t + 1) % k, (i + 1) * k + (t + 1) % k, (i + 1) * k + t) for i in range(n - 1) for t in range(k)] + [tuple(range(k))[::-1], tuple((n - 1) * k + t for t in range(k))])
    def f():
        if kieu == 2:
            canh = [luoi_('cau_xam', [(.07, e * .04, .03), (.10, e * .17, .10), (.03, e * .33, .17), (-.05, e * .19, .10), (-.07, e * .04, .03), (.07, e * .04, .018), (.10, e * .17, .09), (.03, e * .33, .165), (-.05, e * .19, .09), (-.07, e * .04, .018)], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5)] + [(q, (q + 1) % 5, (q + 1) % 5 + 5, q + 5) for q in range(5)]) for e in (-1, 1)]
            return [than('cau_xam', [(-.24, .0, .060, .004), (-.15, .0, .032, .012), (-.07, .0, .048, .042), (.03, .0, .056, .052), (.09, .01, .040, .040)]), than('cau_co', [(.088, .01, .040, .040), (.125, .022, .026, .027)]), than('cau_xam', [(.123, .022, .025, .026), (.15, .028, .026, .026), (.172, .024, .013, .013), (.195, .018, .003, .003)])] + canh
        dz = -.075 if kieu == 1 else .085; h = .125; q = .02 if kieu == 1 else 0
        return [than('cau_xam', [(-.21, h - .045, .030, .004), (-.13, h - .025, .030, .012), (-.07, h - .005, .050, .040), (0, h, .060, .054), (.06, h + .008, .050, .050), (.09, h + .02, .036, .040)]), than('cau_co', [(.085, h + .018, .036, .040), (.105 + q, h + dz * .5 + .01, .027, .030), (.115 + 2 * q, h + dz * .85, .022, .024)]), than('cau_xam', [(.095 + 2 * q, h + dz, .012, .014), (.115 + 2 * q, h + dz + .004, .023, .025), (.138 + 2 * q, h + dz, .018, .018), (.150 + 2 * q, h + dz - .004, .007, .007), (.170 + 2 * q, h + dz - .012, .002, .002)])] + [tt('cau_chan', (.005, e * .024, 0), (0, e * .024, h - .04), .008, 0, 6) for e in (-1, 1)] + [tt('cau_chan', (-.02, e * .024, .004), (.035, e * .024, .004), .008, 0, 6) for e in (-1, 1)]
    t = f'bo_cau_{kieu}'; return dat(mau(t, f() if t not in K_._MAU else []), x, y, z, goc)
def xe_dua(x, y, goc=0, z=.05):
    """Xe đẩy bán dừa tươi: thùng inox, mái dù, rổ dừa xanh. Dáng chung, không theo xe thật nào."""
    M.get('dua_xanh') or M.update(dua_xanh=vl('dua_xanh', (.12, .26, .05), .5), du_vai=vl('du_vai', (.62, .10, .07), .85), du_vai2=vl('du_vai2', (.80, .76, .66), .85))
    R = random.Random(3)
    with khung(x, y, goc, z):
        hop(-.62, .62, -.34, .34, .42, .95, 'thep_t' if 'thep_t' in M else 'gang'); hop(-.68, .68, -.40, .40, .95, .99, T); [thanh((s * .56, e * .30, .10), (s * .56, e * .30, .45), .04, .04, 'gang') for s in (-1, 1) for e in (-1, 1)]
        for s in (-1, 1):
            with khung(s * .45, 0, 90, .26): tien_ngang = [thanh((-.38, .24 * C_(a), .24 * S_(a)), (-.38, .24 * C_(b_), .24 * S_(b_)), .04, .04, 'gang') for a, b_ in [(2 * PI * i / 20, 2 * PI * (i + 1) / 20) for i in range(20)]]
        for i in range(17): a = i % 6; bau(-.50 + .19 * a, (-.24, 0, .24)[i // 6], 1.09 + R.uniform(-.01, .02), .095, .095, .115, 'dua_xanh', 12, 8)
        thanh((.0, .36, .5), (.0, .36, 2.35), .04, .04, 'gang', 8)
        n = 16; V = [(0, .1, 2.62)] + [(1.15 * C_(2 * PI * i / n), .1 + 1.15 * S_(2 * PI * i / n), 2.20 - .05 * (i % 2)) for i in range(n)]
        for q in range(2): F = [f for i in range(n) if (i // 2) % 2 == q for f in ((0, 1 + i, 1 + (i + 1) % n), (0, 1 + (i + 1) % n, 1 + i))]; khoi(V, [f for f in F if 1][0::2], ('du_vai', 'du_vai2')[q])
def gia_buu_thiep(x, y, goc=0, z=.05):
    """Giá xoay bưu thiếp của người bán hàng lưu niệm; hình trên thiếp là mảng màu, không chép ảnh thật."""
    R = random.Random(8); C = ('buu_1', 'buu_2', 'buu_3', 'buu_4')
    M.get('buu_1') or M.update({n: vl(n, c, .5) for n, c in zip(C, ((.62, .30, .10), (.10, .28, .42), (.70, .62, .45), (.16, .34, .14)))})
    with khung(x, y, goc, z):
        tru(0, 0, .24, 0, .03, 'gang', 16); tru(0, 0, .018, 0, 1.75, 'gang', 8)
        for g in range(4):
            with khung(0, 0, 90 * g):
                for j in range(6):
                    for i in range(2): hop(-.155 + .16 * i, -.01 + .16 * i, -.19, -.185, .55 + .19 * j, .72 + .19 * j, T); hop(-.148 + .16 * i, -.017 + .16 * i, -.194, -.190, .557 + .19 * j, .713 + .19 * j, R.choice(C))
def nguoi_buu_dien():
    """Buổi sáng trước bưu điện: khách xem bưu thiếp, trẻ con đuổi bồ câu, xích lô chờ khách, xe dừa, bãi xe máy."""
    from xep_nguoi import nguoi; from xe_hai_banh import xich_lo, bai_xe, xe_ga; from xe_may import xe; from san_bay_song import nhom_khach
    R = random.Random(21); z = .05
    # tiền cảnh: hai cháu chạy vào đàn bồ câu, ông bà đứng nhìn
    nguoi('hk07', -8.2, -20.9, 108, z); nguoi('hk08', -6.3, -22.2, 62, z); nguoi('hk05', -10.6, -18.4, 48, z); nguoi('hk06', -11.4, -18.0, 54, z)
    for i in range(34): a = R.uniform(0, 2 * PI); r = R.uniform(.5, 3.0); bo_cau(-4.0 + r * 1.3 * C_(a), -20.6 + r * .8 * S_(a), R.uniform(0, 360), z, R.choice((0, 1, 1, 0)))
    for i in range(13): bo_cau(-4.5 + R.uniform(-2, 6), -19.0 + R.uniform(-1.5, 4), R.uniform(-30, 60), R.uniform(1.0, 5.6), 2)
    # người bán bưu thiếp và khách
    gia_buu_thiep(4.6, -15.8, 20); nguoi('hk10', 5.6, -15.5, 300, z); nguoi('hk04', 3.8, -16.4, 130, z); nguoi('hk12', 3.4, -15.5, 80, z)
    xe_dua(12.4, -16.6, 12); nguoi('hk03', 12.4, -15.5, 0, z); nguoi('hk09', 11.4, -17.8, 160, z); nguoi('hk11', 13.6, -17.9, 200, z)
    # xích lô, xe máy
    for i in range(4): xich_lo(-15.6 + 0 * i + 17.6 + 3.1 * i + 13, -21.0 - .15 * i, 200, z)
    bai_xe(16.6, -12.6, .72, -.06, 17, 92, z); bai_xe(-20.4, -12.0, .72, .02, 7, 88, z, 5)
    nguoi('hk09', 16.4, -19.6, 120, z); nguoi('hk06', 17.3, -19.9, 250, z)
    # khách ra vào cửa chính và rải quanh sân
    for x, y, n, d in ((-1.2, -9.2, 3, 178), (1.7, -11.2, 2, 4), (3.2, -8.2, 2, 182), (-4.4, -11.5, 4, 150), (7.6, -11.8, 3, 215), (-10.6, -10.4, 2, 95), (10.0, -12.2, 2, 20), (0.6, -13.6, 2, 172), (21, -16.2, 3, 90), (26, -18.6, 2, 268), (31, -15.4, 3, 88), (-13, -13.6, 2, 95)): nhom_khach(x, y, z, n, None, d, True)
    for x, y, n in ((-7.0, -11.4, 3), (6.4, -9.6, 3), (9.0, -14.8, 2), (-2.6, -12.8, 2), (19, -14.8, 3), (24, -13.4, 2), (28.4, -20.4, 3)): nhom_khach(x, y, z, n, None, None, True)
    nguoi('c', -3.6, -8.6, 10, z); nguoi('s', -2.9, -8.5, -10, z)          # hai cô áo dài chụp ảnh kỷ niệm trước cửa
    nguoi('hk11', -3.3, -10.9, 180, z)
    xe('con', 34, -25.5, 90, .05, 'trang'); xe('con', 24, -27.5, 270, .05, 'den')
