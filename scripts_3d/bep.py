# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Bếp nhà hàng, căn tin, xưởng thực hành nấu ăn: thiết bị dựng tham số và gian bếp mẫu.
Nạp sau noi_that: from bep import *. Thiết bị rời gọi bằng do('bep_chao', x, y, goc): người đứng nấu ở phía -y, lưng thiết bị quay về +y.
Kích thước là cỡ thông dụng để hình dung mặt bằng, không phải số liệu của hãng nào. Công suất, lưu lượng hút, đường gas, điện, nước phải do kỹ sư tính."""
from nen3d import *
from noi_that import *
import noi_that as NT_, nen3d as K_

def vat_lieu_bep():
    """Gọi sau moi()."""
    if 'inox_mo' in M and M['inox_mo'].name in bpy.data.materials: return
    M.update(inox_mo=nhieu('inox_mo', (.60, .61, .62), (.64, .65, .66), 1.3, .30), gang=vl('gang', (.018, .018, .02), .55, .4), thep_den=vl('thep_den', (.035, .035, .038), .38, .8), lua=phat('lua', (.10, .32, 1), 7), lua_vang=phat('lua_vang', (1, .42, .08), 5), so=phat('so', (.15, .75, 1), 2.5), men_trang=gach_lat('men_trang', (.78, .79, .77), (.84, .85, .83), (.50, .50, .49), .30, .10, .10, .5), san_bep=gach_lat('san_bep', (.30, .125, .075), (.37, .16, .10), (.17, .15, .13), .30, .30, .45),
        thot_xanh=vl('thot_xanh', (.05, .30, .12), .6), thot_do=vl('thot_do', (.50, .05, .04), .6), thot_trang=vl('thot_trang', (.80, .80, .76), .6), rau=nhieu('rau', (.06, .24, .025), (.16, .42, .06), 40, .6), ca_chua=vl('ca_chua', (.62, .05, .02), .25), ca_rot=vl('ca_rot', (.80, .24, .02), .4), nam=vl('nam', (.62, .48, .33), .6), hanh=vl('hanh', (.72, .60, .38), .4), dau_an=vl('dau_an', (.55, .30, .03), .1), giay_do=vl('giay_do', (.75, .12, .06), .5))
    M['inox_mo'].node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = 1

I_, D_ = 'inox_mo', 'den_nhua'
_chan4 = lambda x, y, z=.15: [c(I_, sx * x, sy * y, .022, .03, z + .01) for sx in (-1, 1) for sy in (-1, 1)] + [c(D_, sx * x, sy * y, .026, 0, .035) for sx in (-1, 1) for sy in (-1, 1)]
_num = lambda x, y, z: [c(D_, x, y - .014, .024, z - .016, z + .016, PI / 2), b('do', x - .003, x + .003, y - .034, y - .028, z + .002, z + .020, 0)]
def _vanh(m, x, y, r, z0, z1, day=.02, k=1.0):
    """Vành tròn hở lòng (kiềng, thành nồi) ghép từ cung thẳng."""
    n = 28; vs = [((r + e * day) * (k if h else 1) * math.cos(2 * PI * i / n) + x, (r + e * day) * (k if h else 1) * math.sin(2 * PI * i / n) + y, z1 if h else z0) for i in range(n) for e, h in ((0, 0), (1, 0), (1, 1), (0, 1))]
    return ('v', m, vs, [(i * 4 + j, ((i + 1) % n) * 4 + j, ((i + 1) % n) * 4 + (j + 1) % 4, i * 4 + (j + 1) % 4) for i in range(n) for j in range(4)], .0005)
def _chao(m='thep_den', r=.24, sau=.11, x=0, y=0, z=0, can=True):
    """Chảo lòng tròn, đáy chạm z."""
    n, k = 32, 7; vs = [(x, y, z)]; R = sau / 2 + r * r / (2 * sau)
    for i in range(1, k + 1): q = r * i / k; vs += [(x + q * math.cos(2 * PI * j / n), y + q * math.sin(2 * PI * j / n), z + R - math.sqrt(R * R - q * q)) for j in range(n)]
    f = [(0, 1 + j, 1 + (j + 1) % n) for j in range(n)] + [(1 + (i - 1) * n + j, 1 + i * n + j, 1 + i * n + (j + 1) % n, 1 + (i - 1) * n + (j + 1) % n) for i in range(1, k) for j in range(n)]
    return [('v', m, vs, f, .004)] + ([c(m, x, y - r - .16, .011, z + sau - .172, z + sau + .208, PI / 2 - .22), c('go', x, y - r - .28, .016, z + sau - .030, z + sau + .120, PI / 2 - .22)] if can else [])
def _noi(r, h, x=0, y=0, z=0, nap=False, trong_='nam'):
    P = [_vanh('inox', x, y, r - .006, z, z + h, .006), c('inox', x, y, r - .002, z, z + .008)] + [b('inox', x + s * (r + .015) - .019, x + s * (r + .015) + .019, y - .05, y + .05, z + h * .74, z + h * .74 + .016, .006) for s in (-1, 1)]
    return P + ([c('inox', x, y, r + .004, z + h, z + h + .010), o_('inox', x, y, r * .7, r * .7, z + h + .009, z + h + .028, .3), c(D_, x, y, .018, z + h + .024, z + h + .055)] if nap else [c(trong_, x, y, r - .004, z + .01, z + h * .72)])
def _khay(m, w, d, h, x=0, y=0, z=0, hat=0):
    """Khay GN có thức ăn m."""
    r = random.Random(hat + int(x * 1000)); P = [b('inox', x - w / 2, x + w / 2, y - d / 2, y + d / 2, z, z + .006, .002)] + [b('inox', x + s * (w / 2 - .003) - .003, x + s * (w / 2 - .003) + .003, y - d / 2, y + d / 2, z, z + h, .001) for s in (-1, 1)] + [b('inox', x - w / 2, x + w / 2, y + s * (d / 2 - .003) - .003, y + s * (d / 2 - .003) + .003, z, z + h, .001) for s in (-1, 1)]
    if m: P += [b(m, x - w / 2 + .006, x + w / 2 - .006, y - d / 2 + .006, y + d / 2 - .006, z + .004, z + h * .62, .01)] + [o_(m, x + r.uniform(-.36, .36) * w, y + r.uniform(-.36, .36) * d, .020, .017, z + h * .50, z + h * .62 + r.uniform(.012, .026), .55, .004) for _ in range(int(w * d * 330))]
    return P
def _ban(w, d, lung=0, ke_=True, h=.85):
    return [b(I_, -w / 2, w / 2, -d / 2, d / 2, h - .04, h, .004)] + ([b(I_, -w / 2, w / 2, d / 2 - .02, d / 2, h - .005, h + lung, .003)] if lung else []) + ([b(I_, -w / 2 + .03, w / 2 - .03, -d / 2 + .03, d / 2 - .03, .22, .245, .003)] if ke_ else []) + _chan4(w / 2 - .05, d / 2 - .05, h - .045)
def _bep_chao(n=2):
    w = .95 * n; P = [b(I_, -w / 2, w / 2, -.45, .50, .15, .74, .006), b(I_, -w / 2, w / 2, -.45, .50, .735, .80, .004), b(I_, -w / 2, w / 2, .44, .50, .795, 1.22, .004), b(I_, -w / 2, w / 2, -.50, -.445, .60, .735, .012)] + _chan4(w / 2 - .06, .40) + [c('inox', 0, .431, .011, 1.10 - w / 2 + .05, 1.10 + w / 2 - .05, 0, PI / 2)]
    for i in range(n):
        x = -w / 2 + .475 + i * .95; P += [c('gang', x, -.03, .27, .795, .812), _vanh('gang', x, -.03, .185, .80, .92, .022, 1.12), _vanh('lua', x, -.03, .10, .812, .846, .012), c('gang', x, -.03, .07, .81, .835)] + _num(x - .11, -.50, .665) + _num(x + .11, -.50, .665) + [c('inox', x + .36, .33, .012, .80, 1.12), b('inox', x + .12, x + .372, .318, .342, 1.108, 1.130, .006), c('inox', x + .13, .33, .010, 1.055, 1.112), b(D_, x - .28, x + .28, -.452, -.446, .24, .54, .002), b('inox', x - .10, x + .10, -.470, -.448, .49, .515, .004)]
    return P
def _bep_hong(k=6):
    w = .3 * k; w = w / 2 + .02; P = [b(I_, -w / 2, w / 2, -.42, .42, .15, .85, .006), b(I_, -w / 2, w / 2, .38, .42, .845, 1.05, .004), b('gang', -w / 2 + .02, w / 2 - .02, -.36, .36, .845, .858, .002), b(I_, -w / 2, w / 2, -.455, -.415, .73, .845, .010), b(I_, -w / 2 + .04, w / 2 - .04, -.442, -.418, .20, .70, .008), b(D_, -w / 2 + .16, w / 2 - .16, -.446, -.440, .32, .56, .003), c('inox', 0, -.475, .012, .64 - w / 2 + .10, .64 + w / 2 - .10, 0, PI / 2)] + [b('inox', s * (w / 2 - .12) - .010, s * (w / 2 - .12) + .010, -.478, -.438, .63, .65, .003) for s in (-1, 1)] + _chan4(w / 2 - .06, .36)
    for i in range(k // 2):
        x = -w / 2 + .02 + .15 + i * .3 + .0
        for y in (-.18, .18): P += [c('gang', x, y, .055, .855, .875), _vanh('lua', x, y, .052, .870, .888, .008)] + [b('gang', x - .14, x + .14, y + e - .006, y + e + .006, .888, .902, .002) for e in (-.13, 0, .13)] + [b('gang', x + e - .006, x + e + .006, y - .14, y + .14, .888, .902, .002) for e in (-.13, .13)] + [b('gang', x + sx * .13 - .007, x + sx * .13 + .007, y + sy * .13 - .007, y + sy * .13 + .007, .855, .892, 0) for sx in (-1, 1) for sy in (-1, 1)]
        P += _num(x - .06, -.455, .79) + _num(x + .06, -.455, .79)
    return P
def _bep_ham(): return [b(I_, -.35, .35, -.375, .375, .12, .48, .006), b(I_, -.35, .35, .33, .375, .475, .80, .004), b(I_, -.35, .35, -.41, -.37, .34, .47, .008), c('gang', 0, -.03, .20, .478, .492), _vanh('gang', 0, -.03, .17, .485, .53, .025), _vanh('lua', 0, -.03, .10, .49, .515, .012)] + _num(-.1, -.41, .405) + _num(.1, -.41, .405) + _chan4(.29, .31, .12)
def _bep_ran():
    P = [b(I_, -.40, .40, -.42, .42, .15, .80, .006), b(I_, -.40, .40, .36, .42, .795, 1.15, .004)] + [b(I_, x0, x1, y0, y1, .795, .85, .002) for x0, x1, y0, y1 in ((-.40, .40, -.42, -.30), (-.40, .40, .30, .37), (-.40, -.35, -.30, .30), (.35, .40, -.30, .30), (-.03, .03, -.30, .30))] + _chan4(.34, .36)
    for x in (-.19, .19): P += [b('dau_an', x - .16, x + .16, -.30, .30, .798, .825, 0), b('inox', x - .13, x + .13, -.24, .16, .90, .905, 0)] + [b('inox', x + s * .13 - .003, x + s * .13 + .003, -.24, .16, .812, .905, 0) for s in (-1, 1)] + [b('inox', x - .13, x + .13, y - .003, y + .003, .812, .905, 0) for y in (-.24, .16)] + [b('ca_rot', x - .125, x + .125, -.235, .155, .815, .885, .02), c('inox', x, .155, .006, .80, 1.05), b('inox', x - .02, x + .02, .15, .37, 1.035, 1.045, .002), c(D_, x, -.33, .013, .82, 1.0, PI / 2), b(I_, x - .17, x + .17, -.440, -.415, .24, .66, .006), b('inox', x - .08, x + .08, -.462, -.436, .60, .62, .004)] + _num(x, -.42, .735)
    return P
def _tu_mat(w=1.2):
    P = [b(I_, -w / 2, w / 2, -.36, .38, .14, 1.98, .006), b(D_, -w / 2 + .01, w / 2 - .01, -.366, -.355, 1.80, 1.96, .002), b('so', -.05, .05, -.369, -.365, 1.86, 1.90, 0)] + _chan4(w / 2 - .07, .30)
    for s in (-1, 1):
        for z0, z1 in ((.17, .95), (.98, 1.78)): P += [b(I_, s * w / 4 - w / 4 + .012, s * w / 4 + w / 4 - .012, -.40, -.355, z0, z1, .008), b(D_, s * .055 - .012, s * .055 + .012, -.43, -.395, (z0 + z1) / 2 - .14, (z0 + z1) / 2 + .14, .004)]
    return P
def _ban_mat(w=1.8):
    P = [b(I_, -w / 2, w / 2, -.34, .36, .14, .80, .006), b(I_, -w / 2 - .01, w / 2 + .01, -.375, .375, .80, .85, .004), b(I_, -w / 2 - .01, w / 2 + .01, .355, .375, .845, .95, .003), b(D_, w / 2 - .33, w / 2 - .03, -.346, -.335, .20, .76, .002), b('so', w / 2 - .22, w / 2 - .14, -.349, -.345, .68, .71, 0)] + _chan4(w / 2 - .07, .29); n = 2 if w < 2 else 3; q = (w - .39) / n
    for i in range(n): x = -w / 2 + .03 + i * q; P += [b(I_, x, x + q - .015, -.372, -.335, .18, .77, .008), b(D_, x + .06, x + q - .075, -.392, -.368, .69, .715, .004)]
    return P
def _tu_com():
    P = [b(I_, -.36, .36, -.30, .34, .12, 1.62, .008), b(I_, -.33, .33, -.345, -.295, .30, 1.56, .008), b('inox', .25, .275, -.39, -.35, .80, 1.10, .006), b('inox', .25, .275, -.36, -.34, .82, .84, 0), b('inox', .25, .275, -.36, -.34, 1.06, 1.08, 0), c('inox', -.2, .05, .02, 1.61, 1.72)] + _chan4(.30, .26, .12) + [c('nhe', 0, -.342, .05, 1.38 - .008, 1.38 + .008, PI / 2)] + [c('inox', s * .345, -.325, .012, z, z + .09) for s in (-1,) for z in (.42, 1.34)]
    return P + _num(-.2, -.30, .21)
def _may_rua():
    P = [b(I_, -.33, .33, -.36, .36, .12, .84, .006), b(I_, -.33, .33, .20, .36, .835, 1.95, .004), b(I_, -.32, .32, -.35, .21, 1.02, 1.42, .012), b(D_, -.31, .31, -.33, .20, .845, .858, .002), b('nhe', -.25, .25, -.27, .17, .856, .875, .004), b('inox', -.34, .34, -.385, -.352, 1.05, 1.075, .005), b(D_, -.18, .18, -.365, -.355, .70, .79, .002), b('so', -.14, -.04, -.368, -.364, .73, .76, 0), c('inox', -.348, .10, .012, 1.06, 1.80), c('inox', .348, .10, .012, 1.06, 1.80), c('inox', 0, .10, .012, 1.79 - .36, 1.79 + .36, 0, PI / 2)] + [b('inox', s * .33 - .022, s * .33 + .022, -.37, .115, 1.055, 1.072, .003) for s in (-1, 1)] + _chan4(.27, .30, .12)
    P += [b(I_, -.05, .05, .09, .22, 1.70, 1.82, .004)]
    return P + [o_('su', -.18 + i * .055, -.05, .008, .11, .87, 1.0, 1) for i in range(7)]
def _chau_doi(w=1.6):
    P = [b(I_, -w / 2, w / 2, y0, y1, .81, .85, .003) for y0, y1 in ((-.35, -.25), (.20, .35))] + [b(I_, x0, x1, -.26, .21, .81, .85, .002) for x0, x1 in ((-w / 2, -w / 2 + .10), (-.05, .05), (w / 2 - .10, w / 2))] + [b(I_, -w / 2, w / 2, .33, .35, .845, 1.02, .003), b(I_, -w / 2, w / 2, -.35, -.335, .74, .815, .002)] + _chan4(w / 2 - .05, .30, .81) + [b(I_, -w / 2 + .04, w / 2 - .04, -.30, .30, .20, .225, .002)]
    for s in (-1, 1):
        x0, x1 = sorted((s * .05, s * (w / 2 - .10))); P += [b(I_, x0, x1, -.255, .205, .50, .51, 0), b('kinh_trong', x0 + .005, x1 - .005, -.25, .20, .505, .66, 0)] + [b(I_, *q, .50, .815, 0) for q in ((x0 - .003, x0 + .003, -.255, .205), (x1 - .003, x1 + .003, -.255, .205), (x0, x1, -.258, -.252), (x0, x1, .202, .208))]
    # vòi xả tráng cao, dây lò xo
    return P + [c('inox', 0, .27, .016, .845, 1.75), b('inox', -.012, .012, .02, .28, 1.735, 1.757, .006), c('inox', 0, .025, .015, 1.25, 1.75), c(D_, 0, .025, .024, 1.12, 1.26), c('inox', 0, .015, .010, 1.03, 1.27, .12), b('inox', -.010, .010, .02, .28, .985 + .07, 1.005 + .07, .003), c('inox', 0, .03, .010, .98, 1.06)] + [_vanh('inox', 0, .025, .016, 1.28 + i * .03, 1.29 + i * .03, .005) for i in range(14)]
def _ke_nan(w=1.2, h=1.8):
    P = [c('inox', sx * (w / 2 - .02), sy * .21, .013, .02, h) for sx in (-1, 1) for sy in (-1, 1)] + [c(D_, sx * (w / 2 - .02), sy * .21, .020, 0, .03) for sx in (-1, 1) for sy in (-1, 1)]
    for z in (.25, .72, 1.19, h - .10): P += [b('inox', -w / 2, w / 2, y - .006, y + .006, z - .02, z, .001) for y in (-.215, 0, .215)] + [b('inox', x - .003, x + .003, -.215, .215, z - .003, z + .003, 0) for x in [-w / 2 + .02 + i * .04 for i in range(int((w - .02) / .04))]] + [b('inox', s * (w / 2) - .012, s * (w / 2) + .0 + (.0 if s > 0 else .012), -.215, .215, z - .02, z, 0) for s in (-1, 1)]
    return P
def _ke_do(w=1.2, h=1.8):
    r = random.Random(5); P = _ke_nan(w, h)
    for z, ds in ((.253, ('may', 'may', 'nhe')), (.723, ('kinh_trong',) * 5), (1.193, ('nhe', 'thep', 'nhe', 'thep')), (h - .097, ('b4', 'b4', 'nhe'))):
        q = (w - .10) / len(ds)
        for i, m in enumerate(ds):
            x = -w / 2 + .05 + q * (i + .5)
            if m == 'kinh_trong': tp = ('hanh', 'ca_rot', 'giay', 'rau', 'nam')[i]; P += [c('nhe', x, 0, .078, z, z + .015), c(tp, x, 0, .074, z + .012, z + .16), c('kinh_trong', x, 0, .078, z + .014, z + .21), c('inox', x, 0, .080, z + .205, z + .23)]
            elif m == 'thep': P += _noi(.105, .17, x, 0, z, True)
            else: e = r.uniform(.16, .26); P += [b(m, x - q / 2 + .02, x + q / 2 - .02, -.17, .17, z, z + e, .012)] + ([b('go', x - q / 2 + .018, x + q / 2 - .018, -.172, .172, z + e - .03, z + e - .015, .004)] if m == 'may' else [b('giay', x - .05, x + .05, -.173, -.168, z + .05, z + .10, 0)])
    return P
def _dia(n, r=.13, x=0, y=0, z=0): return [o_('su', x, y, r * .55, r * .55, z + i * .011, z + i * .011 + .012, 1.8) for i in range(n)]
def _to(n, r=.085, x=0, y=0, z=0): return [o_('su', x, y, r * .5, r * .5, z + i * .021, z + i * .021 + .052, 2.0) for i in range(n)]
def _dia_mon(k=0):
    """Đĩa món ăn đã bày."""
    r = random.Random(k); P = [o_('su', 0, 0, .085, .085, 0, .010, 1.65), o_(('nam', 'giay', 'ca_rot')[k % 3], 0, 0, .072, .072, .008, .034, .55, .006)]; return P + [o_(('rau', 'ca_chua', 'rau', 'hanh')[i % 4], .043 * math.cos(i * 2.4 + k), .043 * math.sin(i * 2.4 + k), .018, .014, .020, .044 + .008 * r.random(), .5, .004) for i in range(9)]
DO.update({   # cao độ đặt đồ: mặt bàn .85, đáy chảo trên kiềng .843, kiềng bếp 6 họng .902, bếp hầm .53, giá dưới bàn .245
 'bep_chao': _bep_chao, 'bep_chao_1': lambda: _bep_chao(1), 'bep_6_hong': _bep_hong, 'bep_4_hong': lambda: _bep_hong(4), 'bep_ham': _bep_ham, 'bep_ran': _bep_ran, 'tu_mat_4_canh': _tu_mat, 'ban_mat': _ban_mat, 'ban_mat_2m4': lambda: _ban_mat(2.4), 'tu_com': _tu_com, 'may_rua_bat': _may_rua, 'chau_doi': _chau_doi,
 'ban_inox': lambda: _ban(1.8, .75), 'ban_inox_tuong': lambda: _ban(1.5, .70, .12), 'ban_inox_nho': lambda: _ban(.9, .70, .12), 'ke_nan': _ke_nan, 'ke_do_kho': _ke_do,
 'chao': lambda: _chao(), 'chao_xao': lambda: _chao() + [o_(('rau', 'ca_chua', 'ca_rot', 'nam')[i % 4], q * math.cos(i * 2.4), q * math.sin(i * 2.4), .026, .02, .012 + q * q * 1.6, .050 + q * q * 1.6, .6, .005) for i in range(26) for q in [.030 * math.sqrt(i)]], 'chao_phang': lambda: [o_('thep_den', 0, 0, .12, .12, 0, .012, 1), _vanh('thep_den', 0, 0, .116, .004, .05, .006, 1.12), b('thep_den', -.012, .012, -.36, -.118, .036, .048, .004)],
 'noi_lon': lambda: _noi(.21, .40), 'noi_lon_nap': lambda: _noi(.21, .40, nap=True), 'noi_vua': lambda: _noi(.13, .17, trong_='ca_chua'), 'noi_nho': lambda: _noi(.10, .11, nap=True), 'dia_chong': lambda: _dia(14), 'to_chong': lambda: _to(8),
 'thot': lambda: [b('thot_xanh', -.23, .23, -.16, .16, 0, .018, .006), b('inox', .02, .20, .02, .062, .018, .021, .001), b(D_, -.10, .025, .028, .056, .018, .036, .006)] + [o_('rau', -.12 + .035 * (i % 4), -.09 + .035 * (i // 4), .020, .015, .016, .034, .6, .004) for i in range(12)] + [o_('ca_chua', .10 + .035 * (i % 3), -.08 + .04 * (i // 3), .018, .018, .016, .024, 1) for i in range(6)],
 'khay_bung': lambda: [b('inox', -.24, .24, -.16, .16, 0, .012, .004)], 'thot_do': lambda: [b('thot_do', -.23, .23, -.16, .16, 0, .018, .006)], 'dia_mon_0': lambda: _dia_mon(0), 'dia_mon_1': lambda: _dia_mon(1), 'dia_mon_2': lambda: _dia_mon(2),
 'dao_nam_cham': lambda: [b('go', -.30, .30, -.018, 0, -.02, .02, .003)] + [q for i in range(6) for x in [-.25 + i * .10] for q in (b('inox', x - .016 + .002 * i, x + .016 - .002 * i, -.024, -.017, -.03, .14, .001), b(D_, x - .011, x + .011, -.030, -.014, -.13, -.028, .004))], 'muoi_treo': lambda: [c('inox', 0, -.05, .007, -.45, .45, 0, PI / 2)] + [b('inox', s * .42 - .008, s * .42 + .008, -.055, 0, -.008, .008, .001) for s in (-1, 1)] + [q for i in range(7) for x in [-.33 + i * .11] for q in (b('inox', x - .006, x + .006, -.054, -.048, -.27, .010, .001), (o_('inox', x, -.05, .036, .036, -.31, -.262, 1.05, .01) if i % 2 else b('inox', x - .036, x + .036, -.053, -.049, -.36, -.262, .002)))],
 'chai_gia_vi': lambda: [q for i, m in enumerate(('dau_an', 'thep_den', 'giay_do', 'dau_an', 'nhe')) for x in [-.16 + i * .08] for q in (c(m, x, 0, .028, 0, .17), o_(m, x, 0, .028, .028, .168, .205, .38), c(('do', 'do', 'nhe', 'b4', 'do')[i], x, 0, .012, .20, .235))],
 'den_giu_nong': lambda: [c(D_, 0, 0, .006, -.70, 0), o_('dong', 0, 0, .13, .13, -.90, -.69, .30, .006), o_('den', 0, 0, .10, .10, -.898, -.885)], 'ranh_san': lambda: [b(I_, -.60, .60, -.13, .13, .001, .006, .001)] + [b(D_, -.57 + i * .038, -.552 + i * .038, -.10, .10, .0055, .0075, 0) for i in range(31)],
 'xe_day': lambda: [b(I_, -.42, .42, -.25, .25, z, z + .022, .003) for z in (.25, .55, .84)] + [c('inox', sx * .40, sy * .23, .013, .09, .90) for sx in (-1, 1) for sy in (-1, 1)] + [c(D_, sx * .40, sy * .23 + .0, .045, -.014 + .045, .014 + .045, PI / 2) for sx in (-1, 1) for sy in (-1, 1)] + [b('inox', sx * .40 - .010, sx * .40 + .010, sy * .23 - .022, sy * .23 + .022, .045, .10, .002) for sx in (-1, 1) for sy in (-1, 1)] + [b('inox', .39, .41, -.23, .23, .885, .905, .004), b('inox', -.41, -.39, -.23, .23, .885, .905, .004)] + _dia(16, .13, -.22, 0, .862) + _to(7, .085, .08, 0, .862) + _to(6, .085, .27, .08, .862)})
def khay_gn(ds, x, y, z, goc=0, w=.176, d=.325, h=.10):
    """Dãy khay GN trên bàn: ds là danh sách tên vật liệu thực phẩm."""
    for i, m in enumerate(ds): q = (i - (len(ds) - 1) / 2) * (w + .006); a = math.radians(goc); dat(mau(f'gn_{m}_{i % 3}', _khay(m, w, d, h, hat=i % 3)), x + q * math.cos(a), y + q * math.sin(a), z, goc)
def chup_hut(x0, x1, y0, y1, h, z=2.05, cao=.50, ong=None):
    """Chụp hút inox vát mặt trước, phin lọc mỡ, đèn, ống gió lên trần. y1 là phía sát tường."""
    vs = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), (x0, y0, z + .12), (x1, y0, z + .12), (x1, y0 + .34, z + cao), (x0, y0 + .34, z + cao), (x1, y1, z + cao), (x0, y1, z + cao)]
    f = [(0, 1, 5, 4), (4, 5, 6, 7), (7, 6, 8, 9), (1, 2, 8, 6, 5), (0, 4, 7, 9, 3), (2, 3, 9, 8)]; me = bpy.data.meshes.new('chup'); me.from_pydata(vs, [], f); me.materials.append(M[I_]); dat(me)
    for q in ((x0, x1, y0, y0 + .03), (x0, x1, y1 - .03, y1), (x0, x0 + .03, y0, y1), (x1 - .03, x1, y0, y1)): hop(*q, z - .025, z + .01, 'inox')
    n = max(1, int((x1 - x0 - .1) / .5)); q = (x1 - x0 - .1) / n; ya, yb = y0 + .62, y1 - .06
    for i in range(n):      # phin lọc nghiêng: khung và lá
        xa = x0 + .05 + i * q; vs = []; fs = []
        def tam_(a0, a1, t0, t1, e):
            o = len(vs); vs.extend([(a, ya + (yb - ya) * t, z + .08 + .30 * t + s) for s in (e, e + .012) for a, t in ((a0, t0), (a1, t0), (a1, t1), (a0, t1))]); fs.extend([(o + 3, o + 2, o + 1, o), (o + 4, o + 5, o + 6, o + 7)] + [(o + k, o + (k + 1) % 4, o + 4 + (k + 1) % 4, o + 4 + k) for k in range(4)])
        tam_(xa, xa + q - .012, 0, 1, .012); [tam_(xa + .02 + k * .045, xa + .044 + k * .045, .04, .96, -.002) for k in range(int((q - .05) / .045))]; me = bpy.data.meshes.new('phin'); me.from_pydata(vs, [], fs); me.materials.append(M['inox']); dat(me)
    hop(x0 + .03, x1 - .03, y0 + .03, y0 + .64, z + .10, z + .115, I_); m = max(1, round((x1 - x0) / 1.4))
    for i in range(m): a = x0 + (x1 - x0) * (i + .5) / m; hop(a - .32, a + .32, y0 + .20, y0 + .36, z + .085, z + .101, 'den_trang'); den_mat(a, y0 + .32, z + .07, .6, .18, 14, (0, .1, -1), (1, .95, .88))
    for a in (ong or [(x0 + x1) / 2]): hop(a - .22, a + .22, y1 - .52, y1 - .12, z + cao - .01, h, I_); [hop(a - .235, a + .235, y1 - .535, y1 - .105, e, e + .025, 'inox') for e in (z + cao, h - .10)]
def ke_treo(x0, x1, y, z, sau=.32):
    """Kệ inox treo tường, tường ở y, kệ nhô về -y."""
    hop(x0, x1, y - sau, y, z, z + .025, I_); hop(x0, x1, y - .012, y, z + .02, z + .08, I_)
    for a in [x0 + .12 + (x1 - x0 - .24) * i / max(1, round((x1 - x0) / 1.2)) for i in range(max(1, round((x1 - x0) / 1.2)) + 1)]: me = bpy.data.meshes.new('ke_do'); me.from_pydata([(a + s, *q) for s in (-.012, .012) for q in ((y, z + .002), (y - sau + .04, z + .002), (y, z - .20))], [], [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)]); me.materials.append(M[I_]); dat(me)
def bang_ten_bep(t, phu, x, y, z, co=.20):
    chu(t, x, y, z, co, 'dong', .015); chu(phu, x, y, z - co * 1.05, co * .42, 'nhe', .006)

def bep_nha_hang(w=8.0, d=6.0, h=3.4, ten='BẾP THỰC HÀNH', phu='TRAINING KITCHEN'):
    """Bếp một chiều: nhận và trữ lạnh (phải) -> sơ chế (đảo giữa) -> nấu dưới chụp hút (tường sau) -> ra món (trái, trước) ; rửa bát ở góc trước, tách riêng."""
    vat_lieu_bep(); vo_phong(w, d, h, san='san_bep', cua=w - 1.45, cua_so=None, nhan='men_trang'); hop(0, w, d - .012, d, 0, 2.6, 'men_trang'); hop(w - .012, w, 0, d, 0, 2.6, 'men_trang')
    with khung(0, d - .02):      # dãy nấu, lưng áp tường sau
        do('bep_ham', .72, -.40); do('noi_lon', .72, -.43, 0, .53); do('bep_chao', 2.10, -.52); do('chao_xao', 1.625, -.55, 0, .843); do('chao', 2.575, -.55, 0, .843); do('bep_6_hong', 3.60, -.44); do('noi_vua', 3.30, -.26, 0, .902); do('noi_nho', 3.60, -.26, 20, .902); do('chao_phang', 3.90, -.62, 10, .902); do('noi_nho', 3.30, -.62, 70, .902); do('bep_ran', 4.52, -.44); do('ban_inox_nho', 5.42, -.37); khay_gn(('ca_rot', 'rau', 'nam'), 5.42, -.42, .85); do('tu_com', 6.30, -.36)
        chup_hut(.20, 5.02, -1.18, 0, h, ong=(1.4, 3.9)); hop(6.9, 7.98, -.02, 0, 0, 2.6, 'men_trang')
        with khung(5.42, -.005): do('dao_nam_cham', 0, 0, 0, 1.42)
        ke_treo(5.10, 6.0 - .13, 0, 1.78); do('noi_nho', 5.32, -.17, 30, 1.805); do('noi_vua', 5.65, -.17, 0, 1.805)
    # tường phải: tủ mát, kệ khô
    do('tu_mat_4_canh', w - .42, d - 1.35, -90); do('ke_do_kho', w - .28, 3.05, -90) if d >= 5.5 else None
    # đảo sơ chế
    for x in (3.0, 4.82): do('ban_inox', x, 2.75, 180)
    do('thot_do', 3.05, 2.98, 180, .85); do('thot', 4.70, 2.96, 180, .85); khay_gn(('rau', 'ca_chua', 'ca_rot', 'nam', 'hanh'), 3.95, 2.62, .85); do('chai_gia_vi', 2.42, 2.60, 0, .85); do('to_chong', 5.35, 2.62, 0, .85); do('noi_lon_nap', 3.35, 2.75, 0, .245); do('noi_vua', 2.75, 2.75, 0, .245); do('dia_chong', 4.75, 2.72, 0, .245); do('dia_chong', 5.05, 2.72, 0, .245); do('to_chong', 5.38, 2.74, 0, .245)
    # quầy ra món sát tường trái
    do('ban_mat', .40, 2.55, 90); [hop(.03, .36, 1.62, 3.48, z, z + .025, I_) for z in (1.32, 1.66)]; [hop(a, a + .025, y, y + .025, .94, 1.66, I_) for a in (.04, .32) for y in (1.64, 3.43)]
    [do(f'dia_mon_{i % 3}', .42, 1.95 + i * .36, i * 50, .85) for i in range(4)]; [do('dia_chong', .19, 1.85 + i * .32, 0, 1.345) for i in range(3)]; [do('to_chong', .19, 2.85 + i * .24, 0, 1.345) for i in range(3)]; [do('to_chong', .19, 1.85 + i * .24, 0, 1.685) for i in range(3)]; [do('dia_chong', .19, 2.70 + i * .32, 0, 1.685) for i in range(3)]
    # khu rửa ở góc trước trái
    with khung(0, .0, 0):
        do('chau_doi', 2.55, .38, 180); do('may_rua_bat', 1.35, .39, 180); do('ban_inox_nho', .54, .38, 180); do('dia_chong', .40, .36, 0, .85); do('to_chong', .74, .36, 0, .85)
    with khung(2.55, .0, 180): ke_treo(-.8, .8, 0, 1.88)
    [do('to_chong', 1.95 + i * .25, .17, 0, 1.905) for i in range(5)]
    do('xe_day', 5.35, 1.35, 8); [do('ranh_san', x, y) for x, y in ((2.1, 4.25), (4.6, 4.25), (2.4, 1.15))]
    with khung(.015, 3.95, 90): do('muoi_treo', 0, 0, 0, 1.75)
    [do('den_tam', x, y, z=h) for x in (1.6, 4.0, 6.4) for y in (1.0, 2.75)]; do('den_tam', 6.6, 4.6, z=h); den_mat(w / 2, 2.2, h - .12, w * .75, 2.4, 70, mau_=(1, .95, .87)); den_mat(w / 2, .2, 2.4, w * .7, 1.0, 24, (0, 1, -.25), (1, .96, .90))
    if ten: hop(5.05, w - .012, d - .026, d - .010, 2.62, h, 'tuong_xanh'); bang_ten_bep(ten, phu, 6.42, d - .045, 3.12, .24)
    return (w - .40, .28, 1.68), (3.1, 4.75, 1.18), 16
PHONG_MAU['bep'] = bep_nha_hang
