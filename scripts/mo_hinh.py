# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""MÔ HÌNH MẪU (số liệu GIẢ ĐỊNH): dãy 2 tầng, 2 phòng học mỗi tầng. Nguồn số duy nhất cho mặt bằng màu và phối cảnh.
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

TEN, CHU_BIEN = 'DÃY LỚP HỌC MẪU', 'TRƯỜNG MẪU'
L, W, H, SAN, NEN, LAN_CAN, TUONG_MAI = 24000, 9600, 3600, 120, -450, 1100, 700
TX, TY = [0, 3600, 7800, 12000, 15600, 19800, 24000], [0, 2400, 9600]
COT = [(x, y) for x in TX for y in TY]; CT = 300        # cột vuông CT x CT
THANG = dict(r=(100, 2500, 3500, 9500), w=1600, y0=4600, buoc=300, n=11)   # vế thang, bắt đầu ở y0
HANH_LANG = (0, 0, L, 2400)                    # mặt y=0 để hở, có lan can từ tầng 2
LOP = [3600, 15600]                            # mép trái hai phòng học
BAC = (12000, 15600)                           # đoạn mặt trước đặt bậc lên

def _tang(i):
    T = [(0, 9600, L, 9600, 200), (0, 2400, L, 2400, 200), (0, 2400, 0, 9600, 200), (L, 2400, L, 9600, 200)] + [(x, 2400, x, 9600, 200) for x in (3600, 12000, 15600)] + [(13800, 4800, 13800, 9600, 100), (12000, 4800, 15600, 4800, 100)]
    C = [Cua('h', 2400, 1000, 2600, 0, 2200, 'T'), Cua('h', 9600, 1000, 2600, 900, 2700), Cua('h', 9600, 12500, 13400, 1600, 2700), Cua('h', 9600, 14200, 15100, 1600, 2700), Cua('h', 2400, 13100, 14500, 0, 2500, 'T'), Cua('h', 4800, 12200, 13100, 0, 2200, 'D1', 'a', 1), Cua('h', 4800, 14500, 15400, 0, 2200, 'D1', 'b', 1)]
    P = [Phong('Hành lang', (100, 100, L - 100, 2300), 'di'), Phong('Thang', THANG['r'], 'di', nhan=(1800, 3500)), Phong('Sảnh WC', (12100, 2500, 15500, 4750), 'di'), Phong('WC nam', (12100, 4850, 13750, 9500), 'wc', nhan=(12860, 6350)), Phong('WC nữ', (13850, 4850, 15500, 9500), 'wc', nhan=(14740, 6350))]; D = []
    for k, x in enumerate(LOP):
        C += [Cua('h', 2400, x + 300, x + 1500, 0, 2500, 'D2'), Cua('h', 2400, x + 6900, x + 8100, 0, 2500, 'D2'), Cua('h', 2400, x + 1900, x + 3900, 900, 2700), Cua('h', 2400, x + 4500, x + 6500, 900, 2700)]
        C += [Cua('h', 9600, x + 600 + j * 4200, x + 3600 + j * 4200, 900, 2700, lam=True) for j in (0, 1)]
        P.append(Phong('Phòng học %d0%d' % (i + 1, k + 1), (x + 100, 2500, x + 8300, 9500), 'hoc', nhan=(x + 4700, 9130)))
        D += [('bang', x + 110, 4300, x + 190, 7900), ('ban', x + 900, 7500, x + 1500, 8800), ('ghe', x + 640, 8150)]
        for c in range(5):
            for r in range(4): X, Y = x + 2600 + c * 1080, 3200 + r * 1420; D += [('ban', X, Y, X + 480, Y + 1200), ('ghe', X + 720, Y + 300), ('ghe', X + 720, Y + 900)]
    for x, g in ((12100, 0), (15500, 180)): D += [('xi', x, 7300, g), ('xi', x, 8500, g)]
    D += [('chau', 13750, 7200, 180), ('chau', 13850, 7200, 0)]
    return Tang('TẦNG %d' % (i + 1), T, C, P, D)
TANG = [_tang(i) for i in range(2)]

def hinh_do(d):
    k, *a = d
    if k in ('ban', 'tu', 'bang', 'giuong'): return box(*a)
    if k == 'ghe': return box(a[0] - 190, a[1] - 190, a[0] + 190, a[1] + 190)
    dai, rong = (640, 380) if k == 'xi' else (440, 500); x, y, g = a      # lưng ở (x,y), quay về hướng g
    return {0: box(x, y - rong / 2, x + dai, y + rong / 2), 180: box(x - dai, y - rong / 2, x, y + rong / 2), 90: box(x - rong / 2, y, x + rong / 2, y + dai), 270: box(x - rong / 2, y - dai, x + rong / 2, y)}[g]
def khoi_tuong(t):
    ds = [box(min(x0, x1) - (d / 2 if x0 == x1 else 0), min(y0, y1) - (d / 2 if y0 == y1 else 0), max(x0, x1) + (d / 2 if x0 == x1 else 0), max(y0, y1) + (d / 2 if y0 == y1 else 0)) for x0, y0, x1, y1, d in t.tuong]
    return unary_union(ds)
def lo(c, d=150): return box(c.a, c.c - d, c.b, c.c + d) if c.huong == 'h' else box(c.c - d, c.a, c.c + d, c.b)
DT_XD = (L + 200) * (W + 200) / 1e6            # diện tích xây dựng phủ bì, m2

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
