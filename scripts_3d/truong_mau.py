# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Cảnh mẫu "Trường Mẫu": số liệu giả định, dùng để thử gói và để chép ra sửa.
    python truong_mau.py <thư mục> <góc,...> [số mẫu=8] [bề rộng=640]
Ngoài trời: cong, san, cao, dem.  Trong nhà: phong_hoc, van_phong, thu_vien, ca_phe, luu_tru, ve_sinh, bep.  tat_ca: mọi góc.
Dùng Blender thay cho bpy: blender -b -P truong_mau.py -- <thư mục> <góc,...> 8 640"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nen3d import *
from canh_quan import *
from ngoai_that import *
from noi_that import *
from bep import *
from xep_nguoi import *
import nen3d as K_
NGOAI = dict(cong=((-4.5, -25, 1.75), (1.5, 6, 3.2), 26), san=((-10.2, 11.2, 1.9), (3.2, 24, 2.6), 21), cao=((-34, -26, 26), (3, 24, 0), 30), dem=((-10.2, 11.2, 1.8), (4, 34, 5.4), 22))
def ngoai(co_nguoi=True):
    """Lô giả định 64 x 62 m. Cổng ở (0, 0), đường trước cổng chạy theo x, nhà lùi vào 34 m."""
    hop(-200, 200, -200, 200, -.4, -.06, 'co'); duong_xe([(-120, -12), (120, -12)], 8); tham_co([(-32, 2), (32, 2), (32, 60), (-32, 60)]); san_gach_co([(-5, .9), (5, .9), (5, 11), (-5, 11)], 'xe_co'); san_gach_co([(-14, 24.6), (14, 24.6), (14, 34), (-14, 34)]); hop(-5, 5, -8, -5.8, -.05, .03, 'lat')
    cong_go('TRƯỜNG MẪU', 'SAMPLE SCHOOL', 10, .5)
    with khung(0, 17.5): quang_truong()
    loi_di([(5.0, 17.5), (13.5, 17.5), (15.5, 20)], 2.0); loi_di([(-5.0, 17.5), (-19.4, 17.5)], 2.0); loi_di([(15.5, 20), (17.5, 26), (17.5, 31)], 1.8)
    ho_sen(muot([(18.5, 21.5), (22, 20.6), (25, 22.5), (24.6, 25.5), (21.6, 26.8), (19.6, 25)]))
    with khung(24.5, 9.5, 90): gian_hoa()
    for x, y in ((-14.6, 15.4), (-14.8, 19.6), (-18.4, 17.5)):
        with khung(x, y): ban_du()
    with khung(-24, 38): san_bong_chuyen()
    with khung(24, 48): san_bong_ro_3x3()
    with khung(-24, 54.5): khu_tap()
    with khung(-14, 35): nha_mau()
    for x in (-13.5, -7.6, 7.6, 12.5): den_vuon(x, 12.4 if abs(x) > 8 else 23.2)
    [den_san(x, y) for x, y in ((-31, 28), (-17, 28), (32.5, 41.5), (15.6, 41.5))]
    bon_hoa([(-13.6, 24), (-5, 24), (-5, 24.8), (-13.6, 24.8)], ('hong', 'vang')); bon_hoa([(5, 24), (13.6, 24), (13.6, 24.8), (5, 24.8)], ('hong', 'vang')); [(cau_vua(s * 6.6, y, .95), hang_rao_cay((s * 5.5, 2.5), (s * 5.5, 10.5), s=.75)) for s in (-1, 1) for y in (4, 9)]
    for x, y, k in ((-20, 9, 'phuong'), (-27, 14, 'xanh'), (-26, 23, 'bang_lang'), (11.5, 11.5, 'xanh'), (14, 5.5, 'bang_lang'), (29, 17, 'phuong'), (28.5, 30, 'xanh'), (-21, 3.8, 'xanh'), (21, 33, 'bang_lang'), (-17.5, 49, 'xanh'), (17, 58, 'phuong'), (-31, 47.5, 'xanh')): cay_bong_mat(x, y, k)
    [cay_bong_mat(-60 + i * 9, -34 - (i % 2) * 3, 'xanh') for i in range(14)]; [cay_bong_mat(-40 + i * 7, 66 + (i % 3) * 3, 'xanh', 1.1) for i in range(12)]; hang_rao_cay((-31.4, 2.5), (-31.4, 59.5), .9, 1.3); hang_rao_cay((31.4, 2.5), (31.4, 59.5), .9, 1.3); [da_canh(x, y, .5) for x, y in ((9, 13.5), (9.6, 13.9), (-9, 21.8))]
    chot()
    if not co_nguoi: return
    nhom('fcg', 3.5, 17.6, goc=20); nhom('ekp', -3.5, 17.3, goc=70); nhom('so', 6.7, 26.4, goc=10); [nguoi(m, x, y, g) for m, x, y, g in (('a', -1.6, 7.6, 176), ('y', -.8, 8.1, 180), ('b', 1.6, -4.6, 180), ('a', 2.3, -5.1, 176), ('t', -2.4, 4.6, 8), ('u', -3.2, 4.2, 4), ('y', 9.8, 17.2, 90), ('b', -8.4, 17.9, -92), ('k', -4.3, -2.6, 40), ('j', -3.4, -2.1, 20), ('t', 1.4, 27.6, 170))]
    for i, (x, y) in enumerate(((-14.6, 15.4), (-14.8, 19.6), (-18.4, 17.5))): [ngoi(m, x + .84 * math.cos(math.radians(a)), y + .84 * math.sin(math.radians(a)), a + 90) for m, a in zip(('hir', 'ih', 'ri')[i], (30, 150, 270))]
    for m, x, y in (('v', -24.6, 37.3), ('n', -23.5, 38.8), ('x', -26.7, 33.6), ('w', -21.4, 42.3)): nguoi(m, x, y, nhin=(-24, 38))
    for m, x, y in (('l', -23.15, 52.5), ('m', -19.25, 52.7)): nguoi(m, x, y, nhin=(-21.2, 52.6))
