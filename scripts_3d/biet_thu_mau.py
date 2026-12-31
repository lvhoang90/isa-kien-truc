# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
# Biệt thự mẫu, số liệu giả định. Dựng bằng bộ ISA Kiến Trúc (CC BY 4.0)
#   python biet_thu_mau.py ra 48 1920
#   blender -b -P biet_thu_mau.py -- ra 48 1920
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nen3d import *
from canh_quan import *
from ngoai_that import *
from noi_that import *
from xep_nguoi import *
import nen3d as K_

TANG = 2            # số tầng, đổi số này là nhà đổi theo
CAO = 3.3           # chiều cao mỗi tầng (m)
NEN = 0.30          # cao độ nền tầng trệt (m)


def tang(t):
    """Phạm vi x0, x1, y0, y1 của tầng t. Tầng trên đua ra để che nắng."""
    if t == 0: return 0, 14, 0, 9
    if t % 2: return 2.6, 15.2, -1.8, 9
    return 0, 11, -0.6, 9


# ---- Bước 1: đất, đường, lối xe
def buoc_1_nen_dat():
    hop(-150, 150, -150, 150, -.4, -.06, 'co')
    tham_co([(-9, -13), (24, -13), (24, 15), (-9, 15)])
    duong_xe([(-90, -19), (90, -19)], 7)
    san_gach_co([(0, -15.4), (4.4, -15.4), (4.4, 0), (0, 0)], 'xe_co')
    loi_di([(6.2, -15.4), (6.2, -1.9)], 1.6)
    hop(-.4, 14.4, -1.0, 9.4, -.05, NEN - .06, 'da')


# ---- Bước 2: sàn, tường, mái
def buoc_2_khung_nha():
    for t in range(TANG):
        x0, x1, y0, y1 = tang(t)
        z = NEN + t * CAO
        h = z + CAO - .32
        hop(x0 - .1, x1 + .1, y0 - .1, y1, z - .32 if t else z - .06, z, 'trang')
        hop(x0, x1, y1 - .2, y1, z, h, 'trang')
        for x in (x0, x1 - .2):
            hop(x, x + .2, y0, y1 - .2, z, h, 'trang')
        hop(x0 + .2, x1 - .2, 5.4, 5.52, z, h, 'tuong')
        hop(x0 + .2, x1 - .2, y0 + .1, y1 - .2, z, z + .012, 'san_go')
        if t < TANG - 1:
            hop(x0 - .3, x1 + .3, y0 - .4, y1 + .05, h, h + .28, 'trang')
    x0, x1, y0, y1 = tang(TANG - 1)
    H = NEN + TANG * CAO
    hop(x0 - .5, x1 + .5, y0 - .7, y1 + .3, H - .32, H, 'trang')
    hop(4.5, 4.7, 0, 5.4, NEN, NEN + CAO - .32, 'trang')


# ---- Bước 3: kính, khung nhôm, rèm
def buoc_3_cua_kinh():
    for t in range(TANG):
        x0, x1, y0, y1 = tang(t)
        z = NEN + t * CAO
        h = z + CAO - .32
        a, b_ = (4.7, x1 - .2) if t == 0 else (x0 + 3.4, x1 - .2)
        y = y0 + .12
        hop(a, b_, y - .006, y + .006, z, h, 'kinh_trong')
        n = round((b_ - a) / 1.55)
        for i in range(n + 1):
            x = a + (b_ - a) * i / n
            hop(x - .025, x + .025, y - .04, y + .04, z, h, 'nhom')
        for q in (z, h - .06):
            hop(a, b_, y - .04, y + .04, q, q + .06, 'nhom')
        rem(a + .05, a + .9, y + .3, z + .02, h - .02)
        rem(b_ - .9, b_ - .05, y + .3, z + .02, h - .02)


# ---- Bước 4: lam gỗ, đá ong, lan can kính
def buoc_4_vat_lieu():
    hop(.2, 4.5, .02, .10, NEN, NEN + CAO - .32, 'go_toi')
    lam_go(.2, 4.5, .02, NEN + .02, NEN + CAO - .34)
    for t in range(1, TANG):
        x0, x1, y0, y1 = tang(t)
        z = NEN + t * CAO
        hop(x0 + .2, x0 + 3.4, y0 + .08, y0 + .16, z, z + CAO - .32, 'go_toi')
        lam_go(x0 + .2, x0 + 3.4, y0 + .08, z, z + CAO - .32)
        hop(x0 + 3.4, x1, y0 - .06, y0 - .045, z, z + 1.0, 'kinh_trong')
        hop(x0 + 3.4, x1, y0 - .08, y0 - .03, z + 1.0, z + 1.05, 'nhom')
        hop(x0, x1, y0 + .2, 0, z - .335, z - .322, 'go')
    hop(14.0, 14.25, -.2, 9, 0, NEN + CAO - .33, 'da_ong')
    hop(13.6, 13.9, -1.7, -1.4, 0, NEN + CAO - .33, 'go_toi')
    for i in range(2):
        hop(4.7 - .35 * i, 14 + .35 * i, -2.4 - .35 * i, -.1, -.03, NEN - .02 - .13 * i, 'da_sang')


