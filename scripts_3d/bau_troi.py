# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Trời, nắng, đêm, mưa rào. Nền trời là ảnh chụp thật 360 độ của Poly Haven (CC0) trong troi/; mặt trời đã tách thành đèn đúng hướng, đúng màu.
    trua mây trắng, nắng cao 48 độ | nang trời trong, nắng xiên 28 độ | hoang_hon | chang_vang | dem trăng thấp | mua âm u
    troi('nang', az=-120)      az: hướng mặt trời (độ, 0 là +x, 90 là +y)        mua_rao()      mưa rào, mặt đất ướt"""
import bpy, json, math, os, random
from mathutils import Vector, Matrix
import nen3d as K
T = os.path.join(K.GOC, '..', 'troi'); LUM = (.2126, .7152, .0722)
# tổng độ rọi ngang mong muốn, phơi sáng, nét màu, khoảng cách khí mờ
BO = dict(trua=(5.6, .30, 'AgX - High Contrast', 900), nang=(5.2, .45, 'AgX - High Contrast', 800), hoang_hon=(2.2, .45, 'AgX - Medium High Contrast', 600), chang_vang=(.9, .75, 'AgX - Medium High Contrast', 650), dem=(.16, 1.3, 'AgX - Medium High Contrast', 480), mua=(2.8, .45, 'AgX - Medium High Contrast', 260))
def co_troi(): return os.path.exists(os.path.join(T, 'troi.json'))
def troi(ten='trua', az=-118, sang=None, manh=1.0, nang=1.0):
    if not os.path.exists(os.path.join(T, ten + '.exr')): print(f'Bản gọn không kèm trời "{ten}", dùng trời trưa'); ten = 'trua'
    D = json.load(open(os.path.join(T, 'troi.json'), encoding='utf8'))[ten]; tong, ev, net, khi = BO.get(ten, BO['trua']); L = lambda c: sum(a * b for a, b in zip(c, LUM)); cao = math.radians(D['cao']); k = tong * manh / (L(D['nang']) * math.sin(cao) + L(D['troi'])); sc = K.sc
    [bpy.data.objects.remove(o) for o in list(sc.objects) if o.name.startswith('nang')]; w = sc.world = bpy.data.worlds.new('troi'); w.use_nodes = True; N, J = w.node_tree.nodes, w.node_tree.links.new; n = lambda t, **q: (lambda r: ([setattr(r, a, b) for a, b in q.items()], r)[1])(N.new('ShaderNode' + t)); bg = N['Background']
    def t(op, *a):
        r = n('Math', operation=op)
        for i, v in enumerate(a): J(v, r.inputs[i]) if isinstance(v, bpy.types.NodeSocket) else setattr(r.inputs[i], 'default_value', v)
        return r.outputs[0]
    g, s = n('TexCoord'), n('SeparateXYZ'); J(g.outputs['Generated'], s.inputs[0]); x, y, z = s.outputs; u = t('FRACT', t('ADD', t('SUBTRACT', D['u'] + math.radians(az) / (2 * math.pi), t('DIVIDE', t('ARCTAN2', y, x), 2 * math.pi)), 2)); v = t('MINIMUM', t('MAXIMUM', t('DIVIDE', t('ARCSINE', z), math.pi / 2), .0008), .9992)
    c = n('CombineXYZ'); J(u, c.inputs[0]); J(v, c.inputs[1]); a = n('TexImage', extension='REPEAT', interpolation='Cubic'); a.image = bpy.data.images.load(os.path.abspath(os.path.join(T, ten + '.exr')), check_existing=True); J(c.outputs[0], a.inputs[0]); m = n('Mix', data_type='RGBA'); J(t('GREATER_THAN', z, 0), m.inputs[0]); m.inputs[7].default_value = (0, 0, 0, 1); d_ = n('Mix', data_type='RGBA'); J(t('MINIMUM', 1, t('MULTIPLY', t('ABSOLUTE', z), 9)), d_.inputs[0]); d_.inputs[6].default_value = (*[q * .80 for q in D['chan']], 1); d_.inputs[7].default_value = (*[q * c_ for q, c_ in zip(D['chan'], (.26, .27, .22))], 1); J(d_.outputs[2], m.inputs[6]); J(a.outputs[0], m.inputs[7]); J(m.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = k
    e = L(D['nang']) * k * nang
    if e > .02: q = max(D['nang']); K._nang(az, D['cao'], q * k * nang, tuple(i / q for i in D['nang']), .00935)      # đường kính góc mặt trời 0,53 độ
    sc.view_settings.exposure = ev if sang is None else sang; sc.view_settings.look = net; sc['khi_xa'] = khi; sc['troi'] = ten; sc['az'] = az; sc['toi'] = dict(hoang_hon=.55, chang_vang=.9, dem=1.0).get(ten, 0); sc['uot'] = 0; sc['mua'] = 0; return D
TEN = dict(trua='trời xanh mây trắng', nang='nắng xiên', hoang_hon='hoàng hôn', chang_vang='chạng vạng, vừa lên đèn', dem='đêm trăng', mua='mưa rào')
def theo(ten):
    """Đổi trời của cảnh đang dựng, giữ hướng nắng cũ."""
    if ten not in TEN: raise SystemExit(f'Không có trời {ten}. Có: {", ".join(TEN)}')
    az = K.sc.get('az', -118); khi = K.sc.get('khi_xa', 0); mua_rao(az) if ten == 'mua' else troi(ten, az)
    if khi == 0: K.sc['khi_xa'] = 0
def _o_den(ma, manh):
    if not manh and not ma.get('len_den'): return
    if not ma.get('len_den'):
        ma['len_den'] = 1; N, J = ma.node_tree.nodes, ma.node_tree.links.new; n = lambda t, **q: (lambda r: ([setattr(r, a, b) for a, b in q.items()], r)[1])(N.new('ShaderNode' + t)); x = next(q for q in N if q.bl_idname == 'ShaderNodeMixShader'); g, m, w, s = n('NewGeometry'), n('VectorMath', operation='DIVIDE'), n('TexWhiteNoise'), n('SeparateColor'); f = n('VectorMath', operation='FLOOR'); m.inputs[1].default_value = (3.3, 3.3, 3.3); J(g.outputs['Position'], m.inputs[0]); J(m.outputs[0], f.inputs[0]); J(f.outputs[0], w.inputs[0]); J(w.outputs[1], s.inputs[0])
        def t(op, a, b): q = n('Math', operation=op); [J(v, q.inputs[i]) if isinstance(v, bpy.types.NodeSocket) else setattr(q.inputs[i], 'default_value', v) for i, v in enumerate((a, b))]; return q.outputs[0]
        z = n('SeparateXYZ'); J(m.outputs[0], z.inputs[0]); cao = t('FRACT', z.outputs[2], 0); sang = t('MULTIPLY', t('LESS_THAN', s.outputs[0], ma.get('ty_le', .52)), t('MULTIPLY', t('ADD', .35, s.outputs[1]), t('ADD', .45, t('MULTIPLY', cao, .75)))); nt = n('TexNoise'); J(g.outputs['Position'], nt.inputs[0]); nt.inputs['Scale'].default_value = .9; e = n('Emission'); r_ = n('ValToRGB'); r_.color_ramp.elements[0].color = (1, .62, .30, 1); r_.color_ramp.elements[1].color = (1, .87, .68, 1); J(s.outputs[2], r_.inputs[0]); J(r_.outputs[0], e.inputs[0]); va = n('Value'); va.name = 'len_den'; J(t('MULTIPLY', t('MULTIPLY', sang, t('ADD', .5, nt.outputs[0])), va.outputs[0]), e.inputs[1]); ad = n('AddShader'); cu = x.inputs[1].links[0].from_socket; J(cu, ad.inputs[0]); J(e.outputs[0], ad.inputs[1]); J(ad.outputs[0], x.inputs[1])
    ma.node_tree.nodes['len_den'].outputs[0].default_value = (.5 + .9 * manh) * ma.get('he_so', 1) if manh else 0
def bat_den(manh):
    """Trời tối thì lên đèn: khoảng một nửa ô cửa sáng, mỗi ô một độ sáng, và đặt đèn thật dưới các bộ đèn của cảnh."""
    sc = K.sc; KI = [m for t_, m in K.M.items() if m and (t_ == 'kinh' or m.get('len_kinh'))]
    for ma in KI: _o_den(ma, manh)
    for m in K.M.values():
        if m and m.get('tuong_cua'): m.node_tree.nodes['len_den'].outputs[0].default_value = .55 * manh
    if not manh: return 0
    D = {}
    for ob in sc.objects:
        if ob.type != 'MESH' or ob.name.startswith('den_len'): continue
        cs = {i for i, q in enumerate(ob.data.materials) if q in (K.M.get('den'), K.M.get('den_trang'))}
        if cs:
            for p in ob.data.polygons:
                if p.material_index in cs and p.area > .004 and p.normal.z < -.5: c = ob.matrix_world @ p.center; D.setdefault((round(c.x / 2), round(c.y / 2), round(c.z / 2)), []).append(c)
    v = sc.camera.matrix_world.translation; ds = sorted((sum(q, Vector()) / len(q) for q in D.values()), key=lambda c: (c - v).length)[:90]; dg = bpy.context.evaluated_depsgraph_get()
    for c in ds:
        h = sc.ray_cast(dg, c - Vector((0, 0, .25)), Vector((0, 0, -1)), distance=30); h = (c.z - h[1].z) if h[0] else 6; l = bpy.data.lights.new('den_len', 'SPOT'); l.energy = 8.5 * max(1.2, h) ** 2 * manh; l.spot_size = 2.3; l.spot_blend = .8; l.shadow_soft_size = .12; l.color = (1, .80, .56); q = bpy.data.objects.new('den_len', l); q.location = c - Vector((0, 0, .06)); sc.collection.objects.link(q)
    return len(ds)
def dem(az=-118, sang=None): return troi('dem', az, sang)
def mua_rao(az=-118, dam=1.0, sang=None):
    """Mưa rào: trời âm u thật, mặt đất ướt có vũng, hạt mưa trước máy ảnh. Gọi trước may() và chup()."""
    troi('mua', az, sang); K.sc['uot'] = 1; K.sc['mua'] = dam
def hat_mua(dam=1.0, hat=5):
    """Hạt mưa trước máy: giọt 1-4 mm rơi 5-9 m/s, chụp 1/320 giây nên vệt chỉ dài 1,5-3 cm, thon hai đầu. Không rơi dưới mái. Thêm giọt bắn trên mặt đất."""
    sc = K.sc; cam = sc.camera; R = random.Random(hat); g = cam.matrix_world; o = g.translation; dg = bpy.context.evaluated_depsgraph_get(); w = math.tan(cam.data.angle / 2) * 1.12; V, F = [], []; sx, sy = cam.data.shift_x, cam.data.shift_y; px = 2 * w / 1.12 / sc.render.resolution_x
    for i in range(int(42000 * dam)):
        d = 1.6 + 20 * R.random() ** .62; p = g @ Vector(((R.uniform(-1, 1) * w + 2 * w * sx) * d, (R.uniform(-1, 1) * w * .62 + 2 * w * sy) * d, -d))
        if p.z < .02 or sc.ray_cast(dg, p, Vector((0, 0, 1)), distance=60)[0]: continue
        co = min(.0042, .0010 + R.expovariate(1100)); v = 9.65 - 10.3 * math.exp(-600 * co); gio = Vector((R.gauss(.07, .035), R.gauss(.03, .03), -1)).normalized(); h = v / 320 * R.uniform(.85, 1.1); b = max(co * .5, d * px * .30); n = (p - o).cross(gio).normalized() * b; k = len(V)
        V += [tuple(p), tuple(p + gio * h * .55 + n), tuple(p + gio * h), tuple(p + gio * h * .55 - n)]; F.append((k, k + 1, k + 2, k + 3))
    for i in range(int(9000 * dam)):      # giọt bắn: vành nhỏ và hạt li ti nảy lên
        d = 1.5 + 18 * R.random() ** .8; p = g @ Vector((R.uniform(-1, 1) * w * d, 0, -d)); r = sc.ray_cast(dg, Vector((p.x, p.y, 40)), Vector((0, 0, -1)))
        if not r[0] or r[1].z > o.z or r[2].z < .7: continue
        t = R.random()
        for j in range(R.randint(4, 9)): a, l = R.random() * 6.28, (.004 + .030 * t) * R.uniform(.7, 1.2); c = r[1] + Vector((math.cos(a) * l, math.sin(a) * l, .003 + .055 * t * (1 - t) * R.uniform(.5, 1.6))); s = max(R.uniform(.0005, .0015), d * px * .28); e = (c - o).cross(Vector((0, 0, 1))).normalized() * s; k = len(V); V += [tuple(c - e), tuple(c + Vector((0, 0, -s))), tuple(c + e), tuple(c + Vector((0, 0, s)))]; F.append((k, k + 1, k + 2, k + 3))
    m = bpy.data.materials.new('mua'); m.use_nodes = True; N, J = m.node_tree.nodes, m.node_tree.links.new; N.clear(); ra, x, t, e = [N.new('ShaderNode' + q) for q in ('OutputMaterial', 'MixShader', 'BsdfTransparent', 'Emission')]; x.inputs[0].default_value = .26; e.inputs[0].default_value = (.80, .87, .95, 1); e.inputs[1].default_value = .95; J(t.outputs[0], x.inputs[1]); J(e.outputs[0], x.inputs[2]); J(x.outputs[0], ra.inputs[0]); m['da_nang'] = 1
    me = bpy.data.meshes.new('mua'); me.from_pydata(V, [], F); me.materials.append(m); me['cay'] = 1; ob = bpy.data.objects.new('mua', me); sc.collection.objects.link(ob); ob.visible_shadow = ob.visible_diffuse = ob.visible_glossy = False; return len(F)
def co_gan(xa=20, so=11000, hat=8):
    """Bụi cỏ thật ở gần máy, chỉ mọc trên mặt có vật liệu cỏ."""
    sc = K.sc; cam = sc.camera; g = cam.matrix_world; o = g.translation
    if o.z > 5 or not K.M.get('co'): return 0
    gan = min(1.1, max(.2, o.z * .7)); R = random.Random(hat); dg = bpy.context.evaluated_depsgraph_get(); w = math.tan(cam.data.angle / 2) * 1.1; truoc = g.to_3x3() @ Vector((0, 0, -1)); truoc.z = 0; truoc.normalize(); ben = Vector((truoc.y, -truoc.x, 0)); B = []
    for i in range(5):
        V, F = [], []
        for j in range(46):
            a, r = R.random() * 6.28, .11 * R.random() ** .5; x, y = r * math.cos(a), r * math.sin(a); h = R.uniform(.018, .052); q = R.random() * 6.28; b = R.uniform(.0016, .0028); n = (R.uniform(.1, .7) * h * math.cos(q), R.uniform(.1, .7) * h * math.sin(q)); c, s = -math.sin(q) * b, math.cos(q) * b; k = len(V)
            V += [(x - c, y - s, -.01), (x + c, y + s, -.01), (x + n[0] * .4 + c * .8, y + n[1] * .4 + s * .8, h * .62), (x + n[0] * .4 - c * .8, y + n[1] * .4 - s * .8, h * .62), (x + n[0], y + n[1], h)]; F += [(k, k + 1, k + 2, k + 3), (k + 3, k + 2, k + 4)]
        me = bpy.data.meshes.new(f'co_gan{i}'); me.from_pydata(V, [], F); me.materials.append(K.LA['co']); me['cay'] = 1; B.append(me)
    n = 0
    for i in range(so):
        d = gan + (xa - gan) * R.random() ** (.75 if gan > 1 else 1.1)
        if R.random() < (d / xa) ** 2.2: continue
        p = o + truoc * d + ben * R.uniform(-1, 1) * w * d; r = sc.ray_cast(dg, Vector((p.x, p.y, o.z + 1.5)), Vector((0, 0, -1)))
        if r[0] and r[4] and r[4].type == 'MESH' and r[4].data.materials and r[4].data.materials[min(len(r[4].data.materials) - 1, r[4].data.polygons[r[3]].material_index if r[3] < len(r[4].data.polygons) else 0)] == K.M['co']: ob = bpy.data.objects.new('co_gan', R.choice(B)); sc.collection.objects.link(ob); f = R.uniform(.8, 1.35) * (1 + d * .03); ob.matrix_world = Matrix.Translation(r[1]) @ Matrix.Rotation(R.random() * 6.28, 4, 'Z') @ Matrix.Diagonal((f, f, f, 1)); n += 1
    return n
