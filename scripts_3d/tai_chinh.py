# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Ngành tài chính, ngân hàng: chi nhánh giao dịch và biểu đồ khối 3D đọc từ bảng số liệu.
Cảnh: ngan_hang (sảnh giao dịch), bieu_do (biểu đồ cột cho báo cáo).
--du-lieu so.csv cho bieu_do: cột đầu là kỳ, một đến ba cột sau là số liệu (UTF-8). Tên cột thành chú giải. Xem vi_du/du_lieu_mau/so_lieu_mau.csv.
Kích thước quầy là phương án thiết kế phổ biến, cần đối chiếu tiêu chuẩn nội bộ của từng ngân hàng."""
import csv
from nen3d import *
from noi_that import *
from xep_nguoi import *
import nen3d as K_
def _vl():
    M.update(nh_xanh=vl('nh_xanh', (.012, .075, .11), .35), nh_da=nhieu('nh_da', (.70, .68, .64), (.80, .785, .75), .7, .12), nh_ma=phat('nh_ma', (.20, .75, .85), 2.2), thep_ket=vl('thep_ket', (.50, .51, .53), .22, 1), thep_ket2=vl('thep_ket2', (.30, .31, .33), .30, 1)); M.setdefault('mh', phat('mh', (.045, .12, .16), .8)); M.setdefault('chu_mh', phat('chu_mh', (.95, .97, 1), 1.4))
def atm(ten='ATM'):
    """Máy rút tiền 450 x 640 x 1440, mặt máy quay về -y."""
    hop(-.225, .225, -.32, .32, 0, 1.44, 'nhe'); hop(-.225, .225, -.335, -.32, .0, .66, 'nh_xanh'); hop(-.19, .19, -.33, -.32, .96, 1.24, 'den_nhua'); hop(-.17, .17, -.334, -.33, .98, 1.22, 'mh'); chu('Mời quý khách', 0, -.336, 1.13, .034, 'chu_mh', .001); hop(-.225, .225, -.42, -.32, .80, .86, 'xam'); [hop(-.06 + i * .032, -.036 + i * .032, -.41 + j * .024, -.392 + j * .024, .86, .868, 'nhe') for i in range(4) for j in range(3)]; hop(.10, .19, -.325, -.318, .89, .91, 'nh_ma'); hop(-.15, .15, -.326, -.32, .70, .735, 'den_nhua'); hop(-.225, .225, -.36, .32, 1.44, 1.72, 'nh_xanh'); chu(ten, 0, -.362, 1.58, .13, 'chu_sang', .004)
def cua_ket(r=1.02):
    """Cửa kho tiền tròn mở hé, tâm tại gốc, cao độ tâm 1.25, tường ở y = 0."""
    n = 48
    def dia(r0, r1, y0, y1, m, cx=0):         # vành quanh trục y
        V = [(cx + q * math.cos(2 * PI * i / n), y, 1.25 + q * math.sin(2 * PI * i / n)) for y, q in ((y0, r1), (y1, r1), (y1, r0), (y0, r0)) for i in range(n)]; khoi(V, [(k * n + i, k * n + (i + 1) % n, ((k + 1) % 4) * n + (i + 1) % n, ((k + 1) % 4) * n + i) for k in range(4) for i in range(n)], m)
    dia(r, r + .26, -.16, 0, 'thep_ket2'); dia(.001, r, -.02, -.002, 'den_nhua'); [dia(r + .10, r + .13, -.185, -.16, 'thep_ket')]
    [hop(-.80, .80, -.024, -.02, .55 + i * .34, .57 + i * .34, 'thep_ket') for i in range(5)]; [hop(x, x + .02, -.024, -.02, .55, 1.93, 'thep_ket') for x in [-.80 + i * .32 for i in range(6)]]
    with khung(r + .16, -.17, 74):             # cánh cửa quay quanh bản lề phải
        dia(.001, r - .02, -.34, -.04, 'thep_ket', -r - .02); dia(.70, .78, -.37, -.34, 'thep_ket2', -r - .02); dia(.24, .29, -.52, -.48, 'dong', -r - .02); dia(.001, .07, -.54, -.34, 'dong', -r - .02)
        for i in range(5): a = 2 * PI * i / 5; thanh((-r - .02, -.50, 1.25), (-r - .02 + .26 * math.cos(a), -.50, 1.25 + .26 * math.sin(a)), .03, .03, 'dong')
        for i in range(12): a = 2 * PI * i / 12; thanh((-r - .02 + .86 * math.cos(a), -.19, 1.25 + .86 * math.sin(a)), (-r - .02 + 1.06 * math.cos(a), -.19, 1.25 + 1.06 * math.sin(a)), .07, .07, 'inox')
    hop(r + .10, r + .22, -.24, 0, .55, .80, 'thep_ket2'); hop(r + .10, r + .22, -.24, 0, 1.70, 1.95, 'thep_ket2')
def quay_giao_dich(k, x, y, ma, so):
    """Một ô quầy rộng 2,0 m: bệ thấp cho người ngồi xe lăn, kính chắn, hai màn hình, số gọi khách."""
    with khung(x, y):
        hop(-1, 1, -.08, .0, .0, .76, 'go_dung'); hop(-1, 1, -.42, .62, .76, .80, 'nh_da'); hop(-.98, .98, -.02, .60, 0, .10, 'den_nhua'); hop(-1, -.96, 0, .60, .0, .76, 'nhe'); hop(.96, 1, 0, .60, 0, .76, 'nhe'); hop(-.99, .99, -.006, .006, .98, 1.72, 'kinh_trong'); hop(-.99, .99, -.012, .012, 1.72, 1.74, 'nhom'); [hop(q, q + .02, -.012, .012, .80, 1.74, 'nhom') for q in (-.99, .97)]
        hop(.42, .92, .30, .325, .94, 1.24, 'den_nhua'); hop(.45, .89, .325, .327, .96, 1.22, 'mh'); hop(.65, .69, .30, .33, .82, .94, 'xam'); hop(.55, .79, .22, .40, .80, .815, 'xam'); hop(.50, .84, .42, .56, .80, .815, 'xam'); hop(-.75, -.45, .15, .36, .80, .812, 'giay'); hop(-.85, -.72, -.32, -.18, .80, .86, 'den_nhua'); hop(-.12, .12, -.36, -.12, .80, .803, 'xam')
        do('ghe_nem', 0, -.85, 180); do('ghe_xoay', .1, 2.05, 0); hop(-.62, .62, -.05, .0, 2.0, 2.32, 'nh_xanh'); chu(f'QUẦY {k + 1}', -.52, -.055, 2.16, .15, 'nhe', .003, canh='LEFT'); chu(so, .52, -.055, 2.16, .19, 'nh_ma', .003, canh='RIGHT'); [hop(q, q + .02, -.03, -.01, 2.32, 3.46, 'nhom') for q in (-.5, .48)]
def ngan_hang():
    """Sảnh giao dịch 14 x 9 m: bốn quầy, khu chờ, lấy số, ba máy rút tiền, cửa kho tiền."""
    _vl(); W, D, H = 14, 9, 3.9; vo_phong(W, D, H, san='san', cua=None, cua_so=None, nhan='nh_xanh'); hop(0, W, 8.94, 9, .09, H, 'nh_xanh'); lam_tran(3.6, 11.6, 5.4, 6.6, 3.56, .16)
    [hop(x, x + .06, 8.86, 8.94, .09, H, 'go_dung') for x in [2.9 + i * .13 for i in range(62)]]; hop(4.6, 9.4, 8.78, 8.86, 2.82, 3.76, 'nh_xanh'); chu('NGÂN HÀNG MẪU', 7.0, 8.76, 3.38, .42, 'chu_sang', .03); chu('Tận tâm từng giao dịch', 7.0, 8.77, 3.02, .17, 'nhe', .006)
    for k, (ma, so) in enumerate((('f', '0128'), ('e', '1045'), ('p', '0129'), ('j', '2017'))): 
        with cau_kien('quầy', f'Quầy giao dịch {k + 1}'): quay_giao_dich(k, 3.9 + k * 2.0, 6.3, ma, so)
    hop(10.92, 11.0, 6.3, 6.95, 0, 1.1, 'go_dung')
    with cau_kien('cửa', 'Cửa kho tiền'), khung(12.35, 8.94): cua_ket(.86)
    for i in range(3):
        with cau_kien('thiết bị', f'Máy rút tiền {i + 1}'), khung(.55 + i * .88, 8.58): atm()
    for x in (.98, 1.86): hop(x - .015, x + .015, 7.9, 8.94, .0, 1.9, 'kinh_trong')
    hop(2.78, 2.86, 6.22, 8.94, 0, H, 'nh_xanh')
    with khung(4.6, 4.0): hop(-.20, .20, -.12, .12, 0, .04, 'xam'); hop(-.16, .16, -.06, .06, .04, 1.15, 'nh_xanh'); khoi([(-.19, -.16, 1.12), (.19, -.16, 1.12), (.19, .10, 1.42), (-.19, .10, 1.42), (-.19, -.12, 1.08), (.19, -.12, 1.08), (.19, .14, 1.38), (-.19, .14, 1.38)], [(0, 1, 2, 3), (7, 6, 5, 4), (4, 5, 1, 0), (5, 6, 2, 1), (6, 7, 3, 2), (7, 4, 0, 3)], 'mh'); chu('LẤY SỐ', 0, -.062, .92, .075, 'nhe', .002)
    hop(.7, 4.2, .75, 3.6, 0, .012, 'vai_xam'); do('sofa', 1.0, 2.2, -90); do('ban_tra', 2.15, 2.2); do('ghe_thu_gian', 3.25, 1.7, 80); do('ghe_thu_gian', 3.25, 2.75, 100); do('sach_mo', 2.05, 2.15, 20, .40); cay_chau(.55, .95, 1.7); cay_chau(.55, 3.75, 1.9); cay_chau(13.5, 5.6, 1.9)
    for x in (6.0, 7.4, 8.8): tru(x, 4.55, .15, 0, .025, 'xam', 24); tru(x, 4.55, .022, .025, .98, 'inox', 12); tru(x, 4.55, .035, .98, 1.0, 'inox', 12)
    [hop(a + .02, b_ - .02, 4.545, 4.555, .86, .91, 'nh_xanh') for a, b_ in ((6.0, 7.4), (7.4, 8.8))]
    with khung(.02, 5.2, 90): man_hinh(0, 0, 1.9, 1.9, ('Tiết kiệm an toàn', 'Hỏi giao dịch viên để được tư vấn', 'Nội dung minh họa'))
    [do('den_tam', x, y, z=H) for x in (2.4, 5.4, 8.4, 11.4) for y in (1.6, 4.0)]; [do('den_tron', 3.9 + k * 2, 7.7, z=H) for k in range(4)]; chot()
    [nguoi(m, 3.98 + k * 2.0, 7.62 if m != 'e' else 7.55, g, 0) for k, (m, g) in enumerate((('f', 0), ('e', 8), ('p', -10), ('j', 0)))]; ngoi('r', 1.02, 1.75, -90); nguoi('u', 11.6, 3.0, 215); nguoi('t', 10.6, 4.6, 150, z=0); nguoi('k', 1.43, 7.75, 180)
    def troi_(): noi_that_troi(); den_mat(7, 3.0, H - .15, 11, 4, 330, mau_=(1, .955, .90)); den_mat(7, 7.4, H - .15, 8, 1.6, 120, mau_=(1, .93, .84)); den_mat(7, 8.0, 3.7, 8, .3, 60, (0, .5, -1)); den_mat(12.6, 6.8, 3.7, 1.5, 1.5, 60, (0, .5, -1))
    return dict(may=((6.3, .30, 1.65), (6.75, 9, 1.72), 17), troi=troi_)
def noi_that_troi(): K_.noi_that(-62, 38, .28)

# ---------------- biểu đồ khối
MAU_NHOM = ('#257de0', '#f47230', '#00b894')      # đã thử phân biệt được với người mù màu, giữ đúng thứ tự
def _tuyen(h): return tuple((q / 12.92 if q <= .04045 else ((q + .055) / 1.055) ** 2.4) for q in (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)))
def so_mau(): return ['Kỳ', 'Huy động', 'Cho vay'], [('Quý 1', [42, 31]), ('Quý 2', [48, 36]), ('Quý 3', [55, 44]), ('Quý 4', [63, 52])], 'Huy động và cho vay theo quý', 'Nghìn tỷ đồng, số liệu giả định'
def doc_so(tep):
    if not tep: return so_mau()
    with open(tep, encoding='utf-8-sig', newline='') as f: B = [r for r in csv.reader(f) if any(q.strip() for q in r)]
    ghi = [r for r in B if r[0].startswith('#')]; B = [r for r in B if not r[0].startswith('#')]; t, R = B[0], []
    if not 2 <= len(t) <= 4: raise SystemExit('Bảng cần một cột kỳ và một đến ba cột số liệu. Nhiều hơn thì tách thành hai biểu đồ.')
    for r in B[1:]:
        try: R.append((r[0], [float(q.replace(' ', '').replace(',', '.')) for q in r[1:len(t)]]))
        except ValueError: raise SystemExit(f'Dòng không đọc được số: {r}. Dùng dấu phẩy hoặc chấm cho phần thập phân, không dùng dấu ngăn hàng nghìn.')
    if min(v for _, q in R for v in q) < 0: raise SystemExit('Bảng có số âm, biểu đồ cột này chỉ nhận số không âm.')
    if len(R) > 8: raise SystemExit('Nên có tối đa tám kỳ để còn đọc được nhãn.')
    g = [','.join(q).lstrip('# ').strip(', ') for q in ghi] + ['', '']; return t, R, g[0] or ' và '.join(t[1:]), g[1] or 'Đơn vị và nguồn: chưa ghi trong bảng'
def buoc_dep(m):
    p = 10 ** math.floor(math.log10(m / 4)); return next(k * p for k in (1, 2, 2.5, 5, 10) if m / (k * p) <= 5)
def so_vn(v): return (f'{v:,.0f}' if abs(v - round(v)) < 1e-9 else f'{v:,.1f}').replace(',', ' ').replace('.', ',')
def bieu_do(du_lieu=None):
    """Biểu đồ cột 3D từ bảng số liệu: trục bắt đầu từ 0, nhãn đọc thẳng trên cột, ống kính gần như không phối cảnh để không méo tỷ lệ."""
    t, R, ten, phu = doc_so(du_lieu); n, k = len(R), len(t) - 1; M.update(bd_nen=vl('bd_nen', (.86, .87, .88), .8), bd_chu=vl('bd_chu', (.010, .010, .012), .8), bd_mo=vl('bd_mo', (.13, .135, .14), .8), bd_luoi=vl('bd_luoi', (.60, .61, .63), .8), **{f'bd{i}': vl(f'bd{i}', _tuyen(MAU_NHOM[i]), .42) for i in range(k)})
    d = max(v for _, q in R for v in q); b = buoc_dep(d); dinh = math.ceil(d / b - 1e-9) * b; Hc = 5.0; f = Hc / dinh; w = min(.92, 9.6 / n / (k + .9)); nhom = 11.2 / n; x0 = 1.1
    hop(-60, 60, -.33, .9, -.2, 0, 'bd_nen'); hop(-60, 60, .9, 1.1, -.2, 40, 'bd_nen')
    for i in range(int(round(dinh / b)) + 1): z = i * b * f; hop(x0 - .1, x0 + 11.3, .86, .90, z - (.012 if i else .02), z + (.012 if i else .02), 'bd_mo' if i == 0 else 'bd_luoi'); chu(so_vn(i * b), x0 - .3, .84, z + (.02 if i else .10), .24, 'bd_mo', .001, canh='RIGHT')
    for i, (ky, q) in enumerate(R):
        cx = x0 + nhom * (i + .5)
        for j, v in enumerate(q):
            x = cx + (j - (k - 1) / 2) * (w + .07)
            with cau_kien('cột số liệu', f'{t[j + 1]} {ky}', ten): hop(x - w / 2, x + w / 2, 0, .6, 0, v * f, f'bd{j}')
            chu(so_vn(v), x, -.02, v * f + .20, min(.30, w * .48), 'bd_chu', .001)
        chu(ky, cx, -.35, -.0 - .32, .28, 'bd_chu', .001)
    hop(-60, 60, -.34, -.33, -8, -.0, 'bd_nen'); chu(ten, x0 - 1.0, .0, Hc + 1.95, .50, 'bd_chu', .001, canh='LEFT'); chu(phu, x0 - 1.0, .0, Hc + 1.42, .25, 'bd_mo', .001, canh='LEFT'); x = x0 + 11.3
    if k > 1:
        for j in range(k - 1, -1, -1): L = len(t[j + 1]) * .165 + .45; x -= L; hop(x, x + .24, -.05, .0, Hc + 1.30, Hc + 1.54, f'bd{j}'); chu(t[j + 1], x + .34, .0, Hc + 1.42, .25, 'bd_chu', .001, canh='LEFT'); x -= .35
    chot()
    def troi_(): K_.troi_ngay(-125, 55, 0); K_._troi((1, 1, 1), (1, 1, 1), .62, (1, 1, 1)); [setattr(l.data, 'angle', .25) or setattr(l.data, 'energy', 1.5) or setattr(l.data, 'color', (1, 1, 1)) for l in K_.sc.objects if l.type == 'LIGHT']; K_.sc['bang_mau'] = 'Standard'; K_.sc.view_settings.look = 'None'; K_.sc.view_settings.exposure = 0
    return dict(may=((6.35, -46, 6.6), (6.35, 0, 3.15), 108), troi=troi_)
CANH = dict(ngan_hang=ngan_hang, bieu_do=bieu_do)