def nguoi_trong(k):
    if k == 'phong_hoc': nguoi('k', 1.0, 1.35, 70); [ngoi(m, x, y, g) for m, x, y, g in (('i', 2.65, .78, 0), ('h', 3.24, .78, 0), ('h', 4.45, .78, 0), ('i', 2.65, 3.62, 0), ('h', 3.86, 3.62, 0), ('i', 5.6, 3.62, 0))]
    if k == 'van_phong': nguoi('f', 3.7, 2.45, -10); ngoi('r', 4.1, 3.33, 12)
    if k == 'thu_vien': nguoi('s', 1.2, 2.6, -120); ngoi('h', 2.4, 2.12, 0); ngoi('i', 3.1, 3.88, 180)
    if k == 'ca_phe': nguoi('j', 1.0, 3.1, 90); nguoi('o', 3.0, 2.9, -90)
    if k == 'bep': nguoi('d', 1.445, 4.42, 180); nguoi('q', 4.70, 3.36, 0); (nguoi('z', 1.32, 2.75, 100), do('khay_bung', 1.32 + .985 * .33, 2.75 + .174 * .33, 100, 1.205), do('dia_mon_1', 1.32 + .985 * .33 + .02, 2.75 + .174 * .33 - .09, 30, 1.217), do('dia_mon_2', 1.32 + .985 * .33 - .02, 2.75 + .174 * .33 + .09, 80, 1.217))
def chay(ra, goc, mau_=8, rong=640):
    if goc == ['tat_ca']: goc = list(NGOAI) + list(PHONG_MAU)
    ng = [g for g in goc if g in NGOAI]; la_ = [g for g in goc if g not in NGOAI and g not in PHONG_MAU]
    if la_: raise SystemExit(f'Không có góc {la_}. Có: {", ".join([*NGOAI, *PHONG_MAU])}')
    if ng:
        moi(); ngoai(); troi_ngay()
        for g in sorted(ng, key=lambda g: g == 'dem'):
            if g == 'dem': hoang_hon(ten='chang_vang')
            v = NGOAI[g]; may(*v); qua_gan(v[0], v[2]); chup(f'{ra}/{g}.png', mau_, rong)
    for g in [g for g in goc if g in PHONG_MAU]: moi(); v = PHONG_MAU[g](); chot(); nguoi_trong(g); noi_that(**(dict(sang=.65) if g == 'bep' else {})); may(*v); chup(f'{ra}/{g}.png', mau_, rong)
if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    if len(a) < 2: raise SystemExit(__doc__)
    chay(a[0], a[1].split(','), int(a[2]) if len(a) > 2 else 8, int(a[3]) if len(a) > 3 else 640)
