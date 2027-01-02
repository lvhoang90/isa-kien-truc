# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Kiểu mặt bằng 3D cắt ngang tường: tường cao 2,3 m, nắng xiên có bóng dài, máy ảnh phối cảnh từ trên, màu nhấn từng phòng, đồ rời dày."""
import math, random as rd
import nen3d as K_; from nen3d import *; from noi_that import *; import noi_that as NT, cay_viet as CV
PI = math.pi
def vat_lieu():
    n_ = lambda k, a, b, c=1, d=.85: M.__setitem__(k, nhieu(k, a, b, c, d))
    for k, a, b in (('v_la', (.13, .20, .14), (.17, .25, .18)), ('v_gom', (.46, .19, .11), (.54, .24, .15)), ('v_cat', (.60, .52, .41), (.68, .60, .48)), ('v_do', (.36, .085, .05), (.44, .12, .075)), ('v_vang', (.60, .37, .07), (.68, .44, .11)), ('v_sen', (.62, .30, .33), (.70, .38, .40)), ('v_bien', (.10, .27, .32), (.14, .33, .38)), ('v_cham', (.05, .10, .19), (.08, .14, .25))): n_(k, a, b, 60, .95)
    for k, a, b in (('son', (.80, .775, .72), (.84, .815, .765)), ('son_reu', (.24, .30, .20), (.28, .34, .23)), ('son_bien', (.38, .54, .56), (.43, .59, .60)), ('son_xam', (.48, .49, .49), (.53, .54, .54)), ('son_vang', (.72, .55, .28), (.77, .60, .33)), ('son_la', (.36, .43, .35), (.40, .47, .39)), ('son_gom', (.60, .36, .26), (.64, .40, .30)), ('son_cat', (.66, .58, .47), (.70, .62, .51)), ('son_cham', (.22, .29, .37), (.25, .33, .41))): n_(k, a, b)
    M.update(gom=nhieu('gom', (.40, .135, .065), (.52, .20, .10), 9, .8), gach_mt=gach_lat('gach_mt', (.36, .115, .055), (.56, .21, .11), (.52, .45, .38), .22, .075, .25, .8), gach_wc=gach_lat('gach_wc', (.50, .56, .52), (.57, .63, .58), (.80, .80, .77), .10, .10, .25, .3), da_ban=nhieu('da_ban', (.70, .68, .64), (.80, .78, .74), 3, .2), den_led=phat('den_led', (1, .80, .52), 7), nen_g=vl('nen_g', (.80, .775, .73), .95), mu3=vl('mu3', (.80, .77, .71), .7)); M['nen_g']['be_mat'] = 'khong'
    for k in ('gach_mt', 'gach_wc'): M[k]['be_mat'] = 'gach'
