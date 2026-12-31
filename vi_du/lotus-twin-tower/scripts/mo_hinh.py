# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""MÔ HÌNH MẪU DEMO (GIẢ ĐỊNH, không phải công trình thật): tháp 45 tầng ven sông. Nguồn số duy nhất cho mặt bằng màu và phối cảnh.
Chép tệp này cho dự án thật rồi thay số. Đơn vị mm; gốc (0,0) ở góc trái, y=0 là mặt nhìn chính; tọa độ theo tim tường.
Chạy `python mo_hinh.py` để kiểm mô hình trước khi vẽ."""
from dataclasses import dataclass, field
from shapely.geometry import box, Point
from shapely.ops import unary_union

@dataclass
class Cua:
    huong: str          # 'h' nằm trên tường ngang, 'v' trên tường dọc
    c: float            # tọa độ tim tường (y nếu 'h', x nếu 'v')
    a: float; b: float  # mép đầu, mép cuối dọc tường
    day: float; dinh: float
    loai: str = 'S'     # S cửa sổ, D1 cửa một cánh, D2 cửa hai cánh, T ô trống
    ban_le: str = 'a'   # D1: bản lề ở mép a hay b
    mo: int = -1        # cánh quay về phía tọa độ tăng (+1) hay giảm (-1)
    lam: bool = False   # có lam gỗ hai bên
    @property
    def w(s): return s.b - s.a
    def quet(s):        # vùng cánh cửa quét qua
        if s.loai not in ('D1', 'D2'): return None
        r = s.w if s.loai == 'D1' else s.w / 2; t = [s.a if s.ban_le == 'a' else s.b] if s.loai == 'D1' else [s.a, s.b]
        q = unary_union([Point((k, s.c) if s.huong == 'h' else (s.c, k)).buffer(r) for k in t]); lo, hi = sorted((s.c, s.c + s.mo * r))
        return q.intersection(box(s.a, lo, s.b, hi) if s.huong == 'h' else box(lo, s.a, hi, s.b))
@dataclass
class Phong:
    ten: str; r: tuple; loai: str = 'lam'      # r: thông thủy (x0,y0,x1,y1)
    them: tuple = None                         # phần chữ L nối thêm
    nhan: tuple = None                         # chỗ đặt tên; mặc định tâm phòng
    @property
    def dt(s): return sum((q[2] - q[0]) * (q[3] - q[1]) for q in (s.r, s.them) if q) / 1e6
@dataclass
class Tang:
    ten: str; tuong: list; cua: list; phong: list; do: list = field(default_factory=list)

TEN = 'THÁP VEN SÔNG MẪU'
L, W, H, SAN = 46200, 25200, 3400, 200
TX, TY = [0, 4200, 12600, 23100, 33600, 42000, 46200], [0, 9000, 16200, 25200]; CT = 600
COT = [(x, y) for x in TX for y in TY]
# ---- các tầng: (tên, số tầng, chiều cao)
DE = (-21000, -12000, 131200, 37200)                     # khối đế chung
THAP = [0, 64000]                                       # mép trái hai tháp
CAU = (25, 27, 1500, 19500)                              # cầu kính nối hai tháp: từ sàn, đến sàn, y0, y1
CHIEU_CAO = [6000, 5400, 5400, 4200, 4200, 5400] + [H] * 38 + [6000]          # 45 tầng
CONG_NANG = ['Thương mại'] * 3 + ['Văn phòng'] * 2 + ['Tiện ích, hồ bơi'] + ['Vườn trên không' if f in (9, 15, 21) else 'Căn hộ' for f in range(6, 44)] + ['Sảnh ngắm cảnh']
CAO = [sum(CHIEU_CAO[:i]) for i in range(len(CHIEU_CAO) + 1)]; VUONG_MIEN = 14000
HO_BOI = (22000, -11950, 88000, -5500)                    # hồ bơi trên mái khối đế, nhìn ra sông
VUON = (9, 15, 21)                                       # chỉ số tầng làm vườn trên không (tầng 10, 16, 22)
UON = 5500                                              # biên độ uốn của tháp, mm
import math as _m
def lech(it, z):                                        # tháp uốn như cánh sen: chụm ở chân, nở dần ra ngoài lên tới ngọn
    t = min(max((z - CAO[5]) / (CAO[45] - CAO[5]), 0), 1); return (1 if it == 0 else -1) * UON * _m.cos(_m.pi * t)
def vien(f, n=26):
    """Mép sàn ban công tầng f: chạy quanh tháp, vươn 1,0 đến 2,6 m, lượn sóng dần theo chiều cao. Dùng chung cho mặt bằng và 3D"""
    import math; q = []
    for (x0, y0), (x1, y1), g in (((0, 0), (L, 0), -90), ((L, 0), (L, W), 0), ((L, W), (0, W), 90), ((0, W), (0, 0), 180)):
        m = n if y0 == y1 else n * 6 // 10; q += [(x0 + (x1 - x0) * k / m, y0 + (y1 - y0) * k / m, g) for k in range(m + 1)] + [(x1, y1, g + 15 * k) for k in range(1, 6)]
    N = len(q); r = []
    for i, (x, y, g) in enumerate(q): d = 1800 + 800 * math.sin(2 * math.pi * 4 * i / N + f * .17); r.append((x + d * math.cos(math.radians(g)), y + d * math.sin(math.radians(g))))
    return r
def _tang():
    T, C, P, D = [], [], [], []
    def nua(sx, sy):
        X = (lambda x: x) if sx > 0 else (lambda x: L - x); Y = (lambda y: y) if sy > 0 else (lambda y: W - y); s = '' if sy > 0 else "'"
        R = lambda r: (min(X(r[0]), X(r[2])), min(Y(r[1]), Y(r[3])), max(X(r[0]), X(r[2])), max(Y(r[1]), Y(r[3])))
        def t(x0, y0, x1, y1, d=100): q = R((x0, y0, x1, y1)); T.append((*q, d)) if (*q, d) not in T else None
        def c(h, k, a, b, day, dinh, loai='S', bl='a', mo=1):
            z, u, m, sg = (Y(k), X, sx, sy) if h == 'h' else (X(k), Y, sy, sx); p, q = sorted((u(a), u(b))); C.append(Cua(h, z, p, q, day, dinh, loai, bl if m > 0 else 'ab'['ba'.index(bl)] if 0 else ('b' if bl == 'a' else 'a') if m < 0 else bl, mo * sg))
        def p(ten, r, loai, them=None, nhan=None): P.append(Phong(ten, R(r), loai, R(them) if them else None, (X(nhan[0]), Y(nhan[1])) if nhan else None))
        def d(k, *a):
            if k in ('chau', 'xi'): x, y, g = a; g = (180 - g) % 360 if sx < 0 else g; g = (-g) % 360 if sy < 0 else g; D.append((k, X(x), Y(y), g))
            elif k == 'ghe': D.append((k, X(a[0]), Y(a[1])))
            else:
                h = a[4:]; h = ({'x0': 'x1', 'x1': 'x0'}.get(h[0], h[0]) if sx < 0 else h[0],) if h else h; h = ({'y0': 'y1', 'y1': 'y0'}.get(h[0], h[0]) if sy < 0 else h[0],) if h else h; D.append((k, *R(a[:4]), *h))
        # tường bao, tường căn hộ
        for q in ((0, 0, 4200, 0, 200), (4200, 0, 23100, 0, 200), (0, 0, 0, 12600, 200), (4200, 9000, 23100, 9000, 200), (0, 9000, 4200, 9000, 200), (5400, 9000, 5400, 12600, 200), (0, 12600, 5400, 12600, 200), (12600, 0, 12600, 9000, 200), (23100, 0, 23100, 9000, 200)): t(*q)
        # căn A: 3 phòng ngủ
        for q in ((4200, 0, 4200, 7400), (0, 5000, 4200, 5000), (0, 7400, 4200, 7400), (8600, 0, 8600, 4200), (8600, 4200, 12600, 4200), (10500, 4200, 10500, 9000), (10500, 6600, 12600, 6600)): t(*q)
        c('h', 0, 350, 3850, 0, 2950); c('h', 0, 4550, 8500, 0, 2950); c('h', 0, 8700, 12250, 0, 2950); c('v', 0, 350, 4900, 0, 2950); c('v', 0, 5100, 7300, 0, 2950); c('v', 0, 7500, 8650, 0, 2950); c('v', 0, 9350, 12450, 0, 2950)
        c('v', 4200, 4000, 4850, 0, 2200, 'D1', 'b', -1) if 0 else None; c('v', 4200, 3900, 4800, 0, 2200, 'D1', 'b', -1); c('h', 5000, 3000, 3800, 0, 2200, 'D1', 'b', 1); c('h', 9000, 500, 1400, 0, 2200, 'D1', 'a', 1); c('h', 4200, 8800, 9700, 0, 2200, 'D1', 'a', -1); c('v', 10500, 4400, 5200, 0, 2200, 'D1', 'a', 1); c('v', 10500, 6850, 7650, 0, 2200, 'D1', 'a', 1); c('h', 9000, 9000, 10000, 0, 2300, 'D1', 'a', -1)
        p('Ngủ 1', (100, 100, 4150, 4950), 'nghi', None, (3150, 1150)); p('WC', (100, 5050, 4150, 7350), 'wc', None, (2250, 6500)); p('Khách, bếp', (4250, 100, 8550, 8900), 'sanh', (8550, 4250, 10450, 8900), (6350, 4650)); p('Lối', (100, 7450, 4250, 8900), 'sanh', None, (2300, 8150)); p('Ngủ 2', (8650, 100, 12500, 4150), 'nghi', None, (9600, 1100)); p('WC', (10550, 4250, 12500, 6550), 'wc', None, (11500, 6100)); p('Giặt', (10550, 6650, 12500, 8900), 'kho', None, (11450, 8350)); p('Ngủ 3', (100, 9100, 5300, 12500), 'nghi', None, (4300, 9700))
        d('giuong', 110, 1700, 2160, 3500, 'x0'); d('tu', 400, 4350, 2600, 4940); d('chau', 900, 5060, 90); d('xi', 1900, 5060, 90); d('sofa', 4300, 1000, 5150, 3600, 'x0'); d('ban', 5900, 1600, 6700, 2900); d('tu', 8150, 1100, 8540, 3300); d('ban', 5500, 5600, 7300, 6500); [d('ghe', x, y) for x in (5900, 6900) for y in (5300, 6800)]; d('tu', 4900, 8290, 8400, 8890)
        d('giuong', 10440, 1600, 12490, 3300, 'x1'); d('tu', 10300, 3600, 12490, 4140); d('chau', 12490, 4700, 180); d('xi', 12490, 5500, 180); d('tu', 11900, 6900, 12490, 7900); d('giuong', 3300, 10500, 5290, 12100, 'x1'); d('tu', 1700, 9110, 3300, 9660)
        # căn B: 2 phòng ngủ
        for q in ((16400, 0, 16400, 4800), (19500, 0, 19500, 4800), (16400, 4800, 23100, 4800), (16400, 6100, 21000, 6100), (16400, 6100, 16400, 9000), (18600, 6100, 18600, 9000), (21000, 4800, 21000, 9000)): t(*q)
        c('h', 0, 12950, 16300, 0, 2950); c('h', 0, 16500, 19400, 0, 2950); c('h', 0, 19600, 22750, 0, 2950); c('h', 4800, 16600, 17500, 0, 2200, 'D1', 'a', -1); c('h', 4800, 19700, 20600, 0, 2200, 'D1', 'a', -1); c('h', 4800, 21900, 22700, 0, 2200, 'D1', 'b', 1); c('h', 6100, 17600, 18400, 0, 2200, 'D1', 'b', 1); c('h', 6100, 20000, 20800, 0, 2200, 'D1', 'b', 1); c('h', 9000, 15100, 16100, 0, 2300, 'D1', 'b', -1)
        p('Khách, bếp', (12700, 100, 16350, 8900), 'sanh', (16350, 4850, 20950, 6050), (14700, 4300)); p('Ngủ 2', (16450, 100, 19450, 4750), 'nghi', None, (17900, 1000)); p('Ngủ 1', (19550, 100, 23000, 4750), 'nghi', None, (20900, 1000)); p('WC', (16450, 6150, 18550, 8900), 'wc', None, (17500, 7500)); p('Giặt', (18650, 6150, 20950, 8900), 'kho', None, (19700, 7600)); p('WC', (21050, 4850, 23000, 8900), 'wc', None, (22050, 7700))
        d('sofa', 12720, 900, 13570, 3400, 'x0'); d('ban', 14100, 1500, 14850, 2700); d('tu', 15950, 1000, 16340, 3200); d('ban', 13700, 5100, 15400, 6000); [d('ghe', x, y) for x in (14100, 15000) for y in (4860, 6300)] if 0 else [d('ghe', x, 6320) for x in (14100, 15000)]; d('tu', 12710, 5300, 13310, 8600)
        d('giuong', 17390, 1500, 19440, 3200, 'x1'); d('tu', 18800, 3400, 19440, 4700); d('giuong', 20940, 1500, 22990, 3300, 'x1'); d('chau', 16700, 8890, 270) if 0 else d('chau', 16460, 8400, 0); d('xi', 16460, 6900, 0); d('tu', 18700, 8300, 20900, 8890); d('xi', 22990, 6200, 180); d('chau', 21060, 6900, 0)
    for sx in (1, -1):
        for sy in (1, -1): nua(sx, sy)
    # ---- lõi: hành lang vòng, 2 thang bộ, 8 thang máy, kỹ thuật
    T += [(9000, 10800, 37200, 10800, 200), (9000, 14400, 37200, 14400, 200), (9000, 10800, 9000, 14400, 200), (37200, 10800, 37200, 14400, 200)] + [(x, 10800, x, 14400, 200) for x in (14400, 18900, 27300, 31800)] + [(18900, 12600, 27300, 12600, 200)] + [(x, 10800, x, 14400, 200) for x in (21000, 23100, 25200)]
    C += [Cua('h', 10800, 9300, 10300, 0, 2200, 'D1', 'a', 1), Cua('h', 14400, 35900, 36900, 0, 2200, 'D1', 'b', -1), Cua('h', 10800, 15900, 17300, 0, 2200, 'D2', 'a', -1), Cua('h', 14400, 28900, 30300, 0, 2200, 'D2', 'a', 1)] + [Cua('h', y, x + 500, x + 1600, 0, 2300, 'T') for x in (18900, 21000, 23100, 25200) for y in (10800, 14400)]
    P.extend([Phong('Hành lang', (5500, 9100, 40700, 10700), 'di', None, (23100, 9950)), Phong('Hành lang sau', (5500, 14500, 40700, 16100), 'di'), Phong('Nối 1', (5500, 10700, 8900, 14500), 'di'), Phong('Nối 2', (37300, 10700, 40700, 14500), 'di'), Phong('Thang bộ 1', (9100, 10900, 14300, 14300), 'di'), Phong('Thang bộ 2', (31900, 10900, 37100, 14300), 'di'), Phong('Kỹ thuật', (14500, 10900, 18800, 14300), 'kho'), Phong('Kỹ thuật', (27400, 10900, 31700, 14300), 'kho')] + [Phong('TM', (x + 100, y, x + 2000, y + 1600), 'kho') for x in (18900, 21000, 23100, 25200) for y in (10900, 12700)])
    return Tang('TẦNG 7 - 44', T, C, P, D)
TANG = [_tang()]; THANG = []
def hinh_do(d):
    k, *a = d
    if k in ('ban', 'tu', 'bang', 'giuong', 'sofa', 'xe'): return box(*a[:4])
    if k == 'ghe': return box(a[0] - 190, a[1] - 190, a[0] + 190, a[1] + 190)
    dai, rong = (640, 380) if k == 'xi' else (440, 500); x, y, g = a      # lưng ở (x,y), quay về hướng g
    return {0: box(x, y - rong / 2, x + dai, y + rong / 2), 180: box(x - dai, y - rong / 2, x, y + rong / 2), 90: box(x - rong / 2, y, x + rong / 2, y + dai), 270: box(x - rong / 2, y - dai, x + rong / 2, y)}[g]
def khoi_tuong(t):
    ds = [box(min(x0, x1) - (d / 2 if x0 == x1 else 0), min(y0, y1) - (d / 2 if y0 == y1 else 0), max(x0, x1) + (d / 2 if x0 == x1 else 0), max(y0, y1) + (d / 2 if y0 == y1 else 0)) for x0, y0, x1, y1, d in t.tuong]
    return unary_union(ds)
def lo(c, d=150): return box(c.a, c.c - d, c.b, c.c + d) if c.huong == 'h' else box(c.c - d, c.a, c.c + d, c.b)
DT_DE = (DE[2] - DE[0]) * (DE[3] - DE[1]) / 1e6; DT_THAP = (L + 200) * (W + 200) / 1e6; DT_SAN = 5 * DT_DE + 2 * 40 * DT_THAP            # diện tích xây dựng phủ bì, m2

def kiem():
    """Bắt lỗi mà mắt hay bỏ sót. Trả về danh sách lỗi."""
    e = []
    for t in TANG:
        g = khoi_tuong(t); dac = g.difference(unary_union([lo(c) for c in t.cua])); D = [(d[0], hinh_do(d)) for d in t.do]; Q = [(c, c.quet()) for c in t.cua]
        for c in t.cua:
            if lo(c, 20).difference(g.buffer(1)).area > 1: e.append(f'{t.ten}: cửa {c.a}-{c.b} không nằm trên tường')
            for x, y in COT:
                if lo(c, 60).intersects(box(x - CT / 2, y - CT / 2, x + CT / 2, y + CT / 2).buffer(-1)): e.append(f'{t.ten}: cửa {c.a}-{c.b} đè cột ({x},{y})')
        for i, (k, p) in enumerate(D):
            if p.intersection(dac).area > 100: e.append(f'{t.ten}: {k} {p.bounds} đè tường')
            e += [f'{t.ten}: {k} {p.bounds} nằm trong tầm cánh cửa {c.a}-{c.b}' for c, q in Q if q and p.intersection(q).area > 100]
            e += [f'{t.ten}: {k} {p.bounds} đè {m}' for m, q in D[i + 1:] if p.intersection(q).area > 100]
        for i, p in enumerate(t.phong):
            r = unary_union([box(*q) for q in (p.r, p.them) if q])
            if r.intersection(g).area > 1000: e.append(f'{t.ten}: phòng {p.ten} lấn tường')
            e += [f'{t.ten}: {p.ten} chồng {q.ten}' for q in t.phong[i + 1:] if r.intersection(unary_union([box(*z) for z in (q.r, q.them) if z])).area > 1000]
        trong = box(0, 0, L, W).difference(g).difference(unary_union([box(*q).buffer(130, join_style=2) for p in t.phong for q in (p.r, p.them) if q]))
        if trong.area > 5e5: e.append(f'{t.ten}: còn {trong.area/1e6:.1f} m2 sàn chưa thuộc phòng nào (thiếu phòng hoặc thiếu phần chữ L)')
    return e
if __name__ == '__main__':
    e = kiem(); print('\n'.join(e) or 'MÔ HÌNH SẠCH'); raise SystemExit(bool(e))
