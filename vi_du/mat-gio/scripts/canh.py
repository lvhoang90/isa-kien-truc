# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Dựng ảnh Mắt Gió từ kết quả mat_gio.py, nang.py, khung.py. python canh.py <góc> ra mẫu rộng"""
import sys, os, json, math, random
import numpy as np
D_ = os.path.dirname(os.path.abspath(__file__)); S3_ = os.environ.get('ISA3D', os.path.join(D_, '..', '..', '..', 'scripts_3d')); sys.path[:0] = [D_, S3_]; DL = os.path.join(D_, '..', 'du_lieu', '')
goc, ra, spp, rong = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
from nen3d import *; from canh_quan import *; from noi_that import *; from xep_nguoi import *; from xe_may import *; import nen3d as K, tim_khoi as TK, xe_hai_banh as XB, bau_troi as BT
from cay_viet import cay; from bat_dong_san import nha_pho
Z, DINH, TUM, VUON = TK.Z, TK.DINH, TK.TUM, TK.VUON; R = random.Random(7)
moi(); vat_lieu_nganh(); TOI = goc == 'toi'; M.update(led=phat('led', (1, .62, .30), 55 if TOI else .6), den_vp=phat('den_vp', (1, .80, .55), 110 if TOI else 5))
M.update(dat_nung=nhieu('dat_nung', (.40, .135, .062), (.52, .195, .095), .8, .78), dn2=nhieu('dn2', (.44, .16, .075), (.56, .225, .115), .8, .78), dn3=nhieu('dn3', (.34, .11, .052), (.46, .165, .08), .8, .8), gach_hien=gach_lat('gach_hien', (.42, .165, .085), (.52, .22, .12), (.20, .12, .08), .3, .3, .55), gach_xay=gach_lat('gach_xay', (.42, .155, .075), (.52, .215, .115), (.52, .50, .46), .22, .075, .9, .5), da_via=gach_lat('da_via', (.50, .48, .44), (.58, .56, .52), (.30, .29, .27), .6, .3, .5), da_he=gach_lat('da_he', (.38, .37, .35), (.46, .45, .42), (.22, .21, .20), .4, .4, .7), pin=vl('pin', (.012, .02, .05), .12), nep=vl('nep', (.045, .042, .04), .4, .6))
for k in ('dat_nung', 'dn2', 'dn3'): M[k]['be_mat'] = 'be_tong'
for k in ('gach_hien', 'da_via', 'da_he'): M[k]['be_mat'] = 'gach'
BT_ = 'be_tong_sang'
def pho():
    for a, b_, c_, d in ((-200, 200, -12.5, -3.5), (-12.5, -3.5, -200, 200)): hop(a, b_, c_, d, -.35, -.16 + (.002 if a == -200 else 0), 'nhua')
    hop(-3.5, 200, -3.5, 200, -.35, -.02, 'da_he'); hop(-200, -12.5, -3.5, 200, -.35, -.02, 'da_he'); hop(-200, -12.5, -200, -12.5, -.35, -.02, 'da_he'); hop(-3.5, 200, -200, -12.5, -.35, -.02, 'da_he')
    for x0, x1, y0, y1 in ((-3.5, 200, -3.5, -3.3), (-3.5, -3.3, -3.5, 200), (-200, -12.5, -3.5, -3.3), (-12.7, -12.5, -3.5, 200), (-3.5, 200, -12.7, -12.5), (-3.5, -3.3, -200, -12.5)): hop(x0, x1, y0, y1, -.3, .0, 'da')
    for i in range(-20, 24):
        if abs(i * 4.5 + 8) > 11: hop(i * 4.5, i * 4.5 + 2, -8.06, -7.94, -.17, -.152, 'vach'); hop(-8.06, -7.94, i * 4.5, i * 4.5 + 2, -.17, -.152, 'vach')
    for i in range(9): hop(-.6, 2.4, -12 + i * .98, -11.55 + i * .98, -.17, -.151, 'vach'); hop(-12 + i * .98, -11.55 + i * .98, -.6, 2.4, -.17, -.151, 'vach')
    k = 0
    for i in range(7): 
        with khung(30.15 + i * 5.05, .2, 0): nha_pho(5, 15, 4 + (i % 3 == 1), i)
        with khung(.3, 45.2 + i * 5.05, -90): nha_pho(5, 15, 4 + (i % 3 == 0), i + 2)
        if goc in ('cao', 'vuon', 'hien', 'tay', 'toi', 'ngay'):
            with khung(3 + i * 5.05, -16.2, 180): nha_pho(5, 14, 3 + i % 2, i + 1)
            with khung(-16.2, -1 + i * 5.05, 90): nha_pho(5, 14, 3 + (i + 1) % 2, i + 3)
    vung_quanh([(-36, 70, -36, 84)], (16, 20), r=260)
    for x in (40, 50, 60): cay('sao_den', x, -2.3, .55, -.02, lon=True)
    for y in (47, 57, 67): cay('sao_den', -2.3, y, .55, -.02, lon=True)
