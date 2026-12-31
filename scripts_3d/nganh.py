# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Một lệnh cho mọi ngành: dựng ảnh, tiến độ, khối lượng, IFC, GLB, trang xem 3D từ cùng một mô hình.
    python nganh.py                                     liệt kê cảnh
    python nganh.py kho_hang ra 8 640                   ảnh thử
    python nganh.py cong_truong ra 32 1920 --ngay 60,150,300        ba mốc tiến độ
    python nganh.py nha_xuong ra 32 1920 --xuat csv,ifc,glb,web     kèm số liệu và mô hình
    python nganh.py khu_do_thi ra 32 1920 --du-lieu lo.csv          đọc bảng của người dùng
    python nganh.py khu_do_thi ra 32 1920 --troi hoang_hon,dem,mua  đổi trời: trua, nang, hoang_hon, chang_vang, dem, mua
    thêm --tho để giữ ảnh thô, không nâng vùng tối (chỉ các cảnh tháp có bước này)
    thêm --soi để soát vật hở, lơ lửng, chồng nhau
Dùng Blender: blender -b -P nganh.py -- kho_hang ra 8 640"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nen3d as K
NGANH = dict(cong_nghiep='Công nghiệp', cau_duong='Cầu đường', xay_dung='Xây dựng', bat_dong_san='Bất động sản', tai_chinh='Tài chính, ngân hàng', thap_viet='Tháp tiêu biểu Việt Nam', bieu_tuong='Công trình biểu tượng Việt Nam')
def kho():
    r = {}
    for m, ten in NGANH.items():
        q = importlib.import_module(m)
        for k, f in q.CANH.items(): r[k] = (f, ten, getattr(q, 'SAU', {}).get(k))
    return r
def dung(ten, f, ngay=None, tep=None):
    K.moi(); from xe_may import vat_lieu_nganh; vat_lieu_nganh(); K.den_ngay(ngay); c = f.__code__.co_varnames[:f.__code__.co_argcount]; return f(**({'du_lieu': tep} if tep and 'du_lieu' in c else {}), **({'ngay': ngay} if ngay is not None and 'ngay' in c else {}))
def main(a):
    A = kho(); co = {k: None for k in ('--ngay', '--xuat', '--du-lieu', '--troi')}; soi = '--soi' in a; a = [q for q in a if q not in ('--soi', '--tho')]
    for k in co:
        if k in a: i = a.index(k); co[k] = a[i + 1]; del a[i:i + 2]
    if not a: print(__doc__); [print(f'  {k:16s} {t:22s} {(f.__doc__ or "").strip().splitlines()[0]}') for k, (f, t, _) in A.items()]; return
    ds = list(A) if a[0] == 'tat_ca' else a[0].split(','); la = [k for k in ds if k not in A]
    if la: raise SystemExit(f'Không có cảnh {la}. Có: {", ".join(A)}')
    ra = a[1] if len(a) > 1 else 'ra'; n = int(a[2]) if len(a) > 2 else 8; w = int(a[3]) if len(a) > 3 else 640
    for k in ds:
        for ng in [int(q) for q in co['--ngay'].split(',')] if co['--ngay'] else [None]:
            v = dung(k, A[k][0], ng, co['--du-lieu']); ten = k + (f'_ngay-{ng}' if ng is not None else '')
            if soi: import soi_canh; soi_canh.soi(v['may'][0])
            if co['--xuat']: import so_lieu; so_lieu.xuat(f'{ra}/{ten}', co['--xuat'].split(','), ten)
            if n:
                for tr in co['--troi'].split(',') if co['--troi'] else [None]:
                    v['troi'](); v.get('dat_may', lambda: K.may(*v['may']))()
                    if tr: import bau_troi; bau_troi.theo(tr)
                    K.chup(f'{ra}/{ten}' + (f'_{tr}' if tr else '') + '.png', n, w, v.get('ty_le', (16, 9)))
                    if v.get('hdr') and '--tho' not in sys.argv: import nang_toi; nang_toi.nang(f'{ra}/{ten}' + (f'_{tr}' if tr else '') + '.png', *v['hdr'])
if __name__ == '__main__': main(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])
