"""Tờ A1 demo: mặt đứng, mặt cắt, mặt bằng điển hình, mặt bằng khối đế. Đọc từ mo_hinh.py (GIẢ ĐỊNH)."""
import chung, math, os, engine, mo_hinh as M
from engine import *
from shapely.ops import unary_union as U
import json; engine.KHUNG_TEN.update({**json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'du_lieu_mau', 'khung-ten-demo.json'), encoding='utf8')), 'ngay': ''})      # đơn vị, người ký giả lập
engine.DU_AN.update(ten='CÔNG TRÌNH MẪU: LOTUS TWIN TOWER, 45 TẦNG\nSỐ LIỆU GIẢ ĐỊNH, KHÔNG PHẢI CÔNG TRÌNH THẬT', ngay='12/2026')
vn = lambda v, k=1: f'{v:,.{k}f}'.translate(str.maketrans(',.', '.,')); Z = M.CAO; L, W = M.L, M.W; D = M.DE; XANH = (.78, .92, .96)
s = Sheet('KT-01', 'MẶT ĐỨNG, MẶT CẮT, MẶT BẰNG', setname='BẢN VẼ KIẾN TRÚC SƠ BỘ', scale='1:600, 1:250, 1:750'); s.no = '01/01'
def nen(v, a, b): v.line([(a, 0), (b, 0)], 'TUONG', lw=.7)
def cot_cao(v, x, side):
    for f in (0, 3, 5, 6, 25, 44, 45): v.level(x, Z[f], Z[f], side=side, h=1.9)
def dung(v, ben=False):
    a0, a1 = (D[1], D[3]) if ben else (D[0], D[2]); w = W if ben else L; r, f = v.rect, v.frect
    f(a0, 0, a1, Z[5], .93); r(a0, 0, a1, Z[5], 'TUONG'); n = round((a1 - a0) / 4200)
    for k in range(5): f(a0 - 500, Z[k + 1] - 700, a1 + 500, Z[k + 1], 1); r(a0 - 500, Z[k + 1] - 700, a1 + 500, Z[k + 1])
    [v.line([(a0 + (a1 - a0) * k / n, Z[i]), (a0 + (a1 - a0) * k / n, Z[i + 1] - 700)], 'NET-MANH') for k in range(1, n) for i in range(5)]
    for it, o in enumerate([0] if ben else M.THAP):
        X = lambda i: o + (0 if ben else M.lech(it, Z[i])); nk = 12 if ben else 22; VUON_ = .97
        for i in range(5, 45):
            x = X(i); x1 = X(i + 1); gv = i in M.VUON; f(min(x, x1), Z[i], max(x, x1) + w, Z[i + 1], VUON_ if gv else .86)
            if gv: [v.circ(x + w * (k + .5) / (6 if ben else 11), Z[i] + 1500, 1100, 'CAY-XANH') for k in range(6 if ben else 11)]
            else: [v.line([(x + w * k / nk, Z[i]), (x1 + w * k / nk, Z[i + 1])], 'NET-MANH') for k in range(1, nk)]
            [v.line([(x + u, Z[i]), (x1 + u, Z[i + 1])], 'TUONG') for u in (0, w)]
        for i in range(6, 46):
            p_ = [X(i) + p[1 if ben else 0] for p in M.vien(i + it * 9)]; f(min(p_), Z[i] - 260, max(p_), Z[i], 1); r(min(p_), Z[i] - 260, max(p_), Z[i], 'CUA')
        T = Z[45]; x0 = X(45); g = (lambda x: x0 + x) if it == 0 else (lambda x: x0 + w - x)
        if ben: [v.line([(W - k * 780, T), (W - k * 780, T + 2500 + 17500 * max(1 - k / 31, 0) ** 1.6)], 'CUA') for k in range(32)]
        else: [v.line([(g(k * 1100), T), (g(k * 1100) - 2600 * (1 - k / 43) * (1 if it == 0 else -1), T + 2500 + 17500 * max(1 - k / 43, 0) ** 1.6)], 'CUA') for k in range(43)]
        if not ben: a, c_ = sorted((g(15000), g(31000))); f(a, T, c_, T + 3600, .8); r(a, T, c_, T + 3600)
        if not ben and it == 1: c_ = x0 + 23100; v.fill(__import__('shapely').geometry.Polygon([(c_ - 9200, T + 5000), (c_ + 9200, T + 5000), (c_, T + 11200)]), .97); v.line([(c_ - 9200, T + 5000), (c_ + 9200, T + 5000), (c_, T + 11200), (c_ - 9200, T + 5000)], 'TUONG'); [v.line([(c_ + u, T), (c_ + u, T + 5000)], 'CUA') for u in (-7600, -3000, 3000, 7600)]
    if not ben:
        c = M.CAU; e_ = -M.lech(0, Z[c[0]]); xa, xb = L - e_, M.THAP[1] + e_; f(xa, Z[c[0]] - 700, xb, Z[c[1]] + 400, 1); r(xa, Z[c[0]] - 700, xb, Z[c[1]] + 400, 'TUONG'); [v.line([(x, Z[c[0]]), (x, Z[c[1]])], 'NET-MANH') for x in range(int(xa) + 1900, int(xb), 1900)]; v.line([(xa, Z[26]), (xb, Z[26])], 'CUA')
        e_ = M.lech(0, Z[45]); xa, xb = L + e_, M.THAP[1] - e_; f(xa, Z[45] - 500, xb, Z[45], 1); r(xa, Z[45] - 500, xb, Z[45] + 1350, 'TUONG'); T = Z[45] + 6200 + 6900; [v.fill(__import__('shapely').geometry.Polygon([(55600 + p[0] * 10900, T + (p[1] + .16) * 10900) for p in g_.exterior.coords]), .3) for g_ in __import__('logo').logo()]; v.text(55600, Z[45] + 9000, 'LOTUS', 2.6, f='B'); v.text(55600, Z[45] + 6600, 'TWIN TOWER', 1.8, f='B')
    nen(v, a0 - 5000, a1 + 5000)
