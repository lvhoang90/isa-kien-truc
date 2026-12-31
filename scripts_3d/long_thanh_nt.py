"""Nội thất sảnh đi tầng 3 nhà ga T1 Long Thành, dựng theo ảnh chụp tháng 7 đến tháng 11 năm 2026 (VnExpress, Dân trí, Tuổi Trẻ, Tạp chí Hàng không).
Theo ảnh thật: trần nhôm hoa sen mắt lưới hình thoi có lam lấy sáng, vành trần trắng cong tụ về nhụy sen, trần nan nhôm với rãnh đèn tối, cột thép bọc nhôm hai cột chẻ bốn nhánh,
đảo thủ tục bo góc với băng LED đen và miệng gió tròn, quầy trắng chân vàng cát, kiosk trắng đen, trụ gió trắng, lan can kính, khoảng thông tầng có vườn, tường kính cột ống cong.
Kích thước ước lượng theo ảnh, chưa đối chiếu bản vẽ. Mặt sàn tầng 3 là cao độ 0; +y là hướng vào khu an ninh."""
import nen3d as K_
from bieu_tuong_lt import *
from bieu_tuong_lt import _tam, _nt
A_ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'ga_bay')
FY, D_, NH = 118, 101, 12.4                        # nhụy sen: y, bán kính vành phía trước, cao độ
gocd = lambda t: math.radians(t)
zt = lambda r: NH + 15.0 * (max(r, .01) / 105) ** .55                       # mặt trần hoa sen, tròn xoay quanh nhụy
xy = lambda r, t: (r * S_(gocd(t)), FY - r * C_(gocd(t)))
def R_(t):                                         # vành trần: hình giọt nước, mũi nhọn tại nhụy
    a = abs(t); return max(1.6, D_ * max(0, C_(gocd(a * 90 / 84))) ** .8) if a < 84 else 1.6
def vat_lieu_nt():
    from be_mat import Lop
    M.update(khung_sen=vl('khung_sen', (.74, .74, .72), .42), lam_sen=vl('lam_sen', (.84, .84, .81), .45), tran_nan=vl('tran_nan', (.56, .56, .55), .40, .25), ranh_den=vl('ranh_den', (.018, .018, .020), .5), khe_tran=vl('khe_tran', (.22, .22, .22), .7), vanh_tran=vl('vanh_tran', (.80, .80, .78), .30),
             cot_nhom=vl('cot_nhom', (.60, .61, .62), .28, .80), san_nt=nhieu('san_nt', (.25, .205, .185), (.33, .28, .255), 2.2, .05), quay_trang=vl('quay_trang', (.83, .83, .81), .16), chan_cat=vl('chan_cat', (.52, .40, .25), .42), led_den=vl('led_den', (.010, .011, .013), .12), dai_xam=vl('dai_xam', (.075, .098, .115), .38),
             kinh_nt=K_.kinh('kinh_nt', (.90, .965, .945), .05), kinh_mo=vl('kinh_mo', (.42, .56, .52), .32), go_ga=vl('go_ga', (.47, .27, .135), .38), tuong_nt=vl('tuong_nt', (.70, .66, .58), .7), trang_mb=vl('trang_mb', (.82, .82, .80), .3), den_ga=K_.phat('den_ga', (1, .93, .82), 9), den_nen=K_.phat('den_nen', (1, .88, .72), 3.2), sang_mai=K_.phat('sang_mai', (.86, .94, 1), 4.5), bang_tai=vl('bang_tai', (.025, .025, .027), .75), inox_nt=vl('inox_nt', (.68, .69, .70), .20, 1), day_do=vl('day_do', (.06, .10, .22), .7), nhua_den=vl('nhua_den', (.02, .02, .022), .38), xanh_ghe=vl('xanh_ghe', (.05, .085, .12), .45), da_vuon=nhieu('da_vuon', (.30, .29, .27), (.40, .385, .36), 3, .7), nuoc_nt=vl('nuoc_nt', (.02, .10, .11), .04))
    for k in ('khung_sen', 'lam_sen', 'vanh_tran', 'ranh_den', 'san_nt', 'led_den', 'kinh_mo', 'sang_mai', 'den_ga', 'den_nen', 'tran_nan', 'cot_nhom', 'quay_trang'): M[k]['be_mat'] = 'khong'
    _tam(M['san_nt'], 1.2, .9, .10, .05); M['kinh_nt']['be_mat'] = 'kinh'
    s = Lop(M['tran_nan']); v = s.n('VectorMath', operation='DISTANCE'); s.K(s.P, v.inputs[0]); v.inputs[1].default_value = (0, FY, 18); q = s.mr(s.t('PINGPONG', v.outputs['Value'], .15), 0, .022); s.dam(s.mr(q, 0, 1, .30, 1)); s.loi(q, .02, .8)          # nan nhôm bản 30 cm
    for k in ('isa0', 'isa1', 'isa2', 'isa3', 'isa4', 'fast0', 'fa1', 'adh0', 'ad1', 'chung0', 'chung1', 'gio_bay', 'kiosk', 'cd_an_ninh', 'cd_trai', 'cd_phai'): K_.anh_sang('ga_' + k, os.path.join(A_, k + '.png'), 1.5, .2); M['ga_' + k]['be_mat'] = 'khong'
