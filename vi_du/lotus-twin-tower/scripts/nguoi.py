"""Thư viện người: nam, nữ, trẻ em; áo dài, vest, đầm, thường phục, đồ bơi; nhiều dáng. Mỗi mẫu sinh riêng, không trùng. Đơn vị m, mặt hướng +y."""
import math, random
from mathutils import Vector as V
DA = [(.86, .64, .49), (.78, .55, .40), (.90, .70, .56), (.68, .46, .33)]; TOC = [(.02, .015, .012), (.05, .03, .02), (.13, .07, .035)]
AO = [(.85, .85, .83), (.08, .10, .18), (.55, .06, .08), (.12, .28, .42), (.75, .58, .30), (.16, .34, .24), (.80, .45, .42), (.32, .22, .42), (.88, .74, .60), (.10, .10, .11), (.62, .70, .76), (.78, .32, .12)]
AD = [(.80, .05, .07), (.93, .78, .34), (.94, .92, .90), (.70, .22, .42), (.06, .36, .42), (.45, .16, .52)]; QU = [(.06, .07, .11), (.14, .19, .30), (.32, .28, .24), (.05, .05, .05), (.55, .50, .42)]
def tao(bpy, i, kieu):
    R = random.Random(9000 + i * 7919); nam = i % 2 == 0; tre = kieu in ('pho', 'nha') and i % 7 == 3; B = {}
    da, toc = R.choice(DA), R.choice(TOC); bo = {'boi': 'boi', 'tiec': R.choice(('vest', 'thuong') if nam else ('dam', 'dam', 'aodai'))}.get(kieu) or ('thuong' if tre else R.choice(('thuong', 'thuong', 'vest', 'polo') if nam else ('aodai', 'dam', 'vay', 'thuong')))
    ao = R.choice(AD if bo == 'aodai' else AO); quan = (.92, .91, .88) if bo == 'aodai' else (tuple(c * .8 for c in ao) if bo == 'vest' else R.choice(QU))
    if bo == 'boi': ao = R.choice(((.05, .10, .30), (.75, .05, .10), (.02, .35, .38), (.05, .05, .06), (.95, .70, .05), (.40, .08, .45)))
    if bo == 'vest': ao = R.choice(((.05, .06, .09), (.10, .13, .20), (.30, .30, .32), (.33, .25, .18))); quan = ao
    dang = R.choice({'pho': ('di', 'di', 'di', 'chuyen', 'chup', 'dung'), 'tiec': ('nhay', 'nhay', 'nang', 'chuyen'), 'boi': ('dung', 'di', 'chuyen'), 'ngoi': ('ngoi',), 'nha': ('dung', 'di', 'nang', 'chuyen')}[kieu])
    def them(k, v, f): a = B.setdefault(k, ([], [])); o = len(a[0]); a[0].extend(tuple(q) for q in v); a[1].extend(tuple(o + z for z in q) for q in f)
    def vong(k, ds, n=14):               # các vòng elip (tâm, rx, ry) nối thành thân áo, tóc
        v = [(c[0] + rx * math.cos(2 * math.pi * j / n), c[1] + ry * math.sin(2 * math.pi * j / n), c[2]) for c, rx, ry in ds for j in range(n)]; m = len(ds)
        them(k, v, [(a * n + j, a * n + (j + 1) % n, (a + 1) * n + (j + 1) % n, (a + 1) * n + j) for a in range(m - 1) for j in range(n)] + [tuple(range(n))[::-1], tuple((m - 1) * n + j for j in range(n))])
    def cau(k, c, r, n=12): vong(k, [((c[0], c[1], c[2] + r[2] * math.sin(t)), max(r[0] * math.cos(t), .001), max(r[1] * math.cos(t), .001)) for t in [-math.pi / 2 + math.pi * q / 8 for q in range(9)]], n)
    def chi(k, a, b, ra, rb, n=10):
        a, b = V(a), V(b); u = (b - a).normalized(); s = u.orthogonal().normalized(); t = u.cross(s); L_ = (b - a).length; ds = [(-ra * .8, ra * .5), (-ra * .35, ra * .9), (0, ra), (L_, rb), (L_ + rb * .35, rb * .9), (L_ + rb * .8, rb * .5)]
        v = [a + u * h + (s * math.cos(2 * math.pi * j / n) + t * math.sin(2 * math.pi * j / n)) * r for h, r in ds for j in range(n)]; m = len(ds); them(k, v, [(q * n + j, q * n + (j + 1) % n, (q + 1) * n + (j + 1) % n, (q + 1) * n + j) for q in range(m - 1) for j in range(n)] + [tuple(range(n))[::-1], tuple((m - 1) * n + j for j in range(n))])
    r = lambda a, b: math.radians(R.uniform(a, b))
    h = {-1: [0, 0], 1: [0, 0]}; t = {-1: [r(-6, 8), r(5, 12), r(8, 22)], 1: [r(-6, 8), r(5, 12), r(8, 22)]}; nga = r(-2, 3); vay_ = 0      # chân: gập hông, gập gối; tay: đưa trước, dang, gập khuỷu
    if dang == 'di': p = R.uniform(.55, 1) * R.choice((-1, 1)); h = {-1: [p * .42, .12 + max(-p, 0) * .55], 1: [-p * .42, .12 + max(p, 0) * .55]}; t[-1][0], t[1][0] = -p * .5, p * .5; t[-1][2] = t[1][2] = r(15, 40); nga = r(2, 5)
    elif dang == 'chuyen': s = R.choice((-1, 1)); t[s] = [r(18, 45), r(10, 25), r(55, 95)]; h[s] = [r(3, 9), r(6, 16)]; t[-s] = R.choice(([r(-5, 5), r(8, 14), r(10, 20)], [r(-18, -8), r(28, 38), r(70, 95)]))
    elif dang == 'chup': t = {q: [r(62, 74), r(-6, 0), r(58, 75)] for q in (-1, 1)}
    elif dang == 'nang': s = R.choice((-1, 1)); t[s] = [r(40, 75), r(8, 22), r(55, 80)]
    elif dang == 'nhay': t = {q: [r(60, 165), r(5, 45), r(15, 90)] for q in (-1, 1)}; h = {q: [r(-8, 32), r(8, 50)] for q in (-1, 1)}; nga = r(-9, 9); vay_ = r(-12, 12)
    elif dang == 'ngoi': h = {q: [r(80, 90), r(78, 95)] for q in (-1, 1)}; t = {q: [r(15, 40), r(3, 12), r(40, 80)] for q in (-1, 1)}; nga = r(-12, 2)
    dai_vay = bo == 'dam' and i % 3 == 0
    if dai_vay and dang != 'ngoi': h = {q: [h[q][0] * .3, h[q][1] * .3] for q in h}
    sv, eo, ho = (.205, .150, .155) if nam else (.170, .115, .165); sv, eo, ho = (.15, .125, .13) if tre else (sv, eo, ho); da_chan = bo in ('dam', 'vay', 'boi'); lx = math.sin(vay_)
    P0 = V((0, 0, .93)); G = lambda x, y, z: V((x + lx * (z - .93), y * math.cos(nga) + (z - .93) * math.sin(nga), .93 + (z - .93) * math.cos(nga))); thap = 9
    for s in (-1, 1):
        a, k = h[s]; hp = V((s * ho * .56, 0, .90)); kn = hp + V((s * .01, math.sin(a), -math.cos(a))) * .43; an = kn + V((0, math.sin(a - k), -math.cos(a - k))) * .41; kq = 'da' if da_chan else 'quan'; rg = 1.25 if bo == 'aodai' else 1
        chi(kq, hp, kn, .083 if nam else .080, .058 * rg); chi(kq, kn, an, .055 * rg, (.046 if kq == 'quan' else .036) * rg); thap = min(thap, an.z)
        d_ = V((0, math.cos(a - k), math.sin(a - k))); chi('da' if bo == 'boi' else 'giay', an - V((0, 0, .035)) - d_ * .03, an - V((0, 0, .055)) + d_ * .15, .040, .032)
        if bo == 'boi' and nam: chi('ao', hp, hp + (kn - hp) * .55, .095, .085)
        f, b, e = t[s]; sh = G(s * (sv - .015), 0, 1.40); di = lambda q, c: V((s * math.sin(c), math.sin(q) * math.cos(c), -math.cos(q) * math.cos(c))); el = sh + di(f, b) * .28; wr = el + di(f + e, b * .4 - .15 * (e > .8)) * .25; dai_ = bo in ('vest', 'aodai') or (bo == 'thuong' and i % 3 == 0); tr = bo in ('boi', 'dam') and bo != 'aodai'
        chi('da' if tr else 'ao', sh, el, .050 if nam else .040, .040 if nam else .032); chi('ao' if dai_ else 'da', el, wr, .036 if nam else .030, .027); cau('da', wr + (wr - el).normalized() * .06, (.032, .036, .045), 8)
        if (dang == 'nang' and f > .6): c = wr + (wr - el).normalized() * .09; vong('ly', [((c.x, c.y, c.z - .02), .012, .012), ((c.x, c.y, c.z + .03), .034, .034), ((c.x, c.y, c.z + .11), .030, .030)], 8)
    if dang == 'chup': c = G(0, .42, 1.50); them('may', [c + V((x, y, z)) for x in (-.08, .08) for y in (0, .012) for z in (-.04, .04)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (1, 5, 7, 3), (0, 2, 6, 4)])
    than = [(G(0, 0, .86), ho * .92, .105), (G(0, 0, .95), ho, .118), (G(0, .005, 1.10), eo, .092), (G(0, .012 if nam else .022, 1.27), sv * .88, .112 if nam else .118), (G(0, 0, 1.38), sv * .92, .092), (G(0, 0, 1.44), sv * .5, .062)]
    if bo == 'boi' and nam: vong('ao', than[:2]); vong('da', than[1:])
    elif bo == 'boi': vong('ao', than[:4]); vong('da', than[3:])
    elif bo in ('thuong', 'polo') or tre: vong('quan', than[:2]); vong('ao', [(G(0, 0, .90), ho * 1.05, .126)] + than[1:])
    elif bo == 'vay': vong('ao', than[1:]); vong('quan', [(V((0, .05 if dang == 'ngoi' else 0, .50 if dang != 'ngoi' else .84)), ho * 1.65, .22 if dang != 'ngoi' else .20)] + [(than[1][0], ho * 1.03, .125), (than[2][0], eo * 1.05, .098)])
    elif bo == 'dam': z_ = (.10 if i % 3 == 0 else .52) if dang != 'ngoi' else .84; vong('ao', [(V((lx * -.3, 0, z_)), ho * (2.1 if z_ < .2 else 1.6), .28 if z_ < .2 else .21), (V((0, 0, (z_ + .95) / 2)), ho * 1.3, .165)] + than[1:4]); vong('da', than[3:])
    elif bo == 'vest': vong('ao', [(G(0, 0, .80), ho * 1.12, .135)] + [(c, x * 1.07, y * 1.08) for c, x, y in than[1:]]); them('trang', [G(-.045, .128, 1.40), G(.045, .128, 1.40), G(0, .145, 1.14)], [(0, 1, 2)]); them('do', [G(-.012, .134, 1.39), G(.012, .134, 1.39), G(.016, .150, 1.2), G(0, .152, 1.16), G(-.016, .150, 1.2)], [(0, 1, 2, 3, 4)])
    else:                                # áo dài: thân ôm, hai tà bay
        vong('ao', than[1:]); chi('ao', G(0, 0, 1.42), G(0, 0, 1.49), .052, .048)
        for q in (-1, 1): b_ = R.uniform(.03, .16) * (1.6 if dang in ('di', 'nhay') else .7); z_ = .22 if dang != 'ngoi' else .50; vv = []; [vv.extend([V((x * (1 + .25 * w), q * (.122 + (.30 if dang == 'ngoi' and q > 0 else b_) * w + .012 * math.sin(6 * w + 3 * x)), .97 + (z_ - .97) * w)) for x in (-ho * .92, -ho * .3, ho * .3, ho * .92)]) for w in [k / 7 for k in range(8)]]; them('ao', vv, [(4 * a + j, 4 * a + j + 1, 4 * a + j + 5, 4 * a + j + 4) for a in range(7) for j in range(3)])
    hd = 1.22 if tre else 1; c = G(0, .012, 1.615 if tre else 1.60); chi('da', G(0, 0, 1.43), G(0, .008, 1.52), .046 if nam else .038, .044); cau('da', c, (.074 * hd, .090 * hd, .112 * hd), 14); cau('da', c + V((0, .088 * hd, -.012)), (.012, .018, .018), 6)
    cau('toc', c + V((0, -.020, .030)), (.082 * hd, .092 * hd, .100 * hd), 14)
    if not nam: k = i // 2 % 3; (vong('toc', [(c + V((0, -.075, -.34 if k == 0 else -.18)), .060, .022), (c + V((0, -.070, -.10)), .085, .040), (c + V((0, -.045, .02)), .083, .065)]) if k < 2 else cau('toc', c + V((0, -.105, .055)), (.045, .045, .045), 8))
    if bo == 'aodai' and kieu == 'pho' and i % 4 == 1: vong('non', [(c + V((0, -.01, .045)), .215, .215), (c + V((0, -.01, .215)), .004, .004)], 24)
    tl = {True: R.uniform(.64, .80), False: R.uniform(.97, 1.05) if nam else R.uniform(.90, .97)}[tre]; dz = .47 if dang == 'ngoi' else thap - .075; mau = dict(da=da, toc=toc, ao=ao, quan=quan, giay=R.choice(((.05, .04, .04), (.8, .78, .75), (.25, .13, .07))), trang=(.9, .9, .9), do=R.choice(((.5, .02, .04), (.05, .1, .3), (.6, .45, .1))), ly=(1, .82, .4), may=(.7, .85, 1), non=(.86, .76, .52)); vv, ff, mi, ms = [], [], [], []
    for k, (v, f) in B.items():
        o = len(vv); vv += [(x * tl, y * tl, (z - (dz + .43 if dang == 'ngoi' else dz)) * tl) for x, y, z in v]; ff += [tuple(o + q for q in z) for z in f]; mi += [len(ms)] * len(f)
        a = bpy.data.materials.new('ng'); a.use_nodes = True; b = a.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*[q ** 1.5 for q in mau[k]], 1); b.inputs['Roughness'].default_value = .5 if k in ('da', 'toc') else .75
        if k in ('may', 'ly'): b.inputs['Emission Color'].default_value = (*mau[k], 1); b.inputs['Emission Strength'].default_value = 1.6 if k == 'may' else .5
        ms.append(a)
    me = bpy.data.meshes.new(f'nguoi_{kieu}{i}'); me.from_pydata(vv, [], ff); [me.materials.append(a) for a in ms]; me.polygons.foreach_set('material_index', mi); me.polygons.foreach_set('use_smooth', [True] * len(ff)); return me, dang
