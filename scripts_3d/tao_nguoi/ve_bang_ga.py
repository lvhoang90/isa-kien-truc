"""Vẽ các bảng LED, bảng giờ bay, màn hình kiosk cho cảnh nội thất ga. Chạy bằng Python có Pillow; ảnh đã có sẵn trong assets/ga_bay."""
import os, random
from PIL import Image, ImageDraw, ImageFont
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets'); H, RA = os.path.join(A, 'hang_bay'), os.path.join(A, 'ga_bay')
F = lambda c, k='SemiBold': ImageFont.truetype(os.path.join(A, f'BeVietnamPro-{k}.ttf'), c)
def giua(d, x, y, t, f, m): d.text((x, y), t, font=f, fill=m, anchor='mm')
def logo(im, ten, x, y, h, mau):
    """Tệp logo là mặt nạ trắng đen; tô theo màu thương hiệu."""
    q = Image.open(os.path.join(H, ten)).convert('L'); q = q.crop(q.point(lambda v: 255 * (v > 40)).getbbox()); q = q.resize((max(1, int(q.width * h / q.height)), h), 1); im.paste(Image.new('RGB', q.size, mau), (int(x - q.width / 2), int(y - h / 2)), q)
def bang(ten, dinh, than, vi, en, lg):
    """Một ô LED trên quầy: 3,9 x 1,4 m."""
    im = Image.new('RGB', (780, 280), than); d = ImageDraw.Draw(im); d.rectangle((0, 0, 780, 112), fill=dinh); lg(im); giua(d, 390, 168, vi, F(48), 'white'); giua(d, 390, 230, en, F(38, 'Medium'), (222, 230, 240)); d.line((778, 0, 778, 280), fill=(8, 10, 14), width=4); im.save(f'{RA}/{ten}.png')
def lop(im, ds, x, y, h):
    for n, c in ds: q = Image.open(os.path.join(H, n + '.png')).convert('L'); q = q.resize((int(q.width * h / q.height), h), 1); im.paste(Image.new('RGB', q.size, c), (int(x - q.width / 2), int(y - h / 2)), q)