# ---------------- trần
N_, QQ, R0, DT = 31, 1.127, 2.2, 12.0
def tran_sen():
    """Lưới cánh sen: hai họ đường cong tỏa từ nhụy. Ô mở có mép bo và lam ngang; ngoài mũi cánh là tấm nhôm kín ghép tam giác."""
    P = lambda i, c, z=0: (lambda r, t: (*xy(r, t), zt(r) + z))(R0 * QQ ** i, c * DT)
    o_vuong = [(lambda a: (C_(a) / max(abs(C_(a)), abs(S_(a))), S_(a) / max(abs(C_(a)), abs(S_(a)))))(2 * PI * k / 32 + PI / 4) for k in range(32)]; o_bo = [(lambda a: (lambda e: (.915 * C_(a) / e, .915 * S_(a) / e))((abs(C_(a)) ** 5 + abs(S_(a)) ** 5) ** .2))(2 * PI * k / 32 + PI / 4) for k in range(32)]
    tien(0, FY, [(.4, NH - .5), (1.7, NH - .25), (2.5, zt(2.3) - .02), (2.5, zt(2.3) + .4)], 'vanh_tran', 40); bau(0, FY, NH - .5, .34, .34, .12, 'den_ga', 20, 8); so = 0
    for i in range(1, N_ + 9):
        for h in range(-16, 17):
            if (i + h) % 2: continue
            c = h / 2; r = R0 * QQ ** i
            if r > R_(c * DT) + r * .16: continue
            pt = lambda u, v, z=0: P(i + (u + v) / 2, c + (u - v) / 4, z); mo = i + 1 <= N_ - 2 * min(abs(c - 3 * k) for k in range(-3, 4))
            if not mo:
                A = [pt(*q) for q in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; g = [pt(u, v) for v in (-1, 0, 1) for u in (-1, 0, 1)]; khoi(g, [(j * 3 + k, j * 3 + 3 + k, j * 3 + 4 + k, j * 3 + 1 + k) for j in (0, 1) for k in (0, 1)], 'khung_sen')
                [thanh((*a[:2], a[2] - .012), (*b_[:2], b_[2] - .012), .035, .02, 'khe_tran') for a, b_ in ((A[0], A[1]), (A[0], A[3]), (A[0], A[2]), (A[1], A[3]))]; bau(A[2][0], A[2][1], A[2][2] - .06, .10, .10, .05, 'den_ga', 10, 5); continue
            so += 1; ng, tr = [pt(*q) for q in o_vuong], [pt(*q) for q in o_bo]; day_ = min(.45, .05 + r * .012); V = ng + tr + [(x, y, z + day_) for x, y, z in tr]; khoi(V, [(k, 32 + k, 32 + (k + 1) % 32, (k + 1) % 32) for k in range(32)] + [(32 + k, 64 + k, 64 + (k + 1) % 32, 32 + (k + 1) % 32) for k in range(32)], 'khung_sen')
            b0 = max(.16, min(.56, r * .017)); y0, y1 = min(p[1] for p in tr), max(p[1] for p in tr); y = math.ceil(y0 / b0) * b0
            while y < y1:                          # lam ngang bản rộng, giữ cùng nhịp giữa các ô
                X = sorted(a[0] + (b_[0] - a[0]) * (y - a[1]) / (b_[1] - a[1]) for a, b_ in zip(tr, tr[1:] + tr[:1]) if (a[1] - y) * (b_[1] - y) < 0)
                if len(X) > 1 and X[-1] - X[0] > .1: z = lambda x: zt(math.hypot(x, y - FY)) + day_ * .62; thanh((X[0] - .03, y, z(X[0])), (X[-1] + .03, y, z(X[-1])), b0 * .40, .04, 'lam_sen')
                y += b0
    return so
BX, BY0, BY1 = 128, 9.6, 166
def _bien(t):
    """Điểm trên chu vi nhà nhìn từ nhụy theo góc t và cao độ trần tại đó."""
    dx, dy = S_(gocd(t)), -C_(gocd(t)); k = min(BX / max(abs(dx), 1e-9), (BY1 - FY if dy > 0 else FY - BY0) / max(abs(dy), 1e-9)); x, y = dx * k, FY + dy * k; return x, y, 15.5 + 4.2 * max(0, min(1, (95 - y) / 85))
def zng(t, v):
    r = R_(t); x, y = xy(r, t); a = _bien(t); z0 = zt(r) - 2.1; f = v ** .8; return x + (a[0] - x) * v, y + (a[1] - y) * v, z0 + (a[2] - z0) * f + (1.1 * S_(PI * v) if r > 8 else .6 * S_(PI * v))
def tran_ngoai():
    """Vành trắng cong lồi quanh hoa sen và trần nan nhôm có rãnh đèn tỏa ra tường kính."""
    T = [-180 + 1.5 * i for i in range(241)]; n = len(T); m = 12; V = [zng(t, (j / m) ** 1.15) for t in T for j in range(m + 1)]; khoi(V, [((i) * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) * (m + 1) + j + 1, (i + 1) * (m + 1) + j)[::-1] for i in range(n - 1) for j in range(m)], 'tran_nan')
    TD = [(-.25, .5), (-.12, -.15), (.15, -.95), (.75, -1.65), (1.7, -2.05), (2.6, -2.16), (2.6, -1.9)]; k = len(TD); Tv = [-83.5 + 167 * i / 220 for i in range(221)]; V = []
    for t in Tv: r = R_(t); f = min(1, r / 9); V += [(*xy(r + a * f, t), zt(r) + z * (f if z > -1.9 or r > 9 else f)) for a, z in TD]
    khoi(V, [(i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j)[::-1] for i in range(len(Tv) - 1) for j in range(k - 1)], 'vanh_tran')
    for i in range(3, len(Tv) - 3, 4): t = Tv[i]; r = R_(t); f = min(1, r / 9); L = [(*xy(r + a * f, t), zt(r) + z * f - .012) for a, z in TD[1:6]]; [thanh(a, b_, .025, .02, 'khe_tran') for a, b_ in zip(L, L[1:])]                                        # mạch ghép vành
    for j, t in enumerate(range(-180, 180, 4)):
        r = R_(t); v0 = .03 if r > 20 else .16 if abs(t) < 90 else .30; L = [zng(t, v0 + (1 - v0) * i / 14) for i in range(15)]; [thanh((*a[:2], a[2] - .02), (*b_[:2], b_[2] - .02), .62, .06, 'ranh_den') for a, b_ in zip(L, L[1:])]
        d = math.dist(L[0], L[-1]); q = max(2, int(d / 3.2))
        for i in range(q): x, y, z = zng(t, v0 + (1 - v0) * (i + .5) / q); tien(x, y, [(.11, z - .075), (.11, z - .05)], 'den_ga', 10)
    # mái kính và giàn thép phía trên, nhìn thấy qua khe lam; ngoài phạm vi kính là mái kín
    w = lambda y: 36 * max(0, _nt([(q,) for q in (0, .24, .56, .82, .97, 1, .92, .74, .47, .20, 0)], max(0, min(1, (y + 9) / 189)))[0]); Z = 30.5
    for i in range(18):
        y = 42 + 5 * i; X = [w(y) * (j / 6 * 2 - 1) for j in range(7)]; Y = [w(y + 5) * (j / 6 * 2 - 1) for j in range(7)]
        for j in range(7): thanh((X[j], y, Z), (Y[j], y + 5, Z), .20, .20, 'trang_cau', 8); j < 6 and (thanh((X[j], y, Z), (X[j + 1], y, Z), .26, .26, 'trang_cau', 8), thanh((X[j], y, Z), (Y[j + 1], y + 5, Z), .16, .16, 'trang_cau', 8), thanh((X[j], y, Z), ((X[j] + X[j + 1]) / 2, y + 2.5, Z - 2.4), .13, .13, 'trang_cau', 8))
    for s in (-1, 1):
        L = [(w(6 * i), 6 * i) for i in range(0, 31)]; khoi([(s * a, y, Z + .3) for a, y in L] + [(s * 150, y, Z + .3) for a, y in L], [((i, i + 1, 32 + i, 31 + i) if s > 0 else (i + 1, i, 31 + i, 32 + i)) for i in range(30)], 'dai_xam')
    hop(-40, 40, 0, 43, Z + .2, Z + .4, 'dai_xam')
