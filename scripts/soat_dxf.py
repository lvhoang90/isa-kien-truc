# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Soát nhanh mặt bằng DXF: đồ chồng nhau, đồ lấn tường cột, cửa quét trúng đồ, lối đi hẹp, đồ thò ra ngoài chụp hút hoặc trần treo.
    python soat_dxf.py mat-bang.dxf ra                      tự đoán lớp và vùng vẽ, ra phiếu PNG, PDF và bảng CSV
    python soat_dxf.py mat-bang.dxf ra --loi-di 900         đổi bề rộng lối đi tối thiểu (mm, mặc định 800)
    python soat_dxf.py mat-bang.dxf ra --lop do=THIETBI,tuong=TUONG,cot=COT,cua=CUA,treo=TB-TREN,ranh=RANH
    python soat_dxf.py mat-bang.dxf ra --khung 6300,18000,11300,31500       chỉ soát một vùng (đơn vị của bản vẽ)
    python soat_dxf.py --mau ra                             tạo mặt bằng mẫu có lỗi cài sẵn rồi soát
Cần: pip install ezdxf shapely pillow. File DWG phải lưu thành DXF trước.
Máy chỉ đo hình trên mặt bằng, không biết cao độ và không thay người thiết kế. Lối đi 800 mm là ngưỡng tham khảo, đổi theo tiêu chuẩn của công trình."""
import csv, itertools, math, os, re, sys, unicodedata
import ezdxf
from ezdxf import bbox, path as dxfpath
from shapely import STRtree
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union
from PIL import Image, ImageDraw, ImageFont
G = os.path.dirname(os.path.abspath(__file__))
DOAN = dict(cot=r'\bcot\b|column|s-cols|^cot', tuong=r'tuong|wall|vach', cua=r'^cua|door|\bcua\b', treo=r'treo|tren|hood|chup', ranh=r'ranh|drain', do=r'thiet ?bi|noi ?that|do ?dac|furn|equip|thietbi|noithat|dodac')
TEN = dict(chong='Đồ chồng nhau', tuong='Đồ lấn tường', cot='Đồ lấn cột', cua='Cửa quét trúng đồ', loi='Khe hoặc lối đi hẹp', treo='Đồ ngoài vùng chụp')
def khong_dau(s): return re.sub(r'[_\-./]+', ' ', unicodedata.normalize('NFD', s.lower().replace('đ', 'd')).encode('ascii', 'ignore').decode())
def doan_lop(ten):
    r = {}
    for l in ten:
        k = next((k for k, q in DOAN.items() if re.search(q, khong_dau(l))), None)
        if k: r.setdefault(k, []).append(l)
    return r
def da_giac(e):
    try: P = [(p.x, p.y) for p in dxfpath.make_path(e).flattening(5)]
    except Exception: return None
    if len(P) < 4 or math.dist(P[0], P[-1]) > 1e-3 and not getattr(e, 'closed', False): return None
    q = Polygon(P).buffer(0); return q if q.area > 0 else None
def mo(tep, lop=None, khung=None):
    d = ezdxf.readfile(tep); m = d.modelspace(); L = doan_lop([q.dxf.name for q in d.layers]); L.update(lop or {}); r = {k: [] for k in ('do', 'tuong', 'cot', 'treo', 'ranh')}; cung, chu = [], []; lk = {l: k for k, v in L.items() for l in v}
    def duyet(E, cha=None):
        for e in E:
            l = e.dxf.layer if e.dxf.layer != '0' or cha is None else cha; k = lk.get(l); t = e.dxftype()
            if t == 'INSERT':
                if k == 'do':      # một khối chèn là một món đồ
                    Q = [q for q in (da_giac(v) for v in e.virtual_entities()) if q]; B = bbox.extents(e.virtual_entities(), fast=True); r['do'].append(max(Q, key=lambda q: q.area) if Q and B.has_data and max(q.area for q in Q) > .8 * B.size.x * B.size.y else box(B.extmin.x, B.extmin.y, B.extmax.x, B.extmax.y)) if B.has_data else None
                else: duyet(e.virtual_entities(), l)
            elif t in ('TEXT', 'MTEXT'): s = (e.dxf.text if t == 'TEXT' else e.plain_text()).strip(); s and chu.append((s, Point(e.dxf.insert.x, e.dxf.insert.y)))
            elif t == 'ARC' and k == 'cua': cung.append(e)
            elif k in r and t in ('LWPOLYLINE', 'POLYLINE', 'CIRCLE', 'ELLIPSE'): q = da_giac(e); q and r[k].append(q)
    duyet(m); dv = {1: 25.4, 2: 304.8, 4: 1, 5: 10, 6: 1000}.get(d.header.get('$INSUNITS', 0))
    if r['do']:
        g = sorted(math.sqrt(q.area) for q in r['do'])[len(r['do']) // 2]
        if dv is None or not 100 < g * dv < 5000: cu = dv; dv = min((1, 10, 1000, 25.4), key=lambda k: abs(math.log(g * k / 900))); print(f'Đơn vị trong file ({cu}) không khớp cỡ đồ, tạm hiểu 1 đơn vị = {dv} mm. Hãy kiểm lại một kích thước đã biết.')
    from shapely.affinity import scale as S; D = lambda q: S(q, dv or 1, dv or 1, origin=(0, 0)); dv = dv or 1
    r = {k: [D(q) for q in v] for k, v in r.items()}; chu = [(s, D(p)) for s, p in chu]; C = []
    for e in cung:
        R, a0, a1 = e.dxf.radius * dv, e.dxf.start_angle, e.dxf.end_angle; a1 += 360 * (a1 < a0); x, y = e.dxf.center.x * dv, e.dxf.center.y * dv
        if 450 <= R <= 1800 and 40 <= a1 - a0 <= 185: C.append((Polygon([(x, y)] + [(x + R * math.cos(math.radians(a0 + (a1 - a0) * i / 24)), y + R * math.sin(math.radians(a0 + (a1 - a0) * i / 24))) for i in range(25)]), R))
    return L, r, C, chu, dv
def vung(r):
    """Một file có thể chứa nhiều tờ. Gom đồ đạc cách nhau dưới 4 m thành từng mặt bằng, chọn vùng nhiều món nhất."""
    if not r['do']: return None
    u = unary_union([q.envelope.buffer(2000) for q in r['do']]); H = list(u.geoms) if u.geom_type == 'MultiPolygon' else [u]; H.sort(key=lambda h: (-sum(h.contains(q.centroid) for q in r['do']), -h.centroid.y)); n = [sum(h.contains(q.centroid) for q in r['do']) for h in H]
    if len(H) > 1: print(f'File có {len(H)} cụm mặt bằng, đang soát cụm nhiều đồ nhất ({n[0]} món). Các cụm khác: {n[1:6]}. Dùng --khung để chọn cụm khác.')
    return H[0].envelope.buffer(300).envelope
def soat(r, cung, chu, loi_di=800):
    A = r['do']; so = [(s, p) for s, p in chu if re.fullmatch(r'[A-Za-z]{0,3}\d{1,3}', s)]; ten = []
    for i, q in enumerate(A): g = sorted((q.distance(p), q.centroid.distance(p), s) for s, p in so if q.distance(p) < 250); ten.append(g[0][2] if g else f'đồ {i + 1}')
    bo = set()      # hai nét của cùng một món, vẽ lồng nhau
    for i, j in itertools.combinations(range(len(A)), 2):
        if A[i].intersection(A[j]).area > .80 * min(A[i].area, A[j].area): bo.add((i, j))
    F = []; ghi = lambda k, vat, mm, hinh, muc: F.append(dict(kieu=k, vat=vat, mm=round(mm), hinh=hinh, muc=muc)); hep = lambda q: min(q.bounds[2] - q.bounds[0], q.bounds[3] - q.bounds[1])
    for i, j in itertools.combinations(range(len(A)), 2):
        if (i, j) in bo: continue
        s = A[i].intersection(A[j])
        if s.area > 2000 and hep(s) > 15: ghi('chong', f'{ten[i]} và {ten[j]}', hep(s), s, 2)
    for k in ('tuong', 'cot'):
        U = unary_union(r[k]) if r[k] else None
        for i, q in enumerate(A):
            s = q.intersection(U) if U else None
            if s and s.area > 2000 and max((hep(p) for p in getattr(s, 'geoms', [s])), default=0) > 25: p = max(getattr(s, 'geoms', [s]), key=lambda p: p.area); ghi(k, ten[i], hep(p), p, 2)
    da = set()
    for P, R in cung:
        for i, q in enumerate(A):
            s = P.intersection(q)
            if s.area > 6000 and (ten[i], round(P.centroid.x, -2), round(P.centroid.y, -2)) not in da: da.add((ten[i], round(P.centroid.x, -2), round(P.centroid.y, -2))); ghi('cua', f'cửa {R:.0f} và {ten[i]}', math.sqrt(s.area), s, 3)
    vat = A + r['tuong'] + r['cot']; cay = STRtree(vat); thay = set()
    for i, a in enumerate(A):
        for j in cay.query(a.buffer(loi_di)):
            if j == i or j < i and j < len(A) or (min(i, j), max(i, j)) in bo: continue
            x0, y0, x1, y1 = a.bounds; u0, v0, u1, v1 = vat[j].bounds; oy, ox = min(y1, v1) - max(y0, v0), min(x1, u1) - max(x0, u0); gx, gy = max(u0 - x1, x0 - u1), max(v0 - y1, y0 - v1)
            if oy > 350 and 250 < gx < loi_di: k = box(min(x1, u1), max(y0, v0), max(x0, u0), min(y1, v1)); g = gx
            elif ox > 350 and 250 < gy < loi_di: k = box(max(x0, u0), min(y1, v1), min(x1, u1), max(y0, v0)); g = gy
            else: continue
            trong_ = k.buffer(-10)
            if any(vat[t].intersection(trong_).area > .04 * trong_.area for t in cay.query(trong_) if t not in (i, j)): continue
            n = f'{ten[i]} và {ten[j] if j < len(A) else "tường"}'
            if (n, round(g, -1)) in thay: continue
            thay.add((n, round(g, -1))); canh = lambda b_: (b_[3] - b_[1], b_[2] - b_[0]) if g == gx else (b_[2] - b_[0], b_[3] - b_[1]); dau = [c_ < .95 * d_ for c_, d_ in map(canh, (vat[i].bounds, vat[j].bounds))]        # đầu hồi quay vào nhau thường là khe, không phải chỗ đứng làm việc
            ghi('loi', n, g, k, 1 if g >= .85 * loi_di or dau[0] and dau[1] or j >= len(A) and dau[0] else 2)
    for h in r['treo']:
        for i, q in enumerate(A):
            if q.intersection(h).area > .35 * q.area and not h.buffer(20).contains(q): s = max(getattr(q.difference(h), 'geoms', [q.difference(h)]), key=lambda p: p.area); g = max(h.bounds[0] - q.bounds[0], h.bounds[1] - q.bounds[1], q.bounds[2] - h.bounds[2], q.bounds[3] - h.bounds[3]); g > 25 and ghi('treo', ten[i], g, s, 2)
    F.sort(key=lambda f: (-f['muc'], list(TEN).index(f['kieu']), f['mm'] if f['kieu'] == 'loi' else -f['mm'])); return F, ten
def loi_van(f): m, v = f['mm'], f['vat']; return {'chong': f'{v} chồng nhau {m} mm. Xem cao độ: nếu một món nằm dưới món kia thì được.', 'tuong': f'{v} lấn vào tường {m} mm.', 'cot': f'{v} lấn vào cột {m} mm.', 'cua': f'{v}: cánh cửa mở là chạm.', 'loi': f'Giữa {v} chỉ còn {m} mm.', 'treo': f'{v} thò ra ngoài vùng chụp {m} mm.'}[f['kieu']]
def phieu(ra, ten_tep, r, cung, ten, F, loi_di, V):
    px = lambda n: int(n * 2); f = lambda n, d=True: ImageFont.truetype(os.path.join(G, '..', 'assets', f'BeVietnamPro-{"SemiBold" if d else "Medium"}.ttf'), px(n)); x0, y0, x1, y1 = V.bounds; hang = F[:22]; tl = min(900 / (x1 - x0), 1180 / (y1 - y0)); w, h = (x1 - x0) * tl, (y1 - y0) * tl; W, H = 60 + w + 40 + 560 + 50, max(h + 190, 170 + 58 * len(hang) + 60)
    im = Image.new('RGB', (px(W), px(H)), 'white'); d = ImageDraw.Draw(im, 'RGBA'); T = lambda p: (px(60 + (p[0] - x0) * tl), px(130 + (y1 - p[1]) * tl)); do_ = (216, 69, 46)
    def ve(q, nen=None, net=None, day=1): q = q.intersection(V); [(nen and d.polygon([T(p) for p in g.exterior.coords], fill=nen), net and d.line([T(p) for p in g.exterior.coords], fill=net, width=px(day))) for g in getattr(q, 'geoms', [q]) if g.geom_type == 'Polygon']
    d.text((px(60), px(34)), 'Phiếu soát mặt bằng', fill=(29, 34, 38), font=f(30)); d.text((px(60), px(82)), f'{ten_tep}. Đơn vị mm. Lối đi tối thiểu đặt {loi_di:.0f} mm.', fill=(90, 100, 109), font=f(14, False))
    for q in r['tuong']: ve(q, (201, 205, 209))
    for q in r['ranh']: ve(q, (207, 230, 247), (91, 156, 201))
    for q in r['do']: ve(q, (238, 241, 244), (138, 148, 158))
    for q in r['cot']: ve(q, (43, 47, 51))
    for P, _ in cung: ve(P, None, (107, 118, 128))
    for q in r['treo']: ve(q, None, (122, 79, 192), 1.6)
    for q, t in zip(r['do'], ten): not t.startswith('đồ') and d.text(T((q.centroid.x, q.centroid.y)), t, fill=(89, 99, 108), font=f(11, False), anchor='mm')
    for q in hang: ve(q['hinh'], (*do_, 80), do_, 1.2)
    dat_ = []
    for i, q in enumerate(hang):
        c = T((q['hinh'].centroid.x, q['hinh'].centroid.y)); R = px(10); k = 0
        while any(math.dist(c, o) < 2 * R for o in dat_) and k < 24: k += 1; a = k * 2.4; b = T((q['hinh'].centroid.x, q['hinh'].centroid.y)); c = (b[0] + R * .9 * math.sqrt(k) * math.cos(a), b[1] + R * .9 * math.sqrt(k) * math.sin(a))
        dat_.append(c); d.ellipse([c[0] - R, c[1] - R, c[0] + R, c[1] + R], fill=do_, outline='white', width=px(1)); d.text(c, str(i + 1), fill='white', font=f(11), anchor='mm')
    X, Y = 60 + w + 40, 130
    for i, q in enumerate(hang):
        d.ellipse([px(X), px(Y), px(X + 24), px(Y + 24)], fill=do_ if q['muc'] > 1 else (214, 140, 40)); d.text((px(X + 12), px(Y + 12)), str(i + 1), fill='white', font=f(12), anchor='mm'); d.text((px(X + 36), px(Y - 1)), TEN[q['kieu']], fill=(29, 34, 38), font=f(15)); t = loi_van(q); d.text((px(X + 36), px(Y + 23)), t[0].upper() + t[1:], fill=(60, 68, 75), font=f(12, False)); Y += 58
    d.text((px(X), px(Y + 6)), 'Không thấy lỗi hình học trên mặt bằng.' if not F else f'Còn {len(F) - len(hang)} chỗ nữa trong bảng CSV.' if len(F) > len(hang) else '', fill=(90, 100, 109), font=f(13, False)); d.text((px(60), px(H - 34)), 'Máy chỉ đo trên mặt bằng, không biết cao độ. Người thiết kế quyết định cuối cùng.', fill=(90, 100, 109), font=f(12, False)); im.save(ra + '.png', dpi=(200, 200)); im.save(ra + '.pdf', resolution=200)
def mau(tep):
    """Mặt bằng mẫu 6 x 5 m, cài sẵn năm lỗi để thử công cụ."""
    d = ezdxf.new(units=4); m = d.modelspace(); [d.layers.add(n) for n in ('TUONG', 'COT', 'CUA', 'THIETBI', 'TB-TREN', 'TEXT')]; Q = lambda l, x0, y0, x1, y1: m.add_lwpolyline([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], close=True, dxfattribs={'layer': l}); [Q('TUONG', *q) for q in ((-200, -200, 6200, 0), (-200, 5000, 6200, 5200), (-200, 0, 0, 5000), (6000, 0, 6200, 900), (6000, 1900, 6200, 5000))]; Q('COT', 5800, 4800, 6200, 5200); Q('TB-TREN', 0, 3300, 750, 5000)
    for i, q in enumerate(((0, 3400, 930, 4300), (1500, 3300, 2200, 4900), (2700, 4400, 4200, 5000), (4100, 4300, 5000, 5000), (5000, 1200, 5500, 1800), (-80, 1000, 700, 2200))): Q('THIETBI', *q); m.add_text(str(i + 1), height=120, dxfattribs={'layer': 'TEXT', 'insert': ((q[0] + q[2]) / 2, (q[1] + q[3]) / 2)})
    m.add_arc((6000, 1900), 1000, 180, 270, dxfattribs={'layer': 'CUA'}); d.saveas(tep)
def main(a):
    co = {k: None for k in ('--lop', '--khung', '--loi-di')}; thu = '--mau' in a; a = [q for q in a if q != '--mau']
    for k in co:
        if k in a: i = a.index(k); co[k] = a[i + 1]; del a[i:i + 2]
    if not a: print(__doc__); return
    if thu: os.makedirs(a[0], exist_ok=True); mau(os.path.join(a[0], 'mat-bang-mau.dxf')); a = [os.path.join(a[0], 'mat-bang-mau.dxf'), a[0]]
    tep, ra = a[0], a[1] if len(a) > 1 else 'ra'
    if tep.lower().endswith('.dwg'): raise SystemExit('Đây là DWG. Mở bằng phần mềm CAD và lưu thành DXF rồi chạy lại.')
    lop = {}; [lop.setdefault(q.split('=')[0], []).append(q.split('=')[1]) for q in (co['--lop'] or '').split(',') if '=' in q]; la = set(lop) - set(DOAN)
    if la: raise SystemExit(f'Không hiểu nhóm lớp {sorted(la)}. Có: {", ".join(DOAN)}')
    L, r, cung, chu, dv = mo(tep, lop); print('Lớp:', ', '.join(f'{k} = {"+".join(v)}' for k, v in L.items()) or 'chưa nhận ra lớp nào')
    if not r['do']: raise SystemExit('Không thấy đồ đạc, thiết bị khép kín. Chỉ rõ lớp bằng --lop do=TEN_LOP. Các lớp trong file: ' + ', '.join(q.dxf.name for q in ezdxf.readfile(tep).layers))
    V = box(*(float(v) * dv for v in (lambda k: (k[0], k[2], k[1], k[3]))(co['--khung'].split(',')))) if co['--khung'] else vung(r); r = {k: [q for q in v if V.contains(q.centroid)] for k, v in r.items()}; cung = [c for c in cung if V.contains(c[0].centroid)]; chu = [c for c in chu if V.contains(c[1])]
    loi_di = float(co['--loi-di'] or 800); F, ten = soat(r, cung, chu, loi_di); os.makedirs(ra, exist_ok=True); g = os.path.join(ra, 'phieu-soat_' + os.path.splitext(os.path.basename(tep))[0]); phieu(g, os.path.basename(tep), r, cung, ten, F, loi_di, V)
    with open(g + '.csv', 'w', encoding='utf-8-sig', newline='') as f: w = csv.writer(f); w.writerow(['stt', 'loai', 'vat', 'mm', 'x', 'y', 'nhan_xet']); [w.writerow([i + 1, TEN[q['kieu']], q['vat'], q['mm'], round(q['hinh'].centroid.x / dv, 3), round(q['hinh'].centroid.y / dv, 3), loi_van(q)]) for i, q in enumerate(F)]
    print(f'{len(r["do"])} món đồ, {len(cung)} cánh cửa, {len(F)} chỗ cần xem'); [print(f'  {i + 1:2d}. {TEN[q["kieu"]]}: {loi_van(q)}') for i, q in enumerate(F)]; print('XONG', g + '.png')
if __name__ == '__main__': main(sys.argv[1:])
