# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Bộ bản vẽ M&E mức thiết kế cơ sở, khổ A3 đến A1 theo cỡ nhà: mặt bằng từng tầng theo từng hệ, sơ đồ nguyên lý, bảng tính, ranh giới đấu nối, liên động, điểm BMS, phối hợp.
Cách dùng:  python scripts/me_ve.py vi_du/du_lieu_mau/me-mat-gio.json [thư mục ra]
Mã thoát 2 khi còn va chạm, hở vùng bảo vệ hoặc mục không đạt. Hồ sơ để kỹ sư M&E có chứng chỉ kiểm, sửa và ký; phần PCCC do đơn vị đủ điều kiện thiết kế."""
import sys, os, json, math
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
from shapely import affinity
from engine import Sheet, sw, wrap, to_pdf, to_dxf, KHO, chon_kho
from me_tinh import tinh, LUX, LPD, GIO_TUOI, NGOAI
from me_bo_tri import bo_tri, DAI
DO, XD, XL, CAM, TIM, NAU, LAM = (.8, .05, .05), (0, .3, .75), (0, .5, .2), (.85, .4, 0), (.5, .15, .6), (.5, .28, .05), (0, .5, .6)
MAU = {'den': CAM, 'dien': DO, 'gio': LAM, 'lanh': XD, 'cap_nuoc': XD, 'thoat': NAU, 'chua_chay': DO, 'bao_chay': DO, 'nhe': TIM, 'ngung': LAM, 'hut': XL}; LOP = {'den': 'DIEN', 'dien': 'DIEN', 'gio': 'THIET-BI', 'lanh': 'CAP-NUOC', 'cap_nuoc': 'CAP-NUOC', 'thoat': 'THOAT-THAI', 'chua_chay': 'PCCC', 'bao_chay': 'PCCC', 'nhe': 'THIET-BI', 'ngung': 'THOAT-THAI', 'hut': 'THIET-BI'}
ngay = lambda d: (lambda t: f'{t.day}/{t.month}')(__import__('datetime').date(2026, 1, 1) + __import__('datetime').timedelta(d - 1))
so = lambda v, n=1: ('%.*f' % (n, v)).replace('.', ',')
BQ = 'Lập bằng bộ kỹ năng ISA Kiến Trúc, Lương Việt Hoàng, Viện ISA (CC BY 4.0).'
GHI = 'Mức thiết kế cơ sở, do máy tính lập. Kỹ sư M&E có chứng chỉ hành nghề kiểm, sửa và ký trước khi dùng. Phần PCCC do đơn vị đủ điều kiện thiết kế. Không dùng để thi công, xin phép, thẩm định.'
GIAI_DOAN = 'THIẾT KẾ CƠ SỞ'; TEN_KHONG = 'KHÔNG THEO TỶ LỆ'
LOAI = {'ME': 'Cơ điện', 'D': 'Điện', 'CS': 'Điện', 'OC': 'Điện', 'H': 'Thông gió', 'DH': 'Thông gió', 'N': 'Nước', 'CN': 'Nước', 'C': 'PCCC', 'CC': 'PCCC', 'BC': 'PCCC', 'B': 'Điện nhẹ', 'DN': 'Điện nhẹ', 'P': 'Phối hợp'}
def khung(ma, ten, ct, tl='', bang=True, kho='A3', so_do=False):
    """Tờ vẽ: hình bên trái, bảng và chú thích rộng 170 mm bên phải, khung tên góc dưới phải (vẽ sau, khi đã biết tổng số tờ). so_do: phần sơ đồ vẽ theo toạ độ riêng, phóng 1/0,7."""
    W, H = KHO[kho]; s = Sheet(ma, ten, W, H, scale=''); s.L = (20, 10, W - 10, H - 10); s.kho = kho; s.tl = tl; s.ct = ct; s.cx = W - 185; s.cy = H - 16; p = s.paper; s.khung_giay(); p.text(25, H - 18, ten.upper(), 3.5, a='l', f='B'); p.text(25, H - 25, ct, 2.5, a='l')
    if bang: p.line([(W - 190, 75), (W - 190, H - 10)], 'KHUNG-TEN', lw=.35); s.tw = 170; s.para(s.cx, 88, 170, [GHI, BQ], 2, f='I')
    else: s.para(25, 24, 200, [GHI, BQ], 2, f='I')
    if so_do: s.so_do = s.view(.7, 30, H - 34, 25, 268, name=ten); s.so_do.ph = 1.25
    if kho != 'A3': s.fs = 1.25
    return s
def xong(S, D):
    """Đánh số tờ và vẽ khung tên cho cả bộ."""
    for i, s in enumerate(S): s.khung_ten(LOAI[s.code.split('-')[0]], f'{i + 1}/{len(S)}', s.tl if s.tl.startswith(('Không', '-')) else f'{s.tl}\nKhổ {s.kho}' if s.tl else '-', GIAI_DOAN, s.ct.split('. ')[0] if s.ct.startswith(D['ten']) else D['ten'], (s.name + ('\n' + s.ct[len(D['ten']) + 2:] if len(s.ct) > len(D['ten']) else '')).upper(), **(D.get('khung_ten') or {}))
# ---- ký hiệu: r là cỡ trên giấy (mm); v.S đổi sang mm thật
def kh(v, k, x, y, g=0):
    S = v.S; X, Y = x * 1000, y * 1000
    def o(w, h, lay='THIET-BI', col=None, to=None):
        b = box(X - w * S / 2, Y - h * S / 2, X + w * S / 2, Y + h * S / 2)
        if to is not None: v.fill(b, to)
        v.line(list(b.exterior.coords), lay, col=col, lw=.2, ds='')
    def tr(r, col, to=None): to is not None and v.fill(Point(X, Y).buffer(r * S, 6), to); v.circ(X, Y, r * S, 'PCCC', n=14, col=col, lw=.2, ds='')
    L = lambda *p, col=DO, lw=.2: v.line([(X + a * S, Y + b * S) for a, b in p], 'THIET-BI', col=col, lw=lw)
    if k == 'den': o(.6 * 1000 / S if S <= 200 else 3, .6 * 1000 / S if S <= 200 else 3, 'THIET-BI', CAM, (1, .93, .7))
    elif k == 'den_nho': tr(.9, CAM, (1, .93, .7))
    elif k == 'su_co': v.fill(box(X - 1.2 * S, Y - 1.2 * S, X + 1.2 * S, Y + 1.2 * S), (1, 1, 1)); L((-1.2, -1.2), (1.2, 1.2), (-1.2, 1.2), (1.2, -1.2), (-1.2, -1.2), col=XL, lw=.3)
    elif k == 'exit': o(4.2, 2, col=XL, to=(0, .5, .2))
    elif k == 'o_san': o(2.2, 2.2, col=DO, to=(1, 1, 1)); L((-1.1, -1.1), (1.1, 1.1)); L((-1.1, 1.1), (1.1, -1.1))
    elif k == 'o_tuong': L(*[(1.1 * math.cos(math.radians(q)), 1.1 * math.sin(math.radians(q)) - .8) for q in range(0, 181, 20)], lw=.3); L((0, .3), (0, 1.9), lw=.3); L((-.5, .9), (.5, .9), lw=.3)
    elif k == 'tu': o(5, 2.6, col=DO, to=DO)
    elif k == 'lanh': o(.84 * 1000 / S, .84 * 1000 / S, col=XD, to=(.84, .92, 1)); w = .42 * 1000 / S; L((-w, -w), (w, w), col=XD); L((-w, w), (w, -w), col=XD)
    elif k == 'tuoi': o(1.2 * 1000 / S, .8 * 1000 / S, col=LAM, to=(.75, .93, .94)); L((-2, 0), (2, 0), col=LAM)
    elif k == 'hut': tr(1.5, LAM, (.85, .96, .97)); L((-1, -1), (1, 1), col=LAM)
    elif k == 'spr': tr(.95, DO, (1, 1, 1)); L((-.6, 0), (.6, 0)); L((0, -.6), (0, .6))
    elif k == 'khoi': tr(1.5, DO, (1, .88, .86)); L((-.75, -.5), (0, .65), (.75, -.5))
    elif k == 'nhiet': tr(1.5, DO, (1, .88, .86)); L((-.8, -.55), (.8, -.55)); L((0, -.55), (0, .75))
    elif k == 'binh': v.fill(Polygon([(X - .9 * S, Y - 1.1 * S), (X + .9 * S, Y - 1.1 * S), (X, Y + 1.3 * S)]), DO)
    elif k == 'nut': o(2, 2, col=DO, to=(1, 1, 1)); v.fill(Point(X, Y).buffer(.55 * S), DO)
    elif k == 'tu_cc': tr(1.7, DO, (1, 1, 1)); v.fill(Point(X, Y).buffer(1.7 * S, 8).intersection(box(X - 2 * S, Y - 2 * S, X + 2 * S, Y)), DO); L((-1.7, 0), (1.7, 0))
    elif k == 'wifi': tr(1.3, TIM, (.95, .88, 1)); v.fill(Point(X, Y).buffer(.5 * S), TIM)
    elif k == 'loa': o(2.6, 2.6, col=TIM, to=(.97, .93, 1)); L((-.9, -.4), (-.9, .4), (-.2, .4), (.8, 1), (.8, -1), (-.2, -.4), (-.9, -.4), col=TIM); L((-.2, -.4), (-.2, .4), col=TIM)
    elif k == 'cam': v.fill(box(X - 1.6 * S, Y - .8 * S, X + .8 * S, Y + .8 * S), (1, 1, 1)); L((-1.6, -.8), (.8, -.8), (.8, .8), (-1.6, .8), (-1.6, -.8), col=TIM, lw=.3); v.fill(Polygon([(X + .1 * S, Y - .35 * S), (X + .9 * S, Y - .35 * S), (X + 1.8 * S, Y - .9 * S), (X + 1.8 * S, Y + .9 * S), (X + .9 * S, Y + .35 * S), (X + .1 * S, Y + .35 * S)]), TIM)
    elif k == 'the': o(1.5, 2.3, col=TIM, to=(1, 1, 1)); L((-.7, .3), (.7, .3), col=TIM)
    elif k == 'mang': v.fill(Polygon([(X - 1.2 * S, Y), (X, Y + 1.2 * S), (X + 1.2 * S, Y), (X, Y - 1.2 * S)]), (.75, .6, .88))
    elif k == 'wc': v.fill(Point(X, Y).buffer(1.3 * S), NAU)
def nen_ve(s, t, n, D, S=None):
    g = n['san']; x0, y0, x1, y1 = [q * 1000 for q in g.bounds]; v = s.view(S, 20 + (s.W - 210 - (x1 - x0) / S) / 2, 12 + (s.H - 42 - (y1 - y0) / S) / 2, x0, y0, name=t['ten']); k_ = lambda a: affinity.scale(a, 1000, 1000, origin=(0, 0))
    v.fill(k_(g), .98); v.outline(k_(g), 'TUONG')
    for q in getattr(n['thap'], 'geoms', [n['thap']]): q.geom_type == 'Polygon' and q.area > .05 and v.fill(k_(q), (.93, .93, .93))
    for p, q in n['phong']: v.outline(k_(q), 'NET-THAY', lw=.25)
    for a, b in n['loi']:
        v.fill(k_(b), .93 if a['kieu'] != 'truc' else .6); v.outline(k_(b), 'TUONG')
        if a['kieu'] == 'thang':
            for z in range(1, 11): yy = b.bounds[1] + 1.29 + (b.bounds[3] - b.bounds[1] - 2.58) * z / 11; v.line([(b.bounds[0] * 1000, yy * 1000), (b.bounds[2] * 1000, yy * 1000)], 'NET-MANH')
        if a['kieu'] in ('tm', 'thang_may'): c = [q * 1000 for q in b.bounds]; v.line([(c[0], c[1]), (c[2], c[3])], 'NET-MANH'); v.line([(c[0], c[3]), (c[2], c[1])], 'NET-MANH')
    for x, y, *h in t.get('ban', []): q = affinity.rotate(box(x - .7, y - .35, x + .7, y + .35), h[0] if h else 0, origin=(x, y)); v.outline(k_(q), 'NET-MANH')
    for q in D['truc']: a = q['o']; v.fill(k_(box(*a)), (1, .9, .4)); v.rect(*[z * 1000 for z in a], 'THIET-BI')
    return v
def tuyen(v, U, k, lw=.5, ds=''):
    for l in U.get(k, []):
        if len(l) > 1: v.line([(a * 1000, b * 1000) for a, b in l], LOP[k], col=MAU[k], lw=lw, ds=ds)
def nhan(s, v, ds):
    """Ghi tên ở chỗ trống gần nhất, có đường dẫn."""
    S = v.S; T, L, Fi = s.geo(); bo = [t['box'] for t in T] + [LineString(q[0]) for q in L if len(q[0]) > 1 and q[1] != 'KHUNG-TEN'] + [Polygon(q[0]) for q in Fi if (min(q[2]) if isinstance(q[2], tuple) else q[2]) < .5]; U = unary_union(bo)
    for x, y, t in ds:
        X, Y = v.P((x * 1000, y * 1000)); w = sw(t, 2, 'B') / 2 + .8; ok = None
        for r in range(4, 46, 2):
            for g in range(0, 360, 20):
                a, b = X + r * math.cos(math.radians(g)), Y + r * math.sin(math.radians(g)); q = box(a - w, b - 1.8, a + w, b + 1.8)
                if a - w > 22 and a + w < s.W - 192 and b > 14 and b < s.H - 30 and not q.intersects(U): ok = (a, b, q); break
            if ok: break
        if not ok: continue
        a, b, q = ok; s.paper.fill(q, .99); s.paper.text(a, b, t, 2, f='B'); c = LineString([(X, Y), (a, b)]).difference(q)
        not c.is_empty and c.length > 1 and s.paper.line(list(c.coords), 'NET-MANH'); U = U.union(q)
def chu_giai(s, y, ds):
    """ds: (ký hiệu hoặc hệ tuyến, lời)."""
    p = s.paper; p.text(s.cx, y, 'KÝ HIỆU', 2.6, a='l', f='B'); y -= 6.5; v = s.view(1, 0, 0, 0, 0, name='kh')
    class G:      # ký hiệu vẽ theo cỡ giấy
        S = 1
        def __getattr__(g, n): return getattr(v, n)
    for k, t in ds:
        c = 2 * s.fs; ls = wrap(t, c, 150)
        if k[0] == '~': k = k[1:]; p.line([(s.cx + 1, y), (s.cx + 14, y)], LOP[k], col=MAU[k], lw=.6, ds='dut' if k in ('thoat', 'lanh') else 'cham' if k == 'ngung' else '')
        else:
            g = s.view(210 if k in ('lanh', 'tuoi') else 125, s.cx + 7.5, y, 0, 0, name='kh'); kh(g, k, 0, 0)
        for i, l in enumerate(ls): p.text(s.cx + 18, y - i * 1.7 * c, l, c, a='l')
        y -= 2.8 * c + 1.7 * c * (len(ls) - 1)
    return y - 2
def tach(U, S):
    """Vẽ ống cấp lệch 1,2 mm giấy khỏi ống thoát để đọc được cả hai nét."""
    R = []
    for l in U.get('cap_nuoc', []):
        if len(l) > 1 and LineString(l).length > .01: q = LineString(l).offset_curve(1.2 * S / 1000, join_style=2); R += [list(g.coords) for g in getattr(q, 'geoms', [q]) if not g.is_empty]
    return {'cap_nuoc': R}
def ma_ong(s, v, U, k, ma):
    """Ghi ký hiệu chữ số của đường ống (C1 nước sinh hoạt, C2 chữa cháy, T1 thoát sinh hoạt) giữa nét vẽ, chỗ không đè ký hiệu khác."""
    T, L, Fi = s.geo(); bo = unary_union([t['box'] for t in T] + [LineString(q[0]).buffer(.2) for q in L if len(q[0]) > 1 and q[1] != LOP[k]] + [Polygon(q[0]) for q in Fi if Polygon(q[0]).area < 400]); DS = sorted([(math.dist(a, b), a, b) for l in U.get(k, []) for a, b in zip(l, l[1:])], reverse=True); dat = []
    for d, a, b in DS[:40]:
        for f in (.5, .35, .65, .2, .8):
            x, y = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f; X, Y = v.P((x * 1000, y * 1000)); q = box(X - 2.2, Y - 1.5, X + 2.2, Y + 1.5)
            if d * 1000 / v.S > 7 and not q.intersects(bo) and all(math.dist((X, Y), z) > 45 for z in dat): v.text(x * 1000, y * 1000, ma, 2, f='B', mask=True, col=MAU[k]); dat.append((X, Y)); break
        if len(dat) >= 5: break
    if not dat and DS: d, a, b = DS[0]; nhan(s, v, [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, ma)])
def to_tang(D, R, B, i, S=None):
    t = D['tang'][i]; n, V, U = B['n'], B['V'], B['U']; q = R['lanh'][i]; P = R['dien']['tang'][i]; N = R['nuoc']['tang'][i]; gd = R['gia_dinh']; ra = []; no = i + 1; ten = t['ten']; TD = [k for k in D['truc'] if k['kieu'] == 'dien']; TN = [k for k in D['truc'] if k['kieu'] == 'nuoc']
    from me_bo_tri import nen; G = [nen(q)['san'].bounds for q in D['tang']]; kho, S = chon_kho(max(q[2] - q[0] for q in G) * 1000, max(q[3] - q[1] for q in G) * 1000)
    def mo(ma, he): s = khung(f'{ma}-{no:02d}', he, f"{D['ten']}. {ten}", f'1:{S}', kho=kho); v = nen_ve(s, t, n, D, S); ra.append(s); return s, v
    cot = [56, 66]
    s, v = mo('CS', 'Mặt bằng chiếu sáng'); tuyen(v, U, 'den', .3)
    for k in ('den', 'den_nho', 'su_co', 'exit'): [kh(v, k, *p[:2]) for p in V[k]]
    kh(v, 'tu', *TD[0]['ra']); nhan(s, v, [(*TD[0]['ra'], f'TĐ-{no}')]); rows = [['Vùng', 'm2', 'Đèn', 'Lux tính', 'Cần']] + [[{'mo': 'Không gian mở'}.get(k, n['phong'][j - 1][0]['ten'] if j else ''), so(a, 0), str(m), so(e, 0), str(c)] for j, (k, a, m, e, c) in enumerate(B['lux'])]; y = s.table(s.cx, s.cy, [48, 16, 16, 24, 18], rows, h=2, al='lrrrr') - 7
    y = chu_giai(s, y, [('den', f"Đèn LED âm trần 600 x 600, {gd['den_w']} W, {so(gd['den_lm'] / 1000, 1)} nghìn lm"), ('den_nho', 'Đèn LED tròn: vệ sinh, thang, khoang đệm'), ('su_co', 'Đèn chiếu sáng khẩn cấp, ắc quy 120 phút'), ('exit', 'Đèn chỉ lối ra, luôn sáng'), ('~den', 'Tuyến cấp điện chiếu sáng trong máng'), ('tu', 'Tủ điện tầng')]); s.para(s.cx, y, 170, [f"Mật độ công suất chiếu sáng: {so(R['dien']['lpd'][i])} W/m2, trần quy chuẩn 11 W/m2 cho văn phòng.", 'Lux tính theo phương pháp quang thông với hệ số sử dụng giả định; kiểm lại bằng phần mềm chiếu sáng khi chọn đèn.'], 2, head='GHI CHÚ')
    s, v = mo('OC', 'Mặt bằng ổ cắm và động lực'); tuyen(v, U, 'dien', .4); [kh(v, 'lanh', *p) for p in V['lanh']]; [kh(v, 'tuoi', *p) for p in V['tuoi']]; [kh(v, 'o_san', *p[:2]) for p in V['o_san']]; [kh(v, 'o_tuong', *p) for p in V['o_tuong']]; kh(v, 'tu', *TD[0]['ra']); nhan(s, v, [(*TD[0]['ra'], f'TĐ-{no}')]); c = P['cap']
    y = s.table(s.cx, s.cy, cot, [['Phụ tải tầng', 'Trị số'], ['Chiếu sáng', so(P['den']) + ' kW'], ['Ổ cắm, 25 VA/m2', so(P['o_cam']) + ' kW'], ['Khu bếp nhỏ', so(P['bep']) + ' kW'], ['Dàn lạnh, quạt', so(P['dan_lanh'] + P['quat']) + ' kW'], ['Công suất tính toán', so(P['tt']) + ' kW'], ['Dòng tính toán', so(P['ib']) + ' A'], ['Áp tô mát tổng tầng', f"{c['In']} A, 3 pha"], ['Cáp từ tủ tổng', f"Cu/XLPE/PVC 4x{str(c['mm2']).replace('.', ',')} + E, dài {so(P['dai'])} m"], ['Sụt áp tới tủ tầng', so(c['sut'], 2) + ' %']], h=2) - 7
    y = chu_giai(s, y, [('o_san', 'Hộp ổ cắm sàn: 2 ổ đôi, mỗi hộp phục vụ tối đa 4 bàn'), ('o_tuong', 'Ổ cắm đôi 16 A gắn tường'), ('lanh', 'Cấp điện dàn lạnh'), ('tuoi', 'Cấp điện quạt gió tươi'), ('~dien', 'Thang cáp, tuyến động lực'), ('tu', 'Tủ điện tầng')]); s.para(s.cx, y, 170, ['Mạch ổ cắm dùng thiết bị chống dòng rò 30 mA.', 'Ổ cắm khu ướt đặt ngoài vùng nước bắn, có nắp che.'], 2, head='GHI CHÚ')
    s, v = mo('DH', 'Mặt bằng điều hòa và thông gió'); tuyen(v, U, 'gio', 1.3); tuyen(v, U, 'hut', .9); tuyen(v, U, 'lanh', .35, 'dut'); tuyen(v, U, 'ngung', .3, 'cham'); [kh(v, 'tuoi', *p) for p in V['tuoi']]; [kh(v, 'lanh', *p) for p in V['lanh']]; [kh(v, 'hut', *p) for p in V['wc']]
    y = s.table(s.cx, s.cy, cot, [['Tải lạnh giờ nóng nhất', 'kW'], ['Nắng qua kính', so(q['kinh'])], ['Truyền nhiệt, tán xạ', so(q['vo'])], ['Người', so(q['nguoi'])], ['Đèn và thiết bị', so(q['den'] + q['thiet_bi'])], ['Gió tươi', so(q['gio_tuoi'])], [f"Tổng, dự phòng {round((gd['du_phong_lanh'] - 1) * 100)} %", so(q['tong'])], ['Trên 1 m2 sàn', so(q['wm2'], 0) + ' W/m2'], ['Giờ lớn nhất', f"{q['luc'][1]} giờ, {ngay(q['luc'][0])}"], ['Gió tươi cần', f"{round(q['gio_m3h'])} m3/h"]], h=2) - 7
    y = chu_giai(s, y, [('lanh', f"Dàn lạnh âm trần 4 hướng 7,1 kW: {len(V['lanh'])} bộ"), ('tuoi', f"Quạt gió tươi thu hồi nhiệt, lấy gió qua mặt đứng: {len(V['tuoi'])} bộ"), ('hut', 'Hút vệ sinh 10 lần/giờ; trục hút, quạt mái chưa vẽ'), ('~hut', 'Ống hút vệ sinh vào trục nước'), ('~gio', 'Ống gió tươi, cao 150 mm'), ('~lanh', 'Ống môi chất, có bảo ôn'), ('~ngung', 'Nước ngưng về trục nước, dốc 1 %, dàn lạnh có bơm nâng')]); s.para(s.cx, y, 170, ['Miệng lấy gió tươi phải cách mọi miệng thải từ 5 m (TCVN 5687:2024, 6.4.3 và 6.5.2). Miệng thải của quạt thu hồi nhiệt CHƯA VẼ: phải đặt cách từ 5 m hoặc đưa lên mái. Ống hút qua sàn có van ngăn cháy.', f"Nhánh nước ngưng dài nhất {so(B['dai_ngung'])} m, cần {so(B['roi_ngung'] * 100, 0)} cm trong dải 30 cm dưới đáy sàn."], 2, head='GHI CHÚ')
    s, v = mo('CN', 'Mặt bằng cấp thoát nước'); tuyen(v, U, 'thoat', .9, 'dut'); tuyen(v, tach(U, v.S), 'cap_nuoc', .4); [kh(v, 'wc', *p) for p in V['wc'] + V['bep']]; nhan(s, v, [((k['o'][0] + k['o'][2]) / 2, (k['o'][1] + k['o'][3]) / 2, k['ten']) for k in TN if U['cap_nuoc']]); ma_ong(s, v, tach(U, v.S), 'cap_nuoc', 'C1'); ma_ong(s, v, U, 'thoat', 'T1'); w = V['wc']
    y = s.table(s.cx, s.cy, cot, [['Thiết bị', 'Số lượng'], ['Xí', str(N['xi'])], ['Chậu rửa', str(N['chau'])], ['Tiểu nam', str(N['tieu'])], ['Chậu bếp', str(N['bep'])], ['Tổng đương lượng', so(N['dl'], 2)], ['Xí nên có, 1 cho 30 người', f"{N['can']}"]], h=2) - 7
    y = chu_giai(s, y, [('~cap_nuoc', 'C1: cấp nước sinh hoạt, ống PPR D25, nhánh D20; vẽ lệch khỏi ống thoát cho dễ đọc'), ('~thoat', 'T1: thoát nước sinh hoạt, ống uPVC: xí D110, chậu D60, dốc 2 %'), ('wc', 'Cụm thiết bị vệ sinh, chậu bếp')]); s.para(s.cx, y, 170, [f"Nhánh thoát dài nhất {so(B['dai_thoat'])} m, hạ {so(B['roi'] * 100, 0)} cm gồm cả thân ống, nằm gọn trong dải {round((DAI['thoat'][1] - DAI['thoat'][0]) * 100)} cm dưới đáy sàn. Ống nằm dưới sàn tầng này, tức trong trần tầng dưới.", 'Mức 1 xí cho 30 người là mốc tham khảo của trụ sở cơ quan, chưa có mức bắt buộc riêng cho văn phòng cho thuê.'] + ([f"THIẾU: tầng có {N['xi']} xí, mốc tham khảo là {N['can']}. Cần kiến trúc xét thêm."] if N['xi'] < N['can'] else []), 2, head='GHI CHÚ')
    s, v = mo('CC', 'Mặt bằng chữa cháy'); tuyen(v, U, 'chua_chay', .5); [kh(v, 'spr', *p) for p in V.get('spr', [])]; [kh(v, 'tu_cc', *p) for p in V['tu_cc']]; [kh(v, 'binh', *p) for p in V['binh'] if p not in V['tu_cc']]; nhan(s, v, [(*p, f'HN-{no}.{j + 1}') for j, p in enumerate(V['tu_cc'])]); ma_ong(s, v, U, 'chua_chay', 'C2')
    y = s.table(s.cx, s.cy, cot, [['Nội dung', 'Trị số'], ['Đầu phun tự động', str(len(V.get('spr', []))) if R['chay']['spr'] else 'không bắt buộc theo số liệu vào'], ['Sàn được đầu phun che phủ', (so(100 * B['phu'].get('spr', 0), 1) + ' %' if B['phu'].get('spr', 0) < .99 else 'khoảng 99 %, lưới kiểm 0,4 m') if R['chay']['spr'] else '-'], ['Tủ họng nước', str(len(V['tu_cc']))], ['Bình chữa cháy', f"{len(V['binh'])} vị trí, từ 2-A mỗi nơi"]], h=2) - 7
    y = chu_giai(s, y, ([('spr', 'Đầu phun tự động, mỗi đầu lo ô vuông tối đa 4 x 4 m, cách tường tối đa 2 m')] if V.get('spr') else []) + ([('tu_cc', 'Tủ họng nước D50, vòi 20 m, kèm bình')] if V['tu_cc'] else []) + [('binh', 'Bình chữa cháy; quãng đường đi tới bình tối đa 20 m')] + ([('~chua_chay', 'C2: cấp nước chữa cháy, ống thép D25 đến D80')] if U.get('chua_chay') else [])); s.para(s.cx, y, 170, (['Vùng xám nhạt: chỗ thấp hoặc vướng kết cấu, chưa bố trí đầu phun; đơn vị thiết kế PCCC xét riêng.'] if V.get('spr') else []) + (['Tia họng nước phải với tới mọi điểm: kiểm bằng chiều dài vòi trải theo lối đi.', f"Mỗi điểm cần {R['chay']['tia']} tia" + (' từ các tủ trên ống đứng khác nhau (QCVN 10, H.2.11).' if R['chay']['tia'] > 1 else '.')] if V['tu_cc'] else []) + ['Vị trí bình đặt theo khoảng cách đường chim bay 14 m; đo lại theo lối đi thật.'], 2, head='GHI CHÚ')
    s, v = mo('BC', 'Mặt bằng báo cháy tự động'); tuyen(v, U, 'bao_chay', .35); [kh(v, 'khoi', *p) for p in V['khoi']]; [kh(v, 'nhiet', *p) for p in V['nhiet']]; [kh(v, 'nut', *p) for p in V['nut']]
    y = s.table(s.cx, s.cy, cot, [['Nội dung', 'Trị số'], ['Đầu báo khói', str(len(V['khoi']))], ['Đầu báo nhiệt, khu bếp', str(len(V['nhiet']))], ['Nút ấn, kèm chuông đèn', str(len(V['nut']))], ['Sàn được đầu báo che phủ', so(100 * B['phu']['khoi'], 1) + ' % điểm lưới 0,4 m']], h=2) - 7
    y = chu_giai(s, y, [('khoi', 'Đầu báo khói địa chỉ, cách nhau tối đa 10,2 m, cách tường 0,5 đến 5,1 m'), ('nhiet', 'Đầu báo nhiệt, cách nhau tối đa 7,2 m'), ('nut', 'Nút ấn báo cháy, chuông, đèn chớp'), ('~bao_chay', 'Tuyến cáp báo cháy chống cháy, mạch vòng đi và về cùng máng')]); s.para(s.cx, y, 170, (['Trong khe hẹp dưới 1,1 m không giữ được 0,5 m tới hai bên: đầu báo đặt giữa khe, đơn vị thiết kế xét.'] if B['hep_bc'] else []) + (['Đầu báo trong trục kỹ thuật hẹp đặt giữa trục, không giữ được 0,5 m tới vách.'] if any(q['kieu'] == 'truc' for q in t['loi']) else []) + ['Khoảng trên trần giả cao từ 0,35 m, có ống bọc cháy được hoặc máng cáp: xét thêm đầu báo trên trần (QCVN 10, Phụ lục A mục 7). Chưa vẽ.', 'Mạch báo cháy đi máng riêng, không chung với cáp động lực.'], 2, head='GHI CHÚ')
    s, v = mo('DN', 'Mặt bằng điện nhẹ'); tuyen(v, U, 'nhe', .4); [kh(v, 'mang', *p[:2]) for p in V['o_san']]; [kh(v, k, *p) for k in ('wifi', 'loa', 'cam', 'the') for p in V[k]]; kh(v, 'tu', *TD[-1]['ra']); nhan(s, v, [(*TD[-1]['ra'], f'RACK-{no}')]); mang = sum(k[2] for k in V['o_san']) * 2 + len(V['wifi']) * 2 + len(V['cam']) + len(V['the'])
    y = s.table(s.cx, s.cy, cot, [['Thiết bị', 'Số lượng'], ['Điểm mạng dây cho bàn', str(2 * sum(k[2] for k in V['o_san']))], ['Bộ phát wifi', str(len(V['wifi']))], ['Loa trần', str(len(V['loa']))], ['Camera', str(len(V['cam']))], ['Đầu đọc thẻ', str(len(V['the']))], ['Cổng chuyển mạch cần', f'{mang}, chọn {math.ceil(mang * 1.2 / 24) * 24} cổng']], h=2) - 7
    y = chu_giai(s, y, [('mang', 'Hộp mạng âm sàn, 2 điểm cho mỗi bàn'), ('wifi', 'Bộ phát wifi trần'), ('loa', 'Loa trần: âm thanh nền, thông báo'), ('cam', 'Camera'), ('the', 'Đầu đọc thẻ cửa'), ('~nhe', 'Máng cáp điện nhẹ'), ('tu', 'Tủ mạng tầng')]); s.para(s.cx, y, 170, ['Khóa cửa trên đường thoát nạn tự mở khi có báo cháy hoặc mất điện.', 'Bán kính wifi 11 m, loa 6 m là giả định bố trí, khảo sát lại khi chọn thiết bị.'], 2, head='GHI CHÚ')
    return ra
if __name__ == '__main__':
    import me_so_do
    if len(sys.argv) < 2: raise SystemExit(__doc__)
    me_so_do.chay(sys.argv)