v = s.view(600, 97, 140); v2 = s.view(600, 366, 140)
dung(v); v.title(55100, -8500, 'MẶT ĐỨNG HƯỚNG SÔNG'); cot_cao(v, -30000, 'l')
dung(v2, True); v2.title(12600, -8500, 'MẶT ĐỨNG BÊN')
v = s.view(600, 478, 140)
def cat(v):
    K = 'KET-CAU-CAT'; h = {5: 700}
    for k in range(4): a = -3600 * (k + 1); v.frect(D[1], a - 300, D[3], a, 0, K)
    v.frect(D[1] - 600, -14400, D[1], 0, 0, K); v.frect(D[3], -14400, D[3] + 600, 0, 0, K); v.frect(D[1] - 1500, -17200, D[3] + 1500, -14700, 0, K)
    for i in range(6): v.frect(D[1], Z[i] - 300, D[3], Z[i], 0, K)
    [v.frect(y - 60, Z[0], y + 60, Z[5], 0, K) for y in (D[1], D[3])]
    for i in range(6, 46): q = [p[1] for p in M.vien(i)]; v.frect(min(q), Z[i] - 260, max(q), Z[i], 0, K)
    for y in (9000, 10800, 14400, 16200): v.frect(y - 150, -14400, y + 150, Z[45], 0, K)
    v.frect(10800, Z[45] + 4700, 14400, Z[45] + 5000, 0, K); [v.frect(y - 150, Z[45], y + 150, Z[45] + 5000, 0, K) for y in (10800, 14400)]
    v.frect(-11000, Z[5] - 1500, -5000, Z[5], XANH); v.rect(-11000, Z[5] - 1500, -5000, Z[5], 'CUA')
    [v.line([(y, Z[45]), (y, Z[45] + h_)], 'CUA') for y, h_ in ((0, 1350), (W, 20000))]; nen(v, D[1] - 4500, D[1] - 600); nen(v, D[3] + 600, D[3] + 4000)
    for a, b, t in ((0, 3, 'THƯƠNG MẠI'), (3, 5, 'VĂN PHÒNG'), (5, 6, 'TIỆN ÍCH, HỒ BƠI'), (6, 44, 'CĂN HỘ, VƯỜN'), (44, 45, 'SẢNH NGẮM CẢNH')):
        x = D[3] + 5000; y0, y1 = Z[a], Z[b]; v.line([(x - 800, y0), (x + 800, y0)], 'KICH-THUOC'); v.line([(x, y0), (x, y1)], 'KICH-THUOC'); v.line([(x - 800, y1), (x + 800, y1)], 'KICH-THUOC'); v.text(x + 1800, (y0 + y1) / 2, t, 2.2, a='l')
    x = D[3] + 5000; v.line([(x, -14400), (x, 0)], 'KICH-THUOC'); v.line([(x - 800, -14400), (x + 800, -14400)], 'KICH-THUOC'); v.text(x + 1800, -7200, '4 TẦNG HẦM', 2.2, a='l')
