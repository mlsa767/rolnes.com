from src.utils_excel import set_month_headers, add_export_block


def build(ws, months: int):
    set_month_headers(ws, months, title="09_OPEX_ENGINE")
    ws.freeze_panes = "B7"
    ws["A7"] = "Base OPEX"
    ws["A8"] = "Allocation % - Ops"
    ws["A9"] = "Allocation % - Admin"
    ws["A10"] = "Ops OPEX"
    ws["A11"] = "Admin OPEX"
    ws["A12"] = "Total OPEX"
    for m in range(months):
        c = 2 + m
        ws.cell(row=7, column=c, value="='03_INPUTS_MASTER'!$F$17")
        ws.cell(row=8, column=c, value="=0.6")
        ws.cell(row=9, column=c, value="=0.4")
        ws.cell(row=10, column=c, value=f"={ws.cell(row=7,column=c).coordinate}*{ws.cell(row=8,column=c).coordinate}")
        ws.cell(row=11, column=c, value=f"={ws.cell(row=7,column=c).coordinate}*{ws.cell(row=9,column=c).coordinate}")
        ws.cell(row=12, column=c, value=f"={ws.cell(row=10,column=c).coordinate}+{ws.cell(row=11,column=c).coordinate}")
    add_export_block(ws, 120, {"OPEX_TOTAL": 12}, months, ("Opex", "المصروفات"))
