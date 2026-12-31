# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Ngoại thất: cổng gỗ kiểu "trường trong rừng", chốt bảo vệ, tường đá ong mang tên, bảng LED, bảng tên, nhà mẫu nhiều tầng."""
from nen3d import *
import nen3d as K_
from canh_quan import bui_thap, khom_hoa, duong_xi

def lam_go(x0, x1, y, z0, z1, truc='x', buoc=.085, w=.045, d=.05, m='go_dung'):
    """Lam gỗ đứng bám trên mặt tường. truc='x': mặt chạy theo x, nhô ra d về phía -y (d âm: +y). truc='y': mặt chạy theo y tại x = y."""
    n = max(1, int((x1 - x0) / buoc))
    for i in range(n + 1): a = x0 + i * (x1 - x0 - w) / n; lo, hi = min(y - d, y), max(y - d, y); hop(a, a + w, lo, hi, z0, z1, m) if truc == 'x' else hop(lo, hi, a, a + w, z0, z1, m)
def hop_go(x0, x1, y0, y1, z0, z1):
    """Khối ốp lam gỗ bốn mặt trên nền gỗ tối."""
    hop(x0, x1, y0, y1, z0, z1, 'go_toi'); lam_go(x0, x1, y0, z0, z1); lam_go(x0, x1, y1, z0, z1, d=-.05); lam_go(y0, y1, x0, z0, z1, 'y'); lam_go(y0, y1, x1, z0, z1, 'y', d=-.05)
def day_leo(hat, dai_=.85, hoa=None, ty=0):
    """Dây leo rủ từ gốc xuống -z."""
    ten = f'dl{hat}{dai_}{bool(hoa)}'
    if ten in K_._MAU: return K_._MAU[ten]
    r = random.Random(hat); v, f, mi = [], [], []
    for q in range(9):
        x, y = r.uniform(-.28, .28), r.uniform(-.05, .08); l = dai_ * r.uniform(.45, 1)
        for i in range(int(l * 62)):
            t = i / 62; p = Vector((x + .05 * math.sin(t * 5 + q) + r.gauss(0, .028), y - .05 * math.sin(min(t * 4, 1.57)) + r.gauss(0, .028), .10 - t)); s = r.uniform(.026, .050); a = Vector((r.gauss(0, 1), r.gauss(0, .5), r.gauss(0, .6))).normalized(); e = Vector((r.gauss(0, .4), -.5, -1)).normalized(); o = len(v); v += [tuple(p - a * s * .62), tuple(p + e * s * 1.25), tuple(p + a * s * .62), tuple(p - e * s * .5)]; f.append((o, o + 1, o + 2, o + 3)); mi.append(1 if hoa and r.random() < ty else 0)
    me = bpy.data.meshes.new(ten); me.from_pydata(v, [], f); me.materials.append(LA['xanh' if hat % 2 else 'sang']); hoa and me.materials.append(hoa); me.polygons.foreach_set('material_index', mi); me.update(); K_._MAU[ten] = me; return me
