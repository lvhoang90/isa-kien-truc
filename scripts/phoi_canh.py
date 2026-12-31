# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Phối cảnh 3D dựng từ mo_hinh.py bằng Blender (Cycles), ánh sáng ban ngày.
Có Blender trên máy:  blender -b -P phoi_canh.py -- ra truoc 48 1920
Chỉ có Python:        python phoi_canh.py ra truoc 48 1920      (cần pip install bpy)
Ra hai tệp: .png (ảnh thô) và .exr (độ sâu, bóng khe góc). Sau đó chạy: python hau_ky.py ra truoc   -> ảnh dùng để gửi.
Tham số: thư mục, góc (truoc | sau | cao), số mẫu, bề rộng ảnh. Thử bằng 8 mẫu, 640 px trước; bản nét 48 mẫu, 1920 px."""
import math, os, random, sys
import bpy
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mo_hinh as M
av = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
RA, GOC, MAU, RONG = (av + ['ra', 'truoc', '8', '640'][len(av):])[:4]; MAU, RONG = int(MAU), int(RONG); R = random.Random(4)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
# ---- vật liệu
MT = {}
def vl(ten, rgb, nham=.6, kl=0, sang=0, rgb2=None, tl=1, gach=False):
    m = MT[ten] = bpy.data.materials.new(ten); m.use_nodes = True; N, K = m.node_tree.nodes, m.node_tree.links.new; b = N['Principled BSDF']; lin = lambda c: (*[q ** 2.2 for q in c], 1)
    b.inputs['Base Color'].default_value = lin(rgb); b.inputs['Roughness'].default_value = nham; b.inputs['Metallic'].default_value = kl
    if sang: b.inputs['Emission Color'].default_value = lin(rgb); b.inputs['Emission Strength'].default_value = sang
    if rgb2:
        co = N.new('ShaderNodeTexCoord'); t = N.new('ShaderNodeTexBrick' if gach else 'ShaderNodeTexNoise'); t.inputs['Scale'].default_value = tl; K(co.outputs['Object'], t.inputs['Vector'])
        if gach: t.offset = 0; t.inputs['Color1'].default_value = t.inputs['Color2'].default_value = lin(rgb); t.inputs['Mortar'].default_value = lin(rgb2); t.inputs['Mortar Size'].default_value = .012; t.inputs['Brick Width'].default_value = t.inputs['Row Height'].default_value = .5; K(t.outputs[0], b.inputs['Base Color'])
        else: r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[1].position = .35, .65; e[0].color, e[1].color = lin(rgb), lin(rgb2); K(t.outputs[0], r.inputs[0]); K(r.outputs[0], b.inputs['Base Color'])
vl('trang', (.965, .965, .96), .55); vl('nhan', (.7, .43, .32), .7); vl('go', (.62, .4, .24), .4); vl('khung', (.12, .12, .13), .4, .5); vl('san', (.78, .74, .68), .5); vl('xam', (.45, .46, .48)); vl('den', (1, .86, .66), .5, 0, 75); vl('trong', (.95, .9, .8), .9); vl('do', (.8, .64, .42), .5); vl('bang', (.12, .3, .24), .5); vl('chu', (.72, .16, .12), .5)
vl('co', (.27, .39, .16), .95, 0, 0, (.31, .43, .19), .5); vl('lat', (.7, .69, .67), .5, 0, 0, (.5, .49, .47), .8, True); vl('la', (.32, .49, .2), .55, 0, 0, (.47, .62, .28), 1.2); vl('la2', (.45, .6, .28)); vl('hoa', (.93, .42, .6)); vl('than', (.36, .26, .18), .95)
def kinh():         # kính mỏng: IOR phải đảo ở mặt sau, nếu không kính bị phản xạ toàn phần và hóa đen
    m = MT['kinh'] = bpy.data.materials.new('kinh'); m.use_nodes = True; N, K = m.node_tree.nodes, m.node_tree.links.new; N.clear(); o, x, t, g, f, ge, r = [N.new('ShaderNode' + k) for k in ('OutputMaterial', 'MixShader', 'BsdfTransparent', 'BsdfGlossy', 'Fresnel', 'NewGeometry', 'MapRange')]
    t.inputs[0].default_value = (.86, .92, .93, 1); g.inputs['Roughness'].default_value = .02; r.inputs['To Min'].default_value = 1.5; r.inputs['To Max'].default_value = 1 / 1.5; K(ge.outputs['Backfacing'], r.inputs['Value']); K(r.outputs[0], f.inputs[0]); K(f.outputs[0], x.inputs[0]); K(t.outputs[0], x.inputs[1]); K(g.outputs[0], x.inputs[2]); K(x.outputs[0], o.inputs[0])
kinh()
# ---- khối hộp gom theo vật liệu
KHOI = {}
def hop(m, x0, y0, z0, x1, y1, z1):
    if min(x1 - x0, y1 - y0, z1 - z0) < .5: return
    v, f = KHOI.setdefault(m, ([], [])); o = len(v); v += [(a / 1000, b / 1000, c / 1000) for c in (z0, z1) for a, b in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]; f += [tuple(o + i for i in q) for q in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))]
L, W, H, S = M.L, M.W, M.H, M.SAN; n = len(M.TANG); DINH = n * H
hop('xam', -100, -100, M.NEN - 300, L + 100, W + 100, -S)
for i in range(n + 1): hop('trang' if i else 'san', -100, -100, i * H - S, L + 100, W + 100, i * H)
def tuong(t, z):
    x0, y0, x1, y1, d = t[0]; ng = y0 == y1; c = y0 if ng else x0; a0, a1 = sorted((x0, x1) if ng else (y0, y1)); hoi = not ng and c in (0, L); m = 'nhan' if hoi else 'trang' if ng else 'trong'
    P = (lambda m, p, q, u, v, e=d / 2: hop(m, p, c - e, u, q, c + e, v)) if ng else (lambda m, p, q, u, v, e=d / 2: hop(m, c - e, p, u, c + e, q, v)); cur = a0
    for o in sorted((o for o in t[1] if o.huong == ('h' if ng else 'v') and o.c == c and a0 <= o.a and o.b <= a1), key=lambda o: o.a):
        u, v = z + o.day, z + o.dinh; P(m, cur, o.a, z, z + H - S); P(m, o.a, o.b, z, u); P(m, o.a, o.b, v, z + H - S); cur = o.b
        if o.loai in ('D1', 'D2'): P('go', o.a, o.b, u, v, 25)
        if o.loai == 'S':
            for p, q, r, s in [(o.a, o.a + 55, u, v), (o.b - 55, o.b, u, v), (o.a, o.b, u, u + 55), (o.a, o.b, v - 55, v)] + [(o.a + o.w * k / k1 - 25, o.a + o.w * k / k1 + 25, u, v) for k1 in [max(1, round(o.w / 800))] for k in range(1, k1)]: P('khung', p, q, r, s, 40)
            P('kinh', o.a + 55, o.b - 55, u + 55, v - 55, 4)
        if o.lam and ng:
            e = 1 if c > W / 2 else -1; ya, yb = sorted((c + e * 110, c + e * 260))
            for k in (z + 300, z + H - 600): hop('go', o.a - 560, ya, k, o.b + 560, yb, k + 100)
            for k in range(5): [hop('go', p, ya, z + 400, p + 40, yb, z + H - 600) for p in (o.a - 540 + k * 115, o.b + 40 + k * 115)]
    P(m, cur, a1, z, z + H - S)
for i, t in enumerate(M.TANG):
    z = i * H; [tuong((w, t.cua), z) for w in t.tuong]
    for x, y in M.COT: hop('trang', x - M.CT / 2, y - M.CT / 2, z, x + M.CT / 2, y + M.CT / 2, z + H - (S if i == n - 1 else 0))   # cột liền qua sàn
    hop('trang', -100, -100, z + H - 500, L + 100, 100, z + H - S)
    for p in t.phong:
        x0, y0, x1, y1 = p.r; nx, ny = max(1, round((x1 - x0) / 3600)), max(1, round((y1 - y0) / 3400))
        for a in range(nx):
            for b in range(ny): cx, cy = x0 + (x1 - x0) * (a + .5) / nx, y0 + (y1 - y0) * (b + .5) / ny; hop('den', cx - 500, cy - 90, z + H - S - 60, cx + 500, cy + 90, z + H - S - 20)
    for d in t.do:
        x0, y0, x1, y1 = M.hinh_do(d).bounds; k = d[0]
        if k == 'ban': hop('do', x0, y0, z + 700, x1, y1, z + 740); [hop('khung', x0 + 40, y, z, x1 - 40, y + 40, z + 700) for y in (y0 + 40, y1 - 80)]
        elif k == 'ghe': hop('do', x0, y0, z, x1, y1, z + 450)
        else: hop(*{'bang': ('bang', x0, y0, z + 900, x1, y1, z + 2100), 'tu': ('go', x0, y0, z, x1, y1, z + 1900), 'giuong': ('trong', x0, y0, z + 200, x1, y1, z + 550)}.get(k, ('trang', x0, y0, z, x1, y1, z + 420)))
    if i:           # lan can
        hop('go', -60, -60, z + M.LAN_CAN - 60, L + 60, -10, z + M.LAN_CAN); hop('khung', -60, -50, z + 90, L + 60, -20, z + 120)
        for k in range(int(L / 115) + 1): hop('khung', k * 115, -45, z + 100, k * 115 + 16, -29, z + M.LAN_CAN - 55)
        for x in (-60, L + 10): hop('go', x, -60, z + M.LAN_CAN - 60, x + 50, 2300, z + M.LAN_CAN); [hop('khung', x + 15, k * 115, z + 90, x + 31, k * 115 + 16, z + M.LAN_CAN - 55) for k in range(20)]
for a in ((-100, -100, L + 100, 100), (-100, W - 100, L + 100, W + 100)): hop('trang', a[0], a[1], DINH, a[2], a[3], DINH + M.TUONG_MAI)
for x in (-102, L - 98): hop('nhan', x, 100, DINH - S, x + 200, W - 100, DINH + M.TUONG_MAI)
for k in range(1, 4): hop('san', M.BAC[0], -100 - 300 * k, M.NEN - 100, M.BAC[1], -100 - 300 * (k - 1), -(k) * -M.NEN / 4)
# ---- đất, sân
g = M.NEN; hop('co', -300000, -300000, g - 200, 300000, 300000, g - 20); hop('lat', -6000, -7000, g - 100, L + 6000, -1000, g + 30); hop('lat', M.BAC[0], -1100, g - 100, M.BAC[1], -900, g + 30)
for m, (v, f) in KHOI.items(): me = bpy.data.meshes.new(m); me.from_pydata(v, [], f); me.materials.append(MT[m]); sc.collection.objects.link(bpy.data.objects.new(m, me))
# ---- cây, cỏ (minh họa)
def cay(ten, h, r, hat, la2='la2', so=17000, co=.075):
    Q = random.Random(hat); v, f, mi = [], [], []
    def ong(p, q, a, b):
        p, q = Vector(p), Vector(q); d = (q - p).normalized(); x = d.orthogonal().normalized(); y = d.cross(x); o = len(v)
        for c, k in ((p, a), (q, b)): v.extend(tuple(c + x * k * math.cos(i * math.pi / 4) + y * k * math.sin(i * math.pi / 4)) for i in range(8))
        for i in range(8): f.append((o + i, o + (i + 1) % 8, o + 8 + (i + 1) % 8, o + 8 + i)); mi.append(0)
    ong((0, 0, 0), (0, 0, h * .5), .023 * h, .014 * h); C = [((0, 0, h * .86), r * .5)]
    for i in range(11): k = r * (.25 + .5 * Q.random()); c = (k * math.cos(i * 2.4), k * math.sin(i * 2.4), h * (.55 + .33 * Q.random())); C.append((c, r * (.38 + .22 * Q.random()))); ong((0, 0, h * .38), c, .009 * h, .02)
    for i in range(so): c, k = Q.choice(C); p = Vector(c) + Vector((Q.gauss(0, 1), Q.gauss(0, 1), Q.gauss(0, .8))).normalized() * k * Q.random() ** .35; s = co + .05 * Q.random(); x = Vector((Q.gauss(0, 1), Q.gauss(0, 1), Q.gauss(0, .6))).normalized(); y = x.orthogonal().normalized(); o = len(v); v.extend((tuple(p - x * s), tuple(p + y * s * .5), tuple(p + x * s), tuple(p - y * s * .5))); f.append((o, o + 1, o + 2, o + 3)); mi.append(1 if Q.random() < .6 else 2)
    me = bpy.data.meshes.new(ten); me.from_pydata(v, [], f); [me.materials.append(MT[k]) for k in ('than', 'la', la2)]; me.polygons.foreach_set('material_index', mi); return me
def dat(me, x, y, s=1): o = bpy.data.objects.new('v', me); sc.collection.objects.link(o); o.location = (x, y, g / 1000); o.rotation_euler[2] = R.random() * 6.3; o.scale = (s, s, s); return o
C = [cay('c%d' % i, 7 + i * .8, 2.6 + .2 * i, i) for i in range(3)]; hoa = cay('hoa', 4.6, 1.9, 9, 'hoa', 12000, .06); bui = cay('bui', 1, .6, 5, 'la2', 4000, .035); l, w = L / 1000, W / 1000
for x in range(1, int(l), 1):
    if not M.BAC[0] / 1000 - .6 < x < M.BAC[1] / 1000 + .6: dat(bui, x, -.6, .85)
    dat(bui, x, w + 1, .85)
[dat(hoa, x, y, .9) for x, y in ((-8, w - 1), (l + 8, 1), (l + 6, -10), (-7, w + 6))]
for _ in range(400):
    a = R.random() * 6.28; d = 24 + 230 * R.random() ** .8; x, y = l / 2 + d * math.cos(a), w / 2 + d * math.sin(a)
    if not (-14 < x < l + 14 and -46 < y < w + 46): dat(R.choice(C), x, y, .8 + .5 * R.random())
v, f = [], []
for i in range(900): a = R.random() * 6.3; x, y = R.random(), R.random(); o = len(v); v += [(x, y, 0), (x + .012 * math.cos(a), y + .012 * math.sin(a), 0), (x + .03 * math.sin(a), y + .03 * math.cos(a), .05 + .06 * R.random())]; f.append((o, o + 1, o + 2))
co = bpy.data.meshes.new('co'); co.from_pydata(v, [], f); co.materials.append(MT['la2'])
for x in range(-30, int(l) + 30):
    for y in range(-36, int(w) + 36):
        if (y < -8 or y >= -1 or x < -7 or x >= l + 6) and not (-1 <= x < l + 1 and -1 <= y < w + 1): o = bpy.data.objects.new('g', co); sc.collection.objects.link(o); o.location = (x, y, g / 1000 - .02)
# ---- tên biển
c = bpy.data.curves.new('ten', 'FONT'); c.body = M.CHU_BIEN; c.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'BeVietnamPro-ExtraBold.ttf')); c.size = .6; c.extrude = .04; c.align_x = 'CENTER'; c.materials.append(MT['chu']); o = bpy.data.objects.new('ten', c); sc.collection.objects.link(o); o.location = (l / 2, -.15, DINH / 1000 + .12); o.rotation_euler = (math.pi / 2, 0, 0)
# ---- trời có mây, nắng xiên 56 độ so với mặt nhà (nắng thẳng mặt làm ảnh bệt)
wd = sc.world = bpy.data.worlds.new('w'); wd.use_nodes = True; N, K = wd.node_tree.nodes, wd.node_tree.links.new; mk = lambda k: N.new('ShaderNode' + k); bg = N['Background']; tc, sx, rp, ad, dx, dy, cb, no, cr, mx = [mk(k) for k in ('TexCoord', 'SeparateXYZ', 'ValToRGB', 'Math', 'Math', 'Math', 'CombineXYZ', 'TexNoise', 'ValToRGB', 'Mix')]
K(tc.outputs['Generated'], sx.inputs[0]); K(sx.outputs[2], rp.inputs[0]); e = rp.color_ramp.elements; e[0].color = (.62, .78, .93, 1); e[1].position = .75; e[1].color = (.05, .17, .48, 1)
for p, q in ((.12, (.36, .6, .88, 1)), (.35, (.14, .35, .72, 1))): e.new(p).color = q
ad.inputs[1].default_value = .16; K(sx.outputs[2], ad.inputs[0])
for i, d in enumerate((dx, dy)): d.operation = 'DIVIDE'; K(sx.outputs[i], d.inputs[0]); K(ad.outputs[0], d.inputs[1]); K(d.outputs[0], cb.inputs[i])
no.inputs['Scale'].default_value = .85; no.inputs['Detail'].default_value = 9; no.inputs['Roughness'].default_value = .58; K(cb.outputs[0], no.inputs['Vector']); K(no.outputs[0], cr.inputs[0]); e = cr.color_ramp.elements; e[0].position, e[1].position = .5, .72; e[1].color = (.9, .9, .9, 1)
mx.data_type = 'RGBA'; K(cr.outputs[0], mx.inputs[0]); K(rp.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (.98, .98, 1, 1); K(mx.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = .72     # trời yếu, nắng mạnh thì bóng mới rõ
a = math.radians({'sau': 90}.get(GOC, -90) + 56); h = math.radians(36); s = bpy.data.lights.new('nang', 'SUN'); s.energy = 7.2; s.color = (1, .9, .74); s.angle = .012; o = bpy.data.objects.new('nang', s); sc.collection.objects.link(o); o.rotation_euler = (-Vector((math.cos(a) * math.cos(h), math.sin(a) * math.cos(h), math.sin(h)))).to_track_quat('-Z', 'Y').to_euler()
# ---- máy ảnh: góc tầm mắt giữ đường đứng thẳng bằng shift, không ngửa máy
z = DINH / 1000; p, t = {'truoc': ((-.32 * l, -.62 * l, 2.4), (.33 * l, .1 * w, z * .52)), 'sau': ((1.3 * l, w + .58 * l, 2.6), (.67 * l, .9 * w, z * .52)), 'cao': ((-.2 * l, -1.05 * l, 2.4 * z), (.5 * l, w / 2, z * .4))}[GOC]
c = bpy.data.cameras.new('c'); c.lens = 24; c.clip_end = 2000; o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; o.location = p; d = Vector(t) - Vector(p)
if GOC != 'cao': c.shift_y = d.z / math.hypot(d.x, d.y) * c.lens / 36; d.z = 0
o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
sc.render.engine = 'CYCLES'; y = sc.cycles; y.samples = MAU; y.use_adaptive_sampling = True; y.use_denoising = True; y.max_bounces = 7; y.sample_clamp_indirect = 5; y.caustics_refractive = y.caustics_reflective = False
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - High Contrast'; sc.view_settings.exposure = .12
os.makedirs(RA, exist_ok=True); f = os.path.abspath(os.path.join(RA, f'phoi-canh-{GOC}.png')); sc.render.resolution_x = RONG; sc.render.resolution_y = RONG * 9 // 16; im = sc.render.image_settings; vl_ = sc.view_layers[0]; vl_.use_pass_z = vl_.use_pass_ambient_occlusion = True; wd.light_settings.distance = 2.5
if hasattr(im, 'media_type'): im.media_type = 'MULTI_LAYER_IMAGE'      # Blender 5
im.file_format = 'OPEN_EXR_MULTILAYER'; sc.render.filepath = f[:-3] + 'exr'; bpy.ops.render.render(write_still=True)
if hasattr(im, 'media_type'): im.media_type = 'IMAGE'
im.file_format = 'PNG'; im.color_depth = '8'; bpy.data.images['Render Result'].save_render(f); print('XONG', f)
