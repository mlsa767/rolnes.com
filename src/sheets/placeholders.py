from src.utils_excel import set_month_headers, add_export_block


def build_simple(ws, title: str):
    ws["A1"] = title
    ws["A2"] = "English"
    ws["B2"] = "العربية"


def build_disabled_business_line(ws, months: int, toggle_cell: str):
    set_month_headers(ws, months, title=ws.title)
    ws.freeze_panes = "B7"
    ws["A7"] = "Line Revenue"
    ws["A8"] = "Line Cost"
    ws["A9"] = "Line EBIT"
    for m in range(months):
        c = 2 + m
        ws.cell(row=7, column=c, value=f"=IF('03_INPUTS_MASTER'!${toggle_cell},1000,0)")
        ws.cell(row=8, column=c, value=f"={ws.cell(row=7,column=c).coordinate}*0.7")
        ws.cell(row=9, column=c, value=f"={ws.cell(row=7,column=c).coordinate}-{ws.cell(row=8,column=c).coordinate}")
    add_export_block(ws, 120, {f"{ws.title}_REV": 7, f"{ws.title}_EBIT": 9}, months, ("Disabled line", "خط أعمال"))
