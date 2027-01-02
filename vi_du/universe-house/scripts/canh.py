# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Dựng ảnh Universe House. python canh.py <góc> <thư mục ra> <số mẫu> <bề rộng>
góc: khop, lech, san, bac, dong (hoàng hôn) | ngay, gan, sau, cao, cao2 (ban ngày) | hoi (trong hội trường)"""
import sys, os, json, math, random
D_ = os.path.dirname(os.path.abspath(__file__)); S3_ = os.environ.get('ISA3D', os.path.join(D_, '..', '..', '..', 'scripts_3d')); sys.path[:0] = [D_, S3_]; DL = os.path.join(D_, '..', 'du_lieu', '')
goc, ra, spp, rong = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
import numpy as np
from nen3d import *; from canh_quan import *; from noi_that import *; from xep_nguoi import *; from xe_may import *; import nen3d as K, xe_hai_banh as XB, bau_troi as BT
from cay_viet import cay; from bat_dong_san import nha_pho
R = random.Random(7)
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
from mathutils import Vector as VV; from shapely.geometry import Polygon, Point
TOI = False; R = random.Random(5)
M.update(led=phat('led', (1, .70, .40), 18 if TOI else 1.5), den_vp=phat('den_vp', (1, .80, .55), 120 if TOI else 6), dai=phat('dai', (1, .80, .52), 4.5 if TOI else 4), thep=vl('thep', (.80, .79, .76), .38), san_t=vl('san_t', (.78, .77, .74), .5), ron=vl('ron', (.03, .03, .033), .5), da_sang2=gach_lat('da_sang2', (.56, .55, .52), (.64, .63, .60), (.34, .33, .32), 1.2, .6, .5))
M['kinh_v'] = kinh('kinh_v', (.80, .90, .92), .07); [M[k].__setitem__('be_mat', 'khong') for k in ('thep', 'san_t', 'ron', 'led', 'dai', 'den_vp', 'kinh_v')]; M['da_sang2']['be_mat'] = 'gach'
import khoi as RB; TOI = goc in ('toi', 'khop', 'lech', 'san', 'bac', 'dong'); Z = RB.Z; DINH = RB.DINH; BTR_ = json.load(open(DL + 'bo_tri.json')); BTR = BTR_['tang']; da = lambda g: [g] if g.geom_type == 'Polygon' else [q for q in getattr(g, 'geoms', []) if q.geom_type == 'Polygon']
def men(ten, a, nham=.32, kim=0):
    """Gốm nung: mỗi viên lệch màu nhẹ, mặt hơi gợn."""
    m = bpy.data.materials.new(ten); m.use_nodes = True; m['be_mat'] = 'khong'; N, J = m.node_tree.nodes, m.node_tree.links.new; b_ = N['Principled BSDF']; g = N.new('ShaderNodeNewGeometry'); h = N.new('ShaderNodeHueSaturation'); r = N.new('ShaderNodeMapRange'); r.inputs[3].default_value, r.inputs[4].default_value = .80, 1.16; h.inputs['Color'].default_value = (*a, 1); J(g.outputs['Random Per Island'], r.inputs[0]); J(r.outputs[0], h.inputs['Value']); J(h.outputs[0], b_.inputs['Base Color'])
    t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 1.1; u = N.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .07; J(g.outputs['Position'], t.inputs[0]); J(t.outputs[0], u.inputs['Height']); J(u.outputs[0], b_.inputs['Normal']); b_.inputs['Roughness'].default_value = nham; b_.inputs['Metallic'].default_value = kim; b_.inputs['Coat Weight'].default_value = .5; b_.inputs['Coat Roughness'].default_value = .06; return m
M.update(m7=men('m7', (.045, .085, .20)), m6=men('m6', (.80, .77, .70)), m8=men('m8', (.50, .115, .045)), m5=men('m5', (.72, .47, .19), .26, .75))
for k, c_, q in (('k7', (.50, .62, .80), .15), ('k6', (.84, .90, .90), .10), ('k8', (.93, .66, .52), .13), ('k5', (.95, .82, .56), .15)): M[k] = kinh(k, c_, q); M[k]['be_mat'] = 'khong'
M['guong_ro'] = vl('guong_ro', (.90, .91, .92), .02, 1); M['guong_ro']['be_mat'] = 'khong'; M['vach_sang'] = phat('vach_sang', (1, .72, .36), 13 if TOI else 2.2); M['vach_sang']['be_mat'] = 'khong'; M['den_vp'] = phat('den_vp', (1, .82, .58), 1000 if TOI else 6); M['den_vp']['be_mat'] = 'khong'
P0 = np.array([-15.0, -16.5, 1.65])      # điểm khớp: góc vỉa hè đối diện, mắt người đứng cao 1,65 m
# ---- vỏ
def vo():
    """Mỗi khối một kiểu mặt: 7 mặt lam đứng lượn sóng, 6 mặt ô vuông khung dày, 8 mặt vảy tam giác, 5 mặt tam giác gấp nổi."""
    RR = np.random.default_rng(3); so = dict(kin=0, dac=0); G = {}
    def gop(m, V, F): v, f = G.setdefault(m, ([], [])); n = len(v); v += [tuple(q) for q in V]; f += [tuple(n + i for i in q) for q in F]
    def lang(V, n, h0, h1, m, thu=1.):
        """Tấm dày từ h0 tới h1 theo pháp tuyến; thu: mặt ngoài thu nhỏ lại, thành mép vát."""
        V = np.asarray(V); V = V if np.cross(V[1] - V[0], V[2] - V[0]) @ n > 0 else V[::-1]; k = len(V); c = V.mean(0); W = c + (V - c) * thu; gop(m, [q + n * h0 for q in V] + [q + n * h1 for q in W], [tuple(range(k - 1, -1, -1)), tuple(range(k, 2 * k))] + [(j, (j + 1) % k, k + (j + 1) % k, k + j) for j in range(k)])
    def chim(i, V, n): c_ = np.mean(V, 0); return all(min(RB.f1(j, c_ + (q - c_) * .94 + n * .12) for j in range(len(RB.DS)) if j != i) < -.004 for q in V)
    def cua_o(V): c = np.mean(V, 0); return max(q[2] for q in V) < .1 or any(min(q[2] for q in V) < h + .15 and np.linalg.norm(c[:2] - np.array(g_)) < r_ for g_, r_, h in CUA_VO)
    def giao(pg, u, w, o, j):
        """Phần mặt phẳng pg nằm trong khối j, toạ độ 2D của mặt."""
        H = pg
        for n2, _, e2 in RB.MP[j]:
            a, b, c = e2[:3] @ u, e2[:3] @ w, e2[:3] @ o + e2[3]; L_ = math.hypot(a, b)
            if L_ < 1e-6:
                if c > -.004: return Polygon()
                continue
            q = np.array([-a * c, -b * c]) / L_ ** 2; d = np.array([-b, a]) / L_; m = np.array([a, b]) / L_; H = H.intersection(Polygon([q + d * 90, q - d * 90, q - d * 90 - m * 90, q + d * 90 - m * 90]))
            if H.is_empty or H.geom_type != 'Polygon': return Polygon()
        return H
    for i, (k, mp) in enumerate(zip(RB.DS, RB.MP)):
        m, kg = k[3], 'k' + k[3][1]
        for n, v, e in mp:
            if n[2] < -.99 and v[0][2] < .1: continue
            mai, day = n[2] > .99, n[2] < -.99; d = [v[(j + 1) % len(v)] - v[j] for j in range(len(v))]; ng = max((q for q in d if abs(q[2]) < .01), key=np.linalg.norm, default=d[0]); u = ng / np.linalg.norm(ng); w = np.cross(n, u); w = -w if w[2] < -.01 else w; o = v.mean(0); a, b = (v - o) @ u, (v - o) @ w; pg = Polygon(list(zip(a, b))); D3 = lambda P: np.array([o + u * s + w * r for s, r in P]); ho_ = pg.difference(unary_union([giao(pg, u, w, o + n * .03, j) for j in range(len(RB.DS)) if j != i]))
            def lc(V, n, h0, h1, m, thu=1.):      # cắt tấm đúng theo đường giao với khối khác
                P = Polygon([((q - o) @ u, (q - o) @ w) for q in V]); 
                if ho_.contains(P): return lang(V, n, h0, h1, m, thu)
                for q in da(P.intersection(ho_)): q.area > .004 and q.exterior.length > .3 and lang(D3(list(q.exterior.coords)[:-1]), n, h0, h1, m, 1.)
            def o_(P, lui=.045):
                t = Polygon(P).intersection(pg).buffer(-lui, join_style=2); return [] if t.is_empty or t.area < .05 else [D3(list(q.exterior.coords)[:-1]) for q in da(t)]
            if mai or day:
                nu, nv = max(1, round(np.ptp(a) / 1.8)), max(1, round(np.ptp(b) / 1.8)); du, dv = np.ptp(a) / nu, np.ptp(b) / nv
                for p in range(nu):
                    for q_ in range(nv):
                        x0, y0 = a.min() + p * du, b.min() + q_ * dv
                        for V in o_([(x0, y0), (x0 + du, y0), (x0 + du, y0 + dv), (x0, y0 + dv)], .012):
                            if not chim(i, V, n): lc(V, n, -.10, -.01, 'da_sang2') if mai else lc(V, n, 0, .05, 'guong_ro' if V[0][2] < 9 or i == 6 else 'san_t')
                continue
            if i == 0:      # 7 mặt: kính từ sàn tới trần, lam gốm đứng, độ nhô chạy thành sóng quanh nhà
                nu = round(np.ptp(a) / 1.53); du = np.ptp(a) / nu; cao = [0, 4.5, 8.1, 11.7, 15.3]; z0 = o[2]
                for p in range(nu):
                    x0 = a.min() + p * du
                    for h0, h1 in zip(cao, cao[1:]):
                        for V in o_([(x0, h0 + .0 - z0), (x0 + du, h0 - z0), (x0 + du, h1 - .55 - z0), (x0, h1 - .55 - z0)], .03):
                            if not (chim(i, V, n) or cua_o(V)): lc(V, n, -.04, 0, kg); so['kin'] += 1
                        for V in o_([(x0, h1 - .55 - z0), (x0 + du, h1 - .55 - z0), (x0 + du, h1 - z0), (x0, h1 - z0)], .02):
                            if not chim(i, V, n): lc(V, n, -.05, .12, m); so['dac'] += 1
                for q in range(nu * 3):
                    x = a.min() + (q + .5) * du / 3; c = D3([(x, 0)])[0]; t_ = math.atan2(c[1] - 25.6, c[0] - 16)
                    for h0, h1 in ((3.95, 8.1), (8.1, 11.7), (11.7, 15.3)):
                        s_ = .16 + .30 * (.5 + .5 * math.sin(3 * t_ + h0 * .42)); V = D3([(x - .045, h0 - z0), (x + .045, h0 - z0), (x + .045, h1 - z0), (x - .045, h1 - z0)])
                        if not any(min(RB.f1(j, r + n * (s_ + .1)) for j in range(1, len(RB.DS))) < 0 for r in [*V, V.mean(0)]): lc(V, n, .04, s_, m)
            elif 1 <= i <= 4:      # 6 mặt: mỗi lớp bốn ô vuông lớn như viên khối, khung dày bo vát, lòng ô là kính hoặc chín viên gốm
                c_ = np.ptp(a) / 4; hh = np.ptp(b)
                for p in range(4):
                    if i == 2:
                        x0, y0 = a.min() + p * c_, b.min()
                        for qx in range(4):
                            for qy in range(4):      # gương vạn hoa: mỗi viên nghiêng một chút nên soi một mảnh trời, mảnh phố khác nhau
                                X_, Y_, s_ = x0 + qx * c_ / 4, y0 + qy * hh / 4, .012; V = D3([(X_ + s_, Y_ + s_), (X_ + c_ / 4 - s_, Y_ + s_), (X_ + c_ / 4 - s_, Y_ + hh / 4 - s_), (X_ + s_, Y_ + hh / 4 - s_)])
                                if not ho_.contains(Point(X_ + c_ / 8, Y_ + hh / 8)): continue
                                tx, ty = RR.normal(0, .075), RR.normal(-.03, .085); c = V.mean(0); W = np.array([q + n * (.12 + tx * ((q - c) @ u) + ty * ((q - c) @ w)) for q in V]); W = W if np.cross(W[1] - W[0], W[2] - W[0]) @ n > 0 else W[::-1]; Q = np.array([q - n * ((q - c) @ n + .03) for q in W]); gop(('guong_troi', 'guong_troi', 'guong_dong')[RR.integers(3)], [*Q, *W], [(3, 2, 1, 0), (4, 5, 6, 7)] + [(j, (j + 1) % 4, 4 + (j + 1) % 4, 4 + j) for j in range(4)])
                        so['kin'] += 1; continue
                    x0, y0 = a.min() + p * c_, b.min(); V = D3([(x0, y0), (x0 + c_, y0), (x0 + c_, y0 + hh), (x0, y0 + hh)])
                    if chim(i, V, n): continue
                    kin = CUBE_KIN[(p + 4 * i + int(n[0] * 3 + n[1] * 5 + 9)) % len(CUBE_KIN)]; g, N_ = .05, .34; r = .30
                    vien = [(x0 + g, y0 + g, x0 + c_ - g, y0 + r), (x0 + g, y0 + hh - r, x0 + c_ - g, y0 + hh - g), (x0 + g, y0 + r, x0 + r, y0 + hh - r), (x0 + c_ - r, y0 + r, x0 + c_ - g, y0 + hh - r)]
                    for A, B, C_, D_ in vien:
                        lc(D3([(A, B), (C_, B), (C_, D_), (A, D_)]), n, -.05, N_, m)
                    if kin: lc(D3([(x0 + r, y0 + r), (x0 + c_ - r, y0 + r), (x0 + c_ - r, y0 + hh - r), (x0 + r, y0 + hh - r)]), n, -.03, .0, kg); so['kin'] += 1; X_ = x0 + c_ * (.36 if p % 2 else .64); lc(D3([(X_ - .03, y0 + r), (X_ + .03, y0 + r), (X_ + .03, y0 + hh - r), (X_ - .03, y0 + hh - r)]), n, -.02, .10, 'nep'); lc(D3([(x0 + r, y0 + r), (x0 + c_ - r, y0 + r), (x0 + c_ - r, y0 + r + .06), (x0 + r, y0 + r + .06)]), n, 0, .05, 'vien_sang')
                    else:
                        s3 = (c_ - 2 * r) / 3; t3 = (hh - 2 * r) / 3; so['dac'] += 1
                        for q in range(9): X_, Y_ = x0 + r + (q % 3) * s3, y0 + r + (q // 3) * t3; lc(D3([(X_ + .03, Y_ + .03), (X_ + s3 - .03, Y_ + .03), (X_ + s3 - .03, Y_ + t3 - .03), (X_ + .03, Y_ + t3 - .03)]), n, -.05, .10 + .10 * ((q * 5 + p) % 3) / 2, m, .93)
            elif i == 5:      # 8 mặt: lưới tam giác, giữa mặt là kính như lồng đèn, dần đặc về cạnh
                nn = 8; A, B, C_ = v; lay = lambda p, q: A + (B - A) * p / nn + (C_ - A) * q / nn
                for p in range(nn):
                    for q in range(nn - p):
                        for T_ in ([(p, q), (p + 1, q), (p, q + 1)], [(p + 1, q), (p + 1, q + 1), (p, q + 1)]):
                            if sum(T_[1]) > nn: continue
                            V = np.array([lay(*t) for t in T_]); c = V.mean(0); V = c + (V - c) * .955
                            if chim(i, V, n) or 12 < c[0] < 19.5 and 29.7 < c[1] < 33 and c[2] < 31: continue
                            bi = np.linalg.solve(np.array([A, B, C_]).T, c).min() * 3 if abs(np.linalg.det(np.array([A, B, C_]))) > 1e-6 else .5
                            if bi > .30 + RR.random() * .16: lc(V, n, -.03, 0, kg); so['kin'] += 1
                            else: lc(V, n, -.05, .10 + .34 * (1 - bi), m, .80); so['dac'] += 1
            else:      # 5 mặt: ô vuông xẻ chéo, một nửa gấp nổi; lỗ kính mở rộng dần như cánh quạt về phía góc phố
                nu, nv = max(1, round(np.ptp(a) / 1.98)), max(1, round(np.ptp(b) / 1.98)); du, dv = np.ptp(a) / nu, np.ptp(b) / nv
                for p in range(nu):
                    for q in range(nv):
                        x0, y0 = a.min() + p * du, b.min() + q * dv; x1, y1 = x0 + du, y0 + dv; h = (p + q) % 2; T_ = ([(x0, y0), (x1, y0), (x1, y1)], [(x0, y0), (x1, y1), (x0, y1)]) if h else ([(x0, y0), (x1, y0), (x0, y1)], [(x1, y0), (x1, y1), (x0, y1)])
                        for j, P in enumerate(T_):
                            for V in o_(P, .04):
                                if chim(i, V, n): continue
                                c = V.mean(0); sg = math.sin(c[0] * .30 + c[2] * .34 + c[1] * .22 + .6)
                                if sg > (.15 if j else .55): lc(V, n, -.03, 0, kg); so['kin'] += 1
                                else: lc(V, n, -.05, .12 + .30 * max(0, .5 - sg) if j else .07, m, .84 if j else .98); so['dac'] += 1
            if i in (0, 5, 6):      # nẹp mép khối: cạnh sắc, đọc ra hình
                for j in range(len(v)):
                    p_, q_ = v[j], v[(j + 1) % len(v)]; kk = max(2, int(np.linalg.norm(q_ - p_) / .4)); W = [p_ + (q_ - p_) * t / kk for t in range(kk + 1)]; ok = [min(RB.f1(t, (x + y) / 2 + n * .05) for t in range(len(RB.DS)) if t != i) > -.02 and (x + y)[2] > .2 for x, y in zip(W, W[1:])]; t = 0
                    while t < kk:
                        if not ok[t]: t += 1; continue
                        e_ = t
                        while e_ < kk and ok[e_]: e_ += 1
                        CANH.append((tuple(W[t]), tuple(W[e_]), m)); t = e_
    for m in {c[2] for c in CANH}: q = [c for c in CANH if c[2] == m]; ong('canh_' + m, [(a_, b_) for a_, b_, _ in q], [.11] * len(q), m, 8)
    for m, (v, f_) in G.items(): me = bpy.data.meshes.new('vo_' + m); me.from_pydata(v, [], f_); me.materials.append(M[m]); dat(me)
    print('vỏ', so, flush=True); return so
CANH = []; CUBE_KIN = (1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1)
M['vien_sang'] = phat('vien_sang', (1, .78, .48), 5 if TOI else .6); M['vien_sang']['be_mat'] = 'khong'
from shapely.geometry import LineString, box; from shapely.ops import unary_union
CO = [1.6] * 1 + [1.6] * 4 + [1.55, 1.6]      # cỡ ô mỗi khối, gần bằng nhau để bốn khối cùng một nhịp
CUA_VO = [((8.0, 23.3), 1.25, 2.6), ((20.2, 17.2), 1.25, 2.6), ((15.5, 17.2), .95, 2.3), ((13.1, 33.95), .95, 2.3)]
# ---- đường sáng ghép hình: chỉ thành khối lập phương khi đứng đúng P0
def cham(d):
    """Tia từ P0 theo hướng d chạm khối nào đầu tiên: (khoảng cách, khối, pháp tuyến)."""
    R_ = None
    for i, mp in enumerate(RB.MP):
        t0, t1, nn = 0., 1e9, None
        for n, v, e in mp:
            a = e[:3] @ d; c = e[:3] @ P0 + e[3]
            if abs(a) < 1e-12:
                if c > 0: t0 = 1e9
                continue
            t = -c / a
            if a < 0:
                if t > t0: t0, nn = t, n
            else: t1 = min(t1, t)
        if nn is not None and t0 < t1 and (R_ is None or t0 < R_[0]): R_ = (t0, i, nn)
    return R_
KHOP = dict(tam=np.array([15.6, 20.6, 19.4]), a=14.2)
def khe_sang():
    """Khe hắt sáng chạy theo đúng đường hai khối cắt nhau. Chỉ giữ đoạn lộ ra ngoài."""
    SG = []; nhom_ = lambda i: 6 if 1 <= i <= 4 else i
    for i, mp in enumerate(RB.MP):
        for n, v, e in mp:
            u = v[1] - v[0]; u /= np.linalg.norm(u); w = np.cross(n, u); o = v.mean(0); pg = Polygon([((p - o) @ u, (p - o) @ w) for p in v])
            for j, mq in enumerate(RB.MP):
                if j == i or nhom_(i) == nhom_(j) and i in (1, 2, 3, 4): continue
                H = pg
                for n2, _, e2 in mq:      # cắt mặt i bằng từng nửa không gian của khối j
                    a, b, c = e2[:3] @ u, e2[:3] @ w, e2[:3] @ o + e2[3]; L_ = math.hypot(a, b)
                    if L_ < 1e-6:
                        if c > 0: H = Polygon()
                        continue
                    q = np.array([-a * c, -b * c]) / L_ ** 2; d = np.array([-b, a]) / L_; m = np.array([a, b]) / L_; H = H.intersection(Polygon([q + d * 90, q - d * 90, q - d * 90 - m * 90, q + d * 90 - m * 90]))
                    if H.is_empty: break
                if H.is_empty or H.geom_type != 'Polygon' or H.area < .05: continue
                L = H.exterior.difference(pg.exterior.buffer(.02))
                for g in getattr(L, 'geoms', [L]):
                    if g.is_empty or g.length < .15: continue
                    k = max(1, int(g.length / .3)); W = [o + u * p[0] + w * p[1] for p in (g.interpolate(t / k, True).coords[0] for t in range(k + 1))]
                    for a_, b_ in zip(W, W[1:]):
                        c_ = (a_ + b_) / 2
                        if c_[2] > .3 and not (RB.HOI[0] - .3 < c_[0] < RB.HOI[1] + .1 and RB.HOI[2] - .1 < c_[1] < RB.HOI[3] + .3 and Z[2] < c_[2] < Z[2] + 7.2 and (goc == 'hoi' or RB.f(c_ + n * .45) < 0)) and all(RB.f1(t, c_ + n * .02) > -.05 for t in range(len(RB.DS)) if t not in (i, j)): SG.append((tuple(a_ + n * .20), tuple(b_ + n * .20)))
    ong('khe', SG, [.085] * len(SG), 'khe_sang', 8); print('khe sáng', round(sum(math.dist(*q) for q in SG)), 'm', flush=True)
M['khe_sang'] = phat('khe_sang', (1, .66, .30), 42 if TOI else 3); M['khe_sang']['be_mat'] = 'khong'
M['guong_troi'] = vl('guong_troi', (.93, .95, .97), .012, 1); M['guong_troi']['be_mat'] = 'khong'; M['guong_dong'] = vl('guong_dong', (.93, .80, .62), .02, 1); M['guong_dong']['be_mat'] = 'khong'
def duong_khop():
    c, a = KHOP['tam'], KHOP['a']; h = c - P0; az = math.atan2(h[1], h[0]); cao = math.atan2(h[2], math.hypot(h[0], h[1])); f = h / np.linalg.norm(h); r = np.array([math.sin(az), -math.cos(az), 0]); up = np.cross(r, f)
    # khối lập phương ảo quay một góc về phía người xem, trục đứng hơi ngả để thấy ba mặt đều nhau
    A = [(math.sqrt(2 / 3) * (r * math.cos(q) + up * math.sin(q)) - f / math.sqrt(3) * -1) for q in (math.radians(90), math.radians(210), math.radians(330))]; A = [v / np.linalg.norm(v) for v in A]; goc_ = c - f * a * math.sqrt(3) / 2; L = []
    for x, y in ((0, 1), (1, 2), (2, 0)):
        for i in range(4): L += [(goc_ + A[x] * a * i / 3, goc_ + A[x] * a * i / 3 + A[y] * a), (goc_ + A[y] * a * i / 3, goc_ + A[y] * a * i / 3 + A[x] * a)]
    D = {}; [D.setdefault(tuple(sorted([tuple(p.round(4)), tuple(q.round(4))])), (p, q)) for p, q in L]; SG = []; lo_ = tong_ = 0
    for p, q in D.values():
        truoc = None; n_ = 220
        for j in range(n_ + 1):
            x = p + (q - p) * j / n_; d = x - P0; d = d / np.linalg.norm(d); k = cham(d); tong_ += 1; lo_ += k is None
            hien = (P0 + d * (k[0] - min(1.2, .30 / max(.1, abs(d @ k[2])))), k[1], tuple(k[2].round(3))) if k else None
            if hien and truoc and hien[1:] == truoc[0][1:]: truoc.append(hien)
            else:
                if truoc and len(truoc) > 2: SG.append((truoc[0][0], truoc[-1][0], np.array(truoc[0][2])))
                truoc = [hien] if hien else None
        if truoc and len(truoc) > 2: SG.append((truoc[0][0], truoc[-1][0], np.array(truoc[0][2])))
    ong('khop', [(a_, b_) for a_, b_, _ in SG], [.04] * len(SG), 'vach_sang', 8); print('đường khớp', len(D), 'nét,', len(SG), 'đoạn đèn, dài', round(sum(float(np.linalg.norm(b_ - a_)) for a_, b_, _ in SG)), 'm, hụt ngoài khối', round(lo_ / tong_, 3), flush=True)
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
# ---- trong nhà
import vui_choi as VC; VC.vat_lieu(); VC.R = R; do_khu = VC.do_khu; hoi_truong = lambda z, cao=3.3, **q: VC.hoi_truong(z, RB.HOI, cao, **q)
NG, DU = [], []
def trong_nha():
    for t in range(8):
        z = Z[t]; h = Z[t + 1] if t < 7 else Z[7] + 4.2
        for g in da(RB.san(t)):
            p = list(g.exterior.coords)[:-1]; lt(p, z - .32 if t else -.04, z if t else .02, 'san_t'); q = g.buffer(-.1); q.geom_type == 'Polygon' and lt(list(q.exterior.coords)[:-1], z + .004, z + .02, 'san_go' if t % 2 else 'san')
            tr = g.buffer(-.7); x0, y0, x1, y1 = g.bounds
            for x in np.arange(x0 + 1, x1, 2.4):
                for y in np.arange(y0 + 1, y1, 2.0):
                    o = Point(x, y)
                    if not tr.contains(o) or any(a - .3 < x < b + .3 and c - .3 < y < e + .3 for _, a, b, c, e in RB.LOI_CT): continue
                    RB.f(np.array([x, y, h - .5])) < -.5 and R.random() < .9 and hop(x - .55, x + .55, y - .05, y + .05, h - .46, h - .42, 'den_vp')
                    g.exterior.distance(o) < 2.4 and R.random() < (.22 if t else .10) and all(math.dist((x, y), b[:2]) > 1.1 for b in BTR[t]['ban']) and not any(Polygon(p_['dg']).buffer(.3).contains(o) for p_ in BTR[t]['phong']) and DU.append((x, y, R.random() * 360, z + .02))
        for x, y, k in BTR[t]['ban']:
            do('ban_lam_viec', x, y, k, z + .02); a = math.radians(k); gx, gy = x + .75 * math.sin(a), y - .75 * math.cos(a); do('ghe_xoay', gx, gy, k, z + .02); R.random() < .42 and NG.append((gx, gy, k, z + .02))
        for p in BTR[t]['phong']:
            if p['kieu'] == 'hoi': hoi_truong(z)
            q = p['dg']
            for a, b in zip(q, q[1:]):
                if math.dist(a, b) < .5: continue
                n = np.array([b[1] - a[1], a[0] - b[0]]) / math.dist(a, b) * .03; a, b = np.array(a), np.array(b); lt([tuple(a + n), tuple(b + n), tuple(b - n), tuple(a - n)], z + .02, z + 2.7, 'kinh_trong' if p['kieu'] == 'hop' else 'go_sang')
        for k, x, y in BTR[t]['khu']:
            do_khu(k, x, y, z + .02)
            if k == 'sofa': do('sofa', x, y + .7, 180, z + .02); do('ban_tra', x, y - .1, 0, z + .02); [do('ghe_thu_gian', x + s * .8, y - .8, -s * 22, z + .02) for s in (-1, 1)]; cay_chau(x + 1.2, y + .4, 1.6, z + .02)
            if k == 'an': do('ban_tron', x, y, 0, z + .02, (1.7, 1.7, 1)); [do('ghe_nem', x + .98 * math.cos(q), y + .98 * math.sin(q), math.degrees(q) + 90, z + .02) for q in np.arange(8) * math.pi / 4]
            if k in ('le_tan', 'cafe'): hop(x - 1.4, x + 1.4, y - .5, y + .1, z + .02, z + 1.05, 'go_dung'); nguoi('r', x, y + .6, 0, z + .02)
    for k, a, b, c, e in RB.LOI_CT:
        for t in range(8):
            h = Z[t + 1] - .3 if t < 7 else Z[7] + 2.75; hop(a, b, c, e, Z[t] + .02, h, 'go_dung' if k in ('tm', 'dem', 'kt') else 'san_t')
def trong_hoi_truong():
    """Vỏ trong của hội trường: vách nan gỗ hút âm, phần trên theo lớp gương xoay 24 độ, trần gỗ có dải đèn."""
    a, b, c, e = RB.HOI; z = Z[2]; B_ = box(a + .04, c + .04, b - .04, e - .04); tr = B_.intersection(RB.cat1(2, 13.).buffer(-.4)); mo = [(12.3, .65), (21.3, .65)]
    def nan(P, z0, z1, ho=()):
        for p, q in zip(P, P[1:]):
            p, q = np.array(p), np.array(q); L = np.linalg.norm(q - p); u = (q - p) / L; n_ = np.array([-u[1], u[0]]); n_ = n_ if n_ @ (np.array([(a + b) / 2, (c + e) / 2]) - (p + q) / 2) > 0 else -n_; lt([tuple(p), tuple(q), tuple(q - n_ * .05), tuple(p - n_ * .05)][::1], z0, z1, 'nen_ht')
            for k in range(int(L / .16)):
                o = p + u * (k + .5) * .16; h = .05 + .05 * (.5 + .5 * math.sin(k * .22)); cua = abs(u[0]) > .9 and p[1] > 17 and any(abs(o[0] - x) < w for x, w in ho); lt([tuple(o - u * .035), tuple(o + u * .035), tuple(o + u * .035 + n_ * h), tuple(o - u * .035 + n_ * h)], z0 + (2.35 if cua else .05), z1, 'go_dung')
    nan(list(B_.exterior.coords), z + .03, z + 3.55, mo); nan(list(tr.exterior.coords), z + 3.55, z + 6.95); V = B_.difference(tr)
    for g in da(V): g.area > .05 and lt(list(g.exterior.coords)[:-1], z + 3.5, z + 3.58, 'nen_ht')
    lt(list(tr.exterior.coords)[:-1], z + 6.95, z + 7.05, 'nen_ht')
    for x, w in mo: hop(x - w + .08, x + w - .08, e - .07, e - .03, z + .03, z + 2.3, 'go'); hop(x - .3, x + .3, e - .12, e - .08, z + 2.5, z + 2.68, 'thoat_ht')
    for k, x in enumerate(np.arange(a + 1, b - .4, .9)):      # cánh trần uốn nhẹ, xen dải đèn
        for y in np.arange(c + .5, e - .4, .6):
            if tr.buffer(-.1).contains(box(x - .3, y - .3, x + .3, y + .3)): h = z + 6.2 + .35 * math.sin(x * .7 + y * .35); hop(x - .38, x + .38, y - .29, y + .29, h, h + .05, 'go_sang'); k % 2 == 0 and hop(x + .42, x + .46, y - .3, y + .3, h + .02, h + .05, 'den_ht')
    for y in np.arange(c + 1.6, e - 1.2, 1.2): hop(a + 2.5, a + 2.7, y - .1, y + .1, z + 5.3, z + 5.5, 'den_nhua'); hop(a + 2.52, a + 2.68, y - .08, y + .08, z + 5.29, z + 5.3, 'den_sk')
    for i in range(11): X_ = a + 3.65 + i * .88; [hop(X_ - .2, X_ + .2, y_, y_ + .02, z + .035, z + .05, 'led') for y_ in (c + 1.03, e - 1.05)]
    hop(a + .2, a + .21, (c + e) / 2 - 1.5, (c + e) / 2 + 1.5, z + 1.5, z + 3.3, 'hinh_ht')
M['nen_ht'] = vl('nen_ht', (.05, .035, .028), .9); M['den_ht'] = phat('den_ht', (1, .80, .56), 60); M['den_sk'] = phat('den_sk', (1, .88, .70), 260); M['thoat_ht'] = phat('thoat_ht', (.05, .9, .35), 2.5); M['hinh_ht'] = phat('hinh_ht', (.9, .95, 1), 1.0)
def cot_guong():
    """Bốn cột xiên ốp thép gương đỡ khối lập phương: soi cây và trời nên gần như biến mất."""
    for x in (11.2, 20.0):
        for s in (-1, 1): ong(f'cot{x}{s}', [((x, 11.6, 0), (x + s * 2.4, 9.3, 8.15))], [.21], 'guong_ro', 32)
        tru(x, 11.6, .42, .0, .05, 'nep')
def san_vuon():
    V_ = 4; lt([(V_, 0), (30, 0), (30, 40), (0, 40), (0, V_)], -.10, .0, 'da_sang2'); hop(26.6, 30, 0, 40, -.05, .014, 'be_tong')
    for a, b, c, e in ((21.6, 26.2, .6, 7.0), (.6, 4.6, 12.5, 33.0), (.6, 25.5, 37.2, 39.7)):
        hop(a, b, c, e, -.05, .12, 'da_sang'); hop(a + .1, b - .1, c + .1, e - .1, .08, .15, 'co')
        for _ in range(int((b - a) * (e - c) * .6)): x, y = R.uniform(a + .4, b - .4), R.uniform(c + .4, e - .4); cay(R.choice(('chuoi_ngoc', 'trang', 'lan_y', 'luoi_ho')), x, y, R.uniform(.5, .85), .14)
    for y in (16.5, 23.0, 29.5): cay('bang_lang', 2.6, y, .62, .13, lon=True)
    cay('bang_lang', 24.2, 3.2, .62, .13, lon=True)
    # mặt nước mỏng dưới khối lơ lửng: soi lại bụng gương nên mép khối không còn đáy
    guong_nuoc_rb([(6.6, 2.0), (19.6, 2.0), (19.6, 8.6), (6.6, 8.6)])
    hop(6.5, 19.7, 1.9, 2.0, -.02, .05, 'nep'); hop(6.5, 19.7, 8.6, 8.7, -.02, .05, 'nep'); hop(6.5, 6.6, 1.9, 8.7, -.02, .05, 'nep'); hop(19.6, 19.7, 1.9, 8.7, -.02, .05, 'nep')
    # khối hộp chữ tên nhà
    hop(1.6, 5.4, 6.0, 6.35, 0, .75, 'm7'); chu('UNIVERSE HOUSE', 3.5, 5.99, .30, .46, 'chu_sang', .025)
def guong_nuoc_rb(P):
    m = vl('nuoc_rb', (.012, .020, .024), .035); m['be_mat'] = 'khong'; N, J = m.node_tree.nodes, m.node_tree.links.new; q = N.new('ShaderNodeNewGeometry'); t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 1.4; u = N.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .012; J(q.outputs['Position'], t.inputs[0]); J(t.outputs[0], u.inputs['Height']); J(u.outputs[0], N['Principled BSDF'].inputs['Normal']); M['nuoc_rb'] = m; me = bpy.data.meshes.new('nuoc'); me.from_pydata([(x, y, .03) for x, y in P], [], [tuple(range(len(P)))]); me.materials.append(m); dat(me)
def cua_():
    for (x, y), h, w in (((8.0, 23.3), 198, 1.9), ((20.2, 17.25), 270, 1.9), ((15.5, 17.25), 270, 1.3), ((13.1, 33.9), 126, 1.3)):
        with khung(x, y, h + 90, 0): [hop(s * w / 2 - .06, s * w / 2 + .06, -.2, .15, 0, 2.6, 'nep') for s in (-1, 1)]; hop(-w / 2, w / 2, -.2, .15, 2.48, 2.6, 'nep'); hop(-w / 2, w / 2, -.9 if w > 1.5 else -.3, .0, 2.62, 2.70, 'm5'); hop(-w / 2, w / 2, .0, .02, .02, 2.48, 'kinh_trong'); hop(-.03, .03, -.02, .04, 0, 2.5, 'nep'); hop(-w / 2, w / 2, -.16, -.12, 2.45, 2.48, 'led')
def nguoi_rb():
    for m, x, y, g, c_ in (('gam_cao', 26, -10.4, 180, 'trang'), ('con', 45, -5.5, 0, 'xanh')): (goc == 'dong' and x == 26) or xe(m, x, y, g, -.15, c_)
    xe('gam_cao', -5.7, 33, 90, -.15, 'den' if 'xe_den' in M else 'xanh'); XB.xe_ga(-5.2, 15, 92, 'do', -.15); XB.xe_so(18, -6.6, 2, 'xanh', -.15)
    nhom(['e', 'f'], 9.6, 12.6); nguoi('k', 14.0, 11.0, 120); nguoi('p', 14.7, 11.5, 300); nguoi('u', 5.2, 9.6, 40); nguoi('hk03', 8.4, -2.2, 90); nguoi('hk06', 13.6, -2.0, 270); nguoi('hk01', -1.5, 17.5, 0); nguoi('hk10', 21.4, -1.8, 90); nguoi('hk11', 10.0, -2.4, 90); nguoi('hk12', 10.7, -2.5, 90); nguoi('hk02', 5.6, 20.4, 200)
    for x, y, k, z in NG: ngoi('r', x, y, k, z)
    for x, y, k, z in DU[:46]: nguoi(R.choice('ktpjuef'), x, y, k, z)
def nha_xa():
    """Nhà nền có cửa sổ: lưới ô theo toạ độ, không cần thêm hình. Ban đêm một phần ô sáng đèn."""
    for i, a in enumerate(((.34, .25, .17), (.30, .29, .26), (.22, .115, .075)) if goc in ('sau', 'cao', 'cao2') else ((.52, .49, .44), (.58, .56, .52), (.44, .41, .37))):
        m = vl(f'sb_nha{i}', a, .85); m['be_mat'] = 'khong'; N, J = m.node_tree.nodes, m.node_tree.links.new; n = lambda t, **q: (lambda r: ([setattr(r, a_, b_) for a_, b_ in q.items()], r)[1])(N.new('ShaderNode' + t)); g = n('NewGeometry'); s_ = n('SeparateXYZ'); J(g.outputs['Position'], s_.inputs[0]); sn = n('SeparateXYZ'); J(g.outputs['Normal'], sn.inputs[0])
        def t(op, a_, b_=0., c_=0.):
            r = n('Math', operation=op)
            for k, v in enumerate((a_, b_, c_)): J(v, r.inputs[k]) if isinstance(v, bpy.types.NodeSocket) else setattr(r.inputs[k], 'default_value', v)
            return r.outputs[0]
        x = t('ADD', s_.outputs[0], s_.outputs[1]); u = t('DIVIDE', x, 2.6); v = t('DIVIDE', t('ADD', s_.outputs[2], .3), 3.3); fu, fv = t('FRACT', t('ADD', u, 100.)), t('FRACT', v); o = t('MULTIPLY', t('MULTIPLY', t('COMPARE', fu, .5, .30), t('COMPARE', fv, .55, .27)), t('LESS_THAN', t('ABSOLUTE', sn.outputs[2]), .5)); cb = n('CombineXYZ'); J(t('FLOOR', t('ADD', u, 100.)), cb.inputs[0]); J(t('FLOOR', v), cb.inputs[1]); wn = n('TexWhiteNoise'); J(cb.outputs[0], wn.inputs[0]); P = N['Principled BSDF']; mx = n('Mix', data_type='RGBA'); J(o, mx.inputs[0]); mx.inputs[6].default_value = (*a, 1); mx.inputs[7].default_value = (.05, .07, .09, 1); J(mx.outputs[2], P.inputs['Base Color']); ro = n('MapRange'); ro.inputs[3].default_value, ro.inputs[4].default_value = .85, .12; J(o, ro.inputs[0]); J(ro.outputs[0], P.inputs['Roughness']); P.inputs['Emission Color'].default_value = (1, .74, .42, 1); J(t('MULTIPLY', t('MULTIPLY', o, t('GREATER_THAN', wn.outputs[0], .58)), 1.6 if TOI else 0.), P.inputs['Emission Strength']); M[f'sb_nha{i}'] = m
    M['sb_nha'] = vl('sb_nha', (.20, .17, .145) if goc in ('sau', 'cao', 'cao2') else (.42, .40, .37), .85)
nha_xa()
def pho_them():
    """Lấp phần đất trống sau lưng lô, cây vỉa hè nằm trong bồn, không chạm lòng đường."""
    q = random.Random(5)
    for x in range(3):
        for y in range(4):
            X_, Y_ = 42 + x * 15, 27 + y * 15
            if q.random() < .2: [cay('xanh' if False else 'sao_den', X_ + q.uniform(-4, 4), Y_ + q.uniform(-4, 4), .5, -.02, lon=True) for _ in range(2)]; continue
            w, d, h = q.uniform(10, 12.5), q.uniform(10, 12.5), q.choice((7, 10.2, 13.5, 16.8)); hop(X_ - w / 2, X_ + w / 2, Y_ - d / 2, Y_ + d / 2, -.3, h, f'sb_nha{q.randrange(3)}'); hop(X_ - w / 2, X_ + w / 2, Y_ - d / 2, Y_ + d / 2, h, h + .9, 'sb_nha'); hop(X_ - 1.8, X_ + 1.8, Y_ - 2, Y_ + 2, h, h + 2.6, 'sb_nha'); goc in ('sau', 'cao', 'cao2') and (hop(X_ - w / 2 + .5, X_ + w / 2 - .5, Y_ - d / 2 + .5, Y_ + d / 2 - .5, h, h + .93, 'co'), [cay(q.choice(('chuoi_ngoc', 'trang', 'dam_but')), X_ + sx * w * .36 + q.uniform(-.5, .5), Y_ + q.uniform(-.38, .38) * d, 1.3, h + .93) for sx in (-1, 1) for _ in range(5)])
    hop(31, 88, 16.5, 84, -.3, -.012, 'san_sau')
    hop(.75, 15.25, 40.16, 40.22, .05, 10.9, 'kem'); hop(30.11, 30.17, .75, 15.15, .05, 10.9, 'kem')      # kín mạch tường đầu hồi hai nhà bên
M['san_sau'] = vl('san_sau', (.20, .19, .175), .9)
if __name__ == '__main__':
    os.makedirs(ra, exist_ok=True)
    if goc in ('sau', 'cao', 'cao2'): M['trang'] = K.nhieu('trang_v', (.50, .44, .35), (.57, .50, .40), 1.5, .6); M['kem'] = K.nhieu('kem_v', (.46, .36, .25), (.52, .41, .29), 1.2, .7)
    vo(); khe_sang(); trong_nha(); cot_guong(); san_vuon(); cua_(); pho(); pho_them(); goc == 'hoi' and trong_hoi_truong(); K.GOC_CAY.clear(); chot(); nguoi_rb()
    TROI = dict(khop=('chang_vang', -128), toi=('chang_vang', -128), lech=('chang_vang', -100), ngay=('trua', -135), cao=('trua', -140), san=('chang_vang', -128), bac=('chang_vang', -150), dong=('chang_vang', -128), sau=('trua', 60), cao2=('trua', -60), gan=('trua', -150), hoi=('chang_vang', -128)); CAM = dict(hoi=((21.9, 16.6, 11.75), (9.5, 12.6, 10.6), 17, (16, 10)), khop=(tuple(P0), (14.0, 18.5, 16.6), 32, (4, 5)), toi=((-7.5, -23.0, 1.6), (14.8, 18, 15.5), 24, (4, 5)), lech=((-17.5, 9.0, 1.65), (13.0, 19.5, 15.5), 22, (4, 5)), ngay=((-15.0, -16.5, 1.65), (14.2, 18.5, 17.2), 29, (4, 5)), cao=((-38, -40, 48), (15, 19, 15.5), 42, (4, 5)), bac=((-17.5, 43.5, 1.7), (12.5, 24.5, 18.6), 18.5, (4, 5)), dong=((28.5, -16.2, 1.65), (15.8, 16.5, 15.6), 25, (4, 5)), sau=((66, 78, 50), (16, 21, 16), 42, (4, 5)), cao2=((68, -40, 42), (15.5, 19, 16), 42, (4, 5)), gan=((-9.5, 3.5, 1.65), (11.5, 19, 15.5), 26, (4, 5)), san=((3.4, -6.2, 1.6), (13.6, 14, 7.2), 19, (16, 10)))
    if TOI: K.sc['uot'] = .7
    if os.environ.get('TROI'): q_ = os.environ['TROI'].split(','); TROI[goc] = (q_[0], float(q_[1]))
    BT.troi(*TROI[goc]); v, n, f, tl = CAM[goc]; qua_gan(v, f); o = may(v, n, f); K.sc.view_settings.exposure += (.55 if goc == 'hoi' else -.45 if TOI else -.70 if goc in ('sau', 'cao', 'cao2') else -.15) + float(os.environ.get('EV', 0)); print('vật', len(K.sc.objects), flush=True); chup(f'{ra}/{goc}.png', spp, rong, tl); os._exit(0)
