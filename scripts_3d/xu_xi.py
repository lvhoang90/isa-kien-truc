# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Bề mặt xù xì dựng bằng hình thật ở vùng gần máy: lông tơ của vải, hạt cát, cục đất, sỏi, rơm. chup() tự gọi rai().
Cách làm: bắn tia qua từng điểm ảnh ngẫu nhiên, trúng vật liệu nào thì đặt sợi hoặc hạt ở đó, cỡ thật tính bằng mét.
    python xu_xi.py ra 64 1200        bốn ảnh cận: vải, cát, đất, cỏ"""
import bpy, math, os, random, sys
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nen3d as K
LOAI = dict(vai=1.7, cat=2.6, dat=14.0); TIA = dict(vai=52000, cat=60000, dat=16000)
IC = [(0, -.526, .851), (0, .526, .851), (0, -.526, -.851), (0, .526, -.851), (-.526, .851, 0), (.526, .851, 0), (-.526, -.851, 0), (.526, -.851, 0), (.851, 0, -.526), (.851, 0, .526), (-.851, 0, -.526), (-.851, 0, .526)]
IF = [(1, 11, 0), (1, 4, 11), (1, 5, 4), (1, 9, 5), (1, 0, 9), (0, 11, 6), (11, 4, 10), (4, 5, 3), (5, 9, 8), (9, 0, 7), (2, 6, 10), (2, 10, 3), (2, 3, 8), (2, 8, 7), (2, 7, 6), (10, 6, 11), (3, 10, 4), (8, 3, 5), (7, 8, 9), (6, 7, 0)]
def _vl(ten, sac, nham=.8, xuyen=0):
    """Vật liệu cho hạt: mỗi hạt lấy ngẫu nhiên một sắc trong dải."""
    m = K.vl(ten, sac[0], nham); N, J = m.node_tree.nodes, m.node_tree.links.new; g, r = N.new('ShaderNodeNewGeometry'), N.new('ShaderNodeValToRGB'); J(g.outputs['Random Per Island'], r.inputs[0]); e = r.color_ramp.elements; r.color_ramp.interpolation = 'CONSTANT' if len(sac) > 2 else 'LINEAR'
    while len(e) < len(sac): e.new(.5)
    for i, c in enumerate(sac): e[i].position = i / len(sac); e[i].color = (*c, 1)
    B = N['Principled BSDF']; J(r.outputs[0], B.inputs['Base Color']); B.inputs['Transmission Weight'].default_value = xuyen; m['da_nang'] = 1; return m
def _goc(m):
    """Màu trung bình của một vật liệu để sợi cùng tông với vải."""
    B = m.node_tree.nodes['Principled BSDF'].inputs['Base Color']; q = [n for n in m.node_tree.nodes if n.bl_idname == 'ShaderNodeValToRGB']; return tuple(q[0].color_ramp.elements[1].color)[:3] if q else tuple(B.default_value)[:3]
def rai(hat=3):
    import be_mat
    sc = K.sc; cam = sc.camera; g = cam.matrix_world; o = g.translation; dg = bpy.context.evaluated_depsgraph_get(); R = random.Random(hat); co = {}
    dung = {q for o_ in sc.objects if o_.type == 'MESH' for q in o_.data.materials}
    for k, m in K.M.items():
        if m not in dung: continue
        t = m.get('be_mat') or be_mat.TRA.get(k)
        if t in LOAI: co[m.name] = (t, m)
    if not co: return {}
    kieu = {t for t, _ in co.values()}; w = math.tan(cam.data.angle / 2); r_ = sc.render; h = w * r_.resolution_y / r_.resolution_x; sx, sy = cam.data.shift_x * 2 * w, cam.data.shift_y * 2 * w; q3 = g.to_3x3(); px = 2 * w / r_.resolution_x; V, F, MI, MT, tron_ = [], [], [], {}, []; dem = {t: 0 for t in kieu}
    def vat(ten, tao):
        if ten not in MT: MT[ten] = (len(MT), tao())
        return MT[ten][0]
    n = max(TIA[t] for t in kieu); D = max(LOAI[t] for t in kieu)
    for i in range(n):
        d = (q3 @ Vector((R.uniform(-1, 1) * w + sx, R.uniform(-1, 1) * h + sy, -1))); l = d.length; d.normalize(); a = sc.ray_cast(dg, o, d, distance=D * 1.4)
        if not a[0] or not a[4] or a[4].type != 'MESH': continue
        ms = a[4].data.materials; mt = ms[min(len(ms) - 1, a[4].data.polygons[a[3]].material_index)] if a[3] < len(a[4].data.polygons) and ms else None; t = co.get(mt.name) if mt else None
        if not t: continue
        t, m = t; s = (a[1] - o).length
        if s > LOAI[t] or i > TIA[t]: continue
        p, u = a[1], a[2].normalized(); u = -u if u.dot(d) > 0 else u; x = u.orthogonal().normalized(); y = u.cross(x); f = R.random() * 6.283; e = x * math.cos(f) + y * math.sin(f); nho = px * s; mo = 1 - (s / LOAI[t]) ** 2; k = len(V)
        if R.random() > mo: continue
        dem[t] += 1
        if t == 'vai':      # sợi lông tơ cong, bám mặt vải
            L = R.uniform(.0010, .0036) * (1 if R.random() < .94 else 1.8); b = max(.00003, nho * .11); c = u.cross(e) * b; up = R.uniform(.15, .9); P = [p, p + e * L * .5 + u * L * .42 * up, p + e * L * R.uniform(.7, 1) + u * L * R.uniform(.1, .7) * up]; V += [tuple(P[0] - c), tuple(P[0] + c), tuple(P[1] + c * .8), tuple(P[1] - c * .8), tuple(P[2])]; F += [(k, k + 1, k + 2, k + 3), (k + 3, k + 2, k + 4)]; g0 = _goc(m); j = vat('to_' + m.name, lambda: _vl('to_' + m.name, [tuple(min(.95, q * .9 + .01) for q in g0), tuple(min(.95, q * 1.35 + .05) for q in g0)], .7)); MI += [j, j]; tron_ += [False] * 2; continue
        if t == 'dat' and R.random() < .05:      # rơm, rễ khô
            L = R.uniform(.02, .07); b = max(.0007, nho * .35); c = u.cross(e) * b; P = [p + u * .002, p + e * L * .5 + u * R.uniform(.003, .012), p + e * L + u * .002]; V += [tuple(q + v) for q in P for v in (-c, c)]; F += [(k, k + 1, k + 3, k + 2), (k + 2, k + 3, k + 5, k + 4)]; j = vat('rom', lambda: _vl('rom', [(.30, .22, .11), (.46, .36, .20)])); MI += [j, j]; tron_ += [False] * 2; continue
        if t == 'cat': z = R.uniform(.00016, .00052); z = max(z, nho * .34); j = vat('hat_cat', lambda: _vl('hat_cat', [(.52, .43, .27), (.44, .35, .20), (.60, .52, .36), (.36, .26, .14), (.70, .66, .56), (.13, .10, .08), (.50, .40, .24)], .45))
        else:
            z = min(.017, .0012 * R.random() ** -.62); z = max(z, nho * .5); soi = R.random() < .16
            if soi: j = vat('soi', lambda: _vl('soi', [(.22, .19, .16), (.30, .25, .20), (.16, .13, .11), (.34, .30, .25)], .7)); z = min(z, .014)
            else: g0 = _goc(m); j = vat('cuc_' + m.name, lambda: _vl('cuc_' + m.name, [tuple(q * .55 for q in g0), tuple(q * .92 for q in g0)], .95))
        a1, a2, a3 = R.uniform(.75, 1.25), R.uniform(.75, 1.25), R.uniform(.55, .95); V += [tuple(p + (e * q[0] * a1 + u.cross(e) * q[1] * a2 + u * (q[2] * a3 + .25)) * z * R.uniform(*((.82, 1.14) if t == 'cat' else (.62, 1.22)))) for q in IC]; F += [tuple(k + i_ for i_ in q) for q in IF]; MI += [j] * 20; tron_ += [(t != 'cat')] * 20
    if V:
        me = bpy.data.meshes.new('xu_xi'); me.from_pydata(V, [], F); [me.materials.append(q[1]) for q in MT.values()]; me.polygons.foreach_set('material_index', MI); me.polygons.foreach_set('use_smooth', tron_); me['cay'] = 1; me.update(); any(tron_) and lam_min(MT); ob = bpy.data.objects.new('xu_xi', me); sc.collection.objects.link(ob)
    return dem
def lam_min(MT):
    """Cục đất, viên sỏi có mặt sần riêng, không phẳng như đồ nhựa."""
    for _, m in MT.values():
        if m.name.startswith(('cuc_', 'soi')): N, J = m.node_tree.nodes, m.node_tree.links.new; n, b = N.new('ShaderNodeTexNoise'), N.new('ShaderNodeBump'); g = N.new('ShaderNodeNewGeometry'); J(g.outputs['Position'], n.inputs['Vector']); n.inputs['Scale'].default_value = 260; n.inputs['Detail'].default_value = 5; b.inputs['Distance'].default_value = .004; J(n.outputs[0], b.inputs['Height']); J(b.outputs[0], N['Principled BSDF'].inputs['Normal'])
def canh_can(ra='ra', so=64, rong=1200, ds=('vai', 'cat', 'dat', 'co')):
    """Bốn ảnh cận để soi bề mặt."""
    from xe_may import vat_lieu_nganh
    for k in ds:
        K.moi(); vat_lieu_nganh(); M = K.M; import bmesh
        if k == 'vai':      # gối và tấm vải phủ
            def mem(ten, w, d, h, m, x, y, z, goc, ngh=0):
                bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=70, y_segments=70, size=.5); T = []
                for s in (1, -1):
                    for v in bm.verts: q = (1 - abs(v.co.x * 2) ** 3.2) * (1 - abs(v.co.y * 2) ** 3.2); T.append((v.co.x * w * (1 - .06 * (1 - abs(v.co.y * 2) ** 2)), v.co.y * d * (1 - .06 * (1 - abs(v.co.x * 2) ** 2)), s * (h * max(0, q) ** .5 + .003) * (1 + .10 * math.sin(v.co.x * 17 + 2) * math.sin(v.co.y * 13)) + .004 * math.sin((v.co.x + v.co.y) * 40) * max(0, q) ** .3))
                n = len(bm.verts); f = [tuple(v.index for v in p.verts) for p in bm.faces]; bm.verts.index_update(); bm.free(); me = bpy.data.meshes.new(ten); me.from_pydata(T, [], f + [tuple(n + i for i in reversed(q)) for q in f]); me.materials.append(M[m]); [setattr(p, 'use_smooth', True) for p in me.polygons]; ob = K.dat(me, x, y, z, goc); ob.rotation_euler.x = ngh; return ob
            K.hop(-2, 2, -1.2, 1.2, -.3, 0, 'vai_xam'); K.hop(-2, 2, .52, 1.2, 0, .9, 'vai_xam'); K.chot(); mem('goi1', .46, .46, .085, 'vai_cam', -.22, .33, .25, 14, 1.15); mem('goi2', .44, .44, .08, 'vai_navy', .22, .24, .23, -12, 1.05); K.noi_that(-120, 48, .35); K.may((.10, -.62, .46), (.0, .3, .18), 38)
        else:
            m = dict(cat='cat', dat='dat_dao', co='co')[k]; K.hop(-14, 14, -14, 14, -.6, 0, m); K.chot(); K.troi_ngay(-20, 30)
            if k == 'dat': K.dat(__import__('cay_viet').luoi_cay('viet'), 2.6, 5, 0)
            K.may((0, -1.0, .62 if k != 'co' else .42), (0, 0, .04), 34)
        K.sc['khi_xa'] = 0; K.chup(os.path.join(ra, f'can_{k}.png'), so, rong, (4, 3))
if __name__ == '__main__': a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; canh_can(a[0] if a else 'ra', int(a[1]) if len(a) > 1 else 64, int(a[2]) if len(a) > 2 else 1200, a[3].split(',') if len(a) > 3 else ('vai', 'cat', 'dat', 'co'))
