# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Sinh trọn bộ nhận diện: dấu, chữ, biểu tượng, họa tiết. Đổi TEN để ra tên khác."""
import math, os, sys; from fontTools.ttLib import TTFont; from fontTools.pens.svgPathPen import SVGPathPen; from fontTools.pens.transformPen import TransformPen; from fontTools.pens.boundsPen import BoundsPen
from dau import dau, d
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'assets', ''); F = TTFont(A + 'BeVietnamPro-ExtraBold.ttf'); GS = F.getGlyphSet(); CM = F.getBestCmap(); HM = F['hmtx']; U = F['head'].unitsPerEm; CH = F['OS/2'].sCapHeight
DEM, XANH, DO, VANG, GUONG, NGA = '#10233F', '#1F4E8C', '#B9472C', '#BF8A32', '#7C9AB6', '#F5F1E8'
SANG = (DO, XANH, GUONG, VANG); TOI = ('#DB5B3C', '#4A86D2', '#F3ECDC', '#DFB15B')
MANH = dau(goc=-24)[0]      # đỏ trên, xanh phải, gương dưới, vàng trái
def _xep():
    k = {}
    for r in MANH:
        x, y = r.centroid.x - 50, r.centroid.y - 57; k['tren' if y < -abs(x) * .9 else 'duoi' if y > abs(x) * .9 else 'phai' if x > 0 else 'trai'] = r
    assert len(k) == 4; return [k['tren'], k['phai'], k['duoi'], k['trai']]
MANH = _xep()
def dau_nho(C=SANG):
    R = dau(goc=-24, khe=7.5, a=14)[0]; return ''.join(f'<path d="{d(min(R, key=lambda q: q.centroid.distance(m.centroid)))}" fill="{c}"/>' for m, c in zip(MANH, C))
def dau_svg(C=SANG): C = (C,) * 4 if isinstance(C, str) else C; return ''.join(f'<path d="{d(r)}" fill="{c}"/>' for r, c in zip(MANH, C))
def o_cua(x, y, h, m, goc=-24):
    """Chữ O: ngôi nhà năm cạnh khoét ô vuông xoay 24 độ."""
    r = h / 2; cx, cy = x + r, y + r; P = [(x, y + h), (x, y + h * .33), (cx, y - h * .06), (x + h, y + h * .33), (x + h, y + h)]; cy += h * .09; g = math.radians(goc); a = h * .20 * math.sqrt(2)
    Q = [(cx + a * math.cos(g + math.pi / 4 + i * math.pi / 2), cy + a * math.sin(g + math.pi / 4 + i * math.pi / 2)) for i in range(4)]
    return f'<path fill-rule="evenodd" fill="{m}" d="' + ''.join('M' + 'L'.join(f'{a:.2f} {b:.2f}' for a, b in S) + 'Z' for S in (P, Q)) + '"/>'
def chu(s, x, y, cao, m, gian=.02):
    """Chữ hoa thành nét, y là đỉnh chữ; trả (svg, bề rộng)."""
    k = cao / CH; o = ''; x0 = x
    for c in s:
        if c == ' ': x += cao * .36; continue
        if c == 'O': o += o_cua(x, y, cao, m); x += cao * (1 + .09 + gian); continue
        g = CM[ord(c)]; bp = BoundsPen(GS); GS[g].draw(bp); sp = SVGPathPen(GS); GS[g].draw(TransformPen(sp, (k, 0, 0, -k, x - bp.bounds[0] * k, y + cao))); o += f'<path fill="{m}" d="{sp.getCommands()}"/>'; x += (bp.bounds[2] - bp.bounds[0]) * k + cao * (.10 + gian)
    return o, x - x0 - cao * (.10 + gian)
def svg(w, h, ruot, nen=None): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}">' + (f'<rect width="{w:.1f}" height="{h:.1f}" fill="{nen}"/>' if nen else '') + ruot + '</svg>'
def ngang(ten, C=SANG, m=DEM):
    """Dấu bên trái, tên xếp dòng bên phải, cao 96."""
    n = len(ten); cao = 24. if n == 3 else 34.; kh = (96 - n * cao) / (n - 1); w = 0; o = f'<g transform="translate(-4 -2)">{dau_svg(C)}</g>'
    for i, t in enumerate(ten): s, b = chu(t, 114, i * (cao + kh), cao, m); o += s; w = max(w, b)
    return svg(114 + w, 97, o)
def doc(ten, C=SANG, m=DEM):
    R = [chu(t, 0, 0, 1, m)[1] for t in ten]; W = 150; o = f'<g transform="translate({(W - 100) / 2} -2)">{dau_svg(C)}</g>'; y = 112
    for t, r in zip(ten, R): c = W / max(R); s, b = chu(t, (W - r * c) / 2, y, c, m); o += s; y += c * 1.36
    return svg(W, y - c * .36 + .6, o)
