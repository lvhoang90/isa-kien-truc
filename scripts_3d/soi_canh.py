# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Tự soát cảnh trước khi dựng: vật lơ lửng, hai vật chồng vào nhau, máy ảnh bị che. Gọi sau chot(). Máy chỉ báo chỗ đáng ngờ, người vẫn phải nhìn ảnh."""
import bpy, math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import nen3d as K
BO = ('cc', 'tan', 'mai', 'ngoai', 'sbc', 'cn', 'la_', 'rem', 'co_', 'tam', 'bui', 'hoa', 'khom')        # cây cỏ, rèm: lá xòe vào nhau là bình thường
def _hop(o): P = [o.matrix_world @ Vector(c) for c in o.bound_box]; return [min(p[k] for p in P) for k in range(3)], [max(p[k] for p in P) for k in range(3)]
def _giao(A, B, e=.0): return all(A[0][k] < B[1][k] + e and B[0][k] < A[1][k] + e for k in range(3))
def soi(may=None, ho=.04):
    bpy.context.view_layer.update(); O = [o for o in K.sc.objects if o.type == 'MESH' and not o.hide_render and o.data.polygons]; dat_ = [o for o in O if o.matrix_world != K.Matrix.Identity(4) and not o.data.get('cay') and not o.name.startswith(BO) and len(o.data.polygons) < 90000]; H = {o.name: _hop(o) for o in O}; cay = {}; loi = []
    def T(o):
        if o.name not in cay: w = o.matrix_world; cay[o.name] = BVHTree.FromPolygons([w @ v.co for v in o.data.vertices], [p.vertices[:] for p in o.data.polygons])
        return cay[o.name]
    for o in dat_:
        a = H[o.name]; ke = [q for q in O if q is not o and _giao(a, H[q.name], ho)]; w = o.matrix_world; V = [w @ v.co for v in o.data.vertices]; V = sorted(V, key=lambda p: p.z)[:120] + V[::max(1, len(V) // 240)]
        if not any((r := T(q).find_nearest(p, ho))[0] is not None for q in ke for p in V) and not any(T(o).overlap(T(q)) for q in ke if len(q.data.polygons) < 200000): loi.append(('LƠ LỬNG', o.name, [round(x, 2) for x in w.translation]))
    for i, o in enumerate(dat_):
        for q in dat_[:i]:
            if not _giao(H[o.name], H[q.name], -.03): continue
            if {o.name[:4], q.name[:4]} & {'ng_h', 'ng_i', 'ng_r'}: continue       # người ngồi thì phải chạm ghế
            k = T(o).overlap(T(q))
            if len(k) > 24: loi.append(('CHỒNG NHAU', f'{o.name} và {q.name}', [round(x, 2) for x in o.matrix_world.translation]))
    if may:
        p = Vector(may); d = bpy.context.evaluated_depsgraph_get()
        for o in O:
            if _giao(H[o.name], (list(p), list(p)), .25) and (r := T(o).find_nearest(p, .25))[0] is not None: loi.append(('MÁY ẢNH SÁT VẬT', o.name, round(r[3], 2)))
    print('CẢNH SẠCH' if not loi else f'{len(loi)} chỗ cần xem', len(dat_), 'vật đã soát'); [print(' ', *q) for q in loi[:40]]; return loi
