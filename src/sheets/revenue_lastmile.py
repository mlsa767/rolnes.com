from src.utils_excel import set_month_headers, add_export_block


def build(ws, months: int):
    set_month_headers(ws, months, title="06_REVENUE_ENGINE_LASTMILE")
    ws.freeze_panes = "B7"
    ws["A7"] = "Shipments"
    ws["A8"] = "Average Ticket"
    ws["A9"] = "Seasonality"
    ws["A10"] = "Revenue"

    for m in range(months):
        c = 2 + m
        prev = ws.cell(row=7, column=c - 1).coordinate if m > 0 else None
        ws.cell(row=7, column=c, value=f"='03_INPUTS_MASTER'!$F$10" if m == 0 else f"={prev}*(1+'03_INPUTS_MASTER'!$F$11)")
        ws.cell(row=8, column=c, value="='03_INPUTS_MASTER'!$F$12")
        ws.cell(row=9, column=c, value="=1")
        ws.cell(row=10, column=c, value=f"={ws.cell(row=7,column=c).coordinate}*{ws.cell(row=8,column=c).coordinate}*{ws.cell(row=9,column=c).coordinate}")

    add_export_block(ws, 120, {"REV_LASTMILE": 10}, months, ("Revenue", "الإيرادات"))
