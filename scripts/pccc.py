# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Tự soát thiết kế theo quy định phòng cháy chữa cháy trước khi đưa đơn vị tư vấn.  python pccc.py <nhà.json> <thư mục ra>
Chỉ soát MỘT PHẦN quy chuẩn, theo số liệu người lập tự khai. Mỗi dòng kiểm ghi yêu cầu, số liệu của nhà, kết quả và điều khoản. Thiếu số liệu thì ghi THIẾU, không đoán. Mẫu tệp vào: vi_du/du_lieu_mau/pccc-mat-gio.json
Căn cứ tra ngày 01/01/2027, xem references/pccc-hoan-cong.md. Kết quả KHÔNG thay văn bản thẩm định hay biên bản nghiệm thu."""
import json, math, os, sys
Q6, Q10, N105 = 'QCVN 06:2022/BXD và Sửa đổi 1:2023', 'QCVN 10:2025/BCA', 'Nghị định 105/2025 (sửa bởi 347/2026)'
DAT, HONG, THIEU, NGOAI, XET = 'ĐẠT', 'KHÔNG ĐẠT', 'THIẾU SỐ LIỆU', 'KHÔNG ÁP DỤNG', 'CẦN XÉT'   # CẦN XÉT: quy chuẩn có ngoại lệ kèm điều kiện, người có chuyên môn quyết
# loại nhà: (nhóm nguy hiểm cháy, thẩm định PCCC: tầng, m2; báo cháy tự động: tầng, m2; chữa cháy tự động: cao PCCC m, m2; họng nước trong nhà: tầng, m2)
LOAI = {
 'van_phong': ('F4.3', (7, 3000), (5, 500), (25, 5000), (6, 1500)),
 'truong_cao_dang': ('F4.2', (5, 3000), (5, 1500), (25, None), (3, 600)),
 'truong_pho_thong': ('F4.1', (5, 3000), (5, 1500), (25, None), (3, 600)),
 'khach_san': ('F1.2', (7, 3000), (3, 700), (25, 5000), (5, 1500))}
# m2 sàn cho một người, QCVN 06 Bảng G.9
M2_NGUOI = dict(hoi_truong=1, sanh=3, hop=1.5, lop_hoc=1.5, phong_an=1.5, trien_lam=1.5, cua_hang=3, van_phong=6, bep=7, thu_vien=7, phong_ngu=8, kho=30)
BANG_4 = {'I': dict(cot=120, tuong_ngoai=30, san=60, tuong_thang=120, ban_thang=60), 'II': dict(cot=90, tuong_ngoai=15, san=45, tuong_thang=90, ban_thang=60),
          'III': dict(cot=45, tuong_ngoai=15, san=45, tuong_thang=60, ban_thang=45), 'IV': dict(cot=15, tuong_ngoai=15, san=15, tuong_thang=45, ban_thang=15)}
TEN_4 = dict(cot='Cột, tường chịu lực', tuong_ngoai='Tường ngoài không chịu lực', san='Sàn các tầng', tuong_thang='Tường buồng thang', ban_thang='Bản thang, chiếu thang')
NGUOI_M = {'I': 165, 'II': 165, 'III': 115, 'IV': 115, 'V': 80}; NGUOI_PHONG = {'I': 75, 'II': 75, 'III': 50, 'IV': 50, 'V': 40}   # G.2.1.1 và Bảng G.5 dòng 2, khối tích đến 5.000 m3
# Bảng G.2a theo mật độ người trên lối thoát: đến 2, đến 3, đến 4, đến 5, trên 5 người/m2. (cửa giữa hai lối ra), (cửa vào hành lang cụt)
_a = ((60, 50, 40, 35, 20), (30, 25, 20, 15, 10)); G2A = {'I': _a, 'II': _a, 'III': _a, 'IV': ((40, 35, 30, 25, 15), (20, 15, 15, 10, 7)), 'V': ((30, 25, 20, 15, 10), (15, 10, 10, 5, 5))}
# Bảng G.1, cửa phòng ngủ khách sạn tới lối ra: (ở giữa, hành lang cụt)
G1 = {('I', 'S0'): (40, 25), ('II', 'S0'): (40, 25), ('II', 'S1'): (30, 20), ('III', 'S0'): (30, 20), ('III', 'S1'): (25, 15), ('IV', 'S0'): (25, 15), ('IV', 'S1'): (20, 10), ('IV', 'S2'): (20, 10)}
# Bảng H.2: cao PCCC lớn nhất, m2 một tầng trong khoang cháy khi nhà cao 1, 2, 3, 4-5, 6-9, 10-16 tầng
H2 = {('I', 'S0'): (50, 6000, 5000, 5000, 5000, 5000, 2500), ('II', 'S0'): (50, 6000, 4000, 4000, 4000, 4000, 2200), ('II', 'S1'): (28, 5000, 3000, 3000, 2000, 1200, 0), ('III', 'S0'): (15, 3000, 2000, 2000, 1200, 0, 0), ('III', 'S1'): (12, 2000, 1400, 1200, 800, 0, 0),
      ('IV', 'S0'): (9, 2000, 1400, 0, 0, 0, 0), ('IV', 'S1'): (6, 2000, 1400, 0, 0, 0, 0), ('IV', 'S2'): (6, 1200, 800, 0, 0, 0, 0), ('IV', 'S3'): (6, 1200, 800, 0, 0, 0, 0), ('V', 'S1'): (6, 1200, 800, 0, 0, 0, 0), ('V', 'S2'): (6, 1200, 800, 0, 0, 0, 0), ('V', 'S3'): (6, 1200, 800, 0, 0, 0, 0)}
# Bảng 15: (tới m2, phần chu vi khi không có sprinkler, khi có)
B15 = ((2000, 1 / 6, 1 / 6), (4000, 1 / 4, 1 / 6), (8000, 1 / 2, 1 / 4), (16000, 3 / 4, 1 / 2), (32000, 1, 3 / 4), (9e9, 1, 1))
met = lambda v, n=1: 'chưa có' if v is None else so(v, n) + ' m'
so = lambda v, n=1: 'chưa có' if v is None else (('%.*f' % (n, v)).rstrip('0').rstrip('.') if isinstance(v, float) else str(v)).replace('.', ',')
nghin = lambda v: f'{round(v):,}'.replace(',', '.')
def so_nguoi(t):
    for k in t.get('khong_gian') or []:
        if k.get('loai') not in M2_NGUOI: raise SystemExit(f"Loại phòng '{k.get('loai')}' chưa có trong Bảng G.9 của bộ. Đang có: {', '.join(M2_NGUOI)}")
    if any(k.get('m2') is None for k in t.get('khong_gian') or []): return t.get('nguoi')
    return t['nguoi'] if t.get('nguoi') is not None else (sum(math.ceil(k['m2'] / M2_NGUOI[k['loai']]) for k in t['khong_gian']) if t.get('khong_gian') else None)
def soat(D):
    if not D.get('loai') or not D.get('tang'): raise SystemExit('Thiếu "loai" (loại nhà) hoặc "tang" (danh sách tầng).')
    rong_ = [k for k, v in [('tang', D['tang']), ('thang', D.get('thang') or [])] + [(q, t.get(q) or []) for t in D['tang'] if isinstance(t, dict) for q in ('loi_ra', 'giat_cap', 'khong_gian')] if not isinstance(v, list) or any(not isinstance(x, dict) for x in v)]
    if rong_: raise SystemExit('Có phần tử rỗng hoặc sai dạng trong: ' + ', '.join(sorted(set(rong_))) + '. Mỗi phần tử phải là một khối {...}.')
    R = []; L = LOAI.get(D['loai']); g = D.get; T = D['tang']; nt = len(T); m2_du = all(t.get('m2') is not None for t in T); tong = g('tong_san') or sum(t.get('m2') or 0 for t in T); cao = g('cao_pccc'); bac = g('bac_chiu_lua'); S_ = g('cap_nguy_hiem')
    if not L: raise SystemExit(f"Chưa có ngưỡng cho loại nhà '{D['loai']}'. Đang có: {', '.join(LOAI)}. Thêm vào bảng LOAI sau khi đọc quy chuẩn gốc.")
    f, TD, BC, CC, HN = L
    if bac is not None and bac not in BANG_4 and bac != 'V': raise SystemExit(f"bac_chiu_lua phải là I, II, III, IV hoặc V, đang là '{bac}'")
    if not T: raise SystemExit('Chưa khai tầng nào trong "tang".')
    def ghi(muc, nd, yc, tt, kq, cc): R.append(dict(muc=muc, noi_dung=nd, yeu_cau=yc, thuc_te=tt, ket_qua=kq, can_cu=cc))
    kt = lambda v, dk: THIEU if v is None else (DAT if dk(v) else HONG)
    co = lambda v: THIEU if v is None else (DAT if v else HONG); ct = lambda v: 'chưa có' if v is None else ('có' if v else 'không')
    nguong = lambda q, a, da: a >= q[0] or (q[1] is not None and tong >= q[1])
    if not m2_du: ghi('Phạm vi', 'Diện tích sàn từng tầng', 'khai đủ m2 mỗi tầng', 'còn tầng chưa có; các ngưỡng theo diện tích dưới đây có thể thấp hơn thật', THIEU, 'số liệu đầu vào')
    # 1. thủ tục
    if cao is not None and cao > 50: ghi('Phạm vi', 'Nhà cao PCCC trên 50 m', 'theo Phụ lục A.2: bậc I, khoang cháy theo chiều cao, cột R 150, quãng đường 20 m...', met(cao), XET, Q6 + ', Phụ lục A. Bảng này KHÔNG soát đủ cho nhà loại này')
    m = 'Thủ tục'; td = nguong(TD, nt, 0)
    ghi(m, 'Thuộc diện thẩm định thiết kế PCCC', f'từ {TD[0]} tầng hoặc từ {nghin(TD[1])} m2 sàn', f'{nt} tầng, {nghin(tong)} m2: ' + ('thuộc diện' if td else 'không thuộc diện, vẫn phải tuân thủ quy chuẩn và tự thẩm định'), (co(g('van_ban_tham_dinh')) if td else NGOAI), N105 + ', Phụ lục III (sàn tính theo nhà lớn nhất của dự án), Điều 6, 8, 9')
    # 2. thoát nạn
    m = 'Thoát nạn'; NG = [so_nguoi(t) for t in T]; spr = g('chua_chay_tu_dong')
    def mot_loi(t, n):   # 3.2.6.2: chỉ nhà thấp, sàn nhỏ, ít người mới được xét một lối, còn kèm điều kiện khác
        if cao is None or n is None or t.get('m2') is None: return THIEU
        q = (300, 20) if cao <= 15 else (200, 20) if cao <= 21 else (150, 15) if cao <= 25 else (0, 0)
        if f == 'F4.1' and cao <= 15 and not (t['m2'] <= q[0] and n <= q[1]):      # đoạn d: tiểu học đến 9 m, 300 m2; THCS, THPT đến 15 m, 500 m2
            if g('tieu_hoc') is None and cao <= 15 and t['m2'] <= 500: return THIEU
            q = ((300, 9e9) if cao <= 9 else q) if g('tieu_hoc') else (500, 9e9)
        return XET if bac != 'V' and t['m2'] <= q[0] and n <= q[1] else HONG
    for i, t in enumerate(T):
        n, ten, X = NG[i], f"Tầng {i + 1}", t.get('loi_ra')
        if X is None: ghi(m, f'{ten}: lối ra thoát nạn', 'vị trí, chiều rộng', 'chưa có', THIEU, Q6 + ', 3.2.6'); continue
        ghi(m, f'{ten}: số lối ra', 'từ 2 lối (trường hợp cho 1 lối: 3.2.6.2)', f"{len(X)} lối, {so(n)} người", DAT if len(X) >= 2 else mot_loi(t, n) if X else HONG, Q6 + ', 3.2.6.1 và 3.2.6.2')
        if not X: continue
        if len(X) >= 2 and (not t.get('duong_cheo') or any(None in (x.get('o') or [None]) or x.get('rong') is None for x in X)): ghi(m, f'{ten}: hai lối ra phân tán', 'theo đường chéo lớn nhất của mặt bằng', 'chưa đủ đường chéo, vị trí hoặc chiều rộng cửa', THIEU, Q6 + ', 3.2.8')
        elif len(X) >= 2:
            tam = max((math.dist(a['o'], b['o']), (a['rong'] + b['rong']) / 2) for a in X for b in X if a is not b); d_xa = sum(tam); gan_ = d_xa < 7; d = tam[0] - tam[1] if gan_ else tam[0]   # đo tim cửa, thiên an toàn; quy chuẩn đo hai cạnh xa nhất
            k = 3 if spr else 2; c = t['duong_cheo'] / k
            ghi(m, f'{ten}: hai lối ra phân tán', f"cách nhau từ {so(c)} m (1/{k} đường chéo {so(t['duong_cheo'])} m)", f'{so(d)} m giữa hai ' + ('cạnh gần nhất' if gan_ else 'tim cửa'), DAT if d >= c - 1e-6 else XET if not gan_ and d_xa >= c else HONG, Q6 + ', 3.2.8')
        ho = any(x.get('rong') is None for x in X); r = None if ho else min(x['rong'] for x in X); yc = THIEU if n is None else (1.2 if n > 50 else .8)
        ghi(m, f'{ten}: chiều rộng lối ra', f"từ {so(yc)} m ({'trên' if yc == 1.2 else 'đến'} 50 người)" if n is not None else 'theo số người', met(r, 2), THIEU if None in (n, r) else (DAT if r >= yc - 1e-6 else HONG), Q6 + ', 3.2.9')
        if len(X) >= 2 and (n is None or not bac or ho): ghi(m, f'{ten}: còn đủ sức thoát khi mất một lối', 'theo số người và bậc chịu lửa', 'chưa đủ số người, bậc chịu lửa hoặc chiều rộng cửa', THIEU, Q6 + ', 3.2.8, G.2.1.1 và Bảng G.5')
        elif len(X) >= 2:
            con = sum(x['rong'] for x in X) - max(x['rong'] for x in X); q1, q2 = NGUOI_M[bac] * con, NGUOI_PHONG[bac] * con
            ghi(m, f'{ten}: còn đủ sức thoát khi mất một lối', f'{n} người', f'qua {so(con, 2)} m còn lại: {int(q1)} người nếu ra từ hành lang, {int(q2)} người nếu cửa mở thẳng từ gian phòng', DAT if q2 >= n or (t.get('hanh_lang') and q1 >= n) else XET if q1 >= n else HONG, Q6 + ', 3.2.8, G.2.1.1 và Bảng G.5')
        a = [x.get('mo_ra') for x in X]; ghi(m, f'{ten}: cửa mở theo chiều thoát', 'mở từ trong ra ngoài', 'chưa có' if None in a else ('đúng' if all(a) else 'có cửa mở ngược'), THIEU if None in a else DAT if all(a) else XET if n is not None and n <= 15 else HONG, Q6 + ', 3.2.10 (phòng đến 15 người có ngoại lệ)')
        xa = t.get('xa_nhat'); cut = bool(t.get('cut')); ktra = t.get('cut') is not None
        if not bac: ghi(m, f'{ten}: quãng đường tới lối ra', 'theo bậc chịu lửa', met(xa), THIEU, Q6 + ', Bảng G.2a')
        else:
            H = G2A[bac][cut]; md = t.get('mat_do'); c_ = 1 if f in ('F4.1', 'F4.2') else 2 if f == 'F1.2' else None if md is None else 0 if md <= 2 else min(4, math.ceil(md) - 2)
            if c_ is None: yc, kq = f'không quá {H[4]} đến {H[0]} m tùy mật độ người trên lối thoát (chưa khai mật độ)', THIEU if xa is None or H[4] < xa <= H[0] else DAT if xa <= H[4] else HONG
            else: yc, kq = f'không quá {H[c_]} m' + (' (hành lang cụt)' if cut else ''), kt(xa, lambda v: v <= H[c_])
            ghi(m, f'{ten}: quãng đường tới lối ra', yc, met(xa) + (' (đo từ điểm xa nhất)' if xa else '') + ('' if ktra else '; chưa khai có hành lang cụt hay không'), kq if ktra or kq != DAT or (c_ is not None and xa <= G2A[bac][1][c_]) else THIEU, Q6 + ', Bảng G.2a')
        if f == 'F1.2' and i:
            q = G1.get((bac, S_)) or ((20, 10) if bac == 'V' else None); v = t.get('cua_phong_xa'); ghi(m, f'{ten}: cửa phòng ngủ tới lối ra', 'theo bậc chịu lửa và cấp nguy hiểm cháy kết cấu' if not q else f'không quá {q[cut]} m', met(v), THIEU if None in (q, v) else DAT if v <= q[cut] else HONG, Q6 + ', Bảng G.1')
        ghi(m, f'{ten}: cao thông thủy lối đi', 'từ 2,0 m, đo dưới mái nghiêng, dầm, ống', met(t.get('cao_loi'), 2), kt(t.get('cao_loi'), lambda v: v >= 2 - 1e-6), Q6 + ', 3.3.6')
        ng, w, hl = 15 if f == 'F1.2' else 50, t.get('rong_loi'), t.get('hanh_lang'); rong = None if hl is None or (hl and n is None) else hl and n > ng
        ghi(m, f'{ten}: rộng lối chính', f'từ 1,0 m; hành lang chung trên {ng} người: 1,2 m', met(w, 2) + {None: ' (chưa khai có hành lang chung hay không)', True: ' (có hành lang chung)', False: ' (không có hành lang chung)'}[hl], THIEU if w is None else HONG if w < 1 - 1e-6 else DAT if w >= 1.2 - 1e-6 or rong is False else THIEU if rong is None else HONG, Q6 + ', 3.3.6')
        ch = t.get('cua_hep'); yr = .8 if n is not None and n <= 50 else 1.2; ghi(m, f'{ten}: cửa hẹp nhất giữa các lối ra', f"từ {so(yr) if n is not None else '0,8 hoặc 1,2'} m", 'không phải qua cửa nào' if ch is False else met(ch, 2), DAT if ch is False else THIEU if None in (ch, n) else DAT if ch >= yr - 1e-6 else HONG, Q6 + ', 3.2.9')
        if t.get('giat_cap') is None: ghi(m, f'{ten}: giật cấp trên lối đi', 'không giật cấp dưới 45 cm', 'chưa khai (không có thì ghi [])', THIEU, Q6 + ', 3.3.7')
        for c in t.get('giat_cap') or []:
            h, b_, dd = c.get('chenh'), c.get('bac'), c.get('doc'); ok = (0 < dd <= 1 / 6 + 1e-6) if dd is not None else None if None in (h, b_, c.get('tay_vin')) else (b_ >= 3 and h >= .45 - 1e-6 and .05 <= h / b_ <= .22 + 1e-6 and bool(c['tay_vin']))
            ghi(m, f"{ten}: {c.get('ten', 'giật cấp')}", 'không giật cấp dưới 45 cm; từ 3 bậc, mỗi bậc cao 5 đến 22 cm, có tay vịn; hoặc dốc không quá 1:6', f"chênh {met(h, 2)}, " + (f'dốc 1:{so(1 / dd)}' if dd else f"{so(b_)} bậc, tay vịn: {ct(c.get('tay_vin'))}"), THIEU if ok is None else co(ok), Q6 + ', 3.3.7 và 3.4.2')
    # 3. thang bộ
    m = 'Thang bộ'; B = g('thang') or []; cua = max([x.get('rong') or 0 for t in T[1:] for x in (t.get('loi_ra') or [])] or [0]); nm = max([n for n in NG[1:] if n] or [0]); cua_du = all(t.get('loi_ra') and all(x.get('rong') is not None for x in t['loi_ra']) for t in T[1:]); B or ghi(m, 'Buồng thang', 'kích thước, loại', 'chưa có', THIEU, Q6 + ', 3.4')
    for b in B:
        c = b.get('ten', 'Thang'); thieu = None in NG[1:]; y = .7 if cao is not None and cao <= 15 and nt > 1 and not thieu and nm <= 15 else max(.9, cua, 1.2 if nm > 200 else 0); v = b.get('rong'); ghi(m, f'{c}: chiều rộng bản thang', f'từ {so(y)} m' + (', không nhỏ hơn cửa thoát trên thang' if y > .7 else ' (thang phục vụ đến 15 người mỗi tầng)'), met(v, 2), THIEU if v is None or (thieu and y <= v < 1.2) else HONG if v < y - 1e-6 else THIEU if y > .7 and not cua_du else DAT, Q6 + ', 3.4.1')
        ghi(m, f'{c}: bậc thang', 'mặt bậc từ 25 cm; cao bậc 5 đến 22 cm', f"{so(b.get('mat_bac'))} x {so(b.get('cao_bac'))} cm", THIEU if None in (b.get('mat_bac'), b.get('cao_bac')) else (DAT if b['mat_bac'] >= 25 and 5 <= b['cao_bac'] <= 22 else HONG), Q6 + ', 3.4.2')
        ghi(m, f'{c}: chiếu thang', 'không nhỏ hơn chiều rộng bản thang', met(b.get('chieu'), 2), THIEU if None in (b.get('chieu'), b.get('rong')) else (DAT if b['chieu'] >= b['rong'] - 1e-6 else HONG), Q6 + ', 3.4.3')
        ghi(m, f'{c}: ra thẳng ngoài nhà ở tầng 1', 'ra ngoài trực tiếp hoặc qua tiền sảnh ngăn cháy', 'qua tiền sảnh' if b.get('ra_ngoai') == 'tien_sanh' else ct(b.get('ra_ngoai')), XET if b.get('ra_ngoai') == 'tien_sanh' else co(b.get('ra_ngoai')), Q6 + ', 3.4.7 (chung một tiền sảnh thì chỉ một thang được ra qua tiền sảnh)')
    if B:
        v = [b.get('lay_sang') for b in B]; kin = [b for b in B if b.get('lay_sang') is False]; nt_ = [b.get('chieu_sang_nhan_tao') for b in kin]
        ghi(m, 'Chiếu sáng buồng thang', 'lỗ lấy sáng từ 1,2 m2 mỗi tầng trên tường ngoài; thang kín thì phải có chiếu sáng nhân tạo cấp điện liên tục từ hai nguồn độc lập', 'chưa có' if None in v else f'{len(kin)}/{len(v)} thang kín' + (', chiếu sáng nhân tạo: ' + ', '.join(ct(q) for q in nt_) if kin else ''), THIEU if None in v or (None in nt_ and False not in nt_) else HONG if False in nt_ else DAT, Q6 + ', 3.4.8')
    if cao is not None and cao > 28:
        k = [b.get('loai') for b in B]; ok = lambda x: x in ('N1', 'KHOANG_DEM_TANG_AP')
        ghi(m, 'Buồng thang không nhiễm khói', 'N1, hoặc khoang đệm và buồng thang cùng tăng áp, điện từ hai nguồn độc lập (cao PCCC trên 28 m)', ', '.join(str(x or 'chưa chọn') for x in k) or 'chưa có', THIEU if not k or None in k else HONG if any(x not in ('N1', 'N2', 'N3', 'KHOANG_DEM_TANG_AP') for x in k) or not any(ok(x) for x in k) else XET if 'KHOANG_DEM_TANG_AP' in k or any(not ok(x) for x in k) else DAT, Q6 + ', 3.4.13 và 2.4.3.3 (khoang đệm tăng áp phải cấp khí độc lập với buồng thang)')
    # 4. kết cấu, mặt ngoài
    m = 'Chịu lửa, cháy lan'; G = g('chiu_lua') or {}
    s = max(t.get('m2') or 0 for t in T); cot = 1 if nt == 1 else 2 if nt == 2 else 3 if nt == 3 else 4 if nt <= 5 else 5 if nt <= 9 else 6; h = H2.get((bac, S_)); thieu = ' và '.join(q for q, w in (('bậc chịu lửa', bac), ('cấp nguy hiểm cháy kết cấu S0 đến S3', S_)) if not w)
    if cao is not None and cao > 50 or nt > 16: pass
    elif not bac or not S_: ghi(m, 'Bậc chịu lửa hợp với chiều cao, số tầng', 'chọn bậc và cấp nguy hiểm cháy kết cấu rồi tra Bảng H.2', 'chưa chọn ' + thieu, THIEU, Q6 + ', 2.5.3.2 và Phụ lục H')
    elif not h: ghi(m, 'Bậc chịu lửa hợp với chiều cao, số tầng', 'có trong Bảng H.2', f'bậc {bac}, {S_}', HONG, Q6 + ', Bảng H.2')
    else:
        ghi(m, 'Bậc chịu lửa hợp với chiều cao, số tầng', f'bậc {bac}, {S_}: cao PCCC không quá {h[0]} m' + ('' if h[cot] else f', không được {nt} tầng'), f'{met(cao)}, {nt} tầng', HONG if not h[cot] else kt(cao, lambda v: v <= h[0]), Q6 + ', Bảng H.2')
        if h[cot]: g2 = bac in ('I', 'II') and S_ == 'S0'; ghi(m, 'Diện tích một tầng trong khoang cháy', f'không quá {nghin(h[cot])} m2' + (' (gấp đôi khi cả nhà có chữa cháy tự động)' if g2 else ''), f'{nghin(s)} m2', THIEU if not m2_du else DAT if s <= h[cot] * (2 if g2 and spr else 1) else THIEU if g2 and spr is None and s <= 2 * h[cot] else HONG, Q6 + ', Bảng H.2 và H.2.12.2')
    if f == 'F4.1':
        hs = g('hoc_sinh'); H6 = [(100, None, None, 3, 1), (270, 'III', 'S1', 3, 1), (350, 'III', 'S0', 7, 2), (350, 'II', 'S1', 7, 2), (600, 'II', 'S0', 11, 3), (9e9, 'I', 'S0', 19, 5)]; thu = ['V', 'IV', 'III', 'II', 'I']
        hop = [] if None in (hs, bac, S_, cao) else [(h_, k) for a, b_, c, h_, k in H6 if hs <= a and (b_ is None or thu.index(bac) >= thu.index(b_)) and (c is None or S_ <= c)]; th = g('tieu_hoc'); sl = len(g('thang') or [])
        q = THIEU if None in (hs, bac, S_, cao) else DAT if any(cao <= h_ and nt <= k for h_, k in hop) else HONG if not hop or cao > 25 or nt > 7 or th or sl == 1 else THIEU if th is None or not sl else XET
        ghi(m, 'Trường phổ thông: số học sinh, bậc chịu lửa, chiều cao', 'theo Bảng H.6; cao nhất 19 m, 5 tầng, bậc I, S0; riêng THCS, THPT có từ hai thang thoát nạn bảo đảm yêu cầu được lấy đến 25 m, 7 tầng', f"{so(hs)} học sinh, bậc {bac or 'chưa có'}, {S_ or 'chưa có cấp S'}, {met(cao)}, {nt} tầng; " + {None: 'chưa khai cấp học', True: 'tiểu học', False: 'THCS, THPT'}[th], q, Q6 + ', Bảng H.6 và chú thích')
    for k, v in (dict(BANG_4[bac], **({'cot': 45} if bac == 'IV' and nt == 2 else {})) if bac in BANG_4 else {}).items(): ghi(m, TEN_4[k], f'từ {v} phút', 'chưa có' if G.get(k) is None else f'{G[k]} phút', kt(G.get(k), lambda q, v=v: q >= v), Q6 + f', Bảng 4, bậc {bac}' + (' và chú thích 3 Bảng H.2' if bac == 'IV' and nt == 2 and k == 'cot' else ''))
    z = g('dai_ngan_chay'); z = z if isinstance(z, dict) else {}; L_ = z.get('loai'); cs = lambda *k: None in [z.get(q) for q in k]
    kq = NGOAI if nt <= 3 or (cao is not None and cao < 15) or spr else {'tuong_dac': lambda: THIEU if cs('cao') else HONG if z['cao'] < 1 else DAT, 'o_vang': lambda: THIEU if cs('vuon') else HONG if z['vuon'] < .6 else XET, 'kinh_phun': lambda: THIEU if cs('day_mm', 'cach_dau_phun', 'cach_kinh') else DAT if z['day_mm'] >= 6 and z['cach_dau_phun'] <= 2 and z['cach_kinh'] <= .5 else HONG}.get(L_, lambda: THIEU)()
    ghi(m, 'Đai ngăn cháy giữa các tầng', 'miễn khi đến 3 tầng, cao PCCC dưới 15 m hoặc cả nhà có chữa cháy tự động; còn lại: tường đặc cao từ 1,0 m; ô văng vươn từ 0,6 m; hoặc kính cường lực từ 6 mm có đầu phun cách nhau tới 2 m, cách kính tới 0,5 m', {'tuong_dac': f"tường đặc cao {met(z.get('cao'), 2)}", 'o_vang': f"ô văng vươn {met(z.get('vuon'), 2)}", 'kinh_phun': 'kính cường lực có đầu phun'}.get(L_, 'được miễn' if kq == NGOAI else 'chưa có'), kq, Q6 + ', 4.33')
    v = g('cach_ranh'); ghi(m, 'Khoảng cách tới ranh đất', 'trên 3 m: không đòi giới hạn chịu lửa riêng cho tường ngoài; đến 3 m: tường E 60 và hạn chế lỗ mở', met(v, 2), THIEU if v is None else DAT if v > 3 else XET, Q6 + ', E.3, Bảng E.3 và E.4b')
    # 5. xe và lực lượng chữa cháy
    m = 'Tiếp cận chữa cháy'; X = g('duong_xe') or {}
    ghi(m, 'Đường cho xe chữa cháy', 'rộng từ 3,5 m, thông thủy cao từ 4,5 m', f"rộng {met(X.get('rong'))}, cao {met(X.get('cao'))}", THIEU if None in (X.get('rong'), X.get('cao')) else (DAT if X['rong'] >= 3.5 and X['cao'] >= 4.5 else HONG), Q6 + ', 6.2.1')
    if cao is None: ghi(m, 'Chiều cao PCCC', 'từ mặt đường xe chữa cháy tới mép dưới cửa sổ tầng trên cùng', 'chưa có', THIEU, Q6 + ', 1.4.9')
    elif cao > 15:
        cv = g('chu_vi'); tc = g('san_thong_tang') or s; p = next(b if spr else a for q, a, b in B15 if tc <= q); dai = (max(15, cv * p) if p == 1 / 6 else cv * p) if cv else None; bd = X.get('bai_dai')
        ghi(m, 'Bãi đỗ xe chữa cháy', f'rộng từ 6 m, dài từ {met(dai)}', f"rộng {met(X.get('bai_rong'))}, dài {met(bd)}", THIEU if None in (dai, bd, X.get('bai_rong')) or not (m2_du or g('san_thong_tang')) else (DAT if bd >= dai - .05 and X['bai_rong'] >= 6 else HONG), Q6 + ', Bảng 14 và 15')
        n = math.ceil(dai / 20) if dai else None; ghi(m, 'Lối vào từ trên cao', f'mỗi tầng từ tầng 2: {so(n)} lối, mỗi lối từ 0,85 x 1,0 m, cách nhau tới 20 m', ct(g('loi_tren_cao')), THIEU if n is None or not (m2_du or g('san_thong_tang')) else co(g('loi_tren_cao')), Q6 + ', 6.3')
    hs_ = g('ham_sau')
    if g('tang_ham') and hs_ is None and not (cao or 0) > 28: ghi(m, 'Thang máy chữa cháy', 'phải có khi sàn hầm dưới cùng sâu trên 9 m', 'chưa có độ sâu hầm', THIEU, Q6 + ', 6.13')
    if (hs_ or 0) > 9 and not (cao or 0) > 28: ghi(m, 'Thang máy chữa cháy', 'hầm sâu trên 9 m: từ 1 thang cho mỗi khoang cháy', ct(g('thang_may_chua_chay')), co(g('thang_may_chua_chay')), Q6 + ', 6.13'); ghi(m, 'Ống khô có họng chờ DN65', 'hầm sâu trên 9 m', ct(g('ong_kho')), co(g('ong_kho')), Q10 + ', 2.4.4')
    if cao is not None and cao > 28:
        ghi(m, 'Thang máy chữa cháy', 'từ 1 thang cho mỗi khoang cháy', ct(g('thang_may_chua_chay')), co(g('thang_may_chua_chay')), Q6 + ', 6.13'); ghi(m, 'Ống khô có họng chờ DN65', 'ở sảnh thang máy chữa cháy hoặc khoang đệm', ct(g('ong_kho')), co(g('ong_kho')), Q10 + ', 2.4.4')
        ghi(m, 'Thoát khói hành lang, sảnh', 'phải có khi cao PCCC trên 28 m, tự nhiên hoặc cơ khí', ct(g('thoat_khoi')), co(g('thoat_khoi')), Q6 + ', D.2.a')
        if g('thong_tang') is not False: ghi(m, 'Thoát khói sảnh thông tầng', 'phải có khi nhà có sảnh thông tầng', {None: 'chưa khai có sảnh thông tầng hay không', True: 'có sảnh thông tầng; thoát khói: ' + ct(g('thoat_khoi_thong_tang'))}[g('thong_tang')], co(g('thoat_khoi_thong_tang')) if g('thong_tang') else THIEU, Q6 + ', D.2.e')
    elif nt >= 2: ghi(m, 'Thoát khói hành lang dài trên 15 m không thông gió tự nhiên', 'phải có; miễn cho trường, văn phòng đến 6 tầng có báo cháy khói hoặc chữa cháy tự động', ct(g('thoat_khoi')), DAT if g('thoat_khoi') else XET if g('thoat_khoi') is False else THIEU, Q6 + ', D.2.c')
    # 6. phương tiện
    m = 'Hệ thống PCCC'
    def he(ten, can, v, y, cc, ngoai='chưa tới ngưỡng bắt buộc'): ghi(m, ten, y if can else y + ' (chưa tới ngưỡng)', ct(v) if can else ngoai, co(v) if can else NGOAI, cc)
    he('Báo cháy tự động', nguong(BC, nt, 0), g('bao_chay_tu_dong'), f'từ {BC[0]} tầng hoặc từ {nghin(BC[1])} m2', Q10 + ', Phụ lục A', 'chưa tới ngưỡng; dưới mức này quy chuẩn chỉ cho thay bằng thiết bị báo cháy độc lập, tra Phụ lục A')
    y = f'cao PCCC từ {CC[0]} m' + (f' hoặc từ {nghin(CC[1])} m2' if CC[1] else '')
    if cao is None and not (CC[1] and tong >= CC[1]): ghi(m, 'Chữa cháy tự động', y, 'chưa có cao PCCC', THIEU, Q10 + ', Phụ lục A')
    else: he('Chữa cháy tự động', (cao or 0) >= CC[0] or bool(CC[1] and tong >= CC[1]), spr, y, Q10 + ', Phụ lục A')
    he('Họng nước chữa cháy trong nhà', nguong(HN, nt, 0), g('hong_nuoc'), f'từ {HN[0]} tầng hoặc từ {nghin(HN[1])} m2', Q10 + ', Phụ lục B')
    he('Loa hướng dẫn thoát nạn', nt > 10 or (g('tang_ham') or 0) >= 2, g('loa'), 'trên 10 tầng hoặc từ 2 tầng hầm', Q10 + ', Phụ lục G')
    for k, t, cc in (('chieu_sang_su_co', 'Chiếu sáng sự cố, chỉ dẫn thoát nạn', '2.2 và TCVN 13456'), ('binh_chua_chay', 'Bình chữa cháy mọi khu vực', '2.6 và TCVN 7435-1'), ('dung_cu_pha_do', 'Bộ dụng cụ phá dỡ', 'Phụ lục E')): he(t, True, g(k), 'phải có', Q10 + ', ' + cc)
    if f == 'F1.2': he('Mặt nạ lọc độc', nt >= 3, g('mat_na'), 'từ 3 tầng, 1 chiếc mỗi người', Q10 + ', Phụ lục F')
    return R
CHUA_SOAT = 'Chưa soát trong bảng này: số lối ra của từng gian phòng (3.2.5), thang và lối thoát tầng hầm, vật liệu hoàn thiện, ngăn cháy gian kỹ thuật, khán phòng, thoát khói theo D.2.b, d, f, g, h, cấp nước ngoài nhà, nhà cao PCCC trên 50 m.'
def tong_ket(R): return {k: sum(r['ket_qua'] == k for r in R) for k in (DAT, HONG, XET, THIEU, NGOAI)}
MAU = {DAT: (.05, .42, .2), HONG: (.75, .05, .05), THIEU: (.62, .38, 0), XET: (.15, .3, .6), NGOAI: (.4, .4, .4)}
def xuat(D, R, ra):
    import csv
    from engine import Sheet, to_pdf, wrap, sw
    os.makedirs(ra, exist_ok=True); K = tong_ket(R); c = ['muc', 'noi_dung', 'yeu_cau', 'thuc_te', 'ket_qua', 'can_cu']; dau = ['Nhóm', 'Nội dung', 'Yêu cầu', 'Số liệu của nhà', 'Kết quả', 'Căn cứ']
    with open(ra + '/soat-pccc.csv', 'w', encoding='utf-8-sig', newline='') as f: w = csv.writer(f); w.writerow(dau); w.writerows([r[k] for k in c] for r in R)
    json.dump(dict(ten=D['ten'], tong_ket=K, dong=R), open(ra + '/soat-pccc.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    cw = [34, 62, 92, 66, 30, 96]; S = []; h = 2.0; i = 0; BQ = 'Lập bằng bộ kỹ năng ISA Kiến Trúc, Lương Việt Hoàng, Viện ISA (CC BY 4.0).'
    while i < len(R):
        s = Sheet('PC-%02d' % (len(S) + 1), 'Soát PCCC', 420, 297); s.L = (20, 10, 410, 287); p = s.paper; s.khung_giay(); y = 279
        if not S:
            p.text(25, y, 'BẢNG TỰ SOÁT MỘT SỐ YÊU CẦU PHÒNG CHÁY CHỮA CHÁY', 4.2, a='l', f='B'); p.text(25, y - 9, D['ten'], 3, a='l'); p.text(25, y - 17, f'Đạt {K[DAT]}.  Không đạt {K[HONG]}.  Cần xét {K[XET]}.  Thiếu số liệu {K[THIEU]}.  Không áp dụng {K[NGOAI]}.', 3, a='l', f='B')
            y = s.para(25, y - 23, 378, '"Đạt" nghĩa là số liệu người lập tự khai khớp yêu cầu ở dòng đó, không phải kết quả thẩm định. Bảng không thay văn bản thẩm định, biên bản nghiệm thu hay chữ ký của tổ chức, cá nhân đủ điều kiện hành nghề. Mở lại văn bản gốc và kiểm hiệu lực tại ngày làm. ' + CHUA_SOAT, 2.2, f='I') - 3
        d = [dau]; k0 = i; con = y - 20
        while i < len(R):
            r = R[i]; H = max(len(wrap(r[k], h, cw[j] - 2.4, 'R')) for j, k in enumerate(c)) * h * 1.65 + 1.5
            if con - H < 79: break
            con -= H; d.append([r[k] if k != 'ket_qua' else ' ' for k in c]); i += 1
        y1 = s.table(25, y, cw, d, h=h); yy = y - (h * 1.65 + 1.5)
        for r in R[k0:i]:
            H = max(len(wrap(r[k], h, cw[j] - 2.4, 'R')) for j, k in enumerate(c)) * h * 1.65 + 1.5; p.text(25 + sum(cw[:4]) + cw[4] / 2, yy - H / 2, r['ket_qua'], 2.0, f='B', col=MAU[r['ket_qua']]); yy -= H
        S.append(s)
    for n, s in enumerate(S): s.khung_ten('PCCC', f'{n + 1}/{len(S)}', '-', 'TỰ SOÁT, KHÔNG DÙNG ĐỂ TRÌNH', D['ten'], 'BẢNG TỰ SOÁT MỘT SỐ YÊU CẦU PCCC', **(D.get('khung_ten') or {})); s.para(25, 34, 200, ['Không phải kết quả thẩm định. Chỉ kiểm một phần quy chuẩn.', BQ], 2, f='I')
    e = [q for s in S for q in s.check()]; to_pdf(S, ra + '/soat-pccc.pdf', 'Bảng tự soát PCCC - ' + D['ten']); return K, e
if __name__ == '__main__':
    D = json.load(open(sys.argv[1], encoding='utf8')); R = soat(D); K, e = xuat(D, R, sys.argv[2] if len(sys.argv) > 2 else 'ra_pccc')
    for r in R: r['ket_qua'] in (HONG, XET, THIEU) and print(f"{r['ket_qua']:14}{r['noi_dung']}: {r['thuc_te']} / cần {r['yeu_cau']} [{r['can_cu']}]")
    print('TỔNG:', ', '.join(f'{k} {v}' for k, v in K.items())); print('xung đột chữ:', len(e), e[:3]); print('ĐÃ XUẤT BẢNG SOÁT. ' + CHUA_SOAT); e and sys.exit(2)
