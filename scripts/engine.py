# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Bộ máy bản vẽ: một danh sách nét duy nhất -> PDF (reportlab) và DXF (ezdxf), kèm kiểm chồng chữ.
Toạ độ trong View là mm thật (1:1); toạ độ tờ giấy là mm giấy. Cao chữ h = chiều cao chữ hoa khi in (mm)."""
import math
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from shapely.geometry import Polygon, LineString, MultiLineString, box, MultiPolygon
from shapely import affinity
from shapely.strtree import STRtree
import os
def _font():
    # Times New Roman (Windows, macOS) hoặc Liberation Serif (Linux): cùng bề rộng chữ, đều có dấu tiếng Việt
    W = os.path.join(os.environ.get('WINDIR', 'C:/Windows'), 'Fonts'); M_ = '/System/Library/Fonts/Supplemental'; L_ = '/usr/share/fonts/truetype/liberation'
    for d, ns in ((W, ('times.ttf', 'timesbd.ttf', 'timesi.ttf', 'timesbi.ttf')), (M_, ('Times New Roman.ttf', 'Times New Roman Bold.ttf', 'Times New Roman Italic.ttf', 'Times New Roman Bold Italic.ttf')), (L_, tuple('LiberationSerif-%s.ttf' % q for q in ('Regular', 'Bold', 'Italic', 'BoldItalic')))):
        p = [os.path.join(d, n) for n in ns]
        if all(map(os.path.exists, p)): return p
    raise SystemExit('Không thấy Times New Roman hoặc Liberation Serif: sửa hàm _font() trong engine.py')
for n, f in zip(('R', 'B', 'I', 'BI'), _font()): pdfmetrics.registerFont(TTFont(n, f))
# Khung tên: sửa ở tệp dự án (engine.DU_AN['ten'] = ...), không sửa ở đây
DU_AN = {'canh_bao': 'HỒ SƠ SƠ BỘ - CHƯA ĐỦ ĐIỀU KIỆN NỘP XIN PHÉP', 'ten': 'DỰ ÁN: (điền tên dự án)\n(điền địa điểm)', 'ngay': '(điền ngày)'}
CAP = 0.655; MM = 72 / 25.4
D = {'': None, 'dut': [1.6, 1.0], 'truc': [6, 1.2, 1, 1.2], 'ranh': [7, 1.2, 1, 1.2, 1, 1.2], 'cham': [.5, .9]}
# tên lớp: (màu ACI, bề rộng nét mm, kiểu nét, màu in)
LAY = {
 'TUONG': (7, .35, '', 0), 'COT': (7, .25, '', 0), 'KET-CAU-CAT': (7, .35, '', 0), 'NET-THAY': (7, .18, '', 0), 'NET-MANH': (8, .1, '', .25),
 'CUA': (7, .15, '', 0), 'THANG': (7, .13, '', 0), 'THIET-BI': (8, .1, '', .3), 'TRUC': (8, .1, 'truc', .2), 'KICH-THUOC': (7, .1, '', 0),
 'CHU': (7, .1, '', 0), 'HATCH': (8, .07, '', .45), 'NET-KHUAT': (7, .13, 'dut', 0), 'KHUNG-TEN': (7, .35, '', 0), 'BANG': (7, .13, '', 0),
 'RANH-DAT': (1, .5, 'ranh', 0), 'RANH-THUA': (8, .13, 'dut', .35), 'CHI-GIOI-DUONG-DO': (1, .45, 'dut', (.8, 0, 0)), 'CHI-GIOI-XAY-DUNG': (5, .3, 'truc', (0, .15, .7)),
 'LO-GIOI-GIA-DINH': (30, .3, 'cham', (.75, .35, 0)), 'GIAO-THONG': (7, .2, '', 0), 'CAY-XANH': (3, .1, '', (.1, .45, .15)), 'NHA': (7, .35, '', 0), 'NHA-GD-SAU': (8, .2, '', .3),
 'CAP-NUOC': (5, .35, '', (0, .3, .8)), 'THOAT-MUA': (4, .35, 'dut', (0, .5, .55)), 'THOAT-THAI': (32, .35, 'truc', (.55, .27, 0)), 'DIEN': (1, .3, 'truc', (.8, .1, .1)), 'PCCC': (1, .35, '', (.8, 0, 0)),
 'THOAT-NAN': (3, .35, '', (0, .5, .1)), 'PHA-DO': (1, .3, 'dut', (.8, 0, 0)), 'XAY-MOI': (7, .35, '', 0), 'HIEN-TRANG': (8, .25, '', .35),
 'MAT-CAT': (7, .3, 'dut', 0), 'TO-NEN': (9, 0, '', .85)}


def sw(s, h, f='R'): return pdfmetrics.stringWidth(s, f, 1) * h / CAP
def wrap(s, h, w, f='R'):
    out = []
    for para in s.split('\n'):
        cur = ''
        for t in para.split(' '):
            n = (cur + ' ' + t) if cur else t
            if sw(n, h, f) <= w or not cur: cur = n
            else: out.append(cur); cur = t
        out.append(cur)
    return out


class View:
    def __init__(s, sh, S, px, py, mx=0, my=0, name='', clip=None):
        s.sh, s.S, s.px, s.py, s.mx, s.my, s.name, s.clip = sh, S, px, py, mx, my, name, clip
        sh.views.append(s); s.id = len(sh.views)
        s.cb = None
        if clip: s.cb = box(mx, my, mx + clip[0] * S, my + clip[1] * S)
    def P(s, p): return (s.px + (p[0] - s.mx) / s.S, s.py + (p[1] - s.my) / s.S)
    def line(s, pts, lay='NET-THAY', closed=False, **k):
        pts = [tuple(p[:2]) for p in pts]
        if closed: pts = pts + [pts[0]]
        if s.cb is not None and not k.pop('noclip', 0):
            g = LineString(pts).intersection(s.cb)
            for q in getattr(g, 'geoms', [g]):
                if q.geom_type == 'LineString' and not q.is_empty: s.sh.add('line', s, pts=list(q.coords), lay=lay, **k)
            return
        s.sh.add('line', s, pts=pts, lay=lay, **k)
    def rect(s, x0, y0, x1, y1, lay='NET-THAY', **k): s.line([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], lay, True, **k)
    def fill(s, poly, col=0, lay='TO-NEN'):
        if s.cb is not None: poly = poly.intersection(s.cb)
        for q in getattr(poly, 'geoms', [poly]):
            if q.geom_type == 'Polygon' and not q.is_empty: s.sh.add('fill', s, poly=q, col=col, lay=lay)
    def frect(s, x0, y0, x1, y1, col=0, lay='TO-NEN'): s.fill(box(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)), col, lay)
    def outline(s, poly, lay, **k):
        for q in getattr(poly, 'geoms', [poly]):
            if q.geom_type != 'Polygon': continue
            s.line(list(q.exterior.coords), lay, **k)
            for r in q.interiors: s.line(list(r.coords), lay, **k)
    def hatch(s, poly, step=1.2, ang=45, lay='HATCH'):
        """gạch chéo, step là mm giấy"""
        if s.cb is not None: poly = poly.intersection(s.cb)
        if poly.is_empty: return
        c = poly.centroid; q = affinity.rotate(poly, -ang, origin=c); x0, y0, x1, y1 = q.bounds; st = step * s.S
        y = y0 + st / 2; L = []
        while y < y1:
            g = LineString([(x0 - 1, y), (x1 + 1, y)]).intersection(q)
            for z in getattr(g, 'geoms', [g]):
                if z.geom_type == 'LineString' and z.length > 0: L.append(affinity.rotate(z, ang, origin=c))
            y += st
        for z in L: s.sh.add('line', s, pts=list(z.coords), lay=lay)
    def circ(s, x, y, r, lay='NET-THAY', a0=0, a1=360, n=None, **k):
        n = n or max(8, int(abs(a1 - a0) / 10))
        s.line([(x + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), y + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)], lay, **k)
    def text(s, x, y, t, h=2.0, ang=0, a='c', f='R', lay='CHU', mask=False, dx=0, dy=0, col=None, va='m'):
        """dx, dy là mm giấy"""
        if not str(t).strip(): return
        s.sh.add('text', s, x=x, y=y, t=t, h=h, ang=ang, a=a, f=f, lay=lay, mask=mask, dx=dx, dy=dy, col=col, va=va)
    def mtext(s, x, y, ts, h=2.0, **k):
        ls = ts.split('\n') if isinstance(ts, str) else ts; p = h * 1.75; ang = math.radians(k.get('ang', 0)); dy0 = k.pop('dy', 0); dx0 = k.pop('dx', 0)
        for i, t in enumerate(ls):
            o = (len(ls) - 1) / 2 * p - i * p
            s.text(x, y, t, h, dx=dx0 - o * math.sin(ang), dy=dy0 + o * math.cos(ang), **k)
    def dim(s, a, b, off, h=1.9, t=None, shift=0, ext=True, up=0, mask=False):
        """kích thước từ a đến b, đường ghi cách off mm giấy về bên trái hướng a->b; shift: dời chữ dọc (mm giấy)"""
        s.sh.add('dim', s, a=tuple(a), b=tuple(b), off=off, h=h, t=t, shift=shift, ext=ext, up=up, lay='KICH-THUOC', mask=mask)
    def chain(s, cs, fixed, off, axis='x', total=True, gap=6.5, h=1.9, near=None):
        """chuỗi 2 lớp. axis x: off>0 phía trên, off<0 phía dưới; axis y: off<0 bên trái"""
        sg = 1 if off > 0 else -1
        def one(c0, c1, o):
            if axis == 'x': s.dim((c0, fixed), (c1, fixed), o, h)
            else: s.dim((fixed, c0), (fixed, c1), -o, h)
        for i, (c0, c1) in enumerate(zip(cs, cs[1:])):
            l = abs(c1 - c0) / s.S; w = sw('%d' % round(abs(c1 - c0)), h); q = 0
            if w > l - 1.2: q = (l / 2 + w / 2 + 1.6) * (-1 if i == 0 else 1)
            if axis == 'x': s.dim((c0, fixed), (c1, fixed), off, h, shift=q)
            else: s.dim((fixed, c0), (fixed, c1), -off, h, shift=q)
        if total and len(cs) > 2: one(cs[0], cs[-1], off + sg * gap)
    def bubble(s, x, y, lab, dx=0, dy=0, r=3.2, h=2.4):
        """vòng tròn trục, tâm cách điểm mẫu (dx,dy) mm giấy"""
        S = s.S; cx, cy = x + dx * S, y + dy * S; d = math.hypot(dx, dy)
        s.circ(cx, cy, r * S, 'TRUC' if 0 else 'KICH-THUOC', n=36)
        s.text(cx, cy, lab, h)
    def level(s, x, y, z, h=1.9, side='r'):
        """ký hiệu cao độ (mặt bằng và mặt đứng)"""
        S = s.S; t = ('±0.000' if abs(z) < .5 else ('%+.3f' % (z / 1000)))
        s.line([(x - 1.1 * S, y + 1.5 * S), (x + 1.1 * S, y + 1.5 * S), (x, y)], 'KICH-THUOC', True)
        L = sw(t, h) + 1; e = 1 if side == 'r' else -1
        s.line([(x - e * 1.1 * S, y + 1.5 * S), (x + e * (L + 1.1) * S, y + 1.5 * S)], 'KICH-THUOC')
        s.text(x, y, t, h, a='l' if e > 0 else 'r', dx=e * 1.3, dy=2.9)
    def arrow(s, a, b, lay='THIET-BI', r=1.6, head=True):
        s.line([a, b], lay); S = s.S; g = math.atan2(b[1] - a[1], b[0] - a[0])
        if head: s.fill(Polygon([b, (b[0] - r * S * math.cos(g - .28), b[1] - r * S * math.sin(g - .28)), (b[0] - r * S * math.cos(g + .28), b[1] - r * S * math.sin(g + .28))]), LAY[lay][3], lay)
    def title(s, x, y, t, sub=None, h=3.0, dy=0):
        t2 = t + '  TL 1:%d' % s.S if sub is None else (t + '  ' + sub if sub else t)
        s.text(x, y, t2, h, f='B', dy=dy)
        w = sw(t2, h, 'B') / 2 + 1; S = s.S
        s.line([(x - w * S, y + (dy - h * .95) * S), (x + w * S, y + (dy - h * .95) * S)], 'KHUNG-TEN', noclip=1)


class Sheet:
    def __init__(s, code, name, W=841, H=594, setname='', scale=''):
        s.code, s.name, s.W, s.H, s.setname, s.scale = code, name, W, H, setname, scale; s.no = ''; s.pr = []; s.views = []; s.fs = 1; s.tw = None; s.ylow = []; s.L = (20, 10, W - 10, H - 10)
        s.paper = View(s, 1, 0, 0, name='giay'); s.paper.id = 0
    def add(s, typ, view, **k): s.pr.append((typ, view, k))
    def view(s, S, px, py, mx=0, my=0, name='', clip=None): return View(s, S, px, py, mx, my, name, clip)
    # ---- khung, bảng, ghi chú (giấy)
    def para(s, x, y, w, t, h=2.0, f='R', lead=1.75, head=None, hh=2.6):
        p = s.paper; h *= s.fs
        if head: hh = max(hh, h * 1.2)
        if head: p.text(x, y - hh / 2, head, hh, a='l', f='B'); y -= hh * 1.9
        for q in (t if isinstance(t, list) else [t]):
            for i, l in enumerate(wrap(q, h, w, f)): p.text(x, y - h / 2, l, h, a='l', f=f); y -= h * lead
            y -= h * .35
        s.ylow.append((x, y)); return y
    def table(s, x, y, cw, rows, h=1.9, head=1, al=None, title=None, pad=1.2, bold=(), fill=None):
        p = s.paper; h *= s.fs; pad = max(pad, .6 * h)
        if s.tw: cw = [c * s.tw / sum(cw) for c in cw]
        if title: q = max(2.6, h * 1.2); p.text(x, y - q / 2, title, q, a='l', f='B'); y -= q * 1.95
        ys = [y]; X = [x]
        for c in cw: X.append(X[-1] + c)
        for r, row in enumerate(rows):
            b = 'B' if r < head or r in bold else 'R'
            cells = [wrap(str(t), h, cw[i] - 2 * pad, b) for i, t in enumerate(row)]; n = max(len(c) for c in cells); rh = n * h * 1.65 + 1.5
            if r < head: p.frect(x, y - rh, X[-1], y, .9)
            for i, c in enumerate(cells):
                A = (al[i] if al else 'l') if r >= head else 'c'
                xx = X[i] + pad if A == 'l' else (X[i + 1] - pad if A == 'r' else (X[i] + X[i + 1]) / 2)
                y0 = y - rh / 2 + (len(c) - 1) / 2 * h * 1.65
                for j, l in enumerate(c): p.text(xx, y0 - j * h * 1.65, l, h, a=A, f=b)
            y -= rh; ys.append(y); p.line([(x, y), (X[-1], y)], 'BANG')
        p.line([(x, ys[0]), (X[-1], ys[0])], 'BANG')
        for q in X: p.line([(q, ys[0]), (q, y)], 'BANG')
        s.ylow.append((x, y)); return y
    def frame(s, scale=None, date=None):
        p = s.paper; x0, y0, x1, y1 = s.L
        p.rect(0, 0, s.W, s.H, 'NET-MANH'); p.rect(x0, y0, x1, y1, 'KHUNG-TEN')
        w, h = 206, 78; X, Y = x1 - w, y0; s.tb = (X, Y, x1, Y + h)
        p.rect(X, Y, x1, Y + h, 'KHUNG-TEN')
        p.frect(X, Y + h - 8, x1, Y + h, .88); p.line([(X, Y + h - 8), (x1, Y + h - 8)], 'KHUNG-TEN')
        p.text(X + w / 2, Y + h - 4, DU_AN['canh_bao'], 3.0, f='B')
        a, b = X + 56, x1 - 34; yb = Y + 25
        p.line([(a, yb), (a, Y + h - 8)], 'KHUNG-TEN'); p.line([(b, yb), (b, Y + h - 8)], 'KHUNG-TEN'); p.line([(X, yb), (x1, yb)], 'KHUNG-TEN')
        p.text((X + a) / 2, Y + h - 12.5, 'ĐƠN VỊ TƯ VẤN', 2.2, f='B')
        p.mtext((X + a) / 2, Y + h - 30, '(đơn vị tư vấn có năng lực\nđiền, ký, đóng dấu)', 2.0, f='I')
        mx = (a + b) / 2
        p.text(mx, Y + h - 12.5, s.setname, 2.9, f='B'); wmid = b - a - 4
        p.mtext(mx, Y + h - 20.2, DU_AN['ten'], 2.0)
        ym = Y + h - 27; p.line([(a, ym), (x1, ym)], 'BANG')
        ls = wrap(s.name, 2.5, wmid, 'B'); p.mtext(mx, (ym + yb) / 2, ls, 2.5, f='B')
        cx = (b + x1) / 2; p.text(cx, Y + h - 13.5, s.code, 4.2, f='B'); p.text(cx, Y + h - 21, 'TỜ: ' + s.no, 2.2)
        p.text(cx, ym - 6, 'NGÀY: ' + (date or DU_AN['ngay']), 2.0); p.mtext(cx, ym - 16, ['TỶ LỆ:'] + wrap(scale or s.scale, 2.0, 32), 2.0)
        cols = [('GIÁM ĐỐC', .2), ('CHỦ NHIỆM, CHỦ TRÌ', .22), ('KIỂM TRA', .18), ('THIẾT KẾ', .18), ('CHỦ ĐẦU TƯ', .22)]; xx = X
        for n, q in cols:
            p.text(xx + w * q / 2, yb - 3, n, 1.9, f='B'); p.mtext(xx + w * q / 2, Y + 9.5, ['(để trống:', 'tên, chữ ký,', 'số chứng chỉ)'] if n != 'CHỦ ĐẦU TƯ' else ['(để trống:', 'tên, chữ ký,', 'đóng dấu)'], 1.8, f='I')
            xx += w * q
            if xx < x1 - 1: p.line([(xx, Y), (xx, yb)], 'BANG')
        p.line([(X, yb - 6), (x1, yb - 6)], 'BANG')
    # ---- hình học giấy
    def geo(s):
        """trả về (texts, lines, fills) ở toạ độ giấy; dim được phân rã"""
        T, L, Fi = [], [], []
        def txt(v, k, x, y, own=None):
            w = sw(k['t'], k['h'], k['f']); em = k['h'] / CAP; h = k['h']; g = math.radians(k['ang'])
            x0 = {'l': 0, 'c': -w / 2, 'r': -w}[k['a']]; y0 = {'m': -h / 2, 'b': 0, 't': -h}[k['va']]
            bx = box(x0, y0 - .13 * em, x0 + w, y0 + .74 * em); bx = affinity.translate(affinity.rotate(bx, k['ang'], origin=(0, 0)), x, y)
            T.append(dict(k=k, x=x + x0 * math.cos(g) - y0 * math.sin(g), y=y + x0 * math.sin(g) + y0 * math.cos(g), box=bx, own=own, v=v))
        for i, (typ, v, k) in enumerate(s.pr):
            if typ == 'text': X, Y = v.P((k['x'], k['y'])); txt(v, k, X + k['dx'], Y + k['dy'])
            elif typ == 'line': L.append(([v.P(p) for p in k['pts']], k['lay'], k, None))
            elif typ == 'fill':
                q = k['poly']; Fi.append(([v.P(p) for p in q.exterior.coords], [[v.P(p) for p in r.coords] for r in q.interiors], k['col'], k['lay']))
            elif typ == 'dim':
                a, b = v.P(k['a']), v.P(k['b']); l = math.dist(a, b); u = ((b[0] - a[0]) / l, (b[1] - a[1]) / l); n = (-u[1], u[0]); o = k['off']; sg = 1 if o >= 0 else -1
                A = (a[0] + n[0] * o, a[1] + n[1] * o); B = (b[0] + n[0] * o, b[1] + n[1] * o); e = 1.0
                L.append(([(A[0] - u[0] * e, A[1] - u[1] * e), (B[0] + u[0] * e, B[1] + u[1] * e)], 'KICH-THUOC', {}, i))
                for p, q in ((a, A), (b, B)):
                    if k['ext'] and abs(o) > 1.5: L.append(([(p[0] + n[0] * sg * 1.0, p[1] + n[1] * sg * 1.0), (q[0] + n[0] * sg * 1.0, q[1] + n[1] * sg * 1.0)], 'KICH-THUOC', {}, i))
                    c = .9; L.append(([(q[0] - (u[0] + n[0]) * c, q[1] - (u[1] + n[1]) * c), (q[0] + (u[0] + n[0]) * c, q[1] + (u[1] + n[1]) * c)], 'TUONG', {}, i))
                t = k['t'] or '%d' % round(math.dist(k['a'], k['b'])); g = math.degrees(math.atan2(u[1], u[0]))
                if g > 90.5 or g <= -89.5: g += 180
                gr = math.radians(g); up = (-math.sin(gr), math.cos(gr)); lx = k['h'] / 2 + .9 + k['up']
                M = ((A[0] + B[0]) / 2 + u[0] * k['shift'] + up[0] * lx, (A[1] + B[1]) / 2 + u[1] * k['shift'] + up[1] * lx)
                txt(v, dict(t=t, h=k['h'], ang=g, a='c', f='R', lay='KICH-THUOC', mask=k.get('mask', False), col=None, va='m'), *M, own=i)
        return T, L, Fi
    def check(s, tol=.12):
        T, L, Fi = s.geo(); err = []
        bs = [t['box'].buffer(-tol) for t in T]; tr = STRtree(bs)
        for i, b in enumerate(bs):
            for j in tr.query(b):
                if j > i and b.intersects(bs[j]): err.append(('CHU-CHU', T[i]['k']['t'], T[j]['k']['t'], [round(c) for c in b.centroid.coords[0]]))
        x0, y0, x1, y1 = s.L; fr = box(0, 0, s.W, s.H)
        for pts, lay, k, own in L:
            if len(pts) < 2: continue
            g = LineString(pts)
            for j in tr.query(g):
                if g.intersects(bs[j]):
                    if T[j]['k']['mask'] and lay not in ('KICH-THUOC', 'KHUNG-TEN', 'BANG', 'COT'): continue
                    err.append(('CHU-NET', T[j]['k']['t'], lay, [round(c) for c in bs[j].centroid.coords[0]]))
        for t, b in zip(T, bs):
            if not box(*s.L).contains(b): err.append(('NGOAI-KHUNG', t['k']['t'], '', [round(c) for c in b.centroid.coords[0]]))
            if t['k']['h'] < 1.8: err.append(('CHU-NHO', t['k']['t'], t['k']['h'], ''))
        for ext, holes, col, lay in Fi:
            if (col if not isinstance(col, tuple) else min(col)) < .5:
                q = Polygon(ext, holes)
                for j in tr.query(q):
                    if q.intersects(bs[j]): err.append(('CHU-MANG-DAM', T[j]['k']['t'], lay, [round(c) for c in bs[j].centroid.coords[0]]))
        return err


def gray(c, col, stroke=False):
    if isinstance(col, tuple): (c.setStrokeColorRGB if stroke else c.setFillColorRGB)(*col)
    else: (c.setStrokeGray if stroke else c.setFillGray)(col)


def to_pdf(sheets, path, title):
    c = canvas.Canvas(path, initialFontName='R', pageCompression=1); c.setTitle(title); c.setAuthor(''); c.setSubject('Hồ sơ sơ bộ - chưa đủ điều kiện nộp xin phép')
    for s in sheets:
        c.setPageSize((s.W * MM, s.H * MM)); c.scale(MM, MM); T, L, Fi = s.geo()
        c.bookmarkPage(s.code); c.addOutlineEntry(s.code + ' ' + s.name, s.code)
        for ext, holes, col, lay in Fi:
            p = c.beginPath()
            for r in [ext] + holes:
                p.moveTo(*r[0]); [p.lineTo(*q) for q in r[1:]]; p.close()
            gray(c, col); c.drawPath(p, stroke=0, fill=1, fillMode=0)
        c.setLineJoin(1); c.setLineCap(0)
        for t in T:   # nền trắng dưới chữ có mask vẽ sau nét
            pass
        for pts, lay, k, own in L:
            _, lw, ds, col = LAY[lay]; lw = k.get('lw', lw); ds = k.get('ds', ds); col = k.get('col', col)
            c.setLineWidth(lw); gray(c, col, True); c.setDash(D[ds] or [])
            p = c.beginPath(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
            if len(pts) > 2 and pts[0] == pts[-1]: p.close()
            c.drawPath(p, stroke=1, fill=0)
        for t in T:
            if t['k']['mask']:
                q = list(t['box'].buffer(.25, join_style=2).exterior.coords); p = c.beginPath(); p.moveTo(*q[0]); [p.lineTo(*z) for z in q[1:]]; p.close(); c.setFillGray(1); c.drawPath(p, stroke=0, fill=1)
        for t in T:
            k = t['k']; gray(c, k['col'] if k['col'] is not None else 0); c.saveState(); c.translate(t['x'], t['y']); c.rotate(k['ang']); c.setFont(k['f'], k['h'] / CAP); c.drawString(0, 0, k['t']); c.restoreState()
        c.showPage()
    c.save()


def to_dxf(sheets, path):
    import ezdxf
    from ezdxf.enums import TextEntityAlignment as TA
    doc = ezdxf.new('R2018', setup=True); doc.units = 4; doc.header['$LTSCALE'] = 1; doc.header['$PSLTSCALE'] = 0; doc.header['$MEASUREMENT'] = 1
    for n, f in (('R', 'times.ttf'), ('B', 'timesbd.ttf'), ('I', 'timesi.ttf'), ('BI', 'timesbi.ttf')): doc.styles.add('TIMES-' + n, font=f)
    LT = {'': 'Continuous', 'dut': 'DASHED', 'truc': 'DASHDOT', 'ranh': 'DIVIDE', 'cham': 'DOT'}
    WANT = {'dut': 3.0, 'truc': 9.0, 'ranh': 11.0, 'cham': 1.6}; LS = {'': 1}
    for a_, b_ in WANT.items(): LS[a_] = b_ / next(t.value for t in doc.linetypes.get(LT[a_]).pattern_tags.tags if t.code == 40)
    for n, (aci, lw, ds, _) in LAY.items():
        ly = doc.layers.add(n, color=aci, linetype=LT[ds]); ly.dxf.lineweight = min([0, 5, 9, 13, 15, 18, 20, 25, 30, 35, 40, 50], key=lambda v: abs(v - lw * 100))
    doc.layers.add('KHUNG-NHIN', color=8)
    doc.layers.get('KHUNG-NHIN').dxf.plot = 0
    ms = doc.modelspace(); ox = 0; first = True; styles = set()
    def ds(S, h):
        n = 'TL%d_%d' % (S, h * 10)
        if n not in styles:
            styles.add(n); d = doc.dimstyles.new(n); d.dxf.dimtxsty = 'TIMES-R'; d.dxf.dimscale = S; d.dxf.dimtxt = h; d.dxf.dimtsz = .9; d.dxf.dimexe = 1; d.dxf.dimexo = 1; d.dxf.dimdle = 1; d.dxf.dimgap = .7; d.dxf.dimtad = 1; d.dxf.dimdec = 0; d.dxf.dimlfac = 1; d.dxf.dimtih = 0; d.dxf.dimtoh = 0; d.dxf.dimclrd = 7; d.dxf.dimclre = 7; d.dxf.dimtix = 1
        return n
    for s in sheets:
        if first: lo = doc.layouts.get('Layout1'); doc.layouts.rename('Layout1', s.code); lo = doc.layouts.get(s.code); first = False
        else: lo = doc.layouts.new(s.code)
        lo.page_setup(size=(s.W, s.H), margins=(0, 0, 0, 0), units='mm'); T, L, Fi = s.geo(); vb = {}
        for v in s.views: vb[id(v)] = [1e9, 1e9, -1e9, -1e9]
        def bb(v, x, y):
            q = vb[id(v)]; q[0] = min(q[0], x); q[1] = min(q[1], y); q[2] = max(q[2], x); q[3] = max(q[3], y)
        for t in T: [bb(t['v'], *p) for p in t['box'].exterior.coords]
        for typ, v, k in s.pr:
            if typ == 'line': [bb(v, *v.P(p)) for p in k['pts']]
            elif typ == 'fill': [bb(v, *v.P(p)) for p in k['poly'].exterior.coords]
            elif typ == 'dim': [bb(v, x + d, y + d) for x, y in (v.P(k['a']), v.P(k['b'])) for d in (-abs(k['off']) - 1, abs(k['off']) + 1)]
        off = {}
        for v in s.views:
            q = vb[id(v)]
            if v.id == 0 or q[0] > q[2]: off[id(v)] = (0, 0); continue
            q[0] -= 1; q[1] -= 1; q[2] += 1; q[3] += 1; w = (q[2] - q[0]) * v.S; mx = v.mx + (q[0] - v.px) * v.S; my = v.my + (q[1] - v.py) * v.S
            off[id(v)] = (ox - mx, -my); hh = (q[3] - q[1])
            if v.name: ms.add_text(s.code + ' - ' + v.name, height=3 * v.S, dxfattribs={'layer': 'KHUNG-NHIN', 'style': 'TIMES-B'}).set_placement((ox, hh * v.S + 4 * v.S))
            vp = lo.add_viewport(center=((q[0] + q[2]) / 2, (q[1] + q[3]) / 2), size=(q[2] - q[0], hh), view_center_point=(ox + w / 2, hh * v.S / 2), view_height=hh * v.S); vp.dxf.layer = 'KHUNG-NHIN'
            ox += w * 1.15 + 5000
        dimi = {i for i, (t, _, _) in enumerate(s.pr) if t == 'dim'}
        for typ, v, k in s.pr:
            sp = lo if v.id == 0 else ms; o = off[id(v)]; S = v.S; Q = lambda p: (p[0] + o[0], p[1] + o[1])
            if typ == 'line':
                at = {'layer': k['lay'], 'ltscale': LS[LAY[k['lay']][2]] * S if LAY[k['lay']][2] else 1}
                p = [Q(q) for q in k['pts']]
                if len(p) == 2: sp.add_line(p[0], p[1], dxfattribs=at)
                else:
                    cl = p[0] == p[-1]; sp.add_lwpolyline(p[:-1] if cl else p, close=cl, dxfattribs=at)
            elif typ == 'fill':
                col = k['col']; g = col if not isinstance(col, tuple) else None; rgb = tuple(int(255 * c) for c in col) if isinstance(col, tuple) else (int(255 * col),) * 3
                hh = sp.add_hatch(dxfattribs={'layer': k['lay']}); hh.dxf.true_color = ezdxf.colors.rgb2int(rgb); hh.set_solid_fill(); hh.dxf.true_color = ezdxf.colors.rgb2int(rgb)
                hh.paths.add_polyline_path([Q(q) for q in list(k['poly'].exterior.coords)[:-1]], is_closed=True, flags=1)
                for r in k['poly'].interiors: hh.paths.add_polyline_path([Q(q) for q in list(r.coords)[:-1]], is_closed=True, flags=16)
            elif typ == 'text':
                x, y = Q((k['x'] + k['dx'] * S, k['y'] + k['dy'] * S)); AL = {('c', 'm'): 5, ('l', 'm'): 4, ('r', 'm'): 6, ('c', 'b'): 8, ('l', 'b'): 7, ('r', 'b'): 9, ('c', 't'): 2, ('l', 't'): 1, ('r', 't'): 3}[(k['a'], k['va'])]
                if k['mask']:
                    m = sp.add_mtext(k['t'], dxfattribs={'layer': k['lay'], 'style': 'TIMES-' + k['f'], 'char_height': k['h'] * S, 'rotation': k['ang'], 'attachment_point': AL, 'insert': (x, y)}); m.set_bg_color('canvas', scale=1.15)
                else:
                    sp.add_text(k['t'], height=k['h'] * S, rotation=k['ang'], dxfattribs={'layer': k['lay'], 'style': 'TIMES-' + k['f']}).set_placement((x, y), align={'l': TA.MIDDLE_LEFT, 'c': TA.MIDDLE_CENTER, 'r': TA.MIDDLE_RIGHT}[k['a']])
            elif typ == 'dim':
                A_, B_, of_, sh_ = k['a'], k['b'], k['off'], k['shift']; g = math.degrees(math.atan2(B_[1] - A_[1], B_[0] - A_[0]))
                if g > 90.5 or g <= -89.5: A_, B_, of_ = B_, A_, -of_
                d = sp.add_aligned_dim(p1=Q(A_), p2=Q(B_), distance=of_ * S, dimstyle=ds(S, k['h']), text=k['t'] or '<>', dxfattribs={'layer': 'KICH-THUOC'}, override={'dimtfill': 1} if k.get('mask') else None)
                if k['shift'] or k['up']:
                    a, b = k['a'], k['b']; g = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])); fl = -1 if (g > 90.5 or g <= -89.5) else 1
                    d.shift_text(k['shift'] * S * fl, k['up'] * S)
                d.render()
    doc.saveas(path); return doc
