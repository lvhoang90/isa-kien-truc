"""Cảnh đêm demo Lotus Twin Tower, hai tháp 45 tầng ven sông (GIẢ ĐỊNH), dựng từ mo_hinh.py. python canh.py <song|noc|can|mai> <mẫu> <rộng> <cao>"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chung, math, random, bpy
from mathutils import Vector
from shapely.geometry import box as SB
import mo_hinh as M
DS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; GOC, MAU, RONG, CAO = DS[0], *map(int, DS[1:4]); R = random.Random(7); SONG = GOC != 'mai'
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; src = open(os.path.join(chung.MA, 'phoi_canh.py'), encoding='utf8').read()
exec(src[src.index('# ---- vật liệu'):src.index("L, W, H, S = M.L")])
OX = 0; hop0 = hop
def hop(m, x0, y0, z0, x1, y1, z1): hop0(m, x0 + OX, y0, z0, x1 + OX, y1, z1)
P_CAM = {'song': (-92, -352, 17), 'mai': (-33, -58, 58), 'noc': (118, -66, 206), 'can': (31, -30, 60)}[GOC]
vl('trang', (.93, .93, .94), .35); vl('khung', (.06, .065, .08), .3, .7); vl('dam', (.1, .11, .14), .4, .3); vl('van', (.55, .38, .24), .45, 0, 0, (.48, .32, .2), .6); vl('dal', (.42, .41, .42), .35, 0, 0, (.3, .3, .32), .35, True); vl('nhua', (.12, .12, .13), .6); vl('co', (.12, .24, .09), .9, 0, 0, (.17, .31, .12), .4)
vl('la', (.14, .33, .1), .6, 0, 0, (.24, .45, .14), .8); vl('la2', (.28, .48, .16)); vl('la3', (.16, .38, .13)); vl('than', (.3, .22, .16)); vl('hoa', (.9, .4, .6)); vl('nem', (.95, .94, .92), .8); vl('vai', (.9, .87, .8), .9)
vl('led', (1, .68, .32), .5, 0, 5); vl('ledmo', (1, .74, .42), .5, 0, 3.4); vl('ledx', (.12, .62, 1), .5, 0, 7); vl('ledt', (.85, .92, 1), .5, 0, 6); vl('den', (1, .78, .5), .5, 0, 22); vl('day', (1, .74, .4), .5, 0, 14); vl('ho', (.02, .42, .72), .4, 0, 1.7, (.05, .55, .8), .6); vl('dotr', (1, .06, .04), .5, 0, 9); vl('trx', (1, .9, .75), .5, 0, 9)
vl('san1', (.1, .3, .55), .6); vl('san2', (.12, .42, .3), .6); vl('vach', (.95, .95, .95), .6)
for i, c in enumerate(((.75, .2, .2), (.2, .3, .55), (.85, .8, .7), (.12, .12, .15), (.8, .6, .2), (.3, .5, .4))): vl('ng%d' % i, c, .8)
def nut(ten): m = MT[ten] = bpy.data.materials.new(ten); m.use_nodes = True; N = m.node_tree.nodes; N.clear(); return N, m.node_tree.links.new, lambda k: N.new('ShaderNode' + k)
def dai(r, ds):
    e = r.color_ramp.elements; e[0].position, e[0].color = ds[0][0], (*ds[0][1], 1); e[1].position, e[1].color = ds[-1][0], (*ds[-1][1], 1)
    for p, q in ds[1:-1]: e.new(p).color = (*q, 1)
def kinh_sang(ten, mau, e):              # ô kính sáng đèn: trong phòng sáng loang, ngoài mặt kính vẫn phản chiếu
    N, K, n = nut(ten); o, x, em, g, f, t, c, mp, mr = n('OutputMaterial'), n('MixShader'), n('Emission'), n('BsdfGlossy'), n('Fresnel'), n('TexNoise'), n('TexCoord'), n('Mapping'), n('MapRange')
    mp.inputs['Scale'].default_value = (.12, .12, .1); t.inputs['Detail'].default_value = 1; t.inputs['Scale'].default_value = 1; K(c.outputs['Object'], mp.inputs[0]); K(mp.outputs[0], t.inputs['Vector']); mr.inputs['From Min'].default_value, mr.inputs['From Max'].default_value = .34, .66; mr.inputs['To Min'].default_value, mr.inputs['To Max'].default_value = .88 * e, 1.12 * e
    K(t.outputs[0], mr.inputs[0])
    if ten[0] in 'ok':                   # tầng căn hộ: trần sáng, chân kính tối dần
        sp, a1, d1, fr, ra, ml = n('SeparateXYZ'), n('Math'), n('Math'), n('Math'), n('MapRange'), n('Math'); a1.operation, d1.operation, fr.operation, ml.operation = 'SUBTRACT', 'DIVIDE', 'FRACT', 'MULTIPLY'; a1.inputs[1].default_value = 30.6; d1.inputs[1].default_value = 3.4; ra.inputs['To Min'].default_value, ra.inputs['To Max'].default_value = .45, 1.5; ra.interpolation_type = 'SMOOTHSTEP'
        K(c.outputs['Object'], sp.inputs[0]); K(sp.outputs[2], a1.inputs[0]); K(a1.outputs[0], d1.inputs[0]); K(d1.outputs[0], fr.inputs[0]); K(fr.outputs[0], ra.inputs[0]); K(ra.outputs[0], ml.inputs[0]); K(mr.outputs[0], ml.inputs[1]); K(ml.outputs[0], em.inputs[1])
    else: K(mr.outputs[0], em.inputs[1])
    em.inputs[0].default_value = (*mau, 1); g.inputs['Roughness'].default_value = .04; f.inputs[0].default_value = 1.5; K(f.outputs[0], x.inputs[0]); K(em.outputs[0], x.inputs[1]); K(g.outputs[0], x.inputs[2]); K(x.outputs[0], o.inputs[0])
for i, (c, e) in enumerate((((1, .6, .27), 1.15), ((1, .66, .35), .85), ((1, .74, .48), 1.3), ((1, .52, .2), .6), ((1, .82, .62), 1.0), ((1, .6, .28), .4), ((.55, .72, 1), .5))): kinh_sang('o%d' % i, c, e)
kinh_sang('kt', (.06, .1, .2), .35); kinh_sang('vp0', (.6, .82, 1), 1.0); kinh_sang('vp1', (.5, .75, 1), .6); kinh_sang('tm0', (1, .68, .36), 1.9); kinh_sang('tm1', (1, .55, .25), 1.5); kinh_sang('tm2', (1, .8, .58), 2.2); kinh_sang('tm3', (1, .22, .4), 1.1)
def led_dai(ten, ds, truc, a, b, e):     # LED chuyển màu theo trục tọa độ
    N, K, n = nut(ten); o, em, r, m, c, s = n('OutputMaterial'), n('Emission'), n('ValToRGB'), n('MapRange'), n('TexCoord'), n('SeparateXYZ'); dai(r, ds); m.inputs['From Min'].default_value, m.inputs['From Max'].default_value = a, b
    K(c.outputs['Object'], s.inputs[0]); K(s.outputs[truc], m.inputs[0]); K(m.outputs[0], r.inputs[0]); K(r.outputs[0], em.inputs[0]); em.inputs[1].default_value = e; K(em.outputs[0], o.inputs[0])
CV = [(0, (1, .03, .015)), (.3, (1, .5, .03)), (.6, (1, .03, .015)), (1, (1, .5, .03))]
led_dai('ledcot', [(0, (1, .5, .05)), (.35, (1, .04, .02)), (.7, (1, .5, .05)), (1, (1, .04, .02))], 2, 28, 168, 3); led_dai('vuong', CV, 0, -2, 112, 2.6); led_dai('bang', CV, 0, -21, 131, 2.4)
def man_hinh():
    N, K, n = nut('man'); o, em, r, w, c, mp = n('OutputMaterial'), n('Emission'), n('ValToRGB'), n('TexWave'), n('TexCoord'), n('Mapping'); w.inputs['Scale'].default_value = .055; w.inputs['Distortion'].default_value = 9; w.inputs['Detail'].default_value = 2.5; w.inputs['Detail Scale'].default_value = .35; w.bands_direction = 'DIAGONAL'
    dai(r, [(0, (.01, .04, .4)), (.3, (.02, .55, 1)), (.5, (.55, .05, 1)), (.72, (1, .06, .4)), (1, (1, .6, .06))]); K(c.outputs['Object'], w.inputs['Vector']); K(w.outputs[1], r.inputs[0]); K(r.outputs[0], em.inputs[0]); em.inputs[1].default_value = 1.35; K(em.outputs[0], o.inputs[0])
man_hinh()
PD_ = .46                                # bước điểm đèn theo chiều cao (m)
def diem_den(N, K, n, o, mau, e):
    c, sp, d1, fl, fr, pp, a1, a2, cb, wn, jr, m1, b, dv, f2 = n('TexCoord'), n('SeparateXYZ'), n('Math'), n('Math'), n('Math'), n('Math'), n('MapRange'), n('MapRange'), n('VectorMath'), n('TexWhiteNoise'), n('MapRange'), n('Math'), n('BsdfPrincipled'), n('VectorMath'), n('Math')
    d1.operation, fl.operation, fr.operation, pp.operation, m1.operation, f2.operation = 'DIVIDE', 'FLOOR', 'FRACT', 'PINGPONG', 'MULTIPLY', 'MULTIPLY'; d1.inputs[1].default_value = PD_; pp.inputs[1].default_value = .5; cb.operation = 'SNAP'; cb.inputs[1].default_value = (.32, .32, PD_)
    K(c.outputs['Object'], sp.inputs[0]); K(sp.outputs[2], d1.inputs[0]); K(d1.outputs[0], fr.inputs[0]); K(fr.outputs[0], pp.inputs[0]); K(pp.outputs[0], a1.inputs[0]); a1.inputs['From Min'].default_value, a1.inputs['From Max'].default_value = .10, .22; a1.inputs['To Min'].default_value = .04; a1.interpolation_type = 'SMOOTHSTEP'
    K(c.outputs['Object'], cb.inputs[0]); K(cb.outputs[0], wn.inputs[0]); K(wn.outputs[0], jr.inputs[0]); jr.inputs['To Min'].default_value, jr.inputs['To Max'].default_value = .78, 1.12; K(a1.outputs[0], m1.inputs[0]); K(jr.outputs[0], m1.inputs[1]); K(m1.outputs[0], f2.inputs[0]); f2.inputs[1].default_value = e
    b.inputs['Base Color'].default_value = (.05, .05, .06, 1); b.inputs['Metallic'].default_value = .6; b.inputs['Roughness'].default_value = .35; K(mau, b.inputs['Emission Color']); K(f2.outputs[0], b.inputs['Emission Strength']); K(b.outputs[0], o.inputs[0])
def manh_led():                         # mành LED dọc: tranh ánh sáng chảy theo chiều cao tháp
    N, K, n = nut('manh'); o, em, t, c, mp, r, sz, mr, m2, mu = n('OutputMaterial'), n('Emission'), n('TexNoise'), n('TexCoord'), n('Mapping'), n('ValToRGB'), n('SeparateXYZ'), n('MapRange'), n('Math'), n('Math')
    mp.inputs['Scale'].default_value = (.030, .030, .017); t.inputs['Scale'].default_value = 1; t.inputs['Detail'].default_value = .6; t.inputs['Distortion'].default_value = .5; K(c.outputs['Object'], mp.inputs[0]); K(mp.outputs[0], t.inputs['Vector']); K(t.outputs[0], r.inputs[0])
    dai(r, [(.28, (.30, .0, .004)), (.42, (.95, .008, .012)), (.485, (1, .03, .01)), (.51, (1, .55, .03)), (.535, (1, .03, .01)), (.64, (.8, .004, .012)), (.75, (.32, .0, .004))]); N.remove(em); diem_den(N, K, n, o, r.outputs[0], 4.2)
manh_led()
def anh_led(ten, tep, ux, uy, u0, u1, z0, z1, e, thanh_=False):      # phát ảnh lên LED theo tọa độ thật (m)
    N, K, n = nut(ten); o, em, im, c, dt, sp, mu, mv, cb = n('OutputMaterial'), n('Emission'), n('TexImage'), n('TexCoord'), n('VectorMath'), n('SeparateXYZ'), n('MapRange'), n('MapRange'), n('CombineXYZ'); dt.operation = 'DOT_PRODUCT'; dt.inputs[1].default_value = (ux, uy, 0); im.image = bpy.data.images.load(os.path.abspath('../assets/' + tep), check_existing=True); im.extension = 'EXTEND'
    mu.inputs['From Min'].default_value, mu.inputs['From Max'].default_value = u0, u1; mv.inputs['From Min'].default_value, mv.inputs['From Max'].default_value = z0, z1; K(c.outputs['Object'], dt.inputs[0]); K(c.outputs['Object'], sp.inputs[0]); K(dt.outputs['Value'], mu.inputs[0]); K(sp.outputs[2], mv.inputs[0]) if not thanh_ else None; K(mu.outputs[0], cb.inputs[0]); K(mv.outputs[0], cb.inputs[1]); K(cb.outputs[0], im.inputs[0]); 
    if thanh_:                           # bù độ uốn của tháp để cờ và chữ không méo lệch
        k1, k2, k3, k4 = n('Math'), n('Math'), n('Math'), n('Math'); k1.operation, k2.operation, k3.operation, k4.operation = 'MULTIPLY_ADD', 'COSINE', 'MULTIPLY', 'ADD'; za_, zb_ = Z[5] / 1000, Z[45] / 1000; k1.inputs[1].default_value = math.pi / (zb_ - za_); k1.inputs[2].default_value = -math.pi * za_ / (zb_ - za_); k3.inputs[1].default_value = (-1 if thanh_ == 1 else 1) * M.UON / 1000
        K(sp.outputs[2], k1.inputs[0]); K(k1.outputs[0], k2.inputs[0]); K(k2.outputs[0], k3.inputs[0]); K(dt.outputs['Value'], k4.inputs[0]); K(k3.outputs[0], k4.inputs[1]); K(k4.outputs[0], mu.inputs[0])
    if thanh_:                           # mỗi điểm đèn chỉ một màu
        q = n('Math'); q.operation = 'SNAP'; q.inputs[1].default_value = PD_; K(sp.outputs[2], q.inputs[0]); K(q.outputs[0], mv.inputs[0]); N.remove(em); diem_den(N, K, n, o, im.outputs[0], e)
    else:                                # màn hình tấm: thấy mạch ghép mô-đun 0,96 m
        bk = n('TexBrick'); mp = n('CombineXYZ'); K(mu.inputs[0].links[0].from_socket, mp.inputs[0]); K(sp.outputs[2], mp.inputs[1]); K(mp.outputs[0], bk.inputs['Vector']); bk.offset = 0; bk.inputs['Scale'].default_value = 1; bk.inputs['Brick Width'].default_value = bk.inputs['Row Height'].default_value = .96; bk.inputs['Mortar Size'].default_value = .014
        for k_, g_ in (('Color1', 1), ('Color2', .93), ('Mortar', .3)): bk.inputs[k_].default_value = (g_, g_, g_, 1)
        ml = n('Mix'); ml.data_type = 'RGBA'; ml.blend_type = 'MULTIPLY'; ml.inputs[0].default_value = 1; K(im.outputs[0], ml.inputs[6]); K(bk.outputs[0], ml.inputs[7]); K(ml.outputs[2], em.inputs[0]); em.inputs[1].default_value = e; K(em.outputs[0], o.inputs[0])
def thanh_pho(ten, mau, sang, e, o1=(1.7, 1.7, 3.4)):      # nhà xung quanh: ô cửa sáng tắt ngẫu nhiên
    N, K, n = nut(ten); V = lambda op: (lambda q: (setattr(q, 'operation', op), q)[1])(n('VectorMath')); Mt = lambda op, v=None: (lambda q: (setattr(q, 'operation', op), v is not None and setattr(q.inputs[1], 'default_value', v), q)[2])(n('Math'))
    c, d, fl, fr, wn, s, ge, sn, b, o = n('TexCoord'), V('DIVIDE'), V('FLOOR'), V('FRACTION'), n('TexWhiteNoise'), n('SeparateXYZ'), n('NewGeometry'), n('SeparateXYZ'), n('BsdfPrincipled'), n('OutputMaterial'); d.inputs[1].default_value = o1; ad = V('ADD'); ad.inputs[1].default_value = (.013, .017, .011)
    K(c.outputs['Object'], ad.inputs[0]); K(ad.outputs[0], d.inputs[0]); K(d.outputs[0], fl.inputs[0]); K(d.outputs[0], fr.inputs[0]); K(fl.outputs[0], wn.inputs[0]); K(fr.outputs[0], s.inputs[0]); K(ge.outputs['Normal'], sn.inputs[0]); g1, g2, g3, nz, a1, a2, a3, mu = Mt('GREATER_THAN', 1 - sang), Mt('GREATER_THAN', .3), Mt('LESS_THAN', .86), Mt('LESS_THAN', .5), Mt('MULTIPLY'), Mt('MULTIPLY'), Mt('MULTIPLY'), Mt('MULTIPLY'); jj = Mt('MULTIPLY', e * .85); K(wn.outputs[0], jj.inputs[0]); K(jj.outputs[0], mu.inputs[1])
    K(wn.outputs[0], g1.inputs[0]); K(s.outputs[2], g2.inputs[0]); K(s.outputs[2], g3.inputs[0]); K(sn.outputs[2], nz.inputs[0]); K(g1.outputs[0], a1.inputs[0]); K(g2.outputs[0], a1.inputs[1]); K(a1.outputs[0], a2.inputs[0]); K(g3.outputs[0], a2.inputs[1]); K(a2.outputs[0], a3.inputs[0]); vx, vy, ay, hs = Mt('GREATER_THAN', .3), Mt('GREATER_THAN', .3), Mt('ABSOLUTE'), n('Mix'); g4 = Mt('MULTIPLY'); K(s.outputs[0], vx.inputs[0]); K(s.outputs[1], vy.inputs[0]); K(sn.outputs[1], ay.inputs[0]); K(ay.outputs[0], hs.inputs[0]); K(vy.outputs[0], hs.inputs[2]); K(vx.outputs[0], hs.inputs[3]); K(nz.outputs[0], g4.inputs[0]); K(hs.outputs[0], g4.inputs[1]); K(g4.outputs[0], a3.inputs[1]); K(a3.outputs[0], mu.inputs[0])
    r = n('ValToRGB'); dai(r, [(0, (1, .55, .2)), (.5, (1, .75, .45)), (.8, (.8, .9, 1)), (1, (.4, .7, 1))]); w2 = n('SeparateColor'); K(wn.outputs[1], w2.inputs[0]); K(w2.outputs[1], r.inputs[0]); K(r.outputs[0], b.inputs['Emission Color']); K(mu.outputs[0], b.inputs['Emission Strength']); b.inputs['Base Color'].default_value = (*mau, 1); b.inputs['Roughness'].default_value = .3; K(b.outputs[0], o.inputs[0])
thanh_pho('ct0', (.10, .12, .19), .34, 1.5); thanh_pho('ct1', (.15, .13, .17), .3, 1.2, (2.3, 2.3, 3.2)); thanh_pho('ct2', (.07, .12, .2), .38, 1.2, (1.4, 1.4, 3.7))
def nuoc(ten, mau, song, tl, ro):
    N, K, n = nut(ten); b, o, c, mp, t, t2, bu, b2 = n('BsdfPrincipled'), n('OutputMaterial'), n('TexCoord'), n('Mapping'), n('TexNoise'), n('TexNoise'), n('Bump'), n('Bump'); b.inputs['Base Color'].default_value = (*mau, 1); b.inputs['Roughness'].default_value = ro; b.inputs['IOR'].default_value = 1.6; mp.inputs['Scale'].default_value = tl
    t.inputs['Detail'].default_value = 4; t.inputs['Scale'].default_value = 1; bu.inputs['Strength'].default_value = song; bu.inputs['Distance'].default_value = .6; K(c.outputs['Object'], mp.inputs[0]); K(mp.outputs[0], t.inputs['Vector']); K(t.outputs[0], bu.inputs['Height']); K(bu.outputs[0], b.inputs['Normal']); K(b.outputs[0], o.inputs[0]); return b
nuoc('song', (.004, .012, .03), .32, (.10, .34, 1), .03)
b = nuoc('hn', (.03, .4, .55), .12, (.8, .8, 1), .03); b.inputs['Alpha'].default_value = .35
def kinh_trong():                       # kính hộp phủ phản quang: trong, ngả xanh nhẹ, mỗi tấm lệch một chút nên ảnh soi gãy theo từng ô
    N, K, n = nut('kinh'); V = lambda op: (lambda q: (setattr(q, 'operation', op), q)[1])(n('VectorMath'))
    o, x, t, g, lw, ge, wn, no, tc, mr = n('OutputMaterial'), n('MixShader'), n('BsdfTransparent'), n('BsdfGlossy'), n('LayerWeight'), n('NewGeometry'), n('TexWhiteNoise'), n('TexNoise'), n('TexCoord'), n('MapRange')
    t.inputs[0].default_value = (.80, .92, .93, 1); g.inputs[0].default_value = (.86, .95, 1, 1); g.inputs['Roughness'].default_value = .012; wn.noise_dimensions = '1D'; no.inputs['Scale'].default_value = .55; no.inputs['Detail'].default_value = 1
    a, b, c, d, e, f = V('SUBTRACT'), V('SCALE'), V('SUBTRACT'), V('SCALE'), V('ADD'), V('ADD'); z = V('NORMALIZE'); a.inputs[1].default_value = c.inputs[1].default_value = (.5, .5, .5); b.inputs['Scale'].default_value = .035; d.inputs['Scale'].default_value = .03
    K(ge.outputs['Random Per Island'], wn.inputs['W']); K(wn.outputs['Color'], a.inputs[0]); K(a.outputs[0], b.inputs[0]); K(tc.outputs['Object'], no.inputs['Vector']); K(no.outputs['Color'], c.inputs[0]); K(c.outputs[0], d.inputs[0]); K(ge.outputs['Normal'], e.inputs[0]); K(b.outputs[0], e.inputs[1]); K(e.outputs[0], f.inputs[0]); K(d.outputs[0], f.inputs[1]); K(f.outputs[0], z.inputs[0]); K(z.outputs[0], g.inputs['Normal'])
    lw.inputs[0].default_value = .35; K(lw.outputs['Fresnel'], mr.inputs[0]); mr.inputs['To Min'].default_value, mr.inputs['To Max'].default_value = .16, .95; K(mr.outputs[0], x.inputs[0]); K(t.outputs[0], x.inputs[1]); K(g.outputs[0], x.inputs[2]); K(x.outputs[0], o.inputs[0])
kinh_trong()
TT = [((1, .74, .45), 1.0), ((1, .82, .6), .85), ((1, .62, .32), .5), ((.8, .9, 1), .7), ((.5, .65, 1), .02)]          # trạng thái đèn từng phòng
VL_ = dict(tg=((.9, .87, .82), .26), sn=((.52, .34, .2), .10), tr=((.95, .93, .9), .62), gd=((.42, .27, .16), .12), sf=((.45, .52, .5), .14), gi=((.9, .9, .93), .18), wc=((.72, .8, .82), .3), nh=((.3, .32, .42), .12))
for k, (c, e) in VL_.items():
    for i, (t, q) in enumerate(TT):
        vl(f'{k}{i}', c, .55); b = MT[f'{k}{i}'].node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = (*[a ** 2.2 * d ** 1.6 for a, d in zip(c, t)], 1); b.inputs['Emission Strength'].default_value = e * q * 2.0
vl('dl', (1, .84, .62), .5, 0, 14); vl('rem', (.95, .92, .86), .9)
# ---- mặt đứng theo đường bao
def day_quad(m, qs):
    v, f = KHOI.setdefault(m, ([], [])); 
    for q in qs: o = len(v); v += [((a + OX) / 1000, b / 1000, c / 1000) for a, b, c in q]; f.append(tuple(range(o, o + len(q))))
def chia(poly, buoc):
    g = poly.exterior; g = g if g.is_ccw else g.reverse(); n = round(g.length / buoc); return [g.interpolate(k / n, normalized=True).coords[0] for k in range(n)]
def dai_dung(m, P, z0, z1, lui=0, ds=None):
    n = len(P)
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]; mm = ds(i, a, b) if ds else m
        if mm: day_quad(mm, [((a[0], a[1], z0), (b[0], b[1], z0), (b[0], b[1], z1), (a[0], a[1], z1))])
def tam(m, P, z0, z1): day_quad(m, [[(x, y, z1) for x, y in P], [(x, y, z0) for x, y in P[::-1]]]); dai_dung(m, P, z0, z1)
def thanh(m, x, y, r, z0, z1): hop(m, x - r, y - r, z0, x + r, y + r, z1)
Z = M.CAO; L, W = M.L, M.W; DT = SB(0, 0, L, W); D0 = SB(*M.DE); DB = D0.buffer(-7000, join_style=2).buffer(7000, quad_segs=10)
import nguoi as NG
KHO = {k: [NG.tao(bpy, i, k) for i in range(n)] for k, n in (('pho', 84), ('tiec', 60), ('boi', 30), ('nha', 48), ('ngoi', 36))}; GHI = None; DEM = {k: 0 for k in KHO}; RN = random.Random(77)
def nguoi(x, y, z, kieu='pho', huong=None):      # huong: góc mặt nhìn (rad), 0 = nhìn về +y
    if GHI is not None: GHI.append((x, y, z, kieu, huong)); return
    ds = KHO[kieu]; DEM[kieu] += 1; me, dang = ds[DEM[kieu] * 7 % len(ds)]
    if huong is None: huong = RN.choice((1, -1)) * math.pi / 2 + RN.gauss(0, .3) if dang == 'di' else RN.uniform(0, 6.283)
    o = bpy.data.objects.new('ng', me); sc.collection.objects.link(o); q = RN.uniform(.96, 1.04); o.location = ((x + OX) / 1000, y / 1000, z / 1000); o.rotation_euler[2] = huong; o.scale = (q * RN.choice((1, -1)), q, q)
def nhom(x, y, z, kieu='pho'):           # nhóm 2-4 người quay mặt vào nhau
    n = RN.choice((2, 2, 3, 4)); a0 = RN.uniform(0, 6.28)
    for k in range(n): a = a0 + 2 * math.pi * k / n + RN.gauss(0, .15); d = RN.uniform(380, 560); nguoi(x + d * math.cos(a), y + d * math.sin(a), z, kieu, a + math.pi / 2)
# khối đế: 3 tầng thương mại, 2 tầng văn phòng
PD = chia(DB, 2200)
def trong_man(a, b): x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; return (x < -9000 and y < 6000) or (107000 < x < 125000 and y < -11000)
LOI = DB.buffer(-13000, join_style=2); PLOI = chia(LOI, 4200)
for f in range(5):
    z0, z1 = Z[f], Z[f + 1]; dai_dung('kinh', PD, z0, z1 - 700, ds=lambda i, a, b: None if trong_man(a, b) and f >= 1 else 'kinh'); tam('trang', chia(DB.buffer(500), 2200), z1 - 700, z1); q = chia(DB.buffer(-250), 2200); k = 0 if f < 3 else 3
    day_quad(f'tr{k}', [[(x, y, z1 - 705) for x, y in q[::-1]]]); day_quad(f'sn{1 if f < 3 else 3}', [[(x, y, z0 + 6) for x, y in q]])
    dai_dung('bang' if f in (0, 2) else 'ledmo', chia(DB.buffer(560), 2200), z1 - (560 if f in (0, 2) else 180), z1 - 120)
    for i, (x, y) in enumerate(PD):
        if not (trong_man((x, y), (x, y)) and f >= 1): thanh('khung', x, y, 38, z0, z1 - 700)
    if f < 3:                             # thương mại: cửa hiệu sáng, biển hiệu màu, tủ trưng bày, khách
        dai_dung('', PLOI, z0, z1 - 1900, ds=lambda i, a, b: ('tg0', 'wc1', 'tm0', 'gd0', 'tg1', 'tm1', 'tm3')[(i * 5 + f * 3) % 7]); dai_dung('', PLOI, z1 - 1900, z1 - 1000, ds=lambda i, a, b: ('ledmo', 'bang', 'ledt', 'ledx', 'ledmo', 'led')[(i * 7 + f) % 6]); dai_dung('tg1', PLOI, z1 - 1000, z1 - 700)
        for i, (x, y) in enumerate(PLOI): thanh('trang', x, y, 160, z0, z1 - 700)
    else: dai_dung('tg3', PLOI, z0, z1 - 700)
    ring = DB.buffer(-1200).difference(DB.buffer(-12000, join_style=2)); x0, y0, x1, y1 = DB.bounds
    from shapely.geometry import Point
    for _ in range(520):
        x, y = R.uniform(x0, x1), R.uniform(y0, y1)
        if not ring.contains(Point(x, y)): continue
        if f >= 3: hop('gi3', x - 800, y - 400, z0 + 700, x + 800, y + 400, z0 + 750); hop('khung', x - 700, y - 60, z0, x + 700, y + 60, z0 + 700); hop('ledx' if R.random() < .3 else 'ledt', x - 280, y + 80, z0 + 830, x + 280, y + 110, z0 + 1180); hop('nh3', x - 200, y - 950, z0, x + 200, y - 550, z0 + 1250)
        elif R.random() < .3: hop(R.choice(('gd0', 'gi1', 'sf0')), x - 700, y - 400, z0, x + 700, y + 400, z0 + 1000); hop('ledmo', x - 600, y - 300, z0 + 1000, x + 600, y + 300, z0 + 1040)
        else: nguoi(x, y, z0)
    for x in range(x0 := int(x0) + 6000, int(x1) - 5000, 2800): [hop('ledt' if f >= 3 else 'dl', x - (900 if f >= 3 else 110), y - 60, z1 - 740, x + (900 if f >= 3 else 110), y + 60, z1 - 712) for y in (-9500, -6500, -3000)]
    for x in range(-12000, 128000, 8400): thanh('trang', x, -9500, 330, z0, z1 - 700)
vl('non', (.95, .72, .36), .5, 0, 1.5, (1, .82, .5), 3); anh_led('goc_dj', 'dj.png', 1, 0, 69.5 + 34.7, 69.5 + 44.2, 167.3, 170.8, 3); anh_led('goc_t', 'qc_goc_t.png', 1, -1, -28.2, 3.2, 5.6, 24.4, 2.6); anh_led('goc_p', 'qc_goc_p.png', 1, 0, 106.6, 125.4, 5.6, 24.4, 2.6)
for f0 in (1,): PM = chia(DB.buffer(620), 700); dai_dung('', PM, Z[1] + 500, Z[5] - 1100, ds=lambda i, a, b: (('goc_t' if a[0] < 0 else 'goc_p') if trong_man(a, b) else None))
tam('van', chia(DB, 2200), Z[5] - 300, Z[5] + 35); PL = chia(DB.buffer(350), 2200); dai_dung('kinh', PL, Z[5], Z[5] + 1200); dai_dung('led', chia(DB.buffer(420), 2200), Z[5] - 90, Z[5] + 40)
# cổng chính
hop('trang', 45000, -15500, 5300, 65000, -11500, 5900); [hop('trang', x, -15500, 0, x + 600, -14900, 5300) for x in (45000, 64400)]; hop('led', 45000, -15560, 5400, 65000, -15500, 5800); [hop('den', x, -14200, 5260, x + 260, -13940, 5290) for x in range(46000, 64500, 1300)]
# tháp
G = DT.buffer(0); PT = [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for x0, y0, x1, y1, n in ((0, 0, L, 0, 22), (L, 0, L, W, 12), (L, W, 0, W, 22), (0, W, 0, 0, 12)) for k in range(n)]
from shapely.ops import unary_union
from shapely.geometry import Point, Polygon
TG = M.TANG[0]; HF = M.H - 260
MC = {}
def mt(loai, c, st):                      # vật liệu theo màu và trạng thái đèn của phòng
    k = f"nt{'%02x%02x%02x' % tuple(int(q * 255) for q in c)}{loai}{st}"
    if k not in MT: t, q = TT[st]; vl(k, c, {'v': .85, 'g': .4, 'k': .2}[loai]); b = MT[k].node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = (*[a_ ** 2.2 * d_ ** 1.6 for a_, d_ in zip(c, t)], 1); b.inputs['Emission Strength'].default_value = .42 * q
    return k
TU_ = [(.90, .87, .82), (.80, .84, .82), (.86, .76, .66), (.72, .78, .84), (.93, .91, .88), (.66, .72, .64), (.84, .72, .70), (.55, .60, .68)]; SO_ = [(.45, .52, .5), (.62, .25, .16), (.16, .26, .42), (.78, .72, .62), (.30, .30, .33), (.72, .52, .20), (.20, .38, .30), (.55, .40, .50)]; GO_ = [(.42, .27, .16), (.62, .46, .30), (.22, .15, .11), (.82, .78, .72), (.35, .38, .36)]; TH_ = [(.55, .40, .34), (.30, .40, .52), (.78, .74, .66), (.40, .46, .36), (.62, .30, .28), (.24, .24, .28)]; TR_ = [(.85, .25, .15), (.95, .75, .25), (.15, .40, .60), (.20, .50, .35), (.90, .88, .80), (.55, .20, .45), (.10, .10, .12)]
def chau(x, y, z, c, st):                 # chậu cây trong nhà
    hop(mt('g', R.choice(TU_), st), x - 150, y - 150, z, x + 150, y + 150, z + 320)
    for _ in range(16): a, h, d = R.uniform(0, 6.28), R.uniform(.35, 1) * c, R.uniform(80, 380); q = R.uniform(60, 130); u, v = x + d * math.cos(a), y + d * math.sin(a); day_quad('la3' if R.random() < .5 else 'la', [[(x, y, z + 300 + h * .4), (u - q, v + q, z + 300 + h * .8), (u, v, z + 300 + h), (u + q, v - q, z + 300 + h * .7)]])
def tang_mau(hat):                       # nội thất một tầng căn hộ, lấy thẳng từ mặt bằng; đèn từng phòng khác nhau
    global KHOI, OX, R, GHI
    giu, KHOI, ox, OX, r0, R = KHOI, {}, OX, 0, R, random.Random(100 + hat); PH_ = []; GHI = []
    can = {}
    for p in TG.phong:
        g = unary_union([SB(*q) for q in (p.r, p.them) if q]); c = g.centroid; kh = (c.x < L / 2, c.y < W / 2, min(c.x, L - c.x) < 12600)
        if kh not in can: can[kh] = R.choice((0, 0, 1, 1, 2)) if R.random() < .9 and hat < NT else 2 if R.random() < .3 else 4
        st = can[kh] if p.ten[:2] not in ('Hà', 'Nố', 'Th', 'Kỹ', 'TM') else (1 if hat < NT else 2); st = 4 if st < 4 and p.ten.startswith('Ngủ') and R.random() < .25 else 2 if st < 4 and p.ten.startswith('Ngủ') and R.random() < .35 else 3 if st < 4 and p.ten == 'WC' else st; PH_.append((p, g, st))
    st_ = lambda x, y: min(PH_, key=lambda k: k[1].distance(Point(x, y)))[2]
    kh_ = lambda x, y: (lambda c: (c.x < L / 2, c.y < W / 2, min(c.x, L - c.x) < 12600))(min(PH_, key=lambda k: k[1].distance(Point(x, y)))[1].centroid); GU = {}
    def gu(x, y): k = kh_(x, y); GU.setdefault(k, dict(tu=R.sample(TU_, 3), so=R.choice(SO_), go=R.choice(GO_), th=R.choice(TH_), gi=R.sample(SO_ + TH_, 3), rem=R.choice(TU_), kieu=R.randrange(4), den=R.randrange(3))); return GU[k]
    for p, g, st in PH_:
        for q in (p.r, p.them):
            if q: x0, y0, x1, y1 = q; x0, y0, x1, y1 = x0 - 60, y0 - 60, x1 + 60, y1 + 60; day_quad(f"{'wc' if p.loai == 'wc' else 'sn'}{st}", [[(x0, y0, 6), (x1, y0, 6), (x1, y1, 6), (x0, y1, 6)]]); day_quad(f'tr{st}', [[(x0, y1, HF - 6), (x1, y1, HF - 6), (x1, y0, HF - 6), (x0, y0, HF - 6)]])
        if st < 4 and p.loai in ('sanh', 'nghi'):
            for x in range(int(p.r[0]) + 700, int(p.r[2]) - 300, 1300): [hop('dl', x - 55, y - 55, HF - 30, x + 55, y + 55, HF - 8) for y in range(int(p.r[1]) + 700, int(p.r[3]) - 300, 1700)]
    dac = M.khoi_tuong(TG).difference(unary_union([M.lo(c) for c in TG.cua])).intersection(SB(130, 130, L - 130, W - 130))
    for q in getattr(dac, 'geoms', [dac]):
        for ring in [q.exterior, *q.interiors]:
            c = list(ring.coords)
            for (xa, ya), (xb, yb) in zip(c, c[1:]):
                l = math.hypot(xb - xa, yb - ya)
                if l > 1: n = ((yb - ya) / l * 160, -(xb - xa) / l * 160); mx, my = (xa + xb) / 2, (ya + yb) / 2; day_quad((lambda g_: mt('v', g_['tu'][int(mx // 4300 + my // 5000) % 3 if R.random() < .5 else 0], st_(mx + n[0], my + n[1])))(gu(mx + n[0], my + n[1])), [[(xa, ya, 0), (xb, yb, 0), (xb, yb, HF), (xa, ya, HF)]])
    for c in TG.cua:
        if c.loai in ('D1', 'D2') : hop(f'gd{st_(*( ((c.a + c.b) / 2, c.c) if c.huong == "h" else (c.c, (c.a + c.b) / 2)))}', *((c.a, c.c - 25, 0, c.b, c.c + 25, c.dinh) if c.huong == 'h' else (c.c - 25, c.a, 0, c.c + 25, c.b, c.dinh)))
    for d in TG.do:
        x0, y0, x1, y1 = M.hinh_do(d).bounds; k = d[0]; mx, my = (x0 + x1) / 2, (y0 + y1) / 2; st = st_(mx, my); G_ = gu(mx, my); GO, SO, TH = mt('g', G_['go'], st), mt('v', G_['so'], st), mt('v', G_['th'], st); gh = R.choice(G_['gi']); bat = st < 4
        if k == 'ban' and (x1 - x0) * (y1 - y0) < 1.1e6:      # bàn trà, thảm, đồ trên bàn
            hop(TH, x0 - 750, y0 - 650, 7, x1 + 750, y1 + 650, 20); kc = R.randrange(3)
            if kc == 0: thanh(GO, mx, my, 330, 0, 400); hop(mt('k', (.9, .9, .9), st), mx - 480, my - 480, 400, mx + 480, my + 480, 430)
            elif kc == 1: hop(GO, x0, y0, 340, x1, y1, 400); [hop('khung', x, y0 + 50, 0, x + 45, y1 - 50, 340) for x in (x0 + 60, x1 - 105)]
            else: hop(GO, x0, y0, 0, mx + 80, my, 420); hop(mt('g', R.choice(TU_), st), mx - 150, my + 60, 0, x1, y1, 330)
            hop(mt('v', R.choice(TR_), st), mx - 170, my - 120, 430, mx + 40, my + 90, 470); bat and hop('dl', mx + 200, my + 100, 430, mx + 250, my + 150, 520)
        elif k == 'ban':                   # bàn ăn, đèn thả ba kiểu, bát đĩa
            hop(GO, x0, y0, 700, x1, y1, 745); [hop('khung' if G_['kieu'] % 2 else GO, x, y, 0, x + 60, y + 60, 700) for x in (x0 + 60, x1 - 120) for y in (y0 + 60, y1 - 120)]; [hop(mt('k', (.93, .93, .92), st), x - 110, y - 110, 745, x + 110, y + 110, 758) for x in (x0 + 350, x1 - 350) for y in (y0 + 180, y1 - 180)]; hop(mt('v', R.choice(TR_), st), mx - 60, my - 60, 745, mx + 60, my + 60, 1000)
            if G_['den'] == 0: bat and hop('dl', mx - 450, my - 50, 1750, mx + 450, my + 50, 1800)
            elif G_['den'] == 1: [(hop('khung', x - 8, my - 8, 1900, x + 8, my + 8, HF), hop('dl' if bat else 'khung', x - 90, my - 90, 1720, x + 90, my + 90, 1900)) for x in (mx - 420, mx, mx + 420)]
            else: hop('khung', mx - 8, my - 8, 2000, mx + 8, my + 8, HF); tam('dl' if bat else 'khung', [(mx + 330 * math.cos(q * math.pi / 8), my + 330 * math.sin(q * math.pi / 8)) for q in range(16)], 1820, 2000)
            bat and R.random() < .7 and [nguoi(x, y, 430, 'ngoi', a_) for x, y, a_ in ((x0 + 450, y0 - 260, 0), (x1 - 450, y1 + 260, math.pi)) if R.random() < .75]
        elif k == 'ghe': hop(SO, x0, y0, 400, x1, y1, 460); [hop('khung', x, y, 0, x + 35, y + 35, 400) for x in (x0, x1 - 35) for y in (y0, y1 - 35)]; hop(SO, x0, *((y0 - 30, 460, x1, y0 + 20, 880) if R.random() < .5 else (y1 - 20, 460, x1, y1 + 30, 880)))
        elif k == 'sofa':
            t_ = d[5] == 'x0'; hop(SO, x0, y0, 90, x1, y1, 420); hop(SO, *((x0, y0, 90, x0 + 220, y1, 820) if t_ else (x1 - 220, y0, 90, x1, y1, 820))); [hop(SO, x0, y, 90, x1, y + 180, 620) for y in (y0, y1 - 180)]; xg = (x0 + 240, x0 + 390) if t_ else (x1 - 390, x1 - 240); [hop(mt('v', R.choice(G_['gi']), st), xg[0], y - 210, 430, xg[1], y + 210, 790) for y in (y0 + 460, y1 - 460, R.uniform(y0 + 900, y1 - 900))[:R.choice((2, 3))]]
            if G_['kieu'] == 1: hop(SO, *((x1, y0, 90, x1 + 800, y0 + 850, 420) if t_ else (x0 - 800, y0, 90, x0, y0 + 850, 420)))
            xw = x0 - 60 if t_ else x1 + 20; ds = R.choice((((0, 900, 600),), ((-620, 420, 560), (0, 420, 560), (620, 420, 560)), ((-430, 620, 820), (480, 500, 420)), ())); [(hop('khung', xw, my + a_ - w_ / 2 - 25, 1375, xw + 40, my + a_ + w_ / 2 + 25, 1425 + h_), hop(mt('v', R.choice(TR_), st), xw + (30 if t_ else -4), my + a_ - w_ / 2, 1400, xw + (46 if t_ else 10), my + a_ + w_ / 2, 1400 + h_ * R.uniform(.45, .7)), hop(mt('v', R.choice(TR_), st), xw + (30 if t_ else -4), my + a_ - w_ / 2, 1400 + h_ * .62, xw + (44 if t_ else 12), my + a_ + w_ / 2, 1400 + h_)) for a_, w_, h_ in ds]
            xl = x0 + 250 if t_ else x1 - 250; yl = y0 - 330 if y0 > W / 2 or y0 > 1200 else y1 + 330; hop('khung', xl - 12, yl - 12, 0, xl + 12, yl + 12, 1500); hop('dl' if bat else 'khung', xl - 150, yl - 150, 1450, xl + 150, yl + 150, 1700)
            bat and [nguoi(xl + (240 if t_ else -240), y, 420, 'ngoi', -math.pi / 2 if t_ else math.pi / 2) for y in (y0 + 520, my, y1 - 520) if R.random() < .42]
        elif k == 'giuong':
            t_ = d[5] == 'x0'; C1, C2 = mt('v', (.93, .92, .90), st), mt('v', gh, st); hop(GO, x0, y0, 100, x1, y1, 300); hop(C1, x0, y0 + 20, 300, x1, y1 - 20, 560); hw = R.choice((950, 1200, 1450)); hop(mt('v', G_['so'], st) if G_['kieu'] == 2 else GO, *((x0 - 20, y0 - 120, 0, x0 + 70, y1 + 120, hw) if t_ else (x1 - 70, y0 - 120, 0, x1 + 20, y1 + 120, hw)))
            hop(C2, *((x0 + R.uniform(650, 1150), y0 - 12, 300, x1 + 12, y1 + 12, 590) if t_ else (x0 - 12, y0 - 12, 300, x1 - R.uniform(650, 1150), y1 + 12, 590))); [hop(q_, *((x0 + a_, y - 280, 560, x0 + a_ + 330, y + 280, 720) if t_ else (x1 - a_ - 330, y - 280, 560, x1 - a_, y + 280, 720))) for y in (y0 + (y1 - y0) * .27, y0 + (y1 - y0) * .73) for q_, a_ in ((C1, 90), (mt('v', R.choice(G_['gi']), st), 330))]
            for y in (y0 - 360, y1 + 360): x = x0 + 230 if t_ else x1 - 230; hop(GO, x - 210, y - 210, 0, x + 210, y + 210, 480); hop('khung', x - 15, y - 15, 480, x + 15, y + 15, 700); hop('dl' if bat else 'khung', x - 100, y - 100, 680, x + 100, y + 100, 860)
            xw = x0 - 60 if t_ else x1 + 20; R.random() < .75 and (hop('khung', xw, my - 620, 1575, xw + 40, my + 620, 2125), hop(mt('v', R.choice(TR_), st), xw + (30 if t_ else -4), my - 590, 1600, xw + (46 if t_ else 10), my + R.uniform(-300, 300), 2100), hop(mt('v', R.choice(TR_), st), xw + (30 if t_ else -3), my - 590, 1600, xw + (43 if t_ else 10), my + 590, 2100))
        elif k == 'tu':
            low = x1 - x0 < 450
            if low and R.random() < .72:   # kệ tivi
                hop(GO, x0, y0, 150, x1, y1, 420); T_ = x0 + x1 < 2 * min(PH_, key=lambda q: q[1].distance(Point(mx, my)))[1].centroid.x; xt = x0 + 90 if T_ else x1 - 90; hop('khung', xt - 25, y0 + 260, 700, xt + 25, y1 - 260, 1720); bat and R.random() < .7 and hop(R.choice(('ledx', 'tm3', 'vp0', 'san2')), xt + (24 if T_ else -29), y0 + 290, 730, xt + (29 if T_ else -24), y1 - 290, 1690); hop(mt('v', R.choice(TR_), st), x0 + 80, y0 + 60, 420, x1 - 80, y0 + 180, 640)
            elif low:                      # kệ sách
                hop(GO, x0, y0, 0, x1, y0 + 40, 2300); hop(GO, x0, y1 - 40, 0, x1, y1, 2300)
                for z_ in range(60, 2300, 440):
                    hop(GO, x0, y0, z_ - 40, x1, y1, z_); y = y0 + 70
                    while y < y1 - 160 and z_ < 2000: w_ = R.uniform(28, 75); R.random() < .85 and hop(mt('v', R.choice(TR_ + TH_), st), x0 + 50, y, z_, x1 - 50, y + w_, z_ + R.uniform(190, 330)); y += w_ + 4
            elif st == 1 or R.random() < .55:   # tủ kịch trần hai tông
                hop(GO, x0, y0, 0, x1, y1, 2300); w_ = (x1 - x0) > (y1 - y0); [hop('khung', *((x - 4, y0 - 4, 60, x + 4, y1 + 4, 2280) if w_ else (x0 - 4, x - 4, 60, x1 + 4, x + 4, 2280))) for x in range(int((x0 if w_ else y0) + 550), int(x1 if w_ else y1), 550)]
            else: hop(GO, x0, y0, 0, x1, y1, 860); hop(mt('k', (.92, .92, .9), st), x0 - 10, y0 - 10, 860, x1 + 10, y1 + 10, 900); hop(mt('g', G_['tu'][1], st), x0, y0, 1500, x1, y1, 2300); [hop(mt('k', R.choice(TR_), st), x - 60, my - 60, 900, x + 60, my + 60, 900 + R.uniform(120, 330)) for x in (x0 + (x1 - x0) * .25, x0 + (x1 - x0) * .7)]
        else: hop(f'wc{st}', x0, y0, 0, x1, y1, 440 if k == 'xi' else 850)
    for p, g, st in PH_:                   # cây xanh, ghế đọc sách sát kính
        if p.loai in ('sanh', 'nghi') and not p.ten.startswith(('Hà', 'Th')):
            y = 700 if g.centroid.y < W / 2 else W - 700; x = R.choice((p.r[0] + 450, p.r[2] - 450)); (p.r[1] < 900 or p.r[3] > W - 900) and R.random() < .62 and chau(x, y, 0, R.uniform(700, 1300), st)
    for x in [350, 4550, 8700, 12950, 16500, 19600]:         # rèm: mỗi căn một màu, mỗi phòng kéo một mức
        for X, sg in ((x, 1), (L - x, -1)):
            for y in (230, W - 330):
                if R.random() < .6: G_ = gu(X + sg * 300, y); C_ = mt('v', G_['rem'], st_(X + sg * 300, y)); n = R.choice((4, 6, 9, 15)); [hop(C_, min(X + sg * j * 90, X + sg * (j * 90 + 66)), y + 35 * (j % 2), 10, max(X + sg * j * 90, X + sg * (j * 90 + 66)), y + 35 * (j % 2) + 25, HF - 20) for j in range(n)]
    for _ in range(9): p, g, st = R.choice([q for q in PH_ if q[2] < 4 and q[0].loai in ('sanh', 'nghi')] or PH_); nguoi(R.uniform(p.r[0] + 600, p.r[2] - 600), R.uniform(p.r[1] + 600, p.r[3] - 600), 10, 'nha')
    me = bpy.data.meshes.new('tang%d' % hat); v, f, mi = [], [], []
    for i, (m, (a, b)) in enumerate(KHOI.items()): o = len(v); v += a; f += [tuple(o + z_ for z_ in q) for q in b]; mi += [i] * len(b); me.materials.append(MT[m])
    me.from_pydata(v, [], f); me.polygons.foreach_set('material_index', mi); KHOI, OX, R = giu, ox, r0; ds, GHI = GHI, None; return me, ds
TANG_THAP = [(it_, f_) for it_ in (0, 1) for f_ in range(6, 44) if f_ not in M.VUON and Z[f_ + 1] < Z[45] - 78000]; HAT = {k: i for i, k in enumerate(TANG_THAP)}; NT = len(TANG_THAP)
MAU_T = [tang_mau(i) for i in range(NT + 5)]; print('số tầng nội thất riêng', NT)      # mỗi tầng nhìn thấy có nội thất riêng
VG_ = []
def xien(m, x, y, rx, ry, z0, z1, d0, d1):    # thanh nghiêng theo dáng tháp
    a = [(x - rx, y - ry), (x + rx, y - ry), (x + rx, y + ry), (x - rx, y + ry)]; day_quad(m, [[(a[i][0] + d0, a[i][1], z0), (a[(i + 1) % 4][0] + d0, a[(i + 1) % 4][1], z0), (a[(i + 1) % 4][0] + d1, a[(i + 1) % 4][1], z1), (a[i][0] + d1, a[i][1], z1)] for i in range(4)])
def doc(m, x, y, rx, ry, z0, z1, it, b=3400):
    n = max(1, round((z1 - z0) / b)); [xien(m, x, y, rx, ry, z0 + (z1 - z0) * k / n, z0 + (z1 - z0) * (k + 1) / n, M.lech(it, z0 + (z1 - z0) * k / n), M.lech(it, z0 + (z1 - z0) * (k + 1) / n)) for k in range(n)]
for it, OT in enumerate(M.THAP):
  for f in range(5, 45):
    OX = OT + M.lech(it, (Z[f] + Z[f + 1]) / 2); z0, z1 = Z[f], Z[f + 1]; vuon = f in M.VUON; ap = 6 <= f < 44 and not vuon
    if vuon:                             # vườn trên không: thoáng bốn mặt, cây và lối dạo
        q = [(x, y) for x, y in ((200, 200), (L - 200, 200), (L - 200, W - 200), (200, W - 200))]; day_quad('tr0', [[(x, y, z1 - 266) for x, y in q[::-1]]]); day_quad('co', [[(x, y, z0 + 8) for x, y in q]]); hop('dal', 800, 3600, z0, L - 800, 5200, z0 + 30); hop('van', 12600, 9000, z0, 33600, 16200, z1 - 270); [hop('dl', x, 4300, z1 - 330, x + 260, 4560, z1 - 275) for x in range(1500, 45000, 2400)]
        for x, y in M.COT: 0 < x < L and hop('trang', x - 260, min(max(y, 420), W - 420) - 260, z0, x + 260, min(max(y, 420), W - 420) + 260, z1 - 260)
        P5 = [(L / 2 + (x - L / 2) * 1.05, W / 2 + (y - W / 2) * 1.10) for x, y in M.vien(f + it * 9)]; tam('trang', P5, z0 - 300, z0 + 20); dai_dung('led', [(x * 1.0006, y - 20) for x, y in P5], z0 - 240, z0 - 130); dai_dung('kinh', P5, z0, z0 + 1200)
        VG_ += [(OX + L / 2 + (x - L / 2) * .97, W / 2 + (y - W / 2) * .95, z0, 'b') for x, y in chia(__import__('shapely').geometry.Polygon(P5), 950)] + [(OX + x + R.uniform(-500, 500), y + R.uniform(-500, 500), z0, 'c') for x in range(1500, 45000, 1900) for y in (700, 2400, 6800, 23200)] + [(OX + x, y, z0, 'b') for x in range(1200, 45000, 1300) for y in (3000, 5800)]; [nguoi(R.uniform(1000, L - 1000), R.uniform(3700, 5100), z0) for _ in range(9)]; continue
    dai_dung('kinh', PT, z0, z1 - 260)
    for i, (x, y) in enumerate(PT): thanh('khung', x, y, 32, z0, z1 - 260)
    for x, y in M.COT:
        if x in (0, L) or y in (0, W): xx, yy = min(max(x, 420), L - 420), min(max(y, 420), W - 420); hop('trang', xx - 280, yy - 280, z0, xx + 280, yy + 280, z1 - 260)
    if ap: me_, ds_ = MAU_T[HAT.get((it, f), NT + (f + it) % 5)]; o = bpy.data.objects.new('t', me_); sc.collection.objects.link(o); o.location = (OX / 1000, 0, z0 / 1000); [nguoi(x_, y_, z0 + z_, k_, h_) for x_, y_, z_, k_, h_ in ds_]
    else:                                # tầng tiện ích, sảnh ngắm cảnh
        q = [(x, y) for x, y in ((200, 200), (L - 200, 200), (L - 200, W - 200), (200, W - 200))]; day_quad('tr0', [[(x, y, z1 - 266) for x, y in q[::-1]]]); day_quad('sn0', [[(x, y, z0 + 6) for x, y in q]]); dai_dung('', chia(SB(9000, 9000, 37200, 16200), 2300), z0, z1 - 260, ds=lambda i, a, b: ('gd0', 'tg0', 'gd0', 'wc1')[i % 4])
        for x in range(2500, 45000, 3300): hop('sf0', x, 2500, z0, x + 1900, 3300, z0 + 450); hop('sf0', x, 3100, z0, x + 1900, 3300, z0 + 850); hop('gd0', x + 500, 1500, z0, x + 1300, 2100, z0 + 420); hop('dl', x + 800, 2400, z1 - 1500, x + 1100, 2700, z1 - 1200); nguoi(x + 2500, 1800 + R.uniform(-700, 2500), z0)
    V = M.vien(f + 1 + it * 9); tam('trang', V, z1 - 260, z1); Z[f + 1] < Z[45] - 79000 and dai_dung('led' if f % 6 == 5 else 'ledmo', [(x + (x - L / 2) * .0012, y + (y - W / 2) * .002) for x, y in V], z1 - 170, z1 - 100)
    if f < 44: dai_dung('kinh', [(x - (x - L / 2) * .004, y - (y - W / 2) * .006) for x, y in V], z1, z1 + 1100)
    if ap:
        for _ in range(6): x, y = V[R.randrange(len(V))]; x, y = x * .965 + .035 * L / 2, y * .955 + .045 * W / 2; hop('trang', x - 210, y - 210, z0, x + 210, y + 210, z0 + 380); VG_.append((OX + x, y, z0 + 330, 's'))
  OX = OT; [doc('ledcot', x, y, 100, 100, Z[5] + 3000, Z[45] + 1000, it) for x, y in ((-700, -700), (L + 700, -700), (L + 700, W + 700), (-700, W + 700))]
  # ---- sân thượng
  OX = OT + M.lech(it, Z[45]); zt = Z[45]; V = M.vien(45 + it * 9); hop('van', 0, 0, zt, L, W, zt + 40); dai_dung('kinh', [(L / 2 + (x - L / 2) * .99, W / 2 + (y - W / 2) * .985) for x, y in V], zt, zt + 1350); gx = (lambda x: x) if it == 0 else (lambda x: L - x)
  def H(m, x0, y0, z0, x1, y1, z1): a, b = sorted((gx(x0), gx(x1))); hop(m, a, y0, zt + z0, b, y1, zt + z1)
  H('dam', 15000, 15200, 0, 31000, 21500, 3600); H('co', 14600, 14800, 3600, 31400, 21900, 3900); H('led', 14600, 14760, 3480, 31400, 14840, 3580); VG_ += [(OX + gx(x), y, zt + 3900, 'c') for x in range(15800, 31000, 2700) for y in (16500, 20200)]
  for k in range(74):                    # cánh sen vươn lên ở mặt sau và cạnh ngoài
      x, y = ((k * 1100, W + 300) if k < 43 else (-300, W - (k - 43) * 780)); u = 1 - k / 43 if k < 43 else 1 - (k - 43) / 31; h = 2500 + 17500 * max(u, 0) ** 1.6; n_ = 7
      for j in range(n_): t0, t1 = j / n_, (j + 1) / n_; bx = lambda t: -2600 * u * t * t * (1 if it == 0 else -1); xien('trang', gx(x), y, 95, 95, zt + h * t0, zt + h * t1, bx(t0), bx(t1)); xien('vuong', gx(x), y - 130, 60, 40, zt + h * t0, zt + h * t1, bx(t0), bx(t1))
  if it == 0:                            # hồ bơi vô cực và vườn
      H('trang', 2600, -1350, 0, 43000, 5200, 1000); H('ho', 2800, -1300, 1000, 42800, 5000, 1015); H('hn', 2800, -1300, 1060, 42800, 5000, 1075); H('ledx', 2600, -1420, 820, 43000, -1350, 990); H('ledx', 2600, 5200, 40, 43000, 5260, 160)
      for x in range(3000, 42000, 2500): H('nem', x, 6300, 300, x + 800, 8200, 460); H('nem', x, 8000, 460, x + 800, 8200, 950); H('khung', x, 6300, 40, x + 800, 8200, 290)
      for x in range(4000, 41000, 7500): thanh('trang', x + 1600, 9600, 50, zt, zt + 2600); H('vai', x, 8300, 2600, x + 3200, 10900, 2720); H('led', x + 100, 8400, 2560, x + 3100, 10800, 2600)
      for _ in range(26): nguoi(R.uniform(3000, 42000), R.uniform(5400, 6200), zt, 'boi')
      for _ in range(16): nguoi(R.uniform(3500, 42000), R.uniform(-900, 4500), zt + 60, 'boi')
      VG_ += [(OX + x, 12800, zt, 'c') for x in range(1800, 45000, 2600)]
  else:                                  # bar club: mái nón lá, quầy bar, sàn nhảy, bàn DJ, đèn quét
      cx, cy, rn = 23100, 5600, 9200; n_ = 72
      for k in range(n_):
          a0, a1 = 2 * math.pi * k / n_, 2 * math.pi * (k + 1) / n_; pt = lambda a, q, z_: (cx + rn * q * math.cos(a), cy + rn * .82 * q * math.sin(a), zt + z_)
          for q0, q1 in ((1, .66), (.66, .33), (.33, .01)): day_quad('non', [[pt(a0, q0, 5000 + 6200 * (1 - q0)), pt(a1, q0, 5000 + 6200 * (1 - q0)), pt(a1, q1, 5000 + 6200 * (1 - q1)), pt(a0, q1, 5000 + 6200 * (1 - q1))]])
      for q0 in (1, .84, .68, .52, .36, .2): Pn = [(cx + rn * q0 * math.cos(2 * math.pi * k / 72), cy + rn * .82 * q0 * math.sin(2 * math.pi * k / 72)) for k in range(72)]; z_ = zt + 5000 + 6200 * (1 - q0); dai_dung('day' if q0 == 1 else 'led', Pn, z_ - 20, z_ + (150 if q0 == 1 else 70), lui=0)
      for k in range(8): a0 = 2 * math.pi * (k + .5) / 8; thanh('van', cx + rn * .9 * math.cos(a0), cy + rn * .74 * math.sin(a0), 130, zt, zt + 5500)
      Pb = [(cx + 3600 * math.cos(2 * math.pi * k / 40), cy + 2700 * math.sin(2 * math.pi * k / 40)) for k in range(40)]; tam('van', Pb, zt + 40, zt + 1050); tam('trang', [(cx + (x - cx) * 1.06, cy + (y - cy) * 1.07) for x, y in Pb], zt + 1050, zt + 1130); dai_dung('bang', [(cx + (x - cx) * 1.02, cy + (y - cy) * 1.02) for x, y in Pb], zt + 160, zt + 900); hop('led', cx - 900, cy - 600, zt + 1130, cx + 900, cy + 600, zt + 3400)
      for i in range(11):
          for j in range(7): hop(('ledx', 'tm3', 'bang', 'day', 'san1')[(i * 3 + j * 2) % 5], 34500 + i * 900, 1200 + j * 900, zt + 40, 35350 + i * 900, 2050 + j * 900, zt + 90)
      hop('khung', 36500, 8200, zt, 42500, 9600, zt + 1200); hop('bang', 36400, 8120, zt + 100, 42600, 8200, zt + 1100); hop('khung', 34500, 10600, zt, 44400, 10900, zt + 5200); hop('goc_dj', 34700, 10540, zt + 1500, 44200, 10600, zt + 5000)
      for x in range(3000, 13500, 2600): [(thanh('khung', x, y, 50, zt, zt + 1050), hop('trang', x - 420, y - 420, zt + 1050, x + 420, y + 420, zt + 1100), hop('day', x - 70, y - 70, zt + 1100, x + 70, y + 70, zt + 1300)) for y in (900, 4200, 7500, 10800)]
      for _ in range(170): nguoi(R.gauss(39000, 3000), R.gauss(4300, 1700), zt + 60, 'tiec', RN.gauss(0, .7))
      for _ in range(38): nhom(R.uniform(1500, 33500), R.uniform(-200, 12500), zt, 'tiec')
      for k, (dx_, dy_, m_) in enumerate(((-26, -9, 'ledx'), (-12, -14, 'tm3'), (4, -16, 'ledx'), (18, -10, 'tm3'), (30, -4, 'ledx'))): xien(m_, 39500, 10700, 45, 45, zt + 5200, zt + 62000, 0, dx_ * 1000)
      VG_ += [(OX + x, 13600, zt, 'c') for x in range(1800, 14500, 2600)]
for it, OX in enumerate(M.THAP):         # mành LED uốn theo dáng tháp
    d, g = 2750, 6000; zt, zd = Z[6] - 600, Z[45] + 300; w_ = L + 2 * d; zc = zd - 80000; anh_led(f'tranh{it}', 'tranh.png', 1, 0, (OX - d) / 1000, (OX + L + d) / 1000, zc / 1000, zd / 1000, 6.5, it + 1)
    B_ = 580
    for k in range(int(w_ / B_) + 1): x = -d + k * B_; doc(f'tranh{it}', x, -d, 115, 60, zc, zd, it); (x < g or x > L - g) and doc('manh', x, -d, 75, 40, zt, zc - 300, it)
    for k in range(int((d + g) / B_) + 1):
        a = -d + k * B_
        for x in (a, L - a): doc('manh', x, W + d, 75, 40, zt, zd, it)
        for y in (a, W - a): k and [doc('manh', x, y, 40, 75, zt, zd, it) for x in (-d, L + d)]
    for f in range(7, 46, 3): e = M.lech(it, Z[f]); hop('khung', -d + e, -d + 60, Z[f] - 160, L + d + e, -d + 120, Z[f] - 60)
    for z_ in (zt - 100, zd):
        e = M.lech(it, z_)
        for y in (-d, W + d): hop('khung', -d + e, y - 90, z_, L + d + e, y + 90, z_ + 160)
        for x in (-d, L + d): hop('khung', x - 90 + e, -d, z_, x + 90 + e, W + d, z_ + 160)
OX = 0
for i, x in enumerate((3000, 28000, 69000, 92500)): anh_led(f'mp{i}', f'qc{i}.png', 1, 0, x / 1000, x / 1000 + 13.2, 8.4, 17.2, 2.6); hop('khung', x - 250, -12720, 8150, x + 13450, -12600, 17450); hop(f'mp{i}', x, -12760, 8400, x + 13200, -12720, 17200)
za, zb, ya, yb = Z[M.CAU[0]], Z[M.CAU[1]], M.CAU[2], M.CAU[3]; e = -M.lech(0, za); xa, xb = L - e - 600, M.THAP[1] + e + 600      # cầu kính dáng thuyền
def la(q=1.0, n=22): c = (ya + yb) / 2; hw = lambda t: ((yb - ya) / 2 - 3800 + 3800 * math.sin(math.pi * t)) * q; ts = [k / n for k in range(n + 1)]; return [(xa + (xb - xa) * t, c - 2500 * math.sin(math.pi * t) - hw(t)) for t in ts] + [(xa + (xb - xa) * t, c - 2500 * math.sin(math.pi * t) + hw(t)) for t in ts[::-1]]
tam('trang', la(), za - 700, za); day_quad('sn0', [[(x, y, za + 8) for x, y in la(.98)]]); tam('trang', la(), Z[26] - 260, Z[26]); day_quad('sn0', [[(x, y, Z[26] + 8) for x, y in la(.98)]]); tam('trang', la(1.03), zb, zb + 400); day_quad('tr0', [[(x, y, zb - 8) for x, y in la(.98)[::-1]], [(x, y, Z[26] - 266) for x, y in la(.98)[::-1]]])
dai_dung('kinh', la(.985), za, Z[26] - 260); dai_dung('kinh', la(.985), Z[26], zb); [thanh('khung', x, y, 45, za, zb) for x, y in la(.99)[::2]]; [dai_dung(m_, la(q_), z_, z_ + 170) for m_, q_, z_ in (('ledx', 1.01, za - 520), ('led', 1.04, zb + 120), ('ledmo', 1.01, Z[26] - 190))]; dai_dung('kinh', la(1.02), zb + 400, zb + 1600); day_quad('co', [[(x, y, zb + 410) for x, y in la(1.0)]])
for _ in range(34): nguoi(R.uniform(xa + 1500, xb - 1500), R.uniform(ya + 1500, yb - 5000), R.choice((za, Z[26], zb + 400)))
for x in range(int(xa) + 2500, int(xb) - 2000, 2600): [hop('dl', x, y, q - 330, x + 300, y + 300, q - 275) for y in (4500, 8000, 12000) for q in (Z[26], zb)]
VG_ += [(x, y, zb + 400, 'b') for x, y in la(.93)] + [(x, y, zb + 400, 'c') for x in range(int(xa) + 2000, int(xb) - 1500, 2700) for y in (3500, 12500, 15500)]
e = M.lech(0, Z[45]); xa, xb = L + e + 1000, M.THAP[1] - e - 1000; hop('trang', xa - 1500, 6500, Z[45] - 500, xb + 1500, 11000, Z[45] + 45); [hop('kinh', xa - 800, y - 8, Z[45] + 45, xb + 800, y + 8, Z[45] + 1350) for y in (6500, 11000)]; hop('ledx', xa - 1500, 6440, Z[45] - 420, xb + 1500, 6500, Z[45] - 200); [nguoi(R.uniform(xa, xb), R.uniform(7000, 10500), Z[45] + 45) for _ in range(6)]      # cầu nối hai sân thượng
# mái khối đế: hồ bơi, sàn gỗ, sân thể thao, vườn
z = Z[5]; x0, y0, x1, y1 = M.HO_BOI; hop('van', -13000, -11400, z, 124000, -2800, z + 60); hop('trang', x0 - 400, y0 - 250, z, x1 + 400, y1 + 400, z + 130); hop('ho', x0, y0, z + 131, x1, y1, z + 150); hop('hn', x0, y0, z + 200, x1, y1, z + 215)
for a in ((x0 - 60, y0 - 60, x1 + 60, y0), (x0 - 60, y1, x1 + 60, y1 + 60)): hop('ledx', a[0], a[1], z + 130, a[2], a[3], z + 190)
for x in range(x0 + 500, x1 - 1000, 2300): hop('nem', x, -4200, z + 260, x + 800, -2300, z + 420); hop('nem', x, -2500, z + 420, x + 800, -2300, z + 900); hop('khung', x, -4200, z + 60, x + 800, -2300, z + 250)
for x in range(-11500, -1500, 4300):     # chòi nghỉ
    for p, q in ((0, 0), (3000, 0), (0, 3000), (3000, 3000)): hop('trang', x + p, -9600 + q, z, x + p + 130, -9470 + q, z + 2700)
    hop('trang', x - 150, -9750, z + 2700, x + 3280, -6320, z + 2850); hop('led', x, -9600, z + 2660, x + 3130, -6470, z + 2690); hop('nem', x + 500, -8000, z + 60, x + 2700, -6800, z + 650)
hop('san1', -19000, 8000, z, -4500, 32000, z + 40); hop('san2', -17500, 10000, z + 40, -6000, 30000, z + 60)
for a in ((-17500, 10000, -6000, 10120), (-17500, 29880, -6000, 30000), (-17500, 10000, -17380, 30000), (-6120, 10000, -6000, 30000), (-17500, 19940, -6000, 20060), (-11810, 14000, -11690, 26000), (-17500, 14000, -6000, 14120), (-17500, 25880, -6000, 26000)): hop('vach', a[0], a[1], z + 60, a[2], a[3], z + 70)
for x, y in ((-18500, 9000), (-18500, 31000), (-5000, 31000), (-5000, 9000)): thanh('khung', x, y, 70, z, z + 7000); hop('ledt', x - 500, y - 200, z + 7000, x + 500, y + 200, z + 7150)
hop('co', 48800, 2000, z, 61500, 34000, z + 120); hop('co', 113000, 2000, z, 129000, 34000, z + 120); hop('dal', -19500, -4000, z, -6000, 6000, z + 40)
for x in range(-18500, -7500, 3700):       # khu BBQ ngoài trời
    hop('khung', x, 3600, z, x + 2200, 4500, z + 900); hop('dotr', x + 250, 3750, z + 900, x + 1950, 4350, z + 930); hop('van', x, 200, z + 700, x + 2400, 1200, z + 780); [hop('van', x, y, z, x + 2400, y + 300, z + 430) for y in (-450, 1500)]; hop('day', x + 1100, 600, z + 780, x + 1250, 750, z + 960); [nguoi(x + R.uniform(0, 2400), R.choice((2300, 3000)), z, 'nha') for _ in range(3)]; [nguoi(x + q_, y_, z + 430, 'ngoi', a_) for q_ in (500, 1300, 2000) for y_, a_ in ((-300, 0), (1650, math.pi)) if RN.random() < .8]
    thanh('trang', x + 1200, 700, 40, z, z + 2500); tam('vai', [(x + 1200 + 1700 * math.cos(k * math.pi / 4), 700 + 1700 * math.sin(k * math.pi / 4)) for k in range(8)], z + 2500, z + 2580)
hop('khung', 49500, 30500, z, 60500, 30800, z + 6200); hop('goc_dj', 0, 0, 0, 1, 1, 1); hop('dal', 54400, 2000, z + 120, 56000, 34000, z + 150)
# quảng trường, đường, kè sông
hop('dal', -500000, -34000, -400, 500000, 60000, 0); hop('nhua', -900000, 60000, -400, 2500000, 1900000, -50); hop('nhua', -500000, -48000, -400, 500000, -34000, -60); hop('dal', -500000, -62000, -5000, 500000, -48000, 0); hop('trang', -500000, -62300, -700, 500000, -61900, 250); hop('ledx', -500000, -62340, -620, 500000, -62300, -430)
for m, y0_, y1_ in (('dotr', -47200, -42000), ('trx', -40300, -35000)):      # vệt đèn xe kiểu phơi sáng
    for _ in range(150): a_, y_, l_, z_ = R.uniform(-440000, 400000), y0_ + (R.randrange(3) + .5 + R.uniform(-.24, .24)) * (y1_ - y0_) / 3, R.uniform(25000, 110000), R.uniform(450, 1100); hop(m, a_, y_, z_, a_ + l_, y_ + 55, z_ + 55)
for x in range(-460000, 460000, 14000):
    for y in (-49500, -33000): thanh('khung', x, y, 60, 0, 6500); hop('den', x - 260, y - 260, 6500, x + 260, y + 260, 6900)
for x in range(-460000, 460000, 2000): thanh('khung', x, -61500, 25, 0, 1050)
hop('khung', -460000, -61530, 1000, 460000, -61470, 1060)
for x in range(-60000, 170000, 7600): hop('trang', x, -58500, 0, x + 3200, -56000, 2600); hop(('tm3', 'tm0', 'bang', 'tm2')[x // 7600 % 4], x + 120, -58560, 900, x + 3080, -58500, 2100); hop('day', x - 100, -58900, 2600, x + 3300, -55800, 2660)
for k in range(9): r = 900 + 300 * k; hop('ledx', 49000 + k * 1500, -24500, 0, 49100 + k * 1500, -24400, 2600 + int(1500 * math.sin(k * math.pi / 8)))
hop('trang', 47000, -27000, 0, 63000, -22000, 450); hop('ho', 47400, -26600, 450, 62600, -22400, 480)
# người: khối dáng đơn giản, chỉ để tạo nhộn nhịp
for _ in range(900): nguoi(R.gauss(55000, 48000), R.uniform(-33000, -13500), 0)
for _ in range(170): nhom(R.gauss(55000, 42000), R.uniform(-32000, -14500), 0)
for _ in range(900): nguoi(R.gauss(55000, 75000), R.uniform(-61000, -49000), 0)
for _ in range(110): nguoi(R.uniform(-13000, 122000), R.choice((R.uniform(-4500, -2900), R.uniform(-11300, -11000) if 0 else R.uniform(-4400, -2900))), z + 60, 'boi')
for _ in range(14): nguoi(R.uniform(-17000, -6500), R.uniform(11000, 29000), z + 60)
# bảng tên và logo
import logo as LG
vl('chuvang', (.95, .72, .36), .5, 0, 1.5, (1, .76, .36), 5); vl('chuhong', (.95, .4, .55), .5, 0, 1.5, (1, .25, .45), 5)
PHONG = bpy.data.fonts.load(chung.PHONG)
def chu3d(t, rong, x, y, z, m='chuvang', day=350):     # chữ nổi phát sáng quay ra sông: x giữa, z chân chữ, rộng cho trước; trả về chiều cao
    c = bpy.data.curves.new('chu', 'FONT'); c.body = t; c.font = PHONG; c.align_x = 'LEFT'; c.size = 1; c.space_character = 1.04; o = bpy.data.objects.new('chu', c); sc.collection.objects.link(o); bpy.context.view_layer.update()
    b = [tuple(q) for q in o.bound_box]; x0, x1 = min(q[0] for q in b), max(q[0] for q in b); y0, y1 = min(q[1] for q in b), max(q[1] for q in b); k = rong / 1000 / (x1 - x0); c.size = k; c.extrude = day / 2000; c.materials.append(MT[m]); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (x / 1000 - k * (x0 + x1) / 2, y / 1000, z / 1000 - k * y0); return (y1 - y0) * k * 1000
def logo3d(x, y, z, cao, day=350):                     # logo nổi: x giữa, z chân sóng
    k = cao / 1.15
    for i, p in enumerate(LG.logo()):
        P = [(x + a * k, z + (b + .16) * k) for a, b in p.exterior.coords[:-1]]; P = P if p.exterior.is_ccw else P[::-1]; m = 'chuhong' if i in (1, 4) else 'chuvang'; n = len(P)
        day_quad(m, [[(a, y - day / 2, b) for a, b in P], [(a, y + day / 2, b) for a, b in P[::-1]]] + [[(*P[j], 0), (*P[(j + 1) % n], 0)] and [(P[j][0], y - day / 2, P[j][1]), (P[j][0], y + day / 2, P[j][1]), (P[(j + 1) % n][0], y + day / 2, P[(j + 1) % n][1]), (P[(j + 1) % n][0], y - day / 2, P[(j + 1) % n][1])] for j in range(n)])
zb_ = Z[45] + 6200; h1 = chu3d('TWIN TOWER', 21500, 55600, 6300, zb_); h2 = chu3d('LOTUS', 21500, 55600, 6300, zb_ + h1 + 900); logo3d(55600, 6300, zb_ + h1 + h2 + 2000, 12500); print('bảng nóc cao', round(h1 + h2 + 14500))
for q in range(int(43600), 67000, 3830): thanh('khung', q, 6700, 90, Z[45], zb_ + h1 + h2 + 1200)
for z_ in (zb_ - 250, zb_ + h1 + 350, zb_ + h1 + h2 + 1200): hop('khung', 43200, 6620, z_, 67000, 6780, z_ + 180)
for q in (-3500, 3500): thanh('khung', 55100 + q, 6700, 90, zb_ + h1 + h2, zb_ + h1 + h2 + 8500)
hop('khung', 42800, -12720, 8150, 67400, -12600, 17450); logo3d(48300, -12830, 9500, 6600, 160); h1 = chu3d('TWIN TOWER', 12600, 60000, -12830, 10100, day=160); chu3d('LOTUS', 12600, 60000, -12830, 10100 + h1 + 800, day=160)
# thành phố
hop('nhua', -9000000, -46000, -900, 9000000, 9000000, -450)
for _ in range(900): x = -R.uniform(150, 1500) * 1000; y = R.uniform(34, 1000) * 1000; h = R.choice((R.uniform(12, 34), R.uniform(20, 70), R.uniform(50, 120))) * 1000; hop('ct%d' % R.randrange(3), x, y, 0, x + R.uniform(15, 32) * 1000, y + R.uniform(15, 30) * 1000, h)
for _ in range(1500):
    d = R.random() ** 1.4; y = 75000 + 1500000 * d; x = R.uniform(-1, 1) * (260000 + y * .75); h = R.choice((R.uniform(14, 38), R.uniform(25, 75), R.uniform(60, 135) if R.random() < .55 else 30)) * 1000; a, b = R.uniform(14, 34) * 1000, R.uniform(14, 30) * 1000; m = 'ct%d' % R.randrange(3)
    if abs(x - 55000) < 125000 and y < 130000: h = min(h, R.uniform(19000, 30000))
    hop(m, x, y, 0, x + a, y + b, h); R.random() < .25 and hop(R.choice(('ledmo', 'ledx', 'led', 'bang')), x - 100, y - 100, h - 900, x + a + 100, y + b + 100, h - 300); h > 90000 and thanh('dotr', x + a / 2, y + b / 2, 500, h + 3000, h + 4000)
for x in list(range(-430000, -170000, 27000)) + list(range(172000, 520000, 27000)):
    h = R.uniform(16, 70) * 1000; b = R.uniform(18, 24) * 1000; hop('ct%d' % R.randrange(3), x, -20000 + R.uniform(0, 8000), 0, x + b, 25000, h); hop(R.choice(('tm0', 'tm1', 'tm3', 'bang')), x, -12100 - 8000, 500, x + b, -12000 - 7900, 4200)
for x in range(172000, 560000, 30000): hop('ct%d' % R.randrange(3), x, 34000, 0, x + 23000, 58000, R.uniform(28, 95) * 1000)
for x in range(-220000, -110000, 26000): h = R.uniform(9, 15) * 1000; hop('ct%d' % (x // 26000 % 3), x, 4000, 0, x + 21000, 24000, h); hop('tm%d' % (x // 26000 % 3), x + 500, 3900, 500, x + 20500, 3999, 4600); hop('tm1', x + 500, 3900, 5600, x + 20500, 3999, h - 1200); hop('led', x, 3800, h - 400, x + 21000, 3990, h - 200)
for _ in range(420): x = R.uniform(-900, 1900) * 1000; y = -R.uniform(560, 1000) * 1000; h = R.uniform(12, 110) * R.random() * 1000 + 10000; hop('ct%d' % R.randrange(3), x, y, 0, x + R.uniform(16, 34) * 1000, y + 22000, h)
for _ in range(260): x = R.uniform(620, 1500) * 1000; y = -R.uniform(40, 560) * 1000; h = R.uniform(15, 130) * R.random() * 1000 + 12000; hop('ct%d' % R.randrange(3), x, y, 0, x + 24000, y + R.uniform(16, 34) * 1000, h)
hop('dal', 600000, -600000, -3500, 1900000, -40000, 0)
hop('dal', -900000, -1100000, -3500, 2500000, -520000, 0)
# thuyền
def thuyen(x, y, l):
    zz = -3000; b = 6000; mui = lambda e, z: [(x + e, y + e), (x + l * .78, y + e), (x + l * .92, y + b * .22 + e * .3), (x + l - e, y + b / 2), (x + l * .92, y + b * .78 - e * .3), (x + l * .78, y + b - e), (x + e, y + b - e)]
    tam('dam', mui(500, 0), zz - 600, zz + 500); tam('trang', mui(0, 0), zz + 500, zz + 1500); tam('van', mui(300, 0), zz + 1500, zz + 1900); dai_dung('ledx', mui(-60, 0), zz + 420, zz + 520); dai_dung('led', mui(-50, 0), zz + 1780, zz + 1900)
    for k in range(2):
        z1 = zz + 1900 + 2900 * k; xa, xb = x + l * (.06 + .06 * k), x + l * (.76 - .14 * k); hop('tm1' if k else 'tm0', xa, y + 900, z1, xb, y + b - 900, z1 + 2500); hop('trang', xa - 500, y + 500, z1 + 2500, xb + 900, y + b - 500, z1 + 2900); hop('bang' if k else 'led', xa - 500, y + 440, z1 + 2600, xb + 900, y + 500, z1 + 2780)
        for q in range(int((xb - xa) / 1500) + 1): hop('khung', xa + q * 1500, y + 800, z1, xa + q * 1500 + 260, y + 900, z1 + 2500); hop('khung', xa, y + 790, z1, xb, y + 899, z1 + 900)
    z1 = zz + 7700
    for q in range(8): thanh('khung', x + l * (.16 + .05 * q), y + 900, 40, z1, z1 + 2300); hop('day', x + l * (.16 + .05 * q) - 90, y + 810, z1 + 2300, x + l * (.16 + .05 * q) + 90, y + 990, z1 + 2480)
    for q in range(26): nguoi(x + R.uniform(.14, .55) * l, y + R.uniform(1300, 5600), z1)
thuyen(-84000, -120000, 44000); thuyen(40000, -92000, 36000); thuyen(100000, -150000, 24000)
for m, (v, f) in KHOI.items(): me = bpy.data.meshes.new(m); me.from_pydata(v, [], f); me.materials.append(MT[m]); sc.collection.objects.link(bpy.data.objects.new(m, me))
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -1062, -3)); o = bpy.context.object; o.scale = (6000, 2000, 1); bpy.ops.object.transform_apply(location=True, scale=True); o.data.materials.append(MT['song'])
# ---- cây
g = 0; exec(src[src.index('def cay(ten'):src.index("C = [cay('c%d'")]); 
def dua(ten, h, hat, la=17, dai=2.9):
    Q = random.Random(hat); v, f, mi = [], [], []; ng = .9 * (Q.random() - .3); P = lambda t: Vector((ng * t * t, .2 * t * t, h * t))
    for k in range(15):
        r = .15 - .05 * k / 14 + (.03 if k % 2 else 0); c = P(k / 14); v += [tuple(c + Vector((r * math.cos(i * math.pi / 5), r * math.sin(i * math.pi / 5), 0))) for i in range(10)]
        if k: o = len(v) - 20; [(f.append((o + i, o + (i + 1) % 10, o + 10 + (i + 1) % 10, o + 10 + i)), mi.append(0)) for i in range(10)]
    T = P(1)
    for a in range(la):
        g0 = a * 2.4; nang = .95 - 1.25 * a / la; d = Vector((math.cos(g0), math.sin(g0), 0)); n = Vector((-d.y, d.x, 0)); q = T.copy(); el = nang + .25; N = 30
        for k in range(N):
            st = dai / N; u = d * math.cos(el) + Vector((0, 0, math.sin(el))); q2 = q + u * st; el -= .052 + .0012 * k; w = .62 * math.sin(math.pi * min(1, (k + 2) / (N + 1)) ** .7) + .05
            for s in (-1, 1): e = q + n * s * w + u * .28 - Vector((0, 0, .22 * w + .05 * Q.random())); o = len(v); v += [tuple(q), tuple(q + u * .055), tuple(e)]; f.append((o, o + 1, o + 2)); mi.append(1 + (Q.random() < .35))
            o = len(v); v += [tuple(q - n * .015), tuple(q + n * .015), tuple(q2 + n * .015), tuple(q2 - n * .015)]; f.append((o, o + 1, o + 2, o + 3)); mi.append(2); q = q2
    me = bpy.data.meshes.new(ten); me.from_pydata(v, [], f); [me.materials.append(MT[k]) for k in ('than', 'la3', 'la2')]; me.polygons.foreach_set('material_index', mi); return me
C = [cay('c%d' % i, 7 + i, 2.8, i, so=9000, co=.11) for i in range(3)]; bui = cay('bui', 1, .7, 5, 'la2', 2500, .06); hoa = cay('hoa', 4.4, 1.9, 9, 'hoa', 8000, .08); DU = [dua('d%d' % i, 6 + i, i) for i in range(3)]
CAY = os.environ.get('CAY_BLEND', '../assets/jacaranda_tree.blend')      # không bắt buộc: cây jacaranda_tree của Poly Haven (CC0), tải tại polyhaven.com; thiếu thì dùng cây tự dựng
if os.path.exists(CAY):
    with bpy.data.libraries.load(CAY) as (a_, b_): b_.meshes = [k for k in a_.meshes if k == 'jacaranda_tree_LOD1'] or a_.meshes
    JA = max((k for k in b_.meshes if k), key=lambda k: len(k.polygons)); KJ = 1
else: JA = C[0]; KJ = 2
dd = lambda me, x, y, z, s=1: setattr(dat(me, x, y, s), 'location', (x, y, z))
for i, x in enumerate(range(-440, 460, 11)): dd(*((JA, x + R.uniform(-1, 1), -53, 0, R.uniform(.34, .42) * KJ) if i % 3 == 0 else (R.choice(C), x + R.uniform(-1, 1), -53, 0, R.uniform(.7, .92))))
for x in list(range(-34, 12, 8)) + list(range(72, 150, 8)): [dd(R.choice(DU), x, y, 0, 1.15) for y in (-18, -30)]
zz = Z[5] / 1000
for x in range(-12, 124, 6): dd(R.choice(DU), x + .5, -2.0, zz, .62) if x % 12 else None
for k in range(34): dd(R.choice(C + [hoa]), R.uniform(49.5, 61) if k % 2 else R.uniform(114, 128), R.uniform(3, 33), zz, R.uniform(.45, .7))
for x_ in (-19.2, -6.4): [dd(R.choice([hoa, C[0]]), x_, y_, zz, .42) for y_ in (-3, 0, 3)]
for x_, y_, z_, k_ in VG_: dd(bui if k_ in 'bs' else R.choice(C + [hoa]), x_ / 1000, y_ / 1000, z_ / 1000, R.uniform(.7, .95) if k_ == 'b' else R.uniform(.28, .42) if k_ == 's' else R.uniform(.26, .36))
for x in range(-19, 130, 2): dd(bui, x, -11.6, zz, .7) if not 21 < x < 89 else None
for x in range(-150, -26, 9): [dd(JA, x + R.uniform(-2, 2), y, 0, R.uniform(.4, .6) * KJ) for y in (-24, -10, 4, 30, 42) if R.random() < .75]
# dây đèn quanh cây dừa quảng trường
def cham(ds, m, r):
    v, f = [], []
    for x, y, z in ds: o = len(v); v += [(x + r, y, z), (x - r, y, z), (x, y + r, z), (x, y - r, z), (x, y, z + r), (x, y, z - r)]; f += [tuple(o + i for i in q) for q in ((0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5))]
    me = bpy.data.meshes.new('cham'); me.from_pydata(v, [], f); me.materials.append(MT[m]); sc.collection.objects.link(bpy.data.objects.new('cham', me))
cham([(x + .25 * math.cos(k), y + .25 * math.sin(k), .3 + k * .22) for x in list(range(-34, 12, 8)) + list(range(72, 150, 8)) for y in (-18, -30) for k in range(26)], 'day', .06)
cham([(x + t * 8, y, 6.2 - 1.6 * math.sin(math.pi * t)) for x in list(range(-34, 6, 8)) + list(range(72, 142, 8)) for y in (-18, -30) for t in [k / 16 for k in range(17)]], 'day', .09)
cham([(R.gauss(x, 1.6), R.gauss(-52.5, 1.2), R.uniform(3.4, 7)) for x in range(-190, 300, 9) for _ in range(28)], 'day', .055)
def den(x, y, z, e, mau=(1, .74, .45), r=.5): l = bpy.data.lights.new('l', 'POINT'); l.energy = e; l.color = mau; l.shadow_soft_size = r; o = bpy.data.objects.new('l', l); sc.collection.objects.link(o); o.location = (x, y, z); o.visible_glossy = r < 1 and z < 20
for x in range(-32, 150, 14): den(x, -24, 7, 2600); den(x + 6, -55, 7, 1800)
for x in (46, 55, 64): den(x, 4, Z[M.CAU[1]] / 1000 + 4, 900)
for x in (4, 18, 32, 46): den(x, 3, Z[45] / 1000 + 5, 1500, (.6, .85, 1)); den(x, 10, Z[45] / 1000 + 4, 1300)
for x in (64, 74): den(x, 5, Z[45] / 1000 + 4, 1400)
den(82.5, 5.6, Z[45] / 1000 + 3.6, 2600); den(99, 4, Z[45] / 1000 + 5, 2600, (1, .2, .7)); den(94, 2, Z[45] / 1000 + 5, 1800, (.2, .5, 1))
[den(x, y, z_ / 1000 + 2.6, 260, (1, .92, .75)) for f_ in M.VUON for z_ in (Z[f_],) for x in (2, 14, 28, 40, 68, 80, 94, 106) for y in (1,)]
for x in range(-150, -26, 16): den(x, -16, 6, 1500, (1, .86, .6)); den(x + 6, 14, 6, 1500, (1, .86, .6))
for x in range(26, 88, 9): den(x, -8, zz + .8, 700, (.2, .75, 1), .4)
for x, y in ((-12, 20), ): den(x, y, zz + 9, 6000, (.85, .92, 1), 1)
for x, y in ((-10, 1), (-3, 12), (4, -2.5), (18, -2.5), (40, -2.5), (55, 10), (55, 24), (70, -2.5), (95, -2.5), (121, 10), (121, 26), (-8, -5)): den(x, y, zz + 4, 2600)
# ---- pháo hoa
MF = {'vang': ((1, .55, .12), 1), 'do': ((1, .06, .05), 1.2), 'hong': ((1, .1, .45), 1.1), 'xanh': ((.08, .4, 1), 1.3), 'ngoc': ((.05, 1, .55), 1), 'bac': ((.9, .92, 1), .9), 'tim': ((.5, .12, 1), 1.3)}
for k, (c, e) in MF.items(): [vl(f'ph_{k}{j}', c, .5, 0, e * q) for j, q in enumerate((.9, 2.3, 5))]; vl(f'ph_{k}3', tuple(.5 + .5 * a for a in c), .5, 0, 16 * e)
def phao(x, y, z, r, mau, n=170, tua=.55, mau2=None, hat=0):
    Q = random.Random(hat); cam = Vector(P_CAM); c = Vector((x, y, z)); B = {j: ([], []) for j in range(4)}
    for i in range(n):
        g1 = math.acos(1 - 2 * (i + .5) / n); g2 = math.pi * (1 + 5 ** .5) * i; d = Vector((math.cos(g2) * math.sin(g1), math.sin(g2) * math.sin(g1), math.cos(g1))) + Vector([Q.gauss(0, .04) for _ in range(3)]); R1 = r * Q.uniform(.86, 1.05)
        vt = lambda t: c + d * R1 * (1 - math.exp(-2.4 * t)) / .909 - Vector((0, 0, .2 * r * t * t)); ts = [1 - tua + tua * k / 12 for k in range(13)]
        for k in range(12):
            a, b = vt(ts[k]), vt(ts[k + 1]); u = (b - a).normalized(); s = u.cross(cam - a).normalized() * r * (.0016 + .0052 * (k / 12) ** 1.5); v, f = B[0 if k < 4 else 1 if k < 8 else 2]; o = len(v); v += [tuple(a - s), tuple(a + s), tuple(b + s), tuple(b - s)]; f.append((o, o + 1, o + 2, o + 3))
        a = vt(1.0); s = r * .012; v, f = B[3]; o = len(v); e = (cam - a).normalized(); p = e.orthogonal().normalized() * s; q = e.cross(p); v += [tuple(a + p), tuple(a + q), tuple(a - p), tuple(a - q)]; f.append((o, o + 1, o + 2, o + 3))
    for j, (v, f) in B.items(): me = bpy.data.meshes.new('ph'); me.from_pydata(v, [], f); me.materials.append(MT[f'ph_{(mau2 or mau) if j > 1 else mau}{j}']); sc.collection.objects.link(bpy.data.objects.new('ph', me))
    if n > 100: den(x, y - 6, z, 60 * r * r, MF[mau][0], 6)
def duoi(x, y, z0, z1, mau):              # vệt bắn lên
    v, f = [], []; n = 24
    for k in range(n): t0, t1 = k / n, (k + 1) / n; w = .06 + .16 * t0; xa, xb = (x + 3 * math.sin(2 * t) for t in (t0, t1)); o = len(v); v += [(xa - w, y, z0 + (z1 - z0) * t0), (xa + w, y, z0 + (z1 - z0) * t0), (xb + w, y, z0 + (z1 - z0) * t1), (xb - w, y, z0 + (z1 - z0) * t1)]; f.append((o, o + 1, o + 2, o + 3))
    me = bpy.data.meshes.new('d'); me.from_pydata(v, [], f); me.materials.append(MT[f'ph_{mau}1']); sc.collection.objects.link(bpy.data.objects.new('d', me))
PH = [(230, 40, 120, 42, 'vang', 200, .7, None), (330, -60, 150, 50, 'hong', 200, .5, 'vang'), (190, 90, 175, 30, 'xanh', 150, .5, 'bac'), (430, 60, 120, 44, 'bac', 180, .6, 'xanh')] if not SONG else [(-34, 70, 214, 42, 'vang', 210, .7, None), (152, 90, 220, 48, 'hong', 220, .5, 'vang'), (56, 130, 262, 46, 'bac', 200, .6, 'xanh'), (-74, 80, 150, 30, 'xanh', 150, .5, 'bac'), (156, 60, 142, 30, 'vang', 170, .75, None), (2, 110, 276, 26, 'do', 130, .45, 'vang'), (198, 110, 168, 28, 'tim', 150, .5, 'hong'), (-86, 90, 232, 28, 'ngoc', 140, .5, 'bac'), (56, 90, 150, 13, 'hong', 110, .5, 'vang'), (118, 80, 268, 24, 'do', 120, .5, 'vang'), (150, 70, 96, 14, 'ngoc', 101, .5, None)]
for i, p in enumerate(PH): phao(*p, hat=i); SONG and i < 7 and duoi(p[0], p[1], 20, p[2] - 4, 'vang')
for i, p in enumerate(((-60, -560, 190, 62, 'vang', 200, .7, None), (90, -600, 235, 70, 'xanh', 200, .6, 'bac'), (230, -540, 180, 60, 'hong', 200, .6, 'vang'), (20, -640, 120, 44, 'tim', 170, .6, 'hong'), (150, -520, 105, 40, 'vang', 170, .7, None), (-150, -500, 130, 50, 'ngoc', 170, .6, 'bac'))): phao(*p, hat=40 + i)      # sau máy ảnh, chỉ để soi lên kính
# ---- trời đêm
wd = sc.world = bpy.data.worlds.new('w'); wd.use_nodes = True; N, K = wd.node_tree.nodes, wd.node_tree.links.new; mk = lambda k: N.new('ShaderNode' + k); bg = N['Background']; tc, sx, rp, no, cr, mx, mp = [mk(k) for k in ('TexCoord', 'SeparateXYZ', 'ValToRGB', 'TexNoise', 'ValToRGB', 'Mix', 'Mapping')]
K(tc.outputs['Generated'], sx.inputs[0]); K(sx.outputs[2], rp.inputs[0]); dai(rp, [(0, (.42, .2, .26)), (.07, (.27, .15, .3)), (.2, (.09, .09, .26)), (.45, (.03, .045, .16)), (1, (.01, .016, .07))]); mp.inputs['Scale'].default_value = (1.4, 1.4, 5); K(tc.outputs['Generated'], mp.inputs[0]); K(mp.outputs[0], no.inputs['Vector']); no.inputs['Scale'].default_value = 1.6; no.inputs['Detail'].default_value = 8
K(no.outputs[0], cr.inputs[0]); e = cr.color_ramp.elements; e[0].position, e[1].position = .48, .78; e[1].color = (.5, .5, .5, 1); mx.data_type = 'RGBA'; K(cr.outputs[0], mx.inputs[0]); K(rp.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (.3, .17, .3, 1); K(mx.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = .85
s = bpy.data.lights.new('trang', 'SUN'); s.energy = .8; s.color = (.55, .68, 1); s.angle = .03; o = bpy.data.objects.new('trang', s); sc.collection.objects.link(o); o.rotation_euler = Vector((.75, .5, -.62)).to_track_quat('-Z', 'Y').to_euler()     # trăng: bóng nhẹ, tách khối
# ---- máy ảnh
c = bpy.data.cameras.new('c'); c.clip_end = 6000; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; p = Vector(P_CAM); o.location = p
if GOC == 'song': c.lens = 41; t = Vector((57, 8, 17)); c.shift_y = .245
elif GOC == 'can': c.lens = 52; t = Vector((20, 0, 54.6))
elif GOC == 'noc': c.lens = 44; c.shift_x = .049; c.shift_y = -.045; t = Vector((62, 5, 169))      # khung hình tránh đường chân trời
else: c.lens = 26; t = Vector((24, 0, 26)); 
o.rotation_euler = (t - p).to_track_quat('-Z', 'Y').to_euler()
sc.render.engine = 'CYCLES'; y = sc.cycles; y.samples = MAU; y.use_adaptive_sampling = True; y.adaptive_threshold = .012; y.use_denoising = True; y.max_bounces = 6; y.transparent_max_bounces = 24; y.sample_clamp_indirect = 3; y.caustics_refractive = y.caustics_reflective = False
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'; sc.view_settings.exposure = -.2
f = os.path.abspath(f'../ra/{GOC}.png'); sc.render.resolution_x, sc.render.resolution_y = RONG, CAO; im = sc.render.image_settings; im.file_format = 'PNG'; im.color_depth = '16'; sc.render.filepath = f; bpy.ops.render.render(write_still=True); print('XONG', f)