cat(v); v.title(12600, -21500, 'MẶT CẮT NGANG THÁP')
v = s.view(250, 608, 438)
def dien_hinh(v):
    t = M.TANG[0]; g = M.khoi_tuong(t).difference(U([M.lo(c) for c in t.cua])); q = M.vien(20); v.line(q + q[:1], 'NET-THAY')
    for d in t.do: v.outline(M.hinh_do(d), 'THIET-BI')
    v.fill(g, 0); v.outline(g, 'TUONG', lw=.1)
    for x, y in M.COT:
        if not (9000 < x < 37200 and 9000 < y < 16200): v.frect(x - 300, y - 300, x + 300, y + 300, 0, 'COT')
    for c in t.cua:
        if c.loai == 'S': Q = (lambda a, d: (a, c.c + d)) if c.huong == 'h' else (lambda a, d: (c.c + d, a)); [v.line([Q(c.a, d), Q(c.b, d)], 'CUA') for d in (-100, 100)]
        if c.quet(): v.outline(c.quet(), 'CUA', lw=.08)
    for p in t.phong:
        if p.ten == 'TM': x0, y0, x1, y1 = p.r; v.line([(x0, y0), (x1, y1)], 'THIET-BI'); v.line([(x0, y1), (x1, y0)], 'THIET-BI')
        if p.ten.startswith('Thang'): x0, y0, x1, y1 = p.r; [v.line([(x0 + 1100 + k * 273, y0), (x0 + 1100 + k * 273, y1)], 'THANG') for k in range(12)]
    for x, n in ((6350, 'A'), (14480, 'B'), (L - 14480, 'B'), (L - 6350, 'A')):
        for y in (4130, W - 4130): v.text(x, y, 'CĂN ' + n, 2.2, f='B', mask=True)
    v.chain(M.TX, -2600, -5, 'x', gap=6.5); v.chain(M.TY, -2600, -5, 'y', gap=6.5)
dien_hinh(v); v.title(23100, -2600 - 21 * 250, 'MẶT BẰNG TẦNG CĂN HỘ, MỖI THÁP')
v = s.view(750, 618, 290)
def de(v):
    p = box(*D).buffer(-7000, join_style=2).buffer(7000, quad_segs=10); v.fill(p, .95); v.outline(p, 'NHA'); x0, y0, x1, y1 = M.HO_BOI; v.frect(x0, y0, x1, y1, XANH); v.rect(x0, y0, x1, y1); [(v.frect(o, 0, o + L, W, .8), v.rect(o, 0, o + L, W, 'TUONG'), v.text(o + 23100, 12600, t, 2.2, f='B')) for o, t in zip(M.THAP, ('THÁP 1', 'THÁP 2'))]; [v.line([(L, y), (M.THAP[1], y)], 'NET-THAY') for y in M.CAU[2:]]
    v.rect(-17500, 10000, -6000, 30000); v.line([(-17500, 20000), (-6000, 20000)], 'NET-THAY'); [v.circ(x, y, 1700, 'CAY-XANH') for x in (51000, 59000, 116000, 121500, 127000) for y in (3500, 21000, 26000, 31500)]; v.rect(-19500, -4000, -6000, 6000); v.text(-12750, 1000, 'BBQ', 2.0, f='B')
    v.text(55000, -8000, 'HỒ BƠI', 2.1); v.text(55100, 12600, 'CẦU', 1.9); v.mtext(-11750, 15000, 'SÂN\nTHỂ THAO', 2.0, mask=True)
    v.dim((D[0], D[1]), (D[2], D[1]), -6, 1.9); v.dim((D[2], D[1]), (D[2], D[3]), -6, 1.9)
de(v); v.title(55100, D[1] - 14 * 750, 'MẶT BẰNG MÁI KHỐI ĐẾ, TẦNG TIỆN ÍCH')
rows = [['Hạng mục', 'Trị số'], ['Số tháp, số tầng nổi mỗi tháp', '2 x 45'], ['Chiều cao đến mái', vn(Z[45] / 1000) + ' m'], ['Diện tích khối đế, một tầng', vn(M.DT_DE, 0) + ' m2'], ['Diện tích một tháp, một tầng', vn(M.DT_THAP, 0) + ' m2'], ['Tổng sàn nổi, gồm tầng vườn, chưa kể ban công', vn(M.DT_SAN, 0) + ' m2'], ['Tầng vườn trên không, mỗi tháp', '10, 16, 22'], ['Số căn hộ (2 tháp x 8 căn x 35 tầng)', '560']]
s.table(622, 205, [105, 60], rows, h=2.5, al=['l', 'r'], title='THÔNG SỐ CHÍNH')
s.para(622, 128, 190, ['Công trình giả định, dùng để giới thiệu bộ kỹ năng. Kết cấu, PCCC, thang máy, cầu nối và mành LED chưa tính toán.'], 2.3, head='GHI CHÚ')
s.frame(); e = s.check(); print(len(e), e[:20]); to_pdf([s], '../ra/a1.pdf', 'Demo'); to_dxf([s], '../ra/a1.dxf')
import pymupdf; pymupdf.open('../ra/a1.pdf')[0].get_pixmap(dpi=130).save('../ra/a1.png')