# ---------------- cột, sàn, vách
def cot_nt(x, y, z1, r=.72, z0=0, nhanh=False):
    """Cột tròn bọc nhôm: đế inox, tấm ốp cao 3,2 m hở khe; cột chẻ nhánh có thân trên nhỏ và bốn cánh tay đỡ trần."""
    tien(x, y, [(r * 1.10, z0), (r * 1.10, z0 + .16), (r * 1.01, z0 + .18)], 'inox_nt', 40); h = z1 * .60 if nhanh else z1; TD = []; z = z0 + .18
    while z < h: e = min(h, z + 3.2); TD += [(r, z), (r, e - .03), (r - .022, e - .03), (r - .022, e)]; z = e
    tien(x, y, TD, 'cot_nhom', 40); [thanh((x + (r + .002) * C_(a), y + (r + .002) * S_(a), z0 + .2), (x + (r + .002) * C_(a), y + (r + .002) * S_(a), h - .05), .014, .014, 'khe_tran') for a in (.4, .4 + PI / 2, .4 + PI, .4 + 1.5 * PI)]
    if nhanh:
        q = r * .66; tien(x, y, [(r, h), (r * 1.05, h + .05), (r * 1.05, h + .2), (q, h + .24), (q, z1 - 1.0), (q * .9, z1 - .5), (q * .9, zt(math.hypot(x, y - FY)))], 'cot_nhom', 36)
        for a in (.6, .6 + PI / 2, .6 + PI, .6 + 1.5 * PI): u, v = x + 3.7 * C_(a), y + 3.7 * S_(a); ong([(x + q * .7 * C_(a), y + q * .7 * S_(a), h + .7), (u, v, zt(math.hypot(u, v - FY)) - .02)], .21, .15, 'trang_cau', 14)
VX, V0, V1 = 31, 42, 74                          # khoảng thông tầng
def lan_can(P, z=0, kin=False):
    """Lan can kính cường lực kẹp chân nhôm, tay vịn inox."""
    for a, b_ in zip(P, P[1:] + (P[:1] if kin else [])):
        L = math.dist(a, b_); n = max(1, round(L / 1.5)); q = lambda f: (a[0] + (b_[0] - a[0]) * f, a[1] + (b_[1] - a[1]) * f); thanh((*a, z + 1.12), (*b_, z + 1.12), .055, .055, 'inox_nt', 12); thanh((*a, z + .06), (*b_, z + .06), .09, .13, 'inox_nt')
        for i in range(n): thanh((*q((i + .015) / n), z + .58), (*q((i + .985) / n), z + .58), .018, .96, 'kinh_nt')