# ---- biểu tượng: lưới 64, mặt phẳng, một ô nghiêng 24 độ màu nhấn
def P(s, m): return f'<path d="{s}" fill="{m}" fill-rule="evenodd"/>'
def V(x, y, a, m, goc=-24): return f'<rect x="{x - a / 2}" y="{y - a / 2}" width="{a}" height="{a}" transform="rotate({goc} {x} {y})" fill="{m}"/>'
def bieu(A, B): return [
 ('Đón khách', P('M8 48H56V55H8Z', A) + P('M12 44V34L21 23H43L52 34V44Z', A) + V(32, 13, 11, B)),
 ('Triển lãm', P('M8 10H56V50H8ZM14 16V44H50V16Z', A) + P('M20 54H44V58H20Z', A) + V(32, 30, 17, B)),
 ('Cà phê', P('M10 27H46V31H51L56 36V43L51 48H45L41 55H15L10 46ZM46 36V43H49L51 41V38L49 36Z', A) + V(28, 14, 11, B)),
 ('Hội trường', P('M8 6H56V34H8ZM14 12V28H50V12Z', A) + V(32, 20, 9, B) + P('M8 42H21V57H8ZM25.5 42H38.5V57H25.5ZM43 42H56V57H43Z', A)),
 ('Xưởng', f'<g transform="rotate(24 32 32)">' + P('M26 6H38V12H26ZM26 16H38V46L32 58L26 46Z', A) + '</g>' + V(50, 48, 11, B) ),
 ('Ăn uống', P('M7 32H57L51 47L43 53H21L13 47Z', A) + P('M19 56H45V60H19Z', A) + f'<g transform="rotate(-24 34 20)">' + P('M10 14H60V18H10ZM10 22H60V26H10Z', B) + '</g>'),
 ('Bi-a', P('M26 30H38L46 38V50L38 58H26L18 50V38Z', A) + V(32, 44, 11, B) + '<g transform="rotate(-24 32 16)">' + P('M2 14L62 12.6V19.4L2 18Z', A) + '</g>'),
 ('Trò chơi', P('M17 19H47L58 31V46L52 51L42 42H22L12 51L6 46V31Z M19 25V29H15V33H19V37H23V33H27V29H23V25Z', A) + V(43, 31, 9, B)),
 ('Studio', P('M25 6H39L43 10V30L39 34H25L21 30V10Z', A) + P('M12 24H17V33L23 39H41L47 33V24H52V35L43 44H34.5V52H46V57H18V52H29.5V44H21L12 35Z', A) + V(32, 20, 9, B)),
 ('Làm việc', P('M12 12H52V43H12ZM17 17V38H47V17Z', A) + P('M6 47H58L54 54H10Z', A) + V(32, 27.5, 12, B)),
 ('Hội thảo', P('M6 10H40V32H22L14 40V32H6Z', A) + P('M44 20H58V44H52V53L43 44H24V37H44Z', A) + V(23, 21, 10, B)),
 ('Phòng chờ', P('M12 32H20V42H44V32H52V54H47V59H42V54H22V59H17V54H12ZM24 24H40V38H24Z', A) + V(32, 11, 12, B))]
def hoa_tiet(w, h, o, C, seed=3):
    """Lát ngôi nhà và nhà lộn ngược, xoay từng bước 90 độ màu."""
    import random; q = random.Random(seed); s = ''
    for j in range(int(h / o) + 2):
        for i in range(int(w / o) + 2):
            k = q.randrange(4); c = C[k:] + C[:k]; s += f'<g transform="translate({i * o} {j * o}) scale({o / 100}) rotate({180 * ((i + j) % 2)} 50 50)">{dau_svg(c)}</g>'
    return svg(w, h, s)
if __name__ == '__main__':
    for ma, ten in (('universe-house', ('UNIVERSE', 'HOUSE')),):
        D = f'ra/{ma}'; os.makedirs(D, exist_ok=True); w = lambda f, s: open(f'{D}/{f}.svg', 'w').write(s)
        w('logo-ngang-nen-sang', ngang(ten)); w('logo-ngang-nen-toi', ngang(ten, TOI, NGA)); w('logo-doc-nen-sang', doc(ten)); w('logo-doc-nen-toi', doc(ten, TOI, NGA)); w('logo-mot-mau-dam', ngang(ten, DEM, DEM)); w('logo-mot-mau-trang', ngang(ten, '#FFFFFF', '#FFFFFF'))
    os.makedirs('ra/dau-va-bieu-tuong', exist_ok=True); w = lambda f, s: open(f'ra/dau-va-bieu-tuong/{f}.svg', 'w').write(s)
    w('dau-nen-sang', svg(100, 100, dau_svg())); w('dau-nen-toi', svg(100, 100, dau_svg(TOI))); w('dau-mot-mau', svg(100, 100, dau_svg(DEM))); w('ung-dung', svg(100, 100, f'<rect width="100" height="100" rx="22" fill="{DEM}"/><g transform="translate(14 12.5) scale(.72)">{dau_nho(TOI)}</g>')); w('dau-co-nho-16-32px', svg(100, 100, dau_nho())); w('hoa-tiet', hoa_tiet(1200, 600, 100, SANG))
    import unicodedata
    for i, (t, s) in enumerate(bieu(DEM, DO)): n = unicodedata.normalize('NFD', t.replace('Đ', 'D').replace('đ', 'd')).encode('ascii', 'ignore').decode().lower().replace(' ', '-'); w(f'icon-{i + 1:02d}-{n}', svg(64, 64, s))