def hang(k, mb, mc, w=520, ds=()): return lambda im: (lop(im, ds or ((k + '_bieu', mb),), 150, 56, 70), logo(im, k + '_chu.png', 470, 58, 38, mc))
isa, adh, fast = hang('isa', (212, 178, 116), (255, 255, 255)), hang('adh', 0, (243, 236, 224), ds=(('adh_than', (243, 236, 224)), ('adh_ngang', (207, 154, 107)))), hang('fast', 0, (255, 255, 255), ds=(('fast_than', (255, 255, 255)), ('fast_giua', (255, 90, 60))))
X, X2 = (9, 24, 51), (18, 42, 84)
for i, (a, b, m) in enumerate((('HẠNG THƯƠNG GIA', 'Business Class', (120, 98, 52)), ('HẠNG PHỔ THÔNG ĐẶC BIỆT', 'Premium Economy', (96, 88, 56)), ('THỦ TỤC TRỰC TUYẾN', 'Online Check-in', X2), ('HẠNG PHỔ THÔNG', 'Economy Class', X2), ('TRỢ GIÚP ĐẶC BIỆT', 'Special Assistance', X2))): bang(f'isa{i}', X, m, a, b, isa)
for i, (a, b) in enumerate((('GỬI HÀNH LÝ', 'Bag Drop'), ('LÀM THỦ TỤC', 'Check-in'))): bang(f'fast{i}', (22, 40, 238), (12, 24, 170), a, b, fast); bang(f'adh{i}', (15, 47, 41), (24, 70, 61), a, b, adh); bang(f'chung{i}', (30, 38, 48), (46, 58, 72), a, b, lambda im: giua(ImageDraw.Draw(im), 390, 56, 'QUẦY DÙNG CHUNG', F(42), 'white'))
def gio_bay(ten, w=1500, h=780):
    R = random.Random(3); im = Image.new('RGB', (w, h), (7, 12, 24)); d = ImageDraw.Draw(im); d.rectangle((0, 0, w, 92), fill=(18, 52, 98)); d.text((30, 46), 'GA ĐI  Departures', font=F(46), fill=(255, 205, 40), anchor='lm'); d.text((w - 30, 46), '06:10', font=F(50), fill='white', anchor='rm'); C = (30, 190, 720, 930, 1110)
    for x, t in zip(C, ('Giờ', 'Nơi đến', 'Đảo', 'Cửa', 'Ghi chú')): d.text((x, 122), t, font=F(28, 'Medium'), fill=(150, 170, 196), anchor='lm')
    N = ('TOKYO', 'SEOUL', 'SINGAPORE', 'BANGKOK', 'PARIS', 'SYDNEY', 'TAIPEI', 'HONG KONG', 'FRANKFURT', 'KUALA LUMPUR', 'MELBOURNE'); g = 6 * 60 + 35
    for i, n in enumerate(N):
        y = 176 + i * 55; i % 2 and d.rectangle((0, y - 27, w, y + 27), fill=(14, 24, 44)); g += R.choice((5, 10, 15, 20)); tt, m = (('Lên tàu bay', (90, 230, 130)) if i < 2 else ('Làm thủ tục', (255, 205, 40)) if i < 7 else ('Đúng giờ', (225, 232, 240)))
        for x, t, c in zip(C, (f'{g // 60:02d}:{g % 60:02d}', n, 'ABCDEF'[R.randrange(6)], str(R.randrange(1, 41)), tt), ('white', 'white', (255, 205, 40), 'white', m)): d.text((x, y), t, font=F(34), fill=c, anchor='lm')
    im.save(f'{RA}/{ten}.png')
gio_bay('gio_bay')
im = Image.new('RGB', (420, 560), (236, 244, 250)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 420, 120), fill=(18, 82, 140)); giua(d, 210, 42, 'TỰ LÀM THỦ TỤC', F(38), 'white'); giua(d, 210, 88, 'Self Check-in', F(28, 'Medium'), (210, 226, 240))
for i, t in enumerate(('Quét hộ chiếu', 'Mã đặt chỗ', 'Khuôn mặt')): y = 160 + i * 122; d.rounded_rectangle((36, y, 384, y + 98), 18, fill=(255, 255, 255), outline=(18, 82, 140), width=4); giua(d, 210, y + 49, t, F(36), (18, 60, 104))
im.save(f'{RA}/kiosk.png')
def chi_dan(ten, vi, en, mui='>', so=''):
    im = Image.new('RGB', (1200, 220), (14, 16, 19)); d = ImageDraw.Draw(im); x = 200
    P = {'>': [(40, 92), (100, 92), (100, 56), (164, 110), (100, 164), (100, 128), (40, 128)], '<': [(164, 92), (104, 92), (104, 56), (40, 110), (104, 164), (104, 128), (164, 128)], '^': [(84, 170), (84, 110), (48, 110), (102, 46), (156, 110), (120, 110), (120, 170)]}[mui]; d.polygon(P, fill=(255, 200, 20)); d.text((x, 78), vi, font=F(74), fill=(255, 200, 20), anchor='lm'); d.text((x, 164), en, font=F(50, 'Medium'), fill='white', anchor='lm'); so and d.text((1165, 110), so, font=F(130, 'ExtraBold'), fill='white', anchor='rm'); im.save(f'{RA}/{ten}.png')
chi_dan('cd_an_ninh', 'Kiểm tra an ninh', 'Security, Passport control', '^'); chi_dan('cd_trai', 'Quầy thủ tục', 'Check-in', '<', 'A-C'); chi_dan('cd_phai', 'Quầy thủ tục', 'Check-in', '>', 'D-F')
