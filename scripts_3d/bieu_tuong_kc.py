# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Chín công trình dựng lại theo phản biện khảo cổ học kiến trúc: Tháp Rùa, Chùa Cầu, Po Nagar, Một Cột, Khuê Văn Các, Ngọ Môn, Lăng Bác, Cột cờ Hà Nội, Quốc hội.
Tỷ lệ đo trên ảnh chụp gần trực diện (sai số khoảng 3-5%), khớp với kích thước công bố khi có; không phải bản vẽ hiện trạng."""
import os, random
from hoa_van import *
import nen3d as K_
from bieu_tuong_2 import cn, bon, mai_vn, rong
from bieu_tuong_3 import loft, co_vao
from bieu_tuong_bd import _mau_, dat_
from canh_quan import bui_xen, bui_thap, khom_hoa, cau_vua
from cay_viet import cay
from be_mat import cu_hoa
CT_MOI, SAN_MOI, MAY_MOI, BAO_MOI = {}, {}, {}, {}
TROI_MOI, NGUOI_MOI = {}, {}                      # trời và hướng nắng; người theo câu chuyện từng ảnh: (mã, x, y, góc hoặc điểm nhìn, z)

# ---------------- dùng chung
def vua_o(ten, a, b_, den, Z=(), dai_=1.2, manh=.85, loang=.35, co=1.1, be='vua', bong=0, nen=None):
    """Vôi, đá cũ: hai sắc nền loang, vệt nước đen chảy dọc từ các cao độ Z (dưới gờ, dưới diềm) xuống dai_ mét, và mảng ố rải rác. bong > 0: mảng vữa bong lộ gạch, trị số càng lớn càng nhiều."""
    m = nen or nhieu(ten, a, b_, co, .92); N, K = m.node_tree.nodes, m.node_tree.links.new; B = N['Principled BSDF'].inputs['Base Color']; c0 = B.links[0].from_socket; n = lambda t: N.new('ShaderNode' + t)
    def t(op, *v): q = n('Math'); q.operation = op; [K(x, q.inputs[i]) if isinstance(x, bpy.types.NodeSocket) else setattr(q.inputs[i], 'default_value', x) for i, x in enumerate(v)]; return q.outputs[0]
    g, s, vm = n('NewGeometry'), n('SeparateXYZ'), n('VectorMath'); K(g.outputs['Position'], s.inputs[0]); vm.operation = 'MULTIPLY'; K(g.outputs['Position'], vm.inputs[0]); vm.inputs[1].default_value = (5.5, 5.5, .35)
    def nh(sc_, vec=None): q = n('TexNoise'); K(vec or g.outputs['Position'], q.inputs['Vector']); q.inputs['Scale'].default_value = sc_; q.inputs['Detail'].default_value = 7; q.inputs['Roughness'].default_value = .62; return q.outputs[0]
    def mr(v, p, q_, c=0, d=1): r = n('MapRange'); r.interpolation_type = 'SMOOTHSTEP'; K(v, r.inputs[0]); [setattr(r.inputs[i + 1], 'default_value', x) for i, x in enumerate((p, q_, c, d))]; return r.outputs[0]
    e = None
    for z in Z:                                   # đậm nhất sát dưới gờ, nhạt dần xuống
        f = t('MULTIPLY', mr(s.outputs[2], z - dai_, z), t('LESS_THAN', s.outputs[2], z + .02)); e = f if e is None else t('MAXIMUM', e, f)
    soc = nh(1, vm.outputs[0]); mang = nh(co * 1.7); f = t('MULTIPLY', mr(mang, .50, .68), loang)
    if e is not None: f = t('MAXIMUM', f, t('MULTIPLY', mr(t('ADD', soc, t('MULTIPLY', e, .34)), .56, .86), manh))
    f = t('MULTIPLY', f, mr(nh(14), .25, .55, .55, 1)); x = n('Mix'); x.data_type = 'RGBA'; K(f, x.inputs[0]); K(c0, x.inputs[6]); x.inputs[7].default_value = (*den, 1); K(x.outputs[2], B)
    if bong:
        ad, cb, br, x2 = n('Math'), n('CombineXYZ'), n('TexBrick'), n('Mix'); K(s.outputs[0], ad.inputs[0]); K(s.outputs[1], ad.inputs[1]); K(ad.outputs[0], cb.inputs[0]); K(s.outputs[2], cb.inputs[1]); K(cb.outputs[0], br.inputs['Vector']); i = br.inputs; i['Scale'].default_value = 1; i['Brick Width'].default_value = .23; i['Row Height'].default_value = .07; i['Mortar Size'].default_value = .008
        i['Color1'].default_value, i['Color2'].default_value, i['Mortar'].default_value = (.30, .115, .065, 1), (.20, .080, .050, 1), (.27, .22, .17, 1); x2.data_type = 'RGBA'; K(mr(nh(.75), .70 - bong, .72 - bong), x2.inputs[0]); K(x.outputs[2], x2.inputs[6]); K(br.outputs[0], x2.inputs[7]); K(x2.outputs[2], B)
    m['be_mat'] = be; M[ten] = m; return m
def trong_tt(k, f):
    """Chạy f(du_lieu, khu) trong hệ tọa độ bản đồ, trùng với bối cảnh mà trung_tam() đặt."""
    import bieu_tuong as BT
    (cx, cy), g, lui = BT.DAT[k]; a = math.radians(-g); X, Y = cx + lui * C_(math.radians(g - 90)), cy + lui * S_(math.radians(g - 90))
    with khung(-(cx * C_(a) - cy * S_(a)), -(cx * S_(a) + cy * C_(a)) + lui, -g): f(BT.D, BT.KHU[k], X, Y)
def co_dai(P, n, cao=.45, z=0, ten='codai', hat=5, tranh=None):
    """Rải khóm cỏ cao tự nhiên trong đa giác P."""
    R = random.Random(hat); X, Y = [p[0] for p in P], [p[1] for p in P]
    def khom(i):
        def f():
            Q = random.Random(i + 40)
            for mm, so in (('kc_co', 95), ('kc_co2', 45)):
                V, F = [], []
                for _ in range(so):
                    x, y, h, t, a, w = Q.gauss(0, .30), Q.gauss(0, .30), Q.uniform(.5, 1.15), Q.uniform(0, 2 * PI), Q.uniform(.08, .5), Q.uniform(.007, .014); d, e = Vector((C_(t), S_(t), 0)), Vector((-S_(t), C_(t), 0)) * w; p = Vector((x, y, -.05)); k = len(V)
                    V += [p - e, p + e, p + d * a * .35 * h + e * .8 + Vector((0, 0, h * .62)), p + d * a * .35 * h - e * .8 + Vector((0, 0, h * .62)), p + d * a * h + Vector((0, 0, h * (1 - a * .35)))]; F += [(k, k + 1, k + 2, k + 3), (k + 3, k + 2, k + 4)]
                khoi([tuple(v) for v in V], F, mm)
        return f
    M.setdefault('kc_co', K_.la('kc_co', (.075, .155, .022), (.20, .30, .055))); M.setdefault('kc_co2', K_.la('kc_co2', (.14, .20, .04), (.30, .33, .10)))
    L = [_mau_(f'{ten}{i}', khom(i)) for i in range(4)]; k = 0
    while k < n:
        x, y = R.uniform(min(X), max(X)), R.uniform(min(Y), max(Y))
        if not K_.trong(P, x, y) or (tranh and tranh(x, y)): continue
        k += 1; s = cao * R.uniform(.65, 1.25); [dat(me, x, y, z, R.random() * 360, (max(.6, s * 1.5), max(.6, s * 1.5), s)) for me in L[k % 4]]

def nuoc_(ten, a, b_, song=.5, cao=.02, nham=.045):
    """Mặt nước đục theo màu thật, gợn lăn tăn; không dùng nước trong hồ bơi."""
    m = nhieu(ten, a, b_, .10, nham); N, K = m.node_tree.nodes, m.node_tree.links.new; g, v, n1, bu = [N.new('ShaderNode' + q) for q in ('NewGeometry', 'VectorMath', 'TexNoise', 'Bump')]; v.operation = 'MULTIPLY'; v.inputs[1].default_value = (.55, 1.5, 1); K(g.outputs['Position'], v.inputs[0]); K(v.outputs[0], n1.inputs['Vector']); n1.inputs['Scale'].default_value = 1.6; n1.inputs['Detail'].default_value = 5
    bu.inputs['Strength'].default_value = song; bu.inputs['Distance'].default_value = cao; K(n1.outputs[0], bu.inputs['Height']); K(bu.outputs[0], N['Principled BSDF'].inputs['Normal']); m['be_mat'] = 'khong'; M[ten] = m; return m

def noi_nguoi():
    """Công trình có trong NGUOI_MOI thì đặt người theo danh sách đó, thay cho vị trí mặc định của doi_song."""
    import bieu_tuong as BT
    if getattr(BT.doi_song, 'kc', 0): return
    cu = BT.doi_song
    def moi(k):
        if k not in NGUOI_MOI: return cu(k)
        from xep_nguoi import nguoi
        k in SONG_MOI and SONG_MOI[k]()
        for ma, x, y, g, z in NGUOI_MOI[k]: nguoi(ma, x, y, z=z, **(dict(nhin=g) if isinstance(g, tuple) else dict(goc=g)))
    moi.kc = 1; BT.doi_song = moi
SONG_MOI = {}                                      # sinh khí: hàm đặt các nhóm khách, xe theo từng công trình
DUNG_, BUOC_ = ('hk04', 'hk09', 'hk05', 'hk11', 'hk06', 'hk08', 'hk09', 'k', 'hk04'), ('hk01', 'hk03', 'hk10', 'hk02', 'hk12', 'hk07', 'hk01', 'hk10', 'hk03')
def _ng(ma, x, y, g, z=0):
    """Khách mặc đồ thường, đổi màu áo; g là góc độ hoặc điểm nhìn."""
    from san_bay_song import khach
    from xep_nguoi import huong
    return khach(ma, x, y, huong(x, y, *g) if isinstance(g, tuple) else g, z)
def tum(x, y, n, z=0, hat=0, nhin=None):
    """Nhóm n người đứng quay vào nhau trò chuyện, hoặc cùng ngắm một điểm."""
    R = random.Random(hat * 7 + n); o = R.random() * 6; q = .24 + .16 * n
    for i in range(n): a = o + 2 * PI * i / n; u, v = (x + q * C_(a), y + q * S_(a)) if not nhin else (x + .72 * (i - (n - 1) / 2) + R.uniform(-.08, .08), y + R.uniform(-.3, .3)); _ng(DUNG_[(hat * 3 + i) % len(DUNG_)], u, v, nhin or (x, y), z)
def doan(a, b_, n, z=0, hat=0, lech=.38, doi=True):
    """Dòng người đi từ a tới b_, đi đôi, khoảng cách không đều."""
    R = random.Random(hat + 40); L = math.dist(a, b_); u = ((b_[0] - a[0]) / L, (b_[1] - a[1]) / L); m = math.ceil(n / 2) if doi else n
    for i in range(n): t = L * ((i // 2 if doi else i) + .5 + R.uniform(-.22, .22)) / m; e = (lech if i % 2 else -lech) + R.uniform(-.12, .12); x, y = a[0] + u[0] * t - u[1] * e, a[1] + u[1] * t + u[0] * e; _ng(BUOC_[(hat * 5 + i) % len(BUOC_)], x, y, (x + u[0] * 9, y + u[1] * 9), z)
def la_rung(P, n, z=.02, hat=3, mau_=((.30, .17, .035), (.36, .24, .05), (.16, .075, .03))):
    """Lá rụng thưa trên nền trong đa giác P."""
    R = random.Random(hat); X, Y = [p[0] for p in P], [p[1] for p in P]; [M.setdefault(f'la_r{i}', K_.vl(f'la_r{i}', c, .7)) for i, c in enumerate(mau_)]
    for i in range(n):
        x, y, a, l = R.uniform(min(X), max(X)), R.uniform(min(Y), max(Y)), R.uniform(0, 2 * PI), R.uniform(.035, .07)
        if K_.trong(P, x, y): c, q = C_(a), S_(a); khoi([(x + c * u * l - q * v * l, y + q * u * l + c * v * l, z + .012 + h * l) for u, v, h in ((-1, 0, .1), (0, -.42, -.05), (1, 0, .25), (0, .42, .05))], [(0, 1, 2, 3)], f'la_r{i % 3}')

# ---------------- 1. Tháp Rùa
def thap_rua():
    """Tháp Rùa, hồ Hoàn Kiếm. Tầng một 6,28 x 4,54 m theo số công bố; tầng hai bằng 94% bề ngang; tầng ba 51% với cửa vòm nhô hai đầu; cổ mái và mái cong bốn rồng."""
    cy, b = 2.27, .66; W, R_, N = 'tr_voi', 'tr_do', 'tr_ngoi'
    dz = [b + v for v in (2.45, 3.38, 4.86, 5.86, 6.86, 8.08)]
    vua_o('tr_voi', (.52, .465, .365), (.77, .70, .57), (.070, .060, .045), dz, 1.05, .9, .60, 1.5, bong=.09)
    vua_o('tr_go', (.23, .20, .16), (.46, .42, .34), (.04, .04, .035), dz, .5, .9, .6, 2.2)
    vua_o('tr_do', (.32, .19, .155), (.44, .30, .25), (.07, .055, .045), (), 1, .8, .55, 3); vua_o('tr_ngoi', (.075, .060, .050), (.175, .135, .105), (.05, .05, .04), (), 1, .8, .5, 2.4)
    vua_o('tr_rong', (.24, .24, .235), (.46, .46, .44), (.12, .12, .12), (), 1, .8, .7, 9); GO = 'tr_go'
    cu_hoa('tr_voi', reu=.45, vet=.55, bong=.22, nut=.35, phai=.3, san=.3, lot=(.27, .105, .055)); cu_hoa('tr_ngoi', reu=.40, vet=.3, phai=.3, nut=0, ngua=.9)
    def tang(hw, hd, z0, z1, zc, hc, nx, ny, wg, wb, X):
        """Thân tầng: lớp ngoài có ô chữ nhật lõm, lớp trong là cửa vòm nhọn; mặt trong tường cũng có vữa."""
        def mat(i, L):
            if i % 2 == 0: C = [(-L * X, wb, 1.95), (0, wg, 1.45), (L * X, wb, 1.95)]
            else: C = [(-L * .47, wb * 1.05, 1.9), (L * .47, wb * 1.05, 1.9)]
            mat_dung((-L, L, z0, z1), [dict(x=x, z=z0, w=w + .42, h=zc + hc + .16 - z0, vom=0, kieu='ho', day=.12) for x, w, v in C], W, .12); t = .46
            with khung(0, .12): mat_dung((-L + .12, L - .12, z0, z1), [dict(x=x, z=zc, w=w, h=hc, vom=v, kieu='ho', day=t - .12) for x, w, v in C], W, t - .12)
            with khung(0, t, 180): mat_dung((-L + t, L - t, z0, z1), [dict(x=-x, z=zc, w=w, h=hc, vom=v, kieu='ho', day=.005) for x, w, v in C], W, .005)
            for x, w, v in C: hop(x - w / 2 - .20, x + w / 2 + .20, .015, t + .03, z0 - .02, zc + .004, GO)
        bon(0, cy, hw, hd, mat); hop(-hw + .4, hw - .4, cy - hd + .4, cy + hd - .4, z1 - .12, z1 + .02, W)
    def diem_(hw, hd, z, ra=.17, h=.35): P = cn(-hw, hw, cy - hd, cy + hd); phao(P, [(0, z), (.05, z), (.05, z + h * .22), (ra * .55, z + h * .30), (ra * .55, z + h * .50), (ra, z + h * .62), (ra, z + h * .88), (ra * .8, z + h), (-.3, z + h)], GO); hop(-hw + .2, hw - .2, cy - hd + .2, cy + hd - .2, z + h - .10, z + h - .004, GO)
    # bệ thấp, gần thẳng, ba bậc ở cửa giữa
    lt(cn(-3.42, 3.42, cy - 2.55, cy + 2.55), -.3, b - .16, GO); lt(cn(-3.27, 3.27, cy - 2.40, cy + 2.40), -.3, b, GO); [hop(-.75, .75, cy - 2.55 - .28 * i, cy - 2.4, -.3, b - .02 - .14 * i, GO) for i in (1, 2)]
    h1, d1, h2, d2 = 3.14, 2.27, 2.96, 2.09
    tang(h1, d1, b, b + 2.45, b + .06, 2.02, 3, 2, 1.40, .84, .665); diem_(h1, d1, b + 2.45)
    # lan can tầng hai: tường thấp, mảng gạch đỏ lộ, trụ góc
    z = b + 2.78; bon(0, cy, h1 - .03, d1 - .03, lambda i, L: (hop(-L, L, 0, .20, z, z + .13, GO), hop(-L, L, -.02, .22, z + .46, z + .57, GO), hop(-L + .1, L - .1, .035, .18, z + .1, z + .5, R_), [hop(x - .14, x + .14, -.015, .21, z, z + .5, GO) for x in ((-L * .36, L * .36) if i % 2 == 0 else (0,))], hop(-L - .03, -L + .27, -.03, .27, z, z + .66, GO), hop(-L - .07, -L + .31, -.07, .31, z + .60, z + .68, GO), tien(-L + .12, .12, [(.12, z + .66), (.15, z + .74), (.10, z + .83), (.02, z + .88)], GO, 10)))
    tang(h2, d2, b + 2.78, b + 4.87, b + 2.86, 1.80, 3, 2, 1.30, .78, .665); diem_(h2, d2, b + 4.86, .16, .32)
    # lan can con tiện tầng ba
    z = b + 5.16; con = lambda: tien(0, 0, [(.05, 0), (.055, .05), (.032, .09), (.05, .19), (.045, .27), (.030, .36), (.05, .41), (.05, .46)], GO, 8)
    def lc(i, L):
        hop(-L, L, .02, .17, z, z + .09, GO); hop(-L, L, 0, .19, z + .53, z + .64, GO); tr = [-L, -L * .36, L * .36] if i % 2 == 0 else [-L]
        for a, c in zip(tr, tr[1:] + [L]):
            n = int((c - a - .3) / .155)
            for j in range(n): x, y, _ = diem(a + .25 + (c - a - .37) * j / max(1, n - 1), .095); _L.append((x, y))
        [hop(x - .02, x + .25, -.02, .23, z, z + .68, GO) for x in tr[:1]]; [hop(x - .13, x + .13, -.01, .20, z, z + .66, GO) for x in tr[1:]]; tien(-L + .115, .105, [(.10, z + .66), (.14, z + .75), (.09, z + .84), (.02, z + .90)], GO, 10)
    _L = []; bon(0, cy, h2 - .02, d2 - .02, lc); g_ = K_.KH[-1].inverted()
    for x, y in _L: p = g_ @ Vector((x, y, 0)); dat_(_mau_('tr_con', con), p.x, p.y, z + .08)
    # tầng ba: mặt trước có lỗ tròn, hai đầu cửa vòm nhô
    h3, d3 = 1.60, 1.18; z0, z1 = b + 5.10, b + 6.88; zt = b + 6.10
    def mat3(i, L):
        lo_ = [dict(x=0, z=0, w=0, h=0, P=[(.33 * C_(2 * PI * j / 28), zt + .33 * S_(2 * PI * j / 28)) for j in range(28)], kieu='toi', day=.34)] if i == 0 else []; mat_dung((-L, L, z0, z1), lo_, W, .3)
        if i == 0: vanh_dung(0, zt, .33, .41, -.035, .02, GO, n=28); [vanh_dung(s * .82, zt + .02, .13, .20, -.03, .02, GO, n=18) for s in (-1, 1)]; hop(-L, L, -.05, .02, z0, z0 + .52, GO); hop(-L - .02, L + .02, -.09, .02, z0 + .50, z0 + .60, GO)
        if i % 2 == 0: [hop(x - .10, x + .10, -.035, .02, z0 + .5, z1, W) for x in (-L + .10, L - .10)]
        if i == 2: hop(-L + .25, L - .25, -.03, .02, z0 + .5, z0 + .58, GO)
    bon(0, cy, h3, d3, mat3); hop(-h3 + .1, h3 - .1, cy - d3 + .1, cy + d3 - .1, z1 - .1, z1, W)
    for s in (-1, 1):
        with khung(s * h3, cy, 90 * s):           # khối cửa vòm cuốn nhô ở đầu ngắn
            w, n_, hh = .66, .50, 1.18; A = [(w * C_(PI * j / 14), z0 + hh + w * .72 * S_(PI * j / 14)) for j in range(15)]; P = [(-w, z0), (w, z0)] + A
            with khung(0, -n_): mat_dung(P, [dict(x=0, z=z0 + .10, w=.62, h=1.22, vom=1.0, kieu='toi', day=.40)], W, .40); vien(0, z0 + .10, .62, 1.22, 1.0, .08, .04, GO)
            khoi([(x, y, zz) for y in (-n_ - .05, .02) for x, zz in [(x * 1.07, z0 + hh + (zz - z0 - hh) * 1.10 + .03) for x, zz in A]], [(j, j + 15, j + 16, j + 1)[::-1] for j in range(14)], N); khoi([(x, -n_ - .05, zz) for k_ in (1.0, 1.10) for x, zz in [(x * (1 + (k_ - 1) * .7), z0 + hh + (zz - z0 - hh) * k_ + (.03 if k_ > 1 else 0)) for x, zz in A]], [(j, j + 15, j + 16, j + 1) for j in range(14)], GO)
            [khoi([(e * w, -n_, z0), (e * w, 0, z0), (e * w, 0, z0 + hh), (e * w, -n_, z0 + hh)], [(0, 1, 2, 3)[::e]], W) for e in (-1, 1)]
    def mai4(hw, hd, iw, id_, z, h, buoc, m):
        """Mái bốn dốc hơi võng, ngói ống nổi, bờ dải tròn."""
        T = (0, .5, 1); q = lambda v: (hw + (iw - hw) * v, hd + (id_ - hd) * v, z + h * (.72 * v + .28 * v * v))
        for v0, v1 in zip(T, T[1:]):
            a, c = q(v0), q(v1); A, B_ = cn(-a[0], a[0], cy - a[1], cy + a[1]), cn(-c[0], c[0], cy - c[1], cy + c[1])
            for i in range(4): j = (i + 1) % 4; mai_phang([(*A[i], a[2]), (*A[j], a[2]), (*B_[j], c[2]), (*B_[i], c[2])], m, buoc, .052)
        hop(-hw + .02, hw - .02, cy - hd + .02, cy + hd - .02, z - .10, z - .01, GO); phao(cn(-hw, hw, cy - hd, cy + hd), [(-.25, z - .16), (-.05, z - .12), (.02, z - .05), (.02, z + .015), (-.05, z + .02)], GO)
        for sx in (-1, 1):
            for sy in (-1, 1): ong([(sx * q(v)[0], cy + sy * q(v)[1], q(v)[2] + .045) for v in (0, .25, .5, .75, 1)], .065, .06, GO, 8)
    mai4(h3 + .17, d3 + .17, 1.30, .88, b + 6.92, .46, .175, N); phao(cn(-1.36, 1.36, cy - .94, cy + .94), go_(b + 7.36, .07, .03), GO)
    h4, d4 = 1.34, .92; za, zb = b + 7.36, b + 8.06; bon(0, cy, h4, d4, lambda i, L: (mat_dung((-L, L, za, zb), [], W), i == 0 and (hop(-.80, .80, -.03, .02, za + .18, zb - .14, GO), hop(-.74, .74, -.045, .0, za + .23, zb - .19, 'tr_bien')), i % 2 and (vanh_dung(0, (za + zb) / 2 + .02, .16, .24, -.05, .02, GO, n=20), vanh_dung(0, (za + zb) / 2 + .02, 0.02, .10, -.03, .02, GO, n=14)), [hop(x - .07, x + .07, -.03, .02, za, zb, GO) for x in (-L + .07, L - .07)]))
    M['tr_bien'] = nhieu('tr_bien', (.52, .51, .48), (.68, .67, .63), 5, .9); M['tr_bien']['be_mat'] = 'vua'
    zm = b + 8.16; mai4(h4 + .22, d4 + .24, .30, .10, zm, .62, .165, N); hop(-.42, .42, cy - .16, cy + .16, zm + .55, zm + .72, GO)
    tien(0, cy, [(.20, zm + .70), (.22, zm + .76), (.12, zm + .80), (.19, zm + .92), (.15, zm + 1.04), (.06, zm + 1.10), (.10, zm + 1.16), (.07, zm + 1.25), (.01, zm + 1.36)], 'tr_rong', 14)
    for sx in (-1, 1):
        for sy in (-1, 1):                        # rồng bò theo bờ dải, thân lượn, đầu ngẩng cao vượt khỏi góc mái
            ex, ey = h4 + .22, d4 + .24; p = lambda v, n: (sx * (.30 + (ex - .30) * v), cy + sy * (.10 + (ey - .10) * v), zm + .62 * (1 - v) * (.86 + .14 * (1 - v)) + n)
            rong([p(.12, .10), p(.30, .30), p(.48, .12), p(.68, .30), p(.88, .12), p(1.0, .16), p(1.06, .38), p(1.15, .60)], .105, 'tr_rong', 1.0)
            for v in (.9, .55): bau(*p(v, .10), .06, .06, .08, GO, 6, 4)
    # cây bụi mọc kẽ tường
    for x, y, z, s in ((.35, cy - 2.98 + .9, b + 3.3, .55), (-1.9, cy - 2.2, b + 2.85, .32), (2.5, cy - 1.7, b + 5.3, .30), (-1.2, cy - 1.0, b + 7.0, .28)): bui_thap(x, y, s, z)
def s_thap_rua():
    """Gò cỏ dẹt giữa hồ, rộng khoảng 3,8 lần tháp; mặt hồ lục theo đường bờ bản đồ; đai cây cổ thụ liền mạch quanh hồ."""
    nuoc_('ho_guom', (.026, .050, .024), (.040, .070, .032)); cy = 2.27
    f = lambda k, n=48: [((12.2 * k + .9 * S_(3 * t + 1)) * C_(t) + 1.2, cy + (8.0 * k + .7 * C_(2 * t)) * S_(t)) for t in [2 * PI * i / n for i in range(n)]]
    P = f(1); lt(f(1.0), -1.2, -.03, 'dat'); lt(f(.94), -.4, .06, 'co'); lt(f(.72), -.4, .16, 'co'); co_dai(f(.99), 1500, .42, .02, tranh=lambda x, y: abs(x) < 3.45 and abs(y - cy) < 2.6 or abs(x) < .9 and -1.4 < y < 0)
    def g(D, khu, X, Y):
        lt(tron((X, Y), 34, 40), -1.6, -.104, 'ho_guom'); R = random.Random(8); G_ = [[tuple(p) for p in P] for P in D['nuoc'][khu] if len(P) in (48, 50) and min(p[0] for p in P) > -120]
        for P in G_:
            lt(P, -1.6, -.10, 'ho_guom'); S = sum(a[0] * c[1] - c[0] * a[1] for a, c in zip(P, P[1:] + P[:1])) > 0; du = 0
            for a, c in zip(P, P[1:] + P[:1]):
                if abs(a[0] - 20.3) < .2 and abs(c[0] - 20.3) < .2 or math.dist(a, (X, Y)) < 45 or math.dist(c, (X, Y)) < 45: continue          # đường chia ô dữ liệu và mép gò
                L = math.dist(a, c); u = ((c[0] - a[0]) / L, (c[1] - a[1]) / L); n = (u[1], -u[0]) if S else (-u[1], u[0]); dai([a, c], .5, -.5, .30, 'da'); lt([(a[0] + n[0] * .2, a[1] + n[1] * .2), (c[0] + n[0] * .2, c[1] + n[1] * .2), (c[0] + n[0] * 26, c[1] + n[1] * 26), (a[0] + n[0] * 26, a[1] + n[1] * 26)], -.5, -.02 + .02 * R.random(), 'co')
                while du < L:
                    x, y = a[0] + u[0] * du, a[1] + u[1] * du; v = K_.diem(x, y)
                    if v.y > 20 and abs(v.x) < v.y * .55 + 40 and os.environ.get('TRONG') != '1':          # chỉ trồng phía bờ nhìn thấy, cho nhẹ bộ nhớ
                        for k_, (d0, d1) in enumerate(((2, 5), (7, 12), (13, 18), (20, 26))): e = R.uniform(d0, d1); cay(R.choice(('xa_cu', 'xa_cu', 'si', 'viet') if k_ else ('si', 'viet')), x + n[0] * e + R.uniform(-2, 2), y + n[1] * e + R.uniform(-2, 2), R.uniform(1.0, 1.35) * (1.45 if k_ else 1.05))
                    du += R.uniform(6.5, 9)
                du -= L
    trong_tt('thap_rua', g); noi_nguoi(); d = (-.317, -.949); n9 = (-d[1], d[0]); q9 = lambda u, v: (d[0] * u + n9[0] * v, d[1] * u + n9[1] * v)          # bờ hồ phía người xem: kè đá, lối đi, cỏ
    vua_o('tr_ke', (.20, .195, .175), (.32, .31, .28), (.07, .07, .05), (.5,), .6, .8, .7, 2, 'da'); lt([q9(76.2, -26), q9(112, -26), q9(112, 26), q9(76.2, 26)], -1.2, .52, 'tr_ke'); lt([q9(75.9, -26), q9(76.5, -26), q9(76.5, 26), q9(75.9, 26)], .3, .66, 'tr_ke')
CT_MOI['thap_rua'] = thap_rua; SAN_MOI['thap_rua'] = s_thap_rua; MAY_MOI['thap_rua'] = ((-31.7, -94.9, 2.35), (-.6, 2.3, 4.0), 150, (4, 3), -112, ()); BAO_MOI['thap_rua'] = (14, 12); TROI_MOI['thap_rua'] = ('trua', -122)

# ---------------- 2. Chùa Cầu
CCB = 1.45                                        # cao độ bờ kè so với nền bản đồ; mặt nước -.09
def _cc_vl():
    vua_o('cc_do', (.36, .040, .036), (.46, .075, .062), (.17, .022, .020), (), 1, .5, .55, .8); vua_o('cc_voi', (.66, .64, .59), (.78, .76, .71), (.34, .33, .30), (), 1, .5, .30, 1.6)
    vua_o('cc_tru', 0, 0, (.095, .080, .055), (2.6, .55), 1.1, .9, .9, 1.9, 'da', nen=gach_lat('cc_tru', (.25, .205, .145), (.50, .43, .33), (.17, .145, .105), .34, .085, .95, .5))
    vua_o('cc_ngoi', (.33, .125, .070), (.56, .30, .19), (.13, .070, .048), (), 1, .5, .8, 5); hang_ngoi('cc_ngoi', .125, .6); M['cc_ngoi']['be_mat'] = 'khong'
    M.update(cc_lam=vl('cc_lam', (.030, .120, .50), .18), cc_lam2=vl('cc_lam2', (.20, .38, .72), .2), cc_su=vl('cc_su', (.80, .82, .84), .18), cc_nau=vl('cc_nau', (.20, .045, .028), .75), cc_cam=nhieu('cc_cam', (.36, .115, .035), (.46, .17, .055), 3, .6)); [M[k].__setitem__('be_mat', 'khong') for k in ('cc_lam', 'cc_lam2', 'cc_su')]
    vua_o('cc_go', (.060, .032, .020), (.105, .055, .034), (.03, .02, .015), (), 1, .4, .5, 4, 'son'); M['cc_hoc'] = _da_hoc('cc_hoc', (.27, .22, .155), (.55, .46, .34), 3.6); nuoc_('cc_nuoc', (.045, .066, .022), (.075, .105, .036), .5, .012); cu_hoa('cc_tru cc_hoc', reu=.45, vet=.6, phai=.3, nut=0, san=0); cu_hoa('cc_do', reu=.10, vet=.35, phai=.35, nut=.15, bong=0, san=CCB)          # trùng tu xong 2024: tường, mái còn mới, chỉ chân trụ và kè có rêu
def _da_hoc(ten, a, b_, o=2.6, mach=(.40, .36, .29)):
    """Kè đá hộc xây mạch vữa: ô voronoi, mỗi viên một sắc."""
    m = vl(ten, a, .92); N, K = m.node_tree.nodes, m.node_tree.links.new; n = lambda t: N.new('ShaderNode' + t); g, v, w, r, e, x, bu = n('NewGeometry'), n('TexVoronoi'), n('TexVoronoi'), n('ValToRGB'), n('MapRange'), n('Mix'), n('Bump'); v.feature = 'F1'; w.feature = 'DISTANCE_TO_EDGE'
    for q in (v, w): K(g.outputs['Position'], q.inputs['Vector']); q.inputs['Scale'].default_value = o
    s = n('SeparateColor'); K(v.outputs['Color'], s.inputs[0]); K(s.outputs[0], r.inputs[0]); E = r.color_ramp.elements; E[0].color, E[1].color = (*a, 1), (*b_, 1); K(w.outputs[0], e.inputs[0]); e.inputs[1].default_value, e.inputs[2].default_value = .02, .06; x.data_type = 'RGBA'; K(e.outputs[0], x.inputs[0]); x.inputs[6].default_value = (*mach, 1); K(r.outputs[0], x.inputs[7]); B = N['Principled BSDF'].inputs; K(x.outputs[2], B['Base Color']); bu.inputs['Strength'].default_value = .8; bu.inputs['Distance'].default_value = .04; K(e.outputs[0], bu.inputs['Height']); K(bu.outputs[0], B['Normal']); m['be_mat'] = 'khong'; return m
def _xoan(x, z, r, chieu, goc, m, y=0, day=.24, vong=6.2):
    """Cuộn mây khảm sứ dẹt, đuôi vút."""
    ong([(x + chieu * r * (1 - .80 * t) * C_(goc + vong * t), y, z + r * (1 - .80 * t) * S_(goc + vong * t)) for t in [i / 16 for i in range(17)]], r * day, r * day * .55, m, 6)
def _lua(x, z, h, m, y=0, nga=0):
    """Ngọn lửa cong vút."""
    ong([(x, y, z), (x + nga * h * .25 + h * .10, y, z + h * .35), (x + nga * h * .45 - h * .06, y, z + h * .68), (x + nga * h * .75 + h * .05, y, z + h)], h * .15, h * .015, m, 6)
def chua_cau():
    """Chùa Cầu (Lai Viễn Kiều), Hội An, theo hiện trạng sau tu bổ 2024: bốn trụ hai mố, năm khoang nước, năm gian; mái cầu gãy khúc, hai nhà đầu cầu nóc quay vuông góc, bờ nóc khảm sứ lam."""
    _cc_vl(); W, N, T, D, S = 'cc_go', 'cc_ngoi', 'cc_voi', 'cc_do', 'cc_tru'; d = 3.9; H = 4.75; na = -.09
    def gay(P): return lambda x: next(a[1] + (c[1] - a[1]) * (abs(x) - a[0]) / (c[0] - a[0]) for a, c in zip(P, P[1:]) if abs(x) <= c[0] + 1e-6 or c is P[-1])
    f = gay([(0, 3.15), (1.71, 3.12), (3.33, 2.90), (H, 2.62), (9.2, 1.75)]); X = [-H, -3.33, -1.71, 1.71, 3.33, H]
    # trụ, mố và khoang nước: hai mặt trước sau và lòng khoang
    P = [(-5.6, -1.2), (5.6, -1.2)] + [(x, f(min(abs(x), H)) - .50) for x in (5.6, H, 3.33, 1.71, -1.71, -3.33, -H, -5.6)]; K9 = [(0, 2.5, 2.52, 0), (-2.42, .86, 2.30, .85), (2.42, .86, 2.30, .85), (-3.86, .72, 2.02, .9), (3.86, .72, 2.02, .9)]
    lo_ = lambda y=0: [dict(x=x, z=-1.1, w=w, h=t + 1.1, vom=v, kieu='ho', day=d - .3) for x, w, t, v in K9]
    with khung(0, .10): mat_dung(P, lo_(), S, d - .3)
    with khung(0, d - .10, 180): mat_dung([(-x, z) for x, z in P][::-1], [dict(q, x=-q['x'], day=.01) for q in lo_()], S, .01)
    for x, w in ((-1.62, .74), (1.62, .74), (-3.17, .64), (3.17, .64)): hop(x - w / 2 - .06, x + w / 2 + .06, -.02, d + .02, -1.2, .16, S)
    for y in (.02, d - .2): hop(-1.32, 1.32, y, y + .18, 2.36, 2.52, 'cc_cam')
    [hop(-1.25, 1.25, y - .09, y + .09, 2.40, 2.55, W) for y in (1.0, 1.95, 2.9)]
    for y0, s in ((0, -1), (d, 1)):               # dầm vôi trắng ba đoạn, gờ chỉ, trụ con ứng với cột
        for a, c in zip(X, X[1:]):
            for z0, z1, r in ((-.60, 0, 0), (-.13, .02, .07), (-.045, .03, .10), (-.60, -.52, .045)): ya, yb = sorted((y0 + s * r, y0 - s * .16)); khoi([(x, y, f(x) + z) for z in (z0, z1) for x, y in ((a, ya), (c, ya), (c, yb), (a, yb))], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], T)
        for x in (-1.71, 1.71): ya, yb = sorted((y0 + s * .085, y0)); hop(x - .10, x + .10, ya, yb, f(x) - .60, f(x) - .10, T)
        ya, yb = sorted((y0 + s * .012, y0)); hop(-.96, .96, ya, yb, 2.75, 2.89, 'cc_nau'); ya, yb = sorted((y0 + s * .03, y0)); [hop(-.92 + .23 * i, -.92 + .23 * i + .15, ya, yb, 2.785, 2.855, 'cc_cam') for i in range(9)]
    for a, c in zip(X, X[1:]): khoi([(a, .1, f(a) + .035), (c, .1, f(c) + .035), (c, d - .1, f(c) + .035), (a, d - .1, f(a) + .035)], [(0, 1, 2, 3), (3, 2, 1, 0)], W)
    g = gay([(0, 4.86), (1.71, 4.84), (3.33, 4.62), (4.9, 4.30)]); run = d / 2 + .92; R9 = gay([(0, 1.62), (1.71, 1.60), (4.9, 1.50)])          # cao độ diềm và độ cao mái
    zr = lambda x, v: g(x) + R9(x) * (.74 * v + .26 * v * v)
    for y in (.10, d - .10):                      # cột, xà, lan can thanh gỗ dẹt đầu nhọn
        for x in X[1:-1]: hop(x - .075, x + .075, y - .075, y + .075, f(x), zr(x, .36), W); hop(x - .11, x + .11, y - .11, y + .11, f(x), f(x) + .10, 'cc_nau')
        for i, (a, c) in enumerate(zip(X, X[1:])):
            thanh((a, y, zr(a, .30) - .05), (c, y, zr(c, .30) - .05), .10, .20, W)
            for h in (.12, .46): thanh((a, y, f(a) + h), (c, y, f(c) + h), .045, .06, W)
            n = 20 if i == 2 else 10
            for j in range(n): x = a + (c - a) * (j + .75) / (n + .5); z = f(x); khoi([(x + u, y + e, z + h) for e in (-.045, -.015) for u, h in ((-.035, .04), (.035, .04), (.035, .57), (0, .66), (-.035, .57))], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5)] + [(j_, j_ + 5, (j_ + 1) % 5 + 5, (j_ + 1) % 5) for j_ in range(5)], W)
    # mái cầu: ngói âm dương, dải vữa trắng nổi giữa các hàng, đầu hàng là đĩa sứ men lam
    B9 = .257; n = 37; x0 = -n * B9 / 2
    def dia():
        for r, y, m in ((.088, 0, 'cc_su'), (.062, -.012, 'cc_lam'), (.030, -.020, 'cc_su')): c = tron((0, 0), r, 14); khoi([(p[0], y, p[1]) for p in c] + [(p[0], .03, p[1]) for p in c], [tuple(range(14))] + [(i, i + 14, (i + 1) % 14 + 14, (i + 1) % 14) for i in range(14)], m)
    Mdia = _mau_('cc_dia', dia)
    for s in (-1, 1):
        yy = lambda v: d / 2 + s * run * (1 - v); J = 8
        for i in range(n):
            a = x0 + i * B9; c = a + B9; TD = [(a, 0), (a + .06, -.035), (c - .06, -.035), (c, 0)]; V = [(x, yy(j / J), zr(x, j / J) + h) for j in range(J + 1) for x, h in TD]; khoi(V, [(j * 4 + k, j * 4 + k + 1, j * 4 + k + 5, j * 4 + k + 4)[::1 if s < 0 else -1] for j in range(J) for k in range(3)], N)
        for i in range(n + 1):
            x = x0 + i * B9; TD = [(x - .062, -.01), (x - .045, .05), (x, .072), (x + .045, .05), (x + .062, -.01)]
            for m_, (p, q) in ((N, (0, .12)), (N, (.12, 1))):
                V = [(u, yy(p + (q - p) * j / J), zr(x, p + (q - p) * j / J) + h) for j in range(J + 1) for u, h in TD]; khoi(V, [(j * 5 + k, j * 5 + k + 1, j * 5 + k + 6, j * 5 + k + 5)[::1 if s < 0 else -1] for j in range(J) for k in range(4)], m_)
            for e in (-1, 1): thanh((x + e * .066, yy(.0), zr(x, 0) + .012), (x + e * .066, yy(.5), zr(x, .5) + .010), .026, .030, T); thanh((x + e * .066, yy(.5), zr(x, .5) + .010), (x + e * .066, yy(1), zr(x, 1) + .012), .026, .030, T)
            if i < n + 1: [dat(me, x, yy(0) + s * .03, zr(x, 0) + .015, 0 if s < 0 else 180) for me in Mdia]
        XX = [x0, -3.33, -1.71, 1.71, 3.33, -x0]
        for a, c in zip(XX, XX[1:]): khoi([(x, yy(v), zr(x, v) - .10) for v in (0, .5, 1) for x in (a, c)], [(0, 1, 3, 2)[::-s], (2, 3, 5, 4)[::-s]], W); thanh((a, yy(0) - s * .03, zr(a, 0) - .075), (c, yy(0) - s * .03, zr(c, 0) - .075), .05, .09, T)
        for x in [x0 + .3 + .52 * i for i in range(18)]: thanh((x, yy(0) - s * .08, zr(x, .02) - .14), (x, yy(.98), zr(x, .98) - .14), .06, .07, W)
    # bờ nóc: thân trắng, lòng nâu đỏ có gờ, khảm sứ nối liền
    def bo_noc(XR, z, cao, cong=0):
        """XR: (x0, x1); z(x): chân; đầu bờ hất cong."""
        a, c = XR; m = 14; Q = [a + (c - a) * i / m for i in range(m + 1)]; zc = lambda x: z(x) + cong * abs((x - (a + c) / 2) / ((c - a) / 2)) ** 3
        for i in range(m):
            p, q = Q[i], Q[i + 1]
            for u0, u1, r, mm in ((-.12, cao, .10, T), (cao, cao + .05, .14, T), (cao * .10, cao * .16, .125, 'cc_lam2'), (cao * .22, cao * .86, .112, 'cc_nau') if 0 < i < m - 1 else (cao * .3, cao * .5, .105, 'cc_lam2')): khoi([(x, d / 2 + e, zc(x) + u) for u in (u0, u1) for x, e in ((p, -r), (q, -r), (q, r), (p, r))], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mm)
            if 0 < i < m - 1:
                for k_ in range(3): x = p + (q - p) * (k_ + .5) / 3; r = min(.045, (q - p) / 8); [khoi([(x + u, d / 2 + e * .118, zc(x) + cao * .54 + h) for u, h in ((-r, 0), (0, -cao * .2), (r, 0), (0, cao * .2))], [(0, 1, 2, 3)[::-e]], ('cc_su', 'cc_cam')[(i + k_) % 2]) for e in (-1, 1)]
        return zc
    zg = lambda x: zr(x, 1) + .02
    bo_noc((-4.62, -1.66), zg, .27, .05); bo_noc((1.66, 4.62), zg, .27, .05); z2 = bo_noc((-1.66, 1.66), lambda x: zg(0) + .06, .34, .16)
    y9 = d / 2; zz = z2(0) + .39
    # chính giữa: mặt trời lửa; hai bên rồng mây
    tien_ = lambda r, y, m: khoi([(r * C_(t), y9 + y, zz + .22 + r * S_(t)) for t in [2 * PI * i / 20 for i in range(20)]] + [(r * C_(t), y9 - y, zz + .22 + r * S_(t)) for t in [2 * PI * i / 20 for i in range(20)]], [tuple(range(20)), tuple(range(39, 19, -1))] + [(i, i + 20, (i + 1) % 20 + 20, (i + 1) % 20) for i in range(20)], m); tien_(.20, -.07, 'cc_su'); tien_(.165, -.09, 'cc_lam'); tien_(.10, -.10, 'cc_su'); tien_(.05, -.11, 'cc_lam2'); [_xoan(sx * .40, zz + .10, .12, sx, PI, 'cc_lam2', y9 - .03) for sx in (-1, 1)]
    for i in range(9): a = PI * i / 8; ong([(C_(a) * .15, y9, zz + .22 + S_(a) * .15), (C_(a + .12) * .27, y9, zz + .22 + S_(a + .12) * .29), (C_(a - .05) * .42, y9, zz + .22 + S_(a - .05) * (.52 if i % 2 == 0 else .42))], .075, .008, 'cc_lam' if i % 2 == 0 else 'cc_lam2', 6)
    for s in (-1, 1):
        for i, (x, r) in enumerate(((.34, .10), (.52, .11), (.70, .085))): _xoan(s * x, z2(x) + .39 + r * .8, r, s, PI, ('cc_lam', 'cc_lam2')[i % 2], y9)
        rong([(s * u, y9, z2(u) + .40 + h) for u, h in ((1.42, .05), (1.28, .22), (1.10, .10), (.98, .24), (1.08, .38), (.96, .46))], .060, 'cc_lam', 1.1); [_xoan(s * x, z2(x) + .39 + r * .7, r, -s, 0, 'cc_su', y9 + .02) for x, r in ((1.18, .07), (.88, .07))]; [_lua(s * x, z2(x) + .40, h, 'cc_lam2', y9, s * .7) for x, h in ((1.40, .34), (1.52, .26), (.80, .20))]
        # hồi văn gấp khúc trên hai đoạn mái thấp
        ck = lambda x: zg(x) + .33 + .05 * abs((x - 3.14) / 1.48) ** 3
        for i in range(4):
            x = 2.55 + .40 * i; z = ck(x); w = .17; L_ = [(-w, 0), (-w, .26), (w, .26), (w, .06), (-.05, .06), (-.05, .16), (.06, .16)]
            for (a, h), (c, h2) in zip(L_, L_[1:]): a, c = s * (x + a), s * (x + c); hop(min(a, c) - .022, max(a, c) + .022, y9 - .05, y9 + .05, z + min(h, h2) - .02, z + max(h, h2) + .025, 'cc_lam')
        for x, r in ((2.12, .10), (4.05, .10)): _xoan(s * x, ck(x) + .09, r, s, 0, 'cc_lam2', y9); _lua(s * (x + .13), ck(x), .28, 'cc_lam', y9, s * .5)
        for x, z, r in ((1.72, z2(1.66) + .22, .16), (4.66, zg(4.6) + .20, .15)): _xoan(s * x, z, r * 1.25, s, PI * .5, T, y9, .42, 5.6); _xoan(s * x, z, r, s, PI * .5, 'cc_nau', y9, .34, 5.6)
        for x, v0, lam in ((1.66, .52, 0), (4.62, .06, 1)):            # bờ dải chạy từ nóc xuống
            for e in (-1, 1):
                yv = lambda v: d / 2 + e * run * (1 - v); Q = [(s * x, yv(v), zr(x, v) + .10 + (.30 if x < 2 else .16) * max(0, (v - v0) / (1 - v0)) ** 1.5) for v in [v0 + (1 - v0) * i / 8 for i in range(9)]]; ong(Q, .10, .11, T, 8); [thanh((a[0], a[1], a[2] + .07), (c[0], c[1], c[2] + .07), .16, .05, T) for a, c in zip(Q, Q[1:])]; p = Vector(Q[0])
                ong([p, p + Vector((0, e * .14, .02)), p + Vector((0, e * .24, .13)), p + Vector((0, e * .20, .25)), p + Vector((0, e * .10, .24)), p + Vector((0, e * .10, .16))], .09, .04, T, 7); lam and [bau(s * x, p.y + e * .10, p.z + .34 + .05 * k_, .05, .10 - .02 * k_, .07, ('cc_lam', 'cc_lam2')[k_ % 2], 8, 5) for k_ in range(3)]
        # máng xối giữa hai mái, miệng máng trắng
        for e, y in ((-1, .95), (1, d - .95)): thanh((s * 4.86, d / 2, zr(4.8, .75)), (s * 4.86, d / 2 + e * (run + .12), 4.20), .22, .10, T); ye = d / 2 + e * (run + .10); hop(s * 4.86 - .11, s * 4.86 + .11, min(ye, ye + e * .30), max(ye, ye + e * .30), 4.10, 4.16, T); [hop(s * 4.86 + u - .025, s * 4.86 + u + .025, min(ye, ye + e * .30), max(ye, ye + e * .30), 4.12, 4.28, T) for u in (-.10, .10)]
    # hai nhà đầu cầu: tường vôi đỏ, chân nở, mái nóc quay vuông góc trục cầu
    for s in (-1, 1):
        p, q = sorted((s * H, s * 9.15)); TD = [(-.0, .0)]
        with khung((p + q) / 2, d / 2):
            hw, hd = (q - p) / 2, d / 2 + .10; Bz = CCB; P9 = cn(-hw, hw, -hd, hd); hop(-hw, hw, -hd, hd, .2, 4.22, D); phao(P9, [(0, .1), (.17, .1), (.17, Bz + .10), (.13, Bz + .40), (.02, Bz + .52), (0, Bz + .56)], D); phao(P9, [(0, 4.02), (.05, 4.06), (.05, 4.14), (.10, 4.18), (.10, 4.24), (0, 4.26)], T)
            e = s * hw; ya = sorted((e, e + s * .02)); hop(*ya, -.95, .95, Bz + .12, 3.75, 'toi_'); [hop(*sorted((e - s * .02, e + s * .10)), y - .10, y + .10, Bz, 3.85, W) for y in (-1.0, 1.0)]; hop(*sorted((e - s * .02, e + s * .10)), -1.1, 1.1, 3.75, 3.95, W)
        A, B_ = mai_vn((p + q) / 2 - 2.62, (p + q) / 2 + 2.62, -.98, d + .98, 4.22, 1.42, N, ho=.50, nhac=.28, R=1.5, buoc=.257, nep=T, tran=W, cong_=.36, mui=False); xm = (p + q) / 2
        for e, yq in ((-1, -.98), (1, d + .98)):  # khảm lam trên bờ guột, đầu hồi đỏ, đầu nóc cuộn
            for sx in (-1, 1):
                for k_ in range(5): v = .06 + .10 * k_; x = xm + sx * 2.62 * (1 - v); y = d / 2 + e * (d / 2 + .98 - 2.62 * v); z = 4.22 + 1.42 * (.64 * v + .36 * v * v) + .28 * max(0, 1 - v * 2.62 * 1.4 / 1.5) ** 2.2 + .32; bau(x, y, z, .10, .10, .09 + .03 * (k_ == 0), ('cc_lam', 'cc_su', 'cc_lam2')[k_ % 3], 8, 5)
                ong([(xm + sx * 2.62, yq, 4.60), (xm + sx * 2.78, yq + e * .12, 4.72), (xm + sx * 2.84, yq + e * .16, 4.92), (xm + sx * 2.72, yq + e * .08, 5.02), (xm + sx * 2.66, yq, 4.92)], .10, .04, T, 7); bau(xm + sx * 2.74, yq + e * .1, 4.86, .06, .06, .08, 'cc_lam', 8, 5)
            ye = (A if e < 0 else B_)[1]
            with khung(xm, ye - e * -.02, 0 if e < 0 else 180):
                for i in range(7): a = PI * i / 6; _lua(.24 * C_(a), A[2] + .30 + .10 * S_(a), .26 + .16 * S_(a), ('cc_lam', 'cc_lam2')[i % 2], -.06, .8 * C_(a))
                [_xoan(sx * .30, A[2] + .22, .15, sx, PI, 'cc_lam', -.10) for sx in (-1, 1)]; [_xoan(sx * .55, A[2] - .12, .10, sx, 0, 'cc_su', -.12) for sx in (-1, 1)]; bau(0, -.06, A[2] + .30, .13, .06, .13, 'cc_su', 12, 6)
        for i in range(9): y = A[1] + (B_[1] - A[1]) * (i + .5) / 9; bau(xm, y, A[2] + .50, .05, .16, .11, ('cc_lam', 'cc_lam2')[i % 2], 8, 5)
    # miếu Bắc Đế nối phía sau, nóc cao hơn mái cầu
    y0 = d; [hop(*sorted((e * 1.3, e * 2.2)), y0 + .2, y0 + 4.4, -1.2, 2.4, S) for e in (-1, 1)]; hop(-2.2, 2.2, y0 + .2, y0 + 4.4, 2.38, 2.9, S); hop(-1.9, 1.9, y0 + .5, y0 + 4.2, 2.9, 5.0, D); hop(-1.0, 1.0, y0 + .3, y0 + .5, 2.9, 4.8, W); mai_vn(-2.6, 2.6, y0 - .2, y0 + 5.0, 5.0, 2.1, N, ho=.55, nhac=.35, R=1.5, buoc=.257, nep=T, tran=W); [_xoan(x, 7.75, .16, 1 if x > 0 else -1, 0, 'cc_lam', y0 + 2.4) for x in (-1.2, -.7, -.25, .25, .7, 1.2)]
def _nha_vang(x0, x1, y0, y1, h, mat='-y', bc=False):
    """Nhà phố vôi vàng mái ngói âm dương cũ, cửa gỗ nâu, hai tầng. mat: các mặt có cửa."""
    hop(x0, x1, y0, y1, -.6, h, 'cc_vang'); phao(cn(x0, x1, y0, y1), go_(h * .52, .16, .10), 'cc_voi'); phao(cn(x0, x1, y0, y1), co_phao(h - .28, .28, .22), 'cc_voi')
    def m(i, L):
        n = max(1, int(2 * L / 2.3))
        for j in range(n):
            x = -L + 2 * L * (j + .5) / n
            for z, hh, w in ((.05, 2.35, .62), (h * .52 + .85, 1.45, .48)):
                hop(x - w - .10, x + w + .10, -.05, .02, z - .05, z + hh + .10, 'cc_go'); hop(x - w, x + w, -.03, .02, z, z + hh, 'toi_')
                for s in (-1, 1): hop(x + s * w / 2 - w / 2 + .03, x + s * w / 2 + w / 2 - .03, -.085, -.02, z + .04, z + hh - .02, 'cc_xanh' if (i + j) % 3 == 0 else 'cua_nau'); [hop(x + s * w / 2 - w / 2 + .10, x + s * w / 2 + w / 2 - .10, -.10, -.08, z + hh * k + .06, z + hh * (k + .3) - .02, 'cc_go') for k in (.04, .36, .68)]
                hop(x - w - .16, x + w + .16, -.12, .02, z + hh + .10, z + hh + .17, 'cc_voi')
    bon((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2, m); mai_vn(x0 - .5, x1 + .5, y0 - .5, y1 + .5, h, min(x1 - x0, y1 - y0) * .33, 'mai_cu', ho=.999, nhac=.05, R=1, buoc=.27, nep='cc_voi', tran='cc_go', cong_=.15, mui=False)
def den_long(x, y, z, m, r=.17, go_='cc_go'):
    """Đèn lồng Hội An."""
    bau(x, y, z, r, r, r * 1.05, m, 12, 7); tien(x, y, [(r * .4, z - r * 1.1), (r * .4, z - r * .9)], go_, 10); tien(x, y, [(r * .4, z + r * .9), (r * .4, z + r * 1.1)], go_, 10); thanh((x, y, z - r * 1.9), (x, y, z - r), .03, .03, m); thanh((x, y, z + r), (x, y, z + r * 2.2), .012, .012, go_)
def s_chua_cau():
    """Lòng rạch hẹp giữa hai bờ kè đá hộc, nhà vôi vàng sát hai đầu cầu, bèo và chậu cau trên bờ."""
    vua_o('cc_vang', (.62, .36, .060), (.74, .47, .110), (.32, .20, .07), (1.4 + CCB,), 1.6, .6, .4, .7); M['cc_xanh'] = vl('cc_xanh', (.06, .16, .13), .6); M['den_do'] = vl('den_do', (.55, .02, .015), .6); M['den_vg'] = vl('den_vg', (.75, .42, .03), .6); R = random.Random(4); B = CCB
    lt(cn(-5.2, 5.2, -70, 46), -1.8, -.09, 'cc_nuoc')
    for s in (-1, 1):
        k = lambda y: 4.70 + .035 * max(0, -y); Y = [46, 5, -.2, -12, -26, -46]; P = [(s * k(y), y) for y in Y]; lt(P + [(s * 40, Y[-1]), (s * 40, Y[0])], -1.5, B - .02, 'lat_da')
        for a, c in zip(P, P[1:]): n = (-s * .22, 0); khoi([(a[0] + n[0], a[1], -1.0), (c[0] + n[0], c[1], -1.0), (c[0], c[1], B), (a[0], a[1], B)], [(0, 1, 2, 3)[::-s]], 'cc_hoc')
        dai([(p[0] + s * .22, p[1]) for p in P[2:]], .46, B - .05, B + .10, 'cc_hoc')
    # mố đất đá chân kè, bèo
    for i in range(46): s = R.choice((-1, 1)); y = R.uniform(-9, -.3); x = s * (4.55 + .035 * -y - abs(R.gauss(0, .28))); r = R.uniform(.08, .26); bau(x, y, -.10 + r * .3, r, r * .8, r * .55, 'cc_hoc', 7, 4)
    def beo():
        for i in range(26): a, r = R.uniform(0, 2 * PI), R.uniform(0, .42); x, y, h, w = r * C_(a), r * S_(a), R.uniform(.05, .20), R.uniform(.045, .075); khoi([(x + w * C_(t), y + w * S_(t), h + .03 * C_(2 * t + a)) for t in [2 * PI * j / 7 for j in range(7)]], [tuple(range(7))], 'kc_beo'); thanh((x * .7, y * .7, -.02), (x, y, h), .012, .012, 'kc_beo')
    M['kc_beo'] = K_.la('kc_beo', (.07, .19, .03), (.17, .32, .06)); L = [_mau_(f'beo{i}', beo) for i in range(3)]
    for cx, cy, r, n in ((-3.6, -3.2, .9, 16), (-4.3, -6.8, 1.0, 20), (3.7, -5.6, .8, 10), (-2.0, -4.0, .5, 5), (4.1, -10.5, 1.1, 14)): [dat(me, R.gauss(cx, r * .5), R.gauss(cy, r * .7), -.09, R.random() * 360, R.uniform(.7, 1.3)) for _ in range(n) for me in L[R.randrange(3)]]
    with khung(0, 0, 0, B):
        _nha_vang(-15.6, -7.1, -13.5, -4.0, 6.3); _nha_vang(-22, -10.6, 7.6, 18, 6.0); _nha_vang(10.8, 21, 9, 19, 6.6); _nha_vang(11.8, 20, -17, -5.2, 6.4); _nha_vang(-20, -9.2, 21, 31, 6.4); _nha_vang(6.6, 15, 22, 32, 6.0)
        for x, y in ((-5.75, -2.3), (-5.65, -4.6)): tien(x, y, [(.24, 0), (.36, .25), (.40, .42), (.44, .46), (.36, .46)], 'cc_cam', 16); cay('cau_kieng', x, y, .36, .42)
        for i, (x, y, z) in enumerate(((-6.85, -5.2, 2.75), (-6.85, -7.4, 2.75), (-6.85, -9.6, 2.75), (11.5, -7, 2.8), (11.5, -9.5, 2.8))): den_long(x, y, z, ('den_do', 'den_vg')[i % 2])
        noi_nguoi(); cay('nhan', 8.4, 12.5, 1.25); cay('si', -8.2, 9.8, .9)
    for x, y in ((-3.0, 24), (3.2, 30)): cay('si', x * 2.2, y, 1.3, B)
CT_MOI['chua_cau'] = chua_cau; SAN_MOI['chua_cau'] = s_chua_cau; TROI_MOI['chua_cau'] = ('trua', -80); MAY_MOI['chua_cau'] = ((-1.6, -17.5, 1.75), (.35, 0, 3.05), 34, (16, 10), -76, ()); BAO_MOI['chua_cau'] = (24, 34)

# ---------------- 3. Tháp Bà Po Nagar
def _pn_vl():
    g = lambda t, a, b_, c, h=.052: gach_lat(t, a, b_, c, .27, h, .95, .5)
    for t_, Z_ in (('pn_g', (12.5,)), ('pn_g2', (7.6,)), ('pn_g3', (4.7,))): vua_o(t_, 0, 0, (.060, .040, .026), Z_, 2.2, .85, .55, .55, 'gach_xay', nen=g(t_, (.66, .315, .105), (.40, .150, .050), (.27, .130, .060)))
    vua_o('pn_c', 0, 0, (.040, .032, .024), (17.2, 20.1, 21.9, 11.5), 1.5, .9, .85, .9, 'gach_xay', nen=g('pn_c', (.54, .245, .090), (.27, .105, .046), (.17, .095, .055)))
    vua_o('pn_m', 0, 0, (.30, .125, .065), (), 1, .5, .4, .5, 'gach_xay', nen=g('pn_m', (.72, .315, .125), (.56, .215, .080), (.44, .19, .09)))
    vua_o('pn_d', (.085, .080, .072), (.20, .19, .17), (.03, .03, .027), (), 1, .6, .6, 3, 'da'); M['pn_den'] = nhieu('pn_den', (.030, .028, .026), (.065, .060, .055), 4, .55); M['pn_den']['be_mat'] = 'da'
    cu_hoa('pn_g pn_g2 pn_g3', reu=.50, vet=.55, phai=.45, nut=0, san=0, ngua=.6); cu_hoa('pn_c', reu=.62, vet=.7, phai=.5, nut=0, san=0, ngua=.7); cu_hoa('pn_m', reu=.12, vet=.25, phai=.30, nut=0, san=0, ngua=.2)
def _la(w, z0, h, phinh=.10, n=9):
    """Nửa cung lá đề từ chân lên đỉnh: hơi phình trên chân rồi thu nhọn. Trả về đa giác (x, z)."""
    N = [(w * (1 + phinh * math.sin(math.pi * min(1, t * 2.4)) - 0) * max(0, 1 - t ** 2.2) ** .78, z0 + h * t) for t in [i / n for i in range(n + 1)]]; return [(-x, z) for x, z in N][::-1][1:] + N[:]
def _dun(P, y0, y1, m):
    """Đùn đa giác (x, z) theo y, kín mọi mặt; chấp nhận đa giác lồi hoặc hơi lõm quanh tâm."""
    S = sum(a[0] * c[1] - c[0] * a[1] for a, c in zip(P, P[1:] + P[:1])); P = P if S > 0 else P[::-1]; n = len(P); khoi([(x, y, z) for y in (y0, y1) for x, z in P], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [((i + 1) % n, i, i + n, (i + 1) % n + n) for i in range(n)], m)
def _nac(cx, cy, hx, hy, z, L, m):
    """Chồng lớp gạch giật cấp: L = [(nhô, cao)] từ dưới lên; trả về cao độ đỉnh."""
    for e, h in L: hop(cx - hx - e, cx + hx + e, cy - hy - e, cy + hy + e, z, z + h + .003, m); z += h
    return z
def _diem_cham(cx, cy, hx, hy, z, k, m):
    """Diềm gạch Chăm: loe từng hàng, hàng nụ gạch, rồi thu."""
    z1 = _nac(cx, cy, hx, hy, z, [(.05 * k, .14 * k), (.14 * k, .10 * k), (.10 * k, .16 * k), (.22 * k, .12 * k), (.32 * k, .10 * k), (.27 * k, .20 * k), (.42 * k, .12 * k), (.52 * k, .13 * k), (.34 * k, .12 * k), (.18 * k, .14 * k)], m)
    for i, (L, D) in enumerate(((hx, hy), (hy, hx), (hx, hy), (hy, hx))):
        with khung(cx, cy, 90 * i): n = max(3, int(2 * L / (.36 * k))); [hop(x - .075 * k, x + .075 * k, -D - .40 * k, -D - .2 * k, z + .64 * k, z + .80 * k, m) for x in [-L + 2 * L * (j + .5) / n for j in range(n)]]
    return z1
def _thap_con(cx, cy, r, z, h, m, th=True):
    """Tháp góc thu nhỏ: bệ, thân có cửa giả, ba tầng mái, chỏm."""
    Z = _nac(cx, cy, r, r, z, [(.18 * r, h * .05), (.05 * r, h * .05), (-.08 * r, h * .30), (.10 * r, h * .05), (.22 * r, h * .05), (0, h * .04), (-.28 * r, h * .13), (-.12 * r, h * .05), (-.45 * r, h * .10), (-.32 * r, h * .04), (-.62 * r, h * .08)], m); tien(cx, cy, [(r * .30, Z), (r * .34, Z + h * .02), (r * .02, Z + h * .07)], m, 8)
    for i in range(4):
        with khung(cx, cy, 90 * i): _dun(_la(r * .42, z + h * .12, h * .40), -r * 1.12, -r * .8, m)
def _cua_gia(w, z0, zt, h, sau, m1, m2, lop=3, tru_=True):
    """Cửa giả nhô: các lớp vòm lá đề lồng nhau trên trụ, lớp sau lớn, lớp trước nhỏ; mặt ở y=0, nhô về -y."""
    for k in range(lop):
        f = 1 - .24 * k; y = -sau * (k + 1) / lop; ww = w * f; zz = zt - k * h * .03; hh = h * (1 - .20 * k)
        hop(-ww, ww, y, .02, z0, zz, m1); _dun(_la(ww * 1.12, zz, hh), y - .06, .02, m2 if k % 2 == 0 else m1); [hop(-ww - e, ww + e, y - e, .02, z, z + dz, m1) for e, z, dz in ((.08, zz - .34, .10), (.15, zz - .24, .12), (.10, zz - .12, .10), (.10, z0, .20), (.05, z0 + .2, .16))]
        if k < lop - 1: _dun(_la(ww * .93, zz + .05, hh * .86), y - .13, y - .05, m1)
    if tru_: f = 1 - .24 * (lop - 1); [hop(s * w * f - .13, s * w * f + .13, -sau - .13, -sau + .1, z0, zt - .4, m1) for s in (-1, 1)]; hop(-w * f * .55, w * f * .55, -sau - .05, -sau, z0 + .3, zt - .55, m2); hop(-.035, .035, -sau - .09, -sau, z0 + .3, zt - .55, m1)
def _gan_dung(L, bo, z0, z1, m, so=5, nho=.24):
    """Chùm gờ đứng trên một nửa mặt tường, từ khối cửa giả (rộng nửa bo) ra góc."""
    for s in (-1, 1):
        W = (L - bo) / so
        for j in range(so): c = bo + W * (j + .5); p = nho * (1.35 if j in (so - 1,) else (.55, 1.0)[j % 2 == 0]); hop(*sorted((s * (c - W * .37), s * (c + W * .37))), -p, .02, z0, z1, m); j % 2 == 0 and hop(*sorted((s * (c - W * .17), s * (c + W * .17))), -p - .07, .02, z0 + .35, z1 - .3, m)
def _chan_thap(cx, cy, r, z, L, m, tr=True):
    """Bệ giật cấp có hàng tháp nhỏ trang trí dưới chân."""
    Z = _nac(cx, cy, r, r, z, L, m)
    if tr:
        for i in range(4):
            with khung(cx, cy, 90 * i):
                for x in [-r + .15 + (2 * r - .3) * j / 7 for j in range(8)]:
                    if abs(x) > r * .36: _nac(x, -r - .38, .24, .16, Z - .25, [(.06, .16), (0, .34), (.07, .10), (-.05, .16), (-.12, .14)], m); tien(x, -r - .38, [(.10, Z + .64), (.02, Z + .86)], m, 6)
    return Z
def durga(z, w, h, y=0):
    """Trán cửa đá: Mahishasuramardini nhiều tay đạp trâu, hai nhạc công hai bên, trong khung lá đề đế phẳng."""
    m = 'pn_d'; P = [(-w, z), (w, z)] + [(w * (1.02 - .02 * t) * (1 - t ** 1.7) ** .9, z + h * (.12 + .88 * t)) for t in [i / 9 for i in range(10)]]; P = P + [(-x, q) for x, q in P[2:-1][::-1]]; Q = [(x * .86, z + (q - z) * .86 + h * .05) for x, q in P]; _dun(P, y - .10, y + .2, m)
    n = len(P); khoi([(x, y - .26, q) for x, q in P] + [(x, y - .26, q) for x, q in Q] + [(x, y - .10, q) for x, q in P] + [(x, y - .10, q) for x, q in Q], [f_ for i in range(n) for j in [(i + 1) % n] for f_ in ((i, j, n + j, n + i), (j, i, 2 * n + i, 2 * n + j), (n + i, n + j, 3 * n + j, 3 * n + i))], m); hop(-w, w, y - .30, y, z - .03, z + h * .13, m)
    k = h / 2.0; Y = y - .19; b_ = lambda x, q, a, c, e=None: bau(x * k, Y, z + h * .13 + q * k, a * k, .09 * k, (e or c) * k, m, 8, 5); o = lambda L_, r0, r1: ong([(x * k, Y - .03, z + h * .13 + q * k) for x, q in L_], r0 * k, r1 * k, m, 6)
    b_(0, 1.28, .085, .11); o([(0, 1.36), (0, 1.50), (.01, 1.60)], .075, .02); b_(0, .98, .15, .17); b_(0, .76, .12, .13); o([(-.04, .72), (-.26, .56), (-.14, .20)], .085, .05); o([(.05, .72), (.33, .52), (.20, .12), (.27, .10)], .085, .045); bau(.05 * k, Y, z + h * .13 + .11 * k, .26 * k, .10 * k, .11 * k, m, 9, 5); b_(.33, .13, .09, .08)
    for s in (-1, 1):
        for a, c in ((.30, 1.22), (.40, 1.02), (.38, .80), (.24, .72)): o([(s * .12, 1.05), (s * a * .72, c - .10), (s * a, c)], .042, .026)
        X = s * .78; b_(X, .60, .06, .075); b_(X, .40, .085, .13); o([(X, .30), (X + s * .14, .18), (X - s * .02, .04)], .05, .03); o([(X, .30), (X - s * .14, .20), (X - s * .16, .03)], .05, .03); o([(X, .47), (X - s * .12, .40), (X - s * .16, .50)], .032, .022)
def _sanh_cham(w, y0, y1, z0, zt, h, m1, m2, cua=.72, hc=2.75, tt=True):
    """Tiền sảnh dài: tường có trụ áp, mái vòm cuốn cung nhọn dày, cửa đá đen."""
    hop(-w - .35, w + .35, y0 - .35, y1, 0, z0 * .5, m1); hop(-w - .18, w + .18, y0 - .18, y1, z0 * .5, z0, m1); d = y1 - y0
    for s in (-1, 1):
        hop(*sorted((s * w, s * (cua + .28))), y0 + .02, y1, z0, zt, m1); n = max(2, int(d / 1.1)); [hop(*sorted((s * w, s * (w + .12))), y0 + d * j / n + .1, y0 + d * j / n + .1 + d / n * .42, z0, zt - .3, m1) for j in range(n)]; [hop(*sorted((s * w * .5, s * (w + e))), y0 - e * .7, y1, z, z + q + .003, m1) for e, z, q in ((.10, zt - .34, .12), (.20, zt - .22, .12), (.14, zt - .10, .12), (.15, z0 + .01, .22))]
        hop(*sorted((s * cua, s * (cua + .34))), y0 - .20, y0 + .22, z0, z0 + hc, 'pn_den'); X = s * (cua + .12); tien(X, y0 - .30, [(.19, z0), (.19, z0 + .45), (.13, z0 + .52), (.15, z0 + .9), (.12, z0 + 1.0), (.12, z0 + 1.6), (.17, z0 + 1.72), (.12, z0 + 1.84), (.13, z0 + hc - .6), (.19, z0 + hc - .5), (.19, z0 + hc)], 'pn_den', 8)
    hop(-cua, cua, y0 + .55, y0 + .6, z0, zt, 'toi_'); hop(-cua - .55, cua + .55, y0 - .42, y0 + .25, z0 + hc, z0 + hc + .32, 'pn_den'); hop(-w * .98, w * .98, y0 + .03, y1, z0 + hc + .3, zt, m1); hop(-cua - .7, cua + .7, y0 - .5, y1, z0 - .14, z0 + .01, 'pn_d')
    L = _la(w * 1.10, zt, h, .20, 14); _dun([(x * .97, zt + (z - zt) * .96) for x, z in L], y0 + .15, y1, m2)
    for k in range(5): f = 1.0 - .035 * (k % 2); y = y0 - .10 + k * d / 5; _dun([(x * f, zt + (z - zt) * f) for x, z in L], y, y + d / 5 * .55, m2)
    for k in range(4): f = .86 - .14 * k; _dun([(x * f, zt + .03 + (z - zt) * f * .98) for x, z in L], y0 - .16 - .06 * k, y0, m1 if k % 2 else m2)
    if tt: durga(zt + .10, w * .52, h * .42, y0 - .40)
def po_nagar():
    """Tháp Bà Po Nagar: tháp chính (công bố khoảng 23 m) có tiền điện mái tháp con và tiền sảnh cửa đá; tháp Nam mái chóp phồng (18 m); tháp Tây Bắc mái yên ngựa; tháp Đông Nam mái thắt eo."""
    _pn_vl(); G, C, P_ = 'pn_g', 'pn_c', 'pn_m'; cy, a = 10.6, 4.35
    # ---- tháp chính
    z = _chan_thap(0, cy, a, 0, [(1.05, .30), (.85, .22), (.98, .16), (.70, .30), (.50, .18), (.60, .14), (.34, .24), (.16, .22)], G); zt = 12.4; hop(-a, a, cy - a, cy + a, z - .02, zt, G)
    def mat(i, L):
        _gan_dung(L, 1.75, z, zt, G, 5, .30); [hop(-L - e, L + e, -e, 0, zt - 1.0 + q, zt - 1.0 + q + .14, G) for e, q in ((.34, .0), (.40, .24), (.34, .48))]
        if i: _cua_gia(1.75, z - .5, 6.9, 5.1, 1.55, G, C, 3)
    bon(0, cy, a, a, mat); z = _diem_cham(0, cy, a, a, zt, 1.15, C)
    r = a; ZT = [z]
    for t, (f, h) in enumerate(((.78, 2.75), (.56, 2.15), (.36, 1.45))):      # ba tầng trên lặp hình thân tháp
        rr = a * f; k = (.62, .48, .34)[t]; hop(-rr, rr, cy - rr, cy + rr, z - .05, z + h, C); _nac(0, cy, rr, rr, z, [(.20, .16), (.10, .14)], C)
        def tang(i, L, z=z, h=h, rr=rr, k=k, t=t):
            _gan_dung(L, rr * .42, z, z + h, C, 3 - (t == 2), .16 * (1 - .25 * t)); w = rr * .40
            for q in range(3): f_ = 1 - .22 * q; _dun(_la(w * f_ * 1.15, z + h * .42, h * (.66 - .10 * q)), -.62 * k * (q + 1) - .05, 0, (C, G)[q % 2]); hop(-w * f_, w * f_, -.62 * k * (q + 1), 0, z, z + h * .43, (G, C)[q % 2])
            hop(-w * .30, w * .30, -.62 * k * 3 - .03, -.5, z + .1, z + h * .42, 'pn_d' if t else 'toi_')
        bon(0, cy, rr, rr, tang); R = r + (.05 if t else .02) - (.62, .50, .36)[t]
        for sx in (-1, 1):
            for sy in (-1, 1):
                _thap_con(sx * R, cy + sy * R, (.60, .46, .33)[t], z - .05, (3.0, 2.3, 1.6)[t], C); q = r + .42 * (1 - .25 * t); X, Y = sx * q, cy + sy * q      # sừng, chim đá vươn ở góc diềm
                ong([(X - sx * .35, Y - sy * .35, z - .12), (X, Y, z - .02), (X + sx * .22, Y + sy * .22, z + .26), (X + sx * .16, Y + sy * .16, z + .52)], .10, .03, 'pn_d', 6)
        for i in range(4):                         # tượng đá nhỏ đứng trên diềm
            with khung(0, cy, 90 * i): [(bau(s * r * .46, -r - .12, z + .16, .13, .22, .15, 'pn_d', 8, 5), ong([(s * r * .46, -r - .26, z + .22), (s * r * .46, -r - .40, z + .42), (s * r * .46, -r - .50, z + .40)], .06, .03, 'pn_d', 5)) for s in (-1, 1)]
        z = _diem_cham(0, cy, rr, rr, z + h - .25, k, C); r = rr
    _nac(0, cy, .95, .95, z - .1, [(0, .30), (.10, .10), (-.18, .28), (-.06, .08), (-.42, .26), (-.62, .22)], C)
    # ---- tiền điện: tháp con riêng, rồi tiền sảnh
    w, y0, y1 = 2.55, 2.0, cy - a - .1; cw = (y0 + y1) / 2; hd = (y1 - y0) / 2; z = _nac(0, cw, w, hd, 0, [(.75, .30), (.55, .30), (.66, .16), (.42, .34), (.22, .30)], 'pn_g2'); zt = 7.0; hop(-w, w, y0, y1 + .3, z - .02, zt, 'pn_g2')
    def mat2(i, L): _gan_dung(L, .95, z, zt, 'pn_g2', 3, .20); i % 2 and _cua_gia(.92, z, 4.3, 2.35, .62, 'pn_g2', C, 3)
    bon(0, cw, w, hd, mat2); z = _diem_cham(0, cw, w, hd, zt, .85, C); hx, hy = w, hd
    for t, (f, h) in enumerate(((.74, 1.55), (.50, 1.15), (.27, .75))):
        a1, b1 = w * f, hd * f; hop(-a1, a1, cw - b1, cw + b1, z - .05, z + h, C); bon(0, cw, a1, b1, lambda i, L: ([_dun(_la(L * .42 * (1 - .22 * q), z + h * .1, h * (1.05 - .15 * q)), -.20 * (q + 1), 0, (C, 'pn_g2')[q % 2]) for q in range(3)], _gan_dung(L, L * .45, z, z + h, C, 2, .10)))
        [_thap_con(sx * (hx - .42 + .1 * t), cw + sy * (hy - .42 + .1 * t), (.42, .32, .22)[t], z - .05, (1.9, 1.4, .9)[t], C) for sx in (-1, 1) for sy in (-1, 1)]; z = _diem_cham(0, cw, a1, b1, z + h - .15, (.42, .32, .22)[t], C); hx, hy = a1, b1
    _nac(0, cw, .5, .4, z - .06, [(0, .16), (-.15, .16), (-.3, .16)], C)
    _sanh_cham(1.75, -.9, 2.1, 1.35, 4.95, 3.9, 'pn_g3', C, .68, 2.7)
    for i in range(6): hop(-1.25, 1.25, -.95 - .33 * (6 - i), -.9, 1.35 * i / 7, 1.35 * (i + 1) / 7, 'pn_g2')
    # ---- tháp Nam
    x0, y0, q = -13.6, 11.4, 3.75; z = _chan_thap(x0, y0, q, 0, [(.85, .34), (.62, .22), (.74, .16), (.45, .32), (.22, .26)], 'pn_g2'); zt = 7.5; hop(x0 - q, x0 + q, y0 - q, y0 + q, z - .02, zt, 'pn_g2')
    def matn(i, L):
        [hop(*sorted((s * (L - .02), s * (L - .62))), -.16, .02, z, zt, 'pn_g2') for s in (-1, 1)]; [hop(*sorted((s * (L * .60 - .25), s * (L * .60 + .25))), -.12, .02, z, zt - .4, 'pn_g2') for s in (-1, 1)]
        if i: _cua_gia(1.22, z - .6, 4.15, 3.1, 1.35, 'pn_g2', C, 3); _nac(0, -.75, 1.5, .75, 0, [(.25, .5), (.1, .3), (0, .4)], 'pn_g2')
    bon(x0, y0, q, q, matn); z = _nac(x0, y0, q, q, zt - .05, [(.10, .14), (.24, .12), (.16, .18), (.34, .14), (.46, .14), (.30, .14), (.12, .10)], 'pn_g2'); N = 74; h = 8.7; pr = lambda t: (q + .02) * (1 - t ** 1.45) ** .97 + .42 * t
    for i in range(N): t = i / N; e = pr(t); hop(x0 - e, x0 + e, y0 - e, y0 + e, z + h * t, z + h * (i + 1) / N + .001, P_)
    tien(x0, y0, [(.52, z + h), (.60, z + h + .08), (.44, z + h + .16), (.56, z + h + .30), (.52, z + h + .46), (.30, z + h + .66), (.14, z + h + .78), (.12, z + h + .92), (.02, z + h + 1.10)], P_, 16)
    with khung(x0, 0): _sanh_cham(1.95, 2.5, y0 - q + .1, 1.15, 4.45, 4.75, 'pn_g3', C, .72, 2.65, False); [hop(-1.3, 1.3, 2.4 - .31 * (6 - i), 2.45, 1.15 * i / 7, 1.15 * (i + 1) / 7, P_) for i in range(6)]; [hop(*sorted((s * 1.3, s * 1.62)), .6, 2.4, 0, .75, 'pn_g2') for s in (-1, 1)]
    # ---- tháp Tây Bắc (khoảng 9 m, mái yên ngựa) và Đông Nam (khoảng 7,1 m, mái thắt eo rồi loe); chiều cao theo một nguồn
    x1, y1, q = 13.5, 17.5, 2.25; z = _nac(x1, y1, q, q, 0, [(.45, .35), (.3, .3), (.15, .3)], 'pn_g3'); hop(x1 - q, x1 + q, y1 - q, y1 + q, z, 5.0, 'pn_g3'); bon(x1, y1, q, q, lambda i, L: (_gan_dung(L, .8, z, 5.0, 'pn_g3', 3, .14), _cua_gia(.78, z, 3.1, 1.7, .55, 'pn_g3', C, 3))); z = _diem_cham(x1, y1, q, q, 4.9, .6, C); [_thap_con(x1 + sx * 1.8, y1 + sy * 1.8, .36, z - .05, 1.5, C) for sx in (-1, 1) for sy in (-1, 1)]
    with khung(x1, y1, 90): [_dun([(x * f, z + (v - z) * f) for x, v in _la(1.75, z, 3.2, .18)], -1.7 + .14 * k, 1.7 - .14 * k, (C, 'pn_g3')[k % 2]) for k, f in enumerate((.90, .95, 1.0))]
    x2, y2, q = -25.5, 9.5, 2.05; z = _nac(x2, y2, q, q, 0, [(.40, .35), (.25, .3), (.1, .25)], C); hop(x2 - q, x2 + q, y2 - q, y2 + q, z, 3.4, C)
    for i in range(26): t = i / 26; e = q * (1 - .34 * t ** .8) if t < .62 else q * (.77 + .10 * S_((t - .62) / .38 * PI)) if t < .8 else q * .92 * (1 - (t - .8) / .2) + .12; hop(x2 - e, x2 + e, y2 - e, y2 + e, 3.4 + 3.7 * t, 3.4 + 3.7 * (t + 1 / 26) + .002, C)
def s_po_nagar():
    """Sân đỉnh đồi lát tấm xám sáng, chậu vạn tuế, đại và cây rừng bao quanh; lư hương trước tháp."""
    M['pn_san'] = gach_lat('pn_san', (.30, .295, .28), (.40, .39, .37), (.15, .15, .14), .5, .5, .9); M['pn_san']['be_mat'] = 'da'; lt(cn(-36, 26, -26, 31), -.3, .02, 'pn_san'); vua_o('pn_chau', (.20, .055, .035), (.30, .09, .055), (.06, .03, .025), (), 1, .4, .5, 4); R = random.Random(2)
    dai([(-36, -26), (-36, 31), (26, 31), (26, -26)], .4, 0, .62, 'pn_g')
    def tue():
        tien(0, 0, [(.24, 0), (.36, .30), (.42, .34), (.42, .42), (.34, .42)], 'pn_chau', 16); tien(0, 0, [(.14, .4), (.17, .62), (.12, .78)], 'than', 10); Q = random.Random(5)
        for i in range(34):
            g, n = i * 2.4, Q.uniform(.25, 1.15); L_ = Q.uniform(.75, 1.0); d = Vector((C_(g), S_(g), 0)); Pt = [Vector((0, 0, .74)) + d * L_ * u + Vector((0, 0, L_ * (n * u - (.55 + .5 * n) * u * u))) for u in [j / 9 for j in range(10)]]; e = Vector((-S_(g), C_(g), 0)); V, F = [], []
            for j in range(1, 10):
                w = .15 * math.sin(PI * min(.97, j / 10 + .10)); p = Pt[j]; t = (Pt[j] - Pt[j - 1])
                for s in (-1, 1): k = len(V); V += [p - t * .45, p + t * .10, p + e * s * w + t * .55 - Vector((0, 0, w * .25))]; F.append((k, k + 1, k + 2))
            khoi([tuple(v) for v in V], F, 'kc_tue')
    la_rung(cn(-26, 6, -12, 6), 260); noi_nguoi()
    M['kc_tue'] = K_.la('kc_tue', (.035, .10, .018), (.09, .20, .035)); T9 = _mau_('kc_tue', tue)
    for x, y in ((-16.6, .2), (-10.6, .2), (-8.0, 2.4), (-6.2, 4.4), (-18.6, 5.2), (-4.2, 1.0), (3.6, -1.6), (6.6, 3.8), (7.2, 9.5), (-19.8, 13.5), (-22, 6.4), (10.2, 14.5)): dat_(T9, x, y, .02, R.uniform(.95, 1.35))
    m = 'pn_den'; x, y = -9.4, -3.4; tien(x, y, [(.20, .52), (.42, .62), (.52, .82), (.50, 1.02), (.38, 1.12), (.46, 1.20), (.46, 1.26), (.36, 1.26)], m, 20); [ong([(x + .30 * C_(t), y + .30 * S_(t), .62), (x + .36 * C_(t), y + .36 * S_(t), .3), (x + .34 * C_(t), y + .34 * S_(t), .02)], .09, .06, m, 8) for t in (.5, 2.6, 4.7)]; [ong([(x + s * .44, y, 1.18), (x + s * .52, y, 1.36), (x + s * .44, y, 1.52)], .045, .045, m, 6) for s in (-1, 1)]
    for t, x, y, s in (('xa_cu', 13, 25, 1.1), ('si', 19, 12, 1.2), ('xa_cu', 21, 20, 1.2), ('viet', 8, 27, 1.2), ('si', -4, 27, 1.2), ('xa_cu', -12, 29, 1.1), ('viet', -22, 25, 1.2), ('si', -30, 20, 1.2), ('xa_cu', -32, 9, 1.1), ('su_dai', 15.5, 4.5, 1.3), ('su_dai', -24, 17, 1.3), ('viet', 23, 3, 1.1), ('si', -33, -4, 1.1)): cay(t, x, y, s)
    cay('su_dai', -13.6, -9.6, 1.55)               # cành đại ở tiền cảnh
CT_MOI['po_nagar'] = po_nagar; SAN_MOI['po_nagar'] = s_po_nagar; MAY_MOI['po_nagar'] = ((-20.2, -10.2, 1.7), (-8.2, 7, 8.6), 21, (16, 10), -62, ()); BAO_MOI['po_nagar'] = (42, 36); TROI_MOI['po_nagar'] = ('trua', -56)

# ---------------- 4. Chùa Một Cột
def mai_vay(x0, x1, y0, y1, z, h, m, ho=.5, nhac=.55, R=2.2, cong_=.42, hang=.115, nep='mc_nep', tran='mc_go', r=.075, day=.07):
    """Mái ngói vảy (mũi hài) bốn góc cong: từng hàng ngói chồng mí thật, mép dưới so le, không có ngói ống. Trả về hàm cao độ P(p, q, v) và hai đầu nóc."""
    W, D = x1 - x0, y1 - y0; doc = W >= D; B = (D if doc else W) / 2; L = (W if doc else D) / 2; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; t = B; hp = lambda p, q: (cx + p, cy + q) if doc else (cx - q, cy + p); zv = lambda v: h * ((1 - cong_) * v + cong_ * v * v)
    def P(p, q, v, n=0): e = min(math.hypot(abs(p) - L, abs(q) - B), R) / R; x, y = hp(p, q); return (x, y, z + zv(v) + nhac * (1 - e) ** 2.2 + n)
    Q = random.Random(int(W * 100)); n9 = max(8, round(B * 1.18 / hang))
    for chinh in (True, False):
        for s in (1, -1):
            V, F, U, FU = [], [], [], []; vm = 1 if chinh else ho; n = round(n9 * vm)
            for j in range(n):
                v0, v1 = vm * j / n, vm * (j + 1) / n; dl = (L - t * min(v0, ho)) if chinh else B * (1 - v0); d1 = (L - t * min(v1, ho)) if chinh else B * (1 - v1); k = max(2, round(2 * dl / .13)); o = .5 * (j % 2)
                for i in range(-1, k + 1):
                    a, b_ = max(-dl, -dl + 2 * dl * (i + o) / k), min(dl, -dl + 2 * dl * (i + o + .94) / k)
                    if b_ - a < .01: continue
                    c9 = lambda u, d_: max(-d_, min(d_, u)); e = Q.uniform(-.004, .007); mid = (a + b_) / 2; g = v1 - v0; I = len(V)
                    def K9(u, v, nn, dd): q = (B if chinh else L) * 1 - (B if chinh else t) * v; u = c9(u, dd); return P(s * u, -s * q, v, nn) if chinh else P(s * q, s * u, v, nn)
                    V += [K9(a, v0 + g * .12, .030 + e, dl), K9(mid, v0 - g * .10, .034 + e, dl), K9(b_, v0 + g * .12, .030 + e, dl), K9(b_, v1 + g * .10, .006, d1), K9(a, v1 + g * .10, .006, d1), K9(a, v0 + g * .12, .010 + e, dl), K9(mid, v0 - g * .10, .012 + e, dl), K9(b_, v0 + g * .12, .010 + e, dl)]; F += [(I, I + 1, I + 2, I + 3, I + 4), (I + 5, I + 6, I + 1, I), (I + 6, I + 7, I + 2, I + 1)]
            khoi(V, F, m)
            N, J = 24, 8
            for i in range(N + 1):
                u = -1 + 2 * i / N
                for j in range(J + 1): v = vm * j / J; dl = (L - t * min(v, ho)) if chinh else B * (1 - v); q = (B - B * v) if chinh else (L - t * v); U.append(P(s * u * dl, -s * q, v, -day) if chinh else P(s * q, s * u * dl, v, -day))
            khoi(U, [(i * (J + 1) + j, i * (J + 1) + j + 1, (i + 1) * (J + 1) + j + 1, (i + 1) * (J + 1) + j) for i in range(N) for j in range(J)], tran); khoi([p for i in range(N + 1) for p in (U[i * (J + 1)], (*U[i * (J + 1)][:2], U[i * (J + 1)][2] + day + .012))], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(N)], tran)
    rr = L - t * ho; a, b_ = P(-rr, 0, 1), P(rr, 0, 1)
    for sx in (-1, 1):
        for sy in (-1, 1):
            Z = [Vector(P(sx * (L - t * v), sy * B * (1 - v), v, .06)) for v in [ho * i / 10 for i in range(11)]]; ong(Z, r, r, nep, 8); [thanh(p + Vector((0, 0, r * .9)), q + Vector((0, 0, r * .9)), r * 1.1, r * .9, nep) for p, q in zip(Z, Z[1:])]
            ong([P(sx * rr, sy * B * (1 - v), v, .06) for v in [ho + (1 - ho) * i / 6 for i in range(7)]], r * 1.1, r * 1.1, nep, 8)
            d = Vector(Z[0]) - Vector(Z[2]); g = math.degrees(math.atan2(d.y, d.x))
            with khung(Z[0].x, Z[0].y, g):         # đầu đao vân mây nhiều tua, vữa xám
                z9 = Z[0].z; ong([(-.10, 0, z9), (.10, 0, z9 + .03), (.26, 0, z9 + .16), (.32, 0, z9 + .36), (.24, 0, z9 + .52)], r * 1.0, r * .25, nep, 7); _xoan(.10, z9 + .20, .10, 1, PI, nep, 0, .30, 5.6); [ong([(.02 - .16 * i, 0, z9 + .04 - .02 * i), (.06 - .16 * i, 0, z9 + .18), (-.02 - .16 * i, 0, z9 + .30 - .03 * i)], r * .55, r * .10, nep, 6) for i in range(4)]; ong([(.26, 0, z9 + .20), (.40, 0, z9 + .22), (.46, 0, z9 + .32)], r * .5, r * .1, nep, 6)
        if ho < 1:                                 # đầu hồi: viền vữa trắng bản rộng, trong là gỗ chạm
            x = sx * (rr - .02); yb = B * (1 - ho); T = [P(x, y, 1 - abs(y) / B, 0) for y in (-yb, 0, yb)]; zb = P(x, yb, ho)[2]; tt = P(x, 0, 1)[2]
            f_ = lambda k, e: [P(x + sx * e, -yb * k, ho)[:2] + (zb + (tt - zb) * (1 - k) * .35,), P(x + sx * e, yb * k, ho)[:2] + (zb + (tt - zb) * (1 - k) * .35,), P(x + sx * e, 0, 1)[:2] + (tt - (tt - zb) * (1 - k) * .65,)]
            O, I_ = f_(1.0, .02), f_(.68, .02); khoi(O + I_, [q[::sx if doc else sx] for q in ((0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5))], nep); khoi(f_(.70, -.03), [(0, 1, 2)[::sx]], tran); c_ = Vector(f_(.4, .02)[2]); bau(c_.x, c_.y, zb + (tt - zb) * .42, .10, .10, .10, tran, 8, 5)
    ong([a, b_], r * 1.3, r * 1.3, nep, 8); d = (Vector(b_) - Vector(a)).normalized(); n_ = Vector((-d.y, d.x, 0)); khoi([tuple(Vector(p) + n_ * s * r * .9 + Vector((0, 0, zz))) for p in (a, b_) for s in (-1, 1) for zz in (-.03, r * 3.4)], [(0, 1, 5, 4), (2, 6, 7, 3), (1, 3, 7, 5), (0, 2, 3, 1), (4, 5, 7, 6)], nep); return P, Vector(a), Vector(b_)
def luong_long_nguyet(a, b_, z, r, m, cao=.5):
    """Lưỡng long chầu nguyệt chiếm gần hết nóc: hai rồng uốn, mặt nguyệt lửa ở giữa, đuôi vây xoắn hai đầu."""
    a, b_ = Vector(a), Vector(b_); c = (a + b_) / 2; L = (b_ - a).length / 2; g = math.degrees(math.atan2((b_ - a).y, (b_ - a).x))
    with khung(c.x, c.y, g):
        n = 18; [khoi([(cao * .30 * C_(t), y, z + cao * .52 + cao * .30 * S_(t)) for y in (-r, r) for t in [2 * PI * i / n for i in range(n)]], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)], m)]; hop(-cao * .22, cao * .22, -r, r, z, z + cao * .25, m); [_lua(cao * .30 * C_(t), z + cao * .52 + cao * .28 * S_(t), cao * .36, m, 0, .9 * C_(t)) for t in [PI * i / 6 for i in range(7)]]
        for s in (-1, 1):
            u = lambda k: s * (L * .97 - (L * .97 - cao * .72) * k); rong([(u(0), 0, z + cao * .75), (u(.10), 0, z + cao * .42), (u(.26), 0, z + cao * .16), (u(.44), 0, z + cao * .46), (u(.62), 0, z + cao * .18), (u(.80), 0, z + cao * .40), (u(.92), 0, z + cao * .78), (u(1.0), 0, z + cao * .80)], r, m, 1.05); [_xoan(u(k), z + cao * h, cao * .15, s, PI * .5, m, 0, .26) for k, h in ((.10, .85), (.36, .14), (.70, .12), (.52, .66))]; [_lua(u(k), z + cao * .4, cao * .42, m, 0, -s * .5) for k in (.18, .34, .50, .74)]
def bup_sen(x, y, z, r, m):
    """Búp sen đá trên đỉnh trụ: đài cánh, thân búp thắt chóp."""
    tien(x, y, [(r * .75, z), (r * .95, z + r * .12), (r * .55, z + r * .30), (r * .60, z + r * .42)], m, 24); [bau(x + r * .55 * C_(t), y + r * .55 * S_(t), z + r * .62, r * .34, r * .34, r * .30, m, 12, 7) for t in [2 * PI * i / 9 for i in range(9)]]; tien(x, y, [(r * .55, z + r * .45), (r * .92, z + r * .85), (r * 1.0, z + r * 1.25), (r * .86, z + r * 1.62), (r * .52, z + r * 1.92), (r * .14, z + r * 2.12), (r * .02, z + r * 2.24)], m, 28)
def _mc_vl():
    vua_o('mc_voi', (.50, .47, .40), (.68, .645, .56), (.060, .055, .043), (3.0 + 1.15, 2.6 + 1.15), 2.4, .95, .55, 1.4); vua_o('mc_lc', (.36, .34, .28), (.54, .51, .44), (.08, .075, .055), (.90 + 1.15,), .7, .7, .55, 2); vua_o('mc_nep', (.24, .235, .22), (.42, .41, .385), (.075, .072, .062), (), 1, .7, .7, 5)
    vua_o('mc_go', (.020, .014, .011), (.046, .031, .022), (.018, .014, .011), (), 1, .6, .5, 5, 'son'); vua_o('mc_ngoi', (.19, .070, .042), (.36, .145, .085), (.055, .036, .028), (), 1, .8, .8, 7); hang_ngoi('mc_ngoi', .50, .95); M['mc_ngoi']['be_mat'] = 'khong'
    vua_o('mc_bup', (.34, .27, .14), (.52, .43, .25), (.12, .10, .06), (), 1, .7, .6, 6, 'da'); vua_o('mc_gach', 0, 0, (.10, .06, .045), (), 1, .6, .6, 2, 'gach_xay', nen=gach_lat('mc_gach', (.30, .115, .065), (.42, .175, .10), (.30, .25, .20), .24, .075, .92, .5)); vua_o('mc_da', (.30, .30, .285), (.45, .445, .42), (.08, .085, .065), (0.2,), .9, .8, .6, 2, 'da')
    M['mc_gom'] = nhieu('mc_gom', (.012, .075, .045), (.030, .145, .085), 14, .22); M['mc_do'] = nhieu('mc_do', (.30, .020, .012), (.40, .035, .02), 3, .4); M['mc_vang'] = vl('mc_vang', (.62, .38, .08), .35, .7); M['mc_su'] = vl('mc_su', (.82, .82, .80), .15); [M[k].__setitem__('be_mat', 'khong') for k in ('mc_gom', 'mc_do', 'mc_vang', 'mc_su')]
    M['mc_lat'] = gach_lat('mc_lat', (.255, .205, .180), (.345, .285, .250), (.14, .12, .105), .60, .30, .88, .5); M['mc_lat']['be_mat'] = 'da'; nuoc_('mc_nuoc', (.022, .034, .016), (.034, .050, .022), .35, .010)
    cu_hoa('mc_voi', reu=.50, vet=1.0, bong=.12, nut=.35, phai=.6, san=.1); cu_hoa('mc_lc', reu=.50, vet=.8, bong=.10, nut=.3, phai=.6, san=1.15); cu_hoa('mc_ngoi', reu=.30, vet=.3, phai=.5, nut=0, ngua=.9); cu_hoa('mc_go', reu=0, vet=.2, troc=.25, nut=0, phai=.5, san=-9, lot=(.075, .060, .046))
def _lan_can_gom(p, q, h=.92, dau=(1, 1)):
    """Lan can hồ: mỗi khoang bốn ô gạch men lục đan hoa trong khung vôi, mũ dày, trụ vuông."""
    def o():
        w = .205; m = 'mc_gom'; [hop(*a, -.045, .045, *c, m) for a, c in (((-w, w), (0, .03)), ((-w, w), (2 * w - .03, 2 * w)), ((-w, -w + .03), (0, 2 * w)), ((w - .03, w), (0, 2 * w)))]; [thanh((-w, 0, w), (0, 0, w * (2 if e > 0 else 0)), .03, .07, m) for e in (-1, 1)]; [thanh((w, 0, w), (0, 0, w * (2 if e > 0 else 0)), .03, .07, m) for e in (-1, 1)]; [thanh((s * w, 0, 0), (-s * w, 0, 2 * w), .022, .06, m) for s in (-1, 1)]; tien_ = [(0 + .07 * C_(t), w + .07 * S_(t)) for t in [2 * PI * i / 10 for i in range(11)]]; [thanh((a[0], 0, a[1]), (b_[0], 0, b_[1]), .028, .08, m) for a, b_ in zip(tien_, tien_[1:])]
    O = _mau_('mc_o', o); L = math.dist(p, q); n = max(1, round(L / 2.55)); e = L / n; V = 'mc_lc'; g = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))
    with khung(p[0], p[1], g):
        hop(0, L, -.17, .17, -1.4, .20, V); hop(0, L, -.13, .13, .19, .32, V); hop(0, L, -.13, .13, h - .24, h - .13, V); hop(0, L, -.20, .20, h - .13, h - .02, V); hop(0, L, -.16, .16, h - .025, h + .03, V)
        for i in range(n):
            a = e * i; xs = [a + .19 + .205 + .04 + (e - .38 - .49) * j / 3 for j in range(4)]; z0 = .32; [hop(u0, u1, -.13, .13, z0 - .01, h - .23, V) for u0, u1 in zip([a] + [x + .205 for x in xs], [x - .205 for x in xs] + [a + e])]
            for x in xs: r = K_.KH[-1] @ Vector((x, 0, z0)); [dat(me, x, 0, z0 + .01) for me in O]
        for i in range(n + 1):
            if i in (0, n): continue
            hop(e * i - .15, e * i + .15, -.21, .21, 0, h + .05, V)
def mot_cot():
    """Chùa Một Cột (Liên Hoa Đài), Hà Nội: gác gỗ vuông 3 m (công bố) trên cột đá đường kính 1,2 m, hiên cột mở, cột treo và khung xà dưới sàn, thang gạch có chiếu nghỉ."""
    _mc_vl(); W, V = 'mc_go', 'mc_voi'; cy = 2.6; zs = 3.15; m0 = -1.05; q = 1.95; za = zs + 2.12
    for z0, z1, r in ((m0 - .6, .85, .62), (.85, zs - .30, .60)): tien(0, cy, [(r, z0), (r, z1)], 'mc_da', 32)
    tien(0, cy, [(.61, .82), (.635, .85), (.61, .88)], 'mc_da', 32)
    # khung xà sàn, khung xà dưới khóa chân cột treo, thanh chống gỗ hộp to bản
    zd = zs - 1.02; X = (-q, -.72, .72, q)
    for u in (-1, 1):
        for k, z in ((.0, zs - .20), (0, zd)): hop(-q - .28, q + .28, cy + u * q - .08, cy + u * q + .08, z, z + .17, W); hop(u * q - .08, u * q + .08, cy - q - .28, cy + q + .28, z + .02, z + .19, W)
        for k, z in ((.72, zs - .38), (.72, zd - .16)): hop(-q - .1, q + .1, cy + u * k - .09, cy + u * k + .09, z, z + .19, W); hop(u * k - .09, u * k + .09, cy - q - .1, cy + q + .1, z + .02, z + .20, W)
    for sx in (-1, 1):
        for sy in (-1, 1): thanh((sx * .40, cy + sy * .40, .95), (sx * (q - .05), cy + sy * (q - .05), zd + .05), .17, .24, W); thanh((sx * .42, cy + sy * .42, 1.45), (sx * 1.25, cy + sy * 1.25, zs - .30), .13, .18, W)
        thanh((sx * .52, cy, 1.0), (sx * q, cy, zd + .02), .16, .22, W); thanh((0, cy + sx * .52, 1.0), (0, cy + sx * q, zd + .02), .16, .22, W)
    hop(-q - .22, q + .22, cy - q - .22, cy + q + .22, zs - .03, zs + .05, W); [hop(-q - .24, q + .24, cy - q - .22 + .27 * i, cy - q - .22 + .27 * i + .25, zs + .045, zs + .06, W) for i in range(16)]
    P, A, B = mai_vay(-2.78, 2.78, cy - 2.72, cy + 2.72, za, 1.95, 'mc_ngoi', ho=.52, nhac=.58, R=2.3); luong_long_nguyet(A, B, A.z + .22, .055, 'mc_nep', .46)
    for x in X:                                    # cột hiên và cột góc chạy xuyên sàn
        for y in X:
            if max(abs(x), abs(y)) < q: continue
            tien(x, cy + y, [(.085, zd - .10), (.095, zs), (.088, za + .28)], W, 12); tien(x, cy + y, [(.13, zs + .05), (.14, zs + .10), (.10, zs + .16)], W, 12); tien(x, cy + y, [(.02, zd - .24), (.09, zd - .18), (.07, zd - .10)], W, 10)
    for u in (-1, 1): hop(-q - .1, q + .1, cy + u * q - .05, cy + u * q + .05, za - .12, za + .10, W); hop(u * q - .05, u * q + .05, cy - q - .1, cy + q + .1, za - .10, za + .12, W); hop(-q, q, cy + u * q - .025, cy + u * q + .025, za - .34, za - .26, W); hop(u * q - .025, u * q + .025, cy - q, cy + q, za - .34, za - .26, W)
    a = 1.22                                       # lớp cột trong, vách lửng ba mặt, mặt trước mở thấy bàn thờ
    for sx in (-1, 1):
        for sy in (-1, 1): tien(sx * a, cy + sy * a, [(.11, zs + .05), (.10, za + .75)], W, 12); thanh((sx * a, cy + sy * a, za + .30), (sx * 2.45, cy + sy * 2.4, za + .06), .08, .13, W)
    def vach(i, L):
        hop(-L, L, -.05, .05, za - .10, za + .10, W); hop(-L, L, -.04, .04, za + .55, za + .72, W)
        if i: hop(-L, L, -.02, .03, zs + .05, za - .08, W); [hop(x - .03, x + .03, -.045, 0, zs + .05, za - .08, W) for x in [-L + 2 * L * j / 6 for j in range(7)]]; [hop(-L, L, -.04, 0, z, z + .05, W) for z in (zs + .75, zs + 1.5)]
        else:
            chu_han('臺花蓮', 0, -.09, za, .27, 'mc_vang', .008); hop(-.66, .66, -.09, -.045, za - .20, za + .20, 'mc_do'); [hop(*r_, -.105, -.085, *c_, 'mc_vang') for r_, c_ in (((-.66, .66), (za - .20, za - .16)), ((-.66, .66), (za + .16, za + .20)), ((-.66, -.62), (za - .20, za + .20)), ((.62, .66), (za - .20, za + .20)))]; [(hop(s * a - .10, s * a + .10, -.15, -.11, zs + .45, za - .25, 'mc_do'), [hop(s * a - .10 + e, s * a - .085 + e, -.158, -.145, zs + .45, za - .25, 'mc_vang') for e in (0, .185)]) for s in (-1, 1)]
            for s in (-1, 1): [hop(s * (a - .30) - .28, s * (a - .30) + .28, -.02, .02, z, z + .05, W) for z in (za - .38, za - .12)]; [hop(x - .012, x + .012, -.015, .015, za - .36, za - .12, W) for x in [s * (a - .30) - .26 + .075 * j for j in range(8)]]
    bon(0, cy, a, a, vach)
    def lan(i, L):                                 # lan can con tiện thấp quanh hiên, chừa lối lên phía thang
        for p, r_ in (((-L, -.72), (.72, L)) if i == 0 else ((-L, -.72), (-.72, .72), (.72, L))):
            [hop(p, r_, -.03, .03, z, z + .05, W) for z in (zs + .16, zs + .58)]; n = max(2, round((r_ - p) / .125))
            for j in range(1, n): tien(p + (r_ - p) * j / n, 0, [(.016, zs + .2), (.028, zs + .30), (.014, zs + .38), (.026, zs + .48), (.016, zs + .58)], W, 6)
    bon(0, cy, q, q, lan)
    hop(-.75, .75, cy + .05, cy + .75, zs + .05, zs + .82, 'mc_do'); hop(-.80, .80, cy + .0, cy + .80, zs + .82, zs + .88, 'mc_vang'); hop(-.55, .55, cy + .72, cy + 1.1, zs + .05, zs + 1.25, 'mc_do'); tien(0, cy + .85, [(.26, zs + 1.25), (.34, zs + 1.32), (.26, zs + 1.38)], 'mc_vang', 16); bau(0, cy + .85, zs + 1.55, .20, .16, .22, 'mc_vang', 14, 8); bau(0, cy + .82, zs + 1.85, .10, .10, .12, 'mc_vang', 12, 8); M['mc_lua'] = K_.phat('mc_lua', (1, .52, .18), 14)
    for s in (-1, 1): tien(s * .58, cy + .12, [(.05, zs + .88), (.03, zs + .95), (.045, zs + 1.12), (.02, zs + 1.15)], 'mc_vang', 10); bau(s * .58, cy + .12, zs + 1.20, .022, .022, .045, 'mc_lua', 8, 5); tien(s * .95, cy - q + .28, [(.10, zs + .06), (.15, zs + .18), (.16, zs + .30), (.11, zs + .36)], 'mc_su', 14); [khom_hoa(s * .95 + .05 * j, cy - q + .28, 'hong' if s > 0 else 'vang', .34, zs + .36) for j in (0, 1)]; den_long(s * 1.5, cy - q + .15, za - .52, 'mc_do', .13, W)
    # thang gạch, chiếu nghỉ, tường chắn vôi
    n = 12; r = .30; zl = zs - .32; y1 = cy - q - .30; y0 = y1 - 1.05; h = zl / n
    for i in range(n): hop(-.86, .86, y0 - r * (n - i), y0 - r * (n - i - 1) + .03, m0 - .4, h * (i + 1), 'mc_gach')
    hop(-1.0, 1.0, y0, y1, m0 - .4, zl, V); hop(-.88, .88, y0, y1 - .02, zl, zl + .02, 'mc_gach'); hop(-.55, .55, y1 - .05, y1 + .30, zl - .1, zl + .16, W); yf = y0 - r * n - .10
    for s in (-1, 1):
        x = s * 1.02; b9 = lambda u, w0, w1, zz, m: khoi([(x + e * u, y, z) for e in (-1, 1) for y, z in ((w0, zz), (w1, zz), (w1, zl + .74), (w0, .74))], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 4, 7, 3), (3, 7, 6, 2), (1, 2, 6, 5)], m); b9(.15, yf, y0, m0 - .5, V)
        for u, dz, t_ in ((.24, .80, .11), (.19, .70, .10), (.19, .28, .07)): thanh((x, yf, dz), (x, y0, zl + dz), 2 * u, t_, V)
        for i in range(9): k = (i + .5) / 9; y = yf + (y0 - yf) * k; z = .52 + zl * k; [ong([(x + e * .165, y + c * .105 * (1 - .75 * t) * C_(6 * t + 1), z + .105 * (1 - .75 * t) * S_(6 * t + 1) + c * .03) for t in [j / 9 for j in range(10)]], .024, .012, V, 5) for e in (-1, 1) for c in (1,)]
        hop(x - .15, x + .15, y0, y1, zl - .05, zl + .66, V); hop(x - .23, x + .23, y0, y1 + .04, zl + .64, zl + .76, V); [hop(x + e * .15 - .02, x + e * .15 + .02, y0 + .22, y1 - .14, zl + c, zl + c + .05, V) for e in (-1, 1) for c in (.14, .50)]; [_ngang(x + e * .165, (y0 + y1) / 2 + .04 + .22 * j, zl + .34, V) for e in (-1, 1) for j in (-1, 0, 1)]
        for i in range(4): hop(x - .15, x + .15, y1 - .02 + .12 * i, y1 + .10 + .12 * i, m0 - .5, zl - .55 * (i + 1), V)          # chân sau giật bậc về phía cột
        for y, z in ((yf, .98), (y0, zl + 1.0)): hop(x - .20, x + .20, y - .20, y + .20, m0 - .5 if y < y0 else zl - .4, z, V); hop(x - .27, x + .27, y - .27, y + .27, z, z + .09, V); hop(x - .22, x + .22, y - .22, y + .22, z + .09, z + .14, V); bup_sen(x, y, z + .14, .19, 'mc_bup')
def _ngang(x, y, z, m): ong([(x, y + .08 * C_(t), z + .08 * S_(t)) for t in [2 * PI * i / 10 for i in range(11)]], .016, .016, m, 5)
def s_mot_cot():
    """Hồ vuông kè vôi, lan can gạch men lục, cổng nhỏ hai trụ nghê, lối lát hẹp, cỏ và vòm cây khép kín bốn phía."""
    V = 'mc_lc'; H = (-8.0, 8.0, -5.6, 11.2); Z = -1.05; noi_nguoi(); lt(cn(H[0], H[1], H[2], H[3]), -1.9, Z, 'mc_nuoc'); R = random.Random(6)
    for P in (cn(-46, 46, -40, H[2]), cn(-46, 46, H[3], 46), cn(-46, H[0], H[2], H[3]), cn(H[1], 46, H[2], H[3])): lt(P, -1.9, .02, 'mc_lat')
    hop(-1.25, 1.25, H[2] - .2, -4.6, -1.9, .03, 'mc_lat')
    for P in (cn(-46, -11.2, -40, 46), cn(11.2, 46, -9.0, 46), cn(-11.2, 11.2, 14.2, 46), cn(15, 46, -40, -13)): lt(P, -.2, .10, 'co')
    _lan_can_gom((H[0], H[2]), (-1.35, H[2])); _lan_can_gom((1.35, H[2]), (H[1], H[2])); _lan_can_gom((H[1], H[2]), (H[1], H[3])); _lan_can_gom((H[1], H[3]), (H[0], H[3])); _lan_can_gom((H[0], H[3]), (H[0], H[2]))
    for x in H[:2]:
        for y in H[2:]: hop(x - .30, x + .30, y - .30, y + .30, -1.4, 1.18, V); hop(x - .38, x + .38, y - .38, y + .38, 0, .16, V); hop(x - .39, x + .39, y - .39, y + .39, 1.16, 1.27, V); hop(x - .32, x + .32, y - .32, y + .32, 1.27, 1.34, V); bup_sen(x, y, 1.34, .27, 'mc_bup')
    for s in (-1, 1):                              # cổng nhỏ: trụ vôi, nghê ngồi, cánh hoa sắt trắng mở hé
        x, y = s * 1.35, H[2]; hop(x - .24, x + .24, y - .24, y + .24, -.5, 1.72, V); hop(x - .31, x + .31, y - .31, y + .31, 0, .22, V); [hop(x - e, x + e, y - e, y + e, z, z + d, V) for e, z, d in ((.29, 1.70, .08), (.34, 1.78, .09), (.26, 1.87, .07))]; [hop(x - .15, x + .15, y - .255, y + .255, .42, 1.5, V) for _ in (0,)]
        z = 1.94; m = 'mc_nep'; bau(x, y + .04, z + .16, .15, .20, .18, m, 10, 6); ong([(x, y - .06, z + .16), (x, y - .10, z + .32), (x, y - .12, z + .44)], .13, .11, m, 8); bau(x, y - .17, z + .48, .13, .15, .13, m, 10, 6); bau(x, y - .30, z + .44, .08, .07, .06, m, 8, 5); [ong([(x + e * .08, y - .10, z + .22), (x + e * .09, y - .20, z + .08), (x + e * .09, y - .24, z)], .05, .04, m, 6) for e in (-1, 1)]; [bau(x + .10 * C_(t), y - .08, z + .48 + .11 * S_(t), .05, .07, .05, m, 6, 4) for t in [PI * i / 5 for i in range(6)]]; ong([(x, y + .22, z + .12), (x, y + .30, z + .30), (x, y + .24, z + .48)], .05, .03, m, 6)
        with khung(x - s * .24, y, -s * 62 if s < 0 else 180 + 62): [hop(*a, -.014, .014, *c, 'trang') for a, c in (((0, 1.05), (.12, .15)), ((0, 1.05), (1.12, 1.15)), ((0, .03), (.12, 1.4)), ((1.02, 1.05), (.12, 1.15)))]; [hop(u - .008, u + .008, -.01, .01, .15, 1.12, 'trang') for u in [.13 * j for j in range(1, 8)]]; [_xoan(.26 + .26 * j, .64, .10, 1 if j % 2 else -1, 0, 'trang', 0, .10) for j in range(3)]
    [hop(-1.1 - .0, 1.1, H[2] - .3 - .32 * (2 - i), H[2] - .05, -.02 + .0, .02 + .055 * (i + 1), 'mc_gach') for i in range(2)]
    for x, y in ((5.4, 8.4), (6.3, 7.4), (4.4, 9.4), (-5.6, 8.6), (-6.4, 7.0), (6.4, -.6), (5.6, .6), (6.7, 1.6)): cay('sen', x, y, .85, Z)
    for x, y in ((4.2, -2.6), (5.4, -3.6), (3.4, 6.8), (-4.6, 1.8), (-5.4, -2.4), (6.2, 4.2)): cay('sung', x, y, 1.0, Z)
    la_rung(cn(-12, 14, -16, H[2] - .4), 420); la_rung(cn(H[1] + .4, 14, -9, 13), 240); la_rung(cn(-7, 7, -5, 10.5), 70, Z - .008)
    B = [('si', 11.5, 13.5, 1.5), ('xa_cu', 17, 9, 1.35), ('nhan', 14.2, 4.5, 1.35), ('bang', 6.5, 16.5, 1.5), ('xa_cu', 1, 19, 1.35), ('si', -5, 16.5, 1.6), ('nhan', -12.5, 13.5, 1.5), ('xa_cu', -16, 6, 1.35), ('si', -12.5, 1, 1.4), ('nhan', -13, -6, 1.35), ('xa_cu', -18, -1, 1.4), ('bang', -19, 14, 1.5), ('xa_cu', 9, 24, 1.5), ('xa_cu', -9, 24, 1.5), ('si', 21, 17, 1.6), ('xa_cu', 23, 4, 1.4), ('si', -22, -9, 1.5), ('xa_cu', -17, 21, 1.5), ('si', 6, 26, 1.7), ('si', 14, 24, 1.8), ('nhan', 10, 19, 1.5), ('si', 30, 26, 1.8), ('nhan', 24, 10, 1.7)]
    for t, x, y, s in B: cay(t, x, y, s)
    for i in range(46): t = R.uniform(-.35, PI + .35); r = R.uniform(12.5, 20); x, y = r * C_(t), 3 + r * S_(t); bui_xen(x, max(y, -8), R.uniform(.8, 1.7))
    co_dai(cn(11.4, 14, -8, 13), 160, .20, .10, hat=4); co_dai(cn(-10, 10, 14.3, 17), 200, .22, .10, hat=7)
    cay('nhan', 15.5, -15.2, 1.5)
MCB = 1.15                                        # nâng cả sân và chùa để mặt hồ (thấp hơn sân 1,05 m) nằm trên nền bản đồ
def _nang(f, z):
    def g():
        with khung(0, 0, 0, z): f()
    g.__doc__ = f.__doc__; return g
CT_MOI['mot_cot'] = _nang(mot_cot, MCB); SAN_MOI['mot_cot'] = _nang(s_mot_cot, MCB); MAY_MOI['mot_cot'] = ((11.4, -11.4, 3.1 + MCB), (.5, .4, 2.35 + MCB), 31, (4, 3), -35, ()); BAO_MOI['mot_cot'] = (30, 32); TROI_MOI['mot_cot'] = ('trua', -30)

# ---------------- 5. Khuê Văn Các
def chu_han(t, x, y, z, co, m, day=.012, goc=0):
    """Chữ Hán nổi bằng phông Noto CJK đi kèm Blender (chữ in, không phải thư pháp gốc); máy không có phông thì để trống."""
    import glob
    F = glob.glob(os.path.join(bpy.utils.system_resource('DATAFILES', path='fonts') or '', 'Noto Sans CJK*')); return chu(t, x, y, z, co, m, day, goc, phong=F[0]) if F else print('Thiếu phông chữ Hán, để trống biển', t)
def _kv_vl():
    vua_o('kv_tru', (.42, .41, .375), (.63, .615, .565), (.10, .095, .08), (4.0,), 1.5, .75, .6, 1.7); vua_o('kv_son', (.235, .022, .017), (.34, .040, .028), (.09, .014, .012), (), 1, .5, .6, 2.2, 'son'); vua_o('kv_go', (.15, .018, .014), (.22, .030, .022), (.05, .012, .01), (), 1, .5, .6, 3, 'son')
    vua_o('kv_ngoi', (.24, .062, .026), (.40, .120, .050), (.055, .050, .038), (), 1, .8, .9, 5); hang_ngoi('kv_ngoi', .11, .6); M['kv_ngoi']['be_mat'] = 'khong'; vua_o('kv_nep', (.065, .062, .054), (.14, .132, .115), (.022, .022, .018), (), 1, .7, .8, 6); M['vua_nep'] = M['kv_nep']
    M['kv_vang'] = vl('kv_vang', (.62, .37, .08), .38, .75); M['kv_vang']['be_mat'] = 'khong'; vua_o('kv_da', (.24, .235, .22), (.38, .37, .345), (.08, .085, .06), (), 1, .7, .7, 2, 'da')
    g = gach_lat('kv_gach', (.32, .115, .060), (.17, .065, .042), (.29, .26, .21), .24, .062, .95, .5); vua_o('kv_gach', 0, 0, (.045, .040, .032), (2.35,), 1.0, .85, .8, 1.3, 'gach_xay', nen=g); M['kv_bt'] = gach_lat('kv_bt', (.26, .072, .036), (.38, .125, .066), (.12, .075, .05), .30, .30, .88, .5); M['kv_bt']['be_mat'] = 'gach_xay'; vua_o('kv_mu', (.13, .10, .08), (.24, .18, .14), (.04, .042, .03), (), 1, .7, .8, 4, 'da')
    cu_hoa('kv_tru', reu=.45, vet=.7, bong=.08, nut=.35, phai=.5, san=.5); cu_hoa('kv_son', reu=0, vet=.15, troc=.30, nut=0, phai=.45, san=-9, lot=(.24, .12, .085)); cu_hoa('kv_gach', reu=.60, vet=.6, phai=.5, nut=0, san=0); cu_hoa('kv_ngoi', reu=.06, vet=.4, phai=.12, nut=0, ngua=.9); cu_hoa('kv_bt', reu=.05, vet=.12, phai=.15, nut=0, ngua=.12)
def _dao(x, y, z, goc, r, m):
    """Đầu đao ngắn, đậm: đầu rồng ngẩng với nhiều tua vân xoắn."""
    with khung(x, y, goc): ong([(-.12, 0, z), (.05, 0, z + .02), (.17, 0, z + .13), (.18, 0, z + .28)], r, r * .8, m, 8); bau(.21, 0, z + .32, r * 1.35, r * 1.0, r * .95, m, 9, 6); bau(.21 + r * 1.3, 0, z + .30, r * .7, r * .6, r * .45, m, 8, 5); [ong([(.16 - .10 * i, 0, z + .12 + .06 * (i == 0)), (.08 - .10 * i, 0, z + .30), (.13 - .10 * i, 0, z + .46 - .07 * i)], r * .6, r * .10, m, 6) for i in range(4)]; _xoan(.02, z + .17, r * 1.5, -1, 0, m, 0, .3)
def khue_van_cac():
    """Khuê Văn Các: gác son vuông trên bốn trụ gạch, cửa tròn rỗng tỏa nan ra khung vuông, hai tầng tám mái ngói. W = 6,2 m phủ bì hai trụ; tỷ lệ đo trên ảnh trực diện."""
    _kv_vl(); V, S, G, K9 = 'kv_tru', 'kv_son', 'kv_go', 'kv_vang'; cy = 3.15; a = 2.56; zb = .56; zt = 4.08; zs = 4.50; ze = 7.55
    for i in range(3): e = .36 * (2 - i); hop(-3.6 - e, 3.6 + e, cy - 3.6 - e, cy + 3.6 + e, -.1 if not i else .187 * i, .187 * (i + 1), 'kv_da')
    lt(cn(-2.0, 2.0, cy - 3.55, cy + 3.55), .55, zb + .006, 'kv_bt')
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * a, cy + sy * a; w = .54; hop(x - w - .07, x + w + .07, y - w - .07, y + w + .07, zb, zb + .26, V); hop(x - w, x + w, y - w, y + w, zb + .25, zt, V); [hop(x - w - e, x + w + e, y - w - e, y + w + e, z, z + d, V) for e, z, d in ((.04, zt - .20, .07), (.08, zt - .10, .10))]
            for g in range(4):                    # một ô dài bo góc, vân mây rồng nổi thấp liền mạch
                with khung(x, y, 90 * g):
                    P = [(.36, 1.12), (.42, 1.20), (.42, 3.62), (.36, 3.70), (-.36, 3.70), (-.42, 3.62), (-.42, 1.20), (-.36, 1.12)]; [thanh((p[0], -w - .008, p[1]), (q[0], -w - .008, q[1]), .035, .045, V) for p, q in zip(P, P[1:] + P[:1])]
                    ong([(.20 * S_(t * 1.05 + g) * (1 - .25 * abs(t - 4) / 4), -w - .010, 1.32 + .27 * t) for t in [j / 5 for j in range(42)]], .050, .035, V, 6); [_xoan((.24 if j % 2 else -.24) * (1 - .1 * (j % 3)), 1.34 + .215 * j, .085, 1 if j % 2 else -1, j * 1.3, V, -w - .004, .22, 5.4) for j in range(11)]
    b_ = 3.02; hop(-b_, b_, cy - b_, cy + b_, zs - .08, zs, G); [hop(x - .10, x + .10, cy - b_ + .1, cy + b_ - .1, zt - .02, zs - .06, G) for x in (-1.7, -.85, 0, .85, 1.7)]
    def bo(i, L):                                  # dầm bo ván chạm lộng tô vàng; lan can gian giữa để hở
        hop(-L, L, -.05, .10, zt + .02, zs + .02, S); hop(-L - .03, L + .03, -.09, .12, zs - .04, zs + .05, S); hop(-L, L, -.07, 0, zt + .02, zt + .07, S); n = 11
        for j in range(n): x = -L + 2 * L * (j + .5) / n; _xoan(x, zt + .23, .085, 1 if j % 2 else -1, PI, K9, -.065, .14, 5.4); hop(x - 2 * L / n / 2 - .01, x - 2 * L / n / 2 + .01, -.065, 0, zt + .08, zs - .05, S); bau(x + .17, -.06, zt + .23, .04, .02, .05, K9, 6, 4)
        m = L * .36
        for p, q in ((-L, -m), (m, L)):
            [hop(p, q, -.03, .03, zs + z, zs + z + .05, S) for z in (.14, .40, .70)]; k = round((q - p) / .115); [tien(p + (q - p) * j / k, 0, [(.014, zs + .19), (.026, zs + .27), (.013, zs + .33), (.022, zs + .39), (.014, zs + .45), (.026, zs + .55), (.013, zs + .62), (.02, zs + .70)], S, 6) for j in range(1, k)]
            [(hop(x - .055, x + .055, -.055, .055, zs, zs + .86, S), bau(x, 0, zs + .90, .05, .05, .06, S, 8, 5)) for x in (p if p > 0 else p + .0, q)]
        hop(-m, m, -.025, .025, zs + .70, zs + .75, S)
    bon(0, cy, b_, b_, bo); c_ = 2.17; R9 = .82; zc = zs + 1.42; h = 1.09
    def gac(i, L):
        P = [(-h, zc - h), (h, zc - h), (h, zc + h), (-h, zc + h)]; mat_dung((-L, L, zs, ze + .25), [dict(x=0, z=0, w=0, h=0, P=P, kieu='ho', day=.12)], S, .12)
        with khung(0, .12, 180): mat_dung((-L, L, zs, ze + .25), [dict(x=0, z=0, w=0, h=0, P=P, kieu='ho', day=.005)], S, .005)
        [hop(*r_, -.04, .10, *z_, G) for r_, z_ in (((-h, h), (zc - h, zc - h + .09)), ((-h, h), (zc + h - .09, zc + h)), ((-h, -h + .09), (zc - h, zc + h)), ((h - .09, h), (zc - h, zc + h)))]
        for r0, r1, y0, y1 in ((R9, R9 + .10, .01, .10), (R9 + .02, R9 + .06, -.02, .02)): vanh_dung(0, zc, r0, r1, y0, y1, S, n=40)
        for j in range(14): t = 2 * PI * (j + .5) / 14; k = min((h - .06) / max(abs(C_(t)), 1e-6), (h - .06) / max(abs(S_(t)), 1e-6)); thanh(((R9 + .08) * C_(t), .055, zc + (R9 + .08) * S_(t)), (k * C_(t), .055, zc + k * S_(t)), .045, .055, S)
        for s in (-1, 1):                          # vách ván son có câu đối thếp vàng
            hop(s * L - .10, s * L + .10, -.10, .12, zs, ze + .2, G); x = s * (h + .47); hop(x - .20, x + .20, -.035, 0, zs + .42, zc + h - .05, G); [hop(x + e - .012, x + e + .012, -.042, -.03, zs + .46, zc + h - .09, K9) for e in (-.17, .17)]; [hop(x - .17, x + .17, -.042, -.03, z, z + .02, K9) for z in (zs + .45, zc + h - .11)]
        [hop(-L, L, -.055, .05, z, z + .11, G) for z in (zs, zc + h + .02, ze - .06)]
        hop(-.93, .93, -.13, -.06, zc + h + .02, ze - .02, G); [hop(*r_, -.15, -.12, *z_, K9) for r_, z_ in (((-.93, .93), (zc + h + .02, zc + h + .05)), ((-.93, .93), (ze - .05, ze - .02)), ((-.93, -.90), (zc + h + .02, ze - .02)), ((.90, .93), (zc + h + .02, ze - .02)))]
        i in (0, 2) and chu_han('閣文奎', 0, -.15, (zc + h + ze) / 2 - .01, .42, K9, .02)
    bon(0, cy, c_, c_, gac); hop(-c_, c_, cy - c_, cy + c_, zs, zs + .01, G); [hop(-.05 + x, .05 + x, cy - c_, cy + c_, ze + .1, ze + .25, G) for x in (-1.4, -.7, 0, .7, 1.4)]
    for y in (cy - c_ - .28,):                     # đèn lồng dài treo trước cửa tròn
        tien(0, y, [(.10, zc + .10), (.15, zc + .16), (.15, zc + .72), (.10, zc + .78)], 'kv_den', 14); [tien(0, y, [(.155, z), (.155, z + .03)], K9, 14) for z in (zc + .15, zc + .70)]; [thanh((.12 * C_(t), y + .12 * S_(t), zc + .10), (.12 * C_(t), y + .12 * S_(t), zc - .10), .018, .018, K9) for t in [2 * PI * j / 8 for j in range(8)]]; thanh((0, y, zc + .78), (0, y, ze - .05), .015, .015, G)
    M['kv_den'] = nhieu('kv_den', (.42, .028, .018), (.52, .045, .025), 6, .5); M['kv_den']['be_mat'] = 'khong'
    for sx in (-1, 1):                             # kẻ góc chạm rồng mây
        for sy in (-1, 1):
            g = math.degrees(math.atan2(sy, sx))
            with khung(sx * c_, cy + sy * c_, g): ong([(.0, 0, zs + 1.75), (.35, 0, zs + 2.15), (.75, 0, zs + 2.55), (1.30, 0, zs + 2.86), (1.78, 0, ze + .02)], .10, .09, S, 8); [_xoan(.22 + .36 * j, zs + 2.14 + .24 * j, .13, 1, PI * .5, S, 0, .26) for j in range(4)]; [_xoan(.38 + .36 * j, zs + 2.52 + .16 * j, .085, -1, 0, K9, 0, .22) for j in range(3)]
        for s in (-1, 1): [thanh((x_, cy + s * c_, ze - .35), (x_, cy + s * 3.25, ze - .02), .09, .15, S) for x_ in (sx * .95,)]; thanh((sx * c_, cy + s * .95, ze - .35), (sx * 3.25, cy + s * .95, ze - .02), .09, .15, S)
    # hai tầng mái, diềm gần thẳng, chỉ hếch ở góc
    from bieu_tuong_2 import mai_vong
    N = 'kv_ngoi'; q = 3.50; mai_vong(0, cy, q, 1.95, ze - .04, ze + .98, N, .26, .205); bon(0, cy, 1.95, 1.95, lambda i, L: (hop(-L, L, 0, .1, ze + .7, ze + 1.25, S), hop(-L, L, -.03, .02, ze + .98, ze + 1.03, G)))
    A, B = mai_vn(-2.80, 2.80, cy - 2.65, cy + 2.65, ze + 1.08, 1.62, N, ho=.60, nhac=.22, R=1.1, buoc=.205, nep='kv_nep', tran=G, cong_=.30, mui=False)
    for sx in (-1, 1):
        for sy in (-1, 1): g = math.degrees(math.atan2(sy, sx)); _dao(sx * q, cy + sy * q, ze + .28, g, .085, 'kv_nep'); _dao(sx * 2.80, cy + sy * 2.65, ze + 1.36, g, .08, 'kv_nep')
    z = A[2] + .40; xa = abs(A[0])
    for s in (-1, 1): x = s * xa; ong([(x - s * .15, cy, z - .1), (x + s * .12, cy, z + .06), (x + s * .20, cy, z + .28), (x + s * .06, cy, z + .50), (x + s * .16, cy, z + .72)], .12, .03, 'kv_nep', 8); [_lua(x - s * .18 * j, z, .34 - .05 * j, 'kv_nep', cy, s * .4) for j in range(3)]; _xoan(x - s * .1, z + .14, .13, s, 0, 'kv_nep', cy, .3); rong([(s * u, cy, z + h_) for u, h_ in ((xa * .82, .06), (xa * .68, .22), (xa * .54, .05), (xa * .42, .22), (xa * .32, .30))], .065, 'kv_nep', 1.0)
    hop(-.22, .22, cy - .10, cy + .10, z - .02, z + .14, 'kv_nep'); n = 20; zz = z + .42; khoi([(.23 * C_(t), cy + e, zz + .23 * S_(t)) for e in (-.06, .06) for t in [2 * PI * i / n for i in range(n)]], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)], 'kv_nep'); [_lua(.20 * C_(t), zz + .20 * S_(t), .30 + .12 * (abs(t - PI / 2) < .1), 'kv_nep', cy, .8 * C_(t)) for t in [PI * i / 6 for i in range(7)]]
def den_da(x, y, z=0, m='kv_da', s=1.0):
    """Đèn đá sân vườn."""
    with khung(x, y, 0, z): hop(-.24 * s, .24 * s, -.24 * s, .24 * s, 0, .12 * s, m); tien(0, 0, [(.13 * s, .12 * s), (.09 * s, .3 * s), (.13 * s, .55 * s)], m, 10); hop(-.2 * s, .2 * s, -.2 * s, .2 * s, .55 * s, .63 * s, m); [hop(a * .15 * s - .035 * s, a * .15 * s + .035 * s, b_ * .15 * s - .035 * s, b_ * .15 * s + .035 * s, .63 * s, .88 * s, m) for a in (-1, 1) for b_ in (-1, 1)]; loft(cn(-.30 * s, .30 * s, -.30 * s, .30 * s), cn(-.06 * s, .06 * s, -.06 * s, .06 * s), .88 * s, 1.08 * s, m); bau(0, 0, 1.14 * s, .06 * s, .06 * s, .09 * s, m, 8, 5)
def s_khue_van_cac():
    """Lối gạch Bát Tràng giữa hai bờ cây xén, thảm cỏ, tường gạch trần nối sát trụ, cổ thụ tán kín; qua gầm gác là lan can giếng Thiên Quang và cổng Đại Thành xa."""
    noi_nguoi(); lt(cn(-40, 40, -44, 62), -.3, .0, 'co'); lt(cn(-1.75, 1.75, -44, -.75), -.2, .035, 'kv_bt'); cy = 3.15; R = random.Random(12)
    lt(cn(-14, 14, 7.4, 13.6), -.2, .03, 'kv_bt'); vua_o('kv_lc', (.50, .49, .45), (.68, .665, .61), (.13, .125, .10), (.95,), .7, .7, .55, 2); lt(cn(-14, 14, 14.0, 40), -.5, .012, 'kv_nuoc'); nuoc_('kv_nuoc', (.028, .048, .018), (.042, .066, .026), .35, .012)
    for y in (13.8, 40.2):                         # giếng Thiên Quang: lan can trắng, trụ búp
        hop(-14, 14, y - .12, y + .12, 0, .22, 'kv_lc'); hop(-14, 14, y - .15, y + .15, .72, .86, 'kv_lc'); [(hop(x - .16, x + .16, y - .16, y + .16, 0, 1.0, 'kv_lc'), bup_sen(x, y, 1.0, .13, 'kv_lc')) for x in range(-14, 15, 2)]; [hop(x - .30, x + .30, y - .05, y + .05, .2, .74, 'kv_lc') for x in range(-13, 14, 2)]
    lt(cn(-20, 20, 41, 62), -.2, .02, 'kv_bt'); [hop(-9, 9, 50 - e, 58 + e, .2 * i, .2 * (i + 1), 'kv_da') for i, e in enumerate((.6, .3, 0))]; [tien(x, 50.6, [(.24, .6), (.22, 4.0)], 'kv_son', 14) for x in (-8, -4.8, -1.7, 1.7, 4.8, 8)]; hop(-8.6, 8.6, 53.5, 53.7, .6, 4.4, 'kv_go'); mai_vn(-10.2, 10.2, 49.2, 59, 4.1, 3.3, 'kv_ngoi', ho=.999, nhac=.4, R=2.5, buoc=.30, nep='kv_nep', tran='kv_go', mui=False)
    for s in (-1, 1):                              # tường gạch cũ hai bên, mũ gạch rêu, cổng nhỏ vôi trắng
        p, q = sorted((s * 3.10, s * 40)); g0, g1 = sorted((s * 11.4, s * 13.8)); [hop(u0, u1, cy - .30, cy + .30, -.3, 2.28, 'kv_gach') for u0, u1 in ((p, g0), (g1, q)) if u1 - u0 > .1]
        for u0, u1 in ((p, g0), (g1, q)): u1 - u0 > .1 and [hop(u0, u1, cy - e, cy + e, z, z + d, 'kv_mu') for e, z, d in ((.36, 2.28, .07), (.42, 2.35, .07), (.32, 2.42, .08), (.18, 2.50, .08))]
        with khung(s * 12.6, cy - .5):
            mat_dung((-1.25, 1.25, 0, 2.9), [dict(x=0, z=.1, w=1.15, h=2.1, vom=1, kieu='ho', day=1.0)], 'kv_lc', 1.0); hop(-1.25, 1.25, 1.0, 1.02, 0, 2.9, 'kv_lc') if 0 else [hop(*sorted((e * .58, e * 1.25)), .02, 1.0, 0, 2.9, 'kv_lc') for e in (-1, 1)]; hop(-.6, .6, .02, 1.0, 2.25, 2.9, 'kv_lc'); hop(-1.38, 1.38, -.12, 1.12, 2.88, 3.0, 'kv_lc'); _dun(_la(1.2, 3.0, .75, .05, 8), .3, .7, 'kv_lc'); [_xoan(e * .95, 3.16, .16, e, 0, 'kv_lc', .5, .4) for e in (-1, 1)]
        # bờ cây xén thấp, cây cầu, đèn đá, chậu
        x0, x1 = sorted((s * 1.95, s * 2.55)); hang_rao = [bui_thap(x0 + .3 + R.uniform(-.06, .06), y * .32, R.uniform(.62, .74)) for y in range(-76, -2)]; [bui_thap(s * (3.2 + .32 * j), -1.55, .62) for j in range(26)]; [bui_thap(s * (3.2 + .32 * j), -9.6, .55) for j in range(30)]
        [bui_xen(s * x, y, k) for x, y, k in ((5.2, -5.0, 2.0), (5.4, -13.0, 2.1), (9.6, -6.2, 1.7), (9.0, -14.5, 1.9), (4.6, .4, 1.15), (4.6, 1.1, .8))]; den_da(s * 3.35, -2.6, 0, 'kv_da', 1.05); den_da(s * 3.35, -11.0, 0, 'kv_da', 1.05)
        for y in (-3.6,): tien(s * 4.4, y, [(.22, 0), (.36, .12), (.42, .34), (.38, .52), (.44, .56), (.44, .62)], 'mc_xanhsu', 18); cay('su_dai', s * 4.4, y, .42, .55)
    M['mc_xanhsu'] = nhieu('mc_xanhsu', (.10, .20, .30), (.62, .66, .68), 9, .15); M['mc_xanhsu']['be_mat'] = 'khong'
    for t, x, y, s in (('xa_cu', -7.4, -10.5, 1.3), ('xa_cu', 7.8, -9.5, 1.3), ('xa_cu', -8.6, -19, 1.3), ('xa_cu', 9.4, -18, 1.3), ('xa_cu', -9.6, -1.6, 1.3), ('si', 10.8, -1.8, 1.5), ('xa_cu', 15, -7, 1.4), ('nhan', -15, -6, 1.6), ('xa_cu', -12, 8, 1.5), ('si', 12, 8.5, 1.7), ('xa_cu', 19, 5, 1.5), ('xa_cu', -20, 3, 1.5), ('si', -22, 16, 1.8), ('xa_cu', 22, 18, 1.6), ('xa_cu', -17, 30, 1.6), ('xa_cu', 18, 34, 1.6), ('si', 15, 47, 1.8), ('si', -15, 48, 1.8), ('xa_cu', 0, 66, 1.7), ('xa_cu', 11, 66, 1.7), ('xa_cu', -12, 66, 1.7), ('si', -6, 63, 1.7), ('si', 6, 63, 1.7)): cay(t, x, y, s)
    la_rung(cn(-1.7, 1.7, -24, -1), 170, .04); la_rung(cn(-14, 14, -22, 1), 900, .02)
CT_MOI['khue_van_cac'] = khue_van_cac; SAN_MOI['khue_van_cac'] = s_khue_van_cac; MAY_MOI['khue_van_cac'] = ((-.8, -23.5, 1.65), (0, 0, 4.7), 46, (4, 5), -97, ()); BAO_MOI['khue_van_cac'] = (42, 66); TROI_MOI['khue_van_cac'] = ('trua', -100)

# ---------------- 6. Ngọ Môn
NMB = 1.7                                         # nâng cả khu để hồ Kim Thủy (thấp hơn mặt cầu) nằm trên nền bản đồ
def _nm_vl():
    g = gach_lat('nm_gach', (.044, .024, .017), (.018, .013, .011), (.045, .039, .033), .30, .085, .95, .5); vua_o('nm_gach', 0, 0, (.085, .076, .064), (5.1 + NMB, 4.7 + NMB), 3.2, .60, .35, .8, 'gach_xay', nen=g)
    g = gach_lat('nm_da', (.072, .077, .080), (.135, .138, .136), (.04, .042, .043), .92, .40, .88, .5); vua_o('nm_da', 0, 0, (.026, .028, .026), (5.0 + NMB,), 2.8, .95, .42, 1.0, 'da', nen=g)
    g = gach_lat('nm_lat', (.050, .060, .070), (.118, .128, .136), (.05, .05, .048), 1.05, .52, .72, .5); M['nm_lat'] = g; g['be_mat'] = 'da'
    vua_o('nm_vang', (.27, .095, .010), (.40, .165, .020), (.11, .045, .01), (), 1, .5, .6, 3, 'son'); vua_o('nm_son', (.16, .012, .008), (.24, .022, .014), (.09, .014, .01), (), 1, .5, .5, 2, 'son'); vua_o('nm_son2', (.105, .018, .013), (.17, .030, .020), (.045, .012, .01), (), 1, .5, .5, 2, 'son'); vua_o('nm_cua', (.17, .15, .045), (.25, .22, .075), (.07, .06, .03), (), 1, .5, .5, 2, 'son')
    vua_o('nm_hl', (.33, .088, .004), (.47, .150, .008), (.20, .085, .022), (), 1, .7, .55, 5); vua_o('nm_tl', (.006, .024, .012), (.014, .050, .025), (.035, .034, .022), (), 1, .7, .55, 5)
    for k in ('nm_hl', 'nm_tl'): hang_ngoi(k, .12, .62); M[k]['be_mat'] = 'khong'; M[k].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .30
    vua_o('nm_voi', (.20, .175, .135), (.34, .305, .245), (.09, .085, .065), (6.5 + NMB, 1.0 + NMB), .7, .8, .65, 2.2); vua_o('nm_sanh', (.09, .115, .13), (.27, .29, .28), (.07, .075, .07), (), 1, .7, .6, 8); vua_o('nm_mu', (.32, .10, .010), (.46, .18, .022), (.16, .10, .04), (), 1, .7, .8, 4); hang_ngoi('nm_mu', .5, .95)
    for t, a, b_ in (('nm_mv', (.27, .085, .008), (.40, .15, .016)), ('nm_mx', (.025, .10, .07), (.06, .19, .12)), ('nm_ml', (.045, .10, .22), (.12, .20, .34)), ('nm_mh', (.22, .07, .058), (.34, .14, .11)), ('nm_mt', (.32, .34, .33), (.46, .48, .47))): M[t] = nhieu(t, a, b_, 9, .3); M[t]['be_mat'] = 'khong'
    M['nm_nen'] = nhieu('nm_nen', (.035, .034, .03), (.07, .065, .055), 8, .8); M['nm_nen']['be_mat'] = 'khong'; M['nm_kim'] = vl('nm_kim', (.72, .45, .08), .3, .8); M['nm_kim']['be_mat'] = 'khong'; nuoc_('nm_nuoc', (.030, .046, .022), (.044, .064, .030), .4, .012); M['hoi_nha'] = M['nm_vang']; M['go_son'] = M['nm_son2']
    cu_hoa('nm_gach', reu=.55, vet=.45, phai=.25, nut=0, san=NMB); cu_hoa('nm_da', reu=.42, vet=.85, phai=.2, nut=.25, san=NMB); cu_hoa('nm_voi', reu=.45, vet=.7, phai=.6, nut=0, bong=0, san=NMB); cu_hoa('nm_lat', reu=.01, vet=.08, phai=.2, nut=0, ngua=.02, san=NMB); cu_hoa('nm_hl nm_tl', reu=.10, vet=.3, phai=.12, nut=0, ngua=.9); cu_hoa('nm_son nm_vang', reu=0, vet=.1, troc=.28, nut=0, phai=.45, san=-9, lot=(.27, .17, .10))
def _o_men(w, m):
    """Ô gạch men trổ hoa chanh rộng 2w, cao .40."""
    def f():
        h = .20; hop(-w, w, -.008, .008, -h, h, 'nm_nen'); n = max(2, round(w / .10)); e = 2 * w / n
        for i in range(n):
            x = -w + e * (i + .5)
            for z in (-h / 2, h / 2): [thanh((x - e / 2, 0, z), (x, 0, z + s * h / 2), .020, .07, m) for s in (-1, 1)]; [thanh((x + e / 2, 0, z), (x, 0, z + s * h / 2), .020, .07, m) for s in (-1, 1)]; bau(x, 0, z, .022, .035, .022, 'nm_mt', 6, 4)
        [hop(-w - .03, w + .03, -.045, .045, z, z + .03, 'nm_mt') for z in (-h - .03, h)]; [hop(x - .015, x + .015, -.045, .045, -h, h, 'nm_mt') for x in (-w - .015, w + .015)]
    return _mau_(f'nm_o{round(w * 100)}{m}', f)
def lan_hue_(p, q, z, h=.98, mu=False, tru=True):
    """Lan can kiểu Huế: khung vôi cũ, ô dài ngắn xen kẽ trổ gạch men hoa chanh; mu: mũ ngói ống vàng cam."""
    L = math.dist(p, q); V = 'nm_voi'; g = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])); n = max(1, round(L / 2.75)); e = L / n; km = ('nm_mv', 'nm_mx', 'nm_mh', 'nm_ml')
    with khung(p[0], p[1], g):
        for u, z0, z1 in ((.17, 0, .13), (.13, .13, .24), (.12, h - .30, h - .17), (.17, h - .18, h - .09), (.21, h - .10, h)): hop(0, L, -u, u, z + z0, z + z1, V)
        for i in range(n):
            a = e * i; k = e / 2.75; X = ((a + .92 * k, .60 * k), (a + 2.16 * k, .34 * k)); u = [a]
            for j, (x, w) in enumerate(X): [dat(me, x, 0, z + (h - .06) / 2 + .015, 0, (1, 1.6, (h - .54) / .46)) for me in _o_men(round(w, 2), km[(i * 2 + j * (1 + i % 2)) % 4])]; u += [x - w - .03, x + w + .03]
            u += [a + e]; [hop(s, t, -.12, .12, z + .23, z + h - .29, V) for s, t in zip(u[::2], u[1::2])]
            (i or tru) and hop(a - .13, a + .13, -.19, .19, z, z + h + .02, V)
        if mu:
            m = 14; [khoi([(x, .24 * C_(t), z + h + .15 * S_(t)) for x in (0, L) for t in [PI * j / m for j in range(m + 1)]], [(j, j + 1, j + m + 2, j + m + 1)[::-1] for j in range(m)], 'nm_mu')]; [khoi([(x, .265 * C_(t), z + h + .172 * S_(t)) for x in (a, a + .06) for t in [PI * j / m for j in range(m + 1)]], [(j, j + 1, j + m + 2, j + m + 1)[::-1] for j in range(m)], 'nm_mu') for a in [.32 * j for j in range(int(L / .32))]]
        if tru:
            for x in (0, L): hop(x - .24, x + .24, -.24, .24, z, z + h + .22, V); hop(x - .30, x + .30, -.30, .30, z + h + .22, z + h + .32, V); bup_sen(x, 0, z + h + .32, .16, V)
def bo_hue(a, b_, cao=.36, day=.13, dau=True, m='nm_sanh'):
    """Bờ nóc, bờ dải kiểu Huế: dải hộp chia ô hộc khảm sành lam trắng hồng, gờ vàng đỏ; đầu bờ là lá hóa rồng khảm sành nhiều tua."""
    a, b_ = Vector(a), Vector(b_); L = (b_ - a).length; d = (b_ - a) / L; n = max(1, round(L / .85)); s = Vector((-d.y, d.x, 0)); s = s.normalized() if s.length > .01 else Vector((1, 0, 0))
    def b9(u0, u1, z0, z1, w, mm): khoi([tuple(a + d * u + s * w * e + Vector((0, 0, z))) for z in (z0, z1) for u, e in ((u0, -1), (u1, -1), (u1, 1), (u0, 1))], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mm)
    b9(0, L, -.05, cao * .92, day, 'nm_voi'); b9(0, L, cao * .06, cao * .15, day + .025, 'nm_vang'); b9(0, L, cao * .80, cao * .90, day + .03, 'nm_son'); b9(0, L, cao * .90, cao * 1.02, day + .055, 'nm_vang')
    for i in range(n): u = L * i / n; b9(u + .05, u + L / n - .05, cao * .24, cao * .72, day + .012, ('nm_ml', 'nm_mt', 'nm_mh', 'nm_mt')[i % 4]); b9(u + .16, u + L / n - .16, cao * .36, cao * .60, day + .022, ('nm_mt', 'nm_mh', 'nm_ml', 'nm_mx')[i % 4])
def tua_hue(x, y, z, goc, k=.55, m='nm_sanh'):
    """Lá hóa rồng khảm sành dựng ở đầu bờ: thân cuộn, nhiều tua."""
    with khung(x, y, goc): ong([(-.40 * k, 0, z), (0, 0, z + .10 * k), (.30 * k, 0, z + .40 * k), (.22 * k, 0, z + .80 * k), (.42 * k, 0, z + 1.10 * k)], .13 * k, .04 * k, m, 7); _xoan(.02 * k, z + .55 * k, .20 * k, 1, PI, m, 0, .30); _xoan(-.32 * k, z + .30 * k, .16 * k, -1, 0, 'nm_ml', 0, .30); [_lua((-.45 + .24 * i) * k, z + (.05 + .12 * i) * k, (.55 + .10 * (i % 2)) * k, m, 0, .5 - .3 * i) for i in range(4)]; ong([(.24 * k, 0, z + .45 * k), (.52 * k, 0, z + .50 * k), (.62 * k, 0, z + .70 * k)], .06 * k, .015 * k, m, 6)
def ngo_mon():
    """Ngọ Môn (1833), Huế: đài chữ U gạch vồ và đá thanh thượng thu hạ thách, lầu Ngũ Phụng gỗ lim; mái dưới liền một diềm quanh chữ U, xanh, vàng, xanh; tòa giữa ngói hoàng lưu ly."""
    _nm_vl(); G, D, H, X_, S, S2, V9 = 'nm_gach', 'nm_da', 'nm_hl', 'nm_tl', 'nm_son', 'nm_son2', 'nm_vang'; a, b_, yc, ys, h, bt = 28.4, 17.2, 11.2, 26.6, 5.2, .42
    # đài: mặt giữa đá thanh, ba cửa đầu phẳng, trụ đá đứng hai bên cửa
    C9 = [(0, 4.3, 4.62), (-8.2, 3.4, 4.10), (8.2, 3.4, 4.10)]
    with khung(0, yc): mat_dung((-b_, b_, -.2, h), [dict(x=x, z=-.1, w=w, h=q + .1, vom=0, kieu='ho', day=3.4) for x, w, q in C9], D, 3.4); [hop(x + s * (w / 2 + .42) - .34, x + s * (w / 2 + .42) + .34, -.13, .02, -.1, h - .34, D) for x, w, q in C9 for s in (-1, 1)]; [hop(x - .30, x + .30, -.12, .02, -.1, h - .34, D) for x in (-13.2, -16.4, 13.2, 16.4)]; hop(-b_, b_, -.20, .02, -.1, .35, D) if 0 else None
    for x, w, q in C9:                            # cánh cửa: giữa xanh ô liu có song thưa, hai bên son nâu
        m = 'nm_cua' if x == 0 else S2; y = yc + 2.5; hop(x - w / 2, x + w / 2, y + .3, y + .35, -.1, q, 'toi_')
        for s in (-1, 1):
            with khung(x + s * w / 2, y, 0 if s < 0 else 180): W = w / 2 - .02; [hop(u, u + .16, -.06, .06, 0, q, m) for u in (0, W - .16)]; [hop(0, W, -.06, .06, z, z + .18, m) for z in (0, q * .36, q * .58, q - .18)]; hop(.1, W - .1, -.02, .02, .1, q * .58, m); [hop(u - .025, u + .025, -.025, .025, q * .58, q, m) for u in [W * j / 8 for j in range(1, 8)]]; hop(.24, W - .24, -.045, .045, .30, q * .33, m)
    for s in (-1, 1):                             # hai cánh gạch vồ, chân choãi
        q0 = lambda y0, z: (s * b_, y0, z); T = h; e = bt; f = lambda P: khoi(P, [(0, 1, 2, 3)[::s]], G)
        f([(s * b_, -e, -.2), (s * (a + e), -e, -.2), (s * a, 0, T), (s * b_, 0, T)]); f([(s * (a + e), -e, -.2), (s * (a + e), ys + e, -.2), (s * a, ys, T), (s * a, 0, T)]); f([(s * (a + e), ys + e, -.2), (s * b_, ys + e, -.2), (s * b_, ys, T), (s * a, ys, T)])
        with khung(s * b_, yc / 2, -90 * s):      # mặt trong cánh, cửa vòm có vành đá thanh
            y_ = lambda y: s * -(y - yc / 2) if s > 0 else (y - yc / 2); P = [(y_(-e), -.2), (y_(yc), -.2), (y_(yc), T), (y_(0), T)]; P = P if sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1])) > 0 else P[::-1]; mat_dung(P, [dict(x=y_(5.9), z=-.1, w=2.5, h=3.65, vom=1, kieu='ho', day=1.9)], G, 1.9); vien(y_(5.9), -.1, 2.5, 3.65, 1, .58, .10, D); hop(y_(5.9) - 1.25, y_(5.9) + 1.25, 1.8, 1.85, -.1, 3.6, S2); [hop(y_(5.9) + u - .05, y_(5.9) + u + .05, 1.72, 1.8, -.1, 3.4, S2) for u in (-1.1, -.04, .04, 1.1)]
        q = s * (a + b_) / 2; z = 2.85; y = -e * (1 - (z + .2) / (T + .2)) - .02     # ô tròn trổ hoa văn hai vành
        for r0, r1, p in ((.72, .84, .10), (.54, .60, .07)): vanh_dung(q, z, r0, r1, y - p, y + .12, D, n=30)
        tron_ = [(q + .72 * C_(2 * PI * i / 28), y - .015, z + .72 * S_(2 * PI * i / 28)) for i in range(28)]; khoi(tron_, [tuple(range(28))], 'nm_voi'); [hop(q - ww, q + ww, y - .055, y, z + zz - .03, z + zz + .03, D) for zz, ww in ((-.40, .28), (-.27, .42), (-.13, .30), (0, .50), (.13, .30), (.27, .42), (.40, .28))]; [hop(q + u - .03, q + u + .03, y - .055, y, z - .42, z + .42, D) for u in (-.30, 0, .30)]
    U = [(-a, 0), (-b_, 0), (-b_, yc), (b_, yc), (b_, 0), (a, 0), (a, ys), (-a, ys)]
    phao(U, [(0, h - .32), (.05, h - .30), (.05, h - .18), (.14, h - .12), (.14, h), (.20, h + .04), (.20, h + .16), (0, h + .18)], D)
    for P in (cn(-a, -b_, 0, ys), cn(b_, a, 0, ys), cn(-b_ - .01, b_ + .01, yc, ys)): lt(P, h - .04, h + .17, D)
    ins = lambda k: [(-a + k, k), (-b_ - k, k), (-b_ - k, yc + k), (b_ + k, yc + k), (b_ + k, k), (a - k, k), (a - k, ys - k), (-a + k, ys - k)]
    UU = ins(.22); z0 = h + .17; [lan_hue_(p, q, z0, 1.02, tru=False) for p, q in zip(UU[:7], UU[1:7] + UU[7:8])]; [(hop(x - .22, x + .22, y - .22, y + .22, z0, z0 + 1.22, 'nm_voi'), bup_sen(x, y, z0 + 1.22, .15, 'nm_voi')) for x, y in UU]
    # lầu: nền, hàng cột son, mái dưới liền một diềm quanh chữ U
    zn = z0 + .62; za = 8.25; R1 = ins(1.75); R2 = ins(3.35); [lt([(p[0], p[1]) for p in P], z0, zn, D) for P in (cn(-a + 1.35, -b_ - 1.35, 1.35, ys - 1.35), cn(b_ + 1.35, a - 1.35, 1.35, ys - 1.35), cn(-b_ - 1.4, b_ + 1.4, yc + 1.35, ys - 1.35))]
    def hang(P, bc, r, z1, xa=True):
        for p, q in zip(P, P[1:] + P[:1]):
            L = math.dist(p, q); n = max(1, round(L / bc)); g = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))
            with khung(p[0], p[1], g):
                for j in range(n): x = L * j / n; tien(x, 0, [(r, zn), (r * .94, z1)], S, 12); tien(x, 0, [(r * 1.6, zn), (r * 1.6, zn + .12), (r * 1.1, zn + .18)], D, 12)
                if xa: hop(0, L, -.06, .06, za - .14, za + .14, S); hop(0, L, -.035, .035, za - .44, za - .36, S); [(hop(L * j / n + .18, L * (j + 1) / n - .18, -.02, .02, za - .36, za - .14, V9), hop(L * j / n + .28, L * (j + 1) / n - .28, -.03, .03, za - .30, za - .20, S)) for j in range(n)]
    hang(R1, 2.55, .155, za + .25); hang(R2, 2.9, .19, za + 1.2, False)
    y9 = yc + 3.35; n = 9; L = 11.6               # vách ván son đóng gần kín sau hàng cột tòa giữa
    for j in range(n):
        x0, x1 = -L + 2 * L * j / n, -L + 2 * L * (j + 1) / n; hop(x0 + .1, x1 - .1, y9 + .02, y9 + .08, za - .3, za + .9, S2)
        if j in (2, 6): continue
        [(hop(x0 + .14 + (x1 - x0 - .28) * k / 4 + .02, x0 + .14 + (x1 - x0 - .28) * (k + 1) / 4 - .02, y9, y9 + .07, zn, za - .3, S), [hop(x0 + .14 + (x1 - x0 - .28) * k / 4 + .10, x0 + .14 + (x1 - x0 - .28) * (k + 1) / 4 - .10, y9 - .02, y9, u, v, S2) for u, v in ((zn + .15, zn + .75), (zn + .9, za - .45))]) for k in range(4)]
    hop(-L, L, ys - 3.6, ys - 3.5, zn, za + .9, S2)
    O, I = ins(.72), ins(3.35); hr = 1.42; zz = lambda p, z: (p[0], p[1], z)
    for i in range(8):                            # một mặt phẳng liền, chỉ đổi màu ngói ở đoạn giữa
        j = (i + 1) % 8; A, B, Cc, Dd = O[i], O[j], I[j], I[i]
        if i == 2: k = .725; xs = b_ * k; x0, x1 = A[0], B[0]; mai_phang([zz(A, za), (-xs, A[1], za), (-xs, Cc[1], za + hr), zz(Dd, za + hr)], X_, .235, .06); mai_phang([(-xs, A[1], za), (xs, A[1], za), (xs, Cc[1], za + hr), (-xs, Cc[1], za + hr)], H, .235, .06); mai_phang([(xs, A[1], za), zz(B, za), zz(Cc, za + hr), (xs, Cc[1], za + hr)], X_, .235, .06)
        else: mai_phang([zz(A, za), zz(B, za), zz(Cc, za + hr), zz(Dd, za + hr)], X_, .235, .06)
        khoi([zz(A, za - .10), zz(B, za - .10), zz(Cc, za + hr - .10), zz(Dd, za + hr - .10)], [(3, 2, 1, 0)], S2); thanh(zz(A, za - .06), zz(B, za - .06), .07, .14, S); LL = math.dist(A, B); nr = int(LL / .42); [thanh((A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t, za - .12), (Dd[0] + (Cc[0] - Dd[0]) * t, Dd[1] + (Cc[1] - Dd[1]) * t, za + hr - .12), .07, .08, S) for t in [(u + .5) / nr for u in range(nr)]]
    for i in range(8):
        lom = i in (2, 3); p, q = Vector(zz(O[i], za + .05)), Vector(zz(I[i], za + hr + .02)); lom or bo_hue(q, p, .30, .11); g = math.degrees(math.atan2((p - q).y, (p - q).x)); lom or tua_hue(p.x, p.y, za + .32, g, .62); lom and thanh(p, q, .28, .10, 'nm_voi')
    # tầng trên: vách pa nô vàng khung son, lan can vàng, cửa theo từng tòa
    zb = za + hr; zc = 11.95
    def vach(x0, x1, y0, y1, zt, kieu, ho_=()):
        def f(i, L):
            if i in ho_: return
            if kieu == 'giua':
                n = max(3, round(2 * L / 2.55)); C = []
                for j in range(n):
                    c = -L + 2 * L * (j + .5) / n; mo = abs(j - (n - 1) / 2) <= 2.1 and n > 5; k = 3; w = (2 * L / n - .34) / k; C += [dict(x=c + (t - 1) * w, z=zb + .85, w=w - .09, h=1.02, vom=0, kieu='ho' if mo else 'toi', day=.12) for t in range(k)] if mo or j % 2 else [dict(x=c, z=zb + .85, w=w * 2, h=1.02, vom=0, kieu='toi', day=.12)]
            else: n = max(1, round(2 * L / 2.2)); C = [dict(x=-L + 2 * L * (j + .5) / n, z=zb + .82, w=(.98, 1.25, .92)[j % 3], h=(.98, .80, 1.05)[j % 3], vom=1, P=[(-L + 2 * L * (j + .5) / n + (.5, .66, .46)[j % 3] * C_(2 * PI * t / 24), zb + 1.36 + (.5, .36, .54)[j % 3] * S_(2 * PI * t / 24)) for t in range(24)], kieu='toi', day=.10) for j in range(n) if n < 3 or j % 2 == 0]
            mat_dung((-L, L, zb - .2, zt + .15), C, V9, .12); W = 2 * L / n
            for j in range(n + 1): x = -L + W * j; hop(x - .09, x + .09, -.10, .05, zb - .1, zt + .1, S)
            for z, t in ((zb + .56, .09), (zb + 1.96, .09), (zt - .10, .14)): hop(-L, L, -.055, .02, z, z + t, S)
            for j in range(n): c = -L + W * (j + .5); [hop(c + s * W * .25 - W * .20, c + s * W * .25 + W * .20, -.03, .01, zb + .14, zb + .48, S) for s in (-1, 1)]; [hop(c + s * W * .25 - W * .165, c + s * W * .25 + W * .165, -.04, .01, zb + .20, zb + .42, V9) for s in (-1, 1)]
            for q in C: q.get('P') and vanh_dung(sum(p[0] for p in q['P']) / 24, zb + 1.36, .58, .66, -.05, .03, S, n=24)
            z = zb; y = -.62; hop(-L - .6, L + .6, y - .04, y + .04, z + .62, z + .69, V9); hop(-L - .6, L + .6, y - .03, y + .03, z + .10, z + .17, S); nn = max(1, round((2 * L + 1.2) / 1.25)); X = [-L - .6 + (2 * L + 1.2) * j / nn for j in range(nn + 1)]; [hop(x - .045, x + .045, y - .045, y + .045, z - .25, z + .78, S) for x in X]
            for p, q in zip(X, X[1:]): [hop(p + (q - p) * t - .016, p + (q - p) * t + .016, y - .02, y + .02, z + .17, z + .62, V9) for t in [k / 7 for k in range(1, 7)]]; hop(p, q, y - .02, y + .02, z + .39, z + .42, V9)
        bon((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2, f)
    def mai(x0, x1, y0, y1, z, hh, m, ho, u=.95, nh=.13, bn=.40, hai=(1, 1)):
        P, Q = mai_vn(x0 - u, x1 + u, y0 - u, y1 + u, z, hh, m, ho=ho, nhac=nh, R=1.5, buoc=.235, nep='nm_voi', tran=S2, cong_=.18, mui=False); d = (Q - P if isinstance(P, Vector) else Vector(Q) - Vector(P)).normalized(); bo_hue(Vector(P) - d * .1, Vector(Q) + d * .1, bn, .14); W, DD = x1 - x0 + 2 * u, y1 - y0 + 2 * u; doc = W >= DD; Lx, B = (W / 2, DD / 2) if doc else (DD / 2, W / 2); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; zv = lambda v: hh * (.82 * v + .18 * v * v)
        for sx in (-1, 1):
            g9 = (0 if sx > 0 else 180) + (0 if doc else 90); E = Vector(Q if sx > 0 else P); tua_hue(E.x, E.y, E.z + bn, g9, .85)
            for sy in (-1, 1):
                p2 = lambda v, n=0: (lambda p, q: Vector((cx + p, cy + q, z + zv(v) + n)) if doc else Vector((cx - q, cy + p, z + zv(v) + n)))(sx * (Lx - B * v), sy * B * (1 - v)); A, C_9 = p2(.02, nh + .02), p2(ho, .04); bo_hue(C_9, A, .27, .10); g = math.degrees(math.atan2((A - C_9).y, (A - C_9).x)); tua_hue(A.x, A.y, A.z + .26, g, .55); tua_hue(C_9.x, C_9.y, C_9.z + .30, g, .48)
                q2 = lambda v: (lambda p, q: Vector((cx + p, cy + q, z + zv(v) + .06)) if doc else Vector((cx - q, cy + p, z + zv(v) + .06)))(sx * (Lx - B * ho), sy * B * (1 - v)); bo_hue(q2(1), q2(ho), .24, .10)
        return P, Q
    y1, y2 = yc + 3.35, ys - 3.35; xw0, xw1 = b_ + 3.35, a - 3.35; xg = 10.4
    vach(-xg, xg, y1, y2, zc + .55, 'giua'); P, Q = mai(-xg, xg, y1, y2, zc + .55, 2.55, H, .80, 1.1, .12, .46); c = (Vector(P) + Vector(Q)) / 2; tien(c.x, c.y, [(.16, c.z + .44), (.24, c.z + .52), (.10, c.z + .62), (.20, c.z + .80), (.22, c.z + .95), (.10, c.z + 1.12), (.12, c.z + 1.20), (.02, c.z + 1.50)], 'nm_kim', 16)
    [tua_hue(c.x + s * u, c.y, c.z + .42, 0 if s < 0 else 180, .55) for s in (-1, 1) for u in (2.2, 4.6)]
    for s in (-1, 1):
        o = lambda p, q: (min(s * p, s * q), max(s * p, s * q)); vach(*o(xg, xw0 + .02), y1 + .35, y2 - .2, zc - .25, 'canh', (1, 3)); mai(*o(xg + .3, xw0 + .9), y1 + .35, y2 - .2, zc - .25, 1.75, X_, .62, .85)
        vach(*o(xw0, xw1), 8.6, y2, zc - .15, 'canh', (0,)); mai(*o(xw0 + .25, xw1 - .25), 9.3, y2, zc - .15, 1.35, X_, .60, .85)
        vach(*o(xw0, xw1), 3.35, 8.6, zc + .35, 'canh'); x0, x1 = o(xw0, xw1); P, Q = mai(x0 - .35, x1 + .35, 3.75, 8.2, zc + .35, 1.95, X_, .56, 1.0, .20, .40)
def s_ngo_mon():
    """Cầu Trung Đạo lát đá thanh, hồ Kim Thủy hai bên, lan can ô gạch hoa mũ ngói vàng, chậu cúc trước cửa đài."""
    noi_nguoi(); w = 4.3; X = 62; y0, y1 = -31, -7.6; Z = -1.35; R = random.Random(3); D = 'nm_da'
    for P in (cn(-X, X, y1, 48), cn(-X, X, -56, y0), cn(-w - .35, w + .35, y0 - .1, y1 + .1)): lt(P, -2.6, .0, 'nm_lat')
    for s in (-1, 1): p, q = sorted((s * (w + .35), s * X)); lt(cn(p, q, y0, y1), -2.6, Z, 'nm_nuoc'); [lan_hue_(*e[:2], 0, .98, True, e[2]) for e in (((s * w, y0), (s * w, y1), True), ((s * w, y1), (s * 40, y1), False), ((s * w, y0), (s * 40, y0), False))]; [cay('sen', s * x, y, .9, Z) for x, y in ((9, -11), (11, -13.5), (14, -11), (19, -12), (25, -11), (8.5, -17))]
    lt(cn(-X, X, -56, y0 - 6), -.3, .012, 'nhua_tp') if 'nhua_tp' in M else None
    def chau(x, y, r, hoa, k=1.0): tien(x, y, [(r * .55, 0), (r * .85, r * .5), (r * 1.0, r * 1.1), (r * 1.1, r * 1.15), (r * 1.1, r * 1.3), (r * .9, r * 1.3)], 'nm_mx' if hoa == 'vang' else 'nm_mh', 18); [khom_hoa(x + r * .7 * C_(t) * u, y + r * .7 * S_(t) * u, hoa, .75 * k, r * 1.2 + .28 * (1 - u)) for u, n in ((1, 7), (.3, 3)) for t in [2 * PI * i / n for i in range(n)]]
    [chau(s * x, y, .42, 'vang', 1.1) for s in (-1, 1) for x, y in ((4.9, 9.4), (5.9, 9.8), (11.6, 9.8))]; [khom_hoa(s * (12.6 + .35 * i), 10.3 + .25 * (i % 2), 'do', .7, .1) for s in (-1, 1) for i in range(10)]; [chau(s * 5.2, y1 + .9, .36, 'vang') for s in (-1, 1)]
    for t, x, y, k in (('xa_cu', -44, 18, 1.5), ('nhan', -39, 26, 1.7), ('si', -47, 8, 1.6), ('xa_cu', 45, 20, 1.5), ('nhan', 40, 30, 1.7), ('si', 48, 6, 1.6), ('xa_cu', -30, 42, 1.4), ('xa_cu', 31, 42, 1.4)): cay(t, x, y, k)
CT_MOI['ngo_mon'] = _nang(ngo_mon, NMB); SAN_MOI['ngo_mon'] = _nang(s_ngo_mon, NMB); MAY_MOI['ngo_mon'] = ((-2.6, -36.5, 1.65 + NMB), (.4, 6, 5.6 + NMB), 24, (16, 9), -118, ()); BAO_MOI['ngo_mon'] = (64, 50); TROI_MOI['ngo_mon'] = ('trua', -132)

# ---------------- 7. Lăng Chủ tịch Hồ Chí Minh
def nghieng(x, y, goc, z, do):
    """Khung đặt tại (x, y, z), quay goc quanh trục đứng rồi ngả ra sau `do` radian: dựng tường thu, mái loe như vẽ trên mặt đứng."""
    import contextlib
    @contextlib.contextmanager
    def f():
        K_.KH.append(K_.KH[-1] @ Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(goc), 4, 'Z') @ Matrix.Rotation(-do, 4, 'X'))
        try: yield
        finally: K_.KH.pop()
    return f()
def chu_vua(t, x, y, z, co, rong_, m, day, goc=0):
    """Chữ giãn đều cho vừa bề rộng đo trên ảnh, không kéo méo nét."""
    o = chu(t, x, y, z, co, m, day, goc); w0 = o.dimensions.x; o.data.space_character = 1.5; bpy.context.view_layer.update(); w1 = o.dimensions.x; o.data.space_character = max(.8, 1 + .5 * (rong_ - w0) / max(w1 - w0, 1e-6)); bpy.context.view_layer.update(); return o
def _lb_vl():
    g = gach_lat('lb_de', (.050, .059, .066), (.120, .134, .143), (.045, .048, .050), 1.05, .92, .30, .5); vua_o('lb_de', 0, 0, (.030, .033, .034), (6.6, 8.5), 1.6, .35, .28, .8, 'da', nen=g)
    vua_o('lb_cot', (.22, .225, .22), (.34, .342, .33), (.10, .105, .10), (17.1,), 2.2, .55, .45, 1.1, 'da'); g = gach_lat('lb_mai', (.15, .155, .153), (.245, .248, .243), (.13, .135, .13), 1.35, .84, .30, .5); vua_o('lb_mai', 0, 0, (.10, .105, .10), (19.5, 21.4), 1.0, .5, .35, 1.0, 'da', nen=g)
    vua_o('lb_vach', (.060, .012, .009), (.098, .021, .014), (.045, .014, .012), (), 1, .4, .5, 1.5, 'da'); vua_o('lb_go', (.075, .024, .014), (.13, .045, .026), (.03, .012, .01), (), 1, .5, .5, 2.5, 'son'); M['lb_chu'] = vl('lb_chu', (.062, .006, .007), .35); M['lb_chu']['be_mat'] = 'khong'
    vua_o('lb_san', (.19, .188, .178), (.28, .275, .26), (.15, .15, .14), (), 1, .5, .6, .5, 'be_tong'); M['lb_xanh'] = vl('lb_xanh', (.17, .50, .46), .6); M['lb_xanh']['be_mat'] = 'khong'; M['lb_do'] = vl('lb_do', (.52, .018, .016), .5); M['lb_do']['be_mat'] = 'khong'; vua_o('lb_chau', (.36, .115, .055), (.50, .185, .095), (.16, .06, .035), (), 1, .5, .6, 4, 'gach')
    cu_hoa('lb_de', reu=.10, vet=.45, phai=.15, nut=0); cu_hoa('lb_cot lb_mai', reu=.04, vet=.5, phai=.2, nut=0, san=-9)
def lang_bac():
    """Lăng Chủ tịch Hồ Chí Minh (1973-1975), cao 21,6 m: đế ba khối giật cấp đá sẫm, hàng cột vuông sáu cột mỗi mặt, mái loe hình thang ngược. C = 19,6 m, tỷ lệ đo trên ảnh trực diện."""
    _lb_vl(); G, K9, N = 'lb_de', 'lb_cot', 'lb_mai'; C = 19.6; c = C / 2; y0 = 2.6; cy = y0 + c; h1, h2, h3, h4 = 6.6, 8.5, 9.8, 17.1
    hop(-20.6, 20.6, -.55, 31.5, -.1, .42, G); w1 = 18.4; d9 = 4.1; hw = 4.0
    mat_dung((-w1, w1, .40, h1), [dict(x=0, z=.40, w=2 * hw, h=4.75, vom=0, kieu='ho', day=2.8)], G, 2.8); hop(-w1 + .01, w1 - .01, 2.75, 12.6, .4, h1 - .01, G) ; hop(-w1 + .01, w1 - .01, 17.4, 30, .4, h1, G); hop(-w1 + 2.0, w1 - 2.0, 12.5, 17.5, .4, h1, G); hop(-w1, w1, .03, 12.6, h1 - .04, h1 + .004, G)
    for s in (-1, 1):                             # khe thang giật bậc bên hông
        [hop(*sorted((s * (w1 - 2.05), s * (w1 - .5))), 12.6 + .30 * i, 12.6 + .30 * (i + 1), 2.6, 2.75 + .24 * (i + 1), G) for i in range(16)]; hop(*sorted((s * (w1 - .5), s * w1)), 12.6, 15.0, .4, 3.4, G); hop(*sorted((s * (w1 - .5), s * w1)), 15.0, 17.4, .4, 5.0, G); hop(*sorted((s * (w1 - 2.05), s * (w1 - .02))), 12.6, 17.4, .4, 2.62, G)
        hop(*sorted((s * hw, s * (hw - .34))), 2.0, 2.74, .4, 5.15, 'lb_go')
    hop(-hw, hw, 2.70, 2.76, .4, 5.15, 'toi_'); n = 6
    for j in range(n):                            # cửa gỗ sẫm trong hốc
        x0, x1 = -hw + .34 + (2 * hw - .68) * j / n, -hw + .34 + (2 * hw - .68) * (j + 1) / n; hop(x0 + .02, x1 - .02, 2.58, 2.70, .4, 4.3, 'lb_go'); [hop(x0 + .16, x1 - .16, 2.54, 2.58, a, b_, 'lb_go') for a, b_ in ((.7, 1.9), (2.1, 3.9))]
    hop(-hw, hw, 2.5, 2.72, 4.3, 5.15, 'lb_go'); [hop(-hw - .6 - .1 * i, hw + .6 + .1 * i, -.55 - .34 * (3 - i), -.5, .105 * i - .1, .105 * (i + 1), 'lb_san') for i in range(4)]; lt(cn(-hw, hw, 0, 2.7), .40, .43, 'lb_do')
    hop(-14.4, 14.4, .75, 26.6, h1 - .02, h2, G); hop(-11.45, 11.45, 1.6, cy + c + 1.0, h2 - .02, h3, G)
    hop(-c + 2.5, c - 2.5, y0 + 2.5, cy + c - 2.5, h3, h4 + .1, 'lb_vach'); a = .64; q = c - a - .04; nb = 10; dz = (h4 - h3) / nb
    for i in range(6):
        for j in range(6):
            if 0 < i < 5 and 0 < j < 5: continue
            x, y = -q + 2 * q * i / 5, cy - q + 2 * q * j / 5; hop(x - a + .03, x + a - .03, y - a + .03, y + a - .03, h3, h4, K9); [hop(x - a, x + a, y - a, y + a, h3 + dz * k + (.012 if k else 0), h3 + dz * (k + 1) - .012, K9) for k in range(nb)]
    e = lambda w: cn(-w, w, cy - w, cy + w); r0, r1, z1 = c * 1.01, c * 1.10, 19.5; lt(e(r0), h4, h4 + .02, N); loft(e(r0), e(r1), h4 + .015, z1, N); lt(e(r1), z1 - .001, z1 + .22, N); lt(e(c * .91), z1 + .2, z1 + .85, N); lt(e(c * .67), z1 + .84, 21.6, N)
    [hop(*(s * (c * .67 - .5) + d for d in (-.03, .03)), cy - c * .6, cy + c * .6, 22.0, 22.06, 'thep_t') for s in (-1, 1)]; al = math.atan2(r1 - r0, z1 - h4)
    with nghieng(0, cy - r0, 0, h4, -al): chu_vua('CHỦ TỊCH', 0, -.03, 1.93, .62, 4.9, 'lb_chu', .07); chu_vua('HỒ-CHÍ-MINH', 0, -.03, .98, 1.12, 10.0, 'lb_chu', .09)
    for s, T9 in ((-1, 'NƯỚC CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM MUÔN NĂM !'), (1, 'CHỦ TỊCH HỒ CHÍ MINH VĨ ĐẠI SỐNG MÃI TRONG SỰ NGHIỆP CỦA CHÚNG TA !')):
        X = lambda p, q: sorted((s * p, s * q)); [hop(*X(24.5, 76), 5 + 1.1 * i, 14, .62 * i, .62 * (i + 1), 'lb_san') for i in range(4)]; hop(*X(26, 74), 11.6, 11.8, 2.9, 4.7, 'lb_xanh'); [hop(s * x - .06, s * x + .06, 11.8, 11.95, 2.4, 4.6, 'thep_t') for x in range(27, 75, 4)]; chu_vua(T9, s * 50, 11.58, 3.8, 1.42, 44, 'lb_do', .03)
        for x in range(29, 75, 7): tru(s * x, 13.2, .06, 2.4, 10.2, 'thep_t', 8); sao_co(s * x + .06, 13.2, 10.0, 3.0, -8)
        for x in range(27, 75, 2): tru(s * x, 12.6, .025, 2.4, 6.3, 'thep_t', 6); khoi([(s * x, 12.6, 6.2), (s * x + .8, 12.7, 6.1), (s * x + .8, 12.7, 5.5), (s * x, 12.6, 5.6)], [(3, 2, 1, 0)], 'co_do')
def chau_xen(x, y, s=1.0):
    """Chậu đất nung trồng cây xén tầng."""
    tien(x, y, [(.34 * s, 0), (.40 * s, .05), (.40 * s, .10), (.52 * s, .48 * s), (.60 * s, .60 * s), (.66 * s, .62 * s), (.66 * s, .72 * s), (.56 * s, .72 * s)], 'lb_chau', 24); tien(x, y, [(.05, .6 * s), (.04, 2.2 * s)], 'than', 8) if 'than' in M else None
    for z, k in ((.66, .98), (1.18, .80), (1.62, .60), (1.98, .42)):
        with khung(x, y, 37 * z): o = bui_xen(0, 0, 1.0); o.matrix_world = K_.KH[-1] @ Matrix.Translation((0, 0, z * s)) @ Matrix.Diagonal((k * s, k * s, k * s * .62, 1))
def vong_hoa(x, y):
    """Vòng hoa vàng đỏ trên giá."""
    def f():
        for r, n, m, q in ((.46, 30, 'lb_vh', .085), (.33, 22, 'lb_vh', .08), (.20, 12, 'lb_vd', .08), (.08, 5, 'lb_vd', .08)): [bau(r * C_(2 * PI * i / n), -.03 * (i % 2), 1.0 + r * 1.15 * S_(2 * PI * i / n), q, .06, q, m, 6, 4) for i in range(n)]
        [thanh((e * .15, .05, 1.2), (e * .35, .05 + .4 * (e == 0), 0), .03, .03, 'lb_go') for e in (-1, 0, 1)]
    [dat(me, x, y, .42, 0) for me in _mau_('lb_vhoa', f)]
def s_lang_bac():
    """Quảng trường Ba Đình: sân bê tông trước lăng, hàng chậu xén tầng, hai cây đại, vòng hoa, thảm cỏ ô vuông và cột cờ."""
    noi_nguoi(); M['lb_vh'] = vl('lb_vh', (.78, .42, .02), .7); M['lb_vd'] = vl('lb_vd', (.55, .02, .02), .7); [M[k].__setitem__('be_mat', 'khong') for k in ('lb_vh', 'lb_vd')]; X = 95
    lt(cn(-X, X, -26, 48), -.3, .0, 'lb_san'); [lt(cn(x + .9, x + 13.1, y + .9, y + 11.1), -.2, .05, 'co') for x in range(-91, 90, 14) for y in (-38, -50, -62, -74) if abs(x + 7) > 7.5 or y < -39]; lt(cn(-X, X, -80, -26), -.3, -.01, 'lb_san'); tru(0, -46, .16, 0, 29, 'nhom', 14); sao_co(.16, -46, 28.6, 7.2, -14)
    [chau_xen(x, -9.5, 1.0) for x in range(-34, 35, 4) if abs(x) > 4.5]; [cay('su_dai', s * 8.8, -3.4, 1.75) for s in (-1, 1)]; [vong_hoa(s * x, -.35) for s in (-1, 1) for x in (4.7, 5.8, 6.9, 8.0, 9.1)]
    for s in (-1, 1): [(hop(*sorted((s * 11.0, s * 20.4)), -2.6, -2.2, 0, .5, 'lb_de')), [bui_thap(s * (11.2 + .36 * i), -1.4 + .35 * (i % 2), .62, .05) for i in range(26)]]
    for t, x, y, k in (('cau_vua', -24, 26, 1.1), ('cau_vua', -29, 30, 1.2), ('cau_vua', -34, 27, 1.1), ('cau_vua', 24, 27, 1.15), ('cau_vua', 30, 30, 1.2), ('xa_cu', -40, 34, 1.6), ('si', -52, 36, 1.8), ('xa_cu', -64, 34, 1.7), ('si', -78, 32, 1.8), ('xa_cu', 38, 34, 1.6), ('si', 50, 36, 1.8), ('xa_cu', 63, 33, 1.7), ('nhan', -20, 38, 1.8), ('nhan', 18, 40, 1.8), ('nhan', -33, 40, 1.8)): cay(t, x, y, k)
CT_MOI['lang_bac'] = lang_bac; SAN_MOI['lang_bac'] = s_lang_bac; MAY_MOI['lang_bac'] = ((25.5, -25.5, 1.65), (-1.2, 8, 8.1), 25, (16, 10), -52, ()); BAO_MOI['lang_bac'] = (78, 50); TROI_MOI['lang_bac'] = ('trua', -62)

# ---------------- 8. Cột cờ Hà Nội
def _ctc_vl():
    g = gach_lat('cc_gach', (.125, .036, .014), (.042, .017, .011), (.050, .040, .030), .30, .085, .95, .5); vua_o('cc_gach', 0, 0, (.013, .011, .009), (3.0, 7.0, 12.2), 3.4, .92, .98, .55, 'gach_xay', nen=g)
    vua_o('cc_than', (.060, .024, .015), (.105, .044, .027), (.020, .014, .011), (30.0, 22.0), 5.0, .85, .7, 1.4, 'vua', .10); vua_o('cc_vua', (.060, .053, .041), (.125, .112, .088), (.032, .030, .023), (4.2, 7.9, 13.0), .8, .9, .8, 2.4); vua_o('cc_lau', (.21, .20, .175), (.34, .325, .29), (.09, .085, .07), (33.0,), 1.5, .8, .6, 2)
    g = gach_lat('cc_san', (.105, .042, .027), (.185, .080, .050), (.045, .034, .028), .32, .32, .90, .5); vua_o('cc_san', 0, 0, (.06, .05, .04), (), 1, .5, .55, .6, 'gach_xay', nen=g); M['co_do'] = vl('co_do', (.36, .004, .005), .6); M['co_do']['be_mat'] = 'khong'; M['cc_bien'] = vl('cc_bien', (.50, .48, .42), .7); M['cc_bien']['be_mat'] = 'khong'
    cu_hoa('cc_gach', reu=.55, vet=.55, phai=.2, nut=0, san=3.1); cu_hoa('cc_vua', reu=.5, vet=.6, phai=.2, nut=.2, bong=0, san=3.1); cu_hoa('cc_than', reu=.05, vet=.6, bong=0, phai=.1, nut=.2, san=0); cu_hoa('cc_san', reu=.05, vet=.12, phai=.15, nut=0, ngua=.15)
def _o_hoa(kieu, w=.52):
    """Một ô tường hoa rộng 2w: kiểu 0 chữ thập hoa, kiểu 1 mắt cáo hình thoi."""
    def f():
        m = 'cc_vua'; h = .24; n = 3 if kieu else 2; e = 2 * w / n
        for i in range(n):
            x = -w + e * (i + .5)
            if kieu: [thanh((x + s * e / 2, 0, 0), (x, 0, t * h), .05, .13, m) for s in (-1, 1) for t in (-1, 1)]; [thanh((x + s * e / 2, 0, t * h), (x + s * e * .02, 0, t * h * .1), .045, .11, m) for s in (-1, 1) for t in (-1, 1)]
            else: [thanh((x + s * e * .48, 0, 0), (x, 0, 0), .06, .13, m) for s in (-1, 1)]; [thanh((x, 0, s * h), (x, 0, 0), .06, .13, m) for s in (-1, 1)]; [bau(x + s * e * .25, 0, t * h * .5, .075, .06, .075, m, 8, 5) for s in (-1, 1) for t in (-1, 1)]; bau(x, 0, 0, .09, .08, .09, m, 8, 5)
    return _mau_(f'cc_o{kieu}', f)
def cot_co():
    """Cột cờ Hà Nội (1805-1812): ba tầng đế gạch thu dần 42,5/27/12,8 m, thân bát giác cạnh 2,13 m có 39 lỗ hoa thị và 6 lỗ dẻ quạt, vọng lâu bát giác loe rộng hơn đỉnh thân."""
    _ctc_vl(); G, T, V, Lm = 'cc_gach', 'cc_than', 'cc_vua', 'cc_lau'; cy = 21.25; D = [(21.25, 0, 3.1, .55, 0), (13.5, 3.1, 6.8, .95, 0), (6.4, 6.8, 11.9, 1.05, 1)]
    for k, (h, z0, z1, th, kh) in enumerate(D):
        H = z1 - z0; al = math.atan2(th, H); sl = math.hypot(th, H); ht = h - th
        for i in range(4):
            gx, gy = ((0, -h), (h, 0), (0, h), (-h, 0))[i]; g = (0, 90, 180, 270)[i]
            with nghieng(gx, cy + gy, g, z0, al):
                C9 = [dict(x=6.2, z=.02, w=1.35, h=2.45, vom=1, kieu='toi', day=1.3)] if k == 1 and i == 3 else [dict(x=0, z=.02, w=1.45, h=2.7, vom=1, kieu='toi', day=1.3)] if k == 2 and i != 2 else []
                mat_dung([(-h, 0), (h, 0), (ht, sl), (-ht, sl)], C9, G, 1.3); hop(-h - .1, h + .1, -.16, .02, -.1, .30, G) if not C9 else [hop(*p, -.16, .02, -.1, .30, G) for p in ((-h - .1, C9[0]['x'] - .8), (C9[0]['x'] + .8, h + .1))]; hop(-ht - .02, ht + .02, -.10, .1, sl - .34, sl - .22, G); hop(-ht - .05, ht + .05, -.16, .1, sl - .22, sl, V)
                if C9 and k == 2: hop(-.80, .80, -.07, .02, 3.15, 3.85, 'cc_bien'); [hop(*p, V) for p in ((-.88, .88, -.10, .02, 3.07, 3.15), (-.88, .88, -.10, .02, 3.85, 3.93), (-.88, -.80, -.10, .02, 3.07, 3.93), (.80, .88, -.10, .02, 3.07, 3.93))]; chu_han({0: '明向', 1: '旭迎', 3: '光回'}[i], 0, -.08, 3.5, .50, 'toi_', .008)
            with khung(0, cy, g):                 # tường hoa liên tục, trụ góc búp nhọn
                y = -ht + .16; L = ht - .16; n = max(2, round(2 * L / 1.32)); e = 2 * L / n; hop(-L, L, y - .15, y + .15, z1 - .02, z1 + .20, V); hop(-L, L, y - .15, y + .15, z1 + .68, z1 + .84, V); hop(-L, L, y - .20, y + .20, z1 + .83, z1 + .98, V)
                for j in range(n): x = -L + e * (j + .5); [dat(me, x, y, z1 + .44, 0, ((e - .24) / 1.04, 1, 1)) for me in _o_hoa(kh)]; j and hop(x - e / 2 - .12, x - e / 2 + .12, y - .13, y + .13, z1 + .1, z1 + .8, V)
                hop(-L - .24, -L + .24, y - .24, y + .24, z1 - .01, z1 + 1.16, V); hop(-L - .30, -L + .30, y - .30, y + .30, z1 + 1.16, z1 + 1.26, V); tien(-L, y, [(.12, z1 + 1.26), (.20, z1 + 1.38), (.17, z1 + 1.52), (.07, z1 + 1.68), (.02, z1 + 1.86)], V, 12)
        lt(cn(-ht + .02, ht - .02, cy - ht + .02, cy + ht - .02), z1 - .2, z1 + .012, 'cc_san')
    # thang: hai bên mặt đông, tây lên tầng một; thang nép cạnh cửa mặt tây tầng hai
    for s in (-1, 1): [hop(*sorted((s * (21.25 + .32 * (9 - n)), s * (21.25 + .32 * (10 - n)))), cy - 2.4, cy + 2.4, -.05, .31 * (n + 1), 'cc_san') for n in range(10)]; [thanh((s * (21.25 + 3.2), cy + e, .9), (s * 21.0, cy + e, 4.0), .22, .30, V) for e in (-2.5, 2.5)]
    [hop(-15.6, -13.0, cy - 7.4 - .34 * (n + 1), cy - 7.4 - .34 * n, 3.1, 3.1 + .28 * (6 - n), G) for n in range(6)]
    f8 = math.tan(PI / 8); ra, rb, z0, z1 = 2.57, 1.95, 11.9, 29.2; al = math.atan2(ra - rb, z1 - z0); sl = math.hypot(ra - rb, z1 - z0)
    for i in range(8):
        t = PI / 4 * i; g = math.degrees(t) + 90; r = lambda s_: ra + (rb - ra) * s_ / sl
        with nghieng(ra * C_(t), cy + ra * S_(t), g, z0, al):
            khoi([(-ra * f8, 0, 0), (ra * f8, 0, 0), (rb * f8, 0, sl), (-rb * f8, 0, sl)], [(0, 1, 2, 3)], T); thanh((ra * f8, .03, 0), (rb * f8, .03, sl), .17, .17, T)
            for j in range(4 if i == 5 else 5):    # hoa thị bát giác tám nan
                z = 2.1 + 2.85 * j; w = r(z) * f8 * .345; O = lambda q, y: [(q * C_(PI / 8 + PI / 4 * u), y, z + q * S_(PI / 8 + PI / 4 * u)) for u in range(8)]; khoi(O(w * 1.02, -.012), [tuple(range(8))], 'toi_'); P = O(w * 1.10, -.03); [thanh(P[u], P[(u + 1) % 8], .10, .13, V) for u in range(8)]; [thanh((.05 * C_(PI / 4 * u), -.03, z + .05 * S_(PI / 4 * u)), (w * C_(PI / 4 * u), -.03, z + w * S_(PI / 4 * u)), .045, .06, V) for u in range(8)]; bau(0, -.04, z, .10, .05, .10, V, 8, 5)
            if i not in (1, 5):                    # lỗ dẻ quạt sát đỉnh
                z = 16.0; B = [(.42 * C_(u), .42 * S_(u)) for u in [PI * (.14 + .72 * v / 8) for v in range(9)]] + [(.10 * C_(u), .10 * S_(u)) for u in (PI * .86, PI * .14)]; khoi([(x, -.012, z + y - .2) for x, y in B], [tuple(range(len(B)))], 'toi_'); Q = [(x * 1.1, -.03, z + y * 1.1 - .2) for x, y in B]; [thanh(Q[u], Q[(u + 1) % len(Q)], .06, .10, V) for u in range(len(Q))]
    bt = lambda D9, m: tien(0, cy, [(r_ / C_(PI / 8), z) for r_, z in D9], m, 8, PI / 8); bt([(ra + .30, z0), (ra + .26, z0 + .35), (ra, z0 + .5)], G); rv = 2.45
    for j in range(6): bt([(rb - .02 + .085 * j, 28.9 + .22 * j), (rb - .02 + .085 * j, 28.9 + .22 * (j + 1) + .002)], T)
    zv = 30.22; bt([(rv + .06, zv), (rv + .06, zv + .16)], V); bt([(rv - .3, zv + .15), (rv - .3, zv + .17)], V); ro = rv - .10
    for i in range(8):
        t = PI / 4 * i
        with khung(ro * C_(t), cy + ro * S_(t), math.degrees(t) + 90): L = ro * f8; mat_dung((-L, L, zv + .1, 33.0), [dict(x=0, z=zv + .85, w=.80, h=1.35, vom=0, kieu='ho', day=.30)], Lm, .30); hop(-L, L, -.06, .02, zv + .66, zv + .76, Lm); hop(-.40, .40, .10, .14, zv + .85, zv + 1.30, 'toi_') if 0 else None; hop(L - .13, L + .13, -.05, .2, zv + .1, 33.0, Lm)
    bt([(rv + .28, 32.98), (rv + .34, 33.02), (rv + .34, 33.26), (rv * .9, 33.42), (.5, 33.95), (.34, 34.0), (.34, 34.5)], V); tru(0, cy, .11, 34.4, 41.4, 'thep_t', 12); sao_co(.12, cy, 41.2, 6.4, -20)
def s_cot_co():
    """Khuôn viên quanh kỳ đài: sân gạch, cây lớn che hai tầng đế phía đường, nhà mái ngói thấp sau vòm cây."""
    noi_nguoi(); lt(cn(-60, 60, -14, 66), -.3, .0, 'cc_san'); lt(cn(-60, 60, -40, -14), -.3, .02, 'co'); R = random.Random(5)
    for t, x, y, k in (('xa_cu', -29, 0, 1.15), ('xa_cu', -30, 52, 1.2), ('si', -36, 34, 1.4), ('nhan', -30, 16, 1.2), ('xa_cu', 30, -4, 1.15), ('nhan', 33, 12, 1.4), ('si', 36, 30, 1.4), ('xa_cu', 31, 48, 1.2), ('xa_cu', 14, 58, 1.2), ('si', -10, 60, 1.4), ('cau_vua', 28, 40, 1.0), ('cau_vua', -28, 42, 1.0)): cay(t, x, y, k)
    hop(38, 54, 40, 60, 0, 5.5, 'cc_lau'); mai_vn(37, 55, 39, 61, 5.4, 4.0, 'kv_ngoi' if 'kv_ngoi' in M else 'cc_gach', nhac=.05, buoc=.3, nep='cc_vua', tran='cc_vua', mui=False); la_rung(cn(-20.4, -13.8, 1.5, 40), 260, 3.14); la_rung(cn(-20, 20, 1.2, 7.4), 330, 3.14)
CT_MOI['cot_co'] = cot_co; SAN_MOI['cot_co'] = s_cot_co; MAY_MOI['cot_co'] = ((-20.0, 1.6, 4.75), (-1.0, 20.2, 19.6), 19.5, (4, 5), -108, ()); BAO_MOI['cot_co'] = (56, 66); TROI_MOI['cot_co'] = ('trua', -118)

# ---------------- 9. Nhà Quốc hội
def _qh_vl():
    M['qh_be'] = nhieu('qh_be', (.42, .385, .325), (.50, .465, .40), .6, .35); M['qh_be']['be_mat'] = 'khong'; M['qh_kinh'] = vl('qh_kinh', (.012, .022, .030), .06, .35); M['qh_kinh']['be_mat'] = 'khong'; M['qh_dong'] = nhieu('qh_dong', (.040, .030, .022), (.075, .056, .040), 3, .5); M['qh_dong']['be_mat'] = 'khong'
    M['qh_ve'] = nhieu('qh_ve', (.022, .085, .070), (.038, .125, .102), .5, .32); M['qh_ve']['be_mat'] = 'khong'; M['qh_ve2'] = vl('qh_ve2', (.012, .050, .042), .4); M['qh_ve2']['be_mat'] = 'khong'; M['co_do'] = vl('co_do', (.36, .004, .005), .6); M['co_do']['be_mat'] = 'khong'
    vua_o('qh_san', (.17, .168, .16), (.25, .245, .23), (.08, .08, .075), (), 1, .5, .6, .4, 'be_tong')
def quoc_hoi():
    """Nhà Quốc hội (2014): khối vuông 102 m, lam đá kem ba nhịp 3 / 1,5 / 0,75 m thẳng trục, mỗi mặt bốn hộp nhô trùm nửa trên hàng lam, phòng họp tròn màu ve loe lên. Quốc huy ở mặt bên không dựng (cần mẫu chuẩn)."""
    _qh_vl(); D, K, B = 'qh_be', 'qh_kinh', 'qh_dong'; a, cy = 51.0, 51.0; z1, z2, z3 = 6.9, 16.0, 26.0
    TB = [-38.25, -14.7, 14.7, 38.25]; hb = 6.25
    def lam(X, z0, z4, w, y0, y1): [hop(x - w / 2, x + w / 2, y0, y1, z0, z4, D) for x in X]
    def mat(i, L):
        sanh = i in (0, 2); lo_ = 9.0
        X3 = [s * (lo_ + 3.0 * j) for s in (-1, 1) for j in range(15)] if sanh else [3.0 * j for j in range(-17, 18)]; lam(X3, .55, z1, .92, 0, 1.25); X15 = [1.5 * j for j in range(-34, 35)]; hidden = lambda x: any(abs(x - c) < hb for c in TB)
        lam(X15, z1 + .32, z2, .52, 0, 1.0); hop(-L, L, .06, 1.2, z1, z1 + .34, D); hop(-L, L, .10, 1.1, z2 - .30, z2 + .0, D) if 0 else None; hop(-L - .8, L + .8, -1.4, 1.3, 0, .56, 'qh_san')
        for p, q in ((-L, -lo_), (lo_, L)) if sanh else ((-L, L),):   # lưới đồng trổ hoa văn sau lam trệt
            hop(p, q, 1.30, 1.36, .5, z1, 'toi_'); n = round((q - p) / .5); [hop(p + (q - p) * (j + .5) / n - .05, p + (q - p) * (j + .5) / n + .05, 1.20, 1.28, .56, z1, B) for j in range(n)]; [hop(p, q, 1.18, 1.26, .56 + .9 * j, .64 + .9 * j, B) for j in range(8)]
        hop(-L, L, 1.32, 1.40, z1, z2 - .1, K); hop(-L, L, 1.05, 1.36, 11.3, 11.9, D); [hop(x - .04, x + .04, 1.24, 1.33, z1, z2, B) for x in X15]; [hop(-L, L, 1.24, 1.33, z - .04, z + .04, B) for z in (9.4, 14.0)]
        for c in TB:                              # hộp nhô: lam nhịp 0,75 m trước vách đặc
            p, q = c - hb, c + hb; hop(p + .03, q - .03, .02, 11.0, 12.02, z3 - .03, D); n = 17; e = 2 * hb / n; lam([p + e * (j + .5) for j in range(n)], 12.0, z3, .40, -.55, .04); [hop(x + s * .0 - (.42 if s < 0 else 0), x + (.42 if s > 0 else 0), .6 + .75 * j, 1.0 + .75 * j, z2 + .2, z3, D) for s, x in ((-1, p + .04), (1, q - .04)) for j in range(14)]; hop(p, q, -.5, 11, z3 - .02, z3 + .04, D)
        for p, q in zip([-L + 1.0] + [c + hb for c in TB], [c - hb for c in TB] + [L - 1.0]):
            giua = abs(p + q) < 1; y = 3.2 if giua and sanh else 5.2; z8 = z3 - 1.0 if giua and sanh else 23.4; hop(p, q, y, y + .1, z2 - .1, z8, K); n = max(2, round((q - p) / 1.5)); [hop(p + (q - p) * j / n - .06, p + (q - p) * j / n + .06, y - .12, y, z2, z8, B) for j in range(n + 1)]; nz = 4; [hop(p, q, y - .10, y, z2 + (z8 - z2) * j / nz - .07, z2 + (z8 - z2) * j / nz + .07, B) for j in range(nz + 1)]; hop(p, q, y - .3, 12, z8, z8 + .5, D); hop(p, q, .2, y, z2 - .3, z2 - .12, D)
            if not (giua and sanh): [bui_xen_z(p + (q - p) * u, 3.0, z2 - .1, k) for u, k in ((.2, 1.5), (.45, 1.9), (.72, 1.4))]
        if sanh:                                  # sảnh ba khoang kính, mái đón mỏng màu đồng, bậc thềm rộng
            hop(-lo_, lo_, 3.6, 3.7, .5, z1, K); [hop(x - .05, x + .05, 3.45, 3.62, .5, z1, B) for x in [-lo_ + lo_ * 2 * j / 12 for j in range(13)]]; [hop(-lo_, lo_, 3.45, 3.62, z, z + .1, B) for z in (.5, 3.2, z1 - .15)]; [hop(x - .55, x + .55, -3.9, -2.8, .3, z1 - .45, D) for x in (-8.6, -2.95, 2.95, 8.6)]; [hop(x - 2.86, x + 2.86, -5.2, 1.3, z1 - .46, z1 - .02, B) for x in (-5.85, 0, 5.85)]; [hop(-12 - .5 * j, 12 + .5 * j, -6.2 - .42 * j, 3.6, .14 * (3 - j), .14 * (4 - j), 'qh_san') for j in range(4)]
    bon(0, cy, a, a, mat); lt(cn(-a + 1.35, a - 1.35, 1.35, 2 * a - 1.35), z2 - .35, z2 - .12, D); lt(cn(-a + 11, a - 11, 11, 2 * a - 11), z2, 23.6, D)
    n = 96; R = lambda z: 22.5 + 8.0 * ((z - 23) / 10.2) ** 1.15; Z = [23 + 10.2 * j / 8 for j in range(9)]; [loft(tron((0, cy), R(p), n), tron((0, cy), R(q), n), p, q, 'qh_ve') for p, q in zip(Z, Z[1:])]; [vanh((0, cy), R(z) - .1, R(z) + .07, z - .035, z + .035, 'qh_ve2', n=n) for z in [23.2 + .55 * j for j in range(18)]]; [thanh((R(p) * C_(t), cy + R(p) * S_(t), p), (R(q) * C_(t), cy + R(q) * S_(t), q), .05, .10, 'qh_ve2') for t in [2 * PI * j / 48 for j in range(48)] for p, q in zip(Z[::2], Z[2::2])]
    vanh((0, cy), R(33.2) - 1.5, R(33.2) + .25, 33.15, 33.5, 'qh_ve', n=n); lt(tron((0, cy), R(33.2) - 1.2, n), 32.4, 32.7, 'qh_ve2'); tien(0, cy, [(.16, 31.4), (.07, 45)], 'thep_t', 10); sao_co(.1, cy, 44.6, 7.5, -30)
def bui_xen_z(x, y, z, k):
    with khung(0, 0, 0, z): bui_xen(x, y, k)
def s_quoc_hoi():
    """Quảng trường Ba Đình: thảm cỏ chia ô, lối đi mảnh, đường trước mặt, cây thân cao sát nhà."""
    noi_nguoi(); import bieu_tuong as BT; BT.RONG['quoc_hoi'] = 112; lt(cn(-60, 60, -12, 114), -.3, .06, 'qh_san'); lt(cn(150, 196, -150, -105), -.3, .048, 'co'); os.environ.get('TRONG') == '1' and lt(cn(-130, 240, -200, -30), -.3, .03, 'co')
    for t, x, y, k in (('xa_cu', -20, -7, .75), ('nhan', -30, -7, .8), ('xa_cu', 18, -7, .7), ('nhan', 27, -7, .8), ('xa_cu', 36, -7.5, .85), ('nhan', 46, -7, .7), ('xa_cu', 57, 14, .8), ('nhan', 57, 28, .8), ('xa_cu', 57, 40, .85), ('nhan', 57, 62, .8), ('xa_cu', 57, 76, .8)): cay(t, x, y, k)
    co_dai(cn(152, 180, -134, -106), 2600, .10, .05)
DAT_MOI = dict(quoc_hoi=((261.7, 56.6), 245.0, 51.0))            # mặt trước quay về quảng trường Ba Đình (phía tây), đúng hướng nhìn của ảnh mẫu
CT_MOI['quoc_hoi'] = quoc_hoi; SAN_MOI['quoc_hoi'] = s_quoc_hoi; MAY_MOI['quoc_hoi'] = ((179.5, -132.5, 1.7), (41, 6, 18.0), 44, (16, 9), -72, ()); BAO_MOI['quoc_hoi'] = (56, 106); TROI_MOI['quoc_hoi'] = ('trua', -64)

# ---------------- người và nhịp sống theo câu chuyện từng ảnh
def _sg_thap_rua():
    Z = .55; _ng('hk06', -26.9, -73.15, (0, 2), Z); _ng('hk05', -26.15, -73.2, (0, 2), Z); _ng('hk08', -25.55, -73.45, (0, 2), Z)
def _sg_chua_cau():
    B = CCB; z = lambda x: 3.18 if abs(x) < 1.75 else 2.98
    for ma, x, y, g in (('hk04', -2.6, .62, (-3, -9)), ('hk01', -1.0, .75, 90), ('hk10', -.2, 1.0, 90), ('hk09', 1.3, .62, (0, -12)), ('hk03', 2.7, .8, 270)): _ng(ma, x, y, g, z(x) + .02)
    tum(-6.1, -7.6, 2, B, 1, (0, 1)); _ng('hk06', 6.5, -2.6, (0, -6), B); _ng('hk08', 5.9, -3.3, (0, -6), B); _ng('hk05', 6.3, -5.2, (5, 0), B); _ng('hk04', 5.9, -7.4, (0, 0), B)
def _sg_po_nagar():
    z = .02; tum(-13.2, -3.6, 3, z, 2, (-9, 6)); _ng('hk05', -8.6, -4.0, (-8.4, 0), z); _ng('hk10', -9.4, -4.3, (-8.4, 0), z); _ng('hk08', -9.0, -5.0, (-8.4, 0), z); tum(-1.4, -6.4, 4, z, 5); doan((4, -7), (.4, -3.2), 5, z, 3); _ng('hk06', -4.6, -5.2, (-3, 6), z); _ng('hk04', -5.4, -7.0, (-3, 6), z); tum(6.5, -5, 3, z, 4)
def _sg_mot_cot():
    z = .02 + MCB; _ng('hk05', 3.4, -7.3, (0, -6), z); _ng('hk08', 4.1, -7.7, (0, -6), z); _ng('hk10', 2.3, -7.7, (0, -6), z); _ng('hk04', -.2, -7.2, (0, 2), z); _ng('hk04', 10.6, 1.6, (0, 3), z); _ng('hk09', 10.8, 2.6, (0, 3), z); doan((-9.4, -4), (-9.4, 9), 5, z, 2); tum(3, 13.5, 3, z, 3)
def _sg_khue():
    z = .57; _ng('hk09', -.9, 1.4, (-.2, 1.9), z); _ng('hk03', -.2, 1.9, (-.9, 1.4), z); _ng('hk11', 1.3, 3.8, (0, 12), z); _ng('hk04', -1.25, -6.4, (0, 0), .04); _ng('hk06', -.9, -13.2, (0, 3), .04); _ng('hk07', -.25, -12.7, (0, 3), .04); doan((-3, 11), (6, 11), 6, .03, 1); tum(-6.5, 1.3, 2, .0, 2)
def _sg_ngo_mon():
    z = NMB; doan((-2.6, -14), (-1.0, 8), 10, z, 1, .5); doan((2.6, 6), (2.4, -17), 8, z, 3, .45); tum(.2, -8.6, 4, z, 2, (0, 12)); tum(7.4, 4.4, 4, z, 5); tum(-10.6, 4.8, 3, z, 6); tum(13.4, 5.5, 3, z, 7, (0, 12)); _ng('hk06', -2.9, -24.2, (0, 8), z); _ng('hk05', -2.2, -23.8, (0, 8), z); _ng('hk04', 2.6, -21.4, (0, 10), z); _ng('hk08', 1.0, -18.4, (0, 10), z); _ng('hk10', 1.7, -18.7, (0, 10), z); doan((-14, 2), (-5, 2), 5, z, 8)
    for x, y in ((-12, 3.0), (3, 14.0), (8.6, 14.0), (-7, 14.0)): _ng('hk09' if x < 0 else 'hk04', x, 2.6 if y < 10 else 12.0, (0, -20), z if y < 10 else z + 5.42)
def _sg_lang():
    doan((34, -7.0), (3.4, -6.6), 40, 0, 1, .34); doan((3.0, -6.0), (.6, -1.4), 6, 0, 5, .34); doan((-7, -13), (-26, -14), 8, 0, 3, .5); tum(-3.5, -14.5, 5, 0, 4, (0, 6)); tum(8.0, -16.5, 3, 0, 2, (0, 6)); tum(-14, -17, 4, 0, 7); _ng('hk06', 17.6, -18.0, (0, 4), 0); _ng('hk07', 18.3, -17.5, (0, 4), 0); _ng('hk05', 16.8, -18.2, (0, 4), 0)
def _sg_cot_co():
    z = 3.115; _ng('hk06', -15.2, 5.2, (0, 21), z); _ng('hk07', -14.5, 5.6, (0, 21), z); tum(-6.6, 4.2, 4, z, 2); doan((-16.6, 26), (-16.8, 9.5), 6, z, 4); doan((-3, 3.6), (14, 4.2), 7, z, 6); _ng('hk04', -11.2, 3.6, (-2, 21), z); [_ng(m, x, 9.35, (x - 3, -9), 6.83) for m, x in (('hk09', -4), ('hk03', -3.1), ('hk01', 6))]
def _sg_quoc_hoi():
    from xe_hai_banh import xe_ga, xe_so
    z = .06; doan((171, -121), (152, -101), 6, z, 1, .5); _ng('hk05', 166.6, -120.9, (43, 7), z); _ng('hk08', 165.9, -120.1, (43, 7), z); tum(158.5, -121.5, 4, z, 3); doan((130, -108), (150, -84), 7, z, 4, .5); tum(143, -92, 5, z, 5, (43, 7)); doan((20, -9), (48, -9), 8, .08, 2); tum(3, -10, 4, .08, 6); doan((56, 14), (56, 48), 6, .08, 7)
SONG_MOI.update(thap_rua=_sg_thap_rua, chua_cau=_sg_chua_cau, po_nagar=_sg_po_nagar, mot_cot=_sg_mot_cot, khue_van_cac=_sg_khue, ngo_mon=_sg_ngo_mon, lang_bac=_sg_lang, cot_co=_sg_cot_co, quoc_hoi=_sg_quoc_hoi)
NGUOI_MOI.update({k: [] for k in SONG_MOI}); NGUOI_MOI['khue_van_cac'] = [('y', .5, -10.2, (0, 4), .04), ('a', 1.15, -10.6, (.5, -10.2), .04)]; NGUOI_MOI['cot_co'] = [('t', -13.6, 4.9, (-14.4, 5.4), 3.115)]
NGUOI_MOI['lang_bac'] = [('c', 14.6, -12.6, (0, 0), 0), ('u', 15.4, -12.9, (0, 0), 0)]