import mat_gio as MG, cong as CG; from mathutils import Vector as VV; from shapely.geometry import Polygon, Point
TOI = goc in ('toi', 'mat'); R = random.Random(5); d = np.load(DL + 'vo.npz'); ng_ = np.load(DL + 'nang.npz'); kg = np.load(DL + 'khung.npz'); TT = json.load(open(DL + 'tang.json'))['tang']; C = np.array(MG.G['mat'])
M.update(led=phat('led', (1, .70, .40), 18 if TOI else 1.5), den_vp=phat('den_vp', (1, .80, .55), 120 if TOI else 6), dai=phat('dai', (1, .80, .52), 4.5 if TOI else 4), thep=vl('thep', (.80, .79, .76), .38), san_t=vl('san_t', (.78, .77, .74), .5), ron=vl('ron', (.03, .03, .033), .5), da_sang2=gach_lat('da_sang2', (.56, .55, .52), (.64, .63, .60), (.34, .33, .32), 1.2, .6, .5))
M['kinh_v'] = kinh('kinh_v', (.80, .90, .92), .07); [M[k].__setitem__('be_mat', 'khong') for k in ('thep', 'san_t', 'ron', 'led', 'dai', 'den_vp', 'kinh_v')]; M['da_sang2']['be_mat'] = 'gach'
def luong_sac():
    """Kính phủ lưỡng sắc: màu soi đổi theo góc nhìn, từ lam ngọc sang tím hồng rồi vàng; phần không soi thì nhìn xuyên."""
    m = kinh('kinh_v', (.84, .90, .90), .10); m['be_mat'] = 'khong'; N, J = m.node_tree.nodes, m.node_tree.links.new; g = next(n for n in N if n.bl_idname == 'ShaderNodeBsdfAnisotropic' or 'Gloss' in n.bl_idname); f = N.new('ShaderNodeLayerWeight'); f.inputs[0].default_value = .5; q = N.new('ShaderNodeNewGeometry'); a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = .22; J(q.outputs['Random Per Island'], a.inputs[0]); J(f.outputs['Facing'], a.inputs[2]); c = N.new('ShaderNodeValToRGB'); e = c.color_ramp.elements
    for p, k in ((.0, (.25, .80, .95)), (.35, (.45, .50, 1.0)), (.58, (.95, .42, .80)), (.80, (1.0, .72, .38)), (1., (.95, .97, 1.))):
        x = e[0] if p == 0 else e[-1] if p == 1 else e.new(p); x.position = p; x.color = (*k, 1)
    J(a.outputs[0], c.inputs[0]); J(c.outputs[0], g.inputs['Color']); M['kinh_v'] = m
