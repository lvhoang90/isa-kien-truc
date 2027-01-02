# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Bộ nhận diện Mắt Gió - The Window: dấu cánh gió, chữ, biểu tượng, hoa văn theo trường gió."""
import math, os, numpy as np, unicodedata, random; from fontTools.ttLib import TTFont; from fontTools.pens.svgPathPen import SVGPathPen; from fontTools.pens.transformPen import TransformPen; from fontTools.pens.boundsPen import BoundsPen
from dau import vien, mat
SAU, GOM, LAM, DONG, HOA, SUONG = '#0E3B43', '#F6F2EA', '#2F7F86', '#B8643A', '#C2255C', '#CFE3E1'
SANG = (SAU, LAM, DONG, HOA); TOI = ('#F4EFE6', '#9ED3D0', '#E39A6B', '#F0568A'); FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'phong', 'josefin-sans-%s-%d-normal.woff2')
_T = {w: [TTFont(FD % (s, w)) for s in ('latin', 'vietnamese')] for w in (300, 400, 600)}
_ts = np.linspace(-math.pi / 2, 1.5 * math.pi, 1441); _P = np.array([vien(t) for t in _ts]); _L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(_P, axis=0), axis=1))]; goc = lambda s: float(np.interp((s % 1) * _L[-1], _L, _ts))
def canh(N=11, xoay=.9, mo=.74, cong=.6, a=12.5, b=17):
    """N cánh gió chia đều theo chu vi; đáy ở viền nhà, mũi chạm mi mắt."""
    o = []
    for i in range(N):
        s0, s1 = i / N, (i + mo) / N; t0, t1 = goc(s0), goc(s1); arc = [vien(goc(s0 + (s1 - s0) * k / 12)) for k in range(13)]; e = mat(t0 + xoay, a, b)
        q = lambda t: vien(t + xoay * .5) * (1 - cong) + mat(t + xoay * .5, a, b) * cong; m1, m2 = q(t0), q(t1); o.append((goc((s0 + s1) / 2), 'M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in arc) + f'Q{m2[0]:.2f} {m2[1]:.2f} {e[0]:.2f} {e[1]:.2f}Q{m1[0]:.2f} {m1[1]:.2f} {arc[0][0]:.2f} {arc[0][1]:.2f}Z'))
    return o
def dau(C=SANG, **k):
    C = (C,) * 4 if isinstance(C, str) else C; ys = lambda t: math.sin(t)
    return ''.join(f'<path d="{d}" fill="{C[3] if ys(t) > .8 else C[2] if ys(t) > .25 else C[1] if ys(t) > -.45 else C[0]}"/>' for t, d in canh(**k))
NHO = dict(N=7, mo=.66, xoay=.9, a=13, b=17)
def chu(s, x, y, co, m, w=600, gian=0.):
    """y là đường chân chữ, co là cỡ chữ."""
    o = ''; x0 = x
    for c in s:
        f = next((f for f in _T[w] if ord(c) in f.getBestCmap()), None); assert f, c; g = f.getBestCmap()[ord(c)]; k = co / f['head'].unitsPerEm; G = f.getGlyphSet(); sp = SVGPathPen(G, ntos=lambda v: f'{v:.2f}'); G[g].draw(TransformPen(sp, (k, 0, 0, -k, x, y))); o += f'<path fill="{m}" d="{sp.getCommands()}"/>'; x += f['hmtx'][g][0] * k + gian * co
    return o, x - x0 - gian * co
def svg(w, h, r, nen=None, x0=0, y0=0): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.1f} {y0:.1f} {w:.1f} {h:.1f}">' + (f'<rect x="{x0}" y="{y0}" width="{w:.1f}" height="{h:.1f}" fill="{nen}"/>' if nen else '') + r + '</svg>'
def ten(x, y, m, m2, giua=False):
    a, wa = chu('mắt gió', 0, 0, 62, m, 600, -.01); b, wb = chu('THE WINDOW', 0, 0, 17.5, m2, 600, .2); W = max(wa, wb); dx = lambda w: x + ((W - w) / 2 if giua else 0)
    return f'<g transform="translate({dx(wa):.2f} {y})">{a}</g><g transform="translate({dx(wb) + (0 if giua else 2):.2f} {y + 34})">{b}</g>', W
def ngang(C=SANG, m=SAU, m2=HOA): o, w = ten(92, 72, m, m2); return svg(92 + w + 2, 116, f'<g transform="translate(-12 -1)">{dau(C)}</g>' + o, y0=1)
def doc(C=SANG, m=SAU, m2=HOA): o, w = ten(0, 196, m, m2, True); return svg(w + 6, 232, f'<g transform="translate({w / 2 - 50:.2f} -2)">{dau(C)}</g>' + o, x0=-2)
# ---- biểu tượng: nét 3,6 đầu tròn, một cánh gió màu hoa giấy
def la(x, y, s, g, m): return f'<path transform="translate({x} {y}) rotate({g}) scale({s})" d="M0 -10Q9 -1 1 10Q-5 1 0 -10Z" fill="{m}"/>'
def N_(d, m): return f'<path d="{d}" fill="none" stroke="{m}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
def bieu(A, B): return [
 ('Sảnh đón', N_('M12 56V30C12 16 20 8 32 8S52 16 52 30V56M6 56H58', A) + la(32, 39, 1.25, 20, B)),
 ('Làm việc', N_('M12 14C12 11 14 10 16 10H48C50 10 52 11 52 14V38H12ZM5 47H59C58 52 55 54 51 54H13C9 54 6 52 5 47Z', A) + la(32, 24, .85, 55, B)),
 ('Phòng họp', N_('M18 32A14 14 0 1 0 46 32A14 14 0 1 0 18 32M22 9C28 6 36 6 42 9M22 55C28 58 36 58 42 55M9 22C6 28 6 36 9 42M55 22C58 28 58 36 55 42', A) + la(32, 32, .95, 30, B)),
 ('Hội nghị', N_('M8 10H56V32C40 37 24 37 8 32ZM12 56C12 47 24 47 24 56M26 56C26 47 38 47 38 56M40 56C40 47 52 47 52 56', A) + la(32, 21, .8, 60, B)),
 ('Ăn uống', N_('M8 32H56C56 46 46 54 32 54S8 46 8 32ZM24 60H40', A) + la(26, 16, .9, 15, B) + la(39, 17, .75, 15, B)),
 ('Cầu ngắm cảnh', N_('M6 40H58M6 28C20 24 44 24 58 28M14 27V40M26 25V40M38 25V40M50 27V40M10 52C18 46 22 58 32 52S46 46 54 52', A) + la(32, 12, .9, 75, B)),
 ('Vườn hoa giấy', N_('M32 58V34M32 46C24 46 19 42 18 35M32 42C40 42 45 38 46 31', A) + la(32, 20, 1, 0, B) + la(21, 23, .9, -60, B) + la(43, 21, .9, 60, B)),
 ('Thang bộ', N_('M8 56H20V44H32V32H44V20H56', A) + la(20, 24, 1, 40, B)),
 ('Thang máy', N_('M16 8H48C51 8 53 10 53 13V51C53 54 51 56 48 56H16C13 56 11 54 11 51V13C11 10 13 8 16 8ZM32 8V56', A) + la(21.5, 30, .8, 15, B) + la(42.5, 34, .8, 195, B)),
 ('Ban điều hành', N_('M20 36V15C20 10 23 8 28 8H36C41 8 44 10 44 15V36M11 28V42C11 44 12 45 14 45H50C52 45 53 44 53 42V28M32 45V56M21 56H43', A) + la(32, 25, .95, 20, B)),
 ('Gió tươi', N_('M6 22H38C47 22 47 9 38 9C34 9 31 11 31 15M6 33H50C60 33 60 48 50 48C46 48 43 46 43 42M6 44H28C35 44 35 56 28 56C25 56 22 54 22 51', A) + la(54, 19, .85, 50, B)),
 ('Che nắng', N_('M32 20A12 12 0 1 0 32.1 20M32 6V11M10 15L14 19M54 15L50 19', A) + la(32, 32, .8, 25, B) + N_('M8 56L18 50M24 58L36 50M42 58L56 50', A))]
def truong(w, h, mats, o, C, seed=2, kin=1.):
    """Hoa văn gió: mỗi cánh quay theo hướng gió lượn quanh các con mắt, gần mắt thì nhỏ lại."""
    q = random.Random(seed); s = ''; ny = int(h / (o * .86)) + 2
    for j in range(ny):
        for i in range(int(w / o) + 2):
            x, y = i * o + (o / 2 if j % 2 else 0), j * o * .86; vx, vy = .35, -.1; dm = 9.
            for cx, cy, r in mats: dx, dy = x - cx, (y - cy) / 1.3; R = math.hypot(dx, dy) / r; dm = min(dm, R); k = 1.6 / (R * R + .15); vx += k * (-dy * .92 - dx * .4) / (r * max(R, .1)); vy += k * (dx * .92 - dy * .4) / (r * max(R, .1))
            if dm < 1: continue
            sc = o / 20 * min(1., .35 + .42 * (dm - 1)) * kin; yy = (y / h); c = C[3] if dm < 1.9 else C[2] if dm < 2.9 else C[1] if q.random() < .55 else C[0]; s += la(round(x, 1), round(y, 1), round(sc, 3), round(math.degrees(math.atan2(vy, vx)) + 90), c)
    return svg(w, h, s)
if __name__ == '__main__':
    for D in ('ra/logo', 'ra/icon', 'ra/hoa-van'): os.makedirs(D, exist_ok=True)
    w = lambda f, s: open(f'ra/{f}.svg', 'w').write(s)
    w('logo/logo-ngang-nen-sang', ngang()); w('logo/logo-ngang-nen-toi', ngang(TOI, GOM, TOI[3])); w('logo/logo-doc-nen-sang', doc()); w('logo/logo-doc-nen-toi', doc(TOI, GOM, TOI[3])); w('logo/logo-mot-mau-dam', ngang(SAU, SAU, SAU)); w('logo/logo-mot-mau-trang', ngang('#FFFFFF', '#FFFFFF', '#FFFFFF'))
    w('logo/dau-nen-sang', svg(100, 120, dau())); w('logo/dau-nen-toi', svg(100, 120, dau(TOI))); w('logo/dau-co-nho-16-32px', svg(100, 120, dau(**NHO))); w('logo/ung-dung', svg(100, 100, f'<rect width="100" height="100" rx="22" fill="{SAU}"/><g transform="translate(14 7) scale(.72)">{dau(TOI, **NHO)}</g>'))
    w('hoa-van/hoa-van-gio-sang', truong(1200, 600, [(330, 330, 70), (900, 260, 50)], 26, SANG)); w('hoa-van/hoa-van-gio-toi', truong(1200, 600, [(330, 330, 70), (900, 260, 50)], 26, TOI))
    for i, (t, s) in enumerate(bieu(SAU, HOA)): n = unicodedata.normalize('NFD', t.replace('Đ', 'D').replace('đ', 'd')).encode('ascii', 'ignore').decode().lower().replace(' ', '-'); w(f'icon/icon-{i + 1:02d}-{n}', svg(64, 64, s))
