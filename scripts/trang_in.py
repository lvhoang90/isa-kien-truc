# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Đặt trang in cho bảng tính theo quy cách văn bản: A4, lề trên dưới 20 mm, trái 30 mm, phải 15 mm, Times New Roman,
số trang giữa lề trên và không hiện ở trang đầu, nhắc lại đầu bảng ở mọi trang. Lấy theo Phụ lục I Nghị định 30/2020/NĐ-CP (bắt buộc với cơ quan nhà nước; nơi khác dùng làm mẫu)."""
def trang_in(t, ten_bang, cong_trinh='', ngang=True, dong_dau=1, kho=9):
    """t: trang tính openpyxl. Bảng nhiều cột in ngang khổ A4, vừa một trang theo bề rộng."""
    I = 1 / 25.4; m = t.page_margins; m.top, m.bottom, m.left, m.right, m.header, m.footer = 25 * I, 20 * I, 30 * I, 15 * I, 10 * I, 8 * I; s = t.page_setup; s.paperSize = kho; s.orientation = 'landscape' if ngang else 'portrait'; s.fitToWidth = 1; s.fitToHeight = 0; s.firstPageNumber = 1; s.useFirstPageNumber = True
    t.sheet_properties.pageSetUpPr = __import__('openpyxl').worksheet.properties.PageSetupProperties(fitToPage=True); t.print_title_rows = f'{dong_dau}:{dong_dau}'; t.print_options.horizontalCentered = True; k = lambda q: str(q).replace('&', '&&'); h = t.HeaderFooter; h.differentFirst = True
    h.firstHeader.center.text = '&"Times New Roman,Bold"&13' + k(ten_bang); h.oddHeader.center.text = '&"Times New Roman,Regular"&13&P'; h.oddHeader.right.text = '&"Times New Roman,Italic"&11' + k(ten_bang) + ' (tiếp theo)'
    for q in (h.firstFooter, h.oddFooter): q.left.text = '&"Times New Roman,Regular"&11' + k(cong_trinh)