def guong_nuoc():
    m = kinh('guong_nuoc', (.62, .68, .72), .16 if not TOI else .11); m['be_mat'] = 'khong'; N, J = m.node_tree.nodes, m.node_tree.links.new; g = next(n for n in N if n.bl_idname == 'ShaderNodeBsdfAnisotropic' or 'Gloss' in n.bl_idname); q = N.new('ShaderNodeNewGeometry'); t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 1.6; t.inputs['Detail'].default_value = 3; u = N.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .10; u.inputs['Distance'].default_value = .03; J(q.outputs['Position'], t.inputs[0]); J(t.outputs[0], u.inputs['Height']); J(u.outputs[0], g.inputs['Normal']); M['guong_nuoc'] = m
    d = m.copy(); d.name = 'vung_nuoc'; N, J = d.node_tree.nodes, d.node_tree.links.new; ra = next(n for n in N if n.bl_idname == 'ShaderNodeOutputMaterial'); cu = ra.inputs[0].links[0].from_socket; q = N.new('ShaderNodeNewGeometry'); t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = .22; t.inputs['Detail'].default_value = 5; J(q.outputs['Position'], t.inputs[0]); k = N.new('ShaderNodeMapRange'); k.inputs[1].default_value, k.inputs[2].default_value, k.inputs[3].default_value, k.inputs[4].default_value = .37, .50, .42, 1.; J(t.outputs[0], k.inputs[0]); T_ = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader'); J(k.outputs[0], mx.inputs[0]); J(T_.outputs[0], mx.inputs[1]); J(cu, mx.inputs[2]); J(mx.outputs[0], ra.inputs[0])
    lam = lambda P, z, m=m: (lambda me: (me.from_pydata([(x, y, z) for x, y in P], [], [tuple(range(len(P)))]), me.materials.append(m), dat(me)))(bpy.data.meshes.new('nuoc'))
    lam([(5.2, .5), (13.6, .5), (13.6, 8.6), (11.5, 11.5), (8.6, 14.6), (5.7, 14.6), (5.7, 10.8), (.5, 10.8), (.5, 5.2)], .022)
    TOI and [lam(P, z, d) for P, z in (([(-60, -60), (60, -60), (60, -12.5), (-60, -12.5)], .012), ([(-60, -12.5), (60, -12.5), (60, -3.5), (-60, -3.5)], -.150), ([(-12.5, -3.5), (-3.5, -3.5), (-3.5, 60), (-12.5, 60)], -.150), ([(-3.5, -3.5), (60, -3.5), (60, .0), (4, 0), (0, 4), (0, 60), (-3.5, 60)], .012))]
def gom():
    """Gốm tráng men: màu đọc từ thuộc tính 'mau', mỗi mảnh lệch nhẹ một chút như men nung thật."""
    m = bpy.data.materials.new('gom_vay'); m.use_nodes = True; m['be_mat'] = 'khong'; N, J = m.node_tree.nodes, m.node_tree.links.new; b = N['Principled BSDF']; a = N.new('ShaderNodeAttribute'); a.attribute_name = 'mau'; g = N.new('ShaderNodeNewGeometry'); h = N.new('ShaderNodeHueSaturation'); r = N.new('ShaderNodeMapRange'); r.inputs[3].default_value, r.inputs[4].default_value = .88, 1.07; t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 9; t.inputs['Detail'].default_value = 6; u = N.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .10; u.inputs['Distance'].default_value = .004
    J(a.outputs['Color'], h.inputs['Color']); J(g.outputs['Random Per Island'], r.inputs[0]); J(r.outputs[0], h.inputs['Value']); J(h.outputs[0], b.inputs['Base Color']); J(g.outputs['Position'], t.inputs[0]); J(t.outputs[0], u.inputs['Height']); J(u.outputs[0], b.inputs['Normal']); J(a.outputs['Alpha'], b.inputs['Metallic']); w = N.new('ShaderNodeMapRange'); w.inputs[2].default_value = .85; w.inputs[3].default_value, w.inputs[4].default_value = .36, .045; J(a.outputs['Alpha'], w.inputs[0]); J(w.outputs[0], b.inputs['Roughness']); b.inputs['Coat Weight'].default_value = .7; b.inputs['Coat Roughness'].default_value = .09; M['gom_vay'] = m