def san_vach():
    for x0, x1, y0, y1 in ((-BX, BX, BY0, V0), (-BX, BX, V1, 128), (-BX, -VX, V0, V1), (VX, BX, V0, V1)): hop(x0, x1, y0, y1, -.55, 0, 'san_nt')
    P = [(-VX, V0), (VX, V0), (VX, V1), (-VX, V1)]; lan_can(P, 0, True)
    for a, b_ in zip(P, P[1:] + P[:1]): thanh((*a, -.85), (*b_, -.85), .5, 1.75, 'quay_trang'); thanh((*a, -1.75), (*b_, -1.75), .35, .06, 'den_nen')
    # tầng 2: hành lang quanh, vách kính; tầng dưới: sàn đá, hàng ghế, thang
    for z in (-5.6,): hop(-VX - 9, VX + 9, V0 - 9, V0 + 3.2, z - .5, z, 'san_nt'); hop(-VX - 9, -VX + 3.2, V0, V1, z - .5, z, 'san_nt'); hop(VX - 3.2, VX + 9, V0, V1, z - .5, z, 'san_nt'); lan_can([(VX - 3.2, V1), (VX - 3.2, V0 + 3.2), (-VX + 3.2, V0 + 3.2), (-VX + 3.2, V1)], z); thanh((-VX + 3.2, V0 + 3.2, z - .25), (VX - 3.2, V0 + 3.2, z - .25), .4, .55, 'quay_trang'); [thanh((s * (VX - 3.2), V0 + 3, z - .25), (s * (VX - 3.2), V1, z - .25), .4, .55, 'quay_trang') for s in (-1, 1)]
    hop(-VX - 12, VX + 12, V0 - 12, V1 + 12, -11.8, -11.2, 'san_nt'); [hop(a, b_, c_, d, -11.2, -.55, 'tuong_nt') for a, b_, c_, d in ((-VX - 9.4, -VX - 9, V0 - 9, V1), (VX + 9, VX + 9.4, V0 - 9, V1), (-VX - 9, VX + 9, V0 - 9.4, V0 - 9))]
    for s in (-1, 1):
        for y in range(V0 + 4, V1, 7): cot_nt(s * (VX - 1.4), y, -.6, .5, -11.2)
    # vườn bậc nửa sau khoảng thông tầng: bồn cây, hồ nước tràn thành màn (theo ảnh thiết kế, đang thi công)
    from cay_viet import cay; y0 = 58; hop(-VX + 3.6, VX - 3.6, y0, V1, -11.2, -2.4, 'da_vuon'); [hop(-VX + 3.6 + 2.2 * i, -VX + 3.68 + 2.2 * i, y0 - .06, y0, -11.0, -6.2, 'dai_xam') for i in range(26)]; hop(-VX + 3.7, VX - 3.7, y0 - .04, y0 - .01, -11.0, -6.2, 'kinh_nt')
    hop(-13, 13, y0 - .5, y0 + 5.5, -2.5, -1.75, 'da_vuon'); hop(-12.6, 12.6, y0 - .1, y0 + 5.1, -1.8, -1.70, 'nuoc_nt'); [thanh((-12.4 + .31 * i, y0 - .55, -1.78), (-12.4 + .31 * i, y0 - .62, -6.0 - .5 * S_(i * 2.1)), .035, .05, 'kinh_nt') for i in range(81)]
    R = random.Random(12)
    for x0, x1, a, b_, h in ((-27, -14.5, y0 + .3, y0 + 5.5, -1.9), (14.5, 27, y0 + .3, y0 + 5.5, -1.9), (-27, 27, y0 + 7.5, y0 + 10.6, -1.3), (-27, 27, y0 + 12, y0 + 15.4, -.7)):
        hop(x0, x1, a, b_, -2.4, h, 'da_vuon'); hop(x0 + .2, x1 - .2, a + .2, b_ - .2, h, h + .02, 'dat_do')
        for i in range(int((x1 - x0) * (b_ - a) * .55)): cay(R.choice(('lan_y', 'trau_ba', 'trang', 'lan_y')), R.uniform(x0 + .5, x1 - .5), R.uniform(a + .45, b_ - .45), R.uniform(.9, 1.3), h + .02, R.uniform(0, 360))
    for x, y in ((-23, y0 + 9), (-14, y0 + 9), (14, y0 + 9), (23, y0 + 9)): cay('cau_kieng', x, y, 1.0, -1.28, R.uniform(0, 360))
    for x in (-24, -16, 16, 24): cay('cau_vang', x, y0 + 13.7, 1.0, -.68, R.uniform(0, 360))
    # hồ sen tròn thành trắng cong trước khoảng thông tầng (ảnh hiện trạng còn bọc nhựa xanh; nước và sen là giả định)
    e = [(9.6 * C_(gocd(6 * i)), 31.5 + 3.5 * S_(gocd(6 * i))) for i in range(60)]; f = [(9.1 * C_(gocd(6 * i)), 31.5 + 3.05 * S_(gocd(6 * i))) for i in range(60)]
    for i in range(60): j = (i + 1) % 60; khoi([(*e[i], .12), (*e[j], .12), (*e[j], .62), (*e[i], .62), (*f[i], .62), (*f[j], .62), (*f[j], .1), (*f[i], .1)], [(0, 1, 2, 3), (3, 2, 5, 4), (4, 5, 6, 7)], 'quay_trang'); thanh((e[i][0] * .985, 31.5 + (e[i][1] - 31.5) * .97, .06), (e[j][0] * .985, 31.5 + (e[j][1] - 31.5) * .97, .06), .05, .10, 'den_nen')
    lt(f, .1, .46, 'nuoc_nt')
    for i in range(13): a, q = R.uniform(0, 2 * PI), R.uniform(.35, .82); cay('sen', 8.4 * q * C_(a), 31.5 + 2.7 * q * S_(a), R.uniform(.62, .8), .40, R.uniform(0, 360))
    # trụ gió trắng
    for x in (-27, -9.5, 9.5, 27): tru_gio(x, V1 + 1.9)
    for x in (-VX - 2.2, VX + 2.2): tru_gio(x, V0 - 2.4)
def tru_gio(x, y, h=4.6):
    """Trụ cấp gió trắng bo góc, miệng gió nan ngang hai mặt."""
    dat(mau('tru_gio', [b_o('quay_trang', -.8, .8, -.55, .55, .12, h, .10), b_o('nhua_den', -.74, .74, -.49, .49, 0, .13, .01)] + [b_o('nhua_den', -.55, .55, s * .55 - .012, s * .55 + .012, h - 1.35, h - .35, .004) for s in (-1, 1)] + [b_o('quay_trang', -.55, .55, s * .562 - .02, s * .562 + .02, h - 1.30 + .125 * i, h - 1.262 + .125 * i, .002) for i in range(8) for s in (-1, 1)]), x, y)