# ---- Bước 5: hồ bơi, sàn gỗ, cây, hoa
def buoc_5_san_vuon():
    hop(8.2, 20.4, -9.6, -3.4, -.04, .10, 'san')
    hop(9.4, 19.2, -8.6, -4.6, -.03, .115, 'nuoc')
    bo_via([(9.4, -8.6), (19.2, -8.6), (19.2, -4.6), (9.4, -4.6)], .16, .26, 'da_sang')
    with khung(17.9, -2.0): ban_du('trang', 'cam')
    bon_hoa([(7.2, -9.4), (7.9, -9.4), (7.9, -3.4), (7.2, -3.4)], ('trang', 'hong'))
    bon_hoa([(4.7, -14.6), (5.2, -14.6), (5.2, -3.4), (4.7, -3.4)], ('vang', 'do'))
    hang_rao_cay((-8.6, -12.6), (-.5, -12.6), .7, 1.1)
    hang_rao_cay((7.6, -12.6), (23.6, -12.6), .7, .55)
    hang_rao_cay((23.6, -12), (23.6, 14.5), .8, 1.4)
    cau_vua(16.9, 1.2, 1.15); cau_vua(19.3, 2.6, 1.0); cau_vua(-1.5, -3.6, 1.1)
    for x, y, k in ((-5.2, 1.5, 'phuong'), (-7.8, -2.5, 'xanh'), (21.4, 8.5, 'bang_lang'),
                    (3, 13, 'xanh'), (11, 13.4, 'xanh'), (18, 13, 'xanh')):
        cay_bong_mat(x, y, k, 1.15)
    for i in range(16):
        cay_bong_mat(-60 + i * 9, 34 + (i % 3) * 4, 'xanh', 1.2)
    da_canh(21.9, -3.6, .5); bui_xen(21.3, -2.8)


# ---- Bước 6: nội thất, vào từng món
def op_go_va_den():
    lam_tuong(6.0, 10.6, 5.4, NEN, NEN + CAO - .35)
    for t in range(TANG):
        x0, x1, y0, y1 = tang(t)
        z = NEN + t * CAO
        if t: lam_tuong(x0 + 4.2, x0 + 7.8, 5.4, z, z + CAO - .35)
        for x in (x0 + 5.6, x0 + 8.2, x0 + 10.6):
            hop(x - .5, x + .5, 2.0, 2.1, z + CAO - .35, z + CAO - .32, 'den')
        den_mat((x0 + x1) / 2 + 1, 2.4, z + CAO - .5, 7, 3, 260)


def tham():
    dat(mau('tham', [b('vai_xam', -2.1, 2.35, -1.4, 1.85, 0, .02, .008)]), 8.3, 3.2, NEN + .014)


Z = NEN + .035
NOI_THAT = [
    ('Thảm', tham),
    ('Ghế sofa', lambda: do('sofa', 8.3, 4.55, 0, Z)),
    ('Bàn trà', lambda: do('ban_tra', 8.3, 3.15, 0, Z)),
    ('Ghế thư giãn', lambda: do('ghe_thu_gian', 10.15, 3.3, 75, Z)),
    ('Ghế nệm', lambda: do('ghe_nem', 6.5, 3.2, -80, Z)),
    ('Tủ thấp', lambda: do('tu_thap', 11.5, 5.1, 180, NEN)),
    ('Cây trong chậu', lambda: cay_chau(5.3, 4.9, 1.9, NEN)),
    ('Cây nhỏ trên tủ', lambda: cay_nho(11.1, 5.1, NEN + .85, 1.6)),
    ('Đèn thả', lambda: do('den_tha', 8.3, 3.15, 0, NEN + CAO - .32)),
    ('Sách trên bàn', lambda: do('sach_mo', 8.2, 3.1, 25, Z + .40)),
]


def phong_tren():
    for t in range(1, TANG):
        x0, z = tang(t)[0], NEN + t * CAO
        do('giuong_doi', x0 + 6.0, 3.9, 0, z)
        do('tu_ao', x0 + 9.6, 5.05, 180, z)


# ---- Bước 7: người, vào từng người
NGUOI = [
    ('Người thứ nhất', lambda: ngoi('r', 6.5, 3.2, -80, Z)),
    ('Người thứ hai', lambda: nguoi('f', 8.9, 1.5, z=NEN + .014, nhin=(8.4, 4.2))),
    ('Người thứ ba', lambda: nguoi('k', 7.1, 1.25, z=NEN + .014, nhin=(9.0, 1.6))),
    ('Người thứ tư', lambda: nguoi('t', 6.2, -8.2, 176)),
    ('Người thứ năm', lambda: nguoi('p', 15.9, -3.95, nhin=(17.2, -3.6))),
    ('Người thứ sáu', lambda: nguoi('e', 17.0, -3.85, nhin=(15.9, -3.9))),
]

BUOC = [buoc_1_nen_dat, buoc_2_khung_nha, buoc_3_cua_kinh, buoc_4_vat_lieu, buoc_5_san_vuon]
MAY = ((22.5, -17.2, 1.9), (7.6, .5, 3.5), 25)
MAY_TRONG = ((12.9, .45, 1.95), (7.4, 4.2, 1.35), 21)


def dung_nha():
    moi()
    for b_ in BUOC:
        b_(); chot()
    op_go_va_den(); phong_tren(); chot()


def dung():
    dung_nha()
    for ten, dat_vao in NOI_THAT + NGUOI:
        dat_vao()
    troi_ngay(-52, 40)
    may(*MAY)


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    dung()
    chup(f'{a[0]}/biet-thu.png', int(a[1]), int(a[2]))