gom(); luong_sac(); T4, K4, GV = d['TG'], ng_['K'], d['g']; tam = d['N'][d['Q']].mean(1); CAO0 = 3.3; ben = MG.ham(tam); s_ = (tam - C) @ MG.TR; trong_mat = 1 / (1 + np.exp((ben - 2.2) / .55))      # 1 ở lòng hầm, 0 ngoài mặt phố
VUON_ = (GV[:, 2] > .55) & (trong_mat > .25) & (s_ < -1.5) & (tam[:, 2] > 8)
def vo():
    V, F, MA, CL = [], [], [], []; VK, FK = [], []
    for c in np.where(tam[:, 2] > CAO0)[0]:
        if CG.trong_cong(tam[c]): continue      # miệng cầu tầng 6: cổng thông, không có vảy
        for k in range(4):
            P = T4[c, k]; m = P.mean(0); n = np.cross(P[1] - P[0], P[2] - P[0]); L = np.linalg.norm(n); n = n / L * np.sign(n @ GV[c]); r = math.sqrt(L / 2); q = 1 - min(.35, .045 / (r * .45)); I = m + (P - m) * q; I = I if np.cross(I[1] - I[0], I[2] - I[0]) @ n > 0 else I[::-1]; kin = K4[c, k] and not VUON_[c]; ng = len(VK if kin else V); day = .02 if kin else .075
            (VK if kin else V).extend([*I, *(I - n * day)]); f = [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)]; (FK if kin else F).extend([tuple(ng + i for i in q_) for q_ in f]) if not kin else FK.append((ng, ng + 1, ng + 2))
            if not kin: w = trong_mat[c]; a, b = np.array([.80, .775, .72, .0]), np.array([.86, .50, .27, 1.]); CL += [a * (1 - w) + b * w] * 6
    me = bpy.data.meshes.new('vay_gom'); me.from_pydata([tuple(v) for v in V], [], F); at = me.color_attributes.new('mau', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.array(CL).ravel()); me.materials.append(M['gom_vay']); dat(me)
    me = bpy.data.meshes.new('vay_kinh'); me.from_pydata([tuple(v) for v in VK], [], FK); me.materials.append(M['kinh_v']); dat(me)
def ong(ten, AB, r, m, k=8):
    """Gộp nhiều ống tròn vào một lưới."""
    V, F = [], []
    for (a, b), q in zip(AB, r):
        a, b = np.array(a), np.array(b); z = b - a; L = np.linalg.norm(z)
        if L < .03: continue
        z /= L; x = np.cross(z, (0, 0, 1.)) if abs(z[2]) < .95 else np.cross(z, (1., 0, 0)); x /= np.linalg.norm(x); y = np.cross(z, x); n = len(V)
        for e in (a, b): V += [tuple(e + q * (math.cos(t) * x + math.sin(t) * y)) for t in np.arange(k) * 2 * math.pi / k]
        F += [(n + i, n + (i + 1) % k, n + k + (i + 1) % k, n + k + i) for i in range(k)]
    me = bpy.data.meshes.new(ten); me.from_pydata(V, [], F); me.polygons.foreach_set('use_smooth', [True] * len(F)); me.materials.append(M[m]); dat(me)
def luoi_thep():
    Y, AB, co = kg['Y'], kg['AB'], kg['co']; DKI = [.168, .219, .273, .273, .324, .406, .406, .508]; ong('thep', [(Y[a], Y[b]) for a, b in AB], [DKI[c] / 2 for c in co], 'thep'); ong('vien', [(Y[a], Y[b]) for a, b in kg['VIEN']], [.162] * len(kg['VIEN']), 'thep', 12)      # khung viền năm cổng
def dai_sang():
    """Vòng sáng đồng tâm trong lòng mắt, khoảng cách ngắn dần về phía xa: phối cảnh cưỡng bức, hầm trông sâu hơn thật."""
    s, b = -8.2, 3.1
    while s < 8.5:
        L = []
        for t in np.arange(120) * 2 * math.pi / 120:
            r_ = math.cos(t) * MG.NG + math.sin(t) * MG.LEN; o = C + MG.TR * s; ro = np.arange(.5, 16, .1); v = MG.f(o + ro[:, None] * r_); k = np.where(v < 0)[0]
            if not len(k): L.append(None); continue
            a, e = ro[max(k[0] - 1, 0)], ro[k[0]]
            for _ in range(16): m = (a + e) / 2; a, e = (a, m) if MG.f(o + m * r_) < 0 else (m, e)
            L.append(o + (a - .30) * r_)
        ong('vong', [(a, e) for a, e in zip(L, L[1:] + L[:1]) if a is not None and e is not None and np.linalg.norm(a - e) < 1.2], [.045] * 120, 'dai', 8); s += b; b = max(.75, b * .78)
