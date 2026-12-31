# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Ngành bất động sản: nhà phố, biệt thự, chung cư, công viên, sa bàn bán hàng đọc từ bảng lô, căn hộ cắt mái.
Cảnh: khu_do_thi (phối cảnh), sa_ban (tô màu theo tình trạng lô), can_ho (mặt bằng 3D căn hộ).
--du-lieu lo.csv: bảng có cột ma_lo, loai, x, y, goc, rong, dai, tang, trang_thai (UTF-8). Xem vi_du/du_lieu_mau/lo_dat_mau.csv."""
import csv
from nen3d import *
from canh_quan import *
from noi_that import *
from xep_nguoi import *
from xe_may import *
import nen3d as K_
TRANG_THAI = {'con': ('Còn hàng', (.00, .48, .30)), 'giu_cho': ('Đang giữ chỗ', (.86, .46, .02)), 'da_ban': ('Đã bán', (.42, .42, .41))}

# ---------------- nhà phố, biệt thự, chung cư
def _cua(x0, x1, y, z0, z1, n=2, m='kinh'):
    hop(x0, x1, y - .01, y + .01, z0, z1, m); [hop(x0 + (x1 - x0) * i / n - .03, x0 + (x1 - x0) * i / n + .03, y - .05, y + .05, z0, z1, 'nhom') for i in range(n + 1)]; [hop(x0, x1, y - .05, y + .05, z, z + .06, 'nhom') for z in (z0, z1 - .06)]; hop(x0 + .02, x1 - .02, y + .25, y + .28, z0, z1, 'rem') if m == 'kinh' and z0 > 1 else None
def _phong_sau(x0, x1, y0, z0, z1): hop(x0, x1, y0 + 3.2, y0 + 3.3, z0, z1, 'tuong'); hop(x0 + .5, x1 - .5, y0 + 1.5, y0 + 1.7, z1 - .08, z1 - .05, 'den')
def nha_pho(w=5.0, d=16.0, tang=4, kieu=0, cao=3.5):
    """Nhà phố liền kề: mặt tiền y = 0 nhìn về -y, gốc góc trái. Bốn kiểu mặt tiền đan xen để dãy phố không lặp."""
    H = tang * cao + .45; to, nhan = (('trang', 'go_dung'), ('da_sang', 'nhom'), ('kem', 'go_sang'), ('trang', 'gach_xay'))[kieu % 4]; hop(0, w, 0, d, -.1, .15, 'da'); hop(0, .12, 0, d, .15, H, to); hop(w - .12, w, 0, d, .15, H, to); hop(.12, w - .12, d - .15, d, .15, H, to)
    for t in range(tang):
        z0, z1 = .15 + t * cao if t else .15, .45 + (t + 1) * cao; lui = 0 if t == 0 else (-.9 if (t + kieu) % 2 else 0); hop(0, w, lui, d, z1 - .32, z1, 'trang'); _phong_sau(.12, w - .12, .4, z0, z1 - .32)
        if t == 0: hop(.12, w - .12, .55, .60, 2.75, z1 - .32, nhan); _cua(.25, w - .25, .5, .18, 2.75, 4); hop(.05, w - .05, -1.3, .5, 2.95, 3.07, 'trang'); [tru(w * q, -.6, .06, 2.93, 2.951, 'den', 12) for q in (.25, .75)]; continue
        z0 += .30
        if kieu % 4 == 0: hop(.12, 1.25, .02, .12, z0, z1 - .32, to); [hop(.2 + i * .11, .26 + i * .11, -.06, .02, z0, z1 - .32, nhan) for i in range(9)]; _cua(1.3, w - .15, .35, z0, z1 - .4, 3)
        elif kieu % 4 == 1: _cua(.2, w - .2, .10, z0 + .5, z1 - .45, 3); hop(.12, w - .12, .05, .15, z0, z0 + .5, to); [hop(q, q + .05, -.22, .06, z0, z1 - .32, nhan) for q in [.3 + i * .42 for i in range(int((w - .5) / .42))] if q < w * .45]
        elif kieu % 4 == 2: _cua(.35, w * .48, .22, z0, z1 - .55, 2); _cua(w * .55, w - .35, .22, z0, z1 - .55, 2); hop(.12, w - .12, .15, .30, z1 - .55, z1 - .32, to); [hop(*q, .15, .30, z0, z1 - .55, to) for q in ((.12, .35), (w * .48, w * .55), (w - .35, w - .12))]; [hop(.35 + i * .1, .39 + i * .1, .08, .12, z0, z1 - .55, nhan) for i in range(int((w * .13) / .1))]
        else: hop(.12, w * .36, .0, .14, z0, z1 - .32, nhan); _cua(w * .36, w - .15, .30, z0, z1 - .4, 3)
        if lui: hop(.06, w - .06, lui + .04, lui + .055, z1 - cao + .02, z1 - cao + 1.0, 'kinh_trong'); hop(.04, w - .04, lui + .02, lui + .075, z1 - cao + 1.0, z1 - cao + 1.05, 'nhom'); [bui_thap(.5 + i * .6, lui + .35, .55, z1 - cao + .02) for i in range(int((w - .6) / .6))]
    hop(.12, w - .12, 0, .12, H, H + .5, to); hop(.12, w - .12, d - .12, d, H, H + .9, to); [hop(q, q + .12, 0, d, H, H + .5, to) for q in (0, w - .12)]; hop(.4, w - .4, d * .5, d * .5 + 3.4, H, H + 2.5, to); hop(.2, w - .2, d * .5 - .5, d * .5 + 3.7, H + 2.5, H + 2.65, 'trang'); [hop(.4 + i * .45, .5 + i * .45, 1.0, d * .5 - .5, H + 2.4, H + 2.52, 'go') for i in range(int((w - .8) / .45) + 1)]; [hop(q, q + .1, 1.0, 1.1, H, H + 2.4, 'nhom') for q in (.4, w - .5)]; [bui_thap(.6 + i * .7, .5, .7, H) for i in range(int((w - 1) / .7) + 1)]
    return H
def biet_thu(w=11, d=13, kieu=0):
    """Biệt thự hai tầng, khối trên lệch khối dưới, mái đua. Gốc góc trái trước."""
    c1, c2 = (('trang', 'da_ong'), ('kem', 'go_dung'))[kieu % 2]; hop(-.4, w + .4, -.4, d + .4, -.1, .4, 'da'); hop(.0, w, .3, d, .4, .5, 'san_go'); hop(0, .2, .3, d, .4, 3.7, c1); hop(w - .2, w, .3, d, .4, 3.7, c1); hop(0, w, d - .2, d, .4, 3.7, c1); hop(0, w * .3, .3, .5, .4, 3.7, c2); _cua(w * .3, w - .2, .5, .45, 3.4, 4); hop(w * .3, w, .4, .6, 3.4, 3.7, c1); _phong_sau(.2, w - .2, .6, .4, 3.6)
    x0, x1 = (-.8, w * .72) if kieu % 2 else (w * .28, w + .8); hop(-.3, w + .3, -.6, d + .1, 3.7, 4.0, 'trang'); [hop(*q, 4.0, 7.2, c1) for q in ((x0, x0 + .2, -1.2, d - 2), (x1 - .2, x1, -1.2, d - 2), (x0, x1, d - 2.2, d - 2))]; _cua(x0 + .2, x1 - .2, -.4, 4.0, 6.9, 4); hop(x0, x1, -.5, -.3, 6.9, 7.2, c1); hop(x0, x1, -1.2, d - 2, 3.72, 4.02, 'trang'); hop(x0 + .1, x1 - .1, -1.13, -1.115, 4.02, 5.0, 'kinh_trong'); hop(x0 - .6, x1 + .6, -1.9, d - 1.6, 7.2, 7.45, 'trang'); hop(x0 - .5, x1 + .5, -1.8, d - 1.7, 7.17, 7.2, 'go'); _phong_sau(x0 + .2, x1 - .2, -.3, 4.0, 7.1)
    [bui_thap((w * .8 if kieu % 2 else 0) + .5 + i * .6, 1.2 + (i % 2) * .7, .8, 4.0) for i in range(int(w * .22 / .6))]
def chung_cu(w=30, d=18, tang=22, cao=3.2, kieu=0):
    """Tháp căn hộ: đế thương mại hai tầng, ban công lượn đổi theo tầng, mái có vườn. Gốc ở tâm."""
    x, y = w / 2, d / 2; hop(-x - 3, x + 3, -y - 3, y + 3, -.1, .3, 'da'); hop(-x - 2.0, x + 2.0, -y - 2.0, y + 2.0, .3, 8.8, 'kinh'); [hop(-x - 2.4, x + 2.4, -y - 2.4, y + 2.4, z, z + .6, 'trang') for z in (4.3, 8.6)]; [hop(q - .3, q + .3, s * (y + 2.05) - .25, s * (y + 2.05) + .25, .3, 8.6, 'go_dung') for q in [-x - 1.7 + i * (w + 3.4) / 8 for i in range(9)] for s in (-1, 1)]; hop(-x - 1.7, x + 1.7, -y - 1.7, y + 1.7, .3, 8.4, 'be'); z = 9.2
    hop(-x + 1.6, x - 1.6, -y + 1.6, y - 1.6, z, z + tang * cao, 'trang')
    for t in range(tang):
        q = z + t * cao; e = 1.35 + .55 * math.sin(t * .42 + kieu); P = muot([(-x - e * .4, -y), (-x * .4, -y - e), (x * .3, -y - e * .3), (x + e * .5, -y - e * .6), (x + e * .3, y * .2), (x + e * .1, y + e * .5), (0, y + e), (-x - e * .6, y + e * .3), (-x - e * .1, 0)], 5); lt(P, q - .16, q + .04, 'trang'); dai([(a * .985, b_ * .98) for a, b_ in P], .06, q + .04, q + 1.05, 'kinh_trong', True); hop(-x + 1.5, x - 1.5, -y + 1.52, y - 1.52, q + .1, q + 2.75, 'kinh'); hop(-x + 1.52, x - 1.52, -y + 1.5, y - 1.5, q + .1, q + 2.75, 'kinh')
        [hop(u - .06, u + .06, s * (y - 1.45) - .08, s * (y - 1.45) + .08, q + .04, q + cao - .16, 'nhom') for u in [-x + 1.8 + i * (w - 3.6) / 10 for i in range(11)] for s in (-1, 1)]; [hop(s * x * (.0 if i else 1) + i * w / 4 - .12, s * x * (.0 if i else 1) + i * w / 4 + .12, *sorted((v * (y - 1.5), v * (y - .2))), q + .04, q + cao - .16, 'trang') for i in (-1, 1) for s in (1,) for v in (-1, 1)]
        if t % 3 == kieu % 3: [bui_thap(u, -y + .35, .9, q + .04) for u in (-x * .5, -x * .44, x * .42, x * .5)]
    H = z + tang * cao; hop(-x + .5, x - .5, -y + .5, y - .5, H - .1, H + .3, 'trang'); hop(-x * .4, x * .4, -y * .4, y * .4, H + .3, H + 4, 'trang'); hop(-x * .55, x * .55, -y * .7, y * .7, H + 4, H + 4.3, 'trang'); [cay_nho_mai(u, s * y * .72, H + .3) for u in (-x * .75, -x * .6, x * .6, x * .75) for s in (-1, 1)]; return H
def cay_nho_mai(x, y, z): dat(tan('mai0', 2.6, 1.1, .35, .7, 91, LA['sang'], so=3000, co_la=.09), x, y, z)

# ---------------- bảng lô
def lo_mau():
    """Bảng lô giả định: bốn dãy phố, một dãy biệt thự."""
    r = random.Random(11); L = []; n = 0
    for k, (y, goc, x0) in enumerate(((-34, 0, -62), (-2, 180, -62), (14, 0, -62), (46, 180, -62))):
        for i in range(12): n += 1; w = 6 if i in (0, 11) else 5; x = x0 + sum(6 if j in (0, 11) else 5 for j in range(i)); L.append(dict(ma_lo=f'{"ABCD"[k]}{i + 1:02d}', loai='nha_pho', x=x + (w if goc else 0), y=y, goc=goc, rong=w, dai=16, tang=4 if i in (0, 11) else 3 + (i % 3 == 1), trang_thai=r.choice(('con', 'con', 'giu_cho', 'da_ban', 'da_ban'))))
    for i in range(6): L.append(dict(ma_lo=f'V{i + 1:02d}', loai='biet_thu', x=20 + i * 15.5, y=50, goc=0, rong=15.5, dai=20, tang=2, trang_thai=r.choice(('con', 'giu_cho', 'da_ban'))))
    for i in range(2): L.append(dict(ma_lo=f'T{i + 1}', loai='chung_cu', x=44 + i * 44, y=-26, goc=0, rong=30, dai=18, tang=(22, 26)[i], trang_thai='con'))
    return L
def doc_lo(tep=None):
    if not tep: return lo_mau()
    with open(tep, encoding='utf-8-sig', newline='') as f: L = list(csv.DictReader(f))
    can = {'ma_lo', 'loai', 'x', 'y', 'goc', 'rong', 'dai', 'tang', 'trang_thai'}; thieu = can - set(L[0] if L else [])
    if thieu: raise SystemExit(f'Bảng lô thiếu cột: {", ".join(sorted(thieu))}')
    for q in L:
        for k in ('x', 'y', 'goc', 'rong', 'dai'): q[k] = float(q[k])
        q['tang'] = int(float(q['tang'])); q['trang_thai'] in TRANG_THAI or print('TRẠNG THÁI LẠ', q['ma_lo'], q['trang_thai'], '- chỉ nhận', ', '.join(TRANG_THAI))
    ma = [q['ma_lo'] for q in L]; len(set(ma)) < len(ma) and print('TRÙNG MÃ LÔ', sorted({m for m in ma if ma.count(m) > 1})); return L
def hinh_lo(q):
    """Bốn góc lô ngoài thực địa."""
    a = math.radians(q['goc']); w, d = q['rong'], q['dai']; O = (-w / 2, -d / 2) if q['loai'] == 'chung_cu' else (0, 0); return [(q['x'] + u * math.cos(a) - v * math.sin(a), q['y'] + u * math.sin(a) + v * math.cos(a)) for u, v in ((O[0], O[1]), (O[0] + w, O[1]), (O[0] + w, O[1] + d), (O[0], O[1] + d))]
def kiem_lo(L):
    """Soát lô chồng nhau (trục tách), trả danh sách cặp lỗi."""
    H = [hinh_lo(q) for q in L]; loi = []
    def tach(A, B_):
        for P in (A, B_):
            for i in range(4):
                nx, ny = P[i][1] - P[i - 1][1], P[i - 1][0] - P[i][0]; l = math.hypot(nx, ny); a = [(x * nx + y * ny) / l for x, y in A]; b_ = [(x * nx + y * ny) / l for x, y in B_]
                if min(a) > max(b_) - .02 or min(b_) > max(a) - .02: return True
        return False
    for i in range(len(L)):
        for j in range(i): tach(H[i], H[j]) or loi.append((L[j]['ma_lo'], L[i]['ma_lo']))
    print('BẢNG LÔ SẠCH' if not loi else f'LÔ CHỒNG NHAU: {loi}', len(L), 'lô,', ', '.join(f'{TRANG_THAI[k][0].lower()} {sum(q["trang_thai"] == k for q in L)}' for k in TRANG_THAI)); return loi
def duong_noi_bo():
    N = [([(-66, -44), (134, -44)], 9), ([(-66, 6), (12, 6)], 8), ([(-66, 78), (134, 78)], 9), ([(6, -44), (6, 78)], 9), ([(-70, -44), (-70, 78)], 9), ([(118, -44), (118, 78)], 9), ([(6, 40), (118, 40)], 8)]
    for P, w in N: dai(P, w + 5, -.3, .0, 'lat')
    for i, (P, w) in enumerate(N): dai(P, w, -.3, .02 + .0004 * i, 'nhua'); (a, b_), (c_, d) = P; L = math.hypot(c_ - a, d - b_); [hop(a + (c_ - a) * (k * 6 + 5) / L - (1.0 if c_ > a else .06), a + (c_ - a) * (k * 6 + 5) / L + (1.0 if c_ > a else .06), b_ + (d - b_) * (k * 6 + 5) / L - (.06 if c_ > a else 1.0), b_ + (d - b_) * (k * 6 + 5) / L + (.06 if c_ > a else 1.0), .02, .03, 'vach') for k in range(int(L / 6))]
def cong_vien():
    """Công viên trung tâm giữa đường x = 6..118, y = 0..36."""
    tham_co([(13, -2), (111, -2), (111, 33), (13, 33)]); ho = muot([(38, 8), (55, 4), (74, 9), (80, 18), (66, 25), (48, 23), (36, 17)]); lt(ho, -.4, .04, 'nuoc'); bo_via(ho, .14, .5, 'da'); k = [(13, 15), (28, 16), (33, 4), (56, 0.5), (80, 5), (86, 18), (70, 29.5), (46, 28), (31, 21), (28, 16)]; loi_di(k, 2.6, 'be'); loi_di([(86, 18), (111, 16)], 2.6, 'be')
    with khung(97, 26, 0, .02): san_bong_ro_3x3()
    with khung(98, 5): khu_tap()
    r = random.Random(5)
    for i in range(46):
        x, y = r.uniform(15, 109), r.uniform(0, 31)
        if trong(ho, x, y) or cach(ho, x, y) < 2 or min(cach([p, q], x, y) for p, q in zip(k, k[1:])) < 2.3 or (x > 84 and y > 17) or (x > 88 and y < 11) or 12 < y < 20: continue
        cay_bong_mat(x, y, r.choice(('xanh', 'bang_lang', 'phuong')), r.uniform(.75, 1.1))
    [khom_hoa(q[0], q[1], 'hong', 1, .05) for i, q in enumerate(ho) if i % 3 == 0 and False]; [ghe_dai_tai(x, y, g) for x, y, g in ((40, 1.7, 0), (68, 1.3, 0), (57, 29.7, 180))]
def ghe_dai_tai(x, y, g):
    with khung(x, y, g): ghe_dai()
def khu_do_thi(du_lieu=None):
    """Khu đô thị mẫu: 48 nhà phố, sáu biệt thự, hai tháp căn hộ, công viên hồ nước. Vị trí lô đọc từ bảng."""
    'gach_xay' in M or M.update(gach_xay=gach_lat('gach_xay', (.42, .155, .075), (.52, .215, .115), (.52, .50, .46), .22, .075, .9, .5)); L = doc_lo(du_lieu); kiem_lo(L); hop(-600, 600, -600, 600, -.9, -.3, 'co'); hop(-80, 128, -54, 88, -.6, -.02, 'co'); duong_noi_bo(); cong_vien()
    for i, q in enumerate(L):
        with cau_kien('nhà', q['ma_lo'], 'Khu đất'), khung(q['x'], q['y'], q['goc']):
            if q['loai'] == 'nha_pho': nha_pho(q['rong'], q['dai'] - 1.2, q['tang'], (i * 5 + i // 7) % 4)
            elif q['loai'] == 'biet_thu':
                with khung(2.2, 5): biet_thu(q['rong'] - 4.6, q['dai'] - 8, i)
                hang_rao_cay((.5, .5), (q['rong'] * .55, .5), .7, 1.1); hop(q['rong'] * .62, q['rong'] - .8, .2, 5, -.1, .05, 'lat')
            else: chung_cu(q['rong'], q['dai'], q['tang'], kieu=i)
    hop(20, 112, -40, -10.5, -.3, .012, 'be'); [hop(60, 72, -20, -13, -.1, .10, 'san_xanh'), hop(60.5, 71.5, -19.5, -13.5, .0, .115, 'nuoc')]
    for a, b_, y in ((-60, 0, -37.8), (-60, 0, .4), (-60, 0, 11.6), (18, 112, -37.6)): [cay_via_he(a + i * 10.0, y, ('xanh', 'bang_lang')[i % 4 == 1]) for i in range(int((b_ - a) / 10) + 1)]
    [cay_via_he(24 + 15.5 * i, 46.0) for i in range(6)]
    for i, (x, y, g) in enumerate(((-50, -46.2, 0), (-22, -41.8, 180), (28, -46.2, 0), (52, -41.8, 180), (84, -46.2, 0), (8.2, -20, 90), (3.8, 26, -90), (-40, 7.9, 180), (-18, 4.1, 0), (40, 38, 0), (76, 42, 180), (115.8, 10, -90))): xe(*XE_CON[i % 8][:1], x, y, g, .03, XE_CON[i % 8][1])
    vung_quanh([(-92, 142, -68, 102)], (30, 10))
    chot(); return dict(may=((-112, -146, 70), (32, 8, 25), 26), troi=lambda: troi_ngay(-128, 42, .35))

# ---------------- sa bàn bán hàng
def sa_ban(du_lieu=None):
    """Sa bàn trắng: khối nhà tô theo tình trạng lô, có mã lô và chú giải. Đổi bảng là đổi màu."""
    L = doc_lo(du_lieu); kiem_lo(L); P = [p for q in L for p in hinh_lo(q)]; x0, x1, y0, y1 = min(p[0] for p in P) - 16, max(p[0] for p in P) + 16, min(p[1] for p in P) - 34, max(p[1] for p in P) + 16
    M.update(sb_nen=vl('sb_nen', (.66, .665, .66), .6), sb_duong=vl('sb_duong', (.80, .80, .795), .6), sb_chu=vl('sb_chu', (.012, .012, .014), .6), sb_nuoc=vl('sb_nuoc', (.12, .36, .52), .1), sb_co=vl('sb_co', (.40, .52, .36), .9), **{'sb_' + k: vl('sb_' + k, q[1], .45) for k, q in TRANG_THAI.items()}); hop(-900, 900, -900, 900, -6, -4, 'sb_nen'); hop(x0, x1, y0, y1, -3, 0, 'sb_nen'); hop(x0 - 1, x1 + 1, y0 - 1, y1 + 1, -4, -3, 'go_sang')
    if not du_lieu:
        for R, w in (([(-66, -44), (134, -44)], 9), ([(-66, 6), (12, 6)], 8), ([(-66, 78), (134, 78)], 9), ([(6, -44), (6, 78)], 9), ([(118, -44), (118, 78)], 9), ([(6, 40), (118, 40)], 8)): dai([(max(x0, min(x1, a)), b_) for a, b_ in R], w, -.2, .15, 'sb_duong')
        lt([(13, -2), (111, -2), (111, 33), (13, 33)], -.1, .3, 'sb_co'); lt(muot([(38, 8), (55, 4), (74, 9), (80, 18), (66, 25), (48, 23), (36, 17)]), 0, .4, 'sb_nuoc'); [dat(tan(f'sbc{i % 2}', 4.2, 1.9, .3, .8, 20 + i % 2, vl('sb_la', (.30, .46, .28), .9) if i < 2 else LA['sang'], so=900, co_la=.35), *p, .3) for i, p in enumerate([(18, 3), (24, 27), (30, 28), (90, 4), (97, 10), (104, 26), (96, 28), (84, 28), (20, 9), (34, 2)])]
    for q in L:
        m = 'sb_' + (q['trang_thai'] if q['trang_thai'] in TRANG_THAI else 'da_ban'); w, d = q['rong'], q['dai']
        with cau_kien('lô', q['ma_lo'], 'Khu đất'), khung(q['x'], q['y'], q['goc']):
            if q['loai'] == 'chung_cu': [hop(-w / 2, w / 2, -d / 2, d / 2, .1 + t * 3.2, 3.0 + t * 3.2, m) for t in range(q['tang'])]; h, cx, cy = q['tang'] * 3.2, 0, 0
            else: e = .22; hop(.1, w - .1, .1, d - .1, 0, .5, m); a = (e, w - e, 1.0, d - 1.2) if q['loai'] == 'nha_pho' else (2.4, w - 2.4, 5, d - 3); [hop(*a, .5 + t * 3.3, 3.62 + t * 3.3, m) for t in range(q['tang'])]; h, cx, cy = q['tang'] * 3.3 + .4, w / 2, d / 2
        c_ = 3.3 if q['loai'] == 'nha_pho' else 3.4 if q['loai'] == 'biet_thu' else 7; g = math.radians(q['goc']); X, Y = q['x'] + cx * math.cos(g) - cy * math.sin(g), q['y'] + cx * math.sin(g) + cy * math.cos(g); o = chu(q['ma_lo'], 0, 0, 0, c_, 'nhe' if q['trang_thai'] != 'giu_cho' else 'sb_chu', .01); o.matrix_world = Matrix.Translation((X, Y, h + .06)) @ (Matrix.Rotation(PI / 2, 4, 'Z') if q['loai'] == 'nha_pho' else Matrix.Identity(4))
    def nam(t, x, y, co, m='sb_chu', canh='LEFT'): o = chu(t, 0, 0, 0, co, m, .01, canh=canh); o.matrix_world = Matrix.Translation((x, y, .12))
    y = y0 + 9; nam('SA BÀN MẪU', x0 + 6, y + 2.6, 8); nam('Số liệu giả định', x0 + 6, y - 4.2, 3.6); x = x0 + 70
    for k, (ten, _) in TRANG_THAI.items(): n = sum(q['trang_thai'] == k for q in L); hop(x, x + 6, y - 3, y + 3, 0, 1.6, 'sb_' + k); nam(ten, x + 8, y + 1.5, 4.2); nam(f'{n} lô', x + 8, y - 3.0, 3.6); x += 46
    chot(); cx = (x0 + x1) / 2; W = x1 - x0; return dict(may=((cx, y0 - W * .34, W * 1.12), (cx, (y0 + y1) / 2 - 9, 0), 36), troi=lambda: (_troi_phong(), None))
def _troi_phong(): K_.noi_that(-125, 50, -.1); K_._troi((.82, .85, .9), (.72, .78, .88), .85, (.85, .87, .9)); [setattr(l.data, 'angle', .12) or setattr(l.data, 'energy', 2.6) for l in K_.sc.objects if l.type == 'LIGHT' and l.data.type == 'SUN']; K_.sc['bang_mau'] = 'Standard'; K_.sc.view_settings.look = 'None'; K_.sc.view_settings.exposure = -.75

# ---------------- căn hộ
def can_ho(cat=2.2):
    """Căn hộ mẫu 9,4 x 8,0 m: khách bếp thông ban công, hai phòng ngủ, phòng làm việc, hai vệ sinh. Cắt mái để xem mặt bằng."""
    M['kinh_phun'] = vl('kinh_phun', (.62, .74, .74), .35); M['gach_wc'] = gach_lat('gach_wc', (.40, .47, .46), (.46, .53, .52), (.75, .75, .72), .30, .30, .25); W, D, h = 9.4, 8.0, cat; hop(-40, 50, -40, 50, -.5, -.3, 'nhe'); 
    with cau_kien('sàn', 'Sàn căn hộ và ban công'): hop(-.2, W + .2, -1.7, D + .2, -.3, -.02, 'trang')
    san = lambda x0, x1, y0, y1, m: hop(x0, x1, y0, y1, -.03, 0, m); san(0, W, 0, D, 'san_go'); hop(0, 2.0, 4.45, 6.35, .0, .008, 'gach_wc'); hop(7.4, W, 4.45, 6.35, .0, .008, 'gach_wc'); san(3.1, 6.3, -1.5, 0, 'san')
    def tg(x0, x1, y0, y1, lo=()):      # tường có lỗ cửa: lo = [(từ, đến, z0, z1, kiểu)]
        doc_ = (y1 - y0) > (x1 - x0); a, b_ = (y0, y1) if doc_ else (x0, x1); P = lambda u, v, z0, z1, m: hop(x0, x1, u, v, z0, z1, m) if doc_ else hop(u, v, y0, y1, z0, z1, m); q = a
        for u, v, z0, z1, k in sorted(lo): P(q, u, 0, h, 'tuong'); z0 > 0 and P(u, v, 0, z0, 'tuong'); z1 < h and P(u, v, z1, h, 'tuong'); q = v; _khuon(x0, x1, y0, y1, u, v, z0, min(z1, h), k, doc_)
        P(q, b_, 0, h, 'tuong'); hop(x0, x1, y0, y1, h, h + .012, 'xam')
    def _khuon(x0, x1, y0, y1, u, v, z0, z1, k, doc_):
        P = (lambda a, b_, c0, c1, z0, z1, m: hop(c0, c1, a, b_, z0, z1, m)) if doc_ else (lambda a, b_, c0, c1, z0, z1, m: hop(a, b_, c0, c1, z0, z1, m)); c0, c1 = (x0, x1) if doc_ else (y0, y1); cm = (c0 + c1) / 2; m = 'nhom' if k == 'kinh' else 'go'
        [P(a, a + .05, c0 - .01, c1 + .01, z0, z1, m) for a in (u, v - .05)]; P(u, v, c0 - .01, c1 + .01, z1 - .05, z1, m)
        if k == 'kinh': P(u, v, c0 - .01, c1 + .01, z0, z0 + .05, m); P(u + .05, v - .05, cm - .005, cm + .005, z0 + .05, z1 - .05, 'kinh_trong'); P((u + v) / 2 - .025, (u + v) / 2 + .025, cm - .03, cm + .03, z0, z1, m)
    dem = [0]
    def tuong_(*a):
        dem[0] += 1
        with cau_kien('tường', f'T{dem[0]:02d}'): tg(*a)
    # tường bao và vách
    tuong_(-.2, W + .2, D, D + .2, [(3.35, 4.35, 0, 2.2, 'go')]); tuong_(-.2, W + .2, -.2, 0, [(.6, 2.5, .9, 2.4, 'kinh'), (3.4, 6.0, 0, 2.4, 'kinh'), (6.9, 8.8, .9, 2.4, 'kinh')]); tuong_(-.2, 0, 0, D, [(6.7, 7.7, .9, 2.4, 'kinh')]); tuong_(W, W + .2, 0, D, [(6.75, 7.65, .9, 2.4, 'kinh')])
    tuong_(3.0, 3.1, 0, 4.35, [(3.35, 4.2, 0, 2.2, 'go')]); tuong_(6.3, 6.4, 0, 4.35, [(3.35, 4.2, 0, 2.2, 'go')]); tuong_(0, 3.0, 4.35, 4.45); tuong_(6.4, W, 4.35, 4.45, [(8.4, 9.15, 0, 2.2, 'go')]); tuong_(2.0, 2.1, 4.45, 6.35, [(5.0, 5.75, 0, 2.2, 'go')]); tuong_(0, 3.0, 6.35, 6.45); tuong_(2.9, 3.0, 6.45, D, [(6.6, 7.4, 0, 2.2, 'go')]); tuong_(7.3, 7.4, 4.45, 6.35); tuong_(6.4, W, 6.35, 6.45); tuong_(6.3, 6.4, 6.45, D, [(6.6, 7.4, 0, 2.2, 'go')])
    # ban công
    hop(3.1, 6.3, -1.5, -1.47, .05, 1.1, 'kinh_trong'); [hop(a, a + .03, -1.5, 0, .05, 1.1, 'kinh_trong') for a in (3.1, 6.27)]; hop(3.08, 6.32, -1.53, -1.45, 1.1, 1.15, 'nhom'); do('ban_tron', 4.7, -.85, 0, 0, .8); do('ghe', 4.05, -.85, 90); do('ghe', 5.35, -.85, -90); cay_chau(3.4, -1.2, 1.1); cay_chau(6.0, -1.2, .9)
    # khách, ăn, bếp
    hop(3.5, 5.7, .55, 2.65, 0, .012, 'vai_trang'); do('sofa', 3.62, 1.65, -90); do('ban_tra', 4.55, 1.65); do('ghe_thu_gian', 5.35, .75, 35); hop(6.0, 6.3, .7, 2.6, .28, .52, 'go_sang'); hop(6.24, 6.3, .95, 2.4, .85, 1.68, 'den_nhua'); cay_chau(3.4, .32, 1.3); do('sach_mo', 4.45, 1.6, 20, .40)
    do('ban_hoc', 4.6, 3.75, 0, 0); hop(3.95, 5.25, 3.40, 4.10, .72, .75, 'go_sang'); [do('ghe_nem', 4.6 + s * .33, 3.75 + v * .62, 0 if v < 0 else 180) for s in (-1, 1) for v in (-1, 1)]; [do('tach', 4.6 + s * .33, 3.75 + v * .15, 0, .75) for s in (-1, 1) for v in (-1, 1)]
    hop(6.40, 7.28, 4.5, 6.3, 0, .02, 'san')
    hop(4.60, 6.28, 7.38, 7.98, .08, .86, 'go_sang'); hop(4.58, 6.29, 7.36, 7.99, .86, .90, 'da_sang'); hop(4.62, 6.26, 7.44, 7.98, 0, .08, 'den_nhua'); hop(4.75, 5.35, 7.50, 7.90, .90, .905, 'den_nhua'); hop(5.62, 6.12, 7.50, 7.88, .895, .904, 'inox'); [vanh((4.9 + i * .30, 7.7), .07, .085, .905, .907, 'xam') for i in (0, 1)]; hop(4.60, 5.45, 7.64, 7.98, 1.5, 2.2, 'nhe'); hop(5.50, 6.28, 7.64, 7.98, 1.5, 2.2, 'nhe'); hop(6.42, 7.10, 4.5, 5.18, .02, 1.85, 'xam'); hop(6.41, 6.42, 4.95, 4.98, .5, 1.3, 'inox')
    hop(6.42, 7.02, 5.25, 6.28, .08, .86, 'go_sang'); hop(6.40, 7.04, 5.24, 6.30, .86, .90, 'da_sang')
    hop(3.15, 3.27, 5.1, 6.2, .3, .34, 'go_sang'); do('tu_thap', 3.22 + .12, 5.35, 90, 0, (.8, .7, 1)); cay_nho(3.33, 5.0, .85, 1.1)
    # ngủ chính, ngủ phụ
    hop(6.9, 9.0, .5, 2.6, 0, .012, 'vai_xam'); do('giuong_doi', 8.32, 1.9, -90); [do('tap', 9.12, 1.9 + s * 1.12, -90) for s in (-1, 1)]; do('tu_ao', 7.3, 4.03, 180, 0, (1.0, 1, 1)); rem(6.7, 6.95, .12, .02, 2.55); rem(8.75, 9.0, .12, .02, 2.55); do('ghe_thu_gian', 6.85, .55, 40, 0, .85)
    do('giuong_doi', 1.05, 2.0, 90, 0, (.9, 1, 1)); [do('tap', .28, 2.0 + s * 1.05, 90) for s in (-1, 1)]; do('tu_ao', 1.0, 4.03, 180, 0, (1.0, 1, 1)); rem(.4, .65, .12, .02, 2.55); rem(2.45, 2.7, .12, .02, 2.55)
    # làm việc hai góc sau
    do('ban_lam_viec', .85, 7.58, 0); do('ghe_xoay', .85, 6.88, 180) ; do('ke_sach', 2.36, 7.80, 180, 0, (.7, .9, .85)); do('giuong_don', 8.35, 7.42, -90, 0, (.9, .95, 1)); do('tap', 9.1, 6.72, -90); do('ke_thap', 6.84, 7.80, 180, 0, (.62, 1, 1))
    # vệ sinh
    do('chau_rua', .5, 4.46, 0); do('bon_cau', 1.45, 4.82, 0); hop(.02, 1.0, 5.5, 5.52, 0, 2.0, 'kinh_phun'); hop(.4, .6, 5.7, 6.2, .001, .01, 'inox'); do('chau_rua', 7.95, 6.34, 180); do('bon_cau', 7.78, 4.82, 0); hop(8.42, 9.38, 5.42, 5.44, 0, 2.0, 'kinh_phun')
    chot(); nguoi('j', 5.45, 5.6, 200)
    def troi_(): _troi_phong(); [setattr(l.data, 'angle', .06) for l in K_.sc.objects if l.type == 'LIGHT']; den_mat(4.7, 3.5, 9, 9, 8, 500, mau_=(1, .95, .88))
    return dict(may=((4.7, -6.4, 26.5), (4.7, 3.35, 0), 55), troi=troi_, ty_le=(16, 10))
CANH = dict(khu_do_thi=khu_do_thi, sa_ban=sa_ban, can_ho=can_ho)
