# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Sơ đồ thoát nạn từng tầng, khổ A3 đến A1 theo cỡ nhà, PDF và DXF.  python thoat_nan.py <tầng.json> <thư mục ra> [--hoan-cong 1|2]
Tự tìm đường đi ngắn nhất (lưới 0,1 m, lối rộng từ 0,8 m, cách mép sàn và đồ đạc 0,4 m) từ chỗ có người xa nhất tới lối ra gần nhất, và đường dài nhất khi lối gần nhất bị chặn, xét mọi chỗ ngồi.
Đo thêm bề rộng lối liền giữa các lối ra: QCVN 06 mục 3.3.6 cần từ 1,0 m, hành lang chung trên 50 người từ 1,2 m. Đo riêng ô cửa hẹp nhất phải đi qua giữa các lối ra. Mã thoát khác 0 khi có chỗ kẹt, chỗ chỉ còn một lối, tầng chỉ có một lối ra, hoặc lối ra bị bịt (không chỗ ngồi nào tới được).
--hoan-cong: thêm khung dấu bản vẽ hoàn công theo Phụ lục IIb Nghị định 207/2026/NĐ-CP (1: một nhà thầu; 2: thầu chính, thầu phụ, EPC, chìa khóa trao tay). Tên lấy từ khóa "khung_ten" nếu có; ngày và chữ ký luôn để trống.
Tệp vào, đơn vị mét: {ten, tang: [{ten, nguoi, san: [[x, y]...] hoặc nhiều mảng, phong: [{ten, dg}], loi: [{ten, dg}], do: [[x0, y0, x1, y1]], cua: [[x, y, rộng]], loi_ra: [[x, y, rộng, hướng độ]], loi_ra_rieng: như loi_ra, cho cửa buồng thang mở thẳng ra ngoài ở tầng trệt mà người trong tầng không đi qua, diem: [[x, y]], thap: [[[x, y]...]] vùng cao dưới 2 m hoặc vướng kết cấu, lan_can: [[[x, y], [x, y]]]}]}"""
import json, math, os, sys, numpy as np
from shapely import contains_xy
from shapely.geometry import LineString, Polygon, Point, box
from shapely.ops import unary_union
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra, connected_components
from engine import Sheet, to_pdf, to_dxf, sw
B = .1; XANH, DO_ = (0, .45, .12), (.85, .35, 0)
def nha(t):
    s = t['san']; s = s if isinstance(s[0][0], (list, tuple)) else [s]; san = unary_union([Polygon(q) for q in s]); tu = unary_union([Polygon(p['dg']).boundary.buffer(.07, join_style=2) for p in t.get('phong', []) + t.get('loi', [])]) if t.get('phong') or t.get('loi') else Polygon()
    ho = [Point(x, y).buffer(w / 2, quad_segs=1).envelope for x, y, w in t.get('cua') or []] + [Point(x, y).buffer(w / 2).envelope for x, y, w, h in t['loi_ra'] + (t.get('loi_ra_rieng') or [])]
    return san, tu.difference(unary_union(ho)) if ho else tu
chan = lambda t: unary_union([Polygon(q).buffer(0) for q in t.get('thap', [])] + [LineString(q).buffer(.02) for q in t.get('lan_can', [])])
def noi(t, san, tu, rong):
    """Vùng tâm người đi được khi lối rộng `rong` m: cách tường, đồ đạc, mép sàn, lan can nửa bề rộng."""
    r = rong / 2 - .02; do = unary_union([tu, chan(t)] + [box(*q) for q in t.get('do', [])]); ho = [(x, y, w) for x, y, w in t.get('cua') or []] + [(x, y, w) for x, y, w, h in t['loi_ra']]
    o = unary_union([Point(x, y).buffer(w / 2).envelope for x, y, w in ho]) if ho else Polygon()
    di = san.union(o.intersection(san.buffer(.6))).buffer(-r).difference(do.buffer(r)); qua = []      # qua ô cửa: dải giữa cửa, hẹp hơn lối thường
    for x, y, w in ho: q = Point(x, y).buffer(r + .25, quad_segs=2).envelope; qua.append(q.difference(do.buffer(min(r, w / 2 - .06))).intersection(san.union(q.difference(san)).buffer(0)) if w + .05 >= min(rong, .8) else Polygon())
    return unary_union([di] + [q.intersection(unary_union([san.buffer(.0), o.buffer(.3)])) for q in qua])
def luoi(t, san, B=B): x0, y0, x1, y1 = san.bounds; return np.meshgrid(np.arange(x0 - .5, x1 + .5, B), np.arange(y0 - .5, y1 + .5, B))
def rong_noi(t, san, tu):
    """(bề rộng lớn nhất, bước 5 cm, mà vẫn đi liền giữa các lối ra; ô cửa hẹp nhất phải đi qua, None khi không phải qua cửa nào). Sàn chia nhiều cụm lối ra thì lấy trị nhỏ nhất. (None, None) khi có dưới hai lối ra."""
    from scipy.ndimage import label
    if len(t['loi_ra']) < 2: return None, None
    X, Y = luoi(t, san, .05)
    def cham(t, tu, w):      # mỗi lối ra chạm những vùng đi được nào
        M = contains_xy(noi(t, san, tu, w), X, Y); L, _ = label(M, np.ones((3, 3))); return [set(L[(np.hypot(X - x, Y - y) < w / 2 + .35) & M]) - {0} for x, y, _w, h in t['loi_ra']]
    lien = lambda ds, n: bool(set.intersection(*[ds[i] for i in n])); d0 = cham(t, tu, .8); q = {frozenset(i for i, d in enumerate(d0) if k in d) for k in set().union(*d0)}; cum = [n for n in q if len(n) > 1 and not any(n < m for m in q)]
    if not cum: return 0., None
    hep = None; C = t.get('cua') or []; u, tv = dict(t, cua=[]), None      # bỏ dần cửa hẹp: còn nối được thì cửa đó không bắt buộc
    for v in sorted({c[2] for c in C}):
        q = dict(t, cua=[c for c in C if c[2] > v + 1e-6]); d = cham(q, nha(q)[1], .8)
        if not all(lien(d, n) for n in cum): hep = v; break
    u = dict(t, cua=[c for c in C if hep is not None and c[2] >= hep - 1e-6]); tv = nha(u)[1]; tot = .8      # đo bề rộng trên đúng tuyến đó: chỉ giữ cửa rộng từ trị số trên, không cần cửa thì bịt hết
    for w in [round(.85 + .05 * k, 2) for k in range(16)]:
        d = cham(u, tv, w)
        if not all(lien(d, n) for n in cum): break
        tot = w
    return tot, hep
def kiem_vao(t, i):
    """Bắt lỗi khai trước khi tính, báo bằng lời."""
    ten = t.get('ten') or 'Tầng %d' % (i + 1); loi = lambda s: (_ for _ in ()).throw(SystemExit(f'{ten}: {s} Sửa rồi chạy lại.')); t['ten'] = ten
    for k in ('san', 'loi_ra', 'diem'): t.get(k) or loi(f"thiếu '{k}'" + {'san': ' (đường bao sàn).', 'loi_ra': '.', 'diem': ' (chỗ có người).'}[k])
    for k in ('phong', 'loi', 'do', 'cua', 'thap', 'lan_can', 'loi_ra_rieng'): t[k] = t.get(k) or []
    try:
        s = t['san'] if isinstance(t['san'][0][0], (list, tuple)) else [t['san']]; G = [('san', Polygon(q)) for q in s] + [(k, Polygon(p['dg'])) for k in ('phong', 'loi') for p in t[k]]; [float(v) for k in ('thap', 'lan_can') for q in t[k] for p in (q if len(q) >= (3 if k == 'thap' else 2) else [None]) for v in (p if len(p) == 2 else [None])]; [float(v) for k, n in (('loi_ra', 4), ('loi_ra_rieng', 4), ('cua', 3), ('do', 4), ('diem', 2)) for q in t[k] for v in (q if len(q) == n else [None])]
    except (TypeError, ValueError, KeyError, IndexError): loi('có trường khai sai dạng, xem mẫu vi_du/du_lieu_mau/thoat-nan-mat-gio.json.')
    for k, g in G: g.is_valid or loi(f"đa giác trong '{k}' tự cắt hoặc hỏng.")
    b = unary_union([g for k, g in G if k == 'san']).bounds; max(b[2] - b[0], b[3] - b[1]) <= 500 or loi('sàn dài trên 500 m. Đơn vị là mét, có thể đã khai bằng mm.')
def duong(t, san, tu, rong=.8):
    """Trả về (đường từ chỗ xa nhất tới lối gần nhất, đường dài nhất khi lối gần nhất bị chặn, số chỗ kẹt, số chỗ chỉ tới được một lối, các lối ra bị bịt). Mỗi đường: (điểm, dài, thứ tự lối ra)"""
    X, Y = luoi(t, san); M = contains_xy(noi(t, san, tu, rong), X, Y); H, W = M.shape; id_ = np.arange(H * W).reshape(H, W); hg, co, tr = [], [], []
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
        a = M[:H - dy, max(0, -dx):W - max(0, dx)] & M[dy:, max(0, dx):W - max(0, -dx)]; p = id_[:H - dy, max(0, -dx):W - max(0, dx)][a]; q = id_[dy:, max(0, dx):W - max(0, -dx)][a]; hg.append(p); co.append(q); tr.append(np.full(p.size, B * math.hypot(dx, dy)))
    G = coo_matrix((np.concatenate(tr), (np.concatenate(hg), np.concatenate(co))), (H * W, H * W)).tocsr(); P = np.c_[X.ravel(), Y.ravel()]; o = np.flatnonzero(M.ravel())
    def gan(x, y, r):      # ô đi được gần nhất, không bắt xuyên qua tường
        if not len(o): return None, 9
        d = np.hypot(P[o, 0] - x, P[o, 1] - y)
        for k in d.argsort()[:400]:
            if d[k] > r: break
            if not LineString([(x, y), P[o[k]]]).buffer(.01).intersects(tu): return o[k], d[k]
        return None, 9
    ng = [gan(x, y, .6)[0] for x, y, w, h in t['loi_ra']]; bit = [k + 1 for k, q in enumerate(ng) if q is None]; con = [k for k, q in enumerate(ng) if q is not None]; diem = t.get('diem') or []
    if not con: return None, None, len(diem), 0, bit
    D, T = dijkstra(G, directed=False, indices=[ng[k] for k in con], return_predecessors=True); m1 = m2 = (-1, None); kep = mot = 0; toi = np.zeros(len(con), bool)
    for x, y in diem:
        i, r = gan(x, y, .9); d = np.sort(D[:, i]) if i is not None else [np.inf]; toi |= np.isfinite(D[:, i]) if i is not None else False
        if not np.isfinite(d[0]): kep += 1; continue
        if d[0] + r > m1[0]: m1 = (d[0] + r, i, (x, y), 0)
        if len(t['loi_ra']) > 1:
            if len(d) < 2 or not np.isfinite(d[1]): mot += 1
            elif d[1] + r > m2[0]: m2 = (d[1] + r, i, (x, y), 1)
    bit = sorted(bit + [con[k] + 1 for k in np.flatnonzero(~toi) if toi.any()])      # không chỗ ngồi nào tới được: coi là bị bịt
    def ve(q):
        if q[1] is None: return None
        j = D[:, q[1]].argsort()[q[3]]; c, v = [], q[1]
        while v >= 0: c.append(tuple(P[v])); v = T[j][v]
        return [q[2]] + list(LineString(c).simplify(.05).coords if len(c) > 1 else c * 2), q[0], con[j]
    return ve(m1), ve(m2), kep, mot, bit
DAU = {1: ['Người lập', 'Chỉ huy trưởng công trình hoặc giám đốc dự án', 'Tư vấn giám sát trưởng'],
       2: ['Người lập', 'Chỉ huy trưởng hoặc giám đốc dự án của nhà thầu phụ', 'Chỉ huy trưởng hoặc giám đốc dự án của nhà thầu chính', 'Tư vấn giám sát trưởng']}
def dau_hoan_cong(s, x, y, w, mau, kt={}):
    """Khung dấu hoàn công; x, y là góc dưới trái, mm giấy"""
    from engine import wrap
    p = s.paper; C = DAU[mau]; h = 46; n = len(C); p.rect(x, y, x + w, y + h, 'KHUNG-TEN', col=(.8, 0, 0)); R_ = (.8, 0, 0)
    for z in (h - 8, h - 20): p.line([(x, y + z), (x + w, y + z)], 'BANG', col=R_)
    p.text(x + w / 2, y + h - 4, kt.get('nha_thau') or 'TÊN NHÀ THẦU THI CÔNG XÂY DỰNG', 2.2, f='B', col=R_); p.text(x + w / 2, y + h - 11.7, 'BẢN VẼ HOÀN CÔNG', 3, f='B', col=R_); p.text(x + w / 2, y + h - 17, 'Ngày ..... tháng ..... năm .....', 2, col=R_)
    TN = [kt.get(k, '') for k in (('lap_hoan_cong', 'chi_huy', 'giam_sat') if n == 3 else ('lap_hoan_cong', 'chi_huy_phu', 'chi_huy', 'giam_sat'))]
    for i, t in enumerate(C):
        TN[i] and p.text(x + w * (i + .5) / n, y + 8.5, TN[i], 2, col=R_)
        a = x + w * i / n; i and p.line([(a, y), (a, y + h - 20)], 'BANG', col=R_); p.mtext(a + w / n / 2, y + h - 26.5, wrap(t, 1.8, w / n - 3, 'B'), 1.8, f='B', col=R_); p.mtext(a + w / n / 2, y + 4.5, wrap('(họ tên, chữ ký)' if 'Chỉ huy' in t else '(họ tên, chức vụ, chữ ký)', 1.8, w / n - 3, 'I'), 1.8, f='I', col=R_)
def to(t, ten, no, hc=0, kho=None, kt={}):
    san, tu = nha(t); d1, d2, kep, mot, bit = duong(t, san, tu); rn, ch = rong_noi(t, san, tu); x0, y0, x1, y1 = [q * 1000 for q in san.bounds]
    from engine import KHO, chon_kho
    kho = kho or chon_kho(x1 - x0, y1 - y0, le=(0, 12)); kho, S = kho
    W, H = KHO[kho]; s = Sheet('TN-%02d' % no, t['ten'], W, H, scale=''); s.L = (20, 10, W - 10, H - 10); p = s.paper; s.khung_giay(); s.kho = (kho, S); s.fs = 1.25 if kho != 'A3' else 1
    v = s.view(S, 20 + (W - 210 - (x1 - x0) / S) / 2, 14 + (H - 54 - (y1 - y0) / S) / 2, x0, y0, name=t['ten']); k_ = lambda g: __import__('shapely').affinity.scale(g, 1000, 1000, origin=(0, 0)); m = lambda q: [(a * 1000, b * 1000) for a, b in q]
    v.fill(k_(san), .97); v.outline(k_(san), 'TUONG'); [v.fill(k_(g), (.96, .86, .84)) for g in getattr(chan(dict(thap=t.get('thap', []))), 'geoms', [chan(dict(thap=t.get('thap', [])))]) if g.area > .05]; v.fill(k_(tu), .35); [v.line(m(q), 'THIET-BI', lw=.35) for q in t.get('lan_can', [])]
    for q in t.get('do', []): v.rect(*[a * 1000 for a in q], 'THIET-BI')
    for d, c, lw, ds in ((d2, DO_, .55, 'dut'), (d1, XANH, .9, '')):
        if not d: continue
        q = m(d[0]); v.line(q, 'THOAT-NAN', col=c, lw=lw, ds=ds); a, b = q[-2], q[-1]; L = LineString(q)
        for e in np.arange(3500, L.length - 500, 5000): a_, b_ = L.interpolate(e - 300), L.interpolate(e + 300); g = math.atan2(b_.y - a_.y, b_.x - a_.x); r = 3.2 * S; v.fill(Polygon([(b_.x, b_.y)] + [(b_.x - r * math.cos(g + w), b_.y - r * math.sin(g + w)) for w in (.32, -.32)]), c, 'THOAT-NAN')
    if d1: x, y = m([d1[0][0]])[0]; v.fill(Point(x, y).buffer(1.7 * S), XANH, 'THOAT-NAN')
    if d2 and (not d1 or d2[0][0] != d1[0][0]): x, y = m([d2[0][0]])[0]; v.fill(Point(x, y).buffer(1.7 * S), DO_, 'THOAT-NAN')
    bien = []
    tuyen = unary_union([LineString(m(d[0])).buffer(.8 * S) for d in (d1, d2) if d] + [k_(tu).buffer(.5 * S), k_(san).boundary] + [box(*[a * 1000 for a in q]) for q in t.get('do', [])])
    for i, (x, y, w, h) in enumerate(t['loi_ra'] + (t.get('loi_ra_rieng') or [])):      # nhãn lối ra: chọn chỗ gần cửa không đè lên đường, tường, đồ đạc
        n = f'LỐI RA {i + 1}' if i < len(t['loi_ra']) else 'CỬA THANG'; nr = sw(n, 2.2, 'B') / 2 + 1.5; o = []
        for r in (6, 8, 10, 13, 16, 20):
            for lech in (0, 30, -30, 60, -60, 90, -90):
                g = math.radians(h + lech); cx, cy = x * 1000 + math.cos(g) * r * S * (1.6 if abs(math.cos(g)) > .7 else 1), y * 1000 + math.sin(g) * r * S; o.append((cx, cy, box(cx - nr * S, cy - 2.4 * S, cx + nr * S, cy + 2.4 * S)))
        cx, cy, k = next((q for q in o if not q[2].intersects(tuyen) and not any(q[2].intersects(z) for z in bien)), o[1]); v.fill(k, .99); v.outline(k, 'THOAT-NAN'); v.text(cx, cy, n, 2.2, f='B', col=XANH); bien.append(k)
    ve = unary_union([LineString(m(d[0])).buffer(1.5 * S) for d in (d1, d2) if d] + bien + [k_(tu).buffer(.5 * S)] + [box(*[a * 1000 for a in q]) for q in t.get('do', [])])
    for q in t.get('phong', []) + t.get('loi', []):      # tên phòng: chỉ ghi khi có chỗ trống vừa chữ
        if not q.get('ten'): continue
        g = k_(Polygon(q['dg'])); a, b, c, e = g.bounds; w, h = sw(q['ten'], 1.9) * S / 2 + 300, 2 * S
        for z in sorted(np.linspace(b + h, e - h, 15) if e - b > 2 * h else [(b + e) / 2], key=lambda z: abs(z - (b + e) / 2)):
            o = box((a + c) / 2 - w, z - h * .8, (a + c) / 2 + w, z + h * .8)
            if g.contains(o) and not o.intersects(ve): v.text((a + c) / 2, z, q['ten'], 1.9); break
    p.text(25, H - 18, 'SƠ ĐỒ THOÁT NẠN', 3.5, a='l', f='B'); p.text(25, H - 25, f"{ten}. {t['ten']}", 2.5, a='l'); p.line([(W - 190, 75), (W - 190, H - 10)], 'KHUNG-TEN', lw=.35); X = W - 185; y = H - 16; s.tw = 170
    so = lambda q: ('%.1f' % q).replace('.', ',')
    rows = [['Nội dung', 'Trị số'], ['Diện tích sàn', f'{so(san.area)} m2'], ['Số người tính toán', str(t.get('nguoi', 'chưa có'))], ['Số lối ra thoát nạn', str(len(t['loi_ra']))]] + ([['Cửa buồng thang ra thẳng ngoài', str(len(t['loi_ra_rieng']))]] if t.get('loi_ra_rieng') else []) + ([['Xa nhất tới lối gần nhất', f'{so(d1[1])} m, lối {d1[2] + 1}']] if d1 else []) + ([['Xa nhất khi lối gần nhất bị chặn', f'{so(d2[1])} m, lối {d2[2] + 1}' if d2 else 'không còn lối']] if d1 else []) + ([['Rộng lối liền giữa các lối ra', ('từ ' + ('%.2f' % rn).replace('.', ',') + ' m') if rn else 'dưới 0,8 m'], ['Cửa hẹp nhất giữa các lối ra', ('%.2f' % ch).replace('.', ',') + ' m' if ch else 'không qua cửa nào' if rn else 'không đo được']] if rn is not None else []) + ([['KẸT: chỗ không có lối đi 0,8 m', str(kep)]] if kep else []) + ([['HỎNG: chỗ chỉ tới được một lối', str(mot)]] if mot else []) + ([['HỎNG: lối ra bị bịt', ', '.join(map(str, bit))]] if bit else [])
    y = s.table(X, y, [70, 50], rows, h=2.2) - 8; p.text(X, y, 'KÝ HIỆU', 2.5, a='l', f='B'); y -= 7
    for c, lw, ds, n in ((XANH, .9, '', 'Đường tới lối ra gần nhất'), (DO_, .55, 'dut', 'Đường dài nhất khi lối gần nhất bị chặn')): p.line([(X, y), (X + 16, y)], 'THOAT-NAN', col=c, lw=lw, ds=ds); p.text(X + 20, y, n, 2 * s.fs, a='l'); y -= 7
    if any(Polygon(q).area > .05 for q in t.get('thap', [])): p.fill(box(X + 2, y - 2, X + 14, y + 2), (.96, .86, .84)); p.text(X + 20, y, 'Cao dưới 2 m hoặc vướng kết cấu: không tính là lối đi', 2 * s.fs, a='l'); y -= 6.5
    p.fill(Point(X + 8, y).buffer(1.7), XANH, 'THOAT-NAN'); p.text(X + 20, y, 'Chỗ có người xa nhất (cam: khi lối gần nhất bị chặn)', 2 * s.fs, a='l'); y -= 9
    s.para(X, y, 170, ['1. Quãng đường đo theo lối đi, không đo đường thẳng.', '2. Cửa trên đường thoát mở theo chiều thoát, không khóa chặn từ trong.', '3. Đèn chỉ dẫn, bình, họng nước, đầu báo: đơn vị thiết kế PCCC bố trí.', '4. Căn cứ: QCVN 06:2022/BXD và Sửa đổi 1:2023, mục 3.2, 3.3, Phụ lục G.'], 2, head='GHI CHÚ')
    if hc: s.tw = None; dau_hoan_cong(s, W - 185, 94, 170, hc, kt)
    s.para(W - 185, 90, 170, ['Sơ đồ do máy tính lập để soát phương án. Đơn vị thiết kế có chức năng kiểm tra, ký và đóng dấu trước khi dùng trong hồ sơ.' if not hc else 'Mẫu khung hoàn công. Chỉ có giá trị khi nhà thầu thi công đo thực tế, ghi đúng kích thước, vật liệu, thiết bị đã lắp và các bên ký.'], 2.1, f='I')
    s.para(W - 185, 79.6, 170, 'Lập bằng bộ kỹ năng ISA Kiến Trúc, Lương Việt Hoàng, Viện ISA (CC BY 4.0).', 2, f='I'); return s, d1, d2, kep, mot, bit, rn, ch
if __name__ == '__main__':
    if len(sys.argv) < 2: raise SystemExit(__doc__)
    a_ = sys.argv[sys.argv.index('--hoan-cong') + 1:][:1] if '--hoan-cong' in sys.argv else ['0']
    if a_ not in (['0'], ['1'], ['2']): raise SystemExit('--hoan-cong cần số 1 (một nhà thầu) hoặc 2 (thầu chính, thầu phụ, EPC, chìa khóa trao tay)')
    D = json.load(open(sys.argv[1], encoding='utf8')); hong = []; don = []; so_ = []; ra = sys.argv[2] if len(sys.argv) > 2 else 'ra_thoat_nan'; os.makedirs(ra, exist_ok=True); hc = int(a_[0]); S = []; n = 0
    D['ten'] = D.get('ten') or 'Chưa đặt tên'
    if not D.get('tang'): raise SystemExit('Chưa khai tầng nào trong "tang".')
    for i, t in enumerate(D['tang']): kiem_vao(t, i) if isinstance(t, dict) else sys.exit(f'Tầng {i + 1}: khai rỗng hoặc sai dạng.')
    from engine import chon_kho; Q = [nha(t)[0].bounds for t in D['tang']]; kho = chon_kho(max(q[2] - q[0] for q in Q) * 1000, max(q[3] - q[1] for q in Q) * 1000, le=(0, 12))      # cả bộ cùng khổ giấy, cùng tỷ lệ
    for i, t in enumerate(D['tang']):
        s, a, b, k, mot, bit, rn, ch = to(t, D['ten'], i + 1, hc, kho, D.get('khung_ten') or {}); s.khung_ten('PCCC', f"{i + 1}/{len(D['tang'])}", f'1:{s.kho[1]}\nKhổ {s.kho[0]}', 'HOÀN CÔNG' if hc else 'THIẾT KẾ CƠ SỞ', D['ten'], f"SƠ ĐỒ THOÁT NẠN\n{t['ten'].upper()}", **(D.get('khung_ten') or {})); e = s.check(); n += len(e); S.append(s); print(s.code, t['ten'], 'xa nhất', a and round(a[1], 1), 'khi một lối bị chặn', b and round(b[1], 1), 'rộng lối liền', rn, 'cửa hẹp nhất', ch, 'kẹt', k, 'chỉ một lối', mot, 'lối bị bịt', bit, 'xung đột chữ', len(e), e[:3]); so_.append(dict(ten=t['ten'], xa_nhat=a and round(a[1], 1), xa_khi_chan=b and round(b[1], 1), rong_loi=rn, cua_hep=ch or (False if rn else None), ket=k, chi_mot_loi=mot, loi_bi_bit=bit)); (k or mot or bit or not a) and hong.append(t['ten']); len(t['loi_ra']) < 2 and don.append(t['ten'])
    f = ra + ('/hoan-cong-thoat-nan' if hc else '/so-do-thoat-nan'); to_pdf(S, f + '.pdf', 'Sơ đồ thoát nạn - ' + D['ten']); to_dxf(S, f + '.dxf'); json.dump(so_, open(f + '.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('ĐÃ XUẤT SƠ ĐỒ' if not n else f'CÒN {n} CHỖ CHỒNG CHỮ')
    if don: print('TẦNG CHỈ CÓ MỘT LỐI RA:', '; '.join(don) + '. Chỉ được phép khi đủ điều kiện QCVN 06, 3.2.6.2.')
    if hong: print('BỐ TRÍ CHƯA THOÁT ĐƯỢC:', '; '.join(hong))
    if hong or don or n: sys.exit(2)
