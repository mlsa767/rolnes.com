from openpyxl.styles import PatternFill, Font, Alignment

YELLOW_FILL = PatternFill(fill_type="solid", fgColor="FFF2CC")
BLUE_FILL = PatternFill(fill_type="solid", fgColor="D9E1F2")
HEADER_FILL = PatternFill(fill_type="solid", fgColor="DDEBF7")

BOLD = Font(bold=True)
CENTER = Alignment(horizontal="center")


def style_header_row(ws, row: int, col_start: int, col_end: int):
    for c in range(col_start, col_end + 1):
        cell = ws.cell(row=row, column=c)
        cell.fill = HEADER_FILL
        cell.font = BOLD
        cell.alignment = CENTER