from shapely.ops import unary_union
BTR = json.load(open(DL + 'bo_tri.json'))['tang']
def trong_nha():
    for t in range(9):
        z = Z[t]
        for ext, lo in TT[t]:
            p = [tuple(q) for q in ext[:-1]]; lt(p, z - .30 if t else -.04, z if t else .02, 'san_t' if t else 'da_sang2'); pg = Polygon(ext)
            if t:
                q = list(pg.exterior.coords); ong(f'led{t}', [((a[0], a[1], z - .33), (b[0], b[1], z - .33)) for a, b in zip(q, q[1:])], [.022] * len(q), 'led', 5); w = pg.buffer(-.25); w.geom_type == 'Polygon' and lt(list(w.exterior.coords)[:-1], z + .005, z + .02, 'san_go' if t % 2 else 'san')
            tr = pg.buffer(-1.0); x0, y0, x1, y1 = pg.bounds; h = (Z[t + 1] if t < 8 else DINH)
            for x in np.arange(x0 + 1, x1, 2.4):
                for y in np.arange(y0 + 1, y1, 2.4):
                    if not tr.contains(Point(x, y)) or any(a - .4 < x < b + .4 and c - .4 < y < e + .4 for l in MG.LOI for a, b, c, e in [l['o']]): continue
                    o = Point(x, y); xa = pg.exterior.distance(o); MG.f(np.array([x, y, h - .5])) < -.5 and R.random() < .85 and hop(x - .55, x + .55, y - .05, y + .05, h - .46, h - .42, 'den_vp')
                    if xa < 2.2 and t and R.random() < .22 and all(math.dist((x, y), b[:2]) > 1.1 for b in BTR[t]['ban']) and not any(Polygon(p['dg']).buffer(.3).contains(o) for p in BTR[t]['phong']): DU.append((x, y, R.random() * 360, z + .02))
        # bàn ghế, vách phòng: đúng mặt bằng bố trí
        for x, y, k in BTR[t]['ban']:
            do('ban_lam_viec', x, y, k, z + .02); a = math.radians(k); gx, gy = x + .75 * math.sin(a), y - .75 * math.cos(a); do('ghe_xoay', gx, gy, k, z + .02); R.random() < .35 and NG.append((gx, gy, k, z + .02))
        for p in BTR[t]['phong']:
            g_ = Polygon(p['dg']); q = p['dg']; ngoai = unary_union([Polygon(a) for a, _ in TT[t]]).exterior if len(TT[t]) == 1 else None
            for a, b in zip(q, q[1:]):
                if math.dist(a, b) < .9: continue
                n = np.array([b[1] - a[1], a[0] - b[0]]) / math.dist(a, b) * .012; lt([tuple(np.array(a) + n), tuple(np.array(b) + n), tuple(np.array(b) - n), tuple(np.array(a) - n)], z + .02, z + 2.9, 'kinh_trong'); lt([tuple(np.array(a) + n * 2), tuple(np.array(b) + n * 2), tuple(np.array(b) - n * 2), tuple(np.array(a) - n * 2)], z + 2.9, z + 2.98, 'ron')
            if p['kieu'] == 'hop': c = g_.centroid; hop(c.x - 1.1, c.x + 1.1, c.y - .5, c.y + .5, z + .70, z + .74, 'go_dung'); hop(c.x - .5, c.x + .5, c.y - .15, c.y + .15, z + .02, z + .70, 'ron')
    for x, y, h, w in json.load(open(DL + 'bo_tri.json'))['cua_chinh']:      # hai cửa chính của sảnh
        u = np.array([-math.sin(math.radians(h)), math.cos(math.radians(h))]); [tru(*(np.array([x, y]) + u * s), .06, .0, 2.5, 'ron', 8) for s in (-w / 2, 0, w / 2)]; p = [np.array([x, y]) + u * s + np.array([-u[1], u[0]]) * r for s, r in ((-w / 2, -.07), (w / 2, -.07), (w / 2, .07), (-w / 2, .07))]; lt([tuple(q) for q in p], 2.44, 2.58, 'ron')
    for x, y, s_ in ((21.85, 10.8, -1), (10.35, 30.8, 1)):      # cửa thoát của hai thang, mở thẳng ra ngoài trời
        hop(x - .66, x + .66, min(y, y + .05 * s_), max(y, y + .05 * s_), .0, 2.22, 'ron'); hop(x - .60, x + .60, min(y, y + .07 * s_), max(y, y + .07 * s_), .02, 2.16, 'thep'); hop(x + .36, x + .48, min(y, y + .13 * s_), max(y, y + .13 * s_), 1.0, 1.05, 'ron'); hop(x - .28, x + .28, min(y, y + .09 * s_), max(y, y + .09 * s_), 2.30, 2.48, 'led')
    for a, b, c, e, tr in ((20.5, 23.2, 10.8, 17.9, 99), (18.6, 20.5, 10.8, 17.6, 99), (18.2, 18.6, 10.8, 17.0, 99), (9.0, 13.6, 27.2, 30.8, 99), (9.0, 11.7, 23.7, 27.2, 99), (11.7, 13.6, 24.4, 27.2, Z[5] - .3)):
        if tr < 99: hop(a, b, c, e, 0, tr, 'go_dung'); continue
        dinh = next(z for z in np.arange(36.5, 20, -.2) if all(MG.f(np.array([[x, y, z]]))[0] < -.35 for x in (a, b) for y in (c, e))); hop(a, b, c, e, 0, dinh, 'go_dung')
    # mái: sàn kỹ thuật dưới vỏ
    p = MG.cat(DINH, .55); [lt(list(q.exterior.coords)[:-1], DINH - .3, DINH, 'san_t') for q in ([p] if p.geom_type == 'Polygon' else p.geoms)]
    # kính tầng trệt lùi sau lưới thép
    q = list(Polygon(TT[0][0][0]).simplify(.05).exterior.coords)
    for a, b in zip(q, q[1:]):
        L = math.dist(a, b); m = max(1, round(L / 1.5)); n = np.array([b[1] - a[1], a[0] - b[0]]) / max(L, 1e-6) * .012
        for i in range(m):
            p0, p1 = [np.array(a) + (np.array(b) - np.array(a)) * s for s in (i / m, (i + 1) / m)]; h = min(4.1, *[next((z for z in np.arange(4.1, .4, -.1) if MG.f(np.array([*p_, z])) < 0), .4) for p_ in (p0, p1)])
            lt([tuple(p0 + n), tuple(p1 + n), tuple(p1 - n), tuple(p0 - n)], .02, h, 'kinh_trong'); tru(p0[0], p0[1], .035, .0, h, 'ron', 8)