def ve(hinh, w, h, y=.0):
    """Tranh tường mặt quay +y, tâm ở gốc, rộng w cao h, xếp lớp mảng màu theo chủ đề phòng."""
    e = [y]; r = rd.Random(len(hinh) * 7 + int(w * 100))
    def mang(P, m): e[0] += .004; P = [(max(-w / 2, min(w / 2, a)), max(-h / 2, min(h / 2, c))) for a, c in P]; khoi([(a, q, c) for q in (e[0] - .003, e[0]) for a, c in P], [tuple(range(len(P))), tuple(range(2 * len(P) - 1, len(P) - 1, -1))], m)
    def song_(c0, bien, pha, m, tan=1.0): n = 40; mang([(-w / 2 + w * i / n, c0 + bien * math.sin(pha + i / n * 2 * PI * tan)) for i in range(n + 1)] + [(w / 2, -h / 2), (-w / 2, -h / 2)], m)
    tr = lambda x, z, q, m: mang([(x + q * math.cos(i * PI / 18), z + q * math.sin(i * PI / 18)) for i in range(36)], m); nen, L = dict(doi=('v_cat', ('v_vang', 'son_cat', 'v_gom')), song=('giay', ('son_cat', 'v_gom', 'v_cham')), gom=('v_cat', ()), cay=('giay', ('v_la',)), sen=('son_la', ('v_la',)), bien=('giay', ('son_bien', 'v_bien', 'v_cham')), gio=('giay', ('son_xam', 'vai_xam', 'v_cham')), lua=('son_vang', ()), trang=('v_cham', ('son_cham', 'vai_navy')), sao=('vai_navy', ('v_cham',)))[hinh]; mang([(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], nen)
    if hinh in ('doi', 'bien', 'trang', 'song'): tr(w * .22, h * .20, h * (.16 if hinh != 'trang' else .24), {'doi': 'v_gom', 'bien': 'v_vang', 'trang': 'giay', 'song': 'v_do'}[hinh])
    [song_(h * (.05 - .19 * i), h * (.09 if hinh != 'gio' else .16), i * 1.7, m, 1 + .5 * i) for i, m in enumerate(L)]
    if hinh == 'cay':
        for i in range(9): x = -w / 2 + w * (i + .5) / 9 + r.uniform(-.03, .03); q = r.uniform(.010, .020) * w; mang([(x - q, -h / 2), (x + q, -h / 2), (x + q * .6, h * .3), (x - q * .6, h * .3)], 'go_toi' if i % 2 else 'go'); tr(x, h * r.uniform(.24, .36), h * r.uniform(.12, .19), 'v_la' if i % 2 else 'son_la')
    if hinh == 'gom':
        for i, (q, c) in enumerate(((.13, 'v_do'), (.17, 'v_gom'), (.11, 'go_toi'))): x = w * (-.27 + .27 * i); P = [(-.45, 0), (-.95, .55), (-1, .95), (-.6, 1.5), (-.38, 1.75), (-.5, 2.0), (.5, 2.0), (.38, 1.75), (.6, 1.5), (1, .95), (.95, .55), (.45, 0)]; mang([(x + a * q * h, -h * .36 + t * q * h * 2.1) for a, t in P], c)
    if hinh == 'sen': [tr(x * w, z * h, .085 * h, 'v_la' if i % 2 else 'son_reu') for i, (x, z) in enumerate(((-.38, -.3), (-.22, -.2), (.05, -.32), (.24, -.22), (.4, -.33)))]; [[mang([(x * w, z * h), (x * w + .11 * h * math.cos(a - .3), z * h + .11 * h * math.sin(a - .3)), (x * w + .22 * h * math.cos(a), z * h + .22 * h * math.sin(a)), (x * w + .11 * h * math.cos(a + .3), z * h + .11 * h * math.sin(a + .3))], 'v_sen') for a in (.35, .95, PI / 2, 2.2, 2.8)] for x, z in ((-.12, -.02), (.30, .04))]
    if hinh == 'lua':
        for i in range(17): x = -w / 2 + w * (i + .5) / 17; c = r.uniform(.02, .3) * h; mang([(x - .004, -h / 2), (x + .004, -h / 2), (x + .03 * w + .004, c), (x + .03 * w - .004, c)], 'v_la'); [mang([(x + .03 * w + s * .0, c - j * .05 * h), (x + .03 * w + s * .022, c - j * .05 * h + .012), (x + .03 * w + s * .03, c - j * .05 * h + .045)], 'v_vang') for j in range(6) for s in (-1, 1)]
    if hinh == 'sao':
        P = [(-.40, .05), (-.26, .20), (-.10, .12), (.04, .26), (.18, .14), (.30, .30), (.41, .10)]; [tr(a * w, c * h, h * (.022 if i != 3 else .045), 'dong') for i, (a, c) in enumerate(P)]; [mang([(a * w, c * h - .003), (d * w, f * h - .003), (d * w, f * h + .003), (a * w, c * h + .003)], 'dong') for (a, c), (d, f) in zip(P, P[1:])]
def khung_tranh(hinh, x, z, w, h): 
    with khung(x, 0, 0, z): hop(-w / 2 - .025, w / 2 + .025, 0, .02, -h / 2 - .025, h / 2 + .025, 'go'); ve(hinh, w, h, .02)
def ke_treo_tuong(u, v, zs=(1.32, 1.70), d=.22, hat=1):
    """Kệ sách treo trên bàn viết: lưng y=0, mặt quay +y."""
    r = rd.Random(hat)
    for z in zs:
        hop(u, v, 0, d, z, z + .028, 'go_sang'); hop(u + .02, v - .02, d - .03, d - .02, z - .008, z, 'den_led'); x = u + .03
        while x < v - .08:
            if r.random() < .16: tru(x + .07, d / 2, .045, z + .028, z + .028 + r.uniform(.08, .18), r.choice(('gom', 'su', 'dong')), 18); x += .17; continue
            for _ in range(r.randint(4, 9)):
                t = r.uniform(.016, .042)
                if x + t > v - .04: break
                c = r.uniform(.17, .27); m = r.choice(('v_cham', 'v_gom', 'v_do', 'v_cat', 'giay', 'v_la', 'go_toi', 'v_vang')); hop(x, x + t - .0015, .03, d - r.uniform(.015, .05), z + .028, z + .028 + c, m); x += t
            x += r.uniform(.01, .05)
def den_ban(x, y, z): dat(mau('den_ban_tv', [o_('dong', 0, 0, .075, .075, 0, .018, .92, .004), c('dong', 0, 0, .009, .018, .40), b('dong', -.006, .006, 0, .16, .392, .404), o_('gom', 0, .15, .075, .075, .33, .43, .55), c('den', 0, .15, .055, .329, .334)]), x, y, z)
def quay_bep(L, chau, bep, tl=True, h=.86, tu=True, d=.60):
    """Bếp thẳng: lưng y=0, mặt quay +y, dài L. Tủ lạnh 120 L nằm ở đầu x=0 khi tl."""
    a = .60 if tl else 0
    if tl: hop(.02, .57, .03, .57, .03, 1.15, 'xam'); hop(.02, .57, .57, .60, .04, .78, 'inox'); hop(.02, .57, .57, .60, .79, 1.14, 'inox'); hop(.50, .53, .60, .63, .45, .75, 'nhom'); hop(.02, .57, .02, .36, 1.45, 2.2, 'go_sang')
    n = max(1, round((L - a) / .5)); q = (L - a) / n; hop(a, L, .05, d - .05, 0, .09, 'den_nhua'); hop(a, L, .02, d - .03, .09, h, 'nhe'); [hop(a + i * q + .003, a + (i + 1) * q - .003, d - .03, d - .01, .10, h - .04, 'go_sang') for i in range(n)]
    hop(a, L, 0, d + .01, h, h + .03, 'da_ban'); hop(a, L, 0, .012, h + .03, 1.45, 'gach_men')
    hop(chau - .30, chau + .30, .12, .50, h + .022, h + .032, 'inox'); hop(chau - .27, chau + .27, .15, .47, h + .030, h + .034, 'xam'); thanh((chau, .09, h + .03), (chau, .09, h + .30), .025, .025, 'inox', 10); thanh((chau, .09, h + .30), (chau, .27, h + .27), .022, .022, 'inox', 10)
    hop(bep - .29, bep + .29, .11, .50, h + .03, h + .036, 'den_nhua'); [vanh((bep + s * .13, .30), .075, .088, h + .036, h + .0385, 'xam') for s in (-1, 1)]
    if tu:
        m_ = max(1, round((L - a) / .55)); q = (L - a) / m_
        [hop(a + i * q + .003, a + (i + 1) * q - .003, .30, .32, 1.45, 2.2, 'go_sang') for i in range(m_)]; hop(a, L, 0, .30, 1.45, 2.2, 'nhe'); hop(a + .02, L - .02, .24, .26, 1.44, 1.45, 'den_led'); hop(bep - .28, bep + .28, .02, .40, 1.41, 1.45, 'inox')
def do_bep(x, y, z=.89, hat=1):
    r = rd.Random(hat); tru(x, y, .055, z, z + .16, 'go_sang'); [thanh((x + .02 * math.cos(a), y + .02 * math.sin(a), z + .1), (x + .05 * math.cos(a), y + .05 * math.sin(a), z + .31), .014, .014, 'may', 6) for a in (0, 2, 4)]; hop(x + .14, x + .42, y - .02, y, z, z + .30, 'go'); [tru(x - .16 - i * .09, y - .02, .035, z, z + .13 + .03 * (i % 2), ('nhe', 'gom')[i % 2]) for i in range(2)]
def noi(x, y, z): dat(mau('noi_tv', [o_('inox', 0, 0, .10, .10, 0, .11, 1, .008), o_('inox', 0, 0, .102, .06, .11, .135, .3), c('den_nhua', 0, 0, .014, .13, .16), b('den_nhua', -.15, -.10, -.02, .02, .07, .085), b('den_nhua', .10, .15, -.02, .02, .07, .085)]), x, y, z)
_i = [0]
def cay_chau(x, y, cao=1.7, z=0):
    _i[0] += 1; i = _i[0]; ten = (('luoi_ho', 'lan_y', 'trau_ba')[i % 3] if cao < 1.35 else 'cau_vang'); me = CV.luoi_cay(ten, i % 2, False); hz = sorted(v.co.z for v in me.vertices)[int(len(me.vertices) * .995)]; k = max(.3, cao - .4) / hz
    do('chau_may' if i % 2 else 'chau_trang', x, y, z=z); r = sorted((v.co.x ** 2 + v.co.y ** 2) ** .5 for v in me.vertices)[int(len(me.vertices) * .98)] * k; kn = min(k, k * .62 / r); dat(me, x, y, z + .39, K_.rn.random() * 360, (kn, kn, k))
def tren_ban(x, y, k, z, r):
    """Đồ nhỏ trên bàn làm việc: mỗi bàn một kiểu, không bàn nào giống bàn nào."""
    with khung(x, y, k, z):
        q = r.random()
        if q < .34: den_ban(-.58, .18, .75)
        elif q < .62: cay_nho(.56, .20, .75, r.uniform(.8, 1.1))
        else:
            a = -.62
            for _ in range(r.randint(4, 7)): t = r.uniform(.02, .04); hop(a, a + t - .002, .10, .27, .75, .75 + r.uniform(.18, .26), r.choice(('v_cham', 'v_gom', 'v_do', 'v_cat', 'giay', 'v_la', 'v_vang'))); a += t
        r.random() < .6 and do('tach', r.choice((-.34, .36)), -.16, r.random() * 360, .75); r.random() < .3 and do('vo', .42, -.16, r.uniform(-20, 20), .785)
def nen(z, t): hop(-90, 120, -90, 120, z - .62, z - .55, 'nen_g')
def anh_sang(az=28):
    K_._troi((.86, .87, .90), (.80, .84, .92), 1.0, (.86, .87, .9)); K_._nang(az, 52, 3.0, (1, .93, .84), .06); s = K_.sc; s['bang_mau'] = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = .15; s['khi_xa'] = 0; s['sau'] = 0; s.cycles.max_bounces = 8