from nen3d import b as b_o, c as c_o
def tuong_kinh():
    """Tường kính: ô kính 3 x 2,6 m, đố nhôm, hệ cột ống thép cong nghiêng phía trong, giằng ngang."""
    def doan(p, q, h, trong):
        n = max(1, round(math.dist(p, q) / 3)); g = lambda f, z, e=0: (p[0] + (q[0] - p[0]) * f + trong[0] * e, p[1] + (q[1] - p[1]) * f + trong[1] * e, z); thanh(g(0, h / 2), g(1, h / 2), .03, h, 'kinh_nt')
        for i in range(n + 1):
            f = i / n; thanh(g(f, 0, .06), g(f, h, .06), .07, .20, 'trang_cau')
            if i % 3 == 0: ong([g(f, 0, .9), g(f, h * .35, 1.55), g(f, h * .7, 1.35), g(f, h - .4, .35)], .17, .13, 'trang_cau', 14); [thanh(g(f, h * u, .1), g(f, h * u, w), .08, .08, 'trang_cau', 8) for u, w in ((.35, 1.5), (.7, 1.3))]; tien(*g(f, 0, .9)[:2], [(.30, 0), (.30, .05)], 'inox_nt', 20)
        for j in range(1, int(h / 2.6) + 1): thanh(g(0, 2.6 * j, .05), g(1, 2.6 * j, .05), .16, .08, 'trang_cau')
        thanh(g(0, .08, .1), g(1, .08, .1), .3, .16, 'inox_nt')
    doan((-BX, BY0), (BX, BY0), 19.6, (0, 1)); [doan((s * BX, BY0), (s * BX, 128), 19.4, (-s, 0)) for s in (-1, 1)]
    for x in range(-105, 106, 30):                 # khoang cửa kính tự động
        with khung(x, BY0 + .5): hop(-4.4, 4.4, -.4, 2.6, 3.0, 3.25, 'trang_cau'); [thanh((e, 2.5, 1.5), (e + 1.05, 2.5, 1.5), .03, 2.9, 'kinh_nt') for e in (-4.2, -3.0, 1.9, 3.1)]; [hop(e - .05, e + .05, 2.42, 2.58, 0, 3.0, 'inox_nt') for e in (-4.3, -1.8, 1.8, 4.3)]; [hop(e - .03, e + .03, -.3, 2.5, 0, 3.0, 'inox_nt') for e in (-4.3, 4.3)]; hop(-1.7, 1.7, .5, 2.2, .003, .012, 'bang_tai')
        with khung(x, BY0 + 3.05, 180): hop(-1.3, 1.3, -.02, .08, 3.35, 4.05, 'led_den'); chu(f'CỬA {(x + 105) // 30 + 1}', 0, -.03, 3.70, .46, 'chu_vang', .01)
def khu_an_ninh():
    """Vách kính mờ xanh ngọc cửa vào khu an ninh, dầm ốp gỗ, tầng lửng cửa hàng và quán cà phê phía trên."""
    y = 84; hop(-74, 74, y + .9, y + 1.1, 0, 4.0, 'kinh_mo'); [hop(x - .05, x + .05, y + .84, y + .92, 0, 4.0, 'inox_nt') for x in range(-74, 75, 2) if abs(abs(x) - 21) > 5]
    for s in (-1, 1): hop(s * 21 - 5, s * 21 + 5, y + .7, y + 1.15, 0, 3.1, 'nhua_den'); [cong_kiem(s * 21 - 4 + 1.6 * i, y - .1) for i in range(6)]
    chu('QUỐC TẾ ĐI', 0, y + .84, 2.72, .95, 'trang_mb', .04); chu('INTERNATIONAL DEPARTURE', 0, y + .84, 1.65, .62, 'trang_mb', .03)
    P = [_nt([(-128, y + 7), (-80, y + 1.5), (-40, y), (0, y - .4), (40, y), (80, y + 1.5), (128, y + 7)], i / 60) for i in range(61)]
    quet([Vector((*p, 0)) for p in P], [(0, 4.0), (.0, 5.5), (-1.0, 5.55), (-1.0, 4.0)][::-1], 'go_ga'); [thanh((*a, 4.02), (*b_, 4.02), .14, .05, 'den_nen') for a, b_ in zip(P, P[1:])]; [thanh((a[0], a[1] - .012, 4.03), (a[0], a[1] - .012, 5.5), .018, .02, 'nhua_den') for a in P[1:-1]]
    lt(P + [(128, 128), (-128, 128)], 4.9, 5.45, 'san_nt'); lan_can([(a, b_ + .35) for a, b_ in P[4:-4]], 5.5); R = random.Random(5); from cay_viet import cay
    hop(-BX, BX, 112, 112.4, 5.5, 10.2, 'tuong_nt')
    for i, x in enumerate(range(-114, 115, 12)):  # dãy cửa hàng tầng lửng: mặt kính sáng đèn, biển nền trung tính
        if abs(x) < 7: continue
        hop(x - 5.2, x + 5.2, 103, 103.2, 9.0, 10.0, ('go_ga', 'dai_xam', 'quay_trang')[i % 3]); hop(x - 5.1, x + 5.1, 103.1, 103.13, 5.5, 9.0, 'kinh_nt'); hop(x - 5, x + 5, 103.4, 111.5, 9.7, 9.75, 'den_nen'); hop(x + 5.2, x + 6.8, 103, 112, 5.5, 10, 'tuong_nt'); chu(('CÀ PHÊ', 'QUÀ LƯU NIỆM', 'ẨM THỰC', 'SÁCH & BÁO', 'BÁNH MÌ', 'PHỞ')[i % 6], x, 102.98, 9.5, .62, 'trang_mb' if i % 3 != 2 else 'nhua_den', .03)
        [hop(x - 4.6 + 1.9 * j, x - 3.1 + 1.9 * j, 108, 108.4, 5.5, 7.9, 'go_ga') for j in range(5)]; hop(x - 3.6, x + 1.5, 104.6, 105.3, 5.5, 6.5, 'go_ga')
    for i in range(26): x = -78 + 6.2 * i + R.uniform(-.6, .6); ban_ghe(x, 90 + R.uniform(-.6, 4), 5.45, R.uniform(0, 360))
    for x in range(-92, 93, 23): dat(mau('chau_lon', [c_o('quay_trang', 0, 0, .62, 0, .75), c_o('dat_do', 0, 0, .55, .74, .76)]), x, 88, 5.45); cay(('cau_vang', 're_quat', 'cau_kieng')[x % 3], x, 88, .8, 6.15, x * 7)
    hop(-BX, BX, 165, 166, 0, 12.2, 'tuong_nt'); hop(-BX, BX, 165.6, 165.7, 12.2, 15.2, 'sang_mai'); [hop(x - .09, x + .09, 165.2, 165.5, 12.2, 15.3, 'trang_cau') for x in range(-BX, BX + 1, 4)]; hop(-BX, BX, 128, 166, 4.9, 5.45, 'san_nt'); hop(-BX, BX, 126, 126.4, 5.5, 9.2, 'tuong_nt')