NG, DU = [], []; CAU = {}
def cau():
    """Cầu kính băng ngang lòng mắt ở sàn tầng 6, nối hai cánh."""
    z = Z[5]; o = C + MG.TR * 3.0; o = np.array([o[0], o[1], z + .1]); n = MG.NG; lo = [next(t for t in np.arange(0, 9, .1) if MG.f(o + s * n * t) < -.4) for s in (1, -1)]; lo = [q + .5 for q in lo]; a, b = o + n * lo[0], o - n * lo[1]; CAU.update(a=a, b=b, dai=float(sum(lo)) - 1.0); e = np.array([-n[1], n[0], 0]) * 1.25
    lt([tuple((a + e)[:2]), tuple((b + e)[:2]), tuple((b - e)[:2]), tuple((a - e)[:2])], z - .22, z, 'thep'); [(ong(f'lc{s}', [(a + s * e + [0, 0, 1.0], b + s * e + [0, 0, 1.0])], [.03], 'thep'), ong(f'lw{s}', [(a + s * e + [0, 0, -.34], b + s * e + [0, 0, -.34])], [.035], 'led'), lt([tuple((a + s * e)[:2]), tuple((b + s * e)[:2]), tuple((b + s * e * .985)[:2]), tuple((a + s * e * .985)[:2])], z, z + .98, 'kinh_trong')) for s in (1, -1)]
def vuon_mat():
    for c in np.where(VUON_)[0]:
        p = tam[c] + GV[c] * .05
        if R.random() < .80: cay(R.choice(('trau_ba', 'bong_giay', 'trau_ba', 'chuoi_ngoc', 'lan_y')), p[0], p[1], R.uniform(.55, .95), p[2] - .08)
def dat_san():
    V_ = TK.DE['vat_goc']; lt([(V_, 0), (30, 0), (30, 40), (0, 40), (0, V_)], -.10, .0, 'da_sang2'); hop(26.2, 30, 0, 40, -.05, .014, 'be_tong')
    for i, (a, b, c, e) in enumerate(TK.CAY_XANH[:3]):
        hop(a, b, c, e, -.05, .12, 'da_sang'); hop(a + .1, b - .1, c + .1, e - .1, .08, .15, 'co')
        for _ in range(int((b - a) * (e - c) * .5)): x, y = R.uniform(a + .4, b - .4), R.uniform(c + .4, e - .4); cay(R.choice(('chuoi_ngoc', 'trang', 'lan_y', 'luoi_ho')), x, y, R.uniform(.5, .85), .14)
    for x in (21.4, 24.4): cay('bang_lang', x, 2.7, .62, .13, lon=True)
    for y in (22.0, 28.0): cay('bang_lang', 2.3, y, .62, .13, lon=True)
    guong_nuoc()
    with khung(19.0, .15, 0): hop(-1.9, 1.9, .0, .25, 0, .62, 'thep'); chu('MẮT GIÓ', 0, -.005, .33, .40, 'chu_sang', .025)
