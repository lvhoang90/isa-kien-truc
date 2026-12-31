# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Bề mặt vật liệu: hạt, xước, rỗ, vân, cạnh vát, chỗ sạch chỗ bẩn. chup() tự gọi nang() một lần trước khi dựng ảnh.
Hệ số phản xạ kim loại, chiết suất lấy từ PhysicallyBased (physicallybased.info, CC0). Kích thước hạt, vân là mét thật, không cần ảnh tải về.
    python be_mat.py ra 64 1600       bảng mẫu soi cận từng vật liệu
Vật liệu tự tạo: đặt M['ten']['be_mat'] = 'go' (hoặc 'khong' để giữ nguyên). Đặt biến BE_MAT=0 khi chỉ cần ảnh nháp nhanh."""
import bpy, math
KL = dict(nhom=(.916, .923, .924), inox=(.669, .639, .598), kem=(.808, .844, .865), dong=(.932, .623, .522), dong_thau=(.910, .778, .423), sat=(.530, .513, .494))
LOAI = dict(
    vua='trang kem cam tuong tuong_xanh tran nh_xanh', be_tong='be_tong be_tong_sang', da='da da_sang lat be nh_da', nhua_duong='nhua', co='co sb_co', dat='dat dat_dao', vo_cay='than', cat='cat', nuoc='nuoc', kinh='kinh kinh_trong', guong='guong',
    go='go go_sang go_dung go_toi may van_khuon', san_go='san_go', gach='san gach_men gach_wc san_bep', men='men_trang', gach_xay='gach_xay', inox='inox inox_mo thep_ket thep_ket2', nhom='nhom', kem='ma_kem mam', dong='dong', ri='thep_ri', son='son_vang son_cam son_xanh son_do thep_do thep_xam bien_xanh', ton='ton_trang ton_xam ton_xanh ton_la',
    nhua='den_nhua nhe xam mang do b1 b2 b3 b4 luoi san_xanh san_la san_cam vach vach_vang', cao_su='cao_su gang', vai='vai_navy vai_xam vai_cam vai_la vai_trang', giay='thung giay', epoxy='epoxy', su='su', bo='rem da_ong gach_co xe_co luoi_ht luoi_xanh bot_nuoc pin kinh_xe')
TRA = {t: k for k, v in LOAI.items() for t in v.split()}

class Lop:
    """Xếp thêm lớp lên một vật liệu Principled có sẵn."""
    def __init__(s, m):
        s.m, s.N, s.K = m, m.node_tree.nodes, m.node_tree.links.new; s.B = s.N['Principled BSDF']; s.i = s.B.inputs; s.g = s.n('NewGeometry'); s.P = s.g.outputs['Position']; s.cao = None; s.ct = {}
    def n(s, k, **q): r = s.N.new('ShaderNode' + k); [setattr(r, a, b) for a, b in q.items()]; return r
    def noi(s, a, o): s.K(a, o) if isinstance(a, bpy.types.NodeSocket) else setattr(o, 'default_value', a)
    def t(s, op, *a):
        """Phép toán trên số hoặc đầu nối."""
        r = s.n('Math', operation=op); [s.noi(q, r.inputs[k]) for k, q in enumerate(a)]; return r.outputs[0]
    def vc(s, tl):
        """Tọa độ thật nhân tỷ lệ theo ba trục."""
        r = s.n('VectorMath', operation='MULTIPLY'); s.K(s.P, r.inputs[0]); r.inputs[1].default_value = tl; return r.outputs[0]
    def nh(s, co, ct=4, vec=None, meo=0, nham=.5): r = s.n('TexNoise'); s.K(vec or s.P, r.inputs['Vector']); r.inputs['Scale'].default_value = co; r.inputs['Detail'].default_value = ct; r.inputs['Distortion'].default_value = meo; r.inputs['Roughness'].default_value = nham; return r.outputs[0]
    def o(s, co, ra='Distance', kieu='F1', vec=None, ngau=1): r = s.n('TexVoronoi', feature=kieu); s.K(vec or s.P, r.inputs['Vector']); r.inputs['Scale'].default_value = co; r.inputs['Randomness'].default_value = ngau; return r.outputs[ra]
    def mr(s, v, a, b, c=0, d=1, em=True): r = s.n('MapRange', interpolation_type='SMOOTHSTEP' if em else 'LINEAR'); s.K(v, r.inputs[0]); [s.noi(q, r.inputs[k + 1]) for k, q in enumerate((a, b, c, d))]; return r.outputs[0]
    def gan(s, a, b):
        """1 ở gần máy, 0 ở xa: hạt nhỏ không gây nhiễu khi nhìn từ xa."""
        if (a, b) not in s.ct: s.ct[a, b] = s.mr(s.n('CameraData').outputs['View Distance'], a, b, 1, 0)
        return s.ct[a, b]
    def mau(s): q = s.i['Base Color']; return q.links[0].from_socket if q.links else tuple(q.default_value)
    def pha(s, f, b, kieu='MIX', a=None):
        """Đổi màu gốc: MULTIPLY nhân với b, MIX trộn sang b theo f."""
        r = s.n('Mix', data_type='RGBA', blend_type=kieu); s.noi(f, r.inputs[0]); s.noi(a or s.mau(), r.inputs[6]); s.noi(b if isinstance(b, bpy.types.NodeSocket) else (*b, 1), r.inputs[7]); s.K(r.outputs[2], s.i['Base Color'])
    def dam(s, v): s.pha(1, v, 'MULTIPLY')
    def nham(s, v): s.noi(v, s.i['Roughness'])
    def goc_nham(s): return s.i['Roughness'].default_value
    def loi(s, h, sau, manh=1.0):
        """Lồi lõm: h là chiều cao 0..1, sau là mét."""
        if s.cao is not None and sau >= .009: q = s.t('MULTIPLY', h, sau * (manh if isinstance(manh, (int, float)) else 1)); s.cao = q if s.cao == 0 else s.t('ADD', s.cao, q); s.tong += sau * (manh if isinstance(manh, (int, float)) else 1); return
        r = s.n('Bump'); s.noi(manh, r.inputs['Strength']); r.inputs['Distance'].default_value = sau; s.K(h, r.inputs['Height']); q = s.i['Normal']; q.links and s.K(q.links[0].from_socket, r.inputs['Normal']); s.K(r.outputs[0], q)
    def nho_that(s):
        """Từ đây các lớp sâu từ 9 mm trở lên thành nhấp nhô thật, không phải bóng giả."""
        s.cao = 0; s.tong = 0
    def xong_nho(s):
        if not s.cao: return
        d = s.n('Displacement'); d.inputs['Midlevel'].default_value = s.tong * .62; d.inputs['Scale'].default_value = 1; s.K(s.cao, d.inputs['Height']); o = next(q for q in s.N if q.bl_idname == 'ShaderNodeOutputMaterial'); s.K(d.outputs[0], o.inputs['Displacement']); s.m.displacement_method = 'BOTH'; s.m['nho_that'] = 1
    def vat(s, r=.003):
        """Cạnh vát nhỏ bắt sáng, thứ làm khối hộp hết giống đồ họa."""
        b = s.n('Bevel', samples=4); b.inputs[0].default_value = r; q = s.i['Normal']; q.links and s.K(q.links[0].from_socket, b.inputs['Normal']); s.K(b.outputs[0], q); s.bv = b.outputs[0]
    def khe(s, xa=.35, manh=.35, mau_=(.55, .50, .44)):
        """Bụi đọng ở khe, chân tường."""
        a = s.n('AmbientOcclusion', samples=4); a.inputs['Distance'].default_value = xa; f = s.t('MULTIPLY', s.t('SUBTRACT', 1, a.outputs['AO']), s.t('MULTIPLY', s.nh(3, 6), 2 * manh)); s.pha(f, mau_, 'MULTIPLY')
    def dung(s): q = s.n('SeparateXYZ'); s.K(s.g.outputs['Normal'], q.inputs[0]); return s.mr(s.t('ABSOLUTE', q.outputs[2]), .3, .6, 1, 0)
    def rieng(s): return s.g.outputs['Random Per Island']

# ---------------- từng nhóm bề mặt
def vua(s, k):
    s.vat(.004); s.loi(s.nh(1.1, 2), .010, .35); s.loi(s.nh(420, 3), .0012, s.t('MULTIPLY', s.gan(3, 16), .55)); s.dam(s.mr(s.nh(.55, 7, nham=.62), .3, .7, .945, 1.02)); s.nham(s.mr(s.nh(2.6, 5), .3, .7, max(.45, s.goc_nham() - .1), min(1, s.goc_nham() + .12)))
    if k in ('trang', 'kem', 'cam'): s.dam(s.t('SUBTRACT', 1, s.t('MULTIPLY', s.dung(), s.mr(s.nh(1, 6, s.vc((5.5, 5.5, .28))), .56, .80, 0, .10)))); s.khe(.5, .22)
def be_tong(s, k):
    s.vat(.008); q = s.n('SeparateXYZ'); s.K(s.P, q.inputs[0]); d = s.dung(); ro = s.mr(s.o(26), .02, .085, 0, 1); ro2 = s.t('MAXIMUM', ro, s.mr(s.nh(5, 3), .48, .56, 1, 0)); van = s.t('PINGPONG', q.outputs[2], .61); mach = s.t('MAXIMUM', s.mr(van, .002, .008, 0, 1), s.t('SUBTRACT', 1, d))
    s.dam(s.mr(s.nh(.8, 9, nham=.65), .28, .72, .80, 1.10)); s.dam(s.mr(s.nh(38, 5), .3, .7, .93, 1.05)); s.dam(s.t('SUBTRACT', 1, s.t('MULTIPLY', d, s.mr(s.nh(1, 7, s.vc((4.2, 4.2, .22))), .50, .78, 0, .26)))); s.dam(s.mr(ro2, 0, 1, .55, 1)); s.dam(s.mr(mach, 0, 1, .80, 1))
    s.loi(s.nh(.9, 3), .012, .5); s.loi(ro2, .004, s.gan(8, 40)); s.loi(mach, .003, .7); s.loi(s.nh(260, 4), .0010, s.t('MULTIPLY', s.gan(3, 18), .7)); s.nham(s.mr(s.nh(1.7, 6), .3, .7, .62, .92)); s.khe(.6, .35)
def da(s, k):
    s.vat(.004); s.dam(s.mr(s.o(210, 'Color'), 0, 1, .86, 1.10)); s.dam(s.mr(s.nh(.4, 8), .3, .7, .88, 1.05)); s.loi(s.nh(240, 4), .0009, s.t('MULTIPLY', s.gan(4, 22), .6)); s.nham(s.mr(s.nh(3, 6), .3, .7, max(.12, s.goc_nham() - .14), min(.95, s.goc_nham() + .1)))
    if k == 'da_sang' or k == 'nh_da': s.pha(s.mr(s.t('ABSOLUTE', s.t('SUBTRACT', s.nh(1.7, 9, meo=1.6), .5)), 0, .022, .42, 0), (.40, .39, .38))
def nhua_duong(s, k):
    v = s.o(95, 'Color'); g = s.gan(9, 60); s.dam(s.mr(s.nh(.10, 6), .3, .7, .78, 1.22)); s.dam(s.mr(s.nh(1.1, 8, nham=.7), .3, .7, .88, 1.12)); q = s.n('Mix', data_type='FLOAT'); s.K(g, q.inputs[0]); q.inputs[2].default_value = 1; s.K(s.mr(v, .1, 1, .55, 1.75, False), q.inputs[3]); s.dam(q.outputs[0])
    n = s.t('MAXIMUM', s.mr(s.o(.33, 'Distance', 'DISTANCE_TO_EDGE', s.meo_(.9, .5)), 0, .006, 0, 1), s.mr(s.nh(.09, 2), .60, .66, 1, 0)); s.dam(s.mr(n, 0, 1, .72, 1)); s.loi(s.o(95), .0045, s.t('MULTIPLY', g, .9)); s.loi(s.nh(.7, 3), .006, .3); s.nham(s.mr(s.nh(.22, 5), .35, .7, .72, .95))
def _meo(s, co, m): r = s.n('VectorMath', operation='MULTIPLY_ADD'); q = s.n('TexNoise'); s.K(s.P, q.inputs['Vector']); q.inputs['Scale'].default_value = co; q.inputs['Detail'].default_value = 5; s.K(q.outputs['Color'], r.inputs[0]); r.inputs[1].default_value = (m, m, m); s.K(s.P, r.inputs[2]); return r.outputs[0]
Lop.meo_ = _meo
def co(s, k):
    s.pha(s.mr(s.nh(.045, 6), .42, .66, 0, .34), (.15, .17, .045)); s.dam(s.mr(s.nh(.35, 7, nham=.65), .3, .7, .74, 1.20)); s.dam(s.mr(s.nh(9, 6, nham=.7), .32, .68, .62, 1.35)); f = s.nh(85, 3, s.vc((1, 1, .3))); s.dam(s.mr(f, .3, .7, .62, 1.38)); s.pha(s.mr(s.o(1.3), .02, .05, .16, 0), (.16, .10, .05))
    s.loi(s.nh(9, 6, nham=.7), .05, .8); s.loi(f, .02, s.gan(10, 60)); s.nham(.92); s.i['Specular IOR Level'].default_value = .15
def dat(s, k):
    am = s.mr(s.nh(.22, 6, nham=.6), .50, .64, 0, 1); s.dam(s.mr(s.nh(2.4, 9, nham=.7), .3, .7, .66, 1.28)); s.dam(s.mr(s.nh(70, 5), .3, .7, .74, 1.24)); so = s.mr(s.o(7, vec=s.meo_(6, .06)), .10, .16, 1, 0); so = s.t('MULTIPLY', so, s.mr(s.nh(1.3, 3), .50, .58)); s.pha(s.t('MULTIPLY', so, .75), (.36, .30, .24)); s.dam(s.mr(am, 0, 1, 1, .55)); s.nham(s.mr(am, 0, 1, .96, .50))
    s.loi(s.nh(1.4, 6), .10, .7); s.loi(s.nh(11, 7, nham=.65), .035, .9); s.loi(so, .03, .8); s.loi(s.nh(120, 4), .003, s.gan(6, 35))
def vo_cay(s, k):
    k == 'than' and s.pha(1, (.155, .125, .098)); f = s.nh(1, 7, s.vc((26, 26, 3.2)), .7, .65); s.dam(s.mr(f, .32, .62, .42, 1.25)); s.pha(s.mr(s.nh(2.6, 6), .56, .70, 0, .45), (.21, .23, .17)); s.loi(f, .020, 1); s.loi(s.nh(90, 5), .003, s.gan(5, 25)); s.nham(.92)
def cat(s, k):
    s.pha(1, (.44, .386, .231)); s.dam(s.mr(s.nh(1.6, 7), .3, .7, .74, 1.0)); s.dam(s.mr(s.o(900, 'Color'), 0, 1, .70, 1.28)); s.pha(s.mr(s.nh(.5, 4), .55, .7, 0, .25), (.34, .27, .16)); w = s.n('TexWave', wave_profile='SIN'); s.K(s.meo_(.8, .6), w.inputs[0]); w.inputs['Scale'].default_value = 2.2; w.inputs['Distortion'].default_value = 3.5; w.inputs['Detail Scale'].default_value = .6; s.loi(w.outputs[1], .010, .9); s.loi(s.nh(1.6, 5), .055, .8); s.loi(s.nh(24, 5), .0060, .8); s.loi(s.nh(700, 2), .0011, s.gan(2, 14)); s.nham(.94); s.i['Diffuse Roughness'].default_value = 1
def nuoc(s, k):
    a = s.nh(1.5, 4, s.vc((1, 1.6, 1)), 1.0); b = s.nh(6.5, 5, meo=.7); s.loi(a, .060, .5); s.loi(b, .012, .6); s.i['IOR'].default_value = 1.3325; s.nham(.015); v = s.meo_(1.1, .75)
    e = s.t('POWER', s.mr(s.o(2.3, 'Distance', 'DISTANCE_TO_EDGE', v), 0, .30, 1, 0), 5); e2 = s.t('POWER', s.mr(s.o(3.9, 'Distance', 'DISTANCE_TO_EDGE', s.meo_(1.9, .5)), 0, .26, 1, 0), 5); s.pha(1, (.030, .125, .135)); s.dam(s.mr(s.nh(.3, 5), .3, .7, .62, 1.25)); s.pha(s.t('MULTIPLY', s.t('ADD', e, e2), s.t('MULTIPLY', s.gan(10, 60), .20)), (.20, .46, .46))
def nuoc_ao(s, k): s.loi(s.nh(2.2, 4, meo=.8), .020, .4); s.i['IOR'].default_value = 1.3325; s.nham(.02); s.dam(s.mr(s.nh(.8, 5), .3, .7, .7, 1.3))      # nước ao đục, không thấy đáy
def kinh(s, k): pass
def go(s, k):
    p = next((q for q in s.N if q.bl_idname == 'ShaderNodeMapping'), None); r = s.rieng()
    if p: q = s.n('CombineXYZ'); [s.K(s.t('MULTIPLY', r, z), q.inputs[j]) for j, z in enumerate((37, 91, 53))]; s.K(q.outputs[0], p.inputs['Location']); vec = p.outputs[0]
    else: vec = s.P
    w = s.n('TexWave', wave_profile='SAW'); s.K(vec, w.inputs[0]); w.inputs['Scale'].default_value = .16; w.inputs['Distortion'].default_value = 7; w.inputs['Detail'].default_value = 3; w.inputs['Detail Scale'].default_value = .5; x = s.n('VectorMath', operation='MULTIPLY'); s.K(vec, x.inputs[0]); x.inputs[1].default_value = (3, 9, 9); f = s.nh(1.6, 5, x.outputs[0])
    s.dam(s.mr(w.outputs[1], 0, 1, .84, 1.08)); s.dam(s.mr(f, .32, .60, .70, 1.06)); s.dam(s.t('ADD', .86, s.t('MULTIPLY', r, .26))); g = s.goc_nham(); s.vat(.0025); s.nham(s.mr(f, .3, .7, min(.85, g + .16), max(.18, g - .08))); s.loi(f, .0010, s.t('MULTIPLY', s.gan(4, 20), .9)); s.i['Coat Weight'].default_value = .12 if g < .5 else 0; s.i['Coat Roughness'].default_value = .25
def san_go(s, k):
    b = next(q for q in s.N if q.bl_idname == 'ShaderNodeTexBrick'); q = s.n('VectorMath', operation='MULTIPLY_ADD'); s.K(s.P, q.inputs[0]); q.inputs[1].default_value = (1.6, 24, 1); s.K(b.outputs[0], q.inputs[2]); f = s.nh(1.6, 7, q.outputs[0], .8); w = s.nh(5, 5, q.outputs[0]); mach = s.t('SUBTRACT', 1, b.outputs['Factor'] if 'Factor' in b.outputs else b.outputs[1])
    s.dam(s.mr(f, .28, .72, .66, 1.18)); s.dam(s.mr(w, .3, .62, .84, 1.05)); s.nham(s.mr(f, .3, .7, .46, .28)); s.loi(w, .0006, s.gan(4, 18)); s.loi(mach, .0016, .9)
def gach(s, k, men=False):
    b = next((q for q in s.N if q.bl_idname == 'ShaderNodeTexBrick'), None); g = s.goc_nham()
    if b: F = b.outputs['Factor'] if 'Factor' in b.outputs else b.outputs[1]; s.dam(s.mr(s.nh(2.2, 8), .3, .7, .93, 1.04)); s.nham(s.t('ADD', s.mr(s.nh(1.4, 6), .3, .7, max(.05, g * .75), g * 1.35), s.t('MULTIPLY', F, .5))); s.loi(s.t('SUBTRACT', 1, F), .0022, .9)
    s.loi(s.nh(7 if men else 3, 2), .0022 if men else .0012, .5); men or s.loi(s.nh(320, 3), .0005, s.t('MULTIPLY', s.gan(3, 14), .4))
def men(s, k): gach(s, k, True)
def gach_xay(s, k):
    b = next(q for q in s.N if q.bl_idname == 'ShaderNodeTexBrick'); F = b.outputs['Factor'] if 'Factor' in b.outputs else b.outputs[1]; s.dam(s.mr(s.nh(9, 7, nham=.7), .3, .7, .68, 1.22)); s.loi(s.t('SUBTRACT', 1, F), .009, 1); s.loi(s.nh(70, 6), .004, s.gan(6, 30)); s.nham(.93); s.khe(.4, .3)
def inox(s, k):
    s.pha(1, KL['inox']); s.i['Metallic'].default_value = 1; s.vat(.0015); x = s.nh(1, 3, s.vc((900, 900, 9))); y = s.nh(1, 3, s.vc((7, 700, 900))); d = s.dung(); q = s.n('Mix', data_type='FLOAT'); s.K(d, q.inputs[0]); s.K(y, q.inputs[2]); s.K(x, q.inputs[3]); f = q.outputs[0]
    s.nham(s.t('ADD', s.mr(f, .25, .75, .20, .34), s.mr(s.nh(2.1, 6), .45, .72, 0, .10))); s.i['Anisotropic'].default_value = .55; s.loi(f, .00022, s.t('MULTIPLY', s.gan(2.5, 12), .8)); s.loi(s.nh(1.6, 2), .0025, .25)
def nhom(s, k):
    s.i['Metallic'].default_value = .35; s.vat(.0018); s.nham(s.mr(s.nh(3, 6), .3, .7, .32, .46)); s.loi(s.nh(1300, 2), .00025, s.t('MULTIPLY', s.gan(2, 10), .7)); s.dam(s.mr(s.nh(.9, 4), .3, .7, .92, 1.08))
def kem(s, k):
    s.pha(1, tuple(q * (.72 if k == 'ma_kem' else .95) for q in KL['kem' if k == 'ma_kem' else 'nhom'])); s.i['Metallic'].default_value = 1; s.vat(.0015)
    if k == 'ma_kem': c = s.o(85, 'Color', vec=s.meo_(40, .01)); s.dam(s.mr(c, 0, 1, .74, 1.16, False)); s.nham(s.t('ADD', s.mr(c, 0, 1, .30, .50, False), s.mr(s.nh(1.5, 6), .5, .75, 0, .16)))
    else: s.nham(s.mr(s.nh(6, 5), .3, .7, .16, .30))
def dong(s, k): s.pha(1, tuple(q * .82 for q in KL['dong_thau'])); s.i['Metallic'].default_value = 1; s.vat(.0015); s.nham(s.mr(s.nh(5, 7), .3, .7, .16, .36)); s.dam(s.mr(s.nh(1.4, 7), .35, .7, .72, 1.05))
def ri(s, k): f = s.nh(14, 9, nham=.72); s.pha(s.mr(f, .52, .66), (.30, .095, .025)); s.pha(s.mr(s.nh(5, 6), .55, .70, 0, .8), (.055, .030, .022)); s.loi(f, .002, s.gan(6, 30)); s.nham(.9); s.vat(.002)
def son(s, k):
    s.vat(.003); g = s.goc_nham(); s.nham(s.mr(s.nh(2.4, 7), .3, .72, max(.16, g - .10), g + .16)); s.loi(s.nh(230, 2), .00035, s.t('MULTIPLY', s.gan(3, 14), .5)); s.dam(s.mr(s.nh(.8, 6), .3, .7, .86, 1.05)); s.i['Coat Weight'].default_value = .25; s.i['Coat Roughness'].default_value = .12
    d = s.n('VectorMath', operation='DOT_PRODUCT'); s.K(s.bv, d.inputs[0]); s.K(s.g.outputs['True Normal'], d.inputs[1]); mon = s.t('MULTIPLY', s.mr(d.outputs['Value'], .90, .985, 1, 0), s.mr(s.nh(24, 6), .54, .60)); s.pha(s.t('MULTIPLY', mon, .85), (.16, .15, .145)); s.khe(.25, .3, (.40, .34, .28))
def ton(s, k): s.dam(s.mr(s.nh(.35, 7), .3, .7, .92, 1.05)); s.dam(s.t('SUBTRACT', 1, s.t('MULTIPLY', s.dung(), s.mr(s.nh(1, 6, s.vc((3.5, 3.5, .15))), .54, .8, 0, .13)))); s.nham(s.mr(s.nh(1.2, 6), .3, .7, .30, .50)); s.loi(s.nh(.8, 2), .008, .3)
def nhua(s, k): g = s.goc_nham(); s.vat(.0025); s.nham(s.mr(s.nh(3.5, 6), .3, .7, max(.08, g - .07), min(1, g + .09))); s.loi(s.nh(750, 2), .00035, s.t('MULTIPLY', s.gan(2, 9), .55)); s.dam(s.mr(s.nh(1.8, 6), .3, .7, .95, 1.03))
def cao_su(s, k): s.vat(.004); s.nham(s.mr(s.nh(9, 6), .3, .7, .62, .9)); s.pha(s.mr(s.nh(4, 7), .5, .72, 0, .5), (.075, .068, .060)); s.loi(s.nh(500, 2), .0006, s.gan(2, 10))
def vai(s, k, buoc=.0013):
    """Vải dệt trơn: sợi dọc sợi ngang luồn nhau thật, sợi to nhỏ không đều, mỗi sợi một sắc."""
    w = s.n('TexNoise'); s.K(s.P, w.inputs['Vector']); w.inputs['Scale'].default_value = 55; x, y, z = s.n('SeparateXYZ'), s.n('SeparateXYZ'), s.n('VectorMath', operation='MULTIPLY_ADD'); s.K(w.outputs['Color'], z.inputs[0]); z.inputs[1].default_value = (.0013,) * 3; s.K(s.P, z.inputs[2]); s.K(z.outputs[0], x.inputs[0]); s.K(s.g.outputs['Normal'], y.inputs[0])
    len_ = s.t('GREATER_THAN', s.t('ABSOLUTE', y.outputs[2]), .62); ben = s.t('GREATER_THAN', s.t('ABSOLUTE', y.outputs[0]), .62); chon = lambda f, a, b: s.t('ADD', s.t('MULTIPLY', f, a), s.t('MULTIPLY', s.t('SUBTRACT', 1, f), b)); u, v = chon(ben, x.outputs[1], x.outputs[0]), chon(len_, x.outputs[1], x.outputs[2]); a, b = s.t('DIVIDE', u, buoc), s.t('DIVIDE', v, buoc); pi = math.pi
    def soi(p, q, sg): n = s.t('FLOOR', p); return s.t('MULTIPLY', s.t('POWER', s.t('ABSOLUTE', s.t('SINE', s.t('MULTIPLY', p, pi))), .55), s.t('ADD', .58, s.t('MULTIPLY', sg * .42, s.t('COSINE', s.t('MULTIPLY', s.t('ADD', s.t('ADD', q, .5), n), pi))))), n
    h1, n1 = soi(a, b, 1); h2, n2 = soi(b, a, -1); h = s.t('MAXIMUM', h1, h2); doc = s.t('GREATER_THAN', h1, h2); ng = s.n('TexWhiteNoise', noise_dimensions='1D'); s.K(s.t('ADD', chon(doc, n1, n2), s.t('MULTIPLY', doc, 517.3)), ng.inputs['W']); g = s.gan(1.6, 7); m = s.n('Mix', data_type='FLOAT'); s.K(g, m.inputs[0]); m.inputs[2].default_value = 1; s.K(s.t('MULTIPLY', s.mr(ng.outputs['Value'], 0, 1, .80, 1.20, False), s.mr(h, .25, .9, .42, 1.12)), m.inputs[3]); s.dam(m.outputs[0])
    s.loi(h, .00055, g); s.loi(s.nh(900, 3), .00022, s.gan(1.0, 3)); s.loi(s.nh(9, 4), .006, .30); s.dam(s.mr(s.nh(3, 6), .3, .7, .90, 1.07)); s.i['Sheen Weight'].default_value = .30; s.i['Sheen Roughness'].default_value = .45; s.i['Diffuse Roughness'].default_value = 1; s.nham(.95); s.i['Specular IOR Level'].default_value = .2
def giay(s, k): s.dam(s.mr(s.nh(3, 7), .3, .7, .90, 1.05)); s.dam(s.mr(s.nh(1, 3, s.vc((40, 40, 700))), .3, .7, .93, 1.05)); s.vat(.003); s.loi(s.nh(1.4, 3), .004, .35); s.nham(.86)
def epoxy(s, k): s.loi(s.nh(1.3, 3), .0035, .35); s.nham(s.mr(s.nh(.8, 8, nham=.65), .32, .70, .09, .30)); s.dam(s.mr(s.nh(.3, 7), .3, .7, .92, 1.05)); s.pha(s.mr(s.nh(1, 7, s.vc((.5, 9, 1))), .60, .76, 0, .16), (.10, .10, .10))
def su(s, k): s.vat(.004); s.nham(.055); s.i['Coat Weight'].default_value = .4
def guong(s, k): pass
def la_cay(s):
    """Lá có ánh sáng xuyên qua, mặt lá hơi bóng, mỗi lá một sắc; gân giữa và gân bên theo thuộc tính 'phien' của lá."""
    A = s.n('Attribute', attribute_name='phien'); T = s.n('SeparateXYZ'); s.K(A.outputs['Vector'], T.inputs[0]); ax = s.t('ABSOLUTE', T.outputs[0]); hg = s.t('ABSOLUTE', s.t('SUBTRACT', s.t('FRACT', s.t('MULTIPLY', s.t('SUBTRACT', T.outputs[1], s.t('MULTIPLY', ax, .17)), 10.5)), .5)); g2 = s.t('MULTIPLY', s.mr(hg, .06, 0), s.mr(ax, .95, .5)); gv = s.t('MULTIPLY', s.t('MAXIMUM', s.mr(ax, .075, .02), s.t('MULTIPLY', g2, .6 * (kg := s.m.get('gan', .4)))), T.outputs[2]); cao = s.t('MULTIPLY', s.t('SUBTRACT', s.mr(hg, 0, .5, 0, 1, False), s.t('MULTIPLY', gv, .8)), T.outputs[2]); bu = s.n('Bump'); bu.inputs['Strength'].default_value = .08 + .45 * s.m.get('gan', .4); bu.inputs['Distance'].default_value = .003; s.K(cao, bu.inputs['Height']); s.K(bu.outputs[0], s.i['Normal']); s.dam(s.t('ADD', 1, s.t('MULTIPLY', gv, .85)))
    r = s.rieng(); s.dam(s.t('ADD', .72, s.t('MULTIPLY', r, .56))); s.nham(.42); s.i['Specular IOR Level'].default_value = .4; o = next(q for q in s.N if q.bl_idname == 'ShaderNodeOutputMaterial'); t = s.n('BsdfTranslucent'); x = s.n('MixShader'); x.inputs[0].default_value = .34; q = s.n('Mix', data_type='RGBA', blend_type='MULTIPLY'); q.inputs[0].default_value = 1; s.noi(s.mau(), q.inputs[6]); q.inputs[7].default_value = (1.5, 1.45, .7, 1); s.K(q.outputs[2], t.inputs[0]); s.K(s.B.outputs[0], x.inputs[1]); s.K(t.outputs[0], x.inputs[2]); s.K(x.outputs[0], o.inputs[0])
def _kinh_that(m):
    """Kính xây dựng: mặt gợn rất nhẹ nên ảnh phản chiếu cong nhẹ như kính cường lực."""
    N, K = m.node_tree.nodes, m.node_tree.links.new; g, n, b = [N.new('ShaderNode' + q) for q in ('NewGeometry', 'TexNoise', 'Bump')]; K(g.outputs['Position'], n.inputs['Vector']); n.inputs['Scale'].default_value = .9; n.inputs['Detail'].default_value = 1.5; b.inputs['Distance'].default_value = .010; b.inputs['Strength'].default_value = .22; K(n.outputs[0], b.inputs['Height']); [K(b.outputs[0], q.inputs['Normal']) for q in N if q.bl_idname in ('ShaderNodeBsdfGlossy', 'ShaderNodeLayerWeight')]
NEN_UOT = ('nhua_duong', 'be_tong', 'da', 'gach', 'dat', 'cat', 'son', 'go', 'gach_xay', 'vua')
def lam_uot(s, l):
    """Mặt ướt sau mưa: sẫm hơn, bóng hơn; chỗ trũng đọng vũng phẳng, có vòng sóng do giọt rơi."""
    d = s.t('SUBTRACT', 1, s.dung()); f0 = s.i['Roughness'].links[0].from_socket if s.i['Roughness'].links else s.goc_nham(); xop = l in ('nhua_duong', 'be_tong', 'dat', 'cat', 'gach_xay', 'da')
    vung = s.t('MULTIPLY', d, s.mr(s.nh(.30, 4, nham=.55), .50, .56)) if l not in ('go', 'son', 'vua') else 0.0; s.dam(s.mr(d, 0, 1, .82, .56 if xop else .78)); ao = s.n('Mix', data_type='FLOAT'); s.noi(vung, ao.inputs[0]); s.K(s.t('MULTIPLY', f0, s.mr(d, 0, 1, .72, .38)), ao.inputs[2]); ao.inputs[3].default_value = .015; s.nham(ao.outputs[0])
    if l in ('go', 'son', 'vua'): return
    s.pha(s.t('MULTIPLY', vung, .55), (.030, .030, .028)); q = s.i['Normal']; c = s.n('TexVoronoi'); s.K(s.P, c.inputs['Vector']); c.inputs['Scale'].default_value = 5.5; r = c.outputs['Distance']; song = s.t('MULTIPLY', s.t('SINE', s.t('MULTIPLY', r, 95)), s.mr(r, .02, .42, 1, 0)); b = s.n('Bump'); b.inputs['Strength'].default_value = .5; b.inputs['Distance'].default_value = .0022; s.K(song, b.inputs['Height']); m = s.n('Mix', data_type='VECTOR'); s.K(vung, m.inputs[0]); s.K(q.links[0].from_socket if q.links else s.g.outputs['Normal'], m.inputs[4]); s.K(b.outputs[0], m.inputs[5]); s.K(m.outputs[1], q)
# ---------------- dấu vết thời gian
def tuoi_tac(s, m):
    """Lớp thời gian trên bề mặt cũ, mỗi loại 0..1 (đặt bằng cu_hoa): reu rêu xanh ở chân tường, gờ, khe ẩm; vet vệt nước đen chảy dưới gờ; bong mảng vữa bong lộ gạch; troc sơn, vôi tróc lộ lớp dưới; nut vết nứt chân chim; phai ố màu loang lổ."""
    q = lambda k: float(m.get('tt_' + k, 0)); san = m.get('tt_san', 0.0); x, y, z = s.n('SeparateXYZ').outputs, 0, 0; s.K(s.P, x[0].node.inputs[0]); z = s.t('SUBTRACT', x[2], san)
    N_ = s.n('SeparateXYZ'); s.K(s.g.outputs['True Normal'], N_.inputs[0]); up = s.mr(N_.outputs[2], .25, .8); dung_ = s.dung()
    cr = s.n('VectorMath', operation='CROSS_PRODUCT'); s.K(s.g.outputs['True Normal'], cr.inputs[0]); cr.inputs[1].default_value = (0, 0, 1); dt = s.n('VectorMath', operation='DOT_PRODUCT'); s.K(cr.outputs[0], dt.inputs[0]); s.K(s.P, dt.inputs[1]); u = dt.outputs['Value']; uv = s.n('CombineXYZ'); s.K(u, uv.inputs[0]); s.K(x[2], uv.inputs[1])
    a = s.n('AmbientOcclusion', samples=2); a.inputs['Distance'].default_value = 1.1; tren = s.n('Combine' + 'XYZ'); s.K(N_.outputs[0], tren.inputs[0]); s.K(N_.outputs[1], tren.inputs[1]); tren.inputs[2].default_value = 1.6; s.K(tren.outputs[0], a.inputs['Normal']); mai = s.t('SUBTRACT', 1, a.outputs['AO'])          # phần bị gờ, mái phía trên che
    k_ = s.n('AmbientOcclusion', samples=2); k_.inputs['Distance'].default_value = .16; khe = s.t('SUBTRACT', 1, k_.outputs['AO']); chan = s.mr(s.t('ADD', z, s.mr(s.nh(1.3, 5), .3, .7, -.55, .55)), 0, 1.5, 1, 0)
    if q('phai'): s.dam(s.mr(s.nh(.45, 9, nham=.68), .30, .70, 1 - .42 * q('phai'), 1.05)); s.pha(s.t('MULTIPLY', s.mr(s.nh(.9, 8, nham=.66), .50, .68), .38 * q('phai')), (.30, .225, .13), 'MIX')
    if q('troc'):                                # lớp sơn, vôi ngoài tróc vảy, mép cong bắt sáng
        f = s.nh(2.6, 11, meo=.25, nham=.70); nguong = s.t('SUBTRACT', .675 - .16 * q('troc'), s.t('MULTIPLY', chan, .06)); t = s.mr(f, nguong, s.t('ADD', nguong, .012), 0, 1); vien = s.mr(f, s.t('SUBTRACT', nguong, .02), nguong, 0, 1); s.pha(s.t('MULTIPLY', vien, .28), (.75, .72, .64)); s.pha(s.t('MULTIPLY', t, .9), tuple(m.get('tt_lot', (.34, .30, .245)))); s.loi(s.t('SUBTRACT', 1, t), .0035, .9); s.nham(s.mr(t, 0, 1, max(.5, s.goc_nham()), .95))
    if q('bong'):                                # vữa bong: mép vữa dày 1-2 cm, bên trong là gạch mạch hồ
        b = s.n('TexBrick', offset=.5); s.K(uv.outputs[0], b.inputs['Vector']); [b.inputs[k].default_value.__class__ is float and setattr(b.inputs[k], 'default_value', v) for k, v in {'Scale': 1.0, 'Mortar Size': .011, 'Mortar Smooth': .35, 'Bias': .1, 'Brick Width': .225, 'Row Height': .076}.items()]; b.inputs['Color1'].default_value = (.30, .105, .050, 1); b.inputs['Color2'].default_value = (.175, .062, .036, 1); b.inputs['Mortar'].default_value = (.36, .32, .25, 1)
        # không đưa AO vào chiều cao bump: chậm gấp nhiều lần
        f = s.nh(.62, 9, meo=.35, nham=.60); goc_ = s.t('MULTIPLY', chan, .085); ng = s.t('SUBTRACT', .70 - .155 * q('bong'), goc_); t = s.t('MULTIPLY', s.mr(f, ng, s.t('ADD', ng, .007)), dung_); lot = s.t('MULTIPLY', s.mr(f, s.t('SUBTRACT', ng, .020), s.t('SUBTRACT', ng, .013)), dung_)
        s.pha(lot, (.37, .33, .265)); mau_g = s.n('Mix', data_type='RGBA', blend_type='MULTIPLY'); mau_g.inputs[0].default_value = 1; s.K(b.outputs[0], mau_g.inputs[6]); s.K(s.mr(s.nh(11, 7, nham=.7), .3, .7, .55, 1.25), mau_g.inputs[7]); s.pha(t, mau_g.outputs[2]); F = b.outputs[1]
        s.loi(s.t('SUBTRACT', 1, lot), .006, 1); s.loi(s.t('SUBTRACT', 1, t), .014, 1); s.loi(s.t('MULTIPLY', t, s.t('ADD', s.t('SUBTRACT', 1, F), s.t('MULTIPLY', s.nh(60, 6), .4))), .009, 1); s.nham(s.mr(t, 0, 1, .9, .97))
    if q('nut'): v = s.nh(1.2, 4); m_ = s.n('VectorMath', operation='MULTIPLY_ADD'); n3 = s.n('TexNoise'); s.K(s.P, n3.inputs['Vector']); n3.inputs['Scale'].default_value = 2.2; n3.inputs['Detail'].default_value = 7; s.K(n3.outputs[1], m_.inputs[0]); m_.inputs[1].default_value = (.55,) * 3; s.K(s.P, m_.inputs[2]); e = s.o(.85, 'Distance', 'DISTANCE_TO_EDGE', m_.outputs[0]); c = s.t('MULTIPLY', s.mr(e, .0015, .0060, 1, 0), s.mr(v, .50, .60, 0, q('nut'))); s.pha(s.t('MULTIPLY', c, .85), (.055, .048, .040)); s.loi(s.t('SUBTRACT', 1, c), .004, .9)
    if q('vet'):                                 # nước mưa kéo bụi và tảo đen từ gờ xuống
        so = s.t('MULTIPLY', s.mr(s.nh(1, 8, s.vc((3.4, 3.4, .16)), nham=.66), .40, .66), s.mr(s.nh(1, 4, s.vc((19, 19, .55))), .30, .68, .35, 1)); f = s.t('MULTIPLY', dung_, s.t('MULTIPLY', so, s.t('ADD', .16, s.mr(mai, .12, .62, 0, 1.0)))); s.pha(s.t('MINIMUM', .93, s.t('MULTIPLY', f, 1.15 * q('vet'))), (.062, .058, .046)); s.pha(s.t('MULTIPLY', s.t('MULTIPLY', up, s.mr(s.nh(1.7, 8, nham=.65), .32, .62, .25, 1)), .82 * q('vet')), (.075, .072, .056))
    if q('reu'):                                 # rêu: chân tường ẩm, mặt trên gờ, khe; viền loang vàng xanh, giữa xanh sẫm
        am = s.t('ADD', s.t('MULTIPLY', chan, .62), s.t('MULTIPLY', up, m.get('tt_ngua', .55))); f0 = s.t('ADD', s.nh(3.1, 9, nham=.66), s.t('MULTIPLY', am, .30)); f = s.t('ADD', f0, s.t('MULTIPLY', khe, .165)); ng = .80 - .20 * q('reu'); vien = s.mr(f, ng - .09, ng, 0, 1); t = s.mr(f, ng - .01, ng + .075, 0, 1)
        s.pha(s.t('MULTIPLY', vien, .52), (.150, .165, .055)); ru = s.n('Mix', data_type='RGBA'); s.K(s.mr(s.nh(23, 5), .35, .65), ru.inputs[0]); ru.inputs[6].default_value = (.030, .055, .012, 1); ru.inputs[7].default_value = (.085, .135, .026, 1); s.pha(s.t('MULTIPLY', t, .93), ru.outputs[2]); s.loi(s.t('MULTIPLY', s.mr(f0, ng - .01, ng + .075, 0, 1), s.nh(170, 5, nham=.7)), .010, s.gan(10, 60)); s.nham(.97)
def cu_hoa(ten, reu=.5, vet=.6, bong=0.0, troc=0.0, nut=.3, phai=.5, san=0.0, ngua=.55, lot=None):
    """Đặt mức dấu vết thời gian cho vật liệu ten (gọi sau khi khai vật liệu). Tường vôi vữa: bong, nut. Gỗ sơn, sắt sơn: troc. Mái ngói: reu cao, ngua=.9, bong=0. San: cao độ mặt đất."""
    from nen3d import M
    for t in ten.split(): m = M[t]; [m.__setitem__('tt_' + k, float(v)) for k, v in dict(reu=reu, vet=vet, bong=bong, troc=troc, nut=nut, phai=phai, san=san, ngua=ngua).items()]; lot and m.__setitem__('tt_lot', list(lot)); m['tt'] = 1
def nang(M, LA=None, uot=False):
    for k, m in list(M.items()):
        if m.get('da_nang'): continue
        if m.get('be_mat') == 'khong':
            if m.get('tt'): m['da_nang'] = 1; tuoi_tac(Lop(m), m)
            continue
        m['da_nang'] = 1; l = m.get('be_mat') or TRA.get(k); B = m.node_tree.nodes.get('Principled BSDF')
        if l == 'kinh': _kinh_that(m); continue
        if not B or l in ('bo', 'guong') or B.inputs['Emission Strength'].default_value > 0 and max(B.inputs['Emission Color'].default_value[:3]) > 0 or k.startswith(('xe_', 'sb_', 'bd')) and not (m.get('tt') or m.get('be_mat')): continue
        if l is None: l = 'inox' if B.inputs['Metallic'].default_value > .8 else 'nhua' if not B.inputs['Base Color'].links else None
        if not l and m.get('tt'): tuoi_tac(Lop(m), m)
        if l: s = Lop(m); l in ('dat', 'cat') and not k.startswith('sb_') and s.nho_that(); globals()[l](s, k); s.xong_nho(); m.get('tt') and tuoi_tac(s, m); uot and l in NEN_UOT and lam_uot(s, l)
    for m in (LA or {}).values(): m.get('da_nang') or (m.__setitem__('da_nang', 1), la_cay(Lop(m)))

def bang_mau(ra='ra', so=48, rong=1920):
    """Bảng mẫu: 24 bề mặt, khối vát cạnh và quả cầu, chất rời thì vun đống."""
    import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import nen3d as K; from xe_may import vat_lieu_nganh
    K.moi(); vat_lieu_nganh(); from bep import vat_lieu_bep; vat_lieu_bep(); M = K.M; M['gach_xay'] = K.gach_lat('gach_xay', (.36, .125, .065), (.44, .17, .085), (.42, .40, .37), .22, .075, .9, .5)
    DS = [('Nhôm sơn', 'nhom'), ('Inox xước', 'inox'), ('Thép mạ kẽm', 'ma_kem'), ('Thép gỉ', 'thep_ri'), ('Thép sơn', 'son_vang'), ('Đồng thau', 'dong'), ('Kính', 'kinh'), ('Bê tông', 'be_tong'), ('Tường sơn', 'trang'), ('Gạch xây', 'gach_xay'), ('Gạch men', 'men_trang'), ('Đá sáng', 'da_sang'),
        ('Gỗ sẫm', 'go'), ('Gỗ sáng', 'go_sang'), ('Sàn gỗ', 'san_go'), ('Nhựa', 'den_nhua'), ('Cao su', 'cao_su'), ('Vải', 'vai_cam'), ('Nước', 'nuoc'), ('Cát', 'cat'), ('Đất', 'dat_dao'), ('Nhựa đường', 'nhua'), ('Cỏ', 'co'), ('Bìa thùng', 'thung')]
    M['bm_nen'] = K.vl('bm_nen', (.42, .43, .44), .55); M['bm_chu'] = K.vl('bm_chu', (.012, .013, .015), .6); M['bm_nen']['be_mat'] = M['bm_chu']['be_mat'] = 'khong'; K.hop(-20, 40, -20, 40, -.2, 0, 'bm_nen')
    for i, (t, m) in enumerate(DS):
        x, y = i % 8 * 1.32, -(i // 8) * 1.75; h = .46
        if m in ('nuoc', 'cat', 'dat_dao', 'nhua', 'co'):
            K.hop(x - .48, x + .48, y - .48, y + .48, 0, h - .06, 'be_tong_sang'); [K.hop(*q, h - .06, h + (.03 if m == 'nuoc' else -.0), 'be_tong_sang') for q in ((x - .48, x + .48, y - .48, y - .44), (x - .48, x + .48, y + .44, y + .48), (x - .48, x - .44, y - .44, y + .44), (x + .44, x + .48, y - .44, y + .44))]; n = 72; f = lambda u, v: .0 if m in ('nuoc', 'nhua', 'co') else .26 * max(0, 1 - math.hypot(u, v) / .43) ** .85
            V = [(x + u, y + v, h - .012 + f(u, v)) for b_ in range(n + 1) for a in range(n + 1) for u, v in ((-.44 + .88 * a / n, -.44 + .88 * b_ / n),)]; K.khoi(V, [(b_ * (n + 1) + a, b_ * (n + 1) + a + 1, (b_ + 1) * (n + 1) + a + 1, (b_ + 1) * (n + 1) + a) for b_ in range(n) for a in range(n)], m)
        else: K.hop(x - .48, x + .48, y - .48, y + .48, 0, h, m)
    K.chot(); import bmesh
    for i, (t, m) in enumerate(DS):
        x, y = i % 8 * 1.32, -(i // 8) * 1.75
        if m not in ('nuoc', 'cat', 'dat_dao', 'nhua', 'co'): bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=64, v_segments=40, radius=.34); me = bpy.data.meshes.new('cau_' + m); bm.to_mesh(me); bm.free(); me.materials.append(M[m]); [setattr(p, 'use_smooth', True) for p in me.polygons]; o = bpy.data.objects.new('cau_' + m, me); o.location = (x, y, .46 + .338); K.sc.collection.objects.link(o)
        cu = bpy.data.curves.new('c', 'FONT'); cu.body = t; cu.font = bpy.data.fonts.load(os.path.join(K.PHONG, 'BeVietnamPro-SemiBold.ttf'), check_existing=True); cu.size = .15; cu.align_x = 'CENTER'; o = bpy.data.objects.new('c', cu); o.location = (x, y - .66, .004); cu.materials.append(M['bm_chu']); K.sc.collection.objects.link(o)
    K.troi_ngay(-148, 30, -.35); K.sc['khi_xa'] = 0; K.may((4.62, -17.5, 12.6), (4.62, -1.95, .10), 58); K.chup(os.path.join(ra, 'bang-vat-lieu.png'), so, rong, (16, 8.4))
if __name__ == '__main__':
    import sys; a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; bang_mau(a[0] if a else 'ra', int(a[1]) if len(a) > 1 else 48, int(a[2]) if len(a) > 2 else 1920)
