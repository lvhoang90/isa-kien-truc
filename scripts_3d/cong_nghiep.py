# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Ngành công nghiệp: nhà khung thép tiền chế, kho kệ pallet, dây chuyền lắp ráp, điện mặt trời áp mái.
Cảnh: nha_xuong (ngoài trời), kho_hang, day_chuyen (trong nhà). Kích thước là cỡ thông dụng, tiết diện thép chưa qua tính toán kết cấu."""
from nen3d import *
from canh_quan import *
from ngoai_that import *
from noi_that import do, man_hinh
from xep_nguoi import *
from xe_may import *
import nen3d as K_

# ---------------- nhà khung thép
def nha_thep(L=60, W=30, H=8.5, buoc=7.5, doc=.10, vach='ton_trang', mai='ton_xam', bo=(), lay_sang=True, cua_nhap=(), cua_di=(), tuong_xay=1.1):
    """Nhà khung zamil: dài L theo x, nhịp W theo y, nóc giữa nhịp. bo: tập mặt bỏ trống trong {'truoc','sau','trai','phai','mai'}.
    cua_nhap: tâm x các cửa dock trên mặt trước (y = 0); cua_di: tâm x cửa xe chạy suốt."""
    n = round(L / buoc); buoc = L / n; zn = H + W / 2 * doc; nua = W / 2; zm = lambda y: H + (nua - abs(y - nua)) * doc
    with cau_kien('nền', 'Nền bê tông 200', ngay=30): hop(0, L, 0, W, -.20, 0, 'epoxy')
    for i in range(n + 1):
        x = i * buoc
        for j, y in enumerate((.35, W - .35)):
            with cau_kien('móng', f'M{i + 1}{"AB"[j]}', ngay=15): hop(x - .8, x + .8, y - .8, y + .8, -1.5, -.9, 'be_tong'); hop(x - .25, x + .25, y - .3, y + .3, -.9, .02, 'be_tong')
            with cau_kien('cột', f'C{i + 1}{"AB"[j]}', ngay=45): thep_i((x, y, .02), (x, y, zm(y) - .5), .50, .22, 'thep_do')
        with cau_kien('kèo', f'K{i + 1}', ngay=50):
            for s in (0, 1): a, z0 = (.12, W - .12)[s], zm(.12); thep_i((x, a, z0 - .42), (x, nua, zn - .42), .62, .22, 'thep_do')
    m = max(2, round(nua / 1.5)); P = [(nua * k / m, H + nua * k / m * doc) for k in range(m + 1)]; Y = [y for y, _ in P] + [W - y for y, _ in P[-2::-1]]
    with cau_kien('xà gồ', 'Xà gồ mái C200', ngay=55): [hop(0, L, y - .035, y + .035, zm(y) - .115, zm(y) + .085, 'ma_kem') for y in Y]
    with cau_kien('giằng', 'Giằng mái, giằng cột', ngay=55):
        for i in (0, n - 1): x0, x1 = i * buoc, (i + 1) * buoc; [(thanh((x0, y, .3), (x1, y, H - .8), .025, .025, 'ma_kem', 8), thanh((x1, y, .3), (x0, y, H - .8), .025, .025, 'ma_kem', 8)) for y in (.35, W - .35)]
    if 'mai' not in bo:
        with cau_kien('mái', 'Tôn mái', ngay=70):
            e = .45
            for s in (-1, 1):
                a, z0 = nua - s * (nua + e), H - e * doc
                for k in range(n):      # mỗi bước khung một dải lấy sáng ở giữa
                    xa, xb = k * buoc - (e if k == 0 else 0), (k + 1) * buoc + (e if k == n - 1 else 0); D = [(xa, xb, mai)] if not lay_sang else [(xa, (xa + xb) / 2 - .5, mai), ((xa + xb) / 2 - .5, (xa + xb) / 2 + .5, 'mang'), ((xa + xb) / 2 + .5, xb, mai)]
                    for x0, x1, mm in D: Q = [(x0, a, z0), (x1, a, z0), (x1, nua, zn), (x0, nua, zn)]; Q = Q if s > 0 else Q[::-1]; khoi([(x, y, z + .09) for x, y, z in Q] + [(x, y, z + .12) for x, y, z in Q], [(3, 2, 1, 0), (4, 5, 6, 7)] + [(i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4)], mm)
            khoi([(x, y, z) for x in (-e, L + e) for y, z in ((nua - .5, zn - .02 + .1), (nua + .5, zn - .02 + .1), (nua, zn + .16))], [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], mai)
    def vach_x(y0, y1, ten, lo):
        X = sorted({0, L, *[q for a, b_, _ in lo for q in (a, b_)]})
        with cau_kien('vách', ten, ngay=80):
            for a, b_ in zip(X, X[1:]):
                h = next((h for u, w, h in lo if u <= a and b_ <= w), 0)
                if h: hop(a, b_, y0, y1, h, H - .02, vach); continue
                hop(a, b_, y0, y1, 0, tuong_xay, 'be_tong_sang'); hop(a, b_, y0 + .06, y1 - .06, tuong_xay, H - 1.6, vach); hop(a, b_, y0 + .08, y1 - .08, H - 1.6, H - .7, 'mang'); hop(a, b_, y0 + .06, y1 - .06, H - .7, H - .02, vach)
    lo = [(x - 1.5, x + 1.5, 3.2) for x in cua_nhap] + [(x - 2.4, x + 2.4, 5.0) for x in cua_di]
    'truoc' in bo or vach_x(-.10, .10, 'Vách mặt trước', lo); 'sau' in bo or vach_x(W - .10, W + .10, 'Vách mặt sau', [])
    for k, x in (('trai', 0), ('phai', L)):
        if k in bo: continue
        with cau_kien('vách', 'Vách hồi ' + k, ngay=80):
            a, b_ = (x - .10, x + .10); hop(a, b_, 0, W, 0, tuong_xay, 'be_tong_sang'); a, b_ = a + .04, b_ - .04; khoi([(q, y, z) for q in (a, b_) for y, z in ((0, tuong_xay), (W, tuong_xay), (W, H), (nua, zn), (0, H))], [(4, 3, 2, 1, 0), (5, 6, 7, 8, 9)] + [(i, (i + 1) % 5, (i + 1) % 5 + 5, i + 5) for i in range(5)], vach)
    for x in cua_nhap:
        with cau_kien('cửa', 'Cửa dock 3,0 x 3,2', ngay=90): [hop(x - 1.5, x + 1.5, -.02, .03, z, z + .515, 'ton_xam') for z in [k * .53 for k in range(6)]]; [hop(x + s * 1.5 - .06, x + s * 1.5 + .06, -.13, .13, 0, 3.25, 'son_vang') for s in (-1, 1)]; hop(x - 1.56, x + 1.56, -.13, .13, 3.2, 3.32, 'son_vang')
    for x in cua_di:
        with cau_kien('cửa', 'Cửa cuốn 4,8 x 5,0', ngay=90): hop(x - 2.4, x + 2.4, -.02, .02, 3.4, 5.0, 'ton_xam'); [hop(x + s * 2.4 - .08, x + s * 2.4 + .08, -.14, .14, 0, 5.1, 'son_vang') for s in (-1, 1)]
    return dict(H=H, zn=zn, zm=zm, buoc=buoc)
def mat_troi(L, W, k, x0=2, x1=None, rieng=.9):
    """Tấm pin áp mái theo dốc, chừa lối đi giữa nhà và dải lấy sáng."""
    x1 = x1 or L - 2; n = 0; nua = W / 2; e = .30
    with cau_kien('điện mặt trời', 'Tấm pin 1,13 x 2,28', ngay=100):
        x = x0
        while x + 1.13 < x1:
            t = (x + .56) % k['buoc'] - k['buoc'] / 2
            if abs(t) > 1.15:
                for s in (-1, 1):
                    for j in range(int((nua - 1.6) / 2.32)):
                        a, b_ = .8 + j * 2.32, .8 + j * 2.32 + 2.28; Q = [(x, a), (x + 1.13, a), (x + 1.13, b_), (x, b_)]; Q = [(u, w if s < 0 else W - w, k['zm'](w) + .22) for u, w in Q]; Q = Q if s < 0 else Q[::-1]; khoi([(u, w, z) for u, w, z in Q] + [(u, w, z + .035) for u, w, z in Q], [(3, 2, 1, 0), (4, 5, 6, 7)] + [(i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4)], 'pin'); n += 1
                        for w in (a + .5, b_ - .5): y = w if s < 0 else W - w; hop(x + .1, x + 1.03, y - .02, y + .02, k['zm'](w) + .10, k['zm'](w) + .23, 'ma_kem')
            x += 1.16
    return n

# ---------------- kho
def _pallet(): return [b('may', -.6, .6, -.5 + i * .182, -.5 + i * .182 + .09, .125, .145, .002) for i in range(6)] + [b('may', x - .05, x + .05, -.5, .5, .10, .125, .002) for x in (-.55, 0, .55)] + [b('may', x - .05, x + .05, y - .05, y + .05, .02, .10, .002) for x in (-.55, 0, .55) for y in (-.45, 0, .45)] + [b('may', -.6, .6, y - .05, y + .05, 0, .02, .002) for y in (-.45, 0, .45)]
def _hang(i):
    z = .145; q = _pallet()
    if i == 0: return q + [b('thung', -.59 + a * .395, -.59 + a * .395 + .385, -.48 + s * .485, -.48 + s * .485 + .475, z + k * .30, z + k * .30 + .295, .006) for a in range(3) for s in range(2) for k in range(4)] + [b('giay', -.59 + a * .395 + .12, -.59 + a * .395 + .27, -.484, -.47, z + k * .30 + .09, z + k * .30 + .19, .001) for a in range(3) for k in range(4)]
    if i == 1: return q + [b('mang', -.585, .585, -.485, .485, z, z + 1.12, .035), b('giay', -.12, .14, -.49, -.48, .75, .95, .001)]
    if i == 2: return q + [c('son_xanh', x, y, .27, z, z + .86) for x in (-.29, .29) for y in (-.225, .225)] + [c('den_nhua', x, y, .275, z + h, z + h + .02) for x in (-.29, .29) for y in (-.225, .225) for h in (.28, .56, .85)]
    if i == 3: return q + [b(['b1', 'b2', 'b3'][(a + k) % 3], -.58 + a * .59, -.58 + a * .59 + .57, -.48 + s * .485, -.48 + s * .485 + .475, z + k * .34, z + k * .34 + .33, .012) for a in range(2) for s in range(2) for k in range(3)] + [b('den_nhua', -.42 + a * .59, -.26 + a * .59, -.487, -.47, z + k * .34 + .22, z + k * .34 + .26, .004) for a in range(2) for k in range(3)]
    return q + [b('thung', -.58, .58, -.48, .48, z, z + .55, .01), b('thung', -.50, .30, -.45, .35, z + .55, z + .95, .008), b('giay', -.3, -.05, -.487, -.47, z + .2, z + .4, .001)]
def pallet(x, y, z=0, goc=0, i=None): i = K_.rn.randrange(5) if i is None else i; return dat(mau(f'pallet{i}', _hang(i) if f'pallet{i}' not in K_._MAU else []), x, y, z, goc + (180 if K_.rn.random() < .5 and i != 0 else 0))
def pallet_khong(x, y, n=8, goc=0): return [dat(mau('pallet_k', _pallet() if 'pallet_k' not in K_._MAU else []), x, y, k * .145, goc + K_.rn.uniform(-2, 2)) for k in range(n)]
def ke_pallet(x0, y0, nhip=8, tang=4, cao=1.75, sau=1.0, day=.9, hai_mat=False):
    """Hàng kệ chạy theo x: khoang 2,7 m chứa hai pallet 1,2 m; tang tầng kể cả sàn. y0 là mép trước, day là tỷ lệ lấp đầy."""
    H = tang * cao + .3; B = 2.7; cot = .10
    with cau_kien('kệ', f'Kệ {nhip} khoang {tang} tầng'):
        for i in range(nhip + 1):
            x = x0 + i * (B + cot); [hop(x - cot / 2, x + cot / 2, y - .035, y + .035, 0, H, 'son_xanh') for y in (y0 + .04, y0 + sau - .04)]; [hop(x - .09, x + .09, y - .07, y + .07, 0, .012, 'ma_kem') for y in (y0 + .04, y0 + sau - .04)]
            z = .25; s = 0
            while z + .9 < H: thanh((x, y0 + (.05 if s % 2 else sau - .05), z), (x, y0 + (sau - .05 if s % 2 else .05), z + .9), .035, .035, 'ma_kem'); z += .9; s += 1
            hop(x - .08, x + .08, y0 - .10, y0 - .03, 0, .42, 'son_vang')
        for t in range(1, tang): [hop(x0 + i * (B + cot) + cot / 2, x0 + (i + 1) * (B + cot) - cot / 2, y - .025, y + .025, t * cao - .12, t * cao, 'son_cam') for i in range(nhip) for y in (y0 + .04, y0 + sau - .04)]
    n = 0
    for i in range(nhip):
        for t in range(tang):
            for k in (0, 1):
                if K_.rn.random() < day: pallet(x0 + i * (B + cot) + cot / 2 + .06 + .62 + k * 1.33, y0 + sau / 2, t * cao + (.001 if t else 0)); n += 1
    return n
def vach_nen(x0, x1, y0, y1, m='vach_vang', w=.10): hop(x0, x1, y0, y0 + w, 0, .004, m); hop(x0, x1, y1 - w, y1, 0, .004, m); hop(x0, x0 + w, y0, y1, 0, .004, m); hop(x1 - w, x1, y0, y1, 0, .004, m)
def den_xuong(xs, ys, z, manh=420, mai=None):
    """mai = (cao diềm, bề rộng nhà, độ dốc): kéo ty treo lên tới xà gồ."""
    q = [c('den_nhua', 0, 0, .19, -.10, 0), c('den_trang', 0, 0, .165, -.118, -.099), c('den_nhua', 0, 0, .06, 0, .14), c('ma_kem', 0, 0, .006, .12, .9)]
    for x in xs:
        for y in ys: dat(mau('den_xuong', q), x, y, z)
    mai and [thanh((x, y, z + .8), (x, y, mai[0] + min(y, mai[1] - y) * mai[2] + .05), .012, .012, 'ma_kem', 6) for x in xs for y in ys]
    den_mat(sum(xs) / len(xs), sum(ys) / len(ys), z - .2, max(xs) - min(xs) + 4, max(ys) - min(ys) + 3, manh * len(xs) * len(ys) / 6, mau_=(1, .97, .93))
def kho_hang():
    """Kho 48 x 24 m thông thủy 9 m, nhìn dọc lối xe nâng. Trả về góc máy."""
    L, W = 48, 24; k = nha_thep(L, W, 9.2, 8, bo={'trai'}); n = 0
    for y0 in (1.0, 5.1, 6.3, 10.4, 11.6, 15.7, 16.9, 21.0): n += ke_pallet(6, y0, 13, 4)
    for y in (2.0, 7.3, 12.6, 17.9): vach_nen(5.4, 43, y + .28, y + 2.82)
    den_xuong([4, 12, 20, 28, 36, 44], [3.55, 8.85, 14.15, 19.45], 8.0, 700, (9.2, W, .10))
    xe('nang', 13.2, 8.9, 0); pallet(14.65, 8.9, 0, 90, 0); pallet_khong(4.3, 5.7, 7, 90); pallet(4.2, 11.6, 0, 90, 1); pallet(3.0, 12.4, 0, 90, 3)
    man_hinh(47.8, 8.9, 5.2, 2.4, ('KHO MẪU', f'{n} vị trí hàng'), 90) if False else None
    chot(); nguoi('cn1', 7.9, 8.1, nhin=(12, 8.9)); nguoi('ks1', 4.6, 9.6, 70); nguoi('cn2', 5.4, 10.2, nhin=(4.6, 9.6))
    return dict(may=((.8, 10.2, 1.75), (14, 8.4, 2.35), 21), troi=lambda: noi_that(-150, 40, .55), so=n)

# ---------------- dây chuyền
def _robot(m='son_cam'):
    return [c('den_nhua', 0, 0, .34, 0, .06), c(m, 0, 0, .26, .06, .38), c('den_nhua', 0, 0, .27, .38, .42), b(m, -.24, .24, -.19, .19, .42, .86, .07), c('den_nhua', 0, 0, .15, .78 - .27, .78 + .27, PI / 2), tt(m, (0, 0, .78), (-.28, 0, 1.78), .20, .24), c(m, -.28, 0, .17, 1.78 - .20, 1.78 + .20, PI / 2), c('den_nhua', -.28, 0, .12, 1.78 - .225, 1.78 + .225, PI / 2), tt(m, (-.42, 0, 1.88), (.72, 0, 1.70), .20, .20), c('den_nhua', .72, 0, .10, 1.70 - .12, 1.70 + .12, PI / 2), tt(m, (.72, 0, 1.70), (.84, 0, 1.40), .12, .12), c('mam', .855, 0, .055, 1.27, 1.42), b('den_nhua', .755, .955, -.09, .09, 1.23, 1.27, .008), *[b('mam', .855 + s * .075 - .012, .855 + s * .075 + .012, -.03, .03, 1.115, 1.235, .003) for s in (-1, 1)], tt('den_nhua', (-.12, .12, .9), (-.40, .13, 1.75), .035, 0, 8), tt('den_nhua', (-.40, .12, 1.95), (.66, .11, 1.80), .03, 0, 8)]
def robot(x, y, goc=0, m='son_cam', z=0): return dat(mau('robot_' + m, _robot(m) if 'robot_' + m not in K_._MAU else []), x, y, z, goc)
def bang_tai(x0, x1, y, w=.8, z=.85):
    """Băng tải chạy theo x."""
    hop(x0, x1, y - w / 2 + .05, y + w / 2 - .05, z - .02, z, 'cao_su'); hop(x0 + .1, x1 - .1, y - w / 2 + .05, y + w / 2 - .05, z - .16, z - .13, 'cao_su'); [hop(x0, x1, y + s * w / 2 - .03, y + s * w / 2 + .03, z - .17, z + .03, 'inox') for s in (-1, 1)]
    for x in (x0, x1): thanh((x, y - w / 2 + .03, z - .08), (x, y + w / 2 - .03, z - .08), .16, .16, 'thep_xam', 20)
    n = max(1, round((x1 - x0) / 2)); [(hop(x0 + .3 + (x1 - x0 - .6) * i / n - .03, x0 + .3 + (x1 - x0 - .6) * i / n + .03, y + s * w / 2 - .03, y + s * w / 2 + .03, 0, z - .16, 'inox'), hop(x0 + .3 + (x1 - x0 - .6) * i / n - .06, x0 + .3 + (x1 - x0 - .6) * i / n + .06, y + s * w / 2 - .06, y + s * w / 2 + .06, 0, .012, 'den_nhua')) for i in range(n + 1) for s in (-1, 1)]; [hop(x0 + .3 + (x1 - x0 - .6) * i / n - .02, x0 + .3 + (x1 - x0 - .6) * i / n + .02, y - w / 2, y + w / 2, .30, .34, 'inox') for i in range(n + 1)]
def _may_cnc(): return [b('nhe', -1.5, 1.5, -.95, .95, .12, 2.15, .05), b('den_nhua', -1.4, 1.4, -.88, .9, 0, .13, .01), b('son_xanh', -1.5, 1.5, -.97, -.90, .12, .75, .02), b('kinh_xe', -.95, .35, -.975, -.93, .95, 1.90, .02), b('den_nhua', -.31, -.29, -.99, -.94, .92, 1.93, .003), tt('mam', (-.20, -1.02, 1.1), (-.20, -1.02, 1.7), .03, 0, 10), *[b('mam', -.215, -.185, -1.02, -.96, z, z + .03, .003) for z in (1.12, 1.65)], b('den_nhua', .62, 1.32, -1.06, -.94, 1.02, 1.80, .02), b('man_may', .70, 1.24, -1.065, -1.05, 1.36, 1.74, .004), *[b('trang', .72 + i * .11, .79 + i * .11, -1.07, -1.05, 1.12 + j * .09, 1.17 + j * .09, .004) for i in range(5) for j in range(2)], c('den_nhua', 1.2, .5, .03, 2.15, 2.4), c('den_la', 1.2, .5, .045, 2.4, 2.47), c('son_vang', 1.2, .5, .045, 2.47, 2.54), c('den_hau', 1.2, .5, .045, 2.54, 2.61)]
def may_cnc(x, y, goc=0):
    'man_may' in M or M.update(man_may=phat('man_may', (.05, .35, .55), 1.2), den_la=phat('den_la', (.05, .8, .2), 2)); return dat(mau('cnc', _may_cnc() if 'cnc' not in K_._MAU else []), x, y, 0, goc)
def hang_rao_luoi(P, h=2.0):
    """Rào an toàn quanh robot: khung vàng, nan đen."""
    for (x0, y0), (x1, y1) in zip(P, P[1:]):
        L = math.hypot(x1 - x0, y1 - y0); n = max(1, round(L / 1.5)); g = math.degrees(math.atan2(y1 - y0, x1 - x0))
        with khung(x0, y0, g): [hop(L * i / n - .03, L * i / n + .03, -.03, .03, 0, h, 'son_vang') for i in range(n + 1)]; [hop(0, L, -.012, .012, z, z + .025, 'den_nhua') for z in (.15, h * .5, h - .05)]; [hop(L * i / (n * 12), L * i / (n * 12) + .008, -.004, .004, .15, h - .03, 'den_nhua') for i in range(n * 12)]
def day_chuyen():
    """Xưởng lắp ráp 40 x 20 m: một băng tải chính, bốn robot, hàng máy CNC."""
    L, W = 40, 20; nha_thep(L, W, 7.5, 8, bo={'trai'}, mai='ton_trang'); vat_ = lambda x, k=0: dat(mau(f'sp{k}', ([b('den_nhua', -.26, .26, -.18, .18, 0, .03, .01), b('nhe', -.22, .22, -.15, .15, .03, .19, .03), b('son_xanh', -.12, .12, -.153, -.14, .08, .13, .005)] if k == 0 else [b('thung', -.24, .24, -.18, .18, 0, .27, .008), b('giay', -.08, .08, -.184, -.17, .09, .19, .001)]) if f'sp{k}' not in K_._MAU else []), x, 9, .851)
    bang_tai(5, 34, 9); [vat_(6.0 + i * 1.12, 0 if i < 15 else 1) for i in range(25)]
    for i, x in enumerate((11.36, 16.96, 22.56, 28.16)): dat(mau('robot_son_cam', _robot() if 'robot_son_cam' not in K_._MAU else []), x, 10.05, 0, -90); hop(x - .45, x + .45, 9.6, 10.5, 0, .004, 'vach_vang')
    hang_rao_luoi([(9.6, 11.6), (30.2, 11.6)]); hang_rao_luoi([(9.6, 11.6), (9.6, 10.1)]); hang_rao_luoi([(30.2, 11.6), (30.2, 10.1)])
    [may_cnc(9 + i * 4.6, 17.6, 0) for i in range(6)]; vach_nen(4, 36, 12.2, 15.6); vach_nen(4, 36, 2.6, 7.4)
    for i in range(6): x = 8 + i * 4.6; [hop(x - 1.0, x + 1.0, 1.0, 1.75, .86, .90, 'go_sang'), *[hop(x + a * .95 - .03, x + a * .95 + .03, y - .03, y + .03, 0, .86, 'inox') for a in (-1, 1) for y in (1.05, 1.70)], hop(x - 1.0, x + 1.0, 1.05, 1.09, 1.5, 1.54, 'inox'), *[hop(x + a * .95 - .02, x + a * .95 + .02, 1.05, 1.09, .90, 1.95, 'inox') for a in (-1, 1)]]; [hop(x - .85 + j * .34, x - .57 + j * .34, 1.0, 1.18, 1.54, 1.70, ('son_xanh', 'son_do', 'son_vang')[(i + j) % 3]) for j in range(5)]
    pallet(35.6, 6.9, 0, 90, 0); pallet(35.6, 10.8, 0, 90, 1); xe('nang', 32.4, 4.6, 0); pallet(33.85, 4.6, 0, 90, 0); den_xuong([4, 12, 20, 28, 36], [4, 9, 14, 18], 6.4, 520, (7.5, 20, .10))
    [hop(2, 38, y - .15, y + .15, 5.6, 5.66, 'ma_kem') for y in (6.0, 12.0)]; [thanh((x, y, 5.66), (x, y, 7.9), .012, .012, 'ma_kem', 6) for x in range(3, 38, 4) for y in (6.0, 12.0)]
    chot(); nguoi('cn1', 13.6, 8.1, 180); nguoi('cn2', 19.8, 8.1, 180); nguoi('ks1', 9.4, 5.2, 100); nguoi('ks2', 10.7, 5.0, nhin=(9.4, 5.2)); nguoi('cn2', 18.2, 16.2, 180)
    return dict(may=((2.2, 4.6, 1.9), (17, 9.6, 1.75), 22), troi=lambda: noi_that(-150, 42, .55))

# ---------------- nhà xưởng ngoài trời
def nha_xuong():
    """Lô 120 x 90 m giả định: xưởng 75 x 36 m có dãy dock, khối văn phòng, bãi container, điện mặt trời áp mái."""
    hop(-400, 400, -400, 400, -.6, -.06, 'co'); hop(-22, 98, -46, 50, -.5, -.02, 'co'); D = 1.2; L, W = 75, 36
    hop(-6, 95, -34, 0, -.4, 0, 'be_tong_sang'); hop(77, 95, 0, 44, -.4, 0, 'be_tong_sang'); hop(-140, 200, -62, -50, -.4, .0, 'nhua'); hop(4, 18, -50.2, -33.8, -.4, .003, 'nhua'); [hop(-140 + i * 9, -136 + i * 9, -56.08, -55.92, 0, .012, 'vach') for i in range(37)]
    cua = [14 + i * 5.2 for i in range(8)]
    hop(0, L, 0, W, -.4, D - .2, 'be_tong')
    with khung(0, 0, 0, D): k = nha_thep(L, W, 9.0, 7.5, cua_nhap=cua, cua_di=(62,)); n = mat_troi(L, W, k); [hop(x - 1.95, x + 1.95, -1.5, -.1, 3.55, 3.66, 'ton_xam') for x in cua]; [thanh((x + s * 1.8, -1.45, 3.6), (x + s * 1.8, -.1, 4.5), .03, .03, 'ma_kem', 8) for x in cua for s in (-1, 1)]
    for x in cua: [hop(x + s * 1.15 - .16, x + s * 1.15 + .16, -.26, .02, .65, 1.15, 'cao_su') for s in (-1, 1)]; [hop(x + s * 1.75 - .05, x + s * 1.75 + .05, -15, -.4, 0, .008, 'vach_vang') for s in (-1, 1)]; chu(str(cua.index(x) + 1), x, -.16, D + 4.6, .9, 'ton_xanh', .02)
    khoi([(59, -9, 0), (65, -9, 0), (65, 0, 0), (59, 0, 0), (59, -.02, D), (65, -.02, D), (65, 0, D), (59, 0, D)], [(3, 2, 1, 0), (0, 1, 5, 4), (4, 5, 6, 7), (1, 2, 6, 5), (3, 0, 4, 7), (2, 3, 7, 6)], 'be_tong')
    # văn phòng 3 tầng phía đầu hồi trái
    with khung(-14, -2):
        for t in range(3):
            z = t * 3.8 + .3; hop(0, 13.4, 0, 22, z - .3, z, 'be_tong_sang'); hop(.12, 13.3, .10, .14, z + .1, z + 3.35, 'kinh'); hop(.10, .14, .1, 21.9, z + .1, z + 3.35, 'kinh'); hop(.4, 13, 21.8, 22, z, z + 3.5, 'trang'); hop(4, 4.1, 4, 18, z, z + 3.4, 'tuong')
            [hop(x - .03, x + .03, .02, .20, z, z + 3.5, 'nhom') for x in [.1 + i * 1.65 for i in range(9)]]; [hop(.02, .20, y - .03, y + .03, z, z + 3.5, 'nhom') for y in [.1 + i * 1.98 for i in range(12)]]; hop(-.7, 13.6, -.8, 22.2, z + 3.42, z + 3.55, 'trang'); [hop(1 + i * 3, 2.6 + i * 3, 1 + j * 5, 1.12 + j * 5, z + 3.25, z + 3.3, 'den_trang') for i in range(4) for j in range(4)]
        hop(-.7, 13.6, -.8, 22.2, 11.3, 12.1, 'trang'); chu('NHÀ MÁY MẪU', 6.4, -.84, 11.72, .62, 'ton_xanh', .05); hop(4.6, 9.2, -3.2, 0, 3.0, 3.2, 'trang'); [hop(x - .1, x + .1, -3.0, -2.8, 0, 3.0, 'nhom') for x in (4.9, 8.9)]
    for i, x in enumerate(cua):
        if i in (1, 4, 6): xe('container', x, -8.0, -90, 0, ('do', 'trang', 'xanh')[i % 3])
    xe('tai', cua[2], -4.1, -90, 0, 'trang'); xe('container', 30, -24.5, 0, 0, 'xanh'); xe('nang', 57, -12, 200); [xe(*XE_CON[i][:1], -4.2 + i * 2.9, -31, 90, 0, XE_CON[i][1]) for i in range(3)]
    for i, (m, y, z) in enumerate((('ton_xanh', 8, 0), ('ton_la', 11, 0), ('son_cam', 14, 0), ('ton_xanh', 20, 0), ('ton_xam', 8, 1), ('ton_la', 14, 1), ('son_do', 11, 1))): thung_ct(84, y, 0, z * 2.59, m); thung_ct(90.6, y + (i % 2) * 6, 0, 0, m) if i < 2 else None
    [hang_rao_cay((x0, -47), (x1, -47), .9, 1.1) for x0, x1 in ((-21, 3), (19, 97))]; [cay_bong_mat(-19.5, -30 + i * 9, 'xanh') for i in range(9)]; [cay_bong_mat(24 + i * 9, -40.5, ('xanh', 'phuong')[i % 3 == 1]) for i in range(8)]; vung_quanh([(-24, 100, -48, 52), (-400, 400, -64, -48)], (38, 0), 4, z=-.6)
    [(tru(x, -36.5, .09, 0, 9, 'ma_kem'), hop(x - .12, x + .12, -36.5, -34.4, 8.9, 9.02, 'nhom')) for x in range(-2, 95, 16) if not 3 < x < 19]
    chot(); nguoi('ks1', 49, -13, 60); nguoi('cn1', 50.2, -13.5, -60); nguoi('cn2', 38, -11, 90)
    return dict(may=((-34, -66, 25), (36, 2, 2.5), 31), troi=lambda: troi_ngay(-125, 42, .55), so=n)
CANH = dict(nha_xuong=nha_xuong, kho_hang=kho_hang, day_chuyen=day_chuyen)
