# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Lõi dựng cảnh 3D: vật liệu, khối, cây, chữ, trời, máy ảnh. Đơn vị mét, z hướng lên.
Mọi hàm dựng vật đều vẽ tại gốc tọa độ của khung hiện hành:
    with khung(x, y, goc_do, z=0): hop(...)      # dời và xoay cả nhóm vật, lồng nhau được
Gọi moi() đầu tiên, chot() sau khi dựng xong khối, rồi troi_ngay()/hoang_hon()/noi_that(), rồi chup()."""
import bpy, bmesh, math, os, random, sys
from mathutils import Matrix, Vector, Euler
PI = math.pi; GOC = os.path.dirname(os.path.abspath(__file__)); PHONG = os.path.join(GOC, '..', 'assets')
M, G, KH = {}, {}, [Matrix.Identity(4)]; rn = random.Random(4); sc = None

def moi(hat=4):
    """Xóa cảnh, tạo bộ vật liệu chuẩn."""
    global sc
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; M.clear(); G.clear(); KH[:] = [Matrix.Identity(4)]; GOC_CAY.clear(); rn.seed(hat); _MAU.clear(); CK.clear(); SO.clear(); DEM.clear()
    M.update(
        trang=nhieu('trang', (.77, .76, .735), (.82, .81, .785), 1.5, .6), kem=nhieu('kem', (.72, .66, .54), (.78, .72, .60), 1.2, .7), cam=nhieu('cam', (.50, .125, .04), (.56, .15, .05), 2, .6), xanh=vl('xanh', (.018, .035, .16), .35),
        nhom=vl('nhom', (.035, .04, .05), .35, .7), inox=vl('inox', (.62, .63, .65), .22, 1), dong=vl('dong', (.62, .40, .16), .28, 1), da=nhieu('da', (.30, .295, .285), (.36, .35, .335), 3, .7), da_sang=nhieu('da_sang', (.62, .60, .56), (.72, .70, .66), 2.2, .3),
        lat=nhieu('lat', (.40, .385, .36), (.48, .465, .44), 1.8, .8), be=nhieu('be', (.52, .46, .37), (.59, .53, .43), 1.6, .8), nhua=nhieu('nhua', (.045, .047, .05), (.065, .067, .07), 6, .9), vach=vl('vach', (.85, .85, .82), .7),
        co=nhieu('co', (.058, .112, .026), (.110, .165, .046), 1.1, .95), dat=vl('dat', (.09, .055, .035), .95), than=vl('than', (.09, .06, .04), .95), nuoc=vl('nuoc', (.02, .16, .19), .04), bot_nuoc=vl('bot_nuoc', (.78, .88, .92), .15),
        go=go('go', (.27, .13, .055), (.42, .22, .10)), go_sang=go('go_sang', (.50, .31, .16), (.62, .41, .23), .42), go_dung=go('go_dung', (.36, .19, .085), (.50, .29, .14), .45, True), go_toi=go('go_toi', (.10, .05, .025), (.17, .09, .045)), san_go=gach_lat('san_go', (.50, .33, .19), (.58, .40, .24), (.22, .13, .07), 1.2, .16, .36, .5),
        san=gach_lat('san', (.60, .58, .54), (.66, .64, .60), (.40, .39, .36), .8, .8, .16), da_ong=da_ong('da_ong'), gach_co=gach_co('gach_co', (.42, .155, .075), (.52, .215, .11), .20, .66), xe_co=gach_co('xe_co', (.36, .35, .33), (.44, .43, .40), .40, .52), gach_men=gach_lat('gach_men', (.36, .46, .38), (.46, .56, .47), (.78, .78, .74), .22, .075, .12, .5),
        san_xanh=vl('san_xanh', (.030, .13, .36), .75), san_la=vl('san_la', (.045, .20, .10), .8), san_cam=vl('san_cam', (.52, .15, .05), .8), luoi=vl('luoi', (.85, .85, .83), .8),
        kinh=kinh('kinh', (.42, .60, .62), .20), kinh_trong=kinh('kinh_trong', (.93, .97, .96), .04), guong=vl('guong', (.92, .93, .94), .02, 1), den=phat('den', (1, .86, .62), 9), den_trang=phat('den_trang', (1, .95, .86), 6), chu_sang=phat('chu_sang', (1, .90, .70), 1.6),
        tuong=nhieu('tuong', (.80, .785, .75), (.83, .815, .78), 1, .85), tuong_xanh=vl('tuong_xanh', (.24, .36, .27), .85), tran=vl('tran', (.88, .87, .85), .9), nhe=vl('nhe', (.82, .82, .80), .42), den_nhua=vl('den_nhua', (.022, .023, .026), .4), xam=vl('xam', (.34, .35, .36), .45), su=vl('su', (.88, .88, .86), .07),
        vai_navy=nhieu('vai_navy', (.022, .045, .13), (.035, .065, .17), 60, .95), vai_xam=nhieu('vai_xam', (.42, .41, .39), (.52, .51, .48), 60, .95), vai_cam=nhieu('vai_cam', (.55, .19, .06), (.63, .24, .09), 60, .95), vai_la=nhieu('vai_la', (.12, .24, .14), (.17, .31, .19), 60, .95), vai_trang=nhieu('vai_trang', (.80, .79, .76), (.86, .85, .82), 40, .95), rem=vl('rem', (.80, .76, .68), .95),
        may=go('may', (.52, .36, .19), (.64, .46, .26), .6), giay=vl('giay', (.86, .85, .80), .8), b1=vl('b1', (.05, .11, .27), .6), b2=vl('b2', (.55, .16, .05), .6), b3=vl('b3', (.10, .27, .16), .6), b4=vl('b4', (.60, .46, .20), .6), do=vl('do', (.55, .03, .025), .45))
    M['rem'].node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value = .25
    LA.clear(); LA.update(xanh=la('la1', (.045, .13, .022), (.10, .22, .035)), sang=la('la2', (.075, .18, .03), (.16, .29, .05)), dam=la('la3', (.03, .095, .02), (.075, .17, .03)), co=la('la_co', (.085, .155, .032), (.17, .25, .065)))
    HOA.clear(); HOA.update({k: vl('hoa_' + k, c, .55) for k, c in dict(do=(.72, .045, .03), vang=(.90, .52, .02), hong=(.76, .13, .36), tim=(.34, .11, .58), trang=(.86, .86, .80)).items()})
    return sc
LA, HOA = {}, {}

# ---------------- vật liệu
def _nut(m): return m.node_tree.nodes, m.node_tree.links.new
def vl(ten, mau, nham=.7, kim=0):
    """Vật liệu trơn. mau: RGB tuyến tính 0..1."""
    m = bpy.data.materials.new(ten); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF'].inputs; b['Base Color'].default_value = (*mau, 1); b['Roughness'].default_value = nham; b['Metallic'].default_value = kim; return m
def nhieu(ten, a, b, co=2, nham=.85, sau=6, m=None):
    """Hai sắc loang nhẹ theo vị trí thật, để mảng lớn không phẳng lì."""
    m = m or vl(ten, a, nham); N, K = _nut(m); g, t, r = [N.new('ShaderNode' + q) for q in ('NewGeometry', 'TexNoise', 'ValToRGB')]; t.inputs['Scale'].default_value = co; t.inputs['Detail'].default_value = sau; K(g.outputs['Position'], t.inputs['Vector']); K(t.outputs[0], r.inputs[0]); e = r.color_ramp.elements
    e[0].position, e[1].position = .36, .64; e[0].color, e[1].color = (*a, 1), (*b, 1); K(r.outputs[0], N['Principled BSDF'].inputs['Base Color']); return m
def la(ten, a, b): return nhieu(ten, a, b, .55, .5, 3)
def go(ten, a, b, nham=.5, dung=False):
    """Vân gỗ dựng bằng nút, không cần ảnh. dung=True: thớ chạy đứng."""
    m = vl(ten, a, nham); N, K = _nut(m); g, p, t, c, bu = [N.new('ShaderNode' + q) for q in ('TexCoord', 'Mapping', 'TexNoise', 'ValToRGB', 'Bump')]; p.inputs['Scale'].default_value = (26, 26, 1.6) if dung else (1.8, 22, 30); sx, cb, sn, ab, gt, mx = [N.new('ShaderNode' + q) for q in ('SeparateXYZ', 'CombineXYZ', 'SeparateXYZ', 'Math', 'Math', 'Mix')]; K(g.outputs['Object'], sx.inputs[0]); [K(sx.outputs[i], cb.inputs[j]) for i, j in ((1, 0), (0, 1), (2, 2))]; K(g.outputs['Normal'], sn.inputs[0]); ab.operation = 'ABSOLUTE'; K(sn.outputs[0], ab.inputs[0]); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = .7; K(ab.outputs[0], gt.inputs[0]); mx.data_type = 'VECTOR'; K(gt.outputs[0], mx.inputs[0]); K(g.outputs['Object'], mx.inputs[4]); K(cb.outputs[0], mx.inputs[5]); K(mx.outputs[1], p.inputs[0])      # mặt hướng x thì thớ gỗ chạy theo y
    K(p.outputs[0], t.inputs['Vector']); t.inputs['Scale'].default_value = 1; t.inputs['Detail'].default_value = 5; t.inputs['Distortion'].default_value = .6
    K(t.outputs[0], c.inputs[0]); e = c.color_ramp.elements; e[0].position, e[1].position = .30, .70; e[0].color, e[1].color = (*a, 1), (*b, 1); B = N['Principled BSDF']; K(c.outputs[0], B.inputs['Base Color']); bu.inputs['Strength'].default_value = .05; bu.inputs['Distance'].default_value = .004; K(t.outputs[0], bu.inputs['Height']); K(bu.outputs[0], B.inputs['Normal']); return m
def gach_lat(ten, a, b, mach, rong=.6, cao=.6, nham=.2, lech=0):
    """Gạch lát, sàn gỗ, gạch men ốp. Mặt đứng tự đổi trục theo pháp tuyến."""
    m = vl(ten, a, nham); N, K = _nut(m); g, sx, sn, cb, cd, mx, ab, gt, t = [N.new('ShaderNode' + q) for q in ('NewGeometry', 'SeparateXYZ', 'SeparateXYZ', 'CombineXYZ', 'CombineXYZ', 'Mix', 'Math', 'Math', 'TexBrick')]
    K(g.outputs['Position'], sx.inputs[0]); K(g.outputs['Normal'], sn.inputs[0]); ad = N.new('ShaderNodeMath'); K(sx.outputs[0], ad.inputs[0]); K(sx.outputs[1], ad.inputs[1]); K(ad.outputs[0], cd.inputs[0]); K(sx.outputs[2], cd.inputs[1]); K(sx.outputs[0], cb.inputs[0]); K(sx.outputs[1], cb.inputs[1])
    ab.operation = 'ABSOLUTE'; K(sn.outputs[2], ab.inputs[0]); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = .5; K(ab.outputs[0], gt.inputs[0]); mx.data_type = 'VECTOR'; K(gt.outputs[0], mx.inputs[0]); K(cd.outputs[0], mx.inputs[4]); K(cb.outputs[0], mx.inputs[5]); K(mx.outputs[1], t.inputs['Vector'])
    t.offset = lech; i = t.inputs; i['Scale'].default_value = 1; i['Color1'].default_value, i['Color2'].default_value, i['Mortar'].default_value = (*a, 1), (*b, 1), (*mach, 1); i['Mortar Size'].default_value = .0022; i['Brick Width'].default_value = rong; i['Row Height'].default_value = cao; K(t.outputs[0], N['Principled BSDF'].inputs['Base Color']); return m
def tuong_cua(ten, tuong, k1, k2, w=3.2, h=3.4, rw=.6, rh=.58):
    """Tường nhà nhiều tầng có lưới ô cửa kính, theo đúng hướng từng mặt tường. rw, rh: phần ô cửa trên bước cột, chiều cao tầng. Trời tối tự lên đèn."""
    m = vl(ten, tuong, .8); m['tuong_cua'] = 1; N, J = _nut(m); n = lambda t: N.new('ShaderNode' + t); b = N['Principled BSDF'].inputs
    def t(op, a, c=0): q = n('Math'); q.operation = op; [J(v, q.inputs[i]) if isinstance(v, bpy.types.NodeSocket) else setattr(q.inputs[i], 'default_value', v) for i, v in enumerate((a, c))]; return q.outputs[0]
    g, p, d, wn, mx, mk = n('NewGeometry'), n('SeparateXYZ'), n('SeparateXYZ'), n('TexWhiteNoise'), n('Mix'), n('Mix'); J(g.outputs['Position'], p.inputs[0]); J(g.outputs['True Normal'], d.inputs[0]); u = t('DIVIDE', t('SUBTRACT', t('MULTIPLY', p.outputs[1], d.outputs[0]), t('MULTIPLY', p.outputs[0], d.outputs[1])), w); v = t('DIVIDE', p.outputs[2], h)
    o = t('MULTIPLY', t('LESS_THAN', t('ABSOLUTE', t('SUBTRACT', t('FRACT', u), .5)), rw / 2), t('LESS_THAN', t('ABSOLUTE', t('SUBTRACT', t('FRACT', v), .55)), rh / 2)); o = t('MULTIPLY', o, t('LESS_THAN', t('ABSOLUTE', d.outputs[2]), .5)); c = n('CombineXYZ'); J(t('FLOOR', u), c.inputs[0]); J(t('FLOOR', v), c.inputs[1]); J(t('ADD', t('MULTIPLY', d.outputs[0], 7), t('MULTIPLY', d.outputs[1], 3)), c.inputs[2]); J(c.outputs[0], wn.inputs[0]); r = wn.outputs[0]
    mk.data_type = mx.data_type = 'RGBA'; J(r, mk.inputs[0]); mk.inputs[6].default_value, mk.inputs[7].default_value = (*k1, 1), (*k2, 1); J(o, mx.inputs[0]); mx.inputs[6].default_value = (*tuong, 1); J(mk.outputs[2], mx.inputs[7]); J(mx.outputs[2], b['Base Color']); J(t('SUBTRACT', .85, t('MULTIPLY', o, .73)), b['Roughness'])
    e = n('Value'); e.name = 'len_den'; e.outputs[0].default_value = 0; s_ = n('SeparateColor'); J(wn.outputs[1], s_.inputs[0]); q = n('ValToRGB'); q.color_ramp.elements[0].color, q.color_ramp.elements[1].color = (1, .46, .15, 1), (1, .74, .44, 1); J(s_.outputs[1], q.inputs[0]); J(q.outputs[0], b['Emission Color']); J(t('MULTIPLY', t('MULTIPLY', o, t('LESS_THAN', r, .27)), t('MULTIPLY', e.outputs[0], t('ADD', .3, s_.outputs[2]))), b['Emission Strength']); return m
def gach_co(ten, g1, g2, o, lo):
    """Gạch lỗ trồng cỏ: ô vuông cạnh o (m), lỗ cỏ chiếm tỷ lệ lo."""
    m = nhieu(ten, (.055, .150, .028), (.115, .235, .045), 2.2, .95); N, K = _nut(m); B = N['Principled BSDF']; co_ = B.inputs['Base Color'].links[0].from_socket; ge, se, no = [N.new('ShaderNode' + q) for q in ('NewGeometry', 'SeparateXYZ', 'TexNoise')]; K(ge.outputs['Position'], se.inputs[0]); no.inputs['Scale'].default_value = 9; K(ge.outputs['Position'], no.inputs['Vector']); q = []
    for i in (0, 1):
        a, b, d = [N.new('ShaderNodeMath') for _ in range(3)]; a.operation = 'PINGPONG'; a.inputs[1].default_value = o / 2; K(se.outputs[i], a.inputs[0]); b.operation = 'MULTIPLY_ADD'; b.inputs[1].default_value = .05; b.inputs[2].default_value = -.025; K(no.outputs[0], b.inputs[0]); d.operation = 'ADD'; K(a.outputs[0], d.inputs[0]); K(b.outputs[0], d.inputs[1]); q.append(d.outputs[0])
    mi, mr, mx, vm = [N.new('ShaderNode' + k) for k in ('Math', 'MapRange', 'Mix', 'Mix')]; mi.operation = 'MINIMUM'; K(q[0], mi.inputs[0]); K(q[1], mi.inputs[1]); mr.inputs['From Min'].default_value = o / 2 * (1 - lo) - .006; mr.inputs['From Max'].default_value = o / 2 * (1 - lo) + .006; K(mi.outputs[0], mr.inputs[0])
    vm.data_type = mx.data_type = 'RGBA'; vm.inputs[6].default_value = (*g1, 1); vm.inputs[7].default_value = (*g2, 1); K(no.outputs[0], vm.inputs[0]); K(mr.outputs[0], mx.inputs[0]); K(vm.outputs[2], mx.inputs[6]); K(co_, mx.inputs[7]); K(mx.outputs[2], B.inputs['Base Color']); return m
def da_ong(ten):
    """Đá ong xây viên, mạch lõm, dùng cho tường đứng."""
    m = vl(ten, (.3, .11, .05), .95); N, K = _nut(m); b = N['Principled BSDF']; g, s, cb, no, ad, br, n2, r, h, a1, bu = [N.new('ShaderNode' + q) for q in ('NewGeometry', 'SeparateXYZ', 'CombineXYZ', 'TexNoise', 'VectorMath', 'TexBrick', 'TexNoise', 'ValToRGB', 'Mix', 'Math', 'Bump')]
    K(g.outputs['Position'], s.inputs[0]); t = N.new('ShaderNodeMath'); K(s.outputs[0], t.inputs[0]); K(s.outputs[1], t.inputs[1]); K(t.outputs[0], cb.inputs[0]); K(s.outputs[2], cb.inputs[1]); no.inputs['Scale'].default_value = 2.2; K(g.outputs['Position'], no.inputs['Vector']); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = (.1, .1, 0); K(no.outputs['Color'], ad.inputs[0]); K(cb.outputs[0], ad.inputs[2])
    i = br.inputs; i['Scale'].default_value = 1; i['Brick Width'].default_value = .46; i['Row Height'].default_value = .21; i['Mortar Size'].default_value = .012; i['Mortar Smooth'].default_value = .5; i['Color1'].default_value = (.36, .135, .055, 1); i['Color2'].default_value = (.24, .085, .038, 1); i['Mortar'].default_value = (.10, .045, .025, 1); K(ad.outputs[0], i['Vector'])
    n2.inputs['Scale'].default_value = 22; n2.inputs['Detail'].default_value = 8; K(g.outputs['Position'], n2.inputs['Vector']); e = r.color_ramp.elements; e[0].position, e[1].position = .35, .62; e[0].color, e[1].color = (.45, .4, .36, 1), (1.1, 1.05, 1, 1); K(n2.outputs[0], r.inputs[0]); h.data_type = 'RGBA'; h.blend_type = 'MULTIPLY'; h.inputs[0].default_value = 1; K(br.outputs[0], h.inputs[6]); K(r.outputs[0], h.inputs[7]); K(h.outputs[2], b.inputs['Base Color'])
    a1.operation = 'MULTIPLY_ADD'; a1.inputs[1].default_value = -.9; K(br.outputs['Fac'], a1.inputs[0]); K(n2.outputs[0], a1.inputs[2]); bu.inputs['Strength'].default_value = .9; bu.inputs['Distance'].default_value = .03; K(a1.outputs[0], bu.inputs['Height']); K(bu.outputs[0], b.inputs['Normal']); return m
def phat(ten, mau, manh): m = vl(ten, mau); b = m.node_tree.nodes['Principled BSDF'].inputs; b['Emission Color'].default_value = (*mau, 1); b['Emission Strength'].default_value = manh; return m
def kinh(ten, mau, them):
    """Kính mỏng: phản xạ tăng theo góc nhìn, ánh sáng đi thẳng. them: phần phản xạ cộng thêm."""
    m = bpy.data.materials.new(ten); m.use_nodes = True; N, K = _nut(m); N.clear(); o, x, g, t, f, a = [N.new('ShaderNode' + q) for q in ('OutputMaterial', 'MixShader', 'BsdfGlossy', 'BsdfTransparent', 'LayerWeight', 'Math')]; f.inputs[0].default_value = .12; a.operation = 'ADD'; a.inputs[1].default_value = them; a.use_clamp = True
    g.inputs['Roughness'].default_value = .015; g.inputs['Color'].default_value = (.86, .94, 1, 1); t.inputs[0].default_value = (*mau, 1); K(f.outputs[0], a.inputs[0]); K(a.outputs[0], x.inputs[0]); K(t.outputs[0], x.inputs[1]); K(g.outputs[0], x.inputs[2]); K(x.outputs[0], o.inputs[0]); return m
def anh_sang(ten, tep, manh=1.0, nham=.35):
    """Vật liệu dán ảnh, tự phát sáng (màn hình, hộp đèn, biển)."""
    m = vl(ten, (.02, .02, .02), nham); N, K = _nut(m); t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.abspath(tep), check_existing=True); b = N['Principled BSDF'].inputs; K(t.outputs[0], b['Emission Color']); b['Emission Strength'].default_value = manh; K(t.outputs[0], b['Base Color']); M[ten] = m; return m

# ---------------- cấu kiện có số liệu: một mô hình cho cả ảnh, khối lượng, IFC, tiến độ
CK, SO, DEM, NGAY = [], [], [], [None]
class cau_kien:
    """with cau_kien('cot', 'C1', tang='Tầng 2', ngay=30): hop(...)    khối bên trong được ghi vào sổ SO để so_lieu.py bóc khối lượng, xuất IFC.
    ngay: ngày xong tính từ khởi công. den_ngay(60) thì cấu kiện có ngay > 60 vẫn vào sổ nhưng chưa hiện trong ảnh."""
    def __init__(s, loai, ten='', tang='Tầng 1', ngay=0): s.d = dict(loai=loai, ten=ten or loai, tang=tang, ngay=ngay, so=0)
    def __enter__(s): CK.append(s.d); SOTT[0] += 1; s.d['so'] = SOTT[0]; return s
    def __exit__(s, *a): CK.pop()
SOTT = [0]
def den_ngay(n): NGAY[0] = n
def _an(): return bool(CK) and NGAY[0] is not None and CK[-1]['ngay'] > NGAY[0]
def khoi(V, F, m, dung=None):
    """Khối tùy ý trong khung hiện hành: V đỉnh, F mặt (thứ tự ngược chiều kim đồng hồ nhìn từ ngoài)."""
    W = [tuple(KH[-1] @ Vector(p)) for p in V]; CK and SO.append(dict(CK[-1], m=m, v=W if dung is None else [tuple(KH[-1] @ Vector(p)) for p in dung], f=[tuple(q) for q in F]))
    if _an(): return
    v, f = G.setdefault(m, ([], [])); o = len(v); v.extend(W); f.extend(tuple(o + i for i in q) for q in F)
def thanh(p, q, w, h, m, n=0):
    """Thanh thẳng từ điểm p đến q (3D). n = 0: tiết diện chữ nhật rộng w cao h; n >= 6: ống tròn đường kính w."""
    p, q = Vector(p), Vector(q); d = (q - p).normalized(); x = d.cross(Vector((0, 0, 1))); x = x.normalized() if x.length > .01 else Vector((1, 0, 0)); y = x.cross(d).normalized(); e = rn.uniform(0, .0008)
    T = [(w / 2 * math.cos(2 * PI * i / n), w / 2 * math.sin(2 * PI * i / n)) for i in range(n)] if n else [(-w / 2 - e, -h / 2 - e), (w / 2 + e, -h / 2 - e), (w / 2 + e, h / 2 + e), (-w / 2 - e, h / 2 + e)]; k = len(T)
    khoi([a + x * u + y * t for a in (p, q) for u, t in T], [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)], m)
def thep_i(p, q, h, b_, m, tw=.012, tf=.018):
    """Thép chữ I từ p đến q: bản cánh trên, dưới và bản bụng."""
    p, q = Vector(p), Vector(q); d = (q - p).normalized(); x = d.cross(Vector((0, 0, 1))); x = x.normalized() if x.length > .01 else Vector((1, 0, 0)); y = x.cross(d).normalized(); thanh(p, q, tw, h - tf, m); [thanh(p + y * s * (h - tf) / 2, q + y * s * (h - tf) / 2, b_, tf, m) for s in (-1, 1)]
def quet(tuyen_, TD, m, kin=True):
    """Quét tiết diện TD = [(lệch phải, cao)] theo tuyến 3D: mặt đường, dầm cầu, lan can, ống. TD khai ngược chiều kim đồng hồ khi nhìn theo hướng đi."""
    R = [Vector(p) for p in tuyen_]; n, k = len(R), len(TD); V = []
    for i, p in enumerate(R):
        d = (R[min(i + 1, n - 1)] - R[max(i - 1, 0)]); d.z = 0; d.normalize(); a = Vector((d.y, -d.x, 0)); V += [p + a * u + Vector((0, 0, h)) for u, h in TD]
    khoi(V, [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(n - 1) for j in range(k if kin else k - 1)] + ([tuple(range(k - 1, -1, -1)), tuple((n - 1) * k + j for j in range(k))] if kin else []), m)
def hcn(a, b_, z0, z1): return [(a, z0), (b_, z0), (b_, z1), (a, z1)]

# ---------------- khung và khối
class khung:
    def __init__(s, x=0, y=0, goc=0, z=0): s.m = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(goc), 4, 'Z')
    def __enter__(s): KH.append(KH[-1] @ s.m)
    def __exit__(s, *a): KH.pop()
def diem(x, y, z=0): return KH[-1] @ Vector((x, y, z))
import random as _rd; _nho = _rd.Random(7)      # nguồn số riêng, không làm đổi cách bày trong cảnh
def lt(P, z0, z1, m):
    """Lăng trụ đứng từ đa giác P = [(x, y)], cao độ z0..z1, vật liệu m."""
    e = rn.uniform(.0002, .0012); zt = (z0, z1); z0 -= e; z1 += e; n = len(P); S = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)); P = P if S > 0 else P[::-1]
    # nở mỗi khối thêm một lượng rất nhỏ, khác nhau, để hai mặt của hai khối kề nhau không trùng khít (mặt trùng ra vệt đen)
    d = _nho.uniform(.0001, .0009); cx, cy = (min(p[0] for p in P) + max(p[0] for p in P)) / 2, (min(p[1] for p in P) + max(p[1] for p in P)) / 2
    Q = [(x + (d if x > cx else -d if x < cx else 0), y + (d if y > cy else -d if y < cy else 0)) for x, y in P]
    khoi([(x, y, h) for h in (z0, z1) for x, y in Q], [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, [(x, y, h) for h in zt for x, y in P])
def hop(x0, x1, y0, y1, z0, z1, m): lt([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z0, z1, m)
def tron(c, r, n=36, a0=0, a1=360): return [(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + (a1 - a0 < 360))]
def tru(x, y, r, z0, z1, m, n=16): lt(tron((x, y), r, n), z0, z1, m)
def vanh(c, r0, r1, z0, z1, m, a0=0, a1=360, n=36):
    """Vành khuyên hoặc cung vành khuyên."""
    q = lambda r, i: (c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))); [lt([q(r0, i), q(r1, i), q(r1, i + 1), q(r0, i + 1)], z0, z1, m) for i in range(n)]
def dai(P, w, z0, z1, m, kin=False):
    """Dải bề rộng w chạy theo tuyến P (lối đi, bó vỉa)."""
    for i, (a, b) in enumerate(zip(P, P[1:] + (P[:1] if kin else []))):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        if L < .01: continue
        ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L; e = w * .3 if kin else 0; h = w / 2; lt([(a[0] - ux * e - uy * -h, a[1] - uy * e - ux * h), (b[0] + ux * e - uy * -h, b[1] + uy * e - ux * h), (b[0] + ux * e - uy * h, b[1] + uy * e + ux * h), (a[0] - ux * e - uy * h, a[1] - uy * e + ux * h)], z0, z1 + .0015 * (i % 3), m)
        if not kin and i: tru(a[0], a[1], h, z0, z1 - .001, m, 20)
def trong(Q, x, y):
    c = False
    for i in range(len(Q)):
        (a, b), (u, w) = Q[i - 1], Q[i]
        if (b > y) != (w > y) and x < (u - a) * (y - b) / (w - b) + a: c = not c
    return c
def cach(Q, x, y): return min(math.hypot(x - a - t * (u - a), y - b - t * (w - b)) for (a, b), (u, w) in zip(Q, Q[1:] + Q[:1]) for t in [max(0, min(1, ((x - a) * (u - a) + (y - b) * (w - b)) / (((u - a) ** 2 + (w - b) ** 2) or 1)))])
def muot(Q, n=7):
    """Làm cong mềm một đa giác kín."""
    r = []
    for i in range(len(Q)):
        a, b, c, d = (Q[(i + j - 1) % len(Q)] for j in range(4))
        for k in range(n): t = k / n; r.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    return r
GOC_CAY = []; CUNG = ('nhua', 'xe_co', 'gach_co', 'lat', 'be', 'san', 'san_la', 'san_xanh', 'san_cam', 'nuoc')
def chot():
    """Đổ mọi khối đã khai thành lưới. Gọi trước khi chụp hoặc trước khi dò mặt đất để đặt người."""
    for ten, x, y in GOC_CAY:      # soát gốc cây trồng nhầm lên mặt cứng
        q = {k for k in CUNG if k in G for v, f in [G[k]] for m in f if v[m[0]][2] == v[m[-1]][2] and -.06 < v[m[0]][2] < .3 and (trong([v[i][:2] for i in m], x, y) or cach([v[i][:2] for i in m], x, y) < .2)}
        if q and sc.get('bo_cay'): [bpy.data.objects.remove(o) for o in list(sc.objects) if abs(o.location.x - x) + abs(o.location.y - y) < .02 and o.type == 'MESH']; print(f'Bỏ cây {ten} nằm trên {", ".join(sorted(q))}'); continue
        if q: print(f'CÂY SAI CHỖ {ten} ({x:.1f}, {y:.1f}) trên {", ".join(sorted(q))}')
    GOC_CAY.clear()
    for k, (v, f) in G.items():
        if v: me = bpy.data.meshes.new(k); me.from_pydata(v, [], f); me.materials.append(M[k]); me.update(); sc.collection.objects.link(bpy.data.objects.new(k, me))
    G.clear(); bpy.context.view_layer.update()

# ---------------- mẫu đồ nhiều mảnh: dựng một lần, đặt nhiều chỗ
def b(m, x0, x1, y0, y1, z0, z1, bo=.005, rx=0, ry=0): return ('b', m, x0, x1, y0, y1, z0, z1, bo, rx, ry)
def c(m, x, y, r, z0, z1, rx=0, ry=0): return ('c', m, x, y, r, z0, z1, rx, ry)
def o_(m, x, y, rx, ry, z0, z1, k=1, bo=0): return ('o', m, x, y, rx, ry, z0, z1, k, bo)
def cong(m, w, day, P, dy=0, cg=.045):
    """Vỏ ghế uốn: P = [(y, z, hệ số bề ngang)]."""
    vs, Q, na, nb = [], [], 12, len(P) * 5 - 4
    for i in range(nb): t = i / 5; a = min(int(t), len(P) - 2); u = t - a; p = [P[max(0, a - 1)], P[a], P[a + 1], P[min(len(P) - 1, a + 2)]]; Q.append([.5 * (2 * p[1][k] + (p[2][k] - p[0][k]) * u + (2 * p[0][k] - 5 * p[1][k] + 4 * p[2][k] - p[3][k]) * u * u + (3 * p[1][k] - p[0][k] - 3 * p[2][k] + p[3][k]) * u ** 3) for k in (0, 1, 2)])
    for i, (y, z, q) in enumerate(Q):
        a, e = Q[max(0, i - 1)], Q[min(nb - 1, i + 1)]; d = math.hypot(e[0] - a[0], e[1] - a[1]); nx, nz = (e[1] - a[1]) / d, -(e[0] - a[0]) / d
        for j in range(na + 1): x = j / na * 2 - 1; k = cg * abs(x) ** 2.4; vs.append((x * q * w / 2, y + nx * k + dy, z + nz * k))
    return ('v', m, vs, [(i * (na + 1) + j, i * (na + 1) + j + 1, (i + 1) * (na + 1) + j + 1, (i + 1) * (na + 1) + j) for i in range(nb - 1) for j in range(na)], day)
def tt(m, p, q, w, h=0, k=0): return ('t', m, p, q, w, h or w, k)          # thanh từ p đến q; k >= 6 là ống tròn
def luoi_(m, V, F, lat=True): return ('m', m, V, F, lat)
_MAU = {}
def mau(ten, ds):
    """Gộp danh sách mảnh b/c/o_/cong thành một lưới tên ten; gọi lại cùng tên thì dùng bản đã có."""
    if ten in _MAU: return _MAU[ten]
    bm, ms = bmesh.new(), []
    for q in ds:
        t = bmesh.new(); m = q[1]; m in ms or ms.append(m); X = Matrix.Identity(4)
        if q[0] == 'b':
            _, _, x0, x1, y0, y1, z0, z1, bo, rx, ry = q; bmesh.ops.create_cube(t, size=1); bmesh.ops.transform(t, matrix=Matrix.Diagonal((x1 - x0, y1 - y0, z1 - z0, 1)), verts=t.verts); bo = min(bo, .48 * min(x1 - x0, y1 - y0, z1 - z0))
            if bo > .0008: bmesh.ops.bevel(t, geom=t.edges[:], offset=bo, segments=4 if bo > .015 else 2, profile=.5, affect='EDGES')
            X = Matrix.Translation(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)) @ Matrix.Rotation(rx, 4, 'X') @ Matrix.Rotation(ry, 4, 'Y')
        elif q[0] == 'o':
            _, _, x, y, rx, ry, z0, z1, k, bo = q; bmesh.ops.create_cone(t, cap_ends=True, segments=40, radius1=1, radius2=k, depth=1); bmesh.ops.transform(t, matrix=Matrix.Diagonal((rx, ry, z1 - z0, 1)), verts=t.verts)
            if bo: bmesh.ops.bevel(t, geom=[e for e in t.edges if len(e.link_faces) == 2 and max(len(f.verts) for f in e.link_faces) > 5], offset=bo, segments=5, profile=.5, affect='EDGES')
            X = Matrix.Translation((x, y, (z0 + z1) / 2))
        elif q[0] == 'm': V = [t.verts.new(p) for p in q[2]]; [t.faces.new([V[i] for i in f]) for f in q[3]]; q[4] and bmesh.ops.recalc_face_normals(t, faces=t.faces)
        elif q[0] == 't':
            _, _, p, u, w, h, k = q; p, u = Vector(p), Vector(u); d = u - p; bmesh.ops.create_cone(t, cap_ends=True, segments=k or 4, radius1=.5 if k else .70711, radius2=.5 if k else .70711, depth=1)
            if not k: bmesh.ops.transform(t, matrix=Matrix.Rotation(PI / 4, 4, 'Z'), verts=t.verts)
            z = d.normalized(); x = z.cross(Vector((0, 0, 1))); x = x.normalized() if x.length > .01 else Vector((1, 0, 0)); y = x.cross(z); X = Matrix.Translation((p + u) / 2) @ Matrix((x, y, z)).transposed().to_4x4() @ Matrix.Diagonal((w, h, d.length, 1))
        elif q[0] == 'v': V = [t.verts.new(p) for p in q[2]]; [t.faces.new([V[i] for i in f]) for f in q[3]]; bmesh.ops.recalc_face_normals(t, faces=t.faces); bmesh.ops.solidify(t, geom=t.faces[:], thickness=q[4])
        else: _, _, x, y, r, z0, z1, rx, ry = q; bmesh.ops.create_cone(t, cap_ends=True, segments=40, radius1=r, radius2=r, depth=z1 - z0); X = Matrix.Translation((x, y, (z0 + z1) / 2)) @ Matrix.Rotation(rx, 4, 'X') @ Matrix.Rotation(ry, 4, 'Y')
        bmesh.ops.transform(t, matrix=X, verts=t.verts)
        for f in t.faces: f.material_index = ms.index(m); f.smooth = True
        me = bpy.data.meshes.new('t'); t.to_mesh(me); t.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    me = bpy.data.meshes.new(ten); bm.to_mesh(me); bm.free(); [me.materials.append(M[m]) for m in ms]; me.set_sharp_from_angle(angle=math.radians(40)); _MAU[ten] = me; return me
def dat(me, x=0, y=0, z=0, goc=0, s=1):
    """Đặt một lưới vào khung hiện hành. goc theo độ, s là tỷ lệ hoặc bộ ba."""
    CK and DEM.append(dict(CK[-1], mau=me.name.split('.')[0]))
    o = bpy.data.objects.new(me.name, me); o.hide_render = o.hide_viewport = _an(); sc.collection.objects.link(o); o.matrix_world = KH[-1] @ Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(goc), 4, 'Z') @ Matrix.Diagonal((*((s,) * 3 if not isinstance(s, tuple) else s), 1)); return o
def tam_anh(m, x, y, z, w, h, goc=0):
    """Tấm ảnh đứng, mặt quay về -y của khung. m: tên vật liệu tạo bằng anh_sang()."""
    me = bpy.data.meshes.new('tam'); me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [], [(0, 1, 2, 3)]); me.uv_layers.new().data.foreach_set('uv', (0, 0, 1, 0, 1, 1, 0, 1)); me.materials.append(M[m]); return dat(me, x, y, z, goc)
def chu(t, x, y, z, co=.5, m='chu_sang', day=.03, goc=0, canh='CENTER', phong='BeVietnamPro-SemiBold.ttf'):
    """Chữ nổi đứng, mặt quay về -y của khung."""
    cu = bpy.data.curves.new('chu', 'FONT'); cu.body = t; cu.size = co; cu.align_x = canh; cu.align_y = 'CENTER'; cu.space_word = 1.15; cu.extrude = day; cu.bevel_depth = min(.006, day / 5) if day > .004 else 0; cu.bevel_resolution = 1; cu.resolution_u = 5; cu.font = bpy.data.fonts.load(os.path.abspath(os.path.join(PHONG, phong)), check_existing=True); cu.materials.append(M[m]); o = bpy.data.objects.new('chu', cu); sc.collection.objects.link(o); o.matrix_world = KH[-1] @ Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(goc), 4, 'Z') @ Matrix.Rotation(PI / 2, 4, 'X'); bpy.context.view_layer.update(); return o

# ---------------- cây
def tan(ten, cao, r, goc_tan, dep, hat, la_, hoa=None, ty=0, so=16000, co_la=.15):
    """Cây tán: thân, 12 cành, so lá rời. goc_tan: phần thân trống (0..1); dep: độ dẹt tán; ty: tỷ lệ hoa."""
    if ten in _MAU: return _MAU[ten]
    R = random.Random(hat); v, f, mi, C = [], [], [], []
    def ong(p, q, a, e_):
        p, q = Vector(p), Vector(q); e = (q - p).normalized(); x = e.orthogonal().normalized(); y = e.cross(x); o = len(v)
        for g, k in ((p, a), (q, e_)): v.extend(tuple(g + x * k * math.cos(i * PI / 3) + y * k * math.sin(i * PI / 3)) for i in range(6))
        for i in range(6): f.append((o + i, o + (i + 1) % 6, o + 6 + (i + 1) % 6, o + 6 + i)); mi.append(0)
    ong((0, 0, 0), (0, 0, cao * (goc_tan + .15)), .03 * cao, .018 * cao)
    for i in range(12): a = i * 2.4; k = r * (.2 + .6 * R.random()); g = (k * math.cos(a), k * math.sin(a), cao * (goc_tan + (1 - goc_tan) * (.25 + .5 * R.random()))); C.append((g, r * (.34 + .2 * R.random()))); ong((0, 0, cao * goc_tan * .9), g, .012 * cao, .02)
    for i in range(so):
        g, q = R.choice(C); e = Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized(); p = Vector(g) + Vector((e.x * q, e.y * q, e.z * q * dep)) * R.random() ** .3; s = co_la * (.7 + .6 * R.random()); x = (e.orthogonal() + Vector((R.gauss(0, .5), R.gauss(0, .5), R.gauss(0, .5)))).normalized(); y = (e + Vector((R.gauss(0, .4),) * 3)).cross(x).normalized()
        if p.z < .02: continue
        u = x.cross(y)
        if hoa and e.z > -.3 and R.random() < ty * .45:      # hoa năm cánh
            u = (e + Vector((0, 0, .6))).normalized(); x = u.orthogonal().normalized(); y = u.cross(x); p = p + u * s * .5; s *= .95
            for j in range(5): c1 = x * math.cos(j * 1.2566) + y * math.sin(j * 1.2566); c2 = u.cross(c1); o = len(v); v.extend((tuple(p), tuple(p + c1 * s * .6 + c2 * s * .38 + u * s * .2), tuple(p + c1 * s + u * s * .08), tuple(p + c1 * s * .6 - c2 * s * .38 + u * s * .2))); f.append((o, o + 1, o + 2, o + 3)); mi.append(2)
            continue
        o = len(v); v.extend((tuple(p - x * s), tuple(p + y * s * .5 + u * s * .16), tuple(p + x * s - u * s * .15), tuple(p - y * s * .5 + u * s * .16))); f.extend(((o, o + 1, o + 2), (o, o + 2, o + 3))); mi.extend((1, 1))
    me = bpy.data.meshes.new(ten); me.from_pydata(v, [], f); [me.materials.append(k) for k in (M['than'], la_, hoa or la_)]; me.polygons.foreach_set('material_index', mi); me.update(); me['cay'] = 1; me['cay'] = 1; _MAU[ten] = me; return me
def tau_la(ten, so, dai_, rong, cao, hat, la_, xoe=1.0, doan=9, ho=False, than=0):
    """Cây lá dài (cau, dương xỉ, lan ý, chuối cảnh). ho=True: lá chét kiểu cau; than: chiều cao thân cột."""
    if ten in _MAU: return _MAU[ten]
    R = random.Random(hat); v, f, mi = [], [], []
    if than:
        for i in range(8):
            for k in range(10): o = len(v); r0 = .13 - .05 * i / 8; v.extend((r_ * math.cos(a), r_ * math.sin(a), z) for r_, z in ((r0, than * i / 8), (r0 - .008, than * (i + 1) / 8)) for a in (k * PI / 5, (k + 1) * PI / 5)); f.append((o, o + 1, o + 3, o + 2)); mi.append(0)
    for i in range(so):
        a = i * 2.4 + R.uniform(-.2, .2); L = dai_ * R.uniform(.75, 1.1); ng = R.uniform(.55, 1) * xoe; hc = cao * R.uniform(.7, 1.1); ux, uy = math.cos(a), math.sin(a); P = []
        for k in range(doan + 1): t = k / doan; P.append(Vector((ux * L * ng * t, uy * L * ng * t, than + hc * (1.9 * t - 1.55 * t * t * (.6 + .5 * ng)))))
        n_ = Vector((-uy, ux, 0))
        if ho:
            for k in range(1, doan * 5):
                t = k / (doan * 5); j = min(int(t * doan), doan - 1); p = P[j].lerp(P[j + 1], t * doan - j); d = (P[j + 1] - P[j]).normalized(); l = L * .34 * math.sin(PI * min(1, .12 + t * .92))
                for s in (-1, 1): q = p + n_ * s * l + d * l * .55 + Vector((0, 0, -l * .42)); o = len(v); w = d * rong * .5; v.extend((tuple(p - w), tuple(p + w), tuple(q + w * .15), tuple(q - w * .15))); f.append((o, o + 1, o + 2, o + 3)); mi.append(1)
        w_ = lambda t: (.012 if ho else rong * math.sin(PI * min(1, .06 + .94 * t)) ** .75 + .003)
        for k in range(doan): o = len(v); g = Vector((0, 0, w_(k / doan) * .45)); h = Vector((0, 0, w_((k + 1) / doan) * .45)); v.extend((tuple(P[k] - n_ * w_(k / doan) + g), tuple(P[k]), tuple(P[k] + n_ * w_(k / doan) + g), tuple(P[k + 1] - n_ * w_((k + 1) / doan) + h), tuple(P[k + 1]), tuple(P[k + 1] + n_ * w_((k + 1) / doan) + h))); f.extend(((o, o + 1, o + 4, o + 3), (o + 1, o + 2, o + 5, o + 4))); mi.extend((1, 1))
    me = bpy.data.meshes.new(ten); me.from_pydata(v, [], f); [me.materials.append(k) for k in (M['da'], la_)]; me.polygons.foreach_set('material_index', mi); [setattr(p, 'use_smooth', True) for p in me.polygons]; me.update(); me['cay'] = 1; _MAU[ten] = me; return me

# ---------------- trời, máy, dựng ảnh
def _nang(az, cao, manh, mau_, mem=.01):
    l = bpy.data.lights.new('nang', 'SUN'); l.energy = manh; l.color = mau_; l.angle = mem; o = bpy.data.objects.new('nang', l); sc.collection.objects.link(o); a, h = math.radians(az), math.radians(cao); o.rotation_euler = (-Vector((math.cos(a) * math.cos(h), math.sin(a) * math.cos(h), math.sin(h)))).to_track_quat('-Z', 'Y').to_euler(); return o
def _troi(duoi, tren, manh, may=(.95, .96, 1)):
    w = sc.world = bpy.data.worlds.new('troi'); w.use_nodes = True; N, K = w.node_tree.nodes, w.node_tree.links.new; bg = N['Background']; t, s, r, mp, no, cr, mx = [N.new('ShaderNode' + q) for q in ('TexCoord', 'SeparateXYZ', 'ValToRGB', 'Mapping', 'TexNoise', 'ValToRGB', 'Mix')]
    K(t.outputs['Generated'], s.inputs[0]); K(s.outputs[2], r.inputs[0]); e = r.color_ramp.elements; e[0].color, e[1].color = (*duoi, 1), (*tren, 1); e[1].position = .6; mp.inputs['Scale'].default_value = (1.3, 1.3, 4.5); K(t.outputs['Generated'], mp.inputs[0]); K(mp.outputs[0], no.inputs['Vector']); no.inputs['Scale'].default_value = 2.1; no.inputs['Detail'].default_value = 9; K(no.outputs[0], cr.inputs[0]); q = cr.color_ramp.elements; q[0].position, q[1].position = .50, .68; q[0].color, q[1].color = (0, 0, 0, 1), (.85, .85, .85, 1)
    mx.data_type = 'RGBA'; K(cr.outputs[0], mx.inputs[0]); K(r.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (*may, 1); K(mx.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = manh
def _co_troi(): import bau_troi; return bau_troi if bau_troi.co_troi() else None
def troi_ngay(az=-118, cao=44, sang=None):
    """Trời ban ngày chụp thật (troi/). cao từ 36 độ trở lên: trưa mây trắng; thấp hơn: nắng xiên, trời trong. Mặt trời đứng đúng chỗ trong ảnh trời."""
    b_ = _co_troi()
    if b_: b_.troi('trua' if cao >= 36 else 'nang', az, sang); return
    _troi((.62, .80, .98), (.08, .24, .62), .75); _nang(az, cao, 4.6, (1, .93, .82)); sc.view_settings.exposure = sang or .1; sc.view_settings.look = 'AgX - High Contrast'; sc['khi_xa'] = 420
def hoang_hon(sang=None, az=-118, ten='hoang_hon'):
    b_ = _co_troi()
    if b_: b_.troi(ten, az, sang); return
    _troi((.80, .52, .46), (.05, .12, .46), .28, (.75, .42, .45)); sc.view_settings.exposure = sang or 1.55; sc.view_settings.look = 'AgX - Medium High Contrast'; sc['khi_xa'] = 300
def noi_that(az=-62, cao=38, sang=1.1):
    b_ = _co_troi()
    if b_: b_.troi('trua', az, sang, 1.25)
    else: _troi((.75, .86, .98), (.30, .50, .85), 1.15); _nang(az, cao, 4.2, (1, .92, .80)); sc.view_settings.exposure = sang
    sc['khi_xa'] = 0; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.cycles.max_bounces = 9; sc.cycles.diffuse_bounces = 6
def den_mat(x, y, z, w, h, manh, huong=(0, 0, -1), mau_=(1, .90, .77)):
    """Đèn tấm phụ, không hiện trong ảnh và trong kính."""
    l = bpy.data.lights.new('mat', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = w, h; l.energy = manh; l.color = mau_; o = bpy.data.objects.new('mat', l); sc.collection.objects.link(o); o.matrix_world = Matrix.Translation(diem(x, y, z)) @ (KH[-1].to_3x3() @ Vector(huong)).to_track_quat('-Z', 'Y').to_matrix().to_4x4(); o.visible_camera = o.visible_glossy = False; return o
def may(vi_tri, nhin, tieu_cu=28):
    """Máy ảnh giữ ngang, dùng shift để cạnh đứng không đổ. Máy cao trên 12 m thì nghiêng thật như flycam."""
    c_ = bpy.data.cameras.new('may'); c_.lens = tieu_cu; c_.clip_start = .05; c_.clip_end = 60000; o = bpy.data.objects.new('may', c_); sc.collection.objects.link(o); p, q = Vector(vi_tri), Vector(nhin); d = q - p; o.location = p; sc.camera = o
    if p.z > 12: o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    else: o.rotation_euler = (PI / 2, 0, math.atan2(d.y, d.x) - PI / 2); c_.shift_y = d.z / math.hypot(d.x, d.y) * tieu_cu / 36
    return o
def chup(tep, mau_=32, rong=1920, ty_le=(16, 9)):
    """Dựng ảnh PNG. mau_: 6-8 để xem thử, 28-48 cho bản nét."""
    r, cy = sc.render, sc.cycles; r.engine = 'CYCLES'; cy.samples = mau_; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.transparent_max_bounces = 16; cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 4; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .025; cy.use_light_tree = True
    sc.view_settings.view_transform = sc.get('bang_mau', 'AgX'); r.image_settings.file_format = 'PNG'; r.resolution_x = rong; r.resolution_y = int(rong * ty_le[1] / ty_le[0])
    if os.environ.get('LUONG'): r.threads_mode = 'FIXED'; r.threads = int(os.environ['LUONG'])
    if os.environ.get('BE_MAT') != '0': import be_mat; be_mat.nang(M, LA, sc.get('uot'))
    [bpy.data.objects.remove(o) for o in list(sc.objects) if o.name.startswith(('mua', 'co_gan', 'xu_xi', 'den_len', 'chan_troi'))]; sc.get('khi_xa', 0) * sc.get('khi_he_so', 1) and _chan_troi(); b_ = _co_troi(); b_ and b_.bat_den(sc.get('toi', 0)); b_ and sc.get('mua') and b_.hat_mua(sc['mua'])
    if os.environ.get('BE_MAT') != '0': import xu_xi; xu_xi.rai()
    b_ and os.environ.get('CO_GAN') != '0' and b_.co_gan()
    os.environ.get('BE_MAT') == '0' or _nho_min()
    f = os.path.abspath(tep); os.makedirs(os.path.dirname(f), exist_ok=True); sau = sc.get('sau', 1) and os.environ.get('SAU') != '0'; im = r.image_settings
    if sau:
        try: import OpenEXR, scipy     # noqa
        except ImportError: sau = 0; print('Chưa cài OpenEXR, scipy: ảnh ra không có lớp chiều sâu')
    if not sau: r.filepath = f; bpy.ops.render.render(write_still=True); print('XONG', tep, flush=True); return
    v = sc.view_layers[0]; v.use_pass_z = v.use_pass_ambient_occlusion = True; sc.world.light_settings.distance = .9 if sc.get('khi_xa', 0) * sc.get('khi_he_so', 1) == 0 else 2.2
    if hasattr(im, 'media_type'): im.media_type = 'MULTI_LAYER_IMAGE'
    im.file_format = 'OPEN_EXR_MULTILAYER'; r.filepath = f + '.exr'; bpy.ops.render.render(write_still=True)
    if hasattr(im, 'media_type'): im.media_type = 'IMAGE'
    im.file_format = 'PNG'; im.color_depth = '8'; bpy.data.images['Render Result'].save_render(f); chieu_sau(f, f + '.exr', sc.get('khi_xa', 0) * sc.get('khi_he_so', 1)); os.remove(f + '.exr'); print('XONG', tep, flush=True)
def _chan_troi():
    """Đất kéo tới chân trời (45 km) để ảnh chim bay không bị cụt mép."""
    z = min([min((o.matrix_world @ Vector(c)).z for c in o.bound_box) for o in sc.objects if o.type == 'MESH' and max(o.dimensions[:2]) > 60] or [-.3]) - .05; n = 64; me = bpy.data.meshes.new('chan_troi'); me.from_pydata([(45000 * math.cos(2 * PI * i / n), 45000 * math.sin(2 * PI * i / n), z) for i in range(n)], [], [tuple(range(n))]); 'dong_xa' in M or M.update(dong_xa=nhieu('dong_xa', (.060, .095, .032), (.125, .150, .060), .018, .95)); M['dong_xa']['da_nang'] = 1; me.materials.append(M['dong_xa']); sc.collection.objects.link(bpy.data.objects.new('chan_troi', me))
def _nho_min():
    """Chia nhỏ lưới theo khoảng cách tới máy để mặt cỏ, cát, đất nhấp nhô thật."""
    for o in sc.objects:
        if o.type == 'MESH' and not o.data.get('cay') and any(m and m.get('nho_that') for m in o.data.materials) and 'nho' not in o.modifiers: q = o.modifiers.new('nho', 'SUBSURF'); q.subdivision_type = 'SIMPLE'; q.use_adaptive_subdivision = True; q.adaptive_pixel_size = 1.5
def chieu_sau(tep, exr, khi=0):
    """Chiều sâu sau khi dựng: đậm khe góc, lớp khí xa (khi = khoảng cách mờ, mét), lóa rất nhẹ quanh chỗ sáng."""
    import numpy as np, OpenEXR; from scipy.ndimage import gaussian_filter as Q, median_filter as D
    a = bpy.data.images.load(tep, check_existing=False); w, h = a.size; p = np.empty(w * h * 4, np.float32); a.pixels.foreach_get(p); p = p.reshape(h, w, 4)[::-1].copy(); x = p[..., :3]; C = {n: c_ for q in OpenEXR.File(exr, separate_channels=True).parts for n, c_ in q.channels.items()}; lay = lambda *e: next(C[n].pixels for n in C if n.endswith(e))
    z = D(np.nan_to_num(lay('Depth.Z', 'Depth.V'), posinf=1e9), 3); ao = Q(np.clip(lay('AO.R', 'Occlusion.R'), 0, 1), 1.0 * w / 1920); troi = z > 55000; x *= np.where(troi, 1, .74 + .26 * ao)[..., None]
    if khi:      # khí xa lấy đúng màu trời sát chân trời trong chính ảnh này nên không có vệt nối
        m = np.where(troi, 0, (1 - np.exp(-np.clip(z - khi * .12, 0, None) / khi)) * (.55 + .45 * np.clip(z / (khi * 7), 0, 1)))[..., None]; k = np.array([.74, .82, .90], np.float32) * dict(hoang_hon=.62, chang_vang=.38, dem=.16, mua=.82).get(sc.get('troi'), 1); cot = np.tile(k, (w, 1)).astype(np.float32); sau_ = max(2, h // 60)
        if troi.any(1).any():
            d = h - 1 - np.argmax(troi[::-1], 0); c = np.flatnonzero(troi.any(0)); q_ = np.bincount(d[c], minlength=h).astype(float); day = np.argmax(np.convolve(q_, np.ones(7), 'same')); c = c[np.abs(d[c] - day) < h * .02]
            if len(c) > w * .05:      # xóa vệt sáng mảnh của ảnh trời ngay sát chân trời
                nv = max(4, int(h * .011)); goc = np.stack([x[np.clip(d[c] - nv - t, 0, h - 1), c] for t in range(4)]).mean(0)
                for t in range(nv + 2): y_ = np.clip(d[c] - nv + 1 + t, 0, h - 1); x[y_, c] = np.where(troi[y_, c][:, None] | (t >= nv - 1), goc, x[y_, c])
                v_ = np.stack([x[np.clip(d[c] - 2 - t, 0, h - 1), c] for t in range(sau_)]).mean(0); cot = np.stack([Q(np.interp(np.arange(w), c, v_[:, i]), w / 24, mode='nearest') for i in range(3)], 1)
        x = x * (1 - m) + cot[None] * m
    s = np.clip(x - .86, 0, 1); x = x + .10 * np.stack([Q(s[..., i], w / 110) for i in range(3)], 2); p[..., :3] = np.clip(x, 0, 1); a.pixels.foreach_set(p[::-1].ravel()); a.filepath_raw = tep; a.file_format = 'PNG'; a.save(); bpy.data.images.remove(a)
