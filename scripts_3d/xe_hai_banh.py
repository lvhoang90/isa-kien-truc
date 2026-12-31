# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Xe hai bánh của phố Việt: xe tay ga, xe số, xích lô. Mẫu tự dựng, không nhãn hiệu.
    xe_ga(x, y, goc, mau)   xe_so(...)   xich_lo(...)   bai_xe(x0, y0, dx, dy, n)   goc = 0 đầu xe hướng +x"""
import math, random
from nen3d import *
import nen3d as K_
from xe_may import _cr, _ghep
C_, S_, PI = math.cos, math.sin, math.pi
SON = dict(do=(.42, .018, .016), trang=(.78, .78, .76), den=(.012, .013, .016), xanh=(.02, .09, .30), bac=(.40, .42, .44), kem=(.62, .55, .40), ngoc=(.10, .34, .33))
def _vl(m):
    k = 'xhb_' + m
    if k not in M: q = vl(k, SON[m], .22, .05); i = q.node_tree.nodes['Principled BSDF'].inputs; i['Coat Weight'].default_value = 1; i['Coat Roughness'].default_value = .04; q['be_mat'] = 'khong'; M[k] = q
    for t, c_, r, k_ in (('yen_xe', (.018, .016, .015), .55, 0), ('lop_xe', (.016, .016, .017), .85, 0), ('kim_xe', (.55, .56, .57), .28, 1), ('bat_xl', (.03, .13, .10), .8, 0)):
        if t not in M: M[t] = vl(t, c_, r, k_); M[t]['be_mat'] = 'khong'
    return k
def _vo(m, T, n=14):
    """Vỏ xe trơn: T = [(x, giữa z, nửa rộng y, nửa cao z)], tiết diện bầu dục vuông."""
    s = lambda v: abs(v) ** .72 * (1 if v >= 0 else -1); return luoi_(m, *_ghep([[(x, w * s(C_(2 * PI * j / n)), z + h * s(S_(2 * PI * j / n))) for j in range(n)] for x, z, w, h in _cr(T, 5)]))
def _banh(x, r, w=.05, nan=10):
    q = [luoi_('lop_xe', *(lambda V: (V, [(i * 8 + j, i * 8 + (j + 1) % 8, ((i + 1) % 36) * 8 + (j + 1) % 8, ((i + 1) % 36) * 8 + j) for i in range(36) for j in range(8)]))([(x + (r - w + w * C_(2 * PI * j / 8)) * C_(2 * PI * i / 36), w * S_(2 * PI * j / 8), r + (r - w + w * C_(2 * PI * j / 8)) * S_(2 * PI * i / 36)) for i in range(36) for j in range(8)]))]
    return q + [c('kim_xe', x, 0, .055, r - .07, r + .07, PI / 2)] + [tt('kim_xe', (x + .04 * C_(a), 0, r + .04 * S_(a)), (x + (r - 1.6 * w) * C_(a), 0, r + (r - 1.6 * w) * S_(a)), .022 if nan < 12 else .006, .03 if nan < 12 else .006) for a in [2 * PI * i / nan for i in range(nan)]]
def _tay_lai(m, x, z, w=.33): return [tt('kim_xe', (x, -w, z), (x, w, z), .022, 0, 8)] + [tt('yen_xe', (x, e * w, z), (x - .02, e * (w - .12), z), .036, 0, 10) for e in (-1, 1)] + [tt('kim_xe', (x + .02, e * .22, z), (x + .0, e * .30, z + .20), .010, 0, 6) for e in (-1, 1)] + [_vo('yen_xe', [(x - .012, z + .24, .05 * 0 + .03, .035), (x + .0, z + .24, .06, .045), (x + .02, z + .24, .045, .035)], 12) if 0 else o_('yen_xe', x, e * .31, .025, .055, z + .20, z + .28, .9, .01) for e in (-1, 1)]
def _ga(m):
    k = _vl(m); q = _banh(-.62, .235, .055) + _banh(.66, .235, .05)
    q += [_vo(k, [(-.98, .74, .03, .02), (-.86, .73, .10, .08), (-.55, .66, .155, .14), (-.20, .56, .14, .15), (.0, .44, .10, .09)]), _vo('yen_xe', [(-.80, .83, .09, .02), (-.68, .845, .135, .045), (-.35, .825, .145, .05), (.02, .79, .10, .04), (.10, .76, .05, .015)]), b('yen_xe', -.12, .46, -.14, .14, .27, .315, .03), b(k, -.10, .44, -.165, .165, .20, .275, .04)]
    q += [_vo(k, [(.40, .33, .15, .06), (.46, .52, .20, .17), (.50, .74, .17, .15), (.52, .93, .11, .07), (.53, 1.00, .06, .02)]), _vo(k, [(.40, .485, .05, .03), (.55, .51, .065, .035), (.70, .50, .065, .035), (.88, .42, .05, .025)]), _vo(k, [(.43, 1.02, .09, .04), (.50, 1.05, .13, .065), (.58, 1.04, .08, .05)]), o_('den_pha' if 'den_pha' in M else 'kim_xe', .60, 0, .02, .065, 1.0, 1.08, .8), tt('kim_xe', (.66, .07, .24), (.55, .07, .62), .035, 0, 8), tt('kim_xe', (.66, -.07, .24), (.55, -.07, .62), .035, 0, 8)]
    q += _tay_lai(m, .44, 1.05) + [tt('kim_xe', (-.35, -.17, .30), (-.95, -.19, .36), .10, 0, 14), b('yen_xe', -.80, -.30, .05, .15, .22, .42, .04), b('den_hau' if 'den_hau' in M else k, -.99, -.95, -.07, .07, .70, .76, .01), tt('kim_xe', (-.60, .05, .82), (-.98, .05, .86), .018, 0, 8), tt('kim_xe', (-.60, -.05, .82), (-.98, -.05, .86), .018, 0, 8), b('xhb_trang' if 'xhb_trang' in M else 'yen_xe', -1.01, -1.0, -.09, .09, .48, .60, .003), tt('kim_xe', (-.28, .10, .24), (-.40, .20, .01), .02, 0, 8)]; return q
def _so(m):
    k = _vl(m); q = _banh(-.60, .29, .035, 24) + _banh(.62, .29, .032, 24)
    q += [_vo(k, [(-.92, .74, .02, .015), (-.70, .70, .08, .06), (-.35, .62, .10, .10), (-.05, .55, .07, .10), (.18, .60, .06, .07), (.40, .78, .05, .06)]), _vo('yen_xe', [(-.78, .81, .08, .015), (-.62, .82, .12, .035), (-.25, .795, .125, .04), (.05, .77, .07, .02)]), b('kim_xe', -.16, .14, -.10, .10, .28, .46, .04), tt('kim_xe', (-.05, 0, .36), (.24, 0, .38), .11, 0, 14), _vo(k, [(.34, .40, .13, .10), (.40, .58, .20, .17), (.44, .78, .12, .10), (.46, .90, .06, .03)]), _vo(k, [(.34, .55, .03, .02), (.55, .60, .05, .025), (.80, .56, .045, .02), (.90, .46, .035, .015)]), _vo(k, [(.40, .97, .07, .03), (.48, 1.0, .10, .055), (.56, .98, .06, .04)]), o_('den_pha' if 'den_pha' in M else 'kim_xe', .57, 0, .015, .05, .95, 1.02, .8)]
    q += [tt('kim_xe', (.62, e * .06, .29), (.48, e * .06, .80), .03, 0, 8) for e in (-1, 1)] + [tt('kim_xe', (-.60, e * .11, .29), (-.45, e * .11, .66), .035, 0, 8) for e in (-1, 1)] + _tay_lai(m, .42, 1.0) + [tt('kim_xe', (.05, -.12, .26), (-.95, -.14, .32), .06, 0, 12), b('den_hau' if 'den_hau' in M else k, -.94, -.90, -.05, .05, .68, .73, .01), tt('kim_xe', (-.10, .10, .22), (-.18, .22, .01), .018, 0, 8)]; return q
def _xl():
    k = _vl('ngoc'); q = [luoi_(p[1], [(x, y + dy, z) for x, y, z in p[2]], p[3]) if p[0] == 'm' else p for dy in (0,) for p in _banh(-1.05, .33, .022, 30)]
    for e in (-1, 1): q += [('m', p[1], [(x, y + e * .52, z) for x, y, z in p[2]], p[3], p[4]) if p[0] == 'm' else (p[0], p[1], *(((v[0], v[1] + e * .52, v[2]) if isinstance(v, tuple) else v) for v in p[2:])) if p[0] == 't' else c('kim_xe', .55, e * .52, .05, .28, .38, PI / 2) for p in _banh(.55, .33, .022, 30)]
    q += [b(k, .10, .75, -.46, .46, .38, .44, .02), b('bat_xl', .12, .66, -.42, .42, .44, .56, .05), b('bat_xl', .02, .12, -.42, .42, .50, 1.06, .04), b(k, .75, 1.15, -.36, .36, .20, .24, .02)] + [tt('kim_xe', (.10, e * .47, .74), (.78, e * .47, .70), .035, 0, 10) for e in (-1, 1)] + [tt('kim_xe', (.75, e * .40, .40), (1.0, e * .34, .24), .03, 0, 8) for e in (-1, 1)]
    P = [(-.04 + .56 * (1 - C_(a)), 1.06 + .52 * S_(a)) for a in [PI / 2 * i / 8 for i in range(9)]]; q.append(('v', 'bat_xl', [(x, y, z) for x, z in P for y in (-.47, .47)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(8)], .01))
    return q + [tt(k, (.05, 0, .42), (-.55, 0, .45), .045, 0, 10), tt(k, (-.55, 0, .45), (-1.05, 0, .33), .035, 0, 10), tt(k, (-.55, 0, .45), (-.70, 0, .98), .04, 0, 10), tt(k, (-.66, 0, .85), (-1.05, 0, .33), .03, 0, 10), b('yen_xe', -.86, -.58, -.10, .10, .98, 1.05, .03), tt('kim_xe', (0, -.30, 1.10), (0, .30, 1.10), .03, 0, 10)]
def _d(t, f, x, y, g, z): return dat(mau(t, f() if t not in K_._MAU else []), x, y, z, g)
def xe_ga(x, y, goc=0, mau_='do', z=0): _vl('trang'); return _d('xe_ga_' + mau_, lambda: _ga(mau_), x, y, goc, z)
def xe_so(x, y, goc=0, mau_='xanh', z=0): return _d('xe_so_' + mau_, lambda: _so(mau_), x, y, goc, z)
def xich_lo(x, y, goc=0, z=0): return _d('xich_lo', _xl, x, y, goc, z)
def bai_xe(x0, y0, dx, dy, n, goc=90, z=0, hat=3):
    """Dãy xe máy dựng chân chống, cách đều (dx, dy), xe lệch nhau chút ít."""
    R = random.Random(hat)
    for i in range(n): f = R.choice((xe_ga, xe_ga, xe_so)); o = f(x0 + dx * i, y0 + dy * i + R.uniform(-.08, .08), goc + R.uniform(-6, 6), R.choice(('do', 'trang', 'den', 'den', 'xanh', 'bac', 'kem')), z); o.rotation_mode = 'XYZ'; o.matrix_world = o.matrix_world @ Matrix.Rotation(math.radians(-7), 4, 'X')
