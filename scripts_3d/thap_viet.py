# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Năm tòa tháp tiêu biểu của Việt Nam, dựng tham số từ số liệu công khai: Bitexco, Landmark 81, Landmark 72 (Keangnam), Lotte Center Hà Nội, Vietcombank Tower.
Đường bao mặt bằng và khối nhà xung quanh: © OpenStreetMap contributors, ODbL 1.0 (du_lieu/thap_viet_osm.json).
Chiều cao, số tầng: CTBUH, Wikipedia. Độ thon, bậc từng ống, khe chữ V đo tỷ lệ trên ảnh chụp công khai (sai số vài mét), không phải bản vẽ của chủ đầu tư. Không gắn thương hiệu, logo."""
import json
from nen3d import *
from canh_quan import *
import nen3d as K_
SL = dict(bitexco=('Bitexco', 'TP. Hồ Chí Minh', 262.5, 68, 2010), landmark81=('Landmark 81', 'TP. Hồ Chí Minh', 461.2, 81, 2018), landmark72=('Landmark 72', 'Hà Nội', 350, 72, 2012), lotte=('Lotte Center', 'Hà Nội', 272, 65, 2014), vietcombank=('Vietcombank Tower', 'TP. Hồ Chí Minh', 206, 40, 2015))
D = json.load(open(os.path.join(K_.GOC, '..', 'du_lieu', 'thap_viet_osm.json'), encoding='utf-8'))
def bao(k, i): return [tuple(p) for p in next(q['bao'] for q in D['thap'][k] if q['id'] == i)]
def vat_lieu_thap():
    def k_(ten, mau, anh, them, nham): m = kinh(ten, mau, them); g = next(n for n in m.node_tree.nodes if n.type == 'BSDF_GLOSSY'); g.inputs['Roughness'].default_value = nham; g.inputs['Color'].default_value = (*anh, 1); return m
    M.update(kt_xanh=k_('kt_xanh', (.06, .13, .17), (.42, .66, .78), .34, .09), kt_lam=k_('kt_lam', (.05, .10, .16), (.42, .60, .82), .34, .09), kt_dam=k_('kt_dam', (.03, .07, .11), (.28, .46, .62), .30, .10), kt_sang=k_('kt_sang', (.20, .28, .32), (.62, .78, .86), .30, .07), bac=vl('bac', (.30, .34, .38), .30, 1), bac_dam=vl('bac_dam', (.10, .14, .18), .35, .8), bac_sang=vl('bac_sang', (.52, .54, .56), .35, .7), da_be=nhieu('da_be', (.25, .24, .22), (.30, .285, .265), .5, .6), san_t=vl('san_t', (.36, .35, .34), .7), loi_t=vl('loi_t', (.16, .16, .16), .8))
    for i, (a, w, h, rw, rh) in enumerate((((.30, .295, .28), 3.2, 3.3, .55, .52), ((.35, .31, .25), 2.8, 3.3, .50, .55), ((.23, .25, .27), 3.6, 3.4, .72, .50))): M['sb_nha%d' % i] = tuong_cua('sb_nha%d' % i, a, (.04, .06, .08), (.10, .13, .15), w, h, rw, rh)
    M['sb_cao'] = tuong_cua('sb_cao', (.36, .36, .35), (.05, .09, .12), (.11, .16, .19), 3.2, 3.4, .74, .62); M['sb_nha'] = M['sb_nha0']
    for q in ('kt_xanh', 'kt_lam', 'kt_dam', 'kt_sang'): M[q]['len_kinh'] = 1; M[q]['he_so'] = .22; M[q]['ty_le'] = .30
def loi(P):
    """Bao lồi của tập điểm."""
    P = sorted(set(P)); H = []
    for Q in (P, P[::-1]):
        k = []
        for p in Q:
            while len(k) > 1 and (k[-1][0] - k[-2][0]) * (p[1] - k[-2][1]) - (k[-1][1] - k[-2][1]) * (p[0] - k[-2][0]) <= 0: k.pop()
            k.append(p)
        H += k[:-1]
    return H
def tam(P): S = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])) / 2; return tuple(sum((a[i] + b[i]) * (a[0] * b[1] - b[0] * a[1]) for a, b in zip(P, P[1:] + P[:1])) / 6 / S for i in (0, 1))
def nghich(P): return P if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])) > 0 else P[::-1]
def chia(P, b):
    """Chia chu vi thành các ô rộng khoảng b mét, giữ nguyên góc."""
    r = []
    for a, c in zip(P, P[1:] + P[:1]): n = max(1, round(math.hypot(c[0] - a[0], c[1] - a[1]) / b)); r += [(a[0] + (c[0] - a[0]) * i / n, a[1] + (c[1] - a[1]) * i / n) for i in range(n)]
    return r
def hop_xoay(p, e, w, l, z0, z1, m): e = Vector(e).normalized(); u = Vector((-e.y, e.x)); lt([tuple(p + e * a * l / 2 * 1.0 + u * b * w / 2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], z0, z1, m)
# ---------------- nhà xung quanh
def nha(P, z0, z1, i):
    """Khối nhà theo đường bao thật: tường có ô cửa, mái riêng màu tôn, ngói hoặc bê tông."""
    P = nghich(P); n = len(P); khoi([(x, y, z) for z in (z0, z1) for x, y in P], [(i_, (i_ + 1) % n, n + (i_ + 1) % n, n + i_) for i_ in range(n)], 'sb_cao' if z1 > 60 else f'sb_nha{i % 3}'); khoi([(x, y, z1) for x, y in P], [tuple(range(n))], 'mai_bt' if z1 > 32 else ('mai_ton', 'mai_ngoi', 'mai_bt', 'mai_ton', 'mai_xam')[i % 5])
    if n == 4 and z1 < 17 and i % 9 < 5:      # mái dốc bốn phía
        A = [Vector(p) for p in P]; A = A if (A[1] - A[0]).length >= (A[2] - A[1]).length else A[1:] + A[:1]; r1, r2 = (A[0] + A[3]) / 2, (A[1] + A[2]) / 2; t = min(.45, (A[2] - A[1]).length / 2 / max((r2 - r1).length, .1)); h = z1 + min(3.2, (A[2] - A[1]).length * .32); r1, r2 = r1.lerp(r2, t), r2.lerp(r1, t); g = sum(A, Vector((0, 0))) / 4; A = [g + (q - g) * 1.06 for q in A]; khoi([(q.x, q.y, z1 - .1) for q in A] + [(r1.x, r1.y, h), (r2.x, r2.y, h)], [(0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4)], ('mai_ngoi', 'mai_ngoi', 'mai_xam', 'mai_ton')[i % 4])
    if z1 > 32: c = tam(P); lt([(c[0] + (x - c[0]) * .45, c[1] + (y - c[1]) * .45) for x, y in P], z1, z1 + 4, 'mai_bt')
def chung_cu_cao(P, z0, z1):
    """Tháp căn hộ theo đường bao thật: thân xám sậm, gờ đứng sáng, khe lõm giữa mặt dài, đỉnh giật hai cấp."""
    P = nghich(P); c = tam(P); n = len(P); khoi([(x, y, z) for z in (z0, z1) for x, y in P], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 'sb_ch'); co = lambda k_: [(c[0] + (x - c[0]) * k_, c[1] + (y - c[1]) * k_) for x, y in P]; lt(P, z1 - .2, z1 + .1, 'mai_bt'); lt(co(.80), z1, z1 + 7, 'sb_ch'); lt(co(.52), z1 + 7, z1 + 11, 'ch_go'); lt(co(1.10), z0, z0 + 9, 'mai_bt')
    for a, b in zip(P, P[1:] + P[:1]):
        a, b = Vector(a), Vector(b); L = (b - a).length; e = (b - a) / max(L, .1); w = Vector((e.y, -e.x)); m = max(1, round(L / 7.5))
        if L < 9: continue
        for i in range(m + 1): p = a + e * min(L - .5, max(.5, L * i / m)) + w * .35; hop_xoay(p, e, 1.0, 1.0, z0 + 9, z1 + (4 if i % 2 else 1.5), 'ch_go')
        if L > 28: p = a + e * L / 2 + w * .12; hop_xoay(p, e, .3, 3.6, z0 + 9, z1 - 2, 'ch_khe'); [hop_xoay(a + e * L * t + w * .12, e, .3, 2.4, z0 + 9, z1 - 2, 'ch_khe') for t in (.25, .75)]
def boi_canh(k):
    """Bối cảnh thật trong bán kính 1,1 km: nhà, đường, cầu, sông hồ, công viên theo OpenStreetMap.
    Chiều cao nhà: số liệu ghi sẵn; nhà ghi số tầng thì nhân 3,4 m; nhà chưa ghi gì thì ước lượng 9-18 m (cờ uoc trong tệp dữ liệu). Cây và khối nhà xa hơn 1,1 km chỉ là minh họa."""
    M.update(song=nhieu('song', (.075, .066, .040), (.105, .090, .055), .15, .10), mai_ton=vl('mai_ton', (.33, .35, .37), .5, .3), mai_ngoi=vl('mai_ngoi', (.24, .095, .055), .8), mai_bt=vl('mai_bt', (.27, .265, .25), .9), mai_xam=vl('mai_xam', (.16, .20, .24), .6), nen_tp=nhieu('nen_tp', (.17, .165, .155), (.22, .21, .195), .12, .95), nhua_tp=vl('nhua_tp', (.060, .062, .066), .9), ch_go=vl('ch_go', (.40, .41, .42), .7), ch_khe=vl('ch_khe', (.045, .055, .07), .3), sb_ch=tuong_cua('sb_ch', (.19, .205, .22), (.03, .05, .07), (.09, .12, .15), 2.5, 3.4, .72, .56)); lt(tron((0, 0), 2700, 96), -2.0, -1.2, 'nen_tp')
    for P in D['nuoc'][k]: lt([tuple(p) for p in P], -1.4, -.95, 'song')
    for P in D['cong_vien'][k]: lt([tuple(p) for p in P], -1.4, -.80, 'co')
    for i, q in enumerate(D['duong'][k]):
        z = -.55 + (6.5 * q['cau'] if q['cau'] else 0) + (i % 7) * .004; dai([tuple(p) for p in q['p']], q['w'], z - (.9 if q['cau'] else .3), z, 'nhua_tp')
        if q['w'] >= 12: dai([tuple(p) for p in q['p']], .35, z, z + .02, 'trang')
    lt([tuple(p) for p in loi([tuple(p) for p in D['thap'][k][0]['bao']])], -1.0, .02, 'da')
    for i, q in enumerate(D['quanh'][k]):
        if q.get('ch') and len(q['bao']) < 14: chung_cu_cao([tuple(p) for p in q['bao']], -.9, q['cao']); continue
        nha([tuple(p) for p in q['bao']], q['day'] - (.9 if not q['day'] else 0), max(q['cao'], q['day'] + 2), q.get('ma', i * 7 + int(abs(q['bao'][0][0]))))
    for i, (x, y, w, d, h) in enumerate(D['xa'][k]): nha([(x - w / 2, y - d / 2), (x + w / 2, y - d / 2), (x + w / 2, y + d / 2), (x - w / 2, y + d / 2)], -1.2, h, i)
    for x, y, s in D['cay'][k]: cay_bong_mat(x, y, 'xanh', s)
# ---------------- cảnh: thân tháp ở thap_than.py, vật liệu ở thap_vat_lieu.py, năm câu chuyện dưới chân tháp ở thap_canh.py
CO = dict(bitexco=.35, landmark81=.20, landmark72=1.05, lotte=.35, vietcombank=.50)      # bù sáng khi chụp
DEN = dict(landmark72=1., landmark81=.95)
HDR = dict(bitexco=(.16, .86), landmark81=(.40, .84), landmark72=(.40, .84), lotte=(.10, .92), vietcombank=(.12, .92))      # nâng vùng tối, nâng chung
def canh_(k, can=None):
    """can: (máy, điểm nhìn, tiêu cự) để chụp cận mặt kính lúc lên đèn, thấy người làm việc bên trong."""
    def f():
        import thap_canh as C, thap_than as T, thap_vat_lieu as VL, xe_may
        C.DS_XE = list(xe_may.KIEU); C.MAU_XE = ['trang', 'den', 'bac', 'do', 'xanh', 'trang', 'bac']; goc = T.vat_lieu
        T.vat_lieu = lambda: (goc(), T.den_led(DEN.get(k, 0)))
        cu = nha, chung_cu_cao; r = getattr(C, k)()
        if hasattr(C, k + '_2'): r = getattr(C, k + '_2')(r)
        T.vat_lieu = goc; globals().update(nha=cu[0], chung_cu_cao=cu[1]); K_.sc['khi_he_so'] = 2.6
        dat = (lambda: may(*can)) if can else (lambda: C.may2(*r['may']))
        def troi():
            dat(); VL.gio('len_den' if can else r['gio'], r['az'] if can else r.get('troi', r['az']), 1.05 if can else CO[k])
            if 'troi' in r and not can: q = VL.GIO[r['gio']][6]; K_._nang(r['az'], q[0], q[1], q[2], .012); VL.dat_nang()
            if r.get('den') or can:
                for t, s in (('den_pha', 40.), ('den_hau', 22.), ('chu_sang', 4.)):
                    for n in (M[t].node_tree.nodes if M.get(t) else ()):
                        q = {'Principled BSDF': ('Emission Color', 'Emission Strength'), 'Emission': ('Color', 'Strength')}.get(n.name)
                        if q: n.inputs[q[1]].default_value = s; n.inputs[q[0]].default_value = (1, .025, .012, 1) if t == 'den_hau' else (1, .86, .66, 1)
            if r.get('co') and not can: import bau_troi; bau_troi.co_gan()
        return dict(may=can or r['may'][:3], dat_may=dat, ty_le=(3, 4), troi=troi, hdr=(.18, .90) if can else HDR[k])
    f.__doc__ = 'Cận mặt kính buổi tối, thấy người làm việc bên trong.' if can else TRUYEN[k]; return f
TRUYEN = dict(lotte='Lotte Center Hà Nội, bình minh: ông bà đi dạo bên hồ Ngọc Khánh.', vietcombank='Vietcombank Tower, 9 giờ sáng: ghe xuôi trên sông Sài Gòn.', bitexco='Bitexco, chiều nắng: người thợ và đứa nhỏ trên sân thượng.', landmark81='Landmark 81, hoàng hôn: gia đình thả diều bên sông.', landmark72='Keangnam Landmark 72, giờ tan tầm: mẹ con chờ xe buýt.')
def nam_thap():
    """Năm tháp đứng cạnh nhau cùng một tỷ lệ, có tên và chiều cao."""
    import thap_than as T
    vat_lieu_thap(); T.vat_lieu(); T.den_led(0); hop(-1200, 1200, -900, 1500, -.9, -.3, 'co'); hop(-700, 700, -345, 190, -.3, 0, 'lat')
    for i, k in enumerate(('vietcombank', 'bitexco', 'lotte', 'landmark72', 'landmark81')):
        x = (-400, -240, -85, 125, 370)[i]
        with khung(x, 0): T.THAP[k]()
        t, tp, h, n, nam = SL[k]; chu(t, x * .76, -330, 21, 13, 'kt_dam'); chu(f'{h:g} m, {n} tầng'.replace('.', ','), x * .76, -330, 5, 10, 'kt_dam')
    chot(); K_.sc['khi_he_so'] = 12; return dict(may=((-20, -1150, 150), (-10, 0, 200), 36), troi=lambda: troi_ngay(-150, 38, .35))
CANH = dict(bitexco=canh_('bitexco'), landmark81=canh_('landmark81'), landmark72=canh_('landmark72'), lotte=canh_('lotte'), vietcombank=canh_('vietcombank'), nam_thap=nam_thap,
    kinh_bitexco=canh_('bitexco', ((45, -90, 62), (0, -10, 66), 50)), kinh_landmark72=canh_('landmark72', ((45, -150, 70), (3, -20, 79), 72)))
