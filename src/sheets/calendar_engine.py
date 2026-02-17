from src.utils_excel import set_month_headers, add_export_block


def build(ws, months: int):
    set_month_headers(ws, months, title="05_CALENDAR_ENGINE")
    ws.freeze_panes = "B7"
    ws["A7"] = "Month Start"
    ws["A8"] = "Quarter"
    for m in range(months):
        col = 2 + m
        ws.cell(row=7, column=col, value=f"=EDATE('03_INPUTS_MASTER'!$F$9,{m})")
        ws.cell(row=8, column=col, value=f"=ROUNDUP(MONTH({ws.cell(row=7,column=col).coordinate})/3,0)")
    add_export_block(ws, 120, {"CALENDAR_MONTH_INDEX": 9}, months, ("Calendar", "التقويم"))
