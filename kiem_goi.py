# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Tự kiểm toàn gói bằng một lệnh. python kiem_goi.py [--3d]
Mặc định: bản vẽ A1, mặt bằng màu, ví dụ Lotus. Thêm --3d: dựng thử phối cảnh, sân trường, nội thất cỡ nhỏ (cần bpy, OpenEXR)."""
import os, platform, shutil, subprocess, sys, tempfile, time
GOC = os.path.dirname(os.path.abspath(__file__)); LO = os.path.join(GOC, 'vi_du', 'lotus-twin-tower', 'scripts'); MA = os.path.join(GOC, 'scripts'); BA = os.path.join(GOC, 'scripts_3d')
def main():
    tam = tempfile.mkdtemp(prefix='isa-kien-truc-'); ra, mau = os.path.join(tam, 'ra'), os.path.join(tam, 'mau'); loi = 0
    viec = [('Bản vẽ A1 mẫu', MA, ['vi_du.py', ra], ''), ('Soát mặt bằng DXF', MA, ['soat_dxf.py', '--mau', os.path.join(tam, 'soat')], '7 chỗ cần xem'), ('Kiểm tệp A1', MA, ['kiem_tra.py', ra], 'KẾT LUẬN: SẠCH'), ('Mô hình mẫu', MA, ['mo_hinh.py'], 'MÔ HÌNH SẠCH'), ('Mặt bằng màu mẫu', MA, ['mat_bang_mau.py', mau], 'MẶT BẰNG SẠCH'),
            ('Soát PCCC', MA, ['pccc.py', os.path.join(GOC, 'vi_du', 'du_lieu_mau', 'pccc-mat-gio.json'), os.path.join(tam, 'pccc')], 'xung đột chữ: 0'), ('Sơ đồ thoát nạn', MA, ['thoat_nan.py', os.path.join(GOC, 'vi_du', 'du_lieu_mau', 'thoat-nan-mat-gio.json'), os.path.join(tam, 'tn')], 'ĐÃ XUẤT SƠ ĐỒ'), ('Khung hoàn công', MA, ['thoat_nan.py', os.path.join(GOC, 'vi_du', 'du_lieu_mau', 'thoat-nan-mat-gio.json'), os.path.join(tam, 'hc'), '--hoan-cong', '1'], 'ĐÃ XUẤT SƠ ĐỒ'), ('Danh mục hồ sơ', MA, ['ho_so_hoan_cong.py', os.path.join(tam, 'hs.xlsx')], 'ĐÃ XUẤT DANH MỤC: 59 mục'),
            ('Cơ điện M&E', MA, ['me_ve.py', os.path.join(GOC, 'vi_du', 'du_lieu_mau', 'me-van-phong-nho.json'), os.path.join(tam, 'me')], 'ĐÃ XUẤT HỒ SƠ M&E'),
            ('Lotus: mô hình', LO, ['mo_hinh.py'], 'MÔ HÌNH SẠCH'), ('Lotus: mặt bằng màu', LO, ['mb.py'], 'MẶT BẰNG SẠCH'), ('Lotus: bản vẽ A1', LO, ['banve.py'], '0 []'), ('Lotus: logo', LO, ['logo.py'], '')]
    if '--3d' in sys.argv: viec += [('Phối cảnh mẫu', MA, ['phoi_canh.py', mau, 'truoc', '4', '320'], 'XONG'), ('Hậu kỳ', MA, ['hau_ky.py', mau, 'truoc'], 'XONG'), ('Lotus: phối cảnh', LO, ['canh.py', 'song', '2', '240', '360'], 'XONG'), ('Trường Mẫu: sân, cổng, người', BA, ['truong_mau.py', tam, 'cong', '2', '320'], 'XONG'), ('Biệt thự mẫu', BA, ['biet_thu_mau.py', tam, '2', '320'], 'XONG'), ('Trường Mẫu: nội thất', BA, ['truong_mau.py', tam, 'phong_hoc,ca_phe,bep', '2', '320'], 'XONG'), *[(f'Ngành: {c}', BA, ['nganh.py', c, tam, '2', '320', '--soi', '--xuat', 'csv,ifc,glb'], 'CẢNH SẠCH') for c in ('khu_do_thi', 'sa_ban', 'can_ho', 'nha_xuong', 'kho_hang', 'day_chuyen', 'cong_truong', 'cau_day_vang', 'cau_vuot', 'ngan_hang', 'bieu_do')], *[(f'Công trình: {c}', BA, ['nganh.py', c, tam, '2', '320'], 'XONG') for c in ('mot_cot', 'chua_cau', 'long_thanh')]]
    print(f'Python {platform.python_version()}, {platform.system()} {platform.release()}')
    for ten, noi, lenh, can in viec:
        t = time.time(); p = subprocess.run([sys.executable, *lenh], cwd=noi, env={**os.environ, 'PYTHONUTF8': '1'}, capture_output=True, text=True, encoding='utf8', errors='replace'); ok = p.returncode == 0 and can in p.stdout; loi += not ok
        print(f"{'ĐẠT ' if ok else 'LỖI '} {ten} ({time.time() - t:.0f} giây)"); ok or print('     ' + '\n     '.join((p.stdout + p.stderr).strip().splitlines()[-6:]))
    shutil.rmtree(tam, ignore_errors=True); print('KẾT LUẬN: GÓI CHẠY TỐT' if not loi else f'KẾT LUẬN: {loi} VIỆC LỖI'); return loi
if __name__ == '__main__': sys.exit(1 if main() else 0)
