# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Tính sơ bộ hệ thống cơ điện (M&E) cho nhà văn phòng: tải lạnh, gió tươi, cấp thoát nước, chữa cháy, phụ tải điện, cáp, sụt áp.
Mức thiết kế cơ sở, để kỹ sư M&E có chứng chỉ kiểm và ký. Căn cứ từng trị số: references/co-dien.md. Trị số trong GD là giả định của người lập, sửa được bằng khóa "gia_dinh" trong tệp vào."""
import math
GD = {   # giả định thiết kế, KHÔNG phải trị số quy chuẩn; đổi trong tệp vào
 'U_mai': .5, 'chenh_mai': 28, 'U_kinh': 2.8, 'SHGC': .28, 'U_dac': 1.2, 'hap_thu': .5, 'khuech_tan': 110, 'tb_wm2': 12, 'nguoi_hien': 75, 'nguoi_an': 55, 'du_phong_lanh': 1.1, 'he_so_anh_sang': {'mo': .7, 'phong': .6, 'bao_tri': .8}, 'den_lm': 4000, 'den_w': 32,
 'cos': .85, 'bom_hs': .6, 'quat_hs': .55, 'thang_may_kw': 11, 'bep_kw': 3, 'quat_dan_lanh_w': 90, 'ap_quat_tuoi': 250, 'ap_tang_ap': 500, 'nhiet_cap': 40, 'nhom_cap': 4, 'uk': .04, 'ro_cua': .08, 'am_trong': .6, 'cach_tram': 12}
# ---- căn cứ (văn bản, điều): chi tiết trong references/co-dien.md
GIO_TUOI = {'mo': 25, 'hop': 30, 'hoi_thao': 30, 'bep': 25, 'phong_rieng': 25}      # m3/h.người, TCVN 5687:2024 Bảng E.1
LPD = {'mo': 11, 'hop': 11, 'phong_rieng': 11, 'bep': 11, 'hoi_thao': 15}             # W/m2 tối đa, QCVN 04-3:2026 Bảng 7
LUX = {'mo': 500, 'hop': 500, 'phong_rieng': 500, 'hoi_thao': 300, 'bep': 300, 'sanh': 300, 'wc': 150, 'thang': 150, 'dem': 100}
NGOAI = dict(t=36.0, rh=.499, i=84.50); TRONG_T = 26.                                  # TP.HCM cấp II 200 h, TCVN 5687:2024 Bảng B.1, A.2
SHGC_BN = {'bac': {20: .90, 30: .64, 40: .50, 50: .40, 60: .33, 70: .27, 80: .23, 90: .20, 100: .17}, 'nam': {20: .90, 30: .70, 40: .56, 50: .45, 60: .39, 70: .33, 80: .28, 90: .25, 100: .22}}
SHGC_TRAN = {20: .80, 30: .58, 40: .46, 50: .38, 60: .32, 70: .27, 80: .23, 90: .20, 100: .17}   # hướng khác Bắc, Nam: QCVN 04-3:2026 Bảng 1
CAP = {2.5: 32, 4: 42, 6: 54, 10: 75, 16: 100, 25: 127, 35: 158, 50: 192, 70: 246, 95: 298, 120: 346, 150: 399, 185: 456, 240: 538, 300: 621}      # A, Cu/XLPE 3 lõi mang tải, phương pháp E, 30 °C
K_SUT = {2.5: 13.1, 4: 8.15, 6: 5.44, 10: 3.23, 16: 2.05, 25: 1.30, 35: 1.00, 50: .75, 70: .56, 95: .42, 120: .34, 150: .29, 185: .25, 240: .21, 300: .18}      # V/A.km, ba pha; từ 16 mm2: TCVN 9207 Bảng 11; cỡ nhỏ: suy từ điện trở
HS_NHIET = {30: 1, 35: .96, 40: .91, 45: .87, 50: .82}; HS_NHOM = {1: 1, 2: .88, 3: .82, 4: .77, 5: .75, 6: .73, 7: .73, 8: .72, 9: .72}
CB = [16, 20, 25, 32, 40, 50, 63, 80, 100, 125, 160, 200, 250, 320, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3200, 4000]; MBA = [160, 250, 320, 400, 560, 630, 750, 800, 1000, 1250, 1600, 2000]; MPD = [60, 80, 100, 125, 150, 200, 250, 300, 350, 400, 500, 630, 800]; DONG_CO = [.37, .55, .75, 1.1, 1.5, 2.2, 3, 4, 5.5, 7.5, 11, 15, 18.5, 22, 30, 37, 45, 55, 75, 90, 110, 132]
ONG = [20, 25, 32, 40, 50, 65, 80, 100, 125, 150, 200]
TEN_DAY = {id(CB): 'áp tô mát, A', id(MBA): 'máy biến áp, kVA', id(MPD): 'máy phát, kVA', id(DONG_CO): 'động cơ, kW', id(ONG): 'ống, mm'}
def tron(v, L):
    a = next((a for a in L if a >= v - 1e-9), None)
    if a is None: raise SystemExit(f'NHÀ QUÁ LỚN SO VỚI BỘ NÀY: cần {v:.0f} nhưng dãy {TEN_DAY.get(id(L), "thiết bị")} chỉ tới {L[-1]}. Phải chia nhiều trạm, nhiều tổ máy: giao kỹ sư M&E thiết kế.')
    return a
def entanpi(t, rh): p = .6105 * math.exp(17.27 * t / (t + 237.3)) * rh; x = .622 * p / (101.3 - p); return 1.006 * t + x * (2501 + 1.86 * t)
def dt(dg): return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(dg, dg[1:] + dg[:1]))) / 2
def chon_cap(ib, L, gd, nho=2.5, sut_tran=2.5):
    """Cáp nhỏ nhất thỏa IB <= In <= Iz và sụt áp. Trả về (In, mm2, Iz, sụt %)."""
    In = tron(ib * 1.05, CB); k = HS_NHIET[gd['nhiet_cap']] * HS_NHOM[gd['nhom_cap']]
    for n in (1, 2, 3, 4):
        for s in CAP:
            if s < nho or n > 1 and s < 95: continue
            iz = CAP[s] * k * n; du = K_SUT[s] * ib / n * L / 1000 / 400 * 100
            if iz >= In and du <= sut_tran: return dict(In=In, mm2=s, so=n, Iz=round(iz), sut=round(du, 2))
    return dict(In=In, mm2=None, so=None, Iz=None, sut=None)
def vung(t):
    """Danh sách (kiểu, tên, m2, số người tính gió)."""
    san = t['san'] if isinstance(t['san'][0][0], (list, tuple)) else [t['san']]; A = sum(dt(s) for s in san); loi = sum((h[2] - h[0]) * (h[3] - h[1]) for h in (q['h'] for q in t['loi'])); P = [(p['kieu'], p['ten'], dt(p['dg']), p.get('cho') or 0) for p in t['phong']]; mo = max(0, A - loi - sum(p[2] for p in P)); n = max(0, t['nguoi'] - sum(p[3] for p in P))
    return [('mo', 'Không gian mở', mo, n)] + P, A
def lanh(D, t, gd):
    V, A = vung(t); v = t['vo']; ie = NGOAI['i'] - entanpi(TRONG_T, gd['am_trong']); dT = NGOAI['t'] - TRONG_T; G = sum(max(n, 1) * GIO_TUOI[k] for k, _, _, n in V); cl = sum(a * min(LPD[k], LUX[k] / (gd['den_lm'] / gd['den_w'] * gd['he_so_anh_sang']['mo' if k == 'mo' else 'phong'] * gd['he_so_anh_sang']['bao_tri'])) for k, _, a, n in V); tb = gd['tb_wm2'] * sum(a for k, _, a, _ in V if k not in ('hoi_thao',)); ng = t['nguoi'] * (gd['nguoi_hien'] + gd['nguoi_an']); gio = G * 1.2 * ie / 3.6
    nen = gd['U_kinh'] * v['kinh'] * dT + gd['U_dac'] * v['dac'] * dT + gd['U_mai'] * (v.get('mai') or 0) * gd['chenh_mai'] + gd['khuech_tan'] * v['kinh'] * gd['SHGC'] * .5; Q = []
    for i, _ in enumerate(v['thang']):
        for j, g in enumerate(v['gio']): Q.append((v['nang_kinh'][i][j] * gd['SHGC'] + v['nang_dac'][i][j] * gd['hap_thu'] * gd['U_dac'] / 20, i, j))
    m = max(Q); tong = lambda s: (s + nen + cl + tb + ng + gio) * gd['du_phong_lanh'] / 1000
    return dict(san=A, kinh=m[0] / 1000, vo=nen / 1000, den=cl / 1000, thiet_bi=tb / 1000, nguoi=ng / 1000, gio_tuoi=gio / 1000, tong=tong(m[0]), wm2=tong(m[0]) * 1000 / A, gio_m3h=G, luc=(v['thang'][m[1]], v['gio'][m[2]]), theo_gio=[[tong(v['nang_kinh'][i][j] * gd['SHGC'] + v['nang_dac'][i][j] * gd['hap_thu'] * gd['U_dac'] / 20) for j in range(len(v['gio']))] for i in range(len(v['thang']))], vung=[dict(kieu=k, ten=n_, m2=a, nguoi=n) for k, n_, a, n in V])
LOAI_PHONG = ('hop', 'hoi_thao', 'bep', 'phong_rieng'); LOAI_LOI = ('thang', 'tm', 'thang_may', 'wc', 'dem', 'truc')
def nang(mat, vi_do=10.8):
    """Nắng trực tiếp lên vỏ đứng từ bảng mặt đứng [{"huong": độ tính từ Bắc theo chiều kim đồng hồ, "kinh": m2, "dac": m2}]. Trời quang, công thức Meinel; KHÔNG kể nhà bên, ô văng, lam che nên thiên về dư tải."""
    f = math.radians(vi_do); gio = list(range(8, 18)); ngay = [21 + int(30.4 * m) for m in range(12)]; K, C = [], []
    for n in ngay:
        d = math.radians(23.45) * math.sin(2 * math.pi * (284 + n) / 365); k, c = [], []
        for g in gio:
            h = math.radians(15 * (g - 12)); dong = -math.cos(d) * math.sin(h); bac = math.cos(f) * math.sin(d) - math.sin(f) * math.cos(d) * math.cos(h); cao = math.sin(f) * math.sin(d) + math.cos(f) * math.cos(d) * math.cos(h)
            I = 1353 * .7 ** ((1 / (cao + .50572 * (6.07995 + math.degrees(math.asin(cao))) ** -1.6364)) ** .678) if cao > .03 else 0; q = [I * max(0, dong * math.sin(math.radians(m['huong'])) + bac * math.cos(math.radians(m['huong']))) for m in mat]
            k.append(round(sum(a * m['kinh'] for a, m in zip(q, mat)))); c.append(round(sum(a * m['dac'] for a, m in zip(q, mat))))
        K.append(k); C.append(c)
    return dict(mat_dung=mat, kinh=sum(m['kinh'] for m in mat), dac=sum(m['dac'] for m in mat), gio=gio, thang=ngay, nang_kinh=K, nang_dac=C)
def doc(f):
    """Đọc, kiểm và bổ sung mặc định cho tệp vào. Sai thì dừng, báo bằng lời."""
    import json
    try: D = json.load(open(f, encoding='utf8'))
    except FileNotFoundError: raise SystemExit(f'Không thấy tệp {f}')
    except (ValueError, UnicodeDecodeError) as e: raise SystemExit(f'Tệp {f} không phải JSON hợp lệ: {e}')
    L = []; so = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v); ds = lambda v, n: isinstance(v, (list, tuple)) and len(v) >= n and all(so(x) for x in v[:n]); dg = lambda v: isinstance(v, list) and len(v) > 2 and all(ds(x, 2) for x in v)
    if not isinstance(D, dict): raise SystemExit('Tệp vào phải là một khối {...}')
    if D.get('gia_dinh') is not None and not isinstance(D['gia_dinh'], dict): raise SystemExit('"gia_dinh" phải là một khối {...}')
    D['ten'] = str(D.get('ten') or 'Công trình chưa đặt tên'); loai = D.get('loai', 'van_phong')
    if loai != 'van_phong': L.append(f'loai "{loai}": bộ hiện chỉ có trị số cho van_phong; loại khác phải đọc tiêu chuẩn rồi sửa các bảng đầu tệp me_tinh.py')
    T = D.get('tang')
    if not isinstance(T, list) or not T: raise SystemExit('Thiếu "tang": danh sách các tầng, từ dưới lên')
    for i, t in enumerate(T):
        w = f'tầng thứ {i + 1}'
        if not isinstance(t, dict): L.append(w + ': phải là một khối {...}'); continue
        t['ten'] = str(t.get('ten') or f'Tầng {i + 1}'); [t.__setitem__(k, t.get(k) or []) for k in ('phong', 'loi', 'khu', 'ban', 'do', 'thap', 'loi_ra', 'cua_loi')]
        for k, n in (('nguoi', 'số người'), ('z', 'cao độ sàn, m'), ('cao', 'chiều cao tầng, m')):
            if not so(t.get(k)) or t[k] < 0 and k != 'z' or k == 'cao' and t[k] < 2: L.append(f'{w}: "{k}" ({n}) thiếu hoặc không hợp lệ')
        v = t.get('san'); ok = dg(v) or isinstance(v, list) and v and all(dg(x) for x in v)
        if not ok: L.append(f'{w}: "san" phải là đa giác [[x, y], ...] hoặc danh sách đa giác, đơn vị m')
        for p in t['phong']:
            if not isinstance(p, dict) or p.get('kieu') not in LOAI_PHONG or not dg(p.get('dg')): L.append(f"{w}: phòng '{p.get('ten', '?') if isinstance(p, dict) else p}' cần \"kieu\" thuộc {', '.join(LOAI_PHONG)} và \"dg\" là đa giác")
            else: p['ten'] = str(p.get('ten') or p['kieu'])
        for q in t['loi']:
            if not isinstance(q, dict) or q.get('kieu') not in LOAI_LOI or not ds(q.get('h'), 4) or q['h'][0] >= q['h'][2] or q['h'][1] >= q['h'][3]: L.append(f"{w}: lõi '{q.get('ten', '?') if isinstance(q, dict) else q}' cần \"kieu\" thuộc {', '.join(LOAI_LOI)} và \"h\" [x trái, y dưới, x phải, y trên]")
            else: q['ten'] = str(q.get('ten') or q['kieu'])
        for k, n in (('ban', 3), ('loi_ra', 4), ('cua_loi', 4), ('do', 4)):
            if not all(ds(x, n) for x in t[k]): L.append(f'{w}: mỗi phần tử của "{k}" cần {n} số')
        for x in t['phong']: isinstance(x, dict) and x.get('cua') is not None and not ds(x['cua'], 3) and L.append(f"{w}: \"cua\" của phòng '{x.get('ten')}' cần 3 số")
        v = t.get('vo')
        if not isinstance(v, dict): L.append(f'{w}: thiếu "vo" (kính và tường bao). Cách ngắn nhất: {{"mat": [{{"huong": 180, "kinh": 40, "dac": 30}}, ...]}}')
        elif 'mat' in v:
            if not isinstance(v['mat'], list) or not v['mat'] or not all(isinstance(m, dict) and all(so(m.get(k)) and m[k] >= 0 for k in ('huong', 'kinh', 'dac')) for m in v['mat']): L.append(f'{w}: mỗi mặt trong "vo.mat" cần huong, kinh, dac là số không âm')
            elif so(D.get('vi_do', 10.8)): t['vo'] = {**nang(v['mat'], D.get('vi_do', 10.8)), 'mai': v.get('mai')}
        elif not all(k in v for k in ('kinh', 'dac', 'gio', 'thang', 'nang_kinh', 'nang_dac')): L.append(f'{w}: "vo" thiếu khóa; dùng "mat" hoặc đủ kinh, dac, gio, thang, nang_kinh, nang_dac')
        elif not all(isinstance(v[k], list) and len(v[k]) == len(v['thang']) and all(ds(r, len(v['gio'])) and len(r) == len(v['gio']) for r in v[k]) for k in ('nang_kinh', 'nang_dac')): L.append(f'{w}: bảng nắng phải có {len(v["thang"])} dòng, mỗi dòng {len(v["gio"])} số')
    if L: raise SystemExit('TỆP VÀO CHƯA DÙNG ĐƯỢC:\n- ' + '\n- '.join(L[:20]))
    from shapely.geometry import Polygon, Point as Point_; from shapely.ops import unary_union; cb = D['_canh_bao'] = []; S = []
    for i, t in enumerate(T):
        w = f'tầng thứ {i + 1}'; v = t['san'] if isinstance(t['san'][0][0], (list, tuple)) else [t['san']]; P = [Polygon(x) for x in v]
        if not all(p.is_valid and p.area > 1 for p in P): L.append(f'{w}: "san" có đa giác tự cắt, suy biến hoặc dưới 1 m2'); S.append(None); continue
        S.append(unary_union(P)); dt_ = S[-1].area; gan_ = S[-1].buffer(1.)
        for q in t['loi']:
            if not gan_.intersects(Polygon([(q['h'][0], q['h'][1]), (q['h'][2], q['h'][1]), (q['h'][2], q['h'][3]), (q['h'][0], q['h'][3])])): L.append(f"{w}: lõi '{q['ten']}' nằm ngoài sàn")
        for p in t['phong']:
            g = Polygon(p['dg'])
            if not g.is_valid or g.area < .5: L.append(f"{w}: phòng '{p['ten']}' có đa giác tự cắt hoặc quá nhỏ"); continue
            if g.intersection(S[-1]).area < .9 * g.area: L.append(f"{w}: phòng '{p['ten']}' nằm ngoài sàn"); continue
            if p.get('cho') is not None and not (so(p['cho']) and p['cho'] >= 0): L.append(f"{w}: 'cho' của phòng '{p['ten']}' phải là số không âm"); continue
            if p['kieu'] in ('hop', 'hoi_thao') and not p.get('cho'): p['cho'] = math.ceil(g.area / (1. if p['kieu'] == 'hoi_thao' else 2.)); cb.append(f"{t['ten'].split(':')[0]}: phòng {p['ten']} chưa khai số chỗ, máy lấy {p['cho']} người theo diện tích")
        for q in t['loi']:
            if q.get('xi') is not None and not (so(q['xi']) and q['xi'] >= 0): L.append(f"{w}: 'xi' của '{q['ten']}' phải là số không âm")
        if isinstance(t.get('vo'), dict) and 'mat' not in t['vo'] and (not all(so(t['vo'].get(k)) and t['vo'][k] >= 0 for k in ('kinh', 'dac')) or t['vo']['kinh'] + t['vo']['dac'] <= 0): L.append(f'{w}: tổng kính và tường đặc của "vo" phải lớn hơn 0')
        if sum((q['h'][2] - q['h'][0]) * (q['h'][3] - q['h'][1]) for q in t['loi']) + sum(Polygon(p['dg']).area for p in t['phong']) > dt_ * 1.02: L.append(f'{w}: lõi và phòng cộng lại lớn hơn sàn')
    for i, t in enumerate(T):
        if isinstance(t.get('vo'), dict) and t['vo'].get('mat_dung') and t['vo'].get('mai') is None and S[i] is not None: t['vo']['mai'] = round(S[i].difference(S[i + 1].buffer(.01)).area if i + 1 < len(S) and S[i + 1] is not None else S[i].area, 1)
    cp = D.get('cao_pccc')
    if cp is not None and not so(cp): L.append('"cao_pccc" phải là số, m')
    elif cp is not None and cp < T[-1]['z']: L.append(f'"cao_pccc" {cp} m thấp hơn cao độ sàn tầng trên cùng {T[-1]["z"]} m. Kiểm lại: chiều cao PCCC tính tới mép dưới lỗ cửa tầng trên cùng')
    if D.get('vi_do') is not None and not (so(D['vi_do']) and 8 <= D['vi_do'] <= 24): L.append('"vi_do" phải là số từ 8 đến 24')
    if D.get('dai_cap') is not None and not (ds(D['dai_cap'], len(T)) and len(D['dai_cap']) == len(T)): L.append(f'"dai_cap" cần đúng {len(T)} số, mỗi tầng một số')
    gd = D.get('gia_dinh') or {}
    if gd.get('nhiet_cap') is not None and gd['nhiet_cap'] not in HS_NHIET: L.append('gia_dinh.nhiet_cap chỉ nhận: ' + ', '.join(map(str, HS_NHIET)))
    if gd.get('nhom_cap') is not None and gd['nhom_cap'] not in HS_NHOM: L.append('gia_dinh.nhom_cap chỉ nhận số nguyên 1 đến 9')
    if gd.get('he_so_anh_sang') is not None and (not isinstance(gd['he_so_anh_sang'], dict) or not all(k in GD['he_so_anh_sang'] and so(v) and 0 < v <= 1 for k, v in gd['he_so_anh_sang'].items())): L.append('gia_dinh.he_so_anh_sang là khối gồm mo, phong, bao_tri, mỗi số trên 0 đến 1')
    for i, t in enumerate(T):
        if S[i] is not None:
            for e in t['loi_ra']:
                if S[i].distance(Point_(e[0], e[1])) > 1.5: L.append(f"tầng thứ {i + 1}: loi_ra ({e[0]}, {e[1]}) nằm ngoài sàn")
        m_ = t['vo'].get('mai') if isinstance(t.get('vo'), dict) else None
        if m_ is not None and not (so(m_) and m_ >= 0): L.append(f'tầng thứ {i + 1}: "mai" phải là số không âm, m2')
        if not t['loi_ra']: cb.append(f"{t['ten'].split(':')[0]}: chưa khai loi_ra nên không đặt được tủ họng, nút ấn, đèn chỉ lối")
    K = [(tuple(t['vo']['gio']), tuple(t['vo']['thang'])) for t in T if isinstance(t, dict) and isinstance(t.get('vo'), dict) and 'gio' in t['vo']]
    if len(set(K)) > 1: L.append('các tầng phải dùng chung giờ và ngày tính nắng')
    Z = [t['z'] for t in T if isinstance(t, dict) and so(t.get('z'))]
    if Z != sorted(Z) or len(set(Z)) != len(Z): L.append('các tầng phải xếp từ dưới lên, "z" tăng dần')
    tr = D.get('truc')
    if not isinstance(tr, list) or not tr: L.append('thiếu "truc": trục đứng kỹ thuật [{"ten": "TĐ1", "kieu": "dien", "o": [x0, y0, x1, y1], "ra": [x, y]}]')
    else:
        for q in tr:
            if not isinstance(q, dict) or q.get('kieu') not in ('dien', 'nuoc') or not q.get('ten') or not ds(q.get('o'), 4) or not ds(q.get('ra'), 2): L.append(f'trục {q.get("ten", "?") if isinstance(q, dict) else q}: cần ten, kieu (dien hoặc nuoc), o 4 số, ra 2 số')
        for k, n in (('dien', 'điện'), ('nuoc', 'nước')):
            if not any(isinstance(q, dict) and q.get('kieu') == k for q in tr): L.append(f'cần ít nhất một trục {n}')
    if D.get('lo') is not None and not (isinstance(D['lo'], dict) and so(D['lo'].get('rong')) and so(D['lo'].get('sau')) and D['lo']['rong'] > 0 and D['lo']['sau'] > 0): L.append('"lo" cần rong, sau (m)')
    la = set(D.get('gia_dinh') or {}) - set(GD)
    if la: L.append('"gia_dinh" có khóa lạ: ' + ', '.join(sorted(la)) + '. Được dùng: ' + ', '.join(GD))
    for k, v in (D.get('gia_dinh') or {}).items():
        if k in GD and k != 'he_so_anh_sang' and not (so(v) and v > 0): L.append(f'gia_dinh.{k} phải là số dương')
    if isinstance((D.get('gia_dinh') or {}).get('he_so_anh_sang'), dict): D['gia_dinh']['he_so_anh_sang'] = {**GD['he_so_anh_sang'], **D['gia_dinh']['he_so_anh_sang']}
    if len(T) > 12: L.append(f'{len(T)} tầng: sơ đồ đứng và sơ đồ một sợi hiện vẽ rõ tối đa 12 tầng. Nhà cao hơn phải chia vùng kỹ thuật, ngoài phạm vi bộ này')
    if all(S) and not L:
        from shapely.geometry import Point; [L.append(f"trục '{k['ten']}': điểm 'ra' không nằm trong sàn tầng nào") for k in D['truc'] if not any(g.buffer(.05).contains(Point(k['ra'])) for g in S)]
        if D.get('lo') and D['lo']['rong'] * D['lo']['sau'] < S[0].area: L.append('"lo" nhỏ hơn sàn tầng 1: kiểm lại rong, sau')
    if L: raise SystemExit('TỆP VÀO CHƯA DÙNG ĐƯỢC:\n- ' + '\n- '.join(L[:20]))
    return D
def tinh(D):
    gd = {**GD, **(D.get('gia_dinh') or {})}; T = D['tang']; R = dict(gia_dinh=gd); nt = len(T); cao = T[-1]['z'] + T[-1]['cao']; cp = D.get('cao_pccc') or cao; canh = []
    L = [lanh(D, t, gd) for t in T]; R['lanh'] = L; A = sum(q['san'] for q in L); R['san'] = A; kg = L[0]['theo_gio']; R['lanh_nha'] = max(sum(q['theo_gio'][i][j] for q in L) for i in range(len(kg)) for j in range(len(kg[0]))); R['lanh_cong'] = sum(q['tong'] for q in L)
    wwr = 100 * sum(t['vo']['kinh'] for t in T) / sum(t['vo']['kinh'] + t['vo']['dac'] for t in T); R['wwr'] = wwr
    def tran_(w, B): a = max(20, min(90, int(w // 10 * 10))); return B[a] + (B[a + 10] - B[a]) * max(0, w - a) / 10
    M = {}
    for t in T:
        for m in t['vo'].get('mat_dung') or []: h = m['huong'] % 360; q = M.setdefault(h, [0, 0]); q[0] += m['kinh']; q[1] += m['dac']
    R['shgc_mat'] = [(h, 100 * k / (k + c), tran_(100 * k / (k + c), SHGC_BN['bac' if h <= 22.5 or h >= 337.5 else 'nam'] if h <= 22.5 or h >= 337.5 or abs(h - 180) <= 22.5 else SHGC_TRAN)) for h, (k, c) in sorted(M.items()) if k > 0]; R['shgc_tran'] = min([q[2] for q in R['shgc_mat']] or [tran_(wwr, SHGC_TRAN)])
    R['cop'] = 2.93; R['dien_lanh'] = R['lanh_nha'] / R['cop']
    # ---- nước sinh hoạt
    ng = sum(t['nguoi'] for t in T); N = []; 
    for t in T:
        w = [q for q in t['loi'] if q['kieu'] == 'wc']; xi = sum(q.get('xi', 0) for q in w); cr = len([q for q in w if q.get('xi')]); tieu = sum(1 for q in w if 'nam' in q['ten'].lower()); bep = sum(p['kieu'] == 'bep' for p in t['phong']); N.append(dict(xi=xi, chau=cr, tieu=tieu, bep=bep, dl=xi * .5 + cr * .33 + tieu * .17 + bep * 1.0, can=math.ceil(t['nguoi'] / 30), tang=t['ten']))
    dl = sum(n['dl'] for n in N); q = .2 * 1.5 * math.sqrt(dl); D_ = lambda q, v: tron(math.sqrt(4 * q / 1000 / math.pi / v) * 1000, ONG); ngay = ng * 20 / 1000; H = T[-1]['z'] + 2.5 + 3 + cao * .1 * 1.3 + 10; Pb = 9.81 * q / 1000 * H / gd['bom_hs']
    R['nuoc'] = dict(nguoi=ng, ngay=ngay, dl=dl, q=q, D=D_(q, 1.5), tang=N, be=math.ceil(1.5 * ngay), cot_ap=H, bom=tron(Pb * 1.2, DONG_CO), bom_tinh=Pb, v=4 * q / 1000 / math.pi / (D_(q, 1.5) / 1000) ** 2)
    dr = [(n['xi'] * .1 + n['chau'] * .07 + n['tieu'] * .035 + n['bep'] * .2) for n in N]; qt = .2 * 1.5 * math.sqrt(dl) + 1.6; R['thoat'] = dict(q=qt, D=100 if qt <= 3.8 else 125 if qt <= 6.5 else 150, kha=3.8 if qt <= 3.8 else 6.5 if qt <= 6.5 else 10.1, hoi=75 if qt <= 6.5 else 100, be_tu_hoai=math.ceil(ngay * 1.5), ngan=2 if ngay <= 10 else 3)
    Fm = max(q['san'] for q in L); Ft = sum(t['vo']['kinh'] + t['vo']['dac'] for t in T); R['mua'] = dict(mai=Fm, tuong=Ft, F=Fm + .3 * Ft, q=(Fm + .3 * Ft) * 2 * 496 / 10000); R['mua']['ong'] = math.ceil(R['mua']['q'] / 20)
    # ---- chữa cháy
    Vn = sum(q['san'] * t['cao'] for q, t in zip(L, T)); spr = cp >= 25 or A >= 5000; hong = nt >= 6 or A >= 1500; tia = (1 if Vn <= 25000 else 2) if nt <= 10 else (2 if Vn <= 25000 else 3); bac = 0 if nt <= 3 else 1 if nt <= 12 else 2; B = [[(5e3, 10), (25e3, 15), (50e3, 20), (9e9, 25)], [(1e3, 10), (5e3, 15), (25e3, 20), (50e3, 25), (9e9, 30)], [(5e3, 20), (25e3, 25), (50e3, 30), (9e9, 35)]][bac]; qn = next(v for a, v in B if Vn <= a); tn = 1 if qn <= 15 else 3
    qs, qh = (10. if spr else 0), (2.5 * tia if hong else 0); qcc = qs + qh; tg = .5 if spr else 1; Hcc = T[-1]['z'] + 3 + 20 + cao * .15 + 5; Pcc = 9.81 * qcc / 1000 * Hcc / gd['bom_hs']
    R['chay'] = dict(khoi_tich=Vn, spr=spr, hong=hong, tia=tia, q_spr=qs, q_hong=qh, q=qcc, gio=tg, be_trong=qcc * tg * 3.6, q_ngoai=qn, gio_ngoai=tn, be_ngoai=qn * tn * 3.6, cot_ap=Hcc, bom_tinh=Pcc, bom=tron(Pcc * 1.15, DONG_CO) if qcc else 0, D=D_(qcc, 2.5) if qcc else 0, bao_chay=nt >= 5 or A >= 500, loa=nt > 10, ong_kho=cp > 28, tang_ap=cp > 28)
    # ---- tăng áp buồng thang, khoang đệm: một cửa mở 1,3 m/s, các cửa kín còn lại rò
    R['cp'] = cp; R['canh_bao'] = D.get('_canh_bao', [])
    so_thang = len([q for q in T[1 if nt > 1 else 0]['loi'] if q['kieu'] == 'thang']); cua = 1.2 * 2.1; Qta = cua * 1.3 + gd['ro_cua'] * (nt - 1) if cp > 28 else 0; R['tang_ap'] = dict(thang=so_thang, Q=Qta, quat=tron(Qta * gd['ap_tang_ap'] / gd['quat_hs'] / 1000, DONG_CO) if Qta else 0, truc=Qta / 12)
    # ---- điện
    P = []; Lc = D.get('dai_cap') or [gd['cach_tram'] + t['z'] + 6 for t in T]
    for t, q, n, l in zip(T, L, N, Lc):
        den = q['den'] + sum((h[2] - h[0]) * (h[3] - h[1]) * 5 for h in (k['h'] for k in t['loi'])) / 1000; oc = 25 * gd['cos'] * sum(v['m2'] for v in q['vung']) / 1000; bep = n['bep'] * gd['bep_kw']; dl_ = math.ceil(q['tong'] / 7.1) * gd['quat_dan_lanh_w'] / 1000; qt_ = q['gio_m3h'] / 3600 * gd['ap_quat_tuoi'] * 2 / gd['quat_hs'] / 1000 + .1 * n['chau']; dat = den + oc + bep + dl_ + qt_; tt = .8 * (den * 1. + oc * .7 + bep * .7 + dl_ + qt_); ib = tt * 1000 / (math.sqrt(3) * 400 * gd['cos'])
        P.append(dict(ten=t['ten'], den=den, o_cam=oc, bep=bep, dan_lanh=dl_, quat=qt_, dat=dat, tt=tt, ib=ib, dai=l, **{'cap': chon_cap(ib, l, gd, 6)}))
    tm = len([q for q in T[1 if nt > 1 else 0]['loi'] if q['kieu'] == 'thang_may' or q['kieu'] == 'tm']); C = [dict(ten='Dàn nóng điều hòa', dat=R['dien_lanh'], k=1., uu=0), dict(ten=f'Thang máy, {tm} chiếc', dat=tm * gd['thang_may_kw'], k=.75 if tm > 2 else 1, uu=1), dict(ten='Bơm sinh hoạt', dat=R['nuoc']['bom'], k=1, uu=1)]
    cc = [dict(ten='Bơm chữa cháy', dat=R['chay']['bom'] or 0, k=1), dict(ten=f'Quạt tăng áp, {2 * so_thang} chiếc', dat=2 * so_thang * (R['tang_ap']['quat'] or 0), k=1)]
    C = [q for q in C if q['dat']]; cc = [q for q in cc if q['dat']]
    for q in C + cc: q['tt'] = q['dat'] * q['k']; q['ib'] = q['tt'] * 1000 / (math.sqrt(3) * 400 * gd['cos']); q['dai'] = gd['cach_tram'] + (cao if 'Thang' in q['ten'] or 'Quạt' in q['ten'] else 15); q['cap'] = chon_cap(q['ib'], q['dai'], gd, 6) if q['tt'] else None
    ptang = sum(p['tt'] for p in P) * .9; tong = .9 * (ptang + sum(q['tt'] for q in C)) * 1.05; S = tong / gd['cos']; uu = sum(p['den'] * .3 for p in P) + sum(q['tt'] for q in C if q['uu']); chay = sum(p['den'] * .1 for p in P) + sum(q['tt'] for q in cc) + (gd['thang_may_kw'] if tm and cp > 28 else 0); ba = tron(S / .85, MBA); In = ba * 1000 / math.sqrt(3) / 400; th = [q for q, k in (('hút khói, bù khí, tăng áp giếng thang máy và khoang đệm thang chữa cháy', cp > 28), ('dòng khởi động của bơm, thang, quạt' if R['chay']['bom'] or tm else 'dòng khởi động', True)) if k]; R['dien'] = dict(mccb_pccc=tron(chay * 1000 / math.sqrt(3) / 400 / .85 * 1.25, CB), thieu_mp='; '.join(th), tang=P, chung=C, chay=cc, tong=tong, S=S, ba=ba, tai_ba=S / ba, wm2=tong * 1000 / A, In=In, acb=tron(In, CB), isc=In / gd['uk'] / 1000, uu_tien=uu, khi_chay=chay, mp=tron((uu + chay) / .8 * 1.1, MPD), lpd=[q['den'] * 1000 / sum(v['m2'] for v in q['vung']) for q in L])
    R['cao'] = cao; return R
if __name__ == '__main__':
    import sys; R = tinh(doc(sys.argv[1])); f = lambda v: round(v, 2) if isinstance(v, float) else v
    for q in R['lanh']: print({k: f(v) for k, v in q.items() if k not in ('theo_gio', 'vung')})
    for k in ('san', 'lanh_nha', 'lanh_cong', 'wwr', 'shgc_tran', 'dien_lanh'): print(k, f(R[k]))
    for k in ('nuoc', 'thoat', 'mua', 'chay', 'tang_ap'): print(k, {a: f(b) for a, b in R[k].items() if a != 'tang'})
    for p in R['dien']['tang'] + R['dien']['chung'] + R['dien']['chay']: print({a: f(b) for a, b in p.items()})
    print({a: f(b) for a, b in R['dien'].items() if a not in ('tang', 'chung', 'chay')})
