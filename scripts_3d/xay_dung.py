# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Ngành xây dựng: khung bê tông cốt thép dựng theo tiến độ, cẩu tháp, giàn giáo, lán trại, máy công trình.
Cảnh: cong_truong (truyền --ngay để ra ảnh từng mốc). Tiến độ mẫu là giả định, sửa trong LICH.
Mỗi cấu kiện mang loại, tên, tầng, ngày xong: cùng một mô hình ra ảnh, bảng khối lượng, IFC và ảnh tiến độ."""
from nen3d import *
from canh_quan import *
from xep_nguoi import *
from xe_may import *
import nen3d as K_
LICH = dict(mong=40, moi_tang=16, tuong_cham=32, hoan_thien_cham=64)          # ngày: xong móng, mỗi tầng kết cấu, tường chậm sau sàn, kính chậm sau sàn

# ---------------- khung nhà theo tầng
def khung_nha(nx=6, ny=3, bx=6.0, by=6.5, tang=8, cao=3.6, lich=LICH, cot=.55, dam=.55, san=.16):
    """Nhà khung bê tông: cột, dầm, sàn, lõi thang, tường xây, vách kính. Gốc ở góc trái trước, nền tầng trệt z = 0."""
    W, D = nx * bx, ny * by; xong = lambda t: lich['mong'] + (t + 1) * lich['moi_tang']; ix = nx // 2
    for i in range(nx + 1):
        for j in range(ny + 1):
            with cau_kien('móng', f'M{i + 1}{"ABCDEFG"[j]}', 'Móng', lich['mong']): hop(i * bx - 1.1, i * bx + 1.1, j * by - 1.1, j * by + 1.1, -2.0, -1.2, 'be_tong'); hop(i * bx - cot / 2, i * bx + cot / 2, j * by - cot / 2, j * by + cot / 2, -1.2, -.02, 'be_tong')
    with cau_kien('sàn', 'Nền trệt', 'Tầng 1', lich['mong']): hop(-.4, W + .4, -.4, D + .4, -.25, 0, 'be_tong')
    for t in range(tang):
        z, ten, ng = t * cao, f'Tầng {t + 1}', xong(t)
        for i in range(nx + 1):
            for j in range(ny + 1):
                with cau_kien('cột', f'C{i + 1}{"ABCDEFG"[j]}', ten, ng - 9): hop(i * bx - cot / 2, i * bx + cot / 2, j * by - cot / 2, j * by + cot / 2, z, z + cao - dam, 'be_tong')
        with cau_kien('lõi', 'Lõi thang', ten, ng - 7): x0, x1, y0, y1 = ix * bx + .5, (ix + 1) * bx - .5, by + .5, 2 * by - .5; [hop(*q, z, z + cao - san, 'be_tong') for q in ((x0, x1, y1 - .22, y1), (x0, x0 + .22, y0, y1 - .22), (x1 - .22, x1, y0, y1 - .22), (x0 + .22, x0 + 1.9, y0, y0 + .22), (x1 - 1.9, x1 - .22, y0, y0 + .22))]
        zz = z + cao
        with cau_kien('dầm', 'Dầm dọc', ten, ng): [hop(i * bx + cot / 2 * 0, (i + 1) * bx, j * by - .15, j * by + .15, zz - dam, zz - san, 'be_tong') for i in range(nx) for j in range(ny + 1)]
        with cau_kien('dầm', 'Dầm ngang', ten, ng): [hop(i * bx - .15, i * bx + .15, j * by + .15, (j + 1) * by - .15, zz - dam, zz - san, 'be_tong') for i in range(nx + 1) for j in range(ny)]
        with cau_kien('sàn', 'Sàn', ten, ng): hop(-.4, W + .4, -.4, D + .4, zz - san, zz, 'be_tong')
        for i in range(nx):
            with cau_kien('tường', 'Tường xây sau', ten, ng + lich['tuong_cham']): hop(i * bx + cot / 2, (i + 1) * bx - cot / 2, D - .10, D + .10, z, zz - dam, 'gach_xay')
            with cau_kien('tường', 'Tường lửng trước', ten, ng + lich['tuong_cham']): hop(i * bx + cot / 2, (i + 1) * bx - cot / 2, -.10, .10, z, z + (.0 if t == 0 and i == ix else .9) + .001, 'gach_xay')
            with cau_kien('vách kính', 'Vách kính trước', ten, ng + lich['hoan_thien_cham']): x0, x1 = i * bx - .38, (i + 1) * bx + (.38 if i == nx - 1 else -.38); hop(x0, x1, -.46, -.42, z + .06, zz - .02, 'kinh'); [hop(x - .03, x + .03, -.52, -.40, z, zz, 'nhom') for x in [x0 + (x1 - x0) * k / 4 for k in range(5)]]; [hop(x0, x1, -.52, -.40, q, q + .06, 'nhom') for q in (z, z + .95, zz - .10)]
        for k, x in (('trái', 0), ('phải', W)):
            for j in range(ny):
                with cau_kien('tường', f'Tường hồi {k}', ten, ng + lich['tuong_cham']): hop(x - .10, x + .10, j * by + cot / 2, (j + 1) * by - cot / 2, z, zz - dam, 'gach_xay')
                with cau_kien('sơn trát', f'Hoàn thiện hồi {k}', ten, ng + lich['hoan_thien_cham']): hop(*sorted((x + (-.42 if k == 'trái' else .42), x + (-.12 if k == 'trái' else .12))), j * by - .4, (j + 1) * by + .4, z, zz, 'trang')
    return dict(W=W, D=D, H=tang * cao, xong=xong, tang=tang, cao=cao)
def tien_do(k, ngay): return max(0, min(k['tang'], int((ngay - LICH['mong']) // LICH['moi_tang'])))          # số tầng đã đổ sàn
def thep_cho(k, t, nx=6, ny=3, bx=6.0, by=6.5):
    """Cốt thép chờ của cột trên sàn đang thi công và cốp pha tầng kế."""
    z = t * k['cao']
    for i in range(nx + 1):
        for j in range(ny + 1):
            for a in (-.20, 0, .20):
                for b_ in (-.20, .20): tru(i * bx + a, j * by + b_, .014, z, z + 1.25, 'thep_ri', 6)
            [hop(i * bx - .22, i * bx + .22, j * by + s * .22 - .006, j * by + s * .22 + .006, z + .2 + q * .2, z + .212 + q * .2, 'thep_ri') for q in range(5) for s in (-1, 1)]; [hop(i * bx + s * .22 - .006, i * bx + s * .22 + .006, j * by - .22, j * by + .22, z + .2 + q * .2, z + .212 + q * .2, 'thep_ri') for q in range(5) for s in (-1, 1)]
def cot_chong(k, t, nx=6, ny=3, bx=6.0, by=6.5):
    """Cột chống và ván khuôn dưới sàn vừa đổ."""
    if t < 1: return
    z0, z1 = (t - 1) * k['cao'], t * k['cao'] - .16
    for i in range(nx):
        for j in range(ny):
            if i == nx // 2 and j == 1: continue
            hop(i * bx + .3, (i + 1) * bx - .3, j * by + .3, (j + 1) * by - .3, z1 - .03, z1 - .004, 'van_khuon')
            for a in (.2, .5, .8):
                x = (i + a) * bx; hop(x - .05, x + .05, j * by + .3, (j + 1) * by - .3, z1 - .13, z1 - .03, 'son_vang'); [tru(x, (j + b_) * by, .03, z0, z1 - .13, 'thep_do', 8) for b_ in (.2, .5, .8)]
def gian_giao(L, H, y=0, buoc=1.8, sau=1.0, tang=1.8, luoi=True):
    """Giàn giáo khung chạy theo x, mặt lưới ở phía -y."""
    n = max(1, round(L / buoc)); b_ = L / n; m = max(1, round(H / tang)); [tru(i * b_, y + q, .024, 0, m * tang + 1, 'ma_kem', 8) for i in range(n + 1) for q in (0, sau)]
    for t in range(1, m + 1):
        z = t * tang; hop(0, L, y + .08, y + sau - .08, z - .05, z, 'van_khuon'); [thanh((0, y + q, z + h), (L, y + q, z + h), .04, .04, 'ma_kem', 6) for q in (0, sau) for h in (-.09, .95)]; [thanh((i * b_, y, z - .09), (i * b_, y + sau, z - .09), .04, .04, 'ma_kem', 6) for i in range(n + 1)]
    [thanh((i * b_, y, (t) * tang + .1), ((i + 1) * b_, y, (t + 1) * tang - .1), .03, .03, 'ma_kem', 6) for t in range(m) for i in range(t % 2, n, 2)]
    if luoi: [hop(i * b_ + .02, (i + 1) * b_ - .02, y - .055, y - .05, t * tang + .05, (t + 1) * tang - .02, 'luoi_ht') for i in range(n) for t in range(m)]
def _dan(p, q, w, m, buoc=None, d=.09, tam=False):
    """Cột, cần dạng dàn không gian vuông cạnh w (tam: tiết diện tam giác)."""
    p, q = Vector(p), Vector(q); L = (q - p).length; u = (q - p).normalized(); x = u.cross(Vector((0, 0, 1))); x = x.normalized() if x.length > .01 else Vector((1, 0, 0)); y = x.cross(u); n = max(1, round(L / (buoc or w))); C = [x * -w / 2 + y * -w / 2, x * w / 2 + y * -w / 2, x * w / 2 + y * w / 2, x * -w / 2 + y * w / 2] if not tam else [x * -w / 2 + y * -w * .35, x * w / 2 + y * -w * .35, y * w * .65]
    [thanh(p + c_, q + c_, d, d, m) for c_ in C]
    for i in range(n):
        a, b_ = p + u * L * i / n, p + u * L * (i + 1) / n
        for j in range(len(C)): c0, c1 = C[j], C[(j + 1) % len(C)]; c0, c1 = (c0, c1) if i % 2 else (c1, c0); thanh(a + c0, b_ + c1, d * .55, d * .55, m); thanh(a + C[j], a + C[(j + 1) % len(C)], d * .5, d * .5, m)
def cau_thap(x, y, cao=42, can=38, doi=12, goc=25, moc=(26, 14), m='son_vang'):
    """Cẩu tháp đầu bằng có chóp. moc = (tầm xe con, chiều dài cáp)."""
    with khung(x, y):
        hop(-2.6, 2.6, -2.6, 2.6, -.9, .25, 'be_tong'); _dan((0, 0, .2), (0, 0, cao), 1.7, m, 1.8, .14); hop(-1.25, 1.25, -1.25, 1.25, cao, cao + .45, 'den_nhua')
        with khung(0, 0, goc):
            z = cao + .45; _dan((0, 0, z), (0, 0, z + 2.0), 1.6, m, 1.0, .13); [thanh((a, b_, z + 2.0), (0, 0, z + 8.2), .13, .13, m) for a in (-.8, .8) for b_ in (-.8, .8)]; _dan((.8, 0, z + 1.4), (can, 0, z + 1.4), 1.25, m, 1.5, .11, True); hop(-doi, -.8, -.75, .75, z + .85, z + 1.1, m); [hop(-doi + i * .75, -doi + i * .75 + .65, -.95, .95, z - 1.0, z + 1.5, 'be_tong') for i in range(4)]; [thanh((-doi, s * .7, z + 1.95), (-.8, s * .7, z + 1.95), .05, .05, m, 6) for s in (-1, 1)]
            [thanh((0, 0, z + 8.1), (q, 0, z + 2.15), .06, .06, 'nhom', 6) for q in (can * .45, can * .82)]; thanh((0, 0, z + 8.1), (-doi + 1.2, 0, z + 1.1), .06, .06, 'nhom', 6); hop(.5, 2.0, -2.35, -.95, z - .2, z + 1.9, 'trang'); hop(1.1, 2.04, -2.39, -.91, z + .55, z + 1.6, 'kinh_xe'); hop(.4, 2.1, -2.45, -.7, z - .3, z - .2, 'den_nhua')
            q, c_ = moc; hop(q - .8, q + .8, -.7, .7, z + .62, z + .85, 'den_nhua'); [thanh((q + a, 0, z + .65), (q + a * .4, 0, z - c_), .025, .025, 'den_nhua', 6) for a in (-.45, .45)]; hop(q - .28, q + .28, -.12, .12, z - c_ - .65, z - c_, 'son_do'); thanh((q, 0, z - c_ - .65), (q, 0, z - c_ - 1.15), .07, .07, 'thep_xam', 8); return z - c_ - 1.15
def bo_thep(x, y, goc=0, n=22, L=11.7, z=0):
    with khung(x, y, goc, z): [thanh((-L / 2 + rn.uniform(-.06, .06), -.22 + (i % 8) * .06, .14 + (i // 8) * .045), (L / 2 + rn.uniform(-.06, .06), -.22 + (i % 8) * .06, .14 + (i // 8) * .045), .032, .032, 'thep_ri', 6) for i in range(n)]; [hop(q - .06, q + .06, -.45, .45, 0, .12, 'van_khuon') for q in (-L * .35, 0, L * .35)]
def rao_ton(P, h=2.4, m='ton_xanh', cua=()):
    """Hàng rào tôn quanh công trường. cua: đoạn (chỉ số cạnh, từ, đến) chừa cổng."""
    for i, ((x0, y0), (x1, y1)) in enumerate(zip(P, P[1:] + P[:1])):
        L = math.hypot(x1 - x0, y1 - y0); D = [(0, L)]
        for k, a, b_ in cua:
            if k == i: D = [(0, a), (b_, L)]
        with khung(x0, y0, math.degrees(math.atan2(y1 - y0, x1 - x0))): [(hop(a, b_, -.02, .02, .08, h, m), hop(a, b_, -.05, .05, h, h + .07, 'vach_vang'), [hop(a + q * 3 - .04, a + q * 3 + .04, .02, .10, 0, h, 'ma_kem') for q in range(int((b_ - a) / 3) + 1)]) for a, b_ in D]
def lan_trai(x, y, goc=0, tang=2):
    """Văn phòng công trường từ container cải tạo."""
    with khung(x, y, goc):
        for t in range(tang):
            for i in range(2):
                thung_ct(3.1 + i * 6.12, 1.22, 0, t * 2.62, 'trang'); [(hop(a, a + 1.5, -.035, .01, t * 2.62 + 1.0, t * 2.62 + 2.1, 'kinh_xe'), hop(a - .06, a + 1.56, -.025, .0, t * 2.62 + .94, t * 2.62 + 2.16, 'nhom')) for a in (.5 + i * 6.12, 4.1 + i * 6.12)]; hop(2.5 + i * 6.12, 3.4 + i * 6.12, -.03, .01, t * 2.62 + .12, t * 2.62 + 2.15, 'xam')
        if tang > 1: hop(-.1, 12.3, -1.2, -.02, 2.52, 2.60, 'thep_xam'); [hop(q - .03, q + .03, -1.2, -1.14, 0, 3.65, 'ma_kem') for q in (0, 3, 6, 9, 12.2)]; [hop(0, 12.2, -1.19, -1.15, h, h + .04, 'ma_kem') for h in (3.1, 3.62)]; [hop(12.3 + i * .26, 12.6 + i * .26, -1.2, -.2, 2.38 - i * .185, 2.42 - i * .185, 'thep_xam') for i in range(13)]; [thanh((12.3, q, 2.5), (15.7, q, .05), .05, .18, 'thep_xam') for q in (-1.2, -.2)]
def cong_truong(ngay=170, tang=8):
    """Nhà 8 tầng khung bê tông theo tiến độ; --ngay 60, 120, 170, 300 cho bốn mốc."""
    'gach_xay' in M or M.update(gach_xay=gach_lat('gach_xay', (.42, .155, .075), (.52, .215, .115), (.52, .50, .46), .22, .075, .9, .5)); K_.den_ngay(ngay); k = khung_nha(tang=tang); t = tien_do(k, ngay); W, D = k['W'], k['D']; dang = ngay >= LICH['mong'] and t < tang; xong_ = ngay >= k['xong'](tang - 1) + LICH['hoan_thien_cham']
    if ngay < LICH['mong']: hop(-3, W + 3, -3, D + 3, -.12, -.06, 'dat_dao')
    hop(-400, 400, -400, 400, -.8, -.14, 'co'); hop(-22, 62, -26, 42, -.7, -.03, 'dat_dao' if not xong_ else 'xe_co'); hop(-200, 260, -41, -29, -.7, -.02, 'nhua'); [hop(-200 + i * 9, -196 + i * 9, -35.07, -34.93, -.02, .0, 'vach') for i in range(51)]; hop(-200, 260, -29, -26, -.6, .06, 'lat')
    if not xong_:
        hop(14, 24, -26, -6, -.3, .0, 'be_tong'); rao_ton([(-21, -25.5), (61, -25.5), (61, 41), (-21, 41)], cua=((0, 35, 45),)); [hop(q - .2, q + .2, -25.7, -25.3, 0, 5.4, 'son_xanh') for q in (13.8, 24.2)]; hop(13.6, 24.4, -25.75, -25.25, 5.2, 6.4, 'son_xanh'); chu('CÔNG TRƯỜNG MẪU', 19, -25.77, 5.8, .72, 'vach', .02)
        cao = max(30, k['H'] + 9); zm = cau_thap(W + 6.5, D * .55, cao, 40, 12, 196, (24, cao - t * k['cao'] - 6.5)); goc = math.radians(196); mx, my = W + 6.5 + 24 * math.cos(goc), D * .55 + 24 * math.sin(goc)
        with khung(mx, my, 16): bo_thep(0, 0, 0, 16, 6, zm - 2.4); [thanh((0, 0, zm + .05), (q, 0, zm - 2.12), .02, .02, 'den_nhua', 6) for q in (-1.9, 1.9)]
        lan_trai(-17.5, 30, -90); [bo_thep(49.5, -14 + i * 1.5, 0, 30) for i in range(3)]; thung_ct(-13, -12, 90, 0, 'ton_la'); [hop(-9 + i * 1.5, -7.8 + i * 1.5, -19, -18.0, 0, 1.0, 'gach_xay') for i in range(5)]; lt(tron((38, -18), 2.6, 16), -.05, .25, 'cat')
        n = 26; V = [(38 + 2.5 * (1 - i / 6) * math.cos(2 * PI * j / n) * (1 + .06 * math.sin(j * 2.1)), -18 + 2.5 * (1 - i / 6) * math.sin(2 * PI * j / n), .2 + 1.5 * (i / 6) ** .85) for i in range(7) for j in range(n)]; khoi(V, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(6) for j in range(n)], 'cat')
        xe('tron', 18.6, -11.5, 90); xe('ben', 45, -7, 178); xe('xuc', 29.5, -15.5, 195) if ngay < 130 else xe('nang', 31, -13, 160, 0)
        if dang: thep_cho(k, t); cot_chong(k, t); [(hop(-.5, W + .5, y - .02, y + .02, t * k['cao'] + h, t * k['cao'] + h + .04, 'son_vang')) for y in (-.45, D + .45) for h in (.55, 1.05)]; [tru(i * 2.0 - .4, y, .025, t * k['cao'], t * k['cao'] + 1.1, 'son_vang', 8) for i in range(19) for y in (-.45, D + .45)]; [hop(x - .02, x + .02, -.5, D + .5, t * k['cao'] + h, t * k['cao'] + h + .04, 'son_vang') for x in (-.45, W + .45) for h in (.55, 1.05)]
        if t:
            with khung(-.8, D + .4, -90): gian_giao(D + .8, min(tang, t + .4) * k['cao'], -1.05)
            if ngay < k['xong'](tang - 1) + 40:
                with khung(-.6, -1.75): gian_giao(W * .34, min(tang, t + .4) * k['cao'])
    else:
        hop(-1.2, W + 1.2, -1.2, D + 1.2, -.1, .02, 'da_sang'); [hop(-.5, W + .5, y - .1, y + .1, k['H'], k['H'] + 1.0, 'trang') for y in (-.4, D + .4)]; [hop(x - .1, x + .1, -.5, D + .5, k['H'], k['H'] + 1.0, 'trang') for x in (-.4, W + .4)]; [cay_bong_mat(-16 + i * 9, -19.5, ('xanh', 'phuong')[i % 2]) for i in range(9) if i != 4]; [hang_rao_cay((a, -24.6), (b_, -24.6)) for a, b_ in ((-21, 13), (25, 61))]; hop(14, 24, -26, -1.2, -.3, .02, 'lat'); xe('gam_cao', 34, -13, 90, 0, 'trang'); xe('con', 37.2, -13, 90, 0, 'xanh')
        with khung(W / 2 + 0, -.62): chu('TÒA NHÀ MẪU', 0, 0, k['H'] + .55, .95, 'ton_xanh', .05)
    vung_quanh([(-26, 66, -28, 46), (-400, 400, -42, -26)], (20, 5), z=-.8); xe('con', -8, -32, 0, .0, 'bac'); xe('gam_cao', 52, -38, 180, 0, 'den')
    chot(); r = K_.rn
    if dang and t: [nguoi(m, x, y, g, z=t * k['cao']) for m, x, y, g in (('cn1', 8.5, 3.2, 30), ('cn2', 15.6, 5.0, -60), ('cn1', 26.8, 2.6, 80), ('ks1', 20.8, 3.4, 10))]
    if not xong_: nhom(['ks2', 'ks1', 'cn1'], 23.0, -21.0, .75, 15); nguoi('cn2', 21.9, -8.6, 100); nguoi('cn1', 33.2, -20.6, 60)
    return dict(may=((-22, -62, 22), (20, 4, 13.5), 25), troi=lambda: troi_ngay(-128, 42, .5))
CANH = dict(cong_truong=cong_truong)
