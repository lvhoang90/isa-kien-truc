# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Kiểm tra độc lập trên TỆP ĐẦU RA. python kiem_tra.py <thư mục> [khổ rộng mm] [khổ cao mm]"""
import glob, os, re, sys, pymupdf, ezdxf
from engine import DU_AN, CAP
d = sys.argv[1]; W, H = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else (841, 594); mm = 72 / 25.4; bad = []
def ok(t, c, i=''): print('ĐẠT ' if c else 'HỎNG', t, i); c or bad.append(t)
P = sorted(glob.glob(os.path.join(d, '*.pdf'))); X = sorted(glob.glob(os.path.join(d, '*.dxf'))); ok('có PDF và DXF', P and X, (len(P), len(X)))
for f in P:
    small = 99; ngoai = []; font = set(); thieu = []; kho = True; txt = ''; D = pymupdf.open(f)
    for n, p in enumerate(D, 1):
        t = p.get_text(); txt += t; kho &= abs(p.rect.width / mm - W) < .5 and abs(p.rect.height / mm - H) < .5
        if DU_AN['canh_bao'] not in t: thieu.append(n)
        font |= {(x[3], x[1]) for x in p.get_fonts(full=True)}
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                for s in l['spans']:
                    if s['text'].strip(): small = min(small, s['size'] / mm * CAP)
        ngoai += [(n, w[4]) for w in p.get_text('words') if not re.fullmatch('[A-Z]|[0-9]{1,2}', w[4]) and (w[0] < 20 * mm - 1 or w[2] > (W - 10) * mm + 1 or w[1] < 10 * mm - 1 or w[3] > (H - 10) * mm + 1)]
    b = os.path.basename(f); ok(b + ': khổ giấy', kho, len(D)); ok('  dòng cảnh báo mọi tờ', not thieu, thieu); ok('  chữ trong khung', not ngoai, ngoai[:5])
    ok('  chữ hoa nhỏ nhất từ 2 mm', small >= 1.99, round(small, 2)); ok('  phông đã nhúng', all(e != 'n/a' for _, e in font)); ok('  không gạch dài', not re.search('[\u2013\u2014]', txt)); ok('  không còn chỗ (điền ...)', '(điền' not in txt)
for f in X:
    D = ezdxf.readfile(f); a = D.audit(); ok(os.path.basename(f) + ': audit, đơn vị mm', not a.errors and D.header['$INSUNITS'] == 4, len(a.errors)); sai = []; n = 0
    for e in D.modelspace().query('DIMENSION'):
        n += 1; m = e.get_measurement(); t = e.dxf.text
        if isinstance(m, float) and re.fullmatch(r'\d+', t or '') and abs(float(t) - m) > 6: sai.append((round(m), t))
    ok('  số kích thước khớp độ dài đo', not sai, (n, sai[:5]))
    lech = [lo.name for lo in D.layouts if lo.name != 'Model' for v in lo.query('VIEWPORT') if v.dxf.id > 1 and abs(v.dxf.view_height / v.dxf.height - round(v.dxf.view_height / v.dxf.height)) > 1e-3]; ok('  tỷ lệ khung nhìn chẵn', not lech, lech)
any('demo' in p.get_text().lower() for f in P for p in pymupdf.open(f)) and print('LƯU Ý: bản vẽ còn thông tin DEMO, không dùng cho dự án thật.')
print('KẾT LUẬN:', 'SẠCH' if not bad else 'CÒN LỖI: ' + '; '.join(bad)); sys.exit(bool(bad))
