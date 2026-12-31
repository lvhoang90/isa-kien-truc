# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Công trình biểu tượng của Việt Nam, dựng tham số.
Vị trí, đường bao, đường phố, khối nhà quanh: © OpenStreetMap contributors, ODbL 1.0 (du_lieu/bieu_tuong_osm.json).
Kích thước có công bố ghi trong SL; phần còn lại đo tỷ lệ trên ảnh chụp công khai (sai số khoảng nửa mét đến vài mét), không phải bản vẽ hiện trạng.
Mỗi công trình dựng trong khung riêng: mặt chính nằm trên y = 0, quay về -y."""
import json
from hoa_van import *
from canh_quan import *
import nen3d as K_
import thap_viet as TV
from bieu_tuong_2 import *
from bieu_tuong_san import *
from bieu_tuong_4 import *
from bieu_tuong_bd import buu_dien, san_buu_dien
import bieu_tuong_ls as LS_, bieu_tuong_kc as KC_, bieu_tuong_kt as KT_
D = json.load(open(os.path.join(K_.GOC, '..', 'du_lieu', 'bieu_tuong_osm.json'), encoding='utf-8'))
# tên, nơi, năm, số liệu công bố, phần ước lượng
SL = dict(duc_ba=('Nhà thờ Đức Bà Sài Gòn', 'TP. Hồ Chí Minh', '1880', 'tháp 57 m có chóp, chóp 21 m, vòm chính 21 m, dài 91-93 m, rộng 35-35,5 m', 'cao độ từng tầng tháp, chi tiết cửa'),
    buu_dien=('Bưu điện Trung tâm Sài Gòn', 'TP. Hồ Chí Minh', '1891', 'mặt chính 69,6 m, sâu 58,5 m theo OpenStreetMap', 'chiều cao các tầng'),
    ubnd=('Trụ sở UBND TP. Hồ Chí Minh', 'TP. Hồ Chí Minh', '1909', 'mặt chính 199 m theo OpenStreetMap', 'chiều cao các tầng, tháp đồng hồ'),
    nha_hat=('Nhà hát Thành phố', 'TP. Hồ Chí Minh', '1900', 'rộng 32,3 m, sâu 64,8 m theo OpenStreetMap', 'chiều cao vòm, mái'))
# tâm (x, y) và góc xoay trong lưới khu trung tâm; dịch: từ tâm khung về mặt chính
DAT = dict(duc_ba=((-217.1, 239.6), 46.2, 44.6), buu_dien=((-103.1, 267.7), -42.8, 29.2), ubnd=((-9.1, -106.6), 48.6, 22.0), nha_hat=((241.6, -99.4), -42.4, 32.4))
KHU = dict(ba_son='ba_son', cau_rong='da_nang', long_bien='long_bien', nhat_tan='nhat_tan', tan_son_nhat='tan_son', quoc_hoi='ba_dinh', nha_hat_ha_noi='nha_hat_hn', ga_da_lat='da_lat', chua_cau='hoi_an', po_nagar='nha_trang', ngo_mon='hue', nha_rong='nha_rong', cho_ben_thanh='ben_thanh', ga_ben_thanh='ben_thanh', dinh_doc_lap='dinh_dl', lang_bac='ba_dinh', mot_cot='ba_dinh', cot_co='cot_co', khue_van_cac='van_mieu', thap_rua='hoan_kiem')
DAT.update(ba_son=((-51, -145), -29.7, 0), cau_rong=((-20, 14), 1.8, 0), long_bien=((350, 133), 22.6, 0), nhat_tan=((3, -505), 66.3, 0), tan_son_nhat=((76.8, 43.9), 20.9, 0), quoc_hoi=((261.7, 56.6), 65.0, 52), nha_hat_ha_noi=((14.3, -2.4), 254.3, 39.8), ga_da_lat=((-23.5, 3.4), -55.6, 7), chua_cau=((2.8, 6.3), -4.7, 2.2), po_nagar=((3.6, 2.2), 0, 7.2), ngo_mon=((-24.3, -.5), 36.3, 12.65), nha_rong=((.9, 5.5), 205, 13.75), cho_ben_thanh=((-53.0, 40.3), 30.8, 68.7), ga_ben_thanh=((-53.0, 40.3), 30.8, 68.7), dinh_doc_lap=((-9.5, -7.3), 137.6, 38.1), lang_bac=((-32.4, 19.8), 78.7, 18.2), mot_cot=((-144.0, -82.3), 65.8, 2.6), cot_co=((2.5, -1.1), -6.9, 21.25), khue_van_cac=((19.7, 42.3), -19.9, 3.15), thap_rua=((9.7, -3.0), 90.1, 2.3))
ID = dict(ba_son=-1, cau_rong=-1, long_bien=-1, nhat_tan=-1, tan_son_nhat=1240951104, quoc_hoi=695966191, nha_hat_ha_noi=37933050, ga_da_lat=17877171, chua_cau=631074476, po_nagar=196896047, ngo_mon=172657562, duc_ba=801950766, buu_dien=39514793, ubnd=341504305, nha_hat=801710792, nha_rong=808022726, cho_ben_thanh=39514795, ga_ben_thanh=39514795, dinh_doc_lap=39598493, lang_bac=37625751, mot_cot=697326496, cot_co=184959290, khue_van_cac=702185155, thap_rua=178995269)
def vat_lieu():
    TV.vat_lieu_thap(); vat_lieu_co_dien()
    M.update(gach_db=gach_lat('gach_db', (.37, .095, .045), (.50, .165, .080), (.42, .30, .22), .23, .072, .9, .5), da_vang=nhieu('da_vang', (.46, .33, .20), (.58, .44, .28), 1.2, .85), vua_kem=nhieu('vua_kem', (.62, .54, .42), (.70, .62, .50), 1, .8), bd_vang=nhieu('v_bd', (.68, .355, .045), (.74, .41, .065), .6, .8), bd_chan=nhieu('v_bd2', (.46, .175, .025), (.52, .215, .035), .6, .85), ub_vang=nhieu('v_ub', (.74, .50, .135), (.80, .56, .175), .6, .8), nh_trang=nhieu('v_nh', (.76, .73, .68), (.82, .80, .75), .6, .8), nh_be=nhieu('v_nh2', (.50, .37, .25), (.56, .43, .30), .6, .85), nh_nau=nhieu('v_nh3', (.20, .105, .055), (.26, .145, .080), .8, .9), ngoi_man=nhieu('v_nm', (.26, .030, .030), (.34, .050, .045), 1.4, .8), trang_co=nhieu('trang_co', (.76, .75, .72), (.84, .83, .80), .8, .75), xanh_ngoc=vl('xanh_ngoc', (.030, .115, .085), .5), da_cam=nhieu('da_cam', (.52, .50, .47), (.62, .60, .57), 6, .35), da_do=nhieu('da_do', (.18, .06, .05), (.25, .09, .075), 6, .3))
    M.update(ng_kem=nhieu('ng_kem', (.55, .49, .38), (.60, .54, .43), .5, .85), ng_trang=nhieu('ng_trang', (.62, .61, .58), (.68, .67, .64), .5, .85), ng_vang=nhieu('ng_vang', (.56, .42, .20), (.62, .47, .24), .5, .85), ng_xam=nhieu('ng_xam', (.36, .37, .38), (.42, .43, .44), .5, .8), ng_hong=nhieu('ng_hong', (.50, .33, .27), (.55, .38, .31), .5, .85))
    vat_lieu_2(); vat_lieu_3(); vat_lieu_san(); vat_lieu_4(); hang_ngoi('ngoi_man')
    for k in ('da_vang', 'vua_kem', 'bd_vang', 'bd_chan', 'ub_vang', 'nh_trang', 'nh_be', 'nh_nau', 'ngoi_man', 'trang_co'): M[k]['be_mat'] = 'vua'
    M['gach_db']['be_mat'] = 'gach_xay'; M['da_cam']['be_mat'] = M['da_do']['be_mat'] = 'da'; M['xanh_ngoc']['be_mat'] = 'son'
def bon_mat(cx, cy, hw, hd, f):
    """Gọi f(i, nửa bề rộng) trong khung của từng mặt nhà chữ nhật: 0 trước, 1 phải, 2 sau, 3 trái."""
    for i, (x, y, g, w) in enumerate(((cx, cy - hd, 0, hw), (cx + hw, cy, 90, hd), (cx, cy + hd, 180, hw), (cx - hw, cy, 270, hd))):
        with khung(x, y, g): f(i, w)
def cn(x0, x1, y0, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

# ---------------- Nhà thờ Đức Bà
def _thanh_gia(x, y, z, h, m='da_vang'): hop(x - h * .06, x + h * .06, y - h * .06, y + h * .06, z, z + h, m); hop(x - h * .30, x + h * .30, y - h * .06, y + h * .06, z + h * .58, z + h * .72, m)
def duc_ba():
    """Nhà thờ Đức Bà Sài Gòn: hai tháp gạch đỏ có chóp kẽm, cửa sổ hoa hồng, hậu cung nhiều múi."""
    G, S, T, W = 'gach_db', 'da_vang', 'trang_co', 4.375; Z = (9.6, 14.6, 24.9, 36.4)
    def mat(i, w, truoc, ngoai):
        C = [dict(x=s * .85, z=10.9, w=1.0, h=2.7, kieu='kinh', nx=2, nz=4, vien=S, b=.18) for s in (-1, 1)] + [dict(x=s * .98, z=15.9, w=1.15, h=4.7, kieu='kinh', nx=3, nz=7, vien=S, b=.16) for s in (-1, 1)] + [dict(x=0, z=0, P=[(.52 * C_(t), 22.0 + .52 * S_(t)) for t in [2 * PI * j / 20 for j in range(20)]], w=0, h=0, kieu='toi')]
        C += [dict(x=s * 1.02, z=26.6, w=1.45, h=8.0, kieu='toi', day=.7, vien=S, b=.24, p=.10) for s in (-1, 1)]
        if truoc: C.append(dict(x=0, z=.9, w=3.3, h=7.2, kieu='toi', day=1.6, vien=S, b=.55, p=.28, chan=False, m_trong=S))
        mat_dung((-w, w, 0, Z[3]), C, G, .5)
        for s in (-1, 1):
            for j in range(15): z = 27.0 + j * .5; khoi([(s * 1.02 - .7, .12, z), (s * 1.02 + .7, .12, z), (s * 1.02 + .7, .45, z + .30), (s * 1.02 - .7, .45, z + .30)], [(0, 1, 2, 3)], 'kem_mai') if z < 33.5 else None
        vien(0, 15.2, 4.7, 8.3, 1, .42, .16, S, False); vanh_dung(0, 22.0, .52, .74, -.12, .02, S, n=20)
        for s in (-1, 1):       # trụ góc đá, giật cấp theo tầng
            for z0, z1, b, p in ((0, Z[0], 1.35, .62), (Z[0], Z[1], 1.25, .50), (Z[1], Z[2], 1.15, .38), (Z[2], Z[3], .85, .16)): hop(s * w - (b if s > 0 else 0) + (p if s > 0 else -p) * .98, s * w + (0 if s > 0 else b) + (p if s > 0 else -p) * .98, -p, .02, z0, z1, S)
        for z, h, r in ((Z[0], .5, .30), (Z[1], .42, .26), (Z[2], .62, .34)): hop(-w, w, -r, .02, z - h / 2, z + h / 2, S)
        if truoc:
            for s in (-1, 1): [tien(s * (1.95 + .32 * j), -.42, [(.17, 1.1), (.13, 1.3), (.125, 4.6), (.20, 5.1), (.20, 5.3)], S, 10) for j in (0, 1)]
            hop(-1.65, 1.65, .5, .62, .9, 5.2, 'go_cua'); hop(-w, w, -.66, .02, 0, 1.1, S) if False else [hop(a, b_, -.66, .02, 0, 1.1, S) for a, b_ in ((-w, -1.7), (1.7, w))]
    M['go_cua'] = go('go_cua', (.075, .035, .018), (.13, .065, .032))
    for sx in (-1, 1):
        cx = sx * 9.27; bon_mat(cx, W, W, W, lambda i, w: mat(i, w, i == 0, (i == 1) == (sx > 0)))
        P = cn(cx - W, cx + W, 0, 2 * W); phao(P, co_phao(Z[3] - .5, 1.2, .75), S); z = Z[3] + .7; lt(cn(cx - W - .6, cx + W + .6, -.6, 2 * W + .6), z - .1, z, 'kem_mai')
        bon_mat(cx, W, W + .45, W + .45, lambda i, w: [hop(x - .035, x + .035, -.03, .03, z, z + .75, 'chi') for x in [-w + .32 * j for j in range(int(2 * w / .32) + 1)]] + [hop(-w, w, -.03, .03, z + .60, z + .66, 'chi')])
        n = 8; r = [(3.75, z), (3.35, z + 1.6), (.12, 56.4)]; A = [PI / 8 + 2 * PI * i / n for i in range(n)]
        khoi([(cx + a / C_(PI / 8) * C_(t), W + a / C_(PI / 8) * S_(t), h) for a, h in r for t in A], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in (0, 1) for i in range(n)], 'kem_mai')
        [thanh((cx + 3.35 / C_(PI / 8) * C_(t), W + 3.35 / C_(PI / 8) * S_(t), z + 1.6), (cx + .12 * C_(t), W + .12 * S_(t), 56.4), .20, .20, 'kem_mai', 6) for t in A]
        for i in range(12): zz = z + 2.6 + i * 1.45; a = 3.35 * (56.4 - zz) / (56.4 - z - 1.6) / C_(PI / 8) + .03; [thanh((cx + a * C_(p), W + a * S_(p), zz), (cx + a * C_(q), W + a * S_(q), zz), .05, .05, 'kem_mai') for p, q in zip(A, A[1:] + A[:1])]
        for g in range(4):
            with khung(cx, W, 90 * g):          # cửa mái nhọn ở bốn mặt chóp
                ban([(-.95, z), (.95, z), (.95, z + 2.6), (0, z + 5.2), (-.95, z + 2.6)], -3.95, -2.3, 'kem_mai'); tam(lo(0, z + .6, 1.0, 2.7, 1.5), [], -3.97, 'toi_'); [thanh((s * 1.15, -4.05, z + 2.45), (0, -4.05, z + 5.6), .16, .22, 'kem_mai') for s in (-1, 1)]; tien(0, -4.05, [(.10, z + 5.4), (.13, z + 5.7), (.02, z + 6.3)], 'kem_mai', 8)
                for s in (-1, 1): tien(s * 3.6, -3.6, [(.42, z), (.42, z + 1.6), (.50, z + 1.7), (.04, z + 4.0)], 'kem_mai', 8)
        tien(cx, W, [(.12, 56.2), (.22, 56.5), (.05, 56.8), (.05, 57.6)], 'chi', 8); hop(cx - .55, cx + .55, W - .05, W + .05, 57.0, 57.12, 'chi')
    w = 4.92; yg = .45; vong = lambda r, z, n=30: [(r * C_(2 * PI * i / n), z + r * S_(2 * PI * i / n)) for i in range(n)]
    with khung(0, yg):
        mat_dung([(-w, 0), (w, 0), (w, 25.2), (0, 30.2), (-w, 25.2)], [dict(x=0, z=.9, w=4.0, h=8.1, kieu='toi', day=2.0, vien=S, b=.62, p=.34, chan=False, m_trong=S)] + [dict(x=x, z=11.0, w=1.05, h=2.8, kieu='kinh', nx=2, nz=4, vien=S, b=.18) for x in (-1.75, 0, 1.75)] + [dict(x=0, z=0, w=0, h=0, P=vong(2.75, 18.4), kieu='toi', day=.8), dict(x=0, z=0, w=0, h=0, P=vong(1.0, 26.2), kieu='ho', day=.2)], G, .5)
        H = [[(1.72 * C_(t) + .50 * C_(u), 18.4 + 1.72 * S_(t) + .50 * S_(u)) for u in [2 * PI * j / 14 for j in range(14)]] for t in [2 * PI * i / 8 + PI / 8 for i in range(8)]] + [[(.62 * C_(u), 18.4 + .62 * S_(u)) for u in [2 * PI * j / 14 for j in range(14)]]]
        tam(vong(2.8, 18.4), H, .08, T); [thanh_lo(h, .08, .35, T) for h in H]; tam(vong(2.7, 18.4), [], .34, 'kinh_co'); vanh_dung(0, 18.4, 2.72, 3.15, -.18, .02, S); vanh_dung(0, 18.4, 4.0, 4.4, -.22, .02, S, 0, 180); dong_ho(0, .06, 26.2, .85); vanh_dung(0, 26.2, 1.0, 1.35, -.14, .02, S)
        for z, h in ((Z[0], .5), (Z[1], .42)): hop(-w, w, -.3, .02, z - h / 2, z + h / 2, S)
        for s in (-1, 1): thanh((s * 5.2, .1, 25.0), (0, .1, 30.5), .9, .42, S); [bau(s * (4.7 - .47 * i), -.22, 24.9 + .478 * i, .13, .1, .15, S, 6, 4) for i in range(9)]
        [tien(s * (2.45 + .34 * j), -.45, [(.18, 1.1), (.14, 1.3), (.13, 5.0), (.22, 5.6), (.22, 5.8)], S, 10) for s in (-1, 1) for j in (0, 1, 2)]; hop(-2, 2, .9, 1.02, .9, 5.6, 'go_cua'); [hop(a, b_, -.4, .02, 0, 1.1, S) for a, b_ in ((-w, -2.1), (2.1, w))]; _thanh_gia(0, .1, 30.4, 2.0)
    bac_thang(-13.5, 13.5, 0, 5, .9, 'da_hoa', .36, .1)
    # thân nhà thờ: gian giữa, hai gian bên, cánh ngang, hậu cung
    y1, ya, yb, yc = 2 * W, 42.6, 55.9, 74.0; hg, hb, H, R = 5.4, 12.9, 19.4, 27.2
    for s in (-1, 1):
        for a, b_, kn in ((y1, ya, 6), (yb, yc, 3)):
            L = b_ - a
            with khung(s * hb, (a + b_) / 2, 90 * s):
                C = []
                for i in range(kn): x = -L / 2 + L * (i + .5) / kn; C += [dict(x=x + e * .62, z=2.4, w=.8, h=4.2, kieu='kinh', nx=2, nz=6, vien=S, b=.14, p=.06) for e in (-1, 1)] + [dict(x=x, z=0, w=0, h=0, P=[(x + .45 * C_(t), 7.6 + .45 * S_(t)) for t in [2 * PI * j / 14 for j in range(14)]], kieu='toi')]
                mat_dung((-L / 2, L / 2, 0, 9.2), C, G, .4); hop(-L / 2, L / 2, -.25, .02, 0, 1.0, S); hop(-L / 2, L / 2, -.35, .02, 9.0, 9.5, S)
                for i in range(kn + 1): x = -L / 2 + L * i / kn; hop(x - .45, x + .45, -.95, .02, 0, 6.2, S); khoi([(x - .45, -.95, 6.2), (x + .45, -.95, 6.2), (x + .45, .02, 6.2), (x - .45, .02, 6.2), (x - .45, .02, 8.4), (x + .45, .02, 8.4)], [(0, 1, 5, 4), (1, 2, 5), (0, 4, 3)], S); x0 = L / 2 if s > 0 else -L / 2
            mai_phang([(s * (hb + .5), b_ if s < 0 else a, 9.4), (s * (hb + .5), a if s < 0 else b_, 9.4), (s * hg, a if s < 0 else b_, 13.4), (s * hg, b_ if s < 0 else a, 13.4)], 'ngoi_do')
            with khung(s * hg, (a + b_) / 2, 90 * s):
                C = [dict(x=-L / 2 + L * (i + .5) / kn + e * .72, z=14.4, w=.95, h=3.4, kieu='kinh', nx=2, nz=4, vien=S, b=.16, p=.08) for i in range(kn) for e in (-1, 1)]; mat_dung((-L / 2, L / 2, 13, H), C, G, .4); hop(-L / 2, L / 2, -.35, .02, H - .4, H + .1, S)
                for i in range(kn + 1): x = -L / 2 + L * i / kn; hop(x - .35, x + .35, -.35, .02, 13, H, S)
        mai_phang([(s * (hg + .5), yc if s < 0 else y1 - .5, H), (s * (hg + .5), y1 - .5 if s < 0 else yc, H), (0, y1 - .5 if s < 0 else yc, R), (0, yc if s < 0 else y1 - .5, R)], 'ngoi_do')
        with khung(s * 17.05, (ya + yb) / 2, 90 * s):       # đầu hồi cánh ngang
            q = (yb - ya) / 2; C = [dict(x=x, z=3, w=1.0, h=5, kieu='kinh', nx=2, nz=6, vien=S, b=.18) for x in (-2, 0, 2)] + [dict(x=x, z=12.2, w=1.0, h=4.4, kieu='kinh', nx=2, nz=5, vien=S, b=.18) for x in (-3.4, -1.15, 1.15, 3.4)] + [dict(x=0, z=0, w=0, h=0, P=vong(.95, 20.6, 20), kieu='toi')]
            mat_dung([(-q, 0), (q, 0), (q, H), (0, R + .3), (-q, H)], C, G, .5); vanh_dung(0, 20.6, .95, 1.3, -.12, .02, S)
            for z in (10.4, H - .6): hop(-q, q, -.3, .02, z, z + .5, S)
            for e in (-1, 1): hop(e * q - .7, e * q + .7, -.7, .5, 0, H - 2, S); hop(e * q - .5, e * q + .5, -.4, .5, H - 2, H + 1.4, S); thanh((e * (q + .2), .1, H), (0, .1, R + .6), .8, .4, S)
            _thanh_gia(0, .1, R + .5, 1.6)
        for y, g in ((ya, 0), (yb, 180)):
            with khung(s * (hg + 17.05) / 2, y, g): L = (17.05 - hg) / 2; mat_dung((-L, L, 0, H), [dict(x=x, z=13, w=1.0, h=3.6, kieu='kinh', nx=2, nz=4, vien=S, b=.16) for x in (-2.6, 2.6)], G, .4); hop(-L, L, -.35, .02, H - .4, H + .1, S)
        ym = (ya + yb) / 2; q = (yb - ya) / 2 + .4; A = [(s * 17.0, ym - q, H), (0, ym - q, H), (0, ym, R), (s * 17.0, ym, R)]; mai_phang(A if s < 0 else [A[1], A[0], A[3], A[2]], 'ngoi_do'); A = [(0, ym + q, H), (s * 17.0, ym + q, H), (s * 17.0, ym, R), (0, ym, R)]; mai_phang(A if s < 0 else [A[1], A[0], A[3], A[2]], 'ngoi_do')
    thanh((0, y1, R + .1), (0, yc, R + .1), .35, .3, 'ngoi_do', 8); thanh((-17, (ya + yb) / 2, R + .1), (17, (ya + yb) / 2, R + .1), .35, .3, 'ngoi_do', 8)
    def mui(cx, cy, r, z0, z1, zr, rr, a0, a1, n, w_, zc, hc, tru_=True):
        """Tường nhiều cạnh theo cung, có cửa vòm từng cạnh và mái nan quạt."""
        for i in range(n):
            t0, t1 = [math.radians(a0 + (a1 - a0) * (i + j) / n) for j in (0, 1)]; tm = (t0 + t1) / 2; L = r * S_((t1 - t0) / 2); d = r * C_((t1 - t0) / 2)
            with khung(cx + d * C_(tm), cy + d * S_(tm), math.degrees(tm) + 90):
                mat_dung((-L, L, z0, z1), [dict(x=0, z=zc, w=w_, h=hc, kieu='kinh', nx=2, nz=4, vien=S, b=.15, p=.07)], G, .35); hop(-L - .1, L + .1, -.35, .02, z1 - .4, z1 + .05, S); tru_ and [hop(e * L - .28, e * L + .28, -.30, .1, z0, z1 - .3, S) for e in (-1, 1)]
            P = lambda q, t, z: (cx + q * C_(t), cy + q * S_(t), z); mai_phang([P(r + .55, t0, z1), P(r + .55, t1, z1)] + ([P(rr, t1, zr), P(rr, t0, zr)] if rr > .3 else [P(0, t0, zr)]), 'ngoi_do'); thanh(P(r + .5, t0, z1 + .1), P(max(rr, .05), t0, zr + .1), .28, .2, 'ngoi_do', 6)
    mui(0, yc, hg + .1, 12.5, H, R, 0, 0, 180, 7, 1.0, 14.4, 3.4); mui(0, yc, 10.8, 0, 9.0, 13.2, hg, 0, 180, 7, 1.0, 5.2, 2.6)
    for i in range(5): t = math.radians(18 + 36 * i); mui(11.6 * C_(t), yc + 11.6 * S_(t), 3.0, 0, 6.4, 8.8, 0, math.degrees(t) - 100, math.degrees(t) + 100, 5, .8, 2.6, 2.4)
    hop(-hb + .3, hb - .3, y1, yc, .2, 8.5, 'toi_'); hop(-hg + .4, hg - .4, y1, yc, 8, H - .4, 'toi_')
def duc_me(x, y, goc=0):
    """Tượng Đức Mẹ Hòa Bình trước nhà thờ."""
    with khung(x, y, goc): tien(0, 0, [(2.6, 0), (2.6, .35), (2.1, .40), (2.1, .75), (1.25, .85), (1.2, 1.2), (1.05, 1.4), (1.05, 2.6), (1.2, 2.75), (1.2, 3.0)], 'da_do', 40); bau(0, 0, 3.1, .95, .9, .35, 'da_cam', 20, 8); tuong_nguoi(0, 0, 3.15, 4.2, 'da_cam')

# ---------------- UBND Thành phố
def ubnd():
    """Trụ sở UBND TP. Hồ Chí Minh: khối giữa có hiên vòm, hai lầu mái ngói, tháp đồng hồ, hai cánh dài."""
    G, T = 'ub_vang', 'trang_co'; X = 7.0        # tâm khối giữa lệch so với tâm đường bao
    def dai_cua(x0, x1, z, n, ca=9.6, kieu=0, chan=True):
        p = (x1 - x0) / n; C = [dict(x=x0 + p * (i + .5), z=.9, w=1.5, h=2.9, vom=1 if kieu else .25, vien=T, b=.18, p=.07, chan=False) for i in range(n)] + [dict(x=x0 + p * (i + .5), z=5.7, w=1.35, h=2.45, vom=0, vien=T, b=.18, p=.08) for i in range(n)]; mat_dung((x0, x1, 0, ca), C, G)
        hop(x0, x1, -.12, .02, 0, .7, 'da_hoa'); [hop(x0, x1, -.05, .02, q, q + .08, T) for q in (1.5, 2.2, 2.9, 3.6)]; hop(x0, x1, -.22, .02, 4.55, 4.75, T); hop(x0, x1, -.30, .02, 4.75, 4.95, T)
        for i in range(n + 1): x = min(x1 - .3, max(x0 + .3, x0 + p * i)); tru_ap(x, 4.95, 8.75, .5, .12, T)
        for i in range(n): x = x0 + p * (i + .5); ban([(x - .95, 8.38), (x + .95, 8.38), (x, 8.80)], -.22, .02, T)
    for x0, x1, ca, n in ((X - 36, X - 13.4, 9.6, 8), (X + 13.4, X + 36, 9.6, 8), (-99.4, X - 36, 8.2, 19), (X + 36, 99.4, 8.2, 16)):
        with khung(0, 2.4 if ca > 9 else 3.4):
            dai_cua(x0, x1, 0, n, ca - .2); P = [(x0, 0), (x1, 0)]; phao([(x0, 0), (x1, 0), (x1, 12), (x0, 12)], co_phao(ca - .7, .9, .60), T); day_con(x0 + .3, x1 - .3, ca - .50, .22, .16, .34, T, .5)
            ca > 9 and lan_can((x0, -.2), (x1, -.2), ca + .2, .95, T, True, .30, (x1 - x0) / n); mai_hoi(x0, x1, 0, 12, ca + .3, 3.0, 'ngoi_cam', .1 if ca < 9 else -.9); lt([(x0 + .8, .8), (x1 - .8, .8), (x1 - .8, 11.4), (x0 + .8, 11.4)], .1, ca - .5, 'toi_')
            with khung((x0 + x1) / 2, 12, 180): tam(cn(-(x1 - x0) / 2, (x1 - x0) / 2, 0, ca), [], 0, G)
            for x, g in ((x0, 270), (x1, 90)):
                with khung(x, 6, g): tam(cn(-6, 6, 0, ca), [], 0, G)
    with khung(X, 0):
        # hai lầu bên
        for s in (-1, 1):
            c_ = s * 10.2; h = 3.3
            def lau(i, w):
                t = i == 0; mat_dung((-w, w, 0, 13.2), [dict(x=0, z=.9, w=2.0, h=3.3, vien=T, b=.28, p=.12, chan=False), dict(x=0, z=5.6, w=2.4, h=4.1, kieu='toi', day=1.4, vien=T, b=.30, p=.14, chan=False)] if t else [dict(x=0, z=5.7, w=1.35, h=2.6, vien=T, b=.2)], G)
                hop(-w, w, -.18, .02, 0, .8, 'da_hoa'); [hop(-w, w, -.07, .02, q, q + .10, T) for q in (1.4, 2.1, 2.8, 3.5)]; hop(-w, w, -.32, .02, 4.6, 5.0, T); [tru_ap(e * (w - .42), 5.0, 10.3, .62, .22, T, .5) for e in (-1, 1)]; hop(-w, w, -.34, .02, 10.3, 10.75, T); [tru_ap(e * (w - .42), 10.75, 12.7, .6, .18, T, .3) for e in (-1, 1)]
                if t:
                    phu_dieu(0, 11.75, 3.6, 1.7, T, -.10); [cot(e * 1.72, -.42, 5.0, 10.3, .20, T) for e in (-1, 1)]; lan_can((-1.9, -1.15), (1.9, -1.15), 5.0, .95, T, True, .26, 3.8); hop(-2.1, 2.1, -1.35, 0, 4.72, 5.02, T); [phu_dieu(e * 1.5, 4.3, .5, .8, T, -.5) for e in (-1, 1)]; ban([(-2.3, 10.75), (2.3, 10.75), (0, 11.3)], -.40, 0, T) if False else None; vong_hoa(-1.4, 1.4, 10.05, .3, T, -.1)
            bon_mat(c_, h, h, h, lau); P = cn(c_ - h, c_ + h, 0, 2 * h); phao(P, co_phao(12.7, 1.1, .8), T); bon_mat(c_, h, h, h, lambda i, w: day_con(-w + .2, w - .2, 12.98, .25, .18, .45, T, .45))
            a, z0, z1, k = h + .3, 13.8, 17.6, 1.45      # mái ngói bốn dốc cụt
            for g in range(4):
                with khung(c_, h, 90 * g): mai_phang([(-a, -a, z0), (a, -a, z0), (k + .35, -k, z1), (-k - .35, -k, z1)], 'ngoi_do', .28); thanh((-a, -a, z0), (-k - .3, -k, z1), .28, .28, T, 8)
            hop(c_ - k - .4, c_ + k + .4, h - k - .15, h + k + .15, z1 - .05, z1 + .22, T); lan_can((c_ - k - .1, h - k), (c_ + k + .1, h - k), z1 + .2, .7, T, True, .25, 3.4); [tien(c_ + e * (k + .2), h - k, [(.18, z1 + .9), (.22, z1 + 1.1), (.05, z1 + 1.9)], T, 8) for e in (-1, 1)]
            [tien(c_ + e * (h + .55), -.55, [(.24, 13.8), (.24, 14.1), (.12, 14.2), (.27, 14.6), (.05, 15.2)], T, 10) for e in (-1, 1)]
        # hiên giữa cong nhẹ, năm nhịp vòm, cột đôi
        A = [(-6.9, -.5), (-4.25, -1.6), (-1.42, -2.15), (1.42, -2.15), (4.25, -1.6), (6.9, -.5)]
        for (ax, ay), (bx, by) in zip(A, A[1:]):
            L = math.hypot(bx - ax, by - ay) / 2
            with khung((ax + bx) / 2, (ay + by) / 2, math.degrees(math.atan2(by - ay, bx - ax))):
                mat_dung((-L, L, 0, 4.7), [dict(x=0, z=.75, w=1.75, h=3.3, kieu='kinh', nx=2, nz=4, vien=T, b=.24, p=.12, chan=False, mk='chop')], G); [hop(-L, L, -.08, .02, q, q + .10, T) for q in (.7, 1.4, 2.1, 2.8, 3.5)]; phu_dieu(0, 4.3, .8, .6, T, -.12)
                mat_dung((-L, L, 5.0, 9.4), [dict(x=0, z=5.0, w=2.0, h=3.7, kieu='ho', day=.45, vien=T, b=.22, p=.10, chan=False)], G); lan_can((-L, -.05), (L, -.05), 5.0, .95, T, False, .25, 2 * L); hop(-L, L, 1.9, 2.0, 5, 9.4, 'ub_vang'); [hop(-L * .5 - .5, -L * .5 + 1.1, 1.82, 1.9, 5.1, 7.8, 'chop')]
        [cot(x + e * .22, y - .32, 5.0, 9.35, .19, T) for x, y in A for e in (-1, 1)]; [hop(x - .5, x + .5, y - .62, y + .1, 0, 5.0, G) for x, y in A]; [phu_dieu(x, 4.1, .7, 1.0, T, y - .66) for x, y in A]
        Pn = A + [(6.9, 3), (-6.9, 3)]; lt(Pn, 4.65, 5.0, T); phao(A, co_phao(9.35, 1.1, .85), T, False); lt([(x, y - .1) for x, y in A] + [(6.9, 6), (-6.9, 6)], 10.2, 10.45, T); [lan_can(p, q, 10.45, .95, T, True, .25, 3) for p, q in zip(A, A[1:])]
        # tầng áp mái và đỉnh tháp đồng hồ
        hop(-6.9, 6.9, 2.2, 9, 5, 12.6, G); phao(cn(-6.9, 6.9, 2.2, 9), co_phao(12.2, .8, .6), T); [(phu_dieu(x, 11.5, 2.4, 1.2, T, 2.1)) for x in (-4.6, 4.6)]; mai_hoi(-6.9, 6.9, 2.6, 9, 13.0, 2.2, 'ngoi_do', .1)
        ban([(-4.4, 12.9), (4.4, 12.9), (3.0, 14.2), (1.9, 15.6), (-1.9, 15.6), (-3.0, 14.2)], 1.9, 3.0, T); phu_dieu(0, 14.0, 6.6, 2.4, T, 1.85); [tuong_nguoi(s * 2.6, 1.55, 12.95, 2.3, T, 'xuoi', s * 12) for s in (-1, 1)]; [tuong_nguoi(s * 1.1, 1.5, 13.1, 1.7, T, 'chap') for s in (-1, 1)]
        yt = 4.3
        bon_mat(0, yt, 1.95, 1.95, lambda i, w: (mat_dung((-w, w, 12.5, 20.0), [], G), [tru_ap(e * (w - .28), 15.6, 19.6, .42, .14, T, .35) for e in (-1, 1)], dong_ho(0, -.05, 17.7, .80, 'nh_trang'), vanh_dung(0, 17.7, .9, 1.12, -.16, 0, T), vong_hoa(-1.0, 1.0, 19.3, .25, T), phu_dieu(0, 16.0, 1.8, .7, T))); P = cn(-1.95, 1.95, yt - 1.95, yt + 1.95); phao(P, co_phao(19.6, .9, .7), T); bon_mat(0, yt, 1.95, 1.95, lambda i, w: day_con(-w + .1, w - .1, 19.8, .22, .14, .4, T, .38))
        for g in range(4):
            with khung(0, yt, 90 * g): lan_can((-2.2, -2.2), (2.2, -2.2), 20.5, .75, T, True, .24, 4.4); [tien(-2.2, -2.2, [(.16, 21.2), (.20, 21.5), (.04, 22.1)], T, 8)]; mat_dung((-1.35, 1.35, 20.4, 23.6), [dict(x=0, z=20.6, w=1.35, h=2.6, kieu='ho', day=.35, vien=T, b=.16, chan=False)], G); [tru_ap(e * 1.2, 20.4, 23.6, .3, .10, T, .25) for e in (-1, 1)]
        phao(cn(-1.35, 1.35, yt - 1.35, yt + 1.35), co_phao(23.4, .6, .5), T); lt(cn(-1.8, 1.8, yt - 1.8, yt + 1.8), 23.9, 24.02, T); tien(0, yt, [(1.35, 24.0), (1.30, 24.5), (1.0, 25.2), (.75, 25.4), (.75, 26.3), (.9, 26.4), (.62, 26.8), (.22, 27.4), (.09, 27.7), (.07, 34.0)], T, 20); sao_co(0, yt, 33.9, 3.3)
        bac_thang(-8.2, 8.2, -2.9, 4, .7, 'da_hoa', .36, .3)

# ---------------- Nhà hát Thành phố
def nha_hat():
    """Nhà hát Thành phố: vòm lớn giữa mặt tiền, hai nữ thần đỡ ban công, tượng cánh thiên thần trên đỉnh."""
    T, B, N, Y = 'nh_trang', 'nh_be', 'nh_nau', 2.2; w, hc = 16.15, 13.6
    def chan_nha(P): phao(P, [(0, 0), (.30, 0), (.30, 1.9), (.22, 2.0)], N); phao(P, [(.22, 2.0), (.24, 2.8), (.32, 2.85), (.32, 3.1), (.12, 3.2), (.12, 3.9), (0, 4.0)], T)
    # hai bên mặt tiền
    for s in (-1, 1):
        with khung(s * 13.2, 1.3):
            mat_dung((-2.95, 2.95, 0, hc), [dict(x=-s * .1, z=6.0, w=2.2, h=4.6, kieu='kinh', nx=3, nz=5, vien=T, b=.30, p=.14)], T); [hop(e - .42, e + .42, -.10, .02, 4.0, 12.2, B) for e in (-2.45, 2.45)]; vong_hoa(-1.1 - s * .1, 1.1 - s * .1, 5.75, .28, T); phu_dieu(-s * .1, 12.6, 2.0, .7, T); phu_dieu(-s * .1, 10.95, .7, .6, T, -.18)
        with khung(s * 8.0, 0):           # khối nhô hai bên vòm: mảng phù điêu và cột đôi
            mat_dung((-2.25, 2.25, 0, hc), [], T); hop(-2.25, 2.25, -.02, 0, 4.0, 12.3, B)
            q = s * .95; hop(q - .85, q + .85, -.10, .02, 4.6, 11.9, T); hop(q - .66, q + .66, -.13, -.06, 4.8, 11.7, T); phu_dieu(q, 9.6, 1.35, 3.2, T, -.16); bau(q, -.22, 9.7, .34, .10, .46, T, 14, 8); phu_dieu(q, 5.6, 1.4, 1.7, T, -.18); phu_dieu(q, 12.7, 1.5, .8, T)
        with khung(s * 5.25, 0): hop(-.95, .95, -.75, .4, 0, 2.0, N); hop(-.95, .95, -.75, .4, 2.0, 4.0, T); [cot(e, -.30, 4.0, 12.3, .36, B if e else T) for e in (-.45, .45)]; hop(-.95, .95, -.78, .4, 12.3, 13.6, T); phu_dieu(0, 12.9, 1.5, .9, T, -.80)
        hop(s * 10.2 - .02, s * 10.2 + .02, 0, 1.4, 0, hc, T)
    # vòm lớn: mảng tường giữa có lỗ vòm, gờ vòm nhiều lớp
    R, zc = 4.3, 13.4; Pn = [(-6.4, 12.3), (-R, 12.3)] + [(-R * C_(PI * i / 28), zc + R * S_(PI * i / 28)) for i in range(29)] + [(R, 12.3), (6.4, 12.3)] + [(6.4 * C_(PI * i / 28), zc + 6.4 * S_(PI * i / 28)) for i in range(29)]
    n = 28; 
    for r0, r1, y0, m in ((R, 4.75, -.45, T), (4.75, 5.75, -.62, T), (5.75, 6.4, -.95, T)): vanh_dung(0, zc, r0, r1, y0, 3.2, m, 0, 180, 40)
    [hop(s * 5.35 - 1.05, s * 5.35 + 1.05, -.45, 3.0, 12.3, zc + .02, T) for s in (-1, 1)]; [bau(5.25 * C_(t), -.66, zc + 5.25 * S_(t), .26, .14, .26, T, 8, 5) for t in [PI * (i + .5) / 17 for i in range(17)]]
    vanh_dung(0, zc, R - .02, R, -.4, 5.0, T, 0, 180, 40); [hop(s * R - .04, s * R + .04, -.4, 5.0, 3.0, zc, T) for s in (-1, 1)]
    # đáy hốc vòm: tầng cửa dưới, ban công, ba cửa kính, tranh bán nguyệt
    with khung(0, Y):
        mat_dung([(-R, Y * 0 + 2.9), (R, 2.9), (R, zc)] + [(R * C_(PI * i / 28), zc + R * S_(PI * i / 28)) for i in range(1, 28)] + [(-R, zc)], [dict(x=x, z=2.95, w=2.1, h=4.0, vom=0, kieu='kinh', nx=2, nz=2, mk='khung_kinh') for x in (-2.7, 0, 2.7)] + [dict(x=x, z=8.6, w=2.1, h=4.1, vom=.45, kieu='kinh', nx=3, nz=4, vien=T, b=.18, chan=False) for x in (-2.7, 0, 2.7)], B, .3)
        [cot(x, -.22, 8.6, 12.9, .17, T) for x in (-1.35, 1.35)]; hop(-R, R, -.35, .02, 12.9, 13.3, T); vanh_dung(0, 13.3, 1.75, 2.0, -.18, 0, T, 0, 180); vanh_dung(0, 13.3, 3.35, 3.7, -.22, 0, T, 0, 180); [phu_dieu(2.65 * C_(t), 13.3 + 2.65 * S_(t), 1.1, .9, T, -.06) for t in [PI * (i + .5) / 6 for i in range(6)]]; ban([(1.7 * C_(PI * i / 20), 13.32 + 1.7 * S_(PI * i / 20)) for i in range(21)], -.04, 0, 'da_vang'); phu_dieu(0, 14.0, 2.2, 1.0, T, -.05)
    hop(-R, R, .0, Y + .1, 7.35, 7.75, T); hop(-R - .1, R + .1, -.55, Y + .1, 7.75, 8.15, T); phu_dieu(0, 7.75, 2.0, .7, T, -.58); [hop(x - .02, x + .02, -.42, -.38, 8.15, 9.1, 'chi') for x in [-R + .13 * i for i in range(67)]]; hop(-R, R, -.45, -.35, 9.08, 9.16, 'chi'); [cuon(-R + .55 + 1.08 * i, 8.62, .26, 'chi', (-1) ** i, 0, -.42, .10) for i in range(8)]
    for x in (-1.75, 1.75): hop(x - .42, x + .42, -.15, .75, 2.9, 3.9, 'da_hoa'); tuong_nguoi(x, .3, 3.9, 3.45, T, 'do')
    # đỉnh vòm: khiên và hai thiên thần dang cánh
    phu_dieu(0, zc + 6.5, 3.6, 2.2, T, -.95); bau(0, -.7, zc + 6.9, .85, .5, 1.15, T, 20, 10); [tuong_nguoi(s * 1.15, -.55, zc + 6.1, 2.5, T, 'dang', s * 22, True) for s in (-1, 1)]; tien(0, -.6, [(.35, zc + 7.9), (.42, zc + 8.1), (.2, zc + 8.4), (.05, zc + 8.8)], T, 10)
    # thân nhà hát phía sau
    w2 = w - .1; y0, y1 = 1.3, 64.8
    for s in (-1, 1):
        with khung(s * w, (y0 + y1) / 2, 90 * s):
            L = (y1 - y0) / 2; k = 11; X = [-L + 2 * L * (i + .5) / k for i in range(k)]; mat_dung((-L, L, 0, hc), [dict(x=x, z=4.6, w=1.7, h=3.1, vom=0, kieu='kinh', nx=2, nz=3, vien=T, b=.2) for x in X] + [dict(x=x, z=8.8, w=1.8, h=3.3, kieu='kinh', nx=2, nz=4, vien=T, b=.24, p=.1) for x in X], T); [hop(x - .4, x + .4, -.14, .02, 4.0, 12.2, B) for x in [-L + .4 + (2 * L - .8) * i / k for i in range(k + 1)]]; hop(-L, L, -.2, .02, 8.2, 8.5, T)
    with khung(0, y1, 180): mat_dung((-w, w, 0, hc + 4), [], T)
    for P in ([(-w, y1), (-w, y0), (-10.2, y0), (-10.2, 0), (-6.3, 0)], [(6.3, 0), (10.2, 0), (10.2, y0), (w, y0), (w, y1)]):
        phao(P, co_phao(hc - .5, 1.3, .95), T, False); phao(P, [(0, 0), (.30, 0), (.30, 1.9), (.22, 2.0), (0, 2.0)], N, False); phao(P, [(0, 2.0), (.24, 2.05), (.24, 2.8), (.34, 2.85), (.34, 3.1), (.14, 3.2), (.14, 3.9), (0, 4.0)], T, False); phao(P, go_(12.2, .25, .22), T, False)
        for a, b_ in zip(P, P[1:]): Vector((b_[0] - a[0], b_[1] - a[1])).length > 2 and lan_can((a[0], a[1]), (b_[0], b_[1]), hc + .8, 1.25, T, True, .30, 3.9)
    hop(-w + .5, w - .5, y0 + .5, y1 - .5, hc + .3, hc + .75, T)
    def mansard(x0, x1, ya, yb, z0, z1, d=2.0):
        for g, L, q in ((0, 0, 0),):
            A = [(x0, ya, z0), (x1, ya, z0), (x1, yb, z0), (x0, yb, z0)]; E = [(x0 + d, ya + d, z1), (x1 - d, ya + d, z1), (x1 - d, yb - d, z1), (x0 + d, yb - d, z1)]; [mai_phang([A[i], A[(i + 1) % 4], E[(i + 1) % 4], E[i]], 'ngoi_man', .28) for i in range(4)]; khoi(E, [(0, 1, 2, 3)], 'ngoi_man'); [thanh(E[i], E[(i + 1) % 4], .25, .22, 'ngoi_man', 8) for i in range(4)]
    mansard(-14.6, 14.6, 3.2, 63, hc + .7, 18.6, 1.9); mansard(-9.6, 9.6, 3.4, 40, hc + .7, 20.4, 1.7); [tien(x, y, [(.05, 18), (.03, z)], 'chi', 6) for x, y, z in ((-11.5, 6, 24.5), (11.5, 6, 24.5), (0, 4, 25.5))]
    hop(-w + .8, w - .8, 5, y1 - 1, .1, hc, 'toi_'); hop(-R, R, 0, 5.0, 2.7, 2.95, 'da_hoa'); hop(-4.3, 4.3, -.75, 0, 0, 2.93, 'da_hoa')
    bac_thang(-7.2, 7.2, -.75, 17, 2.92, 'da_hoa', .33, .20); [hop(s * 11.2 - .9, s * 11.2 + .9, -5.2, -3.9, 0, .5, 'da_hoa') for s in (-1, 1)]

# ---------------- bối cảnh khu trung tâm TP.HCM, tính trong khung của công trình k
def trung_tam(k, r=560, bo=(), trong_=None):
    """trong_: đa giác trong khung công trình không đặt cây, để khỏi che mặt chính."""
    (cx, cy), g, lui = DAT[k]; a = math.radians(-g); q = khung(-(cx * C_(a) - cy * S_(a)), -(cx * S_(a) + cy * C_(a)) + lui, -g); X, Y = cx + lui * C_(math.radians(g - 90)), cy + lui * S_(math.radians(g - 90)); xa = lambda P: math.hypot(sum(p[0] for p in P) / len(P) - X, sum(p[1] for p in P) / len(P) - Y); A = D; KH2 = KHU.get(k, 'trung_tam')
    M.update(song=nhieu('song', (.075, .066, .040), (.105, .090, .055), .15, .10), mai_ton=vl('mai_ton', (.33, .35, .37), .5, .3), mai_ngoi=vl('mai_ngoi', (.30, .11, .055), .8), mai_bt=vl('mai_bt', (.27, .265, .25), .9), mai_xam=vl('mai_xam', (.16, .20, .24), .6), nen_tp=nhieu('nen_tp', (.17, .165, .155), (.22, .21, .195), .12, .95), nhua_tp=nhieu('nhua_tp', (.055, .057, .060), (.075, .077, .080), .5, .9), ch_go=vl('ch_go', (.40, .41, .42), .7), ch_khe=vl('ch_khe', (.045, .055, .07), .3), sb_ch=tuong_cua('sb_ch', (.19, .205, .22), (.03, .05, .07), (.09, .12, .15), 2.5, 3.4, .72, .56)); M['nhua_tp']['be_mat'] = 'nhua_duong'
    m_ = MAY[k][0]; g_ = math.radians(g); MT = (X + m_[0] * C_(g_) - m_[1] * S_(g_), Y + m_[0] * S_(g_) + m_[1] * C_(g_))
    with q:
        TB_ = k in LS_.TU_BO; TB_ or lt(tron((X, Y), 2700, 96), -2.0, -.16, NEN.get(KH2, 'nen_tp')); doi_xa(X, Y, KH2); TB_ or bo_song(A['nuoc'][KH2], X, Y, KH2)       # TU_BO: công trình tự dựng bờ và mặt nước
        for P in [] if TB_ else A['nuoc'][KH2]: lt([tuple(p) for p in P], -1.4, -.12, 'song')
        for P in A['cong_vien'][KH2]: lt([tuple(p) for p in P], -.6, .04, 'co'); xa(P) < 260 and dai([tuple(p) for p in P], .22, -.1, .16, 'da', kin=True)
        DG = A['duong'][KH2]
        if k in CT4:                               # bỏ đoạn đường nằm trong công trình đã dựng, giữ các đoạn liền nhau thành một dải
            T_ = []
            for e in DG:
                if not e['cau'] and k != 'tan_son_nhat': T_.append(e); continue
                run = []
                PC = [e['p'][0]] + [[p[0] + (q[0] - p[0]) * t / m, p[1] + (q[1] - p[1]) * t / m] for p, q in zip(e['p'], e['p'][1:]) for m in [max(1, int(math.dist(p, q) // 14))] for t in range(1, m + 1)]
                for a_, b_ in zip(PC, PC[1:]):
                    if trung_khoi([a_, b_], k, ()): len(run) > 1 and T_.append(dict(e, p=run)); run = []
                    else: run = (run or [a_]) + [b_]
                len(run) > 1 and T_.append(dict(e, p=run))
            DG = T_
        for i, e in enumerate(DG):
            z = -.02 + (i % 9) * .0025 + (6.5 * e['cau'] if e['cau'] else 0); gan = min(math.hypot(p[0] - X, p[1] - Y) for p in e['p']) < 300
            if gan and e['l'] != 'pedestrian' and not e['cau']: dai([tuple(p) for p in e['p']], e['w'] + 6.4, -.14, .045 + (i % 5) * .001, 'lat_san'); z += .075
            dai([tuple(p) for p in e['p']], e['w'], z - .3, z, 'lat_san' if e['l'] == 'pedestrian' else 'nhua_tp')
            if k in CT4 and e['cau'] and gan:          # cầu cạn: lan can, trụ
                PT_ = [Vector((*p, z)) for p in e['p']]; [quet(PT_, [(q_ - .18, -.9), (q_ + .18, -.9), (q_ + .18, .9), (q_ - .18, .9)], 'bt_cau') for q_ in (-e['w'] / 2, e['w'] / 2)]; quet(PT_, [(-e['w'] / 2, -1.0), (e['w'] / 2, -1.0), (e['w'] / 2, -.35), (-e['w'] / 2, -.35)], 'bt_cau')
                [tien(*p2, [(.8, -1), (.8, z - .9)], 'bt_cau', 12) for p2 in e['p'][1:-1:2]]
            if e['w'] >= 10 and gan and e['l'] != 'pedestrian':
                for (x0, y0), (x1, y1) in zip(e['p'], e['p'][1:]):
                    L = math.hypot(x1 - x0, y1 - y0); u = ((x1 - x0) / max(L, .1), (y1 - y0) / max(L, .1)); [dai([(x0 + u[0] * s, y0 + u[1] * s), (x0 + u[0] * min(L, s + 2), y0 + u[1] * min(L, s + 2))], .13, z, z + .008, 'trang') for s in range(1, int(L) - 1, 5)]
        RO = [(sum(p[0] for p in e['bao']) / len(e['bao']), sum(p[1] for p in e['bao']) / len(e['bao'])) for e in A['quanh'][KH2] if not e['uoc']]; TH = THAP.get(KH2)
        for i, e in enumerate(A['quanh'][KH2]):
            P = [tuple(p) for p in e['bao']]
            if e['id'] in {ID[k], *(ID[b_] for b_ in bo)} or e['id'] in BO_QUA or trung_khoi(P, k, bo): continue
            if e['uoc'] and min(math.dist(p, MT) for p in P) < 24: continue          # sát chỗ đặt máy ảnh
            if e['cao'] < 1.3: lt(TV.nghich(P), -.2, max(.35, e['cao']), 'da_hoa'); continue          # bệ, bồn
            if e['uoc'] and any(trong(P, *q_) for q_ in RO if math.hypot(q_[0] - P[0][0], q_[1] - P[0][1]) < 90): continue          # đường bao trùm lên phần đã có chiều cao thật
            if k in CT4 and e['uoc'] and any(trong(q_, sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P)) for q_ in A['nuoc'][KH2]): continue          # nhà bè trên sông
            if e['uoc'] and xa(P) < 75 and khung_dai(P)[2] * khung_dai(P)[3] * 4 < 60: continue
            if TH and (e['uoc'] or KH2 == 'hoi_an') and xa(P) < TH[0] and khung_dai(P)[2] < 45: nha_ngoi(P, min(TH[1], max(3.4, e['cao'])), i * 7 + int(abs(P[0][0])), TH[2]); continue
            if k in ('lang_bac', 'quoc_hoi', 'mot_cot') and not e['uoc'] and abs(e['cao'] - 5.2) < .1: lt(TV.nghich(P), -.2, 5.2, 'granit_s'); continue
            if xa(P) < 210 and e['cao'] < 60 and not e['day'] and e['cao'] > 5: nha_gan(P, e['cao'], i * 7 + int(abs(P[0][0]))); continue
            TV.chung_cu_cao(P, -.9, e['cao']) if e.get('ch') and len(P) < 14 else TV.nha(P, e['day'] - (.9 if not e['day'] else 0), max(e['cao'], e['day'] + 2), i * 7 + int(abs(P[0][0])))
        for i, (x, y, w, d, h) in enumerate(A['xa'][KH2]): math.hypot(x - X, y - Y) < 2300 and not (KH2 in DOI and (h > 18 or math.hypot(x - X, y - Y) > DOI[KH2][1] - 40 > 0 or KH2 == 'nhat_tan' and y > -1500)) and not (k == 'tan_son_nhat' and y > -500) and TV.nha(cn(x - w / 2, x + w / 2, y - d / 2, y + d / 2), -1.2, h, i)
        for x, y, s in A['cay'][KH2]: r_ = math.hypot(x - X, y - Y); r_ < r and not (trong_ and trong(trong_, (x - X) * C_(a) - (y - Y) * S_(a), (x - X) * S_(a) + (y - Y) * C_(a))) and not any(math.hypot(x - DAT[b_][0][0], y - DAT[b_][0][1]) < 34 for b_ in (k, *bo)) and cay_bong_mat(x, y, ('sao_den', 'dau_rai', 'me_tay')[int(x * 7) % 3] if r_ < 0 else 'xanh', s * (1.25 if r_ < 300 else 1))
        for b_ in bo:
            (u, v), h, l = DAT[b_]
            with khung(u + l * C_(math.radians(h - 90)), v + l * S_(math.radians(h - 90)), h): CT[b_]()
def nha_gan(P, z1, i):
    """Nhà lân cận trong tầm nhìn gần, theo đường bao thật: cửa sổ có khung nổi, gờ tầng, phào mái. Cách chia ô cửa là minh họa."""
    P = TV.nghich(P); m = ('ng_kem', 'ng_trang', 'ng_vang', 'ng_xam', 'ng_hong')[i % 5]; ta = max(1, round(z1 / 3.6)); h = z1 / ta; lt(P, -.5, z1, m); phao(P, co_phao(z1 - .3, .8, .5), 'ng_trang'); ta > 1 and phao(P, go_(h * 1.0 - .1, .2, .14), 'ng_trang'); lt([(p[0], p[1]) for p in P], z1, z1 + .1, ('mai_bt', 'mai_xam')[i % 2]); kinh_to = z1 > 28 and i % 2
    for a, b_ in zip(P, P[1:] + P[:1]):
        a, b_ = Vector(a), Vector(b_); L = (b_ - a).length; n = int((L - .6) / 3.3)
        if n < 1: continue
        with khung(a.x, a.y, math.degrees(math.atan2(b_.y - a.y, b_.x - a.x))):
            for t in range(ta):
                z = t * h
                for j in range(n):
                    x = L * (j + .5) / n; w = 2.7 if kinh_to or t == 0 else 1.35; c0, c1 = (z + .3, z + h - .7) if t == 0 else (z + .9, z + h - .55); khoi([(x - w / 2, -.02, c0), (x + w / 2, -.02, c0), (x + w / 2, -.02, c1), (x - w / 2, -.02, c1)], [(0, 1, 2, 3)], 'kinh_co' if t % 7 or i % 3 else 'chop'); e = .09
                    for x0, x1, z0, zz in ((x - w / 2 - e, x - w / 2, c0, c1), (x + w / 2, x + w / 2 + e, c0, c1), (x - w / 2 - e, x + w / 2 + e, c1, c1 + e), (x - w / 2 - .16, x + w / 2 + .16, c0 - .1, c0), (x - .025, x + .025, c0, c1)): hop(x0, x1, -.10 if zz - z0 < .11 else -.07, .01, z0, zz, 'ng_trang')
BO_QUA = set()
BAO = dict(ba_son=(330, 22), cau_rong=(338, 30), long_bien=(850, 12), nhat_tan=(700, 30), tan_son_nhat=(300, 125), quoc_hoi=(53, 106), nha_hat_ha_noi=(21, 80), ga_da_lat=(36, 15), chua_cau=(11, 11), po_nagar=(8, 17), ngo_mon=(29, 26), duc_ba=(18, 92), buu_dien=(35, 59), ubnd=(100, 30), nha_hat=(17, 66), nha_rong=(18, 28), cho_ben_thanh=(50, 138), ga_ben_thanh=(50, 138), dinh_doc_lap=(44, 77), lang_bac=(21, 37), cot_co=(22, 43), khue_van_cac=(4, 7), mot_cot=(4, 8), thap_rua=(5, 6))
def trung_khoi(P, k, bo):
    """Khối nhà trong dữ liệu bản đồ nằm chồng lên công trình đã dựng riêng."""
    x, y = sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P)
    for q in (k, *bo):
        (u, v), g, l = DAT[q]; g = math.radians(-g); dx, dy = x - u, y - v; X, Y = dx * C_(g) - dy * S_(g), dx * S_(g) + dy * C_(g) + l; w, d = BAO[q]
        if abs(X) < w and (-d if q in CT4 else -4) < Y < d: return True
    return False
CT = dict(duc_ba=duc_ba, buu_dien=buu_dien, ubnd=ubnd, nha_hat=nha_hat, **CT2, **CT3, **CT4)
TROI_MOI, SAN_MOI = {}, {}
for B_ in (LS_, KC_, KT_): CT.update(B_.CT_MOI); BAO.update(B_.BAO_MOI); SAN_MOI.update(B_.SAN_MOI); TROI_MOI.update(B_.TROI_MOI)          # 23 công trình dựng kỹ theo ảnh đối chiếu
DAT.update(KC_.DAT_MOI); CT4.update({k: f for k, f in KT_.CT_MOI.items() if k in CT4})
def san_truoc(k):
    """Sân, vườn, đèn, bồn hoa ngay trước từng công trình."""
    if k in SAN_MOI: return SAN_MOI[k]()
    if k == 'duc_ba':
        lt(cn(-19, 19, -9, 92), -.15, .06, 'lat_san'); P = [(-11, -62), (11, -62), (12, -22), (0, -16), (-12, -22)]; lt(P, -.1, .10, 'co'); dai(P, .28, -.1, .22, 'da', kin=True); duc_me(0, -36); vanh((0, -36), 2.8, 5.2, .02, .13, 'lat_san'); [khom_hoa(6.2 * C_(t), -36 + 6.2 * S_(t), 'hong' if i % 2 else 'vang', .9, .1) for i, t in enumerate([2 * PI * i / 34 for i in range(34)])]; [den_co(x, y) for x in (-14.5, 14.5) for y in (-58, -40, -22)]
    if k == 'buu_dien': san_buu_dien()
    if k == 'ubnd':
        lt(cn(-60, 74, -60, -2), -.15, .05, 'lat_san'); lt(cn(-95, 100, -10, 2.4), -.15, .10, 'da_hoa'); [bui_xen(7 + s * x, -3.2, 1.3) for s in (-1, 1) for x in (15, 19, 23, 27, 31, 35)]; [(tru(7 + s * x, -4.6, .55, 0, .55, 'da_do', 16), khom_hoa(7 + s * x, -4.6, 'vang', 1.1, .5)) for s in (-1, 1) for x in range(12, 37, 4)]; [cau_vua(7 + s * x, -8, .95) for s in (-1, 1) for x in (44, 52, 60, 68)]; [den_co(7 + s * x, -9.4, 5.2) for s in (-1, 1) for x in (12, 26, 40)]
    if k == 'nha_hat':
        lt(cn(-30, 30, -16, 66), -.15, .05, 'lat_san'); [den_co(x, y, 5.0, bong=3) for x, y in ((-19, -8), (19, -8), (-24, 10), (24, 10), (-24, 32), (24, 32))]; [(tru(x, -9.5, .7, 0, .6, 'da_hoa', 20), khom_hoa(x, -9.5, m_, 1.3, .55)) for x, m_ in ((-15, 'hong'), (15, 'hong'), (-17.6, 'vang'), (17.6, 'vang'))]; [bui_xen(s * (17.6 + .1), y, 1.1) for s in (-1, 1) for y in range(8, 60, 4)]
    SAN2.get(k, lambda: None)(); SAN3.get(k, lambda: None)()
def _ga(): CT['cho_ben_thanh']()
SAN2 = dict(ga_ben_thanh=_ga)
# máy ảnh (trong khung công trình), điểm nhìn, tiêu cự, khung hình, hướng nắng so với mặt chính, công trình dựng kèm
MAY = dict(duc_ba=((-34, -84, 13), (1, 0, 25), 30, (4, 5), -140, ('buu_dien',)), buu_dien=((-15, -26, 1.9), (5.5, 0, 11.2), 20, (3, 2), -148, ('duc_ba',)), ubnd=((-6, -45, 5), (6.4, 0, 12.4), 21, (16, 9), -125, ('nha_hat',)), nha_hat=((-15, -44, 5.5), (0, 0, 10.5), 26, (4, 3), -130, ()))
RONG = dict(duc_ba=21, buu_dien=40, ubnd=70, nha_hat=24)
MAY.update(ba_son=((250, 175, 62), (-55, -8, 46), 25, (16, 10), 54, ()), cau_rong=((318, -40, 19), (250, 2, 13.4), 42, (16, 9), -60, ()), long_bien=((-62, -84, 5), (14, 0, 19.5), 25, (16, 9), -110, ()), nhat_tan=((-930, -330, 105), (-60, 0, 30), 27, (16, 9), -110, ()), tan_son_nhat=((-70, -190, 52), (42, 8, 8), 25, (16, 9), -110, ()), long_thanh=((-66, 1.2, 10.12), (0, -1.0, 12.6), 26, (16, 9), -110, ()),
    quoc_hoi=((-104, -122, 7.5), (-2, 20, 14.5), 27, (16, 9), -135, ()), nha_hat_ha_noi=((-24, -44, 3.2), (2, 4, 13), 26, (16, 11), -125, ()), ga_da_lat=((-17, -40, 14), (0, 0, 5), 28, (16, 9), -135, ()), chua_cau=((-3.2, -17.5, 3.4), (0, 0, 1.9), 27, (16, 10), -140, ()), po_nagar=((12, -25, 1.9), (-3.5, 4, 10.0), 24, (4, 4), -120, ()), ngo_mon=((-10, -46, 3.2), (0, 6, 7.6), 26, (16, 9), -130, ()),
    nha_rong=((-24, -38, 13), (.5, 0, 8.2), 27, (16, 10), -140, ()), cho_ben_thanh=((-20, -46, 7), (3, 0, 11), 24, (4, 3), -130, ()), ga_ben_thanh=((-16, -112, 14), (2, -60, 3), 24, (16, 9), -130, ()), dinh_doc_lap=((-30, -92, 9), (0, 0, 13), 28, (16, 9), -135, ()), lang_bac=((-24, -52, 4.5), (0, 0, 10), 28, (16, 10), -135, ()), cot_co=((-34, -48, 6), (0, 10, 17), 24, (4, 5), -135, ()), khue_van_cac=((-4.6, -11.0, 1.7), (0, 0, 5.0), 24, (4, 5), -135, ()), mot_cot=((-9.5, -11, 2.6), (0, 0, 4.2), 27, (4, 3), -135, ()), thap_rua=((-9, -20, 2.2), (0, 0, 4.6), 32, (4, 3), -135, ()))
RONG.update({q: 30 for q in (*CT2, *CT3, *CT4)}); RONG.update(LS_.RONG_MOI)
for B_ in (LS_, KC_, KT_): MAY.update(B_.MAY_MOI)
def doi_song(k):
    """Người và xe quanh công trình; gọi sau chot()."""
    if not os.path.isdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'nguoi3d')): return print('CHƯA CÓ nguoi3d/, bỏ người và đồ cầm tay')
    if k in LS_.NGUOI_MOI: LS_.NGUOI_MOI[k](); return chot()          # đồ cầm tay khai sau chot() cần đổ lưới lần nữa
    if k in KT_.DS_MOI: KT_.DS_MOI[k](); return chot()
    from xep_nguoi import nguoi, nhom; from xe_may import xe; R = random.Random(5)
    N = dict(duc_ba=[(-6, -12), (4, -11), (9, -9), (-9, -8), (-16, -34), (16, -30), (-3, -7), (15, -46)], buu_dien=[], ubnd=[(0, -9), (5, -12), (14, -10), (-10, -13), (22, -14), (-20, -9), (32, -11), (8, -20)], nha_hat=[(-6, -9.5), (3, -8.6), (9, -10), (-12, -12), (14, -13), (-1, -13), (6, -15)], nha_rong=[(-6, -6), (4, -7), (10, -10), (-13, -9)], cho_ben_thanh=[(-7, -5), (2, -6), (9, -4), (14, -7), (-15, -6), (-24, -5)], ga_ben_thanh=[(-14, -88), (-6, -94), (6, -96), (20, -88), (22, -72), (-12, -66), (14, -60), (2, -100)], dinh_doc_lap=[(-10, -12), (8, -14), (22, -11), (-26, -12)], lang_bac=[(-6, -9), (4, -10), (12, -12), (-16, -11), (20, -14)], cot_co=[(-8, -10), (6, -9), (14, -14)], khue_van_cac=[(.3, -2.6), (1.4, -5.2)], mot_cot=[(3.2, -8.6), (-4.6, -7.4), (9.2, -5.2)], quoc_hoi=[(-8, -14), (3, -16), (18, -30), (-30, -31), (40, -29)], nha_hat_ha_noi=[(-7, -9), (2, -8.6), (8, -10), (-14, -10), (15, -11), (-2, -12)], ga_da_lat=[(-10, -10), (0, -12), (11, -11), (4, -16), (-20, -17)], chua_cau=[(-9.5, -6.5), (8.6, -8.4), (10.4, -3.5)], po_nagar=[(2.6, -4.4), (-4.8, -5.4), (5.4, -7.6)], ngo_mon=[(-3, -6), (2.4, -9), (4.8, 3), (-9, 4), (12, 5), (-1, 6.5), (0, -20)]).get(k, []); K = list('abcdefghijklmnopqrstuvwxyz'); R.shuffle(K)
    for i, (x, y) in enumerate(N): g = R.uniform(0, 360); nguoi(K[2 * i % 26], x, y, g); i % 3 != 2 and nguoi(K[(2 * i + 1) % 26], x + .75, y + .35, g + R.uniform(-40, 40))
    for i, (x, y, g) in enumerate(dict(duc_ba=[(-21.5, -22, 90), (-24.5, -48, 270), (-21.5, 14, 90)], ubnd=[(30, -24, 0), (-22, -28, 180)], nha_hat=[(20, -21, 0), (-6, -24.5, 180)], cho_ben_thanh=[(-6, -13, 0), (16, -16, 180)], nha_hat_ha_noi=[(-9, -19, 0), (13, -23, 180)], ga_da_lat=[(-13, -20, 20)], quoc_hoi=[(-34, -40, 0), (22, -46, 180), (-70, -46, 180)]).get(k, [])): xe(('con', 'gam_cao', 'con')[i % 3], x, y, g, .09, ('trang', 'den', 'bac')[i % 3])
def troi_canh(k, az):
    """Bầu trời hợp câu chuyện từng công trình (TROI_MOI: tên trời, hướng nắng); biến TROI để thử trời khác, ví dụ TROI=chang_vang,-120."""
    T = os.environ.get('TROI'); T = (T.split(',')[0], *map(float, T.split(',')[1:])) if T else TROI_MOI.get(k)
    if not T: return troi_ngay(az, 42, -.15)
    import bau_troi; troi_ngay(az, 42, -.15); kx = K_.sc.get('khi_xa'); bau_troi.mua_rao(T[1]) if T[0] == 'mua' else bau_troi.troi(*T[:3]); K_.sc['khi_xa'] = kx
def canh_(k):
    def f():
        a, b_, t, ty, az, bo = MAY[k]; hang_ = k == 'long_thanh' and os.environ.get('HANG', '1') != '0'; vat_lieu()
        if hang_: import canh_hang          # máy bay ba hãng giả định; HANG=0 thì máy bay sơn trung tính
        CT[k](); san_truoc(k)
        if k == 'long_thanh': pass
        elif os.environ.get('TRONG') != '1': L_ = RONG[k]; trung_tam(k, bo=bo, trong_=[(a[0] - 6, a[1] - 8), (a[0] + 6, a[1] - 8), (L_, 0), (L_, 14), (-L_, 14), (-L_, 0)])
        else: lt(tron((0, 0), 400, 48), -.6, -.16, 'nen_tp') if 'nen_tp' in M else hop(-300, 300, -300, 300, -.6, -.16, 'lat')
        K_.sc['bo_cay'] = 1; chot(); K_.sc['bo_cay'] = 0; doi_song(k); K_.sc['khi_he_so'] = 2.6
        if k == 'buu_dien': from bieu_tuong_bd import nguoi_buu_dien; nguoi_buu_dien(); chot()
        if k == 'long_thanh': from bieu_tuong_lt import nguoi_san_bay, troi_san_bay; nguoi_san_bay(); hang_ and canh_hang.san_doan_bay(); return dict(may=(a, b_, t), ty_le=ty, troi=lambda: troi_san_bay(os.environ.get('BUOI', 'som')))
        return dict(may=(a, b_, t), ty_le=ty, troi=lambda: troi_canh(k, az))
    f.__doc__ = CT[k].__doc__; return f
CANH = {k: canh_(k) for k in CT}
