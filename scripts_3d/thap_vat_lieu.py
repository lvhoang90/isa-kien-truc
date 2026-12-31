# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Vật liệu mặt dựng tháp và nhà bối cảnh. Chỉ dùng nút thủ tục, không cần ảnh ngoài.
    import nen3d as K, thap_vat_lieu as VL
    K.moi(); VL.nap()                     # tạo và ghi mọi vật liệu vào K.M
    ... dựng khối bằng tên vật liệu: 'k_lam', 'k_bac', 'n_ong', 'nhom_anod' ...
    K.chot(); troi(...); VL.xong()        # gắn ô kính vào từng mặt, nối hướng nắng. Gọi SAU chot() và SAU khi đặt trời
Mặt nào chưa được gan_o() gắn ô thì vật liệu tự lùi về tọa độ thế giới + pháp tuyến, nên vẫn chạy trên hộp trơn."""
import os, bpy, math, random
from mathutils import Vector
import nen3d as K

# ---------------- viết nút bằng phép tính thường
class S:
    """Bọc một đầu nối (hoặc số) để cộng trừ nhân chia trực tiếp."""
    __slots__ = ('w', 'v')
    def __init__(s, w, v): s.w, s.v = w, v
    def __add__(a, b): return a.w.t('ADD', a, b)
    def __sub__(a, b): return a.w.t('SUBTRACT', a, b)
    def __mul__(a, b): return a.w.t('MULTIPLY', a, b)
    def __truediv__(a, b): return a.w.t('DIVIDE', a, b)
    def __rsub__(a, b): return a.w.t('SUBTRACT', b, a)
    def __rtruediv__(a, b): return a.w.t('DIVIDE', b, a)
    def __lt__(a, b): return a.w.t('LESS_THAN', a, b)
    def __gt__(a, b): return a.w.t('GREATER_THAN', a, b)
    def __pow__(a, b): return a.w.t('POWER', a, b)
    def __abs__(a): return a.w.t('ABSOLUTE', a)
    def __neg__(a): return a.w.t('MULTIPLY', a, -1)
    __radd__, __rmul__ = __add__, __mul__
class Nut:
    """Xưởng nút cho một cây nút (vật liệu)."""
    def __init__(s, cay): s.N, s.J, s.nho = cay.nodes, cay.links.new, {}
    def n(s, k, **q): r = s.N.new(k if k.startswith('Node') else 'ShaderNode' + k); [setattr(r, a, b) for a, b in q.items()]; return r
    def cam(s, v, o):
        if isinstance(v, S): s.J(v.v, o)
        elif isinstance(v, bpy.types.NodeSocket): s.J(v, o)
        elif isinstance(v, (tuple, list)): o.default_value = tuple(v)[:len(o.default_value)] if len(v) >= len(o.default_value) else (*v, 1)
        else: o.default_value = v
    def t(s, op, *a): r = s.n('Math', operation=op); [s.cam(q, r.inputs[i]) for i, q in enumerate(a)]; return S(s, r.outputs[0])
    def lon(s, a, b): return s.t('MAXIMUM', a, b)
    def be(s, a, b): return s.t('MINIMUM', a, b)
    def kep(s, a, lo=0., hi=1.): return s.be(s.lon(a, lo), hi)
    def san(s, a): return s.t('FLOOR', a)
    def le(s, a): return s.t('FRACT', a)
    def mu(s, a): return s.t('EXPONENT', a)
    def tron(s, f, a, b): return a + (b - a) * f if isinstance(a, S) or isinstance(b, S) or isinstance(f, S) else a + (b - a) * f
    def muot(s, v, a, b): r = s.n('MapRange', interpolation_type='SMOOTHSTEP'); s.cam(v, r.inputs[0]); s.cam(a, r.inputs[1]); s.cam(b, r.inputs[2]); return S(s, r.outputs[0])
    def v3(s, x, y=0., z=0.): r = s.n('CombineXYZ'); [s.cam(q, r.inputs[i]) for i, q in enumerate((x, y, z))]; return S(s, r.outputs[0])
    def tach(s, v): r = s.n('SeparateXYZ'); s.cam(v, r.inputs[0]); return [S(s, o) for o in r.outputs]
    def ve(s, op, a, b=None, ra=0, k=None):
        r = s.n('VectorMath', operation=op); s.cam(a, r.inputs[0]); b is not None and s.cam(b, r.inputs[1]); k is not None and s.cam(k, r.inputs['Scale']); return S(s, r.outputs[ra])
    def cham(s, a, b): return s.ve('DOT_PRODUCT', a, b, 'Value')
    def nhan(s, a, k): return s.ve('SCALE', a, k=k)
    def cong(s, a, b): return s.ve('ADD', a, b)
    def rd(s, *a):
        """Bốn số ngẫu nhiên 0..1 theo mã ô (tối đa ba thành phần)."""
        r = s.n('TexWhiteNoise'); s.cam(s.v3(*a), r.inputs[0]); q = s.n('SeparateColor'); s.J(r.outputs[1], q.inputs[0]); return [S(s, o) for o in (r.outputs[0], *q.outputs[:3])]
    def nh(s, vec, co=1., ct=3, nham=.55): r = s.n('TexNoise'); s.cam(vec, r.inputs['Vector']); r.inputs['Scale'].default_value = co; r.inputs['Detail'].default_value = ct; r.inputs['Roughness'].default_value = nham; return S(s, r.outputs[0])
    def pha(s, f, a, b, kieu='MIX'): r = s.n('Mix', data_type='RGBA', blend_type=kieu); s.cam(f, r.inputs[0]); s.cam(a, r.inputs[6]); s.cam(b, r.inputs[7]); return S(s, r.outputs[2])
    def dam(s, a, k): return s.nhan(a, k)
    def bang(s, f, mau, nhay=True):
        """Bảng màu: chọn một trong các màu theo f 0..1. nhay=False thì chuyển dần."""
        r = s.n('ValToRGB'); s.cam(f, r.inputs[0]); q = r.color_ramp; q.interpolation = 'CONSTANT' if nhay else 'LINEAR'; e = q.elements
        while len(e) < len(mau): e.new(.5)
        for i, c in enumerate(mau): e[i].position = i / (len(mau) if nhay else max(1, len(mau) - 1)); e[i].color = (*c, 1)
        return S(s, r.outputs[0])

def _moi(ten, **co):
    m = bpy.data.materials.new(ten); m.use_nodes = True; m.node_tree.nodes.clear(); m['be_mat'] = 'khong'; m['da_nang'] = 1; [m.__setitem__(k, v) for k, v in co.items()]; K.M[ten] = m; return m, Nut(m.node_tree)
class Mat(dict): __getattr__ = dict.__getitem__
def _toa_do(s, w, h):
    """Hệ tọa độ trên mặt đứng: u đếm ô ngang, v đếm tầng, pw/hg là cỡ ô thật (m), hướng nhìn và hướng nắng theo mặt."""
    g = s.n('NewGeometry'); P, Nm, I = (S(s, g.outputs[k]) for k in ('Position', 'True Normal', 'Incoming')); px, py, pz = s.tach(P); nx, ny, nz = s.tach(Nm)
    d = s.lon((nx * nx + ny * ny) ** .5, 1e-4); T = s.v3(-ny / d, nx / d, 0.); B = s.ve('CROSS_PRODUCT', Nm, T)
    a1, a2 = s.n('Attribute', attribute_name='vlt_o'), s.n('Attribute', attribute_name='vlt_c'); au, av, af = s.tach(S(s, a1.outputs['Vector'])); bw, bh, bs = s.tach(S(s, a2.outputs['Vector'])); co = af > .5; tr = lambda a, b: s.tron(co, a, b)
    x = s.cham(P, T); hs = s.san(nx * 5.3 + 50.) + s.san(ny * 7.7 + 50.) * 13.
    na = s.n('Combine' + 'XYZ'); na.name = na.label = 'huong_nang'; na.inputs[0].default_value, na.inputs[1].default_value, na.inputs[2].default_value = .5, -.6, .6; L = S(s, na.outputs[0]); ln = s.cham(L, Nm); lk = s.lon(ln, .08)
    vn = s.lon(s.cham(I, Nm), .04)
    return Mat(co=co, P=P, Nm=Nm, I=I, T=T, B=B, x=x, z=pz, pz=pz, u=tr(x / w, au), v=tr(pz / h, av), pw=tr(w, bw), hg=tr(h, bh), hs=tr(hs, bs), dung=abs(nz) < .6, dx=-s.cham(I, T) / vn, dy=-s.cham(I, B) / vn, nx=s.cham(L, T) / lk, ny=s.cham(L, B) / lk, ln=ln, rieng=S(s, g.outputs['Random Per Island']), xa=S(s, s.n('CameraData').outputs['View Distance']))
def _den(s, he=1.):
    """Nút số 'len_den': bau_troi.bat_den() vặn theo độ tối của trời."""
    e = s.n('Value'); e.name = 'len_den'; e.outputs[0].default_value = 0; return S(s, e.outputs[0]) * he
def _ra(s, sh): o = s.n('OutputMaterial'); s.J(sh.outputs[0], o.inputs[0])
def _tron_sh(s, f, a, b): r = s.n('MixShader'); s.cam(f, r.inputs[0]); s.J(a.outputs[0], r.inputs[1]); s.J(b.outputs[0], r.inputs[2]); return r
def _cong_sh(s, a, b): r = s.n('AddShader'); s.J(a.outputs[0], r.inputs[0]); s.J(b.outputs[0], r.inputs[1]); return r

# ---------------- kính tháp
# tông: màu soi khi nhìn thẳng, màu nhìn xuyên, hệ số phản xạ khi nhìn thẳng (kính phủ thường 0,14 đến 0,34)
TONG = dict(lam=((.50, .74, 1.0), (.34, .50, .60), .25), lam_dam=((.46, .66, .88), (.26, .38, .46), .20), luc_xam=((.66, .90, .86), (.42, .56, .52), .22), bac=((.88, .95, 1.0), (.50, .56, .58), .31), trung_tinh=((.84, .92, .96), (.46, .52, .54), .18), trong=((.95, 1., .99), (.78, .84, .82), .10))
# kiểu phòng: tỷ lệ phòng sáng, độ dao động theo tầng, dải màu đèn, độ sáng, nhịp ô mỗi phòng, chiều sâu phòng
BUONG = dict(van_phong=(.46, .95, ((1, .66, .36), (1, .78, .52), (1, .88, .70), (.94, .97, 1)), 1.0, 4, 8.), can_ho=(.40, .25, ((1, .52, .22), (1, .66, .36), (1, .82, .60), (.80, .90, 1)), .85, 3, 4.5), khach_san=(.42, .35, ((1, .55, .25), (1, .62, .32), (1, .70, .42)), .75, 3, 5.))
def kinh_thap(ten, tong='lam', buong='van_phong', w=1.5, h=4., phan=None, nghieng=.22, goi=.20, ban=.35, khung=0, mau_khung=(.42, .44, .46), dai=0, he_so=1., ty_le=None):
    """Kính hộp phủ phản quang trên một mặt duy nhất, sau kính có phòng giả theo hướng nhìn.
    tong, buong: khóa trong TONG, BUONG (tong cũng nhận bộ ba màu soi, màu xuyên, phản xạ). w, h: cỡ ô, tầng khi mặt chưa gắn ô.
    nghieng, goi: độ lệch từng tấm và độ cong gối (độ góc). ban: bụi. khung: bề rộng nan đứng vẽ sẵn (m), dai: phần dải spandrel vẽ sẵn (m)."""
    ms, mt, r0 = TONG[tong] if isinstance(tong, str) else tong; r0 = phan or r0; sang, theo_tang, mden, md, nhip, sau = BUONG[buong]; sang = ty_le or sang
    m, s = _moi(ten, len_kinh=1, len_den=1, he_so=he_so, vlt='kinh', vlt_w=w, vlt_h=h); c = _toa_do(s, w, h); i, j = s.san(c.u + .001), s.san(c.v + .001); fx, fy = s.le(c.u + .001), s.le(c.v + .001)
    r1, r2, r3, r4 = s.rd(i, j, c.hs)
    # tấm kính: nghiêng riêng, phồng gối nhẹ, gợn cán rất nhỏ
    do = math.pi / 180; gx = (r1 - .5) * (2 * nghieng * do) + (fx - .5) * (r3 - .3) * (4 * goi * do); gy = (r2 - .5) * (2 * nghieng * do) + (fy - .5) * (r4 - .3) * (4 * goi * do)
    gon = s.nh(s.v3(c.x * .35, c.z * 1.1, c.hs), 1., 1) - .5; gy = gy + gon * (.25 * do); Np = s.ve('NORMALIZE', s.cong(c.Nm, s.cong(s.nhan(c.T, gx), s.nhan(c.B, gy))))
    f_ = s.n('Fresnel'); n_ = (1 + r0 ** .5) / (1 - r0 ** .5); f_.inputs[0].default_value = n_; s.cam(Np, f_.inputs[1]); F = S(s, f_.outputs[0])      # Fresnel điện môi, chiết suất quy đổi từ độ phản xạ lớp phủ
    # phòng giả: bắn tia nhìn vào hộp phòng
    rt, *_ = s.rd(j, c.hs, 3.); uu = c.u + s.san(rt * nhip); ph = s.san(uu / nhip + .0005); W = c.pw * nhip; X = (uu / nhip - ph) * W; H = c.hg; Y = fy * H; a, b_, e_, k_ = s.rd(ph, j, c.hs + 7.)
    vx = s.n('Math', operation='MULTIPLY_ADD'); s.cam(c.dx, vx.inputs[0]); vx.inputs[1].default_value = 1; vx.inputs[2].default_value = 1e-4; dx = S(s, vx.outputs[0]); dy = c.dy + 1e-4
    tx = s.lon((W - X) / dx, -X / dx); ty = s.lon((H - Y) / dy, (-.45 - Y) / dy); tw = s.be(tx, ty); t = s.be(tw, sau); hx, hy = X + dx * t, Y + dy * t
    la_sau = tw > sau; la_ngang = (ty < tx) * (1 - la_sau); tran = la_ngang * (dy > 0.); nen = la_ngang * (dy < 0.); gan = s.muot(c.xa, 900., 250.)
    mt_ = s.bang(e_, [(.62, .60, .56), (.40, .36, .30), (.55, .57, .58), (.30, .22, .15), (.66, .64, .60), (.24, .28, .33)]); tuong = s.dam(mt_, .55 + .45 * la_sau); den_o = (abs(s.le(t / 2.4) - .5) < .09) * (abs(s.le(hx / 1.5) - .5) < .40) * tran if buong == 'van_phong' else 0.
    mau = s.pha(tran, tuong, (.70, .70, .68)); mau = s.pha(nen, mau, (.16, .145, .13))
    td = 1.3 + 1.2 * b_; qx = X + dx * td; qy = Y + dy * td; dr, dh, *_ = s.rd(s.san(qx / .85), ph, j + c.hs); do_ = (td < t) * (dr < .62) * (qy < .15 + .85 * dh)      # bàn ghế, tủ in bóng
    mau = s.pha(do_, mau, (.05, .05, .055)); sau_ = s.tron(do_, t, td); toi = s.mu(-sau_ / 3.6)
    # rèm: treo sau kính 12 cm
    cx, cy = X + dx * .12, Y + dy * .12; o_ = s.san(cx / c.pw); f1, f2, f3, _ = s.rd(o_ + ph * nhip, j, c.hs + 11.)
    if buong == 'van_phong':      # rèm cuốn: cả phòng thường kéo gần bằng nhau, vài ô lệch
        keo = s.kep(s.kep((a - .58) * 1.9) * .85 + (f1 > .84) * (f2 - .2) * .8); rem = cy > H * (1 - keo); vai = s.nhan(s.v3(.60, .59, .56), .75 + .25 * k_)
    else:                         # rèm vải hai bên, có nếp
        kin = s.kep((a - .30) * (1.5 if buong == 'can_ho' else 1.25)); g_ = abs(cx / W - .5) * 2; rem = g_ > 1 - kin; nep = .80 + .20 * s.t('SINE', cx * 38. + s.t('SINE', cx * 9.) * 2.) * gan
        vai = s.nhan(s.bang(k_, [(.74, .71, .65), (.64, .58, .48), (.50, .50, .50), (.78, .77, .74), (.42, .32, .24), (.36, .42, .46)] if buong == 'can_ho' else [(.76, .72, .64), (.70, .66, .58)]), nep)
    rem = rem * 1.
    ro = s.muot(c.xa, 900., 160.); trong_ = s.nhan(mau, .06 + .24 * toi); nen_ = s.ve('MULTIPLY', s.pha(rem * (.35 + .65 * ro), trong_, s.nhan(vai, .30 if buong == 'van_phong' else .20)), mt)      # nắng qua kính hai lượt nên rèm chỉ còn sáng mờ; ra xa hòa bớt
    # đèn trong nhà: phòng sáng phòng tối, có tầng làm khuya, có tầng về hết
    t1, t2, t3, _ = s.rd(j, c.hs * (0. if theo_tang > .8 else 1.), 21.); co_den = b_ < s.kep(sang * (1 - theo_tang) + sang * theo_tang * (.15 + 1.9 * t1 * t1 + .5 * (t2 > .8))); muc = .10 + 1.35 * e_ * e_ * (.45 + .55 * a) ; md_ = s.bang(s.kep(k_ * .75 + t3 * .25, 0., .999), mden, False)
    hat = .55 + .45 * s.kep(hy / H); sg = s.nhan(mau, hat * s.mu(-sau_ / 14.)); 
    if buong == 'van_phong': sg = s.pha(den_o, sg, (5.5, 5.5, 5.5))
    else: lx, ly, lz = hx - W * (.22 + .56 * k_), hy - H * .52, t - sau * .8; ld = lx * lx + ly * ly * 1.4 + lz * lz * .5; sg = s.nhan(sg, .30 + 2.6 * s.mu(-ld * .42) + 7. * s.mu(-ld * 14.))      # đèn cây, đèn bàn: một vùng sáng, góc phòng tối
    # người sau ô cửa: tấm người trong suốt dựng cách kính 1,1 đến 2,6 m, phòng sáng đèn mới thấy
    vp = buong == 'van_phong'; n1, n2, _n = s.tach(c.Nm); hn = s.san(n1 * 40. + 50.) + s.san(n2 * 40. + 50.) * 13.; tn = 1.1 + 1.5 * t1; nx_, ny_ = c.x + hn * 1.37 + j * .73 + dx * tn, Y + dy * tn; ck = s.san(nx_ / 2.); g1, g2, g3, _ = s.rd(ck, j, hn + 31.); o1 = s.san(g2 * (7.999 if vp else 3.999)); hg_ = (o1 > 3.5) * 1. if vp else 1.; cot_ = (o1 - 4. * hg_) if vp else o1
    an = s.n('TexImage', extension='CLIP'); an.image = bpy.data.images.load(os.path.join(K.GOC, '..', 'assets', 'thap', 'nguoi_o_cua.png'), check_existing=True); s.cam(s.v3((s.le(nx_ / 2.) + cot_) / 4., (s.kep(ny_ / 2., .002, .998) + (1. - hg_ if vp else 0.)) / 2.), an.inputs[0])
    co_ng = S(s, an.outputs[1]) * (g1 < (.62 if vp else .30)) * (tn < t) * (ny_ > 0.) * (ny_ < 2.); sg = s.pha(co_ng, sg, s.nhan(S(s, an.outputs[0]), 1.15))
    sg = s.pha(rem, sg, s.nhan(vai, .42 * (.6 + .4 * s.kep(cy / H)))); E = s.ve('MULTIPLY', s.ve('MULTIPLY', sg, md_), s.nhan(s.v3(*[q ** .35 for q in mt]), .95))
    le_ = co_den * muc * (md * 1.5) * _den(s)
    # bụi và vệt nước chảy dưới mép tấm trên
    bu = s.nh(s.v3(c.x * 1.7, c.z * .10, c.hs), 1., 4); lo = s.nh(c.P, .035, 2); bui = s.kep(.015 + s.muot(bu, .52, .80) * .10 * (.4 + .6 * fy) + s.muot(lo, .45, .75) * .035) * ban
    df = s.n('BsdfDiffuse'); s.cam(s.pha(bui, nen_, (.46, .44, .40)), df.inputs[0]); xg = -.70 * (1 - rem) * (1 - nen) - 1.6 * tran * (1 - rem); s.cam(s.ve('NORMALIZE', s.cong(c.Nm, s.v3(0., 0., xg))), df.inputs['Normal']);      # trần, tường trong không ăn nắng thẳng từ trên, chỉ nhận sáng hắt lên
    em = s.n('Emission'); s.cam(E, em.inputs[0]); s.cam(le_, em.inputs[1]); trong = _cong_sh(s, df, em)
    gl = s.n('BsdfGlossy'); xien = s.kep((F - r0) / (1 - r0)); s.cam(s.nhan(s.pha(xien, ms, (1, 1, 1)), .94 + .06 * r3), gl.inputs[0]); s.cam(.012 + bui * .5, gl.inputs[1]); s.cam(Np, gl.inputs['Normal']); x = _tron_sh(s, F * (1 - bui) * (1 + (r2 - .5) * .07), trong, gl)
    if khung or dai:
        la = s.lon((abs(fx - .5) * c.pw > c.pw * .5 - khung / 2) * 1., (fy * c.hg < dai) * 1.); la = s.lon(la, 1 - c.dung); p = s.n('BsdfPrincipled'); s.cam(s.nhan(s.v3(*mau_khung), (.80 + .30 * c.rieng) * (.85 + .15 * s.muot(bu, .7, .4))), p.inputs['Base Color']); p.inputs['Metallic'].default_value = .35; p.inputs['Roughness'].default_value = .42; x = _tron_sh(s, la, x, p)
    _ra(s, x); return m

# ---------------- kim loại, đá, bê tông
def _ran(ten, mau, nham, kim, o=(1.5, 4.), lech=.06, vet=.25, hat=0, xuoc=None, son=0., song=0.):
    """Khung chung cho vật liệu đặc: sai sắc từng tấm, vệt mưa, xước hoặc hạt."""
    m, s = _moi(ten, vlt='dac', vlt_w=o[0], vlt_h=o[1]); c = _toa_do(s, *o); p = s.n('BsdfPrincipled'); i = p.inputs; a, b, *_ = s.rd(s.san(c.x / o[0]), s.san(c.z / o[1]), c.hs); v = s.nh(s.v3(c.x * 1.3, c.z * .09, c.hs), 1., 4); lo = s.nh(c.P, .4, 4); k = (1 - lech + 2 * lech * a) * (.94 + .12 * lo) * (1 - vet * s.muot(v, .50, .78)); mg = s.nhan(s.v3(*mau), k); nh_ = nham + (lo - .5) * .10 + (b - .5) * .04
    gan = s.muot(c.xa, 160., 30.); Nm = c.Nm
    if hat:      # granite: tinh thể sáng, xám, đen; ra xa hòa về màu nền
        t = s.n('TexVoronoi'); s.cam(c.P, t.inputs['Vector']); t.inputs['Scale'].default_value = hat; q = s.n('SeparateColor'); s.J(t.outputs['Color'], q.inputs[0]); mg = s.pha(gan * .8, mg, s.ve('MULTIPLY', mg, s.bang(S(s, q.outputs[0]), [(.35, .34, .34), (1.05, 1.02, .98), (.80, .78, .77), (1.45, 1.42, 1.36), (1., .93, .86)]))); mach = s.lon(1 * (s.le(c.x / o[0]) < .012 / o[0]), 1 * (s.le(c.z / o[1]) < .012 / o[1])); mg = s.pha(mach * s.muot(c.xa, 300., 60.), mg, (.05, .05, .05)); nh_ = nh_ + S(s, q.outputs[1]) * .12
    if xuoc: r = s.nh(s.v3(c.x * xuoc[0], c.z * xuoc[1], 0.), 1., 3); nh_ = nh_ + (r - .5) * .16 * gan; i['Anisotropic'].default_value = .55; q = s.n('Bump'); s.cam(r, q.inputs['Height']); q.inputs['Distance'].default_value = .0004; s.cam(gan * .30, q.inputs['Strength']); s.J(q.outputs[0], i['Normal'])
    if song:     # lam kim loại: nan ngang bước song (m), tự có bóng khe
        z = s.le((c.z + 0.) / song); ng = s.muot(c.xa, 900. * song, 260. * song); bong = s.tron(ng, .62, s.muot(z, .02, .55)); mg = s.nhan(mg, .22 + .92 * bong); Nm = s.ve('NORMALIZE', s.cong(c.Nm, s.nhan(c.B, (z - .35) * .9 * ng))); s.cam(Nm, i['Normal'])
    s.cam(mg, i['Base Color']); s.cam(s.kep(nh_, .05, 1.), i['Roughness']); i['Metallic'].default_value = kim; i['Coat Weight'].default_value = son; i['Coat Roughness'].default_value = .12; _ra(s, p); return m
def spandrel(ten='spandrel', mau=(.055, .075, .095), nham=.13): return _ran(ten, mau, nham, 0, (1.5, 4.), .12, .15, son=.8)
def nhom_anod(ten='nhom_anod', mau=(.52, .535, .55), nham=.34): return _ran(ten, mau, nham, .92, (1.5, 4.), .05, .18, xuoc=(60., 1.5))
def inox_xuoc(ten='inox_xuoc', mau=(.60, .61, .62), nham=.27): return _ran(ten, mau, nham, 1., (1.2, 3.), .04, .10, xuoc=(140., 1.2))
def granite(ten='granite', mau=(.40, .375, .345), nham=.42, tam=(1.2, .8)): return _ran(ten, mau, nham, 0, tam, .09, .22, hat=70.)
def be_tong_son(ten='be_tong_son', mau=(.40, .39, .365), nham=.80): return _ran(ten, mau, nham, 0, (6., 3.6), .03, .42)
def lam_kim_loai(ten='lam_kim_loai', mau=(.46, .47, .48), buoc=.18): return _ran(ten, mau, .38, .8, (3., 4.), .05, .15, song=buoc)

# ---------------- mặt đứng nhà phố, chung cư, cao ốc bối cảnh
SON = [(.72, .66, .52), (.62, .70, .70), (.78, .76, .70), (.66, .45, .30), (.50, .60, .52), (.74, .58, .52), (.80, .72, .42), (.46, .54, .62), (.76, .75, .73), (.60, .56, .50), (.70, .62, .66), (.38, .50, .50)]
# w, h: bước gian, tầng (m); ow: bề rộng ô (m, <=0 là trừ hai bên); z: đáy, đỉnh ô; d: thụt sâu; lan: lan can; moc: gờ sàn nhô; ban: ố; lo: gộp màu theo lô; tret: tầng trệt cửa cuốn
KIEU = dict(
    n_ong=dict(w=4.2, h=3.5, ow=-.5, z=(.12, 2.75), d=1.05, lan='sat', moc=.35, ban=.75, lo=1, mau=SON, tret=1, sang=.45, mu=.35, cay=.45),
    n_ong_cu=dict(w=3.9, h=3.4, ow=-.9, z=(.15, 2.6), d=.75, lan='long', moc=.25, ban=1.25, lo=1, mau=[(.70, .56, .28), (.58, .60, .50), (.66, .60, .48), (.44, .52, .50), (.62, .48, .36), (.62, .62, .58)], tret=1, sang=.40, mu=.45, cay=.6),
    n_pho=dict(w=3.3, h=3.4, ow=1.5, z=(.85, 2.55), d=.16, lan=None, moc=.10, ban=.85, lo=0, mau=SON, tret=1, sang=.30, mu=.55, cay=0),
    n_tap_the=dict(w=3.4, h=3.2, ow=-.25, z=(.1, 2.75), d=1.2, lan='long', moc=.18, ban=1.35, lo=0, mau=[(.68, .55, .26), (.60, .56, .46), (.52, .55, .50), (.64, .47, .32)], tret=1, sang=.42, mu=0, cay=.5),
    n_chung_cu=dict(w=6.4, h=3.3, ow=3.4, z=(.08, 2.85), d=1.45, lan='kinh', moc=.12, ban=.45, lo=0, mau=[(.74, .73, .70), (.64, .61, .56), (.50, .52, .54), (.76, .70, .60), (.58, .50, .43)], tret=0, sang=.38, mu=0, cay=.35, phu=1),
    n_van_phong=dict(w=3.6, h=3.8, ow=-.02, z=(1.15, 3.05), d=.22, lan=None, moc=.16, ban=.55, lo=0, mau=[(.60, .59, .56), (.44, .43, .41), (.66, .60, .52), (.34, .36, .38)], tret=0, sang=.36, mu=0, cay=0, nan=2),
    n_phap=dict(w=3.6, h=4.3, ow=1.35, z=(.55, 3.15), d=.32, lan=None, moc=.32, ban=.80, lo=0, mau=[(.78, .58, .24), (.76, .62, .34), (.80, .74, .60), (.72, .50, .22)], tret=0, sang=.35, mu=0, cay=0, chop=[(.055, .16, .11), (.09, .15, .12), (.16, .10, .06)], vom=1, tru=.42),
    n_khach_san=dict(w=3.9, h=3.4, ow=2.2, z=(.55, 2.75), d=.30, lan=None, moc=.05, ban=.40, lo=0, mau=[(.72, .68, .60), (.50, .40, .33), (.66, .66, .65), (.40, .42, .45)], tret=0, sang=.42, mu=0, cay=0, tru=.5, nan=2))
def mat_dung(ten, **q):
    """Mặt đứng nhà bằng một vật liệu: ô cửa và lô gia thụt sâu theo hướng nhìn, bóng nắng trong hốc, gờ sàn đổ bóng, lan can, rèm, đồ phơi, vệt ố."""
    q = Mat({**dict(tru=0, chop=None, vom=0, nan=1, phu=0), **q}); m, s = _moi(ten, tuong_cua=1, vlt='nha', vlt_w=q.w, vlt_h=q.h, vlt_mu=float(q.mu)); c = _toa_do(s, q.w, q.h); i, j = s.san(c.u + .001), s.san(c.v + .001); fx, fy = s.le(c.u + .001), s.le(c.v + .001); R = c.rieng * 97.
    # mỗi lô (nhà ống) hoặc mỗi nhà một màu, một độ bẩn riêng
    lo = i * (c.hs < 100.) if q.lo else 0.; r1, r2, r3, r4 = s.rd(lo, R, 1. if not q.lo else c.hs); a1, a2, a3, a4 = s.rd(i, j, R + c.hs); X = (fx - .5) * c.pw; Z = fy * c.hg; ow = c.pw * .5 + q.ow * .5 if q.ow <= 0 else s.be(q.ow * .5, c.pw * .42); ow = ow * (1 - .12 * r3) if q.lo else ow; z0, z1 = q.z; z1 = s.be(z1, c.hg - .22)
    tret = (c.v < 1.) * (1. if q.tret else 0.); bit = s.lon((c.hs > 100.) * 1., (s.rd(c.hs, R, 5.)[0] < q.mu) * (1 - c.co)) if q.mu else 0.      # tường hồi nhà ống: gần như bít kín
    if q.vom:
        zt = lambda x: z1 - (ow - s.be(ow, (s.lon(ow * ow * 1.35 - x * x, 0.)) ** .5)) * .9
        trong = lambda x, z: (abs(x) < ow) * (z > z0) * (z < zt(x))
    else: trong = lambda x, z: (abs(x) < ow) * (z > z0) * (z < z1)
    o = trong(X, Z) * c.dung
    if q.mu: nho = (abs(X) < .45) * (Z > 1.3) * (Z < 2.2) * (a1 < .35) * c.dung; o = s.tron(bit, o, nho); d = s.tron(bit, q.d, .12)
    else: d = q.d
    X2, Z2 = X + c.dx * d, Z + c.dy * d; if_ = trong(X2, Z2); if_ = s.tron(bit, if_, (abs(X2) < .45) * (Z2 > 1.3) * (Z2 < 2.2)) if q.mu else if_; day = o * if_; ma = o * (1 - if_)      # đáy hốc, má hốc
    Xs, Zs = X2 + c.nx * d, Z2 + c.ny * d; nang = trong(Xs, Zs); nang = s.tron(c.ln > .02, 1., nang); bong_o = s.tron(nang, .34, 1.) * s.tron(s.kep((z1 - Z2) / 2.2), .55, 1.) if q.d > .5 else s.tron(nang, .45, 1.)
    # tường: sơn phai, loang, vệt nước từ gờ mái và bậu cửa, chân tường ẩm
    son = s.bang(r1, [tuple(.47 * max(0, sum(c_) / 3 + (v_ - sum(c_) / 3) * 1.45) ** 1.12 for v_ in c_) for c_ in q.mau]); lg = s.nh(c.P, .22, 4); son = s.nhan(s.pha(.05 + .20 * r2, son, (.40, .385, .35)), .86 + .26 * lg); vet = s.nh(s.v3(c.x * 1.6 + R, c.z * .13, c.hs), 1., 5, .62); tren = 1 - s.muot(c.hg * (1 - fy), 0., 1.8); duoi = s.muot(z0 - Z, 1.1, 0.) * (abs(X) < ow + .1) * (Z < z0)
    o_v = s.kep(s.muot(vet, .43, .70) * (.36 + .85 * tren + .8 * duoi) + s.muot(c.pz, 2.2, 0.) * .30 * lg) * (q.ban * (.45 + .75 * r4)); son = s.pha(s.kep(o_v, 0., .85), son, s.ve('MULTIPLY', son, (.30, .285, .25)))
    if q.mu: son = s.pha(bit * (.25 + .6 * r3), son, s.nhan(s.v3(.27, .26, .24), .8 + .4 * lg))      # tường hồi trát xi măng, ít khi sơn
    if q.tru: la_tru = (c.pw * .5 - abs(X) < q.tru * .5) * 1.; son = s.nhan(son, 1 + .10 * la_tru - .22 * (abs(c.pw * .5 - abs(X) - q.tru * .5 - .05) < .05))
    go_ = (c.hg - Z < .20) * 1.; son = s.nhan(son, 1 + .14 * go_); bg = (c.hg - .2 - Z > 0.) * (c.hg - .2 - Z < s.be(q.moc * s.be(c.ny, 6.), .9) * (1 - .8 * bit)) * (c.ln > .02) * (c.ny > 0.); son = s.nhan(son, 1 - .55 * bg - .16 * (1 - go_) * s.muot(c.hg - .2 - Z, .35, 0.))      # gờ sàn hắt bóng xuống
    if q.chop:      # cửa chớp gỗ mở hai bên
        cc = (abs(X) > ow) * (abs(X) < ow * 1.85) * (Z > z0) * (Z < z1 - .25) * c.dung; la = .72 + .28 * s.tron(s.muot(c.xa, 220., 60.), .5, s.le(Z / .09)); son = s.pha(cc, son, s.nhan(s.bang(r2, q.chop), la * (.8 + .4 * a2)))
    # đáy hốc: khung cửa, kính, rèm, tường trong lô gia
    nua = ow / q.nan if q.nan > 1 else ow; xk = s.t('PINGPONG', X2 + 50 * q.w, nua); vien = s.lon((s.be(xk, 99.) < .045) * 1., s.lon((abs(X2) > ow - .07) * 1., s.lon((Z2 < z0 + .07) * 1., (Z2 > z1 - .07) * 1.)))
    ktr = s.lon(vien, (abs(X2) > ow * (.62 + .3 * a3)) * (1. if q.d > .5 and not q.nan > 1 else 0.)); kinh = day * (1 - ktr); re = (a2 < .55) * ((Z2 - z0) / (z1 - z0) > 1 - a3 * .95); vai = s.bang(a4, [(.62, .58, .50), (.42, .40, .36), (.70, .68, .64), (.34, .24, .17), (.30, .38, .42), (.56, .36, .22)]); rk = s.pha(re * 1., (.030, .036, .042), s.nhan(vai, .55))
    trg = s.nhan(son, bong_o * .82); mday = s.pha(kinh, trg, rk); khg = s.bang(r3, [(.70, .70, .68), (.12, .11, .10), (.34, .22, .13), (.50, .52, .53)]); mday = s.pha(day * vien, mday, s.nhan(khg, bong_o)); mma = s.nhan(son, .46 * s.tron((Z2 > z1) * 1., 1., .62)); mg = s.pha(o, son, s.pha(day, mma, mday))
    # đồ phơi, cây ở lan can: nằm giữa hốc
    if q.cay:
        dg = d * .35; X3, Z3 = X + c.dx * dg, Z + c.dy * dg; p1, p2, p3, _ = s.rd(s.san(X3 / .42), i + 31., j + R); ao = o * (a4 < q.cay * .55) * (p1 < .6) * (Z3 < z1 - .35) * (Z3 > z1 - .75 - .7 * p2) * (abs(X3) < ow - .1) * (abs(s.le(X3 / .42) - .5) < .40); mg = s.pha(ao, mg, s.nhan(s.bang(p3, [(.52, .52, .50), (.34, .10, .08), (.12, .17, .28), (.50, .42, .26), (.14, .14, .15), (.26, .34, .30), (.48, .47, .46), (.46, .32, .33)]), .65)); kinh = kinh * (1 - ao)
        la_ = s.nh(s.v3(c.x * 3.2, c.z * 3.2, R), 1., 4); cay = o * (a1 < q.cay * .8) * (Z < z0 + 1.0 + .75 * la_) * (Z > z0 + .55) * (la_ > .50); mg = s.pha(cay, mg, s.nhan(s.v3(.10, .19, .045), .35 + la_)); kinh = kinh * (1 - cay)
    if q.lan:       # lan can mặt ngoài; ra xa chuyển thành độ phủ trung bình để khỏi rối hạt
        g_ = s.muot(c.xa, 170., 45.); ln_ = o * (Z < z0 + 1.02); tay = o * (abs(Z - z0 - 1.0) < .035)
        if q.lan == 'kinh': mg = s.pha(ln_ * .45, mg, (.20, .27, .28)); mg = s.pha(tay, mg, (.55, .56, .57)); kinh = s.lon(kinh * (1 - ln_), ln_ * .7)
        else:
            th = s.tron(g_, .22, (abs(s.le(X / .13) - .5) > .39) * 1.); th = s.lon(th * ln_, tay); th = s.lon(th, o * (a3 < .55) * s.tron(g_, .16, s.lon((abs(s.le(X / .16) - .5) > .42) * 1., (abs(s.le(Z / .45) - .5) > .46) * 1.))) if q.lan == 'long' else th; dac = (r2 < .35) * ln_ if q.lan == 'sat' else (r2 < .6) * ln_; mg = s.pha(th, mg, s.bang(a3, [(.10, .10, .10), (.42, .43, .43), (.10, .16, .13), (.26, .13, .07)])); mg = s.pha(dac, mg, s.nhan(son, .95)); kinh = kinh * (1 - s.lon(th, dac))
    if q.phu:       # gian phụ của chung cư: cửa sổ nhỏ và hộp máy lạnh hai bên lô gia
        xp = c.pw * .5 - abs(X); cs = (abs(xp - .62) < .42) * (Z > .95) * (Z < 2.45) * c.dung * (1 - o); mg = s.pha(cs, mg, s.pha((a3 < .4) * 1., (.035, .042, .05), (.36, .34, .30))); kinh = s.lon(kinh, cs)
    if q.tret:      # tầng trệt buôn bán: cửa cuốn, cửa mở tối, mái hiên bạt màu
        w_ = (abs(X) < c.pw * .5 - .22) * c.dung * tret * (1 - bit); cu = w_ * (Z < 2.75); bat = w_ * (Z > 2.75) * (Z < 3.25); mc = s.pha((a1 < .45) * 1., (.028, .025, .022), s.nhan(s.bang(a2, [(.42, .43, .44), (.26, .33, .42), (.50, .48, .42), (.20, .30, .25)]), .72 + .28 * s.tron(s.muot(c.xa, 160., 40.), .5, s.le(Z / .11)))); mg = s.pha(cu, mg, mc); mg = s.pha(bat, mg, s.bang(a3, [(.42, .06, .05), (.05, .15, .32), (.52, .34, .07), (.08, .24, .14), (.60, .58, .53), (.18, .18, .20)])); kinh = kinh * (1 - s.lon(cu, bat)); hg_, hk_, *_ = s.rd(s.san(X / .55 + 50.), s.san(Z / .5), i + R); tr_den = cu * (a1 > .45) * (.30 + .75 * s.kep(Z / 2.6) ** 2.) * (1 - .75 * hg_ * (Z < 1.1 + 1.1 * s.rd(s.san(X / 1.1 + 50.), i, R)[0]))      # kệ hàng, đồ đạc trong quán
    else: tr_den = 0.
    mg = s.pha(o * (1 - s.muot(c.xa, 1000., 220.)) * .7, mg, s.nhan(son, .36))      # nhìn xa: ô cửa hòa dần về một độ đậm, khỏi lấm tấm
    p = s.n('BsdfPrincipled'); b = p.inputs; s.cam(mg, b['Base Color']); s.cam(s.tron(kinh, .84, .05), b['Roughness']); s.cam(s.tron(kinh, 1.42, 1.95), b['IOR'])
    do = math.pi / 180; s.cam(s.ve('NORMALIZE', s.cong(c.Nm, s.cong(s.nhan(c.T, (a1 - .5) * kinh * (1.6 * do)), s.nhan(c.B, (a2 - .5) * kinh * (1.6 * do))))), b['Normal'])
    # đèn: ô cửa ấm lạnh khác nhau, hắt ra trần lô gia, quán trệt sáng hơn
    co = (s.rd(i, j, R + c.hs + 40.)[0] < q.sang) * 1.; mau_d = s.bang(a4, [(1, .42, .14), (1, .56, .25), (1, .68, .38), (1, .78, .55), (.80, .92, 1.)], False); zr = s.kep((Z2 - z0) / (z1 - z0)); dv, *_ = s.rd(s.san(X2 / .65 + 40.), i + 3., j + R); hat = kinh * (.14 + 1.0 * a3 * a3 * a3) * (.40 + .75 * zr * zr) * (1 - .80 * (zr < .06 + .42 * dv * dv)) * (1 - .35 * s.kep(abs(X2) / ow)) * s.tron(re * 1., 1., .5) + (o * .16 * (1 - kinh) if q.d > .5 else 0.); E = co * hat * (1 - tret) + tr_den * (.35 + 1.0 * a2) if q.tret else co * hat; s.cam(mau_d, b['Emission Color']); s.cam(E * _den(s, 1.9), b['Emission Strength']); _ra(s, p); return m

# ---------------- mái
def _mai(ten, mau, song=0., ri=0., nham=.8, kim=0.):
    """Mái nhìn từ trên: ố nước, sóng tôn, gỉ; mỗi mái một sắc."""
    m, s = _moi(ten); g = s.n('NewGeometry'); P = S(s, g.outputs['Position']); x, y, z = s.tach(P); R = S(s, g.outputs['Random Per Island']); a = s.nh(P, .18, 5, .65); b = s.nh(P, 1.3, 4); mg = s.nhan(s.bang(R, mau), .72 + .5 * a); mg = s.pha(s.muot(b, .52, .75) * .45, mg, s.nhan(mg, .5))
    if ri: mg = s.pha(s.muot(s.nh(P, .5, 6, .7), .56, .70) * ri, mg, (.20, .085, .04))
    p = s.n('BsdfPrincipled'); i = p.inputs
    if song: xa = S(s, s.n('CameraData').outputs['View Distance']); w = s.t('SINE', x * (2 * math.pi / song)); g_ = s.muot(xa, 420. * song / .2, 90.); mg = s.nhan(mg, 1 + .16 * w * g_)
    s.cam(mg, i['Base Color']); i['Roughness'].default_value = nham; i['Metallic'].default_value = kim; _ra(s, p); return m

def _lan_can(ten, mau=(.13, .13, .13)):
    """Lan can song sắt: khe hở xuyên thật, ra xa thành màn mờ."""
    m, s = _moi(ten); c = _toa_do(s, 1., 1.); xa = s.muot(c.xa, 150., 40.); f = s.tron(xa, .34, (abs(s.le(c.x / .125) - .5) > .40) * 1.); d = s.n('BsdfPrincipled'); s.cam(s.bang(c.rieng, [mau, (.42, .42, .41), (.09, .15, .12), (.24, .13, .07)]), d.inputs['Base Color']); d.inputs['Roughness'].default_value = .5; _ra(s, _tron_sh(s, f, s.n('BsdfTransparent'), d)); return m

def nap(chi=None):
    """Tạo cả bộ vào K.M. chi: chỉ tạo các tên trong tập này (nhẹ hơn)."""
    d = dict(
        k_lam=lambda t: kinh_thap(t, 'lam', 'van_phong', 1.45, 3.7, ty_le=.50), k_lam_dam=lambda t: kinh_thap(t, 'lam_dam', 'van_phong', 1.6, 4.4), k_can_ho=lambda t: kinh_thap(t, 'lam_dam', 'can_ho', 1.8, 4.4), k_luc=lambda t: kinh_thap(t, 'luc_xam', 'khach_san', 1.5, 4.2), k_bac=lambda t: kinh_thap(t, 'bac', 'can_ho', 1.9, 4.2), k_tt=lambda t: kinh_thap(t, 'trung_tinh', 'van_phong', 1.7, 4.6), k_trong=lambda t: kinh_thap(t, 'trong', 'van_phong', 2.4, 5., ty_le=.85, he_so=1.2),
        n_kinh_a=lambda t: kinh_thap(t, 'lam_dam', 'van_phong', 1.5, 3.8, khung=.09, dai=.85, nghieng=.3), n_kinh_b=lambda t: kinh_thap(t, 'luc_xam', 'van_phong', 1.8, 3.9, khung=.16, dai=1.1, mau_khung=(.62, .62, .60), nghieng=.3), n_kinh_c=lambda t: kinh_thap(t, 'trung_tinh', 'van_phong', 1.3, 3.7, khung=.22, dai=.5, mau_khung=(.20, .19, .18), nghieng=.3),
        spandrel=spandrel, nhom_anod=nhom_anod, nhom_dam=lambda t: nhom_anod(t, (.12, .13, .145), .38), inox_xuoc=inox_xuoc, granite=granite, granite_dam=lambda t: granite(t, (.10, .098, .096), .28), be_tong_son=be_tong_son, lam_kim_loai=lam_kim_loai,
        m_be_tong=lambda t: _mai(t, [(.34, .33, .31), (.27, .265, .25), (.42, .40, .37), (.30, .24, .20)]), m_ton=lambda t: _mai(t, [(.38, .40, .42), (.16, .27, .38), (.30, .10, .07), (.44, .44, .42), (.12, .24, .19), (.36, .34, .31)], .22, .75, .45, .35), m_ngoi=lambda t: _mai(t, [(.34, .13, .07), (.27, .115, .075), (.40, .17, .09)], .30), m_kem=lambda t: _mai(t, [(.55, .56, .57), (.62, .62, .62)], 0, .12, .28, .9), m_nhua=lambda t: _mai(t, [(.10, .20, .42), (.50, .51, .52), (.62, .30, .08), (.12, .12, .13)], 0, 0, .5))
    d['lan_can'] = _lan_can; d.update({k: (lambda t, v=v: mat_dung(t, **v)) for k, v in KIEU.items()}); [f(t) for t, f in d.items() if not chi or t in chi]

# ---------------- gắn ô vào mặt, nối nắng
def _bit(x, M_, m_): return M_ > 1.15 * m_ and (x > .87 * M_ if M_ < 23 else x < .6 * M_)
def gan_o(obs=None):
    """Ghi lên từng mặt tứ giác đứng: số thứ tự ô (u), tầng (v), cỡ ô thật. Nhờ vậy ô kính trùng nan thật, cửa sổ không bị cắt ở góc nhà, mặt cong đếm ô liền mạch."""
    dem = 0
    for ob in obs or K.sc.objects:
        if ob.type != 'MESH' or 'vlt_o' in ob.data.attributes: continue
        me = ob.data; L = [(q.get('vlt'), q.get('vlt_w', 1.5), q.get('vlt_h', 4.)) if q else (None, 0, 0) for q in me.materials]
        if not any(q[0] in ('kinh', 'nha') for q in L): continue
        Wd = ob.matrix_world; V = [Wd @ v.co for v in me.vertices]; A, B = [0.] * (3 * len(me.loops)), [0.] * (3 * len(me.loops)); truoc, k = None, 0
        hoi = set()      # tường hồi của nhà ống: nhà sâu thì hai mặt dài bít kín, dãy dài thì hai đầu bít kín
        nhom = []
        for p in me.polygons:
            q = me.materials[p.material_index]; q = len(p.vertices) == 4 and q and q.get('vlt_mu'); vs = set(p.vertices)
            if q and nhom and nhom[-1][0] & vs: nhom[-1][0].update(vs); nhom[-1][1].append(p)
            elif q: nhom.append((vs, [p]))
        for _, ps in nhom:
            l = [max((V[p.vertices[1]] - V[p.vertices[0]]).xy.length, (V[p.vertices[2]] - V[p.vertices[1]]).xy.length) for p in ps]; M_, m_ = max(l), min(l)
            hoi.update(p.index for p, x in zip(ps, l) if _bit(x, M_, m_))
        for p in me.polygons:
            kieu, w, h = L[p.material_index]; vs = p.vertices
            if kieu not in ('kinh', 'nha') or len(vs) != 4: truoc = None; continue
            n = (V[vs[1]] - V[vs[0]]).cross(V[vs[3]] - V[vs[0]]); g = math.hypot(n.x, n.y)
            if g < .5 * n.length or g < 1e-6: truoc = None; continue
            T = Vector((-n.y / g, n.x / g, 0)); x = [V[i].dot(T) for i in vs]; z = [V[i].z for i in vs]; x0, z0 = min(x), min(z); dx, dz = max(x) - x0, max(z) - z0; nw = max(1, round(dx / w)); nz = 1 if dz < 1.6 * h and kieu == 'kinh' else max(1, round(dz / h)); tang = 0 if kieu == 'nha' else round(z0 / h); k = k + sn if truoc and truoc & set(vs) else 0; sn = nw; truoc = set(vs); o = p.loop_start
            sd = (round(n.x / n.length * 5) * 3 + round(n.y / n.length * 5) * 11 + (int(abs(V[vs[0]].x + V[vs[0]].y) // 9) if kieu == 'nha' else 0)) % 97 + (200 if p.index in hoi else 0) if nw > 1 or kieu == 'nha' else 5
            # mép ô theo cạnh thật của mặt (mặt hình thang vẫn khít nan)
            for q in range(4): i = o + q; lo = [x[e] for e in range(4) if abs(z[e] - z[q]) < .3 * dz + 1e-6]; a, b = min(lo), max(lo); A[3 * i:3 * i + 3] = (k + nw * (x[q] - a) / max(b - a, 1e-6), tang + nz * (z[q] - z0) / max(dz, 1e-6), 1.); B[3 * i:3 * i + 3] = (dx / nw, dz / nz, float(sd))
            dem += 1
        for t, D in (('vlt_o', A), ('vlt_c', B)): me.attributes.new(t, 'FLOAT_VECTOR', 'CORNER').data.foreach_set('vector', D)
    return dem
def dat_nang(huong=None):
    """Cho vật liệu biết nắng ở đâu (bóng trong lô gia, dưới gờ sàn). Mặc định đọc đèn 'nang' trong cảnh; không có nắng thì đặt nắng chìm dưới đất để tắt bóng."""
    if huong is None: o = next((o for o in K.sc.objects if o.name.startswith('nang')), None); bpy.context.view_layer.update(); huong = o.matrix_world.to_3x3() @ Vector((0, 0, 1)) if o else Vector((0, 0, -1))
    for m in bpy.data.materials:
        n = m.node_tree and m.node_tree.nodes.get('huong_nang')
        if n: [setattr(n.inputs[i], 'default_value', huong[i]) for i in range(3)]
def xong(): dat_nang(); return gan_o()

# ---------------- ánh sáng theo thời khắc
# trời, độ sáng trời, tỷ lệ nắng, bù sáng, nét màu, khí (m), nắng thấp thêm (cao độ, mạnh, màu)
GIO = dict(
    sang_som=('hoang_hon', .85, 1, .25, 'AgX - Medium High Contrast', 300, (7., 3.0, (1, .74, .50))), nang_xien=('nang', 1.05, .50, .32, 'AgX - Medium High Contrast', 900, None), sau_mua=('trua', .85, .70, .45, 'AgX - High Contrast', 1100, None),
    nang_vang=('hoang_hon', .70, 1, .30, 'AgX - High Contrast', 700, (8.5, 3.6, (1, .56, .25))), hoang_hon=('hoang_hon', 1.0, 1, -.30, 'AgX - High Contrast', 700, (3.2, .9, (1, .36, .12))), len_den=('chang_vang', .70, 1, .62, 'AgX - High Contrast', 800, None), am_u=('mua', .95, 1, .45, 'AgX - Medium High Contrast', 330, None))
def gio(ten, az=-60, sang=0.):
    """Đặt trời, nắng, khí cho một thời khắc trong GIO rồi gắn ô, nối nắng. Gọi sau K.chot(). az: hướng mặt trời (độ)."""
    import bau_troi as T; t, manh, nang, ev, net, khi, them = GIO[ten]; T.troi(t, az, ev + sang, manh, nang); K.sc.view_settings.look = net; K.sc['khi_xa'] = khi
    if them: K._nang(az, them[0], them[1], them[2], .012)
    return xong()

# ---------------- nhà bối cảnh
def _dt(P): return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])) / 2
def chon_kieu(P, z0, z1, hat=0, phap=.05):
    """Chọn vật liệu mặt đứng theo chiều cao, diện tích nhà và hạt giống."""
    r = random.Random(hat * 7919 + 13); c, s = z1 - z0, abs(_dt(P)); q = r.random()
    if c > 45: return r.choice(('n_kinh_a', 'n_kinh_b', 'n_kinh_c', 'n_chung_cu', 'n_chung_cu', 'n_van_phong', 'n_khach_san'))
    if c > 24: return r.choice(('n_van_phong', 'n_khach_san', 'n_chung_cu', 'n_kinh_b', 'n_van_phong'))
    if q < phap and c < 18: return 'n_phap'
    if s > 900: return r.choice(('n_van_phong', 'n_tap_the', 'n_pho', 'n_tap_the', 'n_khach_san'))
    return r.choice(('n_ong', 'n_ong', 'n_ong', 'n_ong_cu', 'n_ong_cu', 'n_pho', 'n_tap_the' if s > 250 else 'n_ong'))
def nha2(P, z0, z1, hat=0, kieu=None, trang_tri=True):
    """Một nhà bối cảnh hoàn chỉnh: tường đúng kiểu, mái, đồ trên mái. P: đường bao [(x, y)]."""
    P = [tuple(p) for p in P]; P = P if _dt(P) > 0 else P[::-1]; n = len(P); k = kieu or chon_kieu(P, z0, z1, hat); r = random.Random(hat * 31 + 5)
    K.khoi([(x, y, z) for z in (z0, z1) for x, y in P], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], k); m = 'm_ngoi' if k == 'n_phap' and n == 4 else 'm_be_tong' if z1 - z0 > 24 else r.choice(('m_be_tong', 'm_be_tong', 'm_ton')); K.khoi([(x, y, z1) for x, y in P], [tuple(range(n))], m)
    trang_tri and trang_tri_nha(P, z0, z1, hat, k); return k
def trang_tri_nha(P, z0, z1, hat=0, kieu=None):
    """Khối rẻ trên và quanh nhà: tường chắn mái, tum, bồn nước inox/nhựa, mái tôn che sân thượng, cục nóng, mái ngói hồi; nhà cao: phòng kỹ thuật, tháp giải nhiệt."""
    r = random.Random(hat * 101 + 7); P = [Vector(p) for p in P]; n = len(P); g = sum(P, Vector((0, 0))) / n; cao = z1 - z0; i = max(range(n), key=lambda i: (P[(i + 1) % n] - P[i]).length); a, b = P[i], P[(i + 1) % n]; L = (b - a).length; e = (b - a) / max(L, .1); w = Vector((-e.y, e.x)); D = max((p - a).dot(w) for p in P); kin = lambda p: K.trong([tuple(q) for q in P], p.x, p.y)
    def hop(p, dx, dy, za, zb, m): K.khoi([(*(p + e * x * dx / 2 + w * y * dy / 2), z) for z in (za, zb) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(4, 5, 6, 7)] + [(k, (k + 1) % 4, 4 + (k + 1) % 4, 4 + k) for k in range(4)], m)
    def ong(p, d, l, z, m, dung=False):      # bồn nước nằm hoặc đứng, 10 cạnh
        q = [(math.cos(k * .6283) * d / 2, math.sin(k * .6283) * d / 2) for k in range(10)]; V = [(*(p + e * x + w * y), z + t) for t in (0, l) for x, y in q] if dung else [(*(p + e * t + w * x), z + d / 2 + y) for t in (-l / 2, l / 2) for x, y in q]; K.khoi(V, [tuple(range(9, -1, -1)), tuple(range(10, 20))] + [(k, (k + 1) % 10, 10 + (k + 1) % 10, 10 + k) for k in range(10)], m)
    if n == 4 and cao < 17 and (kieu == 'n_phap' or r.random() < .22):      # mái ngói bốn phía
        h = min(3.4, D * .30); v = [(*(g + (p - g) * 1.05), z1 + .02) for p in ([a, b] + [P[(i + 2) % 4], P[(i + 3) % 4]])]; t = min(L * .32, D / 2); m1, m2 = (a + P[(i + 3) % 4]) / 2 + e * t, (b + P[(i + 2) % 4]) / 2 - e * t; K.khoi(v + [(*m1, z1 + h), (*m2, z1 + h)], [(0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4)], 'm_ngoi'); return
    if kieu in ('n_ong', 'n_ong_cu') and r.random() < .75:      # ban công đua ra mặt phố, thẳng hàng với ô cửa của vật liệu
        kv = KIEU[kieu]; l = [(q - p).length for p, q in zip(P, P[1:] + P[:1])]; t_ = max(1, round(cao / kv['h'])); ht = cao / t_
        for (p, q), x in zip(zip(P, P[1:] + P[:1]), l):
            if x < 2.5 or _bit(x, max(l), min(l)): continue
            u = (q - p) / x; v = Vector((u.y, -u.x)); lo = max(1, round(x / kv['w'])); bl = x / lo
            for k in range(lo):
                dua = r.choice((0, .7, .9, 1.1))
                for t in range(1, t_) if dua else ():
                    z = z0 + t * ht; A, B = p + u * (k * bl + .12), p + u * ((k + 1) * bl - .12); C, E = B + v * dua, A + v * dua; K.khoi([(*g_, z_) for z_ in (z - .02, z + .12) for g_ in (A, E, C, B)], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6)], 'be_tong_son'); K.khoi([(*g_, z_) for z_ in (z + .12, z + 1.08) for g_ in (A, E, C, B)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6)], 'lan_can')
    tc = .9 if cao < 40 else 1.5      # tường chắn mái
    for p, q in zip(P, P[1:] + P[:1]):
        l = (q - p).length
        if l > 1: u = (q - p) / l; v = Vector((-u.y, u.x)) * .18; K.khoi([(*t, z) for z in (z1, z1 + tc) for t in (p, q, q + v, p + v)], [(0, 1, 5, 4), (4, 5, 6, 7), (2, 3, 7, 6)], 'be_tong_son')
    if cao < 26:
        lo = max(1, min(14, round(L / 4.3)))
        for k in range(lo):
            s = L / lo; p = a + e * s * (k + .5); d_ = min(D, 18.); q = p + w * d_ * r.uniform(.55, .75)
            if not kin(q): continue
            x = r.random()
            if x < .55: zt = z1 + r.uniform(2.5, 3.6); hop(q, s * .86, d_ * .26, z1, zt, r.choice(('be_tong_son', 'n_pho', 'be_tong_son')))
            elif x < .80: t = p + w * d_ * .42; hop(t, s * .94, d_ * .55, z1 + 2.5, z1 + 2.62, 'm_ton'); [hop(t + e * u * s * .42 + w * v * d_ * .24, .09, .09, z1, z1 + 2.5, 'm_kem') for u in (-1, 1) for v in (-1, 1)]; zt = z1
            else: zt = z1
            if r.random() < .72:
                t = q + e * r.uniform(-.2, .2) * s; t = t if zt > z1 else p + w * d_ * .3; nam = r.random() < .7; nam and [hop(t + e * v_, .10, .95, zt, zt + .78, 'm_kem') for v_ in (-.6, .6)]
                ong(t, 1.05, 1.7, zt + .7, 'm_kem') if nam else ong(t, 1.1, 1.4, zt + .1, 'm_nhua', True)
            if r.random() < .5: t = p + w * d_ * .2; kin(t) and hop(t, .9, .4, z1, z1 + .75, 'm_kem')
    else:
        for _ in range(3): t = g + e * r.uniform(-.18, .18) * L + w * r.uniform(-.15, .15) * D; kin(t) and hop(t, L * r.uniform(.18, .42), D * r.uniform(.2, .45), z1, z1 + r.uniform(3, 6.5), r.choice(('be_tong_son', 'lam_kim_loai', 'be_tong_son')))
        for _ in range(4): t = g + e * r.uniform(-.38, .38) * L + w * r.uniform(-.36, .36) * D; kin(t) and hop(t, 2.6, 2.2, z1, z1 + 2.1, 'm_kem')
        if r.random() < .4: ong(g, .25, r.uniform(9, 18), z1 + 4, 'm_kem', True)

# ---------------- lắp vào thap_viet.py đang có
# mỗi tháp: kính thân, kính phụ, kính đế, dải ngang, nan, nẹp sáng
LAP = dict(bitexco=dict(kt_lam='k_lam', kt_dam='k_trong', bac='nhom_anod', bac_dam='nhom_dam', da_be='nhom_anod'), landmark81=dict(kt_dam='k_bac', kt_lam='k_bac', kt_sang='k_trong', bac='spandrel', bac_sang='nhom_anod', da='granite'),
    landmark72=dict(kt_dam='k_lam_dam', kt_sang='k_trong', bac='nhom_anod', bac_dam='spandrel', be='be_tong_son'), lotte=dict(kt_xanh='k_luc', kt_lam='k_luc', kt_sang='k_trong', bac='nhom_anod', bac_dam='spandrel', bac_sang='inox_xuoc'), vietcombank=dict(kt_dam='k_tt', da_be='granite'))
def lap(TV, k):
    """Thay vật liệu cũ của mô-đun thap_viet (TV) bằng bộ này cho tháp k. Gọi sau TV.vat_lieu_thap(), trước khi dựng tháp và bối cảnh."""
    nap(); [K.M.__setitem__(cu, K.M[moi_]) for cu, moi_ in LAP[k].items()]; TV.nha = lambda P, z0, z1, i: nha2(P, z0, z1, i)
    def cc(P, z0, z1): nha2(P, z0, z1, int(abs(P[0][0])), 'n_chung_cu')
    TV.chung_cu_cao = cc