def nguoi_():
    for m, x, y, g, c_ in (('con', 9, -5.6, 0, 'bac'), ('gam_cao', 24, -10.4, 180, 'trang'), ('con', 45, -5.5, 0, 'xanh')): xe(m, x, y, g, -.15, c_)
    xe('gam_cao', -5.7, 30, 90, -.15, 'den' if 'xe_den' in M else 'xanh'); XB.xe_ga(-5.2, 9, 92, 'do', -.15); XB.xe_so(-6.4, 13.5, 88, 'xanh', -.15)
    nhom(['e', 'f'], 13.3, 9.9); nguoi('k', 8.9, 12.9, 120); nguoi('p', 9.6, 13.4, 300); nguoi('u', 14.6, 4.2, nhin=(12, 12)); nguoi('hk03', 7.4, -2.2, 90); nguoi('hk06', 12.6, -2.0, 270); nguoi('hk08', -1.9, 7.4, 180); nguoi('hk01', -1.5, 17.5, 0); nguoi('hk10', 20.4, -1.8, 90); nguoi('hk11', 9.0, -2.4, 90); nguoi('hk12', 9.7, -2.5, 90); nguoi('hk02', 6.6, 15.4, 200); nguoi('hk05', 3.2, 9.6, 130); nguoi('j', 11.6, 10.6, 130)
    for x, y, k, z in NG: ngoi('r', x, y, k, z)
    for x, y, k, z in DU[:40]: nguoi(R.choice('ktpjuef'), x, y, k, z)
    a, b = CAU['a'], CAU['b']; [nguoi(m, *(a + (b - a) * t)[:2], k, Z[5]) for m, t, k in (('e', .36, 228 - 90 + 180), ('f', .46, 200), ('u', .68, 318))]
vo(); luoi_thep(); dai_sang(); trong_nha(); cau(); dat_san(); pho(); vuon_mat(); K.GOC_CAY.clear(); chot(); nguoi_()
TROI = dict(toi=(os.environ.get('TROI', 'chang_vang'), -128), ngay=('trua', -135), vom=('nang', -160), mat=('chang_vang', 40), cao=('trua', -140), bac=('nang', -185), cua=('trua', -100), cong=('trua', -140)); CAM = dict(cua=((30.5, -1.5, 1.6), (21.6, 11.5, 2.2), 30, (4, 5)), cong=((5.5, 6.5, 1.6), (14.6, 17.4, 2.6), 24, (4, 5)), toi=((-19.5, -20.5, 1.5), (11.2, 18.0, 7.6), 24.2, (4, 5)), ngay=((-13.6, -13.0, 1.65), (11.2, 18.0, 19.4), 23, (4, 5)), vom=((1.2, 1.4, 1.6), (13, 15.2, 4.2), 19, (16, 10)), cao=((-38, -40, 46), (14.5, 19, 16.5), 40, (4, 5)), mat=(tuple(C + MG.TR * 11.5 + np.array([0, 0, -2.2])), tuple(C - MG.TR * 20 + np.array([0, 0, 2.5])), 17, (16, 10)), bac=((-11, 46, 1.7), (9, 21, 18), 21, (4, 5)))
if TOI: K.sc['uot'] = .55
BT.troi(*TROI[goc]); v, n, f, tl = CAM[goc]; qua_gan(v, f); o = may(v, n, f)
if goc in ('mat',): o.data.shift_y = 0; o.rotation_euler = (VV(n) - VV(v)).to_track_quat('-Z', 'Y').to_euler()
K.sc.view_settings.exposure += (-1.0 if goc == 'mat' else .05 if TOI else -.5 if goc == 'vom' else 0) + float(os.environ.get('EV', 0)); json.dump(dict(cau=CAU['dai']), open(DL + 'cau.json', 'w'))
print('vật', len(K.sc.objects), 'vườn', int(VUON_.sum()), 'cầu', CAU['dai'], flush=True); chup(f'{ra}/{goc}.png', spp, rong, tl); os._exit(0)
