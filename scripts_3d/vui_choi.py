# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Đồ cho không gian đa năng: bida, bóng bàn, máy chơi game, bàn workshop, bàn trà, bục trưng bày, hội trường.
Dùng: import vui_choi as VC; VC.vat_lieu(); VC.do_khu('bida', x, y, z); VC.hoi_truong(z, (x0, x1, y0, y1)).  Gọi vat_lieu() sau moi().
Chạy thử một phòng mẫu: python vui_choi.py <thư mục ra> <số mẫu> <bề rộng>"""
import math, os, random, sys
from nen3d import *; from noi_that import *; from xep_nguoi import *; import noi_that as NT
R = random.Random(5)      # gán lại VC.R để đổi cách xếp người, đồ
KHU = dict(bida=(5.2, 4.0), bong_ban=(6.0, 3.0), game=(3.0, 1.6), ws=(2.6, 3.4), trien=(1.8, 1.8), tra=(1.9, 1.4))      # chỗ cần chừa (m): bida, bóng bàn đủ chơi giải trí, chưa đủ cho thi đấu
def vat_lieu():
    """Vật liệu riêng; m5 đến m8 là bốn màu nhấn, dự án tự đặt thì giữ màu của dự án."""
    M.update(ni_ban=vl('ni_ban', (.015, .15, .10), .9), ban_bb=vl('ban_bb', (.02, .10, .28), .5), man_game=phat('man_game', (.25, .55, 1), 2.2), tham_ht=vl('tham_ht', (.16, .045, .035), .95), man_ht=phat('man_ht', (.30, .46, .80), 1.2), ghe_do=vl('ghe_do', (.30, .045, .03), .9))
    for k, a in (('m5', (.72, .47, .19)), ('m6', (.80, .77, .70)), ('m7', (.045, .085, .20)), ('m8', (.50, .115, .045))): k in M or M.__setitem__(k, vl(k, a, .4))
    'led' in M or M.__setitem__('led', phat('led', (1, .70, .40), 1.5)); NT.DO['ghe_ht'] = _ghe_ht
def khoi_trung_bay(x, y, z, a=1.1):
    """Tượng trưng bày: ba lớp vuông xoay lệch nhau và một chóp, nhắc lại bốn khối của tòa nhà."""
    for k, (g, m) in enumerate(((12, 'm7'), (36, 'm6'), (12, 'm8'))):
        with khung(x, y, g, z + k * a * .27): hop(-a / 2, a / 2, -a / 2, a / 2, 0, a * .26, m)
    me = bpy.data.meshes.new('chop'); h = a * .42; me.from_pydata([(-h, -h, 0), (h, -h, 0), (h, h, 0), (-h, h, 0), (0, 0, a * .55)], [], [(3, 2, 1, 0), (0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)]); me.materials.append(M['m5']); dat(me, x, y, z + a * .81, 36)
def do_khu(k, x, y, z):
    """Đồ cho các khu vui chơi, workshop, trưng bày."""
    if k == 'tra': do('ban_tra', x, y, 0, z); [do('ghe_thu_gian', x + s * .68, y, s * 90, z) for s in (-1, 1)]; cay_nho(x, y, z + .4, .8); R.random() < .7 and nguoi('e', x + .3, y - 1.0, 195, z)
    if k == 'ws':
        hop(x - .6, x + .6, y - 1.5, y + 1.5, z + .71, z + .76, 'go_sang'); [hop(x + s * .45 - .03, x + s * .45 + .03, y + r * 1.3 - .03, y + r * 1.3 + .03, z, z + .71, 'den_nhua') for s in (-1, 1) for r in (-1, 1)]
        for i in range(4):
            for s in (-1, 1): X_, Y_ = x + s * .88, y - 1.12 + i * .75; do('ghe_nem', X_, Y_, 90 * s, z); R.random() < .5 and ngoi(R.choice('hri'), X_, Y_, 90 * s, z)
        for i in range(5): X_, Y_ = x + R.uniform(-.35, .35), y - 1.2 + i * .6; hop(X_ - .15, X_ + .15, Y_ - .11, Y_ + .11, z + .76, z + .765, 'giay'); i % 2 and hop(X_ - .07, X_ + .07, Y_ - .07, Y_ + .07, z + .765, z + .9, ('m8', 'm7', 'm5')[i % 3])
        nguoi('k', x, y + 1.95, 0, z)
    if k == 'bida':
        hop(x - 1.27, x + 1.27, y - .64, y + .64, z + .62, z + .78, 'go'); hop(x - 1.15, x + 1.15, y - .52, y + .52, z + .78, z + .785, 'ni_ban'); [hop(x + a_, x + b_, y + c_, y + d_, z + .78, z + .83, 'go') for a_, b_, c_, d_ in ((-1.27, 1.27, -.64, -.53), (-1.27, 1.27, .53, .64), (-1.27, -1.16, -.64, .64), (1.16, 1.27, -.64, .64))]; [hop(x + s * 1.05 - .07, x + s * 1.05 + .07, y + r * .45 - .07, y + r * .45 + .07, z, z + .62, 'go') for s in (-1, 1) for r in (-1, 1)]
        for i in range(9): me = bpy.data.meshes.new('bi'); bm = __import__('bmesh').new(); __import__('bmesh').ops.create_uvsphere(bm, u_segments=14, v_segments=8, radius=.029); bm.to_mesh(me); bm.free(); me.materials.append(M[('m8', 'm5', 'm6', 'm7')[i % 4]]); dat(me, x + R.uniform(-1, 1), y + R.uniform(-.42, .42), z + .814)
        hop(x - .8, x + .8, y - .012, y + .012, z + .83, z + .845, 'go_sang'); nguoi('t', x - 1.75, y + .1, 90, z); nguoi('p', x + .5, y - 1.1, 180, z)
    if k == 'bong_ban':
        hop(x - 1.37, x + 1.37, y - .7625, y + .7625, z + .73, z + .76, 'ban_bb'); [hop(x + a_, x + b_, y + c_, y + d_, z + .76, z + .762, 'nhe') for a_, b_, c_, d_ in ((-1.37, 1.37, -.01, .01), (-1.37, 1.37, .74, .76), (-1.37, 1.37, -.76, -.74), (-1.37, -1.35, -.76, .76), (1.35, 1.37, -.76, .76))]; hop(x - .008, x + .008, y - .915, y + .915, z + .76, z + .9125, 'nhe'); [hop(x + s * 1.0 - .03, x + s * 1.0 + .03, y + r * .6 - .03, y + r * .6 + .03, z, z + .73, 'den_nhua') for s in (-1, 1) for r in (-1, 1)]; nguoi('u', x - 1.95, y + .1, 90, z); nguoi('j', x + 1.95, y - .1, 270, z)
    if k == 'game':
        for i in range(4): X_ = x - 1.2 + i * .8; hop(X_ - .32, X_ + .32, y + .1, y + .75, z, z + 1.0, ('m7', 'm8', 'm5', 'm7')[i]); hop(X_ - .32, X_ + .32, y + .35, y + .75, z + 1.0, z + 1.85, ('m7', 'm8', 'm5', 'm7')[i]); hop(X_ - .27, X_ + .27, y + .335, y + .352, z + 1.1, z + 1.6, 'man_game')
        nguoi('f', x - 1.2, y - .35, 180, z); nguoi('t', x + .4, y - .35, 180, z)
    if k == 'trien': hop(x - .8, x + .8, y - .8, y + .8, z, z + .35, 'nhe'); hop(x - .82, x + .82, y - .82, y + .82, z + .05, z + .08, 'led'); khoi_trung_bay(x, y, z + .35, 1.15)
def hoi_truong(z, o, cao=3.3, nguoi_=.55, hang=11, ghe=12):
    """Hội trường sàn phẳng trong ô o = (x0, x1, y0, y1), sân khấu cao 0,6 m có bậc ở phía x0. Mặc định 11 hàng x 12 ghế cần ô 13,9 x 9,2 m; hàng cách hàng 0,88 m, lối hông và lối sau khoảng 1,1 m. Chưa kiểm theo quy định riêng cho phòng khán giả. Trả về số ghế."""
    a, b, c, e = o; lt([(a + .05, c + .05), (b - .05, c + .05), (b - .05, e - .05), (a + .05, e - .05)], z + .022, z + .034, 'tham_ht'); hop(a + .12, a + 2.15, c + 1.3, e - 1.3, z + .03, z + .63, 'san_go'); hop(a + 2.15, a + 2.17, c + 1.3, e - 1.3, z + .57, z + .60, 'led'); hop(a + .12, a + .18, c + 1.5, e - 1.5, z + 1.05, z + min(cao, 4.05), 'den_nhua'); hop(a + .18, a + .185, c + 1.6, e - 1.6, z + 1.15, z + min(cao, 3.95), 'man_ht'); n = 0
    [hop(a + .5, a + 1.7, *sorted((m + g * .3 * k, m + g * .3 * (k + 1))), z + .03, z + .63 - .15 * (k + 1), 'san_go') for m, g in ((c + 1.3, -1), (e - 1.3, 1)) for k in range(3)]
    hop(a + 1.5, a + 1.95, c + 1.7, c + 2.3, z + .63, z + 1.7, 'go_dung'); nguoi('e', a + 1.2, c + 2.0, 90, z + .63); nguoi('k', a + 1.5, e - 3.0, 90, z + .63)
    for i in range(hang):
        X_ = a + 3.65 + i * .88
        for j in range(ghe):
            Y_ = (c + e) / 2 + (j - (ghe - 1) / 2) * .565 + (.14 if i % 2 else -.14); do('ghe_ht', X_, Y_, 90, z + .03); n += 1; R.random() < nguoi_ and ngoi(R.choice('hri'), X_, Y_, 90, z + .03)
    return n
def _ghe_ht():
    from noi_that import b; return [b('ghe_do', -.24, .24, -.20, .20, .36, .46, .03), b('ghe_do', -.24, .24, -.28, -.18, .42, 1.0, .03), b('den_nhua', -.275, -.245, -.24, .2, .1, .62, .004), b('den_nhua', .245, .275, -.24, .2, .1, .62, .004), b('den_nhua', -.06, .06, -.1, .1, 0, .36, .004)]
if __name__ == '__main__':
    import bau_troi as BT; from xe_may import vat_lieu_nganh
    ra, spp, rong = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); os.makedirs(ra, exist_ok=True); moi(); vat_lieu_nganh(); vat_lieu(); hop(-2, 20, -2, 16, -.2, 0, 'san_go'); hop(-2, 20, 16, 16.2, 0, 3, 'tuong')
    for k, x, y in (('bida', 3, 2.5), ('bong_ban', 9, 2.5), ('game', 14.5, 3), ('ws', 3, 9), ('trien', 7.5, 8), ('tra', 11, 8), ): do_khu(k, x, y, 0.)
    chot(); BT.troi('trua', -135); may((9, -9, 11), (8.5, 6, 0), 26); chup(f'{ra}/vui-choi.png', spp, rong, (3, 2)); os._exit(0)
