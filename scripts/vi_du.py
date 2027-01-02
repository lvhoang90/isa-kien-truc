# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Ví dụ chạy được: một dãy nhà GIẢ ĐỊNH, cải tạo 3 phòng thành 2 phòng. Chép tệp này làm khung cho dự án thật.
Chạy: python vi_du.py ra   (Windows: đặt PYTHONUTF8=1)"""
import json, os, sys, engine
from engine import *
engine.KHUNG_TEN.update(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vi_du', 'du_lieu_mau', 'khung-ten-demo.json'), encoding='utf8')))      # đơn vị, người ký giả lập
engine.DU_AN.update(ten='DỰ ÁN: VÍ DỤ (SỐ LIỆU GIẢ ĐỊNH)\nKHÔNG PHẢI CÔNG TRÌNH THẬT', ngay='dd/mm/yyyy')
# ---- MÔ HÌNH: nguồn số duy nhất, đơn vị mm. Bản vẽ, bảng, diện tích đều tính từ đây
XS = [0, 6000, 12000, 18000]; YS = [0, 7000]; T = 200; H = 3600
GIU = [box(-100, -100, 18100, 100), box(-100, 6900, 18100, 7100), box(-100, 0, 100, 7000), box(17900, 0, 18100, 7000)]
PHA = [box(5900, 100, 6100, 6900), box(11900, 100, 12100, 6900)]; MOI = [box(8900, 100, 9100, 6900)]
CUA = [(700, 1900), (6700, 7900), (12700, 13900)]
def tuong(ds): return engine_union(ds).difference(engine_union([box(a, -300, b, 300) for a, b in CUA]))
from shapely.ops import unary_union as engine_union
def phong(vach):
    x = [100] + [q for b in sorted(vach, key=lambda b: b.bounds) for q in (b.bounds[0], b.bounds[2])] + [17900]
    return [(a, b, (b - a) * 6800 / 1e6) for a, b in zip(x[::2], x[1::2])]
def truc(v):
    v.chain(XS, -100, -8, 'x', gap=6); v.chain(YS, -100, -8, 'y', gap=6)
    for i, x in enumerate(XS): v.line([(x, -100 - v.S), (x, -100 - 17 * v.S)], 'TRUC'); v.bubble(x, -100, str(i + 1), 0, -20.2)
    for y, l in zip(YS, 'AB'): v.line([(-100 - v.S, y), (-100 - 17 * v.S, y)], 'TRUC'); v.bubble(-100, y, l, -20.2, 0)
def mb(v, moi):
    g = tuong(GIU); v.fill(g, .75); v.outline(g, 'HIEN-TRANG')
    if moi: q = engine_union(MOI); v.hatch(q, 1.0); v.outline(q, 'XAY-MOI')
    else: v.outline(engine_union(PHA), 'PHA-DO')
    for a, b in CUA: v.line([(a, 0), (a, b - a)], 'CUA', lw=.25); v.circ(a, 0, b - a, 'CUA', 0, 90)
    for i, (a, b, s) in enumerate(phong(MOI if moi else PHA)): v.mtext((a + b) / 2, 3500, ['PHÒNG %d' % (i + 1), ('%.1f m2' % s).replace('.', ',')], 2.4, mask=True)
    truc(v)
def to1():
    s = Sheet('CT-01', 'MẶT BẰNG HIỆN TRẠNG VÀ CẢI TẠO', setname='BẢN VẼ XIN PHÉP CẢI TẠO', scale='1:100'); s.no = '01/01'
    v = s.view(100, 70, 420, name='HIỆN TRẠNG'); mb(v, 0); v.title(9000, 0, 'MẶT BẰNG HIỆN TRẠNG', dy=-32)
    v = s.view(100, 340, 420, name='CẢI TẠO'); mb(v, 1); v.title(9000, 0, 'MẶT BẰNG CẢI TẠO', dy=-32)
    d = lambda q: [[i + 1, ('%.1f' % r[2]).replace('.', ',')] for i, r in enumerate(phong(q))]
    y = s.table(590, 560, [60, 80], [['Phòng', 'Hiện trạng (m2)']] + d(PHA), h=2.4, al=['c', 'r'], title='DIỆN TÍCH PHÒNG (thông thủy)')
    y = s.table(590, y - 8, [60, 80], [['Phòng', 'Cải tạo (m2)']] + d(MOI), h=2.4, al=['c', 'r'])
    s.para(590, y - 10, 220, ['1. Nền xám: tường giữ lại. Nét đứt đỏ: phá dỡ. Gạch chéo: xây mới.', '2. Phá tường phải có kỹ sư kết cấu xác nhận tường không chịu lực.'], 2.4, head='GHI CHÚ')
    s.frame(); return s
if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'ra'; os.makedirs(out, exist_ok=True); S = [to1()]; n = 0
    for s in S:
        e = s.check(); n += len(e); print(s.code, 'xung đột chữ:', len(e), e[:5])
    to_pdf(S, out + '/ban-ve.pdf', 'Ví dụ cải tạo'); to_dxf(S, out + '/ban-ve.dxf')
    import pymupdf
    for s, p in zip(S, pymupdf.open(out + '/ban-ve.pdf')): p.get_pixmap(dpi=100).save('%s/%s.png' % (out, s.code))
    sys.exit(1 if n else 0)