def cong_kiem(x, y):
    """Cổng kiểm soát tự động: hai trụ bo, cánh kính, màn quét thẻ."""
    dat(mau('cong_kiem', [b_o('quay_trang', -.16, .16, -.85, .85, .0, 1.0, .06), b_o('nhua_den', -.13, .13, -.80, -.30, 1.0, 1.03, .01), b_o('kinh_nt', .16, .74, -.01, .01, .2, 1.5, .003), b_o('den_nen', -.165, .165, -.862, -.85, .1, .9, .002), b_o('nhua_den', -.12, .12, -.62, -.56, 1.03, 1.42, .02)]), x, y)
def ban_ghe(x, y, z, g):
    ghe = lambda e: [b_o('go_ga', e * .72 - .22, e * .72 + .22, -.22, .22, .43, .47, .015), b_o('go_ga', e * .93 - .015, e * .93 + .015, -.21, .21, .55, .86, .01)] + [b_o('nhua_den', e * .72 + p * .19 - .012, e * .72 + p * .19 + .012, q * .19 - .012, q * .19 + .012, 0, .86 if p == e else .44, .002) for p in (-1, 1) for q in (-1, 1)]
    dat(mau('ban_cf', [c_o('quay_trang', 0, 0, .38, .72, .75), c_o('nhua_den', 0, 0, .03, .02, .72), c_o('nhua_den', 0, 0, .24, 0, .02)] + ghe(-1) + ghe(1)), x, y, z, g)
# ---------------- đảo thủ tục, kiosk, ghế
DX, D0, D1 = (-108, -83, -58, 58, 83, 108), 25, 79
def _bo(w, y0, y1, r, n=8): return [(sx * (w - r) + r * C_(a), (y1 - r if sy > 0 else y0 + r) + r * S_(a)) for sx, sy, k in ((1, -1, -1), (1, 1, 0), (-1, 1, 1), (-1, -1, 2)) for a in [PI / 2 * (k + j / n) for j in range(n + 1)]]
def _dai_dung(P, z0, z1, m): n = len(P); khoi([(x, y, z) for z in (z0, z1) for x, y in P], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m)
def quay():
    """Một nhịp quầy 3,9 m: thân đá nhân tạo trắng vát, chân màu cát, thanh chắn inox, hai băng cân gửi hành lý."""
    H = [(-1.05, .30), (1.05, .30), (1.10, 1.08), (-1.10, 1.08)]
    return mau('quay_tt', [b_o('quay_trang', -1.08, 1.08, -.42, .36, .28, 1.10, .07), b_o('chan_cat', -1.04, 1.04, -.38, .34, 0, .29, .01), tt('inox_nt', (-1.05, -.52, .24), (1.05, -.52, .24), .045, 0, 10)] + [tt('inox_nt', (e, -.52, .24), (e, -.36, .24), .03, 0, 8) for e in (-.95, 0, .95)]
               + [b_o('nhua_den', -.62, -.12, .12, .15, 1.20, 1.52, .008), b_o('nhua_den', -.40, -.34, .13, .17, 1.08, 1.24, .004), b_o('nhua_den', .28, .44, -.20, -.17, 1.14, 1.46, .02), b_o('sang_mai', .30, .42, -.205, -.20, 1.18, 1.42, .003), b_o('nhua_den', .32, .40, -.19, -.12, 1.08, 1.16, .004), b_o('nhua_den', -.95, -.72, -.05, .16, 1.10, 1.24, .02)]
               + [q for e in (1.37, 1.95 + .22) for q in (b_o('quay_trang', e - .36, e - .30, -.62, 3.0, 0, .46, .02), b_o('quay_trang', e + .30, e + .36, -.62, 3.0, 0, .46, .02), b_o('bang_tai', e - .30, e + .30, -.60, .55, .10, .30, .01), b_o('bang_tai', e - .30, e + .30, .58, 1.6, .10, .36, .01), b_o('bang_tai', e - .30, e + .30, 1.63, 3.0, .10, .42, .01), b_o('nhua_den', e - .28, e - .05, -.66, -.62, .30, .46, .01))])
