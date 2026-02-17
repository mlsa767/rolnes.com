from src.utils_excel import set_month_headers, add_export_block


def build(ws, months: int):
    set_month_headers(ws, months, title="11_WORKING_CAPITAL_ENGINE")
    ws.freeze_panes = "B7"
    ws["A7"] = "Revenue"
    ws["A8"] = "COGS"
    ws["A9"] = "DSO"
    ws["A10"] = "DPO"
    ws["A11"] = "AR"
    ws["A12"] = "AP"
    ws["A13"] = "NWC"
    for m in range(months):
        c = 2 + m
        col = ws.cell(row=1, column=c).column_letter
        ws.cell(row=7, column=c, value=f"='06_REVENUE_ENGINE_LASTMILE'!{col}10")
        ws.cell(row=8, column=c, value=f"='07_COGS_ENGINE_LASTMILE'!{col}9")
        ws.cell(row=9, column=c, value="='03_INPUTS_MASTER'!$F$18")
        ws.cell(row=10, column=c, value="='03_INPUTS_MASTER'!$F$19")
        ws.cell(row=11, column=c, value=f"={ws.cell(row=7,column=c).coordinate}*{ws.cell(row=9,column=c).coordinate}/30")
        ws.cell(row=12, column=c, value=f"={ws.cell(row=8,column=c).coordinate}*{ws.cell(row=10,column=c).coordinate}/30")
        ws.cell(row=13, column=c, value=f"={ws.cell(row=11,column=c).coordinate}-{ws.cell(row=12,column=c).coordinate}")
    add_export_block(ws, 120, {"AR_BAL": 11, "AP_BAL": 12, "NWC": 13}, months, ("WC", "رأس المال العامل"))
