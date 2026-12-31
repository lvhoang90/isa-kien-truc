# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Ngành cầu đường: tuyến có đường cong tròn, mặt đường có vạch sơn, hộ lan, cầu dây văng, cầu vượt dầm, xe chạy đúng làn.
Cảnh: cau_day_vang, cau_vuot. Tuyến khai bằng đỉnh và bán kính như hồ sơ thiết kế; máy tự tính lý trình, độ dốc, bán kính tối thiểu.
Bề rộng làn mặc định 3,5 m (TCVN 4054:2005, đường 60-80 km/h, địa hình đồng bằng; xem references/nganh.md). Kết cấu là sơ bộ, chưa tính toán."""
from nen3d import *
from canh_quan import *
from xep_nguoi import *
from xe_may import *
import nen3d as K_

# ---------------- tuyến
class tuyen:
    """tuyen([(x, y, R), ...], cao=[(lý trình, cao độ), ...]): R là bán kính cong tại đỉnh, 0 ở hai đầu. Trắc dọc nối bằng đường cong đứng dài Lcd."""
    def __init__(s, dinh, cao=((0, 0),), buoc=2.0, lcd=60):
        s.dinh = dinh; P = [Vector((p[0], p[1], 0)) for p in dinh]; R = [p[2] if len(p) > 2 else 0 for p in dinh]; H = [P[0]]; s.cong = []; s.loi = []
        T = [0] * len(P)
        for i in range(1, len(P) - 1):
            u, w = (P[i] - P[i - 1]).normalized(), (P[i + 1] - P[i]).normalized(); g = u.angle(w)
            if not R[i] or g < 1e-4: H.append(P[i]); continue
            T[i] = R[i] * math.tan(g / 2)
            if T[i] + T[i - 1] > (P[i] - P[i - 1]).length + 1e-6: s.loi.append(f'đỉnh {i}: tiếp tuyến {T[i]:.1f} m dài hơn đoạn thẳng còn lại')
            k = 1 if u.cross(w).z > 0 else -1; a = P[i] - u * T[i]; tam = a + Vector((-u.y, u.x, 0)) * R[i] * k; r0 = a - tam; n = max(2, int(R[i] * g / buoc)); H += [tam + Matrix.Rotation(k * g * j / n, 3, 'Z') @ r0 for j in range(n + 1)]; s.cong.append((R[i], math.degrees(g), T[i], k))
        if len(P[-1:]) and T[-2 if len(T) > 1 else 0] > (P[-1] - P[-2]).length + 1e-6: s.loi.append('đoạn cuối ngắn hơn tiếp tuyến')
        H.append(P[-1]); s.S = [0]; [s.S.append(s.S[-1] + (q - p).length) for p, q in zip(H, H[1:])]; s.H = H; s.dai = s.S[-1]; s.cao = sorted(cao); s.lcd = lcd; s.buoc = buoc
    def z(s, l):
        """Cao độ đỏ tại lý trình l, làm tròn bằng trung bình trượt trên chiều dài đường cong đứng (đúng bằng parabol)."""
        def th(x):
            C = s.cao
            if x <= C[0][0]: return C[0][1]
            for (a, h), (b_, k) in zip(C, C[1:]):
                if x <= b_: return h + (k - h) * (x - a) / (b_ - a)
            return C[-1][1]
        return th(l) if len(s.cao) < 2 else sum(th(l + s.lcd * (i / 16 - .5)) for i in range(17)) / 17
    def tai(s, l, lech=0, dz=0):
        """Điểm và góc hướng tại lý trình l, lệch phải lech mét."""
        l = max(0, min(s.dai, l)); i = next((i for i in range(len(s.S) - 1) if s.S[i + 1] >= l), len(s.S) - 2); d = (s.H[i + 1] - s.H[i]).normalized(); p = s.H[i] + d * (l - s.S[i]); return Vector((p.x + d.y * lech, p.y - d.x * lech, s.z(l) + dz)), math.degrees(math.atan2(d.y, d.x))
    def doan(s, a=0, b_=None, lech=0, dz=0, buoc=None): b_ = s.dai if b_ is None else b_; n = max(1, math.ceil((b_ - a) / (buoc or s.buoc))); return [s.tai(a + (b_ - a) * i / n, lech, dz)[0] for i in range(n + 1)]
    def kiem(s, V=60, isc=.06, mu=.15, doc_max=.06):
        """Bán kính tối thiểu R = V^2 / (127 (mu + isc)). mu và isc là tham số người dùng nhập theo tiêu chuẩn áp dụng; mặc định chỉ để thử."""
        r = V * V / (127 * (mu + isc)); print(f'TUYẾN dài {s.dai:.1f} m, V = {V} km/h, R tối thiểu theo công thức {r:.0f} m (mu {mu}, isc {isc})'); L = list(s.loi)
        for i, (R, g, T, k) in enumerate(s.cong): print(f'  cong {i + 1}: R {R:.0f} m, góc {g:.1f} độ, T {T:.1f} m, dài {R * math.radians(g):.1f} m, rẽ {"trái" if k > 0 else "phải"}'); R < r and L.append(f'cong {i + 1} R {R:.0f} < {r:.0f} m')
        for (a, h), (b_, k) in zip(s.cao, s.cao[1:]): i = (k - h) / (b_ - a); print(f'  dốc {a:.0f}-{b_:.0f} m: {i * 100:+.2f} %'); abs(i) > doc_max and L.append(f'dốc {i * 100:.1f} % tại {a:.0f} m vượt {doc_max * 100:.0f} %')
        print('TUYẾN ĐẠT' if not L else 'TUYẾN CHƯA ĐẠT: ' + '; '.join(L)); return not L
def ly_trinh(l): return f'Km{int(l // 1000)}+{l % 1000:03.0f}'

# ---------------- mặt đường
def vach_doc(t, lech, a=0, b_=None, w=.15, net=None, m='vach', dz=.012):
    """Vạch dọc. net = (dài nét, dài hở) hoặc None là liền."""
    b_ = t.dai if b_ is None else b_
    if not net: quet(t.doan(a, b_, lech, dz), [(-w / 2, 0), (w / 2, 0)], m, False); return
    l = a
    while l < b_: quet(t.doan(l, min(b_, l + net[0]), lech, dz, 1.5), [(-w / 2, 0), (w / 2, 0)], m, False); l += sum(net)
def mat_duong(t, a=0, b_=None, lan=2, rong=3.5, le=.75, giua=0, net=(3, 6), m='nhua', day=.12):
    """Đường hai chiều: lan làn mỗi chiều, dải giữa rộng giua (0 là vạch đôi vàng), lề le. Trả về nửa bề rộng."""
    B = giua / 2 + .25 * bool(giua) + lan * rong + le; quet(t.doan(a, b_), [(-B, -day), (B, -day), (B, 0), (-B, 0)], m)
    for s in (-1, 1):
        x0 = giua / 2 + .25 * bool(giua); [vach_doc(t, s * (x0 + i * rong), a, b_, net=net) for i in range(1, lan)]; vach_doc(t, s * (x0 + lan * rong + .05), a, b_); vach_doc(t, s * (x0 - .05 if giua else .12), a, b_, m='vach' if giua else 'vach_vang')
    return B
def lan_xe(lan_, chieu=1, rong=3.5, giua=0): return chieu * (giua / 2 + .25 * bool(giua) + (lan_ - .5) * rong)          # lệch phải của tim làn thứ lan_ (1 là làn trong)
def ho_lan(t, lech, a=0, b_=None, chieu=1):
    """Hộ lan tôn sóng: cột mỗi 2 m, dải sóng quay về phía xe."""
    b_ = t.dai if b_ is None else b_; s = -chieu; quet(t.doan(a, b_, lech, .60), [(s * q, h) for q, h in ((0, -.155), (.045, -.12), (.045, -.07), (0, -.03), (0, .03), (.045, .07), (.045, .12), (0, .155), (-.004, .155), (-.004, -.155))][::1 if s > 0 else -1], 'ma_kem'); l = a + .5
    while l < b_: p, g = t.tai(l, lech + chieu * .09); tru(p.x, p.y, .055, p.z - .1, p.z + .74, 'ma_kem', 10); l += 2
def be_tong_lan(t, lech, a=0, b_=None, h=.90): quet(t.doan(a, b_, lech), [(-.22, -.05), (.22, -.05), (.22, .08), (.10, .33), (.08, h), (-.08, h), (-.10, .33), (-.22, .08)], 'be_tong_sang')
def den_duong(t, lech, a, b_, buoc=30, chieu=1, cao=9, doi=False):
    l = a
    while l <= b_:
        p, g = t.tai(l, lech)
        with khung(p.x, p.y, g, p.z):
            tru(0, 0, .16, -.02, .10, 'ma_kem', 12); tru(0, 0, .075, 0, cao, 'ma_kem', 12)
            for s in ((-1, 1) if doi else (chieu,)): thanh((0, 0, cao - .05), (0, s * 1.9, cao + .35), .07, .07, 'ma_kem', 8); hop(-.14, .14, *sorted((s * 1.75, s * 2.45)), cao + .30, cao + .40, 'nhom'); hop(-.10, .10, *sorted((s * 1.85, s * 2.35)), cao + .285, cao + .30, 'den_trang')
        l += buoc
def bien_chi_dan(t, l, lech, dong, chieu=1, w=4.6, h=2.4, cao=5.4):
    """Biển nền xanh trên cột cần vươn. dong: danh sách dòng chữ."""
    p, g = t.tai(l, lech)
    with khung(p.x, p.y, g + (90 if chieu > 0 else -90), p.z):      # mặt biển quay về xe đang tới
        pass
    with khung(p.x, p.y, g - 90 if chieu > 0 else g + 90, p.z):
        tru(0, 0, .14, 0, cao + h, 'ma_kem', 14); [thanh((0, 0, z), (-w - .6, 0, z), .10, .10, 'ma_kem', 10) for z in (cao + h * .25, cao + h * .75)]; hop(-w - .6, -.6, -.14, -.09, cao, cao + h, 'bien_xanh'); [hop(-w - .54, -.66, -.147, -.14, z, z + .05, 'vach') for z in (cao + .06, cao + h - .11)]; [chu(d, -.6 - w / 2, -.15, cao + h * (1 - (i + .5) / len(dong)), min(.52, h / len(dong) * .62, w / max(1, len(d)) * 1.35), 'vach', .004) for i, d in enumerate(dong)]
def dong_xe(t, ds):
    """Đặt xe đúng làn: ds = [(loại, màu, lý trình, làn, chiều)]. Báo khi hai xe cùng làn chồng nhau."""
    DAI = dict(con=4.6, gam_cao=4.7, ban_tai=5.2, tai=7, container=15.5, buyt=12, tron=8.6, ben=8.6); cho = {}
    for loai, mm, l, ln, ch, *k in ds:
        p, g = t.tai(l, lan_xe(ln, ch, *k)); q, _ = t.tai(l + 2, lan_xe(ln, ch, *k)); xe(loai, p.x, p.y, g + (180 if ch < 0 else 0), p.z + .012, mm); o = K_.sc.objects[-1]; dz = (q.z - p.z) / 2 * ch; o.matrix_world = o.matrix_world @ Matrix.Rotation(-math.atan(dz), 4, 'Y')
        for l2, d2 in cho.setdefault((ln, ch), []): abs(l - l2) < (DAI[loai] + d2) / 2 + 1 and print('XE CHỒNG', loai, round(l), 'làn', ln, ch)
        cho[(ln, ch)].append((l, DAI[loai]))

# ---------------- cầu
def dam_hop(t, a, b_, B, cao=2.2, m='be_tong_sang'):
    """Dầm hộp: bản mặt vát mép, hộp thành xiên. B: nửa bề rộng mặt cầu."""
    w = B * .52
    with cau_kien('dầm cầu', f'Dầm hộp {ly_trinh(a)} - {ly_trinh(b_)}'): quet(t.doan(a, b_), [(-B, -.34), (-w - .5, -.55), (-w * .78, -cao), (w * .78, -cao), (w + .5, -.55), (B, -.34), (B, -.12), (-B, -.12)], m)
def tru_cau(t, l, B, day=0, cao_dam=2.2, w=1.5, m='be_tong_sang', kieu='mo'):
    p, g = t.tai(l); z = p.z - cao_dam - .25
    with cau_kien('trụ cầu', 'Trụ ' + ly_trinh(l)), khung(p.x, p.y, g):
        hop(-2.4, 2.4, -B * .42 - 1.2, B * .42 + 1.2, day - 2.5, day - .4, 'be_tong'); [hop(-.5, .5, s * B * .28 - .5, s * B * .28 + .5, z, z + .25, 'cao_su') for s in (-1, 1)]
        r = B * .22; h0 = max(day + .5, z - 3.2); lt([(x, y) for x, y in tron((0, r), w / 2, 14, 0, 180) + tron((0, -r), w / 2, 14, 180, 360)], day - .5, h0, m); n = 10; T = [[(x, y) for x, y in tron((0, q), w / 2, 14, 0, 180) + tron((0, -q), w / 2, 14, 180, 360)] for i in range(n + 1) for q in [r + (B * .40 - r) * (1 - math.cos(PI / 2 * i / n))]]; k = len(T[0]); khoi([(x, y, h0 + (z - h0) * i / n) for i, q in enumerate(T) for x, y in q], [tuple(range(k - 1, -1, -1)), tuple(n * k + j for j in range(k))] + [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(n) for j in range(k)], m)
def thap_cau(t, l, B, day, dinh, m='be_tong_sang'):
    """Tháp chữ A kim cương: hai chân choãi dưới mặt cầu, chụm trên đỉnh."""
    p, g = t.tai(l); zc = p.z - 1.5
    with cau_kien('tháp cầu', 'Tháp ' + ly_trinh(l)), khung(p.x, p.y, g):
        hop(-6, 6, -B - 5, B + 5, day - 3, day + 1.6, 'be_tong'); [tru(x, y, .9, day - 9, day - 3, 'be_tong') for x in (-4, 0, 4) for y in (-B - 2.5, 0, B + 2.5)]; ro = B + 1.9; zn = p.z + (dinh - p.z) * .60
        for s in (-1, 1): thanh((0, s * B * .55, day + 1.2), (0, s * ro, zc + .3), 2.6, 3.4, m); thanh((0, s * ro, zc - .6), (0, s * 1.15, zn), 2.3, 3.2, m); hop(-1.6, 1.6, *sorted((s * .25, s * 2.25)), zn - 1.2, dinh, m)
        hop(-1.3, 1.3, -ro + .4, ro - .4, zc - 1.9, zc - .1, m); hop(-1.0, 1.0, -1.4, 1.4, dinh - 2.2, dinh - .4, m); hop(-1.9, 1.9, -2.5, 2.5, dinh, dinh + .5, m)
    return zn
def day_vang(t, l, B, dinh, zn, n=12, buoc=9.0, d=.16, m='nhe', hai_phia=True):
    """Hai mặt phẳng dây hình quạt neo từ mép mặt cầu lên tháp."""
    p, _ = t.tai(l)
    with cau_kien('dây văng', 'Dây văng ' + ly_trinh(l)):
        for k in range(1, n + 1):
            for u in (-1, 1) if hai_phia else (1,):
                for s in (-1, 1): q, _ = t.tai(l + u * (4 + k * buoc), s * (B - .35)); a, _ = t.tai(l + u * .9, s * 1.25); h = zn + (dinh - 1.6 - zn) * k / n; thanh((q.x, q.y, q.z + .1), (a.x, a.y, h), d, d, m, 8); thanh((q.x, q.y, q.z - .1), Vector((q.x, q.y, q.z + .1)).lerp(Vector((a.x, a.y, h)), .035), d * 2.2, d * 2.2, 'nhom', 10)
def lan_can_cau(t, lech, a, b_): be_tong_lan(t, lech, a, b_, .62); [quet(t.doan(a, b_, lech, z), [(-.04, -.04), (.04, -.04), (.04, .04), (-.04, .04)], 'ma_kem') for z in (.86, 1.12)]; [(lambda p: hop(p.x - .04, p.x + .04, p.y - .04, p.y + .04, p.z + .55, p.z + 1.14, 'ma_kem'))(t.tai(a + i * 2.5 + 1, lech)[0]) for i in range(int((b_ - a) / 2.5))]
def _nuoc(m='nuoc_song'):
    if m in M: return
    q = vl(m, (.018, .085, .095), .07); N, K = q.node_tree.nodes, q.node_tree.links.new; g, n, bu = [N.new('ShaderNode' + k) for k in ('NewGeometry', 'TexNoise', 'Bump')]; K(g.outputs['Position'], n.inputs['Vector']); n.inputs['Scale'].default_value = .35; n.inputs['Detail'].default_value = 7; bu.inputs['Strength'].default_value = .35; bu.inputs['Distance'].default_value = .25; K(n.outputs[0], bu.inputs['Height']); K(bu.outputs[0], N['Principled BSDF'].inputs['Normal']); M[m] = q
def rung(ds, day=1.0, loai=('xanh', 'xanh', 'bang_lang'), tranh=()):
    """Rải cây trong các hình chữ nhật (x0, x1, y0, y1, cách, cỡ), chừa các ô tranh = [(x0, x1, y0, y1)]."""
    for x0, x1, y0, y1, c_, s in ds:
        for i in range(int((x1 - x0) / c_)):
            for j in range(int((y1 - y0) / c_)):
                x, y = x0 + (i + K_.rn.uniform(.15, .85)) * c_, y0 + (j + K_.rn.uniform(.15, .85)) * c_
                if K_.rn.random() < day and not any(a < x < b_ and u < y < v for a, b_, u, v in tranh): cay_bong_mat(x, y, K_.rn.choice(loai), s * K_.rn.uniform(.8, 1.25))
def cau_day_vang():
    """Cầu dây văng hai tháp, nhịp chính 240 m, sông rộng khoảng 330 m, bốn làn xe."""
    _nuoc(); t = tuyen([(-460, 0), (460, 0)], [(0, 1.5), (120, 1.5), (430, 13.5), (490, 13.5), (800, 1.5), (920, 1.5)], 4, 120); t.kiem(80); c0 = 460; g = 1.2
    hop(-900, 900, -900, 900, -7, -3.2, 'nuoc_song')
    for s in (-1, 1): k = [(s * 168, -900), (s * 175, -300), (s * 166, -60), (s * 172, 90), (s * 160, 400), (s * 170, 900), (s * 900, 900), (s * 900, -900)]; lt(k, -7, -1.1, 'co'); dai(k[:6], 5, -5, -.9, 'da')
    B = 11.0
    for a, b_ in ((0, 172), (748, 920)): quet(t.doan(a, b_), [(-B - 14, -5), (B + 14, -5), (B + 1.2, -.12), (-B - 1.2, -.12)], 'co')
    dam_hop(t, 172, 748, B, 2.4); mat_duong(t, 0, None, 2, 3.75, 1.35, g, (3, 9)); be_tong_lan(t, 0, 0, t.dai, .8); [(lan_can_cau(t, s * (B - .3), 172, 748), ho_lan(t, s * (B + .1), 0, 172, s), ho_lan(t, s * (B + .1), 748, 920, s)) for s in (-1, 1)]
    for l in (c0 - 120, c0 + 120): zn = thap_cau(t, l, B, -4.2, 74); day_vang(t, l, B, 74, zn, 12, 9.2)
    [tru_cau(t, l, B, -1.2, 2.4) for l in (172 + 4, 202, 230, 690, 718, 744)]; [den_duong(t, s * (B - .75), 20, 900, 40, -s if False else s * -1, 8.5) for s in (-1, 1)]
    X = [(*XE_CON[i % 8], 30 + i * 23.5 + (i % 3) * 5, 1 + (i * 2 + i // 3) % 2, 1 if i % 2 else -1, 3.75, g) for i in range(37)] + [('container', 'do', 300, 2, -1, 3.75, g), ('buyt', 'la', 372, 2, 1, 3.75, g), ('container', 'xanh', 598, 2, 1, 3.75, g), ('tai', 'bac', 655, 2, -1, 3.75, g)]; dong_xe(t, [x for i, x in enumerate(X) if not any(j > i and x[3:5] == y[3:5] and abs(x[2] - y[2]) < 14 for j, y in enumerate(X))])
    rung([(-420, -186, 26, 130, 15, 1.3), (-420, -186, -150, -28, 15, 1.3), (186, 420, 26, 150, 14, 1.35), (186, 420, -170, -28, 14, 1.35), (-330, -186, 150, 330, 20, 1.5), (186, 400, 160, 380, 20, 1.5)], .8); r = random.Random(7)
    for i in range(150):      # phố ven sông ở xa
        s = 1 if i % 2 else -1; x, y = s * r.uniform(195, 520), r.uniform(330, 640); w, d, h = r.uniform(12, 26), r.uniform(12, 22), r.choice((9, 14, 20, 28, 45, 70)) * r.uniform(.8, 1.2); hop(x - w / 2, x + w / 2, y - d / 2, y + d / 2, -1.2, h, r.choice(('trang', 'be', 'da_sang', 'kem'))); [hop(x - w / 2 - .06, x + w / 2 + .06, y - d / 2 - .06, y + d / 2 + .06, z, z + 1.7, 'kinh_xe') for z in [1.2 + q * 3.4 for q in range(int((h - 2) / 3.4))]]
    for x, y, gg in ((-40, -95, 20), (75, 120, 200)):      # sà lan
        with khung(x, y, gg, -3.2): lt([(-20, -4.5), (17, -4.5), (22, 0), (17, 4.5), (-20, 4.5)], -.6, 1.5, 'thep_do'); hop(-13, 14, -3.6, 3.6, 1.5, 2.3, 'cat'); hop(-19, -14.5, -3, 3, 1.5, 4.6, 'trang'); hop(-18.9, -14.4, -3.05, 3.05, 3.2, 4.1, 'kinh_xe')
    chot(); return dict(may=((-205, -150, 34), (22, 0, 24), 27), troi=lambda: troi_ngay(-140, 36, .5))
def cau_vuot():
    """Nút giao khác mức: đường chính bốn làn đi trên cầu vượt, đường ngang bên dưới có đèn tín hiệu, tuyến cong R = 220 m."""
    t = tuyen([(-330, -70), (-60, 0, 420), (140, 0, 420), (400, 120)], [(0, .1), (95, .1), (255, 7.6), (385, 7.6), (560, .1), (720, .1)], 3, 60); t.kiem(60); B = 9.35
    hop(-700, 700, -700, 700, -1.5, -.16, 'co'); q = tuyen([(35, -300), (35, 300)], [(0, .02), (600, .02)], 5); a, b_ = 232, 414; g = 1.0
    for u, w in ((95, a), (b_, 560)): quet(t.doan(u, w), [(-B - .05, -9), (B + .05, -9), (B + .05, -.12), (-B - .05, -.12)], 'be_tong_sang'); [quet(t.doan(u, w, s * (B + .10), -.5), [(-.07, -.12), (.07, -.12), (.07, .12), (-.07, .12)], 'da') for s in (-1, 1)]
    dam_hop(t, a, b_, B, 1.8); mat_duong(t, 0, None, 2, 3.5, 1.1, g, (3, 6)); be_tong_lan(t, 0, 0, t.dai, .8); [lan_can_cau(t, s * (B - .28), 95, 560) for s in (-1, 1)]; [ho_lan(t, s * (B + .2), x0, x1, s) for s in (-1, 1) for x0, x1 in ((0, 95), (560, t.dai))]
    [tru_cau(t, l, B, .3, 1.8, 1.4) for l in (a + 3, 262, 290, 356, 384, b_ - 3)]
    Bn = mat_duong(q, 0, None, 3, 3.5, .5, 2.0, (3, 6)); [quet(q.doan(0, 600, s * (Bn + 2.2), .16), [(-2.2, -.3), (2.2, -.3), (2.2, 0), (-2.2, 0)], 'lat') for s in (-1, 1)]; [quet(q.doan(u, w, 0, .16), [(-1, -.3), (1, -.3), (1, 0), (-1, 0)], 'da') for u, w in ((0, 262), (338, 600))]; [bui_thap(35 + K_.rn.uniform(-.5, .5), y, .8, .14) for y in [-299 + i * 1.1 for i in range(236)] + [39 + i * 1.1 for i in range(236)]]
    for s in (-1, 1):      # đường gom hai bên và vạch người đi bộ
        k = tuyen([(-330, -70 + s * 19 + (6 if s > 0 else -8)), (-60, s * 17, 380), (140, s * 17, 380), (400, 120 + s * 17 + (4 if s > 0 else -6))], [(0, .05), (700, .05)], 4); quet(k.doan(), [(-3.6, -.15), (3.6, -.15), (3.6, 0), (-3.6, 0)], 'nhua'); [vach_doc(k, u, 0, k.dai) for u in (-3.3, 3.3)]; [hop(35 - Bn + .4 + i * .9, 35 - Bn + .9 + i * .9, s * 23.2 - 1.6, s * 23.2 + 1.6, .06, .085, 'vach') for i in range(int(2 * Bn / .9)) if abs(-Bn + .65 + i * .9) > 1.2]; hop(*sorted((35 + s * 1.3, 35 + s * (Bn - .5))), s * -26.4 - .2, s * -26.4 + .2, .05, .085, 'vach'); den_tin_hieu(35 + s * (Bn + .7), s * -27, 90 if s > 0 else -90); [den_vuon(35 + u * (Bn + 3.6), s * (40 + i * 24)) for i in range(4) for u in (-1, 1)]
    [den_duong(t, 0, 30, 690, 33, 1, 9, True)]; bien_chi_dan(t, 150, B - .2, ['TRUNG TÂM', 'BẾN CẢNG'], 1, 4.8, 2.3, 5.3)
    dong_xe(t, [('container', 'do', 262, 2, 1, 3.5, g), ('gam_cao', 'trang', 300, 1, 1, 3.5, g), ('con', 'bac', 336, 2, 1, 3.5, g), ('buyt', 'xanh', 400, 2, 1, 3.5, g), ('con', 'do', 205, 1, 1, 3.5, g), ('gam_cao', 'den', 168, 2, 1, 3.5, g), ('con', 'trang', 282, 1, -1, 3.5, g), ('tai', 'trang', 318, 2, -1, 3.5, g), ('con', 'xanh', 352, 1, -1, 3.5, g), ('ban_tai', 'xam', 226, 2, -1, 3.5, g), ('con', 'bac', 420, 1, -1, 3.5, g), ('gam_cao', 'be', 470, 2, -1, 3.5, g), ('con', 'den', 130, 1, -1, 3.5, g), ('con', 'trang', 455, 1, 1, 3.5, g)])
    dong_xe(q, [('con', 'trang', 268, 1, 1, 3.5, 2), ('gam_cao', 'den', 267, 2, 1, 3.5, 2), ('buyt', 'la', 264, 3, 1, 3.5, 2), ('con', 'do', 259, 2, 1, 3.5, 2), ('con', 'bac', 331, 1, -1, 3.5, 2), ('ban_tai', 'xam', 332, 2, -1, 3.5, 2), ('gam_cao', 'trang', 338, 1, -1, 3.5, 2), ('con', 'xanh', 238, 1, 1, 3.5, 2), ('con', 'trang', 372, 3, -1, 3.5, 2)])
    r = random.Random(3); rung([(-330, 420, 175, 300, 21, 1.5), (-60, 420, -300, -190, 21, 1.5), (-112, -20, -62, -36, 13, 1.0)], .8, tranh=((14, 56, -400, 400),)); [hop(35 + sx * 18, 35 + sx * 170, *sorted((sy * 34, sy * 118)), -.2, -.06, 'lat') for sx in (-1, 1) for sy in (-1, 1) if (sx, sy) != (-1, -1) and sx * sy < 0]
    for sx in (-1, 1):
        for sy in (-1, 1):
            for i in range(5):
                for j in range(2): (sx, sy) != (-1, -1) and khoi_nha(35 + sx * (38 + i * 30), sy * (62 + j * 34) + (max(0, 35 + sx * (38 + i * 30) - 140) * .46 if sx > 0 else min(0, (35 + sx * (38 + i * 30)) + 60) * .26), r.uniform(15, 22), r.uniform(15, 20), r.randint(3, 9 if j else 6), r)
    [cay_via_he(35 + s * (Bn + 3.7), u * (34 + i * 12), 'bang_lang' if i % 3 == 1 else 'xanh', .85) for s in (-1, 1) for u in (-1, 1) for i in range(9)]
    chot(); return dict(may=((-58, -84, 34), (44, 2, 3), 25), troi=lambda: troi_ngay(-130, 44, .5))
def khoi_nha(x, y, w, d, tang, r=None, z0=-.1):
    """Nhà nền cho bối cảnh, không phải công trình thiết kế."""
    r = r or K_.rn; m = r.choice(('trang', 'kem', 'da_sang', 'be')); H = tang * 3.5 + .8; hop(x - w / 2, x + w / 2, y - d / 2, y + d / 2, z0, H, m); hop(x - w / 2 + .3, x + w / 2 - .3, y - d / 2 + .3, y + d / 2 - .3, H - .02, H + .02, 'be_tong'); n, k = int(w / 3.2), int(d / 3.2)
    for t in range(tang):
        z = z0 + 1.1 + t * 3.5
        for s in (-1, 1): [hop(x - w / 2 + (i + .5) * w / n - w / n * .33, x - w / 2 + (i + .5) * w / n + w / n * .33, *sorted((y + s * d / 2 - s * .1, y + s * (d / 2 + .04))), z if t else z0 + .3, z + 1.8, 'kinh_xe') for i in range(n)]; [hop(*sorted((x + s * w / 2 - s * .1, x + s * (w / 2 + .04))), y - d / 2 + (i + .5) * d / k - d / k * .33, y - d / 2 + (i + .5) * d / k + d / k * .33, z if t else z0 + .3, z + 1.8, 'kinh_xe') for i in range(k)]
        hop(x - w / 2 - .35, x + w / 2 + .35, y - d / 2 - .35, y + d / 2 + .35, z + 2.05, z + 2.18, 'trang')
    hop(x - w * .2, x + w * .12, y - d * .2, y + d * .2, H, H + 2.6, m); tru(x + w * .3, y, 1.1, H, H + 1.9, 'inox')
def den_tin_hieu(x, y, goc=0):
    """Cột tay vươn, ba đèn. Gốc cột ở mép đường, tay vươn về +y của khung."""
    'den_xanh_th' in M or M.update(den_xanh_th=phat('den_xanh_th', (.05, .9, .35), 3), den_do_th=phat('den_do_th', (1, .03, .02), 4))
    with khung(x, y, goc):
        tru(0, 0, .11, 0, 6.3, 'ma_kem', 12); thanh((0, 0, 6.1), (0, 6.5, 6.4), .10, .10, 'ma_kem', 10)
        for yy, zz in ((6.2, 6.0), (3.4, 5.87), (0, 3.6)): hop(-.02 if yy else .1, .22 if yy else .34, yy - .19, yy + .19, zz - .55, zz + .55, 'den_nhua'); [thanh((.215 if yy else .335, yy, zz + dz), (.24 if yy else .36, yy, zz + dz), .24, .24, mm, 16) for dz, mm in ((.36, 'den_do_th'), (0, 'den_nhua'), (-.36, 'den_nhua'))]
CANH = dict(cau_day_vang=cau_day_vang, cau_vuot=cau_vuot)