def dao(x, k, hang):
    """Đảo thủ tục hai mặt, bo góc: băng LED đen, dải xám miệng gió tròn, nắp trắng, vách kính cột inox, đầu hồi màn hình giờ bay."""
    L = D1 - D0; W = 6.6; N = 13; b0 = (L - 3.9 * N) / 2
    with khung(x, D0):
        O = _bo(W, 0, L, 2.6); _dai_dung(O, 3.45, 5.05, 'led_den'); _dai_dung(_bo(W - .12, .12, L - .12, 2.5), 5.05, 5.95, 'dai_xam'); lt(_bo(W + .30, -.30, L + .30, 2.9), 5.95, 6.22, 'quay_trang'); lt(_bo(W - .02, .02, L - .02, 2.58), 3.36, 3.46, 'quay_trang'); _dai_dung(_bo(W - .5, .5, L - .5, 2.1), 3.30, 3.36, 'den_nen')
        for s in (-1, 1):
            for i in range(N):
                y = b0 + 3.9 * (i + .5); g = 90 if s > 0 else -90
                with khung(s * W, y, g):           # trục -y của khung hướng ra khách
                    K_.tam_anh('ga_' + hang[(i // 2 if len(hang) > 2 else i) % len(hang)], 0, -.02, 4.25, 3.86, 1.40); tien_ngang(0, -.0, 5.50); dat(quay(), -.9, .55); hop(-1.95, -1.83, .95, 1.12, 0, 3.4, 'inox_nt'); hop(-1.8, 1.8, 1.02, 1.05, 1.25, 3.1, 'kinh_nt'); [tien(q, .7, [(.05, 3.35), (.05, 3.37)], 'den_ga', 10) for q in (-1, 0, 1)]
                    (i * 5 + k) % 3 and nv_ghe(-.95, 1.35)
        for s in (0, 1):
            with khung(0, L * s, 180 * s): hop(-3.6, 3.6, .6, 1.0, 0, 3.4, 'quay_trang'); K_.tam_anh('ga_gio_bay', 0, .57, 1.95, 4.3, 2.24); hop(-2.25, 2.25, .575, .62, .78, 3.12, 'nhua_den'); chu('ABCDEF'[k], 0, -.02, 4.25, 1.15, 'chu_vang', .02)
        hop(-2.4, 2.4, 4, L - 4, 0, 1.2, 'dai_xam'); hop(-1.3, 1.3, 3.5, L - 3.5, 1.2, 1.24, 'bang_tai')
def tien_ngang(x, y, z):
    """Miệng gió tròn trắng (vòi phun) trên dải xám."""
    dat(mau('mieng_gio', [c_o('quay_trang', 0, 0, .27, 0, .07, PI / 2), c_o('quay_trang', 0, 0, .20, .06, .16, PI / 2), c_o('nhua_den', 0, 0, .13, .155, .165, PI / 2)]), x, y, z)
def nv_ghe(x, y): dat(mau('ghe_nv', [b_o('xanh_ghe', -.23, .23, -.22, .22, .50, .57, .03), b_o('xanh_ghe', -.21, .21, .20, .25, .66, 1.05, .03), c_o('nhua_den', 0, 0, .03, .08, .5), c_o('nhua_den', 0, 0, .26, .03, .07)]), x, y)
def kiosk(x, y, g):
    """Kiosk tự làm thủ tục: đế thép, thân đen nghiêng, mặt trắng bo góc, màn cảm ứng, khe in thẻ."""
    def tamv(m, w, y0, y1, z0, z1, d): return luoi_(m, [(s * w, y_, z) for s in (-1, 1) for y_, z in ((y0, z0), (y1, z1), (y1 + d, z1), (y0 + d, z0))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], False)
    with khung(x, y, g): dat(mau('kiosk', [b_o('nhua_den', -.34, .34, -.32, .34, 0, .025, .008), b_o('quay_trang', -.18, .18, -.05, .12, .02, .62, .02), b_o('nhua_den', -.20, .20, .10, .19, .02, 1.60, .02), tamv('quay_trang', .23, -.20, -.10, .60, 1.12, .16), tamv('quay_trang', .25, -.12, .02, 1.10, 1.72, .12), tamv('nhua_den', .222, -.127, .010, 1.125, 1.70, .02), tamv('nhua_den', .15, -.187, -.132, .70, .98, .02)])); me = K_.tam_anh('ga_kiosk', 0, -.072, 1.405, .38, .48); me.matrix_world = me.matrix_world @ Matrix.Rotation(-.224, 4, 'X')
def day_ghe(x, y, g, n=5):
    """Dãy ghế chờ khung nhôm, tay vịn, nệm giả da."""
    P = [b_o('inox_nt', -.31 * n, .31 * n, -.03, .03, .34, .40, .01)] + [q for i in range(n) for q in (b_o('xanh_ghe', -.31 * n + .62 * i + .04, -.31 * n + .62 * i + .58, -.25, .24, .42, .49, .03), b_o('xanh_ghe', -.31 * n + .62 * i + .04, -.31 * n + .62 * i + .58, .22, .28, .50, .92, .03, -.16))] + [b_o('inox_nt', -.31 * n + .62 * i - .02, -.31 * n + .62 * i + .02, -.2, .2, .60, .64, .01) for i in range(n + 1)] + [b_o('inox_nt', -.31 * n + .62 * i - .015, -.31 * n + .62 * i + .015, -.03, .03, .38, .62, .004) for i in range(n + 1)] + [b_o('inox_nt', e * .22 * n - .03, e * .22 * n + .03, -.28, .28, 0, .35, .01) for e in (-1, 1)]
    dat(mau(f'day_ghe{n}', P), x, y, 0, g)
def rao(P):
    """Cột dây dẫn hàng."""
    for a in P: dat(mau('cot_day', [c_o('nhua_den', 0, 0, .17, 0, .03), c_o('inox_nt', 0, 0, .028, .03, .95), c_o('nhua_den', 0, 0, .04, .86, .98)]), *a)
    [thanh((*a, .90), (*b_, .90), .008, .05, 'day_do') for a, b_ in zip(P, P[1:])]
def bien_treo(k, x, y, z=6.4, w=5.4, g=0):
    with khung(x, y, g): h = w * 220 / 1200; hop(-w / 2, w / 2, .0, .16, z - h / 2, z + h / 2, 'led_den'); K_.tam_anh('ga_' + k, 0, -.01, z, w, h); [thanh((e * w * .4, .08, z + h / 2), (e * w * .4, .08, 19), .025, .025, 'inox_nt', 6) for e in (-1, 1)]
def sanh_di_long_thanh():
    """Bên trong sảnh đi nhà ga T1 Long Thành: trần hoa sen lấy sáng, đảo thủ tục, vườn thông tầng, dựng theo ảnh chụp năm 2026."""
    from bieu_tuong import vat_lieu; vat_lieu()
    vat_lieu_lt(); from san_bay_song import vat_lieu_san_bay; vat_lieu_san_bay(); vat_lieu_nt(); print('ô sen', tran_sen()); tran_ngoai(); san_vach(); tuong_kinh(); khu_an_ninh()
    HG = (('isa0', 'isa1', 'isa2', 'isa3', 'isa3', 'isa3', 'isa4'), ('isa2', 'isa3', 'isa3'), ('isa0', 'isa1', 'isa2', 'isa3', 'isa3', 'isa3', 'isa4'), ('fast0', 'fa1'), ('adh0', 'ad1'), ('chung0', 'chung1')); [dao(x, k, h) for k, (x, h) in enumerate(zip(DX, HG))]
    for s in (-1, 1):
        cot_nt(s * 14, 80, 20.5, .74, nhanh=True)
        for x, y in ((36, 80), (47, 58), (47, 82), (46, 34), (70.5, 24), (70.5, 52), (70.5, 80), (95.5, 24), (95.5, 52), (95.5, 80), (119, 38), (119, 66), (28, 100), (52, 101), (78, 101), (104, 101)):
            x0, y0 = s * x, y; t = math.degrees(math.atan2(x0, FY - y0)); r = math.hypot(x0, y0 - FY); r0 = R_(t); bx, by, _ = _bien(t); rb = math.hypot(bx, by - FY); z = zt(r) if r < r0 else zng(t, (r - r0) / (rb - r0))[2]; cot_nt(x0, y0, z + .1, .66, 5.45 if y > 85 else 0)
        for i in range(5): kiosk(s * (41.5 + 1.25 * i), 27.5, 0); kiosk(s * (41.5 + 1.25 * i), 29.3, 180)
        for i in range(4): kiosk(s * 40.5, 60 + 1.5 * i, 90 * s)
        for y in (18.5, 20.4): [day_ghe(s * x, y, 0 if y < 20 else 180) for x in (14, 18.5)]
        for x in DX[:3] if s < 0 else DX[3:]:
            for e in (-1, 1): X = lambda a: x + e * a; [rao([(X(9.4), D0 + 5 + 7.8 * j), (X(9.4), D0 + 8.8 + 7.8 * j)] + [(X(11.2), D0 + 8.8 + 7.8 * j)]) for j in range(6)]
        bien_treo('cd_trai' if s < 0 else 'cd_phai', s * 23, 38.6)
    bien_treo('cd_an_ninh', 0, 38.6)
    hop(-400, 400, -40, BY0 - .4, -.6, -.12, 'bt_ga'); hop(-700, 700, -400, -40, -9, -8.4, 'co_sb'); from cay_viet import cay; R = random.Random(6); [cay(('sao_den', 'bang_lang', 'dua')[i % 3], -200 + 12 * i, -60 - R.uniform(0, 40), 1, -8.4, 40 * i, lon=True) for i in range(34)]; [thanh((-300, y, .5), (300, y, .5), .3, 1.0, 'trang_cau') for y in (-22,)]
def nguoi_sanh_di():
    """Gọi sau chot(). Câu chuyện: buổi sáng khai thác đầu tiên, bà và cháu dừng bên hồ sen, đoàn bay đi qua, khách xếp hàng làm thủ tục."""
    from san_bay_song import nhom_khach, khach; from xep_nguoi import nguoi; R = random.Random(31); hop_ = lambda x, y: abs(x) < 10.6 and 27 < y < 36 or abs(x) < VX + 1 and V0 - 1 < y < V1 + 4 or any(abs(x - a) < 12 and D0 - 1.5 < y < D1 + 2 for a in DX) or 40 < abs(x) < 48 and 25 < y < 32 or 11 < abs(x) < 22 and 17 < y < 22
    n = lambda m, x, y, g: nguoi(m, x, y, g, 0); n('hk06', -2.2, 26.3, 175); n('hk09', -1.2, 25.9, 190); n('hk05', 3.0, 26.6, 170); n('hk11', 3.9, 26.2, 200); vali(4.7, 26.2, 0, 20, 'do_mb', .55)
    for i, (m, x, y) in enumerate((('isc', 9.0, 19.6), ('is1', 10.0, 20.6), ('is2', 10.9, 19.9), ('isp', 8.2, 20.9))): n(m, x, y, 62)
    for i, (m, x, y) in enumerate((('fa1', 38.6, 37), ('fa2', 39.6, 37.9), ('fa3', 38.9, 39))): n(m, x, y, 175)
    for i in range(300):
        x, y = R.uniform(-122, 122), R.uniform(15, 82)
        if abs(x) < 45 and y < 26 and R.random() < .45 or hop_(x, y): continue
        nhom_khach(x, y, 0, None, vali, R.choice((90, 270, 180, 180, 0)) if R.random() < .62 else None)
    for k, x in enumerate(DX):
        for e in (-1, 1):
            for i in range(13):
                y = D0 + 1.65 + 3.9 * (i + .5)
                if R.random() < .78: khach(R.choice(('hk04', 'hk05', 'hk08', 'hk09', 'hk11', 'k', 'j')), x + e * 7.7, y - .9 * e, -90 * e + R.uniform(-14, 14), 0); R.random() < .7 and vali(x + e * 6.75, y + .5 * e, .32, 90, R.choice(('mb_lam', 'mb_do', 'bat_xam', 'mb_luc', 'thung_nhom')), R.choice((.55, .66)))
                if R.random() < .55: [khach(R.choice(('hk04', 'hk06', 'hk08', 'hk09', 'hk11', 'j', 'e')), x + e * (8.9 + .85 * j), y + R.uniform(-.4, .2), -90 * e + R.uniform(-20, 20), 0) for j in range(R.randrange(1, 4))]
                if (i * 5 + k) % 3 == 0 and k < 5: nguoi('is1' if k < 3 else 'fa1' if k == 3 else 'ad1', x + e * 5.1, y - .95 * e, 90 * e, 0)
    for i in range(46): x = R.uniform(-90, 90); nhom_khach(x, R.uniform(93, 100), 5.45, None, None)
    for i in range(24): x, y = R.uniform(-26, 26), R.uniform(46, 56); nhom_khach(x, y, -11.2, None, vali, R.choice((90, 270)))
    for i in range(16): x = R.uniform(-28, 28); khach(R.choice(('hk04', 'hk05', 'hk08', 'hk11')), x, V0 - .75, R.uniform(150, 210), 0)
def troi_nt():
    """Nắng xuyên trần hoa sen; đèn phụ hắt trần, không lộ trong ảnh."""
    import bau_troi; sc = K_.sc; bau_troi.troi('trua', -62, None, 1.0, 1.15); sc['khi_xa'] = 0
    for x in (-104, -60, 0, 60, 104):
        for y in (20, 60, 100): abs(x) < 30 and y == 60 or K_.den_mat(x, y, 7.6, 26, 20, 1500, (0, 0, 1), (1, .95, .88))
    sc.view_settings.exposure = .35; sc.view_settings.look = 'AgX - Medium High Contrast'
MAY_NT = (((0, 12.4, 1.72), (0, 118, 36), 17, (16, 9)), ((37, 21, 1.7), (64, 74, 4.6), 22, (16, 9)), ((-30, 15.4, 1.7), (-105, 40, 6.2), 20, (16, 9)))
