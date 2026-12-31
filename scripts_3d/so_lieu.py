# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Bóc số liệu và xuất mô hình từ đúng những khối đã dựng trong ảnh.
csv: khối lượng theo tầng, loại, vật liệu và bảng từng cấu kiện | ifc: IFC4 mở bằng Revit, Archicad, BlenderBIM | glb: mô hình 3D | web: trang xem xoay được, có thực tế tăng cường.
Khối lượng là thể tích hình học, chưa trừ phần giao nhau và chưa kể hao hụt. Không thay dự toán."""
import csv, math, os
import bpy
import nen3d as K
LOP = {'cột': 'IfcColumn', 'dầm': 'IfcBeam', 'kèo': 'IfcBeam', 'xà gồ': 'IfcMember', 'giằng': 'IfcMember', 'sàn': 'IfcSlab', 'nền': 'IfcSlab', 'móng': 'IfcFooting', 'tường': 'IfcWall', 'vách': 'IfcWall', 'lõi': 'IfcWall', 'vách kính': 'IfcCurtainWall', 'mái': 'IfcRoof', 'cửa': 'IfcDoor', 'sơn trát': 'IfcCovering', 'dầm cầu': 'IfcBeam', 'trụ cầu': 'IfcColumn', 'tháp cầu': 'IfcColumn', 'dây văng': 'IfcTendon', 'kệ': 'IfcFurniture', 'quầy': 'IfcFurniture', 'thiết bị': 'IfcBuildingElementProxy', 'điện mặt trời': 'IfcSolarDevice'}
def the_tich(v, f):
    """Thể tích theo định lý phân kỳ. None nếu khối không kín."""
    c = {}
    for q in f:
        for a, b in zip(q, q[1:] + q[:1]): c[a, b] = c.get((a, b), 0) + 1
    if any(c.get((b, a)) != n for (a, b), n in c.items()): return None
    o = v[0]; t = 0
    for q in f:
        a = [v[q[0]][k] - o[k] for k in range(3)]
        for i in range(1, len(q) - 1): b, d = [v[q[i]][k] - o[k] for k in range(3)], [v[q[i + 1]][k] - o[k] for k in range(3)]; t += a[0] * (b[1] * d[2] - b[2] * d[1]) - a[1] * (b[0] * d[2] - b[2] * d[0]) + a[2] * (b[0] * d[1] - b[1] * d[0])
    return abs(t) / 6
def gop():
    """Gộp khối theo cấu kiện: {số: dict(loai, ten, tang, ngay, khoi=[...])}"""
    r = {}
    for q in K.SO: r.setdefault(q['so'], dict(loai=q['loai'], ten=q['ten'], tang=q['tang'], ngay=q['ngay'], khoi=[]))['khoi'].append(q)
    return r
def bang(truoc):
    C, T, ho = gop(), {}, 0
    with open(truoc + '_cau-kien.csv', 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f); w.writerow(['so', 'loai', 'ten', 'tang', 'ngay_xong', 'dai_x_m', 'dai_y_m', 'dai_z_m', 'the_tich_m3'])
        for n, c in C.items():
            P = [p for q in c['khoi'] for p in q['v']]; k = [max(p[i] for p in P) - min(p[i] for p in P) for i in range(3)]; V = 0
            for q in c['khoi']:
                t = the_tich(q['v'], q['f']); ho += t is None; V += t or 0; s = T.setdefault((c['tang'], c['loai'], q['m']), [set(), 0]); s[0].add(n); s[1] += t or 0
            w.writerow([n, c['loai'], c['ten'], c['tang'], c['ngay'], *(round(x, 3) for x in k), round(V, 4)])
    with open(truoc + '_khoi-luong.csv', 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f); w.writerow(['tang', 'loai', 'vat_lieu', 'so_cau_kien', 'the_tich_m3']); [w.writerow([*k, len(s[0]), round(s[1], 3)]) for k, s in T.items()]
    print('CSV', len(C), 'cấu kiện,', round(sum(s[1] for s in T.values()), 2), 'm3', f', {ho} khối không kín chưa tính thể tích' if ho else ''); return T
def ifc(truoc, ten):
    try: import ifcopenshell, ifcopenshell.api as A, numpy as np
    except ImportError: print('BỎ QUA IFC: chưa có ifcopenshell, cài bằng pip install ifcopenshell'); return
    R = A.run; g = R('project.create_file', version='IFC4'); du = R('root.create_entity', g, ifc_class='IfcProject', name=ten); R('unit.assign_unit', g, length={'is_metric': True, 'raw': 'METERS'}); m = R('context.add_context', g, context_type='Model'); body = R('context.add_context', g, context_type='Model', context_identifier='Body', target_view='MODEL_VIEW', parent=m)
    khu, nha = R('root.create_entity', g, ifc_class='IfcSite', name='Khu đất'), R('root.create_entity', g, ifc_class='IfcBuilding', name=ten); R('aggregate.assign_object', g, products=[khu], relating_object=du); R('aggregate.assign_object', g, products=[nha], relating_object=khu); C = gop(); T, MA, trong = {}, {}, {}
    for c in C.values(): T.setdefault(c['tang'], []).append(min(p[2] for q in c['khoi'] for p in q['v']))
    for t in sorted(T, key=lambda t: min(T[t])): s = R('root.create_entity', g, ifc_class='IfcBuildingStorey', name=t); s.Elevation = round(min(T[t]), 3); T[t] = s
    R('aggregate.assign_object', g, products=list(T.values()), relating_object=nha)
    for c in C.values():
        try: e = R('root.create_entity', g, ifc_class=LOP.get(c['loai'], 'IfcBuildingElementProxy'), name=c['ten'])
        except Exception: e = R('root.create_entity', g, ifc_class='IfcBuildingElementProxy', name=c['ten'])
        O = [min(p[k] for q in c['khoi'] for p in q['v']) for k in range(3)]; x = np.eye(4); x[:3, 3] = O; R('geometry.edit_object_placement', g, product=e, matrix=x, is_si=True)
        V_, F_ = [], []
        for q in c['khoi']: n = len(V_); V_ += [tuple(p[k] - O[k] for k in range(3)) for p in q['v']]; F_ += [[n + i for i in f] for f in q['f']]
        r = R('geometry.add_mesh_representation', g, context=body, vertices=[V_], faces=[F_]); R('geometry.assign_representation', g, product=e, representation=r); trong.setdefault(c['tang'], []).append(e)
        V = sum(the_tich(q['v'], q['f']) or 0 for q in c['khoi']); p = R('pset.add_pset', g, product=e, name='ISA_KienTruc'); R('pset.edit_pset', g, pset=p, properties={'Loai': c['loai'], 'NgayXong': float(c['ngay']), 'TheTich_m3': round(V, 4)}); [MA.setdefault(q['m'], []).append(e) for q in c['khoi'][:1]]
    for t, E_ in trong.items(): R('spatial.assign_container', g, products=E_, relating_structure=T[t])
    for t, E_ in MA.items(): q = R('material.add_material', g, name=t); R('material.assign_material', g, products=E_, material=q)
    g.write(truoc + '.ifc'); print('IFC', len(C), 'cấu kiện,', len(T), 'tầng,', round(os.path.getsize(truoc + '.ifc') / 1e6, 2), 'MB')
def _phang():
    """GLB chỉ hiểu màu phẳng: đổi tạm vật liệu nút sang màu trung bình, trả hàm khôi phục."""
    cu, moi = [], {}
    def pha(m):
        if m.name in moi: return moi[m.name]
        n = bpy.data.materials.new('w_' + m.name); n.use_nodes = True; b = n.node_tree.nodes['Principled BSDF'].inputs; g = next((q for q in m.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'), None)
        if g is None: b['Base Color'].default_value = (.35, .50, .55, 1); b['Alpha'].default_value = .35; b['Roughness'].default_value = .05; n.surface_render_method = 'BLENDED'; moi[m.name] = n; return n
        anh = next((q for q in m.node_tree.nodes if q.type == 'TEX_IMAGE'), None)
        if anh: moi[m.name] = m; return m
        r = [q for q in m.node_tree.nodes if q.type == 'VALTORGB']; e = [tuple(x.color)[:3] for q in r for x in q.color_ramp.elements] if g.inputs['Base Color'].is_linked else []
        b['Base Color'].default_value = (*(sum(c[k] for c in e) / len(e) for k in range(3)), 1) if e else (tuple(g.inputs['Base Color'].default_value) if not g.inputs['Base Color'].is_linked else tuple(m.diffuse_color))
        for k in ('Roughness', 'Metallic', 'Emission Color'): b[k].default_value = g.inputs[k].default_value
        b['Emission Strength'].default_value = min(1, g.inputs['Emission Strength'].default_value); moi[m.name] = n; return n
    for me in list(bpy.data.meshes) + list(bpy.data.curves):
        for i, m in enumerate(me.materials):
            if m and m.node_tree: cu.append((me, i, m)); me.materials[i] = pha(m)
    return lambda: [me.materials.__setitem__(i, m) for me, i, m in cu]
def _cay_nhe(giu=.09, tu=6000):
    """Bớt lá cho tệp trao đổi: giữ một phần lá, phóng to phần còn lại để tán không trống. Ảnh dựng vẫn dùng cây đủ lá."""
    import numpy as np
    cu = {}
    for me in {o.data for o in K.sc.objects if o.type == 'MESH' and o.data.get('cay') and len(o.data.polygons) > tu}:
        n, m = len(me.vertices), len(me.polygons); co = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); L = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', L); s = np.empty(m, np.int32); t = np.empty(m, np.int32); mi = np.empty(m, np.int32); me.polygons.foreach_get('loop_start', s); me.polygons.foreach_get('loop_total', t); me.polygons.foreach_get('material_index', mi)
        lo, hi = np.minimum.reduceat(L, s), np.maximum.reduceat(L, s); moi = np.r_[True, lo[1:] > np.maximum.accumulate(hi)[:-1]]; dao = np.cumsum(moi) - 1; k = dao[-1] + 1; dau = np.flatnonzero(moi); sm = np.diff(np.r_[dau, m]); la_ = np.array([q is not None and q.name.startswith(('la', 'hoa')) for q in me.materials] or [False])[mi[dau]]; dv = np.empty(n, np.int32); dv[L] = np.repeat(dao, t); r = np.random.default_rng(3).random(k); bo = (la_ & (r > giu) & (sm < 60)) | (~la_ & (sm <= 6) & (np.diff(np.r_[dau, m]) <= 6))
        c = np.stack([np.bincount(dv, co[:, i], k) for i in range(3)], 1) / np.bincount(dv, minlength=k)[:, None]; pt = la_[dv] & (sm[dv] < 60); co[pt] = c[dv[pt]] + (co[pt] - c[dv[pt]]) * (giu ** -.42); f = np.flatnonzero(~bo[dao]); gv = np.zeros(n, bool); gv[L[np.repeat(~bo[dao], t)]] = True; so = np.cumsum(gv) - 1; q = bpy.data.meshes.new(me.name + '_nhe'); q.from_pydata(co[gv].tolist(), [], [tuple(so[L[s[i]:s[i] + t[i]]].tolist()) for i in f]); [q.materials.append(x) for x in me.materials]; q.polygons.foreach_set('material_index', mi[f]); q['cay'] = 1; cu[me] = q
    d = [(o, o.data) for o in K.sc.objects if o.type == 'MESH' and o.data in cu]
    for o, me in d: o.data = cu[me]
    return lambda: [setattr(o, 'data', me) for o, me in d]
def glb(truoc):
    tra = _cay_nhe(); ve = _phang(); an = [o for o in K.sc.objects if o.type in ('MESH', 'FONT') and max(o.dimensions[:2]) > 400]; [o.hide_set(True) for o in an]
    try: bpy.ops.export_scene.gltf(filepath=os.path.abspath(truoc + '.glb'), export_format='GLB', use_visible=True, export_apply=True, export_lights=False, export_cameras=False, export_animations=False)
    finally: ve(); tra(); [o.hide_set(False) for o in an]
    print('GLB', round(os.path.getsize(truoc + '.glb') / 1e6, 1), 'MB')
def web(truoc, ten):
    os.path.exists(truoc + '.glb') or glb(truoc); f = os.path.basename(truoc)
    open(truoc + '.html', 'w', encoding='utf-8').write(f'''<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>{ten}</title>
<script type="module" src="https://ajax.googleapis.com/ajax/libs/model-viewer/4.4.0/model-viewer.min.js"></script>
<style>body{{margin:0;font-family:"Be Vietnam Pro",system-ui,sans-serif;background:#eef1f3}}model-viewer{{width:100vw;height:100vh}}p{{position:fixed;left:16px;bottom:8px;margin:0;font-size:13px;color:#4a545c}}</style>
<model-viewer src="{f}.glb" camera-controls auto-rotate shadow-intensity="1" ar ar-modes="webxr scene-viewer quick-look" alt="{ten}"></model-viewer>
<p>Dựng bằng ISA Kiến Trúc, bản quyền Lương Việt Hoàng, Viện ISA.</p></html>'''); print('WEB', truoc + '.html', '- mở qua máy chủ tĩnh: python -m http.server')
def xuat(truoc, loai, ten):
    la = set(loai) - {'csv', 'ifc', 'glb', 'web'}
    if la: raise SystemExit(f'Không có kiểu xuất {sorted(la)}. Có: csv, ifc, glb, web')
    os.makedirs(os.path.dirname(os.path.abspath(truoc)), exist_ok=True); K.SO or print('CẢNH NÀY CHƯA KHAI CẤU KIỆN, csv và ifc sẽ rỗng'); 'csv' in loai and K.SO and bang(truoc); 'ifc' in loai and K.SO and ifc(truoc, ten); 'glb' in loai and glb(truoc); 'web' in loai and web(truoc, ten)
