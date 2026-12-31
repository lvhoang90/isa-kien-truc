# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Đưa nhân vật 3D trong ../nguoi3d vào cảnh. Gọi chot() trước, vì chân người được dò xuống mặt đất thật.
    nguoi('a', x, y, goc)            goc = 0 nhìn về -y, 90 nhìn về +x
    nguoi('a', x, y, nhin=(x2, y2))  tự quay mặt về điểm nhìn
    nhom('fcg', x, y)                nhóm trò chuyện quay mặt vào nhau; mã dài thì viết ['ks1', 'cn2']
    ngoi('h', x, y, goc_ghe)         ngồi lên ghế đặt cùng tọa độ, cùng góc (goc_ghe theo quy ước của noi_that.do)"""
from nen3d import *
import nen3d as K_
KHO = os.path.join(GOC, '..', 'nguoi3d')
NHAN_VAT = dict(a='nam sinh sơ mi trắng, ba lô, bước đi', g='nam sinh, ba lô, đứng', o='nam sinh, ba lô, đang nói', i='nam sinh ngồi', b='nữ sinh sơ mi trắng, ba lô, bước đi', h='nữ sinh ngồi', c='nữ sinh áo dài, hai tay phía trước', s='nữ sinh áo dài, đang nói', y='nữ sinh áo dài, bước đi',
    e='lãnh đạo nam, vest đen', f='cô giáo ôm hồ sơ', j='cô giáo đứng', p='cô giáo đang nói', u='cô giáo bước đi', k='thầy giáo đang nói', t='thầy giáo bước đi', r='thầy giáo ngồi', l='nam đánh bóng bàn', m='nữ đánh bóng bàn', n='nam giơ tay đỡ bóng', v='nữ giơ tay đỡ bóng', w='nam thủ thế', x='nam vào bóng', d='bếp trưởng, đứng chảo', q='bếp nữ sơ chế', z='bếp phó bưng khay',
    cn1='công nhân nam, mũ vàng', cn2='công nhân nữ, mũ vàng', ks1='kỹ sư nam, mũ trắng, đang chỉ', ks2='kỹ sư nữ, mũ trắng, ôm bìa hồ sơ')
NGOI = 'hir'; _N = {}
def nap(ma):
    if ma in _N and _N[ma][0] is K_.sc: return _N[ma][1]
    f = os.path.join(KHO, ma + '.blend')
    if not os.path.isdir(KHO): '_' in _N or print('CHƯA CÓ nguoi3d/, ảnh sẽ không có người'); _N['_'] = (None, None); return None
    if not os.path.exists(f): raise SystemExit(f'Chưa có nhân vật "{ma}" trong {KHO}. Có: {" ".join(sorted(p[:-6] for p in os.listdir(KHO) if p.endswith(".blend")))}')
    with bpy.data.libraries.load(f) as (a, e): e.objects = [n for n in a.objects if n.startswith('ng_')]
    _N[ma] = (K_.sc, e.objects[0].data); return e.objects[0].data
def huong(x, y, x2, y2): return math.degrees(math.atan2(x2 - x, -(y2 - y)))
def nguoi(ma, x, y, goc=0, z=None, nhin=None, s=None):
    """z=None: dò mặt đất ngay dưới chân; báo VƯỚNG khi có vật cao hơn .32 m tại chỗ đứng."""
    if nhin: goc = huong(x, y, *nhin)
    me = nap(ma); p = diem(x, y, 0)
    if me is None: return None
    if z is None:
        bpy.context.view_layer.update(); r = K_.sc.ray_cast(bpy.context.evaluated_depsgraph_get(), p + Vector((0, 0, 2.2)), Vector((0, 0, -1))); z = 0
        if r[0]:
            z = r[1].z - p.z
            if z > .32: print('VƯỚNG', ma, round(p.x, 1), round(p.y, 1), 'cao', round(z, 2), r[4].name); z = 0
    return dat(me, x, y, z, goc, s or K_.rn.uniform(.97, 1.03))
def nhom(ds, x, y, r=.68, goc=0, z=None): return [nguoi(m, x + r * math.cos(a), y + r * math.sin(a), nhin=(x, y), z=z) for i, m in enumerate(ds) for a in [math.radians(goc + 360 * i / len(ds))]]
def ngoi(ma, x, y, goc=0, z=0):
    assert ma in NGOI, f'"{ma}" là dáng đứng; dáng ngồi có {" ".join(NGOI)}'
    return nguoi(ma, x, y, goc + 180, z=z, s=1.0)
def qua_gan(vi_tri_may, tieu_cu=28, gan=3.0):
    """Báo nhân vật đứng quá gần máy ảnh (lộ là mẫu 3D)."""
    r = [(o.name, round((o.matrix_world.translation.xy - Vector(vi_tri_may[:2])).length, 1)) for o in K_.sc.objects if o.name.startswith('ng_')]; r = [q for q in r if q[1] < gan * tieu_cu / 28]; r and print('GẦN MÁY', r); return r