def _vien_mai(x0, x1, y0, y1, z, rui=.7):
    """Cây thấp trên mái và dây rủ quanh mép."""
    for i in range(int((x1 - x0) / .42) + 1):
        x = x0 + .1 + i * .42; k = (i // 5) % 3 == 1
        for y, g in ((y0 - .06, 0), (y1 + .06, 180)): dat(day_leo(10 + i % 4, .62, HOA['hong'], .62) if k else day_leo(i % 5), x, y, z + .10, g, (1, 1, rui * K_.rn.uniform(.8, 1.2)))
        [bui_thap(x, y, K_.rn.uniform(.5, .75), z - .05) if not (k and y < y0 + .6) else khom_hoa(x, y, 'hong', 1.0, z) for y in (y0 + .3, (y0 + y1) / 2, y1 - .3)]
    [dat(day_leo(i % 5), x, y0 + .3 + i * .6, z + .1, g, (1, 1, rui)) for i in range(int((y1 - y0) / .6)) for x, g in ((x0 - .06, -90), (x1 + .06, 90))]
def cong_go(ten='TRƯỜNG MẪU', ten_phu='', rong=10.0, mo=.5, m_tru='xanh', chot=True, tuong=8.0):
    """Cổng: gốc ở giữa lòng cổng, mặt tiền nhìn về -y. rong: lòng thông thủy; mo: 0 đóng, 1 mở hết (hai cánh lùa về hai bên);
    chot: chốt bảo vệ bên trái; tuong: chiều dài tường đá ong mang ten_phu, 0 là bỏ. Trước khi dùng thật: kiểm chiều cao xe chữa cháy, lộ giới, vị trí trụ điện."""
    a = rong / 2; Z0, Z1 = 5.0, 6.2; xt = -a - 1.8
    v, f = G.setdefault(m_tru, ([], [])); o = len(v); v += [tuple(diem(*p)) for p in ((xt, -.5, 0), (-a, -.5, 0), (-a, .8, 0), (xt, .8, 0), (xt, -.5, 8.7), (-a, -.5, 9.5), (-a, .8, 9.5), (xt, .8, 8.7))]; f += [tuple(o + i for i in q) for q in ((3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))]
    hop_go(-a - .8, a + 2.0, -1.6, 1.8, Z0, Z1); hop(-a - .78, a + 1.98, -1.58, 1.78, Z0 - .035, Z0, 'go'); hop_go(a, a + .75, -.4, .5, .15, Z0); hop(a - .06, a + .81, -.46, .56, 0, .15, 'da')
    for i in range(5): [tru(-a + rong * (i + .5) / 5, y, .13, Z0 - .05, Z0 - .034, 'den', 14) for y in (-.7, .9)]
    chu(ten, .6, -1.68, (Z0 + Z1) / 2 - .06, min(.74, (rong + 1.6) / max(1, len(ten)) * 1.25)); _vien_mai(-a - .7, a + 1.9, -1.5, 1.7, Z1)
    m = (a - .1) * mo
    for s in (-1, 1):      # hai cánh lùa, thép sơn đen
        x0, x1 = sorted((s * (m + .03), s * (m + a))); y = .62 if s < 0 else .75; [hop(x0, x1, y - .04, y + .04, h, h + .1, 'nhom') for h in (.1, 1.92)]; [hop(x - .045, x + .045, y - .05, y + .05, .05, 2.06, 'nhom') for x in (x0 + .045, x1 - .045)]; n = int((x1 - x0) / .115); [hop(x0 + i * .115 - .016, x0 + i * .115 + .016, y - .016, y + .016, .2, 1.92, 'nhom') for i in range(1, n)]
    hop(-a, a, .55, .82, 0, .035, 'inox'); hop(-a, a, -5.8, .55, 0, .034, 'da_sang')
    x = xt - .15
    if chot:
        with khung(x - 5.2, -.9): chot_bao_ve()
        [hop(x - 1.0 + i * .112, x - .968 + i * .112, .1, .13, .1, 1.95, 'nhom') for i in range(10)]; [hop(x - 1.05, x + .15, .08, .16, h, h + .1, 'nhom') for h in (.1, 1.92)]; x -= 5.4
    if tuong:
        n = 12; P = [(x - tuong * i / n, .45 * max(0, i / n * 2.2 - 1.2) ** 2 * 3) for i in range(n + 1)]; z_ = lambda i: 2.0 + .55 * (i / n) ** 1.3; v, f = G.setdefault('da_ong', ([], [])); o = len(v)
        for i, (p, q) in enumerate(P): v += [tuple(diem(*w)) for w in ((p, q - .4, 0), (p, q - .4, z_(i)), (p, q + .05, z_(i)), (p, q + .05, 0))]
        for i in range(n): c_, d_ = o + 4 * i, o + 4 * i + 4; f += [(c_, c_ + 1, d_ + 1, d_), (c_ + 1, c_ + 2, d_ + 2, d_ + 1), (c_ + 3, d_ + 3, d_ + 2, c_ + 2)]
        f += [(o, o + 3, o + 2, o + 1), (o + 4 * n, o + 4 * n + 1, o + 4 * n + 2, o + 4 * n + 3)]; ten_phu and chu(ten_phu, x - tuong * .27, -.45, 1.22, min(.5, tuong * .5 / max(1, len(ten_phu)) * 1.45), 'chu_sang', .03)
        hop(x - tuong * .97, x - .1, -1.75, -.42, -.02, .10, 'dat'); [bui_thap(x - .3 - i * .42, -1.45, .62, .08) if i % 4 else khom_hoa(x - .3 - i * .42, -1.45, 'hong', .9, .1) for i in range(int(tuong * .97 / .42))]; [duong_xi(x - .8 - i * 1.7, -.85, .8, .1) for i in range(int(tuong / 1.8))]
def chot_bao_ve(w=4.0, d=3.2):
    """Chốt ốp gỗ, kính phía -y và +x. Gốc ở góc trái trước."""
    hop(0, w, 0, d, 0, .12, 'da'); hop(.1, w - .1, .1, d - .1, .12, .14, 'san')
    for z0, z1 in ((.12, 1.0), (2.45, 3.0)): [hop(*q, z0, z1, 'go_toi') for q in ((0, w, 0, .12), (0, .12, 0, d), (w - .12, w, 0, d), (0, w, d - .12, d))]; lam_go(0, w, 0, z0, z1); lam_go(0, d, w, z0, z1, 'y', d=-.05)
    hop(0, .12, 0, d, 1, 2.45, 'go_toi'); hop(0, w, d - .12, d, 1, 2.45, 'go_toi'); lam_go(0, d, 0, .12, 3.0, 'y'); lam_go(0, w, d, .12, 3.0, d=-.05); hop(w - .12, w, d * .66, d, 1, 2.45, 'go_toi'); lam_go(d * .66, d, w, 1, 2.45, 'y', d=-.05)
    [hop(-.02, w + .08, -.08, .06, z, z + .06, 'nhom') for z in (.96, 2.42)]; [hop(w - .06, w + .08, 0, d * .67, z, z + .06, 'nhom') for z in (.96, 2.42)]; [hop(x, x + .055, -.05, .04, 1, 2.45, 'nhom') for x in (.05, w * .45, w - .04)]; hop(.1, w, -.02, -.01, 1, 2.45, 'kinh_trong'); hop(w + .01, w + .02, 0, d * .66, 1, 2.45, 'kinh_trong')
    hop(.3, w - .3, .25, .85, .92, .96, 'trang'); hop(w * .35, w * .75, d / 2 - .1, d / 2 + .1, 2.84, 2.86, 'den'); hop(1.4, 1.9, .5, .53, 1.05, 1.36, 'nhom'); hop(-.1, w + .1, -.12, d + .1, 3.0, 3.1, 'go_toi'); _vien_mai(0, w, 0, d, 3.1, .45)

# ---- bảng LED, bảng tên
_PX = {}
def _chu_diem(t, cao=16):
    """Chuỗi chữ thành lưới điểm sáng, dùng chữ của Blender nên không cần thư viện ảnh."""
    from mathutils.bvhtree import BVHTree
    if (t, cao) in _PX: return _PX[t, cao]
    o = chu(t, 0, 0, 0, 1, 'den', 0, canh='LEFT'); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.calc_loop_triangles(); V = [v.co.copy() for v in me.vertices]; T = BVHTree.FromPolygons([(v.x, v.y, 0) for v in V], [tuple(t_.vertices) for t_ in me.loop_triangles]); x0, x1, y0, y1 = min(v.x for v in V), max(v.x for v in V), min(v.y for v in V), max(v.y for v in V); s = (y1 - y0) / cao; n = int((x1 - x0) / s) + 1
    r = [(i, j) for i in range(n) for j in range(cao) if T.ray_cast(Vector((x0 + (i + .5) * s, y0 + (j + .5) * s, 1)), Vector((0, 0, -1)))[0]]; bpy.data.objects.remove(o); bpy.data.meshes.remove(me); _PX[t, cao] = (r, n); return r, n
def bang_led(t, w=7.0, h=.62, m='den', cao=22, dich=0):
    """Bảng điện tử: mặt kính đen, từng điểm LED phát sáng. Gốc ở giữa mép dưới, quay về -y. dich: dời chữ sang trái bao nhiêu cột, dùng để làm phim chữ chạy."""
    hop(-w / 2 - .05, w / 2 + .05, 0, .12, -.05, h + .05, 'nhom'); hop(-w / 2, w / 2, -.012, 0, 0, h, 'den_nhua'); r, n = _chu_diem(t, cao); s = h * .78 / cao
    if n * s > w * .96: s = w * .96 / n
    x0, z0 = -n * s / 2, (h - cao * s) / 2; v, f = G.setdefault(m, ([], []))
    for i, j in r:
        x, z = x0 + (i - dich + .5) * s, z0 + (j + .5) * s
        if abs(x) < w / 2 - .03: o = len(v); q = s * .36; v += [tuple(diem(x + q * math.cos(a), -.016, z + q * math.sin(a))) for a in [k * PI / 3 for k in range(6)]]; f.append(tuple(range(o, o + 6)))
def bang_ten(ten, phu='', w=8.0, co=.62):
    """Tên công trình: chữ nổi sáng trên khung xương thép, đặt trên lan can hoặc mái đón. Gốc ở giữa mép dưới."""
    [hop(-w / 2, w / 2, .06, .10, z, z + .04, 'nhom') for z in (.12, .12 + co * .8)]; [hop(x - .025, x + .025, .06, .11, 0, .16 + co * .8, 'nhom') for x in [-w / 2 + w * i / 6 for i in range(7)]]; chu(ten, 0, 0, .14 + co * .42, min(co, w / max(1, len(ten)) * 1.55), day=.05); phu and chu(phu, 0, 0, -.22, co * .36, 'chu_sang', .02)
def dia_logo(r=.7, tep=None):
    """Đĩa logo hộp đèn. tep: ảnh vuông; không có thì để đĩa trắng chờ logo. Chỉ dùng logo của đơn vị được phép."""
    me = mau(f'dia{r}', [c('trang', 0, .05, r, -.05, .05, PI / 2), c('den_trang', 0, .105, r * 1.06, -.004, .004, PI / 2)]); dat(me); tep and tam_anh((anh_sang('logo', tep, .3), 'logo')[1], 0, -.006, 0, r * 1.8, r * 1.8)

# ---- nhà mẫu: hành lang giữa hoặc trước, đọc từ một bảng số
def nha_mau(nhip=7, buoc=4.0, sau=8.0, tang=4, cao=3.6, ten='TRƯỜNG MẪU', led='CHÀO MỪNG QUÝ KHÁCH', hanh_lang=2.0, mai_vuon=True):
    """Khối nhà chữ nhật, mặt trước ở y = 0 nhìn về -y, giữa mặt trước là sảnh hai nhịp. Dùng để thử cảnh; công trình thật thì viết khối từ mô hình của dự án."""
    W, Dd = nhip * buoc, sau; g = nhip // 2; H = .45 + tang * cao; hop(-.3, W + .3, -.3, Dd + .3, -.05, .42, 'da')
    for t in range(tang + 1):
        z = .45 + t * cao; hop(-.05, W + .05, -hanh_lang if t else 0, Dd + .05, z - .30 if t else z - .06, z, 'trang'); t and hop(-.02, W + .02, .02, Dd, z - .34, z - .30, 'tran')
        if 0 < t < tang + 1: hop(0, W, -hanh_lang, -hanh_lang + .1, z, z + .35, 'trang'); hop(0, W, -hanh_lang + .03, -hanh_lang + .07, z + 1.05, z + 1.10, 'nhom'); [hop(x, x + .03, -hanh_lang + .035, -hanh_lang + .065, z + .35, z + 1.05, 'nhom') for x in [i * .13 for i in range(int(W / .13))]]; [bui_thap(x, -hanh_lang + .32, .5, z + .18) for x in [i * .55 + .4 for i in range(int(W / .55))]] if t < tang else None; hop(0, W, -hanh_lang + .12, -hanh_lang + .55, z, z + .30, 'trang')
    for t in range(tang):
        z = .45 + t * cao; h = z + cao - .34
        for i in range(nhip + 1): hop(i * buoc - .15, i * buoc + .15, -.15, .15, z, h, 'trang'); hop(i * buoc - .15, i * buoc + .15, Dd - .25, Dd, z, h, 'trang'); t and hop(i * buoc - .12, i * buoc + .12, -hanh_lang + .1, -hanh_lang + .34, z, h, 'trang')
        for i in range(nhip):
            x0, x1 = i * buoc + .15, (i + 1) * buoc - .15
            if t == 0 and i == g: hop(x0, x1, .02, .04, z, h, 'kinh_trong'); [hop(x - .03, x + .03, 0, .07, z, h, 'nhom') for x in (x0, (x0 + x1) / 2, x1)]; hop(x0, x1, 0, .07, z + 2.4, z + 2.46, 'nhom'); continue
            for y0, y1, y in ((-.02, .10, .04), (Dd - .14, Dd - .02, Dd - .08)): hop(x0, x1, y0, y1, z, z + .9, 'trang'); hop(x0, x1, y0, y1, z + 2.6, h, 'cam' if (i + t) % 3 == 0 else 'trang'); hop(x0, x1, y - .005, y + .005, z + .9, z + 2.6, 'kinh'); [hop(x - .025, x + .025, y - .03, y + .03, z + .9, z + 2.6, 'nhom') for x in [x0 + (x1 - x0) * k / 3 for k in range(4)]]; [hop(x0, x1, y - .03, y + .03, q, q + .05, 'nhom') for q in (z + .88, z + 2.57)]
            hop(x0, x1, sau * .5, sau * .5 + .1, z, h, 'tuong'); hop(x0 + .6, x1 - .6, Dd * .25 - .08, Dd * .25 + .08, h - .03, h - .01, 'den_trang')
        for x in (0, W): hop(x - .1, x + .1, 0, Dd, z, h + .34, 'trang')
    lam_go(0, Dd, -.1, .45, H, 'y', .16, .07, .09); lam_go(0, Dd, W + .1, .45, H, 'y', .16, .07, -.09)
    x0, x1 = g * buoc - 1.2, (g + 1) * buoc + 1.2; hop(x0, x1, -4.2, 0, .45 + cao - .5, .45 + cao - .05, 'trang'); lam_go(x0, x1, -4.2, .45 + cao - .55, .45 + cao); hop(x0 + .1, x1 - .1, -4.1, -.2, .45 + cao - .52, .45 + cao - .5, 'go'); [hop(x - .14, x + .14, -4.0, -3.72, 0, .45 + cao - .5, 'go_toi') for x in (x0 + .3, x1 - .3)]; [tru(x, y, .09, .45 + cao - .54, .45 + cao - .521, 'den', 14) for x in (x0 + 1.4, (x0 + x1) / 2, x1 - 1.4) for y in (-3, -1.4)]
    [hop(x0, x1, -4.2 - .32 * i, -.2, -.02, .43 - .15 * i, 'da_sang') for i in range(3)]
    with khung((x0 + x1) / 2, -4.27, 0, .45 + cao + .08): bang_led(led, x1 - x0 - .4, .62) if led else None
    with khung(W / 2, -hanh_lang + .02, 0, H + 1.15): bang_ten(ten, w=min(W * .6, len(ten) * .62), co=.9) if ten else None
    if mai_vuon: [bui_thap(1 + i * .9, Dd - .6, .9, H) for i in range(int(W / .9))]; hop(.4, W - .4, Dd - 1.0, Dd - .2, H, H + .4, 'trang'); [hop(x, x + .12, 1.0, Dd - 1.6, H + 2.7, H + 2.85, 'go') for x in [W * .55 + i * .45 for i in range(int(W * .4 / .45))]]; [hop(W * .55 + a, W * .55 + a + .12, y, y + .12, H, H + 2.7, 'trang') for a in (0, W * .19, W * .38) for y in (1.1, Dd - 1.8)]
    return dict(W=W, H=H, cua=(g + .5) * buoc)
