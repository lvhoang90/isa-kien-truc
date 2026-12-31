# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Sân vườn sát chân từng công trình biểu tượng và nhà ngói thấp lân cận.
Đường, hồ, công viên, nhà quanh lấy từ OpenStreetMap; vị trí từng gốc cây, bồn hoa, đèn trong sân là minh họa theo ảnh tư liệu."""
from bieu_tuong_3 import *
from cay_viet import cay

def khung_dai(P):
    """Hướng cạnh dài nhất và khung chữ nhật bao theo hướng đó: (tâm, góc độ, nửa dài, nửa sâu)."""
    a, b_ = max(zip(P, P[1:] + P[:1]), key=lambda e: math.dist(*e)); g = math.atan2(b_[1] - a[1], b_[0] - a[0]); Q = [(x * C_(g) + y * S_(g), -x * S_(g) + y * C_(g)) for x, y in P]; x0, x1, y0, y1 = min(q[0] for q in Q), max(q[0] for q in Q), min(q[1] for q in Q), max(q[1] for q in Q); u, v = (x0 + x1) / 2, (y0 + y1) / 2
    return (u * C_(g) - v * S_(g), u * S_(g) + v * C_(g)), math.degrees(g), (x1 - x0) / 2, (y1 - y0) / 2
def nha_ngoi(P, h, i, kieu='ngoi'):
    """Nhà thấp mái ngói theo hướng và kích thước thật của đường bao; cửa là minh họa. kieu: ngoi, hoian, dalat."""
    (cx, cy), g, L, B = khung_dai(P); tuong = {'hoian': ('ng_vang2', 'ng_vang2', 'ng_vang2', 'ng_kem'), 'dalat': ('ng_kem', 'ng_trang', 'ng_xam', 'ng_vang')}.get(kieu, ('ng_kem', 'ng_vang', 'ng_trang'))[i % (4 if kieu != 'ngoi' else 3)]; N = 'mai_cu' if kieu == 'hoian' else 'ngoi_ta' if kieu == 'ngoi' else ('ngoi_dl', 'mai_ton', 'mai_cu')[i % 3]
    if L < B: g += 90; L, B = B, L
    h = min(h, 3.4 * max(1, round(h / 3.4))); ta = max(1, round(h / 3.4)); r = min(B * .62, 3.6)
    with khung(cx, cy, g):
        hop(-L, L, -B, B, -.5, h, tuong)
        for e, W in ((0, L), (90, B), (180, L), (270, B)):
            D = B if e % 180 == 0 else L; n = max(1, int(2 * W / 3.0))
            with khung(0, 0, e):
                for t in range(ta):
                    z = t * h / ta
                    for j in range(n):
                        x = -W + 2 * W * (j + .5) / n; w = .6 if t else .75; z0, z1 = (z + .9, z + 2.5) if t or j % 2 else (z + .05, z + 2.4); hop(x - w - .08, x + w + .08, -D - .05, -D, z0 - .06, z1 + .1, 'ng_trang'); hop(x - w, x + w, -D - .09, -D, z0, z1, 'cua_nau' if kieu != 'dalat' else 'kinh_co')
        mai_hoi(-L, L, -B, B, h, r, N, .55, None if i % 3 else .6)
def vat_lieu_san():
    M.update(ng_vang2=nhieu('ng_vang2', (.60, .36, .09), (.70, .45, .14), .9, .9), mai_cu=nhieu('mai_cu', (.080, .055, .042), (.17, .115, .085), 2.4, .95), cua_nau=vl('cua_nau', (.075, .035, .020), .6), lat_da=gach_lat('lat_da', (.27, .27, .265), (.36, .36, .35), (.19, .19, .185), 1.2, .6, .7, .5), gach_do=gach_lat('gach_do', (.235, .125, .090), (.30, .165, .12), (.17, .145, .12), .20, .10, .85, .5)); M['ng_vang2']['be_mat'] = 'vua'; hang_ngoi('mai_cu', .17)
def _co(x0, x1, y0, y1, bo='da', z=.10): lt(cn(x0, x1, y0, y1), -.12, z, 'co'); dai(cn(x0, x1, y0, y1), .16, -.12, z + .08, bo, kin=True)
def _hang(ten, X, Y, s=1.0, lon=False): [cay(ten, x, y, s, lon=lon) for x in X for y in Y]
def _bon(x, y, r, m, hoa='vang'): tru(x, y, r, 0, .5, m, 24); [khom_hoa(x + r * .55 * C_(t), y + r * .55 * S_(t), hoa, .7, .45) for t in [2 * PI * i / 5 for i in range(5)]]
def s_nha_rong():
    lt(cn(-40, 40, -48, 42), -.2, .02, 'lat_san')
    for s in (-1, 1): _co(min(s * 5.5, s * 33), max(s * 5.5, s * 33), -13.5, -5); _co(min(s * 5.5, s * 33), max(s * 5.5, s * 33), -44, -21.5); [cau_vua(s * x, -9.4, .62) for x in (9, 30)]; [bui_xen(s * x, -6.6, 1.25) for x in (7, 11, 15, 19, 23, 27, 31)]; [khom_hoa(s * (6.5 + 1.0 * i), -12.7, 'hong' if i % 4 else 'vang', .8, .1) for i in range(26)]; _co(min(s * 22, s * 38), max(s * 22, s * 38), 0, 34); _hang('su_dai', [s * 26], [3, 14, 27], 1.0, True); [den_co(s * 4.6, y) for y in (-8, -26, -38)]
    _hang('viet', [-30, 28], [-36], 1.0, True); _hang('bang_lang', [-18, 16], [-39], .9, True); hop(-1.5, 1.5, -20, -17, 0, .35, 'da_do') if 0 else None
def s_lang():
    lt(cn(-95, 95, -26, 44), -.2, .02, 'lat_da'); lt(cn(-110, 110, -40, -26), -.2, .05, 'nhua_tp') if 'nhua_tp' in M else None
    for i in range(-4, 4):
        for j in range(5): x, y = i * 13.2 + .7, -54 - j * 13.2; _co(x, x + 11.8, y, y + 11.8, 'lat_da', .06)
    for s in (-1, 1): _hang('tre', [s * x for x in (27, 29.5, 32, 34.5, 37)], [5, 11, 17], 1.7, True); [_bon(s * x, -4.2, 1.0, 'granit_s') for x in (24, 29, 34)]; [bui_xen(s * x, 1.5, 1.2) for x in (25, 28, 31, 34, 37)]; [tien(s * x, -6, [(.09, 0), (.06, 9)], 'thep_t', 8) for x in ()]
    tien(0, -48, [(.7, 0), (.7, .6), (.16, .6), (.08, 29)], 'thep_t', 14); sao_co(0, -48, 28.8, 5.0)
def s_dinh():
    for s in (-1, 1): [den_co(s * x, -12.5) for x in (10, 28)]; [_bon(s * x, -5.5, .8, 'da_hoa', 'hong') for x in (13, 20, 27, 34)]
def s_cot_co():
    lt(cn(-36, 36, -13, 52), -.2, .02, 'gach_do')
    for s in (-1, 1): _co(min(s * 6, s * 33), max(s * 6, s * 33), -10.5, -3.5); [bui_xen(s * x, -4.6, 1.2) for x in range(8, 33, 3)]; [khom_hoa(s * x, -9.4, 'vang', .8, .1) for x in range(8, 33, 2)]; _hang('su_dai', [s * 27], [-7], 1.0, True); _hang('bang', [s * 33], [12, 34], 1.0, True)
def s_khue():
    lt(cn(-34, 34, -34, 44), -.2, .02, 'gach_do')
    for s in (-1, 1):
        p, q = sorted((s * 7.0, s * 31)); _co(p, q, -31, -4, 'gach_cc', .08); _co(p, q, 11, 42, 'gach_cc', .08); hop(p, q, 2.6, 3.7, 0, 2.7, 'voi_cu'); hop(p, q, 2.45, 3.85, 2.7, 2.86, 'ngoi_ta'); khoi([(p, 2.3, 2.86), (q, 2.3, 2.86), (q, 4.0, 2.86), (p, 4.0, 2.86), (p, 3.15, 3.35), (q, 3.15, 3.35)], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)], 'ngoi_ta'); _hang('si' if s > 0 else 'xa_cu', [s * 25], [-22 if s > 0 else 24], .8, True); _hang('su_dai', [s * 12], [-9, 17], 1.0, True); _hang('dai' if 0 else 'nhan', [s * 20], [15, -14], 1.0, True); [bui_xen(s * x, -5.0, .9) for x in (8.5, 11, 13.5, 16, 18.5, 21)]
def s_mot_cot():
    lt(cn(-24, 24, -26, 24), -.25, .0, 'gach_do') if 0 else None; H = cn(-7.2, 7.2, -3.2, 9.4); Z = -.9          # hồ vuông có lan can
    for P in (cn(-26, 26, -24, -3.2), cn(-26, 26, 9.4, 26), cn(-26, -7.2, -3.2, 9.4), cn(7.2, 26, -3.2, 9.4)): lt(P, -1.6, .03, 'gach_do')
    lt(H, -1.6, Z, 'nuoc_ho'); [cay('sen', x, y, 1.0, Z) for x, y in ((-5, 7), (-3.6, 7.8), (4.8, 6.9), (5.6, 5), (-5.6, 1.2))]; [cay('sung', x, y, 1.0, Z) for x, y in ((4.6, .4), (3, 7.6), (-4.2, -1))]
    def lc(p, q):
        L = math.dist(p, q)
        with khung((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))):
            n = max(1, round(L / 1.9)); e = L / n; hop(-L / 2, L / 2, -.16, .16, 0, .28, 'voi_cu'); hop(-L / 2, L / 2, -.17, .17, .86, 1.0, 'voi_cu'); [hop(-L / 2 + e * i - .17, -L / 2 + e * i + .17, -.2, .2, 0, 1.12, 'voi_cu') for i in range(n + 1)]
            for i in range(n): x = -L / 2 + e * (i + .5); [hop(x + d - .035, x + d + .035, -.06, .06, .28, .86, 'gom_xanh') for d in [-.7 + .2 * j for j in range(8)]]; [hop(x - .75, x + .75, -.055, .055, z, z + .06, 'gom_xanh') for z in (.42, .62)]
    lc((-7.2, -3.2), (-1.3, -3.2)); lc((1.3, -3.2), (7.2, -3.2)); lc((7.2, -3.2), (7.2, 9.4)); lc((7.2, 9.4), (-7.2, 9.4)); lc((-7.2, 9.4), (-7.2, -3.2))
    _hang('bang', [-14], [13], .9, True); _hang('viet', [13, 20], [14], 1.0, True); _hang('nhan', [-19], [2], 1.1, True); _hang('su_dai', [12.5], [2], 1.0, True); _hang('xa_cu', [2], [23], .8, True); [bui_xen(x, 11.2, 1.1) for x in range(-12, 13, 2)]
def s_thap_rua():
    P = [(7.6 * C_(t) * (1 + .12 * S_(3 * t)), 2.3 + 5.6 * S_(t) * (1 + .10 * C_(2 * t))) for t in [2 * PI * i / 30 for i in range(30)]]; lt([(x * 1.03, 2.3 + (y - 2.3) * 1.03) for x, y in P], -1.4, -.02, 'da_ong_'); lt(P, -.5, .30, 'co'); R = random.Random(3); lt(tron((0, 2.3), 30, 48), -1.4, -.105, 'song')
    for i in range(150):
        t = R.uniform(0, 2 * PI); k = R.uniform(.80, 1.0); x, y = 7.6 * k * C_(t), 2.3 + 5.6 * k * S_(t); (abs(x) > 4.3 or abs(y - 2.3) > 3.5) and bui_xen(x, y, R.uniform(.35, .8))
def s_quoc_hoi():
    lt(cn(-70, 70, -34, 112), -.2, .02, 'lat_da'); lt(cn(-160, 160, -52, -34), -.2, .04, 'nhua_tp') if 'nhua_tp' in M else None
    for s in (-1, 1): p, q = sorted((s * 14, s * 62)); _co(p, q, -27, -7, 'lat_da'); _hang('sao_den', [s * x for x in (24, 40, 56)], [-14], .55, True); [bui_xen(s * x, -8.4, 1.1) for x in range(16, 62, 3)]
    _co(-150, 150, -128, -56, 'lat_da')
def s_nhhn():
    lt(cn(-30, 30, -12, 84), -.2, .02, 'lat_san'); [den_co(s * x, -8.2) for s in (-1, 1) for x in (17.5, 23)]; [cau_vua(s * 24, y, .75) for s in (-1, 1) for y in (4, 16, 28)]; [bui_xen(s * x, 1.0, 1.2) for s in (-1, 1) for x in (21, 23, 25)]
def s_da_lat():
    lt(cn(-46, 46, -30, 4), -.2, .02, 'da_hoc'); lt(cn(-46, 46, 4, 24), -.2, .02, 'lat_san'); [_bon(x, y, r, 'da_hoc', h) for x, y, r, h in ((-18, -14, 1.6, 'hong'), (18, -14, 1.6, 'vang'), (-28, -7, 1.3, 'vang'), (28, -7, 1.3, 'hong'))]; [bui_xen(s * x, -1.4, 1.0) for s in (-1, 1) for x in range(12, 26, 2)]
    [hop(-46, 46, y - .04, y + .04, .02, .20, 'gang') for y in (28, 29, 33, 34)]; [hop(x - .12, x + .12, 27.4, 29.6, 0, .08, 'go_cu') for x in range(-45, 46)]
def s_chua_cau():
    Z = -.09; [hop(min(s * 6.6, s * 40), max(s * 6.6, s * 40), -26, 26, -3.6, -.02, 'lat_da') for s in (-1, 1)]; [hop(min(s * 6.45, s * 6.75), max(s * 6.45, s * 6.75), -26, 26, -3.6, .02, 'da_hc') for s in (-1, 1)]; lt(cn(-6.6, 6.6, -60, 40), -3.6, Z, 'nuoc_ho'); [cau_vua(s * 9, -9.5, .35) for s in (-1, 1)]; [_bon(s * 8.2, y, .55, 'da_hoc', 'hong') for s in (-1, 1) for y in (-5, -13)]
def s_po_nagar():
    lt(cn(-26, 22, -26, 30), -.2, .02, 'gach_do'); [tien(x, -6.2, [(.75, 0), (.45, .3), (.7, .9), (.95, 1.5), (.85, 1.6)], 'gang', 18) for x in (0,)]; [_bon(x, y, .7, 'sa_thach', 'hong') for x, y in ((-3.4, -2.4), (3.4, -2.4), (6.8, 1.5))]; _hang('su_dai', [10.5], [-1.5, 12], 1.0, True); _hang('dua', [15, -22], [17], 1.0, True); _hang('me_tay', [2], [30], .7, True); [bui_xen(x, 2.2, 1.0) for x in (6.2, 7.6, 9)]
def s_ngo_mon():
    lt(cn(-34, 34, -4, 11), -.2, .02, 'lat_da'); [_bon(s * x, 9.0, .6, 'da_thanh', 'vang') for s in (-1, 1) for x in (3.2, 5.0, 10.6, 12.6)]; lt(cn(-7, 7, -34, -4), -.2, .10, 'da_thanh')
    for s in (-1, 1): hop(s * 7 - .2, s * 7 + .2, -34, -4, 0, .3, 'nep_hue'); hop(s * 7 - .22, s * 7 + .22, -34, -4, .95, 1.15, 'nep_hue'); [hop(s * 7 - .26, s * 7 + .26, y - .2, y + .2, 0, 1.3, 'nep_hue') for y in range(-34, -3, 3)]; hop(s * 7 - .09, s * 7 + .09, -34, -4, .3, .95, 'da_thanh'); lt(cn(min(s * 7.2, s * 60), max(s * 7.2, s * 60), -30, -8), -1.5, -.75, 'nuoc_ho'); hop(min(s * 7.2, s * 60), max(s * 7.2, s * 60), -8, -4, -1.5, .06, 'da_thanh'); [cay('sen', s * x, y, 1.0, -.75) for x, y in ((11, -11), (13, -12.5), (16, -10.5), (20, -12), (24, -11), (12, -15), (18, -14.5))]
SAN3 = dict(nha_rong=s_nha_rong, lang_bac=s_lang, dinh_doc_lap=s_dinh, cot_co=s_cot_co, khue_van_cac=s_khue, mot_cot=s_mot_cot, thap_rua=s_thap_rua, quoc_hoi=s_quoc_hoi, nha_hat_ha_noi=s_nhhn, ga_da_lat=s_da_lat, chua_cau=s_chua_cau, po_nagar=s_po_nagar, ngo_mon=s_ngo_mon)
# nhà không rõ chiều cao trong bản đồ: (bán kính áp dụng, cao tối đa, kiểu). Theo ảnh tư liệu từng khu, không phải số đo
THAP = dict(tan_son=(420, 6.8, 'ngoi'), long_bien=(700, 6.8, 'ngoi'), ba_dinh=(330, 4.4, 'ngoi'), cot_co=(260, 7.2, 'ngoi'), van_mieu=(150, 4.4, 'ngoi'), hue=(500, 4.4, 'ngoi'), hoi_an=(400, 6.8, 'hoian'), da_lat=(500, 6.6, 'dalat'), nha_trang=(110, 4.0, 'ngoi'))
# khu nhà thấp hoặc ngoài đô thị: không đặt cao ốc minh họa ở phía xa, thay bằng đồi núi mờ (hình dáng minh họa)
DOI = dict(hue=(110, 1900), hoi_an=(0, 0), da_lat=(150, 1500), nha_trang=(190, 2000), nhat_tan=(0, 0), long_bien=(0, 0), da_nang=(210, 2100))
NEN = dict(nhat_tan='co', long_bien='co')
def doi_xa(X, Y, khu):
    h, r0 = DOI.get(khu, (0, 0))
    if not h: return
    M.update(doi_xa=nhieu('doi_xa', (.075, .115, .085) if khu != 'da_lat' else (.035, .070, .045), (.11, .155, .115) if khu != 'da_lat' else (.055, .095, .060), .02, .95)); n, m = 150, 9; f = lambda t: .45 + .28 * S_(3 * t + 1) + .17 * S_(7 * t + 2.2) + .08 * S_(17 * t) + .05 * S_(41 * t + 1); V = []
    for i in range(n):
        t = 2 * PI * i / n
        for j in range(m + 1): u = j / m; r = r0 + (2650 - r0) * u; V.append((X + r * C_(t), Y + r * S_(t), -2 + h * max(.02, f(t)) * S_(PI * min(1, u * .62)) * (1 + .10 * S_(11 * t + 9 * u) + .05 * S_(29 * t - 14 * u))))
    khoi(V, [(i * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) % n * (m + 1) + j + 1, (i + 1) % n * (m + 1) + j)[::-1] for i in range(n) for j in range(m)], 'doi_xa')
def bo_song(W, X, Y, khu):
    """Dải cỏ và kè đá theo đúng đường bờ trên bản đồ; bãi bồi chia thửa rau màu (minh họa)."""
    if khu not in ('da_nang', 'ba_son', 'long_bien', 'nhat_tan'): return
    for P in W:
        P = [tuple(p) for p in P]
        if khu in ('da_nang', 'ba_son'): dai(P, 30, -.6, -.150, 'co', kin=True); dai(P, 5, -.6, -.140, 'lat_san', kin=True); dai(P, 1.4, -1.4, .55, 'bt_cau', kin=True)
        else: dai(P, 16, -1.4, -.150, 'dat_do', kin=True)
    if khu in ('long_bien', 'nhat_tan'):
        for i, c in enumerate(((.060, .115, .022), (.115, .150, .040), (.150, .125, .060), (.040, .090, .025))): M[f'ruong{i}'] = nhieu(f'ruong{i}', c, tuple(v * 1.35 for v in c), .5, .95)
        R = random.Random(9); T_ = [[tuple(p) for p in P] for P in W]
        for i in range(-22, 23):
            for j in range(-30, 31):
                x, y = X + i * 58, Y + j * 52; Q = cn(x + 2, x + 55, y + 2, y + 49); any(trong(P, *q) for P in T_ for q in (*Q, (x + 28, y + 26))) or R.random() < .12 or lt(Q, -.5, -.10, f'ruong{R.randrange(4)}')
