# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Mặt bằng tô màu, có nội thất, kích thước, bảng diện tích. python mat_bang_mau.py ra [góc_bắc_độ]
Góc bắc: hướng Bắc trên giấy, tính theo chiều kim đồng hồ từ phía trên. Không có số đo hướng thì đừng truyền, bản vẽ sẽ bỏ kim Bắc."""
import math, os, sys
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from shapely.geometry import box
import mo_hinh as M
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
for n, f in (('M', 'Medium'), ('S', 'SemiBold'), ('X', 'ExtraBold')): pdfmetrics.registerFont(TTFont(n, os.path.join(A, 'BeVietnamPro-%s.ttf' % f)))
MAU = dict(hoc='#e4edf8', lam='#fdf6e8', nghi='#e4edf8', sanh='#fbe6d2', wc='#d9e9ea', di='#efebe2', kho='#e7e2d8', yte='#e3f0dc', san='#ddc8a8')
vn = lambda v, k=1: f'{v:,.{k}f}'.translate(str.maketrans(',.', '.,'))
NAU, GO, VIEN, DEN = '#8a4a1f', '#d9bd93', '#8f7b5e', '#2b2b2b'
class Ve:
    def __init__(s, c, x, y, S): s.c, s.x, s.y, s.S = c, x, y, S; s.chu = []
    def p(s, a, b): return s.x + a * s.S, s.y + b * s.S
    def net(s, col, w, dash=()): s.c.setStrokeColor(col or '#000'); s.c.setLineWidth(w); s.c.setDash(*([dash] if dash else []))
    def poly(s, pts, fill=None, st=None, w=.6, kin=True, dash=()):
        q = s.c.beginPath(); q.moveTo(*s.p(*pts[0])); [q.lineTo(*s.p(*t)) for t in pts[1:]]; kin and q.close(); s.net(st, w, dash)
        if fill: s.c.setFillColor(fill)
        s.c.drawPath(q, fill=int(bool(fill)), stroke=int(bool(st)))
    def o(s, x0, y0, x1, y1, f=None, st=None, w=.6): s.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], f, st, w)
    def hinh(s, g, f, st=None, w=.6):
        for q in getattr(g, 'geoms', [g]):
            P = s.c.beginPath()
            for r in [q.exterior, *q.interiors]: t = list(r.coords); P.moveTo(*s.p(*t[0])); [P.lineTo(*s.p(*z)) for z in t[1:]]; P.close()
            s.c.setFillColor(f); s.net(st, w); s.c.drawPath(P, fill=1, stroke=int(bool(st)), fillMode=0)
    def text(s, x, y, t, z=9, f='S', col='#1c1c1c', xoay=0, vien=True, ghi=True):
        a, b = s.p(x, y); w = pdfmetrics.stringWidth(t, f, z); c = s.c; c.saveState(); c.translate(a, b); c.rotate(xoay)
        for che in ([1, 0] if vien else [0]):
            c.saveState(); o = c.beginText(-w / 2, -z * .36); o.setFont(f, z); c.setDash(); c.setLineJoin(1); c.setLineWidth(2.6); c.setStrokeColor('#ffffff'); c.setFillColor('#ffffff' if che else col); o.setTextRenderMode(2 if che else 0); o.textOut(t); c.drawText(o); c.restoreState()
        c.restoreState(); u, v = (w / 2, z * .4) if not xoay else (z * .4, w / 2)
        if ghi: s.chu.append((t, box(x - u / s.S, y - v / s.S, x + u / s.S, y + v / s.S)))
def do_dac(v, d):
    k, *a = d; g = M.hinh_do(d)
    if k in ('ban', 'tu', 'bang'): v.hinh(g, {'ban': GO, 'tu': '#c4a26f', 'bang': '#2f5d4a'}[k], VIEN)
    elif k == 'giuong' and len(a) == 5:      # có hướng đầu giường: vẽ chăn, gối
        x0, y0, x1, y1, h = a; v.hinh(g, '#ffffff', '#7d8790'); q = 620; v.o(*((x0 + q, y0, x1, y1) if h == 'x0' else (x0, y0, x1 - q, y1)), '#c5d9ea', '#7d8790')
        for yy in (y0 + 130, (y0 + y1) / 2 + 60): xx = x0 + 110 if h == 'x0' else x1 - 510; v.hinh(box(xx, yy, xx + 400, yy + (y1 - y0) / 2 - 190).buffer(-70).buffer(70), '#f4f6f8', '#7d8790')
    elif k == 'giuong': v.hinh(g, '#c5d9ea', '#7d8790')
    elif k == 'sofa':                        # có hướng lưng ghế
        x0, y0, x1, y1, h = a; v.hinh(g.buffer(-90).buffer(90), '#b9c4b4', '#6f7a6c'); t = 230
        v.o(*{'x0': (x0, y0, x0 + t, y1), 'x1': (x1 - t, y0, x1, y1), 'y1': (x0, y1 - t, x1, y1), 'y0': (x0, y0, x1, y0 + t)}[h], '#a2af9c', '#6f7a6c')
    elif k == 'ghe': v.hinh(g.buffer(-40).buffer(40), '#e4dccd', '#8a8171')
    else:
        x, y, r = a; c, z = math.cos(math.radians(r)), math.sin(math.radians(r)); R = lambda u, w: (x + u * c - w * z, y + u * z + w * c); e = lambda cx, rx, ry: [R(cx + rx * math.cos(t * math.pi / 10), ry * math.sin(t * math.pi / 10)) for t in range(20)]
        h, m = ((170, 190), (400, 230, 185)) if k == 'xi' else ((440, 250), (230, 130, 160)); v.poly([R(0, -h[1]), R(h[0], -h[1]), R(h[0], h[1]), R(0, h[1])], '#ffffff', '#6d7a80'); v.poly(e(*m), '#ffffff' if k == 'xi' else '#e8f2f4', '#6d7a80')
def cua(v, o):
    Q = (lambda t, d: (t, o.c + d)) if o.huong == 'h' else (lambda t, d: (o.c + d, t)); v.poly([Q(o.a, -112), Q(o.b, -112), Q(o.b, 112), Q(o.a, 112)], MAU['di'])
    if o.loai == 'S': v.poly([Q(o.a, -90), Q(o.b, -90), Q(o.b, 90), Q(o.a, 90)], '#d8eefa', '#2f86bd', .8); v.poly([Q(o.a, 0), Q(o.b, 0)], None, '#2f86bd', .8, False)
    if o.loai in ('D1', 'D2'):
        for t0, e, r in ([(o.a, 1, o.w)] if o.loai == 'D1' and o.ban_le == 'a' else [(o.b, -1, o.w)] if o.loai == 'D1' else [(o.a, 1, o.w / 2), (o.b, -1, o.w / 2)]):
            v.poly([Q(t0, 0), Q(t0, o.mo * r)], None, NAU, 1.6, False); v.poly([Q(t0 + e * r * math.cos(i * math.pi / 24), o.mo * r * math.sin(i * math.pi / 24)) for i in range(13)], None, NAU, .5, False)
def thang(v, i):
    t = M.THANG; x0, _, x1, _ = t['r']; a, b, y0 = x0 + t['w'], x1 - t['w'], t['y0']; y1 = y0 + t['n'] * t['buoc']
    for k in range(t['n'] + 1): y = y0 + k * t['buoc']; v.poly([(x0, y), (a, y)], None, '#8b8577', .5, False); v.poly([(b, y), (x1, y)], None, '#8b8577', .5, False)
    v.o(a, y0, b, y1, '#ffffff', '#8b8577', .5); p, q = (x0 + a) / 2, (b + x1) / 2; ten = 'LÊN' if i < len(M.TANG) - 1 else 'XUỐNG'; p, q = (p, q) if ten == 'LÊN' else (q, p); R = '#c0221f'
    v.poly([(p, y0 + 100), (p, y1 + 500), (q, y1 + 500), (q, y0 + 300)], None, R, .9, False); v.poly([(q - 110, y0 + 420), (q, y0 + 120), (q + 110, y0 + 420)], R); v.text(p, y0 + 1000, ten, 7, 'X', R, 90)
def kich_thuoc(v):
    def mot(p, q, off, ngang, t):
        P = (lambda k: (k, off)) if ngang else (lambda k: (off, k)); v.poly([P(p), P(q)], None, NAU, .7, False)
        for k in (p, q): x, y = P(k); v.poly([(x - 120, y - 120), (x + 120, y + 120)], None, NAU, 1, False)
        x, y = P((p + q) / 2); v.text(*((x, y + 330) if ngang else (x - 330, y)), t, 8.5, 'S', NAU, 0 if ngang else 90, False)
    for T, o1, o2, n in ((M.TX, M.W + 700, M.W + 1550, 1), (M.TY, -900, -1800, 0)):
        [mot(a, b, o1, n, vn((b - a) / 1000, 2)) for a, b in zip(T, T[1:])]; mot(T[0], T[-1], o2, n, vn((T[-1] - T[0]) / 1000, 2) + ' m')
def mat_bang(v, i):
    t = M.TANG[i]
    for p in t.phong: [v.o(*q, MAU[p.loai]) for q in (p.r, p.them) if q]
    x0, y0, x1, y1 = M.HANH_LANG; v.o(x0, y0, x1, y1 - 100, MAU['di']); thang(v, i); [do_dac(v, d) for d in t.do]; v.hinh(M.khoi_tuong(t), DEN); [cua(v, o) for o in t.cua]
    if i: v.poly([(x0, y0 - 60), (x1, y0 - 60)], None, NAU, 1.6, False)
    for x, y in M.COT: v.o(x - M.CT / 2, y - M.CT / 2, x + M.CT / 2, y + M.CT / 2, '#111111')
    kich_thuoc(v); e = []; nhan = []
    for p in t.phong:
        x, y = p.nhan or ((p.r[0] + p.r[2]) / 2, (p.r[1] + p.r[3]) / 2); n = len(v.chu); rong = p.r[2] - p.r[0]
        if rong * v.S > 260: v.text(x, y, f'{p.ten} - {vn(p.dt)} m²', 9)
        else: v.text(x, y + 190, p.ten, 7.5); v.text(x, y - 190, vn(p.dt) + ' m²', 7, 'M')
        nhan += [(p, c) for c in v.chu[n:]]
    vat = [(d[0], M.hinh_do(d)) for d in t.do] + [('cánh cửa', c.quet()) for c in t.cua if c.quet()] + [('tường', M.khoi_tuong(t))]
    for p, (c, b) in nhan: e += [f'{t.ten}: chữ "{c}" đè {k}' for k, g in vat if b.intersection(g).area > 100]
    for j, (a, b) in enumerate(v.chu): e += [f'{t.ten}: chữ "{a}" đè chữ "{c}"' for c, d in v.chu[j + 1:] if b.intersects(d)]
    return e
def bang(c, x, y, w, dau, hang, cot2=''):
    c.setFillColor(DEN); c.rect(x, y - 20, w, 20, fill=1, stroke=0); c.setFillColor('#ffffff'); c.setFont('X', 10); c.drawString(x + 8, y - 14, dau); c.setFont('M', 8.5); c.drawRightString(x + w - 90, y - 14, cot2); c.setFont('X', 10); c.drawRightString(x + w - 8, y - 14, 'm²'); y -= 20
    for t, n, s, f in hang: c.setFillColor(f); c.rect(x, y - 18, w, 17.4, fill=1, stroke=0); c.setFillColor('#1c1c1c'); c.setFont('S', 9); c.drawString(x + 8, y - 12.5, t); c.setFont('M', 9); c.drawRightString(x + w - 90, y - 12.5, str(n)); c.setFont('X', 9); c.drawRightString(x + w - 8, y - 12.5, s); y -= 18
    return y - 10
def main(ra, bac=None):
    e = M.kiem()
    if e: print('\n'.join(e)); sys.exit('Sửa mô hình trước khi vẽ.')
    S, wb = min(.036, 900 / M.L), 300; rong = 90 + M.L * S + 60 + wb + 30; o_cao = (M.W + 3500) * S + 46; cao = max(o_cao * len(M.TANG) + 20, 120 + sum(18 * len(t.phong) + 30 for t in M.TANG) + 90)
    os.makedirs(ra, exist_ok=True); f = os.path.join(ra, 'mat-bang-mau.pdf'); c = canvas.Canvas(f, pagesize=(rong, cao)); c.setTitle(M.TEN + ' - mặt bằng'); c.setFillColor('#ffffff'); c.rect(0, 0, rong, cao, fill=1, stroke=0)
    for i, t in enumerate(M.TANG):
        y = cao - i * o_cao - 34; c.setFillColor('#000000'); c.setFont('X', 19); c.drawString(24, y, f'{M.TEN} - {t.ten}'); c.setFillColor('#666666'); c.setFont('M', 9.5); c.drawString(24, y - 17, 'Phương án sơ bộ, chưa được duyệt. Kích thước tính bằng mét theo tim tường.')
        e += mat_bang(Ve(c, 90, y - 40 - (M.W + 2100) * S, S), i)
    if bac is not None:
        x, y = 90 + M.L * S, cao - 34; c.setStrokeColor('#111111'); c.setLineWidth(1); c.circle(x, y, 20, fill=0); c.saveState(); c.translate(x, y); c.rotate(-bac); p = c.beginPath(); p.moveTo(0, 16); p.lineTo(6, -12); p.lineTo(0, -6); p.lineTo(-6, -12); p.close(); c.setFillColor('#c0221f'); c.drawPath(p, fill=1, stroke=0); c.restoreState(); r = math.radians(bac); c.setFillColor('#111111'); c.setFont('X', 10); c.drawCentredString(x + 28 * math.sin(r), y + 28 * math.cos(r) - 3.5, 'B')
    x, y = rong - wb - 30, cao - 34; c.setFillColor('#000000'); c.setFont('X', 17); c.drawString(x, y, 'BẢNG DIỆN TÍCH'); c.setFillColor('#666666'); c.setFont('M', 9.5); c.drawString(x, y - 16, 'Diện tích một phòng, trong lòng tường'); y -= 28
    for t in M.TANG: y = bang(c, x, y, wb, t.ten, [(p.ten, 1, vn(p.dt), MAU[p.loai]) for p in sorted(t.phong, key=lambda p: -p.dt)], 'Số phòng')
    bang(c, x, y, wb, 'CHỈ TIÊU', [('Diện tích xây dựng', '', vn(M.DT_XD), '#ffffff'), ('Tổng sàn %d tầng' % len(M.TANG), '', vn(M.DT_XD * len(M.TANG)), '#eeeeee')]); c.save()
    import pymupdf; pymupdf.open(f)[0].get_pixmap(dpi=200).save(os.path.join(ra, 'mat-bang-mau.png')); D = pymupdf.open(f)[0]; anh = D.get_pixmap(dpi=100, colorspace=pymupdf.csGRAY)     # chữ phải thật sự có nét đậm trên ảnh
    for w in D.get_text('words'):
        k = 100 / 72; m = [anh.pixel(a, b)[0] for a in range(max(0, int(w[0] * k)), min(anh.width, int(w[2] * k) + 1)) for b in range(max(0, int(w[1] * k)), min(anh.height, int(w[3] * k) + 1))]
        if max(m) - min(m) < 60: e.append(f'chữ "{w[4]}" bị che hoặc quá mờ')
    print('\n'.join(e) or 'MẶT BẰNG SẠCH'); return bool(e)
if __name__ == '__main__': sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else 'ra', float(sys.argv[2]) if len(sys.argv) > 2 else None))
