# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Công trình giao thông dựng lại theo ảnh hiện trạng: nhà ga T3 Tân Sơn Nhất, cầu Rồng, ga Bến Thành, cầu Nhật Tân, cầu Ba Son, cầu Long Biên.
Mặt bằng theo OpenStreetMap; tỷ lệ, cao độ từng phần đo trên ảnh chụp công khai (sai số khoảng 5-10%), không phải bản vẽ hiện trạng."""
import math, os, random, bpy
from bieu_tuong_4 import *
from bieu_tuong_bd import _mau_, dat_
from xe_may import xe
import nen3d as K_
def xe_o(loai, m, x, y, goc=0, z=0): return xe(loai, x, y, goc, z, m)

def vat_lieu_kt():
    M.update(mai_t3=nhieu('mai_t3', (.150, .160, .170), (.180, .190, .200), .04, .5), ria_t3=nhieu('ria_t3', (.165, .178, .195), (.195, .208, .225), .2, .42), mai_don=vl('mai_don', (.46, .50, .55), .34, .5), khe_t3=vl('khe_t3', (.030, .050, .060), .35), nhom_t3=vl('nhom_t3', (.42, .45, .48), .38, .55), kinh_t3=vl('kinh_t3', (.010, .105, .115), .05, .2), kinh_t3s=vl('kinh_t3s', (.030, .190, .200), .08, .2), lam_t3=vl('lam_t3', (.17, .105, .060), .55), bt_xam=nhieu('bt_xam', (.36, .375, .395), (.42, .435, .455), .3, .75), xam_t3=nhieu('xam_t3', (.21, .22, .235), (.25, .26, .275), .2, .6), chu_t3=vl('chu_t3', (.010, .035, .30), .35), san_do2=nhieu('san_do2', (.165, .155, .135), (.225, .212, .185), .03, .9), co_kho=nhieu('co_kho', (.150, .125, .060), (.200, .165, .090), .015, .95), mun_do=nhieu('mun_do', (.15, .058, .030), (.21, .085, .045), .8, .95), thap_hong=vl('thap_hong', (.44, .22, .20), .75), kinh_toi=vl('kinh_toi', (.016, .022, .026), .12, .2), san_nt=nhieu('san_nt', (.022, .105, .036), (.030, .130, .045), .1, .95), nhua_san=nhieu('nhua_san', (.090, .088, .084), (.125, .122, .115), .08, .92), dat_vuon=nhieu('dat_vuon', (.050, .070, .028), (.085, .100, .045), .1, .95), kem_t3=vl('kem_t3', (.50, .44, .34), .8), ngoi_t3=vl('ngoi_t3', (.42, .13, .045), .75), nha_xa1=vl('nha_xa1', (.30, .30, .29), .8), nha_xa2=vl('nha_xa2', (.20, .22, .25), .8), nha_xa3=vl('nha_xa3', (.27, .17, .13), .8), cay_xa=vl('cay_xa', (.030, .055, .025), .9), ton_xl=vl('ton_xl', (.20, .36, .31), .55), ton_nau=vl('ton_nau', (.075, .035, .032), .6), ton_xam=vl('ton_xam', (.36, .38, .38), .5))
    for k in ('mai_t3', 'co_kho', 'san_nt', 'khe_t3', 'nhom_t3'): M[k]['be_mat'] = 'khong'
    for k in ('bt_xam', 'san_do2'): M[k]['be_mat'] = 'vua'
def ns(T, x):
    """Nội suy trơn đơn điệu theo bảng [(x, giá trị)]."""
    if x <= T[0][0]: return T[0][1]
    for (a, b_), (c_, d) in zip(T, T[1:]):
        if x <= c_: f = (x - a) / (c_ - a); f = f * f * (3 - 2 * f); return b_ + (d - b_) * f
    return T[-1][1]
def cr(P, n=8):
    """Đường cong Catmull-Rom qua các điểm 2D hoặc 3D."""
    R = []; m = len(P)
    for i in range(m - 1):
        a, b_, c_, d = (P[max(0, min(m - 1, i + j))] for j in (-1, 0, 1, 2))
        for j in range(n): t = j / n; R.append(tuple(.5 * (2 * b_[k] + (c_[k] - a[k]) * t + (2 * a[k] - 5 * b_[k] + 4 * c_[k] - d[k]) * t * t + (3 * b_[k] - a[k] - 3 * c_[k] + d[k]) * t ** 3) for k in range(len(b_))))
    return R + [tuple(P[-1])]
def luoi_mat(R, m, nguoc=False):
    """Lưới mặt từ các hàng điểm 3D bằng nhau."""
    n, q = len(R), len(R[0]); F = [(i * q + j, i * q + j + 1, (i + 1) * q + j + 1, (i + 1) * q + j) for i in range(n - 1) for j in range(q - 1)]; khoi([p for H in R for p in H], [f[::-1] for f in F] if nguoc else F, m)
def duong_cau(P, w, day=1.5, m='bt_xam', mat='nhua_tp', lan=(0,), gio=.95, n=8):
    """Nhánh cầu cong: dầm, mặt nhựa, gờ chắn, vạch. Trả về tuyến đã làm mềm."""
    Q = [Vector(p) for p in (cr(P, n) if n > 1 else P)]; h = w / 2; quet(Q, [(-h + .9, -day), (h - .9, -day), (h, -.55), (h, 0), (-h, 0), (-h, -.55)], m); quet(Q, [(-h + .5, .0), (h - .5, .0), (h - .5, .06), (-h + .5, .06)], mat)
    [quet(Q, [(e - .2, -.5), (e + .2, -.5), (e + .12, gio), (e - .12, gio)], m) for e in (-h + .15, h - .15)]; [quet(Q, [(e - .07, .06), (e + .07, .06), (e + .07, .085), (e - .07, .085)], 'trang') for e in (-h + .95, h - .95)]
    for e in lan: [quet(Q[i:i + 2], [(e - .07, .06), (e + .07, .06), (e + .07, .085), (e - .07, .085)], 'trang') for i in range(0, len(Q) - 1, 2)]
    return Q

# ---------------- dùng chung: lọc và vẽ lại bối cảnh theo ảnh, chạy trước khi dựng khu phố
def loc_cua(k):
    """Hàm đổi tọa độ bản đồ sang khung công trình k."""
    import bieu_tuong as B; (u, v), g, l = B.DAT[k]; a = math.radians(-g); return lambda p: ((p[0] - u) * C_(a) - (p[1] - v) * S_(a), (p[0] - u) * S_(a) + (p[1] - v) * C_(a) + l)
def khung_tp(k):
    """Khung hình đặt vật theo tọa độ bản đồ khi đang đứng trong khung công trình k."""
    import bieu_tuong as B; (u, v), g, l = B.DAT[k]; a = math.radians(-g); return khung(-(u * C_(a) - v * S_(a)), -(u * S_(a) + v * C_(a)) + l, -g)
def don_canh(k, bo_cay=None, bo_nha=None, bo_cv=None):
    """Bỏ cây, nhà, mảng cỏ của bản đồ rơi vào vùng đã dựng riêng (hàm nhận tọa độ trong khung công trình)."""
    import bieu_tuong as B; D, h, L = B.D, B.KHU[k], loc_cua(k); tb = lambda P: L((sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P)))
    if bo_cay: D['cay'][h] = [e for e in D['cay'][h] if not bo_cay(*L(e))]
    if bo_nha: D['quanh'][h] = [e for e in D['quanh'][h] if not bo_nha(*tb(e['bao']))]
    if bo_cv: D['cong_vien'][h] = [P for P in D['cong_vien'][h] if not bo_cv(*tb(P))]
def song_rieng(k, mau_, bo=True, co=None):
    """Vẽ sông liền một mảng (gộp các đa giác bản đồ), màu nước theo ảnh; bờ kè, dải cỏ."""
    import bieu_tuong as B; from shapely.geometry import Polygon; from shapely.ops import unary_union; h = B.KHU[k]; W = B.D['nuoc'][h]; M.update(nuoc_kt=nhieu('nuoc_kt', mau_, tuple(v * 1.25 for v in mau_), .03, .10)); G = unary_union([Polygon(P).buffer(.8) for P in W]); G = list(G.geoms) if G.geom_type == 'MultiPolygon' else [G]
    B.D['quanh'][h] = [e for e in B.D['quanh'][h] if not (e['uoc'] and any(g.contains(Polygon(e['bao']).centroid) for g in G))]; B.D['cay'][h] = [e for e in B.D['cay'][h] if not any(g.contains(Polygon([(e[0] - .1, e[1]), (e[0] + .1, e[1]), (e[0], e[1] + .1)]).centroid) for g in G)]
    with khung_tp(k):
        for g in G:
            P = list(g.exterior.coords)[:-1]; P = P if g.exterior.is_ccw else P[::-1]; lt(P, -1.4, -.12, 'nuoc_kt')
            if bo: dai(P, 30, -.6, -.150, co or 'co', kin=True); dai(P, 5, -.6, -.140, 'lat_san', kin=True); dai(P, 1.4, -1.4, .55, 'bt_cau', kin=True)
            for q in g.interiors: Q = list(q.coords)[:-1]; lt(Q if q.is_ccw else Q[::-1], -1.3, .1, co or 'co')
    B.D['nuoc'][h] = []; return G
def khoi_xa(B_, m):
    """Nhiều hộp nhỏ ở xa gộp một lưới: (x, y, rộng, sâu, cao)."""
    V, F = [], []
    for x, y, w, d, h in B_: n = len(V); V += [(x + a * w / 2, y + b_ * d / 2, z) for z in (-1, h) for a, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; F += [(n + 4, n + 5, n + 6, n + 7)] + [(n + i, n + (i + 1) % 4, n + 4 + (i + 1) % 4, n + 4 + i) for i in range(4)]
    V and khoi(V, F, m)

# ---------------- người, xe máy, cao ốc dùng chung
def day_(P, R, m, n=8):
    """Ống qua các điểm P với bán kính riêng từng điểm R."""
    P = [Vector(p) for p in P]; k = len(P); V = []; x0 = Vector((0, 1, 0))
    for i, p in enumerate(P):
        d = (P[min(i + 1, k - 1)] - P[max(i - 1, 0)]).normalized(); a = x0 - d * x0.dot(d); a = a.normalized() if a.length > .05 else d.orthogonal().normalized(); b_ = d.cross(a); V += [p + a * R[i] * C_(2 * PI * j / n) + b_ * R[i] * S_(2 * PI * j / n) for j in range(n)]
    khoi(V, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k - 1) for j in range(n)] + [tuple(range(n - 1, -1, -1)), tuple((k - 1) * n + j for j in range(n))], m)
def _xe_may(son):
    """Xe tay ga dựng chân chống, dài 1,9 m, đầu quay về +x; không nhãn hiệu."""
    C = 'den_nhua'
    for x in (-.62, .64):
        K_.KH.append(K_.KH[-1] @ Matrix.Translation((x, 0, .265))); ong([(.215 * C_(2 * PI * i / 20), 0, .215 * S_(2 * PI * i / 20)) for i in range(21)], .050, .050, C, 8); vanh_dung(0, 0, .03, .15, -.03, .03, 'chi', n=16); K_.KH.pop()
    m = son; V = [(-.95, .74, .11), (-.72, .66, .17), (-.42, .58, .20), (-.12, .42, .20), (.05, .33, .19)]; k = 10; P = []
    for x, z, w in V: P += [(x, w * C_(2 * PI * j / k), z + .17 * S_(2 * PI * j / k) * (1 if x < -.2 else .6)) for j in range(k)]
    khoi(P, [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j)[::-1] for i in range(len(V) - 1) for j in range(k)] + [tuple(range(k)), tuple((len(V) - 1) * k + j for j in range(k))[::-1]], m)
    day_([(-.88, 0, .84), (-.50, 0, .82), (-.08, 0, .78)], [.12, .15, .10], C, 10); hop(-.05, .42, -.17, .17, .25, .33, C); khoi([(.36, -.20, .30), (.36, .20, .30), (.62, .17, .98), (.62, -.17, .98), (.46, -.20, .28), (.46, .20, .28), (.72, .12, .96), (.72, -.12, .96)], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m); bau(.70, 0, .92, .13, .14, .13, m, 10, 7); bau(.80, 0, .93, .05, .09, .06, 'nh_trang', 8, 5)
    ong([(.55, -.33, 1.04), (.62, 0, 1.02), (.55, .33, 1.04)], .022, .022, C, 6); [(ong([(.60, s * .20, 1.02), (.66, s * .30, 1.25)], .008, .008, 'chi', 4), bau(.67, s * .32, 1.29, .015, .07, .045, C, 7, 5)) for s in (-1, 1)]; day_([(.52, 0, .48), (.70, 0, .55), (.88, 0, .42)], [.06, .09, .05], m, 8); ong([(-.30, .16, .30), (-.80, .19, .42)], .045, .055, 'chi', 7); ong([(-.2, -.12, .28), (-.28, -.34, .02)], .012, .012, 'chi', 5); bau(-.97, 0, .72, .03, .08, .04, 'co_do', 7, 5)
def xe_may_dung(x, y, goc=0, i=0, z=0):
    M.setdefault('xm_do', vl('xm_do', (.36, .02, .02), .25)); M.setdefault('xm_xanh', vl('xm_xanh', (.02, .06, .20), .25)); M.setdefault('xm_trang', vl('xm_trang', (.68, .68, .66), .25)); M.setdefault('xm_den', vl('xm_den', (.02, .02, .022), .2)); [M[k].__setitem__('be_mat', 'khong') for k in ('xm_do', 'xm_xanh', 'xm_trang', 'xm_den')]; son = ('xm_den', 'xm_do', 'xm_trang', 'xm_xanh')[i % 4]
    with khung(x, y, goc, z): dat_(_mau_('xe_' + son, lambda: _xe_may(son)), 0, 0, 0)
def hang_xe_may(x0, y0, n, buoc=.62, huong=0, xe=90, hat=1, z=0):
    R = random.Random(hat); a = math.radians(huong); [xe_may_dung(x0 + buoc * i * C_(a), y0 + buoc * i * S_(a), xe + R.uniform(-7, 7), R.randrange(4), z) for i in range(n)]
def di_xe_may(x, y, goc=0, i=0, z=0):
    """Người lái xe máy: xe cùng dáng ngồi, đủ cho tầm nhìn trên 15 m."""
    from xep_nguoi import nguoi; from san_bay_song import khach; import xe_hai_banh as xh; (xh.xe_so if i % 3 else xh.xe_ga)(x, y, goc, ('do', 'xanh', 'den', 'bac', 'trang')[i % 5], z); a = math.radians(goc); khach('irh'[i % 3], x - .35 * C_(a), y - .35 * S_(a), goc + 90, z + .36); i % 4 == 1 and khach('h', x - .78 * C_(a), y - .78 * S_(a), goc + 90, z + .40)
def len_den(): return any(q in (os.environ.get('TROI') or '') for q in ('chang_vang', 'dem'))
def tu_sang(ten, mau_, manh):
    b = M[ten].node_tree.nodes['Principled BSDF'].inputs; b['Emission Color'].default_value = (*mau_, 1); b['Emission Strength'].default_value = manh
def den_roi(p, q, W, mau_=(1, .74, .42), co=.5, goc=70):
    """Đèn rọi từ p tới q."""
    l = bpy.data.lights.new('kt_den', 'SPOT'); l.energy = W; l.color = mau_; l.spot_size = math.radians(goc); l.spot_blend = .8; l.shadow_soft_size = co; o = bpy.data.objects.new('kt_den', l); K_.sc.collection.objects.link(o); a, b_ = K_.KH[-1] @ Vector(p), K_.KH[-1] @ Vector(q); o.location = a; o.rotation_euler = (b_ - a).to_track_quat('-Z', 'Y').to_euler()
def di(DS):
    """DS = [(mã, x, y, góc, cao độ)]."""
    from xep_nguoi import nguoi; [nguoi(a, x, y, g, z=z) for a, x, y, g, z in DS]
def nha_ong(L, R):
    """Dãy nhà ống Hà Nội: L = [(x, y, rộng, sâu, tầng, góc)]; mái tôn đỏ, xanh, sân thượng, bồn nước."""
    for i, (x, y, w, d, t, g) in enumerate(L):
        h = 3.4 * t; m = ('no_trang', 'no_kem', 'no_xam', 'no_xanh', 'no_vang', 'no_trang', 'no_xam')[R.randrange(7)]
        with khung(x, y, g, -.2):
            hop(-w / 2, w / 2, -d / 2, d / 2, 0, h, m); k = R.random()
            for q in range(t): z = 3.4 * q; [(hop(e * w * .24 - .55, e * w * .24 + .55, sy * d / 2 - .05, sy * d / 2 + .05, z + 1.0, z + 2.5, 'kinh_no')) for e in (-1, 1) for sy in (-1, 1)]; q and hop(-w / 2, w / 2, -d / 2 - .9, -d / 2, z - .12, z + .1, 'no_trang'); q and hop(-w / 2, w / 2, -d / 2 - .9, -d / 2 - .82, z + .1, z + .95, m if R.random() < .5 else 'xam')
            for q in range(t): z = 3.4 * q; R.random() < .6 and [hop(e * w / 2 - .04, e * w / 2 + .04, u - .5, u + .5, z + 1.1, z + 2.4, 'kinh_no') for e in (-1, 1) for u in (-d * .25, d * .2)]
            if k < .55: n_ = ('ton_do2', 'ton_do2', 'ton_do2', 'ton_xanh2', 'ngoi_t3')[R.randrange(5)]; e = .5; hh = .22 * w; khoi([(a, b_, z) for b_ in (-d / 2 - e, d / 2 + e) for a, z in ((-w / 2 - e, h - .1), (0, h + hh), (w / 2 + e, h - .1))], [(0, 1, 4, 3), (1, 2, 5, 4), (4, 1, 0, 3), (5, 2, 1, 4), (0, 2, 1), (3, 4, 5)], n_)
            else: dai(cn(-w / 2 + .1, w / 2 - .1, -d / 2 + .1, d / 2 - .1), .2, h, h + .9, m, kin=True); hop(-w / 2, w / 2, d * .1, d / 2, h, h + 2.8, m); hop(-w / 2 - .3, w / 2 + .3, d * .1 - 1.5, d / 2 + .3, h + 2.8, h + 2.95, ('ton_do2', 'ton_xanh2', 'ton_xam')[R.randrange(3)]); R.random() < .6 and tru(w * .2, d * .3, .55, h + 3.2, h + 4.5, 'inox', 12)
def vat_lieu_no():
    M.update(no_trang=vl('no_trang', (.60, .60, .57), .8), no_kem=vl('no_kem', (.58, .50, .36), .8), no_xam=vl('no_xam', (.40, .41, .41), .8), no_xanh=vl('no_xanh', (.24, .42, .52), .8), no_vang=vl('no_vang', (.62, .42, .15), .8), kinh_no=vl('kinh_no', (.040, .060, .070), .15, .2), ton_do2=vl('ton_do2', (.46, .060, .040), .6), ton_xanh2=vl('ton_xanh2', (.05, .22, .19), .6), dat_bai=nhieu('dat_bai', (.20, .13, .085), (.28, .19, .125), .05, .95), bai_xanh=nhieu('bai_xanh', (.045, .085, .022), (.095, .135, .040), .05, .95), la_xa1=vl('la_xa1', (.035, .070, .022), .9), la_xa2=vl('la_xa2', (.060, .100, .030), .9))
def lum_cay(L, R):
    """Lùm bụi, cây ở xa trên 150 m: khối tròn méo, L = [(x, y, bán kính)]."""
    'la_xa1' in M or vat_lieu_no()
    mm = [_mau_(f'lum{q}', lambda q=q: [bau(math.cos(t * 2.1 + q) * (.25 + .07 * t), math.sin(t * 2.1 + q) * (.25 + .07 * t), .30 + .16 * (t % 4), .30 + .07 * (t % 3), .30 + .07 * ((t + 1) % 3), .26 + .05 * (t % 2), ('la_xa1', 'la_xa2')[(t + q) % 2], 7, 5) for t in range(11)]) for q in range(3)]; [dat_(mm[R.randrange(3)], x, y, -.2, r) for x, y, r in L]

# ---------------- Nhà ga T3 Tân Sơn Nhất
MT_ = [(-206, 17.2), (-165, 20.6), (-110, 25.6), (-50, 27.6), (20, 27.0), (90, 25.0), (150, 23.8), (193, 23.4)]
zt_ = lambda x: cr1(MT_, x)
def cr1(T, x):
    """Nội suy bậc ba (Hermite) qua bảng, không gãy khúc."""
    i = max(0, min(len(T) - 2, next((i for i in range(len(T) - 1) if x <= T[i + 1][0]), len(T) - 2))); d = lambda j: (T[min(len(T) - 1, j + 1)][1] - T[max(0, j - 1)][1]) / (T[min(len(T) - 1, j + 1)][0] - T[max(0, j - 1)][0]); a, b_ = T[i], T[i + 1]; w = b_[0] - a[0]; t = (x - a[0]) / w
    return a[1] * (2 * t ** 3 - 3 * t * t + 1) + b_[1] * (3 * t * t - 2 * t ** 3) + w * (d(i) * (t ** 3 - 2 * t * t + t) + d(i + 1) * (t ** 3 - t * t))
BT_ = [(-206, 17.2), (-160, 21.6), (-100, 26.0), (-30, 28.8), (62, 28.0), (134, 24.4), (193, 21.2)]
yt_ = lambda x: ns([(-206, 8), (-150, -3), (-60, -6), (193, -5)], x)
def zm_(x, y):
    """Mặt mái trước: mép trước cao, gồ nhẹ rồi hạ dần về mái sau."""
    u = (y - yt_(x)) / (53 - yt_(x)); return zt_(x) + .55 * S_(PI * u) + (cr1(BT_, x) - zt_(x)) * u
BS_ = [(-268, 18), (-200, 23), (-120, 29), (-30, 32.8), (62, 32), (132, 28.6), (192, 24.8), (256, 20.4), (328, 17.4)]
def zs_(x, y):
    """Mặt mái sau: vồng dọc nhà ga, thấp dần về phía sân đỗ."""
    a = cr1(BS_, x); return a - (a - 15.5) * .24 * (y - 53) / 60 + .5 * S_(PI * (y - 53) / 60)
ymd = lambda x: ns([(-190, -13), (44, -17), (52, -23), (168, -31)], x)
ycau = lambda x: ns([(-112, -28), (0, -29), (90, -31), (190, -36.5), (212, -34)], x)
def ga_t3():
    """Nhà ga T3 Tân Sơn Nhất (2025): mái chính lượn như tà áo dài, mái đón riêng có cột chữ V, cầu cạn hai tầng, nhà để xe móng ngựa."""
    vat_lieu_kt(); import bieu_tuong as B; D_ = B.D['duong']['tan_son']; D_[:] = [e for e in D_ if not (e['cau'] and e['l'] == 'tertiary')]; R = random.Random(7); zc = 11.0; zd = 5.4
    # mái trước và dải mép nghiêng
    X = [-206 + 399 * i / 100 for i in range(101)]; Y = lambda x: [yt_(x) + (53 - yt_(x)) * j / 16 for j in range(17)]; A = [[(x, y, zm_(x, y)) for y in Y(x)] for x in X]; luoi_mat(A, 'mai_t3', True); U = [[(x, y, z - 1.0) for x, y, z in H] for H in A]; luoi_mat(U, 'xam_t3')
    kin = lambda x: zt_(x) - 5.3 * min(1, (x + 206) / 60 + .12); luoi_mat([[(x, yt_(x) - .05, zt_(x) + .05), (x, yt_(x) - .05, zt_(x) - .75), (x, 7.6, kin(x) + 1.5), (x, 7.6, kin(x))] for x in X], 'ria_t3', True); ong([(x, yt_(x) - .05, zt_(x)) for x in X], .22, .22, 'nhom_t3', 6)
    [thanh((x, yt_(x) - .10, zt_(x) - .8), (x, 7.5, kin(x) + 1.48), .06, .10, 'khe_t3') for x in X[1::2]]
    for i in (0, -1): luoi_mat([[H[i][j] for H in (A,)] + [U[i][j]] for j in range(17)], 'ria_t3', i == 0); luoi_mat([[U[i][j]] + [(U[i][j][0] - (3 if i else -3), U[i][j][1], U[i][j][2] - 2.6)] for j in range(17)], 'ria_t3', i == 0)
    luoi_mat([[A[i][16], U[i][16]] for i in range(101)], 'ria_t3', True)
    for y0, m, e1, X0 in ((13, 'kinh_t3', 2.3, X[16:-6]), (26, 'kinh_t3', 2.0, X[10:-5]), (39.5, 'khe_t3', 1.1, X[8:-4])): luoi_mat([[(x, y0 + e, zm_(x, y0 + e) + h) for e, h in ((0, .04), (.1, .34), (e1 - .1, .34), (e1, .04))] for x in X0], m, True)
    for i in range(0, 101, 2): ong([(x, y, z + .02) for x, y, z in A[i]], .07, .07, 'ria_t3', 4)
    # mái sau dài hơn, thấp hơn
    XS = [-268 + 596 * i / 120 for i in range(121)]; S = [[(x, 53 + 60 * j / 12, zs_(x, 53 + 60 * j / 12)) for j in range(13)] for x in XS]; luoi_mat(S, 'mai_t3', True); T = [[(x, y, z - 1.1) for x, y, z in H] for H in S]; luoi_mat(T, 'xam_t3'); [luoi_mat([[S[i][j], T[i][j]] for i in range(121)], 'ria_t3', j > 0) for j in (0, 12)]; [luoi_mat([[S[i][j], T[i][j]] for j in range(13)], 'ria_t3', i == 0) for i in (0, 120)]
    for y0 in (72, 90): luoi_mat([[(x, y0 + e, zs_(x, y0 + e) + h) for e, h in ((0, .03), (.1, .22), (.8, .22), (.9, .03))] for x in XS[4:-4]], 'khe_t3', True)
    for i in range(0, 121, 2): ong([(x, y, z + .02) for x, y, z in S[i]], .07, .07, 'ria_t3', 4)
    XS_ = [-204 + 4 * i for i in range(100)]
    # kính mặt trước, kính giữa hai mái, kính hai đầu
    def kinh_dai(x0, x1, y, z0, zt, buoc=3.0, m='kinh_t3', tang=3.0, do='xam_t3'):
        n = max(1, round((x1 - x0) / buoc)); e = (x1 - x0) / n
        for i in range(n):
            a, b_ = x0 + e * i, x0 + e * (i + 1); khoi([(a, y, z0), (b_, y, z0), (b_, y, zt(b_)), (a, y, zt(a))], [(0, 1, 2, 3)], m if (i * 7) % 5 else 'kinh_t3s'); thanh((a, y - .06, z0), (a, y - .06, zt(a)), .10, .22, do); [thanh((a, y - .05, h), (b_, y - .05, h), .07, .10, do) for h in [z0 + tang * j for j in range(1, 1 + int((min(zt(a), zt(b_)) - z0) / tang))]]
    kinh_dai(-189, 189, 7.7, zc, lambda x: kin(x) + .3); [hop(x - .9, x + .9, 6.9, 7.8, zc, kin(x) + .1, 'xam_t3') for x in range(-168, 189, 42)]; [thanh((x, 7.55, zc + 5.6), (x + 10.5 * s, 7.55, kin(x) + .1), .22, .28, 'xam_t3') for x in range(-168, 189, 21) for s in (-1, 1) if -180 < x + 10.5 * s < 186]
    luoi_mat([[(x, 53.6, zm_(x, 53) - 1.2), (x, 53.6, zs_(x, 53.6) - .8)] for x in XS_], 'kinh_t3', True); [thanh((x, 53.5, zm_(x, 53) - 1), (x, 53.5, zs_(x, 53.6) - .8), .14, .2, 'xam_t3') for x in range(-204, 192, 4)]; kinh_dai(-189, 189, 8.2, 0, lambda x: 10.0, 6.0, tang=4.5)
    with khung(189, 0, 90): kinh_dai(7.7, 55, 0, 4.0, lambda y: zm_(189, max(8, y)) - 1.0, 3.2, tang=2.9); hop(7.7, 55, -.15, .2, 0, 4.0, 'trang_cau'); hop(7.7, 55, -.25, .2, 10.6, 11.4, 'xam_t3'); [hop(10 + 7 * i, 14 + 7 * i, -.22, -.1, 1.0, 3.4, m) for i, m in enumerate(('do_mb', 'xanh_mb', 'cam', 'chu_t3', 'do_mb', 'trang_mb'))]
    with khung(-189, 60, -90): kinh_dai(0, 52, 0, 0, lambda y: zm_(-189, 60 - y) - 1.0, 4.0)
    hop(-188.6, 188.6, 8.4, 60, 0, 10.8, 'xam_t3'); hop(-188.6, 188.6, 4, 9, 10.2, 10.95, 'bt_xam')
    # khối sau: cánh đông có bệ xám chìa ra trên hàng cột, ba dải kính ngang
    kinh_dai(189, 319, 59.5, 0, lambda x: zs_(x, 59) - 1.0, 4.0, tang=20); kinh_dai(-260, -189, 60.5, 0, lambda x: zs_(x, 60) - 1.0, 4.0); [hop(192, 306, 57.8, 59.4, z, z + 1.5, 'xam_t3') for z in (12.6, 16.6)]; hop(296, 319.5, 56.8, 60, 11, 17.2, 'xam_t3'); hop(189, 320, 60, 107.5, 0, 15.2, 'xam_t3'); hop(-260, -189, 61, 107.5, 0, 15.2, 'xam_t3')
    BE = [(189, 43), (320, 30), (320, 60), (189, 60)]; lt(BE, 7.4, 10.6, 'xam_t3'); lt([(189.6, 44), (319.4, 31), (319.4, 58), (189.6, 58)], 10.6, 10.68, 'bt_xam'); dai(BE, .4, 10.6, 11.4, 'xam_t3', kin=True); lt([(192, 50), (318, 38), (318, 60), (192, 60)], 0, 7.4, 'kinh_toi'); [hop(x - .6, x + .6, 43.6 - (x - 189) * .0992, 44.8 - (x - 189) * .0992, 0, 7.4, 'trang_cau') for x in range(200, 320, 13)]; hop(196, 222, 47, 58, 10.6, 14.0, 'xam_t3'); hop(246, 262, 48, 56, 10.6, 12.4, 'bt_xam')
    with khung(320, 0, 90): kinh_dai(60, 107, 0, 0, lambda y: zs_(320, y) - 1.0, 4.0, tang=4.2); hop(60, 107, -.3, .1, 7.2, 8.4, 'xam_t3')
    hop(-260, 320, 107.5, 108, 0, 15.6, 'kinh_t3'); [hop(x - .2, x + .2, 108, 108.4, 0, 15.8, 'xam_t3') for x in range(-260, 321, 5)]
    # mái đón: mép nan nhôm hất lên, ống viền, trần nan nâu, đèn khe, cột chữ V hai hàng
    XM = [-188 + 356 * i / 89 for i in range(90)]; zd_ = 16.1; luoi_mat([[(x, ymd(x) + .5, zd_ + .35), (x, ymd(x) + 6, zd_ + .15), (x, 3.6, zd_ - .1)] for x in XM], 'mai_don', True); luoi_mat([[(x, ymd(x) + 3.4, zd_ - 1.25), (x, 3.6, zd_ - 1.25)] for x in XM], 'khe_t3')
    for j in range(11): luoi_mat([[(x, ymd(x) + .5 + 2.9 * j / 11 + e, zd_ + .30 - 1.5 * (j / 11) ** .8 - h) for e, h in ((0, 0), (.03, .10), (.2, .12))] for x in XM], 'nhom_t3')
    for j in range(46): [thanh((a, ymd(a) + 3.6 + (3.2 - ymd(a)) * 0 + (0 - ymd(a)) * j / 46, zd_ - 1.34), (b_, ymd(b_) + 3.6 + (0 - ymd(b_)) * j / 46, zd_ - 1.34), .30, .12, 'lam_t3') for a, b_ in zip(XM[::6], XM[6::6] + [XM[-1]]) if a != b_]
    ong([(x, ymd(x) - .15, zd_ + .75) for x in XM], .30, .30, 'xam_t3', 12); [khoi([(x - .15, ymd(x) - .1, zd_ + .6), (x + .15, ymd(x) - .1, zd_ + .6), (x + .15, ymd(x) + 1.6, zd_ + .1), (x - .15, ymd(x) + 1.6, zd_ + .1), (x - .15, ymd(x) - .1, zd_ + .95), (x + .15, ymd(x) - .1, zd_ + .95), (x + .15, ymd(x) + 1.6, zd_ + .5), (x - .15, ymd(x) + 1.6, zd_ + .5)], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], 'xam_t3') for x in range(-184, 168, 6)]
    khoi([(168, ymd(168) + .5, zd_ + .4), (168, 3.6, zd_), (168, 3.6, zd_ - 1.3), (168, ymd(168) + 3.4, zd_ - 1.3)], [(0, 3, 2, 1)], 'ria_t3'); M.update(den_t3=phat('den_t3', (1, .93, .80), 3.0)); [hop(x, x + 1.6, y - .05, y + .05, zd_ - 1.44, zd_ - 1.41, 'den_t3') for i, x in enumerate(range(-184, 164, 5)) for y in [ymd(x) + 6 + 3.6 * j + (i % 2) * 1.8 for j in range(8)] if y < 1]; [luoi_mat([[(x, ymd(x) + 1 + e, zd_ + .36), (x, 3.4, zd_ - .04)] for x in (q - .04, q + .04)], 'xam_t3', True) for q in range(-186, 168, 2) for e in (.2,)]
    for k_, (yv, r) in enumerate(((lambda x: ymd(x) + 6.0, 1), (lambda x: -4.6, 1))):
        for i in range(15):
            x = 154 - 24 * i
            if x < -186: continue
            y = yv(x); tien(x, y, [(.52, zc), (.50, zc + 1.5)], 'trang_cau', 16); [ong([(x, y, zc + 1.2), (x + s * 7.4, y, zd_ - 1.2)], .46, .36, 'trang_cau', 12) for s in (-1, 1)]
    chu('NHÀ GA HÀNH KHÁCH QUỐC NỘI T3 - DOMESTIC PASSENGER TERMINAL 3', 0, 0, 0, 1.95, 'chu_t3', .16).matrix_world = K_.KH[-1] @ Matrix.Translation((112, (ymd(74) + ymd(150)) / 2 - .5, zd_ + 2.05)) @ Matrix.Rotation(math.atan2(ymd(150) - ymd(74), 76), 4, 'Z') @ Matrix.Rotation(PI / 2, 4, 'X'); [thanh((x, ymd(x) - .1, zd_ + .8), (x, ymd(x) + .1, zd_ + 2.6), .08, .08, 'xam_t3') for x in range(72, 154, 3)]
    # cầu cạn hai tầng: tầng đi trên, tầng đến dưới; cột tròn đôi có xà nối
    XC = [-112 + 308 * i / 44 for i in range(45)]; ys = lambda x: 5.6 if x < 176 else 5.6 - (x - 176) * 1.1
    for z0, z1, m, e in ((zc - 1.9, zc, 'bt_xam', 0), (zc, zc + .06, 'nhua_tp', .8)): lt([(x, ycau(x) + e) for x in XC] + [(x, ys(x) if e == 0 else min(ys(x) - .5, -7.6)) for x in XC[::-1]], z0, z1, m)
    lt([(-189, -13), (-112, -28), (-112, 5.6), (-189, 5.6)], zc - 1.6, zc + .02, 'bt_xam'); lt([(x, -7.6) for x in XC] + [(x, max(-7.5, ys(x))) for x in XC[::-1]], zc, zc + .2, 'lat_da'); quet([Vector((x, ycau(x), zc)) for x in XC], [(-.15, -1.9), (.18, -1.9), (.32, -.6), (.32, .15), (-.15, .15)], 'bt_xam')
    [quet([Vector((x, ycau(x) + .1, zc)) for x in XC], [(-.04, h), (.04, h), (.04, h + .07), (-.04, h + .07)], 'nhom_t3') for h in (.35, .60, .85, 1.12)]; [hop(x - .05, x + .05, ycau(x) + .05, ycau(x) + .17, zc + .1, zc + 1.2, 'nhom_t3') for x in [-112 + 2.2 * i for i in range(140)]]; [tru(x, -7.0, .09, zc + .2, zc + 1.1, 'inox', 8) for x in range(-110, 172, 2)]
    for e in (3.4, 6.9, 13.5, 17.0): [quet([Vector((a, ycau(a) + e, zc)), Vector((a + 3, ycau(a + 3) + e, zc))], [(-.07, .06), (.07, .06), (.07, .085), (-.07, .085)], 'trang') for a in range(-108, 178, 7)]
    lt([(-100, -20), (200, -27), (200, -6), (-100, -6)], zd - 1.3, zd, 'bt_xam'); lt([(-100, -19.4), (200, -26.4), (200, -6.6), (-100, -6.6)], zd, zd + .05, 'nhua_tp'); quet([Vector((-100, -20, zd)), Vector((200, -27, zd))], [(-.15, -1.3), (.15, -1.3), (.15, .9), (-.15, .9)], 'bt_xam')
    for i in range(26):
        x = 206 - 12 * i; y = ycau(x) + 1.6
        if x < 196: tien(x, y, [(.80, 0), (.80, zc - 1.8)], 'bt_xam', 18); tien(x, y + 9, [(.80, 0), (.80, zc - 1.8)], 'bt_xam', 18); hop(x - 1.25, x + 1.25, y + 7.75, y + 10.25, zd - 2.6, zd - 1.25, 'bt_xam'); hop(x - .4, x + .4, y, y + 9, zd - 2.3, zd - 1.4, 'bt_xam'); hop(x - .5, x + .5, y, 4, zc - 2.6, zc - 1.85, 'bt_xam'); tien(x, -3, [(.8, 0), (.8, zc - 1.8)], 'bt_xam', 14)
    # nhánh đông: hai vòng lồng nhau rồi nhập một
    N2 = duong_cau([(188, -26, zc), (200, -25, zc), (216, -18, zc), (230, -4, zc), (244, 7, 10.8), (262, 19, 10.2), (280, 27, 9.4), (296, 26.5, 8.6), (310, 17, 7.6), (319, 2, 6.6), (320, -14, 5.7), (314, -30, 4.9), (302, -44, 4.0), (286, -55, 3.4), (262, -69, 2.4)], 11.4, 1.5, lan=(0,))
    N1 = duong_cau([(186, -22, zd), (200, -24.5, zd), (218, -18.5, zd), (232, -6, zd), (246, 4, zd), (264, 13, zd), (280, 13.5, 5.3), (294, 6, 5.1), (302, -6, 4.8), (301, -20, 4.4), (293, -33, 3.9), (279, -43.5, 3.2), (255, -57.5, 2.2)], 9.4, 1.4, lan=(0,))
    duong_cau([(266, -60, 2.75), (240, -75.5, 1.9), (214, -90, 1.0), (188, -104, .4), (166, -116, .1)], 21, 1.2, lan=(-3.4, 0, 3.4)); lt([(284, -40), (296, -50), (270, -65), (258, -55)], 0, 3.0, 'bt_xam')
    for Q, w in ((N2, 5.7), (N1, 4.7)):
        for i in range(8, len(Q) - 16, 9): p = Q[i]; d = Q[i + 1] - Q[i]; g = math.degrees(math.atan2(d.y, d.x)); z = p.z - 1.4; z < 3 or [(hop(-.9, .9, -.75, .75, 0, z - 1.0, 'trang_cau'), khoi([(a, b_ * q, z + h) for h, q in ((-1.7, .3), (0, 1)) for a, b_ in ((-.95, -w * .8), (.95, -w * .8), (.95, w * .8), (-.95, w * .8))], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], 'trang_cau')) for _ in (0,) if [K_.KH.append(K_.KH[-1] @ Matrix.Translation((p.x, p.y, 0)) @ Matrix.Rotation(math.radians(g), 4, 'Z'))]] and K_.KH.pop()
    # nhánh tây: vòng tròn khép kín
    r2 = [(-106, -23, zc), (-122, -26, zc), (-134, -32, 10.8), (-145, -41, 10.6), (-151, -54, 10.2), (-155, -68, 9.8), (-153, -83, 9.3), (-146, -95, 8.9), (-133, -105, 8.4), (-117, -109, 7.9), (-101, -105, 7.4), (-89, -94, 7.0), (-83, -80, 6.6), (-83, -62, 6.2), (-91, -49, 5.8), (-105, -42.5, 5.4), (-120, -42, 5.0), (-131, -48, 4.5), (-138, -60, 3.9), (-141, -76, 3.0), (-146, -96, 1.8), (-154, -118, .6), (-162, -138, .1)]
    W2 = duong_cau(r2, 10.4, 1.4); W1 = duong_cau([(-98, -15, zd), (-112, -18, zd), (-122, -26, 5.3), (-128, -40, 4.8), (-130, -60, 3.7), (-134, -80, 2.4), (-141, -102, .9), (-149, -122, .1)], 8.6, 1.3) if 0 else None
    for i in range(6, 118, 8): p = W2[i]; p.z > 4.2 and (tien(p.x, p.y, [(.8, 0), (.8, p.z - 1.9)], 'bt_xam', 14), hop(p.x - 1.4, p.x + 1.4, p.y - 1.4, p.y + 1.4, p.z - 2.2, p.z - 1.3, 'bt_xam'))
    don_canh('tan_son_nhat', lambda x, y: y > 5 or (x > -120 and y > -122 and x + y * .2 > 18) or x < -120 and y > -140, lambda x, y: x < -175 and -150 < y < 120 or 195 < x < 345 and -150 < y < -60 or y > 100, lambda x, y: y > 60)
    nha_xe_t3(R); quanh_t3(R)
def nha_xe_t3(R):
    """Nhà để xe đầu tây: khối nhiều tầng ôm lỗ tròn, mở về phía vòng cầu."""
    c_ = (-232, -34); NG = [(-189, 36), (-307, 36), (-307, -74), (-302, -86), (-292, -92), (-240, -118), (-226, -122), (-214, -112), (-204, -92)]; a0, a1 = -38, 292
    vong = [(c_[0] + 31 * C_(math.radians(a)), c_[1] + 31 * S_(math.radians(a))) for a in [a0 + (a1 - a0) * i / 40 for i in range(41)]]; goc = lambda p: math.degrees(math.atan2(p[1] - c_[1], p[0] - c_[0])) % 360
    ngoai = lambda a, k=0: next((Vector(c_) + (Vector((C_(math.radians(a)), S_(math.radians(a)))) * (t - k)) for t in [30 + .5 * q for q in range(260)] if not trong(NG, c_[0] + t * C_(math.radians(a)), c_[1] + t * S_(math.radians(a)))), Vector(c_)); A = [a0 + (a1 - a0) * i / 90 for i in range(91)]
    def vong_(k0, k1, z0, z1, m):
        V = []
        for a in A: q = ngoai(a, k1); p = Vector(c_) + Vector((C_(math.radians(a)), S_(math.radians(a)))) * (31 + k0); V += [(*p, z0), (*q, z0), (*q, z1), (*p, z1)]
        khoi(V, [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j)[::-1] for i in range(90) for j in range(4)] + [(0, 1, 2, 3), (363, 362, 361, 360)], m)
    for t in range(4): vong_(0, 0, t * 3.9 + 2.9, t * 3.9 + 4.6, 'bt_xam')
    vong_(2.2, 2.2, 0, 15.6, 'kinh_toi'); vong_(-.8, -.8, 16.3, 17.4, 'mai_t3'); lt([(-196, -52), (-160, -36), (-166, -22), (-204, -40)], 0, 11.5, 'bt_xam'); hop(-200, -146, -18, 34, 0, 14.0, 'bt_xam'); hop(-201, -145, -19, 35, 14.0, 14.9, 'mai_t3'); [hop(-201.2, -144.8, -19.2, 35.2, z, z + 1.4, 'kinh_toi') for z in (3, 7, 11)]; lt(tron(c_, 30, 40), 0, .06, 'co'); [cay('dua', c_[0] + 14 * C_(t), c_[1] + 14 * S_(t), .8, lon=True) for t in (0, 1.3, 2.6, 3.9, 5.2)]
def quanh_t3(R):
    """Sân trước, bãi xe, cây, tháp nước, sân đỗ máy bay (cây và xe là minh họa)."""
    SAN = [(-80, -34), (0, -34), (30, -44), (62, -66), (128, -96), (146, -110), (150, -128), (170, -112), (262, -56), (290, -34), (300, -12), (296, 4), (282, 10), (206, 26), (190, 26), (190, 6), (-100, 6), (-100, -34)]; lt(SAN, -.25, .04, 'nhua_san'); hop(189, 332, 24, 62, -.2, .05, 'nhua_san'); hop(320, 345, -20, 112, -.2, .05, 'nhua_san'); lt([(-200, -330), (175, -330), (150, -150), (128, -100), (62, -70), (30, -48), (-80, -46), (-200, -150)], -.3, -.02, 'co_kho'); lt([(345, -200), (900, -200), (900, 108), (345, 108)], -.3, .0, 'dat_vuon'); lt([(-170, -330), (60, -330), (96, -140), (40, -64), (-70, -52), (-160, -150)], -.3, .0, 'dat_vuon'); dai([(-20, -330), (-6, -150), (-2, -44)], 9, -.2, .06, 'nhua_san'); dai([(170, -116), (60, -168), (-30, -200), (-170, -245)], 16, -.2, .05, 'nhua_san')
    lt([(-80, -44), (0, -43), (30, -46), (206, -47), (208, -33), (-80, -26)], -.2, .10, 'mun_do'); dai([(-80, -44), (0, -43), (30, -46), (206, -47)], .3, 0, .26, 'da'); [lt([(x, -44.5), (x + 13, -44.8), (x + 13, -39), (x, -39)], .1, .16, 'co') for x in range(-60, 200, 24)]; [cay('cha_la' if 0 else 'dua_kieng', x, -41 + 1.5 * (i % 2), .85) for i, x in enumerate(range(-66, 206, 9))]; [bui_xen(x, -37.5 + R.uniform(-2, 2), R.uniform(.9, 1.6)) for x in range(-64, 204, 4)]
    [hop(110 + 3.0 * i, 110.12 + 3.0 * i, y, y + 5.4, .04, .065, 'trang') for i in range(28) for y in (-56, -70)]; hop(110, 194, -64.4, -64.25, .04, .065, 'trang'); [hop(212 + 3 * i, 212.12 + 3 * i, y, y + 5.2, .04, .065, 'trang') for i in range(16) for y in (-26, -14, -2)]; [hop(212, 257, y, y + .12, .04, .065, 'trang') for y in (-20.8, -8.8, 3.2)]
    may_ = _mau_('xm_t3', lambda: (hop(-.09, .09, -.75, .75, .25, .75, 'dem_mb'), hop(-.13, .13, -.2, .65, .72, .85, 'dem_mb'), hop(-.32, .32, .5, .58, .95, 1.02, 'dem_mb'), hop(-.10, .10, .45, .72, .5, .9, 'do_mb'))); [dat_(may_, x, y, .04) for x in [86 + .85 * i for i in range(44)] for y in (-86, -83.4, -80.2, -77.6, -74.4, -71.8) if R.random() < .85 and y > -96 + (112 - x) * .75]
    lt([(66, -69), (88, -80), (100, -86), (84, -66)], .02, .5, 'mun_do'); [cay('dua_kieng', x, y, .7) for x, y in ((74, -71), (84, -73), (80, -69), (90, -79))]
    L_ = (('con', 'trang'), ('gam_cao', 'den'), ('con', 'bac'), ('con', 'do'), ('gam_cao', 'trang')); [R.random() < .5 and xe_o(*L_[R.randrange(5)], 111.6 + 3 * i, y + 2.6, 90, .05) for i in range(27) for y in (-56, -70)]; [R.random() < .3 and xe_o(*L_[R.randrange(5)], 213.6 + 3 * i, y + 2.6, 90, .05) for i in range(15) for y in (-26, -14, -2)]; [R.random() < .6 and xe_o(*L_[R.randrange(5)], x, ycau(x) + e, 0, 11.07) for x in range(-96, 172, 9) for e in (5.2, 15.4)]
    # dải cây quanh các nhánh đường, tháp nước sắt màu hồng, mái tôn sát đường
    [cay(('sao_den', 'xa_cu', 'me_tay', 'viet', 'xa_cu')[i % 5], x, y, R.uniform(.75, 1.1), 0, R.uniform(0, 360), lon=True) for i, (x, y) in enumerate([(196 + 9 * (j % 5) + R.uniform(-3, 3), -122 - 9 * (j // 5) + R.uniform(-3, 3)) for j in range(25)] + [(x, -62 + R.uniform(-6, 6)) for x in range(-66, 20, 11)] + [(R.uniform(-90, 118), R.uniform(-215, -72)) for _ in range(120)] + [(R.uniform(110, 186), R.uniform(-215, -138)) for _ in range(34)]) if (abs(x - 191) > 7 or abs(y + 155) > 9) and abs(x + 4) > 8 and y + 116 + (170 - x) * .47 < -9 or (y + 116 + (170 - x) * .47 > 10 and abs(x + 4) > 8 and x < 100 and abs(x - 191) > 7)]
    with khung(191, -155): [ong([(3.9 * a, 3.9 * b_, 0), (2.7 * a, 2.7 * b_, 17)], .22, .22, 'thap_hong', 6) for a, b_ in [(C_(PI * i / 4), S_(PI * i / 4)) for i in range(8)]]; [thanh(((3.9 - z * .07) * C_(PI * i / 4), (3.9 - z * .07) * S_(PI * i / 4), z), ((3.9 - (z + 4) * .07) * C_(PI * (i + 1) / 4), (3.9 - (z + 4) * .07) * S_(PI * (i + 1) / 4), z + 4), .14, .14, 'thap_hong') for z in (0, 4, 8, 12) for i in range(8)]; tien(0, 0, [(4.3, 16.6), (4.5, 17.2), (4.5, 22.5), (4.2, 22.8), (.3, 23.6)], 'thap_hong', 28)
    for x, y, w, d, m, g in ((214, -118, 7, 22, 'cam', -28), (236, -108, 9, 18, 'ton_xl', -28), (256, -98, 9, 17, 'ton_nau', -28), (276, -90, 10, 16, 'ton_xam', -28), (292, -78, 5, 12, 'ton_xam', -28)):
        with khung(x, y, g): hop(-w + .6, w - .6, -d / 2, d / 2, 0, 5.2, 'ng_kem'); khoi([(a, b_, z) for b_ in (-d / 2 - .6, d / 2 + .6) for a, z in ((-w, 5.1), (0, 7.4), (w, 5.1))], [(0, 1, 4, 3), (1, 2, 5, 4), (0, 2, 1), (3, 4, 5)], m)
    N_ = [(28, -92, 0), (34, -112, 0), (-28, -96, 5), (-40, -120, 5), (-58, -84, 0), (40, -134, 4)]
    for x, y, g in N_:
        with khung(x, y, 90 + g): hop(-9, 9, -4.2, 4.2, 0, 4.2, 'kem_t3'); khoi([(a, b_, z) for a in (-9.8, 9.8) for b_, z in ((-5, 4.0), (0, 7.0), (5, 4.0))], [(0, 3, 4, 1), (1, 4, 5, 2), (0, 1, 2), (5, 4, 3)], 'ngoi_t3')
    # thành phố thấp tầng ở chân trời, dải cây ven sân bay (minh họa)
    Q_ = [[], [], []]; [Q_[i % 3].append((R.uniform(-2500, 1200), 1180 + 1200 * R.random() ** 1.3, R.uniform(8, 22), R.uniform(8, 22), R.choice((5, 7, 8, 10, 12, 14)) if R.random() < .985 else R.uniform(28, 60))) for i in range(6500)]; [Q_[i % 3].append((R.uniform(-1700, -520), R.uniform(150, 1150), R.uniform(8, 20), R.uniform(8, 20), R.choice((5, 7, 9, 12)))) for i in range(1500)]; [khoi_xa(q, m) for q, m in zip(Q_, ('nha_xa1', 'nha_xa2', 'nha_xa3'))]; khoi_xa([(R.uniform(-2300, 1900), 1130 + R.gauss(0, 22), R.uniform(8, 22), R.uniform(8, 18), R.uniform(5, 11)) for _ in range(900)], 'cay_xa')
    # sân đỗ, đường lăn, cỏ khô, đường băng
    lt([(-420, 108), (520, 108), (520, 330), (-420, 330)], -.2, .03, 'san_do2'); lt([(-2300, 330), (2300, 330), (2300, 1500), (-2300, 1500)], -.35, .0, 'co_kho'); [lt(cn(-2300, 2300, y0, y1), -.2, .04, 'san_do2') for y0, y1 in ((408, 436), (610, 672), (980, 1040))]; [lt([(x, 320), (x + 34, 320), (x + 34 + k, 1000), (x + k, 1000)], -.2, .035, 'san_do2') for x, k in ((-380, 0), (-60, 160), (300, -160), (480, 0), (-900, 200), (1100, -200))]; [hop(x, x + .4, 124, 326, .03, .05, 'vach_vang' if 'vach_vang' in M else 'vach') for x in range(-240, 480, 48)]
    for i, x in enumerate((-190, -142, -94, -20, 28, 100, 148, 196, 268)): i % 3 != 2 and may_bay(x, 152, 270, ('do_mb', 'xanh_mb', 'do_mb', 'thep_t')[i % 4]); ong([(x + 6, 107, 6.0), (x + 9, 124, 5.4), (x + 4, 134, 5.2)], 1.7, 1.6, 'trang_cau', 8); tien(x + 9, 124, [(.4, 0), (.4, 4)], 'bt_xam', 8)
    for x in range(-240, 420, 110): tien(x, 178, [(.3, 0), (.18, 24)], 'thep_t', 8); hop(x - 1.4, x + 1.4, 177, 179, 24, 24.8, 'thep_t')

# ---------------- Cầu Rồng
def vat_lieu_rong():
    M.update(gach_cam=gach_lat('gach_cam', (.42, .175, .055), (.50, .225, .080), (.25, .13, .07), .40, .20, .85, .5), thep_lam=vl('thep_lam', (.17, .20, .235), .5, .3), lan_thep=vl('lan_thep', (.30, .33, .355), .32, .75), tau_xanh=vl('tau_xanh', (.020, .115, .30), .5), tau_do=vl('tau_do', (.33, .045, .030), .55), co_la1=vl('co_la1', (.55, .03, .03), .6), co_la2=vl('co_la2', (.03, .30, .06), .6), co_la3=vl('co_la3', (.03, .08, .42), .6), kinh_cc=tuong_cua('kinh_cc', (.42, .44, .46), (.030, .075, .11), (.075, .15, .20), 3.2, 3.5, .84, .74), cc_kem=tuong_cua('cc_kem', (.62, .58, .50), (.045, .065, .08), (.12, .15, .17), 3.4, 3.4, .55, .5), cc_trang=tuong_cua('cc_trang', (.66, .67, .67), (.05, .08, .10), (.12, .17, .20), 3.0, 3.4, .62, .55))
    M['lan_thep']['be_mat'] = 'khong'
def thap_nen(x, y, w, d, h, m, g=0):
    """Cao ốc nền: thân lưới cửa, tầng kỹ thuật, đế rộng."""
    with khung(x, y, g): hop(-w / 2, w / 2, -d / 2, d / 2, -1, h, m); hop(-w / 2 - .4, w / 2 + .4, -d / 2 - .4, d / 2 + .4, h, h + 1.2, 'mai_xam' if 'mai_xam' in M else 'xam'); hop(-w * .28, w * .28, -d * .28, d * .28, h + 1.2, h + 5, m); hop(-w * .75, w * .75, -d * .75, d * .75, -1, min(12, h * .3), m)
def tau_ca(x, y, g, s=1.0, m='tau_xanh'):
    """Tàu cá gỗ sơn xanh miền Trung, dài khoảng 15 m."""
    with khung(x, y, g, -1.0):
        P = [(-7.5, 1.9, 1.7), (-4, 2.3, 1.25), (1, 2.4, 1.2), (4.5, 1.7, 1.7), (7.8, .08, 2.9)]; V = []
        for a, w, h in P: V += [(a * s, -w * .55 * s, -.3), (a * s, w * .55 * s, -.3), (a * s, w * s, h * s), (a * s, -w * s, h * s)]
        khoi(V, [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j)[::-1] for i in range(4) for j in range(4)] + [(0, 1, 2, 3)], m); hop(-6.2 * s, -1.2 * s, -1.5 * s, 1.5 * s, 1.2 * s, 3.6 * s, 'tau_do' if m == 'tau_xanh' else 'tau_xanh'); hop(-6.6 * s, -.8 * s, -1.8 * s, 1.8 * s, 3.6 * s, 3.8 * s, 'ton_xam'); [tien(a * s, 0, [(.09, 1.2 * s), (.05, h * s)], 'go', 6) for a, h in ((2.6, 7.5), (-3.6, 6.4))]; thanh((2.6 * s, 0, 7 * s), (7.4 * s, 0, 3 * s), .04, .04, 'thep_t')
def la_nhon(p, d, u, L, H, day, m='vang_rong'):
    """Vảy nhọn đứng dọc thân: chân dài L theo -d, mũi cao H hất về đuôi."""
    n = d.cross(u) * day / 2; P = [p + d * L * .5, p - d * L * .30, p - d * L * .82 + u * H, p + d * L * .02 + u * H * .52]; khoi([tuple(q + n) for q in P] + [tuple(q - n) for q in P], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m)
def vang_kt():
    """Vàng nghệ ngả chanh như ảnh chụp ban ngày, thay màu cam cũ."""
    M.update(vang_rong=nhieu('vang_rong', (.47, .315, .004), (.55, .37, .006), .4, .42))
def cau_rong():
    """Cầu Rồng (2013): 666 x 37,5 m; ba nhịp giữa có thân rồng năm ống thép vồng lên mặt cầu rồi chui xuống hai bên trụ, đuôi xòe như hoa ở bờ tây."""
    vat_lieu_kt(); vat_lieu_rong(); vang_kt(); z = lambda x: 12.0 - 5.5 * (abs(x) / 340) ** 2; B = 18.75; X = [-333 + 9 * i for i in range(75)]; T_ = [Vector((x, 0, z(x))) for x in X]; R = random.Random(3); Y = Vector((0, 1, 0))
    # mặt cầu: hộp giữa, bản mỏng, sườn hẫng thép, vỉa hè gạch cam, lan can ống
    quet(T_, [(-6.4, -3.1), (6.4, -3.1), (7.4, -.6), (-7.4, -.6)], 'thep_lam'); quet(T_, [(-B, -.45), (B, -.45), (B, 0), (-B, 0)], 'bt_cau'); quet(T_, [(-B + 2.6, 0), (B - 2.6, 0), (B - 2.6, .05), (-B + 2.6, .05)], 'nhua_tp')
    for s in (-1, 1):
        a, b_ = sorted((s * (B - 2.6), s * (B - .3))); quet(T_, [(a, 0), (b_, 0), (b_, .22), (a, .22)], 'gach_cam'); a, b_ = sorted((s * (B - 2.85), s * (B - 2.6))); quet(T_, [(a, 0), (b_, 0), (b_, .25), (a, .25)], 'bt_cau'); a, b_ = sorted((s * (B - .3), s * (B + .05))); quet(T_, [(a, -.75), (b_, -.75), (b_, .34), (a, .34)], 'bt_cau'); quet(T_, [(s * (B - .5) - .12, -.95), (s * (B - .5) + .12, -.95), (s * (B - .5) + .12, -.45), (s * (B - .5) - .12, -.45)], 'thep_lam')
        for e, h, r in ((.02, .62, .035), (.10, .82, .035), (.17, 1.02, .035), (.20, 1.22, .035), (.08, 1.44, .062)): ong([(p.x, s * (B - .1 + e), p.z + h) for p in T_], r, r, 'lan_thep', 6)
        for i in range(333): x = -332 + 2 * i; zz = z(x); [thanh((x, s * (B - .1 + e0), zz + h0), (x, s * (B - .1 + e1), zz + h1), .07, .13, 'thep_lam') for (e0, h0), (e1, h1) in zip(((-.02, .3), (.10, .8), (.20, 1.15)), ((.10, .8), (.20, 1.15), (.06, 1.42)))]
        for i in range(133): x = -330 + 5 * i; zz = z(x); y = s * 6.8; w = s * (B - .5); khoi([(x + e, *q) for e in (-.14, .14) for q in ((y, zz - 2.6), (w, zz - .95), (w, zz - .42), (y, zz - .42))], [(0, 1, 2, 3)[::-s], (4, 5, 6, 7)[::s], (0, 4, 5, 1)[::-s]], 'thep_lam')
        for e in (5.9, 9.2, 12.4): [quet([Vector((x, 0, z(x))), Vector((x + 4, 0, z(x + 4)))], [(s * e - .07, .05), (s * e + .07, .05), (s * e + .07, .07), (s * e - .07, .07)], 'trang') for x in range(-330, 326, 10)]
        [quet(T_, [(s * e - .08, .05), (s * e + .08, .05), (s * e + .08, .07), (s * e - .08, .07)], 'trang') for e in (2.75, B - 3.15)]
    # trụ sông: khối bê tông to đầu tròn, thân rồng cắm vào hai đầu
    for x, a, b_ in ((228, 10.5, 5.6), (100, 11.5, 6.0), (-100, 11.5, 6.0), (-228, 9.5, 5.4)):
        tr = lambda k, e=0: [(x + (a - b_) * (1 if C_(t) > 0 else -1) * (abs(C_(t)) > 1e-6) + (b_ + e) * C_(t) * k, (b_ + e) * S_(t) * k) for t in [2 * PI * i / 40 + .001 for i in range(40)]]; lt(tr(1), -5, z(x) - 3.0, 'bt_cau'); lt(tr(1, .5), z(x) - 3.4, z(x) - 2.9, 'bt_cau')
    for x in (-292, 290): [hop(x - 1.2, x + 1.2, y - 2.4, y + 2.4, -4, z(x) - 3.0, 'bt_cau') for y in (-5.5, 5.5)]; hop(x - 1.3, x + 1.3, -9, 9, z(x) - 4, z(x) - 3.0, 'bt_cau')
    # tim thân rồng (x, cao so với mặt cầu)
    K = [(-254.5, 7.6), (-252.6, 4.6), (-248.6, .8), (-241, -3.0), (-228, -5.6), (-216, -2.8), (-208, 1.6), (-196, 6.6), (-181, 10.4), (-166, 11.5), (-151, 10.4), (-137, 6.6), (-125, 1.2), (-114, -3.2), (-100, -6.0), (-88, -2.0), (-76, 6.5), (-58, 15.8), (-32, 23.4), (0, 26.0), (32, 23.4), (58, 15.8), (76, 6.5), (88, -2.0), (100, -6.0), (112, -3.2), (122, 1.6), (134, 8.0), (150, 12.8), (166, 14.3), (182, 12.8), (197, 8.0), (208, 1.8), (216, -2.8), (228, -5.6), (240, -5.0)]
    Q = [Vector((x, 0, z(x) + h)) for x, h in cr(K, 7)]; n = len(Q); hg = lambda i: (Q[min(n - 1, i + 1)] - Q[max(0, i - 1)]).normalized(); up = lambda d: Vector((-d.z, 0, d.x)) if d.x > 0 else Vector((d.z, 0, -d.x)); GOC = (-78, -39, 0, 39, 78); day_ = lambda i: min(1, .74 + .26 * i / 40)
    diem_ = lambda i, g, k=1.0: Q[i] + (Y * 1.72 * S_(math.radians(g)) + up(hg(i)) * 1.95 * C_(math.radians(g))) * k * day_(i)
    for g in GOC: ong([tuple(diem_(i, g)) for i in range(n)], .60, .60, 'vang_rong', 14)
    L = [0]
    for a, b_ in zip(Q, Q[1:]): L.append(L[-1] + (b_ - a).length)
    def tai(l): i = next((i for i in range(1, n) if L[i] >= l), n - 1); return i
    tren = lambda i: Q[i].z - z(Q[i].x) > 1.2 and Q[i].x > -246
    for j in range(int(L[-1] / 4)):                # khung giằng hình móng ngựa
        i = tai(j * 4 + 2)
        if tren(i): p = [diem_(i, g, .80) for g in GOC]; [thanh(tuple(a), tuple(b_), .20, .34, 'vang_dam') for a, b_ in zip(p, p[1:])]; thanh(tuple(p[0]), tuple(p[-1]), .16, .22, 'vang_dam')
    for j in range(int(L[-1] / 2.1)):              # vảy nhọn chồng lớp, mũi hất về đuôi
        i = tai(j * 2.1)
        if not tren(i): continue
        d = hg(i); u = up(d)
        for g in ((-40, 40) if j % 2 else (0, -78, 78)): a = math.radians(g); r = (Y * S_(a) + u * C_(a)).normalized(); la_nhon(diem_(i, g) + r * .45, d, r, 5.0 if abs(g) < 60 else 3.6, (2.0 if abs(g) < 60 else 1.0) * day_(i), .16)
    for x0, x1, m in ((-72, 72, 19), (-197, -135, 8), (135, 197, 8)):               # dây treo từng cặp
        for j in range(m): x = x0 + (x1 - x0) * j / (m - 1); h = next((p for p in Q if p.x >= x), Q[-1]).z; [cap((x + e * .5, s * 1.3, h - .3), (x + e * 1.9, s * 2.1, z(x) + .45), .055) for s in (-1, 1) for e in (-1, 1)]
    for x, e in ((-246, -1), (-209, 1), (-124.5, -1), (-82, 1), (82, -1), (121.5, 1), (209, -1)):       # bệ bê tông trắng ôm chân vồng
        w = 2.75; a, b_ = x - e * 6.0, x + e * 4.2; khoi([(a, -w, z(a) + .2), (b_, -w, z(b_) + .2), (b_, w, z(b_) + .2), (a, w, z(a) + .2), (x - e * 2.4, -w * .92, z(x) + 1.9), (x + e * 2.6, -w * .92, z(x) + 1.5), (x + e * 2.6, w * .92, z(x) + 1.5), (x - e * 2.4, w * .92, z(x) + 1.9)], [f[::e] for f in ((4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))], 'trang_cau')
    for x0, x1 in ((254, 332), (-332, -252), (-205, -128), (126, 205), (212, 246), (-242, -212), (-120, -86), (86, 118), (-78, 78)): m = max(2, int((x1 - x0) / 8)); P = [Vector((x0 + (x1 - x0) * i / m, 0, 0)) for i in range(m + 1)]; P = [Vector((p.x, 0, z(p.x))) for p in P]; quet(P, [(-2.35, .02), (2.35, .02), (2.35, .55), (-2.35, .55)], 'bt_cau'); quet(P, [(-2.05, .5), (2.05, .5), (2.05, .60), (-2.05, .60)], 'gach_cam')
    # đuôi: thân ống dựng đứng, xòe ba lớp cánh như hoa sen (số cánh là minh họa)
    c0 = Q[2]; d = Vector((-.34, 0, .94)).normalized(); e1 = Vector((d.z, 0, -d.x)); ong([tuple(c0 - d * 1.2), tuple(c0 + d * 2.0)], 1.5, 1.7, 'vang_dam', 18)
    def canh_hoa(a, l0, dai_, rong, ngua, m):
        r = Y * C_(a) + e1 * S_(a); t = d.cross(r); V = []; k = 8; W = (.55, .85, 1.0, 1.0, .90, .72, .48, .22, .02)
        for i in range(k + 1): f = i / k; c_ = c0 + d * (l0 + dai_ * f * (1 - .16 * ngua * f)) + r * (1.35 + ngua * dai_ * .55 * f * f); w = rong * W[i] / 2; V += [tuple(c_ - t * w + r * .10), tuple(c_ + r * -.10), tuple(c_ + t * w + r * .10), tuple(c_ + t * w + r * .24), tuple(c_ + r * .06), tuple(c_ - t * w + r * .24)]
        F = [(i * 6 + j, i * 6 + (j + 1) % 6, i * 6 + 6 + (j + 1) % 6, i * 6 + 6 + j) for i in range(k) for j in range(6)]; khoi(V, F, m); khoi(V, [f[::-1] for f in F], m)
    for lop, (so, l0, dai_, rong, ngua) in enumerate(((8, -1.6, 3.6, 1.7, 1.0), (8, -.4, 4.4, 1.9, .72), (6, .6, 5.0, 2.0, .38))): [canh_hoa(2 * PI * (i + lop * .5) / so, l0, dai_, rong, ngua, 'vang_rong') for i in range(so)]
    co_rong(z); dau_rong(267.5, z(267) + 9.0)
    for i, x in enumerate(range(-318, 330, 27)):   # cột đèn hoa văn có cờ
        for s in (-1, 1):
            zz = z(x) + .3; y = s * (B - .75); tien(x, y, [(.17, zz), (.10, zz + 1.2), (.08, zz + 8.6)], 'thep_lam', 10); ong([(x, y, zz + 8.4), (x, y + s * .5, zz + 9.3), (x, y - s * .1, zz + 10.0), (x, y - s * 1.6, zz + 9.9), (x, y - s * 2.6, zz + 9.5)], .07, .05, 'thep_lam', 6); hop(x - .16, x + .16, min(y - s * 2.3, y - s * 3.1), max(y - s * 2.3, y - s * 3.1), zz + 9.38, zz + 9.52, 'thep_t'); ong([(x, y - s * .1, zz + 7.2), (x, y - s * .7, zz + 7.0), (x, y - s * .8, zz + 6.5), (x, y - s * .4, zz + 6.2)], .04, .03, 'thep_lam', 5)
    for i, x in enumerate(range(-310, 320, 9)): s = 1 if i % 2 else -1; y = s * (B - .2); zz = z(x) + .3; thanh((x, y, zz), (x, y, zz + 3.9), .04, .04, 'lan_thep'); hop(x + .03, x + .85, y - .015, y + .015, zz + 2.65, zz + 3.8, ('co_la1', 'co_la2', 'co_la3')[i % 3])
    LX = (('con', 'trang'), ('gam_cao', 'den'), ('con', 'bac'), ('con', 'do'), ('gam_cao', 'trang')); [xe_o(*LX[R.randrange(5)], x, s * y, 0 if s < 0 else 180, z(x) + .06) for x in range(-300, 320, 19) for s in (-1, 1) for y in (R.choice((4.3, 7.6, 10.8)),) if R.random() < .62]
    return z
def s_cau_rong():
    """Hai bờ sông Hàn: cao ốc nền, tàu cá, tàu khách (vị trí minh họa theo ảnh chụp)."""
    import bieu_tuong as B, bieu_tuong_san as S; R = random.Random(12)
    if os.environ.get('TRONG') != '1':
        G_ = song_rieng('cau_rong', (.022, .060, .078)); L_ = loc_cua('cau_rong'); BO = [L_(p) for g in G_ for p in g.exterior.coords]; bo_ = lambda y: max([a[0] + (b_[0] - a[0]) * (y - a[1]) / (b_[1] - a[1]) for a, b_ in zip(BO, BO[1:]) if (a[1] - y) * (b_[1] - y) < 0 and a[0] < 520] or [272]); S.DOI['da_nang'] = (0, 2100); M.update(nui_dn=nhieu('nui_dn', (.050, .075, .100), (.065, .092, .120), .004, .95)); n, m = 260, 8
        for r0, h, p in ((2150, 150, 0), (2480, 270, 1.7)): V = [((r0 + 170 * j / m) * C_(t), (r0 + 170 * j / m) * S_(t), -2 + h * S_(PI / 2 * j / m) * max(.03, .38 + .26 * S_(3 * t + 1 + p) + .20 * S_(7 * t + 2.2 * p + 2) + .11 * S_(17 * t + p) + .06 * S_(41 * t))) for t in [PI * .42 + PI * 1.0 * i / n for i in range(n + 1)] for j in range(m + 1)]; F = [(i * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) * (m + 1) + j + 1, (i + 1) * (m + 1) + j) for i in range(n) for j in range(m)]; khoi(V, F + [f[::-1] for f in F], 'nui_dn')
        lt(nghich_([(bo_(y) + 6, y) for y in range(-420, -90, 15)] + [(560, -105), (560, -420)]), -.3, .035, 'co'); lum_cay([(x, y, r_) for x, y, r_ in [(R.uniform(300, 560), R.uniform(-420, -100), R.uniform(1.8, 5)) for _ in range(420)] if x > bo_(y) + 34 and abs(x - bo_(y) - 62) > 7], R); dai([(bo_(y) + 62, y) for y in range(-420, -90, 15)], 9, .0, .07, 'nhua', kin=False)
        [cay(('sao_den', 'xa_cu', 'sao_den', 'sao_den', 'bang_lang', 'xa_cu', 'sao_den')[i % 7], bo_(y) + 9 + 9 * j + R.uniform(-2, 2), y + R.uniform(-3, 3), R.uniform(.8, 1.15), 0, R.uniform(0, 360), lon=True) for i, (y, j) in enumerate([(y, j) for y in range(-330, 260, 13) for j in range(3)]) if abs(y) > (85 if -90 < y < 0 else 26)]; MS = ('kinh_cc', 'cc_trang', 'cc_kem', 'cc_trang', 'kinh_cc')
    for i in range(52):
        x, y = -350 - abs(R.gauss(0, 520)), R.uniform(-1150, 1500)
        if abs(y) < 46: continue
        thap_nen(x, y, R.uniform(17, 30), R.uniform(17, 26), R.choice((30, 36, 42, 46, 52, 60, 68, 80, 100)) * R.uniform(.9, 1.1), MS[i % 5], R.uniform(-12, 12))
    for x, y, w, h, m in ((-372, 95, 30, 96, 'cc_trang'), (-395, 128, 26, 84, 'kinh_cc'), (-385, 330, 32, 105, 'kinh_cc'), (-372, 210, 24, 58, 'cc_kem'), (-380, -160, 28, 74, 'cc_kem')): thap_nen(x, y, w, w * .8, h, m)
    if len_den():
        tu_sang('vang_rong', (1, .40, .02), .035); tu_sang('vang_dam', (1, .34, .02), .03); [(tien(x, y, [(.09, 0), (.05, 5.4)], 'lan_thep', 8), bau(x, y, 5.6, .24, .24, .24, 'den_cot2', 12, 8), den_roi((x, y, 5.2), (x - 1, y, 0), 2300, (1, .76, .48), .3, 150)) for x, y in ((294.5, -52), (292.5, -40), (290.5, -28), (277, -56), (275.5, -44), (274.5, -32), (289, -16))] if not M.update(den_cot2=phat('den_cot2', (1, .80, .55), 14)) else 0; M.update(day_xanh=phat('day_xanh', (.05, .12, 1), 5), den_cot=phat('den_cot', (1, .78, .50), 40)); zz = lambda x: 12.0 - 5.5 * (abs(x) / 340) ** 2
        for s in (-1, 1): quet([Vector((x, 0, zz(x))) for x in range(-330, 331, 10)], [(s * 18.0 - .06, -1.05), (s * 18.0 + .06, -1.05), (s * 18.0 + .06, -.93), (s * 18.0 - .06, -.93)], 'day_xanh'); [hop(x - .16, x + .16, *sorted((s * (18.0 - 2.35), s * (18.0 - 3.05))), zz(x) + 9.62, zz(x) + 9.67, 'den_cot') for x in range(-318, 330, 27)]
        [den_roi((x, s * 9, zz(x) + .6), (x, 0, zz(x) + 14), 2600, (1, .62, .20), .5, 95) for x in (-160, -40, 0, 40, 150, 180, 250, 262, 272) for s in (-1, 1)]
    if os.environ.get('TRONG') != '1': K0 = [(bo_(y), y) for y in range(-160, 24, 6)]; P = [(a + 2.2, y) for a, y in K0] + [(a + 15, y) for a, y in K0[::-1]]; lt(nghich_(P), -.3, .05, 'gach_cam'); [(tien(a + 1.6, y, [(.05, 0), (.05, 1.15)], 'lan_thep', 6)) for a, y in K0]; [ong([(a + 1.6, y, h) for a, y in K0], .035, .035, 'lan_thep', 6) for h in (.4, .75, 1.12)]
    for j in range(3):
        for i in range(7): tau_ca(36 + 9 * i + 26 * j, -150 - 24 * j + R.uniform(-3, 3), 80 + R.uniform(-9, 9), R.uniform(.9, 1.25), 'tau_xanh' if (i + j) % 5 else 'tau_do')
    for i in range(16): tau_ca(150 + 8 * (i % 6) + R.uniform(-2, 2) - 14 * (i // 6), -96 - 17 * (i // 6) + R.uniform(-3, 3), 80 + R.uniform(-14, 14), R.uniform(.9, 1.25), 'tau_xanh' if i % 5 else 'tau_do')
    with khung(20, 170, 20, -1): khoi([(a, b_, h) for h, k in ((0, .8), (2.2, 1)) for a, b_ in ((-16 * k, -4 * k), (13 * k, -4 * k), (18 * k, 0), (13 * k, 4 * k), (-16 * k, 4 * k))], [(i, (i + 1) % 5, 5 + (i + 1) % 5, 5 + i) for i in range(5)] + [(5, 6, 7, 8, 9)], 'trang_mb'); [hop(-14, 10 - 3 * j, -3.4, 3.4, 2.2 + 2.6 * j, 4.4 + 2.6 * j, 'kinh_toi') for j in (0, 1)]; [hop(-15, 11.5 - 3 * j, -3.9, 3.9, 4.3 + 2.6 * j, 4.6 + 2.6 * j, 'trang_mb') for j in (0, 1)]

# ---------------- Ga Bến Thành
GB = (-111.0, -55.0); GU = (.949, .316)              # tâm đĩa và hướng đường Trần Hưng Đạo, giao hội từ ảnh chụp (sai số khoảng 10 m)
def pq(u, v):
    """Điểm trên ảnh chụp thẳng đứng (1150 px) ra khung công trình, 10,7 px/m."""
    du, dv = (u - 653) / 10.7, (v - 318) / 10.7; a, b_ = -.9 * du - .44 * dv, .44 * du - .9 * dv; return (GB[0] + a * GU[0] + b_ * GU[1], GB[1] + a * GU[1] - b_ * GU[0])
def nghich_(P): return P if sum(a[0] * b_[1] - b_[0] * a[1] for a, b_ in zip(P, P[1:] + P[:1])) > 0 else P[::-1]
QT_ = [(-260, 470), (60, 215), (300, 60), (490, -10), (620, 30), (780, 110), (960, 220), (1150, 330), (1500, 520), (1520, 760), (1150, 960), (700, 1100), (330, 1100), (130, 768), (0, 600)]
def ga_ben_thanh():
    """Ga trung tâm Bến Thành: nhà lấy sáng hình đĩa phẳng, sáu vòng tam giác kính lục, vách kính lùi sâu, trên quảng trường gạch đỏ."""
    T = 'trang_ga'; M.update(trang_ga=vl('trang_ga', (.80, .81, .82), .30, .05), kinh_luc=kinh('kinh_luc', (.03, .24, .20), .03), kinh_vach=kinh('kinh_vach', (.72, .88, .82), .04), inox_ga=vl('inox_ga', (.30, .27, .23), .5, .6), lo_ga=vl('lo_ga', (.10, .095, .09), .8), ho_ga=vl('ho_ga', (.22, .225, .215), .7), gach_hong=gach_lat('gach_hong', (.36, .110, .095), (.46, .165, .140), (.26, .10, .09), .22, .11, .85, .5), gach_vg=gach_lat('gach_vg', (.62, .36, .10), (.72, .45, .16), (.40, .25, .1), .22, .11, .85, .5), da_sang=gach_lat('da_sang', (.50, .49, .46), (.58, .57, .54), (.30, .29, .28), 1.2, 1.2, .8, 0), ngoi_bt=vl('ngoi_bt', (.40, .075, .055), .75), kem_bt=vl('kem_bt', (.74, .52, .24), .8), san_song=vl('san_song', (.035, .16, .36), .7)); R = 13.9; rk = R * .78; rv = R * .80
    with khung(*GB, math.degrees(math.atan2(GU[1], GU[0]))):
        vanh((0, 0), rv - 1.6, rv + 1.3, .02, .16, 'da_hoa', n=96); vanh((0, 0), rv - .14, rv + .14, .16, .46, 'bt_cau', n=96); tien(0, 0, [(rv - 1.6, .10), (.1, .10)], 'ho_ga', 64); vanh((0, 0), rv - 1.75, rv - 1.55, .1, 1.15, 'bt_cau', n=72)
        n = 40; z0, z1 = .46, 4.25
        for i in range(n):
            a, b_ = 2 * PI * i / n, 2 * PI * (i + 1) / n; p = [(rv * C_(a), rv * S_(a), z0), (rv * C_(b_), rv * S_(b_), z0), (rv * C_(b_), rv * S_(b_), z1), (rv * C_(a), rv * S_(a), z1)]; khoi(p, [(0, 1, 2, 3)], 'kinh_vach'); thanh(((rv - .16) * C_(a), (rv - .16) * S_(a), z0), ((rv - .16) * C_(a), (rv - .16) * S_(a), z1), .07, .26, T); [hop_quay(rv + .02, a, z, .16, .05, .20, 'inox_ga') for z in (1.15, 3.3)]
        for i in range(20): a = 2 * PI * (i + .5) / 20; tien((rv - 1.2) * C_(a), (rv - 1.2) * S_(a), [(.17, .1), (.17, 4.3)], T, 14)
        for a in (PI + .10, -.6): [hop_quay(rv + .10, a + e, 2.05, .75, .08, 1.62, 'inox_ga') for e in (-.075, .075)]; hop_quay(rv + .12, a, 3.75, 1.75, .10, .14, 'inox_ga')
        # đĩa mái: mặt dưới dốc nhẹ ra ngoài, diềm cao gần một mét, mặt trên gần phẳng
        P = [(rv - 2.4, 4.20), (rv, 4.22), (R - .22, 4.62), (R - .02, 4.66), (R + .02, 5.45), (R - .10, 5.58), (R - .9, 5.66), (rk + .10, 5.78), (rk + .10, 5.70), (rk - .05, 5.70), (rk - .05, 5.3)]; m = 120; khoi([(r * C_(2 * PI * i / m), r * S_(2 * PI * i / m), z) for r, z in P for i in range(m)], [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(len(P) - 1) for i in range(m)], T); vanh((0, 0), rk - .05, rk + .10, 5.68, 5.72, 'thep_t', n=96)
        zs = lambda r: 5.72 + .42 * (1 - (r / rk) ** 2); RR = [rk * f for f in (.985, .815, .665, .535, .425, .33, .25)]; k = 24
        for i in range(24): a = 2 * PI * i / 24; thanh(((R - .5) * C_(a), (R - .5) * S_(a), 5.635), ((rk + .15) * C_(a), (rk + .15) * S_(a), 5.785), .02, .02, 'xam'); thanh((rv * C_(a), rv * S_(a), 4.225), ((R - .25) * C_(a), (R - .25) * S_(a), 4.60), .03, .03, 'xam'); thanh((R * 1.002 * C_(a), R * 1.002 * S_(a), 4.67), (R * 1.002 * C_(a), R * 1.002 * S_(a), 5.45), .02, .02, 'xam')
        for i in range(24):                      # mặt dưới: tam giác khoan lỗ và đèn tròn
            a = 2 * PI * (i + .5) / 24; h = PI / 24; q = lambda r, t: (r * C_(a + t), r * S_(a + t), 4.205 + .40 * max(0, (r - rv) / (R - .22 - rv)))
            for u in range(9):
                r = rv + .30 + .24 * u; w = h * (1 - u / 9) * .82; c = max(1, int(2 * w * r / .17)); [bau(*q(r, -w + 2 * w * (t + .5) / c), .035, .035, .012, 'lo_ga', 6, 3) for t in range(c)]
            i % 2 and bau(*q(R - .75, h), .13, .13, .02, 'inox_ga', 14, 4)
        for l in range(6):
            r0, r1 = RR[l], RR[l + 1]; h = PI / k
            for i in range(k):
                g = 2 * PI * (i + (l % 2) / 2) / k; pt = lambda r, t, d=0: Vector((r * C_(t), r * S_(t), zs(r) + d)); A, B_, C = pt(r0, g - h), pt(r0, g + h), pt(r1, g); D = pt(r1, g + 2 * h); khoi([tuple(p) for p in (C, B_, D)], [(0, 1, 2)], T); G = (A + B_ + C) / 3; Q = [G + (p - G) * .80 + Vector((0, 0, .03)) for p in (A, B_, C)]; khoi([tuple(p) for p in (A, B_, C, *Q)], [(0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], T); khoi([tuple(p) for p in Q], [(0, 1, 2)], 'kinh_luc'); [thanh(tuple(x_), tuple(y_), .05, .07, T) for x_, y_ in zip(Q, Q[1:] + Q[:1])]
        tien(0, 0, [(RR[6] + .02, zs(RR[6])), (RR[6] * .5, zs(0) + .06), (.62, zs(0) + .10), (.62, zs(0) + .34), (.48, zs(0) + .36), (.46, zs(0) + .12)], T, 48); tien(0, 0, [(.47, zs(0) + .13), (.01, zs(0) + .14)], 'kinh_luc', 24); [vanh((0, 0), r - .025, r + .025, zs(r) + .0, zs(r) + .07, T, n=72) for r in RR[:6]]
def hop_quay(r, a, z, w, d, h, m):
    """Hộp nhỏ áp lên mặt trụ bán kính r tại góc a."""
    with khung(r * C_(a), r * S_(a), math.degrees(a) + 90): hop(-w / 2, w / 2, -d / 2, d / 2, z - h / 2, z + h / 2, m)
def s_ga_ben_thanh():
    """Quảng trường: gạch hồng điểm ô vàng, bồn cỏ có họa tiết hoa, dải lát đá sáng và hàng cây trẻ."""
    R = random.Random(4); L = lambda P: nghich_([pq(*p) for p in P]); QT = L(QT_)
    if os.environ.get('TRONG') != '1': don_canh('ga_ben_thanh', lambda x, y: trong(QT, x, y), lambda x, y: trong(QT, x, y), lambda x, y: trong(QT, x, y))
    lt(QT, -.3, .10, 'da_sang'); dai(QT, .3, -.2, .14, 'da_hoa', kin=True); lt(L([(150, 480), (165, 345), (455, 130), (600, 165), (900, 358), (1150, 445), (1400, 560), (1300, 800), (1000, 960), (700, 1060), (440, 1010), (300, 768), (165, 575)]), .0, .125, 'gach_hong')
    BON = [[(455, 125), (508, 82), (578, 158), (516, 205)], [(200, 315), (285, 253), (343, 333), (265, 397)], [(88, 402), (165, 345), (226, 425), (152, 485)], [(165, 582), (403, 405), (511, 552), (283, 730)], [(380, 768), (565, 620), (650, 720), (640, 900), (500, 900)], [(735, 490), (905, 360), (1140, 440), (915, 620), (805, 585)], [(803, 606), (920, 628), (885, 668), (835, 655)]]
    for P in BON: lt(L(P), .0, .20, 'co'); dai(L(P), .16, .0, .30, 'gach_vg', kin=True)
    a0 = math.degrees(math.atan2(GU[1], GU[0])) + 27
    for u, v in ((453, 247), (402, 287), (480, 384), (346, 388), (221, 380), (273, 445), (199, 502), (440, 660), (513, 604), (366, 716), (634, 584), (683, 546), (708, 683), (760, 645), (830, 732), (915, 670), (1002, 601), (1090, 537)):
        with khung(*pq(u, v), a0): hop(-1.05, 1.05, -1.05, 1.05, .05, .135, 'gach_vg')
    for (u0, v0), (u1, v1) in (((310, 495), (408, 422)), ((250, 697), (362, 623)), ((378, 520), (440, 475)), ((785, 552), (828, 520)), ((868, 436), (948, 376)), ((996, 465), (1068, 410)), ((998, 500), (1104, 420))): p, q = Vector(pq(u0, v0)), Vector(pq(u1, v1)); n = int((q - p).length / .55); [hop(*(lambda c: (c.x - .14, c.x + .14, c.y - .55, c.y + .55))(p + (q - p) * i / n), .15, .24, 'da_hoa') for i in range(n)]
    for (u, v), m, k_ in [((q, w), 'hong', 17) for q, w in ((285, 545), (330, 550), (268, 588), (297, 612), (340, 590), (390, 540), (420, 535), (393, 575), (425, 580), (440, 555))]: [khom_hoa(*pq(u + R.uniform(-k_, k_), v + R.uniform(-k_, k_)), m, .8, .2) for _ in range(9)]
    for g in range(7):
        for t in range(8): r = 26 + 5.5 * t; w = 15 * S_(PI * (t + .6) / 8.6); a = 2 * PI * g / 9 - .9; [bui_xen(*pq(900 + r * C_(a) - e * w * S_(a), 468 + r * S_(a) + e * w * C_(a)), .55) for e in (-1, 0, 1)]
    [khom_hoa(*pq(900 + R.uniform(-15, 15), 468 + R.uniform(-15, 15)), 'vang', .8, .2) for _ in range(16)]
    for i, (u, v) in enumerate(((30, 575), (80, 285), (150, 220), (232, 158), (318, 98), (398, 38), (563, 62), (620, 90), (682, 120), (762, 155), (806, 220), (878, 256), (957, 293), (1003, 318), (1075, 352), (1138, 382), (108, 660), (173, 742), (1230, 420), (1320, 470))):
        with khung(*pq(u, v), a0): lt(cn(-.8, .8, -.8, .8), .0, .22, 'co'); dai(cn(-.85, .85, -.85, .85), .18, .0, .32, 'da_hoa', kin=True)
        cay(('sao_den', 'bang_lang')[i % 2], *pq(u, v), .34, .15, 40 * i, lon=False)
    for u, v in ((305, 320), (450, 495), (825, 590), (625, 735), (770, 95), (1068, 290)): x, y = pq(u, v); tien(x, y, [(.14, .1), (.09, 1.2), (.06, 7.6)], 'thep_t', 10); [bau(x + e * .75, y, 7.5, .22, .22, .24, 'nh_trang' if 'nh_trang' in M else 'trang', 12, 8) for e in (-1, 1)]; thanh((x - .8, y, 7.2), (x + .8, y, 7.2), .06, .06, 'thep_t')
    LX = (('con', 'trang'), ('gam_cao', 'den'), ('con', 'bac'), ('con', 'do'), ('gam_cao', 'trang'), ('ban_tai', 'xam')); g = math.degrees(math.atan2(GU[1], GU[0]))
    for i in range(16): a, b_ = -34 + 8.2 * i + R.uniform(-1.5, 1.5), (26.5, 30.0, 38.6, 42)[i % 4]; xe_o(*LX[i % 6], GB[0] + a * GU[0] + b_ * GU[1], GB[1] + a * GU[1] - b_ * GU[0], g + (0 if b_ > 34 else 180), .07)
# ---------------- Cầu Nhật Tân
def vat_lieu_nt():
    M.update(bt_nt=nhieu('bt_nt', (.44, .425, .395), (.52, .505, .47), .12, .8), do_nt=vl('do_nt', (.56, .022, .060), .5), neo_nt=vl('neo_nt', (.055, .035, .035), .5), bt_nt2=nhieu('bt_nt2', (.36, .35, .33), (.45, .44, .41), .2, .85), den_bao=phat('den_bao', (1, .06, .03), 6), dao_hoa=vl('dao_hoa', (.86, .34, .44), .7), dao_nu=vl('dao_nu', (.70, .10, .20), .7), than_dao=vl('than_dao', (.10, .065, .045), .9)); M['bt_nt']['be_mat'] = 'vua'; M['bt_nt2']['be_mat'] = 'vua'
zn_ = lambda x: 26.0 - 20.0 * (max(0, abs(x) - 450) / 1050) ** 1.35
def thap_nt(x):
    """Một trụ tháp: hai nhánh nghiêng gãy vào ở dưới mặt cầu, đầu đặc khoét chữ U, vòm parabol, dải neo đỏ."""
    H, zd, zc = 108.0, 25.5, 95.5; yo = lambda z: 15.5 + 7.5 * (z / zd) if z < zd else 23.0 - 18.0 * (z - zd) / (H - zd); xo = lambda z: 4.4 - 2.0 * z / H
    def yi(z):
        if z >= zc: return max(0, 2.1 - (H - z) * .75) if z > H - 3.4 else 0
        w = 4.6 if z >= zd else 4.6 + .9 * (1 - z / zd); a = yo(z) - w; return min(a, 1.95 * math.sqrt(zc - z)) if a > 0 else 0
    Zs = sorted({0, 8, 16, zd, 32, 40, 50, 60, 68, 74, 79, 83, 86.5, 89.5, 92, 94, 95, zc, 98, 101, 104, 104.61, 105.2, 106, 107, H})
    for s in (-1, 1):
        V = []
        for z in Zs: V += [(x - xo(z), s * yi(z), z), (x + xo(z), s * yi(z), z), (x + xo(z), s * yo(z), z), (x - xo(z), s * yo(z), z)]
        F = [(4 * i + j, 4 * i + (j + 1) % 4, 4 * i + 4 + (j + 1) % 4, 4 * i + 4 + j) for i in range(len(Zs) - 1) for j in range(4)] + [tuple(4 * (len(Zs) - 1) + j for j in range(4))]; khoi(V, F if s > 0 else [q[::-1] for q in F], 'bt_nt')
        ym = lambda z: yo(z) - 2.35
        for e in (-1, 1):                          # dải neo đỏ trên mặt trông dọc cầu
            z0, z1 = H - .455 * (H - zd), H - .045 * (H - zd); P = [(x + e * (xo(z) + .06), s * (ym(z) + k), z) for z, k in ((z0, -1.5), (z0, 1.5), (z1, 1.4), (z1, -1.4))]; khoi(P + [(p[0] - e * .3, p[1], p[2]) for p in P], [(0, 1, 2, 3), (3, 2, 1, 0), (4, 5, 1, 0), (5, 6, 2, 1), (6, 7, 3, 2), (7, 4, 0, 3)], 'do_nt')
            for i in range(11): z = z0 + 2 + (z1 - z0 - 4) * i / 10; hop(*sorted((x + e * (xo(z) + .05), x + e * (xo(z) + .55))), s * ym(z) - .3, s * ym(z) + .3, z - .4, z + .4, 'neo_nt'); q = 22 + 11.9 * i; [cap((x + e * (xo(z) + .4), s * ym(z), z), (x + e * q, s * 17.0, zn_(x + e * q) + .5), .085)]
        for z in range(6, 106, 7): k = xo(z) + .015; hop(x - k, x + k, *sorted((s * (yo(z) + .015), s * (yo(z) - .5))), z, z + .07, 'bt_nt2')
        tien(x, s * 3.4, [(.05, H), (.03, H + 4.6)], 'thep_t', 6); bau(x, s * 3.4, H + .45, .32, .32, .4, 'den_bao', 10, 7); bau(x, s * (yo(zd + 20) + .3), zd + 20, .22, .22, .3, 'den_bao', 8, 6)
    hop(x - 3.0, x + 3.0, -20.5, 20.5, zd - 5.6, zd - 2.6, 'bt_nt'); [lt([(x + a * C_(t), s * 15.4 + b_ * S_(t)) for t in [2 * PI * i / 24 for i in range(24)] for a, b_ in ((8.6, 6.4),)], -4, 1.2, 'bt_nt2') for s in (-1, 1)]; hop(x - 5, x + 5, -11, 11, -4, .6, 'bt_nt2')
def cau_nhat_tan():
    """Cầu Nhật Tân (2015): năm trụ tháp nối nhau, bốn nhịp chính 300 m, dầm biên thép sơn đỏ, cầu dẫn trên từng cặp cột chữ nhật."""
    vat_lieu_nt(); z = zn_; B = 16.6; X = [-1560 + 12 * i for i in range(261)]; T_ = [Vector((x, 0, z(x))) for x in X]; R = random.Random(2)
    quet(T_, [(-B, -.42), (B, -.42), (B, 0), (-B, 0)], 'bt_nt2'); quet(T_, [(-B + .5, 0), (B - .5, 0), (B - .5, .06), (-B + .5, .06)], 'nhua_tp'); quet(T_, [(-.5, 0), (.5, 0), (.42, .6), (-.42, .6)], 'bt_nt2')
    TG = [p for p in T_ if -756 <= p.x <= 756]; TD = [[p for p in T_ if p.x <= -744], [p for p in T_ if p.x >= 744]]
    for s in (-1, 1):
        a, b_ = sorted((s * (B - 1.5), s * (B - .5))); quet(TG, [(a, -2.9), (b_, -2.9), (b_, -.42), (a, -.42)], 'do_nt'); a, b_ = sorted((s * (B - 1.9), s * (B - .1))); quet(TG, [(a, -3.0), (b_, -3.0), (b_, -2.86), (a, -2.86)], 'do_nt'); quet(T_, [(s * B - .2, -.5), (s * B + .2, -.5), (s * B + .16, .85), (s * B - .16, .85)], 'bt_nt'); [quet(T_, [(s * B - .05, h), (s * B + .05, h), (s * B + .05, h + .09), (s * B - .05, h + .09)], 'lan_thep' if 'lan_thep' in M else 'inox') for h in (1.05, 1.32)]
        for e in (4.4, 8.2, 12.0): [quet([Vector((x, 0, z(x))), Vector((x + 5, 0, z(x + 5)))], [(s * e - .08, .06), (s * e + .08, .06), (s * e + .08, .08), (s * e - .08, .08)], 'trang') for x in range(-1555, 1550, 15)]
        for TT in TD: quet(TT, [(s * 9 - 3.6, -2.7), (s * 9 + 3.6, -2.7), (s * 9 + 4.6, -.42), (s * 9 - 4.6, -.42)], 'bt_nt')
        [den_cau(x, s * (B - .1), z(x) + .9, 10, s) for x in range(-1540, 1550, 40)]
    [hop(x - .35, x + .35, -B + 1.5, B - 1.5, z(x) - 2.4, z(x) - .42, 'do_nt') for x in range(-748, 750, 8)]
    [thap_nt(300 * k) for k in range(-2, 3)]
    for x in list(range(-1530, -760, 42)) + list(range(790, 1560, 42)): zz = z(x) - 2.7; zz > 1.5 and [hop(x - 1.7, x + 1.7, s * 9 - 2.9, s * 9 + 2.9, -2, zz, 'bt_nt') for s in (-1, 1)]
    for x in (-752, 752): [hop(x - 2.2, x + 2.2, s * 11 - 3, s * 11 + 3, -3, z(x) - 3.0, 'bt_nt') for s in (-1, 1)]; hop(x - 2.4, x + 2.4, -15, 15, z(x) - 4.4, z(x) - 3.0, 'do_nt' if x < 0 else 'bt_nt')
    LX = (('con', 'trang'), ('gam_cao', 'den'), ('con', 'bac'), ('con', 'do'), ('buyt', 'la'), ('gam_cao', 'trang')); [R.random() < .5 and xe_o(*LX[R.randrange(6)], x, s * y, 0 if s < 0 else 180, z(x) + .07) for x in range(-1500, 700, 26) for s in (-1, 1) for y in (R.choice((2.5, 6.3, 10.1)),)]
    return z
def cay_dao(kieu):
    """Đào thế trồng luống cao khoảng 1,9 m, hoa phai và nụ."""
    R = random.Random(20 + kieu); G_ = [Vector((0, 0, 0)), Vector((.05, .02, .35)), Vector((-.03, .05, .7))]; ong([tuple(p) for p in G_], .055, .035, 'than_dao', 7); H = []
    for i in range(15):
        a = 2.4 * i; u = Vector((C_(a) * .75, S_(a) * .75, R.uniform(.7, 1.35))); p = G_[2] - Vector((0, 0, R.uniform(0, .25))); q = p + u * R.uniform(.55, .85); m_ = (p + q) / 2 + Vector((C_(a), S_(a), -.3)) * .10; ong([tuple(p), tuple(m_), tuple(q)], .017, .006, 'than_dao', 5)
        for t in range(46): f = R.uniform(.15, 1.05); c_ = (p.lerp(m_, f * 2) if f < .5 else m_.lerp(q, f * 2 - 1)) + Vector([R.gauss(0, .05) for _ in range(3)]); H.append(c_)
    for i, c_ in enumerate(H): k = R.uniform(.015, .024); g = R.uniform(0, 6); u_ = Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized(); v_ = u_.orthogonal().normalized(); w_ = u_.cross(v_); khoi([tuple(c_)] + [tuple(c_ + v_ * k * q * C_(g + t) + w_ * k * q * S_(g + t) + u_ * k * .35 * q) for j in range(10) for t, q in ((2 * PI * j / 10, 1 if j % 2 else .62),)], [(0, 1 + j, 1 + (j + 1) % 10) for j in range(10)], 'dao_hoa' if i % 4 else 'dao_nu')
def s_nhat_tan():
    """Bãi sông Hồng, vườn đào, xóm nhà ống Phú Thượng, phố xa (vị trí nhà cửa, vườn là minh họa theo ảnh)."""
    import bieu_tuong as B; vat_lieu_kt(); vat_lieu_no(); R = random.Random(6)
    if os.environ.get('TRONG') != '1': song_rieng('nhat_tan', (.17, .098, .066), bo=False, co='bai_xanh'); B.bo_song = lambda *a: None; don_canh('nhat_tan', lambda x, y: abs(y) < 40)
    lt(tron((0, 0), 2600, 60), -.3, -.150, 'bai_xanh')
    gan = lambda x, y: abs(y) < 21
    for i in range(46): x, y = R.choice(((-250, -180), (30, -10), (-700, -640), (500, 560)))[0] + R.gauss(0, 26), R.uniform(-900, 900); lt([(x + R.uniform(18, 34) * C_(t), y + R.uniform(50, 90) * S_(t)) for t in [2 * PI * q / 14 for q in range(14)]], -.3, -.105 + .0006 * i - .03, 'dat_bai')
    lum_cay([(x, y, r) for x, y, r in [(R.uniform(-1050, -700), R.uniform(-420, 420), R.uniform(1.5, 5)) for _ in range(900)] + [(R.uniform(-245, 25), R.gauss(0, 330), R.uniform(1.5, 4.5)) for _ in range(500)] + [(R.uniform(500, 1700), R.gauss(0, 700), R.uniform(3, 8)) for _ in range(900)] if not gan(x, y) and not (-930 < x < -760 and -130 < y < -20)], R)
    L = [(x + R.uniform(-1.5, 1.5), y + R.uniform(-1.5, 1.5), R.uniform(4, 6.5), R.uniform(8, 12.5), R.choice((2, 2, 3, 3, 3, 4)), R.choice((0, 90, 0, 90, 180)) + 12) for x in range(-1420, -1020, 12) for y in range(-240, -26, 14) if R.random() < .86 and (y < -46 or x < -1040) and math.hypot(x + 1500, y + 130) > 75]; nha_ong(L, R)
    nha_ong([(R.uniform(-1420, -1030), R.uniform(30, 420), R.uniform(5, 9), R.uniform(9, 15), R.choice((2, 3, 4, 5)), R.choice((0, 90)) + 12) for _ in range(150)], R); lum_cay([(R.uniform(-1420, -1010), R.uniform(-240, -24), R.uniform(1.8, 3.4)) for _ in range(110)], R)
    Q_ = [[], [], []]; [Q_[i % 3].append((R.uniform(1100, 2500), R.uniform(-1500, 1500), R.uniform(8, 18), R.uniform(8, 18), R.choice((5, 7, 9, 12)))) for i in range(900)]; [khoi_xa([q for q in L_ if abs(q[1]) > 60], m) for L_, m in zip(Q_, ('no_trang', 'no_xam', 'ton_do2'))]
    dao = [_mau_(f'dao{q}', lambda q=q: cay_dao(q)) for q in range(3)]
    for i in range(26):
        for j in range(22):
            x, y = -905 + 2.7 * i + R.uniform(-.2, .2), -150 + 4.6 * j; a = R.random() * 6.3
            if math.hypot(x + 893, y + 121) > 2.3:
                with khung(x, y, R.uniform(0, 360), -.1): dat_(dao[(i * 3 + j) % 3], 0, 0, 0, R.uniform(.85, 1.2))
    lt(cn(-960, -800, -190, -24), -.3, -.10, 'co'); [lt(cn(-907, -834, -151.1 + 4.6 * j, -148.9 + 4.6 * j), -.2, -.03, 'dat_bai') for j in range(22)]
def ds_nhat_tan(): dam([(-889.6, -115.6, 1, 60), (-887.2, -111.2, 2, None), (-881.5, -106.4, 1, 200), (-876, -115.6, 2, 90), (-870, -101.8, 3, None), (-866, -111, 1, 180), (-859, -106.4, 2, 90), (-851, -97, 2, None), (-846, -115.6, 2, 270)], -.12, 11); xe_may_dung(-880.4, -116.4, 20, 1, -.09); xe_may_dung(-879.2, -116.6, 15, 2, -.09)

# ---------------- Cầu Ba Son
def cau_ba_son():
    """Cầu Ba Son (2022): một trụ tháp cong cao 113 m nghiêng về Thủ Thiêm, đỉnh cung tròn; 14 cặp cáp mỗi phía, 56 dây."""
    vat_lieu_nt(); M.update(bt_bs=nhieu('bt_bs', (.50, .50, .485), (.58, .58, .56), .12, .7), cap_bs=vl('cap_bs', (.74, .75, .76), .35, .2)); M['bt_bs']['be_mat'] = 'vua'; R = random.Random(9)
    z = lambda x: 13.5 - 6.5 * min(1, max(0, abs(x + 90) - 90) / 260) ** 1.3; B = 14.2; H = 112.0; le = lambda x: .00032 * max(0, -x - 200) ** 2 if x < 0 else .00009 * max(0, x - 40) ** 2; X = [-560 + 8 * i for i in range(116)]; T_ = [Vector((x, le(x), z(x))) for x in X]
    quet(T_, [(-B + 3.4, -2.5), (B - 3.4, -2.5), (B, -.85), (B, 0), (-B, 0), (-B, -.85)], 'bt_bs'); quet(T_, [(-B + .5, 0), (B - .5, 0), (B - .5, .06), (-B + .5, .06)], 'nhua_tp')
    for s in (-1, 1):
        for e, h in ((B - .15, .8), (B - 3.1, .62), (.55, .7)): quet(T_, [(s * e - .22, 0), (s * e + .22, 0), (s * e + .12, h), (s * e - .12, h)], 'bt_bs')
        [quet(T_, [(s * (B - .15) - .05, h), (s * (B - .15) + .05, h), (s * (B - .15) + .05, h + .08), (s * (B - .15) - .05, h + .08)], 'inox') for h in (1.0, 1.25)]
        for e in (4.2, 7.6): [quet([Vector((x, le(x), z(x))), Vector((x + 4, le(x + 4), z(x + 4)))], [(s * e - .07, .06), (s * e + .07, .06), (s * e + .07, .08), (s * e - .07, .08)], 'trang') for x in range(-552, 356, 10)]
    # trụ tháp: hai nhánh tiết diện hộp dẹt vát cạnh, chụm lên thành cung tròn
    xt = lambda t: 23.5 * t ** 2.15; yt = lambda t: 18.4 - 15.2 * t ** 1.12; P = []; n = 30; tc = .965
    for i in range(n + 1): t = tc * i / n; P.append((xt(t), yt(t), H * t, 3.9 - 1.9 * t, 1.75 - .55 * t))
    r0 = yt(tc); zc = H * tc
    for i in range(1, 9): a = PI / 2 * i / 8; P.append((xt(tc) + (xt(1) - xt(tc)) * S_(a), r0 * C_(a), zc + r0 * S_(a) * 1.15, 2.0, 1.2))
    for s in (-1, 1):
        V = []
        for i, (x, y, h, a, b_) in enumerate(P):
            q, p = P[max(0, i - 1)], P[min(len(P) - 1, i + 1)]; d = Vector((p[0] - q[0], p[1] - q[1], p[2] - q[2])).normalized(); d = Vector((0, -1, 0)) if i == len(P) - 1 else d; u = Vector((1, 0, 0)); u = (u - d * u.dot(d)).normalized(); v = d.cross(u)
            for e, f_ in ((-1, -.45), (-.72, -1), (.72, -1), (1, -.45), (1, .45), (.72, 1), (-.72, 1), (-1, .45)): w = Vector((x, y, h)) + u * a * e + v * b_ * f_; V.append((w.x, s * w.y, w.z))
        F = [(8 * i + j, 8 * i + (j + 1) % 8, 8 * i + 8 + (j + 1) % 8, 8 * i + 8 + j) for i in range(len(P) - 1) for j in range(8)]; khoi(V, F if s > 0 else [q[::-1] for q in F], 'bt_bs'); lt([(5.8 * C_(t), s * 18.4 + 4.6 * S_(t)) for t in [2 * PI * i / 28 for i in range(28)]], -5, 1.0, 'bt_nt2')
        diem = lambda t: Vector((xt(t), yt(t), H * t))
        for i in range(14):
            t = .44 + .50 * i / 13; p = diem(t); xa = -34 - 12.6 * i; q = Vector((xa, 0, z(xa))); [cap_m((p.x - 1.6, s * p.y, p.z), (xa, s * (B + .35) + le(xa), q.z + .9), .11)]; vay_neo(xa, s, B, z(xa), le(xa), -1)
            xa = 30 + 6.6 * i; [cap_m((p.x + 1.6, s * p.y, p.z), (xa, s * (B + .35) + le(xa), z(xa) + .9), .11)]; vay_neo(xa, s, B, z(xa), le(xa), 1)
    hop(-2.6, 2.6, -17.5, 17.5, z(0) - 5.6, z(0) - 2.6, 'bt_bs')
    for x in (-218, -262, -306, -350, -394, -438, -482, -526, 128, 172, 216, 260, 304, 348): [hop(x - 1.1, x + 1.1, s * 5.6 - 1.7 + le(x), s * 5.6 + 1.7 + le(x), -4, z(x) - 2.4, 'bt_bs') for s in (-1, 1)]
    for x in range(-540, 350, 32): [den_cau(x, s * (B - .3) + le(x), z(x) + .8, 9, s) for s in (-1, 1)]
    LX = (('con', 'trang'), ('gam_cao', 'den'), ('con', 'bac'), ('con', 'do'), ('buyt', 'la'), ('gam_cao', 'trang')); [R.random() < .55 and xe_o(*LX[R.randrange(6)], x, s * y + le(x), 0 if s < 0 else 180, z(x) + .07) for x in range(-540, 340, 19) for s in (-1, 1) for y in (R.choice((2.4, 5.9, 9.2)),)]
    return z
def cap_m(p, q, r): ong([p, q], r, r, 'cap_bs', 6)
def vay_neo(x, s, B, z, l, d):
    """Vây bê tông tam giác giữ đầu neo ở mép cầu."""
    y0, y1 = sorted((s * (B - .15) + l, s * (B + .85) + l)); khoi([(x + d * a, y, z + h) for y in (y0, y1) for a, h in ((-2.6, -.9), (1.9, -.9), (1.9, 0), (-.4, 1.35), (-1.0, 1.35), (-2.6, .1))], [f[::d] for f in ((5, 4, 3, 2, 1, 0), (6, 7, 8, 9, 10, 11))] + [f[::d] for f in [(i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i) for i in range(6)]], 'bt_bs')
def bitexco(x, y, g):
    """Tháp cánh sen 68 tầng, 262 m, sân đỗ trực thăng ở tầng 52 (hình khối đơn giản cho hậu cảnh)."""
    with khung(x, y, g):
        V, n, Z_ = [], 28, 24
        for j in range(Z_ + 1): f = j / Z_; k = (1 - .10 * f - .62 * f ** 4.2); V += [((19 * k) * C_(t) - 7 * f ** 3, (25 * k) * S_(t), 262 * f - (0 if j < Z_ else 9 * (1 + C_(t)))) for t in [2 * PI * i / n for i in range(n)]]
        khoi(V, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(Z_) for i in range(n)] + [tuple(Z_ * n + i for i in range(n))], 'kinh_bx'); [lt([(19.3 * (1 - .10 * h / 262 - .62 * (h / 262) ** 4.2) * C_(t) - 7 * (h / 262) ** 3, 25.3 * (1 - .10 * h / 262 - .62 * (h / 262) ** 4.2) * S_(t)) for t in [2 * PI * i / 28 for i in range(28)]], h, h + .5, 'xam_t3') for h in range(6, 250, 8)]; tien(-24, 0, [(3, 184), (12.5, 189.5), (12.8, 190.6), (12.8, 191.4)], 'nhom_t3', 28); hop(-24, -8, -5, 5, 185, 190, 'nhom_t3')
def s_ba_son():
    """Sông Sài Gòn, hai tòa kính đầu cầu, cao ốc quận 1, bờ Thủ Thiêm (vị trí cao ốc xa gần đúng)."""
    import bieu_tuong as B; vat_lieu_kt(); vat_lieu_no(); vat_lieu_rong(); R = random.Random(11); M.update(kinh_bx=tuong_cua('kinh_bx', (.17, .21, .25), (.060, .105, .15), (.12, .18, .24), 1.5, 3.8, .90, .80), kinh_lx=tuong_cua('kinh_lx', (.05, .15, .12), (.010, .085, .065), (.030, .15, .12), 1.5, 3.8, .88, .78), kinh_xd=tuong_cua('kinh_xd', (.22, .27, .30), (.035, .075, .095), (.10, .16, .19), 1.5, 3.8, .84, .80), ks_hong=tuong_cua('ks_hong', (.62, .42, .38), (.06, .06, .07), (.16, .15, .15), 3.4, 3.3, .5, .5), kinh_vc=tuong_cua('kinh_vc', (.50, .52, .54), (.10, .14, .17), (.22, .27, .31), 1.8, 3.8, .7, .7))
    if os.environ.get('TRONG') != '1':
        L = loc_cua('ba_son'); H = B.D['quanh']['ba_son']; TK = [e for e in H if e['cao'] > 85 and -430 < L(e['bao'][0])[0] < -300 and -260 < L(e['bao'][0])[1] < 0]
        for e in TK: P = nghich_([L(p) for p in e['bao']]); m = 'kinh_lx' if L(e['bao'][0])[1] < -150 else 'kinh_xd'; lt(P, -1, e['cao'], m); lt([(p[0], p[1]) for p in P], e['cao'], e['cao'] + 1.2, 'xam_t3')
        ids = {e['id'] for e in TK}; B.D['quanh']['ba_son'] = [e for e in H if e['id'] not in ids]; G_ = song_rieng('ba_son', (.075, .070, .050)); don_canh('ba_son', lambda x, y: abs(y) < 22 and x > -300 or x > 35 and abs(y - 4) < 24 or 20 < x < 135 and 20 < y < 128, lambda x, y: abs(y) < 24 and x > -320); B.bo_song = lambda *a: None
    from shapely.geometry import Point, Polygon; NG = [Polygon([L(p) for p in g.exterior.coords]) for g in G_] if os.environ.get('TRONG') != '1' else []; uot_ = lambda x, y: any(g.contains(Point(x, y)) for g in NG)
    bitexco(-100, -1180, 20); thap_nen(-126, -708, 34, 34, 206, 'kinh_vc'); hop(-129, -123, -711, -705, 206, 232, 'nhom_t3')
    for x, y, w, d, h, m in ((-330, -420, 46, 24, 62, 'ks_hong'), (-245, -620, 30, 30, 118, 'kinh_bx'), (-215, -900, 36, 30, 156, 'kinh_xd'), (-60, -1420, 40, 40, 150, 'cc_trang'), (-300, -760, 34, 28, 92, 'cc_kem'), (-390, -560, 30, 26, 74, 'cc_trang'), (-440, -900, 40, 30, 88, 'kinh_bx'), (-190, -540, 40, 20, 46, 'cc_kem')): thap_nen(x, y, w, d, h, m, 18)
    lum_cay([(x, y, r) for x, y, r in [(R.uniform(52, 700), R.uniform(-500, 700), R.uniform(1.6, 4.6)) for _ in range(1300)] if abs(y) > 26 and not (40 < x < 130 and 20 < y < 125) and not (55 < x < 200 and 24 < y < 120 and R.random() < .6) and not uot_(x, y) and not (85 < x < 140 and 85 < y < 140)], R); lt(cn(60, 150, 32, 150), -.3, .0, 'co')
    [cay('dua_nuoc', 44 + R.uniform(-3, 6), y, R.uniform(.8, 1.2)) for y in range(-200, 260, 6) if abs(y) > 30]; [cay(('viet', 'sao_den')[i % 2], 66 + 14 * (i % 2), 28 + 12 * i, .6, 0, 40 * i, lon=True) for i in range(18) if i > 9]
    with khung(-70, 150, 100, -1): lt([(-15, -3), (12, -3), (17, 0), (12, 3), (-15, 3)], .0, 1.6, 'trang_mb'); hop(-13, 9, -2.5, 2.5, 1.6, 4.0, 'kinh_toi'); hop(-14, 10, -2.9, 2.9, 4.0, 4.3, 'trang_mb')
    for x, y, g in ((-130, -120, 70), (-60, -330, 110), (-160, -260, 80)):
        with khung(x, y, g, -1): lt([(-9, -2), (7, -2), (10, 0), (7, 2), (-9, 2)], .0, 1.1, 'tau_xanh'); hop(-7, -3, -1.5, 1.5, 1.1, 3.2, 'no_trang')

# ---------------- Cầu Long Biên
def vat_lieu_lb():
    from be_mat import cu_hoa
    M.update(gi_lb=nhieu('gi_lb', (.075, .034, .020), (.205, .080, .032), 1.1, .85), gi_toi=nhieu('gi_toi', (.050, .030, .024), (.110, .052, .032), 1.4, .9), son_lb=nhieu('son_lb', (.17, .18, .185), (.25, .26, .265), .8, .65), da_lb=gach_lat('da_lb', (.27, .245, .20), (.38, .35, .29), (.17, .155, .13), .95, .42, .9, .5), bt_lb=nhieu('bt_lb', (.27, .255, .23), (.36, .345, .315), .6, .9), go_lb=nhieu('go_lb', (.085, .060, .042), (.14, .105, .075), 2, .9), chuoi_la=vl('chuoi_la', (.07, .16, .03), .6)); M['bt_lb']['be_mat'] = 'vua'; M['da_lb']['be_mat'] = 'da'; M['son_lb']['be_mat'] = 'son'
    cu_hoa('gi_lb', reu=.0, vet=.85, troc=.42, nut=0, phai=.55, lot=(.20, .195, .18)); cu_hoa('gi_toi', reu=.0, vet=.5, nut=0, phai=.7); cu_hoa('son_lb', reu=.05, vet=.55, troc=.7, nut=0, phai=.4, lot=(.17, .070, .034)); cu_hoa('da_lb', reu=1.0, vet=1.0, nut=.3, phai=.7, san=-.5); M['da_lb2'] = gach_lat('da_lb2', (.22, .205, .165), (.33, .305, .25), (.13, .125, .10), .95, .42, .9, .5); M['da_lb2']['be_mat'] = 'da'; cu_hoa('da_lb2', reu=.62, vet=1.0, nut=.4, phai=.8, san=1.6, ngua=.9); cu_hoa('bt_lb', reu=.6, vet=.9, nut=.4, phai=.7, san=-.5)
def mat_cao(p, q, w, d, m='gi_toi', o=.62):
    """Thanh ghép mắt cáo: bốn thép góc và nẹp chéo zíc zắc hai mặt."""
    p, q = Vector(p), Vector(q); L = (q - p).length; e = (q - p) / L; v = Vector((0, 1, 0)); u = v.cross(e).normalized(); n = max(2, round(L / o))
    for a in (-1, 1):
        for b_ in (-1, 1): k = u * a * (w / 2 - .04) + v * b_ * (d / 2 - .04); thanh(tuple(p + k), tuple(q + k), .09, .09, m)
    for b_ in (-1, 1):
        for i in range(n): f, g = i / n, (i + 1) / n; a = 1 if i % 2 else -1; k = v * b_ * d / 2; thanh(tuple(p + (q - p) * f + u * a * (w / 2 - .04) + k), tuple(p + (q - p) * g - u * a * (w / 2 - .04) + k), .07, .022, m)
ZL, YL = 13.0, 2.75
def dan_lb(P, h=1):
    """Một cụm dàn còn lại quanh trụ P: thanh đầu nghiêng, đoạn đỉnh thẳng, chóp trên trụ, xuống dốc rồi thấp; h = -1 thì lật chiều."""
    G = 'gi_lb'; TR_ = [(-57, 0), (-45.5, 10.4), (-34, 10.4), (-22.5, 10.4), (-11, 13.8), (0, 17.2), (11, 13.0), (22, 8.8), (33, 5.2), (43, 5.2), (53, 5.2), (63, 5.2), (69, 0)]; T_ = [(P + h * x, t) for x, t in TR_]
    for s in (-1, 1):
        y = s * YL; t = lambda i: (T_[i][0], y, ZL + T_[i][1]); d = lambda i: (T_[i][0], y, ZL)
        for i in range(12): a, b_ = t(i), t(i + 1); thanh(a, b_, .52 if i in (0, 11) else .46, .50, G); [thanh((a[0], a[1] + e * .24, a[2] + .25), (b_[0], b_[1] + e * .24, b_[2] + .25), .10, .10, G) for e in (-1, 1)]
        thanh(d(0), d(12), .44, .52, G)
        for i in range(1, 12): (thanh if i in (1, 5) else mat_cao)(d(i), t(i), *((.46, .46, G) if i in (1, 5) else (.30, .30)))
        for i in range(1, 11):
            if i < 8: mat_cao(t(i), d(i + 1), .46, .34); mat_cao(d(i), t(i + 1), .46, .34)
            else: thanh(t(i), d(i + 1), .22, .24, G) if i % 2 else thanh(d(i), t(i + 1), .22, .24, G)
        for e in (-1, 1): thanh((P, y, ZL + 17.0), (P + h * e * 5.5, y, ZL), .42, .42, G)
        for i in range(1, 12): x, _, z = t(i); [hop(x - .75, x + .75, y + f * .27 - .02, y + f * .27 + .02, z - .85, z + .30, G) for f in (-1, 1)]; [bau(x + u * .24, y - .30 * (1 if s < 0 else -1) * 1.0, z - .72 + .24 * v, .035, .02, .035, G, 6, 4) for u in (-2, -1, 0, 1, 2) for v in (0, 1, 2, 3)]; [hop(x - .6, x + .6, y + f * .28 - .02, y + f * .28 + .02, ZL - .2, ZL + .75, G) for f in (-1, 1)]
    for i in range(1, 12):
        x, k = T_[i]; z = ZL + k; mat_cao((x, -YL, z), (x, YL, z), .34, .30, 'gi_lb') if k > 6 else thanh((x, -YL, z), (x, YL, z), .24, .28, G)
        if i < 11: x2, k2 = T_[i + 1]; [thanh((x, s * YL, z), (x2, -s * YL, ZL + k2), .12, .10, G) for s in (-1, 1)]
        if k > 9: [thanh((x, s * YL, z - 2.6), (x, 0, z - .2), .14, .14, G) for s in (-1, 1)]; thanh((x, -YL, z - 2.6), (x, YL, z - 2.6), .18, .20, G)
    x1, x0 = T_[1][0], T_[0][0]; f = .62; xm = x0 + (x1 - x0) * f; zm = ZL + 10.4 * f; thanh((xm, -YL, zm), (xm, YL, zm), .30, .34, G); [thanh((xm, s * YL, zm), (x1, -s * YL, ZL + 10.4), .12, .12, G) for s in (-1, 1)]
def cau_long_bien():
    """Cầu Long Biên (1899-1902): dàn thép còn lại từng cụm, nhịp dầm thấp thay chỗ bị bom, đường sắt giữa, hai làn xe máy hẫng ngoài."""
    vat_lieu_lb(); G, D, S = 'gi_lb', 'da_lb', 'son_lb'; R = random.Random(18); CUM = ((-20, 1), (-690, -1), (-545, 1), (430, -1)); X0, X1 = -980, 640
    [dan_lb(*c_) for c_ in CUM]; trong_dan = lambda x: any(-72 < (x - c_) * h < 60 if h < 0 else -60 < x - c_ < 72 for c_, h in CUM)
    # dầm dọc, dầm ngang, công son đỡ làn xe
    [hop(X0, X1, s * YL - .16, s * YL + .16, ZL - 1.25, ZL - .1, S if s > 0 else S) for s in (-1, 1)]; [hop(X0, X1, s * .95 - .12, s * .95 + .12, ZL - .85, ZL - .02, 'gi_toi') for s in (-1, 1)]
    for i in range(int((X1 - X0) / 5.75) + 1):
        x = X0 + 5.75 * i; hop(x - .13, x + .13, -YL, YL, ZL - 1.0, ZL - .1, 'gi_toi')
        for s in (-1, 1): khoi([(x + e, s * y, z) for e in (-.10, .10) for y, z in ((YL, ZL - 1.35), (6.9, ZL - .55), (6.9, ZL - .22), (YL, ZL - .22))], [(0, 1, 2, 3)[::-s], (4, 5, 6, 7)[::s], (0, 4, 5, 1)[::-s], (3, 2, 6, 7)[::-s]], S)
    for s in (-1, 1):
        for y0, y1, m, z1 in ((3.25, 5.75, 'nhua_tp', .0), (5.75, 6.95, 'bt_lb', .10)): hop(X0, X1, *sorted((s * y0, s * y1)), ZL - .22, ZL + z1, m)
        hop(X0, X1, *sorted((s * 6.95, s * 7.10)), ZL - .55, ZL + .16, S); [hop(X0, X1, *sorted((s * 7.0, s * 7.06)), ZL + h, ZL + h + .06, S) for h in (.22, 1.12)]; [hop(X0, X1, *sorted((s * 3.16, s * 3.22)), ZL + h, ZL + h + .05, S) for h in (.35, .95)]
        for i in range(int((X1 - X0) / 2)): x = X0 + 2 * i; hop(x - .04, x + .04, *sorted((s * 6.99, s * 7.07)), ZL, ZL + 1.2, S); hop(x - .03, x + .03, *sorted((s * 3.16, s * 3.22)), ZL, ZL + 1.0, S)
        a = [(X0 + .16 * i) for i in range(int((X1 - X0) / .16)) if abs(X0 + .16 * i + 40) < 170 or abs(X0 + .16 * i + 560) < 75]; [hop(x - .010, x + .010, *sorted((s * 7.02, s * 7.04)), ZL + .25, ZL + 1.14, S) for x in a]
    [hop(x - .11, x + .11, -1.15, 1.15, ZL - .02, ZL + .13, 'go_lb') for x in [X0 + .72 * i for i in range(int((X1 - X0) / .72))]]; [hop(X0, X1, s * .5 - .035, s * .5 + .035, ZL + .13, ZL + .27, 'gi_toi') for s in (-1, 1)]
    # nhịp thay thế: dầm mắt cáo thấp nằm dưới mặt cầu
    x = X0
    while x < X1:
        if not trong_dan(x) and not trong_dan(x + 3.6): [(thanh((x, s * YL, ZL - 1.2), (x + 1.8, s * YL, ZL - 2.9), .12, .14, S), thanh((x + 1.8, s * YL, ZL - 2.9), (x + 3.6, s * YL, ZL - 1.2), .12, .14, S), thanh((x, s * YL, ZL - 2.95), (x + 3.6, s * YL, ZL - 2.95), .20, .24, S)) for s in (-1, 1)]
        x += 3.6
    def tru_da(x, z1=ZL - 1.4, a=2.5, b_=5.4):
        V = lambda e: [(x + q * (a + e), p * (b_ + e)) for q, p in ((-1, -.72), (-.45, -1), (.45, -1), (1, -.72), (1, .72), (.45, 1), (-.45, 1), (-1, .72))]; lt(V(1.0), -5, 3.6, 'da_lb2'); lt(V(1.25), 3.6, 4.2, 'da_lb2'); loft(V(.45), V(.15), 4.2, z1 - 1.1, D); lt(V(.65), z1 - 1.1, z1 - .35, D); [hop(x - .7, x + .7, s * YL - .5, s * YL + .5, z1 - .35, ZL - 1.2, 'gi_toi') for s in (-1, 1)]
    for c_, h in CUM: tru_da(c_)
    for c_, h in CUM: tru_da(c_ - h * 58, a=2.1); 
    for i, x in enumerate(range(X0 + 12, X1, 27)):
        if any(abs(x - q) < 12 for c_, h in CUM for q in (c_, c_ - h * 58)) or any(-50 < (x - c_) * h < 45 for c_, h in CUM): continue
        if i % 3 == 0: tru_da(x, ZL - 2.9, 1.9, 5.0)
        elif i % 3 == 1: [hop(x - 1.0, x + 1.0, s * 3.4 - 1.1, s * 3.4 + 1.1, -5, ZL - 4.4, 'bt_lb') for s in (-1, 1)]; hop(x - 1.35, x + 1.35, -5.2, 5.2, ZL - 4.4, ZL - 3.1, 'bt_lb'); hop(x - 2.2, x + 2.2, -6, 6, -5, .8, 'bt_lb')
        else: hop(x - 2.6, x + 2.6, -5.6, 5.6, -5, 1.6, 'bt_lb'); [thanh((x + e * 1.7, s * 4.2, 1.6), (x + e * 1.1, s * 3.2, ZL - 3.3), .30, .30, S) for e in (-1, 1) for s in (-1, 1)]; [thanh((x + e * 1.4, s * 3.7, 2), (x + e * 1.2, -s * 3.4, ZL - 4), .14, .14, S) for e in (-1, 1) for s in (-1, 1)]; hop(x - 1.5, x + 1.5, -4.2, 4.2, ZL - 3.4, ZL - 3.05, S)
    [den_cau(x, s * 7.0, ZL, 6.2, s, 'son_lb') for i, x in enumerate(range(X0 + 10, X1, 31)) for s in ((1,) if i % 2 else (-1,))]
    with khung(-68, -7.12, 0): hop(-.9, .9, -.03, .0, ZL - .1, ZL + .5, 'no_trang')
    return lambda x: ZL
def s_long_bien():
    """Sông Hồng, bãi giữa trồng chuối và rau, phố hai bờ (minh họa theo ảnh chụp)."""
    import bieu_tuong as B; vat_lieu_no(); vat_lieu_kt(); vat_lieu_rong(); R = random.Random(13)
    if os.environ.get('TRONG') != '1': song_rieng('long_bien', (.105, .062, .036), bo=False, co='bai_xanh'); B.bo_song = lambda *a: None; don_canh('long_bien', lambda x, y: abs(y) < 14, lambda x, y: abs(y) < 13 or -640 < x < -100)
    lt(tron((0, 0), 2600, 60), -.3, -.150, 'bai_xanh'); [lt(cn(x, x + 30, y, y + 22), -.3, -.128 + .0004 * (i % 30), ('dat_bai', 'la_xa2', 'la_xa1')[R.randrange(3)]) for i, (x, y) in enumerate([(x, y) for x in range(-630, -350, 33) for y in range(-330, 330, 25) if R.random() < .55])]
    [cay('chuoi', x, y, R.uniform(.8, 1.3)) for x, y in [(R.uniform(-650, -338), R.uniform(-150, 150)) for _ in range(190)] if abs(y) > 11 and not (-592 < x < -530 and -33 < y < -10)]; [cay('chuoi', R.uniform(330, 372), y, R.uniform(.8, 1.3)) for y in [R.uniform(-130, 130) for _ in range(60)] if abs(y) > 11]
    lum_cay([(x, y, r) for x, y, r in [(R.uniform(-650, -335), R.gauss(0, 260), R.uniform(1.4, 4)) for _ in range(700)] + [(R.uniform(330, 520), R.uniform(-700, 700), R.uniform(2, 5.5)) for _ in range(600)] if abs(y) > 13 and not (-655 < x < -500 and -75 < y < 60)], R); lt(cn(-655, -480, -80, 60), -.3, -.085, 'co')
    nha_ong([(R.uniform(400, 760), y, R.uniform(4.5, 8), R.uniform(9, 15), R.choice((2, 3, 3, 4, 5)), R.choice((0, 90)) + 8) for y in [R.uniform(-420, 420) for _ in range(300)] if abs(y) > 20], R); Q_ = [[], [], []]
    [Q_[i % 3].append((R.uniform(-2300, -760) if i % 5 < 3 else R.uniform(760, 2300), R.uniform(-1700, 1700), R.uniform(6, 15), R.uniform(8, 18), R.choice((7, 10, 12, 14, 17)))) for i in range(3000)]; [khoi_xa([q for q in L_ if abs(q[1]) > 14], m) for L_, m in zip(Q_, ('no_trang', 'no_kem', 'ton_do2'))]; [thap_nen(R.choice((-1, 1)) * R.uniform(900, 1900), R.uniform(-1300, 1300), 26, 24, R.uniform(48, 95), ('cc_trang', 'cc_kem', 'kinh_cc')[i % 3], 8) for i in range(22)]
    for i in range(60): x, y = R.uniform(-310, 300), R.uniform(-160, 160); lum = R.uniform(.6, 2.2); abs(y) > 8 and lt([(x + lum * R.uniform(.7, 1.3) * 2.2 * C_(t), y + lum * R.uniform(.6, 1.2) * S_(t)) for t in [2 * PI * q / 9 for q in range(9)]], -.13, -.07, 'la_xa2')
def ds_long_bien():
    """Dòng xe máy, xe đạp chở rau và người đứng ngắm sông trên làn hẫng."""
    R = random.Random(3); [di_xe_may(x + R.uniform(-1, 1), -3.8 - .95 * (i % 2), 180, i, ZL) for i, x in enumerate(range(-128, 130, 4)) if R.random() < .82]; [di_xe_may(x + R.uniform(-1, 1), 4.4 + .8 * (i % 2), 0, i + 1, ZL) for i, x in enumerate(range(-128, 130, 6)) if R.random() < .82]
    N = [(x + R.uniform(-1.5, 1.5), -6.45, R.choice((1, 1, 2, 2)), R.choice((90, 270, ('n', x, -60), ('n', x, -60)))) for x in range(-96, 60, 5) if R.random() < .85]
    from san_bay_song import khach
    for x, y, n, h in N:
        for i in range(n): khach(R.choice(DUNG_ if isinstance(h, tuple) else BUOC_), x + .62 * i, y, R.uniform(-15, 15) if isinstance(h, tuple) else h, ZL + .10)

# ---------------- người và việc trong ảnh kể chuyện
def va_li(x, y, z, m='chu_t3', s=1.0): hop(x - .15 * s, x + .15 * s, y - .24 * s, y + .24 * s, z + .06, z + .70 * s, m); [thanh((x, y + e * .12, z + .7 * s), (x, y + e * .12, z + 1.02 * s), .02, .02, 'thep_t') for e in (-1, 1)]; thanh((x, y - .13, z + 1.02 * s), (x, y + .13, z + 1.02 * s), .03, .03, 'thep_t')
def do_t3():
    """Hành lý, biển, thùng rác trên vỉa thả khách tầng đi (chạy trước khi chốt cảnh)."""
    if len_den():
        M['den_t3'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 9; tu_sang('kinh_t3', (1, .80, .52), .55); tu_sang('kinh_t3s', (1, .84, .60), .85)
        for x in range(10, 130, 12): [den_roi((x, y, 14.4), (x, y, 11), 560, (1, .86, .68), .6, 140) for y in (-20, -10.5, -2.5)]
# ---------------- sinh khí: đám đông đồ thường
DUNG_ = ('hk04', 'hk05', 'hk06', 'hk08', 'hk09', 'hk11', 'hk04', 'hk09', 'hk11'); BUOC_ = ('hk01', 'hk02', 'hk03', 'hk07', 'hk10', 'hk12', 'hk01', 'hk02', 'hk03', 'hk12', 'hk10')
def vali_(x, y, z, goc, i, s=1.0):
    son = ('do_vl', 'lam_vl', 'den_vl', 'xam_vl')[i % 4]; M.setdefault(son, vl(son, dict(do_vl=(.36, .03, .03), lam_vl=(.03, .10, .26), den_vl=(.02, .02, .024), xam_vl=(.36, .38, .40))[son], .3)); M.setdefault('thep_t', vl('thep_t', (.5, .5, .5), .4, .6)); [dat(me, x, y, z, goc, s) for me in _mau_('vali_' + son, lambda: va_li(0, 0, 0, son))]
def dam(N, z=0, hat=1, vali=0.0):
    """N = [(x, y, số người, hướng)]; hướng None: đứng quây nói chuyện; ('n', x2, y2): cùng ngó về một điểm; số: cùng đi về góc đó."""
    from san_bay_song import khach; R = random.Random(hat)
    for x, y, n, h in N:
        for i in range(n):
            if h is None: a = 2 * PI * i / n + R.uniform(-.3, .3); q = .28 + .16 * n if n > 1 else 0; p = (x + q * C_(a), y + q * S_(a)); g = math.degrees(math.atan2(x - p[0], p[1] - y)) if n > 1 else R.uniform(0, 360); m = R.choice(DUNG_)
            elif isinstance(h, tuple): p = (x + R.uniform(-.12, .12) + .72 * (i % 3), y + R.uniform(-.1, .1) + .8 * (i // 3)); g = math.degrees(math.atan2(h[1] - p[0], p[1] - h[2])) + R.uniform(-14, 14); m = R.choice(DUNG_)
            else: b_ = math.radians(h); p = (x + .74 * (i % 2) * C_(b_) + R.uniform(-.1, .1), y + .74 * (i % 2) * S_(b_) + 1.05 * (i // 2)); g = h + R.uniform(-9, 9); m = R.choice(BUOC_)
            khach(m, p[0], p[1], g, z); R.random() < vali and vali_(p[0] + .48, p[1] + .1, z, R.uniform(0, 360), R.randrange(4), R.choice((.62, .68, .74)))
def hang_rong(x, y, goc=0, z=0, i=0):
    """Gánh hàng rong: hai thúng, quang gánh, người bán ngồi ghế thấp; không chữ, không hiệu."""
    from san_bay_song import khach; M.setdefault('tre_hr', vl('tre_hr', (.34, .22, .10), .8)); M.setdefault('qua_hr', vl('qua_hr', (.55, .26, .03), .6)); M.setdefault('rau_hr', vl('rau_hr', (.08, .20, .04), .7)); M.setdefault('ghe_hr', vl('ghe_hr', (.05, .16, .36), .5))
    def ve(m):
        tien(0, 0, [(.20, 0), (.30, .26), (.31, .28), (.27, .28), (.20, .10)], 'tre_hr', 18); Q = random.Random(4); [bau(q * C_(a), q * S_(a), .28 + .05 * (1 - q * 3), .062, .062, .055, m, 8, 5) for q, a in [(Q.uniform(0, .23), Q.uniform(0, 6.3)) for _ in range(34)]]; [ong([(.27 * C_(a), .27 * S_(a), .28), (0, 0, .98)], .006, .006, 'tre_hr', 4) for a in (.5, 2.6, 4.7)]
    with khung(x, y, goc, z): [dat_(_mau_('thung_' + m, lambda m=m: ve(m)), e * .62, 0, 0) for e, m in ((-1, 'qua_hr'), (1, 'rau_hr'))]; khach('hk05', 0, .55, 0, 0)
def ds_t3():
    """Tầng đi giờ cao điểm: khách kéo va li, người đưa tiễn, xe trả khách."""
    R = random.Random(21); N = [(92.0, -5.4, 2, 170), (88.8, -3.6, 3, None), (86.0, -6.4, 3, None), (83.2, -4.2, 2, 200)]
    for x in range(8, 82, 3): N += [(x + R.uniform(-1, 1), R.choice((-6.5, -5.8, -4.6)), R.choice((1, 2, 2, 3, 4)), R.choice((None, None, 175, 190, 90, 270)))]; R.random() < .7 and N.append((x + R.uniform(-1, 1), R.uniform(-3.4, -.8), R.choice((1, 2, 2, 3)), R.choice((180, 170, 190, None, 90))))
    dam(N, 11.2, 5, .6)
def ds_rong():
    """Chiều tối cuối tuần: người Đà Nẵng và khách đứng kín bờ đông đợi rồng phun lửa (lịch phun chưa xác minh)."""
    R = random.Random(9); D = ('n', 262, 0); N = [(290.6, -58.4, 2, D), (287.2, -55.2, 3, D), (291.6, -55.0, 1, D)]
    for y in range(-52, -14, 3): N += [(276.5 + k * 3.1 + .17 * (y + 52) * -.25 + R.uniform(-1, 1), y + R.uniform(-1.1, 1.1), R.choice((1, 2, 2, 3, 3, 4)), R.choice((D, D, D, D, None, 180, 90))) for k in range(5) if R.random() < .80]
    N = [q for q in N if not (abs(q[0] - 287.6) < 1.1 and -50 < q[1] < -46)]; dam(N, None if 0 else .06, 6); hang_rong(287.6, -48.4, 200, .06)
def ds_ga():
    """Quảng trường Bến Thành ban ngày: khách đi chợ, người chờ tàu, xích lô, gánh hàng rong, dòng xe máy."""
    import xe_hai_banh as xh; R = random.Random(8); L = lambda a, b_: (GB[0] + a * GU[0] + b_ * GU[1], GB[1] + a * GU[1] - b_ * GU[0]); g = 90 + math.degrees(math.atan2(GU[1], GU[0])); N = [(*L(-19.5, 5.2), 2, None), (*L(-18.4, -5.8), 3, g), (*L(-17.8, .6), 2, g + 90), (*L(-21.0, -1.6), 1, g + 20)]
    for i in range(64):
        a, q = (R.uniform(0, 2 * PI), R.uniform(16.6, 31)) if i % 2 else (R.uniform(PI * .62, PI * 1.38), R.uniform(16.4, 25)); x, y = q * C_(a), q * S_(a)
        if math.hypot(x + 36, y) < 7: continue
        N.append((*L(x, y), R.choice((1, 2, 2, 3, 3, 4)), R.choice((None, None, g, g + 180, g + 90, g - 90, g + 35))))
    for i in range(34): x = R.uniform(-30, 70); y = R.choice((-37.5, -40, -43)); di_xe_may(*L(x, y), g - 90, i, .02)
    dam(N, .13, 4); hang_rong(*L(-17.0, 9.6), g + 180, .13); hang_rong(*L(-15.5, -11.5), g + 150, .13); [xh.xich_lo(*L(-10.5 + 2.2 * i, -20.5), g - 60, .13) for i in range(3)]
def ds_ba_son():
    """Đôi bạn dừng xe bên bờ Thủ Thiêm nhìn sang quận 1."""
    xe_may_dung(118.6, 110.4, 215, 1, .02); xe_may_dung(117.9, 112.9, 200, 2, .02); xe_may_dung(66, 66, 150, 0, .02); from san_bay_song import khach; [khach(*q) for q in (('hk03', 116.4, 110.6, 305, 0), ('hk01', 115.7, 111.3, 295, 0), ('h', 95, 88, 305, 0), ('i', 94.2, 89.1, 305, 0), ('r', 84, 97, 300, 0), ('h', 83.3, 98, 300, 0), ('i', 100, 76, 310, 0), ('r', 99.3, 77, 310, 0), ('h', 104, 101, 305, 0), ('i', 103.4, 102, 305, 0))]
    R = random.Random(14); dam([(R.uniform(50, 104), R.uniform(38, 100), R.choice((1, 2, 2, 3, 4)), R.choice((None, None, 180, 0, 300, ('n', 0, 0)))) for _ in range(24)] + [(125 - .71 * t + .70 * q, 118.5 - .70 * t - .71 * q, n, h) for t, q, n, h in ((14, -7.5, 3, None), (17, 5.5, 2, ('n', 0, 0)), (19, -3.6, 1, 300), (22, 10, 4, None), (24, -11, 2, 90), (27, 3.8, 3, ('n', 0, 0)), (30, -6, 2, 270), (33, 14, 3, 90), (35, -15, 3, None), (38, 7, 2, ('n', 0, 0)), (41, -9, 3, ('n', 0, 0)), (46, 1, 3, None), (48, 17, 2, 180), (52, -19, 4, None))], 0, 7); [hang_xe_may(58 + 9 * k, 40 + 3 * k, 6, .75, 20, 110, k, .02) for k in range(3)]; hang_rong(106, 96, 40, 0)
def do_lb():
    """Rau và sọt trên lối đất bãi giữa, dưới chân cầu."""
    R = random.Random(5); dai([(-640, -27), (-600, -21), (-570, -19), (-530, -16.5), (-480, -17)], 3.2, -.2, -.02, 'dat_bai')
    for x, y in ((-572.4, -17.6), (-571.7, -18.6), (-566.5, -20.4)): tien(x, y, [(.24, 0), (.34, .42), (.35, .44), (.31, .44), (.22, .06)], 'go_lb', 16); [bau(x + R.uniform(-.2, .2), y + R.uniform(-.2, .2), .47 + R.uniform(0, .12), .14, .14, .11, 'chuoi_la', 8, 5) for _ in range(12)]
    [bui_xen(R.uniform(-610, -520), y, R.uniform(.5, 1.3)) for y in [R.uniform(-30, 9) for _ in range(150)] if abs(y + 19) > 3.5]; [cay('chuoi', x, y, .95) for x, y in ((-587, -13), (-590.5, -10.5), (-584, -29), (-579, -31), (-563, -29.5), (-556, -31), (-538, -27), (-592, -30.5))]
    for i in range(70): x, y, k = R.uniform(-556, -536), R.uniform(-12, 8), R.uniform(.12, .4); bau(x, y, 0, k * 1.3, k, k * .7, 'da_lb', 7, 5)
def ds_lb_ke():
    dam([(-571.0, -16.6, 2, None), (-568.2, -20.8, 1, 280), (-563.4, -18.2, 3, None), (-556, -18.6, 2, 90), (-549, -17.4, 2, 270), (-541, -16.6, 3, 90), (-560, -12.4, 2, None), (-535, -15.6, 2, None)], 0, 13); hang_rong(-565.4, -21.2, 170, 0); [di_xe_may(x - 560, -17.6 + (560 - 560) * 0, 184, i, 0) for i, x in enumerate((8, 26, 33))]; [di_xe_may(x, 3.9 - 7.8 * (i % 2), 180 * (i % 2), i, ZL) for i, x in enumerate(range(-620, -480, 5))]; xe_may_dung(-569.2, -19.0, 12, 1, 0); di_xe_may(-603, -20.8, 8, 0, 0)

CT_MOI = dict(tan_son_nhat=ga_t3, cau_rong=cau_rong, ga_ben_thanh=ga_ben_thanh, nhat_tan=cau_nhat_tan, ba_son=cau_ba_son, long_bien=cau_long_bien)
SAN_MOI = dict(tan_son_nhat=do_t3, cau_rong=s_cau_rong, ga_ben_thanh=s_ga_ben_thanh, nhat_tan=s_nhat_tan, ba_son=s_ba_son, long_bien=lambda: (s_long_bien(), do_lb()))
MAY_MOI = dict(tan_son_nhat=((330, -135, 52), (165, 30, 8), 26, (16, 9), -100, ()),
    cau_rong=((322, -34, 9.5), (262, 0, 15.5), 32, (16, 9), -20, ()),
    ga_ben_thanh=((-146.4, -68.9, 6.3), (-111, -55, 3.9), 25, (3, 2), -140, ()),
    nhat_tan=((-893, -119.5, 1.75), (-600, -6, 42), 24, (3, 2), -110, ()),
    ba_son=((95, 92, 2.2), (0, -2, 46), 18, (3, 2), 195, ()),
    long_bien=((-582, -25, 1.7), (-549, -3, 12.5), 22, (3, 2), -150, ()))
BAO_MOI = dict(ba_son=(262, 30), nhat_tan=(1600, 30), long_bien=(1000, 12), tan_son_nhat=(335, 47), cau_rong=(338, 30))
DS_MOI = dict(ga_ben_thanh=ds_ga, nhat_tan=ds_nhat_tan, long_bien=lambda: (ds_long_bien(), ds_lb_ke()), ba_son=ds_ba_son, tan_son_nhat=ds_t3, cau_rong=ds_rong)
TROI_MOI = dict(tan_son_nhat=('trua', -100), cau_rong=('trua', -20), ga_ben_thanh=('trua', -140), nhat_tan=('trua', -110), ba_son=('trua', 195), long_bien=('trua', -150))
