# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Cây trồng phổ biến ở Việt Nam, mỗi loài một dáng, một kiểu lá, hoa, quả riêng: 15 cây bóng mát và cây công nghiệp, 7 cây ăn trái thân gỗ, 12 cây họ cau dừa, chuối, tre, đu đủ, 11 cây bụi, hoa, cây trong nhà, cây dưới nước.
    cay('phuong_vi', x, y)      cay('xoai', x, y, .9)      s là hệ số cỡ
    python cay_viet.py ra 32 1920 [bong_mat,an_trai,cau_dua,bui]      bảng ảnh các loài
Dáng, lá, hoa, quả đối chiếu ảnh quan sát thật (GBIF, iNaturalist, giấy phép CC BY và CC0), danh sách ảnh ở references/cay-viet.csv.
Có hai cỡ: cây trồng công trình vài năm đầu (mặc định) và cây trưởng thành (lon=True, bảng LON), không phải chiều cao tối đa của loài."""
import bpy, math, os, random, sys
from mathutils import Vector, kdtree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nen3d as K
V_ = Vector; Z = V_((0, 0, 1)); PI = math.pi
# ---- màu lá (mặt tối, mặt sáng), hoa, quả
MAU_LA = dict(non_mai=((.24, .085, .035), (.42, .19, .065)), non_dao=((.13, .25, .035), (.30, .44, .08)), oi=((.050, .130, .028), (.12, .22, .055)), buoi=((.040, .115, .022), (.10, .21, .045)), nhan=((.045, .115, .028), (.11, .20, .05)), luoi_ho=((.05, .12, .05), (.12, .2, .09)), vien_vang=((.52, .50, .10), (.66, .62, .16)), thot=((.095, .145, .095), (.200, .265, .180)), kho=((.22, .13, .065), (.38, .25, .13)), phuong=((0.074, 0.216, 0.030), (0.166, 0.346, 0.051)), bang_lang=((0.054, 0.155, 0.030), (0.128, 0.269, 0.051)), sao=((0.030, 0.101, 0.024), (0.077, 0.179, 0.038)), dau=((0.068, 0.182, 0.034), (0.154, 0.307, 0.064)), loc=((0.101, 0.230, 0.030), (0.256, 0.422, 0.064)), bang=((.070, .190, .030), (.190, .350, .050)), bang_do=((.30, .045, .018), (.52, .16, .03)), vang_la=((0.216, 0.338, 0.034), (0.461, 0.538, 0.064)), xoai=((0.038, 0.121, 0.024), (0.102, 0.218, 0.038)), mit=((0.030, 0.108, 0.022), (0.077, 0.192, 0.033)), rieng=((.030, .095, .022), (.075, .17, .035)), dua=((0.081, 0.189, 0.030), (0.192, 0.320, 0.051)), cau_vang=((0.162, 0.297, 0.034), (0.384, 0.486, 0.064)), chuoi=((0.101, 0.257, 0.038), (0.243, 0.422, 0.077)), tre=((0.101, 0.230, 0.041), (0.230, 0.358, 0.077)), nha=((0.024, 0.108, 0.027), (0.064, 0.192, 0.045)), ho=((0.054, 0.128, 0.061), (0.115, 0.218, 0.102)), sen=((0.068, 0.203, 0.081), (0.154, 0.320, 0.141)), dat=((0.027, 0.074, 0.024), (0.128, 0.077, 0.038)))
MAU_HOA = dict(phuong=(.80, .070, .015), tim=(.46, .17, .62), hoang_yen=(1.0, .92, .0), loc_do=(.72, .03, .06), hong=(.82, .30, .42), su=(1.0, 1.0, .95), su_long=(1.0, .74, .04), nhuy=(.92, .62, .05), giay=(.76, .06, .40), but=(.80, .045, .035), trang=(.82, .10, .045), mai=(1.0, .84, .0), nhuy_mai=(1.0, .58, .03), nu_mai=(.42, .50, .08), dao=(1.0, .30, .48), nhuy_dao=(.80, .12, .20), nu_dao=(.66, .06, .18), sen=(.85, .42, .55), y=(.97, .98, .92), tim_nhat=(.42, .26, .66), sung=(.90, .90, .88), sung_tim=(.62, .20, .56), hong_do=(.62, .018, .035), hong_hong=(.86, .36, .42), ly=(.92, .91, .84), guong=(.72, .66, .10), ly_hong=(.86, .42, .52))
MAU_QUA = dict(oi=(.42, .56, .16), xoai=(.24, .37, .06), mit=(.44, .43, .085), rieng=(.27, .30, .075), buoi=(.52, .55, .11), nhan=(.46, .31, .14), chom=(.62, .05, .035), du_du=(.17, .33, .055), dua=(.27, .40, .06), cau=(.62, .30, .03), chuoi=(.24, .38, .05), nuoc=(.20, .105, .045), cau_do=(.62, .03, .03), cao_su=(.30, .34, .12))
DUOI = dict(rieng=((.11, .10, .035), (.19, .15, .055)), xoai=((.09, .15, .05), (.15, .21, .08)), oi=((.09, .15, .055), (.14, .20, .08)), buoi=((.09, .15, .045), (.15, .22, .07)), mit=((.08, .14, .045), (.14, .20, .07)), nhan=((.07, .13, .04), (.12, .18, .06)))      # mặt dưới lá
def _la(k):
    if k in K.LA: return K.LA[k]
    m = K.LA[k] = K.la('la_' + k, *MAU_LA[k]) if k != 'trau' else _la_trau(); m['gan'] = dict(oi=1.0, bang=.6, mit=.45, xoai=.5, nhan=.45, rieng=.10, buoi=.16, trau=.05).get(k, .4)      # gân bên nổi hay mờ theo loài
    if k in DUOI: N, J = m.node_tree.nodes, m.node_tree.links.new; B = N['Principled BSDF']; cu = B.inputs['Base Color'].links[0].from_socket; g, x, c = [N.new('ShaderNode' + t) for t in ('NewGeometry', 'Mix', 'Mix')]; x.data_type = c.data_type = 'RGBA'; a, b = DUOI[k]; J(g.outputs['Random Per Island'], c.inputs[0]); c.inputs[6].default_value, c.inputs[7].default_value = (*a, 1), (*b, 1); J(g.outputs['Backfacing'], x.inputs[0]); J(cu, x.inputs[6]); J(c.outputs[2], x.inputs[7]); J(x.outputs[2], B.inputs['Base Color'])
    return m
def _la_trau():
    """Trầu bà vàng: vệt vàng loang không đều, chạy xiên theo gân bên, mỗi lá một kiểu, có lá gần như xanh trơn."""
    m = K.vl('la_trau', (.04, .13, .03), .4); N, J = m.node_tree.nodes, m.node_tree.links.new; a, g, x, w, c, t, r = [N.new('ShaderNode' + q) for q in ('Attribute', 'NewGeometry', 'SeparateXYZ', 'Math', 'CombineXYZ', 'TexNoise', 'ValToRGB')]; a.attribute_name = 'phien'; J(a.outputs['Vector'], x.inputs[0]); ab, y, z, v = [N.new('ShaderNodeMath') for _ in range(4)]
    ab.operation = 'ABSOLUTE'; J(x.outputs[0], ab.inputs[0]); w.operation = 'MULTIPLY_ADD'; J(ab.outputs[0], w.inputs[0]); w.inputs[1].default_value = -.42; J(x.outputs[1], w.inputs[2]); y.operation = z.operation = 'MULTIPLY'; J(w.outputs[0], y.inputs[0]); y.inputs[1].default_value = 4.2; J(g.outputs['Random Per Island'], z.inputs[0]); z.inputs[1].default_value = 90; J(x.outputs[0], c.inputs[0]); J(y.outputs[0], c.inputs[1]); J(z.outputs[0], c.inputs[2])
    t.inputs['Scale'].default_value = 1.15; t.inputs['Detail'].default_value = 4; t.inputs['Distortion'].default_value = .5; J(c.outputs[0], t.inputs['Vector']); v.operation = 'ADD'; J(t.outputs[0], v.inputs[0]); q = N.new('ShaderNodeMath'); q.operation = 'MULTIPLY_ADD'; h = N.new('ShaderNodeTexWhiteNoise'); h.noise_dimensions = '1D'; J(g.outputs['Random Per Island'], h.inputs['W']); J(h.outputs[0], q.inputs[0]); q.inputs[1].default_value = .20; q.inputs[2].default_value = -.10; J(q.outputs[0], v.inputs[1]); J(v.outputs[0], r.inputs[0])
    e = r.color_ramp.elements; e[0].position, e[1].position = .50, .68; e[0].color, e[1].color = (.034, .130, .024, 1), (.58, .56, .11, 1); e.new(.575).color = (.17, .30, .045, 1); J(r.outputs[0], N['Principled BSDF'].inputs['Base Color']); return m
def _vo_vay(k, c):
    """Vỏ xà cừ: xám sẫm, bong vảy nhỏ mỏng, chỗ vảy vừa rụng ánh đỏ nâu."""
    if k in K.M: return K.M[k]
    m = K.M[k] = K.vl(k, c, .93); m['be_mat'] = 'khong'; N, J = m.node_tree.nodes, m.node_tree.links.new; g, p, n, v, d, r, x, y, b = [N.new('ShaderNode' + q) for q in ('NewGeometry', 'VectorMath', 'TexNoise', 'TexVoronoi', 'TexVoronoi', 'ValToRGB', 'Mix', 'ValToRGB', 'Bump')]; p.operation = 'MULTIPLY_ADD'; J(g.outputs['Position'], n.inputs['Vector']); n.inputs['Scale'].default_value = 9; n.inputs['Detail'].default_value = 7; J(g.outputs['Position'], p.inputs[0]); p.inputs[1].default_value = (27, 27, 12); u = N.new('ShaderNodeVectorMath'); u.operation = 'SCALE'; u.inputs['Scale'].default_value = 3; J(n.outputs['Color'], u.inputs[0]); J(u.outputs[0], p.inputs[2]); d.feature = 'DISTANCE_TO_EDGE'
    for q in (v, d): q.inputs['Scale'].default_value = 1; J(p.outputs[0], q.inputs['Vector'])
    s_ = N.new('ShaderNodeSeparateColor'); J(v.outputs['Color'], s_.inputs[0]); J(s_.outputs[0], r.inputs[0]); e = r.color_ramp.elements; e[0].color, e[1].color = (*[q * .74 for q in c], 1), (c[0] * 1.42, c[1] * 1.02, c[2] * .82, 1); e[0].position, e[1].position = 0, .95; e.new(.80).color = (*[q * 1.22 for q in c], 1); J(d.outputs[0], y.inputs[0]); e = y.color_ramp.elements; e[0].color, e[1].color = (.50, .47, .45, 1), (1, 1, 1, 1); e[1].position = .30
    x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; J(r.outputs[0], x.inputs[6]); J(y.outputs[0], x.inputs[7]); J(x.outputs[2], N['Principled BSDF'].inputs['Base Color']); J(y.outputs[0], b.inputs['Height']); b.inputs['Strength'].default_value = .9; b.inputs['Distance'].default_value = .008; J(b.outputs[0], N['Principled BSDF'].inputs['Normal']); return m
def _hoa_tuoi(k):
    """Cánh hoa mịn, không bóng, nắng xuyên qua giữ nguyên màu: hoa vàng, hoa trắng khỏi ngả nâu, khỏi bạc."""
    h = 'hoa_v_' + k
    if h in K.LA: return K.LA[h]
    c = MAU_HOA[k]; m = K.LA[h] = K.vl(h, c, .85); m['da_nang'] = 1; N, J = m.node_tree.nodes, m.node_tree.links.new; g, r, x, t = [N.new('ShaderNode' + q) for q in ('NewGeometry', 'ValToRGB', 'MixShader', 'BsdfTranslucent')]; B = N['Principled BSDF']; B.inputs['Specular IOR Level'].default_value = .08; k in ('mai', 'hoang_yen') and (B.inputs['Emission Color'].__setattr__('default_value', (1.0, .78, 0, 1) if k == 'mai' else (*c, 1)), B.inputs['Emission Strength'].__setattr__('default_value', .20 if k == 'mai' else .12));      # bù phần màu vàng bị phim AgX làm xỉn
    e = 0; e = r.color_ramp.elements; e[0].color, e[1].color = (*[q * .84 for q in c], 1), (*c, 1); J(g.outputs['Random Per Island'], r.inputs[0]); J(r.outputs[0], B.inputs['Base Color']); J(r.outputs[0], t.inputs[0]); x.inputs[0].default_value = .42; J(B.outputs[0], x.inputs[1]); J(t.outputs[0], x.inputs[2]); J(x.outputs[0], next(q for q in N if q.bl_idname == 'ShaderNodeOutputMaterial').inputs[0]); return m
TUOI = ('hoang_yen', 'mai', 'nhuy_mai', 'su', 'su_long')
def _hoa(k): h = 'hoa_v_' + k; k in TUOI and _hoa_tuoi(k); h in K.LA or K.LA.update({h: K.la(h, tuple(q * .80 for q in MAU_HOA[k]), MAU_HOA[k])}); return K.LA[h]      # cánh hoa mỏng, nắng xuyên qua
def _qua(k): h = 'qua_' + k; h in K.M or K.M.update({h: K.vl(h, MAU_QUA[k], .42)}); K.M[h]['be_mat'] = 'khong'; return K.M[h]
def _than(k, c, r=.85): h = 'than_' + k; h in K.M or K.M.update({h: K.vl(h, c, r)}); K.M[h]['be_mat'] = 'vo_cay' if r > .6 else 'khong'; return K.M[h]
PHIEN = dict(canh=((.12, .32, .55, .76, .91, .985), (.42, .74, .97, 1, .80, .42)), thuon=((.05, .17, .34, .54, .73, .89), (.24, .62, .93, 1, .74, .33)), tron=((.03, .14, .33, .56, .78, .93), (.28, .70, .98, 1, .76, .41)), nguoc=((.06, .22, .42, .62, .80, .94), (.13, .32, .62, .90, 1, .66)), tim=((.012, .09, .26, .50, .75, .93), (.66, .96, 1, .78, .42, .15)))      # mặt cắt phiến lá: vị trí dọc lá, bề ngang tương đối
class Luoi:
    def __init__(s, hat): s.v, s.f, s.i, s.m, s.R = [], [], [], [], random.Random(hat); s.goc, s.gan, s.phi = [], [], []
    def vl(s, m):
        if m not in s.m: s.m.append(m)
        return s.m.index(m)
    def ong(s, P, B, m, n=6, banh=None):
        """Ống dọc đường P, bán kính B. banh=(độ bạnh, bán kính thân): gốc xòe có múi rễ như cây lâu năm."""
        k = s.vl(m); o = len(s.v); t = None; q = lambda i, j: 1 if not banh else 1 + banh[0] * math.exp(-P[i].z / (banh[1] * 1.5)) * (.55 + .45 * math.cos(5 * 2 * PI * j / n + .7) + .22 * math.cos(3 * 2 * PI * j / n)) + .035 * math.sin(4 * 2 * PI * j / n + P[i].z * .9)
        for i, p in enumerate(P):
            d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); x = (t - d * t.dot(d)).normalized() if t and (t - d * t.dot(d)).length > .01 else d.orthogonal().normalized(); t = x; y = d.cross(x); s.v += [tuple(p + (x * math.cos(2 * PI * j / n) + y * math.sin(2 * PI * j / n)) * B[i] * q(i, j)) for j in range(n)]
        for i in range(len(P) - 1): s.f += [(o + i * n + j, o + i * n + (j + 1) % n, o + (i + 1) * n + (j + 1) % n, o + (i + 1) * n + j) for j in range(n)]; s.i += [k] * n
    def la(s, p, e, b, l, w, m, cong=.14, dinh=.62, ky=False, hinh='thuon'):
        """Phiến lá: gốc p, hướng e, bề ngang b, dài l, nửa rộng w. ky: lá có gân giữa gập và mép lượn."""
        k = s.vl(m); u = b.cross(e).normalized(); o = len(s.v)
        if not ky: s.v += [tuple(p), tuple(p + e * l * dinh + b * w + u * w * .4), tuple(p + e * l - u * l * cong), tuple(p + e * l * dinh - b * w + u * w * .4)]; s.f += [(o, o + 1, o + 2), (o, o + 2, o + 3)]; s.i += [k, k]; return
        T, W = PHIEN[hinh]; g = s.R.random() * 6.3; vx = s.R.uniform(-.10, .10); q = [p + e * l * t - u * l * cong * t * t + b * l * vx * t * t for t in (0, *T, 1)]; d = len(T); s.v += [tuple(q[0]), tuple(q[-1])]; H = [(0, 0, 1), (0, 1, 1)]      # vx: phiến hơi vẹo sang bên, g: mép lượn
        for j in range(1, d + 1): w_ = w * W[j - 1]; n_ = .30 * w_; lu = .13 * w; s.v += [tuple(q[j] + b * w_ + u * (n_ + lu * math.sin(j * 1.9 + g))), tuple(q[j]), tuple(q[j] - b * w_ + u * (n_ + lu * math.sin(j * 1.9 + g + 2)))]; H += [(W[j - 1], T[j - 1], 1), (0, T[j - 1], 1), (-W[j - 1], T[j - 1], 1)]
        a = lambda j, t: o + 2 + (j - 1) * 3 + t; F = [(o, a(1, 0), a(1, 1)), (o, a(1, 1), a(1, 2)), (a(d, 0), o + 1, a(d, 1)), (a(d, 1), o + 1, a(d, 2))] + [f_ for j in range(1, d) for f_ in ((a(j, 0), a(j + 1, 0), a(j + 1, 1), a(j, 1)), (a(j, 1), a(j + 1, 1), a(j + 1, 2), a(j, 2)))]; s.f += F; s.i += [k] * len(F); s.phi.append((o, H))
    def hoa(s, p, u, r, m, n=5, rong=.42, up=.35, nhuy=None, ky=False):
        """Hoa n cánh, mặt hoa quay theo u."""
        x = u.orthogonal().normalized(); y = u.cross(x); g = s.R.random() * 6.3
        for j in range(n): a = g + 2 * PI * j / n; c = x * math.cos(a) + y * math.sin(a); s.la(p, (c + u * up).normalized(), u.cross(c).normalized(), r, r * rong, m, .16, .6, ky or r > .07, 'nguoc')
        if nhuy: s.cau(p + u * r * .16, r * .17, r * .17, nhuy, 5, 3)
    def cau(s, p, r, h, m, n=8, t=6, gai=0.0):
        """Quả bầu dục; gai: vỏ sần, có gai."""
        k = s.vl(m); o = len(s.v); s.v += [tuple(p + Z * h)]
        for i in range(1, t): a = PI * i / t; s.v += [tuple(p + V_((math.sin(a) * math.cos(2 * PI * (j + .5 * (i % 2)) / n) * r, math.sin(a) * math.sin(2 * PI * (j + .5 * (i % 2)) / n) * r, math.cos(a) * h)) * (1 + (gai if (i + j) % 2 else -gai * .4))) for j in range(n)]
        s.v += [tuple(p - Z * h)]; q = lambda i, j: o + 1 + (i - 1) * n + j % n
        for j in range(n): s.f += [(o, q(1, j), q(1, j + 1)), (len(s.v) - 1, q(t - 1, j + 1), q(t - 1, j))]; s.i += [k, k]
        for i in range(1, t - 1): s.f += [(q(i, j), q(i + 1, j), q(i + 1, j + 1), q(i, j + 1)) for j in range(n)]; s.i += [k] * n
    def gai_canh(s, P, B, m, n, dai, xuong=.5, tu=0.0):
        """Gai cong mọc rải dọc cành P (bán kính B), chân bẹt dính vào vỏ, mũi quặp xuống gốc."""
        k = s.vl(m); c = len(P) - 1
        for i in range(n):
            t = (tu + (1 - tu) * (i + s.R.random()) / n) * c; j = min(c - 1, int(t)); p = P[j].lerp(P[j + 1], t - j); d = (P[j + 1] - P[j]).normalized(); b = B[j] + (B[j + 1] - B[j]) * (t - j); x = d.orthogonal().normalized(); a = i * 2.4 + s.R.random(); e = x * math.cos(a) + d.cross(x) * math.sin(a); w = d.cross(e); g = p + e * b * .8; l = dai * s.R.uniform(.7, 1.2); o = len(s.v); h = l * .34; q = g + e * l * .55 - d * l * xuong * .12
            s.v += [tuple(g + d * h), tuple(g + w * h * .4), tuple(g - d * h), tuple(g - w * h * .4), tuple(q + d * h * .42), tuple(q + w * h * .2), tuple(q - d * h * .42), tuple(q - w * h * .2), tuple(g + e * l - d * l * xuong)]
            for v in range(4): u = (v + 1) % 4; s.f += [(o + v, o + u, o + 4 + u, o + 4 + v), (o + 4 + v, o + 4 + u, o + 8)]; s.i += [k, k]
    def gai_qua(s, p, r, h, m, n, dai, ban, mem=0.0):
        """Gai mọc đều trên vỏ quả: n gai, dài dai, bán kính chân ban; mem: gai lông cong (chôm chôm)."""
        k = s.vl(m)
        for i in range(n):
            z = 1 - 2 * (i + .5) / n; a = i * 2.39996; c = math.sqrt(1 - z * z); q = V_((c * math.cos(a) * r, c * math.sin(a) * r, z * h)); u = V_((q.x / r / r, q.y / r / r, q.z / h / h)).normalized(); x = u.orthogonal().normalized(); y = u.cross(x); o = len(s.v); d = dai * s.R.uniform(.8, 1.15); q = p + q * .985
            s.v += [tuple(q + x * ban), tuple(q + (y * .87 - x * .5) * ban), tuple(q - (y * .87 + x * .5) * ban), tuple(q + u * d + (x * s.R.gauss(0, 1) + y * s.R.gauss(0, 1) - Z * .5) * mem * d)]; s.f += [(o, o + 1, o + 3), (o + 1, o + 2, o + 3), (o + 2, o, o + 3)]; s.i += [k] * 3
    def kiem_cuong(s):
        """Đếm cuống đâm xuyên phiến lá thấp hơn. Có là dừng, không cho ra hình sai."""
        x = sum(1 for a, b, z in s.cuong for u, v, q, h in s.phien if h < z - .01 and math.hypot(a - u, b - v) < q); print('KIỂM CUỐNG', len(s.cuong), 'cuống,', len(s.phien), 'lá, xuyên lá:', x)
        if x: raise SystemExit('CUỐNG ĐÂM XUYÊN LÁ')
    def rai(s, d, k=1.0): return (d + V_((s.R.gauss(0, k), s.R.gauss(0, k), s.R.gauss(0, k)))).normalized()
    def xong(s, ten):
        me = bpy.data.meshes.new(ten); me.from_pydata(s.v, [], s.f); [me.materials.append(q) for q in s.m]; me.polygons.foreach_set('material_index', s.i); me.polygons.foreach_set('use_smooth', [True] * len(s.f)); me.update(); me['cay'] = 1; K._MAU[ten] = me
        if s.goc:
            q = [0.0] * len(s.v)
            for a, b, g, t in s.goc:
                for i in range(a, b): q[i] = min(1, (V_(s.v[i]) - g).length / t)
            me.attributes.new('dau_canh', 'FLOAT', 'POINT').data.foreach_set('value', q)
        if s.gan:
            q = [0.0] * len(s.v)
            for a, g in s.gan: q[a:a + len(g)] = g
            me.attributes.new('gan', 'FLOAT', 'POINT').data.foreach_set('value', q)
        if s.phi:
            import numpy as np
            q = np.zeros((len(s.v), 3), np.float32)
            for o, H in s.phi: q[o:o + len(H)] = H
            me.attributes.new('phien', 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', q.ravel())
        return me
# ---- khung cành: thuật toán chiếm không gian (Runions và cộng sự, 2007)
def khung_truc(R, cao, r, chan, to):
    """Sầu riêng: thân trụ, cành dày mọc quanh thân, dài ngắn không đều, càng lên ngọn càng ngóc; tán bầu dục liền khối, ngọn tù."""
    B = .16; N, cha, tr = [V_((0, 0, 0))], [-1], []
    while N[-1].z < cao * .97: z = N[-1].z + B; cha.append(len(N) - 1); N.append(V_((.0015 * cao * math.sin(z), .0015 * cao * math.cos(z * .8), z))); z > chan and tr.append(len(N) - 1)
    k = 0
    for i0 in tr:
        for _ in range(R.choice((1, 2, 2))):
            k += 1; h = (N[i0].z - chan) / (cao - chan); a = k * 2.4 + R.gauss(0, .5); be = (.80 + .20 * math.sin(PI * min(1, h / .56))) if h < .28 else math.sqrt(max(0, 1 - ((h - .28) / .80) ** 2.3)); t = max(.45, r * be * R.uniform(.80, 1.06) * (1 + (.09 * math.sin(2 * a + 7 * h) + .07 * math.sin(3 * a - 11 * h)) * (1 - h))); d = V_((math.cos(a), math.sin(a), R.uniform(-.12, .38) + h * (1.0 + 1.6 * h * h))).normalized(); i = i0; m = max(3, int(t / B)); phu = 0
            for j in range(m):
                d = (d + V_((R.gauss(0, .07), R.gauss(0, .07), R.gauss(.004, .035)))).normalized(); N.append(N[i] + d * B); cha.append(i); i = len(N) - 1
                if j > m * .15 and R.random() < .66:
                    phu += 1; b = V_((-d.y, d.x, 0)) * (1 if phu % 2 else -1); e = (d * .75 + b * .85 + Z * R.gauss(0, .38)).normalized(); q = i
                    for _ in range(max(1, int((m - j) * R.uniform(.25, .55)))): e = (e + V_((R.gauss(0, .08), R.gauss(0, .08), R.gauss(-.01, .04)))).normalized(); N.append(N[q] + e * B); cha.append(q); q = len(N) - 1
    return N, cha
def khung_tang(R, cao, r, chan):
    """Bàng Đài Loan. Cây non: bốn, năm tầng tách rời, thân trống ở giữa, cành mọc chếch lên rồi xòe ngang như chiếc dù ngửa. Cây trưởng thành: cành vươn chếch lên từ khắp thân, tán liền hình tháp, thoáng, đầu cành lởm chởm."""
    B = max(.07, cao * .012); N, cha = [V_((0, 0, 0))], [-1]; lon = _lon[0]; g = R.random() * 6
    while N[-1].z < cao - .25: z = N[-1].z + B; cha.append(len(N) - 1); N.append(V_((.004 * cao * math.sin(z * .9 + g), .004 * cao * math.cos(z * .7 + g), z)))
    than = len(N); a = R.random() * 6; ds = []
    if lon:
        z = chan; k = 0
        while z < cao - .5:
            h = (z - chan) / (cao - chan); be = (.86 + .14 * min(1, h / .10)) * (1 - h) ** .78; m = 5 if h < .08 else 2
            for _ in range(m): a += 2.4 + R.gauss(0, .3); ng = R.uniform(.34, .62) + .42 * h + (.10 if h < .08 else 0); ds.append((z + R.uniform(-.1, .1), a, ng, (r * be * R.uniform(.62, 1.18) + .30) / math.cos(ng * .72), .012))
            z += R.uniform(.20, .32); k += 1
    else:
        nt = 5; Z_ = [chan + (cao - .75 - chan) * (t / (nt - 1)) ** .96 for t in range(nt)]
        for t, z in enumerate(Z_):
            be = (.92, 1.0, .82, .62, .40)[t]; m = 7 if t < 3 else 6
            for c in range(m): ds.append((z + R.uniform(-.06, .06), a + 2 * PI * c / m + R.gauss(0, .16), R.uniform(.52, .76), r * be * R.uniform(.72, 1.12), .070))
            a += .4
    ds = [(min(range(than), key=lambda i: abs(N[i].z - z)), V_((math.cos(b) * math.cos(ng), math.sin(b) * math.cos(ng), math.sin(ng))), l, 0, dn) for z, b, ng, l, dn in ds]
    while ds:
        i, d, l, cap, dn = ds.pop(); n = max(2, int(l / B)); ben = R.choice((-1, 1))
        for j in range(n):
            d = (d + V_((R.gauss(0, .055), R.gauss(0, .055), (.06 - d.z) * dn * (1.6 if cap else 1) + R.gauss(0, .022)))).normalized(); N.append(N[i] + d * B); cha.append(i); i = len(N) - 1
            if cap < 3 and j >= (n * (.24 if lon else .20) if cap == 0 else 1) and R.random() < (.80, .55, .32)[cap]:
                ben = -ben; e = (d * .80 + V_((-d.y, d.x, 0)) * ben * R.uniform(.45, .85) + Z * R.gauss(.03, .09)).normalized(); con_ = (l * (1 - j / n) * (.52 if lon else .46) + .14) * R.uniform(.6, 1.2)
                if con_ > B * 1.3: ds.append((i, e, con_, cap + 1, dn))
    return N, cha
def khung_bac(R, cao, r, chan):
    """Bàng: một trục thân thẳng, cành cái mọc vòng 4-5 cành mỗi tầng, gần nằm ngang rồi hơi ngóc ở đầu, các tầng tách hẳn nhau, đỉnh hơi phẳng. Số tầng, góc cành, độ dài cành là ước lượng theo ảnh, không phải số công bố."""
    B = max(.09, cao * .013); N, cha = [V_((0, 0, 0))], [-1]; lon = _lon[0]; g = R.random() * 6; nt = 5 if lon else 4; dinh = cao - .035 * cao
    while N[-1].z < dinh: z = N[-1].z + B; cha.append(len(N) - 1); N.append(V_((.006 * cao * math.sin(z * 5 / cao + g), .006 * cao * math.cos(z * 4 / cao + g), z)))
    than = len(N); a = R.random() * 6; ds = []
    for t in range(nt):
        k = t / (nt - 1); z = chan + (dinh - chan) * k; be = (.86, 1.0, 1.0, .93, .74)[t] if lon else (.92, 1.0, .88, .60)[t]; m = 5; a += .63 + R.gauss(0, .15)
        for c in range(m): ds.append((z + R.uniform(-1, 1) * (.030 if t < 2 else .016) * cao, a + 2 * PI * c / m + R.gauss(0, .22), R.uniform(.06, .38 if t < 2 else .24), r * be * R.choice((.70, .84, .95, 1.0, 1.08)) * R.uniform(.93, 1.05), 0))
    ds = [(min(range(than), key=lambda i: abs(N[i].z - z)), V_((math.cos(b) * math.cos(ng), math.sin(b) * math.cos(ng), math.sin(ng))), l, cap) for z, b, ng, l, cap in ds]
    while ds:
        i, d, l, cap = ds.pop(); n = max(2, int(l / B)); ben = R.choice((-1, 1)); t_thap = not lon or N[i].z < chan + (cao - chan) * .4
        for j in range(n):
            d = (d + V_((R.gauss(0, .075), R.gauss(0, .075), (.05 - d.z) * .07 + R.gauss(0, .05) + ((.09 if t_thap else .03) if j > n * .8 else 0)))).normalized(); N.append(N[i] + d * B); cha.append(i); i = len(N) - 1
            if cap < 3 and j >= (n * .22 if cap == 0 else 1) and R.random() < (.70, .55, .34)[cap]:
                ben = -ben; e = (V_((d.x, d.y, 0)) * .72 + V_((-d.y, d.x, 0)) * ben * R.uniform(.5, 1.0) + Z * (R.gauss(.15, .20) if t_thap else R.gauss(.04, .10))).normalized(); c_ = (l * (1 - j / n) * .60 + .30) * R.uniform(.6, 1.15)
                if c_ > B * (1.5 if lon else 3.2): ds.append((i, e, c_, cap + 1))
    return N, cha
def khung_canh(R, cao, r, chan, dang, day_=2200, to=.020, nhanh=1):
    if dang == 'tang': N, cha = khung_tang(R, cao, r, chan); return _tinh_canh(R, N, cha, cao, to)
    if dang == 'bac': N, cha = khung_bac(R, cao, r, chan); return _tinh_canh(R, N, cha, cao, to)
    if dang == 'truc': N, cha = khung_truc(R, cao, r, chan, to); return _tinh_canh(R, N, cha, cao, to)
    day = cao - chan; hinh = dict(tron=lambda h: math.sin(PI * min(1, h ** .75)) ** .6, du=lambda h: (h / .18) ** .7 if h < .18 else math.sqrt(max(0, 1 - ((h - .18) / .82) ** 1.7)), trung=lambda h: math.sin(PI * h ** .62) ** .75, thap=lambda h: (1 - h) ** .7 * min(1, h / .1), cot=lambda h: math.sin(PI * min(1, .1 + h * .9)) ** .5, cau=lambda h: math.sqrt(max(0, 1 - ((h - .42) / .58) ** 2)) if h > .42 else (.45 + .55 * math.sin(PI / 2 * h / .42)), tang=lambda h: (1 - h * .72) * (1 if (h * 4.2) % 1 < .42 else .28))[dang]
    mui = [(V_((R.uniform(-.6, .6) * r, R.uniform(-.6, .6) * r, chan + day * R.uniform(.15, .8))), r * R.uniform(.40, .62)) for _ in range(9)] + [(V_((0, 0, chan + day * .5)), r * .8)]; A = []; n_ = 0
    while len(A) < day_ and n_ < 160000:
        n_ += 1; c, s = R.choice(mui); e = V_((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized(); p = c + e * s * R.random() ** .45; h = (p.z - chan) / day
        if dang in ('tang', 'thap', 'du', 'cau'): p = V_((R.uniform(-r, r), R.uniform(-r, r), chan + day * R.random())); h = (p.z - chan) / day
        if 0 < h < 1 and math.hypot(p.x, p.y) < r * hinh(h) * (1 if dang != 'cau' else .90 + .13 * math.sin(3 * math.atan2(p.y, p.x) + 5 * h) + .07 * math.sin(5 * math.atan2(p.y, p.x) - 9 * h)): A.append(p)
    B = max(.09, min(.26, cao * .024)); N, cha = [V_((0, 0, 0))], [-1]; cong_ = cao * (.0010 if dang == 'cot' else .0035); lx, ly, cg = R.uniform(-1, 1) * (.006 if dang == 'cot' else .022), R.uniform(-1, 1) * (.006 if dang == 'cot' else .022), R.random() * 6; dinh = (chan * (.95 if dang == 'cau' else .62) if nhanh > 1 else chan * .9) if dang not in ('tang', 'thap', 'cot') else chan + day * .8
    while N[-1].z < dinh: z = N[-1].z + (B if N[-1].z > .5 else B * .4); cha.append(len(N) - 1); N.append(V_((lx * z + cong_ * math.sin(z * 9 / cao + cg) * min(1, z), ly * z + cong_ * math.cos(z * 7 / cao + cg) * min(1, z), z)))
    if nhanh > 1:      # chia nhánh cái từ thấp: mỗi nhánh một góc nghiêng, cong dần lên trời
        g0 = len(N) - 1; a0 = R.random() * 6.28
        for t_ in range(nhanh):
            a = a0 + 2 * PI * t_ / nhanh + R.gauss(0, .25); ng = R.uniform(.45, .85) * (1.25 if dang == 'du' else 1); d = V_((math.sin(ng) * math.cos(a), math.sin(ng) * math.sin(a), math.cos(ng))); i = g0
            for _ in range(int((day * R.uniform(.42, .60) + chan * .4) / B)): d = (d + V_((R.gauss(0, .07), R.gauss(0, .07), .035 + R.gauss(0, .04)))).normalized(); N.append(N[i] + d * B); cha.append(i); i = len(N) - 1
    con = {}
    for _ in range(170):
        kd = kdtree.KDTree(len(N)); [kd.insert(p, i) for i, p in enumerate(N)]; kd.balance(); H, giu = {}, []
        for p in A:
            _, i, d = kd.find(p)
            if d < B * 1.7: continue
            giu.append(p)
            if d < B * 13 and N[i].z > chan * .55: H.setdefault(i, V_()); H[i] += (p - N[i]).normalized()
        A = giu; moi = 0
        for i, h in H.items():
            if con.get(i, 0) > 2: continue
            d = (h.normalized() + V_((R.gauss(0, .16), R.gauss(0, .16), R.gauss(0, .12) - .03))).normalized(); N.append(N[i] + d * B); cha.append(i); con[i] = con.get(i, 0) + 1; moi += 1
        if not A or not moi: break
    return _tinh_canh(R, N, cha, cao, to)
def _tinh_canh(R, N, cha, cao, to):
    n = len(N); MU = 2.35; S, sc_ = [0.0] * n, [0] * n
    for i in range(n - 1, 0, -1): S[i] = S[i] or .0055 ** MU; S[cha[i]] += S[i]; sc_[cha[i]] += sc_[i] + 1
    bk = [q ** (1 / MU) for q in S]; k = cao * to / bk[0]; return N, cha, [max(.0040, b * (k if b > .03 else 1 + (k - 1) * b / .03)) for b in bk], sc_
def ve_canh(L, N, cha, bk, m, banh=.5):
    """Mỗi nhánh là một ống liền, nhánh phụ cắm vào thân nhánh chính."""
    con = [[] for _ in N]; [con[c].append(i) for i, c in enumerate(cha) if c >= 0]; ngan = [(0, None)]
    while ngan:
        i, goc = ngan.pop(); P, B = ([goc[0]], [bk[i] * 1.15]) if goc else ([], [])
        while True:
            P.append(N[i]); B.append(bk[i]); c = sorted(con[i], key=lambda q: -bk[q])
            if not c: break
            ngan += [(q, (N[i],)) for q in c[1:]]; i = c[0]
        for j in range(1, len(B)): B[j] = max(B[j], B[j - 1] * (.90 if not goc else .80))      # chỗ chia nhánh thon dần, không gãy bậc
        if len(P) > 1: B[-1] *= .6; L.ong(P, B, m, 20 if not goc else 10 if B[0] > .06 else 6 if B[0] > .018 else 4, None if goc else (banh, B[0]))
# ---- kiểu mọc lá trên một đầu cành. p vị trí, d hướng cành
def la_le(L, p, d, m, q): e = L.rai(d * .5 + V_((0, 0, -q.get('ru', .2))) + V_((p.x, p.y, 0)).normalized() * .5, .5); L.la(p, e, e.cross(L.rai(Z, .35)).normalized(), q['l'] * L.R.uniform(.7, 1.15), q['l'] * q['w'], m, .16, .5, q['l'] > .15)
def la_chum(L, p, d, m, q):
    u = (d * .4 + Z).normalized(); x = u.orthogonal().normalized(); y = u.cross(x); g = L.R.random() * 6
    for j in range(q.get('n', 9)): a = g + j * 2.4; c = x * math.cos(a) + y * math.sin(a); e = (c + u * L.R.uniform(-.25, .75) - Z * q.get('ru', 0) * L.R.uniform(.4, 1.6)).normalized(); L.la(p + u * j * .006, e, u.cross(c).normalized(), q['l'] * L.R.uniform(.65, 1.1), q['l'] * q['w'], m, q.get('cong', .22), .68, q['l'] > .1, q.get('hinh', 'thuon'))
def la_kep(L, p, d, m, q):
    """Lá kép lông chim: cuống mang n cặp lá chét. kep2: mỗi chét là một nhánh lông chim nhỏ."""
    e = L.rai(d * .5 + V_((p.x, p.y, 0)).normalized() * .7 + V_((0, 0, -q.get('ru', .1))), .45); b = e.cross(L.rai(Z, .25)).normalized(); u = b.cross(e); t = q['tl'] * L.R.uniform(.75, 1.1)
    for j in range(q['n']):
        k = (j + .8) / q['n']; g = p + e * t * k - u * t * .22 * k * k; f = .6 + .4 * math.sin(PI * min(1, k * .9 + .1))
        for s in (-1, 1): to_ = q['l'] >= .10; c = (b * s + e * (.55 if to_ else .32) - u * L.R.uniform(0, .35) - Z * to_ * L.R.uniform(.05, .75)).normalized(); L.la(g, c, c.cross((u + e * .15 * L.R.gauss(0, 1)).normalized()).normalized() if to_ else e if s > 0 else -e, q['l'] * f, q['l'] * q['w'], m, .16 if to_ else .12, .5, to_ and ('ky' not in q or L.R.random() < q['ky']))
def hoa_chum(L, p, d, m, q, nh=None):
    u = (Z * 1.0 + V_((p.x, p.y, 0)).normalized() * .5).normalized(); h = q.get('cao', .10)
    for j in range(q['n']): t = L.R.random(); c = L.rai(u * .5, .6); L.hoa(p + u * h * t + c * h * .55 * (1.05 - t), (v := L.rai(c + u * .4, .2)), (r_ := q['r'] * L.R.uniform(.8, 1.15)), m, q.get('canh', 5), q.get('rong', .42), .3, nh); q.get('long') and L.hoa(p + u * h * t + c * h * .55 * (1.05 - t) + v * r_ * .05, v, r_ * .52, _hoa(q['long']), 5, .50, .34)
def hoa_ru(L, p, d, m, q, nh=None):
    x, y = L.R.gauss(0, .06), L.R.gauss(0, .06); t = q['dai'] * L.R.uniform(.7, 1.1)
    for j in range(q['n']): k = (j + .5) / q['n']; g = p + V_((x * k, y * k, -t * k)); c = L.rai(V_((0, 0, -.3)), .8); r = q['r'] * (1.15 - .75 * k); L.hoa(g + c * (r * .7 + q.get('xoe', 0) * (1.2 - k)), c, r, m, q.get('canh', 5), q.get('rong', .5), .3)
def la_ba(L, p, d, m, q):
    """Lá kép ba chét ở đầu cuống dài (cao su)."""
    e = L.rai(d * .4 + V_((p.x, p.y, 0)).normalized() * .8 + Z * .1, .45); b = e.cross(Z).normalized(); u = b.cross(e); g = p + e * .15; o = len(L.v); z = L.vl(m); L.v += [tuple(p - b * .0015), tuple(p + b * .0015), tuple(g + b * .001), tuple(g - b * .001)]; L.f.append((o, o + 1, o + 2, o + 3)); L.i.append(z)
    for k in (-.75, 0, .75): c = (e * math.cos(k) + b * math.sin(k) - Z * L.R.uniform(.3, .9)).normalized(); L.la(g, c, c.cross(u).normalized(), q['l'] * (1 if k == 0 else .88), q['l'] * q['w'], m, .10, .55, True)
LA_K = dict(ba=la_ba, le=la_le, chum=la_chum, kep=la_kep); HOA_K = dict(chum=hoa_chum, ru=hoa_ru)
_K = lambda **q: q
#  tên: (tên Việt, tên khoa học, dáng, cao, bán kính tán, chân tán, kiểu lá, tham số lá, số cụm lá, màu lá, hoa, quả, màu thân)
CAY = dict(
 phuong_vi=('Phượng vĩ', 'Delonix regia', 'du', 7.0, 4.6, 2.7, 'kep', _K(tl=.42, n=13, l=.085, w=.17, ru=.25), 3600, 'phuong', _K(k='chum', ty=.95, n=19, r=.062, cao=.24, rong=.50, m='phuong', ra=.16), None, (.26, .22, .17)),
 bang_lang=('Bằng lăng', 'Lagerstroemia speciosa', 'trung', 6.5, 2.2, 1.9, 'le', _K(l=.17, w=.24, ru=.35), 9000, 'bang_lang', _K(k='chum', ty=.80, n=22, r=.040, cao=.34, canh=6, rong=.60, m='tim', ra=.14), None, (.34, .28, .20)),
 sao_den=('Sao đen', 'Hopea odorata', 'cot', 11.0, 2.4, 4.0, 'le', _K(l=.13, w=.20, ru=.45), 17000, 'sao', None, None, (.17, .13, .09)),
 dau_rai=('Dầu rái', 'Dipterocarpus alatus', 'cot', 13.0, 2.5, 6.0, 'le', _K(l=.22, w=.29, ru=.3), 8500, 'dau', None, None, (.42, .38, .30)),
 loc_vung=('Lộc vừng', 'Barringtonia acutangula', 'tron', 5.0, 2.3, 1.5, 'chum', _K(l=.14, w=.24, n=8), 1700, 'loc', _K(k='ru', ty=.90, n=38, r=.027, dai=.50, canh=9, rong=.09, m='loc_do', ra=.10), None, (.28, .23, .17)),
 bang=('Bàng', 'Terminalia catappa', 'bac', 7.0, 3.9, 2.3, 'chum', _K(l=.29, w=.27, n=11, hinh='nguoc', cong=.20, ru=.12), 1150, 'bang', None, None, (.27, .23, .18)),
 bang_dai_loan=('Bàng Đài Loan', 'Terminalia (chưa rõ loài)', 'tang', 6.0, 1.45, 1.55, 'chum', _K(l=.055, w=.36, n=8, cong=.10), 7500, 'loc', None, None, (.40, .36, .30)),
 hoang_yen=('Muồng hoàng yến', 'Cassia fistula', 'tron', 6.3, 2.5, 2.1, 'kep', _K(tl=.32, n=5, l=.13, w=.27, ru=.4), 950, 'dau', _K(k='ru', ty=4.2, n=34, r=.033, dai=.44, rong=.62, m='hoang_yen', ra=.12, ngang=1, xoe=.030), None, (.42, .38, .30)),
 me_tay=('Me tây, còng', 'Samanea saman', 'du', 9.5, 7.0, 3.6, 'kep', _K(tl=.28, n=8, l=.10, w=.27, ru=.15), 6800, 'sao', _K(k='chum', ty=.05, n=7, r=.035, cao=.05, canh=9, rong=.12, m='hong'), None, (.17, .13, .10)),
 su_dai=('Sứ đại', 'Plumeria rubra', 'du', 3.6, 1.9, .8, 'chum', _K(l=.27, w=.17, n=11), 60, 'loc', _K(k='chum', ty=1.0, n=26, r=.044, cao=.20, rong=.62, m='su', long='su_long'), None, (.45, .42, .36)),
 viet=('Viết, sến cát', 'Mimusops elengi', 'tron', 5.5, 2.0, 1.8, 'le', _K(l=.11, w=.24, ru=.2), 17000, 'nha', None, None, (.20, .17, .13)),
 xa_cu=('Xà cừ', 'Khaya senegalensis', 'cau', 10.5, 4.3, 3.4, 'kep', _K(tl=.26, n=4, l=.13, w=.24, ru=.35, ky=.3), 9500, 'sao', None, None, (.17, .15, .135)),
 si=('Si', 'Ficus benjamina', 'tron', 6.0, 3.0, 1.5, 'le', _K(l=.10, w=.24, ru=1.0, mem=1), 24000, 'nha', None, None, (.42, .39, .33)),
 mai_vang=('Mai vàng', 'Ochna integerrima', 'hoa', 2.4, 1.0, .40, 'non', _K(l=.055, w=.30), 0, 'non_mai', _K(k='doc', nga=.58, len=.075, ro=.0195, canh=5, rong=.52, day=.76, chum=3, m='mai', nh='nhuy_mai', nu='nu_mai'), None, (.17, .14, .11)),
 dao=('Đào', 'Prunus persica', 'hoa', 2.3, .95, .38, 'non', _K(l=.050, w=.22), 0, 'non_dao', _K(k='doc', nga=.80, len=.22, ro=.023, canh=13, rong=.62, day=.62, chum=2, m='dao', nh='nhuy_dao', nu='nu_dao'), None, (.20, .12, .09)),
 cao_su=('Cao su', 'Hevea brasiliensis', 'cot', 10.5, 2.2, 4.3, 'ba', _K(l=.15, w=.20, ru=.5), 5200, 'dau', None, None, (.36, .32, .26)),
 xoai=('Xoài', 'Mangifera indica', 'tron', 6.0, 3.1, 1.2, 'chum', _K(l=.25, w=.115, n=12, ru=.85, cong=.30), 2600, 'xoai', None, _K(m='xoai', noi='dau', so=85, r=.046, h=.070, cuong=.42, n=2), (.22, .18, .13)),
 mit=('Mít', 'Artocarpus heterophyllus', 'trung', 7.0, 2.3, 1.5, 'chum', _K(l=.17, w=.28, n=8, hinh='nguoc', ru=.1, cong=.12), 3300, 'mit', None, _K(m='mit', noi='than', so=15, r=.135, h=.22, cuong=.12, n=1, gai=(620, .045, .055, 0)), (.30, .24, .17)),
 sau_rieng=('Sầu riêng', 'Durio zibethinus', 'truc', 8.0, 3.0, 1.35, 'rem', _K(l=.165, w=.140), 34000, 'rieng', None, _K(m='rieng', noi='canh', so=26, r=.115, h=.145, cuong=.11, n=1, gai=(230, .22, .135, 0)), (.27, .20, .14)),
 buoi=('Bưởi', 'Citrus maxima', 'tron', 4.2, 2.2, .75, 'le', _K(l=.155, w=.27, ru=.55, hinh='tron'), 9500, 'buoi', None, _K(m='buoi', noi='dau', so=34, r=.090, h=.092, cuong=.10, n=2), (.27, .23, .16)),
 nhan=('Nhãn', 'Dimocarpus longan', 'tron', 5.4, 2.9, 1.1, 'kep', _K(tl=.26, n=5, l=.15, w=.155, ru=1.1), 3900, 'nhan', None, _K(m='nhan', noi='dau', so=130, r=.0135, h=.0135, cuong=.20, n=34), (.27, .20, .14)),
 chom_chom=('Chôm chôm', 'Nephelium lappaceum', 'tron', 5.0, 2.4, 1.1, 'kep', _K(tl=.22, n=3, l=.15, w=.21, ru=.4), 3300, 'mit', None, _K(m='chom', noi='dau', so=110, r=.024, h=.028, cuong=.20, n=11, gai=(110, .62, .035, .45)), (.24, .18, .13)),
 oi=('Ổi', 'Psidium guajava', 'tron', 3.6, 1.9, .55, 'doi', _K(l=.125, w=.25, ru=.35, hinh='tron'), 7800, 'oi', None, _K(m='oi', noi='dau', so=55, r=.042, h=.047, cuong=.05, n=1), (.50, .34, .22)),
)
# bán kính thân cây trưởng thành ở ngang ngực (m) và độ bạnh gốc
THAN = dict(phuong_vi=(.27, .9), bang_lang=(.18, .4), sao_den=(.30, .5), dau_rai=(.38, .35), loc_vung=(.23, .7), bang=(.27, .7), bang_dai_loan=(.055, .25), hoang_yen=(.18, .4), me_tay=(.55, .9), su_dai=(.115, .3), viet=(.19, .4), xa_cu=(.44, .38), si=(.36, .55), mai_vang=(.055, .45), dao=(.055, .40), cao_su=(.17, .25), xoai=(.25, .5), mit=(.23, .4), sau_rieng=(.23, .5), buoi=(.12, .3), nhan=(.20, .5), chom_chom=(.18, .5), oi=(.095, .2))
NHANH = dict(phuong_vi=4, bang_lang=3, loc_vung=3, hoang_yen=3, me_tay=5, su_dai=3, xa_cu=4, si=5, xoai=4, buoi=4, nhan=4, chom_chom=4, oi=4, mai_vang=4)      # số nhánh cái từ chỗ chia thân
# cây trưởng thành: cao, bán kính tán, chân tán, bán kính thân (m). Đối chiếu khoảng chiều cao công bố của loài, xem references/dung-canh-3d.md
LON = dict(phuong_vi=(9.0, 6.0, 3.0, .32), bang_lang=(10.0, 3.3, 2.6, .24), sao_den=(20.0, 3.8, 8.0, .42), dau_rai=(26.0, 4.2, 13.0, .55), loc_vung=(7.5, 3.4, 2.0, .30), bang=(12.0, 6.0, 3.3, .30), bang_dai_loan=(9.0, 4.3, 2.6, .135), hoang_yen=(9.0, 3.6, 2.6, .23), me_tay=(16.0, 11.5, 5.0, .80), su_dai=(4.6, 2.5, 1.0, .15), viet=(9.0, 3.3, 2.4, .28), xa_cu=(21.0, 7.8, 6.0, .72), si=(14.0, 9.0, 2.8, .85), mai_vang=(3.0, 1.35, .50, .075), dao=(3.0, 1.30, .48, .070), cao_su=(18.0, 3.8, 7.0, .23),
 xoai=(9.5, 4.8, 1.8, .36), mit=(10.5, 3.6, 2.7, .32), sau_rieng=(12.0, 4.4, 2.0, .30), buoi=(5.2, 2.8, .9, .15), nhan=(7.0, 3.8, 1.4, .26), chom_chom=(7.5, 3.6, 1.5, .24), oi=(4.4, 2.4, .7, .12), dua=(14.0,), cau=(10.0,), cau_vua=(14.0,), cau_kieng=(5.0,), thot_not=(14.0,), tre=(1.85,), du_du=(3.4,), chuoi=(1.3,))
_lon = [False]
def _than_cao(ten, tre): return LON[ten][0] if _lon[0] else tre
def cay_hoa(L, ten, cao, r, chan, q, ml, h, vo, rth):
    """Mai, đào ngày Tết: gốc già cong nhẹ, cành trơ mọc so le, hoa và nụ bám dọc cành, ở ngọn mới có ít lá non."""
    R = L.R; B = .045; N, cha = [V_((0, 0, 0))], [-1]; g = R.random() * 6; k_ = cao * .030; f = lambda z: V_((k_ * math.sin(z * 5 / cao + g) * min(1, z * 2), k_ * math.cos(z * 4 / cao + g) * min(1, z * 2), z)); dinh = cao * (.80 if ten == 'mai_vang' else .42)
    while N[-1].z < dinh: cha.append(len(N) - 1); N.append(f(N[-1].z + B))
    than = len(N); m = 15 if ten == 'mai_vang' else 8; ds = []; tan_ = lambda z: r * (1.12 * math.sin(PI * min(1, .13 + .84 * (z - chan) / (cao - chan))) ** .6 if z < cao else 0)
    for t in range(m):
        k = t / (m - 1); z = chan + (dinh - chan) * k; i0 = min(range(than), key=lambda i: abs(N[i].z - z)); a = t * 2.4 + R.gauss(0, .25); ng = h['nga'] * R.uniform(.75, 1.15) + (.02 if ten == 'mai_vang' else .30) * k; d = V_((math.cos(a) * math.cos(ng), math.sin(a) * math.cos(ng), math.sin(ng))); ds.append((i0, d, (r * 1.5 if ten == 'mai_vang' else min(cao - z, r * 1.75)) * R.uniform(.82, 1.08), 0))
    ds.append((than - 1, V_((.1, 0, 1)), cao - dinh, 0))
    while ds:
        i, d, l, cap = ds.pop(); n = max(2, int(l / B)); ben = R.choice((-1, 1)); x = d.orthogonal().normalized(); v = R.random() * 6
        for j in range(n):
            d = (d + V_((R.gauss(0, .10), R.gauss(0, .10), R.gauss(h['len'] * .22, .06)))).normalized(); N.append(N[i] + d * B); cha.append(i); i = len(N) - 1
            if ten == 'mai_vang' and math.hypot(N[i].x, N[i].y) > tan_(max(chan, N[i].z)) * R.uniform(.82, 1.10) or N[i].z < chan * .9: break
            if cap < 3 and j >= n * (.14, .10, .10)[cap] and R.random() < ((.54, .34, .15) if ten == 'mai_vang' else (.34, .20, .08))[cap]:
                v += 2.4; x = d.orthogonal().normalized(); e = (d * .80 + (x * math.cos(v) + d.cross(x) * math.sin(v)) * .72 + Z * h['len']).normalized(); c = l * (1 - j / n) * R.uniform(.45, .80) + .07
                if c > B * 1.6: ds.append((i, e, c, cap + 1))
    if ten == 'mai_vang': x, y, z = [sum(p[k] for p in N[than:]) / (len(N) - than) for k in range(3)]; N = [V_((p.x - x * min(1.2, p.z / z), p.y - y * min(1.2, p.z / z), p.z)) for p in N]      # tán cân quanh gốc
    N, cha, bk, sc_ = _tinh_canh(R, N, cha, cao, rth / cao); ve_canh(L, N, cha, bk, vo, THAN[ten][1]); mh, mn, mu, mc = _hoa(h['m']), _hoa(h['nh']), _hoa(h['nu']), _hoa('nu_mai'); con = {c for c in cha}; so_hoa = 0
    for i in range(than, len(N)):
        if bk[i] > .017 or N[i].z < chan: continue
        d = (N[i] - N[cha[i]]).normalized(); x = d.orthogonal().normalized(); y = d.cross(x)
        ngoai = ten == 'mai_vang' and math.hypot(N[i].x, N[i].y, (N[i].z - (chan + cao) / 2) * .9) > r * .62; rg = V_((N[i].x, N[i].y, (N[i].z - chan - (cao - chan) * .3) * .9)).normalized() * (ten == 'mai_vang')
        if R.random() < h['day'] * (1.2 if ngoai else .60 if ten == 'mai_vang' else 1):
            a = R.random() * 6.3; c = (x * math.cos(a) + y * math.sin(a) + Z * .35).normalized(); g = N[i] + c * (bk[i] + (.022 if ten == 'mai_vang' else .010))
            for j in range(R.randint(1, h['chum']) + 2 * ngoai):
                u = L.rai(c + d * .25 + rg * .8, .50 if ten == 'mai_vang' else .55); p = g + u * h['ro'] * (1.0 if j else .5); L.ong([N[i], p], [.0016, .0013], vo, 3)
                if R.random() < (.14 if ten == 'mai_vang' else .24): L.cau(p, .0060, .0085, mu, 6, 5); continue
                ro = h['ro'] * R.uniform(.84, 1.14); so_hoa += 1
                if ten == 'dao': L.hoa(p, u, ro, mh, 6, h['rong'], .30); L.hoa(p + u * .002, u, ro * .74, mh, 5, h['rong'], .95, mn)
                else: L.hoa(p, u, ro, mh, 5, h['rong'], .22, None, R.random() < .15); L.cau(p + u * ro * .20, ro * .20, ro * .15, mn, 5, 3); [L.ong([p, p + (u + L.rai(V_((0, 0, 0)), 1) * .55).normalized() * ro * .52], [.0005, .0008], mn, 3) for _ in range(3)]
        if i not in con and (ten != 'mai_vang' or R.random() < .24):
            for j in range(R.choice((2, 3, 4, 5))): e = L.rai(d * .9 + Z * .25, .42); L.la(N[i], e, e.cross(L.rai(Z, .4)).normalized(), q['l'] * R.uniform(.6, 1.25), q['l'] * q['w'], ml, .16, .5, True)
    print('HOA', ten, so_hoa, 'bông'); return L.xong(ten + ('_lon' if _lon[0] else '') + str(L.hat))
def re_phu(L, N, bk, cao, r, vo):
    """Rễ phụ của cây si: từng chùm sợi mảnh cong queo buông từ cành cái, phần lớn lơ lửng, một số bện vào thân, vài chùm nhỏ đã chạm đất."""
    R = L.R; C = [i for i in range(len(N)) if bk[i] > .045 and N[i].z > 2.0 and bk[0] * .9 < math.hypot(N[i].x, N[i].y) < r * .72]; s_ = cao / 14; vr = _than('re_si', (.21, .150, .100), .9)
    def soi(p, dai, k, dat_=False, keo=None):
        n = max(5, int(dai / .32)); P = [p]; d = V_((R.gauss(0, .10), R.gauss(0, .10), 0))
        for j in range(n): d = d * .80 + V_((R.gauss(0, .075), R.gauss(0, .075), 0)); P.append(V_((P[-1].x + d.x * dai / n, P[-1].y + d.y * dai / n, p.z - dai * (j + 1) / n)))
        L.ong(P, [k * R.uniform(.8, 1.2) * (1 + (.9 * (j / n) ** 8 if dat_ else -.75 * j / n)) for j in range(n + 1)], vr, 5 if dat_ else 3)
    for t in range(64):      # mỗi chùm 4-10 sợi quanh một điểm trên cành
        q = N[R.choice(C)]; g_ = math.hypot(q.x, q.y) < r * .34; dai = R.uniform(.22, .85) * q.z
        for _ in range(R.randint(4, 10)): p = q + V_((R.gauss(0, .16), R.gauss(0, .16), .02)); cham = g_ and R.random() < .22; soi(p, p.z if cham else min(p.z - .5, dai * R.uniform(.55, 1.2)), R.uniform(.009, .021) if cham else R.uniform(.0045, .011), cham)
    for t in range(34):      # rễ bện: bám vỏ, lượn quanh thân từ chỗ chia cành xuống đất, đôi chỗ nhập vào nhau
        a = t * 2.4 + R.gauss(0, .3); h = R.uniform(1.8, 4.2) * s_; k = R.uniform(.025, .085) * s_; xo = R.uniform(-.5, .5); w = R.random() * 6; P = []
        for j in range(12): z = h * (1 - j / 11); b = bk[min(len(bk) - 1, int(z / max(.09, min(.26, cao * .024))))] * (1.02 + .55 * math.exp(-z / .55)) + R.uniform(0, .05) * s_; e = a + xo * j / 11 + .10 * math.sin(j * 1.1 + w); P.append(V_((math.cos(e) * b, math.sin(e) * b, z - .06)))
        L.ong(P, [k * (.55 + .75 * j / 11) * R.uniform(.88, 1.12) for j in range(12)], vo, 6)
    for t in range(13): a = t * 2.4 + R.random(); k = R.uniform(.07, .15) * s_; c = V_((math.cos(a), math.sin(a), 0)); b = bk[0]; e = V_((-c.y, c.x, 0)) * R.uniform(-.35, .35); L.ong([c * b * 2.5 + e - Z * .12, c * b * 1.85 + e * .6 + Z * .05, c * b * 1.3 + e * .2 + Z * .35, c * b * .95 + Z * 1.0], [k * .5, k * .8, k, k * .6], vo, 7)      # rễ nổi quanh gốc
def than_go(ten, hat):
    vn, kh, dang, cao, r, chan, kl, q, so, ml, h, qu, mt = CAY[ten]; L = Luoi(hat); L.hat = hat; R = L.R; rth = THAN[ten][0]; gap = 1
    if _lon[0]: c0, r0, ch0 = cao, r, chan; cao, r, chan, rth = LON[ten]; gap = r * (cao - chan) / r0 / (c0 - ch0); so = int(so * gap)
    if ten == 'me_tay' and _lon[0]: so = int(so * .30); q = {**q, 'tl': q['tl'] * 1.55, 'l': q['l'] * 1.75}      # tán rất rộng: ít lá kép hơn, lá to hơn, giữ độ phủ mà nhẹ máy
    cao *= R.uniform(.96, 1.04); r *= R.uniform(.95, 1.05); mt = tuple(c_ * .62 for c_ in mt); 'vo_' + ten in K.M or K.M.update({'vo_' + ten: K.vl('vo_' + ten, mt, .9)}); vo = K.M['vo_' + ten]; vo['be_mat'] = 'vo_cay'
    if ten == 'xa_cu': vo = _vo_vay('vo_xa_cu_vay', mt)
    if dang == 'hoa': return cay_hoa(L, ten, cao, r, chan, q, _la(ml), h, vo, rth)
    N, cha, bk, sc_ = khung_canh(R, cao, r, chan, dang, 520 if ten == 'su_dai' else int(2300 * min(2.6, gap)), rth / cao, NHANH.get(ten, 1))
    if ten == 'si' and _lon[0]: re_phu(L, N, bk, cao, r, vo)
    if ten == 'su_dai': bk = [max(b, .018) for b in bk]
    ve_canh(L, N, cha, bk, vo, THAN[ten][1]); ngon = [i for i in range(1, len(N)) if sc_[i] < (9 if dang == 'tang' else 4 if dang == 'bac' else 3 if kl == 'chum' else 6) and N[i].z > chan * .75]; ml_, giua = _la(ml), V_((0, 0, chan + (cao - chan) * .35))
    dau = [i for i in ngon if sc_[i] == 0 or dang == 'tang' and R.random() < .62]; moi_ = dict(le=11, rem=12, doi=10, kep=4, ba=5, chum=1)[kl]; so = int(so * (1.9 if ten == 'si' and _lon[0] else 1) * dict(le=1.7, rem=1.5, doi=1.5, kep=1.35, ba=1.3, chum=1.25)[kl]); DC = []; lech = .35 if dang == 'du' else 0
    for t in range(max(len(dau), so // moi_)):      # nhánh con: lá mọc so le hai bên, xòe về phía có nắng
        i = dau[t] if t < len(dau) else R.choice(ngon); d = (N[i] - N[cha[i]]).normalized(); g = N[i].lerp(N[cha[i]], R.random() if t >= len(dau) else 0); ra = (N[i] - giua).normalized(); e = L.rai(d * 1.2 + ra * .15 + Z * .04, .20) if dang == 'tang' else L.rai(d + V_((ra.x, ra.y, 0)) * .5 + Z * .10, .22) if dang == 'bac' else L.rai(d * .8 + ra * .8 + Z * (.15 - lech * .4), .42) if dang != 'truc' else L.rai(d * 1.0 + V_((ra.x, ra.y, 0)) * .5 - Z * .05, .28); t_ = (R.uniform(.26, .62) if kl != 'chum' else R.uniform(.05, .45)) * min(1.5, .55 + cao * .085) * (.35 if ten == 'su_dai' else .45 if dang == 'tang' else .7 if dang == 'bac' else 1); ru = q.get('ru', .1); P = [g, g + e * t_ * .5, g + e * t_ - Z * t_ * .35 * ru] if not q.get('mem') else [g, g + e * t_ * .45 - Z * t_ * .05, g + e * t_ * .72 - Z * t_ * R.uniform(.35, .85)]
        L.ong(P, [.0062, .0045, .0022] if ten != 'su_dai' else [.020, .018, .015], vo, 3 if ten != 'su_dai' else 6); d2 = (P[2] - P[1]).normalized(); DC.append((P[2], d2))
        if kl == 'chum': la_chum(L, P[2], d2, _la('bang_do') if ten == 'bang' and R.random() < .022 else ml_, q); continue
        b = d2.cross(L.rai(Z, .3)).normalized()
        for j in range(moi_):
            k = .18 + .82 * (j + 1) / moi_; p = P[0].lerp(P[1], k * 2) if k < .5 else P[1].lerp(P[2], k * 2 - 1)
            if kl == 'rem': x = (-Z * R.uniform(.75, 1.5) + b * (1 if j % 2 else -1) * .42 + d2 * .28 + V_((R.gauss(0, .16), R.gauss(0, .16), 0))).normalized(); w_ = x.cross((b * (1 if j % 2 else -1) + Z * .4 + V_((R.gauss(0, .3), R.gauss(0, .3), 0))).normalized()).normalized(); L.la(p, x, w_, q['l'] * R.uniform(.8, 1.15), q['l'] * q['w'], ml_, .10, .5, True); continue
            if kl == 'doi': xoay = b * math.cos((j // 2) * 1.2) + Z * .55 * abs(math.sin((j // 2) * 1.2)); k_ = .15 + .85 * (j // 2 + 1) / (moi_ / 2); p = P[0].lerp(P[1], k_ * 2) if k_ < .5 else P[1].lerp(P[2], k_ * 2 - 1); x = (xoay * (1 if j % 2 else -1) + Z * .15 + d2 * .5 - Z * ru * R.uniform(.2, 1.3)).normalized(); L.la(p, x, x.cross(L.rai(Z, .18)).normalized(), q['l'] * R.uniform(.72, 1.12) * (1 if j < moi_ - 2 else .62), q['l'] * q['w'], ml_, .16, .5, True, q.get('hinh', 'tron')); continue
            if kl == 'le': x = (d2 * .75 + b * (1 if j % 2 else -1) * (.9 if j < moi_ - 1 else 0) - Z * ru * R.uniform(.3, 1.3) + V_((R.gauss(0, .18), R.gauss(0, .18), R.gauss(0, .18)))).normalized(); L.la(p, x, x.cross(L.rai(Z, .22)).normalized(), q['l'] * R.uniform(.75, 1.15), q['l'] * q['w'], ml_, .16, .5, q['l'] > .12, q.get('hinh', 'thuon'))
            else: LA_K[kl](L, p, (d2 * .5 + b * (1 if j % 2 else -1)).normalized(), ml_, q)
    if h:
        ung = [q_ for q_ in DC if (q_[0] - giua).normalized().z > (-.9 if h.get('ngang') else -.35 if h['k'] == 'ru' else .05)] or DC
        if h['ty'] > 1: ung = [(p.lerp(p - d * R.uniform(.05, .45), 1) + V_((R.gauss(0, .07), R.gauss(0, .07), 0)), d) for p, d in ung for _ in range(math.ceil(h['ty']))]
        for p, d in R.sample(ung, min(len(ung), int(len(ung) * h['ty'] / math.ceil(h['ty'])))): p = p + (Z * .13 + d * .06) * 1.5 * (ten == 'su_dai') + ((p - giua).normalized() + Z * .35) * h.get('ra', 0) * (0 if h.get('ngang') else 1) + (V_((p.x, p.y, 0)).normalized() * h['ra'] - Z * .06 if h.get('ngang') else V_()); HOA_K[h['k']](L, p, d, _hoa(h['m']), h, _hoa(h['nh']) if h.get('nh') else None)
    if qu:
        noi = [i for i in range(1, len(N)) if .5 < N[i].z < cao * .62 and (bk[i] > .045 if qu['noi'] == 'than' else .016 < bk[i] < .06 and math.hypot(N[i].x, N[i].y) > .55)] if qu['noi'] != 'dau' else [i for i in dau if math.hypot(N[i].x, N[i].y) > r * .68]; noi = noi or dau
        if ten == 'mit':      # quả mọc trên thân chính và gốc cành cái
            con = [[] for _ in N]; [con[c].append(i) for i, c in enumerate(cha) if c >= 0]; i = 0; tr = []
            while con[i] and N[i].z < cao * .52: i = max(con[i], key=lambda q_: bk[q_]); tr.append(i)
            g_ = [i for i in range(1, len(N)) if bk[i] > .055 and chan * .8 < N[i].z < cao * .55 and .15 < math.hypot(N[i].x - N[tr[-1]].x * 0, N[i].y) < 1.0 and i not in tr]; noi = [i for i in tr if 1.0 < N[i].z < chan * 1.5]; noi = noi * 2 + (R.sample(g_, min(len(g_), len(noi))) if g_ else []); DB = []
        for _ in range(qu['so']):
            i = R.choice(noi); a = R.random() * 6.28
            if ten == 'mit':
                for _ in range(60):
                    if all((N[i] + V_((math.cos(a), math.sin(a), 0)) * .3 - q_).length > .40 for q_ in DB): break
                    i = R.choice(noi); a = R.random() * 6.28
                DB.append(N[i] + V_((math.cos(a), math.sin(a), 0)) * .3)
            p = N[i] - Z * bk[i] if qu['noi'] == 'canh' else N[i] + V_((math.cos(a), math.sin(a), 0)) * (bk[i] + (qu['r'] if qu['noi'] == 'than' else .03)); p = p + V_((N[i].x, N[i].y, 0)).normalized() * (.22 if qu['noi'] == 'dau' else 0); c = p - Z * qu['cuong']; L.ong(*(([N[i] + (p - N[i]) * .55 + Z * .02, N[i] + (p - N[i]) * .82 + Z * .035, p + Z * -.03, c - Z * .01], [.020, .016, .013, .015], _than('cuong_mit', (.20, .21, .07), .55), 6) if ten == 'mit' else ([N[i], p, c], [.005, .004, .0032] if qu['r'] < .1 else [.011, .010, .009], vo, 5))); DA = []
            for j in range(qu['n']):      # quả trong chùm chạm nhau chứ không lún vào nhau
                s = R.uniform(.84, 1.10) if ten != 'mit' else R.uniform(.62, 1.18); ro, ho = qu['r'] * s * (1 if ten != 'mit' else R.uniform(.86, 1.10)), qu['h'] * s; tam = c - Z * ho
                for lan in range(40):
                    g = tam if not DA else tam + V_((R.gauss(0, 1), R.gauss(0, 1), R.gauss(-.5, 1))).normalized() * (ro + ho) * (1.0 + .06 * lan) * R.uniform(.9, 1.1)
                    if all(math.hypot(math.hypot(g.x - a.x, g.y - a.y) / (ro + b_), (g.z - a.z) / (ho + h_)) > .99 for a, b_, h_ in DA): break
                else: continue
                DA.append((g, ro, ho)); lon = qu['r'] > .03; mq = _qua(qu['m']); L.cau(g, ro, ho, mq, 20 if lon else 8, 14 if lon else 6, 0); j and L.ong([c + (g - c) * .0, g + Z * ho * .9], [.0028, .0028] if ro < .1 else [.008, .008], vo, 4)
                if qu.get('gai'): ng, dg, bg, mm = qu['gai']; L.gai_qua(g, ro, ho, mq, ng, dg * ro, bg * ro, mm)
    if ten == 'cao_su':      # miệng cạo mủ xoắn chếch 30 độ, máng và chén hứng
        o = len(L.v); f = lambda a, dz, r_: V_((math.cos(a) * r_, math.sin(a) * r_, 1.25 - .15 * a * .58 + dz)); P = [f(a, 0, bk[8] * 1.06) for a in [-1.5 + .25 * i for i in range(13)]]; L.ong(P, [.012] * 13, _than('mieng', (.50, .30, .15), .5), 5); q = P[-1]; L.cau(q + V_((0, 0, -.16)) + V_((q.x, q.y, 0)).normalized() * .05, .055, .04, _than('chen', (.75, .72, .66), .4), 12, 6)
    return L.xong(ten + ('_lon' if _lon[0] else '') + str(hat))
# ---- họ cau dừa, chuối, tre
def tau_chet(L, g, a, ng, t, ru, n, ll, lw, v, m, ms, tr=.12):
    """Tàu lá cau dừa: sống lá cong, n cặp lá chét. ng độ ngẩng, ru độ rủ, v góc chữ V của chét."""
    c = V_((math.cos(a), math.sin(a), 0)); f = lambda k: g + c * t * (k * math.cos(ng) + ru * .18 * k * k) + Z * t * (k * math.sin(ng) - ru * k * k); P = [f(i / 10) for i in range(11)]; L.ong(P, [.022 * t / 3 * (1.15 - i / 10) + .002 for i in range(11)], ms, 4)
    for j in range(n):
        k = tr + (1 - tr) * (j + .5) / n; p = f(k); e = (f(min(1, k + .02)) - f(k - .02)).normalized(); b = e.cross(Z).normalized(); u = b.cross(e); dl = ll * math.sin(PI * min(1, .18 + .74 * k)) ** .6
        for s in (-1, 1): d = (b * s * math.cos(v) + u * math.sin(v) + e * (.35 + .5 * k) + V_((0, 0, L.R.gauss(-.05, .07)))).normalized(); w_ = d.cross(u).normalized(); q = p + d * dl * .55; h = (d + V_((0, 0, -.55 - .5 * L.R.random()))).normalized(); o = len(L.v); z = L.vl(m); L.v += [tuple(p), tuple(q + w_ * lw), tuple(q - Z * lw * .5), tuple(q - w_ * lw), tuple(q + h * dl * .5)]; L.f += [(o, o + 1, o + 2), (o, o + 2, o + 3), (o + 1, o + 4, o + 2), (o + 2, o + 4, o + 3)]; L.i += [z] * 4
def cot_than(L, cao, r0, r1, m, cong=0, phinh=0, vong=True):
    a = L.R.random() * 6.28; n = max(14, int(cao / .11)); f = lambda k: V_((math.cos(a) * cong * (k ** 1.6), math.sin(a) * cong * (k ** 1.6), cao * k)); P = [f(i / n) for i in range(n + 1)]; B = [(r0 + (r1 - r0) * i / n) * (1 + .5 * math.exp(-i * cao / n / .25) * (1 if r0 > .08 else .3) + phinh * math.exp(-((i / n - .45) / .25) ** 2) + (.045 if vong and i % 2 else 0)) for i in range(n + 1)]; L.ong(P, B, m, 12); return P[-1]
def bap_chuoi(L, p, cd, R_=.060, dai=.29):
    """Bắp chuối treo tại p: mo tía sẫm phủ phấn ốp xoắn chồng nhau, mũi nhọn; hai mo ngoài vểnh lên lộ hàng hoa đực vàng kem."""
    ngoai, trong, hoa = _than('mo_ngoai', (.085, .016, .034), .58), _than('mo_trong', (.36, .035, .045), .5), _than('hoa_chuoi', (.74, .58, .22), .55); r = lambda v: R_ * max(0, math.sin(PI * min(1, .06 + .94 * v ** .66))) ** .82
    def mo(goc, phinh, v1, rong, venh, m, day=.0016):
        n, w = 14, 9; o = len(L.v); z = L.vl(m); luoi = []
        for i in range(n + 1):
            v = v1 * i / n; be = rong * (math.sin(PI * (.20 + .80 * (i / n)) ) ** .55 if i < n else .02); rr = r(min(.985, v)) * phinh + .0015
            for j in range(w + 1):
                a = goc + be * (j / w - .5); q = V_((math.cos(a) * rr, math.sin(a) * rr, -v * dai))
                if venh: c = V_((math.cos(goc), math.sin(goc), 0)); k = i / n; ng = venh * k ** .8; d = q - V_((0, 0, 0)); h = -d.z; ra = d.dot(c); ngang = d - c * ra - V_((0, 0, d.z)); q = ngang * (1 - .25 * k) + c * (R_ * .35 + (ra - R_ * .35) * math.cos(ng) + h * math.sin(ng)) + Z * (-h * math.cos(ng) + .10 * R_ * math.sin(ng))
                luoi.append(q)
        L.v += [tuple(p + q) for q in luoi]
        for i in range(n):
            for j in range(w): a = o + i * (w + 1) + j; L.f.append((a, a + 1, a + w + 2, a + w + 1)); L.i.append(z)
    L.ong([p + Z * .03, p - Z * .02], [.016, .020], cd, 9)
    for i in range(11): mo(i * 2.4, .90 + .016 * i, 1 - .035 * max(0, i - 4), 2.5, 0, ngoai)
    for g, ve in ((-1.75, .62), (.35, .20)):      # mo vểnh: phiến trứng khum, bật từ cổ bắp ra ngoài rồi cuộn mũi lên
        c = V_((math.cos(g), math.sin(g), 0)); b = V_((-c.y, c.x, 0)); q = p + c * R_ * .30 + Z * .004; n, w = 14, 8; H = []
        for k in range(n + 1):
            t = k / n; an = -.50 + ve * min(1, t * 2.2) + .95 * t * t; d = c * math.cos(an) + Z * math.sin(an); u = d.cross(b); rg = R_ * .98 * max(.03, math.sin(PI * (.20 + .79 * t))) ** .62; H.append([(q + b * rg * x + u * rg * .55 * (x * x) * (-1), u) for x in [-1 + 2 * v / w for v in range(w + 1)]]); q = q + d * .185 / n
        for lech, vl_ in ((0, ngoai), (.0022, trong)):
            o = len(L.v); z = L.vl(vl_); L.v += [tuple(x - u * lech) for h_ in H for x, u in h_]
            for a_ in range(n):
                for v in range(w): a = o + a_ * (w + 1) + v; L.f.append((a, a + 1, a + w + 2, a + w + 1)); L.i.append(z)
        for h in (0, 1):
            for k in range(8): t = (k - 3.5) / 3.5; a_ = g + t * .85; e = V_((math.cos(a_), math.sin(a_), 0)); zq = .016 + .012 * h; q = p + e * r(zq / dai) * .93 - Z * zq; l = R.uniform(.85, 1.1) if (R := L.R) else 1; L.ong([q, q + e * .009 * l - Z * .010, q + e * .013 * l - Z * .026 * l], [.0030, .0040, .0022], hoa, 6)
def la_chuoi(L, p, a, ng, t, w, ru, m, ms, cuong=.35, rach=.35, phang=None):
    """Lá chuối: gân giữa to, phiến rách thành dải, mép rủ."""
    c = V_((math.cos(a), math.sin(a), 0)); f = lambda k: p + c * t * (k * math.cos(ng) + ru * .25 * k * k) + Z * t * (k * math.sin(ng) - ru * k * k); P = [f(i / 9) for i in range(10)]; L.ong(P, [.028 * (1.1 - i / 9) + .004 for i in range(10)], ms, 5); z = L.vl(m); n = 26; k0 = cuong
    for s in (-1, 1):
        lun, j = 0.0, 0
        while j < n:
            dem = L.R.randint(1, 4) if L.R.random() < rach else L.R.randint(3, 7); dem = min(dem, n - j); nga = L.R.uniform(-.55, .02); o = len(L.v)
            for i in range(dem + 1):
                k = k0 + (1 - k0) * min(1, (j + i * .97) / n); g = f(k); e = (f(min(1, k + .02)) - f(k - .02)).normalized(); b = (phang or e.cross(Z)).normalized(); u = b.cross(e) * (1 if phang is None else 1); h = w * math.sin(PI * min(.985, .10 + .87 * (k - k0) / (1 - k0))) ** .55; d1 = (b * s + u * .38 + e * .18).normalized(); d2 = (b * s + Z * nga + e * .22).normalized(); q = g + d1 * h * .5; L.v += [tuple(g), tuple(q), tuple(q + d2 * h * .52)]
            for i in range(dem): x = o + 3 * i; L.f += [(x, x + 3, x + 4, x + 1), (x + 1, x + 4, x + 5, x + 2)]; L.i += [z, z]
            j += dem
def ho_cau(ten, hat):
    L = Luoi(hat); R = L.R; xam, xanh, lucf = _than('cau', (.25, .225, .19)), _than('be', (.16, .30, .08), .45), _la('dua')
    if ten == 'dua':
        g = cot_than(L, _than_cao('dua', 6.4) + R.random(), .15, .105, xam, R.uniform(.5, 1.3)); t_ = 5.3 if _lon[0] else 4.3; [tau_chet(L, g + Z * .1, i * 2.4, 1.40 - 1.50 * (i / 28) ** .9, t_ * R.uniform(.92, 1.10), R.uniform(.50, .66) - .20 * i / 28, 92, .86, .024, -.12 - .25 * R.random(), lucf, xanh, .15) for i in range(28)]
        for i in range(5):      # năm buồng quả ở nách lá, quả non trên quả già dưới, treo quanh ngọn thân
            a = i * 2.513 + R.gauss(0, .15); c = V_((math.cos(a), math.sin(a), 0)); h = .02 + .10 * (i % 3); q = g + c * .62 - Z * (.30 + h); L.ong([g + c * .08 + Z * .12, g + c * .38 + Z * .04 - Z * h, q, q + c * .05 - Z * .42], [.030, .024, .018, .009], _than('buong_dua', (.40, .36, .10), .6), 5); DA = []; mq = _qua('dua') if i % 3 else _than('dua_vang_xanh', (.42, .44, .07), .42)
            for j in range(8):
                for lan in range(40):
                    b = j * 2.4 + R.random(); p = q + V_((math.cos(b) * .16, math.sin(b) * .16, -.10 - .060 * j)) * (1 + .03 * lan)
                    if all(math.hypot(math.hypot(p.x - o_.x, p.y - o_.y) / .20, (p.z - o_.z) / .25) > .95 for o_ in DA): break
                DA.append(p); s_ = R.uniform(.88, 1.06); L.cau(p, .110 * s_, .142 * s_, mq, 9, 7)
    elif ten == 'cau': g = cot_than(L, _than_cao('cau', 6.0), .066, .052, xam); L.ong([g, g + Z * .75], [.062, .045], xanh, 10); g += Z * .75; [tau_chet(L, g, i * 2.4, 1.32 - 1.15 * i / 12, 1.75, .40, 34, .55, .040, .38, lucf, xanh, .10) for i in range(12)]; [L.cau(g + V_((math.cos(i) * .10 * R.uniform(.7, 1.6), math.sin(i) * .10 * R.uniform(.7, 1.6), -.80 - .25 * R.random())), .019, .026, _qua('cau'), 6, 4) for i in range(70)]
    elif ten == 'cau_vua': g = cot_than(L, _than_cao('cau_vua', 7.0), .23, .15, _than('vua', (.38, .36, .325)), 0, .22); L.ong([g, g + Z * .7, g + Z * 1.25], [.16, .15, .09], xanh, 12); g += Z * 1.25; [tau_chet(L, g, i * 2.4, 1.30 - 1.45 * i / 18, 2.9, .45, 96, .60, .022, (-.45, .0, .45)[i % 3], lucf, xanh, .08) for i in range(18)]
    elif ten == 'cau_vang':
        for q in range(14): a, r = q * 2.4, .13 * math.sqrt(q); h = R.uniform(.5, 2.1); L.ong([V_((r * math.cos(a), r * math.sin(a), 0)), V_((r * 1.7 * math.cos(a), r * 1.7 * math.sin(a), h))], [.028, .022], _than('vang', (.46, .42, .08), .4), 7); g = V_((r * 1.7 * math.cos(a), r * 1.7 * math.sin(a), h)); [tau_chet(L, g, a + i * 2.4, 1.36 - .15 * i, 1.75 * R.uniform(.85, 1.1), .46, 40, .42, .017, .38, _la('cau_vang'), _than('vang', (.46, .42, .08), .4), .20) for i in range(7)]
    elif ten == 'cau_kieng':      # cau trắng, cau Manila: thân xám nhẵn, tàu lá cong vòng, buồng quả đỏ
        g = cot_than(L, _than_cao('cau_kieng', 3.6), .105, .070, _than('vua', (.38, .36, .325)), .15); L.ong([g, g + Z * .55], [.080, .055], xanh, 10); g += Z * .55; [tau_chet(L, g, i * 2.4, 1.25 - 1.0 * i / 12, 1.65, .62, 40, .48, .024, .42, lucf, xanh, .12) for i in range(12)]
        for i in range(150): a = i * 2.4; b_ = i % 3 * 2.1; L.cau(g + V_((math.cos(b_) * .24 + math.cos(a) * .10 * R.random(), math.sin(b_) * .24 + math.sin(a) * .10 * R.random(), -.62 - .34 * R.random())), .0135, .017, _qua('cau_do'), 6, 4)
    elif ten == 'dua_kieng':      # dừa lùn trồng cảnh, buồng trái sát thân
        g = cot_than(L, 1.7, .17, .13, xam, .2); [tau_chet(L, g + Z * .1, i * 2.4, 1.32 - 1.45 * i / 21, 2.7 * R.uniform(.88, 1.08), R.uniform(.38, .52), 54, .52, .018, .10, _la('cau_vang') if i % 4 == 0 else lucf, _than('vang', (.46, .42, .08), .4), .18) for i in range(21)]
        for i in range(16): a = i * 2.4; L.cau(g + V_((math.cos(a) * .22, math.sin(a) * .22, -.10 - .22 * R.random())), .090, .112, _than('dua_vang', (.60, .40, .06), .45), 10, 8)
    elif ten == 'dua_nuoc':      # không có thân nổi, tàu lá dựng đứng từ gốc dưới bùn, buồng trái tròn nâu
        for i in range(20): a = i * 2.4; r_ = .10 * math.sqrt(i); p = V_((math.cos(a) * r_, math.sin(a) * r_, 0)); L.ong([p - Z * .2, p + Z * .30 + V_((p.x, p.y, 0)) * .15], [.075, .045], _than('be_nuoc', (.27, .22, .10), .55), 7); tau_chet(L, p + Z * .25, a, 1.50 - .34 * math.sqrt(i / 20) - .10 * R.random(), R.uniform(3.6, 5.4), .20, 58, .74, .026, .12, lucf, _than('be_nuoc', (.27, .22, .10), .55), .20)
        for a in (.4, 2.9): c = V_((math.cos(a) * .52, math.sin(a) * .52, .62)); L.ong([V_((c.x * .3, c.y * .3, 0)), c], [.024, .018], xanh, 6); [L.la(c + d * .06, d, d.cross(L.rai(Z, .3)).normalized(), .105, .030, _than('trai_nuoc', (.20, .105, .045), .5), 0, .45, True) for d in [V_((math.cos(k * 2.4) * math.sqrt(1 - (1 - 2 * (k + .5) / 74) ** 2), math.sin(k * 2.4) * math.sqrt(1 - (1 - 2 * (k + .5) / 74) ** 2), 1 - 2 * (k + .5) / 74)) for k in range(74)]]; L.cau(c, .105, .105, _than('trai_nuoc', (.20, .105, .045), .5), 12, 8)
    elif ten == 'thot_not':
        g = cot_than(L, _than_cao('thot_not', 7.6), .21, .15, _than('not', (.055, .048, .042)), 0); m = _la('thot')
        def quat(c, l_, R_, m_, xo, gap_, cu):      # lá quạt cứng, nửa trong liền phiến xếp nếp, nửa ngoài chẻ thùy nhọn
            p = g + c * l_; L.ong([g + c * .06, g + c * l_ * .5 + Z * .05 * l_, p], [.036, .022, .017], cu, 4); b = c.cross(Z if abs(c.z) < .95 else V_((1, 0, 0))).normalized(); u = b.cross(c); b, u = b * math.cos(xo) + u * math.sin(xo), u * math.cos(xo) - b * math.sin(xo); n = 34; z_ = L.vl(m_); f = lambda w, k, h: tuple(p + ((c * math.cos(w) + b * math.sin(w)) * (1 - .12 * abs(w)) + u * (gap_ * abs(math.sin(w * .5)) + h)) * R_ * k)
            for j in range(n):      # mỗi thùy một nếp gập chữ V
                w = ((j + .5) / n - .5) * 4.6; v = 2.3 / n * .98; k = R.uniform(.40, .50); o = len(L.v); L.v += [tuple(p), f(w - v, k, 0), f(w, k, .085), f(w + v, k, 0), f(w + R.gauss(0, .025), R.uniform(.88, 1.08), R.gauss(-.02, .05))]; L.f += [(o, o + 1, o + 2), (o, o + 2, o + 3), (o + 1, o + 4, o + 2), (o + 2, o + 4, o + 3)]; L.i += [z_] * 4
        S_ = 1 if _lon[0] else .80; vc = _than('cuong_not', (.30, .33, .13), .5)
        for i in range(44): a = i * 2.39996 + R.gauss(0, .10); ng = math.asin(max(-1, min(1, 0.98 - 1.42 * i / 43 + R.gauss(0, .03)))); quat(V_((math.cos(a) * math.cos(ng), math.sin(a) * math.cos(ng), math.sin(ng))), R.uniform(.95, 1.45) * S_, R.uniform(1.15, 1.40) * S_, m, R.gauss(0, .55), R.uniform(.10, .30), vc)
        for i in range(4): a = i * 2.4 + .5; ng = -R.uniform(.95, 1.30); quat(V_((math.cos(a) * math.cos(ng), math.sin(a) * math.cos(ng), math.sin(ng))), R.uniform(1.25, 1.65) * S_, R.uniform(1.0, 1.25) * S_, _la('kho'), R.gauss(0, .3), .85, _than('cuong_kho', (.20, .14, .08), .8))
    elif ten == 'chuoi':
        for q, (x, y, h) in enumerate(((0, 0, 2.1 * _than_cao('chuoi', 1)), (.62, .25, 1.5 * _than_cao('chuoi', 1)), (-.35, .55, .9))):
            g = V_((x, y, 0)); L.ong([g, g + Z * h * .5, g + Z * h], [.085 * h / 2 + .03, .072 * h / 2 + .02, .045], _than('chuoi', (.20, .25, .075), .5), 11); g += Z * h; [la_chuoi(L, g, q + i * 2.4, 1.40 - 1.05 * i / 9, 2.0 * (.55 + .45 * h / 2.1) * R.uniform(.88, 1.06), .27, R.uniform(.25, .48), _la('chuoi'), _than('gan', (.38, .48, .16), .4), .20) for i in range(9)]
            if q == 0:
                o_ = V_((.30, -.95, 0)); cd = _than('cuong_buong', (.22, .30, .09), .5); P = [g - Z * .25, g + o_ * .10 + Z * .10, g + o_ * .30 + Z * .10, g + o_ * .44 - Z * .12, g + o_ * .48 - Z * .45, g + o_ * .49 - Z * .85, g + o_ * .49 - Z * 1.18]; L.ong(P, [.036, .036, .034, .031, .026, .020, .015], cd, 9)
                for n_ in range(8):      # tám nải xếp tầng, trái cong ngược lên trời, nải dưới nhỏ dần
                    tz = -.17 - .085 * n_; go_ = g + o_ * (.455 + .035 * n_ / 7) + Z * tz; co_ = 1.08 - .055 * n_; huong = n_ * 2.2
                    for hang in (0, 1):
                        for f_ in range(9): a = huong + (f_ - 4) * .40 + hang * .2; c = V_((math.cos(a), math.sin(a), 0)); b = go_ + c * .024 - Z * hang * .022; l = .175 * co_ * R.uniform(.92, 1.06); T = [b, b + c * l * .22 - Z * l * .02, b + c * l * .52 + Z * l * .12, b + c * l * .72 + Z * l * .42, b + c * l * .76 + Z * l * .72, b + c * l * .75 + Z * l * .84]; L.ong(T, [.0065, .0125 * co_, .0185 * co_, .0180 * co_, .0105 * co_, .0035], _qua('chuoi'), 7)
                bap_chuoi(L, P[-1] + Z * .02, cd)
    elif ten == 're_quat':
        g = cot_than(L, 2.6, .14, .12, xam); n = 21
        for i in range(n): w = (i / (n - 1) - .5) * 2.75; c = V_((math.sin(w), 0, math.cos(w))); p = g + c * (1.35 + .25 * (1 - abs(w))) + V_((0, .03 * (-1) ** i, 0)); L.ong([g - Z * .45 * abs(math.cos(w)) + V_((math.sin(w) * .10, 0, 0)), g + c * .5, p], [.055, .034, .022], _than('gan', (.38, .48, .16), .4), 6); a = 0 if w > 0 else PI; la_chuoi(L, p, a, PI / 2 - abs(w), 1.80, .30, .10 + .10 * abs(w), _la('chuoi'), _than('gan', (.38, .48, .16), .4), .06, .55, V_((math.cos(w) * .85 * (1 if i % 2 else -1), .55, -math.sin(w) * .85 * (1 if i % 2 else -1))).normalized())
    elif ten == 'tre':
        vt, mt = _than('tre', (.27, .36, .08), .35), _la('tre')
        for q in range(50):
            a = q * 2.4 + R.gauss(0, .2); r = .125 * math.sqrt(q) * R.uniform(.75, 1.2); t_ = R.uniform(6.4, 8.2) * _than_cao('tre', 1.0) * (1.12 - .27 * (q / 50)); c = V_((math.cos(a), math.sin(a), 0)); trg = max(0, 1 - q / 36); c = (c + V_((R.gauss(0, .35 + trg), R.gauss(0, .35 + trg), 0))).normalized(); n = 40; k0 = R.uniform(.50, .66) + .08 * trg; th0 = R.uniform(.02, .07) + .05 * math.sqrt(q / 50) - .03 * trg; cg = R.uniform(.45, .95) if q < 14 else R.uniform(1.25, 2.45) - .95 * trg; th0 = th0 * .4 if q < 14 else th0; P = [V_((math.cos(a) * r, math.sin(a) * r, 0))]
            for i in range(n): k = (i + .5) / n; th_ = th0 + .10 * k + cg * max(0, (k - k0) / (1 - k0)) ** 1.55; P.append(P[-1] + (c * math.sin(th_) + Z * math.cos(th_)) * t_ / n)      # một phần ba ngọn cong dần rồi rủ
            f = lambda k: P[min(n - 1, int(k * n))].lerp(P[min(n - 1, int(k * n)) + 1], k * n - min(n - 1, int(k * n))); bk_ = .036 if not _lon[0] else .044; L.ong(P, [bk_ * (1 - .88 * (i / n) ** 1.3) * (1.12 if i % 2 else 1) for i in range(n + 1)], vt, 6)
            for j in range(34):
                k = .30 + .70 * ((j + R.random()) / 34) ** .85; p = f(k); e = L.rai(c * .35 + Z * .05, .75); t = R.uniform(.5, 1.15) * (1.10 - .35 * k) * (1.25 if _lon[0] else 1); L.ong([p, p + e * t * .55, p + e * t - Z * t * .45], [.0055, .0035, .002], vt, 3)
                for i in range(19): s = R.random() ** .7; g = p + e * t * s - Z * t * .45 * s * s; d = L.rai(e * .6 - Z * .75, .38); L.la(g, d, d.cross(L.rai(Z, .4)).normalized(), R.uniform(.19, .31), .021, mt, .2, .35)
    elif ten == 'du_du':
        g = cot_than(L, _than_cao('du_du', 2.5), .085, .055, _than('du', (.42, .40, .30), .7)); m = _la('chuoi'); x = _than('gan', (.38, .48, .16), .4)
        for i in range(17):
            a = i * 2.4; ng = 1.25 - 1.45 * i / 17; c = V_((math.cos(a) * math.cos(ng), math.sin(a) * math.cos(ng), math.sin(ng))); p = g - Z * .22 * i / 17 + c * R.uniform(.55, .72); L.ong([g - Z * .22 * i / 17, p], [.013, .008], x, 5); u = (Z * .8 + c * .5).normalized(); e0 = (c - u * c.dot(u)).normalized(); b0 = u.cross(e0)
            for j in range(9):
                w = (j - 4) * .66; d = (e0 * math.cos(w) + b0 * math.sin(w) - u * .16).normalized(); b = u.cross(d).normalized(); t = .34 * (1 - .055 * abs(j - 4)); L.la(p, d, b, t, t * .15, m, .22, .5, True)
                for s in (-1, 1):
                    for k in (.45, .68): e = (d + b * s * .95).normalized(); L.la(p + d * t * k * .85, e, u.cross(e).normalized(), t * .42 * (1.2 - k * .7), t * .062, m, .14, .4)
        for i in range(17): a = i * 2.4; L.cau(g + V_((math.cos(a) * .125, math.sin(a) * .125, -.30 - .040 * i)), .052 + .002 * i, .088 + .003 * i, _qua('du_du'), 9, 8)
    return L.xong(ten + ('_lon' if _lon[0] else '') + str(hat))
# ---- cây bụi, cây trong nhà, sen
def sen_hong(L, p, no):
    """Sen hồng Việt Nam: khoảng 20 cánh khum hình thìa, đầu cánh hồng đậm, gốc cánh trắng, gương sen vàng, nhị vàng. no 0 nở, 1 búp."""
    m = _sen_mat(); z_ = L.vl(m); u = L.rai(Z, .10); x0 = u.orthogonal().normalized(); y0 = u.cross(x0); R = L.R
    for i in range(20):
        lop = i / 19; w = i * 2.4; c = x0 * math.cos(w) + y0 * math.sin(w); b = u.cross(c); mo = (1.52 - .92 * lop) * (1 - no * .60) * R.uniform(.92, 1.08); t = .128 * (1 - .26 * lop); rg = .034 * (1 - .12 * lop); o = len(L.v); nn = 7
        for k in range(nn + 1):
            q = k / nn; a = mo * (1.12 - .42 * q) * (1 - no * .97 * q ** 1.4); s_ = t * q; g = p + (c * math.sin(a) + u * math.cos(a)) * s_ + c * .010; h = rg * (math.sin(PI * min(1, q * .90 + .06)) ** .75 if k < nn else .04); vao = (u * math.sin(a) - c * math.cos(a)).normalized()
            for s in (-1, -.5, 0, .5, 1): L.v.append(tuple(g + b * h * s + vao * h * .55 * s * s))
        for k in range(nn): L.f += [(o + 5 * k + j, o + 5 * k + j + 1, o + 5 * k + j + 6, o + 5 * k + j + 5) for j in range(4)]; L.i += [z_] * 4
        L.goc += [(o, len(L.v), p, t)]
    if no < .9: L.ong([p + u * .004, p + u * .022, p + u * .030], [.010, .019, .0195], _hoa('guong'), 14); L.cau(p + u * .029, .019, .003, _hoa('guong'), 14, 4); [L.la(p + u * .006, (u * .9 + (x0 * math.cos(j * 2.4) + y0 * math.sin(j * 2.4)) * R.uniform(.5, .9)).normalized(), u.cross(x0 * math.cos(j * 2.4) + y0 * math.sin(j * 2.4)).normalized(), .032, .0012, _hoa('nhuy'), -.3, .6) for j in range(70)]
def la_sen(L, p, q, tang_):
    """Lá sen: phiến tròn mỏng, tâm lõm, mép lượn sóng và rủ nhẹ, 21 gân tỏa từ tâm, chẻ đôi gần mép."""
    R = L.R; z_ = L.vl(_la_sen_mat()); G = 21; n = G * 6; vg = (0, .10, .24, .42, .60, .77, .90, 1.0); g = R.random() * 6.283; o = len(L.v); f1, f2, f3 = [R.random() * 6.283 for _ in range(3)]; ngh = R.uniform(.04, .22) * (tang_ > 0); hg = R.random() * 6.283; lom = (.0, R.uniform(.20, .34), R.uniform(.16, .30))[tang_]; ru = (.0, R.uniform(.02, .12), R.uniform(.10, .26))[tang_]; song = (.006, .055, .070)[tang_]; gan = []
    L.v.append(tuple(p)); gan.append(1.0)
    for k in vg[1:]:
        for j in range(n):
            a = g + 2 * PI * j / n; m = j % 6; w = min(m, 6 - m) / 3; tach = max(0, (k - .55) / .45); la_gan = max(max(0, 1 - w * 3.2) * (1 - tach * .4), max(0, 1 - abs(w - .34 * (1 if tach else 9)) * 4) * tach * .75)      # gân chính chẻ hai nhánh
            r = q * k * (1 + .018 * math.sin(3 * a + f1) + .010 * math.sin(7 * a + f2)); h = q * (lom * k ** 1.5 * (1 - .15 * k) - ru * k ** 5 * (1 + .8 * math.sin(2 * a + f3)) + song * k ** 3 * (math.sin(5 * a + f1) + .6 * math.sin(8 * a + f2))) + math.sin(ngh) * r * math.cos(a - hg) - q * .010 * la_gan * k * (tang_ > 0)
            L.v.append((p.x + r * math.cos(a), p.y + r * math.sin(a), max(p.z + h, .004 + .002 * k))); gan.append(la_gan * (1 - .35 * k))
    v = lambda k, j: o + 1 + (k - 1) * n + j % n
    L.f += [(o, v(1, j), v(1, j + 1)) for j in range(n)]; L.i += [z_] * n
    for k in range(1, len(vg) - 1): L.f += [(v(k, j), v(k + 1, j), v(k + 1, j + 1), v(k, j + 1)) for j in range(n)]; L.i += [z_] * n
    L.gan.append((o, gan))
def _la_sen_mat(ten='la_sen_vn', c0=(.070, .185, .085), c1=(.20, .32, .14)):
    if ten in K.LA: return K.LA[ten]
    m = K.vl(ten, (.07, .18, .08), .5); N, J = m.node_tree.nodes, m.node_tree.links.new; a, r = N.new('ShaderNodeAttribute'), N.new('ShaderNodeValToRGB'); a.attribute_name = 'gan'; e = r.color_ramp.elements; e[0].color = (*c0, 1); e[1].color = (*c1, 1); e[0].position = .50; e[1].position = 1.0; J(a.outputs['Fac'], r.inputs[0]); J(r.outputs[0], N['Principled BSDF'].inputs['Base Color']); K.LA[ten] = m; return m
def _sen_mat():
    """Màu cánh theo khoảng cách tới gốc cánh, ghi trong thuộc tính 'dau_canh'."""
    if 'hoa_v_sen_vn' in K.LA: return K.LA['hoa_v_sen_vn']
    m = K.vl('hoa_v_sen_vn', (.9, .5, .6), .5); N, J = m.node_tree.nodes, m.node_tree.links.new; a, r = N.new('ShaderNodeAttribute'), N.new('ShaderNodeValToRGB'); a.attribute_name = 'dau_canh'; e = r.color_ramp.elements; e[0].color = (.92, .84, .74, 1); e[1].color = (.80, .10, .28, 1); e.new(.45).color = (.88, .42, .53, 1); J(a.outputs['Fac'], r.inputs[0]); J(r.outputs[0], N['Principled BSDF'].inputs['Base Color']); K.LA['hoa_v_sen_vn'] = m; return m
def bui(ten, hat):
    L = Luoi(hat); R = L.R; go = _than('bui', (.22, .17, .11))
    def than_bui(n, h, r, l, w, m, moi_, xoe=.6, hoa=None, tron=False):
        """Bụi thật: nhiều thân từ gốc, lá mọc so le dọc thân, hoa ở đầu cành."""
        D = []
        for i in range(n):
            a = i * 2.4 + R.random(); k = math.sqrt((i + .5) / n); hh = h * (math.sqrt(max(.10, 1 - (k * .94) ** 2)) if tron else R.uniform(.7, 1)); c = V_((math.cos(a), math.sin(a), 0)); P = [c * r * .28 * k, c * r * (.28 + .42 * xoe) * k + Z * hh * .5, c * r * k + Z * hh]; L.ong(P, [.0055, .004, .0025], go, 3)
            for j in range(moi_): t = 1 - R.random() ** 1.7 * .86; p = P[0].lerp(P[1], t * 2) if t < .5 else P[1].lerp(P[2], t * 2 - 1); e = L.rai(c * .7 + Z * .45, .55); L.la(p, e, e.cross(L.rai(Z, .4)).normalized(), l * R.uniform(.7, 1.15), l * w, m, .16, .5, l > .03, 'tron')
            D.append((P[2], (P[2] - P[1]).normalized()))
        for p, d in D:
            if hoa and R.random() < hoa[0]: hoa[1](p, d)
    if ten == 'trang': than_bui(70, .62, .42, .062, .25, _la('nha'), 26, .7, (.42, lambda p, d: [L.hoa(p + c * .032 + d * .02, c, .0125, _hoa('trang'), 4, .38, .1) for c in [L.rai(d * 1.1, .55) for _ in range(20)]]), True)
    elif ten == 'dam_but':
        def bong(p, d):
            """Hoa năm cánh rộng cong mượt, ngửa ra ngoài; trụ nhị đỏ vươn quá cánh, nửa trên đính nhị vàng, đỉnh xòe năm đầu nhụy đỏ."""
            u = L.rai(V_((p.x, p.y, 0)).normalized() * 1.0 + Z * .22, .28); g = p + u * .035; L.ong([p, g], [.0028, .0050], go, 4); x = u.orthogonal().normalized(); y = u.cross(x); g0 = R.random() * 6; z_ = L.vl(_hoa('but')); t_ = .078 * R.uniform(.92, 1.08); n, w = 6, 4
            for j in range(5):
                a = g0 + j * 2 * PI / 5; c = x * math.cos(a) + y * math.sin(a); b = u.cross(c); o = len(L.v); f_ = R.random() * 6
                for k in range(n + 1):
                    q = k / n; ra = t_ * (.06 + .94 * q); cao_ = t_ * (.62 * q - .52 * q * q); h = t_ * .54 * math.sin(PI * min(1, .10 + .72 * q ** .85)) ** 1.1 * (1 if k < n else .80)
                    for v in range(w + 1): s = v / w * 2 - 1; L.v.append(tuple(g + c * (ra - t_ * .10 * s * s * q) + b * (h * s + t_ * .06 * q) + u * (cao_ + t_ * .10 * s * q + t_ * .035 * q * q * math.sin(4 * s + f_))))
                L.f += [(o + k * (w + 1) + v, o + k * (w + 1) + v + 1, o + (k + 1) * (w + 1) + v + 1, o + (k + 1) * (w + 1) + v) for k in range(n) for v in range(w)]; L.i += [z_] * (n * w)
            T = lambda k: g + u * .112 * k - Z * .014 * k * k; L.ong([T(k / 5) for k in range(6)], [.0030, .0028, .0025, .0022, .0019, .0014], _hoa('but'), 5)
            for k in range(20): a = k * 2.4; e = x * math.cos(a) + y * math.sin(a); q = T(.50 + .46 * k / 20); L.ong([q, q + e * .0075 + u * .002], [.0005, .0005], _hoa('nhuy'), 3); L.cau(q + e * .0085 + u * .002, .0021, .0021, _hoa('nhuy'), 4, 3)
            for k in range(5): a = k * 2 * PI / 5; e = (x * math.cos(a) + y * math.sin(a)) * .8 + u; q = T(1); L.ong([q, q + e * .009], [.0007, .0007], _hoa('but'), 3); L.cau(q + e * .0095, .0020, .0020, _hoa('hong_do'), 4, 3)
        than_bui(46, 1.25, .62, .085, .34, _la('mit'), 30, .8, (.50, bong), True)
    elif ten == 'bong_giay':      # thân gỗ sần, chia cành gỗ cứng có gai, cành non vươn dài rủ xuống, hoa dồn về đầu cành
        vo = _than('vo_giay', (.19, .15, .11), .9); vo['be_mat'] = 'vo_cay'; hg, lg, gg = _hoa('giay'), _la('dau'), _than('gai_go', (.24, .16, .09), .6); goc = []
        for i in range(4): a = i * 1.571 + R.uniform(-.3, .3); c = V_((math.cos(a), math.sin(a), 0)); h = R.uniform(.85, 1.20); P = [c * (.035 + .04 * k + .20 * k ** 2) + V_((R.gauss(0, .010), R.gauss(0, .010), h * k)) for k in [q / 6 for q in range(7)]]; L.ong(P, [(.055 - .022 * q / 6) * R.uniform(.90, 1.12) for q in range(7)], vo, 10, (.5, .05)); goc.append((P[-1], c)); goc.append((P[5], L.rai(c, .5)))
        for g, c in goc:
            for q in range(7):
                a = q * 2.4 + R.random(); d = (c * .55 + V_((math.cos(a), math.sin(a), 0)) * .8 + Z * R.uniform(.55, 1.25)).normalized(); t = R.uniform(.75, 1.25); P = [g]; B_ = [.0145]; m = 11
                for k in range(m): d = (d - Z * (.055 + .022 * k) + V_((R.gauss(0, .05), R.gauss(0, .05), 0))).normalized(); P.append(P[-1] + d * t / m); B_.append(.0145 * (1 - .82 * (k + 1) / m))
                L.ong(P, B_, vo, 6); L.gai_canh(P, B_, gg, 9, .016, .15, .1)
                for k in range(3, m + 1):
                    for _ in range(3):
                        e = L.rai((P[k] - P[k - 1]).normalized() * .7 + Z * .15, .6); l = R.uniform(.12, .30); T = [P[k], P[k] + e * l * .5, P[k] + e * l - Z * l * .28]; L.ong(T, [.0032, .0026, .0016], vo, 3); day = k > 5
                        for v in range(9): w = R.uniform(.1, 1); p = T[0].lerp(T[2], w); e2 = L.rai(e * .5 + Z * .3, .7); L.la(p, e2, e2.cross(L.rai(Z, .4)).normalized(), R.uniform(.038, .058), .015, lg, .16, .5, True, 'tron')
                        for v in range(9 if day else 2): u = L.rai(e * .5 + Z * .4, .7); L.hoa(T[2].lerp(T[1], R.random() * .9) + L.rai(Z, .8) * .035, u, .031, hg, 3, .56, .85)
    elif ten == 'chuoi_ngoc': than_bui(95, .42, .30, .034, .27, _la('vang_la'), 34, .7, None, True)
    elif ten == 'mau_don': than_bui(60, .5, .36, .05, .28, _la('mit'), 24, .7, None, True)
    elif ten == 'luoi_ho':      # lá kiếm đứng, vằn ngang sẫm nhạt, viền vàng
        m = _la('luoi_ho')
        if not m.get('van'):
            m['van'] = 1; N_, J = m.node_tree.nodes, m.node_tree.links.new; g_, n_, x_, a_, q_ = [N_.new('ShaderNode' + t) for t in ('TexCoord', 'Mapping', 'TexNoise', 'ValToRGB', 'Mix')]; n_.inputs['Scale'].default_value = (7, 7, 48); J(g_.outputs['Object'], n_.inputs[0]); J(n_.outputs[0], x_.inputs['Vector']); x_.inputs['Scale'].default_value = 1; x_.inputs['Detail'].default_value = 3; J(x_.outputs[0], a_.inputs[0]); e = a_.color_ramp.elements; e[0].position, e[1].position = .44, .58; e[0].color, e[1].color = (.022, .070, .030, 1), (.17, .27, .13, 1); J(a_.outputs[0], N_['Principled BSDF'].inputs['Base Color'])
        z1, z2 = L.vl(m), L.vl(_la('vien_vang'))
        for i in range(17):
            a = i * 2.4; c = V_((math.cos(a), math.sin(a), 0)); g = c * .036 * math.sqrt(i); e = (Z + c * R.uniform(.03, .22)).normalized(); t = R.uniform(.42, .80); w = R.random() * 6.28; b = V_((math.cos(w), math.sin(w), 0)); b = (b - e * b.dot(e)).normalized(); u = b.cross(e); o = len(L.v); nn = 12; xo = R.uniform(-.5, .5)
            for k in range(nn + 1):
                q = k / nn; h = .030 * (.62 + .75 * q) * (1 - q ** 5) + .0008; bb = (b * math.cos(xo * q) + u * math.sin(xo * q)); uu = bb.cross(e); p = g + e * t * q + c * .05 * q * q + u * .006 * math.sin(q * 9 + i); L.v += [tuple(p + bb * h * s_ + uu * h * .45 * s_ * s_) for s_ in (-1, -.80, 0, .80, 1)]
            for k in range(nn): L.f += [(o + 5 * k + j, o + 5 * k + j + 1, o + 5 * k + j + 6, o + 5 * k + j + 5) for j in range(4)]; L.i += [z2, z1, z1, z2]
    elif ten == 'trau_ba':
        cu = _than('be', (.16, .30, .08), .45); mt = _la('trau')
        def tim_(p, e, l): L.la(p, e, e.cross(L.rai(Z, .12)).normalized(), l, l * .46, mt, .30, .5, True, 'tim')
        for i in range(105): a = i * 2.4; k = math.sqrt(i / 105); c = V_((math.cos(a), math.sin(a), 0)); g = c * .10 * k; p = c * (.05 + .22 * k) + Z * (.37 - .28 * k * k + R.uniform(-.05, .05)); L.ong([g, p], [.0035, .0025], cu, 3); tim_(p, (c + V_((R.gauss(0, .3), R.gauss(0, .3), R.uniform(-.75, .05)))).normalized(), .120 * R.uniform(.70, 1.2))
        for i in range(6):      # dây bò dài ra khỏi khóm, lá so le hai bên
            a = i * 1.047 + R.gauss(0, .2); t = R.uniform(.38, .62); xo = R.uniform(-1.1, 1.1); P = [V_((math.cos(a) * .10, math.sin(a) * .10, .16))]; m = 9
            for j in range(m): w = a + xo * j / m; P.append(V_((P[-1].x + math.cos(w) * t / m, P[-1].y + math.sin(w) * t / m, max(.022, P[-1].z - .055 + .012 * j))))
            L.ong(P, [.0036 - .0002 * j for j in range(m + 1)], cu, 5)
            for j in range(2, m + 1): w = a + xo * j / m + (.95 if j % 2 else -.95) * (j < m); e = V_((math.cos(w), math.sin(w), .35)).normalized(); q = P[j] + e * .045; L.ong([P[j], q], [.0022, .0018], cu, 3); tim_(q, (e - Z * .45).normalized(), (.112 - .006 * j) * R.uniform(.9, 1.1))
    elif ten == 'lan_y':
        for i in range(46): a = i * 2.4; k = math.sqrt(i / 46); c = V_((math.cos(a), math.sin(a), 0)); p = c * (.05 + .16 * k) + Z * (.25 - .12 * k); L.ong([c * .03, p], [.0035, .0025], _than('be', (.16, .30, .08), .45), 3); e = (c + Z * .45 * (1 - k)).normalized(); L.la(p, e, e.cross(Z).normalized(), .22 * R.uniform(.8, 1.1), .036, _la('nha'), .34, .45, True)
        for i in range(6): a = i * 1.1; p = V_((math.cos(a) * .10, math.sin(a) * .10, .315 + .045 * R.random())); L.ong([V_((0, 0, .05)), p], [.003, .0025], _than('be', (.16, .30, .08), .45), 4); L.la(p, L.rai(Z, .2), V_((-math.sin(a), math.cos(a), 0)), .125, .036, _hoa('y'), .10, .42, True); L.cau(p + V_((math.cos(a) * .016, math.sin(a) * .016, .035)), .006, .030, _hoa('nhuy'), 6, 5)
    elif ten == 'hong':      # hồng: cành gai, lá kép năm chét, hoa kép nhiều lớp cánh cuộn
        for i in range(13):
            a = i * 2.4; k = math.sqrt(i / 13); c = V_((math.cos(a), math.sin(a), 0)); h = R.uniform(.45, .75); P = [c * .03, c * .13 * (k + .3) + Z * h * .5, c * .26 * (k + .2) + Z * h]; cg = _than('canh_hong', (.10, .15, .045), .5); BK = [.0068, .0055, .0040]; L.ong(P, BK, cg, 7); L.gai_canh(P, BK, _than('gai_hong', (.30, .10, .05), .45), 26, .0105, .45, .04)
            for j in range(13):
                t = .15 + .8 * (j + R.random()) / 13; p = P[0].lerp(P[1], t * 2) if t < .5 else P[1].lerp(P[2], t * 2 - 1); e = L.rai(c * .4 + Z * .3, .6); b = e.cross(Z).normalized(); m = _la('sao' if j % 3 else 'dau')
                for x, y in ((.095, 0), (.075, 1), (.075, -1), (.04, 1), (.04, -1)): d = (e + b * y * 1.2).normalized() if y else e; L.la(p + e * x, d, d.cross(b.cross(e)).normalized(), .042, .0135, m, .15, .5, True)
            u = L.rai(Z * 1.4 + c * .5, .15); m = _hoa(('hong_do', 'hong_hong')[hat > 14]); x0 = u.orthogonal().normalized(); y0 = u.cross(x0)
            for j in range(30): t = j / 29; w = j * 2.4; d = x0 * math.cos(w) + y0 * math.sin(w); mo = .05 + 1.15 * t ** 1.5; e = (u * math.cos(mo) + d * math.sin(mo)).normalized(); L.la(P[2] + d * (.003 + .009 * t) + u * .004 * (1 - t), e, u.cross(d).normalized(), .031 + .009 * t, .0135 + .010 * t, m, -.35 + .75 * t, .62, True, 'canh')
            [L.la(P[2], (d * .9 + u * .2).normalized(), u.cross(d).normalized(), .022, .004, _la('dau'), .2, .4) for d in [x0 * math.cos(v * 1.257) + y0 * math.sin(v * 1.257) for v in range(5)]]
    elif ten == 'ly':      # loa kèn: lá hẹp mọc quanh thân đứng, hoa hình loa sáu cánh hướng ngang
        for i in range(9):
            a = i * 2.4; r_ = .055 * math.sqrt(i); h = R.uniform(.55, .85); P = [V_((r_ * math.cos(a), r_ * math.sin(a), 0)), V_((r_ * 1.5 * math.cos(a), r_ * 1.5 * math.sin(a), h))]; L.ong(P, [.0055, .004], _than('be', (.16, .30, .08), .45), 6)
            for j in range(34): w = j * 2.4; t = (j + 1) / 36; e = V_((math.cos(w), math.sin(w), .45)).normalized(); L.la(P[0].lerp(P[1], t), e, e.cross(Z).normalized(), .13 * (1.15 - .55 * t), .0085, _la('dau'), .42, .4, True)
            for j in range(R.randint(2, 4)):
                w = a + j * 2.1; d = V_((math.cos(w), math.sin(w), R.uniform(.05, .35))).normalized(); g = P[1] + d * .035; L.ong([P[1], g], [.003, .003], _than('be', (.16, .30, .08), .45), 4); x0 = d.orthogonal().normalized(); y0 = d.cross(x0); m = _hoa(('ly', 'ly_hong')[hat > 14]); z_ = L.vl(m)
                for v in range(6):
                    v0 = v * PI / 3; n0 = x0 * math.cos(v0) + y0 * math.sin(v0); t0 = d.cross(n0); o = len(L.v); f_ = .92 if v % 2 else 1
                    for dai_, rr, rg in ((0, .006, .004), (.045, .012, .009), (.085, .020, .017), (.112, .040, .019), (.120, .068, .010), (.112, .084, .0012)): q = g + d * dai_ + n0 * rr * f_; L.v += [tuple(q - t0 * rg), tuple(q + n0 * rg * .22), tuple(q + t0 * rg)]
                    for k in range(5): x = o + 3 * k; L.f += [(x, x + 1, x + 4, x + 3), (x + 1, x + 2, x + 5, x + 4)]; L.i += [z_, z_]
                    c = g + d * .118 + n0 * .014; L.ong([g + d * .01, c], [.0010, .0010], _la('dau'), 3); L.cau(c, .0028, .0050, _hoa('nhuy'), 5, 4)
    elif ten == 'sung':      # súng: lá tròn khía sát cuống nằm trên mặt nước z = 0, hoa nhiều cánh nhọn
        m = _la_sen_mat('la_sung_vn', (.105, .20, .045), (.21, .30, .09)); z_ = L.vl(m); C = []; H_ = [(math.cos(i * 1.05 + .3) * k, math.sin(i * 1.05 + .3) * k) for i, k in enumerate((.36, .62, .45, .70, .40, .66))]; L.cuong, L.phien = [], []
        for i in range(6000):
            q = R.uniform(.11, .19); a, r_ = R.random() * 6.28, .92 * math.sqrt(R.random())
            if len(C) > 24: break
            x, y = r_ * math.cos(a), r_ * math.sin(a)
            if any(math.hypot(x - u, y - v) < (q + w) * 1.0 for u, v, w in C) or any(math.hypot(x - u, y - v) < q * 1.05 + .012 for u, v in H_): continue
            L.phien.append((x, y, q, .006))
            C.append((x, y, q)); g = R.random() * 6.28; n = 90; o = len(L.v); L.v.append((x, y, .009)); L.gan.append((o, [1.0] + [.80 if j % 6 == 0 else .1 for j in range(n + 1)])); f1 = R.random() * 6
            for j in range(n + 1): w = g + .13 + j * (2 * PI - .26) / n; rr = q * (1 + .012 * math.sin(3 * w + f1) + .009 * math.sin(j * PI / 1.5)) * (1 - .10 * math.exp(-min(j, n - j) / 1.6)); L.v.append((x + math.cos(w) * rr, y + math.sin(w) * rr, .007 + .009 * max(0, math.sin(2 * w + f1)) ** 3))
            L.f += [(o, o + 1 + j, o + 2 + j) for j in range(n)]; L.i += [z_] * n
        for i in range(6): p = V_((*H_[i], R.uniform(.09, .20))); L.cuong.append(tuple(p)); L.ong([V_((p.x, p.y, -.1)), p], [.005, .004], _than('be', (.16, .30, .08), .45), 5); mh = _hoa(('sung', 'sung_tim')[i % 2]); [L.hoa(p, L.rai(Z, .08), .078 * (1 - .12 * v), mh, 9, .20, .25 + .62 * v) for v in range(4)]; [L.la(p, (Z + V_((math.cos(v), math.sin(v), 0)) * .45).normalized(), V_((-math.sin(v), math.cos(v), 0)), .026, .0022, _hoa('nhuy'), -.3, .5) for v in range(26)]
        L.kiem_cuong()
    elif ten == 'sen':      # đặt ở mặt nước z = 0. Lá non nằm trên mặt nước, lá già nhô 12-42 cm, hoa cao hơn lá một chút
        C = []; cu = _than('be', (.16, .30, .08), .45); H_ = [(math.cos(i * 1.05 + .4) * k, math.sin(i * 1.05 + .4) * k) for i, k in enumerate((.30, .72, 1.0, .6, .95, .85))]; L.cuong, L.phien = [], []
        for i in range(20000):      # cuống hoa và cuống lá cao phải len qua kẽ, không được đâm xuyên phiến lá thấp hơn
            q = R.uniform(.15, .29); r_ = 1.40 * math.sqrt(R.random()); a = R.random() * 6.283; x, y = r_ * math.cos(a), r_ * math.sin(a); tang_ = R.choice((0, 1, 1, 2, 2))
            if len(C) > 44: break
            if any(math.hypot(x - u, y - v) < q * 1.06 + .012 for u, v in H_): continue
            if any((d_ := math.hypot(x - u, y - v)) < (q + w) * (.98 if t == tang_ else 0) or d_ < 1.07 * max(w, q) + .012 for u, v, w, t in C): continue
            C.append((x, y, q, tang_)); z = (.012, R.uniform(.13, .20), R.uniform(.31, .40))[tang_]; p = V_((x, y, z)); L.ong([V_((x, y, -.25)), V_((x, y, z * .5)), p], [.0052, .0050, .0045], cu, 6); la_sen(L, p, q, tang_); L.cuong.append((x, y, z)); L.phien.append((x, y, q, z))
        for i, no in enumerate((0, .12, 0, 1, .2, 0)): x, y = H_[i]; p = V_((x, y, R.uniform(.48, .60))); L.ong([V_((x, y, -.2)), V_((x, y, p.z * .5)), p], [.0055, .0050, .0045], cu, 6); sen_hong(L, p, no); L.cuong.append((x, y, p.z))
        L.kiem_cuong()
    return L.xong(ten + str(hat))
HO_CAU = dict(dua=('Dừa', 'Cocos nucifera'), cau=('Cau', 'Areca catechu'), cau_vua=('Cau vua', 'Roystonea regia'), cau_kieng=('Cau kiểng, cau trắng', 'Adonidia merrillii'), dua_kieng=('Dừa kiểng, dừa lùn', 'Cocos nucifera'), dua_nuoc=('Dừa nước', 'Nypa fruticans'), cau_vang=('Cau vàng', 'Dypsis lutescens'), thot_not=('Thốt nốt', 'Borassus flabellifer'), chuoi=('Chuối', 'Musa acuminata'), re_quat=('Chuối rẻ quạt', 'Ravenala madagascariensis'), tre=('Tre', 'Bambusa vulgaris'), du_du=('Đu đủ', 'Carica papaya'))
BUI = dict(trang=('Trang', 'Ixora coccinea'), dam_but=('Dâm bụt', 'Hibiscus rosa-sinensis'), bong_giay=('Bông giấy', 'Bougainvillea spectabilis'), chuoi_ngoc=('Chuỗi ngọc', 'Duranta erecta'), luoi_ho=('Lưỡi hổ', 'Dracaena trifasciata'), trau_ba=('Trầu bà', 'Epipremnum aureum'), lan_y=('Lan ý', 'Spathiphyllum wallisii'), sen=('Sen', 'Nelumbo nucifera'), sung=('Súng', 'Nymphaea (nhiều loài)'), hong=('Hồng', 'Rosa chinensis'), ly=('Ly, loa kèn', 'Lilium longiflorum'))
DOI = dict(xanh=('viet', 'xa_cu', 'si', 'xoai'), phuong=('phuong_vi',), pho=('viet', 'bang_dai_loan'), sao=('sao_den',))
def luoi_cay(ten, i=0, lon=False):
    ten = K.rn.choice(DOI[ten]) if ten in DOI else ten; ten = dict(bo_cap_vang='hoang_yen').get(ten, ten)
    if ten not in CAY and ten not in HO_CAU and ten not in BUI: raise SystemExit(f'Không có loài {ten}. Có: {", ".join([*CAY, *HO_CAU, *BUI])}')
    lon = lon and ten in LON; h = 11 + 7 * i; _lon[0] = lon; m = K._MAU.get(ten + '_lon' * lon + str(h)) or (than_go if ten in CAY else ho_cau if ten in HO_CAU else bui)(ten, h); _lon[0] = False; return m
def cay(ten, x, y, s=1.0, z=0, goc=None, lon=False):
    """Đặt một cây theo loài. Mỗi loài có hai dáng, xoay ngẫu nhiên. lon=True: cây trưởng thành theo bảng LON; mặc định là cỡ cây trồng công trình vài năm đầu."""
    ten = K.rn.choice(DOI[ten]) if ten in DOI else ten
    if ten in CAY or ten in HO_CAU: K.GOC_CAY.append((ten, *K.diem(x, y)[:2]))
    return K.dat(luoi_cay(ten, K.rn.randrange(2) if ten not in ('sen', 're_quat') else 0, lon), x, y, z, K.rn.random() * 360 if goc is None else goc, s)
TEN = {**{k: v[:2] for k, v in CAY.items()}, **HO_CAU, **BUI}
BANG = dict(bong_mat=list(CAY)[:16], an_trai=[*list(CAY)[16:], 'du_du'], cau_dua=[k for k in HO_CAU if k != 'du_du'], hoa_bui=list(BUI))
def chan_dung(ra, ten, so=48, rong=720):
    """Ảnh chân dung một loài, đứng cạnh người 1,70 m để thấy cỡ (cây thấp thì không đặt người)."""
    K.moi(); nuoc = ten in ('sen', 'sung', 'dua_nuoc'); K.hop(-900, 900, -60, 1800, -.5, 0, 'co'); z = .06 if nuoc else 0
    if nuoc: K.M['nuoc'] = K.vl('nuoc_ao', (.035, .050, .028), .03); K.M['nuoc']['be_mat'] = 'nuoc_ao'; K.lt(K.tron((0, 0), 1.9 if ten != 'dua_nuoc' else 4.2, 48), 0, .05, 'nuoc'); K.vanh((0, 0), 1.9 if ten != 'dua_nuoc' else 4.2, 2.1 if ten != 'dua_nuoc' else 4.5, 0, .10, 'da', n=48)
    me = luoi_cay(ten, 0, not os.environ.get('NON')); K.dat(me, 0, 0, z); q = [v.co for v in me.vertices]; H = max(v.z for v in q); r = sorted(math.hypot(v.x, v.y) for v in q)[int(len(q) * .985)]; K.chot()
    if H > 2.2 and not nuoc: from xep_nguoi import nguoi; nguoi('m', r * .55 + .9, -r * .35 - .3, -160)
    K.troi_ngay(-112, 45); K.sc['khi_xa'] = 0; w, h = 2 * r + (1.6 if H > 2.2 else .1), H * 1.06; d = max(w / .62, h / .78); z0 = min(1.6, H * .75) if H > 1 else H * 1.25; K.may(*(((-.25, -2.35, 1.25), (0, .12, .22), 40) if ten in ('sen', 'sung') else ((-d * .12, -d * 1.15, max(z0, .35) if ten != 'bong_giay' else .75), (.25 if H > 2.2 else 0, 0, H * .50), 40))); open(os.path.join(ra, f'cd_{ten}.txt'), 'w').write(f'{H:.1f}'); K.chup(os.path.join(ra, f'cd_{ten}.png'), so, rong, (4, 5))
    if ten in ('hong', 'bong_giay', 'chuoi') and os.environ.get('CAN'):
        a, b = dict(hong=((-.22, -.62, .34), (0, -.02, .30)), bong_giay=((-.5, -1.5, .45), (0, 0, .55)), chuoi=((-.42, -2.05, 1.12), (.15, -.47, 1.12)))[ten]; K.may(a, b, 50); K.chup(os.path.join(ra, f'can_{ten}.png'), so, rong, (4, 3))
    elif H > 2.2 and os.environ.get('CAN'):      # chụp cận cành lá (ưu tiên chỗ có quả) để đối chiếu với ảnh thật
        i_ = {i for i, m in enumerate(me.materials) if m and m.name.startswith('qua')}; C = [p.center for p in me.polygons if (p.material_index in i_ if i_ else True)]; C = [c for c in C if c.y < -.35 * r] or C; c = min(C, key=lambda c: abs(c.z - H * .45) + .6 * abs(c.x) + .5 * (c.y + r)); l_ = 1.5 if ten != 'mit' else 2.6; K.may((c.x - .4, c.y - l_, max(.5, c.z - .10 - (ten == 'mit') * .7) + z), (c.x, c.y, c.z + z), 50); K.chup(os.path.join(ra, f'can_{ten}.png'), so, rong, (4, 3))
def bang(ra, ds=None, so=48, rong=720):
    from PIL import Image, ImageDraw, ImageFont
    f = os.path.join(K.GOC, '..', 'assets'); F = next(os.path.join(a, q) for a, _, c in os.walk(f) for q in c if 'SemiBold' in q and q.endswith('.ttf')); f1, f2 = ImageFont.truetype(F, 30), ImageFont.truetype(F, 21)
    for b in ds or BANG:
        L = BANG.get(b) or [b]; [os.path.exists(os.path.join(ra, f'cd_{k}.png')) or chan_dung(ra, k, so, rong) for k in L]
        cot = min(len(L), 6 if len(L) > 10 else 4); w = 480; h = 600; hg = math.ceil(len(L) / cot); s = Image.new('RGB', (cot * (w + 16) + 16, hg * (h + 92) + 16), 'white'); d = ImageDraw.Draw(s)
        for i, k in enumerate(L): x, y = 16 + i % cot * (w + 16), 16 + i // cot * (h + 92); s.paste(Image.open(os.path.join(ra, f'cd_{k}.png')).convert('RGB').resize((w, h), 3), (x, y)); d.text((x, y + h + 8), TEN[k][0], (20, 30, 45), f1); c_ = os.path.join(ra, f'cd_{k}.txt'); c_ = open(c_).read().replace('.', ',') if os.path.exists(c_) else ''; d.text((x, y + h + 46), TEN[k][1] + (f' - cao {c_} m' if c_ else ''), (110, 118, 130), f2)
        s.save(os.path.join(ra, f'bang_{b}.jpg'), quality=92); print('XONG', b, len(L), 'loài')
if __name__ == '__main__': a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; bang(a[0] if a else 'ra', a[3].split(',') if len(a) > 3 else None, int(a[1]) if len(a) > 1 else 48, int(a[2]) if len(a) > 2 else 720)
