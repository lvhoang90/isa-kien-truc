# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Soát công năng nhà phố, nhà ở riêng lẻ: cầu thang có lối ra không, có phải đi xuyên phòng ngủ không, phòng nào không vào được, cửa vướng nhau.
    python soat_nha.py nha.json ra                     phiếu PNG, bảng CSV, kết luận trên màn hình
    python soat_nha.py nha.json ra --loi-di 800        đổi một mức tham khảo; các mức: --loi-di --cao-dau --bac-cao --bac-rong --thang-rong --cua --cua-wc --ngu
    python soat_nha.py --mau ra                        ghi và soát hai căn mẫu: một căn đúng, một căn có lỗi cài sẵn
    python soat_nha.py --thu                           tự thử: cài từng loại lỗi vào căn mẫu đúng, xem máy có bắt được không
Mã thoát: 0 không có LỖI, 1 còn LỖI, 2 số liệu hoặc tham số sai.
Cách khai số liệu: references/nha-pho.md. Đơn vị mm.
Các mức mặc định là mức tham khảo để soát ý tưởng, KHÔNG phải trích quy chuẩn. Máy chỉ xét hình học, không thay kiến trúc sư."""
import csv, json, math, os, sys
import numpy as np
from scipy import ndimage
from shapely import contains_xy
from shapely.geometry import Point, box
from shapely.ops import unary_union
from PIL import Image, ImageDraw, ImageFont
from mo_hinh import Cua
G = os.path.dirname(os.path.abspath(__file__)); B = 50      # bước lưới đi lại, mm
MUC = dict(loi_di=700, cao_dau=2000, bac_cao=190, bac_rong=240, thang_rong=800, cua=750, cua_wc=650, ngu=9.0)
LOAI = dict(di='Lối đi, sảnh', khach='Khách', bep='Bếp, ăn', ngu='Ngủ', wc='Vệ sinh', tho='Thờ', lam_viec='Làm việc', sinh_hoat='Sinh hoạt', kho='Kho', thay_do='Thay đồ', ban_cong='Ban công', san='Sân, sân thượng', gieng='Giếng trời', xe='Để xe')
RIENG = ('ngu', 'wc', 'thay_do')                         # không được dùng làm lối đi chung
PHU = ('wc', 'thay_do', 'ban_cong', 'kho', 'gieng')      # được phép đi vào từ phòng ngủ của nó
NGOAI = ('ban_cong', 'san', 'gieng'); CAN_SANG = ('ngu', 'khach', 'bep', 'lam_viec', 'sinh_hoat')
HUONG = {'+x': (1, 0), '-x': (-1, 0), '+y': (0, 1), '-y': (0, -1)}
NANG = dict(LOI='LỖI', XEM='NÊN XEM')

def kiem(d):
    """Tìm chỗ khai sai trước khi soát. Trả về danh sách câu báo."""
    E = []; so = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
    def hcn(r, noi, nhieu=True):
        for q in ([r] if not isinstance(r, list) or not r or so(r[0]) or not nhieu else r):
            if not isinstance(q, list) or len(q) != 4 or not all(so(x) for x in q): E.append(f'{noi}: hình chữ nhật phải là [x0, y0, x1, y1]')
            elif q[0] >= q[2] or q[1] >= q[3]: E.append(f'{noi}: {q} phải có x0 < x1 và y0 < y1')
    if not isinstance(d, dict): return ['Tệp phải là một bảng khóa, xem references/nha-pho.md']
    for k in ('lo', 'tang'):
        if not d.get(k): E.append(f"Thiếu '{k}'")
    if E: return E
    KH = dict(nha='ten lo giap tang', tang='ten cao day_san san phong cua do thang thong_tang', phong='ten loai r gam loi_rieng', cua='huong c a b loai ban_le mo tuong day dinh chinh', do='ten r gam', thang='r len bac quat')
    def la(q, k, noi):
        for x in q:
            if x not in KH[k].split() and not x.startswith('_'): E.append(f"{noi}: khóa '{x}' không có, dùng {KH[k]}")
    la(d, 'nha', 'Nhà'); [la(t, 'tang', t.get('ten', f'Tầng {i + 1}')) or [la(q, k, f"{t.get('ten', f'Tầng {i + 1}')}, {k} thứ {j + 1}") for k in ('phong', 'cua', 'do', 'thang') for j, q in enumerate(t.get(k) or [])] for i, t in enumerate(d['tang'])]
    if E: return E
    hcn(d['lo'], 'lo', False)
    if not E and max(d['lo'][2] - d['lo'][0], d['lo'][3] - d['lo'][1]) < 1000: return ['Lô đất nhỏ hơn 1 m: có phải đang khai bằng mét? Số liệu phải là mm']
    for g in d.get('giap', []):
        if g not in ('x0', 'x1', 'y0', 'y1'): E.append(f"giap: '{g}' không có, dùng x0 x1 y0 y1")
    for i, t in enumerate(d['tang']):
        T = t.get('ten', f'Tầng {i + 1}')
        if not t.get('san'): E.append(f"{T}: thiếu 'san'")
        else: hcn(t['san'], f'{T}, san')
        if not t.get('phong'): E.append(f"{T}: thiếu 'phong'")
        if t.get('thong_tang'): hcn(t['thong_tang'], f'{T}, thong_tang')
        for j, q in enumerate(t.get('phong') or []):
            n = f"{T}, phòng {q.get('ten', j + 1)}"
            if not q.get('ten'): E.append(f"{n}: thiếu 'ten'")
            if q.get('loai') not in LOAI: E.append(f"{n}: loại '{q.get('loai')}' không có. Dùng: {' '.join(LOAI)}")
            hcn(q.get('r'), n)
        for j, q in enumerate(t.get('do') or []): hcn(q.get('r'), f"{T}, đồ {q.get('ten', j + 1)}")
        for j, q in enumerate(t.get('cua') or []):
            n = f'{T}, cửa thứ {j + 1}'
            for k, v in (('huong', ('h', 'v')), ('loai', ('D1', 'D2', 'T', 'S')), ('ban_le', ('a', 'b')), ('mo', (-1, 1))):
                if (k == 'huong' or k in q) and q.get(k) not in v: E.append(f"{n}: {k} = {q.get(k)} không đúng, dùng {' '.join(map(str, v))}")
            if not all(so(q.get(k)) for k in 'cab'): E.append(f'{n}: thiếu c, a hoặc b')
            elif q['a'] >= q['b']: E.append(f'{n}: a phải nhỏ hơn b')
        L = t.get('thang') or []
        if L and not so(t.get('cao')): E.append(f"{T}: có thang thì phải có 'cao', chiều cao tới sàn trên")
        if L and not any('bac' in q for q in L): E.append(f"{T}: thang chưa có vế nào khai 'bac', số bậc")
        for j, q in enumerate(L):
            if 'len' in q and 'bac' not in q and 0 < j < len(L) - 1: E.append(f"{T}, thang phần {j + 1}: có 'len' mà thiếu 'bac'")
            n = f'{T}, thang phần {j + 1}'; hcn(q.get('r'), n, False)
            if 'bac' in q and (not isinstance(q['bac'], int) or q['bac'] < 1): E.append(f'{n}: bac phải là số nguyên từ 1')
            if 'quat' in q and (not isinstance(q['quat'], int) or q['quat'] < 1): E.append(f'{n}: quat phải là số nguyên từ 1')
            if ('bac' in q or j in (0, len(L) - 1)) and q.get('len') not in HUONG: E.append(f"{n}: cần 'len' là +x, -x, +y hoặc -y" + ('' if 'bac' in q else ' (góc ở đầu hoặc cuối thang phải nói hướng bước vào hoặc bước ra)'))
    return E
class Tang:
    def __init__(s, d, i):
        s.i, s.ten, s.cao = i, d.get('ten', f'Tầng {i + 1}'), d.get('cao'); s.san = unary_union([box(*r) for r in _ds(d['san'])]); s.phong = []
        for p in d['phong']:
            s.phong.append(dict(p, h=unary_union([box(*r) for r in _ds(p['r'])])))
        s.cua = []
        for c in d.get('cua', []):
            q = Cua(c['huong'], c['c'], c['a'], c['b'], c.get('day', 0), c.get('dinh', 2200), c.get('loai', 'D1'), c.get('ban_le', 'a'), c.get('mo', -1)); t = c.get('tuong', 220) / 2 + 30; m = (q.a + q.b) / 2; q.hai, q.diem, mep = [], [], []
            for k in (-1, 1):      # dò từ tim cửa ra hai phía tới khi gặp phòng hoặc ra ngoài
                for e in range(0, 140, 20):
                    w = (m, q.c + k * (t + 40 + e)) if q.huong == 'h' else (q.c + k * (t + 40 + e), m); x = s.o_dau(*w)
                    if x is not None: break
                q.hai.append(x); q.diem.append(Point(w)); mep.append(q.c + k * (t + (e + 40 if e else 0)))
            q.o = box(q.a, mep[0], q.b, mep[1]) if q.huong == 'h' else box(mep[0], q.a, mep[1], q.b); q.chinh = c.get('chinh', False); s.cua.append(q)
        s.do = [(x.get('ten', 'Đồ'), unary_union([box(*r) for r in _ds(x['r'])]), x.get('gam', False)) for x in d.get('do', [])]; s.thang = d.get('thang'); s.thong = unary_union([box(*r) for r in _ds(d.get('thong_tang', []))]); s.ho = s.thong; s.ho_r = _ds(d.get('thong_tang', [])); s.gam = unary_union([p['h'] for p in s.phong if p.get('gam')] + [o for _, o, g in s.do if g]); s.gam2 = s.gam.buffer(260, join_style=2) if s.gam.area else s.gam      # gồm cả vách quanh phòng dưới gầm
    def o_dau(s, x, y):      # phòng chứa điểm; 'NGOAI' khi ra ngoài sàn; None khi là tường
        q = Point(x, y); k = next((p for p in s.phong if p['h'].covers(q)), None); return k if k else None if s.san.covers(q) else 'NGOAI'
def _ds(r): return [] if not r else [r] if isinstance(r[0], (int, float)) else r
def ten_cua(q):
    a, b = [x if isinstance(x, str) else x['ten'] if x else 'tường' for x in sorted(q.hai, key=lambda x: not isinstance(x, dict))]; loai = {'S': 'Cửa sổ', 'T': 'Ô trống'}.get(q.loai, 'Cửa'); return f"{loai} {a} - {b}".replace('NGOAI', 'bên ngoài')
def ve(t):      # các vế và chiếu nghỉ của thang đi lên từ tầng này: [(hình, cao đầu, cao cuối, hướng, số bậc)]
    dau, cuoi = 'bac' not in t.thang[0], 'bac' not in t.thang[-1]      # góc ở đầu hoặc cuối thang: thêm một lần bước lên góc, một lần bước lên sàn
    R, n = [], int(dau); N = sum(v['bac'] if 'bac' in v else v.get('quat', 1) - 1 for v in t.thang) + dau + cuoi; h = t.cao / N
    for v in t.thang:
        k = v.get('bac', v.get('quat', 1) - 1); R.append((v['r'], n * h, (n + k) * h, v.get('len'), v.get('bac', 0))); n += k
    return R, h, N
def vung_cho(r, d, sau, cuoi):      # khoảng đứng trước bậc đầu (cuoi=False) hoặc sau bậc cuối (cuoi=True)
    x0, y0, x1, y1 = r; dx, dy = HUONG[d]; k = 1 if cuoi else -1; dx, dy = dx * k, dy * k
    return box(x1, y0, x1 + sau, y1) if dx > 0 else box(x0 - sau, y0, x0, y1) if dx < 0 else box(x0, y1, x1, y1 + sau) if dy > 0 else box(x0, y0 - sau, x1, y0)

def soat(d, M=MUC):
    """Trả về (danh sách tầng, danh sách chỗ cần xem). Mỗi chỗ: nặng, mã, tầng, x, y, lời."""
    if (E := kiem(d)): raise ValueError('\n'.join(E))
    T = [Tang(t, i) for i, t in enumerate(d['tang'])]; F = []; giap = set(d.get('giap', []))
    def bao(nang, ma, t, p, loi): F.append(dict(nang=nang, ma=ma, tang=t.i, x=float(p[0]), y=float(p[1]), loi=loi))
    tam = lambda g: (g.representative_point().x, g.representative_point().y)
    for t in T:      # khoảng hở trên thang mặc định bằng chính hình thang của tầng dưới
        if t.i and T[t.i - 1].thang and t.thong.is_empty: t.ho_r = [v['r'] for v in T[t.i - 1].thang]; t.ho = unary_union([box(*r) for r in t.ho_r])
    for t in T:
        # ---- hình học cơ bản
        P = t.phong
        for i, p in enumerate(P):
            if (k := p['h'].difference(t.san.buffer(1))).area > 1e4: bao('LOI', 'ngoai_san', t, tam(k), f"{p['ten']} vượt ra ngoài sàn {k.area / 1e6:.1f} m²")
            for q in P[i + 1:]:
                if (k := p['h'].intersection(q['h'])).area > 1e4: bao('LOI', 'chong', t, tam(k), f"{p['ten']} và {q['ten']} chồng lên nhau {k.area / 1e6:.1f} m²")
            if p['loai'] == 'ngu' and p['h'].area / 1e6 < M['ngu'] - .005: bao('XEM', 'nho', t, tam(p['h']), f"{p['ten']} rộng {p['h'].area / 1e6:.1f} m², dưới mức tham khảo {M['ngu']:g} m²")
        # ---- cửa
        san_ve = unary_union([box(*v['r']) for v in t.thang]).difference(t.gam2) if t.thang else box(0, 0, 0, 0)
        for i, q in enumerate(t.cua):
            m = ((q.a + q.b) / 2, q.c) if q.huong == 'h' else (q.c, (q.a + q.b) / 2); N = ten_cua(q)
            if None in q.hai: bao('LOI', 'cua_lech', t, m, f'{N}: một phía cửa là tường, kiểm lại vị trí'); continue
            if q.loai == 'S':
                canh = {'h': ('y0', 'y1'), 'v': ('x0', 'x1')}[q.huong]; b = d['lo']; g = [c for c, v in zip(canh, (b[1], b[3]) if q.huong == 'h' else (b[0], b[2])) if abs(v - q.c) < 400]
                if g and g[0] in giap and 'NGOAI' in q.hai: bao('LOI', 'cua_so_giap', t, m, f'{N} mở sang đất nhà bên')
                continue
            if 'NGOAI' in q.hai:
                b = d['lo']; g = [c for c, v in zip(('y0', 'y1') if q.huong == 'h' else ('x0', 'x1'), (b[1], b[3]) if q.huong == 'h' else (b[0], b[2])) if abs(v - q.c) < 400]
                if g and g[0] in giap: bao('LOI', 'cua_giap', t, m, f'{N} mở sang đất nhà bên')
                elif t.i: bao('LOI', 'cua_ra_khong', t, m, f'{N} mở ra khoảng không, không có sàn để bước ra')
            elif t.i and any(t.ho.covers(k) for k in q.diem): bao('XEM' if q.loai == 'T' else 'LOI', 'cua_ra_khong', t, m, f'{N} mở ra ô thông tầng, không có sàn để bước ra')
            if q.hai[0] is q.hai[1]: bao('XEM', 'cua_lech', t, m, f'{N}: hai phía là cùng một phòng')
            wc = any(isinstance(x, dict) and x['loai'] in ('wc', 'kho', 'gieng') for x in q.hai); c = M['cua_wc' if wc else 'cua']
            if q.w < c: bao('XEM', 'cua_hep', t, m, f'{N} rộng {q.w:g} mm, dưới mức tham khảo {c:g}')
            if (v := q.quet()) is None: continue
            for n, o, gam in t.do:
                if (k := v.intersection(o)).area > 4e3: bao('LOI', 'cua_do', t, tam(k), f'{N}: cánh quét trúng {n.lower()}')
            if (k := v.intersection(san_ve)).area > 4e3: bao('LOI', 'cua_thang', t, tam(k), f'{N}: cánh quét lên bậc thang')
            if t.i and (k := v.intersection(t.ho)).area > 4e3: bao('LOI', 'cua_thang', t, tam(k), f'{N}: cánh quét lên ô thang hoặc ô thông tầng')
            for w in t.cua[i + 1:]:
                if w.loai in ('D1', 'D2') and (k := v.intersection(w.quet())).area > 4e3: bao('LOI', 'cua_cua', t, tam(k), f'{N} và {ten_cua(w).lower()} đập cánh vào nhau')
            tg = t.san.difference(unary_union([p['h'] for p in P] + [x.o for x in t.cua]))
            if (k := v.intersection(tg)).area > .12 * v.area: bao('LOI', 'cua_tuong', t, tam(k), f'{N}: cánh vướng tường, không mở hết')
        for n, o, gam in t.do:
            if not any(p['h'].buffer(20).covers(o) for p in P): bao('LOI', 'do_tuong', t, tam(o), f'{n} lấn vào tường hoặc nằm ngoài phòng')
            if (k := o.intersection(t.ho if gam else san_ve.union(t.ho))).area > 1e4: bao('LOI', 'do_thang', t, tam(k), f'{n} đè lên thang hoặc ô thông tầng')
        # ---- quên tường quanh phòng riêng
        for i, p in enumerate(P):
            for q in P[i + 1:]:
                L = {p['loai'], q['loai']}
                if L & {'ngu', 'wc'} and L - {'ngu', 'thay_do'} and p['h'].buffer(5).intersection(q['h']).area > 5 * 600: bao('XEM', 'quen_tuong', t, tam(p['h'].buffer(5).intersection(q['h'])), f"{p['ten']} và {q['ten']} thông nhau, không có tường ngăn: cố ý hay khai thiếu tường?")
        # ---- lấy sáng
        for p in P:
            if p['loai'] in CAN_SANG:
                ra = lambda q: any(x is p for x in q.hai) and any(x == 'NGOAI' or isinstance(x, dict) and x['loai'] in NGOAI for x in q.hai); ho = any(q['loai'] in NGOAI and q is not p and p['h'].buffer(5).intersection(q['h']).area > 5 * 600 for q in P)
                thoang = any(q is not p and q['loai'] not in RIENG + NGOAI and p['h'].buffer(5).intersection(q['h']).area > 5 * 900 and any(ra2(q, c) for c in t.cua) for q in P)
                if not any(ra(q) for q in t.cua) and not ho and not thoang: bao('XEM', 'toi', t, tam(p['h']), f"{p['ten']} không có cửa sổ hay cửa ra ngoài trời, giếng trời")
    # ---- cửa sổ mở ra khoảng bị tầng trên che kín
    for t, tr in zip(T, T[1:]):
        nap = tr.san.difference(unary_union([p['h'] for p in tr.phong if p['loai'] in ('gieng', 'ban_cong')] + [tr.thong])); L0 = d['lo']
        la_ngoai = lambda x: x == 'NGOAI' or isinstance(x, dict) and x['loai'] in NGOAI
        ke = lambda p, q, w: q is not p and p['h'].buffer(5).intersection(q['h']).area > 5 * w
        def thay_troi(x0, y0, dx, dy):      # đi thẳng ra ngoài: True gặp chỗ hở trời, False bị sàn trên che, None chỉ gặp nhà bên
            n = 0; che = False
            for e in range(0, 2501, 50):
                x, y = x0 + e * dx, y0 + e * dy; o = t.o_dau(x, y)
                if isinstance(o, dict) and not la_ngoai(o) or any((c in giap or c == 'y1' and y0 <= L0[3]) and v for c, v in zip(('x0', 'y0', 'x1', 'y1'), (x < L0[0], y < L0[1], x > L0[2], y > L0[3]))): break      # gặp phòng khác hoặc nhà bên; sân sau bị che hết tới ranh cũng vậy
                if nap.covers(Point(x, y)): che = True
                else: n += 1
                if n * 50 >= 400: return True      # khe hở hẹp hơn 400 mm không tính là thấy trời
            return False if che else None
        def sang(p):      # None: không xét; True: có chỗ thấy trời; False: có cửa nhưng đều bị che
            A = []
            for q in t.cua:
                for k, x in enumerate(q.hai):
                    if any(y is p for y in q.hai) and x is not p and la_ngoai(x):
                        for f in (.25, .5, .75): m = q.a + f * (q.b - q.a); A.append(thay_troi(*((m, q.diem[k].y, 0, 2 * k - 1) if q.huong == 'h' else (q.diem[k].x, m, 2 * k - 1, 0))))
            for q in t.phong:      # mở thẳng ra sân, ban công, không có tường
                if q['loai'] in NGOAI and ke(p, q, 600):
                    A.append(p['h'].buffer(2500).intersection(q['h']).difference(nap).area > 5e5); g = p['h'].buffer(5, join_style=2).intersection(q['h'])
                    for w in getattr(g, 'geoms', [g]):
                        a, b, c, e = w.bounds; ngang = c - a > e - b
                        for f in (.25, .5, .75):
                            x, y = (a + f * (c - a), (b + e) / 2) if ngang else ((a + c) / 2, b + f * (e - b))
                            for h in (-1, 1):
                                if t.o_dau(x + (0 if ngang else 50 * h), y + (50 * h if ngang else 0)) is q: A.append(thay_troi(x + (0 if ngang else 50 * h), y + (50 * h if ngang else 0), 0 if ngang else h, h if ngang else 0))
            return True if True in A else False if False in A else None
        for p in t.phong:
            if p['loai'] in CAN_SANG and sang(p) is False and not any(sang(q) for q in t.phong if q['loai'] not in RIENG + NGOAI and ke(p, q, 2000)): bao('XEM', 'bi_che', t, tam(p['h']), f"Mọi cửa lấy sáng của {p['ten']} đều nằm dưới sàn {tr.ten}: sáng và gió sẽ yếu")
    # ---- thang
    for t in T:
        if t.i < len(T) - 1 and not t.thang: bao('LOI', 'thieu_thang', t, tam(t.san), f'Không có thang lên {T[t.i + 1].ten}'); continue
        if not t.thang: continue
        if t.i == len(T) - 1: bao('XEM', 'thang_du', t, tam(box(*t.thang[0]['r'])), 'Thang đi lên nhưng không có tầng trên trong số liệu'); continue
        V, h, N = ve(t); tren = T[t.i + 1]; dau = V[0]; cuoi = V[-1]; rong = min(abs((r[3] - r[1]) if g[1] == 'x' else (r[2] - r[0])) for r, _, _, g, n in V if n) if any(v[4] for v in V) else min(min(r[2] - r[0], r[3] - r[1]) for r, *_ in V); p0 = tam(box(*dau[0]))
        phg = unary_union([p['h'] for p in t.phong]); rieng = [p for p in t.phong if p['loai'] in RIENG and not p.get('gam')]; rtr = [p for p in tren.phong if p['loai'] in RIENG]
        for r, _, _, g, n in V:
            o = box(*r); ng = 'Vế thang' if n else 'Chiếu nghỉ hoặc góc thang'
            if (k := o.difference(box(*d['lo']).buffer(1))).area > 1e4: bao('LOI', 'thang_ra_ngoai', t, tam(k), f'{ng} lấn ra ngoài ranh đất {k.area / 1e6:.1f} m²')
            elif (k := o.difference(t.san.buffer(1))).area > 1e4: bao('LOI', 'thang_ra_ngoai', t, tam(k), f'{ng} nằm ngoài sàn {k.area / 1e6:.1f} m²')
            elif (k := o.difference(unary_union([phg, t.gam2]).buffer(15, join_style=2))).area > 2e4: bao('LOI', 'thang_tuong', t, tam(k), f'{ng} đâm qua tường')
            for p in rieng:
                if (k := o.intersection(p['h'])).area > 2e4: bao('LOI', 'thang_ngu', t, tam(k), f"{ng} nằm trong {p['ten']}" + (". Nếu phòng ở dưới gầm thang thì khai thêm gam: true" if p['loai'] == 'wc' else ''))
            if not n and min(r[2] - r[0], r[3] - r[1]) < M['thang_rong'] - .5: bao('LOI', 'nghi_hep', t, tam(o), f"{ng} có cạnh {min(r[2] - r[0], r[3] - r[1]):g} mm, dưới mức tham khảo {M['thang_rong']:g}")
        for p in rtr:
            if (k := p['h'].intersection(tren.ho)).area > 2e4: bao('LOI', 'o_thang_ngu', tren, tam(k), f"Ô thang hoặc ô thông tầng khoét vào {p['ten']}")
        if t.gam.area and unary_union([box(*v[0]) for v in V]).intersection(t.gam).area > 1e4: bao('XEM', 'gam', t, tam(t.gam), 'Có phòng hoặc đồ dưới gầm thang: máy không đo chiều cao ở đó, phải tự kiểm')
        if h < 140: bao('XEM', 'bac_thap', t, p0, f'Bậc thang chỉ cao {h:.0f} mm ({N} bậc cho {t.cao:g} mm), kiểm lại số bậc')
        if h > M['bac_cao'] + .5: bao('LOI', 'bac_cao', t, p0, f"Bậc thang cao {h:.0f} mm ({N} bậc cho {t.cao:g} mm), quá mức tham khảo {M['bac_cao']:g}")
        for r, _, _, g, n in V:
            if n > 1:
                b = ((r[2] - r[0]) if g[1] == 'x' else (r[3] - r[1])) / (n - 1)      # n bậc cao thì có n - 1 mặt bậc, bậc cuối là sàn hoặc chiếu nghỉ
                if b < M['bac_rong'] - .5: bao('LOI', 'bac_rong', t, tam(box(*r)), f"Mặt bậc rộng {b:.0f} mm, dưới mức tham khảo {M['bac_rong']:g}")
        if rong < M['thang_rong']: bao('LOI', 'thang_hep', t, p0, f"Vế thang rộng {rong:g} mm, dưới mức tham khảo {M['thang_rong']:g}")
        for (r, _, z1, g, n), (r2, z2, _, g2, n2) in zip(V, V[1:]):
            if box(*r).distance(box(*r2)) > 30: bao('LOI', 'thang_dut', t, tam(box(*r2)), 'Hai phần của thang không nối liền nhau')
        for v in t.thang:
            if v.get('quat', 1) > 1: bao('XEM', 'quat', t, tam(box(*v['r'])), f"Góc thang có {v['quat']} bậc rẽ quạt: máy không đo mặt bậc ở đây, phải tự kiểm")
        # chiều cao đi lại dưới mép sàn tầng trên
        day = d['tang'][tren.i].get('day_san', 150); thap = []
        for r, z0, z1, g, n in V:
            o = box(*r)
            if not n: thap += [o.difference(tren.ho)] if t.cao - day - z1 < M['cao_dau'] else []; continue
            k = max(n - 1, 1); dx, dy = HUONG[g]; L = (r[2] - r[0]) if dx else (r[3] - r[1]); bb = L / k
            for j in range(k):
                z = z0 + (j + 1) * h; a, c = j * bb, (j + 1) * bb; x0, y0, x1, y1 = r
                m = box(x0 + a, y0, x0 + c, y1) if dx > 0 else box(x1 - c, y0, x1 - a, y1) if dx < 0 else box(x0, y0 + a, x1, y0 + c) if dy > 0 else box(x0, y1 - c, x1, y1 - a)
                if t.cao - day - z < M['cao_dau']: thap.append(m.difference(tren.ho))
        thap = unary_union(thap)
        if thap.area > 2e4: bao('LOI', 'dung_dau', t, tam(thap), f"Đi trên thang bị đụng sàn {tren.ten}: chỗ này chưa được {M['cao_dau']:g} mm. Khoét ô thông tầng rộng thêm")
        # chỗ đứng ở chân và đầu thang
        sau = max(M['loi_di'], min(rong, 900))
        for q, g, cu, ten in ((t, dau, False, 'Chân thang'), (tren, cuoi, True, 'Đầu thang')):
            v = vung_cho(g[0], g[3], sau, cu); trong = unary_union([p['h'] for p in q.phong] + [c.o for c in q.cua if c.loai != 'S']); can = v.difference(trong); ho = q.ho.intersection(v) if q is not t or q.i else box(0, 0, 0, 0); vat = unary_union([o for _, o, _ in q.do] + [ho]).intersection(v); mep = vung_cho(g[0], g[3], 60, cu); lien = unary_union([k for k in _ro(v.intersection(trong).difference(vat)) if k.intersects(mep)]); hong = v.difference(lien); q_r = [p['ten'] for p in q.phong if p['loai'] in RIENG and p['h'].intersection(v).area > .3 * v.area]
            if hong.area > .12 * v.area: q.cut = cu; bao('LOI', 'thang_cut', q, tam(v), f"{ten} {'đi vào' if can.area >= vat.area else 'bị chặn bởi'} {'vách cụt' if can.area >= vat.area else 'đồ đạc hoặc ô thông tầng'}: cần khoảng trống sâu {sau:g} mm" + (f' ở {q.ten}' if cu else ''))
            elif q_r: bao('LOI', 'thang_ngu', q, tam(v), f'{ten} nằm trong {q_r[0]}')
            for c in q.cua:
                if c.loai in ('D1', 'D2') and c.quet().intersection(v).area > .08 * v.area: bao('XEM', 'cua_dau_thang', q, tam(v), f'{ten_cua(c)} quét vào khoảng đứng ở {ten.lower()}')
    # ---- đường đi tới từng phòng
    for t in T:
        vao = [q for q in t.cua if q.loai in ('D1', 'D2', 'T') and 'NGOAI' in q.hai] if t.i == 0 else []
        if t.i == 0 and not vao: bao('LOI', 'khong_cua_vao', t, tam(t.san), 'Không có cửa từ ngoài vào nhà'); continue
        if t.i and not T[t.i - 1].thang: continue
        if t.i and getattr(t, 'cut', None) is True: bao('XEM', 'chua_soat', t, tam(t.san), f'Chưa soát đường vào các phòng {t.ten}, sửa đầu thang trước'); continue
        hien = [q.o.buffer(900, join_style=2).intersection(box(q.a, -1e7, q.b, 1e7) if q.huong == 'h' else box(-1e7, q.a, 1e7, q.b)).difference(t.san) for q in vao]; _p = lambda q: next((x for x in q.hai if isinstance(x, dict)), {}).get('loai'); chinh = min(range(len(vao)), key=lambda k: (not getattr(vao[k], 'chinh', False), _p(vao[k]) not in ('san', 'khach', 'di'), vao[k].diem[0].y, -vao[k].w)) if vao else 0; sinh = [hien[chinh]] if t.i == 0 else [vung_cho(T[t.i - 1].thang[-1]['r'], T[t.i - 1].thang[-1]['len'], 500, True)]
        x0, y0, x1, y1 = t.san.buffer(1100).bounds; X, Y = np.meshgrid(np.arange(x0, x1, B), np.arange(y0, y1, B)); ngoai = [q.o for q in t.cua if q.loai != 'S']
        di = unary_union([p['h'] for p in t.phong] + ngoai + hien); can = unary_union([o for _, o, _ in t.do] + ([unary_union([box(*v['r']) for v in t.thang]).difference(t.gam2)] if t.thang else []) + ([t.ho] if t.i else [])); di = di.difference(can); r = M['loi_di'] / 2 - 30      # trừ nửa bước lưới để khe vừa đúng mức không bị loại
        def toi(chan, r=r, sinh=sinh):
            o = di.difference(unary_union([p['h'] for p in chan])) if chan else di; L, _ = ndimage.label(contains_xy(o.buffer(-r), X, Y)); k = {v for s in sinh for v in np.unique(L[contains_xy(s.buffer(60), X, Y)]) if v}; return np.isin(L, list(k)) if k else np.zeros(L.shape, bool)
        cham = lambda A, g: int((A & contains_xy(g, X, Y)).sum()) >= 2; tat = toi([]); rong = toi([], 5); RI = [p for p in t.phong if p['loai'] in RIENG]; chung = toi(RI)
        for p in t.phong:
            c = tam(p['h'])
            if p['loai'] == 'gieng' and t.i and p['h'].difference(t.ho).area < .2 * p['h'].area: continue
            if t.i == 0 and len(vao) > 1 and not cham(rong, p['h']) and cham(toi([], 5, hien), p['h']):
                bao('XEM' if p.get('loi_rieng') or p['loai'] in ('san', 'xe', 'kho', 'gieng') else 'LOI', 'tach_doi', t, c, f"{p['ten']} không thông với cửa chính, chỉ vào được từ cửa khác ngoài nhà"); continue
            if not cham(rong, p['h']):
                bao('XEM' if p['loai'] in ('gieng', 'san') else 'LOI', 'khong_vao', t, c, f"Không có đường vào {p['ten']}")
                continue
            k = r if cham(tat, p['h']) else 5      # chỗ hẹp vẫn phải xét tiếp có đi xuyên phòng hay không
            if k == 5: bao('LOI', 'loi_hep', t, c, f"Đường vào {p['ten']} có chỗ hẹp dưới {M['loi_di']:g} mm")
            if not (k == r and cham(chung, p['h'])) and not cham(toi([q for q in RI if q is not p], k), p['h']):
                if p['loai'] in PHU and any(cham(toi([q for q in RI if q is not p and q is not n and not (q['loai'] == 'thay_do' and n['loai'] == 'ngu')], k), p['h']) for n in RI if n['loai'] in ('ngu', 'thay_do')): continue      # phòng phụ của một phòng ngủ
                qua = [q['ten'] for q in RI if q is not p and not cham(toi([q], k), p['h'])]
                bao('LOI', 'xuyen_phong', t, c, f"Muốn vào {p['ten']} phải đi xuyên {' và '.join(qua) or 'phòng riêng'}")
        # ---- trong một phòng, từ cửa này sang cửa kia có chỗ nào thắt dưới mức lối đi không
        for p in t.phong:
            if p['loai'] not in ('ngu', 'khach', 'bep', 'sinh_hoat', 'lam_viec', 'tho'): continue
            C = [q for q in t.cua if q.loai != 'S' and any(x is p for x in q.hai)]
            if len(C) < 2: continue
            nen = unary_union([p['h']] + [q['h'] for q in t.phong if q is not p and (q['loai'] not in RIENG or p['loai'] == 'ngu' and q['loai'] == 'thay_do') and p['h'].buffer(5).intersection(q['h']).area > 5 * 600] + [q.o for q in C])
            tuong = nen.difference(unary_union(([unary_union([box(*v['r']) for v in t.thang]).difference(t.gam2)] if t.thang else []) + ([t.ho] if t.i else [])))
            def khe(v, a, b):      # bề rộng lớn nhất còn đi được từ cửa a sang cửa b, chia đôi dần tới 5 mm
                def qua(w): g = v.buffer(-w / 2 + 1); return any(all(k.buffer(w / 2).distance(q.o) < 45 for q in (a, b)) for k in getattr(g, 'geoms', [g]) if not k.is_empty)      # người rộng w phải chạm được vào ô cửa
                if qua(M['loi_di']): return M['loi_di']
                lo, hi = 0, M['loi_di']
                while hi - lo > 5: m = (lo + hi) / 2; lo, hi = (m, hi) if qua(m) else (lo, m)
                return lo
            ten = lambda q: ten_cua(q).lower() + (f' (x {(q.a + q.b) / 2 if q.huong == "h" else q.c:.0f}, y {q.c if q.huong == "h" else (q.a + q.b) / 2:.0f})' if sum(ten_cua(x) == ten_cua(q) for x in C) > 1 else '')
            for q in C[1:]:
                w = khe(tuong.difference(unary_union([o for _, o, _ in t.do])), C[0], q)
                if w < M['loi_di']:
                    do = khe(tuong, C[0], q) >= w + 20; bao('LOI' if w < 500 else 'XEM', 'phong_cat', t, tam(q.o), f"{p['ten']}: từ {ten(C[0])} sang {ten(q)} " + ('bị đồ đạc chặn' if do else 'bị tường hoặc thang thắt lại') + (f', khe chỉ còn khoảng {min(round(w / 10) * 10, 490 if w < 500 else 9999):g} mm' if w > 50 else ', không còn lối đi'))
        if t.thang and getattr(t, 'cut', None) is not False:
            v = vung_cho(t.thang[0]['r'], t.thang[0]['len'], 500, False)
            if not cham(tat, v): bao('LOI', 'thang_khong_toi', t, tam(v), 'Không đi tới được chân thang')
            elif not cham(chung, v) and not any(f['ma'] == 'thang_ngu' and f['tang'] == t.i for f in F): bao('LOI', 'thang_xuyen', t, tam(v), 'Muốn lên thang phải đi xuyên phòng ngủ hoặc vệ sinh')
        wc = [p for p in t.phong if p['loai'] == 'wc']
        if wc and any(p['loai'] in ('khach', 'bep', 'sinh_hoat') for p in t.phong) and any(cham(rong, p['h']) for p in wc) and not any(cham(toi([q for q in RI if q is not p], 5), p['h']) for p in wc): bao('XEM', 'wc_chung', t, tam(wc[0]['h']), 'Khách muốn dùng vệ sinh phải đi qua phòng ngủ')
    # ---- tầng trên đè tầng dưới
    for a, b in zip(T, T[1:]):
        for p in b.phong:
            if p['loai'] == 'wc':
                for q in a.phong:
                    if q['loai'] in ('bep', 'tho', 'ngu') and (k := p['h'].intersection(q['h'])).area > .25 * p['h'].area: bao('XEM', 'wc_tren', b, tam(k), f"{p['ten']} nằm trên {q['ten']} {a.ten.lower()}: ống thoát đi qua trần phòng này")
        for n, r in enumerate([b.san.difference(a.san)]):
            if r.area > 1e4 and (v := max(_ro(r), key=lambda g: min(g.bounds[2] - g.bounds[0], g.bounds[3] - g.bounds[1]))): 
                w = min(v.bounds[2] - v.bounds[0], v.bounds[3] - v.bounds[1]); w > 1500 and bao('XEM', 'vuon', b, tam(v), f'Sàn vươn ra {w:g} mm so với {a.ten.lower()}: cần kỹ sư kết cấu tính')
    if not any(p['loai'] == 'wc' for t in T for p in t.phong): bao('XEM', 'khong_wc', T[0], tam(T[0].san), 'Cả nhà chưa có phòng vệ sinh')
    lo = box(*d['lo'])
    for t in T:
        if (k := t.san.difference(lo.buffer(1))).area > 1e4: bao('LOI', 'qua_ranh', t, tam(k), f'Sàn {t.ten.lower()} vượt ranh đất {k.area / 1e6:.1f} m²')
    F.sort(key=lambda f: (f['nang'] != 'LOI', f['tang'])); return T, F
def _ro(g): return list(g.geoms) if hasattr(g, 'geoms') else [g]
def ra2(p, c): return any(x is p for x in c.hai) and any(x == 'NGOAI' or isinstance(x, dict) and x['loai'] in NGOAI for x in c.hai)

# ---------------------------------------------------------------- phiếu
MAU = dict(di='#f1ece2', khach='#f3dcc0', bep='#f6e3a6', ngu='#cfdcec', wc='#bfe0df', tho='#edc9b8', lam_viec='#d9d3ea', sinh_hoat='#f3dcc0', kho='#dcd8d0', thay_do='#dcd8ea', ban_cong='#dbe8cf', san='#dbe8cf', gieng='#e6f1f7', xe='#e2dfd8')
def phieu(tep, d, T, F):
    f = lambda n, k='Medium': ImageFont.truetype(os.path.join(G, '..', 'assets', f'BeVietnamPro-{k}.ttf'), n); x0, y0, x1, y1 = unary_union([t.san for t in T] + [box(*d['lo'])]).bounds; ty = min(1500 / (y1 - y0), 1500 / len(T) / (x1 - x0)); ty = max(ty, .06); CW = max((x1 - x0) * ty, 300) + 90; LE = 70
    W = int(max(LE * 2 + CW * len(T) - 90, 1700)); cao = int((y1 - y0) * ty); dong = []; fn = f(25); ve0 = ImageDraw.Draw(Image.new('RGB', (9, 9)))
    def ngat(s, w):
        R, c = [], ''
        for k in s.split():
            if ve0.textlength((c + ' ' + k).strip(), font=fn) > w: R.append(c); c = k
            else: c = (c + ' ' + k).strip()
        return R + [c]
    for i, q in enumerate(F): dong.append((i + 1, q, ngat(f"{T[q['tang']].ten}: {q['loi']}", W - 2 * LE - 220)))
    H = 210 + cao + 110 + (sum(len(x[2]) * 36 + 12 for x in dong) if dong else 50) + 130; im = Image.new('RGB', (W, H), '#fbf8f2'); v = ImageDraw.Draw(im); DEN, DO, CAM = '#16324a', '#c0311f', '#b8741a'
    nl = sum(q['nang'] == 'LOI' for q in F); co = lambda s, n, w: next((k for k in range(n, 14, -2) if v.textlength(s, font=f(k, 'ExtraBold')) <= w), 14); td = d.get('ten', 'Nhà phố'); v.text((LE, 40), td, font=f(co(td, 46, W - 2 * LE), 'ExtraBold'), fill=DEN); v.text((LE, 102), f"Soát công năng: {nl} lỗi, {len(F) - nl} chỗ nên xem", font=f(28, 'SemiBold'), fill=DO if nl else '#2c6e49')
    for t in T:
        ox = LE + t.i * CW; X = lambda x: ox + (x - x0) * ty; Y = lambda y: 210 + (y1 - y) * ty; hop = lambda g: [X(g.bounds[0]), Y(g.bounds[3]), X(g.bounds[2]), Y(g.bounds[1])]; v.text((ox, 160), t.ten, font=f(co(t.ten, 28, CW - 20), 'ExtraBold'), fill=DEN); v.rectangle(hop(box(*d['lo'])), outline='#b9b2a4', width=2)
        for g in _ro(t.san):
            v.polygon([(X(a), Y(b)) for a, b in g.exterior.coords], fill='#4b5661')
            for k in g.interiors: v.polygon([(X(a), Y(b)) for a, b in k.coords], fill='#fbf8f2')
        for p in t.phong:
            for r in _ds(p['r']): v.rectangle(hop(box(*r)), fill=MAU[p['loai']])
        for c in t.cua: v.rectangle(hop(c.o.intersection(t.san.buffer(60))), fill='#9fd0e6' if c.loai == 'S' else '#fbf8f2')
        if t.i:
            for r in t.ho_r: v.rectangle(hop(box(*r)), fill='#ffffff')
            for g in _ro(t.ho): v.line([(X(a), Y(b)) for a, b in g.exterior.coords], fill='#9aa4ad', width=2)
        for n, o, gam in t.do: [v.polygon([(X(a), Y(b)) for a, b in g.exterior.coords], fill='#fffdf8', outline='#a59b88', width=2) for g in _ro(o)]
        for c in t.cua:
            for g in _ro(c.quet()) if c.quet() is not None else []:
                v.line([(X(a), Y(b)) for a, b in g.exterior.coords], fill='#7f8b95', width=2)
        for k in (t.thang or []):
            r = k['r']; v.rectangle(hop(box(*r)), fill='#ffffff', outline=DEN, width=2)
            if 'bac' in k:
                dx, dy = HUONG[k['len']]; n = k['bac'] - 1
                for j in range(1, n): v.line([(X(r[0] + (r[2] - r[0]) * j / n), Y(r[1])), (X(r[0] + (r[2] - r[0]) * j / n), Y(r[3]))] if dx else [(X(r[0]), Y(r[1] + (r[3] - r[1]) * j / n)), (X(r[2]), Y(r[1] + (r[3] - r[1]) * j / n))], fill='#8a949c', width=1)
                cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2; L = ((r[2] - r[0]) if dx else (r[3] - r[1])) * .38; a, b = (X(cx - dx * L), Y(cy - dy * L)), (X(cx + dx * L), Y(cy + dy * L)); v.line([a, b], fill=DEN, width=3); v.polygon([b, (b[0] - dx * 15 - dy * 8, b[1] + dy * 15 - dx * 8), (b[0] - dx * 15 + dy * 8, b[1] + dy * 15 + dx * 8)], fill=DEN)
        vat = unary_union([o for _, o, _ in t.do] + ([box(*k['r']) for k in t.thang] if t.thang else []) + ([t.ho] if t.i else []) + [c.quet() for c in t.cua if c.quet() is not None] + [Point(q['x'], q['y']).buffer(24 / ty) for q in F if q['tang'] == t.i])
        for p in t.phong:      # tên phòng đặt ở chỗ trống nhất, không đè đồ
            s = p['ten']; best = None
            for co_ in (23, 20, 17, 15):
                ff = f(co_, 'SemiBold'); L = [s] if ' ' not in s else None
                for L in ([s], *([' '.join(s.split()[:k]), ' '.join(s.split()[k:])] for k in range(1, len(s.split())))):
                    w, hh = max(v.textlength(q, font=ff) for q in L) / ty, (len(L) * (co_ + 5)) / ty
                    for r in _ds(p['r']):
                        for a in np.linspace(r[0] + w / 2 + 60, r[2] - w / 2 - 60, 7) if r[2] - r[0] > w + 120 else []:
                            for b in np.linspace(r[1] + hh / 2 + 60, r[3] - hh / 2 - 60, 15) if r[3] - r[1] > hh + 120 else []:
                                e = box(a - w / 2, b - hh / 2, a + w / 2, b + hh / 2).intersection(vat).area / (w * hh); g = (e > .01, round(e, 2), -co_, abs(b - (r[1] + r[3]) / 2) + abs(a - (r[0] + r[2]) / 2))
                                if best is None or g < best[0]: best = (g, a, b, L, ff, co_)
                if best and not best[0][0]: break
            if best:
                _, a, b, L, ff, co_ = best
                p.get('gam') and v.rounded_rectangle([X(a) - max(v.textlength(q, font=ff) for q in L) / 2 - 5, Y(b) - len(L) * (co_ + 5) / 2 - 2, X(a) + max(v.textlength(q, font=ff) for q in L) / 2 + 5, Y(b) + len(L) * (co_ + 5) / 2 + 2], 5, fill='#ffffff')
                for k, q in enumerate(L): v.text((X(a), Y(b) + (k - (len(L) - 1) / 2) * (co_ + 5)), q, font=ff, fill=DEN, anchor='mm')
    cho = {}
    for i, q in enumerate(F):
        t = T[q['tang']]; X = LE + t.i * CW + (q['x'] - x0) * ty; Y = 210 + (y1 - q['y']) * ty
        while any(math.hypot(X - a, Y - b) < 44 for a, b in cho.values()): X += 46
        cho[i] = (X, Y); v.ellipse([X - 21, Y - 21, X + 21, Y + 21], fill=DO if q['nang'] == 'LOI' else CAM, outline='#ffffff', width=3); v.text((X, Y - 1), str(i + 1), font=f(23, 'ExtraBold'), fill='#ffffff', anchor='mm')
    y = 210 + cao + 70
    if not dong: v.text((LE, y), 'Không thấy lỗi trong các mục máy soát được.', font=fn, fill=DEN); y += 48
    for n, q, L in dong:
        m = DO if q['nang'] == 'LOI' else CAM; v.text((LE, y), str(n), font=f(25, 'ExtraBold'), fill=m); v.text((LE + 50, y), NANG[q['nang']], font=f(25, 'SemiBold'), fill=m)
        for s in L: v.text((LE + 220, y), s, font=fn, fill=DEN); y += 36
        y += 12
    v.text((LE, H - 88), 'Mức so sánh là mức tham khảo, không phải trích quy chuẩn. Máy chỉ xét hình học. Kiến trúc sư phải kiểm lại.', font=f(21), fill='#6b7580'); v.text((LE, H - 56), 'ISA Kiến Trúc, Lương Việt Hoàng - Viện ISA', font=f(21), fill='#6b7580'); im.save(tep)

# ---------------------------------------------------------------- căn mẫu 5 x 20 m, số liệu giả định
def mau_dung():
    C = lambda h, c, a, b, loai='D1', ban_le='a', mo=-1, **k: dict(huong=h, c=c, a=a, b=b, loai=loai, ban_le=ban_le, mo=mo, **k); P = lambda ten, loai, *r: dict(ten=ten, loai=loai, r=[list(q) for q in r]); D = lambda ten, *r: dict(ten=ten, r=list(r))
    thang = [dict(r=[1400, 9200, 3740, 10150], len='+x', bac=10), dict(r=[3740, 8100, 4800, 10150]), dict(r=[1660, 8100, 3740, 9050], len='-x', bac=9)]
    wc = [D('Bồn cầu', 2300, 11400, 2700, 12100), D('Chậu rửa', 1900, 10300, 2500, 10750), D('Vách tắm', 2900, 10300, 3400, 11900)]
    t1 = dict(ten='Tầng trệt', cao=3400, san=[0, 0, 5000, 20000], thang=thang, phong=[P('Sân trước', 'san', (0, 0, 5000, 3000)), P('Phòng khách', 'khach', (200, 3200, 4800, 8000)), P('Sảnh thang', 'di', (200, 8000, 4800, 10200)), P('Vệ sinh', 'wc', (1400, 10300, 3400, 12100)), P('Giếng trời', 'gieng', (3500, 10300, 4800, 12100)), P('Bếp và ăn', 'bep', (200, 10200, 1300, 12200), (200, 12200, 4800, 17800)), P('Sân sau', 'san', (0, 18000, 5000, 20000))],
        cua=[C('h', 0, 1000, 3400, 'T'), C('h', 3100, 1400, 3600, 'D2', mo=1), C('v', 1350, 11200, 11900, mo=1), C('v', 3450, 10700, 11300, 'S', day=1600), C('h', 12150, 3800, 4500, mo=-1), C('h', 17900, 3700, 4550, ban_le='b', mo=-1), C('h', 17900, 600, 2800, 'S', day=900)],
        do=[D('Sofa', 200, 5000, 1100, 7200), D('Kệ tivi', 4400, 5000, 4800, 7200), D('Bàn ăn', 1500, 13400, 3100, 14300), D('Tủ bếp', 200, 15000, 800, 17800)] + wc)
    t2 = dict(ten='Tầng 2', cao=3300, san=[0, 2000, 5000, 18000], thang=thang, thong_tang=[[1400, 9200, 3740, 10150], [3740, 8100, 4800, 10150], [1660, 8100, 3740, 9050], [3500, 10300, 4800, 12100]], phong=[P('Ban công', 'ban_cong', (200, 2100, 4800, 3000)), P('Ngủ 1', 'ngu', (200, 3200, 4800, 7900)), P('Sảnh thang', 'di', (200, 8000, 4800, 10200), (200, 10200, 1300, 12100)), P('Vệ sinh', 'wc', (1400, 10300, 3400, 12100)), P('Giếng trời', 'gieng', (3500, 10300, 4800, 12100)), P('Ngủ 2', 'ngu', (200, 12200, 4800, 17800))],
        cua=[C('h', 3100, 1700, 3300, 'D2', mo=1), C('h', 7950, 300, 1150, mo=-1), C('v', 1350, 11200, 11900, mo=1), C('v', 3450, 10700, 11300, 'S', day=1600), C('h', 12150, 300, 1150, mo=1), C('h', 17900, 1000, 3400, 'S', day=900)],
        do=[D('Giường', 2700, 4800, 4800, 6600), D('Tủ áo', 200, 4300, 800, 6300), D('Giường', 2700, 14200, 4800, 16000), D('Tủ áo', 200, 14200, 800, 16400)] + wc)
    t3 = json.loads(json.dumps(t2)); t3.update(ten='Tầng 3'); del t3['thang']; t3['phong'][0]['ten'] = 'Ban công'; t3['phong'][1] = P('Phòng thờ', 'tho', (200, 3200, 4800, 7900)); t3['phong'][5] = P('Sân phơi', 'san', (200, 12200, 4800, 17800)); t3['cua'].pop(); t3['do'] = [D('Bàn thờ', 1600, 7200, 3400, 7900), D('Máy giặt', 4100, 12200, 4800, 12900)] + wc
    return dict(ten='Nhà phố mẫu 5 x 20 m', lo=[0, 0, 5000, 20000], giap=['x0', 'x1'], tang=[t1, t2, t3])
def mau_loi():
    d = mau_dung(); d['ten'] = 'Nhà phố mẫu, có lỗi cài sẵn'; P = lambda ten, loai, *r: dict(ten=ten, loai=loai, r=[list(q) for q in r]); t1, t2, t3 = d['tang']
    t1['do'][2]['r'] = [3300, 16400, 4700, 17300]; t2['phong'][5] = P('Ngủ 2', 'ngu', (200, 12200, 4800, 14900)); t2['phong'].append(P('Ngủ 3', 'ngu', (200, 15000, 4800, 17800))); t2['do'] = t2['do'][:2] + t2['do'][4:]
    t2['cua'] += [dict(huong='h', c=14950, a=300, b=1150, loai='D1', ban_le='a', mo=1), dict(huong='v', c=100, a=13000, b=14200, loai='S')]
    t3['phong'][2] = P('Hành lang', 'di', (200, 10200, 1300, 12100)); t3['phong'].insert(3, P('Kho', 'kho', (200, 8000, 1300, 10100))); t3['phong'].append(P('Ô thang', 'di', (1400, 8000, 4800, 10200)))
    return d
def thu():
    """Cài từng lỗi vào căn đúng. Mỗi dòng: mã phải bắt được, cách sửa số liệu."""
    def dat(t, k, i, **q): return lambda d: d['tang'][t][k][i].update(q)
    def xoa(t, k, i): return lambda d: d['tang'][t][k].pop(i)
    def them(t, k, q): return lambda d: d['tang'][t][k].append(q)
    def tang(t, **q): return lambda d: d['tang'][t].update(q)
    def wc_tren_bep(d): d['tang'][1]['phong'][5].update(loai='wc', ten='Vệ sinh lớn')
    def ngan_ngu(d): d['tang'][0]['phong'][2].update(loai='ngu')
    def wc_rieng(d): d['tang'][0]['phong'][5].update(r=[[200, 12200, 4800, 17800]]); d['tang'][0]['phong'].append(dict(ten='Ngủ trệt', loai='ngu', r=[200, 10200, 1300, 12100])); d['tang'][0]['cua'].append(dict(huong='h', c=12150, a=300, b=1150, loai='D1', ban_le='a', mo=1))
    def dau(d): t = d['tang'][0]; t['thang'] = [dict(r=[1660, 8100, 2610, 9050], len='+y', quat=3)] + t['thang']
    V = [('thang_tuong', dat(0, 'phong', 2, r=[[200, 8000, 2600, 10200], [2800, 8000, 4800, 10200]])), ('thang_ngu', dat(0, 'phong', 3, r=[1400, 9700, 3400, 12100])), ('thang_ra_ngoai', dat(0, 'thang', 1, r=[3740, 8100, 5600, 10150])), ('tach_doi', lambda d: (d['tang'][0]['phong'][1].update(r=[200, 3200, 4800, 7900]), d['tang'][0]['cua'].append(dict(huong='h', c=20000, a=1000, b=2000, loai='T')))),
         ('cua_giap', them(0, 'cua', dict(huong='v', c=100, a=12600, b=13500, loai='D1', mo=1))), ('cua_ra_khong', them(1, 'cua', dict(huong='h', c=17900, a=3700, b=4550, loai='D1', mo=-1))), ('cua_ra_khong', dat(1, 'cua', 3, loai='D1', mo=-1)), ('cua_thang', lambda d: (d['tang'][1]['phong'].insert(0, dict(ten='Kho', loai='kho', r=[200, 8000, 700, 9000])), d['tang'][1]['cua'].append(dict(huong='v', c=1000, a=8200, b=9100, loai='D1', mo=1)))),
         ('nghi_hep', dat(0, 'thang', 1, r=[3740, 8100, 4100, 10150])), ('quen_tuong', dat(1, 'phong', 1, r=[200, 3200, 4800, 8000])), ('o_thang_ngu', dat(1, 'phong', 2, loai='ngu')), ('phong_cat', lambda d: d['tang'][0]['do'][2].update(r=[1100, 14500, 4600, 15200])), ('bi_che', lambda d: (d['tang'][1]['san'].__setitem__(3, 20000), d['tang'][0]['cua'].pop(4))), ('bac_thap', tang(0, cao=2500)), ('khong_wc', lambda d: [p.update(loai='kho') for t in d['tang'] for p in t['phong'] if p['loai'] == 'wc']), ('quat', dau), ('quat', lambda d: d['tang'][0]['thang'][1].update(quat=3)), ('ngoai_san', dat(0, 'phong', 6, r=[0, 18000, 5000, 20500])), ('chong', dat(1, 'phong', 1, r=[200, 3200, 4800, 8400])), ('nho', dat(1, 'phong', 1, r=[200, 6200, 4800, 7900])), ('cua_lech', dat(1, 'cua', 1, c=7000)), ('cua_so_giap', them(1, 'cua', dict(huong='v', c=4900, a=13000, b=14000, loai='S'))),
         ('cua_hep', dat(1, 'cua', 1, b=950)), ('cua_do', dat(1, 'do', 1, r=[200, 6900, 800, 7900])), ('cua_thang', dat(0, 'cua', 2, loai='D1', c=10250, huong='h', a=1500, b=2300, mo=-1)), ('cua_cua', lambda d: (d['tang'][1]['cua'][4].update(mo=-1), d['tang'][1]['cua'][2].update(mo=-1))), ('cua_tuong', lambda d: (d['tang'][1]['phong'][2].update(r=[[200, 8000, 4800, 10200], [900, 10200, 1300, 12100]]), d['tang'][1]['cua'][2].update(mo=-1))),
         ('do_tuong', dat(1, 'do', 1, r=[100, 4300, 800, 6300])), ('do_thang', them(0, 'do', dict(ten='Tủ giày', r=[1500, 8200, 2300, 8800]))), ('toi', xoa(1, 'cua', 5)), ('thieu_thang', lambda d: d['tang'][1].pop('thang')), ('thang_du', tang(2, cao=3300, thang=mau_dung()['tang'][0]['thang'])), ('bac_cao', tang(0, cao=3900)),
         ('bac_rong', dat(0, 'thang', 0, r=[1400, 9200, 3740, 10150], bac=12)), ('thang_hep', dat(0, 'thang', 0, r=[1400, 9450, 3740, 10150])), ('thang_dut', dat(0, 'thang', 1, r=[3900, 8100, 4800, 10150])), ('dung_dau', tang(1, thong_tang=[[1400, 9200, 3740, 10150], [1660, 8100, 3740, 9050]])),
         ('thang_cut', dat(0, 'phong', 2, r=[1400, 8000, 4800, 10200])), ('thang_cut', them(1, 'do', dict(ten='Tủ', r=[300, 8200, 1500, 8900]))), ('thang_ngu', ngan_ngu), ('cua_dau_thang', lambda d: d['tang'][1]['cua'][1].update(mo=1)), ('khong_cua_vao', xoa(0, 'cua', 0)), ('khong_vao', xoa(1, 'cua', 1)), ('loi_hep', dat(0, 'do', 0, r=[200, 7300, 4200, 7900])),
         ('xuyen_phong', lambda d: (d['tang'][1]['phong'][5].update(r=[200, 12200, 4800, 14900]), d['tang'][1]['phong'].append(dict(ten='Ngủ 3', loai='ngu', r=[200, 15000, 4800, 17800])), d['tang'][1]['cua'].append(dict(huong='h', c=14950, a=300, b=1150, loai='D1', ban_le='a', mo=1)))),
         ('thang_xuyen', lambda d: (d['tang'][0]['phong'][1].update(loai='ngu'), d['tang'][0]['cua'].pop(5))), ('wc_chung', wc_rieng), ('wc_tren', wc_tren_bep), ('vuon', lambda d: d['tang'][0]['san'].__setitem__(1, 4000)), ('qua_ranh', lambda d: d['tang'][1]['san'].__setitem__(1, -500))]
    sai = 0; k = soat(mau_dung())[1]; sai += bool(k); print('căn đúng:', 'không báo nhầm' if not k else k)
    for ma, sua in V:
        d = mau_dung(); sua(d); m = {q['ma'] for q in soat(d)[1]}; ok = ma in m; sai += not ok; print(f"  {'bắt được' if ok else 'BỎ SÓT  '} {ma:14s} {'' if ok and len(m) == 1 else 'kèm: ' + ' '.join(sorted(m - {ma}))}")
    print(f'KẾT LUẬN TỰ THỬ: {len(V)} ca, {"ĐẠT" if not sai else str(sai) + " CA HỎNG"}'); return 1 if sai else 0
def main(a):
    if a == ['--thu']: return thu()
    M = dict(MUC); b = []; i = 0
    while i < len(a):
        if a[i].startswith('--') and a[i] != '--mau':
            k = a[i][2:].replace('-', '_')
            if k not in M or i + 1 >= len(a): print('Không hiểu', a[i]); return 2
            M[k] = float(a[i + 1]); i += 2
        else: b.append(a[i]); i += 1
    if len(b) < 2: print(__doc__); return 2
    ra = b[1]; os.makedirs(ra, exist_ok=True); tong = 0; viec = []
    if b[0] == '--mau':
        for n, d in (('nha-pho-mau', mau_dung()), ('nha-pho-mau-co-loi', mau_loi())): t = os.path.join(ra, n + '.json'); json.dump(d, open(t, 'w', encoding='utf8'), ensure_ascii=False, indent=1); viec.append(t)
    else: viec = [b[0]]
    for tep in viec:
        try: d = json.load(open(tep, encoding='utf-8-sig'))
        except FileNotFoundError: print('Không thấy tệp', tep); return 2
        except (json.JSONDecodeError, UnicodeDecodeError) as e: print(f"Tệp {tep} không đọc được: sai cú pháp JSON" + (f', dòng {e.lineno}, cột {e.colno}' if hasattr(e, 'lineno') else ', phải lưu dạng UTF-8')); return 2
        if (E := kiem(d)): print(f'SỐ LIỆU CHƯA DÙNG ĐƯỢC, {len(E)} chỗ cần sửa trong {tep}:'); [print('  -', e) for e in E[:30]]; return 2
        T, F = soat(d, M); n = os.path.splitext(os.path.basename(tep))[0]; print('\n' + d.get('ten', n))
        for i, q in enumerate(F): print(f"  {i + 1:2d}. {NANG[q['nang']]:8s} {T[q['tang']].ten}: {q['loi']}")
        with open(os.path.join(ra, n + '_soat.csv'), 'w', newline='', encoding='utf-8-sig') as f: w = csv.writer(f); w.writerow(['STT', 'Mức', 'Mã', 'Tầng', 'x (mm)', 'y (mm)', 'Nội dung']); [w.writerow([i + 1, NANG[q['nang']], q['ma'], T[q['tang']].ten, round(q['x']), round(q['y']), q['loi']]) for i, q in enumerate(F)]
        phieu(os.path.join(ra, n + '_soat.png'), d, T, F); k = sum(q['nang'] == 'LOI' for q in F); tong += k; print(f"  KẾT LUẬN: {k} lỗi, {len(F) - k} chỗ nên xem. Phiếu: {os.path.join(ra, n + '_soat.png')}")
    return 1 if tong and b[0] != '--mau' else 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
