"""Logo Lotus Twin Tower: hai cánh sen giữa là hai tháp, khoảng hở chữ V, bốn cánh phụ, làn sóng sông. Đơn vị: cao khoảng 1."""
import math
from shapely.geometry import Polygon
from shapely.ops import unary_union as U
def canh(goc, dai, rong, cong, lech=0):        # cánh sen: gốc (lech,0), nghiêng goc độ sang phải, cong nhẹ ra ngoài
    n = 40; P = []; Q = []
    for k in range(n + 1):
        t = k / n; w = rong * math.sin(math.pi * t ** .80) ** .85 * (1 - .15 * t) if 0 < t < 1 else 0; a = math.radians(goc); x, y = cong * t * t, dai * t
        for l, s in ((P, -1), (Q, 1)): u = x + s * w; l.append((lech + u * math.cos(a) + y * math.sin(a), -u * math.sin(a) + y * math.cos(a)))
    return Polygon(P + Q[::-1]).buffer(0)
def logo():
    G, ds = .022, []; che = None
    for goc, dai, rong, cong, lech in ((13, 1.0, .135, .05, .035), (43, .86, .125, .04, .05), (72, .70, .105, -.03, .07)):
        a = canh(goc, dai, rong, cong, lech); hp = Polygon([(.018, -1), (3, -1), (3, 3), (.018, 3)]); a = a.intersection(hp)
        if che is not None: a = a.difference(che.buffer(G))
        a = max(getattr(a, 'geoms', [a]), key=lambda g: g.area); che = a if che is None else U([che, a]); ds.append(a)
    ds += [Polygon([(-x, y) for x, y in p.exterior.coords]) for p in ds]
    for z, w in ((-.075, .62), (-.135, .40)): up = [(-w + 2 * w * k / 40, z + .022 * math.sin(2 * math.pi * k / 40)) for k in range(41)]; ds.append(Polygon([(x, y + .014 * math.cos(math.pi * x / 2 / w)) for x, y in up] + [(x, y - .014 * math.cos(math.pi * x / 2 / w)) for x, y in up[::-1]]).buffer(0))
    return ds                                    # 0-2 cánh phải, 3-5 cánh trái, 6-7 sóng
def svg(mau='#f6cf7a', phu='#ff7fa6'):
    d = ''.join('<path fill="%s" d="M%sZ"/>' % (phu if i in (1, 4) else mau, 'L'.join(f'{x:.4f},{-y:.4f}' for x, y in p.exterior.coords)) for i, p in enumerate(logo())); return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-.82 -1.04 1.64 1.24">{d}</svg>'
if __name__ == '__main__': import chung; open('../assets/logo.svg', 'w', encoding='utf8').write(svg())
