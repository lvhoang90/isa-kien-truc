# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Tìm khối từ tổng thể: đề bài -> khối giới hạn -> nhiều phương án khối -> kiểm chỉ tiêu, nắng, ánh sáng, thoát người -> chấm điểm.
Mét; x sang đông, y lên bắc; góc lô đất (0, 0) là góc đường tây nam. Chạy: python tim_khoi.py ra"""
import sys, json, csv, os, math
import numpy as np
DE = dict(lo=(30, 40), tang=9, cao_tret=4.5, cao_tang=3.6, cao_tum=3.6, lui=dict(nam=6, tay=6, dong=4, bac=4), vat_goc=4,
          mat_do=.50, he_so=4.0, cao_max=37.0, cay_xanh=.20, vi_do=10.78)      # mật độ, hệ số: số giả định, chặt hơn quy chuẩn
QC = dict(mat_do=.80, he_so=9.6, lui=6, cay_xanh=.20)                         # QCVN 01:2026/BXD bảng 7, 10, 11, 12 (lô <= 3000 m2, cao 37 m, đường < 22 m)
Z = [0] + [DE['cao_tret'] + i * DE['cao_tang'] for i in range(DE['tang'])]; DINH = Z[-1]; TUM = DINH + DE['cao_tum']
LAN = [(30.0, 46, -4, 19, 0, 15.3), (30.0, 46, 20, 44, 0, 18.9), (-4, 29.9, 40.0, 54, 0, 15.3)]      # nhà hàng xóm giả định: hai nhà phía đông, một nhà phía bắc
DAY = [(6, 26, 6, 36)]
# mỗi phương án: tầng -> các hình chữ nhật (x0, x1, y0, y1); lõi; hai cửa thang; giếng trời
PA = dict(
 A=dict(ten='Khối đơn', y='Một khối gọn, lùi sâu để nhường sân trước', tang=lambda t: [(6, 26, 9.5, 36)], loi=(18, 26, 17.5, 28), thang=[(18, 18.8), (18, 26.7)], gieng=None),
 B=dict(ten='Chữ L', y='Khoét góc ngã tư làm quảng trường nhỏ', tang=lambda t: [(13, 26, 6, 16), (6, 26, 16, 36)], loi=(18, 26, 17.5, 28), thang=[(18, 18.8), (18, 26.7)], gieng=None),
 C=dict(ten='Sân trong', y='Giếng trời giữa nhà, bốn cánh vây quanh', tang=lambda t: [(6, 26, 6, 16), (6, 26, 26, 36), (6, 12.5, 16, 26), (19.5, 26, 16, 26)], loi=(15.5, 26, 28, 36), thang=[(16.3, 28), (25.2, 28)], gieng=(12.5, 19.5, 16, 26)),
 D=dict(ten='Giật tầng', y='Ba bậc lùi dần, mỗi bậc một vườn', tang=lambda t: [(6, 26, 6, 36)] if t < 3 else [(8, 26, 6, 36)] if t < 6 else [(8, 26, 11, 36)], loi=(18, 26, 17.5, 28), thang=[(18, 18.8), (18, 26.7)], gieng=None))
# khối phát triển từ A: nhường góc tầng trệt (học từ B), khoét ba vườn treo hai tầng lên mặt tây nóng nhất (học từ D)
VUON = {2: (9.5, 17.5), 3: (9.5, 17.5), 4: (17.5, 28), 5: (17.5, 28), 6: (28, 36), 7: (28, 36)}
def tang_e(t):
    if t == 0: return [(12, 26, 9.5, 17.5), (6, 26, 17.5, 36)]
    if t not in VUON: return [(6, 26, 9.5, 36)]
    a, b = VUON[t]; return [(9, 26, 9.5, 36)] + [(6, 9, c, d) for c, d in ((9.5, a), (b, 36)) if d > c]
CAY_XANH = [(14.6, 25.9, .6, 7.4), (.6, 5.2, 11.2, 32.0), (.6, 25.5, 37.2, 39.75), (5.0, 8.0, 3.2, 5.2)]      # bồn cây dưới đất: x0, x1, y0, y1
PT = dict(E=dict(ten='Khối chọn', y='Khối đơn, nhường góc phố, khoét ba vườn treo', tang=tang_e, loi=(18, 26, 17.5, 28), thang=[(18, 18.8), (18, 26.7)], gieng=None)); PA_ = lambda k: PA.get(k) or PT[k]
S = lambda R: sum((b - a) * (d - c) for a, b, c, d in R)
trong = lambda R, x, y: np.any([(x > a) & (x < b) & (y > c) & (y < d) for a, b, c, d in R], axis=0)
def hop_khoi(k):
    p = PA_(k); B = [(a, b, c, d, Z[t], Z[t + 1]) for t in range(DE['tang']) for a, b, c, d in p['tang'](t)]; a, b, c, d = p['loi']; return B + [(a, b, c, d, DINH, TUM)]
def mat_troi(ngay, gio, vd=DE['vi_do']):
    """Giờ mặt trời. Trả về vectơ chỉ về mặt trời và bức xạ trực tiếp trời quang (W/m2, công thức Meinel)."""
    f = math.radians(vd); dl = math.radians(23.45) * math.sin(2 * math.pi * (284 + ngay) / 365); h = math.radians(15 * (gio - 12))
    s = np.array([-math.cos(dl) * math.sin(h), math.cos(f) * math.sin(dl) - math.sin(f) * math.cos(dl) * math.cos(h), math.sin(f) * math.sin(dl) + math.cos(f) * math.cos(dl) * math.cos(h)])
    if s[2] <= .03: return s, 0
    am = 1 / (s[2] + .50572 * (6.07995 + math.degrees(math.asin(s[2]))) ** -1.6364); return s, 1353 * .7 ** (am ** .678)
def che(P, s, B):
    """P (n, 3): điểm nào bị các hộp B che theo hướng s."""
    r = np.zeros(len(P), bool)
    with np.errstate(divide='ignore', invalid='ignore'):
        for a, b, c, d, e, f in B:
            t0 = (np.array([a, c, e]) - P) / s; t1 = (np.array([b, d, f]) - P) / s; n = np.nanmax(np.minimum(t0, t1), 1); x = np.nanmin(np.maximum(t0, t1), 1); r |= (x > np.maximum(n, 1e-3) + 1e-3)
    return r
def mat_ngoai(k, buoc=1.0):
    """Lấy mẫu mọi mặt đứng: điểm, pháp tuyến, diện tích, hướng, có phải mặt giếng trời không."""
    p = PA_(k); L = []
    for t in range(DE['tang']):
        R = p['tang'](t); h = Z[t + 1] - Z[t]
        for a, b, c, d in R:
            for hg, n, u0, u1, f in (('nam', (0, -1), a, b, lambda u: (u, c)), ('bac', (0, 1), a, b, lambda u: (u, d)), ('tay', (-1, 0), c, d, lambda u: (a, u)), ('dong', (1, 0), c, d, lambda u: (b, u))):
                m = max(1, round((u1 - u0) / buoc)); w = (u1 - u0) / m
                for i in range(m):
                    x, y = f(u0 + (i + .5) * w); xo, yo = x + n[0] * .05, y + n[1] * .05
                    if trong(R, xo, yo): continue
                    g = p['gieng']; L.append((xo, yo, Z[t] + h / 2, n[0], n[1], w * h, 'nam bac tay dong'.split().index(hg), bool(g and g[0] < xo < g[1] and g[2] < yo < g[3]), t))
    return np.array(L, float)
NGAY = [(21 + int(30.4 * m)) for m in range(12)]; GIO = np.arange(6.25, 18, .5)
def nang(k):
    M = mat_ngoai(k); B = hop_khoi(k) + LAN; E = np.zeros(len(M)); C = np.zeros(len(M))
    for n in NGAY:
        for g in GIO:
            s, I = mat_troi(n, g)
            if not I: continue
            c = np.clip(M[:, 3] * s[0] + M[:, 4] * s[1], 0, 1); i = np.where(c > 0)[0]; e = np.zeros(len(M)); e[i] = I * c[i] * ~che(M[i, :3], s, B); q = e * .5 * 30.4 / 1000; E += q; C += q * (g > 12)
    return M, E, C
def tinh(k):
    p = PA_(k); R = [p['tang'](t) for t in range(DE['tang'])]; s = [S(r) for r in R]; gfa = sum(s); a, b, c, d = p['loi']; loi = (b - a) * (d - c); L = DE['lo'][0] * DE['lo'][1]; g = p['gieng']; cd = max(s) + (S([g]) if g else 0)
    M, E, C = nang(k); A = M[:, 5]; kw = E * A
    hx, hy = np.meshgrid(np.arange(.25, 30, .5), np.arange(.25, 40, .5)); hx, hy = hx.ravel(), hy.ravel(); sang = tong = 0; xa = 0
    for t, r in enumerate(R):
        o = trong(r, hx, hy) & ~trong([p['loi']], hx, hy); x, y = hx[o], hy[o]; m = M[M[:, 8] == t]; m = m[(m[:, 7] == 0) | (DINH - Z[t + 1] <= 2.5 * (min(g[1] - g[0], g[3] - g[2]) if g else 0))]
        q = np.min(np.hypot(x[:, None] - m[:, 0], y[:, None] - m[:, 1]), 1); sang += np.sum(q <= 6) * .25; tong += len(x) * .25
        xa = max(xa, np.max(np.min([abs(x - u) + abs(y - v) for u, v in p['thang']], 0)))
    dat = ~trong(R[0], hx, hy) & ~trong([g] if g else [(0, 0, 0, 0)], hx, hy); G = np.c_[hx[dat], hy[dat], np.full(dat.sum(), .1)]; br = []
    for n in NGAY:
        for h in (9, 11, 13, 15): br.append(np.mean(che(G, mat_troi(n, h)[0], hop_khoi(k) + LAN)))
    ban = sum(max(0, s[t] - s[t + 1]) for t in range(DE['tang'] - 1)) if k != 'E' else sum(3 * (VUON[t][1] - VUON[t][0]) for t in (2, 4, 6)); gx, gy = G[:, 0], G[:, 1]; lt = [(a, b, c, d) for a, b, c, d in R[0]]
    nam = ~np.any([(gx > a) & (gx < b) & (gy > c) for a, b, c, d in lt], 0); tay = ~np.any([(gy > c) & (gy < d) & (gx > a) for a, b, c, d in lt], 0); dtr = np.sum((nam | tay) & (gx <= 26)) * .25
    return dict(ma=k, ten=p['ten'], san=gfa, he_so=gfa / L, chiem_dat=cd, mat_do=cd / L, cao=TUM, loi=loi, hieu_suat=1 - loi * DE['tang'] / gfa, mat_dung=A.sum(), mat_dung_tren_san=A.sum() / gfa, nang_mat_dung=kw.sum() / 1000, nang_tren_san=kw.sum() / gfa, nang_chieu=(C * A).sum() / 1000,
                ty_nang={h: float((kw[M[:, 6] == i]).sum() / 1000) for i, h in enumerate('nam bac tay dong'.split())}, sang=sang / tong, xa_thang=float(xa), vuon_tren_cao=ban + (0), dat_trong=L - cd, bong_san=float(np.mean(br)), san_cong_cong=float(dtr),
                dat=dict(mat_do=cd / L <= DE['mat_do'] + 1e-9, he_so=gfa / L <= DE['he_so'], cao=TUM <= DE['cao_max'] + 1e-9, lui=all(a >= 6 and b <= 26 and c >= 6 and d <= 36 for r in R for a, b, c, d in r)))
TRONG_SO = [('nang_tren_san', .30, -1, 'Nắng trực tiếp lên mặt đứng, kWh/m² sàn mỗi năm'), ('sang', .25, 1, 'Sàn làm việc cách mặt thoáng dưới 6 m'), ('san_cong_cong', .15, 1, 'Sân trống phía hai mặt phố, m²'), ('vuon_tren_cao', .10, 1, 'Sân vườn trên cao, m²'), ('mat_dung_tren_san', .10, -1, 'Mặt đứng trên mỗi m² sàn'), ('xa_thang', .10, -1, 'Đường đi xa nhất tới cửa thang, m')]
def cham(K, goc=None):
    D = {k['ma']: 0 for k in K}
    for m, w, d, _ in TRONG_SO:
        v = [k[m] for k in goc or K]; lo, hi = min(v), max(v)
        for k in K: D[k['ma']] += 100 * w * ((k[m] - lo) / (hi - lo) if d > 0 else (hi - k[m]) / (hi - lo)) if hi > lo else 50 * w
    return D
# ---- lam che nắng: phần nắng trực tiếp còn lọt qua, tính theo góc mặt trời từng giờ
LAM = [('khong', 'Không có lam', None, None), ('dung', 'Lam đứng vuông góc mặt nhà', (.6, .9, 0), None), ('xien_nam', 'Lam đứng xoay 45°, mở về nam', (.42, .6, 45), None), ('xien_bac', 'Lam đứng xoay 45°, mở về bắc', (.42, .6, -45), None), ('ngang', 'Lam ngang sâu .6, cách .9', None, (.6, .9)), ('chon', 'Lam xoay 45° mở về bắc + gờ sàn .9', (.42, .6, -45), (.9, 3.6))]      # góc dương: mở về phía nam với mặt tây
def lot(huong, dung, ngang):
    n = {'tay': (-1, 0), 'nam': (0, -1), 'dong': (1, 0), 'bac': (0, 1)}[huong]; u = (-n[1], n[0]); a = b = 0
    for ng in NGAY:
        for g in np.arange(6.05, 18, .1):
            s, I = mat_troi(ng, g); c = s[0] * n[0] + s[1] * n[1]
            if not I or c <= .01: continue
            tg = (s[0] * u[0] + s[1] * u[1]) / c; f = 1
            if dung: f *= 1 - min(1, abs(tg - math.tan(math.radians(dung[2]))) * dung[0] / dung[1])
            if ngang: f *= 1 - min(1, s[2] / c * ngang[0] / ngang[1])
            a += I * c; b += I * c * f
    return b / a
if __name__ == '__main__':
    ra = sys.argv[1]; os.makedirs(ra, exist_ok=True); K = [tinh(k) for k in PA]; D = cham(K)
    for k in K: k['diem'] = D[k['ma']]; print({a: (round(b, 3) if isinstance(b, float) else b) for a, b in k.items()})
    E_ = tinh('E'); E_['diem'] = cham([E_], K)['E']; K.append(E_); print({a: (round(float(b), 3) if isinstance(b, (float, np.floating)) else b) for a, b in E_.items()})
    L = {h: {m: lot(h, d, n) for m, _, d, n in LAM} for h in ('tay', 'nam', 'dong', 'bac')}; print(json.dumps(L, indent=1)); json.dump(L, open(f'{ra}/lam.json', 'w'))
    T = E_['ty_nang']; giu = T['tay'] * L['tay']['chon'] + T['nam'] * L['nam']['ngang'] + T['dong'] * lot('dong', (.42, .6, 45), (.9, 3.6)) + T['bac']; print('nắng vào kính: trước', sum(T.values()), 'sau lam', giu, 'cắt', 1 - giu / sum(T.values())); E_['sau_lam'] = giu
    G0 = [k for k in K if k['ma'] != 'E']; goc = list(TRONG_SO); nhat = {}
    for i in range(6):
        for d in (-.10, .10):
            w = [t[1] + (d if j == i else -d * t[1] / (1 - goc[i][1])) for j, t in enumerate(goc)]; TRONG_SO[:] = [(t[0], max(0, w[j]), *t[2:]) for j, t in enumerate(goc)]; D2 = cham(G0); nhat[f'{goc[i][0]} {d:+.0%}'] = sorted(((round(float(v), 1), k) for k, v in D2.items()), reverse=True)
    TRONG_SO[:] = goc; print('độ nhạy'); [print(' ', a, b) for a, b in nhat.items()]; json.dump(nhat, open(f'{ra}/do_nhay.json', 'w'))
    json.dump(K, open(f'{ra}/phuong_an.json', 'w'), ensure_ascii=False, indent=1, default=lambda v: v.item() if hasattr(v, 'item') else bool(v))
