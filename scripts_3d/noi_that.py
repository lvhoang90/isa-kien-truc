# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Nội thất dựng tham số: đồ rời và phòng trọn bộ. Không dùng mẫu tải về nên đem đi đâu cũng được.
Đồ rời: do('ghe', x, y, goc). Người ngồi nhìn về +y khi goc = 0.
Phòng: gốc ở góc trong trái, x chạy 0..w, y chạy 0..d; cửa đi ở tường y = 0, cửa sổ ở tường y = d."""
from nen3d import *
import nen3d as K_
from canh_quan import khom_hoa

_VO = [(.235, .435, .94), (.19, .452, 1), (.05, .437, 1), (-.10, .430, 1), (-.19, .455, 1), (-.245, .56, 1), (-.275, .70, .97), (-.30, .83, .80)]
_chan = lambda m, r=.0125: [c(m, sx * .155, sy * .150 - .01, r, 0, .418, sy * .12, -sx * .12) for sx in (-1, 1) for sy in (-1, 1)]
def _gam(): return [b('nhe', x - .022, x + .022, -.24, .24, .075, .105, .008) for x in (-.47, .47)] + [b('nhe', x - .02, x + .02, -.03, .03, .10, .69, .006) for x in (-.47, .47)] + [c('den_nhua', x, y, .03, 0, .085) for x in (-.47, .47) for y in (-.215, .215)] + [b('nhe', -.47, .47, -.018, .018, .60, .64)]
def _sofa(w, m): k = max(1, round(w / .65)); q = (w - .24) / k; return [b(m, -w / 2 + .02, w / 2 - .02, -.385, .385, .10, .30, .03), b(m, -w / 2 + .10, w / 2 - .10, -.39, -.30, .20, .66, .03)] + [b(m, -w / 2 + .12 + i * q, -w / 2 + .112 + (i + 1) * q, -.24, .40, .28, .44, .045) for i in range(k)] + [b(m, -w / 2 + .12 + i * q, -w / 2 + .112 + (i + 1) * q, -.40, -.20, .40, .80, .06, .12) for i in range(k)] + [b(m, s * w / 2 - .065 - .065 * s, s * w / 2 + .065 - .065 * s, -.40, .40, .12, .60, .04) for s in (-1, 1)] + [b('den_nhua', x - .02, x + .02, y - .02, y + .02, 0, .12) for x in (-w / 2 + .1, w / 2 - .1) for y in (-.33, .33)]
def _giuong(w): return [b('go_sang', -w / 2 - .02, w / 2 + .02, -1.02, 1.0, .12, .30, .01), b('vai_xam', -w / 2 - .12, w / 2 + .12, .98, 1.06, 0, 1.15, .03), b('vai_trang', -w / 2, w / 2, -1.0, 1.0, .30, .52, .05), b('vai_trang', -w / 2 - .02, w / 2 + .02, -1.02, .42, .44, .57, .045), b('vai_navy', -w / 2 - .03, w / 2 + .03, -.99, -.40, .46, .582, .03)] + [b('vai_trang', x - .27, x + .27, .56, .95, .55, .69, .06, .25) for x in ((0,) if w < 1.3 else (-w / 4, w / 4))] + [b('vai_cam', -.22, .22, .36, .62, .58, .72, .05, .5)] + [b('den_nhua', x - .03, x + .03, y - .03, y + .03, 0, .12) for x in (-w / 2 + .1, w / 2 - .1) for y in (-.9, .9)]
def _tu(w, h, sau, k): q = w / k; return [b('go_sang', -w / 2, w / 2, -sau / 2, sau / 2, .05, h, .004), b('den_nhua', -w / 2 + .02, w / 2 - .02, -sau / 2 + .03, sau / 2 - .02, 0, .05, .001)] + [b('xam', -w / 2 + i * q - .002, -w / 2 + i * q + .002, sau / 2 - .001, sau / 2 + .001, .07, h - .02, 0) for i in range(1, k)] + [b('den_nhua', e - .006, e + .006, sau / 2, sau / 2 + .022, h * .45, h * .45 + .2, .004) for i in range(k) for e in [-w / 2 + i * q + (q - .05 if i % 2 == 0 else .05)]]
def _ke(w, h, hat, sau=.32, tang=.36):
    r = random.Random(hat); P = [b('go_sang', -w / 2, -w / 2 + .03, -sau / 2, sau / 2, 0, h, .002), b('go_sang', w / 2 - .03, w / 2, -sau / 2, sau / 2, 0, h, .002), b('go_toi', -w / 2, w / 2, -sau / 2, -sau / 2 + .012, .06, h, .001)]; z = .08
    while z < h - .02:
        P.append(b('go_sang', -w / 2 + .03, w / 2 - .03, -sau / 2, sau / 2, z, z + .028, .002)); x = -w / 2 + .05
        if z + tang <= h + .02:
            P.append(b('den_trang', -w / 2 + .05, w / 2 - .05, -sau / 2 + .014, -sau / 2 + .02, z + tang - .02, z + tang - .012, 0))
            while x < w / 2 - .09:
                k = r.random()
                if k < .10: x += .16 + .12 * r.random(); continue
                if k < .17 and x < w / 2 - .36: P += [b(r.choice(('b2', 'b3', 'b4', 'giay')), x, x + .26, -sau / 2 + .05, sau / 2 - .06, z + .028 + q * .030, z + .058 + q * .030, .002) for q in range(3)]; x += .30; continue
                for _ in range(r.randint(3, 8)):
                    t = r.uniform(.018, .042)
                    if x + t > w / 2 - .04: break
                    P.append(b(r.choice(('b1', 'b1', 'b2', 'b3', 'b4', 'giay')), x, x + t - .002, -sau / 2 + .04, sau / 2 - .05 - .03 * r.random(), z + .028, z + .028 + r.uniform(.20, tang - .075), .0015)); x += t
        z += tang
    return P
DO = {   # tên: hàm trả danh sách mảnh
 'ban_hoc': lambda: [b('go_sang', -.6, .6, -.275, .275, .72, .745, .008), b('nhe', -.54, .54, -.05, .05, .69, .72, .004), b('vai_navy', -.44, .44, .02, .032, .34, .70, .006)] + _gam(),
 'ban_gap': lambda: [b('go_sang', -.6, .6, -.012, .012, .45, 1.0, .008), b('nhe', -.54, .54, .012, .04, .67, .77, .004)] + _gam(),
 'ghe': lambda: [cong('nhe', .45, .011, _VO)] + _chan('go_sang') + [b('go_sang', -.16, .16, -.17, .15, .405, .440, .006)],
 'ghe_nem': lambda: [cong('vai_navy', .45, .022, _VO)] + _chan('go_sang') + [b('go_sang', -.16, .16, -.17, .15, .405, .440, .006)],
 'ghe_xoay': lambda: [cong('nhe', .50, .012, [(p[0], p[1] + .045, p[2]) for p in _VO] + [(-.315, .98, .74)]), cong('vai_navy', .46, .035, [(p[0] * .96 + .012, p[1] + .075, p[2]) for p in _VO[:4]]), c('inox', 0, 0, .025, .12, .485), c('nhe', 0, 0, .045, .07, .14), b('nhe', -.285, .285, -.02, .02, .462, .482, .004)] + [b('nhe', x - .02, x + .02, -.12, .13, .665, .69, .012) for x in (-.275, .275)] + [b('nhe', x - .01, x + .01, -.02, .02, .46, .67, .004) for x in (-.275, .275)] + [c('den_nhua', .27 * math.cos(a), .27 * math.sin(a), .028, 0, .06) for a in [i * 1.2566 for i in range(5)]] + [c('nhe', .135 * math.cos(a), .135 * math.sin(a), .016, -.05, .22, 0, 0) for a in []] + [o_('nhe', 0, 0, .29, .29, .06, .08, .5)],
 'sofa': lambda: _sofa(2.05, 'vai_xam'), 'sofa_2': lambda: _sofa(1.45, 'vai_xam'),
 'ghe_thu_gian': lambda: [cong('vai_la', .70, .05, [(.34, .40, 1), (.25, .425, 1), (.05, .40, 1), (-.16, .385, 1), (-.27, .42, 1), (-.34, .56, 1), (-.40, .76, .94)], cg=.09)] + [c('go_sang', x, y, .018, 0, .375, .14 * (1 if y > 0 else -1), -.14 * (1 if x > 0 else -1)) for x in (-.235, .235) for y in (-.19, .19)] + [b('go_sang', -.25, .25, -.2, .2, .355, .398, .006)],
 'ghe_bar': lambda: [c('go_sang', 0, 0, .17, .66, .70), o_('den_nhua', 0, 0, .175, .175, .22, .235)] + [c('den_nhua', x, y, .012, 0, .675, .09 * (1 if y > 0 else -1), -.09 * (1 if x > 0 else -1)) for x in (-.11, .11) for y in (-.11, .11)],
 'ban_tra': lambda: [o_('go_sang', 0, 0, .42, .42, .36, .40, 1, .01), o_('go_sang', 0, 0, .24, .24, 0, .03, 1, .006), o_('go_sang', 0, 0, .05, .05, .03, .36)], 'ban_tron': lambda: [o_('go_sang', 0, 0, .36, .36, .72, .75, 1, .008), c('den_nhua', 0, 0, .03, .02, .72), o_('den_nhua', 0, 0, .24, .24, 0, .02)],
 'ban_lam_viec': lambda: [b('go_sang', -.7, .7, -.35, .35, .72, .75, .006), b('go', -.69, -.66, -.33, .33, 0, .72, .004), b('go', .66, .69, -.33, .33, 0, .72, .004), b('nhe', -.66, .66, .30, .32, .3, .72, .004), b('vai_navy', -.69, .69, .340, .37, .70, 1.08, .012), b('nhe', .24, .64, -.26, .26, .08, .725, .006)] + [b('xam', .36, .52, -.272, -.262, .17 + i * .18, .185 + i * .18, .003) for i in range(3)] + [b('nhe', -.24, .2, -.16, -.03, .75, .765, .004), b('nhe', .27, .33, -.14, -.04, .75, .78, .012), b('giay', -.62, -.41, -.22, .08, .75, .775, .002), b('giay', -.60, -.39, -.20, .06, .775, .782, .001)] + [b('nhe', -.31, .31, .15, .178, .88, 1.25, .008), b('b1', -.295, .295, .1465, .15, .895, 1.235, .001), b('nhe', -.025, .025, .172, .19, .755, 1.05, .004), b('nhe', -.12, .12, .10, .26, .75, .762, .004)],
 'may_tinh_xach_tay': lambda: [b('xam', -.17, .17, -.12, .12, 0, .016, .004), b('den_nhua', -.15, .15, -.03, .09, .016, .018, .001), b('xam', -.17, .17, .12, .13, .01, .24, .004, -.25)], 'vo': lambda: [b('b1', -.10, .10, -.14, .14, 0, .016, .003), b('giay', -.09, .11, -.13, .15, .016, .028, .002), b('b2', .15, .158, -.07, .08, 0, .009, .002)],
 'sach_mo': lambda: [b('giay', -.21, -.002, -.14, .14, 0, .018, .004, 0, .05), b('giay', .002, .21, -.14, .14, 0, .018, .004, 0, -.05)], 'tach': lambda: [o_('su', 0, 0, .075, .075, 0, .012, 1.1), o_('su', 0, 0, .032, .032, .012, .07, 1.25), o_('dat', 0, 0, .036, .036, .06, .064)],
 'tu_ho_so': lambda: _tu(1.6, 2.05, .45, 4), 'tu_thap': lambda: _tu(1.6, .85, .42, 4), 'tu_ao': lambda: _tu(1.6, 2.2, .56, 4), 'ke_sach': lambda: _ke(1.28, 2.9, 1), 'ke_sach_2': lambda: _ke(1.28, 2.9, 7), 'ke_thap': lambda: _ke(1.2, .84, 3, .34, .38),
 'giuong_don': lambda: _giuong(1.0), 'giuong_doi': lambda: _giuong(1.6), 'tap': lambda: [b('go_sang', -.22, .22, -.19, .19, .06, .48, .006), b('den_nhua', -.18, .18, -.15, .15, 0, .06), c('inox', 0, -.05, .012, .48, .72), o_('vai_trang', 0, -.05, .12, .12, .70, .90, .75), c('den', 0, -.05, .07, .698, .70)],
 'bon_cau': lambda: [b('su', -.19, .19, -.36, -.20, 0, .80, .035), o_('su', 0, .03, .185, .27, 0, .40, 1.0, .04), o_('su', 0, .03, .19, .275, .40, .445, 1, .016), b('inox', -.03, .03, -.29, -.25, .798, .806, .003)], 'bon_tieu': lambda: [b('su', -.17, .17, 0, .30, .48, 1.12, .07), o_('su', 0, .20, .15, .15, .44, .62, 1.1, .03)],
 'chau_rua': lambda: [b('go_sang', -.42, .42, 0, .44, .48, .76, .006), b('da_sang', -.43, .43, 0, .45, .76, .80, .004), o_('su', 0, .23, .16, .16, .80, .92, 1.18, .012), c('dong', 0, .05, .011, .80, 1.06), b('dong', -.009, .009, .04, .19, 1.045, 1.062, .004), c('dong', 0, .012, .31, 1.57, 1.594, PI / 2), c('den_trang', 0, .006, .32, 1.576, 1.588, PI / 2), c('guong', 0, .020, .298, 1.574, 1.590, PI / 2)],
 'den_tron': lambda: [c('nhe', 0, 0, .06, -.012, 0), c('den', 0, 0, .048, -.014, -.01)], 'den_tam': lambda: [b('nhe', -.62, .62, -.17, .17, -.03, 0, .004), b('den_trang', -.60, .60, -.15, .15, -.034, -.029, 0)], 'den_tha': lambda: [o_('may', 0, 0, .27, .27, -.98, -.80, .42), o_('den', 0, 0, .20, .20, -.985, -.975), c('den_nhua', 0, 0, .004, -.80, 0)], 'quat_tran': lambda: [c('nhe', 0, 0, .018, -.45, 0), c('nhe', 0, 0, .11, -.50, -.40)] + [b('go_sang', .09, .72, -.065, .065, -.462, -.452, .003)],
 'chau_may': lambda: [o_('may', 0, 0, .21, .21, 0, .40, 1.10, .012), o_('dat', 0, 0, .20, .20, .385, .405)], 'chau_trang': lambda: [o_('nhe', 0, 0, .19, .19, 0, .42, 1.12, .012), o_('dat', 0, 0, .19, .19, .405, .425)], 'chau_nho': lambda: [o_('nhe', 0, 0, .055, .055, 0, .10, 1.15, .012), o_('dat', 0, 0, .055, .055, .09, .102)]}
def do(ten, x, y, goc=0, z=0, s=1): return dat(mau(ten, DO[ten]() if ten not in K_._MAU else []), x, y, z, goc, s)
def cay_chau(x, y, cao=1.7, z=0):
    """Cây cảnh trong chậu: lan ý, chuối cảnh hoặc cau nhỏ, tự đổi loại."""
    i = K_.rn.randrange(3); do('chau_may' if i % 2 else 'chau_trang', x, y, z=z); h = max(.3, cao - .4); me = [tau_la('cc0', 16, .8, .085, .95, 5, LA['xanh'], .75), tau_la('cc1', 13, .95, .15, 1.0, 6, LA['sang'], .7), tau_la('cc2', 11, 1.0, .03, 1.05, 7, LA['sang'], .8, ho=True)][i]; dat(me, x, y, z + .39, K_.rn.random() * 360, (min(1, h), min(1, h), h / .62))
def cay_nho(x, y, z, s=1.0): do('chau_nho', x, y, z=z, s=s); i = K_.rn.randrange(2); dat(tau_la(f'cn{i}', 18, .16, .018 if i else .03, .16, 40 + i, LA['sang' if i else 'xanh'], .8), x, y, z + .095 * s, K_.rn.random() * 360, s)
def bon_cay(x0, x1, y0, y1, cao=.42, z=0): hop(x0, x1, y0, y1, z, z + cao, 'go_dung'); hop(x0 + .03, x1 - .03, y0 + .03, y1 - .03, z + cao - .01, z + cao + .006, 'dat'); L = max(x1 - x0, y1 - y0); n = int(L / .24); [dat(tau_la(f'bc{i % 3}', 14, .34, (.05, .03, .07)[i % 3], .36, 50 + i % 3, LA[('xanh', 'sang', 'dam')[i % 3]], .8), x0 + (x1 - x0) * (i + .5) / n if x1 - x0 > y1 - y0 else (x0 + x1) / 2, y0 + (y1 - y0) * (i + .5) / n if x1 - x0 <= y1 - y0 else (y0 + y1) / 2, z + cao, i * 71, K_.rn.uniform(.85, 1.15)) for i in range(n)]
def vuon_dung(x0, x1, y, z0, z1):
    """Vườn đứng trên tường, mặt quay về -y."""
    hop(x0, x1, y - .05, y, z0, z1, 'den_nhua'); k, z = 0, z0 + .05
    while z < z1 - .05:
        x = x0 + .08 + (k % 2) * .09
        while x < x1 - .04: i = int(3 * (.5 + .5 * math.sin(x * 2.1 + z * 1.7 + .5 * math.sin(x * 4.3 - z * 2)))) % 3; o = dat(tau_la(f'vd{i}', 11, .24, (.035, .022, .05)[i], .20, 60 + i, LA[('xanh', 'sang', 'dam')[i]], .9), x, y - .05, z); o.matrix_world = o.matrix_world @ Matrix.Rotation(K_.rn.uniform(.75, 1.2), 4, 'X') @ Matrix.Rotation(K_.rn.random() * 6, 4, 'Z'); x += .17
        z += .15; k += 1
def lam_tuong(x0, x1, y, z0, z1): hop(x0, x1, y - .012, y, z0, z1, 'den_nhua'); [hop(x0 + i * .075, x0 + i * .075 + .045, y - .045, y - .012, z0, z1, 'go_dung') for i in range(int((x1 - x0) / .075))]
def lam_tran(x0, x1, y0, y1, h, buoc=.12): [hop(x0, x1, y0 + i * buoc, y0 + i * buoc + .045, h - .12, h - .01, 'go') for i in range(int((y1 - y0) / buoc) + 1)]
def rem(x0, x1, y, z0, z1):
    n = int((x1 - x0) / .012); vs = []
    for i in range(n + 1): x = x0 + (x1 - x0) * i / n; w = .035 * math.sin(x * 46) + .012 * math.sin(x * 17); vs += [(x, y + w, z0), (x, y + w * .8, z1)]
    me = bpy.data.meshes.new('rem'); me.from_pydata(vs, [], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)]); [setattr(p, 'use_smooth', True) for p in me.polygons]; me.materials.append(M['rem']); dat(me)
def man_hinh(x, y, z, w=1.95, dong=('Bài học hôm nay',), goc=0):
    """Màn hình tương tác thay bảng đen, mặt quay về -y của khung cục bộ."""
    h = w * .5625
    with khung(x, y, goc, z): hop(-w / 2 - .03, w / 2 + .03, 0, .07, -h / 2 - .03, h / 2 + .03, 'den_nhua'); hop(-w / 2, w / 2, -.003, 0, -h / 2, h / 2, 'mh'); [chu(t, -w / 2 + .12, -.006, h / 2 - .2 - i * .2 - (.08 if i else 0), .13 if i == 0 else .075, 'chu_mh', .001, canh='LEFT') for i, t in enumerate(dong)]
def bien_phong(ten, phu, x, y, z=1.6, goc=0, w=.62):
    """Biển tên phòng song ngữ, mặt quay về -y."""
    with khung(x, y, goc, z): hop(-w / 2, w / 2, -.03, 0, -.11, .11, 'tuong_xanh'); hop(-w / 2, w / 2, -.012, 0, -.125, -.11, 'dong'); chu(ten, -w / 2 + .05, -.032, .03, min(.075, w * 1.5 / max(1, len(ten))), 'nhe', .002, canh='LEFT'); chu(phu, -w / 2 + .05, -.032, -.055, .036, 'nhe', .001, canh='LEFT')

# ---- vỏ phòng
def vo_phong(w, d, h=3.3, san='san_go', cua=None, cua_so=(.9, 2.7), tran='tran', nhan='tuong'):
    """Sàn, trần, bốn tường. cua: x mép trái cửa 1 m ở tường y = 0 (None: không cửa); cua_so: (z dưới, z trên) ở tường y = d; nhan: vật liệu tường x = 0.
    Đèn ngày phụ đặt sẵn ngoài cửa sổ."""
    M.setdefault('mh', phat('mh', (.045, .12, .16), .8)); M.setdefault('chu_mh', phat('chu_mh', (.95, .97, 1), 1.4)); hop(0, w, 0, d, -.1, 0, san); hop(-.2, w + .2, -.2, d + .2, h, h + .1, tran); hop(-.1, 0, 0, d, 0, h, nhan); hop(w, w + .1, 0, d, 0, h, 'tuong')
    if cua is None: hop(0, w, -.1, 0, 0, h, 'tuong')
    else: hop(0, cua, -.1, 0, 0, h, 'tuong'); hop(cua + 1, w, -.1, 0, 0, h, 'tuong'); hop(cua, cua + 1, -.1, 0, 2.2, h, 'tuong'); [hop(*q, -.12, .02, z0, z1, 'go') for *q, z0, z1 in ((cua, cua + .05, 0, 2.2), (cua + .95, cua + 1, 0, 2.2), (cua, cua + 1, 2.15, 2.2))]; hop(cua + .05, cua + .95, -.06, -.02, 0, 2.15, 'go_sang'); hop(cua + .84, cua + .87, -.02, .04, .95, 1.12, 'dong')
    if cua_so:
        a, b_ = cua_so; hop(0, w, d, d + .1, 0, a, 'tuong'); hop(0, w, d, d + .1, b_, h, 'tuong'); [hop(x0, x1, d, d + .1, a, b_, 'tuong') for x0, x1 in ((0, .4), (w - .4, w))]; hop(.4, w - .4, d + .05, d + .06, a, b_, 'kinh_trong'); n = max(2, round((w - .8) / 1.2)); [hop(.4 + (w - .8) * i / n - .025, .4 + (w - .8) * i / n + .025, d + .02, d + .09, a, b_, 'nhom') for i in range(n + 1)]; [hop(.4, w - .4, d + .02, d + .09, z, z + .05, 'nhom') for z in (a, b_ - .05)]
        den_mat(w / 2, d + .5, (a + b_) / 2, w - 1, b_ - a, 38 * w, (0, -1, -.1), (.86, .93, 1)); hop(-40, w + 40, d + 1, d + 60, -1.2, -1.0, 'co')
        for i in range(9): dat(tan(f'ngoai{i % 2}', 5.4, 2.1, .25, .6, 85 + i % 2, LA['sang'], so=12000, co_la=.10), -6 + i * (w + 12) / 8, d + 7 + (i % 3) * 2, -1.0, i * 50, 1.0)
    else: hop(0, w, d, d + .1, 0, h, 'tuong')
    [hop(*q, 0, .09, 'da_sang' if san == 'san_bep' else 'go_sang') for q in ((0, .012, 0, d), (w - .012, w, 0, d), (0, w, d - .012, d))]
def den_tran(w, d, h, ten='den_tam', nx=2, ny=2): [do(ten, w * (i + .5) / nx, d * (j + .5) / ny, z=h) for i in range(nx) for j in range(ny)]; den_mat(w / 2, d / 2, h - .15, w * .7, d * .6, 9 * w * d / 6)

# ---- phòng trọn bộ. Mỗi hàm trả về (vị trí máy, điểm nhìn, tiêu cự) gợi ý
def phong_hoc(w=8.0, d=6.0, h=3.3, kieu='nhom', ten='Bài học hôm nay'):
    """kieu: 'nhom' bốn nhóm 8 chỗ, 'hang' bàn đôi nhìn bảng, 'gon' bàn gập xếp vào tường."""
    vo_phong(w, d, h, cua=w - 1.6, nhan='tuong_xanh'); m = d / 2; hop(0, .04, m - 1.62, m + 1.62, .1, h, 'go_dung'); man_hinh(.12, m, 1.55, 1.95, (ten, '1. Khởi động', '2. Thảo luận nhóm', '3. Trình bày'), 90)
    with khung(1.15, d - 1.0, 90): do('ban_lam_viec', 0, 0, 180) if False else do('ban_hoc', 0, 0)
    do('ghe_xoay', .62, d - 1.0, -90); do('may_tinh_xach_tay', 1.15, d - 1.0, -90, .745)
    if kieu == 'nhom':
        for i in (0, 1):
            for y in (m - 1.42, m + 1.42):
                x = 3.55 + i * 2.95
                if x + 1.3 > w: continue
                [(do('ban_hoc', x + e, y - .278), do('ban_hoc', x + e, y + .278, 180)) for e in (-.602, .602)]; [(do('ghe', x + e, y - .80, K_.rn.uniform(-6, 6)), do('ghe', x + e, y + .80, 180 + K_.rn.uniform(-6, 6))) for e in (-.9, -.31, .31, .9)]; [do('vo', x + e, y + f, K_.rn.uniform(-20, 20), .745) for e in (-.8, .5) for f in (-.27, .27)]
    elif kieu == 'hang':
        for i in range(int((w - 2.4) / 1.09)):
            for y in (m - 1.95, m, m + 1.95):
                x = 2.45 + i * 1.09
                if y > d - 1.4 and x < 1.9: continue
                do('ban_hoc', x, y, 90); [do('ghe', x + .47, y + e, 90 + K_.rn.uniform(-5, 5)) for e in (-.29, .29)]
    else: [do('ban_gap', w - .42 - i * .17, .85 if w - .42 - i * .17 < w - 1.8 else d - .8, 90) for i in range(12)]; [do('ghe', w - .4, 2.2 + i * .56, 90, j * .085) for i in range(5) for j in range(5)]
    den_tran(w, d, h, nx=3); do('quat_tran', w * .5, m, 40, h); [do('quat_tran', w * .5, m, 40 + k, h) for k in (120, 240)]; cay_chau(.45, .45, 1.7); cay_chau(w - .45, d - .5, 1.6); [cay_nho(1.2 + i * 1.3, d - .05, .9, 1.4) for i in range(int((w - 2) / 1.3))]; hop(.4, w - .4, d - .22, d, .86, .90, 'go_sang'); return (w - .35, .45, 1.65), (1.2, m + .35, 1.05), 17
def van_phong(w=6.0, d=6.0, h=3.3, ten='VĂN PHÒNG'):
    """Quầy tiếp, bốn bàn làm việc, góc tiếp khách, tủ hồ sơ."""
    vo_phong(w, d, h, cua=.5, nhan='tuong_xanh'); hop(1.9, 4.1, 1.35, 1.95, 0, .98, 'go_dung'); hop(1.85, 4.15, 1.28, 2.0, .98, 1.03, 'da_sang'); hop(1.95, 4.05, 1.30, 1.35, .05, .09, 'den'); cay_nho(3.85, 1.62, 1.03, 1.4); do('ghe_xoay', 2.8, 2.4, 180)
    for x in (2.1, 4.0): do('ban_lam_viec', x, 3.95, 0); do('ghe_xoay', x + .1, 3.33, 12); do('ban_lam_viec', x, 4.72, 180) if d > 5.6 else None; do('ghe_xoay', x - .1, 5.34, 190) if d > 5.6 else None
    [do('tu_ho_so', w - .23, y, 90) for y in (2.9, 4.52)]; lam_tuong(1.7, w - .1, .0 + .05, .1, h) if False else None; do('sofa_2', .5, 3.3, -90); do('ban_tra', 1.12, 3.3, 0, 0, .8); cay_chau(.45, 4.6, 1.8); cay_chau(w - .45, .5, 1.8)
    with khung(.05, 3.3, 90): chu(ten, 0, 0, 2.15, .24, 'dong', .015)
    den_tran(w, d, h); lam_tran(.3, w - .3, .2, 1.9, h); return (.4, .4, 1.6), (3.9, 4.0, 1.0), 18
def thu_vien(w=8.0, d=6.0, h=3.4):
    """Vách sách cao hết tường x = 0, bàn đọc chung, bậc ngồi đọc, quầy cửa sổ."""
    vo_phong(w, d, h, cua=w - 1.5, cua_so=(1.02, 2.8)); n = int((d - .3) / 1.28); [do('ke_sach_2' if i % 2 else 'ke_sach', .17, .75 + i * 1.28, -90) for i in range(n)]
    for i, z in enumerate((.42, .84, 1.26)): hop(w - 2.1 + i * .7, w, 2.2, d - .1, 0 if i == 0 else z - .42, z, 'go_sang'); hop(w - 2.08 + i * .7, min(w - .02, w - 1.42 + i * .7), 2.22, d - .12, z, z + .012, 'vai_xam')
    for x, y, z, m in ((w - 1.75, 2.8, .43, 'vai_navy'), (w - 1.75, 4.6, .43, 'vai_la'), (w - 1.05, 3.7, .85, 'vai_cam'), (w - 1.05, 5.2, .85, 'vai_navy')): dat(mau('dem_' + m, [b(m, -.24, .24, -.24, .24, 0, .13, .05)]), x, y, z, K_.rn.uniform(-15, 15))
    a = 1.9; e = w - 3.0; hop(a, e, 2.4, 3.6, .71, .75, 'go_sang'); [hop(x, x + .06, 2.6, 3.4, 0, .71, 'den_nhua') for x in (a + .2, e - .26)]; k = max(2, int((e - a) / .75)); [(do('ghe_nem', a + (e - a) * (i + .5) / k, 2.12, K_.rn.uniform(-8, 8)), do('ghe_nem', a + (e - a) * (i + .5) / k, 3.88, 180 + K_.rn.uniform(-8, 8))) for i in range(k)]
    do('sach_mo', a + .6, 2.7, 5, .75); do('sach_mo', e - .7, 3.3, 185, .75); do('may_tinh_xach_tay', (a + e) / 2, 2.75, 0, .75); cay_nho((a + e) / 2 + .3, 3.05, .75, 1.3); [do('den_tha', a + (e - a) * t, 3.0, 0, h - .55) for t in (.25, .75)]; hop(1.0, w - 2.4, d - .5, d, .98, 1.02, 'go_sang'); [do('ghe_bar', 1.4 + i * .95, d - .85, 20 * i) for i in range(int((w - 3.8) / .95) + 1)]
    lam_tran(.4, w - 2.2, 1.6, d - 1.4, h, .14); [do('den_tron', x, y, z=h) for x in (w - 1.7, w - .7) for y in (1, 2.8, 4.6)]; [do('den_tron', .9, y, z=h) for y in (.8, 2.1, 3.4, 4.7)]; do('ghe_thu_gian', 1.3, .75, -30); do('ban_tra', 2.2, .8, 0, 0, .7); do('tach', 2.2, .8, 0, .28); cay_chau(3.1, .5, 1.9); cay_chau(w - .45, .5, 1.9); den_mat(w / 2, d / 2, h - .2, w * .7, d * .6, 90)
    with khung(w - .02, (d + 2.2) / 2, -90): chu('THƯ VIỆN', 0, 0, 2.55, .32, 'dong', .015); chu('OPEN LIBRARY', 0, 0, 2.2, .13, 'dong', .008)
    return (w - 1.6, .35, 1.65), (1.4, 4.0, 1.15), 18
def ca_phe(w=8.0, d=6.0, h=3.4, ten='CÀ PHÊ VƯỜN'):
    """Quầy pha chế ở tường x = 0, bàn tròn, ghế sofa, vườn đứng."""
    vo_phong(w, d, h, san='san', cua=w - 1.5, cua_so=(.45, 2.8)); hop(1.5, 2.15, 1.0, d - .9, 0, 1.02, 'gach_men'); hop(1.43, 2.22, .95, d - .85, 1.02, 1.065, 'go_sang'); hop(0, .55, .6, d - .6, 0, .9, 'go_dung'); hop(0, .57, .6, d - .6, .9, .94, 'da_sang'); hop(0, .02, .6, d - .6, .94, 1.6, 'gach_men'); [hop(0, .26, 1.0, d - 1.0, z, z + .035, 'go_sang') for z in (1.65, 2.05)]; [do('tach', .14, 1.2 + i * .23, 0, z + .035, 1.3) for z in (1.65, 2.05) for i in range(int((d - 2.4) / .23)) if i % 5 != 3]
    hop(.08, .5, 2.2, 3.0, .94, 1.36, 'inox'); hop(.5, .53, 2.3, 2.9, 1.0, 1.3, 'den_nhua'); [do('den_tha', 1.82, y, 0, h - .3) for y in (1.7, 3.0, 4.3)]; [do('ghe_bar', 2.6, 1.6 + i * .8, 90) for i in range(4)]; cay_nho(1.8, 1.25, 1.065, 1.6)
    for x, y in ((4.5, 1.9), (4.5, 4.2), (6.5, 4.4)):
        do('ban_tron', x, y); do('tach', x + .1, y + .08, 0, .75); cay_nho(x - .12, y - .1, .75, .9); [do('ghe_nem', x + .62 * math.cos(math.radians(a)), y + .62 * math.sin(math.radians(a)), a + 90) for a in (20, 140, 260)]
    do('sofa', w - .5, 2.35, 90); do('ban_tra', w - 1.4, 2.35); with_ = khung(0, 0)
    with khung(w, 0, 90): vuon_dung(1.3, 3.4, 0, 1.0, 3.0) if False else None
    with khung(w - .02, 2.35, -90): vuon_dung(-1.15, 1.15, 0, 1.05, 2.9); chu(ten, 0, -.16, 2.0, .20, 'chu_sang', .02)
    lam_tran(2.6, w - .2, .3, d - .3, h, .16); [do('den_tron', x, y, z=h) for x in (3.4, 5.4, 7.2) for y in (1, 3, 5)]; cay_chau(3.1, d - .5, 1.9); cay_chau(w - .5, d - .5, 2.0); den_mat(w / 2 + 1, d / 2, h - .2, w * .6, d * .6, 80); return (w - 1.7, .3, 1.6), (1.6, 3.6, 1.15), 18
def phong_luu_tru(w=4.0, d=6.0, h=3.2, doi=True):
    """Phòng ở cho giáo viên, chuyên gia: giường, bàn viết, tủ áo, ghế đọc sách cạnh cửa sổ."""
    vo_phong(w, d, h, cua=w - 1.3, cua_so=(.45, 2.6)); y = d * .56; hop(0, .04, y - 1.5, y + 1.5, .1, 1.35, 'go_dung'); hop(0, .05, y - 1.5, y + 1.5, 1.35, 1.38, 'den'); do('giuong_doi' if doi else 'giuong_don', 1.12, y, 90); [do('tap', .28, y + s * (1.12 if doi else .82), -90) for s in (-1, 1)]; do('tu_ao', .9, .30, 0); hop(w - .55, w, 2.4, 4.4, .72, .75, 'go_sang'); hop(w - .5, w - .02, 2.4, 2.44, 0, .72, 'go_sang'); hop(w - .5, w - .02, 4.36, 4.4, 0, .72, 'go_sang'); do('ghe_nem', w - .8, 3.1, -90); do('may_tinh_xach_tay', w - .3, 3.1, -90, .75); cay_nho(w - .25, 4.15, .75, 1.3); man_hinh(w - .05, 3.7, 1.7, 1.0, ('Xin chào',), -90)
    do('ghe_thu_gian', w - .75, d - .85, 145); do('ban_tra', w - 1.55, d - .6, 0, 0, .7); rem(.1, .7, d - .12, .03, 2.9); rem(w - .7, w - .1, d - .12, .03, 2.9); hop(.9, 2.6, y - 1.7, y + 1.7, 0, .014, 'vai_xam') if False else hop(.3, 2.6, y - 1.6, y + 1.6, 0, .012, 'vai_xam'); [do('den_tron', x, q, z=h) for x in (w * .3, w * .75) for q in (1, d * .5, d - 1)]; cay_chau(.4, d - .5, 1.6); den_mat(w / 2, d / 2, h - .2, w * .6, d * .5, 40); return (w - .4, .35, 1.55), (.9, y + .4, .8), 18
def ve_sinh(w=5.0, d=4.0, h=3.1, nam=False):
    """Vệ sinh kiểu khu nghỉ: gạch men xanh, bàn đá dài, gương tròn, vườn đứng, buồng gỗ."""
    vo_phong(w, d, h, san='san', cua=None, cua_so=None, nhan='gach_men'); hop(0, w, d - .012, d, 0, h, 'gach_men'); n = int((w - 1.6) / .95); [hop(1.55 + i * .95, 1.58 + i * .95, d - 1.5, d, .12, 2.1, 'go_sang') for i in range(n + 1)]
    for i in range(n): x = 1.58 + i * .95; mo = i == 1; do('bon_cau', x + .46, d - .40, 180); (hop(x + .02, x + .90, d - 1.5, d - 1.47, .12, 2.1, 'go_sang'), hop(x + .78, x + .82, d - 1.53, d - 1.50, 1.0, 1.04, 'dong')) if not mo else hop(x - .01, x + .02, d - 2.2, d - 1.5, .12, 2.1, 'go_sang'); do('den_tron', x + .46, d - .7, z=h)
    hop(0, .55, .3, d - .4, .74, .80, 'da_sang'); hop(.02, .5, .35, d - .45, .40, .44, 'go_sang'); hop(.03, .06, .3, d - .4, .70, .73, 'den')
    for i in range(int((d - .7) / .95)):
        y = .85 + i * .95; dat(mau('lavabo', [o_('su', 0, 0, .17, .17, 0, .13, 1.18, .012), c('dong', 0, -.24, .012, 0, .27), b('dong', -.010, .010, -.25, -.09, .25, .268, .004)]), .30, y, .80, -90)
        with khung(.005, y, -90): dat(mau('guong_tron', [c('den_trang', 0, .012, .335, -.006, .006, PI / 2), c('dong', 0, .02, .325, -.008, .008, PI / 2), c('guong', 0, .032, .312, -.006, .006, PI / 2)]), 0, 0, 1.62)
    if nam: [do('bon_tieu', w - .02, .7 + i * .75, 90) for i in range(int((d - 2.4) / .75) + 1)]
    else:
        with khung(w - .01, .2, -90): vuon_dung(-1.7, 0, 0, .6, 2.7)
    lam_tran(.7, w - .1, .2, d - 1.7, h, .14); [do('den_tron', x, y, z=h) for x in (1.1, w * .5, w - .8) for y in (.6, 1.7)]; cay_chau(w - .4, d - 1.9, 1.5); den_mat(w / 2, d * .4, h - .2, w * .7, d * .5, 55); return (w - .35, .3, 1.55), (.9, d * .72, 1.15), 18
PHONG_MAU = dict(phong_hoc=phong_hoc, van_phong=van_phong, thu_vien=thu_vien, ca_phe=ca_phe, luu_tru=phong_luu_tru, ve_sinh=ve_sinh)
